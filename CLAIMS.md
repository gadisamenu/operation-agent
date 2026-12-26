# Claims

Each claim names the file that backs it. RESULTS.md, AUTONOMY.md, OFFER.md, RULES.md and the pages in [evidence/](evidence/README.md) are written from those files by `scripts/make_docs.py`; `--check` fails if one is out of date. The last column links the page that shows the file.

| # | Claim | File | Readable page |
|---|---|---|---|
| 1 | The sales week ran for four weeks against 31 teams and 36 people, all invented | `market/people.json`, `market/owner_script.json`, `results/sales-week.json` | [RESULTS](RESULTS.md) |
| 2 | The goal, its weekly value, the messages, opt-outs, orders and costs in RESULTS.md | `results/sales-week.json`, `traces/sales-week.jsonl` | [RESULTS](RESULTS.md), [COST](evidence/COST.md) |
| 3 | Nobody who asked to stop was written to again | `results/sales-week.json` (`market.violations`) | [TRACES](evidence/TRACES.md) |
| 4 | A crash after a send repeated nothing | `results/sales-week.json` (`restart`, `market.mail`, `market.orders`), traces `process_crashed` and `process_restarted` | [TRACES](evidence/TRACES.md) |
| 5 | Each quote and order in the sales week was approved first | `traces/sales-week.jsonl`, checked in AUTONOMY.md | [AUTONOMY](AUTONOMY.md), [TRACES](evidence/TRACES.md) |
| 6 | Each evidence line in the offer has a record | `registries/evidence/` | [OFFER](OFFER.md) |
| 7 | Six interim scenarios fail without their safeguard and pass with it, 5 trials each | `evals/results/interim-before-after.json` | [EVALS](evidence/EVALS.md) |
| 8 | Pass^3 on 23 cases, without a model, for 11 versions, as listed in RESULTS.md | `evals/results/`, one file per version | [EVALS](evidence/EVALS.md) |
| 9 | The split into agents costs less per call, and does not read or draft better | `evals/results/one-vs-several.json` | [EVALS](evidence/EVALS.md) |
| 10 | A second product is sold from its registry entry alone | `registries/entries/products/code-review.json`, eval `second_product_from_its_entry_alone`, and its messages in `results/sales-week.json` | [SECOND-PRODUCT](evidence/SECOND-PRODUCT.md) |
| 11 | Sim Hours scores | `results/market-runs.json` | [RESULTS](RESULTS.md) |
| 12 | The kill switch held every message to a client through a restart, and each went once after the release. An entry the client's answer made useless was forgotten | `traces/drill.jsonl`, `results/drill.json` | [TRACES](evidence/TRACES.md), [MEMORY](evidence/MEMORY.md) |

## Known gaps

**The evidence**

1. **I wrote both the market and the agent.** The clients in `market/` reply from a script, so the sales week shows that the system keeps its rules, not that it can sell.
2. **The eval cases were written alongside the fixes.** Older versions score low partly because the cases were chosen from their failures.
3. **"Before" for the interim scenarios removes a safeguard.** It is not an older version.
4. **The comparison of one agent and several is small**: 16 replies, one model, one kind of task.
5. **Practice run 1 on Sim Hours includes calls I made by hand** to read the market's tools.

6. **The history was rewritten once, on 26 December, before it was published.** Tests and eval cases had quoted text from the Sim Hours markets. That text was replaced with invented text in every commit, so commit hashes changed and all evals were run again. Outside tests and evals only comments changed.
7. **The owner's rule change was handled correctly in one graded attempt of six.** Scores were 78, 83, 56, 80, 85 and 100. In attempts 2, 4 and 5 our agent asked for the written approval the new rule needs, and the owner refused each time. In attempt 3 the connection was lost before the event. In attempt 6 the request's subject was the CRM lead id, the owner approved it, and the order went out. That is one success, in a market we had already played five times, so it does not show how the agent does in a new one. Our eval for this case passed through all the refusals, because it only checks what we ask.

**The system**

8. **Most model drafts are thrown away.** In the sales week a template replaced the draft in 47 of 82 model calls, because it overclaimed, cited nothing or was empty (`traces/sales-week.jsonl`, reason "template used"). The messages are correct but plain.
9. **Rules in words are read by patterns.** `opagent/rules.py` understands plain wording of start weeks, sizes and discounts. When it cannot read a restriction, the order waits for the owner.
10. **An instruction in a message is found by patterns too.** New wording may pass the check. It could then change a draft, but not a price, a tier or a tool call, because the model has none of these.
11. **After approval of a small company's order, the quote and the order go out together.** The client does not confirm the price in between.
    A price change has the same weakness. In the sales week Imani was quoted USD 450, the owner raised the price to USD 520, and Imani then said yes. The order went out at USD 520, approved by the owner, and nobody told Imani about the new price ([TRACES](evidence/TRACES.md)). A new quote should go out first. This is not fixed.
12. **The owner's decisions are stored but do not teach the system anything.** Only the forecast changes later work, and it changes one thing: the angle of follow-ups.
13. **Exactly once depends on the receiver.** After a crash we send again with the same key. A mail service that ignores the key would deliver twice.
14. **A slow connection hurts a live session.** An event must be answered inside its limit. In graded attempt 2 two questions to the owner's people timed out and were asked again later. Attempt 3 lost the connection for about 57 minutes, and attempt 4 missed three events on a line that was losing packets. Attempt 5 missed one event the same way. In attempt 6 every event was answered in time.
15. **Forgetting is not erasure.** A forgotten entry is no longer read but stays in the file.
16. **The CRM's discount step has never run against the real market**, only in our tests.
17. **Orders do not reach a running delivery harness.** They carry the fields of Factory contract v1 and go to a simulated channel.

**The offer**

18. **Every Week 2 release went live with failing checks**: 23% to 38% of the gate's checks failed on each. The offer says so. Those releases came from one simulated client.
19. **The second product is invented**, and so are its evidence figures. Both are marked TEST DATA.

## Note to the owner

You can let this run alone on first messages, follow-ups, answers and bookings in a sandbox. Keep your approval on every price, order and discount.

Before it writes to a real person, I would want three things:

1. **A market somebody else wrote**, with replies the system was not built around.
2. **A mail service tested for repeated keys**, since that is what stops a second copy after a crash.
3. **A read of 50 of its drafts by you.** The checks catch wrong claims. They do not tell you if a message is worth answering.

The largest risk is the product, not the seller: the harness has shipped only with failing checks. I would fix that before selling a pilot. If something looks wrong, the kill switch stops every message and order until you release it.
