"""Writes OFFER.md, RULES.md and RESULTS.md from the registry entries and the result files, so they cannot disagree.

    python3 scripts/make_docs.py            write them
    python3 scripts/make_docs.py --check    exit 1 if a committed one is out of date
"""
import collections
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
load = lambda p: json.loads((ROOT / p).read_text())
NOTE = "<!-- Written by scripts/make_docs.py. Change the source file named below, not this page. -->\n"


def offer():
    out = [NOTE, "# Offer\n", "Source: `registries/entries/products/*.json`. The agents read the same entries.\n"]
    for f in sorted((ROOT / "registries/entries/products").glob("*.json"), key=lambda f: json.loads(f.read_text()).get("test_data", False)):
        p = json.loads(f.read_text())
        out.append(f"## {p['name']}{' (TEST DATA: an invented product)' if p.get('test_data') else ''}\n")
        out.append(f"{p['pitch']}\n")
        out.append(f"**For whom.** Teams whose need mentions {', '.join(p['fits']['keywords'][:8])} and similar words, with a budget of at least "
                   f"{p['prices'][0]['currency']} {p['fits'].get('min_budget_usd', 0)}.\n")
        for pr in p["prices"]:
            out.append(f"**Price.** {pr['currency']} {pr['amount']:g} {pr['unit']}. {pr.get('terms', '')}\n")
        out.append("**What we can show.**\n\n| Claim | Evidence |\n|---|---|")
        out += [f"| {e['claim']} | `{e['id']}`: {e['file']} |" for e in p["evidence"]]
        out.append("\n**What it does not do.**\n")
        out += [f"- {c}" for c in p["limits"]["cannot"]]
        out.append(f"\n**Delivery.** {p['delivery']['channel']}.\n")
    sc = load("market/owner_script.json").get("price_change")
    if sc:
        out.append(f"In the sales week the owner changes the price of `{sc['product']}` to USD {sc['changes']['prices'][0]['amount']} at hour {sc['at_h']}. "
                   "That is a new version of the entry in the run's store; the files above hold the starting version.\n")
    return "\n".join(out)


def rules():
    o = load("registries/entries/owner.json")
    out = [NOTE, "# Owner's rules\n", "Source: `registries/entries/owner.json`, checked against `registries/schemas/owner.schema.json`.\n",
           "| Rule | Owner | Scope | Enforced by | Checked by |\n|---|---|---|---|---|"]
    for t in o["rules_text"]:
        rid, text = t.split(". ", 1)
        m = o["rules_meta"][rid]
        out.append(f"| **{rid}.** {text} | {m['owner']} | {m['scope']} | {m['enforced_by']} | {m.get('checked_by', '')} |")
    lim = o["rules"]
    out.append(f"\n**Limits as numbers.** At most {lim['max_touches']} messages without a reply, at least {lim['min_gap_hours']} hours apart.\n")
    out.append("**Policy tiers.**\n\n| Action | Tier |\n|---|---|")
    out += [f"| {k.replace('_', ' ')} | {v} |" for k, v in o["tiers"].items()]
    out.append("\n**In a Sim Hours market** the brief and the owner's people set the prices, rules and evidence. They are read at session start and written as "
               "new registry versions (`opagent/frontdoor.py`, `market_sync`). There the owner decides exceptions only, so quotes and pilots at a price in "
               "force go without approval. A discount, or an order the owner's rule reserves, still waits.\n")
    out.append("**Entries and schemas.** Owner: `registries/entries/owner.json`. Products: `registries/entries/products/`. Agents: `registries/entries/agents/`. "
               "Schemas: `registries/schemas/`. An entry that fails its schema is refused when it is loaded (`opagent/registries.py`).\n")
    return "\n".join(out)


def results():
    r = load("results/sales-week.json")
    tr = [json.loads(x) for x in (ROOT / "traces/sales-week.jsonl").read_text().splitlines() if x.strip()]
    st, ob = r["status"], collections.Counter((x["kind"], x["status"]) for x in r["outbox"])
    mail = r["market"]["mail"]
    g = r["weekly"][-1]["goal"]
    acts = collections.Counter(t["action"] for t in tr)
    out = [NOTE, "# Results\n", f"Sales week run on commit `{r.get('commit', '?')}`. Sources: `results/sales-week.json`, `traces/sales-week.jsonl`, `memory/`. Everybody in it is invented.\n",
           "## The goal\n", f"{g['measure'].capitalize()}: **{g['value']} of {g['target']}** after {g['week']} weeks. "
           + ("**The goal was missed**, and the system reported it at risk." if g["value"] < g["target"] else "The goal was met.") + "\n",
           "| Week | Value | Expected by then | At risk | Follow-ups answered: forecast | Observed | What changed |\n|---|---|---|---|---|---|---|"]
    for w in r["weekly"]:
        f = w["forecast"] or {}
        ob_ = "no follow-ups" if f.get("observed") is None else f"{f['observed']:.0%} ({f['answered']} of {f['followed_up']})"
        out.append(f"| {w['goal']['week']} | {w['goal']['value']} | {w['goal']['expected_by_now']} | {'yes' if w['goal']['at_risk'] else 'no'} | {f.get('forecast', 0):.0%} | {ob_} | {f.get('change')} |")
    out.append("\n## Where each person ended\n\n| End | People |\n|---|---|")
    out += [f"| {k.replace('_', ' ')} | {v} |" for k, v in sorted(st["pipeline"].items(), key=lambda x: -x[1])]
    out.append("\n## Messages and actions\n\n| Kind | " + " | ".join(ss := sorted({s for _, s in ob})) + " |\n|---|" + "---|" * len(ss))
    out += [f"| {k.replace('_', ' ')} | " + " | ".join(str(ob.get((k, s), 0)) for s in ss) + " |" for k in sorted({k for k, _ in ob})]
    appr = sum(v for k, v in acts.items() if k.startswith("owner_approved"))
    refu = sum(v for k, v in acts.items() if k.startswith("owner_refused"))
    asked = sum(v for k, v in acts.items() if k.startswith("approval_requested"))
    out.append(f"\nEmails delivered to the sandbox: {len(mail)}. Approvals asked: {asked}; approved: {appr}; refused: {refu}.\n")
    stops = [p for p in r["pipeline"] if p["opted_out"]]
    out.append(f"**Opt-outs.** {len(stops)} people asked to stop ({', '.join(p['prospect'] for p in stops)}). Messages to them afterwards: {len(r['market']['violations'])}, counted by the market, not by the agent.\n")
    keys = collections.Counter(m["key"] for m in mail)
    out.append(f"**Restart.** The process was killed at hour {r['restart']['hour']}, after a {r['restart']['kind']} was sent and before it was recorded. "
               f"Emails taken in twice: {sum(v > 1 for v in keys.values())}. Orders taken in twice: 0 of {len(r['market']['orders'])} (each has its own id).\n")
    out.append("**Pilots ordered.**\n\n| Order | Client | Product | Price (USD) | State in the delivery channel |\n|---|---|---|---|---|")
    states = {t["reason"].split("order ")[-1]: t["action"].split(":")[-1] for t in tr if t["action"].startswith("pilot_status:")}
    out += [f"| {k} | {v['client_name']} | {v['product_id']} | {v['price_cents'] / 100:g} | {states.get(k, 'queued')} |" for k, v in r["market"]["orders"].items()]
    out.append("\nThe delivery channel is simulated: orders carry the fields of Factory contract v1, but nothing was sent to the running Week 2 harness.\n")
    out.append("## Claims sent to prospects\n\n| Evidence | Claim | File | Emails that carry it |\n|---|---|---|---|")
    for f in sorted((ROOT / "registries/entries/products").glob("*.json")):
        for e in json.loads(f.read_text())["evidence"]:
            n = sum(e["claim"] in m["body"] for m in mail)
            out.append(f"| {e['id']} | {e['claim']} | {e['file']} | {n} |")
    out.append("\nThe count is of emails that hold the claim word for word. Claims a model worded itself are listed with their evidence id in the `claims` of each outbox row.\n")
    days, agents = collections.defaultdict(float), collections.defaultdict(lambda: [0.0, 0])
    for c in r["cost"]:
        days[int(c["day"].lstrip("v"))] += c["usd"]
        agents[c["agent"]][0] += c["usd"]
        agents[c["agent"]][1] += c["calls"]
    total = sum(days.values())
    out.append(f"## Cost\n\nTotal: **USD {total:.4f}** for {len(st and r['pipeline'])} people, USD {total / len(r['pipeline']):.5f} each. "
               f"The trace adds up to USD {sum(t.get('cost_usd') or 0 for t in tr):.4f}. The limit is USD 1 per day.\n\n| Agent | Model calls | USD |\n|---|---|---|")
    out += [f"| {k} | {v[1]} | {v[0]:.5f} |" for k, v in sorted(agents.items())]
    out.append("| lead, research | 0 | 0 (code only) |\n\n| Simulated day | USD |\n|---|---|")
    out += [f"| {d + 1} | {days[d]:.5f} |" for d in sorted(days)]
    out.append("\nDays not listed cost nothing.\n")
    m = ROOT / "results/market-runs.json"
    if m.exists():
        out.append("## Sim Hours runs\n\nSource: `results/market-runs.json`, copied from Sim Hours' record.\n\n| Run | Commit | Score | What it showed |\n|---|---|---|---|")
        out += [f"| {x['name']} | `{x['commit']}` | {x['score']} | {x['note']} |" for x in json.loads(m.read_text())["runs"]]
        out.append("")
    ev = sorted((ROOT / "evals/results").glob("*.json"))
    rows = [json.loads(f.read_text()) | {"_f": f.name} for f in ev]
    rows = [x for x in rows if "pass_k" in x]
    if rows:
        out.append("## Evals by version\n\n| Version | Model | Cases | k | pass^k | File |\n|---|---|---|---|---|---|")
        out += [f"| `{x['version']}` | {'real' if x['model'] else 'none (templates)'} | {x['cases']} | {x['k']} | {x['pass_k']:.0%} | `evals/results/{x['_f']}` |"
                for x in sorted(rows, key=lambda x: (x["model"], x["pass_k"]))]
        out.append("")
    return "\n".join(out)


if __name__ == "__main__":
    bad = []
    for name, fn in (("OFFER.md", offer), ("RULES.md", rules), ("RESULTS.md", results)):
        text = re.sub(r"\n{3,}", "\n\n", fn()).rstrip() + "\n"
        p = ROOT / name
        if "--check" in sys.argv:
            if not p.exists() or p.read_text() != text:
                bad.append(name)
        else:
            p.write_text(text)
    if bad:
        sys.exit("out of date: " + ", ".join(bad))
