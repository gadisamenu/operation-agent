# Context

`opagent/context.py` builds the context for each model call from the recipe in the agent's registry entry. Sources are read at that moment, never from a copy. The full recipes are in [evidence/REGISTRIES.md](evidence/REGISTRIES.md), and what each call read is in [evidence/TRACES.md](evidence/TRACES.md).

## What each agent sees

Budgets are in characters. Each source over its budget is clipped. The sizes measured in the sales week are in RESULTS.md, and every trace row lists the sources and characters of its call.

| Agent | Source | Budget | Kept out |
|---|---|---|---|
| lead | Event type and id only | no model call | what people wrote |
| research | Person's profile | code only | mail, approvals, other people |
| outreach (6,000 in all) | Owner's rules | 1,400 | other people's memory, the approval queue, the kill switch, prices from memory or old drafts |
| | Offer, current version | 1,800 | |
| | Person's profile | 400 | |
| | What we know about them | 900 | |
| | Our last 2 messages to them | 900 | |
| conversation (7,500 in all) | The same five; what we know about them gets 1,200 | 5,700 | other people's memory, policy tiers, the kill switch, tools |
| | The person's message, marked as data | 1,500 | |
| pilot (2,000 in all) | Offer | 800 | mail, prices outside the registry |
| | What we know about the person | 600 | |

In a Sim Hours market, the owner's brief and learned rules are added to the owner's rules, up to 2,500 characters. The total budget is measured and flagged (`over_budget`), not cut.

## One home for each shared fact

| Fact | Home | Read by |
|---|---|---|
| Price, evidence, limits | `registry` table, newest version | outreach, conversation, pilot, policy |
| Owner's rules and tiers | `registry` table, owner entry | policy, outreach, conversation |
| Limits the owner's people state in words | `rule:` entries in business memory, parsed by `opagent/rules.py` | policy, pilot |
| Where a person stands | `pipeline` table | every agent |
| What a person said | `memory`, scope `prospect:<id>` | outreach, conversation and pilot, for that person |
| What we sent | `outbox` table | outreach, conversation, policy |

The JSON files in `registries/entries/` are the starting version. After start the table is the source.

## Memory

| Scope | Holds |
|---|---|
| `prospect:<id>` | What one person said, with the reply it came from |
| `work:<id>` | Open promises to that person |
| `work` | Weekly forecasts |
| `business` | What the owner decided |

- **Replace.** Writing a key again adds a row and marks the old one `replaced_by`. Only the new one is read.
- **Forget.** The row gets a time and a reason, and is no longer read. It stays in the file as a record, so forgetting is not erasure.
- **Record.** `memory/week-1.json` to `week-4.json` hold every row at the end of each week, shown in [evidence/MEMORY.md](evidence/MEMORY.md). The sales week replaced entries and forgot none; `scripts/drill.py` records a forgotten one.

## Compaction and promises

There is no summarising step. Old messages fall out because only the last 2 are read, and long sources are clipped. Open promises are added last and in full, whatever the budget, so clipping cannot drop one.
