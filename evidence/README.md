<!-- Written by scripts/make_docs.py. Change the source file named below, not this page. -->

# Evidence

These pages show the repository's JSON records as Markdown. A script writes them, and `python3 scripts/make_docs.py --check` fails if one differs from its source.

| Question | Page | Source |
|---|---|---|
| What does each agent see, and what is each product and rule? | [REGISTRIES.md](REGISTRIES.md) | `registries/` |
| What did the system do, and why? Restart, approvals, refused instructions, kill switch | [TRACES.md](TRACES.md) | `traces/` |
| Every step of the sales week | [TRACE-ALL.md](TRACE-ALL.md) | `traces/sales-week.jsonl` |
| What was remembered, replaced and forgotten? | [MEMORY.md](MEMORY.md) | `memory/`, `results/drill.json` |
| How were versions scored? One agent or several? | [EVALS.md](EVALS.md) | `evals/results/` |
| How was the second product sold? | [SECOND-PRODUCT.md](SECOND-PRODUCT.md) | `results/sales-week.json`, `traces/` |
| What did it cost? | [COST.md](COST.md) | `results/sales-week.json`, `traces/` |
