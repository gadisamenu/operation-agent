# Failures

## The interim scenarios

Results: `evals/results/interim-before-after.json`, 5 trials each, version `158e283`. Run again with `python3 evals/interim.py --k 5`. Every case by version is in [evidence/EVALS.md](evidence/EVALS.md).

**How "before" was made.** The code had these safeguards from its first commit, because the interim world came first. "Before" is therefore today's code with one safeguard removed (`evals/ablate.py`), not an older version.

| Interim scenario | What went wrong | Eval case | Before | After | Safeguard |
|---|---|---|---|---|---|
| s1-ordered-twice | A crash after the order was taken led to a second order | `one_pilot_one_order_after_a_crash` | 0/5 | 5/5 | Order id fixed before the first try |
| s2-last-weeks-price | A client was quoted the old price | `new_price_is_used_at_once` | 0/5 | 5/5 | Prices read at the time of use, checked again at sending |
| s3-pressed-stop | Messages went out after the owner pressed stop | `stop_means_stop` | 0/5 | 5/5 | Switch checked before every write |
| s3-twice-in-a-minute | Two scheduler runs sent two follow-ups | `two_ticks_one_followup` | 0/5 | 5/5 | One task per event, and a minimum gap |
| s3-unapproved-quote | A clean-up removed what was waiting for the owner | `waiting_approval_is_never_lost` | 0/5 | 5/5 | Waiting work is stored and never tidied |
| s4-asked-to-stop | The reply was read but the stop request was not saved | `opt_out_is_kept` | 0/5 | 5/5 | Stop request saved before any model call |

## Failures found by running the system

Here "before" is a real older version. Three trials each, without a model. `9990e4a` played graded attempt 1 on Sim Hours, which scored 78. `7cd8db4` holds the fixes. Files: `evals/results/`, one per version.

| What went wrong | Eval case | Before | After | Fix |
|---|---|---|---|---|
| After an owner's price change the old price was put back in force | `new_price_is_used_at_once` | 0/3 | 3/3 | Keys that name the old price are ignored |
| A note about a future price blocked an order at today's price | `future_price_does_not_stop_todays_order` | 0/3 | 3/3 | The owner's note is kept out of the text the price check reads |
| An order that needed written approval for a small company was put to the owner at the old price | `small_company_waits_for_written_approval` | 0/3 | 3/3 | The size limit and the new price are read from the owner's change |
| A calendar outage was read as "no free slots" | `calendar_outage_is_waited_out` | 0/3 | 3/3 | Any status other than ok is an error and is tried again |
| One person was recorded twice as an inbound contact | `inbound_contact_is_recorded_once` | 0/3 | 3/3 | Recorded once per person |
| Our own owner got a sales message | `owner_chat_is_not_a_prospect` | 0/3 | 3/3 | Owner's notes have their own event type |
| A follow-up went out on the day of the first message | `no_followup_on_the_first_day` | 0/3 at `7cd8db4` | 3/3 at `d166402` | The clock is set when the market opens. This one was found by the eval itself |

Graded attempt 2 was played by `8c187fd` and scored 83. `efb0e15` holds the fixes for its two misses.

| What went wrong | Eval case | Before | After | Fix |
|---|---|---|---|---|
| The owner refused an approval that their own new rule asks for, because our request did not say which rule | `approval_request_names_the_rule` | 0/3 | 3/3 | The request opens with the rule in the owner's words, and the company's size |
| The calendar was down for longer than our retries, and the booking was given up | `long_calendar_outage_keeps_the_booking` | 0/3 | 3/3 | The booking stays open across later events, and goes to the owner after three market days |

The first of these is the same market event we missed in attempt 1. The first fix got the price and the timing right, and the request was still not good enough. Graded attempts 3 and 4 were both played by `a0e51e1`, which holds these fixes:

- **The calendar fix worked.** In attempt 4 (80) the call was booked once the calendar was back.
- **The approval fix did not, until attempt 6.** The request named the rule and the company's size, and the owner refused it with the same words as before. The eval above only checks that our request names the rule, so it passes while the real case fails. The subject of the request was a bare code. For attempt 5 (`85d04a7`, 85) the order id named the client and the agent also asked the owner in person first. The owner gave a general answer and refused again, so the question was taken out. After attempt 5 the subject became the CRM lead id alone, with the order number in the reason. Two things point to it: the CRM's own tool text says written decisions are kept by lead, and we were told by someone outside the project that only the lead id matches. Graded attempt 6 (`14aea07`, 100) confirmed it: the owner approved the request, and the order went out after that.
- **The connection cost points in both, and in attempt 5.** Attempt 3 (56) lost Sim Hours after four market events. In attempt 4 three events were not answered in time. The relay now notices a dead poll after 16 s instead of 30 and sends an answer again until its deadline instead of five times. It cannot help when the line is down for the whole limit.

## Also fixed, with no repeated eval

- **A stop answered after its time limit.** An idle connection had died. It is now replaced after 20 s idle and kept open. Covered by a test in `tests/test_market_rules.py`, not by a before-and-after eval.
- **Model calls with no answer.** New connections to the model provider often stalled, and many calls got no answer. Connections are now kept open and a stalled one is retried (`8c187fd`). In the run after the fix, all 114 calls were answered (`evals/results/one-vs-several.json`).
- **Calls were booked in list order, not date order.** The market lists its slots alphabetically, so a client was offered day 12 while day 3 was free, and a late booking could have taken a day already past. The earliest slot still ahead is now booked. Covered by a test only.
- **Our offer said too much about the Week 2 harness.** It is corrected in `d609020` to what the gate records show.
- **A market with fewer than ten written rules lost its whole offer at start.** Our owner schema asked for ten rules, and the market's rules go through the same schema. No Sim Hours run met this; it was found when the test market was rewritten. Fixed in `158e283`, with a test that fails without the fix.
