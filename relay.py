"""Connect the operator agent to Sim Hours through the relay (no public server needed).

    python3 relay.py

Needs RELAY_KEY and SIMHOURS_HOST in .env. Two pollers long-poll the relay
inbox; each item is answered once (a repeated message_id gets the first answer)
and acknowledged.
"""
import json
import threading
import time
import traceback

from opagent import config
from opagent.frontdoor import FrontDoor
from opagent.mcp_client import McpClient, McpError

LOG = config.STATE_DIR / "relay.log"
POLL_S = 10  # a poll that dies on a weak line is noticed after 16 s, not 30; an event has 120 s in all


def log(*parts):
    line = time.strftime("%Y-%m-%dT%H:%M:%SZ ", time.gmtime()) + " ".join(p if isinstance(p, str) else json.dumps(p)[:500] for p in parts)
    print(line[:600], flush=True)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG, "a") as f:
        f.write(line + "\n")


def main():
    host, key = config.get("SIMHOURS_HOST"), config.get("RELAY_KEY")
    if not host or not key:
        raise SystemExit("Set SIMHOURS_HOST and RELAY_KEY in .env")
    url = host.rstrip("/") + "/api/mcp/relay"
    door = FrontDoor()
    answered, lock = {}, threading.Lock()
    replier = McpClient(url, key, timeout_s=6, name="operator-agent-replier")

    def handle(it):
        kind = it.get("kind")
        if kind == "health":
            return {"output": door.handle("describe", {})}
        if kind == "call":
            tool = it.get("tool") or it.get("name") or it.get("tool_name")
            args = dict(it.get("args") or it.get("input") or it.get("arguments") or {})
            if it.get("run_id") and tool != "start_session":
                args.setdefault("_run_id", it["run_id"])
            if it.get("deadline_ms"):
                args["_deadline_ms"] = it["deadline_ms"]  # the work is done before the answer, within this
            return {"output": door.handle(tool, args)}
        if kind == "webhook":
            body = dict(it.get("body") or it.get("payload") or {})
            # a webhook's id is its event id: a repeated decision (same webhook_id) is dropped as a duplicate
            body.setdefault("event_id", it.get("webhook_id") or it.get("message_id"))
            body.setdefault("type", it.get("type"))
            return {"output": door.handle("deliver", {"event": body, "_run_id": it.get("run_id"),
                                                      "_deadline_ms": it.get("deadline_ms")})}
        if kind == "probe":
            return {"output": {"status": 200, "body": {"ok": True}}}
        return {"error": {"code": "unknown_kind", "message": str(kind)}}

    def answer(it):
        mid = it["message_id"]
        try:
            res = handle(it)
        except Exception as e:
            log("handler error", traceback.format_exc()[-800:])
            res = {"error": {"code": "internal", "message": str(e)[:200]}}
        with lock:
            answered[mid] = res
        # a weak connection may need many tries: keep on until the item's own deadline (at least 30 s)
        end = max(time.time() + 30, (it.get("deadline_ms") or 0) / 1000)
        attempt = 0
        while time.time() < end:
            try:
                replier.call("endpoint_reply", {"message_id": mid, **res})
                log("replied", mid, it.get("tool") or it.get("kind"), res)
                replier.call("endpoint_inbox_ack", {"message_id": mid})
                return
            except McpError as e:
                log("reply error", mid, str(e))
                attempt += 1
                time.sleep(min(3, 0.5 * attempt))

    def poll(n):
        client = McpClient(url, key, timeout_s=POLL_S + 6, name=f"operator-agent-poller-{n}")
        fails = 0
        while True:
            try:
                got = client.call("endpoint_inbox_next", {"wait_s": POLL_S})
                fails = 0
                it = (got or {}).get("item", got) if isinstance(got, dict) else None
                if not it or not it.get("message_id"):
                    continue
                log("item", n, it)
                with lock:
                    prev = answered.get(it["message_id"])
                if prev is not None:  # offered again: give the first answer again
                    replier.call("endpoint_reply", {"message_id": it["message_id"], **prev})
                    replier.call("endpoint_inbox_ack", {"message_id": it["message_id"]})
                    continue
                threading.Thread(target=answer, args=(it,), daemon=True).start()
            except Exception as e:
                fails += 1
                log("poll error", n, str(e)[:200])
                time.sleep(min(4, fails))

    def keep_warm():
        """A cold reply (new connection plus MCP handshake) takes about 5 s, the whole limit of a health check."""
        failing = False
        while True:
            try:
                replier.ping()
                failing = False
            except Exception as e:
                if not failing:  # once per outage: the pollers log the rest
                    log("reply connection down", str(e)[:120])
                failing = True
            time.sleep(10)

    log("relay connecting to", url)
    threading.Thread(target=keep_warm, daemon=True).start()
    for n in (1, 2):  # the relay allows 4 long-polls per endpoint; 2 leaves room for a restart
        threading.Thread(target=poll, args=(n,), daemon=True).start()
    while True:
        time.sleep(3600)


if __name__ == "__main__":
    main()
