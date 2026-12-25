# Operator agent

A persistent, multi-agent operator that sells the products its owner registers, starting with the Week 2 delivery harness. **Test mode only:** no real prospect is contacted, no real person's data enters memory, and no real money moves.

## Run it

Python 3.10+, with `requests` and `jsonschema`.

```bash
cp .env.example .env          # add OPENROUTER_API_KEY; without it every agent uses its templates
python3 tests/test_operator.py               # front door + engine against a fake world door
python3 tests/test_market_rules.py           # owner's limits, prices, discounts, injection in a market session
python3 run_week.py --fresh                  # our own sales week against the sandbox market (market/)
python3 relay.py                             # connect to Sim Hours through the relay (needs RELAY_KEY)
```

`run_week.py` writes `traces/sales-week.jsonl`, `memory/week-<n>.json` and `state/sales-week/results.json`.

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
| `market/` | the sandbox market built from the interim world, and the owner's script |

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
