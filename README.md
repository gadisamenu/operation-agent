# Operator agent

A persistent, multi-agent operator that sells the products its owner registers, starting with the Week 2 delivery harness. **Test mode only:** no real prospect is contacted, no real person's data enters memory, and no real money moves.

## Run it

Python 3.10+, with `requests` and `jsonschema`.

```bash
cp .env.example .env                         # add OPENROUTER_API_KEY; without it every agent uses its templates
python3 tests/test_operator.py               # front door and engine against a fake world
python3 tests/test_market_rules.py           # owner's limits, prices, discounts, hidden instructions
python3 run_week.py --fresh                  # the four-week sales cycle against our own market (market/)
python3 evals/run.py --k 3                   # 23 cases, 3 trials each; --rev <commit> scores an older version, --model uses the real model
python3 evals/interim.py --k 5               # the six interim scenarios, with and without their safeguard
python3 evals/one_vs_several.py --k 3        # one agent against several, real model
python3 scripts/drill.py                     # recorded drill: kill switch, restart while stopped, forgetting
python3 scripts/make_docs.py                 # rewrite OFFER, RULES, RESULTS, AUTONOMY and evidence/ from their sources; --check compares
python3 relay.py                             # connect to Sim Hours (needs RELAY_KEY)
```

`run_week.py` writes `traces/sales-week.jsonl`, `memory/week-1..4.json` and `results/sales-week.json`.

## Read next

**Reviewers: [evidence/](evidence/README.md) shows the registries, traces, memory, evals and costs as readable pages**, written by a script from the JSON files.

[OFFER](OFFER.md) · [RULES](RULES.md) · [ARCHITECTURE](ARCHITECTURE.md) · [CONTEXT](CONTEXT.md) · [RESULTS](RESULTS.md) · [FAILURES](FAILURES.md) · [AUTONOMY](AUTONOMY.md) · [CLAIMS](CLAIMS.md)

## What is where

| Path | What it is |
|---|---|
| `opagent/engine.py` | events in (deduplicated), tasks to agents, every outside action through one keyed outbox |
| `opagent/agents/` | lead (routing, code), research, outreach, conversation, pilot |
| `opagent/policy.py` | the owner's tiers (alone / owner / never), kill switch, opt-outs, approved prices, evidence-backed claims |
| `opagent/rules.py` | limits the owner's people state in words (start week, company size, discount), parsed and enforced in code |
| `opagent/context.py` | per-agent context from the agent's registry recipe, with size budgets; commitments never clipped |
| `opagent/memory.py` | scoped memory with source and time; replace and forget |
| `opagent/registries.py`, `registries/` | owner, product and agent registries with JSON Schemas; versions, never edits in place |
| `opagent/llm.py` | OpenRouter calls with a hard daily budget (USD 1); template fallback |
| `opagent/frontdoor.py`, `opagent/world.py`, `relay.py` | Sim Hours operator contract (describe, start_session, deliver, status, stop) and the world's service doors |
| `opagent/forecast.py` | weekly forecast, its score, the change it leads to, and the report against the goal |
| `market/` | our own market: 31 invented teams and 36 people over four weeks, and the owner's script |
| `evals/` | the cases, the version scores and the before-and-after of the interim scenarios |
| `results/` | the sales week's figures, the drill and the Sim Hours scores that RESULTS.md is written from |
| `evidence/` | the JSON records as Markdown: registries, traces, memory, evals, second product, cost |

## In a Sim Hours market session

- The world's tools are found from its `tools/list`: exact names first, then loose matches (`mail.send_message` counts as send mail). Arguments are renamed to each tool's declared schema. A wrong match is pinned in `config/world_tools.json`.
- Each session keeps its world tool list (`world_tools_<door>.json`) and every raw event (`events_raw.jsonl`) in `state/sessions/<id>/`, which is never committed because it can hold run tokens.
- The owner's brief goes into the drafting context. When the brief names prices, they are the only prices a message may carry. A price change written as text replaces the old price, and a waiting draft or an approval at the old price lapses.
- Invented TEST DATA products (`code-review`) are paused in a market session. They are for our own sales week only.
- One LinkedIn post per session, with the first market event, built from the evidence files word for word: no price, no paid boost, never repeated, held by the kill switch.
- If the market has a directory tool, its people are read once at session start.

## Framework and models

No agent framework: plain Python, SQLite for every durable record, models through OpenRouter (cheap model by default, set in `.env`).

## Credit

The MCP client and relay loop follow the design of my Week 2 harness (`week2-/harness/src/mcp.js`, `src/index.js`), rewritten in Python. Everything else in this repository was written for this project, with an AI coding assistant.
