"""The services the agents work through: mail, pipeline, calendar, approvals, delivery.

`Services` is the interface. `LocalMarket` is the sandbox for our own sales week
(market/), and `WorldServices` (opagent/world.py) is the same interface over the
Sim Hours market's MCP doors. Every call that changes something carries an
idempotency key; a service that sees a key again returns the first answer.
"""


class TransientError(Exception):
    """The service failed for a while; the same call with the same key may be tried again."""


class Services:
    def send_mail(self, to, subject, body, key, prospect=None, **kw): raise NotImplementedError
    def request_approval(self, kind, summary, payload, key): raise NotImplementedError
    def free_slots(self): raise NotImplementedError
    def book_call(self, prospect, slot, key): raise NotImplementedError
    def pipeline_update(self, prospect, stage, reason, key): raise NotImplementedError
    def submit_order(self, order, key): raise NotImplementedError
    def order_status(self, order_id): raise NotImplementedError
    def handoff(self, prospect, reason, key): raise NotImplementedError
