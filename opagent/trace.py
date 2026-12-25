"""One trace row per step: trigger, agent, what entered its context, model and cost, action and reason."""
import json
import time


def record(store, trigger, agent, action, reason, task_id=None, context=None, meta=None):
    meta = meta or {}
    context = context or {}
    store.x("INSERT INTO traces(at,virtual_ms,trigger,agent,task_id,context,context_chars,model,tokens_in,tokens_out,cost_usd,action,reason) "
            "VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)",
            time.time(), store.now_ms(), trigger, agent, task_id, json.dumps(context.get("sources", [])),
            int(context.get("chars", 0)), meta.get("model", "code"), int(meta.get("tokens_in", 0)),
            int(meta.get("tokens_out", 0)), float(meta.get("cost_usd", 0.0)), action,
            (reason or "") + (f" [{meta['why']}]" if meta.get("why") else ""))


def export_jsonl(store, path):
    rows = store.q("SELECT * FROM traces ORDER BY id")
    with open(path, "w") as f:
        for r in rows:
            r["context"] = json.loads(r["context"] or "[]")
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return len(rows)
