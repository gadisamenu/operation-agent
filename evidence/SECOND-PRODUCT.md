<!-- Written by scripts/make_docs.py. Change the source file named below, not this page. -->

# The second product

`code-review` is an invented product (TEST DATA). It is described in one registry file, `registries/entries/products/code-review.json`, with an invented evidence file. The entry is shown in [REGISTRIES.md](REGISTRIES.md). Sources here: `results/sales-week.json`, `traces/sales-week.jsonl`.

## People matched to it

| Person | Company | Ended as | Reason |
|---|---|---|---|
| hugo | Larkspur | pilot_ordered | order pilot-74f64163d6aae518 |
| nadine | Foxglove | call_booked | call at week-2 Tue 15:00 UTC |
| oleg | Duskvale | handed_to_owner | asked for security audits, which Fixed-price code review cannot do |

## The whole exchange with hugo, who ordered a pilot

| Hour | From | Text |
|---|---|---|
| 268 | we | **Fixed-price code review for Larkspur** Hi Hugo, An invented second product for testing: a fixed-price review of one pull request, with written findings within two working days. TEST DATA: in a sample of 20 reviews, findings were delivered within two working days. Would a 20-minute call next week be useful? Operator agent for Noor |
| 273 | hugo | What does one review cost? |
| 276 | we | **Price for Fixed-price code review** Fixed-price code review Price: USD 180 per pull request reviewed. Paid after the findings are delivered. Would you like to go ahead, or book a call with the owner? |
| 282 | hugo | We have decided to go ahead: please start a pilot for one pull request review. |

| Order field | Value |
|---|---|
| order_id | pilot-74f64163d6aae518 |
| kind | review |
| client_name | Larkspur |
| product_id | code-review |
| request_text | Pilot of Fixed-price code review for Larkspur: a second opinion: reviews of pull requests for quality before release. The client wrote: We have decided to go ahead: please start a pilot for one pull request review. |
| prospect | hugo |
| lead_id | hugo |
| start_week | week-2 |
| price_cents | 18000 |
| approval_id | appr-8ef05e864d |
| state | queued |

| id | Hour | Trigger | Agent | Context read (source and characters) | Action | Reason |
|---|---|---|---|---|---|---|
| 311 | 268 | prospect.new:prospect:hugo | research | none (code) | fit:code-review | 6 matching need words |
| 312 | 268 | prospect.new:prospect:hugo | outreach | registry:owner@v1 1227, memory:business 198, registry:product/code-review@v1 815, pipeline:hugo 110, memory:prospect:hugo 438, outbox:sent:hugo 2 | draft:first_touch | product code-review v1 [model draft overclaimed or was empty; evidence template used] |
| 313 | 268 | prospect.new:prospect:hugo | policy | none (code) | first_touch:ready | tier alone |
| 314 | 268 | dispatch | engine | none (code) | sent:first_touch | to hugo key 632ed6f54276ee07f7e6 |
| 316 | 273 | mail.reply:reply:hugo:1 | conversation | registry:owner@v1 1227, memory:business 198, registry:product/code-review@v1 815, pipeline:hugo 114, memory:prospect:hugo 599, outbox:sent:hugo 341, event:text 60 | read:price | classified the reply |
| 317 | 273 | mail.reply:reply:hugo:1 | policy | none (code) | quote:pending_approval | tier owner |
| 318 | 273 | approvals | engine | none (code) | approval_requested:quote | owner tier |
| 319 | 276 | approval:appr-a7461cf804 | engine | none (code) | owner_approved:quote | Price as listed. |
| 322 | 276 | dispatch | engine | none (code) | sent:quote | to hugo key a7461cf8042725b69ce8 |
| 330 | 282 | mail.reply:reply:hugo:2 | conversation | registry:owner@v1 1227, memory:business 198, registry:product/code-review@v1 815, pipeline:hugo 113, memory:prospect:hugo 789, outbox:sent:hugo 539, event:text 112 | read:yes_pilot | classified the reply |
| 331 | 282 | mail.reply:reply:hugo:2 | conversation | none (code) | draft_rejected | model answer overclaimed; evidence-only answer or owner instead |
| 332 | 282 | mail.reply:reply:hugo:2 | pilot | none (code) | draft:pilot_order | order_id pilot-74f64163d6aae518 saved before any call |
| 333 | 282 | mail.reply:reply:hugo:2 | policy | none (code) | pilot_order:pending_approval | tier owner |
| 334 | 282 | approvals | engine | none (code) | approval_requested:pilot_order | owner tier |
| 340 | 285 | approval:appr-8ef05e864d | engine | none (code) | owner_approved:pilot_order | Go ahead. |
| 341 | 285 | dispatch | engine | none (code) | sent:pilot_order | to hugo key 8ef05e864d460827be25 |
| 353 | 291 | order.status:order:pilot-74f64163d6aae518:live | lead | none (code) | route->pilot | event order.status for - |
| 354 | 291 | order.status:order:pilot-74f64163d6aae518:live | pilot | none (code) | pilot_status:live | order pilot-74f64163d6aae518 |
