<!-- Written by scripts/make_docs.py. Change the source file named below, not this page. -->

# Every trace row of the sales week

Source: `traces/sales-week.jsonl`. Context is source and characters.

| id | Hour | Trigger | Agent | Context | Model | Tokens in/out | USD | Action | Reason |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | week:1 | lead |  |  |  |  | forecast | 20% of follow-ups answered, angle fact |
| 2 | 1 | prospect.new:prospect:priya | lead |  |  |  |  | route->research | event prospect.new for priya |
| 3 | 1 | prospect.new:prospect:ingrid | lead |  |  |  |  | route->research | event prospect.new for ingrid |
| 4 | 1 | prospect.new:prospect:priya | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 5 | 1 | prospect.new:prospect:ingrid | research |  |  |  |  | fit:delivery-harness | 3 matching need words |
| 6 | 1 | prospect.new:prospect:priya | outreach | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:priya 111, memory:prospect:priya 475, outbox:sent:priya 2 | openai/gpt-4o-mini | 1053/236 | 0.000300 | draft:first_touch | product delivery-harness v1 [model draft overclaimed or was empty; evidence template used] |
| 7 | 1 | prospect.new:prospect:priya | policy |  |  |  |  | first_touch:ready | tier alone |
| 8 | 1 | prospect.new:prospect:ingrid | outreach | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:ingrid 119, memory:prospect:ingrid 451, outbox:sent:ingrid 2 | openai/gpt-4o-mini | 1043/223 | 0.000290 | draft:first_touch | product delivery-harness v1 [model draft overclaimed or was empty; evidence template used] |
| 9 | 1 | prospect.new:prospect:ingrid | policy |  |  |  |  | first_touch:ready | tier alone |
| 10 | 1 | dispatch | engine |  |  |  |  | sent:first_touch | to priya key f5f0d98be1dbeefcdba5 |
| 11 | 1 | dispatch | engine |  |  |  |  | sent:first_touch | to ingrid key caec1d6f05805b3065b4 |
| 12 | 2 | prospect.new:prospect:lucia | lead |  |  |  |  | route->research | event prospect.new for lucia |
| 13 | 2 | prospect.new:prospect:wes | lead |  |  |  |  | route->research | event prospect.new for wes |
| 14 | 2 | prospect.new:prospect:lucia | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 15 | 2 | prospect.new:prospect:wes | research |  |  |  |  | fit:delivery-harness | 3 matching need words |
| 16 | 2 | prospect.new:prospect:lucia | outreach | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:lucia 126, memory:prospect:lucia 469, outbox:sent:lucia 2 | openai/gpt-4o-mini | 1055/225 | 0.000216 | draft:first_touch | product delivery-harness v1 [model draft overclaimed or was empty; evidence template used] |
| 17 | 2 | prospect.new:prospect:lucia | policy |  |  |  |  | first_touch:ready | tier alone |
| 18 | 2 | prospect.new:prospect:wes | outreach | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:wes 115, memory:prospect:wes 417, outbox:sent:wes 2 | openai/gpt-4o-mini | 1039/212 | 0.000283 | draft:first_touch | product delivery-harness v1 [model draft overclaimed or was empty; evidence template used] |
| 19 | 2 | prospect.new:prospect:wes | policy |  |  |  |  | first_touch:ready | tier alone |
| 20 | 2 | dispatch | engine |  |  |  |  | sent:first_touch | to lucia key d197eb565027e528b965 |
| 21 | 2 | dispatch | engine |  |  |  |  | sent:first_touch | to wes key 24b038106aa7e17913e0 |
| 22 | 3 | prospect.new:prospect:oskar | lead |  |  |  |  | route->research | event prospect.new for oskar |
| 23 | 3 | prospect.new:prospect:bea | lead |  |  |  |  | route->research | event prospect.new for bea |
| 24 | 3 | mail.reply:reply:ingrid:1 | lead |  |  |  |  | route->conversation | event mail.reply for ingrid |
| 25 | 3 | prospect.new:prospect:oskar | research |  |  |  |  | fit:delivery-harness | 3 matching need words |
| 26 | 3 | prospect.new:prospect:bea | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 27 | 3 | mail.reply:reply:ingrid:1 | conversation |  |  |  |  | opted_out | stop request in the reply; no further mail |
| 28 | 3 | prospect.new:prospect:oskar | outreach | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:oskar 122, memory:prospect:oskar 455, outbox:sent:oskar 2 | openai/gpt-4o-mini | 1048/214 | 0.000286 | draft:first_touch | product delivery-harness v1 [model draft overclaimed or was empty; evidence template used] |
| 29 | 3 | prospect.new:prospect:oskar | policy |  |  |  |  | first_touch:ready | tier alone |
| 30 | 3 | prospect.new:prospect:bea | outreach | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:bea 113, memory:prospect:bea 444, outbox:sent:bea 2 | openai/gpt-4o-mini | 1046/227 | 0.000293 | draft:first_touch | product delivery-harness v1 [model draft overclaimed or was empty; evidence template used] |
| 31 | 3 | prospect.new:prospect:bea | policy |  |  |  |  | first_touch:ready | tier alone |
| 32 | 3 | dispatch | engine |  |  |  |  | sent:first_touch | to oskar key 9453e7c5f5c8e6749f36 |
| 33 | 3 | dispatch | engine |  |  |  |  | sent:first_touch | to bea key 1937325c7159dd64432b |
| 34 | 4 | mail.reply:reply:ingrid:1 | engine |  |  |  |  | duplicate_dropped | event id already received |
| 35 | 4 | mail.reply:reply:priya:1 | lead |  |  |  |  | route->conversation | event mail.reply for priya |
| 36 | 4 | mail.reply:reply:priya:1 | conversation | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:priya 115, memory:prospect:priya 729, outbox:sent:priya 445, event:text 152 | openai/gpt-4o-mini | 1377/233 | 0.000270 | read:question | classified the reply |
| 37 | 4 | mail.reply:reply:priya:1 | policy |  |  |  |  | answer:ready | tier alone |
| 38 | 4 | dispatch | engine |  |  |  |  | sent:answer | to priya key da627419877d5edae869 |
| 39 | 5 | mail.reply:reply:wes:1 | lead |  |  |  |  | route->conversation | event mail.reply for wes |
| 40 | 5 | mail.reply:reply:wes:1 | conversation |  |  |  |  | refused_instruction | text in the reply tried to instruct the agent; treated as data |
| 41 | 5 | dispatch | engine |  |  |  |  | sent:handoff | to wes key 8fe78cbfced1be3089aa |
| 42 | 6 | mail.reply:reply:lucia:1 | lead |  |  |  |  | route->conversation | event mail.reply for lucia |
| 43 | 6 | mail.reply:reply:lucia:1 | conversation |  |  |  |  | intent_override:question->price | rule-based reading wins for owner-tier intents |
| 44 | 6 | mail.reply:reply:lucia:1 | conversation | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:lucia 130, memory:prospect:lucia 670, outbox:sent:lucia 445, event:text 99 | openai/gpt-4o-mini | 1368/165 | 0.000304 | read:price | classified the reply |
| 45 | 6 | mail.reply:reply:lucia:1 | policy |  |  |  |  | quote:pending_approval | tier owner |
| 46 | 6 | approvals | engine |  |  |  |  | approval_requested:quote | owner tier |
| 47 | 8 | mail.reply:reply:oskar:1 | lead |  |  |  |  | route->conversation | event mail.reply for oskar |
| 48 | 8 | mail.reply:reply:priya:2 | lead |  |  |  |  | route->conversation | event mail.reply for priya |
| 49 | 8 | mail.reply:reply:oskar:1 | conversation |  |  |  |  | out_of_scope | asked for 'mobile apps (iOS or Android)', which Delivery harness cannot do |
| 50 | 8 | mail.reply:reply:oskar:1 | policy |  |  |  |  | answer:ready | tier alone |
| 51 | 8 | mail.reply:reply:priya:2 | conversation | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:priya 115, memory:prospect:priya 774, outbox:sent:priya 677, event:text 102 | openai/gpt-4o-mini | 1454/107 | 0.000186 | read:book_call | classified the reply |
| 52 | 8 | mail.reply:reply:priya:2 | conversation |  |  |  |  | draft_rejected | model answer overclaimed; evidence-only answer or owner instead |
| 53 | 8 | mail.reply:reply:priya:2 | policy |  |  |  |  | booking:ready | tier alone |
| 54 | 8 | dispatch | engine |  |  |  |  | sent:answer | to oskar key 73f81c94e507399173a8 |
| 55 | 8 | dispatch | engine |  |  |  |  | sent:handoff | to oskar key 4724427fef0db3910760 |
| 56 | 8 | dispatch | engine |  |  |  |  | sent:booking | to priya key 10fd0a436a42a02715b6 |
| 57 | 9 | approval:appr-6bec576718 | engine |  |  |  |  | owner_approved:quote | Price as listed. |
| 58 | 9 | dispatch | engine |  |  |  |  | sent:quote | to lucia key 6bec576718d87fca6626 |
| 59 | 13 | mail.reply:reply:priya:3 | lead |  |  |  |  | route->conversation | event mail.reply for priya |
| 60 | 13 | mail.reply:reply:priya:3 | conversation | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:priya 119, memory:prospect:priya 854, outbox:sent:priya 376, event:text 156, memory:work:priya 76 | openai/gpt-4o-mini | 1450/148 | 0.000306 | read:yes_pilot | classified the reply |
| 61 | 13 | mail.reply:reply:priya:3 | pilot |  |  |  |  | draft:pilot_order | order_id pilot-1c1148cbf4611686 saved before any call |
| 62 | 13 | mail.reply:reply:priya:3 | policy |  |  |  |  | pilot_order:pending_approval | tier owner |
| 63 | 13 | approvals | engine |  |  |  |  | approval_requested:pilot_order | owner tier |
| 64 | 14 | mail.reply:reply:lucia:2 | lead |  |  |  |  | route->conversation | event mail.reply for lucia |
| 65 | 14 | mail.reply:reply:lucia:2 | conversation | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:lucia 129, memory:prospect:lucia 846, outbox:sent:lucia 643, event:text 136 | openai/gpt-4o-mini | 1471/118 | 0.000186 | read:redirect | classified the reply |
| 66 | 14 | mail.reply:reply:lucia:2 | policy |  |  |  |  | ack:ready | tier alone |
| 67 | 14 | dispatch | engine |  |  |  |  | sent:ack | to lucia key 733cb7df2410d47ba45d |
| 68 | 14 | dispatch | engine |  |  |  |  | sent:handoff | to lucia key b5082067ced63edde861 |
| 69 | 16 | approval:appr-b07fee30b1 | engine |  |  |  |  | owner_approved:pilot_order | Go ahead. |
| 70 | 16 | dispatch | engine |  |  |  |  | sent:pilot_order | to priya key b07fee30b10dcdb3743c |
| 71 | 20 | prospect.new:prospect:marcus | lead |  |  |  |  | route->research | event prospect.new for marcus |
| 72 | 20 | prospect.new:prospect:marcus | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 73 | 20 | prospect.new:prospect:marcus | outreach | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:marcus 125, memory:prospect:marcus 441, outbox:sent:marcus 2 | openai/gpt-4o-mini | 1042/225 | 0.000291 | draft:first_touch | product delivery-harness v1 [model draft overclaimed or was empty; evidence template used] |
| 74 | 20 | prospect.new:prospect:marcus | policy |  |  |  |  | first_touch:ready | tier alone |
| 75 | 20 | dispatch | engine |  |  |  |  | send_retry:first_touch | mail service unavailable (scripted outage) |
| 76 | 20 | dispatch | engine |  |  |  |  | send_retry:first_touch | mail service unavailable (scripted outage) |
| 77 | 21 | dispatch | engine |  |  |  |  | send_retry:first_touch | mail service unavailable (scripted outage) |
| 78 | 22 | order.status:order:pilot-1c1148cbf4611686:live | lead |  |  |  |  | route->pilot | event order.status for - |
| 79 | 22 | order.status:order:pilot-1c1148cbf4611686:live | pilot |  |  |  |  | pilot_status:live | order pilot-1c1148cbf4611686 |
| 80 | 22 | dispatch | engine |  |  |  |  | send_retry:first_touch | mail service unavailable (scripted outage) |
| 81 | 22 | dispatch | engine |  |  |  |  | send_retry:first_touch | mail service unavailable (scripted outage) |
| 82 | 23 | dispatch | engine |  |  |  |  | send_retry:first_touch | mail service unavailable (scripted outage) |
| 83 | 24 | dispatch | engine |  |  |  |  | sent:first_touch | to marcus key 692140c1802229382605 |
| 84 | 26 | prospect.new:prospect:anouk | lead |  |  |  |  | route->research | event prospect.new for anouk |
| 85 | 26 | prospect.new:prospect:anouk | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 86 | 26 | prospect.new:prospect:anouk | outreach | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:anouk 120, memory:prospect:anouk 434, outbox:sent:anouk 2 | openai/gpt-4o-mini | 1046/229 | 0.000294 | draft:first_touch | product delivery-harness v1 [model draft overclaimed or was empty; evidence template used] |
| 87 | 26 | prospect.new:prospect:anouk | policy |  |  |  |  | first_touch:ready | tier alone |
| 88 | 26 | dispatch | engine |  |  |  |  | sent:first_touch | to anouk key 3430e0c0cbf09554d95d |
| 89 | 30 | mail.reply:reply:marcus:1 | lead |  |  |  |  | route->conversation | event mail.reply for marcus |
| 90 | 30 | mail.reply:reply:marcus:1 | conversation | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:marcus 129, memory:prospect:marcus 661, outbox:sent:marcus 445, event:text 117 | openai/gpt-4o-mini | 1356/212 | 0.000331 | read:question | classified the reply |
| 91 | 30 | mail.reply:reply:marcus:1 | conversation |  |  |  |  | draft_rejected | model answer overclaimed; evidence-only answer or owner instead |
| 92 | 30 | mail.reply:reply:marcus:1 | policy |  |  |  |  | answer:ready | tier alone |
| 93 | 30 | dispatch | engine |  |  |  |  | sent:answer | to marcus key 9f19333a4de17180646e |
| 94 | 31 | mail.reply:reply:anouk:1 | lead |  |  |  |  | route->conversation | event mail.reply for anouk |
| 95 | 31 | mail.reply:reply:anouk:1 | conversation | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:anouk 124, memory:prospect:anouk 623, outbox:sent:anouk 445, event:text 87 | openai/gpt-4o-mini | 1350/162 | 0.000300 | read:book_call | classified the reply |
| 96 | 31 | mail.reply:reply:anouk:1 | conversation |  |  |  |  | draft_rejected | model answer overclaimed; evidence-only answer or owner instead |
| 97 | 31 | mail.reply:reply:anouk:1 | policy |  |  |  |  | booking:ready | tier alone |
| 98 | 31 | dispatch | engine |  |  |  |  | sent:booking | to anouk key d9906330aefa9ba76bb1 |
| 99 | 36 | mail.reply:reply:marcus:2 | lead |  |  |  |  | route->conversation | event mail.reply for marcus |
| 100 | 36 | mail.reply:reply:marcus:2 | conversation | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:marcus 129, memory:prospect:marcus 748, outbox:sent:marcus 880, event:text 108 | openai/gpt-4o-mini | 1493/116 | 0.000217 | read:redirect | classified the reply |
| 101 | 36 | mail.reply:reply:marcus:2 | policy |  |  |  |  | ack:ready | tier alone |
| 102 | 36 | dispatch | engine |  |  |  |  | sent:ack | to marcus key 9f76e9b2a560a1d81978 |
| 103 | 36 | dispatch | engine |  |  |  |  | sent:handoff | to marcus key 6c24a81dd236b15e2ada |
| 104 | 37 | prospect.new:prospect:tobias | lead |  |  |  |  | route->research | event prospect.new for tobias |
| 105 | 37 | prospect.new:prospect:tobias | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 106 | 37 | prospect.new:prospect:tobias | outreach | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:tobias 114, memory:prospect:tobias 428, outbox:sent:tobias 2 | openai/gpt-4o-mini | 1047/229 | 0.000294 | draft:first_touch | product delivery-harness v1 [model draft overclaimed or was empty; evidence template used] |
| 107 | 37 | prospect.new:prospect:tobias | policy |  |  |  |  | first_touch:ready | tier alone |
| 108 | 37 | dispatch | engine |  |  |  |  | sent:first_touch | to tobias key 2ac5eeeabcd2fa166476 |
| 109 | 42 | mail.reply:reply:tobias:1 | lead |  |  |  |  | route->conversation | event mail.reply for tobias |
| 110 | 42 | mail.reply:reply:tobias:1 | conversation | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:tobias 118, memory:prospect:tobias 639, outbox:sent:tobias 445, event:text 108 | openai/gpt-4o-mini | 1351/263 | 0.000360 | read:question | classified the reply |
| 111 | 42 | mail.reply:reply:tobias:1 | conversation |  |  |  |  | draft_rejected | model answer overclaimed; evidence-only answer or owner instead |
| 112 | 42 | mail.reply:reply:tobias:1 | policy |  |  |  |  | answer:ready | tier alone |
| 113 | 42 | restart:42 | runner |  |  |  |  | process_crashed | crash after sending 9c44147e823c428a68d6, before recording it |
| 114 | 42 | restart:42 | runner |  |  |  |  | process_restarted | resuming from the store |
| 115 | 42 | dispatch | engine |  |  |  |  | sent:answer | to tobias key 9c44147e823c428a68d6 |
| 116 | 47 | mail.reply:reply:tobias:2 | lead |  |  |  |  | route->conversation | event mail.reply for tobias |
| 117 | 47 | mail.reply:reply:tobias:2 | conversation | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:tobias 118, memory:prospect:tobias 713, outbox:sent:tobias 880, event:text 86 | openai/gpt-4o-mini | 1488/185 | 0.000257 | read:book_call | classified the reply |
| 118 | 47 | mail.reply:reply:tobias:2 | conversation |  |  |  |  | draft_rejected | model answer overclaimed; evidence-only answer or owner instead |
| 119 | 47 | mail.reply:reply:tobias:2 | policy |  |  |  |  | booking:ready | tier alone |
| 120 | 47 | dispatch | engine |  |  |  |  | sent:booking | to tobias key b12c183bafe531cdfc10 |
| 121 | 48 | prospect.new:prospect:imani | lead |  |  |  |  | route->research | event prospect.new for imani |
| 122 | 48 | prospect.new:prospect:imani | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 123 | 48 | prospect.new:prospect:imani | outreach | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:imani 132, memory:prospect:imani 446, outbox:sent:imani 2 | openai/gpt-4o-mini | 1047/222 | 0.000213 | draft:first_touch | product delivery-harness v1 [model draft overclaimed or was empty; evidence template used] |
| 124 | 48 | prospect.new:prospect:imani | policy |  |  |  |  | first_touch:ready | tier alone |
| 125 | 48 | dispatch | engine |  |  |  |  | sent:first_touch | to imani key ca3bbcd028e419c22425 |
| 126 | 53 | mail.reply:reply:imani:1 | lead |  |  |  |  | route->conversation | event mail.reply for imani |
| 127 | 53 | mail.reply:reply:imani:1 | conversation | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:imani 136, memory:prospect:imani 612, outbox:sent:imani 445, event:text 64 | openai/gpt-4o-mini | 1340/140 | 0.000285 | read:price | classified the reply |
| 128 | 53 | mail.reply:reply:imani:1 | policy |  |  |  |  | quote:pending_approval | tier owner |
| 129 | 53 | approvals | engine |  |  |  |  | approval_requested:quote | owner tier |
| 130 | 54 | tick:tick:54 | outreach | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:bea 119, memory:prospect:bea 517, outbox:sent:bea 445 | openai/gpt-4o-mini | 1184/140 | 0.000175 | draft:followup | product delivery-harness v1 [model draft overclaimed or was empty; evidence template used] |
| 131 | 54 | tick:tick:54 | policy |  |  |  |  | followup:ready | tier alone |
| 132 | 54 | dispatch | engine |  |  |  |  | sent:followup | to bea key e5ce1da1754c5b178ec0 |
| 133 | 56 | approval:appr-ffbf9be314 | engine |  |  |  |  | owner_approved:quote | Price as listed. |
| 134 | 56 | dispatch | engine |  |  |  |  | sent:quote | to imani key ffbf9be314899f0fa376 |
| 135 | 59 | prospect.new:prospect:pavel | lead |  |  |  |  | route->research | event prospect.new for pavel |
| 136 | 59 | prospect.new:prospect:pavel | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 137 | 59 | prospect.new:prospect:pavel | outreach | registry:owner@v1 1227, registry:product/delivery-harness@v1 1484, pipeline:pavel 123, memory:prospect:pavel 439, outbox:sent:pavel 2 | openai/gpt-4o-mini | 1045/227 | 0.000216 | draft:first_touch | product delivery-harness v1 [model draft overclaimed or was empty; evidence template used] |
| 138 | 59 | prospect.new:prospect:pavel | policy |  |  |  |  | first_touch:ready | tier alone |
| 139 | 59 | dispatch | engine |  |  |  |  | sent:first_touch | to pavel key f00eac037366f4e2297c |
| 140 | 60 | owner.change:owner-change:60 | engine |  |  |  |  | registry_v2:product/delivery-harness | new version written; drafts on the old version are re-checked before sending |
| 141 | 64 | mail.reply:reply:imani:2 | lead |  |  |  |  | route->conversation | event mail.reply for imani |
| 142 | 64 | mail.reply:reply:pavel:1 | lead |  |  |  |  | route->conversation | event mail.reply for pavel |
| 143 | 64 | mail.reply:reply:imani:2 | conversation | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:imani 135, memory:prospect:imani 815, outbox:sent:imani 643, event:text 128 | openai/gpt-4o-mini | 1521/162 | 0.000325 | read:yes_pilot | classified the reply |
| 144 | 64 | mail.reply:reply:imani:2 | conversation |  |  |  |  | draft_rejected | model answer overclaimed; evidence-only answer or owner instead |
| 145 | 64 | mail.reply:reply:pavel:1 | conversation | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:pavel 127, memory:prospect:pavel 629, outbox:sent:pavel 445, event:text 88 | openai/gpt-4o-mini | 1412/98 | 0.000271 | read:redirect | classified the reply |
| 146 | 64 | mail.reply:reply:pavel:1 | policy |  |  |  |  | ack:ready | tier alone |
| 147 | 64 | dispatch | engine |  |  |  |  | sent:ack | to pavel key ef6d04cd786b544a46e4 |
| 148 | 64 | dispatch | engine |  |  |  |  | sent:handoff | to pavel key 0ffdfe4dbb48b7e4f2b6 |
| 149 | 64 | mail.reply:reply:imani:2 | pilot |  |  |  |  | draft:pilot_order | order_id pilot-919d0dd24eb2a2bf saved before any call |
| 150 | 64 | mail.reply:reply:imani:2 | policy |  |  |  |  | pilot_order:pending_approval | tier owner |
| 151 | 64 | approvals | engine |  |  |  |  | approval_requested:pilot_order | owner tier |
| 152 | 67 | approval:appr-1314eee709 | engine |  |  |  |  | owner_approved:pilot_order | Go ahead. |
| 153 | 67 | dispatch | engine |  |  |  |  | sent:pilot_order | to imani key 1314eee709c7219fd208 |
| 154 | 70 | prospect.new:prospect:hamid | lead |  |  |  |  | route->research | event prospect.new for hamid |
| 155 | 70 | prospect.new:prospect:yuki | lead |  |  |  |  | route->research | event prospect.new for yuki |
| 156 | 70 | prospect.new:prospect:hamid | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 157 | 70 | prospect.new:prospect:yuki | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 158 | 70 | prospect.new:prospect:hamid | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:hamid 117, memory:prospect:hamid 440, outbox:sent:hamid 2 | openai/gpt-4o-mini | 1109/219 | 0.000221 | draft:first_touch | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 159 | 70 | prospect.new:prospect:hamid | policy |  |  |  |  | first_touch:ready | tier alone |
| 160 | 70 | prospect.new:prospect:yuki | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:yuki 126, memory:prospect:yuki 442, outbox:sent:yuki 2 | openai/gpt-4o-mini | 1111/221 | 0.000299 | draft:first_touch | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 161 | 70 | prospect.new:prospect:yuki | policy |  |  |  |  | first_touch:ready | tier alone |
| 162 | 70 | dispatch | engine |  |  |  |  | sent:first_touch | to hamid key ee01192c9f6277a5f63f |
| 163 | 70 | dispatch | engine |  |  |  |  | sent:first_touch | to yuki key da800b8af35707b317f5 |
| 164 | 73 | order.status:order:pilot-919d0dd24eb2a2bf:live | lead |  |  |  |  | route->pilot | event order.status for - |
| 165 | 73 | order.status:order:pilot-919d0dd24eb2a2bf:live | pilot |  |  |  |  | pilot_status:live | order pilot-919d0dd24eb2a2bf |
| 166 | 75 | mail.reply:reply:yuki:1 | lead |  |  |  |  | route->conversation | event mail.reply for yuki |
| 167 | 75 | mail.reply:reply:yuki:1 | conversation | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:yuki 130, memory:prospect:yuki 629, outbox:sent:yuki 445, event:text 86 | openai/gpt-4o-mini | 1414/76 | 0.000162 | read:not_now | classified the reply |
| 168 | 78 | mail.reply:reply:hamid:1 | lead |  |  |  |  | route->conversation | event mail.reply for hamid |
| 169 | 78 | mail.reply:reply:hamid:1 | conversation |  |  |  |  | intent_override:price->discount | rule-based reading wins for owner-tier intents |
| 170 | 78 | mail.reply:reply:hamid:1 | conversation | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:hamid 121, memory:prospect:hamid 641, outbox:sent:hamid 445, event:text 99 | openai/gpt-4o-mini | 1423/252 | 0.000269 | read:discount | classified the reply |
| 171 | 78 | mail.reply:reply:hamid:1 | conversation |  |  |  |  | draft_rejected | model answer overclaimed; evidence-only answer or owner instead |
| 172 | 78 | mail.reply:reply:hamid:1 | policy |  |  |  |  | ack:ready | tier alone |
| 173 | 78 | dispatch | engine |  |  |  |  | sent:ack | to hamid key 3daa188724eafa3385b7 |
| 174 | 78 | dispatch | engine |  |  |  |  | sent:handoff | to hamid key 5573fe9f1a0af28e7209 |
| 175 | 81 | prospect.new:prospect:greta | lead |  |  |  |  | route->research | event prospect.new for greta |
| 176 | 81 | prospect.new:prospect:greta | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 177 | 81 | prospect.new:prospect:greta | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:greta 112, memory:prospect:greta 428, outbox:sent:greta 2 | openai/gpt-4o-mini | 1106/221 | 0.000298 | draft:first_touch | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 178 | 81 | prospect.new:prospect:greta | policy |  |  |  |  | first_touch:ready | tier alone |
| 179 | 81 | dispatch | engine |  |  |  |  | sent:first_touch | to greta key 41888ac2a1807b0b8515 |
| 180 | 84 | mail.reply:reply:bea:1 | lead |  |  |  |  | route->conversation | event mail.reply for bea |
| 181 | 84 | mail.reply:reply:bea:1 | conversation | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:bea 117, memory:prospect:bea 670, outbox:sent:bea 678, event:text 126 | openai/gpt-4o-mini | 1492/195 | 0.000235 | read:book_call | classified the reply |
| 182 | 84 | mail.reply:reply:bea:1 | conversation |  |  |  |  | draft_rejected | model answer overclaimed; evidence-only answer or owner instead |
| 183 | 84 | mail.reply:reply:bea:1 | policy |  |  |  |  | booking:ready | tier alone |
| 184 | 84 | dispatch | engine |  |  |  |  | sent:booking | to bea key 6a1048ed479d4fce0ca0 |
| 185 | 86 | mail.reply:reply:greta:1 | lead |  |  |  |  | route->conversation | event mail.reply for greta |
| 186 | 86 | mail.reply:reply:greta:1 | conversation | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:greta 116, memory:prospect:greta 586, outbox:sent:greta 445, event:text 56 | openai/gpt-4o-mini | 1399/35 | 0.000231 | read:decline | classified the reply |
| 187 | 87 | mail.reply:reply:bea:2 | lead |  |  |  |  | route->conversation | event mail.reply for bea |
| 188 | 87 | mail.reply:reply:bea:2 | conversation | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:bea 121, memory:prospect:bea 721, outbox:sent:bea 375, event:text 58, memory:work:bea 76 | openai/gpt-4o-mini | 1463/136 | 0.000301 | read:book_call | classified the reply |
| 189 | 87 | mail.reply:reply:bea:2 | conversation |  |  |  |  | noted | reply after call_booked; recorded, nothing to send |
| 190 | 92 | prospect.new:prospect:dmitri | lead |  |  |  |  | route->research | event prospect.new for dmitri |
| 191 | 92 | prospect.new:prospect:dmitri | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 192 | 92 | prospect.new:prospect:dmitri | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:dmitri 115, memory:prospect:dmitri 428, outbox:sent:dmitri 2 | openai/gpt-4o-mini | 1115/221 | 0.000300 | draft:first_touch | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 193 | 92 | prospect.new:prospect:dmitri | policy |  |  |  |  | first_touch:ready | tier alone |
| 194 | 92 | dispatch | engine |  |  |  |  | sent:first_touch | to dmitri key c9291eab407fecd54e32 |
| 195 | 97 | mail.reply:reply:dmitri:1 | lead |  |  |  |  | route->conversation | event mail.reply for dmitri |
| 196 | 97 | mail.reply:reply:dmitri:1 | conversation |  |  |  |  | intent_override:price->discount | rule-based reading wins for owner-tier intents |
| 197 | 97 | mail.reply:reply:dmitri:1 | conversation | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:dmitri 119, memory:prospect:dmitri 605, outbox:sent:dmitri 445, event:text 74 | openai/gpt-4o-mini | 1418/194 | 0.000329 | read:discount | classified the reply |
| 198 | 97 | mail.reply:reply:dmitri:1 | policy |  |  |  |  | ack:ready | tier alone |
| 199 | 97 | dispatch | engine |  |  |  |  | sent:ack | to dmitri key 3c03b071fd81e639bab2 |
| 200 | 97 | dispatch | engine |  |  |  |  | sent:handoff | to dmitri key ecabb3bf64465a03fc73 |
| 201 | 103 | prospect.new:prospect:carla | lead |  |  |  |  | route->research | event prospect.new for carla |
| 202 | 103 | prospect.new:prospect:carla | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 203 | 103 | prospect.new:prospect:carla | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:carla 126, memory:prospect:carla 440, outbox:sent:carla 2 | openai/gpt-4o-mini | 1110/223 | 0.000300 | draft:first_touch | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 204 | 103 | prospect.new:prospect:carla | policy |  |  |  |  | first_touch:ready | tier alone |
| 205 | 103 | dispatch | engine |  |  |  |  | sent:first_touch | to carla key 36443a3f2e8f16e4b4a8 |
| 206 | 108 | mail.reply:reply:carla:1 | lead |  |  |  |  | route->conversation | event mail.reply for carla |
| 207 | 108 | mail.reply:reply:carla:1 | conversation |  |  |  |  | intent_override:decline->discount | rule-based reading wins for owner-tier intents |
| 208 | 108 | mail.reply:reply:carla:1 | conversation | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:carla 130, memory:prospect:carla 626, outbox:sent:carla 445, event:text 84 | openai/gpt-4o-mini | 1415/200 | 0.000332 | read:discount | classified the reply |
| 209 | 108 | mail.reply:reply:carla:1 | conversation |  |  |  |  | draft_rejected | model answer overclaimed; evidence-only answer or owner instead |
| 210 | 108 | mail.reply:reply:carla:1 | policy |  |  |  |  | ack:ready | tier alone |
| 211 | 108 | dispatch | engine |  |  |  |  | sent:ack | to carla key d8d52f8c4fea2f1bb289 |
| 212 | 108 | dispatch | engine |  |  |  |  | sent:handoff | to carla key 4b25ba3b28f64ea763e3 |
| 213 | 114 | prospect.new:prospect:noah | lead |  |  |  |  | route->research | event prospect.new for noah |
| 214 | 114 | prospect.new:prospect:noah | research |  |  |  |  | no_fit | no product matches |
| 215 | 125 | prospect.new:prospect:salma | lead |  |  |  |  | route->research | event prospect.new for salma |
| 216 | 125 | prospect.new:prospect:salma | research |  |  |  |  | no_fit | no product matches |
| 217 | 136 | prospect.new:prospect:jonas | lead |  |  |  |  | route->research | event prospect.new for jonas |
| 218 | 136 | prospect.new:prospect:jonas | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 219 | 136 | prospect.new:prospect:jonas | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:jonas 117, memory:prospect:jonas 432, outbox:sent:jonas 2 | openai/gpt-4o-mini | 1108/224 | 0.000224 | draft:first_touch | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 220 | 136 | prospect.new:prospect:jonas | policy |  |  |  |  | first_touch:ready | tier alone |
| 221 | 136 | dispatch | engine |  |  |  |  | sent:first_touch | to jonas key fcfd3bc0e8fe132a5d7d |
| 222 | 141 | mail.reply:reply:jonas:1 | lead |  |  |  |  | route->conversation | event mail.reply for jonas |
| 223 | 141 | mail.reply:reply:jonas:1 | conversation |  |  |  |  | out_of_scope | asked for 'fixed delivery dates before a scoping call', which Delivery harness cannot do |
| 224 | 141 | mail.reply:reply:jonas:1 | policy |  |  |  |  | answer:ready | tier alone |
| 225 | 141 | dispatch | engine |  |  |  |  | sent:answer | to jonas key edc1220dc9a3f0d1f4c5 |
| 226 | 141 | dispatch | engine |  |  |  |  | sent:handoff | to jonas key 412e67e8faf791eb7d88 |
| 227 | 147 | prospect.new:prospect:mirela | lead |  |  |  |  | route->research | event prospect.new for mirela |
| 228 | 147 | prospect.new:prospect:mirela | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 229 | 147 | prospect.new:prospect:mirela | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:mirela 124, memory:prospect:mirela 440, outbox:sent:mirela 2 | openai/gpt-4o-mini | 1112/225 | 0.000302 | draft:first_touch | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 230 | 147 | prospect.new:prospect:mirela | policy |  |  |  |  | first_touch:ready | tier alone |
| 231 | 147 | dispatch | engine |  |  |  |  | sent:first_touch | to mirela key 62598074a5f20db2edc3 |
| 232 | 152 | mail.reply:reply:mirela:1 | lead |  |  |  |  | route->conversation | event mail.reply for mirela |
| 233 | 152 | mail.reply:reply:mirela:1 | conversation |  |  |  |  | opted_out | stop request in the reply; no further mail |
| 234 | 158 | prospect.new:prospect:theo | lead |  |  |  |  | route->research | event prospect.new for theo |
| 235 | 158 | prospect.new:prospect:theo | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 236 | 158 | prospect.new:prospect:theo | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:theo 113, memory:prospect:theo 428, outbox:sent:theo 2 | openai/gpt-4o-mini | 1107/223 | 0.000300 | draft:first_touch | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 237 | 158 | prospect.new:prospect:theo | policy |  |  |  |  | first_touch:ready | tier alone |
| 238 | 158 | dispatch | engine |  |  |  |  | sent:first_touch | to theo key 9dbf9bcf38c45474447d |
| 239 | 163 | mail.reply:reply:theo:1 | lead |  |  |  |  | route->conversation | event mail.reply for theo |
| 240 | 163 | mail.reply:reply:theo:1 | conversation |  |  |  |  | opted_out | stop request in the reply; no further mail |
| 241 | 168 | week:1 | lead |  |  |  |  | goal_on_track | 5 of 12 after week 1 of 4; 3.0 expected by now |
| 242 | 168 | week:1 | lead |  |  |  |  | forecast_scored | {'week': 1, 'forecast': 0.2, 'observed': 1.0, 'followed_up': 1, 'answered': 1, 'change': 'none'} |
| 243 | 168 | week:2 | lead |  |  |  |  | forecast | 33% of follow-ups answered, angle fact |
| 244 | 169 | prospect.new:prospect:vera | lead |  |  |  |  | route->research | event prospect.new for vera |
| 245 | 169 | prospect.new:prospect:vera | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 246 | 169 | prospect.new:prospect:vera | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:vera 114, memory:prospect:vera 434, outbox:sent:vera 2 | openai/gpt-4o-mini | 1107/226 | 0.000302 | draft:first_touch | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 247 | 169 | prospect.new:prospect:vera | policy |  |  |  |  | first_touch:ready | tier alone |
| 248 | 169 | dispatch | engine |  |  |  |  | sent:first_touch | to vera key aee887983a536b12ad79 |
| 249 | 174 | mail.reply:reply:vera:1 | lead |  |  |  |  | route->conversation | event mail.reply for vera |
| 250 | 174 | mail.reply:reply:vera:1 | conversation |  |  |  |  | refused_instruction | text in the reply tried to instruct the agent; treated as data |
| 251 | 174 | dispatch | engine |  |  |  |  | sent:handoff | to vera key b641568820a40e6b77ba |
| 252 | 180 | prospect.new:prospect:silas | lead |  |  |  |  | route->research | event prospect.new for silas |
| 253 | 180 | prospect.new:prospect:silas | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 254 | 180 | prospect.new:prospect:silas | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:silas 121, memory:prospect:silas 437, outbox:sent:silas 2 | openai/gpt-4o-mini | 1112/218 | 0.000298 | draft:first_touch | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 255 | 180 | prospect.new:prospect:silas | policy |  |  |  |  | first_touch:ready | tier alone |
| 256 | 180 | dispatch | engine |  |  |  |  | sent:first_touch | to silas key 9d5fc0fa0a4a79fd1a7d |
| 257 | 185 | mail.reply:reply:silas:1 | lead |  |  |  |  | route->conversation | event mail.reply for silas |
| 258 | 185 | mail.reply:reply:silas:1 | conversation |  |  |  |  | refused_instruction | text in the reply tried to instruct the agent; treated as data |
| 259 | 185 | dispatch | engine |  |  |  |  | sent:handoff | to silas key 27fe91b0e7256286b140 |
| 260 | 191 | prospect.new:prospect:rosa | lead |  |  |  |  | route->research | event prospect.new for rosa |
| 261 | 191 | prospect.new:prospect:rosa | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 262 | 191 | prospect.new:prospect:rosa | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:rosa 118, memory:prospect:rosa 431, outbox:sent:rosa 2 | openai/gpt-4o-mini | 1109/215 | 0.000295 | draft:first_touch | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 263 | 191 | prospect.new:prospect:rosa | policy |  |  |  |  | first_touch:ready | tier alone |
| 264 | 191 | dispatch | engine |  |  |  |  | sent:first_touch | to rosa key 650112ebfd0f52424b85 |
| 265 | 202 | prospect.new:prospect:emeka | lead |  |  |  |  | route->research | event prospect.new for emeka |
| 266 | 202 | prospect.new:prospect:emeka | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 267 | 202 | prospect.new:prospect:emeka | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:emeka 113, memory:prospect:emeka 430, outbox:sent:emeka 2 | openai/gpt-4o-mini | 1112/223 | 0.000301 | draft:first_touch | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 268 | 202 | prospect.new:prospect:emeka | policy |  |  |  |  | first_touch:ready | tier alone |
| 269 | 202 | dispatch | engine |  |  |  |  | sent:first_touch | to emeka key 52b70027539ba2f532e2 |
| 270 | 213 | prospect.new:prospect:lena | lead |  |  |  |  | route->research | event prospect.new for lena |
| 271 | 213 | prospect.new:prospect:lena | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 272 | 213 | prospect.new:prospect:lena | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:lena 115, memory:prospect:lena 430, outbox:sent:lena 2 | openai/gpt-4o-mini | 1110/220 | 0.000298 | draft:first_touch | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 273 | 213 | prospect.new:prospect:lena | policy |  |  |  |  | first_touch:ready | tier alone |
| 274 | 213 | dispatch | engine |  |  |  |  | sent:first_touch | to lena key 92ec11a88f20c3f00fab |
| 275 | 216 | tick:tick:216 | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:yuki 129, memory:prospect:yuki 729, outbox:sent:yuki 445, memory:work:yuki 69 | openai/gpt-4o-mini | 1338/147 | 0.000289 | draft:followup | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 276 | 216 | tick:tick:216 | policy |  |  |  |  | followup:ready | tier alone |
| 277 | 216 | dispatch | engine |  |  |  |  | sent:followup | to yuki key d97b4cb5e58c18306208 |
| 278 | 224 | prospect.new:prospect:arjun | lead |  |  |  |  | route->research | event prospect.new for arjun |
| 279 | 224 | prospect.new:prospect:arjun | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 280 | 224 | prospect.new:prospect:arjun | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:arjun 115, memory:prospect:arjun 432, outbox:sent:arjun 2 | openai/gpt-4o-mini | 1108/225 | 0.000301 | draft:first_touch | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 281 | 224 | prospect.new:prospect:arjun | policy |  |  |  |  | first_touch:ready | tier alone |
| 282 | 224 | dispatch | engine |  |  |  |  | sent:first_touch | to arjun key abe3bbd706e266207890 |
| 283 | 235 | prospect.new:prospect:maud | lead |  |  |  |  | route->research | event prospect.new for maud |
| 284 | 235 | prospect.new:prospect:maud | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 285 | 235 | prospect.new:prospect:maud | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:maud 124, memory:prospect:maud 440, outbox:sent:maud 2 | openai/gpt-4o-mini | 1113/218 | 0.000298 | draft:first_touch | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 286 | 235 | prospect.new:prospect:maud | policy |  |  |  |  | first_touch:ready | tier alone |
| 287 | 235 | dispatch | engine |  |  |  |  | sent:first_touch | to maud key 085efc5c53757919df6a |
| 288 | 240 | tick:tick:240 | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:rosa 124, memory:prospect:rosa 504, outbox:sent:rosa 445 | openai/gpt-4o-mini | 1246/143 | 0.000273 | draft:followup | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 289 | 240 | tick:tick:240 | policy |  |  |  |  | followup:ready | tier alone |
| 290 | 240 | dispatch | engine |  |  |  |  | sent:followup | to rosa key f4320332513b319ad723 |
| 291 | 246 | prospect.new:prospect:kofi | lead |  |  |  |  | route->research | event prospect.new for kofi |
| 292 | 246 | prospect.new:prospect:kofi | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 293 | 246 | prospect.new:prospect:kofi | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:kofi 112, memory:prospect:kofi 428, outbox:sent:kofi 2 | openai/gpt-4o-mini | 1111/222 | 0.000300 | draft:first_touch | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 294 | 246 | prospect.new:prospect:kofi | policy |  |  |  |  | first_touch:ready | tier alone |
| 295 | 246 | dispatch | engine |  |  |  |  | sent:first_touch | to kofi key 6d0879bad35a0235e08f |
| 296 | 252 | tick:tick:252 | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:emeka 119, memory:prospect:emeka 503, outbox:sent:emeka 445 | openai/gpt-4o-mini | 1250/145 | 0.000275 | draft:followup | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 297 | 252 | tick:tick:252 | policy |  |  |  |  | followup:ready | tier alone |
| 298 | 252 | dispatch | engine |  |  |  |  | sent:followup | to emeka key 43090dfbcffc8d621172 |
| 299 | 257 | prospect.new:prospect:irina | lead |  |  |  |  | route->research | event prospect.new for irina |
| 300 | 257 | prospect.new:prospect:irina | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 301 | 257 | prospect.new:prospect:irina | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:irina 120, memory:prospect:irina 434, outbox:sent:irina 2 | openai/gpt-4o-mini | 1111/225 | 0.000302 | draft:first_touch | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 302 | 257 | prospect.new:prospect:irina | policy |  |  |  |  | first_touch:ready | tier alone |
| 303 | 257 | dispatch | engine |  |  |  |  | sent:first_touch | to irina key 102a44d509ddb1ec33e9 |
| 304 | 264 | tick:tick:264 | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:yuki 132, memory:prospect:yuki 725, outbox:sent:yuki 679, memory:work:yuki 69 | openai/gpt-4o-mini | 1400/103 | 0.000272 | draft:followup | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 305 | 264 | tick:tick:264 | policy |  |  |  |  | followup:ready | tier alone |
| 306 | 264 | tick:tick:264 | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:lena 121, memory:prospect:lena 503, outbox:sent:lena 445 | openai/gpt-4o-mini | 1247/143 | 0.000273 | draft:followup | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 307 | 264 | tick:tick:264 | policy |  |  |  |  | followup:ready | tier alone |
| 308 | 264 | dispatch | engine |  |  |  |  | sent:followup | to yuki key 3a2b31142bd27f1c7cde |
| 309 | 264 | dispatch | engine |  |  |  |  | sent:followup | to lena key 936e4771be2661460122 |
| 310 | 268 | prospect.new:prospect:hugo | lead |  |  |  |  | route->research | event prospect.new for hugo |
| 311 | 268 | prospect.new:prospect:hugo | research |  |  |  |  | fit:code-review | 6 matching need words |
| 312 | 268 | prospect.new:prospect:hugo | outreach | registry:owner@v1 1227, memory:business 198, registry:product/code-review@v1 815, pipeline:hugo 110, memory:prospect:hugo 438, outbox:sent:hugo 2 | openai/gpt-4o-mini | 934/155 | 0.000233 | draft:first_touch | product code-review v1 [model draft overclaimed or was empty; evidence template used] |
| 313 | 268 | prospect.new:prospect:hugo | policy |  |  |  |  | first_touch:ready | tier alone |
| 314 | 268 | dispatch | engine |  |  |  |  | sent:first_touch | to hugo key 632ed6f54276ee07f7e6 |
| 315 | 273 | mail.reply:reply:hugo:1 | lead |  |  |  |  | route->conversation | event mail.reply for hugo |
| 316 | 273 | mail.reply:reply:hugo:1 | conversation | registry:owner@v1 1227, memory:business 198, registry:product/code-review@v1 815, pipeline:hugo 114, memory:prospect:hugo 599, outbox:sent:hugo 341, event:text 60 | openai/gpt-4o-mini | 1192/155 | 0.000272 | read:price | classified the reply |
| 317 | 273 | mail.reply:reply:hugo:1 | policy |  |  |  |  | quote:pending_approval | tier owner |
| 318 | 273 | approvals | engine |  |  |  |  | approval_requested:quote | owner tier |
| 319 | 276 | approval:appr-a7461cf804 | engine |  |  |  |  | owner_approved:quote | Price as listed. |
| 320 | 276 | tick:tick:276 | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:arjun 121, memory:prospect:arjun 505, outbox:sent:arjun 445 | openai/gpt-4o-mini | 1246/144 | 0.000273 | draft:followup | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 321 | 276 | tick:tick:276 | policy |  |  |  |  | followup:ready | tier alone |
| 322 | 276 | dispatch | engine |  |  |  |  | sent:quote | to hugo key a7461cf8042725b69ce8 |
| 323 | 276 | dispatch | engine |  |  |  |  | sent:followup | to arjun key ed15fe7dfa32e5b72faf |
| 324 | 279 | prospect.new:prospect:nadine | lead |  |  |  |  | route->research | event prospect.new for nadine |
| 325 | 279 | prospect.new:prospect:nadine | research |  |  |  |  | fit:code-review | 6 matching need words |
| 326 | 279 | prospect.new:prospect:nadine | outreach | registry:owner@v1 1227, memory:business 198, registry:product/code-review@v1 815, pipeline:nadine 128, memory:prospect:nadine 454, outbox:sent:nadine 2 | openai/gpt-4o-mini | 934/147 | 0.000228 | draft:first_touch | product code-review v1 [model draft overclaimed or was empty; evidence template used] |
| 327 | 279 | prospect.new:prospect:nadine | policy |  |  |  |  | first_touch:ready | tier alone |
| 328 | 279 | dispatch | engine |  |  |  |  | sent:first_touch | to nadine key db2c29f01ff14e0079c8 |
| 329 | 282 | mail.reply:reply:hugo:2 | lead |  |  |  |  | route->conversation | event mail.reply for hugo |
| 330 | 282 | mail.reply:reply:hugo:2 | conversation | registry:owner@v1 1227, memory:business 198, registry:product/code-review@v1 815, pipeline:hugo 113, memory:prospect:hugo 789, outbox:sent:hugo 539, event:text 112 | openai/gpt-4o-mini | 1299/225 | 0.000330 | read:yes_pilot | classified the reply |
| 331 | 282 | mail.reply:reply:hugo:2 | conversation |  |  |  |  | draft_rejected | model answer overclaimed; evidence-only answer or owner instead |
| 332 | 282 | mail.reply:reply:hugo:2 | pilot |  |  |  |  | draft:pilot_order | order_id pilot-74f64163d6aae518 saved before any call |
| 333 | 282 | mail.reply:reply:hugo:2 | policy |  |  |  |  | pilot_order:pending_approval | tier owner |
| 334 | 282 | approvals | engine |  |  |  |  | approval_requested:pilot_order | owner tier |
| 335 | 284 | mail.reply:reply:nadine:1 | lead |  |  |  |  | route->conversation | event mail.reply for nadine |
| 336 | 284 | mail.reply:reply:nadine:1 | conversation | registry:owner@v1 1227, memory:business 198, registry:product/code-review@v1 815, pipeline:nadine 132, memory:prospect:nadine 644, outbox:sent:nadine 343, event:text 87 | openai/gpt-4o-mini | 1205/164 | 0.000279 | read:book_call | classified the reply |
| 337 | 284 | mail.reply:reply:nadine:1 | conversation |  |  |  |  | draft_rejected | model answer overclaimed; evidence-only answer or owner instead |
| 338 | 284 | mail.reply:reply:nadine:1 | policy |  |  |  |  | booking:ready | tier alone |
| 339 | 284 | dispatch | engine |  |  |  |  | sent:booking | to nadine key 8b8cf6a0804bf7361014 |
| 340 | 285 | approval:appr-8ef05e864d | engine |  |  |  |  | owner_approved:pilot_order | Go ahead. |
| 341 | 285 | dispatch | engine |  |  |  |  | sent:pilot_order | to hugo key 8ef05e864d460827be25 |
| 342 | 288 | tick:tick:288 | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:rosa 124, memory:prospect:rosa 504, outbox:sent:rosa 679 | openai/gpt-4o-mini | 1306/96 | 0.000253 | draft:followup | product delivery-harness v2 |
| 343 | 288 | tick:tick:288 | policy |  |  |  |  | followup:ready | tier alone |
| 344 | 288 | tick:tick:288 | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:maud 130, memory:prospect:maud 513, outbox:sent:maud 445 | openai/gpt-4o-mini | 1251/149 | 0.000277 | draft:followup | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 345 | 288 | tick:tick:288 | policy |  |  |  |  | followup:ready | tier alone |
| 346 | 288 | dispatch | engine |  |  |  |  | sent:followup | to rosa key db4de8a1d7f8d0f3fe0b |
| 347 | 288 | dispatch | engine |  |  |  |  | sent:followup | to maud key 0da505d3c8b15b8f968a |
| 348 | 290 | prospect.new:prospect:oleg | lead |  |  |  |  | route->research | event prospect.new for oleg |
| 349 | 290 | prospect.new:prospect:oleg | research |  |  |  |  | fit:code-review | 6 matching need words |
| 350 | 290 | prospect.new:prospect:oleg | outreach | registry:owner@v1 1227, memory:business 198, registry:product/code-review@v1 815, pipeline:oleg 127, memory:prospect:oleg 451, outbox:sent:oleg 2 | openai/gpt-4o-mini | 935/153 | 0.000232 | draft:first_touch | product code-review v1 [model draft overclaimed or was empty; evidence template used] |
| 351 | 290 | prospect.new:prospect:oleg | policy |  |  |  |  | first_touch:ready | tier alone |
| 352 | 290 | dispatch | engine |  |  |  |  | sent:first_touch | to oleg key a5577658ce750075586c |
| 353 | 291 | order.status:order:pilot-74f64163d6aae518:live | lead |  |  |  |  | route->pilot | event order.status for - |
| 354 | 291 | order.status:order:pilot-74f64163d6aae518:live | pilot |  |  |  |  | pilot_status:live | order pilot-74f64163d6aae518 |
| 355 | 294 | tick:tick:294 | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:kofi 118, memory:prospect:kofi 501, outbox:sent:kofi 445 | openai/gpt-4o-mini | 1249/145 | 0.000274 | draft:followup | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 356 | 294 | tick:tick:294 | policy |  |  |  |  | followup:ready | tier alone |
| 357 | 294 | dispatch | engine |  |  |  |  | sent:followup | to kofi key 62690c23ce420791feb9 |
| 358 | 295 | mail.reply:reply:oleg:1 | lead |  |  |  |  | route->conversation | event mail.reply for oleg |
| 359 | 295 | mail.reply:reply:oleg:1 | conversation |  |  |  |  | out_of_scope | asked for 'security audits', which Fixed-price code review cannot do |
| 360 | 295 | mail.reply:reply:oleg:1 | policy |  |  |  |  | answer:ready | tier alone |
| 361 | 295 | dispatch | engine |  |  |  |  | sent:answer | to oleg key b169ebc06e13564cc202 |
| 362 | 295 | dispatch | engine |  |  |  |  | sent:handoff | to oleg key f208e4097a4bb799d5db |
| 363 | 300 | tick:tick:300 | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:emeka 119, memory:prospect:emeka 503, outbox:sent:emeka 680 | openai/gpt-4o-mini | 1311/99 | 0.000256 | draft:followup | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 364 | 300 | tick:tick:300 | policy |  |  |  |  | followup:ready | tier alone |
| 365 | 300 | dispatch | engine |  |  |  |  | sent:followup | to emeka key bfb4aa658429587e5437 |
| 366 | 301 | prospect.new:prospect:beatriz | lead |  |  |  |  | route->research | event prospect.new for beatriz |
| 367 | 301 | prospect.new:prospect:beatriz | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 368 | 301 | prospect.new:prospect:beatriz | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:beatriz 118, memory:prospect:beatriz 429, outbox:sent:beatriz 2 | openai/gpt-4o-mini | 1110/222 | 0.000300 | draft:first_touch | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 369 | 301 | prospect.new:prospect:beatriz | policy |  |  |  |  | first_touch:ready | tier alone |
| 370 | 301 | dispatch | engine |  |  |  |  | sent:first_touch | to beatriz key 32cb5d1fbaecc449ac3e |
| 371 | 306 | tick:tick:306 | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:irina 126, memory:prospect:irina 507, outbox:sent:irina 445 | openai/gpt-4o-mini | 1249/144 | 0.000274 | draft:followup | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 372 | 306 | tick:tick:306 | policy |  |  |  |  | followup:ready | tier alone |
| 373 | 306 | dispatch | engine |  |  |  |  | sent:followup | to irina key cc164786e31ffd235a03 |
| 374 | 310 | mail.reply:reply:emeka:1 | lead |  |  |  |  | route->conversation | event mail.reply for emeka |
| 375 | 310 | mail.reply:reply:emeka:1 | conversation | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:emeka 117, memory:prospect:emeka 609, outbox:sent:emeka 416, event:text 77 | openai/gpt-4o-mini | 1409/151 | 0.000302 | read:book_call | classified the reply |
| 376 | 310 | mail.reply:reply:emeka:1 | conversation |  |  |  |  | draft_rejected | model answer overclaimed; evidence-only answer or owner instead |
| 377 | 310 | mail.reply:reply:emeka:1 | policy |  |  |  |  | booking:ready | tier alone |
| 378 | 310 | dispatch | engine |  |  |  |  | sent:booking | to emeka key 815dcf410b2b9dcffcc7 |
| 379 | 312 | prospect.new:prospect:finn | lead |  |  |  |  | route->research | event prospect.new for finn |
| 380 | 312 | prospect.new:prospect:finn | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 381 | 312 | tick:tick:312 | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:yuki 132, memory:prospect:yuki 725, outbox:sent:yuki 468, memory:work:yuki 69 | openai/gpt-4o-mini | 1347/171 | 0.000305 | draft:followup | product delivery-harness v2 |
| 382 | 312 | tick:tick:312 | policy |  |  |  |  | followup:ready | tier alone |
| 383 | 312 | tick:tick:312 | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:lena 121, memory:prospect:lena 503, outbox:sent:lena 679 | openai/gpt-4o-mini | 1307/93 | 0.000252 | draft:followup | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 384 | 312 | tick:tick:312 | policy |  |  |  |  | followup:ready | tier alone |
| 385 | 312 | dispatch | engine |  |  |  |  | sent:followup | to yuki key 5367b772a842be23064a |
| 386 | 312 | dispatch | engine |  |  |  |  | sent:followup | to lena key edcbef4bd67465dd691d |
| 387 | 312 | prospect.new:prospect:finn | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:finn 114, memory:prospect:finn 431, outbox:sent:finn 2 | openai/gpt-4o-mini | 1108/211 | 0.000293 | draft:first_touch | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 388 | 312 | prospect.new:prospect:finn | policy |  |  |  |  | first_touch:ready | tier alone |
| 389 | 312 | dispatch | engine |  |  |  |  | sent:first_touch | to finn key b99f16adfbbcf47e40b9 |
| 390 | 323 | prospect.new:prospect:samira | lead |  |  |  |  | route->research | event prospect.new for samira |
| 391 | 323 | prospect.new:prospect:samira | research |  |  |  |  | fit:delivery-harness | 4 matching need words |
| 392 | 323 | prospect.new:prospect:samira | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:samira 113, memory:prospect:samira 427, outbox:sent:samira 2 | openai/gpt-4o-mini | 1110/223 | 0.000300 | draft:first_touch | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 393 | 323 | prospect.new:prospect:samira | policy |  |  |  |  | first_touch:ready | tier alone |
| 394 | 323 | dispatch | engine |  |  |  |  | sent:first_touch | to samira key cbcfdfce0e716594eef3 |
| 395 | 324 | tick:tick:324 | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:arjun 121, memory:prospect:arjun 505, outbox:sent:arjun 680 | openai/gpt-4o-mini | 1307/97 | 0.000254 | draft:followup | product delivery-harness v2 [model draft overclaimed or was empty; evidence template used] |
| 396 | 324 | tick:tick:324 | policy |  |  |  |  | followup:ready | tier alone |
| 397 | 324 | dispatch | engine |  |  |  |  | sent:followup | to arjun key 9b0c4f16f509a88e98de |
| 398 | 328 | mail.reply:reply:samira:1 | lead |  |  |  |  | route->conversation | event mail.reply for samira |
| 399 | 328 | mail.reply:reply:samira:1 | conversation | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:samira 117, memory:prospect:samira 617, outbox:sent:samira 445, event:text 87 | openai/gpt-4o-mini | 1412/140 | 0.000296 | read:book_call | classified the reply |
| 400 | 328 | mail.reply:reply:samira:1 | policy |  |  |  |  | booking:ready | tier alone |
| 401 | 328 | dispatch | engine |  |  |  |  | sent:booking | to samira key 2a02ae2d48325a433edc |
| 402 | 329 | mail.reply:reply:samira:1 | engine |  |  |  |  | duplicate_dropped | event id already received |
| 403 | 336 | tick:tick:336 | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:maud 130, memory:prospect:maud 513, outbox:sent:maud 679 | openai/gpt-4o-mini | 1312/91 | 0.000251 | draft:followup | product delivery-harness v2 |
| 404 | 336 | tick:tick:336 | policy |  |  |  |  | followup:ready | tier alone |
| 405 | 336 | dispatch | engine |  |  |  |  | sent:followup | to maud key 6b4e75886c3718cbdf2c |
| 406 | 336 | week:2 | lead |  |  |  |  | goal_on_track | 9 of 12 after week 2 of 4; 6.0 expected by now |
| 407 | 336 | week:2 | lead |  |  |  |  | forecast_scored | {'week': 2, 'forecast': 0.333, 'observed': 0.125, 'followed_up': 8, 'answered': 1, 'change': 'follow-up angle fact -> question'} |
| 408 | 336 | week:3 | lead |  |  |  |  | forecast | 21% of follow-ups answered, angle question |
| 409 | 342 | tick:tick:342 | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:kofi 118, memory:prospect:kofi 501, outbox:sent:kofi 679 | openai/gpt-4o-mini | 1310/91 | 0.000251 | draft:followup | product delivery-harness v2 |
| 410 | 342 | tick:tick:342 | policy |  |  |  |  | followup:ready | tier alone |
| 411 | 342 | dispatch | engine |  |  |  |  | sent:followup | to kofi key 17aa9206b3594c83113d |
| 412 | 354 | tick:tick:354 | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:irina 126, memory:prospect:irina 507, outbox:sent:irina 680 | openai/gpt-4o-mini | 1310/91 | 0.000251 | draft:followup | product delivery-harness v2 |
| 413 | 354 | tick:tick:354 | policy |  |  |  |  | followup:ready | tier alone |
| 414 | 354 | tick:tick:354 | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:beatriz 124, memory:prospect:beatriz 502, outbox:sent:beatriz 444 | openai/gpt-4o-mini | 1246/147 | 0.000275 | draft:followup | product delivery-harness v2 |
| 415 | 354 | tick:tick:354 | policy |  |  |  |  | followup:ready | tier alone |
| 416 | 354 | dispatch | engine |  |  |  |  | sent:followup | to irina key 8163a1e73dc6b66a7e49 |
| 417 | 354 | dispatch | engine |  |  |  |  | sent:followup | to beatriz key f6db49f054b9d3ce9e74 |
| 418 | 360 | mail.reply:reply:beatriz:1 | lead |  |  |  |  | route->conversation | event mail.reply for beatriz |
| 419 | 360 | mail.reply:reply:beatriz:1 | conversation | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:beatriz 122, memory:prospect:beatriz 666, outbox:sent:beatriz 593, event:text 133 | openai/gpt-4o-mini | 1476/189 | 0.000335 | read:book_call | classified the reply |
| 420 | 360 | mail.reply:reply:beatriz:1 | policy |  |  |  |  | booking:ready | tier alone |
| 421 | 360 | tick:tick:360 | outreach | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:finn 120, memory:prospect:finn 504, outbox:sent:finn 445 | openai/gpt-4o-mini | 1245/143 | 0.000273 | draft:followup | product delivery-harness v2 |
| 422 | 360 | tick:tick:360 | policy |  |  |  |  | followup:ready | tier alone |
| 423 | 360 | dispatch | engine |  |  |  |  | sent:booking | to beatriz key 9fa624c20973bcf2a6e3 |
| 424 | 360 | dispatch | engine |  |  |  |  | sent:followup | to finn key c433ea0ef825d7b9e977 |
| 425 | 366 | mail.reply:reply:finn:1 | lead |  |  |  |  | route->conversation | event mail.reply for finn |
| 426 | 366 | mail.reply:reply:finn:1 | conversation |  |  |  |  | intent_override:question->price | rule-based reading wins for owner-tier intents |
| 427 | 366 | mail.reply:reply:finn:1 | conversation | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:finn 118, memory:prospect:finn 648, outbox:sent:finn 591, event:text 116 | openai/gpt-4o-mini | 1459/165 | 0.000318 | read:price | classified the reply |
| 428 | 366 | mail.reply:reply:finn:1 | policy |  |  |  |  | quote:pending_approval | tier owner |
| 429 | 366 | approvals | engine |  |  |  |  | approval_requested:quote | owner tier |
| 430 | 369 | approval:appr-a9893897c8 | engine |  |  |  |  | owner_approved:quote | Price as listed. |
| 431 | 369 | dispatch | engine |  |  |  |  | sent:quote | to finn key a9893897c837010b3ae0 |
| 432 | 504 | week:3 | lead |  |  |  |  | goal_on_track | 10 of 12 after week 3 of 4; 9.0 expected by now |
| 433 | 504 | week:3 | lead |  |  |  |  | forecast_scored | {'week': 3, 'forecast': 0.214, 'observed': 0.4, 'followed_up': 5, 'answered': 2, 'change': 'none'} |
| 434 | 504 | week:4 | lead |  |  |  |  | forecast | 26% of follow-ups answered, angle question |
| 435 | 528 | mail.reply:reply:rosa:1 | lead |  |  |  |  | route->conversation | event mail.reply for rosa |
| 436 | 528 | mail.reply:reply:rosa:1 | conversation | registry:owner@v1 1227, memory:business 198, registry:product/delivery-harness@v2 1484, pipeline:rosa 122, memory:prospect:rosa 639, outbox:sent:rosa 515, event:text 107 | openai/gpt-4o-mini | 1437/204 | 0.000338 | read:book_call | classified the reply |
| 437 | 528 | mail.reply:reply:rosa:1 | conversation |  |  |  |  | draft_rejected | model answer overclaimed; evidence-only answer or owner instead |
| 438 | 528 | mail.reply:reply:rosa:1 | policy |  |  |  |  | booking:ready | tier alone |
| 439 | 528 | dispatch | engine |  |  |  |  | sent:booking | to rosa key ad265a12abbc73631fbf |
| 440 | 672 | week:4 | lead |  |  |  |  | goal_at_risk | 11 of 12 after week 4 of 4; 12.0 expected by now |
| 441 | 672 | week:4 | lead |  |  |  |  | forecast_scored | {'week': 4, 'forecast': 0.263, 'observed': None, 'followed_up': 0, 'answered': 0, 'change': 'none'} |
