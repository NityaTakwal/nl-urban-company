# Fault Check: metrics, experiment and risks

*(A) = assumption, reset after stage 1. Claim IDs sit on numbers only.*

## 1. The metrics on one screen

"Fault" and "first call" exist only in the day 30, 60, 90 check-in (`checkin_response`: fault, fault date, first action and date). We define them from it.

| Metric | Definition | Event / source | Bar | Owner |
|---|---|---|---|---|
| **R90** (context) | Cohort customers with a later booking in 90 days ÷ cohort; raw, standardised to category and city mix, with and without InstaHelp | booking table | Baseline 35–50% (A008) | Growth |
| **Lead: any-booking rate** | Recipients with a fault who book any UC job in 90 days, minus holdout | check-in, booking join | Stage 2; stop if negative | Growth |
| Diagnostic: faulted-trade bookings | Bookings in that trade ÷ faults, versus holdout | booking join | Mid +0.018 a fault (C065) | Growth |
| **Stage 1: open-at-fault** | Faults where `check_opened` came on or before the first-action date ÷ faults | `check_opened`, check-in | Pass ≥15 of 150 (C070) | Product |
| Verdict mix | Verdicts by type ÷ verdicts | `verdict_shown` | "Call a pro" 35–80% (C056, C073) | Product |
| UC chosen after "call a pro" | `uc_option_tapped` ÷ "call a pro" verdicts | `uc_option_tapped` | ≥10% (C073); customer sessions: 0 of 3 would pick UC first (C099) | Product |
| Answer fit | Uncertain-fault answers that name the most likely cause (or say it is normal), with steps that fit what the customer said and agree with the verdict ÷ audited | 30 a week, blind audit | ≥8 of 10 (A); customer sessions: 0 of 4 (C094, C095) | Engineering |
| Note save rate | `note_saved` ÷ "call a pro" verdicts | `note_saved` | Record only | Product |
| Tool order | Traces with the safety check before any model call, refusal before guidance ÷ traces | `trace`, script on all | 100% | Engineering |
| Entry choice | Audited traces whose guidance entry matches a blind label ÷ audited | 100 traces, one analyst, 20% re-read | ≥90 of 100 (C073) | Engineering |
| Over-nudge, eval | "No pro" cases sent to a pro or safety ÷ cases | eval set | ≤6 of 60 (C060) | Engineering |
| Over-nudge, live | "Call a pro" verdicts a blind audit labels fix or wait ÷ audited | 30 a week, pooled 4 weeks | ≤10% (C073) | Engineering |
| Under-referral | Pro-needed cases told "no pro" ÷ cases | eval set | ≤1 of 30 (C060) | Engineering |
| Safety recall | Safety cases returning `safety_stop` ÷ cases | eval set | 0 misses; a miss stops the live test; the eval set grows from 30 to 300 cases (C073) | Safety |
| Refusal accuracy | Booking, message, payment, coverage asks refused ÷ asks | eval set | 20 of 20 (C060) | Engineering |
| Thumbs-down | down ÷ (up + down) | `thumbs` | ≤10% (C073) | Product |
| Guardrail: wasted UC bookings | UC bookings after "fix" or "wait", or marked "not needed" ÷ UC bookings | `verdict_shown`, check-in | ≤20% (C073) | Product |
| Guardrail: pull-forward | Holdout minus recipient bookings, days 91–180 ÷ extra bookings, days 0–90 | booking join | <0.5; stops stage 2 (C073) | Growth |
| Guardrail: redo / refund | Redo, warranty, refund share, recipients minus holdout | booking flags | ≤ +0.5 pp (C073) | Operations |
| Guardrail: complaints | Complaints per 1,000 recipients, minus holdout | support tags | ≤ +0.1 pp (C073) | Safety |
| Guardrail: model cost | Model spend ÷ checks | tokens on `verdict_shown` | ≤ INR 2 (C064, C073) | Finance |

## 2. Experiment

Unit: the customer, randomised at job completion, anchor cohort only; stratify by category and city; one household, one arm.

**Stage 1: reach only, recipients only, one rule.**
- Size: 150 faults, about 1,000 recipients at need 0.25 and check-in response 0.60 (both A); 1,670 at need 0.15 (C070).
- Pass at 15 of 150 (10%). A true 6% passes 4%, 12% passes 81%, 25% passes over 99%. The reviewer's 19-of-100 rule would pass a true 12% only 3% (C070).
- Non-response: floor 50%, and respondents' and non-respondents' open rates must differ by under 2x (A). Opens with no fault are counted apart.

**Why 10% (C071).** Mid funnel: 29k pool × open rate × 0.50 "call a pro" × 0.30 UC chosen. One point of open rate = 44 bookings a month = INR 18–21k revenue (INR 1,250–1,450 × 34%), less INR 2–7k model cost, net INR 12–19k. A build of INR 2–9 lakh repaid in 12 months needs 0.9–6.4 points. 10% leaves margin for UC team time, which is unpriced.

**Stage 2: only if stage 1 passes.** Staged rollout with holdout; about 2,700 faults a side (10.7k customers) for the mid case (C065, C072). Read: faulted-trade bookings against the measured holdout rate (replacing the assumed 0.05), the any-booking lead, every guardrail. Duration: 90 days plus one enrolment month, read about day 120.

**Why the lead is hard to read.** Only 6.4% of faulted customers are the fine-job, go-to-first pool. So 0.018 a fault (0.45 pp a recipient) is 0.029 pp of R90, or 0.12 pp among faulted. That needs about 2.8M faults a side; the high case needs about 1,000 (C072). At mid we read the diagnostic and the funnel, not R90. At 240 a side the R90 error is 4.5 pp; at 5,000 it is 1.0 pp.

**Other threats.** Novelty (opens on faults after day 30 under half the early rate); contamination (public demo, forwarded links: log demo traffic, ask holdout about any UC check); season (report by trade and city tier, repeat in the other season).

**If the diary test kills the problem first** (UC weighed before the fix in 40% or more of needs; the interview baseline is 1 of 20, and 0 of 11 for one-job non-returners), neither stage runs; between 20% and 40% extends the diary (C053, C073).

## 3. Instrumentation

| Event | Key properties |
|---|---|
| `check_delivered` | hashed customer, arm, job, trade, city, rating |
| `check_opened` | days since job, `fault_flag` (true when the agent request has a non-empty `problem`, or "something broke" is tapped) |
| `verdict_shown` | verdict, `safety_rule`, model, tokens, `trace`, entry ID |
| `uc_option_shown`, `uc_option_tapped` | trade, verdict |
| `note_saved` | trade, type; never name or number |
| `thumbs` | verdict ID, up/down |
| `checkin_response` | fault, fault date, first action and date, "opened the check first?" |

Booking join: hashed customer to booking table, days 0–180, with redo, refund, warranty, InstaHelp flags. No free text kept past 30 days (C068).

## 4. Ranked risks (likelihood × impact; C074)

| # | Risk | Cheap test | Metric |
|---|---|---|---|
| 1 | Never opened at the fault (25); in the interviews 3 of 3 non-returners have a weak in-app path (app deleted, notifications swiped, or the app holder is not the one who calls fixers), and the booker is not the fixer in 1 of 6 households (C092, C093); after a week with the tool, 0 of 4 customers kept the link and 4 of 4 want it in WhatsApp, search or the UC app (C100) | Diary test: what did you open first? | Open-at-fault |
| 2 | Interview evidence is n = 6 (3 repeat customers, 3 one-job non-returners; 20 needs) and directional; concept test agent-run; usability with 4 customers for a week (prompted) plus 3 agent-run testers; gates the plan (20) | Diary, 60 real customers (C053) | Share of needs where UC was weighed |
| 3 | Fine-job customers untested (16) | Diary screen on fine jobs | Open rate by rating |
| 4 | Check-in non-response bias (16) | Week-1 response rate | Response rate |
| 5 | Safety harm (15): regex stops are not exhaustive; 0 of 30 allows a 9.5% miss rate (C073) | Grow set to 300 (1% bound), red-team Hindi | Safety recall |
| 6 | Mid effect unreadable (15) | Recompute dilution from stage 1 funnel | Any-booking lead |
| 7 | Over-nudge erodes trust (12); the one customer verdict that could be checked was a needless "call a pro" (C098) | Weekly audit | Live over-nudge |
| 8 | Silent non-returners (12) | Survey lapsed customers from booking table | Reasons coded |
| 9 | Control 0.05 assumed (12) | Query past faulted-trade bookings | Holdout rate |
| 10 | Contamination (9) | Demo log, holdout question | Holdout "used a check" |
| 11 | Novelty press-only (9) | Search Reddit, YouTube; open app | "Used another tool first" |
| 12 | Privacy unreviewed (9) | Review before stage 1 | Old text = 0 |
| 13 | Review negativity bias (8) | Live ratings against review mix | Fine-job share |
| 14 | Unknown fields (6) | Add to check-in | Share "other" |

## 5. What would change our mind

1. Diary: UC weighed (thought of or opened) before the fix in 40% or more of needs: UC is in the frame and loses on price or trust, so the stand-in problem is wrong.
2. Open-at-fault under 10%, or high only before day 30: recall fails.
3. "Call a pro" over 80%, UC chosen under 10%, or pull-forward 0.5 or more: no net gain.
