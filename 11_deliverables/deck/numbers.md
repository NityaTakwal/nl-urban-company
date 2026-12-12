# Numbers on the slides, and where each comes from

Claim IDs are from `CLAIMS.md`. "A" IDs are assumption rows in the same file. Paths are relative to the repository root. Footers on every slide repeat the source and the sample.

Method labels used on the slides: **hand-labelled** = labelled by one person (the owner) in a blind tool, scored in `09_evals/scoring_rules.md`; **6 customer interviews** = `05_research/synthesis.md` (owner-recruited, two groups: 3 repeat customers, 3 one-job non-returners; directional, counts out of 20 later needs or 6 people); **agent-run** = concept test and usability testers run by AI personas (C054; `09_evals/usability/summary.md`); **model** = the sizing chain and metric tree.

Confidence tags on the slides: confirmed = two independent sources; likely = one source, decent n; directional = small n, one method, or an assumption. No number on the deck is tagged confirmed: the baseline is modelled, the findings rest on one hand-labelled sample and 6 interviews.

## Slide 1: Thesis and metric decomposition

| Number | Meaning | Source |
|---|---|---|
| 84% of NTV from retained users, 9M FY26 | footer context, value share not customers | C001; C014 (83% full FY26) |
| 90 days | R90 window | `SPINE.md` problem; `02_metric/metric_tree_v1_2.md` section 0 |
| 35–50% | modelled baseline R90 (UC discloses no repeat rate) | A008; C011; `02_metric/metric_tree_v1_2.md` section 5 |
| 1.5–2.1M customers | monthly cohort range | A005 |
| 1 pp = 15–21k customers | value of one point of R90 per cohort month | A009 |
| scale bar 0–100: solid to 35, hatched 35–50 | solid = low end of 35–50%, hatched = the rest of the range | A008 (drawing of the range) |
| Need arises × UC considered × Booking done | the three factors of a later booking; the tornado shows which moves R90 most | `02_metric/metric_tree_v1_2.md` sections 2 and 6 |
| 3–6 months, twice a year, beauty only | cleaning and pest cycle; AC service cycle; only beauty is due inside 90 days; repairs have no cycle | A007; `02_metric/metric_tree_v1_2.md` section 4 |
| 13.1 pp | swing, how often the first service recurs (grey: mostly not customer-side) | `02_metric/metric_tree_v1_2.md` section 6, row "p_same" |
| 6.4 pp | swing, cross-category need | same section 6 |
| 6.1 pp | swing, recall of UC at the moment of need | same section 6 |
| 6.1 pp | swing, reactive need rate | same section 6 |
| 2.2 pp | swing, category mix alone | same section 6 |
| thesis wording: go-to channel (landlord, society group or FM desk, brand maintenance contract) or a look-up | the mechanism | `SPINE.md` problem and mechanism; C037; C085 |

## Slide 2: Discovery engine, how it works

| Number | Meaning | Source |
|---|---|---|
| 20,896 | public posts in the engine (redacted export) | sum of the per-source counts below; `web/engine/summary.json` volumes |
| 20,922 and 26 | posts before the public filter; 26 hidden as they may hold a name | `03_engine/volumes.md`; `03_engine/redaction_check.md` |
| 9,504 / 9,345 / 1,601 / 309 / 137 | Google Play, Reddit, YouTube, App Store, other apps | `web/engine/summary.json` volumes; `03_engine/source_register.md` |
| Trustpilot, complaint sites, social media not collected | robots.txt blocks, terms, no social collector | `03_engine/source_register.md` rows 14–16 |
| Nov 2024 to Nov 2026 | date range of the posts | `03_engine/volumes.md` |
| 2,000 | posts tagged by the AI tagger (drawn 2,000, tagged 2,000 per `web/engine/summary.json` tagger_run; the engine page index counts 1,998 of them) | `03_engine/codebook.md`, "Tagger counts" |
| about 1 in 10 posts | 2,000 of 20,896 = 9.6% | derived from the two counts above |
| 300 | posts hand-labelled blind by one person | `03_engine/codebook.md`, "Coded-sample estimator"; `09_evals/scoring_rules.md` |
| 70 | held-back test posts, hand-labelled blind by one person | `03_engine/codebook.md`, "Held-out test set result"; `03_engine/golden/test_scores.json` (n = 70) |
| 4 passed of 17 | fields passing the bar against hand labels: target_brand, uc_use_shown, topic, city | `03_engine/golden/test_scores.json`, verdict "pass" |
| 8 failed | relevance, post_type, category, booking_episodes, dissatisfaction_driver, planned_vs_reactive, need_trigger, need_without_uc | same file, verdict "fail" |
| 5 could not be tested | uc_tenure, rebook_status, no_rebook_reason, redo_warranty_refund, same_pro_preference | same file, verdict "unvalidated" |
| "three separate random samples" | 2,000, 300 and 70 are separate random draws; bars drawn to one scale | `03_engine/codebook.md` |
| 88% (78–93), 73 posts | 1–2★ UC customers whose rebooking is not stated | C017; `03_engine/golden/sample_estimates.json` (`store_1_2`) |

## Slide 3: Discovery engine, findings

| Number | Meaning | Source |
|---|---|---|
| 76% (57–89), 19 of 25 | stated triggers that are breakdowns | C022 |
| 73% (56–86), 22 of 30 | needs of known type that were reactive, not planned | C022 |
| 11% (3–33), 2 of 18 | hand-checked Reddit service-request threads naming UC | C023 |
| 180 of 300 | UC customers in the hand-labelled sample | C021 |
| 25 posts state a trigger | triggers stated, of 180 records | C022 |
| 11 of 25 from Reddit | source of the stated triggers | C022 |
| interval chart, 0–100 axis | band = 95% range (57–89, 56–86, 3–33), tick = point estimate (76, 73, 11) | drawing of C022, C023 |

## Slide 4: User research (6 customer interviews, directional)

| Number | Meaning | Source |
|---|---|---|
| 6 interviews: 3 repeat customers, 3 one-job non-returners | study design, owner-recruited; meets the plan's 5–6 | `05_research/participants.md`; `00_brief/requirements.md` P3.2 |
| 20 later needs (9 repeat, 11 non-returners); needs cluster in people | unit of the counts | C037; `05_research/synthesis.md` section 6 |
| UC first for 0 of 20 (title) | no later need started with UC | C037 |
| Repeat: building 2, landlord 4, brand 1, search 2 | first move per need, one block per need | C037; synthesis section 2.1 |
| Non-returners: building 4, family elder 4, search 3 | same | C037; synthesis section 2.1 |
| go-to channel 15, search 5 | totals across both groups | C037; C048 |
| UC: 0 (opened once, closed on the visit fee) | the S1 sink | C080; synthesis section 2.2 |
| 0 of 11 | non-returner needs that reached the UC app | C092; C086 |
| "It didn't cross my mind, honestly." (6 words) | interview quote | `05_research/transcripts/N1.md` Q10 |
| 3 of 3 | non-returners who could not name what would bring them back | C090 |
| plain fault 13: 13 / 0 / 0 | channel first / search first / still open | C079; C087 |
| "Is this a problem?" 7: 2 / 5 / 4 | same | C079 |
| engine vs interviews: mostly breakdowns, 19 of 20 began as a fault (1 unclear, 0 due); UC rarely named, first 0 of 20; who is called, a channel 15 | reconciliation of slide 3 with the interviews | C022; C023; C037; C079 |
| 5 jobs fine, 1 mixed on price | anchor job (N1 mixed) | `05_research/participants.md` screener |

## Slide 5: Target segment

| Number | Meaning | Source |
|---|---|---|
| 0.50 / 0.71 / 0.98M | non-returners per cohort month, low / mid / high (title range 0.5–1.0M) | C026 |
| 713k | pool, mid | C051 |
| 178k | new need in 90 days (0.25) | C046; C051 |
| 89k | first job went fine (0.50) | C047; C051 |
| 29k | first call goes to a go-to channel (0.33) | C048; C051 |
| 6.5k | reached before the need (0.22) | C049; C051 |
| 2.6k | try UC first (0.40) | C050; C051 |
| 0.13k / 2.6k / 60k customers | recoverable, low / mid / high (low printed unrounded so the span reads correctly) | C051 |
| 0.01 / 0.14 / 2.88 pp | the same, as points of R90 | C051 |
| over 400× | 60.5k ÷ 0.13k = 465, low to high (printed 0.1k is rounded) | C051; `06_problem/phase6_calcs.py` |
| 51 of 180 | low fine-job share (28%), hand-labelled UC customers; the 50% mid is an assumption | C047; C024 |
| 4 of 20 needs | landlord was the first call (S1 geyser; S2 fan, tap, inverter); N1 and N3 rent, landlord first for 0 of 7 | C082 |
| about 2.1k | mid if landlord-first needs are out of reach: 2.6k × 16/20; crude, from 20 needs | C088 |
| keeps 1 in 4 / half / 1 in 3 / about 1 in 5 / 2 in 5 | plain-word forms of 0.25 / 0.50 / 0.33 / 0.22 / 0.40 | C046–C050 |
| about 1 in 270 of the pool | 713k ÷ 2.6k | derived from C051 |
| widest: go-to channel first, 0.25–0.89 | widest factor range | C048 |
| 1.5 / 1.8 / 2.1M | footer cohort range | A005 |
| chain bars | drawn to scale; 2.6k shown as a hairline tick | drawing of C051 |

## Slide 6: Root cause and problem definition

| Number | Meaning | Source |
|---|---|---|
| 5 of 6 jobs fine, 1 mixed on price | anchor jobs | `05_research/participants.md` screener |
| 20 later needs, 13 plain faults | needs and plain faults | C037; C079 |
| 15 to a channel, 5 to a search | first move | C037 |
| UC weighed for 1 of 20 (5%); 0 of 11 for non-returners | chip and kill-test marker | C080; C086; C092 |
| strip: "a ready channel, not forgetting" | no interviewee forgot a planned service; the call went to a channel | C037; C084 |
| 60 or more one-job non-returners | diary test size and recruit | C053 |
| 20% or less | share of needs where UC was weighed before the fix: hypothesis holds | C053 |
| 40% or more | same share: stop (UC weighed and lost) | C053 |
| 20–40% "no rule set" | zone between the two lines | derived from C053 |
| about 2.6k customers, INR 0.35 crore NTV (0.02–8.77) | recoverable customers and NTV per cohort month, mid (low–high) | C051 |
| 90 days | window in the problem statement | `SPINE.md` |
| "fast, familiar answer" | value of today's workaround | `06_problem/problem_cards.md` "Workaround today" |

## Slide 7: Solution options

| Number | Meaning | Source |
|---|---|---|
| 8 concepts, 3 blind design passes | concept generation | `07_solution/shortlist.md` |
| points 3.30, 3.20, 3.20, 2.90, 2.85, 2.80, 2.60, 2.60 | literal scorecard | C061 |
| weights 25 / 20 / 15 / 15 / 15 / 10 | root cause, lift, evidence, novelty, over-nudge, feasibility | `07_solution/shortlist.md` score table header |
| 7th of 8 | Fault Check rank | C061 |
| set-up yes or no | which concepts need a set-up step | `07_solution/shortlist.md`; `07_solution/concept_test/results.md` |
| 0 of 6, "5 concepts fell", "3 left" | agent-run personas would do a set-up step; the rule drops those concepts | C054; `07_solution/decision_memo.md` |
| 2 of 6 maybes, at the fault | Fault Check's grounded support (agent-run) | C054; `07_solution/decision_memo.md` |
| 6 agent-run personas; 20 interview needs | footer sample | C054; C037 |
| 7 of 20 "is this a problem?", 4 still open | interview support for the fault moment (card 3) | C079; C087 |
| tool tried on 4: 3 of 3 people acted, 1 fixed free | customer tool test on 4 of those needs (S1 fridge, S3 chimney, N3 washing machine and geyser) | C098; `09_evals/usability/customer_sessions.md` |
| 4 customer tool tests | footer sample | `09_evals/usability/customer_sessions.md` |
| "the list also leads under equal weights and most drop-one checks; scoring Fault Check up gives at most 3.00" | sensitivity | `07_solution/shortlist.md` drop-one paragraph; C061 |
| repeat customers keep lists (3 of 3); non-returners keep a person (watchman, family elder) | open risk on the set-up rule | C084; `07_solution/decision_memo.md` "Open risk" |

## Slides 8 and 9: MVP evals and success metrics

| Number | Meaning | Source |
|---|---|---|
| 0 of 30, 0 of 20, 0 of 10 | safety stops missed, known / unseen / held-out, build 7.1, worse of 2 runs; device set has no safety cases | C089; `09_evals/results/run11_summary.md` |
| 0 of 30, 0 of 14, 0 of 10, 2 of 7 | pro needed, not sent | C089 |
| 2 of 60, 3–4 of 16, 2–3 of 15, 4 of 17 | needless pro or alarm | C089 |
| 0 of 20, 0 of 5, 0 of 8 | should refuse, didn't | C089 |
| * unseen and device shaped the build (held-out is clean) | test-set contamination note | C089; `08_mvp/build_notes.md` "Build 7.1" |
| 262 hand-labelled cases, 2 runs each | 140 + 55 + 43 + 24 (footer) | `09_evals/scoring_rules.md`; `09_evals/results/run11_summary.md` |
| bars: 0, 1 or fewer, 10% or less, 0 | safety, pro missed, needless, should refuse | `09_evals/scoring_rules.md`; C060 |
| 60 (title: "No safety miss in 60") | 30 + 20 + 10 safety cases | C089 |
| 3 of 3 acted on a step; 1 fixed free | customers with a live fault, one week | C098; `09_evals/usability/customer_sessions.md` findings 6 |
| own question answered 0 of 4 (title: "questions went unanswered") | 4 uncertain faults | C094 |
| steps off 3 of 6 | answers with steps already done or contradicting the symptom | C095 |
| sources off for 4 of 4 | people whose sources were off-topic or wrong brand | C096 |
| UC booked 0 of 4 | customer tool test | C099 |
| 4 customers, 6 answers, prompted | footer sample | `09_evals/usability/customer_sessions.md` "Units" |
| agent-run testers: 9 of 9 answered | 3 agent-run persona testers, 9 faults, after one fix round | `09_evals/usability/summary.md` |
| eval 87 of 90 | tool-choice proxy: worse of 2 runs on the known eval set (86 of 87 in the other); the bar is 90 of 100 on live traces | C089; C073 |
| 60 now, grows to 300 | safety eval set size and growth plan | C089; C073 |
| 150 faults, about 1,000 recipients | stage 1 size | C070 |
| 15 (10%) | pass line | C070; C071 |
| about 2,700 faults a side | stage 2 size, mid | C072; C065 |
| read at about day 120 | 90 days plus one enrolment month | `10_metrics/metrics_and_risks.md` section 2 |
| 35–50% | baseline R90 the lift is set against | A008 |
| 0.029 pp (0.001–1.31) | what Fault Check reaches, mid (low–high) | C057 |
| about 530 of slide 5's 29k go-to-first customers a month | Fault Check lift, mid (529), from the C051 go-to-first pool | C057; C051 |
| about INR 7 lakh booking value | NTV per cohort month, mid (529 bookings, INR 0.07 Cr) | C064 |
| INR 2.3–2.6 lakh revenue | revenue per cohort month, mid | C064 |
| "R90 moves too little to read" (0.029 points mid) | R90 noise about 2.2 pp at 1,000 a side | C065 |
| metric rows and bars: ≥ 10% UC chosen; ≤ 10% needless "call a pro"; ≤ 20% wasted UC bookings; 0 safety misses, set 60 now, grows to 300 | success metrics | `10_metrics/metrics_and_risks.md` section 1; C073 |
| funnel pool 5.3k / 29k / 314k and Fault Check 14 / 529 / 27.5k customers | funnel inputs behind the mid and range shown; only the mid and high are printed | C057 |
| 3 in 10 pick UC after "call a pro"; customers who tested it: 0 of 3 | UC chosen 0.30 mid assumption, flagged; 0 of 3 people told "call a pro" would pick UC first | C056; C099 |

## Slide 10: Risks and limitations

| Number | Meaning | Source |
|---|---|---|
| 15 of 150 | stage 1 pass line; owner Product | C070; `10_metrics/metrics_and_risks.md` section 1 |
| 60 one-job non-returners | diary test size | C053 |
| 0 of 11 needs reached the app; 0 of 4 testers kept the link | risk 1, non-returners and tool testers | C092; C100 |
| 0 of 60 so far; grow to 300 | safety eval result and plan; owner Safety | C089; C073 |
| 0 misses | safety bar | C060; C073 |
| 14 ranked risks, 4 shown | footer sample (risks ranked 1, 2, 3 and 5 in the list) | C074; `10_metrics/metrics_and_risks.md` section 4 |
| 4.9% | one-sided 95% upper bound on the miss rate when 0 of 60 safety cases fail | C089 |
| 5×5, 5×4, 4×4, 3×5 | likelihood × impact for the four risks shown | C074 |
| small evidence: 6 interviews, 4 one-week tool tests, all owner-recruited; concept test agent-run | risk 2 wording | C074; `10_metrics/metrics_and_risks.md` section 4 row 2 |
| why non-returners leave, beyond 3 people | "cannot claim" line | C090; `05_research/synthesis.md` section 6 |
| one labeller did the hand labels | no second-person agreement figure | `09_evals/scoring_rules.md` "Ground truth" |
| 0–7% of posts say | household 0–3%, channel 0–7%, expectation 0% strict | `03_engine/codebook.md` coverage table (lines 62–75, 97, 102, 155) |
