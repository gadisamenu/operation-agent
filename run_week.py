"""Run the sales week against the sandbox market (market/), test mode only.

    python3 run_week.py --fresh        # start over
    python3 run_week.py                # resume where the last run stopped

It writes traces/sales-week.jsonl, memory/week-<n>.json at the end of each
simulated week, and results/sales-week.json for RESULTS.md.
"""
import argparse
import json
import pathlib
import shutil
import subprocess

from opagent import config, forecast, trace
from opagent.engine import Engine
from opagent.store import Store
from market.sim import HOUR, LocalMarket

ROOT = pathlib.Path(__file__).resolve().parent
PRIVATE = {"script", "persona", "objections", "tells_only_if_asked", "behaviour", "asked_to_stop"}  # the market's side: never given to the agent


class SimulatedCrash(Exception):
    pass


def build(store):
    market = LocalMarket(store)
    eng = Engine(store, market)
    eng.registry.seed_from_files()
    return eng, market


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fresh", action="store_true")
    ap.add_argument("--state", default=str(config.STATE_DIR / "sales-week"))
    ap.add_argument("--hours", type=int, default=None, help="stop after this many simulated hours")
    a = ap.parse_args()
    sdir = pathlib.Path(a.state)
    if a.fresh and sdir.exists():
        shutil.rmtree(sdir)
    store = Store(sdir / "operator.db")
    eng, market = build(store)
    sc = market.script
    people = market.people
    total_h = a.hours if a.hours is not None else sc["weeks"] * 7 * 24
    start_h = store.get("runner:hour", -1) + 1
    weekly = store.get("runner:weekly") or []
    for hr in range(start_h, total_h + 1):
        now = hr * HOUR
        store.advance(now)
        if hr == 0:
            forecast.predict(eng, 1)
        for arr in sc["prospects_arrive"]:
            if arr["at_h"] == hr:
                p = {k: v for k, v in people[arr["id"]].items() if k not in PRIVATE}
                eng.deliver({"event_id": f"prospect:{p['id']}", "kind": "prospect.new", "virtual_ms": now,
                             "data": {**p, "prospect": p["id"], "source": "market/people.json"}})
        pc = sc.get("price_change")
        if pc and pc["at_h"] == hr:
            eng.deliver({"event_id": f"owner-change:{hr}", "kind": "owner.change", "virtual_ms": now,
                         "data": {"target_kind": "product", "id": pc["product"], "changes": pc["changes"]}})
        for ev in market.due(now):
            eng.deliver(ev)
        if hr % sc["tick_h"] == 0:
            eng.deliver({"event_id": f"tick:{hr}", "kind": "tick", "virtual_ms": now, "data": {}})
        if hr >= sc.get("restart_at_h", 10**9) and not store.get("runner:restart_done"):
            def crash(row):
                store.set("runner:restart_done", {"hour": hr, "msg_id": row["msg_id"], "kind": row["kind"]})
                raise SimulatedCrash(f"crash after sending {row['msg_id']}, before recording it")
            eng.crash_hook = crash
        try:
            eng.process()
        except SimulatedCrash as e:
            trace.record(store, f"restart:{hr}", "runner", "process_crashed", str(e))
            eng, market = build(store)  # a new process: nothing in memory, everything from the store
            trace.record(store, f"restart:{hr}", "runner", "process_restarted", "resuming from the store")
            eng.process()
        if hr > 0 and hr % (7 * 24) == 0:
            wk = hr // (7 * 24)
            weekly.append({"goal": forecast.goal_report(eng, wk, sc["weeks"]), "forecast": forecast.score(eng, wk)})
            store.set("runner:weekly", weekly)
            if wk < sc["weeks"]:
                forecast.predict(eng, wk + 1)
            (ROOT / "memory").mkdir(exist_ok=True)
            (ROOT / "memory" / f"week-{wk}.json").write_text(json.dumps(
                {"week": wk, "virtual_hour": hr, "entries": eng.memory.snapshot()}, indent=1, ensure_ascii=False))
        store.set("runner:hour", hr)
    (ROOT / "traces").mkdir(exist_ok=True)
    n = trace.export_jsonl(store, ROOT / "traces" / "sales-week.jsonl")
    out = {"status": eng.status(), "market": market.report(),
           "pipeline": store.q("SELECT prospect, company, stage, reason, opted_out FROM pipeline ORDER BY prospect"),
           "outbox": store.q("SELECT msg_id, kind, prospect, tier, status, reason, approval_ref, external_ref FROM outbox ORDER BY created_ms"),
           "cost": store.q("SELECT * FROM cost ORDER BY day, agent"), "restart": store.get("runner:restart_done"), "weekly": weekly, "traces": n}
    (sdir / "results.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    if sdir == config.STATE_DIR / "sales-week":  # the submitted run: its figures are committed with the code that made them
        rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        (ROOT / "results").mkdir(exist_ok=True)
        (ROOT / "results" / "sales-week.json").write_text(json.dumps({"commit": rev, **out}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps({"pipeline": out["pipeline"], "status": out["status"], "violations": out["market"]["violations"],
                      "restart": out["restart"], "weekly": weekly, "traces": n}, indent=1))


if __name__ == "__main__":
    main()
