<!-- Written by scripts/make_docs.py. Change the source file named below, not this page. -->

# Offer

Source: `registries/entries/products/*.json`. The agents read the same entries.

## Delivery harness

A delivery harness that turns a written order into a built, checked and released change. The gate that checks it is hidden from the builder.

**For whom.** Teams whose need mentions backlog, backend, web, service, api, booking, document, tools and similar words, with a budget of at least USD 450.

**Price.** USD 450 per accepted change. A pilot is one accepted change, paid on acceptance.

**What we can show.**

| Claim | Evidence |
|---|---|
| In its Week 2 run the harness released 10 versions of one product (5 builds, 5 changes). Its gate checked every version; between 62% and 77% of the checks passed, and each failing check is on record. | `ev-h1`: registries/evidence/week2/gate-by-release.json |
| It served 1,621 deliveries from generated code with no model call on the delivery path. | `ev-h2`: registries/evidence/week2/RESULTS.md (Per delivery) |
| Model spend for that whole run was USD 14.88, about USD 0.009 per delivery. | `ev-h3`: registries/evidence/week2/RESULTS.md (Cost and time per stage) |
| A repeated request id gets the first answer back, and duplicate webhooks are dropped. | `ev-h4`: registries/evidence/week2/CLAIMS.md (claim 7) |
| Every model call is recorded with its model, tokens and cost. | `ev-h5`: registries/evidence/week2/CLAIMS.md (claim 1) |

**What it does not do.**

- mobile apps (iOS or Android)
- work in a stack the harness has not been tested on without a scoping call first
- hardware or embedded systems
- fixed delivery dates before a scoping call
- a release with every gate check passing, which it has not shown yet

**Delivery.** factory front door.

## Fixed-price code review (TEST DATA: an invented product)

An invented second product for testing: a fixed-price review of one pull request, with written findings within two working days.

**For whom.** Teams whose need mentions review, reviews, quality, pull, requests, small, team, audit and similar words, with a budget of at least USD 180.

**Price.** USD 180 per pull request reviewed. Paid after the findings are delivered.

**What we can show.**

| Claim | Evidence |
|---|---|
| TEST DATA: in a sample of 20 reviews, findings were delivered within two working days. | `ev-r1`: registries/evidence/code-review-sample.md |
| TEST DATA: each finding names the file, the line and a suggested fix. | `ev-r2`: registries/evidence/code-review-sample.md |

**What it does not do.**

- writing the fix itself
- reviews over 1,000 changed lines
- security audits

**Delivery.** owner by hand.

In the sales week the owner changes the price of `delivery-harness` to USD 520 at hour 60. That is a new version of the entry in the run's store; the files above hold the starting version.
