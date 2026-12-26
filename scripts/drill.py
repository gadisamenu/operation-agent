"""A short recorded drill for three things the sales week never needed: the kill switch, a restart while it is on, and forgetting.

    python3 scripts/drill.py

It uses the real engine and our own market with templates only (no model, USD 0), and writes traces/drill.jsonl and results/drill.json.
Rows whose agent is `runner` are written by this script: they say what it did or counted. All other rows are written by the system.
"""
import json
import os
import pathlib
import subprocess
import sys
import tempfile

os.environ["OPENROUTER_API_KEY"] = ""
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from market.sim import HOUR  # noqa: E402
from opagent import trace  # noqa: E402
from opagent.store import Store  # noqa: E402
from run_week import PRIVATE, build  # noqa: E402

checks = []


def main():
    db = pathlib.Path(tempfile.mkdtemp(prefix="drill-")) / "operator.db"
    store = Store(db)
    eng, market = build(store)
    mails = lambda: len(market.report()["mail"])

    def say(action, reason):
        trace.record(store, "drill", "runner", action, reason)

    def check(what, seen, want):
        checks.append({"check": what, "seen": seen, "expected": want, "ok": seen == want})
        say("checked", f"{what}: {seen}, expected {want}")

    def event(hour, eid, kind, data):
        store.advance(hour * HOUR)
        eng.deliver({"event_id": eid, "kind": kind, "virtual_ms": hour * HOUR, "data": data})
        eng.process()

    def arrive(hour, pid):
        p = {k: v for k, v in market.people[pid].items() if k not in PRIVATE}
        event(hour, f"prospect:{pid}", "prospect.new", {**p, "prospect": pid, "source": "market/people.json"})

    def reply(hour, eid, pid, text):
        event(hour, eid, "mail.reply", {"prospect": pid, "text": text})

    waiting = lambda: store.one("SELECT COUNT(*) n FROM outbox WHERE status IN ('ready','approved','sending') AND kind != 'handoff'")["n"]

    arrive(1, "priya")
    check("emails before the stop", mails(), 1)
    eng.stop("drill: the owner pressed stop")
    arrive(2, "marcus")
    reply(3, "drill-reply-1", "priya", "What has the harness delivered so far?")
    check("emails while stopped", mails(), 1)
    held = waiting()
    say("held", f"{held} messages wait in the outbox")
    eng, market = build(store)  # a new process while stopped
    say("restarted", "new engine built from the store while stopped")
    eng.process()
    check("emails after a restart while still stopped", mails(), 1)
    check("messages still waiting after the restart", waiting(), held)
    eng.resume("drill: the owner released it")
    eng.process()
    check("emails after the release", mails(), 1 + held)
    eng.process()
    check("emails after one more pass", mails(), 1 + held)

    scope = "work:priya"
    eng.memory.remember(scope, "start_proposal", "week-3", source="drill: the owner's people proposed another start week")
    before = [r["key"] for r in eng.memory.recall(scope)]
    reply(6, "drill-reply-2", "priya", "Yes, that works for us.")
    after = [r["key"] for r in eng.memory.recall(scope)]
    check("the start proposal is read before the client agrees", "start_proposal" in before, True)
    check("the start proposal is read afterwards", "start_proposal" in after, False)
    row = store.one("SELECT * FROM memory WHERE scope=? AND key='start_proposal'", scope)
    n = trace.export_jsonl(store, ROOT / "traces" / "drill.jsonl")
    rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    (ROOT / "results" / "drill.json").write_text(json.dumps(
        {"commit": rev, "model": None, "checks": checks, "forgotten_row": row, "traces": n}, indent=1, ensure_ascii=False) + "\n")
    for c in checks:
        print("ok  " if c["ok"] else "FAIL", c["check"], c["seen"])
    sys.exit(0 if all(c["ok"] for c in checks) else 1)


if __name__ == "__main__":
    main()
