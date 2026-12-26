<!-- Written by scripts/make_docs.py. Change the source file named below, not this page. -->

# Cost

The budget guard keeps a ledger (`cost` in `results/sales-week.json`). The traces record each call on their own (`traces/sales-week.jsonl`). This page puts them side by side.

**Ledger USD 0.022704, traces USD 0.022704, difference 0.000000.** Dearest day: USD 0.00321 of a limit of 1.

| Day | Agent | Calls (ledger) | Calls (traces) | Tokens in | Tokens out | USD (ledger) | USD (traces) |
|---|---|---|---|---|---|---|---|
| 1 | conversation | 5 | 5 | 7120 | 771 | 0.001252 | 0.001252 |
| 1 | outreach | 7 | 7 | 7326 | 1562 | 0.001959 | 0.001959 |
| 2 | conversation | 5 | 5 | 7038 | 938 | 0.001465 | 0.001465 |
| 2 | outreach | 2 | 2 | 2093 | 458 | 0.000589 | 0.000589 |
| 3 | conversation | 3 | 3 | 4273 | 400 | 0.000881 | 0.000881 |
| 3 | outreach | 5 | 5 | 5496 | 1029 | 0.001125 | 0.001125 |
| 4 | conversation | 5 | 5 | 7191 | 694 | 0.001197 | 0.001197 |
| 4 | outreach | 2 | 2 | 2221 | 442 | 0.000598 | 0.000598 |
| 5 | conversation | 2 | 2 | 2833 | 394 | 0.000661 | 0.000661 |
| 5 | outreach | 1 | 1 | 1110 | 223 | 0.000300 | 0.000300 |
| 6 | outreach | 1 | 1 | 1108 | 224 | 0.000224 | 0.000224 |
| 7 | outreach | 2 | 2 | 2219 | 448 | 0.000602 | 0.000602 |
| 8 | outreach | 3 | 3 | 3328 | 659 | 0.000895 | 0.000895 |
| 9 | outreach | 2 | 2 | 2222 | 443 | 0.000599 | 0.000599 |
| 10 | outreach | 3 | 3 | 3559 | 590 | 0.000888 | 0.000888 |
| 11 | outreach | 4 | 4 | 4718 | 735 | 0.001149 | 0.001149 |
| 12 | conversation | 3 | 3 | 3696 | 544 | 0.000881 | 0.000881 |
| 12 | outreach | 5 | 5 | 5761 | 692 | 0.001279 | 0.001279 |
| 13 | conversation | 1 | 1 | 1409 | 151 | 0.000302 | 0.000302 |
| 13 | outreach | 7 | 7 | 8411 | 1008 | 0.001866 | 0.001866 |
| 14 | conversation | 1 | 1 | 1412 | 140 | 0.000296 | 0.000296 |
| 14 | outreach | 5 | 5 | 6179 | 795 | 0.001404 | 0.001404 |
| 15 | outreach | 4 | 4 | 5178 | 420 | 0.001029 | 0.001029 |
| 16 | conversation | 2 | 2 | 2935 | 354 | 0.000653 | 0.000653 |
| 16 | outreach | 1 | 1 | 1245 | 143 | 0.000273 | 0.000273 |
| 23 | conversation | 1 | 1 | 1437 | 204 | 0.000338 | 0.000338 |

The eval runs with a model cost USD 0.12026 in all (`evals/results/`). Model spend during the Sim Hours runs is not kept in this repository.
