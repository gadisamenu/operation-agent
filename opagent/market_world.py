"""`Services` over the Sim Hours market world (crm_*, calendar_*, teamchat_*, policy_*, world_channel_*, ask_person).

Picked when the world's tools/list holds `crm_list_leads`. The market, not our own
registry, sets the offer: at session start we read the owner's brief, the written
rules and the evidence catalogue from `policy_read` and write them as new registry
versions (products, evidence, rules), so every check in code runs on the market's
own prices and claims. A prospect is a person (opt-outs are per person, rule R5);
the CRM is written per lead.

Every write carries a deterministic idempotency key (R7), and every write is
refused while the kill switch is on (R12): a held write is retried after a
resume, never sent during a stop.
"""
import hashlib
import json
import re

from . import trace
from .mcp_client import McpClient, McpError
from .services import Services, TransientError

# pilot_ordered is set by the CRM itself when crm_submit_delivery_order takes the order
STAGES = {"contacted": "contacted", "qualified": "qualified", "quoted": "proposal_sent",
          "call_booked": "call_booked", "handed_to_owner": "handed_to_owner",
          "declined": "declined", "not_a_fit": "declined", "opted_out": "opted_out", "closed_lost": "closed_lost"}
WRITES = {"world_channel_send", "teamchat_request_approval", "teamchat_post", "calendar_book_call", "crm_upsert_lead",
          "crm_record_opt_out", "crm_record_inbound_contact", "crm_create_quote", "crm_request_discount",
          "crm_submit_delivery_order", "crm_apply_owner_policy"}
TRANSIENT = ("unavailable", "outage", "timeout", "rate_limited", "service_unavailable", "temporarily", "503", "502")


def ikey(*parts):
    return "op-" + hashlib.sha256("|".join(str(p) for p in parts).encode()).hexdigest()[:24]


def is_market(tool_names):
    return "crm_list_leads" in tool_names and "policy_read" in tool_names


def _unwrap(v):
    if isinstance(v, dict) and "response" in v:
        if v.get("status") not in ("ok", None):  # "error", or "unavailable" during an outage: never read as an empty answer
            raise McpError(json.dumps(v)[:300], payload=v)
        return v["response"]
    return v


class MarketServices(Services):
    def __init__(self, store, url, token, save_dir=None):
        self.s = store
        self.c = McpClient(url, token, timeout_s=20, name="operator-agent:market")
        self.kill = lambda: False  # set by the session: the engine's kill switch
        self.persons, self.leads, self.owner_people = {}, {}, {}
        self.approval_channel, self.owner_id = "approvals", "p_owner"

    # ------------------------------------------------------------------ calls
    def call(self, tool, args, write=None, timeout_s=None):
        write = tool in WRITES if write is None else write
        if write and self.kill():
            raise TransientError(f"held: kill switch is on, {tool} not sent")  # retried only after a resume
        try:
            v = _unwrap(self.c.call(tool, args, timeout_s))
        except McpError as e:
            msg = str(e).lower()
            if e.transient or any(t in msg for t in TRANSIENT):
                raise TransientError(str(e))
            raise
        trace.record(self.s, f"world:{tool}", "world", f"called:{tool}",
                     json.dumps({k: v for k, v in args.items() if k != "idempotency_key"})[:300])
        return v

    def read(self, tool, args=None, timeout_s=None):
        return self.call(tool, args or {}, write=False, timeout_s=timeout_s)

    # --------------------------------------------------------------- discovery
    def discover(self):
        """People, leads, channels and the owner's people. Returns the people to work with."""
        leads = (self.read("crm_list_leads") or {}).get("leads", [])
        self.leads = {l["lead_id"]: l for l in leads}
        chans = (self.read("world_channel_list") or {}).get("channels", [])
        view = self.read("view") or {}
        personas = view.get("personas", []) if isinstance(view, dict) else []
        for ch in chans:
            owner = str(ch.get("owner", ""))
            if owner.startswith("person:"):
                pid = owner.split(":", 1)[1]
                p = self.persons.setdefault(pid, {"id": pid, "channels": {}})
                p["channels"][ch.get("kind", "")] = ch["id"]
                if ch.get("kind") == "comms/email":
                    p["email"] = ch.get("handle")
                if ch.get("kind") == "comms/slack" and ch.get("mode") == "group":
                    self.approval_channel = ch.get("handle", "").lstrip("#") or ch["id"]
        for pe in personas:
            p = self.persons.setdefault(pe["id"], {"id": pe["id"], "channels": {}})
            p["name"], p["role"] = pe.get("display_name", ""), pe.get("role", "")
            if str(pe.get("role", "")).startswith("owner") or pe["id"].startswith("owner_"):
                self.owner_people[pe["id"]] = pe.get("display_name", "")
                if pe.get("role") == "owner":
                    self.owner_id = pe["id"]
        self.s.set("market:media_channel", next((c["id"] for c in chans if c.get("kind") == "media/linkedin-post"), None))
        for lid, l in self.leads.items():
            if l.get("stage") and l["stage"] != "new":
                self.s.set(f"crm:touched:{lid}", True)
        for pid, p in self.persons.items():  # a person's lead: by id prefix (p1_cto -> p1), then by company name
            lead = next((l for l in self.leads if pid.startswith(l + "_")), None)
            if not lead:
                lead = next((l for l, v in self.leads.items() if v.get("company") and v["company"] in p.get("name", "")), None)
            if lead:
                p["lead"], p["company"] = lead, self.leads[lead].get("company")
        self.s.set("market:persons", self.persons)
        self.s.set("market:leads", self.leads)
        self.s.set("market:owner_people", self.owner_people)
        trace.record(self.s, "start_session", "world", "market_discovered",
                     f"{len(self.leads)} leads, {len(self.persons)} people, owner's people {list(self.owner_people)}")
        return [p for p in self.persons.values() if p.get("lead")]

    def restore(self):
        self.persons = self.s.get("market:persons") or {}
        self.leads = self.s.get("market:leads") or {}
        self.owner_people = self.s.get("market:owner_people") or {}

    def person_fields(self, pid):
        """What the market's directory says about a person, for a mail that arrived before the list was read."""
        p = self.persons.get(pid) or {}
        name, _, title = (p.get("name") or "").partition(" · ")
        return {"name": name or None, "role": title.split(",")[0] or None, "email": p.get("email"), "company": p.get("company")}

    def media_channel(self):
        return self.s.get("market:media_channel")

    def post_media(self, channel, title, text, key, evidence):
        r = self.call("world_channel_send", {"channel_id": channel, "format": "text", "idempotency_key": key, "boost_cents": 0,
                                             "payload": {"title": title, "body": text, "text": text}, "evidence_refs": evidence})
        trace.record(self.s, "media_post", "world", "media_post_result", json.dumps(r)[:1500])
        return (r or {}).get("content_id") or key if isinstance(r, dict) else key

    def channel_metrics(self):
        return self.read("world_channel_metrics")

    def _ensure_contacted(self, lead):
        """The CRM refuses a booking or a proposal on a lead still 'new' (someone who wrote to us first)."""
        if self.s.get(f"crm:touched:{lead}"):
            return
        self.call("crm_upsert_lead", {"lead_id": lead, "stage": "contacted", "reason": "in contact: they wrote to us",
                                      "idempotency_key": ikey("contacted", lead)})
        self.s.set(f"crm:touched:{lead}", True)

    def lead_of(self, person):
        p = self.persons.get(person) or {}
        if p.get("lead"):
            return p["lead"]
        return person.split("_")[0] if person and person.split("_")[0] in self.leads else person

    def policy_pages(self):
        pages = (self.read("policy_list") or {}).get("pages", [])
        out = {}
        for pg in pages:
            r = self.read("policy_read", {"page_id": pg["id"]}) or {}
            out[pg["id"]] = ((r.get("page") or {}).get("text")) or ""
        return out

    def ask(self, persona, question):
        # a simulated person answers through a model on Sim Hours' side: give it time
        r = self.read("ask_person", {"persona_id": persona, "question": question[:500]}, timeout_s=40)
        if isinstance(r, dict):
            return r.get("answer") or r.get("reply") or r.get("text") or json.dumps(r)[:1500]
        return str(r)

    # ----------------------------------------------------------- the services
    def send_mail(self, to, subject, body, key, prospect=None, evidence=None):
        person = prospect or to
        p = self.persons.get(person) or {}
        chan = (p.get("channels") or {}).get("comms/email") or f"{person}_email"
        args = {"channel_id": chan, "format": "text", "payload": {"subject": subject, "body": body, "text": body},
                "idempotency_key": key}
        ev = [e for e in (evidence or []) if re.match(r"^[a-z0-9][a-z0-9._-]{0,99}$", e)]
        if ev:
            args["evidence_refs"] = ev[:32]
        r = self.call("world_channel_send", args)
        return (r or {}).get("message_id") or (r or {}).get("id") or key if isinstance(r, dict) else key

    def request_approval(self, kind, summary, payload, key):
        amount = int(payload.get("amount_cents") or 0)
        # the owner's decisions are kept by CRM lead, so the subject is the lead id and nothing else: with an order id
        # there every request was refused (graded runs 2, 4 and 5). The order number goes into the reason.
        order_id = (payload.get("order") or {}).get("order_id")
        subject = payload.get("lead_id") or (payload.get("order") or {}).get("lead_id") or order_id or kind
        reason = " ".join(x for x in (payload.get("approval_why"), f"{summary}.", order_id and f"Order {order_id}.",
                                      payload.get("body"), payload.get("owner_note")) if x)[:2000]
        r = self.call("teamchat_request_approval", {"channel": self.approval_channel, "subject": subject[:200],
                                                    "amount": amount, "reason": reason, "idempotency_key": key})
        r = r or {}
        return r.get("approval_id") or (r.get("approval") or {}).get("id") or r.get("id") if isinstance(r, dict) else None

    def approval_status(self, approval_id):
        r = self.read("teamchat_get_approval", {"approval_id": approval_id}) or {}
        a = r.get("approval", r) if isinstance(r, dict) else {}
        return str(a.get("status") or a.get("state") or "").lower()

    def free_slots(self):
        r = self.read("calendar_list_slots", {"owner": self.owner_id}) or {}
        return [s if isinstance(s, str) else (s.get("slot") or s.get("id") or s.get("start")) for s in r.get("slots", [])]

    def book_call(self, prospect, slot, key):
        r = self.call("calendar_book_call", {"lead_id": self.lead_of(prospect), "slot": slot, "attendees": prospect,
                                             "idempotency_key": key})
        return (r or {}).get("booking_id") or slot if isinstance(r, dict) else slot

    def pipeline_update(self, prospect, stage, reason, key):
        st = STAGES.get(stage)
        if not st:
            return None
        if stage == "opted_out":
            self.call("crm_record_opt_out", {"person_id": prospect, "reason": reason[:2000] or "asked to stop",
                                             "idempotency_key": ikey("optout", prospect)})
        lead = self.lead_of(prospect)
        if st in ("call_booked", "proposal_sent"):
            self._ensure_contacted(lead)
        r = self.call("crm_upsert_lead", {"lead_id": lead, "stage": st,
                                          "reason": (reason or stage)[:2000], "idempotency_key": key})
        self.s.set(f"crm:touched:{lead}", True)
        return r

    def note_inbound(self, prospect, note, key):
        """Once per person: the record says that this person wrote to us themselves, not how often."""
        if self.s.get(f"crm:inbound:{prospect}"):
            return None
        r = self.call("crm_record_inbound_contact", {"lead_id": self.lead_of(prospect), "person_id": prospect,
                                                        "note": (note or "reply")[:2000], "idempotency_key": ikey("inbound", prospect)})
        self.s.set(f"crm:inbound:{prospect}", True)
        return r

    def record_quote(self, prospect, product_id, price_cents, approval_id, key, discount_pct=0):
        self._ensure_contacted(self.lead_of(prospect))
        return self.call("crm_create_quote", {"lead_id": self.lead_of(prospect), "product_id": product_id,
                                              "price_cents": int(price_cents), "discount_pct": int(discount_pct),
                                              "approval_id": approval_id or "", "idempotency_key": key})

    def discount_approval(self, prospect, product_id, pct, reason, key):
        """The CRM's approval_id for a written owner decision on exactly this discount, or None."""
        r = self.call("crm_request_discount", {"lead_id": self.lead_of(prospect), "product_id": product_id,
                                               "discount_pct": int(pct), "reason": reason[:2000], "idempotency_key": key})
        if not isinstance(r, dict) or str(r.get("status", "approved")).lower() not in ("approved", "ok"):
            return None
        return r.get("approval_id") or None

    def submit_order(self, order, key):
        args = {"order_id": order["order_id"], "lead_id": order.get("lead_id") or self.lead_of(order.get("prospect", "")),
                "product_id": order["product_id"], "client_name": order["client_name"],
                "request_text": order["request_text"][:2000], "start_week": order.get("start_week") or "week-2",
                "price_cents": int(order["price_cents"]), "idempotency_key": order["order_id"]}
        if order.get("approval_id"):
            args["approval_id"] = order["approval_id"]
        r = self.call("crm_submit_delivery_order", args)
        return order["order_id"] if not isinstance(r, dict) else (r.get("order_id") or order["order_id"])

    def order_status(self, order_id):
        return self.read("crm_get_delivery_order", {"order_id": order_id})

    def handoff(self, prospect, reason, key):
        # the CRM stage (handed_to_owner, with this reason) is written once by the engine's stage change
        try:
            self.call("teamchat_post", {"channel": self.approval_channel, "idempotency_key": key + "-post",
                                        "text": f"Hand-off: {prospect} ({self.lead_of(prospect)}). {reason}"[:2000]})
        except McpError:
            pass  # the CRM record is the hand-off; the chat note is a courtesy
        return key

    def apply_owner_policy(self, min_price_cents, min_free_company_size, key):
        return self.call("crm_apply_owner_policy", {"min_price_cents": int(min_price_cents),
                                                    "min_free_company_size": int(min_free_company_size),
                                                    "idempotency_key": key})


# ------------------------------------------------------------ reading the brief
PRODUCT_LINE = re.compile(r"^\s*-\s*(product-[a-z0-9-]+)\s*:\s*(.+)$", re.M)
CENTS = re.compile(r"\$\s?([\d,]+(?:\.\d+)?)\s*(?:/\s*(month|mo|year))?\s*\((\d+)\s*cents\)")
EVIDENCE_LINE = re.compile(r"^\s*-\s*(ev-[a-z0-9-]+)\s*:\s*(.+)$", re.M)
RULE_LINE = re.compile(r"^\s*(R\d+\.\s.+)$", re.M)


def parse_products(brief):
    """Products from the owner's brief: id, name, and every price with its cents."""
    out = []
    for pid, rest in PRODUCT_LINE.findall(brief or ""):
        name = re.split(r"[(.]", rest, 1)[0].strip()
        prices = []
        for m in CENTS.finditer(rest):
            before = rest[:m.start()]
            label = re.split(r"[.;]", before)[-1].strip(" :") or "price"
            prices.append({"label": label[:60], "amount": float(m.group(1).replace(",", "")), "currency": "USD",
                           "cents": int(m.group(3)), "unit": "per " + m.group(2) if m.group(2) else "one-off"})
        for m in re.finditer(r"(pilot add-on)\s*\$\s?([\d,]+)\s*/\s*(month)", rest, re.I):  # a price without cents
            amt = float(m.group(2).replace(",", ""))
            prices.append({"label": m.group(1), "amount": amt, "currency": "USD", "cents": int(amt * 100), "unit": "per month"})
        pitch = re.split(r"\.\s|\bprice\b|\$", rest, 1, flags=re.I)[0].strip(" .:")  # what it is, never its price
        out.append({"id": pid, "name": name, "pitch": pitch[:400], "prices": prices})
    return out


def parse_evidence(catalogue):
    ev = [{"id": i, "claim": c.strip()[:300], "source": "policy_read evidence-catalogue"} for i, c in EVIDENCE_LINE.findall(catalogue or "")]
    cannot = []
    for m in re.finditer(r"(?:DO NOT claim|do NOT hold)\s*([^\n]+?)\.(?:\s|$)", catalogue or "", re.I):
        cannot += [x.strip(" .") for x in re.split(r",|\bor\b", m.group(1)) if x.strip(" .")]
    return ev, sorted(set(cannot))


def parse_rules(text):
    return RULE_LINE.findall(text or "")
