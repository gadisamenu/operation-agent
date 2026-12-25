"""Pilot delivery agent: turns a team's yes into one pilot order, and follows its status.

The order carries the Factory contract v1 fields. Its order_id is derived from
the prospect and the product, and saved before the call (interim scenario "One
pilot, two orders"): however often the call is retried or the process restarts,
the delivery service sees the same order_id and takes the order in once.
"""
import hashlib

from .base import Agent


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
        self.e.checkpoint(task["task_id"], "order_drafted", order)
        self.log(task, "draft:pilot_order", f"order_id {oid} saved before any call")
        p0 = (product.get("prices") or [{}])[0]
        self.e.enqueue(task, "pilot_order", pid, {
            "subject": f"Pilot order for {prospect.get('company')}",
            "body": f"Start one pilot of {product['name']} for {prospect.get('company')} at "
                    f"{p0.get('currency', 'USD')} {p0.get('amount')} {p0.get('unit', '')}.",
            "order": order, "product": product["id"], "product_version": product["_version"]})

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
