"""`Services` over the Sim Hours market's MCP doors.

At start_session Sim Hours hands us the world's doors (MCP addresses and tokens)
for mail, the pipeline record, the calendar, the owner's approval queue and the
delivery service. Their exact tool names are read from each door's tools/list
and matched to our calls by the table below; config/world_tools.json can pin a
name when the guess is wrong. Every door's tool list is written to the traces at
session start, so a mismatch shows at once.
"""
import json
import pathlib
import re

from . import trace
from .mcp_client import McpClient, McpError
from .services import Services, TransientError

CANDIDATES = {
    "send_mail": ["send_mail", "mail_send", "send_email", "email_send", "send_message", "send"],
    "request_approval": ["request_approval", "approval_request", "submit_for_approval", "approvals_submit", "ask_owner_approval"],
    "free_slots": ["free_slots", "calendar_free_slots", "list_slots", "availability", "calendar_availability"],
    "book_call": ["book_call", "calendar_book", "book_slot", "create_booking", "book"],
    "pipeline_update": ["pipeline_update", "update_pipeline", "set_stage", "pipeline_set", "record_update", "update_prospect"],
    "submit_order": ["submit_order"],
    "order_status": ["order_status"],
    "handoff": ["handoff", "hand_off", "handoff_to_owner", "escalate_to_owner", "notify_owner", "owner_message"],
    "ask_person": ["ask_person", "ask", "ask_owner", "message_owner_people"],
    "list_prospects": ["list_prospects", "list_people", "list_contacts", "directory", "list_companies", "search_people",
                       "people_list", "contacts_list", "prospects_list", "market_directory"],
    "read_inbox": ["read_inbox", "inbox", "list_messages", "mail_inbox", "list_mail", "inbox_list", "fetch_mail"],
}
# loose matching: words that must appear in a tool name, in order of preference
WORDS = {
    "send_mail": [("send",), ("mail",), ("email",), ("reply",)],
    "request_approval": [("approval",), ("approve",), ("owner", "request")],
    "free_slots": [("slot",), ("availab",), ("free",)],
    "book_call": [("book",), ("schedule", "call"), ("event", "create")],
    "pipeline_update": [("pipeline",), ("crm",), ("deal",), ("record", "update"), ("stage",)],
    "submit_order": [("submit", "order"), ("order", "create")],
    "order_status": [("order", "status"), ("order", "get")],
    "handoff": [("handoff",), ("hand_off",), ("escalat",)],
    "ask_person": [("ask",), ("question",)],
    "list_prospects": [("list", "people"), ("list", "contact"), ("list", "prospect"), ("list", "compan"), ("directory",), ("search", "people")],
    "read_inbox": [("inbox",), ("list", "message"), ("read", "mail")],
}
# our argument -> names a world tool may use for it
SYN = {
    "to": ["to", "recipient", "email", "address", "person_id", "prospect_id", "contact_id"],
    "subject": ["subject", "title"],
    "body": ["body", "text", "message", "content"],
    "idempotency_key": ["idempotency_key", "key", "request_id", "client_ref", "dedupe_key"],
    "kind": ["kind", "type", "action", "category"],
    "summary": ["summary", "title", "subject", "question"],
    "detail": ["detail", "details", "body", "description", "text", "context"],
    "prospect": ["prospect", "prospect_id", "person_id", "contact_id", "person", "contact", "attendee", "with", "email"],
    "slot": ["slot", "slot_id", "start", "start_at", "time", "when", "datetime"],
    "stage": ["stage", "status", "state"],
    "reason": ["reason", "note", "notes", "why", "comment"],
    "order_id": ["order_id", "id"],
    "question": ["question", "text", "message", "body"],
    "person": ["person", "person_id", "to", "who", "contact_id"],
}
PINS = pathlib.Path(__file__).resolve().parent.parent / "config" / "world_tools.json"


def _norm(n):
    return re.sub(r"[^a-z0-9]+", "_", n.lower())


def _match(ours, cands, tools, taken):
    by = {_norm(t): t for t in tools}
    for c in cands:  # exact first, then the name's last part (mail.send -> send)
        if c in by:
            return by[c]
    for c in cands:
        for n, t in by.items():
            if n.endswith("_" + c) or n.split("_", 1)[-1] == c:
                return t
    for words in WORDS.get(ours, []):
        for n, t in by.items():
            if t not in taken and all(w in n for w in words):
                return t
    return None


def fit_args(args, schema):
    """Rename our arguments to the names the world tool declares; keep ours when it declares none."""
    props = (schema or {}).get("properties") or {}
    if not props:
        return args
    out = {}
    for k, v in args.items():
        if k in props:
            out[k] = v
            continue
        for alt in SYN.get(k, []):
            if alt in props and alt not in out and alt not in args:
                out[alt] = v
                break
    for req in (schema or {}).get("required", []):  # a required field we could not fill is left for the error to name
        if req not in out and req in args:
            out[req] = args[req]
    if (schema or {}).get("additionalProperties") is not False:
        for k, v in args.items():
            if k not in out and not any(alt in out for alt in SYN.get(k, [])):
                out[k] = v
    return out


def _ref(r, *keys):
    if isinstance(r, dict):
        for k in keys:
            if r.get(k):
                return r[k]
        return None
    return r


class WorldServices(Services):
    def __init__(self, store, doors, save_dir=None):
        """doors: {name: {"url": ..., "token": ...}} as start_session gave them."""
        self.s = store
        self.clients, self.tool_at = {}, {}
        pins = json.loads(PINS.read_text()) if PINS.exists() else {}
        found, self.schemas = {}, {}
        for name, d in (doors or {}).items():
            url, token = d.get("url") or d.get("mcp_url"), d.get("token") or d.get("bearer")
            if not url:
                continue
            c = McpClient(url, token, timeout_s=12, name=f"operator-agent:{name}")
            self.clients[name] = c
            try:
                tools = c.tools()
                found[name] = [t["name"] for t in tools]
                for t in tools:
                    self.schemas[(name, t["name"])] = t.get("inputSchema") or {}
                if save_dir:  # the full list, with schemas, so a mismatch can be pinned after the run
                    (pathlib.Path(save_dir) / f"world_tools_{name}.json").write_text(json.dumps(tools, indent=1))
            except McpError as e:
                found[name] = f"tools/list failed: {e}"
        trace.record(store, "start_session", "world", "doors_discovered", json.dumps(found)[:3000])
        for ours, cands in CANDIDATES.items():
            if ours in pins:
                self.tool_at[ours] = tuple(pins[ours])
                continue
            for door, tools in found.items():
                if isinstance(tools, list):
                    hit = _match(ours, cands, tools, set(t for _, t in self.tool_at.values()))
                    if hit:
                        self.tool_at[ours] = (door, hit)
                        break
        trace.record(store, "start_session", "world", "tool_map", json.dumps(self.tool_at))

    def has(self, ours):
        return ours in self.tool_at

    def _call(self, ours, args):
        if ours not in self.tool_at:
            raise RuntimeError(f"no world tool found for {ours}; pin one in config/world_tools.json")
        door, tool = self.tool_at[ours]
        args = fit_args(args, self.schemas.get((door, tool)))
        try:
            return self.clients[door].call(tool, args)
        except McpError as e:
            if e.transient:
                raise TransientError(str(e))
            raise

    def send_mail(self, to, subject, body, key, prospect=None, **kw):
        r = self._call("send_mail", {"to": to, "subject": subject, "body": body, "idempotency_key": key})
        return _ref(r, "message_id", "id")

    def request_approval(self, kind, summary, payload, key):
        r = self._call("request_approval", {"kind": kind, "summary": summary, "detail": payload.get("body", ""),
                                            "idempotency_key": key})
        return _ref(r, "approval_id", "id")

    def free_slots(self):
        r = self._call("free_slots", {})
        slots = (r or {}).get("slots", r) if isinstance(r, dict) else r
        return [s if isinstance(s, str) else (s.get("start") or s.get("slot") or json.dumps(s)) for s in (slots or [])]

    def book_call(self, prospect, slot, key):
        r = self._call("book_call", {"prospect": prospect, "slot": slot, "idempotency_key": key})
        return _ref(r, "booking_id", "id")

    def pipeline_update(self, prospect, stage, reason, key):
        if "pipeline_update" in self.tool_at:
            self._call("pipeline_update", {"prospect": prospect, "stage": stage, "reason": reason, "idempotency_key": key})

    def submit_order(self, order, key):
        r = self._call("submit_order", order)
        return order["order_id"] if not isinstance(r, dict) else (r.get("order_id") or order["order_id"])

    def order_status(self, order_id):
        return self._call("order_status", {"order_id": order_id})

    def handoff(self, prospect, reason, key):
        if "handoff" in self.tool_at:
            return self._call("handoff", {"prospect": prospect, "reason": reason, "idempotency_key": key})
        return self.request_approval("handoff", f"Hand-off: {prospect}", {"body": reason}, key)

    def list_prospects(self):
        """People the market lists, when it has a directory tool; [] when it has none."""
        if not self.has("list_prospects"):
            return []
        r = self._call("list_prospects", {})
        if isinstance(r, dict):
            r = next((v for v in r.values() if isinstance(v, list)), [])
        return [x for x in (r or []) if isinstance(x, dict)]

    def read_inbox(self):
        if not self.has("read_inbox"):
            return []
        r = self._call("read_inbox", {})
        if isinstance(r, dict):
            r = next((v for v in r.values() if isinstance(v, list)), [])
        return [x for x in (r or []) if isinstance(x, dict)]

    def ask_person(self, person, question, key):
        return self._call("ask_person", {"person": person, "question": question, "idempotency_key": key})
