# Review of the solution: Fault Check (round 1)

I re-ran the arithmetic in `phase7_calcs.py` and it traces to C046-C062. The chain (pool 6.4k / 29k / 314k, then Fault Check 80 / 1.4k / 43k customers, 0.078 pp mid) is correct. My concerns are about judgement, not arithmetic.

## 1. Scores

- **Creativity of solution: 38/60.** The "first place to decide what is wrong" is a real, grounded insight, and the three-way verdict (fix it, wait, call your person) is honest. But the winner is a blend of two concepts already on the table (A2 delivery plus C3 content), UC already runs diagnosis for its own devices, and the mechanism does not take the go-to slot.
- **Clarity and depth: 56/80.** Decision points, rejected options and the non-AI version are laid out well, and the memo admits the win is within noise. It loses marks because the score changes are hard to follow, the claim "removes the root cause" is stretched, and the memo is dense.
- **Data and metrics: 24/40.** Every number has a claim row and the assumption labels are honest. But there is no control group, no minimum detectable effect, no money value for the winner, and only one re-weighting was run.

## 2. Verdict

**Yes, with changes.** Fund the cheap web demo (the safety evals) now. Fund the live test only after the diary test passes and the kill rules below are fixed. Do not fund a build on the lift case alone.

## 3. Top 5 required changes

**1. Fix the re-score; it reads as reverse-engineered.** Fault Check is a new entrant added after the test, and the first re-score had K winning before a correction (`shortlist.md`, "an earlier version... ranked K first"). The win comes from three judgement calls:
- Root cause 4. The criteria define 1 as "acts only once the need exists". Fault Check acts at the fault, so a strict reading is 2 or 3.
- Lift 3. The mid is 0.078 pp, below the 0.08 band line. It reaches band 3 only because the script rounds to 2 decimals first. Unrounded, it is a 2.
- Evidence 2. The scale says 2 needs a cited study with an effect size, and Fault Check has none (it admits "no published outcome"). Yet K was cut to 1.

Applied plainly, Fault Check scores 3.15 or lower and K wins. Required: re-score with a second scorer blind to the totals, run equal weights and drop-one-weight (the rubric asks for both), and state the winner as "tie". Choose Fault Check on the argument about the untested step, not on the table.

**2. State what Fault Check does and does not remove.** It does not remove "the household already has a go-to channel"; the memo says it "keeps the regular person". It targets a neighbouring problem, the diagnosis step before the call. UC wins a booking only if the person is away or the verdict is "call a pro" and UC is picked. Say that outright, and rewrite the root-cause cell.

**3. Fix the switch rate so it matches the kill rule.** The chain gives every opener a 0.40 chance of booking UC. The kill rule accepts "UC chosen after call a pro" at 10%. Run the lift at the real funnel: share of verdicts that say call a pro, times UC chosen. At the kill thresholds the mid lift is well under 0.078 pp.

**4. Make the live test decisive.** Today it measures open rate with no control, so it cannot show any R90 effect. A 0.078 pp lift cannot be detected at any realistic sample. Add:
- a holdout group with no link;
- how a "fault" is detected before the customer calls (self-report prompt? event?);
- the grey zone between kill (under 10%) and pass (25% or more). Mid is 12%, and the memo says a true 12% is killed 1 time in 4;
- a decision for 10-25%.

**5. Say whether 0.078 pp is worth it, in money and cost.** The memo says the lift is "small" but never converts it (C051 gives an NTV line for the old chain only) and never sets build and integration cost against it. The honest framing: the demo is cheap and tests safety; the live test needs UC's team, so it is worth it only if the high case (2.06 pp) is plausible. Also run the app check for existing triage before spending anything.

## 4. Readability

About 8 to 10 minutes for a cold reader, not 5.
- The memo, SPINE and shortlist repeat the same scores and caveats three times. Cut the Solution half of SPINE to ten lines and point to the memo.
- Labels are a barrier: K, M, R, A2, C3, FC, "go-to pool", "switch", "band". Use plain names throughout.
- The re-score section explains five corrections before the result. Lead with the result and the three judgement calls (point 1).
- The kill criteria are scattered over memo, critique and SPINE. Put them in one table: metric, pass, kill, sample.
- A reader cannot tell which numbers are guesses. Mark each assumption inline.

## 5. Strengths to keep

1. **Honest disclosure.** The memo says the win is within noise, that no respondent had a fine job, and that novelty rests on press-only evidence.
2. **Safety design.** Hard-coded stops that the AI can raise but never lower, zero-miss bar, and no coverage tool because a guess repeats a known failure.
3. **Evals set before the build,** with a stricter bar for under-referral than for over-nudging, and a rule-only version that shows what AI adds.
