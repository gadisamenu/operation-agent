"""A fake of the Sim Hours market world (real tool names and schemas, from the practice fixture), for tests only."""
import json
import pathlib

FX = json.loads((pathlib.Path(__file__).parent / "fixtures" / "practice_market.json").read_text())


class Market:
    def __init__(self, pages=None, calendar_down=0):
        self.calls, self.keys, self.pages = [], {}, dict(FX["pages"], **(pages or {}))
        self.tools, self.alias, self.people = FX["tools"], {}, []
        self.calendar_down, self.approvals, self.asked = calendar_down, {}, []

    def call(self, name, a):
        ok = lambda resp: {"status": "ok", "replayed": False, "response": resp, "tool": name}
        if name in ("view", "world_channel_list"):
            return FX[name]
        if name in ("crm_list_leads", "policy_list"):
            return FX[name]
        if name == "policy_read":
            return ok({"page": {"text": self.pages[a["page_id"]]}})
        if name == "ask_person":
            self.asked.append(a)
            return {"answer": f"{a['persona_id']}: no extra rule beyond the brief."}
        if name == "teamchat_get_approval":
            return ok({"approval": {"approval_id": a["approval_id"], "status": self.approvals.get(a["approval_id"], "pending")}})
        if name.startswith("calendar_") and self.calendar_down:
            self.calendar_down -= 1
            return {"ok": False, "data": None, "error": {"code": "unavailable", "message": "calendar outage"}}
        if name == "calendar_list_slots":
            return FX["calendar_list_slots"]
        k = a.get("idempotency_key")
        if k and (name, k) in self.keys:
            return self.keys[(name, k)]
        self.calls.append((name, a))
        resp = {"teamchat_request_approval": {"approval_id": f"apr-{len(self.calls)}"},
                "world_channel_send": {"message_id": f"m{len(self.calls)}"}}.get(name, {"done": True})
        out = ok(resp)
        if k:
            self.keys[(name, k)] = out
        return out

    def sent(self, name):
        return [a for n, a in self.calls if n == name]
