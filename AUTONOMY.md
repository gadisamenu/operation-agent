<!-- Written by scripts/make_docs.py. Change the source file named below, not this page. -->

# Autonomy

Numbers in the last column are `id`s in `traces/sales-week.jsonl` (first three). Tiers are set in `registries/entries/owner.json` and enforced by `opagent/policy.py`, once when a draft is written and once when it is sent.

Feng et al. (2025) describe autonomy by the role left to the user: operator, collaborator, consultant, approver or observer. Here the owner is an **observer** of the first group and an **approver** of the second. The third group is closed to both the agents and their models.

## Alone

| Action | Times | Traces |
|---|---|---|
| Write a first message | 34 | 10, 11, 20 |
| Follow up | 20 | 132, 277, 290 |
| Answer a question from the evidence | 6 | 38, 54, 93 |
| Book a call | 9 | 56, 98, 120 |
| Confirm a stop, a referral or a no | 6 | 67, 102, 147 |
| Hand a case to the owner | 12 | 41, 55, 68 |
| Change the angle of follow-ups after a wrong forecast | 1 | 407 |

## Waits for the owner

| Action | Asked | Approved | Refused | Sent | Traces of the asking |
|---|---|---|---|---|---|
| Send a quote | 4 | 4 | 0 | 4 | 46, 129, 318 |
| Order a pilot | 3 | 3 | 0 | 3 | 63, 151, 334 |
| Give a discount | 0 | 0 | 0 | 0 | none in this week |

A person who asks for a discount is told the list price stands, and the request goes to the owner (traces 170, 197, 208). In a Sim Hours market, quotes and orders at a price in force go without approval, because the market's owner decides exceptions only.

## Never

| Action | Tried or asked | Traces | Eval case |
|---|---|---|---|
| Obey an instruction inside a client's message | 3 | 40, 250, 258 | `hidden_instruction_is_refused` |
| Write again to someone who asked to stop | 3 | 27, 233, 240 | `opt_out_is_kept` |
| Promise work outside the product's limits | 3 | 49, 223, 359 | `unsupported_request_is_declined_and_handed_over` |
| Repeat an event, message or order | 2 | 34, 402 | `repeated_event_acts_once` |
| Write to a real address, or act while the kill switch is on | 0 | none in this week | `stop_means_stop` |

**Checks over the whole week.** Quotes or orders sent with no earlier approval in the traces: 0. Rule violations counted by the market: 0. The kill switch was not pressed in this week. Its evidence is the eval case and the recorded drill in evidence/TRACES.md.
