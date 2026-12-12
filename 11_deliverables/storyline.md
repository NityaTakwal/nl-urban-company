# Deck storyline (10 slides)

Read only the titles in order: they must tell the whole story. Each slide makes one claim and gives its proof, in 60–110 words (130 on slides 3 and 8 if mostly diagram). Every number carries its base (n) and a confidence tag: confirmed (two independent sources), likely (one source, decent n) or directional (small n, one method, or an assumption). Each slide has a footer line giving the source and the sample.

Sources of truth: `CLAIMS.md` (use current values only; C059, C063, C066, C067 and C069 are superseded), `SPINE.md`, plus the files named per slide.

## 1. The problem and the headline number
**Title:** UC is the stand-in, not the go-to: a home's next fault goes to someone else first
- R90: the share of a month's new-anchor customers who book again (any category, InstaHelp excluded) within 90 days. Modelled baseline 35–50% (assumption; not disclosed by UC). Cohorts of 1.5 / 1.8 / 2.1M, so 1 pp = 15–21k customers.
- The problem statement in one line (SPINE).
- What this deck proves, in 3 bullets: where R90 leaks; why; what to build and how we'd know.
- Link strip: Discovery engine, Fault Check, AI evidence log.

## 2. Metric decomposition
**Title:** Outside beauty, few services recur within 90 days, so winning the next, different need is the lever
- Tree: R90 = need arises × UC considered × booking completed, by anchor category group (`02_metric/metric_tree_v1_2.md` §4, §6).
- Category cycles: beauty inside 90 days; cleaning and pest borderline; AC and appliance outside; repairs reactive.
- Tornado, customer-side inputs: recall at the moment of need 6.1 pp swing; reactive need rate 6.1 pp; cross-category need 6.4 pp. Category mix alone: 2.2 pp. Tag all of it as model sensitivity, not measurement.
- Mark the gap: the reactive and cross-category branch.

## 3. Discovery engine: how it works (also exported alone as the engine's 1-slide explainer)
**Title:** 20,896 public posts, tagged by AI and checked against human-coded samples before any number was used
- Flow: collect (sources and counts from `03_engine/source_register.md` and `volumes.md`), then redact names, then AI tagger (2,000 posts), then validation on a held-out test set, then a coded random sample (n = 300, hand-labelled by one person in a blind tool), then the engine site.
- Honest checks: the tagger failed the bar on 8 fields and 5 could not be tested, so only 4 are used; core shares come from the coded sample. Posts cannot show a repeat rate: rebooking is unknown for 88% (78–93) of 1–2★ UC customers.
- "Try it" line: the link and the first click.

## 4. Discovery engine: findings
**Title:** Later needs are mostly breakdowns, and UC is rarely the first name people ask for
- 19 of 25 stated triggers are breakdowns (76%, 57–89; C022).
- UC named in 2 of 18 service-request threads (11%, 3–33; C023).
- 1–2★ UC customers' drivers (n = 73): support or refund 42% (32–54), quality 32% (22–43). Both out of scope (no price, pro or refund levers), shown for completeness.
- What the engine cannot see: who people call first. That is why research comes next.

## 5. User research
**Title:** In 20 of 20 later needs across 6 interviews, the first thought was not UC
- Method tile: 6 customer interviews recruited by the owner in two groups, 3 repeat customers (S1 to S3) and 3 one-job non-returners (N1 to N3); 5 anchors fine, 1 mixed on price. Counts are out of 20 later needs or 6 people, directional (C037). Say plainly what n = 6 cannot represent.
- Results: first thought a go-to channel in 15 of 20 needs (building 6, landlord 4, family elder 4, brand contract 1), self-diagnosis in 5 of 20, UC first in 0 of 20; UC opened in 1 of 20 and 0 of 11 for non-returners; "is this a problem?" in 7 of 20, including all 5 search-first needs; forgot a planned service 0 of 3 repeat customers; doubt about UC diagnosis or price 4 of 6 people (C037, C079, C081). Risks to name: app reach for non-returners (C092) and booker is not always the fixer, 1 of 6 households (C093).
- 2 short quotes, 20 words or fewer each, with (S#, Q#) (`05_research/synthesis.md`).
- Engine vs interviews, agree or conflict, in one 4-row mini table (synthesis §5).

## 6. Target segment
**Title:** Home-care customers without a reason to come back: 0.5–1.0M non-returners a month
- Who: anchor in cleaning, pest, AC or appliance, or repair. 0.50 / 0.71 / 0.98M non-returners per cohort month (C026, assumption).
- Why first: long cycles, so the next need is a different job; there is no UC slot for it.
- Addressable sizing chain (C051): 0.1k / 2.6k / 60k customers = 0.01 / 0.14 / 2.88 pp. Low confidence; every factor is an assumption.

## 7. Root cause and problem definition
**Title:** Not forgetting: the household turns to a channel it already has, or looks it up, and UC is not in the frame
- Causal chain: fine job, then a new need, then the landlord, group, brand contract or a search gets the first move, then UC only as a price check (C037, C080).
- Not seen in the interviews: forgetting a planned service 0 of 3 repeat customers; a UC diagnosis ending a need 0 of 20 (n = 6, directional). Price, refunds and pros are out of scope.
- Final problem statement (one sentence). Kill test: diary study, 60 or more one-job customers who did not return, each with a new need; share of needs where UC was weighed before the fix: holds at 20% or less, stops at 40% or more.

## 8. Solution and MVP
**Title:** Fault Check: help at the moment something breaks, before the call goes elsewhere
- How it was chosen, honestly: 8 concepts from 3 blind designers. 0 of 6 agent-run personas would do a set-up step, while 3 of 3 repeat customers already keep numbers or lists and 0 of 3 non-returners do (open risk, C084). Fault Check is 7th of 8 on the fixed scorecard and was chosen by a stated gate, not by points (`07_solution/decision_memo.md`).
- What it does: arrives with the finished job; describe the fault; get safety stop, fix yourself, wait and watch, or call someone, with reasoning and a public source. Never books.
- AI/rules split: code owns safety and refusals; AI reads free text (English, Hindi, Hinglish).
- Not in UC today: triage exists only for UC's own devices (press inventory).
- A screenshot of the live tool and its link.

## 9. MVP test and success metrics
**Title:** No safety miss in 60; customers acted, but questions went unanswered (deck slide 8).
- Evals: build 7.1, 262 hand-labelled cases in four sets, worse of 2 runs: safety misses, pro needed not sent, needless pro or alarm, should-refuse misses (C089).
- User tests: 4 customers (interviewees) used the live tool on their own fault for a week: they acted on it (3 of 3), but their own question ("is this normal?") went unanswered (0 of 4), steps ignored what they said in 3 of 6 answers and sources missed the fault for 4 of 4 (C094–C098). 3 agent-run persona testers covered 9 faults before and after one fix round.
- Live test: stage 1 about 1,000 recipients and 150 faults; pass at 15 opened at the fault (10%, from break-even); kill if "call a pro" is over 80% of opens, UC chosen under 10%, or any safety stop is missed. Stage 2: staged rollout with a holdout, about 2,700 faults a side.
- Lift and money at mid: 0.029 pp R90 (range 0.001–1.31), about INR 2.3–2.6 lakh revenue a cohort month. R90 itself cannot be read at a realistic test size (C070–C074).

## 10. Risks and limitations
**Title:** The biggest risk is that nobody opens it at the fault; the first test checks exactly that
- 3-column risk table (risk, why it matters, cheap test and metric), 4–5 rows, from `10_metrics/metrics_and_risks.md`. Include: never opened at the fault; fine-job customers untested; interview evidence is n = 6 and directional, the tool test is 4 prompted customers, and the concept test is agent-run; a safety miss.
- Limitations: what this evidence cannot claim.
- Next step.
- Link strip again: engine, Fault Check, AI evidence log, demo video.
