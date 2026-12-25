"""A fake Sim Hours world door: a tiny MCP server over HTTP on localhost, for tests only."""
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

TOOLS = ["send_mail", "request_approval", "free_slots", "book_call", "submit_order", "order_status"]


class World:
    def __init__(self, tools=None, alias=None, people=None):
        """tools: tools/list entries (default: our own names, no schemas); alias: world name -> our name."""
        self.calls, self.keys, self.fail_next = [], {}, 0
        self.tools = tools or [{"name": t, "inputSchema": {"type": "object"}} for t in TOOLS]
        self.alias, self.people = alias or {}, people or []

    def call(self, name, a):
        name = self.alias.get(name, name)
        if name == "list_prospects":
            return {"ok": True, "data": {"people": self.people}, "error": None}
        if name == "send_mail":  # a market-shaped door: map its field names back to ours for the asserts
            a = {"to": a.get("to", a.get("recipient")), "body": a.get("body", a.get("text")), **a}
        if self.fail_next:
            self.fail_next -= 1
            return {"ok": False, "data": None, "error": {"code": "unavailable", "message": "scripted outage"}}
        key = a.get("idempotency_key") or a.get("order_id")
        if key and (name, key) in self.keys:
            return {"ok": True, "data": self.keys[(name, key)], "error": None}
        self.calls.append((name, a))
        out = {"send_mail": {"message_id": f"m{len(self.calls)}"}, "request_approval": {"approval_id": f"a{len(self.calls)}"},
               "free_slots": {"slots": ["Tue 10:00", "Wed 11:00"]}, "book_call": {"booking_id": f"b{len(self.calls)}"},
               "submit_order": {"accepted": True, "order_id": a.get("order_id")}, "order_status": {"state": "queued"}}[name]
        if key:
            self.keys[(name, key)] = out
        return {"ok": True, "data": out, "error": None}


def serve(world):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers["content-length"])))
            if "id" not in body:
                self.send_response(202)
                self.end_headers()
                return
            m = body["method"]
            if m == "initialize":
                res = {"protocolVersion": "2025-03-26", "capabilities": {}, "serverInfo": {"name": "fake-world", "version": "0"}}
            elif m == "tools/list":
                res = {"tools": world.tools}
            else:
                v = world.call(body["params"]["name"], body["params"].get("arguments") or {})
                res = {"content": [{"type": "text", "text": json.dumps(v)}], "isError": False}
            out = json.dumps({"jsonrpc": "2.0", "id": body["id"], "result": res}).encode()
            self.send_response(200)
            self.send_header("content-type", "application/json")
            self.send_header("mcp-session-id", "s1")
            self.send_header("content-length", str(len(out)))
            self.end_headers()
            self.wfile.write(out)

    srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_port}/mcp"
