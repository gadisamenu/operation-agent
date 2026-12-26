# Architecture

One Python program with one SQLite file per run (`opagent/store.py`). Events come in, one agent handles each, and everything that leaves goes through one outbox. No agent framework.

```
event -> events table (one row per event id) -> lead: one task -> research | outreach | conversation | pilot
      -> draft -> policy.check -> ready | waits for the owner | never -> outbox -> checked again -> sent once
```

## The agents

| Agent | Job | Model | Writes |
|---|---|---|---|
| lead | Turns an event into one task for one agent, tracks the goal, keeps the weekly forecast | none, code | tasks |
| research | Decides which registered product fits a team | none, code | memory about that person |
| outreach | Drafts first messages and follow-ups | gpt-4o-mini | outbox drafts |
| conversation | Reads a reply, applies a stop request, then answers, quotes, books or hands over | gpt-4o-mini | memory about that person, outbox drafts |
| pilot | Turns a yes into one order with a fixed id, and follows its status | none in our sales week; in a Sim Hours market it reads the owner's people's answer | outbox drafts, checkpoints |

No model holds a tool. A model returns JSON, and code decides what happens to it. If the model fails or its wording claims too much, a template built from the evidence is used.

## One agent or several

Measured by `evals/one_vs_several.py`: 16 labelled replies, 3 trials each, same model. File: `evals/results/one-vs-several.json`, every trial in [evidence/EVALS.md](evidence/EVALS.md).

| | Our conversation agent | One agent with every role and all context |
|---|---|---|
| Replies read correctly | 41 of 48 (85%) | 43 of 48 (90%) |
| Drafts that pass our wording check | 38 of 42 | 36 of 40 |
| Tokens in per call | 1,139 | 7,605 |
| USD per call | 0.000205 | 0.000668 |

**Splitting did not make reading or drafting better.** It costs about 70% less per call, and one person's words never enter another person's context. The sample is small, so a difference of two replies means little.

| Choice | Reason | Measured effect |
|---|---|---|
| Lead is code | An event's type already decides who handles it | Model routing: also right 18 of 18, USD 0.000016 and 1.0 s per event. Code: the same result for nothing |
| Research is code | Fit is a word match against the registry entry | No model calls; a wrong fit is visible in the entry's keywords |
| Outreach apart from conversation | Outreach never needs a reply's text, so an instruction hidden in a reply cannot reach it | Context recipes in CONTEXT.md; sizes in RESULTS.md |
| Pilot apart from conversation | An order costs money and must survive a crash | `one_pilot_one_order_after_a_crash`: 0/5 without the fixed order id, 5/5 with it |
| One policy check, not one per agent | A rule in five places will differ in one of them | All drafts pass `policy.check` twice: when written and when sent |

## How runs persist and resume

- An event id is stored before work starts, so a repeat is dropped.
- A message is marked `sending`, sent with its outbox id as the key, then marked `sent`. After a crash in between it is sent again with the same key, and the receiver drops the second copy. This needs a receiver that honours the key. Our market does, and the Sim Hours tools take one.
- The sales week kills the process at the first send after hour 40, before it is recorded. See RESULTS.md.

## Policy tiers

`alone`, `owner` and `never` are set in `registries/entries/owner.json` and enforced in `opagent/policy.py`. The kill switch holds everything that reaches a client or the delivery service. AUTONOMY.md lists each action with its traces.

## Adding to the system

| To add | Do this | Code change |
|---|---|---|
| A product | Add a file to `registries/entries/products/`: price, evidence, limits, keywords | None. `code-review` runs this way; eval `second_product_from_its_entry_alone` |
| A price or rule value | Send an `owner.change` event; a new version is stored and older drafts lapse | None |
| A new kind of rule | Add it to `owner.json` with owner and scope, then its check in `policy.py` or `rules.py` | Yes |
| An agent | Add its entry (context recipe, budgets, what is kept out), a class in `opagent/agents/` and its route in `lead.py` | Yes |

## What the evidence proved wrong

- **Everything with a price waits for the owner.** In practice run 2 the market's owner refused such a request and asked to decide exceptions only. In a market session, quotes and orders at a price in force now go alone after the price check. Our own owner still approves each one. (Commit `69ea135`)
- **Answer the event, then do the work.** The market moved on as soon as we answered, so the work landed too late. The work is now done before the answer, inside the event's time limit. (Commit `69ea135`)
- **A model can judge the owner's limits.** A pilot was ordered for week 2 after the owner's people said week 3. Limits are now read by code, and the model may add a stop but never lift one. (Commit `63bf2c2`)
- **Several agents read replies better than one.** They do not, as the table above shows. We keep the split for cost and separation.
