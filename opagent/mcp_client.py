"""A small MCP Streamable HTTP client (JSON-RPC over POST; JSON or SSE answers).

Used twice: to talk to Sim Hours' relay (our front door's inbox) and to call the
market world's service doors during a session.
"""
import json
import threading
import time

import requests


IDLE_S = 20  # an idle connection may be dead without a sign (final run 1: a stop was answered 19 s late on one)


class McpError(Exception):
    def __init__(self, msg, transient=False, payload=None):
        super().__init__(msg)
        self.transient, self.payload = transient, payload


class McpClient:
    def __init__(self, url, token=None, timeout_s=30, name="operator-agent"):
        self.url, self.token, self.timeout_s, self.name = url, token, timeout_s, name
        self.sid, self.ready, self._id = None, False, 0
        self.lock = threading.Lock()
        self.http, self.used = requests.Session(), time.time()

    def _next(self):
        with self.lock:
            self._id += 1
            return self._id

    def _post(self, body, timeout_s=None):
        h = {"content-type": "application/json", "accept": "application/json, text/event-stream",
             "mcp-protocol-version": "2025-03-26"}
        if self.token:
            h["authorization"] = f"Bearer {self.token}"
        if self.sid:
            h["mcp-session-id"] = self.sid
        if time.time() - self.used > IDLE_S:
            self.http = requests.Session()  # a fresh connection; calls in flight keep the old one
        self.used = time.time()
        try:
            r = self.http.post(self.url, json=body, headers=h, timeout=(5, timeout_s or self.timeout_s))
            self.used = time.time()
        except requests.RequestException as e:
            self.reset()
            raise McpError(str(e), transient=True)
        if r.headers.get("mcp-session-id"):
            self.sid = r.headers["mcp-session-id"]
        if r.status_code >= 400:
            transient = r.status_code >= 500 or r.status_code in (404, 429)
            if transient:
                self.reset()
            raise McpError(f"HTTP {r.status_code} {r.text[:300]}", transient=transient)
        text = r.text.strip()
        if not text:
            return None
        if "text/event-stream" in r.headers.get("content-type", ""):
            datas = [ln[5:].strip() for ln in text.splitlines() if ln.startswith("data:") and ln[5:].strip()]
            msgs = [json.loads(d) for d in datas]
            msg = next((m for m in msgs if m.get("id") == body.get("id")), msgs[-1] if msgs else {})
        else:
            msg = json.loads(text)
        if msg.get("error"):
            e = msg["error"]
            raise McpError(f"rpc {e.get('code')}: {e.get('message')}", transient=e.get("code") in (0, -32603))
        return msg.get("result")

    def reset(self):
        self.sid, self.ready = None, False

    def init(self):
        if self.ready:
            return
        self._post({"jsonrpc": "2.0", "id": self._next(), "method": "initialize",
                    "params": {"protocolVersion": "2025-03-26", "capabilities": {},
                               "clientInfo": {"name": self.name, "version": "1.0.0"}}})
        try:
            self._post({"jsonrpc": "2.0", "method": "notifications/initialized"})
        except McpError:
            pass
        self.ready = True

    def ping(self):
        """Open the connection and the MCP session if needed, and keep both in use."""
        self.init()
        try:
            self._post({"jsonrpc": "2.0", "id": self._next(), "method": "ping"})
        except McpError as e:
            if e.transient:
                raise

    def tools(self):
        self.init()
        return (self._post({"jsonrpc": "2.0", "id": self._next(), "method": "tools/list"}) or {}).get("tools", [])

    def call(self, name, args=None, timeout_s=None):
        self.init()
        res = self._post({"jsonrpc": "2.0", "id": self._next(), "method": "tools/call",
                          "params": {"name": name, "arguments": args or {}}}, timeout_s) or {}
        v = res.get("structuredContent")
        if v is None:
            t = "".join(c.get("text", "") for c in res.get("content", []) if isinstance(c, dict))
            try:
                v = json.loads(t)
            except ValueError:
                v = t
        if res.get("isError"):
            raise McpError(json.dumps(v)[:400] if not isinstance(v, str) else v[:400], payload=v)
        if isinstance(v, dict) and {"ok", "data", "error"} <= set(v):
            if not v["ok"]:
                err = v.get("error") or {}
                code = err.get("code") if isinstance(err, dict) else str(err)
                raise McpError(f"{code}: {err.get('message') if isinstance(err, dict) else err}",
                               transient=code in ("unavailable", "timeout", "rate_limited", "service_unavailable"), payload=err)
            v = v["data"]
        return v
