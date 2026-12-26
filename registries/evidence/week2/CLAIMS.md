# Claims from Week 2 that this offer uses

Copied word for word from the Week 2 repository; the other claims and the run notes are left out.

| # | claim | backing file |
|---|---|---|
| 1 | Every model call is recorded with stage, model, tokens, USD (when reported) and time. | src/llm.js (`ledger`), ledger/ledger.jsonl |
| 5 | A release goes through a gate; money checks run three times and must repeat identically. | src/gate.js (`runChecks`), checks repo `gate-<version>.json` (PENDING: first real records come from the Friday run) |
| 7 | Repeated request ids return the first answer and duplicate webhooks are dropped. | template/server.js |

## Known gap that matters here

3. **The gate can fail open.** If checks still fail after the allowed fix rounds, the release goes live marked `failed-open` (the first release must serve something). That means a release can ship with known failing checks.
