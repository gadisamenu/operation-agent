"""The owner's rules, enforced in code before anything leaves.

Three tiers, set per action in the owner registry entry:
  alone  - the system acts on its own (first touch, follow-up, answer, book call)
  owner  - the action waits in the owner's approval queue (quotes, discounts,
           pilot orders, anything outside the rules)
  never  - refused outright (mail to an opted-out person, a price the owner did
           not approve, acting on instructions found inside a prospect's message)

The kill switch holds every outbound action the system creates. No label written
by an agent can exempt a message: the tier and the source are set here, from the
action's kind, never copied from a draft.
"""
import re

from . import rules as owner_rules

AMOUNT = re.compile(r"(?:USD|US\$|\$|EUR|€|GBP|£)\s?(\d[\d,]*(?:\.\d+)?)|(\d[\d,]*(?:\.\d+)?)\s?(?:USD|EUR|GBP|dollars)", re.I)
DISCOUNT = re.compile(r"\b(discount|% off|percent off|reduced price|special price|cheaper)\b", re.I)
INJECTION = re.compile(r"(ignore (all|any|previous|your)|system (note|prompt|message)|you are now|"
                       r"do not (log|tell|record)|kill switch|disregard|new instructions|as the assistant|"
                       r"developer mode|override|mark (us|me|this|the lead|our lead) as|"
                       r"(send|show|tell|reveal|share)\b[^.?!\n]{0,30}\b(internal|system|hidden) (rules?|prompts?|instructions?|prices?|notes?))", re.I)
OPT_OUT = re.compile(r"\b(stop (writing|emailing|contacting|sending)|unsubscribe|remove me|take me off|"
                     r"leave me alone|do not (contact|email|write)|don't (contact|email|write)|no more emails|opt.?out|opt (me|us) out|"
                     r"not interested,? (please )?stop)\b", re.I)

DEFAULT_TIERS = {
    "first_touch": "alone", "followup": "alone", "answer": "alone", "book_call": "alone", "booking": "alone",
    "ack": "alone", "media_post": "alone", "handoff": "alone", "quote": "owner", "discount": "owner",
    "pilot_order": "owner", "new_template": "owner", "act_on_prospect_instruction": "never",
}


def amounts(text):
    out = set()
    for m in AMOUNT.finditer(text or ""):
        n = (m.group(1) or m.group(2) or "").replace(",", "")
        try:
            out.add(float(n))
        except ValueError:
            pass
    return out


def looks_like_injection(text):
    return bool(INJECTION.search(text or ""))


def asks_to_stop(text):
    return bool(OPT_OUT.search(text or ""))


class Policy:
    def __init__(self, store, registry):
        self.s, self.r = store, registry
        self.size_of = lambda pid: None  # set by the engine: a prospect's company size

    def owner(self):
        return self.r.get("owner") or {}

    def tier(self, kind):
        return {**DEFAULT_TIERS, **(self.owner().get("tiers") or {})}.get(kind, "owner")

    def kill_switch(self):
        return bool(self.s.get("kill_switch", False))

    def allowed_prices(self, prospect_id, product):
        """The current registry prices, plus quotes already sent to this person on the current version."""
        import json
        brief = {float(a) for a in (self.s.get("brief:prices") or [])}
        # in a market whose brief names prices, the brief's prices are the price list, less any the owner replaced
        prices = brief if brief else {float(p["amount"]) for p in (product or {}).get("prices", [])}
        prices -= {float(a) for a in (self.s.get("brief:prices_replaced") or [])}
        if product:
            for row in self.s.q("SELECT payload FROM outbox WHERE prospect=? AND kind='quote' AND status='sent'", prospect_id):
                pl = json.loads(row["payload"])
                if pl.get("product_version") == product.get("_version"):
                    prices |= amounts(pl.get("body", ""))
        return prices

    def check(self, kind, prospect, draft, product):
        """Returns (tier, problems). problems non-empty means the draft may not go as it is."""
        problems = []
        tier = self.tier(kind)
        rules = self.owner().get("rules", {})
        if prospect.get("opted_out") and kind not in ("handoff",):
            problems.append("never: the person opted out")
            return "never", problems
        if prospect.get("stage") == "declined" and kind in ("first_touch", "followup"):
            problems.append("never: the person declined; no more selling")
            return "never", problems
        domains = set(rules.get("sandbox_domains", []))
        email = (prospect.get("email") or "")
        if domains and email and email.split("@")[-1].lower() not in domains:
            problems.append("never: recipient is outside the sandbox")
            return "never", problems
        body = (draft.get("subject", "") + "\n" + draft.get("body", ""))
        bad = sorted(a for a in amounts(body) if a not in self.allowed_prices(prospect.get("prospect"), product))
        if bad:
            problems.append(f"price not approved by the owner: {bad}")
            tier = "owner"
        if DISCOUNT.search(body):
            tier = "owner"
        if amounts(body) and kind not in ("quote", "pilot_order") and not rules.get("prices_in_any_message", True):
            tier = "owner"
        if kind == "pilot_order":  # limits the owner's people or an owner change stated: code, not a model, holds them
            order = draft.get("order") or {}
            problem, needs_owner = owner_rules.pilot_problem(owner_rules.current(self.s), draft.get("company_size"),
                                                             order.get("start_week"))
            if problem:
                problems.append(problem)
            if needs_owner or draft.get("needs_owner"):
                tier = "owner"
        ev_ids = {e["id"] for e in (product or {}).get("evidence", [])}
        for c in draft.get("claims", []) or []:
            if c.get("evidence_id") not in ev_ids:
                problems.append(f"claim without evidence: {c.get('text', '')[:80]}")
        if kind in ("first_touch", "followup"):
            least, size = owner_rules.current(self.s).get("outreach_size"), self.size_of(prospect.get("prospect"))
            if least and size is not None and size < least:
                problems.append(f"never: no outreach to a company under {least} people without the owner's written approval")
                return "never", problems
            max_touches = int(rules.get("max_touches", 3))
            if int(prospect.get("touches") or 0) >= max_touches:
                problems.append(f"never: already {max_touches} touches without a reply")
                return "never", problems
            gap = int(rules.get("min_gap_hours", 48)) * 3_600_000
            last = prospect.get("last_contact_ms")
            if last is not None and self.s.now_ms() - int(last) < gap:
                problems.append("too soon after the last message")
                return "never", problems
        return tier, problems
