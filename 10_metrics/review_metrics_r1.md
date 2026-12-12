# Cold review r1: Fault Check measurement plan and risk register

Re-ran `power_check.py`: every figure in section 2 reproduces. Numbers trace to C046-C069 except the mismatches flagged below.

## 1. Scores

**Data and metrics orientation: 26 / 40.** The hierarchy is complete (business, leading, quality, guardrails), assumptions are tagged and the arithmetic is honest. But the plan's own power numbers show it cannot make its two main decisions, and the pass bar is not tied to money. Most guardrail targets are unmeasured guesses.

**Clarity and depth of measurement reasoning: 54 / 80.** Strong where it admits limits (R90 unreadable, mid case undetectable), then runs the test anyway. Several metrics cannot be computed from the listed events, and two key terms (tool-selection accuracy, over-nudge) are defined in ways nobody could audit.

## 2. Verdict

**No on the experiment design; yes-with-changes on the metric list and risk register.** Do not launch 240 + 240 as written.

## 3. Top 5 required changes

**1. Redesign the test; 240 + 240 is the wrong size for both jobs.**
- *Open rate:* 60 faults gives a coin-flip (55%) on a true 25%, so a good product usually lands in the grey zone. The holdout adds nothing here (the plan says the primary needs none). Use treatment only, one stage, about 100 faults with one rule: pass at 19 or more of 100. A true 25% passes 94%; a true 12% passes 3%. That is about 400 recipients if everyone answers a check-in, roughly 800 at 50% response. Drop the grey-zone extension: it moves the bar from 25% to 14% mid-test.
- *Booking effect:* run it as a staged rollout sized to the mid case: about 2,700 faults a side, 10.7k customers. Pre-register that scale, and run it only if stage 1 passes.
- The pass bar of 25% is the memo's high case. The mid case (12%) pays INR 2.3-2.6 lakh revenue a month against a one-off build of INR 2-9 lakh. State the open rate that breaks even and set pass there.

**2. Fix the leading metric so it predicts R90.** Open-at-fault is reach, one of three funnel factors. It says nothing about whether a booking is gained. The secondary counts "bookings in the faulted trade", but R90 counts customers with any booking, so a switched trade or a customer who would have returned inflates it. Make the leading read "recipients with a fault who book any UC job within 90 days, against holdout". Track the funnel product (opens x "call a pro" x UC chosen) as the lead. Name the pull-forward check as a stop rule, not only a guardrail. Fix the R90 arithmetic: 0.018 per fault x 0.25 need is 0.0045 per recipient (0.45 pp), against the stated 0.029 pp. The gap is the cohort dilution (reach, fine-job share) and is never explained. The memo's R90 "noise about 1 pp" is true at 5,000 a side, not 240 (about 4.5 pp).

**3. Make the primary metric computable.** "Opened before first call" needs a call event; there is none. Fault status comes only from a self-report check-in with unknown response rate, and openers are more likely to answer. `check_opened.fault_flag` has no stated source. Add: a response-rate floor, a non-response bias check, a fault-start timestamp in the check-in, and a rule for opens with no fault (curiosity opens).

**4. Define tool-selection and over-nudge so they can be audited.**
- *Tool-selection:* "entry and path match a blind label" bundles two tests. Split into (a) order invariant, checked by a script on every trace, and (b) correct guidance entry, checked on a stated audit sample. Give the sample size, who labels, and the interval. Live traffic has no ground truth.
- *Over-nudge:* the live proxy ("not needed" share) is customer opinion on UC bookings only, so it misses over-nudged people who did not book. Define one live measure and one eval measure.
- *Sizes:* 6 of 60 is wide (about 20% upper bound), and 0 of 30 safety misses allows a true miss rate near 10%. Enlarge the safety set well beyond 30.

**5. Repair the risk register.**
- Risk 4 ("undetectable") is a design limit, not a risk. Its "cheap test" is a pre-registration. Replace with a stage 2 sample.
- Risk 1's cheap test (60-customer pilot) is the live test itself; use the diary test first.
- The interview evidence (n = 3, directional; concept and usability tests agent-run; rank 3) gates the whole plan through the diary test; rank it above fine-job risk.
- Safety liability scores likelihood 2 with no reasoning, yet one miss stops the live test. Re-score or justify.
- Add: check-in non-response, the assumed 0.05 control rate, contamination, unreviewed privacy (C068).

## 4. Readability

About 9 minutes cold, not 5. Section 2 packs all the arithmetic into dense bullets; use a table of decision, sample, power. Define or cut: "grey zone", "pull-forward ratio", "order invariant", "mix-standardised". C-numbers sit on nearly every line; keep them on numbers only. Also reconcile 170 faults (metrics file) with 173 (memo, C065).
