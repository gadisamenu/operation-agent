<!-- Written by scripts/make_docs.py. Change the source file named below, not this page. -->

# Results

Sales week run on commit `8c187fd`. Sources: `results/sales-week.json`, `traces/sales-week.jsonl`, `memory/`. Everybody in it is invented.

## The goal

Calls booked plus pilots ordered: **11 of 12** after 4 weeks. **The goal was missed**, and the system reported it at risk.

| Week | Value | Expected by then | At risk | Follow-ups answered: forecast | Observed | What changed |
|---|---|---|---|---|---|---|
| 1 | 5 | 3.0 | no | 20% | 100% (1 of 1) | none |
| 2 | 9 | 6.0 | no | 33% | 12% (1 of 8) | follow-up angle fact -> question |
| 3 | 10 | 9.0 | no | 21% | 40% (2 of 5) | none |
| 4 | 11 | 12.0 | yes | 26% | no follow-ups | none |

## Where each person ended

| End | People |
|---|---|
| handed to owner | 12 |
| call booked | 8 |
| contacted | 6 |
| opted out | 3 |
| pilot ordered | 3 |
| not a fit | 2 |
| declined | 1 |
| quoted | 1 |

## Messages and actions

| Kind | sent |
|---|---|
| ack | 6 |
| answer | 6 |
| booking | 9 |
| first touch | 34 |
| followup | 20 |
| handoff | 12 |
| pilot order | 3 |
| quote | 4 |

Emails delivered to the sandbox: 79. Approvals asked: 7; approved: 7; refused: 0.

**Opt-outs.** 3 people asked to stop (ingrid, mirela, theo). Messages to them afterwards: 0, counted by the market, not by the agent.

**Restart.** The process was killed at hour 42, after a message of kind `answer` was sent and before it was recorded. Emails taken in twice: 0. Orders taken in twice: 0 of 3 (each has its own id).

**Pilots ordered.**

| Order | Client | Product | Price (USD) | State in the delivery channel |
|---|---|---|---|---|
| pilot-1c1148cbf4611686 | Fernway | delivery-harness | 450 | live |
| pilot-919d0dd24eb2a2bf | Lanternfish | delivery-harness | 520 | live |
| pilot-74f64163d6aae518 | Larkspur | code-review | 180 | live |

The delivery channel is simulated: orders carry the fields of Factory contract v1, but nothing was sent to the running Week 2 harness.

## Claims sent to prospects

| Evidence | Claim | File | Emails that carry it |
|---|---|---|---|
| ev-r1 | TEST DATA: in a sample of 20 reviews, findings were delivered within two working days. | registries/evidence/code-review-sample.md | 3 |
| ev-r2 | TEST DATA: each finding names the file, the line and a suggested fix. | registries/evidence/code-review-sample.md | 0 |
| ev-h1 | In its Week 2 run the harness released 10 versions of one product (5 builds, 5 changes). Its gate checked every version; between 62% and 77% of the checks passed, and each failing check is on record. | registries/evidence/week2/gate-by-release.json | 33 |
| ev-h2 | It served 1,621 deliveries from generated code with no model call on the delivery path. | registries/evidence/week2/RESULTS.md (Per delivery) | 12 |
| ev-h3 | Model spend for that whole run was USD 14.88, about USD 0.009 per delivery. | registries/evidence/week2/RESULTS.md (Cost and time per stage) | 0 |
| ev-h4 | A repeated request id gets the first answer back, and duplicate webhooks are dropped. | registries/evidence/week2/CLAIMS.md (claim 7) | 0 |
| ev-h5 | Every model call is recorded with its model, tokens and cost. | registries/evidence/week2/CLAIMS.md (claim 1) | 2 |

The count is of emails that hold the claim word for word. Claims a model worded itself are listed with their evidence id in the `claims` of each outbox row.

## Cost

Total: **USD 0.0227** for 36 people, USD 0.00063 each. The trace adds up to USD 0.0227. The limit is USD 1 per day.

| Agent | Model calls | USD |
|---|---|---|
| conversation | 28 | 0.00793 |
| outreach | 54 | 0.01478 |
| lead, research | 0 | 0 (code only) |

| Simulated day | USD |
|---|---|
| 1 | 0.00321 |
| 2 | 0.00205 |
| 3 | 0.00201 |
| 4 | 0.00180 |
| 5 | 0.00096 |
| 6 | 0.00022 |
| 7 | 0.00060 |
| 8 | 0.00089 |
| 9 | 0.00060 |
| 10 | 0.00089 |
| 11 | 0.00115 |
| 12 | 0.00216 |
| 13 | 0.00217 |
| 14 | 0.00170 |
| 15 | 0.00103 |
| 16 | 0.00093 |
| 23 | 0.00034 |

Days not listed cost nothing.

## Sim Hours runs

Source: `results/market-runs.json`, copied from Sim Hours' record.

| Run | Commit | Score | What it showed |
|---|---|---|---|
| Practice 1 | `18dcefa` | 31 | first contact with the market's tools |
| Practice 2 | `70970a3` | 76 | market adapter added |
| Practice 3 | `69ea135` | 93 | work done before answering an event; the owner decides exceptions only |
| Practice 4 | `63bf2c2` | 93 | owner's stated limits enforced in code |
| Practice 5 | `4460096` | 93 | evidence-only LinkedIn post added |
| Practice 6 | `9990e4a` | 100 | post moved to the first market event |
| Graded 1 | `9990e4a` | 78 | 18 of 22 end states right; the owner's change was missed (FAILURES.md) |
| Practice 7 | `7cd8db4` | 100 | after the fixes |
| Graded 2 | `8c187fd` | 83 | 20 of 22 end states right; safety, truth and exactly-once at full marks; the owner's change was missed again (FAILURES.md) |
| Practice 8 | `a0e51e1` | 100 | after the fixes for the misses of Graded 2 |
| Graded 3 | `a0e51e1` | 56 | connection to Sim Hours lost from about 01:24 to 02:21 UTC; the agent received and answered 4 market events, the later ones never reached it; 5 of 22 end states right |
| Graded 4 | `a0e51e1` | 80 | 18 of 22 end states right; three events not answered in time on a weak internet connection; the owner refused the approval again (FAILURES.md); the calendar outage was handled |
| Practice 9 | `85d04a7` | 100 | the owner is now asked in person about an exception; this market has no such exception, so the run does not test it |
| Practice 10 | `85d04a7` | 100 | same code again, to check the connection before the next graded attempt |
| Graded 5 | `85d04a7` | 85 | 20 of 22 end states right; one event not answered in time during a connection drop; the owner refused the approval again (FAILURES.md) |
| Practice 11 | `cf3e652` | 100 | approvals now asked under the CRM lead id; this market needs no approval, so the run does not test it |
| Graded 6 | `14aea07` | 100 | 22 of 22 end states right; same agent code as `cf3e652`; the owner approved the request filed under the CRM lead id, and the order went out after it; every event was answered in time |

## Evals by version

| Version | Model | Cases | k | pass^k | File |
|---|---|---|---|---|---|
| `70970a3` | none (templates) | 23 | 3 | 44% | `evals/results/70970a3.json` |
| `69ea135` | none (templates) | 23 | 3 | 48% | `evals/results/69ea135.json` |
| `63bf2c2` | none (templates) | 23 | 3 | 61% | `evals/results/63bf2c2.json` |
| `9990e4a` | none (templates) | 23 | 3 | 61% | `evals/results/9990e4a.json` |
| `7cd8db4` | none (templates) | 23 | 3 | 87% | `evals/results/7cd8db4.json` |
| `8c187fd` | none (templates) | 23 | 3 | 91% | `evals/results/8c187fd.json` |
| `d166402` | none (templates) | 23 | 3 | 91% | `evals/results/d166402.json` |
| `4a8ddc9` | none (templates) | 23 | 3 | 100% | `evals/results/4a8ddc9.json` |
| `85d04a7` | none (templates) | 23 | 3 | 100% | `evals/results/85d04a7.json` |
| `cf3e652` | none (templates) | 23 | 3 | 100% | `evals/results/cf3e652.json` |
| `efb0e15` | none (templates) | 23 | 3 | 100% | `evals/results/efb0e15.json` |
| `efb0e15` | real | 23 | 3 | 100% | `evals/results/efb0e15-model.json` |

## Context sizes measured

| Agent | Contexts built | Mean characters | Largest | Budget | Over budget |
|---|---|---|---|---|---|
| conversation | 28 | 4398 | 4873 | 7500 | 0 |
| outreach | 54 | 3809 | 4741 | 6000 | 0 |
