# Cold review of the problem decision (round 1)

## 1. Scores

- **Clarity and depth: 58 / 80.** The mechanism is real, specific and tested against two rivals that the research rejected (no forgetting, no trust rejections). The thinking moved honestly (two cards merged, one dropped). But the root cause is shown to hold when the job went fine in one engine record and 3 interviews, and the sentence leaves a new reader lost.
- **Data and metrics: 24 / 40.** The sizing arithmetic is clean and every factor is labelled an assumption. But the headline "mid 0.39 pp" rests on three guessed factors, the range is 100x, the pass/kill test does not match the sizing, and the pp conversion quietly changes cohort size between low, mid and high.
- **Problem framing: 15 / 20.** "UC is the stand-in, not the go-to" is memorable and non-obvious. It loses points because the memo never says what a product would do about it.

## 2. Verdict

**Yes-with-changes.** Fund a short, cheap check (the diary test and one pre-need concept test), not a full build. The mechanism is credible; the size is unknown.

## 3. Top 5 required changes, by impact

1. **Make the kill test match the sizing.** Mid sizing assumes 45% route first to a go-to channel. The test passes at 30% and kills at 15%. At 30% the mid falls to about 0.26 pp, and with 30 people the error is plus or minus 8 points, so 15% vs 30% cannot be told apart. Fix: pass at 40% or more, kill under 20%, sample at least 60 who had a need. Say that about 120 customers must be screened, since only about 25% have a need.
2. **Say plainly the premise "even when the job went fine" is untested.** The pool in the sizing is all Segment A non-returners, but the sizing pool includes customers whose job went wrong. Add a line: "Sizing includes non-returners whose job went wrong; the fine-job share is unknown (C024, C031: 2 known-lost of 49)." Add a sizing row for the fine-job share or halve the mid again.
3. **Fix numbers that do not trace.** (a) The need factor (0.15/0.25/0.40), reach (0.10/0.22/0.35) and switch (0.25/0.40/0.55) have no claim ID; give each a row in CLAIMS.md as assumption with the reason for the range. (b) A009 is outside C021–C045; cite its row. (c) The pp column does not follow from the table: 67k is 3.2 pp only on a 2.1M cohort, mid uses 1.8M, low 1.5M. State this, or use one cohort size. The low and high ends also move the money value of 1 pp at the same time, which widens the range further. (d) The 0.45 mid is about 20 points above the only India-side bound the memo has, and its US analog (0.58) is a stated intent from a plumbing survey; label it that way.
4. **State the product lever, or admit it is not known.** The mechanism says "nothing assigns UC to the go-to slots before the need." Only one case shows UC holding a slot, and it came from a weekly plan. The interviews show no case of UC holding a repair slot (0 of 9 needs went to UC first). Reach before the need is never measured, and UC cannot know when a need will arise. Add one paragraph: which in-scope actions could occupy the slot (a saved "who I call" per trade after the job, a plan, a cross-category set-up after a good job), why none is a discount, price or pro-side change, and that a plan may be hard to separate from pricing. Without this, "solvable" is a claim, not a finding. Lower Solvable from 3 to 2 or justify it.
5. **Narrow the locked sentence and mark the gap.** The sentence asserts the cause ("because the household already has a go-to channel"). The evidence is 3 interviews, one engine author, and one US survey. Change "because" to "we think because" or add "(hypothesis; test: diary)". In SPINE.md "Top evidence", mark the interview line as n = 3 and recruited by the owner.

## 4. Readability

- The interview method label is pasted in full several times in the memo. Define it once ("3 customer interviews, S1 to S3") and use "S" after that.
- The locked sentence is about 80 words with three "when/even when/because" clauses. Split it: who, when, why.
- Undefined jargon: lambda_reactive, lambda_cross, OA1, OA3, NTV, pp, ASSUMPTION, "Holds-when-fine", "Triangulated". Define once or drop. The "Outcome to move" line is unreadable cold.
- The closing "How the research tested the engine" block is fragments ("Tripped our own earlier rule"). Name the rule or cut it.
- Claim IDs sit mid-sentence; move them to a trailing column. The runner-up table header repeats the method label; use "Why it lost".

## 5. Keep

1. **The honest merge and its caveat.** The memo says the lead over Card 1 comes mostly from the wider pool (same chain on the same pool gives 0.19 pp).
2. **The research that killed two obvious answers.** "They forget" and "they don't trust UC" were tested directly and found absent (0 of 3 forgot a planned service; 0 of 9 later needs ended in a UC diagnosis), so reminders and trust badges are not the solution.
3. **The pre-mortem and the switch conditions.** Need incidence, reach before the need, and pro capture are the right three failure modes, and each has a named check.
