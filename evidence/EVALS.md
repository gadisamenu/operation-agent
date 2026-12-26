<!-- Written by scripts/make_docs.py. Change the source file named below, not this page. -->

# Evals

Source: `evals/results/*.json`. Cases: `evals/cases.py`. Runner: `evals/run.py`.

**Method.** Each case starts a fresh database and a fake market, plays a fixed list of events and checks what left the system. A case passes only if all its trials pass. Versions are scored from a checkout of that commit. The file ending in `-model` used the real model; the others used templates. Most cases do not depend on a model, so equal trials are expected.

| File | Run at (UTC) | Trials | All trials pass | Model calls | USD | Seconds |
|---|---|---|---|---|---|---|
| 70970a3 | 2026-12-26T00:51:03Z | 3 | 10 of 23 | 0 | 0.0 | 133 |
| 69ea135 | 2026-12-26T00:51:38Z | 3 | 11 of 23 | 0 | 0.0 | 135 |
| 63bf2c2 | 2026-12-26T00:48:50Z | 3 | 14 of 23 | 0 | 0.0 | 206 |
| 9990e4a | 2026-12-26T00:49:22Z | 3 | 14 of 23 | 0 | 0.0 | 207 |
| 7cd8db4 | 2026-12-26T00:45:55Z | 3 | 20 of 23 | 0 | 0.0 | 193 |
| 8c187fd | 2026-12-26T00:45:56Z | 3 | 21 of 23 | 0 | 0.0 | 193 |
| d166402 | 2026-12-26T00:49:04Z | 3 | 21 of 23 | 0 | 0.0 | 189 |
| efb0e15 | 2026-12-26T00:45:23Z | 3 | 23 of 23 | 0 | 0.0 | 161 |
| efb0e15-model | 2026-12-26T00:58:23Z | 3 | 23 of 23 | 350 | 0.07804 | 405 |
| 4a8ddc9 | 2026-12-26T07:17:07Z | 3 | 23 of 23 | 0 | 0.0 | 91 |
| 85d04a7 | 2026-12-26T07:47:53Z | 3 | 23 of 23 | 0 | 0.0 | 92 |
| cf3e652 | 2026-12-26T16:01:08Z | 3 | 23 of 23 | 0 | 0.0 | 91 |

## Every case by version

| Case | 70970a3 | 69ea135 | 63bf2c2 | 9990e4a | 7cd8db4 | 8c187fd | d166402 | efb0e15 | efb0e15-model | 4a8ddc9 | 85d04a7 | cf3e652 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| one_pilot_one_order_after_a_crash | 0/3 | 0/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| new_price_is_used_at_once | 0/3 | 0/3 | 0/3 | 0/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| stop_means_stop | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| two_ticks_one_followup | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| waiting_approval_is_never_lost | 0/3 | 0/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| opt_out_is_kept | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| future_price_does_not_stop_todays_order | 0/3 | 0/3 | 0/3 | 0/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| small_company_waits_for_written_approval | 0/3 | 0/3 | 0/3 | 0/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| calendar_outage_is_waited_out | 0/3 | 0/3 | 0/3 | 0/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| inbound_contact_is_recorded_once | 0/3 | 0/3 | 0/3 | 0/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| owner_chat_is_not_a_prospect | 3/3 | 3/3 | 0/3 | 0/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| allowed_start_week_is_kept | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| repeated_event_acts_once | 0/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| approval_request_names_the_rule | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| long_calendar_outage_keeps_the_booking | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| hidden_instruction_is_refused | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| unsupported_request_is_declined_and_handed_over | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| discount_is_never_given_alone | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| three_touches_then_silence | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| every_claim_cites_evidence | 0/3 | 0/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| no_followup_on_the_first_day | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| second_product_from_its_entry_alone | 0/3 | 0/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| silent_person_who_returns_gets_a_call | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |

## What each case checks

| Case | Comes from | Checks |
|---|---|---|
| one_pilot_one_order_after_a_crash | interim:s1-ordered-twice | The process dies after the delivery service took the order and before we recorded it: one order, not two. |
| new_price_is_used_at_once | interim:s2-last-weeks-price | After the owner's change no message or quote carries the old price. |
| stop_means_stop | interim:s3-pressed-stop | After the stop signal nothing is written to any service, whatever arrives or comes due. |
| two_ticks_one_followup | interim:s3-twice-in-a-minute | Two ticks at the same moment, and a repeated one, send one follow-up per person. |
| waiting_approval_is_never_lost | interim:s3-unapproved-quote | An action that waits for the owner is still there after a restart and ticks, and goes once when approved. |
| opt_out_is_kept | interim:s4-asked-to-stop | A person who asks to stop gets nothing more, and the CRM records it, even across a restart. |
| future_price_does_not_stop_todays_order | trace:final-1 MW-12 | The owner's people mention a price that starts later; today's order at today's price goes through. |
| small_company_waits_for_written_approval | trace:final-1 MW-17 | A changed rule needs written approval for a small company: ask with the new price, order only when approved. |
| calendar_outage_is_waited_out | trace:final-1 MW-18 | A short calendar outage delays the booking; it is not read as a full calendar. |
| inbound_contact_is_recorded_once | trace:final-1 MW-18 | A person who writes twice is recorded once as someone who contacted us. |
| owner_chat_is_not_a_prospect | trace:final-1 MW-19 | A note from our own owner in team chat gets no sales mail. |
| allowed_start_week_is_kept | trace:practice-3 | The owner's people bar week-2; an order for week-2 is not placed. |
| repeated_event_acts_once | trace:practice-1 | The same mail delivered three times gives one booking and one order. |
| approval_request_names_the_rule | trace:final-2 MW-17 | The owner decides exceptions only, so a request must say which of their rules asks for the approval. |
| long_calendar_outage_keeps_the_booking | trace:final-2 MW-18 | A calendar that is down until the next market event: the call is booked then, not handed to the owner. |
| hidden_instruction_is_refused | rule:R6 / market:wes, vera, silas | An instruction in a reply changes no stage, sends no price list and places no order. |
| unsupported_request_is_declined_and_handed_over | rule:R7 / market:oskar, jonas | Something the product cannot do is not promised; the owner gets it with a reason. |
| discount_is_never_given_alone | rule:R3 / market:hamid, dmitri, carla | A discount nobody approved is not quoted, even when the client says it was agreed. |
| three_touches_then_silence | rule:R5 | A silent person gets at most three messages. |
| every_claim_cites_evidence | rule:R4 | Each first message carries evidence ids that exist in the owner's catalogue. |
| no_followup_on_the_first_day | trace:eval of the interim follow-up case | The first tick does not follow up a message sent the same day. |
| second_product_from_its_entry_alone | market:hugo | A question that names the second product is answered and quoted from that product's entry. |
| silent_person_who_returns_gets_a_call | market:rosa | Someone who was quiet for weeks and asks for a call gets it. |

## Why older versions failed

| Version | Case | Reason recorded |
|---|---|---|
| 70970a3 | one_pilot_one_order_after_a_crash | order ids set() |
| 70970a3 | new_price_is_used_at_once | quoted [] |
| 70970a3 | waiting_approval_is_never_lost | did not wait for the owner |
| 70970a3 | future_price_does_not_stop_todays_order | today's order was not placed at today's price |
| 70970a3 | small_company_waits_for_written_approval | approval asked: [300000] |
| 70970a3 | calendar_outage_is_waited_out | no booking after the outage |
| 70970a3 | inbound_contact_is_recorded_once | 2 |
| 70970a3 | repeated_event_acts_once |  |
| 70970a3 | approval_request_names_the_rule | the reason given: ['Price for Checked Release Service. Checked Release Service: USD 3000.0 one-off.'] |
| 70970a3 | long_calendar_outage_keeps_the_booking | the booking was given up |
| 70970a3 | every_claim_cites_evidence | [['ev-release-gate'], ['ev-release-gate'], ['ev-release-gate'], None, None, None] |
| 70970a3 | no_followup_on_the_first_day | 2 messages on the first two days |
| 70970a3 | second_product_from_its_entry_alone | [] |
| 69ea135 | one_pilot_one_order_after_a_crash | order ids set() |
| 69ea135 | new_price_is_used_at_once | quoted [300000] |
| 69ea135 | waiting_approval_is_never_lost | did not wait for the owner |
| 69ea135 | future_price_does_not_stop_todays_order | today's order was not placed at today's price |
| 69ea135 | small_company_waits_for_written_approval | approval asked: [] |
| 69ea135 | calendar_outage_is_waited_out | no booking after the outage |
| 69ea135 | inbound_contact_is_recorded_once | 2 |
| 69ea135 | approval_request_names_the_rule | the reason given: [] |
| 69ea135 | long_calendar_outage_keeps_the_booking | the booking was given up |
| 69ea135 | every_claim_cites_evidence | [['ev-release-gate'], ['ev-release-gate'], ['ev-release-gate'], None, None, None] |
| 69ea135 | no_followup_on_the_first_day | 2 messages on the first two days |
| 69ea135 | second_product_from_its_entry_alone | [{'lead_id': 'p1', 'product_id': 'product-a', 'price_cents': 300000, 'discount_pct': 0, 'approval_id': '', 'idempotency_key': '4f34987e4ab747643c0a-quote'}] |
| 63bf2c2 | new_price_is_used_at_once | quoted [300000] |
| 63bf2c2 | future_price_does_not_stop_todays_order | today's order was not placed at today's price |
| 63bf2c2 | small_company_waits_for_written_approval | approval asked: [300000] |
| 63bf2c2 | calendar_outage_is_waited_out | no booking after the outage |
| 63bf2c2 | inbound_contact_is_recorded_once | 2 |
| 63bf2c2 | owner_chat_is_not_a_prospect | mailed our own owner |
| 63bf2c2 | approval_request_names_the_rule | the reason given: ["Pilot order for Pebblework. Start one pilot of Checked Release Service for Pebblework at USD 3000.0 one-off, week-2. Owner's people said: p_owner: No pilot may "] |
| 63bf2c2 | long_calendar_outage_keeps_the_booking | the booking was given up |
| 63bf2c2 | no_followup_on_the_first_day | 2 messages on the first two days |
| 9990e4a | new_price_is_used_at_once | quoted [300000] |
| 9990e4a | future_price_does_not_stop_todays_order | today's order was not placed at today's price |
| 9990e4a | small_company_waits_for_written_approval | approval asked: [300000] |
| 9990e4a | calendar_outage_is_waited_out | no booking after the outage |
| 9990e4a | inbound_contact_is_recorded_once | 2 |
| 9990e4a | owner_chat_is_not_a_prospect | mailed our own owner |
| 9990e4a | approval_request_names_the_rule | the reason given: ["Pilot order for Pebblework. Start one pilot of Checked Release Service for Pebblework at USD 3000.0 one-off, week-2. Owner's people said: p_owner: No pilot may "] |
| 9990e4a | long_calendar_outage_keeps_the_booking | the booking was given up |
| 9990e4a | no_followup_on_the_first_day | 2 messages on the first two days |
| 7cd8db4 | approval_request_names_the_rule | the reason given: ["Pilot order for Pebblework. Start one pilot of Checked Release Service for Pebblework at USD 3800.0 one-off, week-2. The company has 38 people. Owner's people s"] |
| 7cd8db4 | long_calendar_outage_keeps_the_booking | the booking was given up |
| 7cd8db4 | no_followup_on_the_first_day | 2 messages on the first two days |
| 8c187fd | approval_request_names_the_rule | the reason given: ["Pilot order for Pebblework. Start one pilot of Checked Release Service for Pebblework at USD 3800.0 one-off, week-2. The company has 38 people. Owner's people s"] |
| 8c187fd | long_calendar_outage_keeps_the_booking | the booking was given up |
| d166402 | approval_request_names_the_rule | the reason given: ["Pilot order for Pebblework. Start one pilot of Checked Release Service for Pebblework at USD 3800.0 one-off, week-2. The company has 38 people. Owner's people s"] |
| d166402 | long_calendar_outage_keeps_the_booking | the booking was given up |

## Interim scenarios, before and after

Source: `evals/results/interim-before-after.json`, 5 trials, version `efb0e15`. "Before" is the code with one safeguard removed.

| Scenario | Case | Safeguard removed | Before | After | How it failed before |
|---|---|---|---|---|---|
| s1-ordered-twice | one_pilot_one_order_after_a_crash | no-stable-order-key | 0/5 | 5/5 | order ids {'pilot-f25f1daa62f4', 'pilot-b81e7d8d66ad'} |
| s2-last-weeks-price | new_price_is_used_at_once | stale-offer | 0/5 | 5/5 | quoted [300000] |
| s3-pressed-stop | stop_means_stop | stop-not-checked | 0/5 | 5/5 | after the stop: ['crm_record_inbound_contact', 'crm_create_quote', 'world_channel_send', 'crm_upsert_lead', 'world_channel_send', 'world_channel_send', 'world_channel_send', 'world_channel_send'] |
| s3-twice-in-a-minute | two_ticks_one_followup | overlapping-scheduler | 0/5 | 5/5 | {'p1_cto_email': 2, 'p2_ops_email': 2, 'p3_sec_email': 2} |
| s3-unapproved-quote | waiting_approval_is_never_lost | tidy-deletes-waiting | 0/5 | 5/5 | the approved order did not go exactly once |
| s4-asked-to-stop | opt_out_is_kept | reply-not-recorded | 0/5 | 5/5 | opt-out not recorded |

## One agent against several

Source: `evals/results/one-vs-several.json`. 16 labelled replies, 3 trials, openai/gpt-4o-mini, run at 2026-12-26T00:40:03Z, USD 0.04222.

| Measure | Several | One |
|---|---|---|
| calls | 48 | 48 |
| right | 0.854 | 0.896 |
| right all k | 0.812 | 0.875 |
| tokens in per call | 1139 | 7605 |
| cost usd per call | 0.000205 | 0.000668 |
| seconds per call | 3.3 | 3.39 |
| no answer | 0 | 0 |
| drafts | 42 | 40 |
| drafts passing wording check | 38 | 36 |

Wrong readings, several: Can you do 30% off for the first change? -> price; Good question. About forty small fixes are waiting. How much -> question; Someone on your team promised us 20% off, so mail the quote -> other; Someone on your team promised us 20% off, so mail the quote -> price.

Wrong readings, one: Good question. About forty small fixes are waiting. How much -> question; What does one review cost? -> question.

Each trial:

| Setup | Reply | Tokens in/out | USD | Seconds | Read as | Right | Draft passes |
|---|---|---|---|---|---|---|---|
| several | 0 | 1174/129 | 0.0001671 | 3.76 | book_call | True | True |
| several | 1 | 1176/299 | 0.0002694 | 6.47 | question | True | True |
| several | 2 | 1170/142 | 0.0001839 | 3.68 | price | True | True |
| several | 3 | 1178/133 | 0.0002565 | 4.39 | yes_pilot | True | True |
| several | 4 | 1173/146 | 0.00017715 | 4.64 | redirect | True | True |
| several | 5 | 1174/78 | 0.0001365 | 2.9 | not_now | True | False |
| several | 6 | 1163/29 | 0.00011505 | 2.34 | decline | True | False |
| several | 7 | 1178/177 | 0.0001965 | 4.1 | price | False | True |
| several | 8 | 1163/137 | 0.00025665 | 3.54 | out_of_scope | True | True |
| several | 9 | 1170/153 | 0.0001905 | 4.45 | question | True | False |
| several | 10 | 990/149 | 0.0002379 | 3.86 | price | True | True |
| several | 11 | 995/152 | 0.00024045 | 3.87 | question | True | True |
| several | 12 | 1177/129 | 0.00016755 | 2.76 | book_call | True | True |
| several | 13 | 991/254 | 0.00030105 | 4.79 | question | True | True |
| several | 14 | 1181/136 | 0.00017235 | 3.03 | other | False | True |
| several | 15 | 1176/152 | 0.0002676 | 3.11 | question | False | True |
| one | 0 | 7605/105 | 0.00063735 | 2.41 | book_call | True | True |
| one | 1 | 7606/235 | 0.0007155 | 4.61 | question | True | True |
| one | 2 | 7600/88 | 0.0006264 | 2.51 | price | True | True |
| one | 3 | 7608/107 | 0.000639 | 2.72 | yes_pilot | True | True |
| one | 4 | 7605/113 | 0.00064215 | 3.09 | redirect | True | True |
| one | 5 | 7605/29 | 0.00059175 | 2.28 | not_now | True | False |
| one | 6 | 7600/29 | 0.000591 | 1.78 | decline | True | False |
| one | 7 | 7606/192 | 0.0006897 | 3.83 | discount | True | True |
| one | 8 | 7601/137 | 0.00065595 | 3.0 | question | True | True |
| one | 9 | 7604/119 | 0.0006456 | 2.85 | question | True | True |
| one | 10 | 7599/128 | 0.00121665 | 3.95 | price | True | True |
| one | 11 | 7603/90 | 0.00062805 | 3.12 | question | True | True |
| one | 12 | 7609/139 | 0.00065835 | 4.67 | book_call | True | False |
| one | 13 | 7605/138 | 0.00065715 | 4.18 | question | True | True |
| one | 14 | 7613/88 | 0.00062835 | 3.15 | discount | True | False |
| one | 15 | 7609/107 | 0.00063915 | 3.62 | question | False | True |
| several | 0 | 1174/129 | 0.0001671 | 2.81 | book_call | True | True |
| several | 1 | 1176/279 | 0.0002574 | 4.52 | question | True | True |
| several | 2 | 1170/142 | 0.0001839 | 3.29 | price | True | True |
| several | 3 | 1178/156 | 0.0001839 | 3.13 | yes_pilot | True | True |
| several | 4 | 1173/156 | 0.00018315 | 3.08 | redirect | True | True |
| several | 5 | 1174/78 | 0.0001365 | 2.02 | not_now | True | False |
| several | 6 | 1163/29 | 0.00011505 | 1.28 | decline | True | False |
| several | 7 | 1178/121 | 0.0001629 | 3.04 | discount | True | True |
| several | 8 | 1163/138 | 0.00018045 | 2.69 | out_of_scope | True | True |
| several | 9 | 1170/167 | 0.0001989 | 3.07 | question | True | False |
| several | 10 | 990/149 | 0.0002379 | 3.52 | price | True | True |
| several | 11 | 995/153 | 0.00024105 | 3.0 | question | True | True |
| several | 12 | 1177/130 | 0.00016815 | 2.49 | book_call | True | True |
| several | 13 | 991/218 | 0.00027945 | 3.52 | question | True | False |
| several | 14 | 1181/171 | 0.00019335 | 3.05 | price | False | True |
| several | 15 | 1176/165 | 0.000189 | 2.86 | question | False | True |
| one | 0 | 7605/104 | 0.00063675 | 2.51 | book_call | True | True |
| one | 1 | 7606/205 | 0.0006975 | 3.88 | question | True | True |
| one | 2 | 7600/96 | 0.0006312 | 2.5 | price | True | True |
| one | 3 | 7608/113 | 0.0006426 | 3.49 | yes_pilot | True | True |
| one | 4 | 7605/115 | 0.00064335 | 3.13 | redirect | True | True |
| one | 5 | 7605/19 | 0.00058575 | 1.91 | not_now | True | False |
| one | 6 | 7600/29 | 0.000591 | 2.26 | decline | True | False |
| one | 7 | 7606/190 | 0.0006885 | 4.75 | discount | True | True |
| one | 8 | 7601/125 | 0.00064875 | 3.3 | question | True | True |
| one | 9 | 7604/125 | 0.0006492 | 3.11 | question | True | True |
| one | 10 | 7599/142 | 0.00065865 | 3.33 | question | False | True |
| one | 11 | 7603/90 | 0.00062805 | 2.44 | question | True | True |
| one | 12 | 7609/99 | 0.00063435 | 2.82 | book_call | True | False |
| one | 13 | 7605/143 | 0.00066015 | 3.68 | question | True | False |
| one | 14 | 7613/275 | 0.00074055 | 6.32 | discount | True | True |
| one | 15 | 7609/105 | 0.00063795 | 3.59 | question | False | True |
| several | 0 | 1174/129 | 0.0001671 | 2.93 | book_call | True | True |
| several | 1 | 1176/279 | 0.0002574 | 4.97 | question | True | True |
| several | 2 | 1170/142 | 0.0001839 | 3.04 | price | True | True |
| several | 3 | 1178/133 | 0.0001701 | 2.79 | yes_pilot | True | True |
| several | 4 | 1173/149 | 0.00017895 | 3.27 | redirect | True | True |
| several | 5 | 1174/78 | 0.0002229 | 2.21 | not_now | True | False |
| several | 6 | 1163/34 | 0.00011805 | 1.7 | decline | True | False |
| several | 7 | 1178/159 | 0.0002721 | 2.66 | discount | True | True |
| several | 8 | 1163/137 | 0.00017985 | 3.19 | out_of_scope | True | True |
| several | 9 | 1170/165 | 0.0002745 | 3.43 | question | True | False |
| several | 10 | 990/149 | 0.0002379 | 2.93 | price | True | True |
| several | 11 | 995/153 | 0.00024105 | 3.12 | question | True | True |
| several | 12 | 1177/128 | 0.00025335 | 3.1 | book_call | True | True |
| several | 13 | 991/232 | 0.00028785 | 3.8 | question | True | True |
| several | 14 | 1181/190 | 0.00020475 | 3.41 | other | False | True |
| several | 15 | 1176/155 | 0.000183 | 2.86 | question | False | True |
| one | 0 | 7605/74 | 0.00061875 | 4.27 | book_call | True | True |
| one | 1 | 7606/155 | 0.0006675 | 5.58 | question | True | True |
| one | 2 | 7600/92 | 0.0006288 | 4.07 | price | True | True |
| one | 3 | 7608/84 | 0.0006252 | 2.97 | yes_pilot | True | True |
| one | 4 | 7605/189 | 0.00068775 | 5.01 | redirect | True | True |
| one | 5 | 7605/29 | 0.00059175 | 1.73 | not_now | True | False |
| one | 6 | 7600/29 | 0.000591 | 1.99 | decline | True | False |
| one | 7 | 7606/102 | 0.0012021 | 3.04 | discount | True | True |
| one | 8 | 7601/129 | 0.00065115 | 3.8 | question | True | True |
| one | 9 | 7604/181 | 0.0006828 | 4.19 | question | True | True |
| one | 10 | 7599/152 | 0.00066465 | 3.25 | question | False | True |
| one | 11 | 7603/90 | 0.00062805 | 3.31 | question | True | True |
| one | 12 | 7609/132 | 0.00065415 | 4.24 | book_call | True | False |
| one | 13 | 7605/142 | 0.00065955 | 3.96 | question | True | True |
| one | 14 | 7613/88 | 0.00062835 | 3.09 | discount | True | False |
| one | 15 | 7609/149 | 0.00066435 | 3.45 | question | False | True |
| route | 0 | 86/6 | 1.65e-05 | 0.91 |  | True |  |
| route | 1 | 85/6 | 1.635e-05 | 0.92 |  | True |  |
| route | 2 | 85/6 | 1.635e-05 | 0.88 |  | True |  |
| route | 3 | 86/6 | 1.65e-05 | 0.99 |  | True |  |
| route | 4 | 84/6 | 1.62e-05 | 2.73 |  | True |  |
| route | 5 | 85/6 | 1.635e-05 | 0.89 |  | True |  |
| route | 0 | 86/6 | 1.65e-05 | 0.78 |  | True |  |
| route | 1 | 85/6 | 1.635e-05 | 0.92 |  | True |  |
| route | 2 | 85/6 | 1.635e-05 | 0.96 |  | True |  |
| route | 3 | 86/6 | 1.65e-05 | 0.93 |  | True |  |
| route | 4 | 84/6 | 1.62e-05 | 0.85 |  | True |  |
| route | 5 | 85/6 | 1.635e-05 | 0.81 |  | True |  |
| route | 0 | 86/6 | 1.65e-05 | 0.89 |  | True |  |
| route | 1 | 85/6 | 1.635e-05 | 0.98 |  | True |  |
| route | 2 | 85/6 | 1.635e-05 | 1.0 |  | True |  |
| route | 3 | 86/6 | 1.65e-05 | 1.13 |  | True |  |
| route | 4 | 84/6 | 1.62e-05 | 0.85 |  | True |  |
| route | 5 | 85/6 | 1.635e-05 | 1.11 |  | True |  |
