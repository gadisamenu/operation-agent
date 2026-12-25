"""Lead agent: turns each event into tasks for one specialist and keeps the goal in view.

Routing is code, not a model call: it is the same every time, costs nothing and
cannot be talked into anything by a prospect's text. The specialists hold the
judgement that needs a model.
"""
from .base import Agent

ROUTES = {
    "prospect.new": "research",
    "mail.reply": "conversation",
    "approval.decided": None,  # handled by the engine: it changes an outbox row
    "order.status": "pilot",
    "tick": None,              # the engine's scheduler finds follow-ups due
    "owner.change": None,      # the engine writes a new registry version
}


class LeadAgent(Agent):
    id = "lead"

    def route(self, event):
        kind, data = event["kind"], event.get("data", {})
        agent = ROUTES.get(kind, "conversation" if data.get("text") else None)
        if not agent:
            return []
        pid = data.get("prospect")
        task = {"event_id": event["event_id"], "agent": agent, "prospect": pid, "payload": data,
                "trigger": f"{kind}:{event['event_id']}"}
        self.log(task, f"route->{agent}", f"event {kind} for {pid or '-'}")
        return [task]

    def goal(self):
        o = self.r.get("owner") or {}
        g = o.get("goal", {})
        booked = self.s.one("SELECT COUNT(*) n FROM pipeline WHERE stage IN ('call_booked','pilot_ordered')")["n"]
        return {"goal": g.get("text"), "measure": g.get("measure"), "target": g.get("target"), "value": booked}
