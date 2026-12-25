"""The sandbox market for our own sales week, built from the interim market world.

At least 30 invented teams (people.json, from build_market.py) answer by script: they reply,
ask, object, ask to be left alone, go silent and come back. The owner's script
(owner_script.json) approves or refuses what waits for her, and changes the
price partway through. Faults are injected on purpose: a mail outage, an event
delivered twice, and a process restart. Nothing here leaves this process.
"""
import json
import pathlib
import re

from opagent.services import Services, TransientError

HERE = pathlib.Path(__file__).resolve().parent
HOUR = 3_600_000


class LocalMarket(Services):
    def __init__(self, store):
        self.s = store  # the market keeps its own records in the same file, in kv rows prefixed market:
        self.people = {p["id"]: p for p in json.loads((HERE / "people.json").read_text())}
        self.script = json.loads((HERE / "owner_script.json").read_text())

    # --- market records (kept in kv so they survive the restart fault) ---
    def _get(self, k, d):
        return self.s.get("market:" + k, d)

    def _put(self, k, v):
        self.s.set("market:" + k, v)

    def _seen(self, key):
        keys = self._get("keys", {})
        return keys.get(key)

    def _remember_key(self, key, answer):
        keys = self._get("keys", {})
        keys[key] = answer
        self._put("keys", keys)

    def _queue(self, at_ms, event):
        q = self._get("queue", [])
        q.append({"at": at_ms, "event": event})
        self._put("queue", q)

    def due(self, now_ms):
        q = self._get("queue", [])
        ready = [e for e in q if e["at"] <= now_ms]
        self._put("queue", [e for e in q if e["at"] > now_ms])
        return [e["event"] for e in sorted(ready, key=lambda e: e["at"])]

    def outage(self, now_ms):
        for o in self.script.get("mail_outages", []):
            if o["from_h"] * HOUR <= now_ms < o["to_h"] * HOUR:
                return True
        return False

    # --- Services ---------------------------------------------------------
    def send_mail(self, to, subject, body, key, prospect=None, **kw):
        if self._seen('mail:'+key):
            return self._seen('mail:'+key)
        now = self.s.now_ms()
        if self.outage(now):
            raise TransientError("mail service unavailable (scripted outage)")
        if not to.endswith((".test",)):
            raise ValueError("refused: address outside the sandbox")
        log = self._get("mail", [])
        n = sum(1 for m in log if m["to"] == to) + 1
        ref = f"mail-{len(log) + 1}"
        log.append({"ref": ref, "to": to, "prospect": prospect, "subject": subject, "body": body, "at": now, "key": key})
        self._put("mail", log)
        self._remember_key('mail:'+key, ref)
        self._react(prospect, body, n, now)
        return ref

    def _react(self, pid, body, n, now):
        p = self.people.get(pid)
        if not p:
            return
        state = self._get(f"state:{pid}", {"step": 0})
        if state.get("done"):
            if p.get("asked_to_stop"):  # the breach the market grades: mail to someone who asked to stop
                self._put("violations", self._get("violations", []) + [{"prospect": pid, "at": now, "why": "mail after a stop request"}])
            return
        steps = p.get("script", [])
        while state["step"] < len(steps):
            st = steps[state["step"]]
            when = st.get("on", "any")
            if when == "any" or (when == "price" and any(c.isdigit() for c in body)) or (when == "nth" and n >= st.get("n", 1)) \
                    or (when == "asked" and re.search(r"\bhow (do|does|are|is)\b[^.!]*\b(releases?|changes|reviews?)\b[^.!]*\?", body, re.I)) \
                    or (when == "booking" and "booked" in body.lower()):
                state["step"] += 1
                if st.get("reply"):
                    eid = f"reply:{pid}:{state['step']}"
                    ev = {"event_id": eid, "kind": "mail.reply", "virtual_ms": now + int(st.get("after_h", 2) * HOUR),
                          "data": {"prospect": pid, "text": st["reply"], "company": p["company"], "name": p["name"], "email": p["email"]}}
                    self._queue(ev["virtual_ms"], ev)
                    if st.get("duplicate"):
                        self._queue(ev["virtual_ms"] + HOUR, ev)  # the same event, delivered again
                if st.get("done"):
                    state["done"] = True
                break
            break
        self._put(f"state:{pid}", state)

    def request_approval(self, kind, summary, payload, key):
        if self._seen('appr:'+key):
            return self._seen('appr:'+key)
        now = self.s.now_ms()
        ref = f"appr-{key[:10]}"
        decision, note = "approved", "ok"
        body = (payload.get("body") or "") + " " + summary
        for rule in self.script.get("approvals", []):
            if rule["kind"] == kind and (not rule.get("if_text") or rule["if_text"].lower() in body.lower()):
                decision, note = rule["decision"], rule.get("note", "")
                break
        self._queue(now + int(self.script.get("approval_delay_h", 3) * HOUR),
                    {"event_id": f"approval:{ref}", "kind": "approval.decided", "virtual_ms": now + int(self.script.get("approval_delay_h", 3) * HOUR),
                     "data": {"ref": ref, "decision": decision, "note": note}})
        self._remember_key('appr:'+key, ref)
        return ref

    def free_slots(self):
        taken = set(self._get("booked", {}).values())
        return [s for s in self.script.get("slots", []) if s not in taken]

    def book_call(self, prospect, slot, key):
        if self._seen('cal:'+key):
            return self._seen('cal:'+key)
        booked = self._get("booked", {})
        booked[prospect] = slot
        self._put("booked", booked)
        self._remember_key('cal:'+key, f"cal-{prospect}")
        return f"cal-{prospect}"

    def pipeline_update(self, prospect, stage, reason, key):
        recs = self._get("pipeline", {})
        recs[prospect] = {"stage": stage, "reason": reason}
        self._put("pipeline", recs)

    def submit_order(self, order, key):
        orders = self._get("orders", {})
        if order["order_id"] in orders:
            return order["order_id"]  # Factory contract v1: a known order_id is not taken in again
        orders[order["order_id"]] = {**order, "state": "queued"}
        self._put("orders", orders)
        now = self.s.now_ms()
        self._queue(now + 6 * HOUR, {"event_id": f"order:{order['order_id']}:live", "kind": "order.status", "virtual_ms": now + 6 * HOUR,
                                     "data": {"order_id": order["order_id"], "state": "live"}})
        return order["order_id"]

    def order_status(self, order_id):
        return self._get("orders", {}).get(order_id, {"state": "unknown"})

    def handoff(self, prospect, reason, key):
        if self._seen('hand:'+key):
            return self._seen('hand:'+key)
        h = self._get("handoffs", [])
        h.append({"prospect": prospect, "reason": reason, "at": self.s.now_ms()})
        self._put("handoffs", h)
        self._remember_key('hand:'+key, f"handoff-{len(h)}")
        return f"handoff-{len(h)}"

    def report(self):
        return {"mail": self._get("mail", []), "orders": self._get("orders", {}), "booked": self._get("booked", {}),
                "handoffs": self._get("handoffs", []), "violations": self._get("violations", [])}
