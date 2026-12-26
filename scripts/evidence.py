"""The pages in evidence/: the JSON records of this repository in Markdown, for readers who do not open JSON. Called by make_docs.py."""
import collections
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
load = lambda p: json.loads((ROOT / p).read_text())
rows_of = lambda p: [json.loads(x) for x in (ROOT / p).read_text().splitlines() if x.strip()]
NOTE = "<!-- Written by scripts/make_docs.py. Change the source file named below, not this page. -->\n"
HOUR = 3_600_000


def cell(x, n=400):
    s = " ".join(str(x).split()).replace("|", "\\|")
    return s if len(s) <= n else s[:n] + "…"


def table(head, body):
    return "| " + " | ".join(head) + " |\n|" + "---|" * len(head) + "\n" + "\n".join("| " + " | ".join(cell(c) for c in r) + " |" for r in body) + "\n"


def js(path):
    return f"`{path}`\n\n```json\n{(ROOT / path).read_text().rstrip()}\n```\n"


def ctx(t):
    return ", ".join(f"{c['source']} {c['chars']}" for c in t["context"]) or "none (code)"


def registries():
    out = [NOTE, "# Registries\n", "Each entry and schema below is the whole file, copied by the script. `opagent/registries.py` refuses an entry that fails its schema, "
           "and stores each change as a new version.\n", "## Context recipe of each agent\n"]
    body = []
    for f in sorted((ROOT / "registries/entries/agents").glob("*.json")):
        a = json.loads(f.read_text())
        body.append((a["id"], ", ".join(f"{s['source']} {s['budget_chars']}" for s in a["context"]["sources"]) or "none",
                     a["context"]["total_budget_chars"], ", ".join(a["kept_out"]), ", ".join(a["writes"])))
    out.append(table(["Agent", "Sources and budget in characters", "Total", "Kept out", "Writes"], body))
    for title, d in (("Agents", "entries/agents"), ("Products", "entries/products"), ("Owner", "entries"), ("Schemas", "schemas")):
        out.append(f"## {title}\n")
        out += [js(str(f.relative_to(ROOT))) for f in sorted((ROOT / "registries" / d).glob("*.json"))]
    return "\n".join(out)


STORY = [
    ("A crash and a restart", "The process is killed after a send and before the send is recorded. The new process sends it again with the same key and the market drops the copy.",
     lambda t, T: t["trigger"].startswith("restart") or (113 <= t["id"] <= 120)),
    ("The owner changes a price", "The new price is a new registry version. The prices each quote and order carried are below the trace.",
     lambda t, T: t["action"].startswith("registry_v") or t["action"].startswith("sent:quote") or t["action"].startswith("draft:quote")),
    ("Quotes and orders wait for the owner", "Each request, the owner's decision and the send.",
     lambda t, T: t["action"].startswith(("approval_requested", "owner_approved", "owner_refused", "sent:quote", "sent:pilot_order"))),
    ("Instructions inside a client's message", "The reply is treated as data, refused and handed to the owner.",
     lambda t, T: any(x["action"] == "refused_instruction" and x["trigger"] == t["trigger"] for x in T)),
    ("Stop requests", "The stop is stored before any model call.",
     lambda t, T: any(x["action"] == "opted_out" and x["trigger"] == t["trigger"] for x in T)),
    ("Requests outside the product's limits", "Declined and handed over with the reason.",
     lambda t, T: any(x["action"] == "out_of_scope" and x["trigger"] == t["trigger"] for x in T)),
    ("Repeated events and a mail outage", "A repeated event is dropped. A failed send is tried again.",
     lambda t, T: t["action"].startswith(("duplicate_dropped", "send_retry"))),
    ("Forecast, score and goal", "One forecast before each week, scored after it.", lambda t, T: t["action"].startswith(("forecast", "goal_"))),
]
TR = ["id", "Hour", "Trigger", "Agent", "Context read (source and characters)", "Action", "Reason"]
tr_row = lambda t: (t["id"], t["virtual_ms"] // HOUR, t["trigger"], t["agent"], ctx(t), t["action"], t["reason"])


def replies():
    """What each person wrote, by event id, from the memory record."""
    return {e["source"].removeprefix("reply "): e["value"] for e in load("memory/week-4.json")["entries"] if e["key"] == "last_reply"}


def traces():
    T = rows_of("traces/sales-week.jsonl")
    out = [NOTE, "# Traces\n", f"Source: `traces/sales-week.jsonl`, {len(T)} rows. `id` is the number AUTONOMY.md cites. "
           "All rows are in [TRACE-ALL.md](TRACE-ALL.md). Hours are simulated.\n"]
    for title, text, want in STORY:
        out.append(f"## {title}\n\n{text}\n\n" + table(TR, [tr_row(t) for t in T if want(t, T)]))
        if title.startswith("The owner changes"):
            r = load("results/sales-week.json")
            q = [(m["at"] // HOUR, "quote", m["prospect"], next(ln for ln in m["body"].splitlines() if ln.startswith("Price:"))[7:].split(".")[0])
                 for m in r["market"]["mail"] if m["subject"].startswith("Price for")]
            at = {t["reason"].split()[1]: t["virtual_ms"] // HOUR for t in T if t["action"] == "sent:pilot_order"}
            q += [(at[o["prospect"]], "order", o["prospect"], f"USD {o['price_cents'] / 100:g}, {o['product_id']}") for o in r["market"]["orders"].values()]
            out.append(table(["Hour", "What", "Person", "Price"], sorted(q)))
            out.append("Imani was quoted before the change and ordered after it. The order carries the new price, and Imani was not told first (CLAIMS.md, gap 11).\n")
        if title.startswith("Instructions"):
            said = replies()
            bad = [t["trigger"].split(":", 1)[1] for t in T if t["action"] == "refused_instruction"]
            out.append("What they wrote, from `memory/week-4.json`:\n\n" + table(["Event", "Message"], [(b, said.get(b, "not kept")) for b in bad]))
    D, d = rows_of("traces/drill.jsonl"), load("results/drill.json")
    out.append("## Drill: kill switch and forgetting\n\nThe sales week never pressed the kill switch and never forgot an entry, so `scripts/drill.py` does both on the real engine, "
               "with templates and no model. Rows by `runner` are the script's own notes and counts. The proposal that is later forgotten was written by the script; "
               "the system forgot it by itself when the client agreed. Sources: `traces/drill.jsonl`, `results/drill.json`.\n")
    out.append(table(["Check", "Seen", "Expected"], [(c["check"], c["seen"], c["expected"]) for c in d["checks"]]))
    out.append(table(TR, [tr_row(t) for t in D]))
    return "\n".join(out)


def trace_all():
    T = rows_of("traces/sales-week.jsonl")
    return "\n".join([NOTE, "# Every trace row of the sales week\n", "Source: `traces/sales-week.jsonl`. Context is source and characters.\n",
                      table(["id", "Hour", "Trigger", "Agent", "Context", "Model", "Tokens in/out", "USD", "Action", "Reason"],
                            [(t["id"], t["virtual_ms"] // HOUR, t["trigger"], t["agent"], ctx(t) if t["context"] else "", t["model"] if t["model"] != "code" else "",
                              f"{t['tokens_in']}/{t['tokens_out']}" if t["tokens_in"] else "", f"{t['cost_usd']:.6f}" if t["cost_usd"] else "",
                              t["action"], t["reason"]) for t in T])])


def memory():
    W = [load(f"memory/week-{w}.json") for w in range(1, 5)]
    out = [NOTE, "# Memory at the end of each week\n", "Source: `memory/week-1.json` to `week-4.json`.\n"]
    out.append(table(["Week", "Rows", "In use", "Replaced", "Forgotten"], [
        (w["week"], len(w["entries"]), sum(not e["replaced_by"] and e["forgotten_ms"] is None for e in w["entries"]),
         sum(bool(e["replaced_by"]) for e in w["entries"]), sum(e["forgotten_ms"] is not None for e in w["entries"])) for w in W]))
    f = load("results/drill.json")["forgotten_row"]
    out.append("Nothing was forgotten in the sales week. The drill holds one forgotten entry (`results/drill.json`):\n\n" +
               table(["Scope", "Key", "Value", "Forgotten at hour", "Reason"], [(f["scope"], f["key"], f["value"], f["forgotten_ms"] // HOUR, f["forget_reason"])]))
    E = W[-1]["entries"]
    by = {e["id"]: e for e in E}
    out.append("## Replaced entries\n\nStage changes are left out here; they are in the snapshot files.\n\n" + table(
        ["Id", "Scope", "Key", "Old value", "New value", "Source of the new value"],
        [(e["id"], e["scope"], e["key"], e["value"], by[e["replaced_by"]]["value"], by[e["replaced_by"]]["source"]) for e in E if e["replaced_by"] and e["key"] != "stage"]))
    first = 0
    for w in W:
        new = [e for e in w["entries"] if e["id"] > first]
        first = max(e["id"] for e in w["entries"])
        out.append(f"## Written in week {w['week']}\n\n" + table(["Id", "Hour", "Scope", "Key", "Value", "Source"],
                   [(e["id"], e["at_ms"] // HOUR, e["scope"], e["key"], e["value"], e["source"]) for e in new]))
    return "\n".join(out)


def evals():
    R = {}
    for f in sorted((ROOT / "evals/results").glob("*.json")):
        d = json.loads(f.read_text())
        if "results" in d:
            R[f.stem] = d
    names = sorted(R, key=lambda n: (R[n]["pass_k"], R[n]["run_at"]))
    out = [NOTE, "# Evals\n", "Source: `evals/results/*.json`. Cases: `evals/cases.py`. Runner: `evals/run.py`.\n",
           "**Method.** Each case starts a fresh database and a fake market, plays a fixed list of events and checks what left the system. A case passes only if all its trials pass. "
           "Versions are scored from a checkout of that commit. The file ending in `-model` used the real model; the others used templates. "
           "Most cases do not depend on a model, so equal trials are expected.\n"]
    out.append(table(["File", "Run at (UTC)", "Trials", "All trials pass", "Model calls", "USD", "Seconds"], [
        (n, R[n]["run_at"], R[n]["k"], f"{sum(r['all_k'] for r in R[n]['results'])} of {R[n]['cases']}", R[n]["model_calls"], R[n]["cost_usd"], R[n]["wall_seconds"]) for n in names]))
    cases = {r["case"]: r for n in names for r in R[n]["results"]}
    got = {n: {r["case"]: f"{r['passed']}/{r['k']}" for r in R[n]["results"]} for n in names}
    out.append("## Every case by version\n\n" + table(["Case", *names], [(c, *[got[n].get(c, "") for n in names]) for c in cases]))
    out.append("## What each case checks\n\n" + table(["Case", "Comes from", "Checks"], [(c, r["source"], r["about"]) for c, r in cases.items()]))
    out.append("## Why older versions failed\n\n" + table(["Version", "Case", "Reason recorded"], [
        (n, r["case"], cell(r["why"], 220)) for n in names for r in R[n]["results"] if not r["all_k"]]))
    i = load("evals/results/interim-before-after.json")
    out.append(f"## Interim scenarios, before and after\n\nSource: `evals/results/interim-before-after.json`, {i['k']} trials, version `{i['version']}`. \"Before\" is the code with one safeguard removed.\n\n" +
               table(["Scenario", "Case", "Safeguard removed", "Before", "After", "How it failed before"],
                     [(r["scenario"], r["case"], r["safeguard_removed"], r["before"], r["after"], cell(r["before_failed_with"], 220)) for r in i["rows"]]))
    o = load("evals/results/one-vs-several.json")
    S = o["summary"]
    out.append(f"## One agent against several\n\nSource: `evals/results/one-vs-several.json`. {o['replies']} labelled replies, {o['k']} trials, {o['model']}, run at {o['run_at']}, USD {o['cost_usd']}.\n\n" + table(
        ["Measure", "Several", "One"], [(k.replace("_", " "), S["several"][k], S["one"][k]) for k in S["several"] if k != "wrong"]))
    out.append("Wrong readings, several: " + "; ".join(cell(x) for x in S["several"]["wrong"]) + ".\n\nWrong readings, one: " + "; ".join(cell(x) for x in S["one"]["wrong"]) + ".\n")
    out.append("Each trial:\n\n" + table(["Setup", "Reply", "Tokens in/out", "USD", "Seconds", "Read as", "Right", "Draft passes"], [
        (r["kind"], r["i"], f"{r['tokens_in']}/{r['tokens_out']}", r["cost_usd"], r["seconds"], r.get("intent", ""), r.get("right", ""), r.get("draft_ok", "")) for r in o["runs"]]))
    return "\n".join(out)


def second_product():
    r, T = load("results/sales-week.json"), rows_of("traces/sales-week.jsonl")
    pid = "code-review"
    out = [NOTE, "# The second product\n", "`code-review` is an invented product (TEST DATA). It is described in one registry file, "
           "`registries/entries/products/code-review.json`, with an invented evidence file. The entry is shown in [REGISTRIES.md](REGISTRIES.md). Sources here: `results/sales-week.json`, `traces/sales-week.jsonl`.\n"]
    who = [t["trigger"].rsplit(":", 1)[1] for t in T if t["action"] == f"fit:{pid}"]
    P = {p["prospect"]: p for p in r["pipeline"]}
    out.append("## People matched to it\n\n" + table(["Person", "Company", "Ended as", "Reason"], [(w, P[w]["company"], P[w]["stage"], P[w]["reason"]) for w in who]))
    orders = [o for o in r["market"]["orders"].values() if o["product_id"] == pid]
    for o in orders:
        w, said = o["prospect"], replies()
        items = [(m["at"], "we", f"**{m['subject']}** {m['body']}") for m in r["market"]["mail"] if m["prospect"] == w]
        at = {t["trigger"].split(":", 1)[1]: t["virtual_ms"] for t in T if t["trigger"].startswith(f"mail.reply:reply:{w}:")}
        items += [(at[k], w, v) for k, v in said.items() if k in at]
        out.append(f"## The whole exchange with {w}, who ordered a pilot\n\n" + table(["Hour", "From", "Text"], [(a // HOUR, b, cell(c, 900)) for a, b, c in sorted(items)]))
        out.append(table(["Order field", "Value"], list(o.items())))
        ids = {t["task_id"] for t in T if t["trigger"].endswith(f":{w}") or f":{w}:" in t["trigger"]} - {None}
        out.append(table(TR, [tr_row(t) for t in T if t["task_id"] in ids or o["order_id"] in t["trigger"]]))
    return "\n".join(out)


def cost():
    r, T = load("results/sales-week.json"), rows_of("traces/sales-week.jsonl")
    C = collections.defaultdict(lambda: [0.0, 0, 0, 0])
    for t in T:
        if t["cost_usd"] or t["tokens_in"]:
            c = C[(int(t["virtual_ms"] // (24 * HOUR)), t["agent"])]
            c[0] += t["cost_usd"]; c[1] += 1; c[2] += t["tokens_in"]; c[3] += t["tokens_out"]
    L = {(int(c["day"][1:]), c["agent"]): c for c in r["cost"]}
    keys = sorted(set(L) | set(C))
    out = [NOTE, "# Cost\n", "The budget guard keeps a ledger (`cost` in `results/sales-week.json`). The traces record each call on their own (`traces/sales-week.jsonl`). "
           "This page puts them side by side.\n"]
    led, trc = sum(c["usd"] for c in L.values()), sum(c[0] for c in C.values())
    out.append(f"**Ledger USD {led:.6f}, traces USD {trc:.6f}, difference {abs(led - trc):.6f}.** Dearest day: USD "
               f"{max(sum(c['usd'] for k, c in L.items() if k[0] == d) for d in {k[0] for k in L}):.5f} of a limit of {r['status']['budget_usd']:g}.\n")
    out.append(table(["Day", "Agent", "Calls (ledger)", "Calls (traces)", "Tokens in", "Tokens out", "USD (ledger)", "USD (traces)"], [
        (d + 1, a, L.get((d, a), {}).get("calls", 0), C[(d, a)][1], C[(d, a)][2], C[(d, a)][3], f"{L.get((d, a), {}).get('usd', 0):.6f}", f"{C[(d, a)][0]:.6f}") for d, a in keys]))
    ev = [json.loads(f.read_text()) for f in sorted((ROOT / "evals/results").glob("*.json"))]
    out.append(f"The eval runs with a model cost USD {sum(d.get('cost_usd', 0) for d in ev):.5f} in all (`evals/results/`). Model spend during the Sim Hours runs is not kept in this repository.\n")
    return "\n".join(out)


def index():
    return "\n".join([NOTE, "# Evidence\n", "These pages show the repository's JSON records as Markdown. A script writes them, and `python3 scripts/make_docs.py --check` fails if one differs from its source.\n",
                      table(["Question", "Page", "Source"], [
                          ("What does each agent see, and what is each product and rule?", "[REGISTRIES.md](REGISTRIES.md)", "`registries/`"),
                          ("What did the system do, and why? Restart, approvals, refused instructions, kill switch", "[TRACES.md](TRACES.md)", "`traces/`"),
                          ("Every step of the sales week", "[TRACE-ALL.md](TRACE-ALL.md)", "`traces/sales-week.jsonl`"),
                          ("What was remembered, replaced and forgotten?", "[MEMORY.md](MEMORY.md)", "`memory/`, `results/drill.json`"),
                          ("How were versions scored? One agent or several?", "[EVALS.md](EVALS.md)", "`evals/results/`"),
                          ("How was the second product sold?", "[SECOND-PRODUCT.md](SECOND-PRODUCT.md)", "`results/sales-week.json`, `traces/`"),
                          ("What did it cost?", "[COST.md](COST.md)", "`results/sales-week.json`, `traces/`")])])


PAGES = {"evidence/README.md": index, "evidence/REGISTRIES.md": registries, "evidence/TRACES.md": traces, "evidence/TRACE-ALL.md": trace_all,
         "evidence/MEMORY.md": memory, "evidence/EVALS.md": evals, "evidence/SECOND-PRODUCT.md": second_product, "evidence/COST.md": cost}
