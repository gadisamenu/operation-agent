"""Pilot delivery agent: turns a team's yes into one pilot order, and follows its status.

The order carries the Factory contract v1 fields. Its order_id is derived from
the prospect and the product, and saved before the call (interim scenario "One
pilot, two orders"): however often the call is retried or the process restarts,
the delivery service sees the same order_id and takes the order in once.
"""
import hashlib
import re

from .base import Agent


def pilot_price(product):
    ps = product.get("prices") or [{}]
    return next((p for p in ps if "pilot" in str(p.get("label", "")).lower()), ps[0])


def order_id_for(prospect, product):
    return "pilot-" + hashlib.sha256(f"{prospect}|{product}".encode()).hexdigest()[:16]


class PilotAgent(Agent):
    id = "pilot"

    def handle(self, task):
        d, pid = task["payload"], task["prospect"]
        if d.get("kind") == "draft_order":
            return self.draft(task, pid, d)
        return self.status(task, pid, d)

    def draft(self, task, pid, d):
        prospect = self.prospect(pid) or {}
        product = self.r.get("product", d["product"])
        need = self.m.value(f"prospect:{pid}", "need", "")
        oid = order_id_for(pid, product["id"])
        order = {"order_id": oid, "kind": product.get("delivery", {}).get("order_kind", "change"),
                 "client_name": prospect.get("company") or pid, "product_id": product["id"],
                 "request_text": (f"Pilot for {prospect.get('company')}: {need}. Asked: {d.get('text', '')}")[:1500]}
        m = re.search(r"week[- ]?(\d+)", d.get("text", "") or "", re.I)
        p0 = pilot_price(product)
        order.update({"prospect": pid, "lead_id": self.e.lead_of(pid), "start_week": f"week-{m.group(1)}" if m else "week-2",
                      "price_cents": int(p0.get("cents") or round(float(p0.get("amount", 0)) * 100))})
        check = self.e.ask_owner_people(task, pid, "pilot_start",
                                        f"May we commit a {product['name']} pilot for {prospect.get('company') or pid} "
                                        f"starting {order['start_week']} at {p0.get('currency', 'USD')} {p0.get('amount')}? "
                                        "Is there any rule on pilot start dates or pricing we should follow?")
        self.e.checkpoint(task["task_id"], "order_drafted", order)
        self.log(task, "draft:pilot_order", f"order_id {oid} saved before any call")
        self.e.enqueue(task, "pilot_order", pid, {
            "subject": f"Pilot order for {prospect.get('company')}",
            "body": f"Start one pilot of {product['name']} for {prospect.get('company')} at "
                    f"{p0.get('currency', 'USD')} {p0.get('amount')} {p0.get('unit', '')}, {order['start_week']}."
                    + (f" Owner's people said: {check}" if check else ""),
            "amount_cents": order["price_cents"], "order": order, "product": product["id"],
            "product_version": product["_version"]})

    def status(self, task, pid, d):
        state = d.get("state") or d.get("status")
        oid = d.get("order_id")
        row = self.s.one("SELECT prospect FROM outbox WHERE kind='pilot_order' AND external_ref=?", oid) if oid else None
        pid = pid or (row or {}).get("prospect")
        if pid:
            self.m.remember(f"prospect:{pid}", "pilot_state", state, source=f"order_status {oid}")
            if state in ("failed", "rejected"):
                self.e.handoff(task, pid, f"pilot order {oid} {state}: {d.get('note', '')}")
        self.log(task, f"pilot_status:{state}", f"order {oid}")
