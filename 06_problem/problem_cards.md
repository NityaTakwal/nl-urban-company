# Problem cards: why UC customers do not come back when nothing went wrong

Phase 4, problem exploration, revision r1. Customer side only. No discounts, coupons, memberships, price changes or pro earnings and management levers.

**Every card below is a hypothesis. The 6 customer interviews are done; what they show is in `05_research/synthesis.md`. None of the cards is a finding.**

All numbers come from `06_problem/problem_calcs.py` (read-only, run with `-I`) and the model in `02_metric/tree_model.py`. Claim IDs are in `CLAIMS.md`. Intervals are 95% Wilson. A number marked ASSUMPTION is an input I chose, with a range, not something the data shows. Pools, movable shares, lever sizes and tornado values are model outputs built on assumptions A004 to A011, so they are all ASSUMPTION. Counts from the coded sample and the corpus are real data with n shown.

Short key: R90 = share of a monthly cohort that books again within 90 days. "Non-returner" = a customer who does not. "Reactive need" = a need outside the job they last booked (a breakdown). Tree nodes used: recall, choice, completion, lambda_same (same-category need), lambda_cross (planned other-category need), lambda_reactive.

---

## 1. Segment and opportunity-area choice

### 1.1 Segments considered

Household type and acquisition channel were screened out before scoring. The codebook shows 0 to 3% and 0 to 7% coverage in the coded sample, so no evidence can be gathered on them.

| Segment | Definition | Non-returner pool per cohort month (model mid, 1.8M cohort; ASSUMPTION) |
|---|---|---|
| A. Long-cycle home-care anchor | Last job was cleaning/pest, AC/appliance, electrician/plumber/carpenter or painting | 712k (clean 340k, AC/appliance 226k, electric/plumb/carp 120k, painting 27k) |
| B. Beauty and wellness anchor | Last job was a beauty or wellness service | 329k |
| C. First-time customers | First booking in window | 133k (from disclosure C005, 8 to 14% of cohort) |
| D. Tier-2 / smaller-city customers | Outside the top 10 cities | at most 104k (upper bound from D18) |

### 1.2 Criteria and weights, fixed before scoring

| Criterion | Weight | How scored |
|---|---|---|
| Size | 30 | Pool per month. 5 = 400k or more, 4 = 300 to 400k, 3 = 200 to 300k, 2 = 100 to 200k |
| Lever | 20 | Movable share of modelled bookings (cross-category plus reactive). 5 = 70% or more, 4 = 55 to 70, 3 = 40 to 55, 2 = 25 to 40 |
| Visible | 20 | Share of the 180 coded UC customers who can be placed in the segment. 5 = 25% or more, 4 = 15 to 25, 3 = 8 to 15, 2 = 3 to 8, 1 = under 3 |
| Evidence | 15 | n in the coded sample. 5 = 30 or more, 4 = 20 to 29, 3 = 10 to 19, 2 = 5 to 9, 1 = under 5 |
| Fit | 15 | Judged from UC disclosures (D08, D15, D17, D18, D24). This is a judgement score |

### 1.3 Scores

| Segment | Size | Lever | Visible | Evidence | Fit | Weighted (out of 100) |
|---|---|---|---|---|---|---|
| A | 5 | 4 | 5 | 5 | 4 | 93 |
| B | 4 | 2 | 1 | 1 | 3 | 48 |
| C | 2 | 3 | 2 | 1 | 3 | 44 |
| D | 2 | 2 | 1 | 1 | 4 | 39 |

Movable share used for Lever: beauty 0.30, cleaning 0.58, AC/appliance 0.78, electric/plumb/carp 0.67, painting 0.97, segment A overall 0.67.

### 1.4 Sensitivity

- Any single score moved by 1 (up or down): A still wins. No flip.
- Equal weights: A 92 vs next best 44. Drop any one weight to zero: A still wins every time.
- Pair stress test (A minus 1 and B plus 1 on one criterion): A still wins. Margin of A over B is 48%.
- Caveat: A wins partly because it is broad (about 60% of the cohort). That is why section 1.6 splits it.

### 1.5 What the coded sample can see (n = 180 UC customers)

Store reviews are reweighted to the Play rating mix (5-star carries 86% of the Play weight; Kish effective n 43.3), so raw and weighted figures differ a lot.

| Cut | Raw | Play-weighted |
|---|---|---|
| Segment A | 61/180 = 34% (27 to 41) | 31% (20 to 46) |
| A1 cleaning and pest | 24 = 13% (9 to 19) | 19% (10 to 33) |
| A2 AC/appliance plus electric/plumb/carp | 34 = 19% (14 to 25) | 12% (6 to 25) |
| Beauty | 5 = 3% (1 to 6) | 5% (2 to 16) |
| Category unknown | 76 = 42% (35 to 50) | 56% (42 to 70) |
| City known | 23 = 13% (9 to 18) | 0.2% (0 to 9) |
| Tenure known | 40 = 22% (17 to 29) | 17% (9 to 31) |

### 1.6 Choice: Segment A, split into two sub-segments

I choose Segment A. Largest pool (0.5M low / 0.71M mid / 0.98M high non-returners per cohort month, ASSUMPTION from A005, A007, A008), highest movable share, and the only segment with enough coded records (61) to say anything. UC says cleaning and pest have "high repeat usage" (D17), so non-returners there are the unexplained ones.

Every card now names one sub-segment. The two sub-segments tie on score. The scores use the 1.2 rubric and are printed by `problem_calcs.py` section 7.

| Sub-segment | Size | Lever | Visible | Evidence | Fit | Score | Share of cohort (model mid, A007 mix; ASSUMPTION) | Share of coded sample, with n |
|---|---|---|---|---|---|---|---|---|
| A1 cleaning and pest | 4 | 4 | 4 | 4 | 4 | 80 | about 29% | 24/180 = 13% (9 to 19) |
| A2 repair and fix | 4 | 5 | 4 | 4 | 3 | 81 | about 29% | 34/180 = 19% (14 to 25) |

Fit is a judgement: A1 is 4 (D17 "high repeat"), A2 is 3 (appliances "moderated" in D17). I do not break the tie. Both go forward.

### 1.7 Opportunity areas (mapped to tree nodes)

| Area | Tree nodes | Plain description |
|---|---|---|
| OA1 | lambda_reactive x recall x choice_reactive | UC comes to mind and is chosen when a breakdown appears outside the last job |
| OA2 | lambda_cross x recall x choice_cross | A planned job in another category (scope, trust) |
| OA3 | lambda_same x recall x choice_same | A same-category need comes due and is noticed |
| OA4 | completion / same-category leakage | The repeat stays inside the app |

Criteria and weights: size 25, evidence 20, solvable on the customer side (including reach at that moment) 20, non-obvious 10, fit 10, MVP 15. Size is from the model: +10 points recall and +10 points choice at 100% reach in segment A, mid case (ASSUMPTION). OA1 +1.67 pp R90, OA2 +1.36, OA3 +1.32, OA4 +1.34.

| Area | Size | Evidence | Solvable | Non-obvious | Fit | MVP | Weighted |
|---|---|---|---|---|---|---|---|
| OA1 | 5 | 3 | 3 | 4 | 4 | 5 | 80 |
| OA2 | 4 | 3 | 4 | 2 | 5 | 4 | 74 |
| OA3 | 4 | 2 | 4 | 1 | 4 | 4 | 66 |
| OA4 | 4 | 3 | 2 | 5 | 3 | 2 | 62 |

### 1.8 OA1 vs OA2 is a near tie

OA1 wins by 7.5%, under my 10% line for "clear". No single plus or minus 1 flips it, and equal weights give 80 vs 73.3. A pair stress test (OA1 minus 1, OA2 plus 1 on size, evidence or solvable) flips it to OA2. So OA1 is the lead area, not the answer. Finalists now cover OA1 (Card 1), OA2 (Card 3) and OA3 (Card 5).

Why lead with OA1: stated triggers are mostly breakdowns, 19 of 25 (76%, 57 to 89; C022); in 16 of 18 Reddit service-request threads from the non-UC query family UC is not named (C023); a moment-of-need test is cheap; the tree puts recall and reactive rate at a 6.1 pp swing each.

Reach risk: OA1 only works if we can reach a customer at the moment of need. Test first with a diary test. Pass at 30% or more of entries with a reachable moment; kill under 15%.

---

## 2. Problem cards

### Common bases

- **The "nothing went wrong" premise rests on 2 known-lost records.** Of 51 of 180 coded UC customers (28%, 22 to 35; 89.5% Play-weighted) with no dissatisfaction driver and no redo, warranty or refund flag (C024): 4 rebooked, 2 say they intend to, none is at risk, 2 are lost, and **43 are unknown**. The 2 lost are one customer whose pro went off the platform (rd_c_mgatexp) and one beauty customer whose service was discontinued (rd_p_1iwrsa8, outside Segment A). So the sample cannot show that a fine booking leads to non-return. It only shows the premise is not ruled out. Interviews decide it.
- Pool A = 0.50M / 0.71M / 0.98M non-returners per cohort month (low / mid / high, ASSUMPTION, C026). A1 is 0.48 of it and A2 is 0.485 (model mid).
- Chain = pool x need share x cause share x reach x lift. Low and high multiply all-pessimistic or all-optimistic factors. They are bounds, not confidence intervals. Each factor is labelled with its claim ID, or ASSUMPTION with its range.
- NTV per core booking INR 1,250 / 1,350 / 1,450 (D13). Revenue is about 34% of NTV (D14). Core bookings only; an InstaHelp return is about INR 92 to 172 and is excluded. An annual figure is 12 times monthly only if every cohort gets the same effect (ASSUMPTION).
- Quote rule: at most 20 words, record ID from `engine_corpus_redacted.jsonl`, no personal names. First-hand failure quotes and price complaints are kept out of the main evidence, because the frame is non-return when nothing went wrong.

### Card 1. Not on the call list

**In short: after a good cleaning job, when something breaks, the customer asks a neighbour or shop first and UC never comes to mind.**

**Sub-segment and area.** A1 (cleaning and pest anchors) with a breakdown outside that job. OA1, recall stage.

**Problem.** For A1 customers, when a fault appears outside the job they last booked, a UC booking does not happen because UC is not among the first people they think to call.

**Trigger.** A fault or fix (leak, switch, AC not cooling) in a category the customer has not used UC for. A house move is a context trigger.

**Why it holds when the booking went fine.** The last booking was good. That says nothing about the next need, which starts with "who do I call" and is answered by habit and the social graph, not by app memory. This is hypothesis, not finding: no UC customer record in the sample shows it.

**Workaround today.** Ask a building watchman, neighbour, hardware shop or a known local. Value to the customer: a fast, familiar answer.

**Evidence, and its limits.**
- Claims C022 (stated triggers), C023 (UC named in 2 of 18 service-request threads), C024 (base of 49).
- Stated triggers: 19 of 25 are breakdowns (76%, 57 to 89). 11 of the 25 come from Reddit, so this cannot be bias-adjusted; Play-weighted the trigger is known for only 6.2% (2 to 17).
- UC named in 2 of 18 threads = 11% (3 to 33), so not named in 16 of 18 = 89% (67 to 97). Those askers were picked by a query that does not name UC, so 89% is an upper bound, not a rate for UC customers.
- Clean evidence from a UC customer showing this mechanism does not exist in the sample. I dropped three quotes: two came from threads that are not about UC (rd_c_nxu4dl4, rd_c_nq04hqx) and one sits in a thread titled "Tired of being scammed by Urban Company" (rd_c_nquh6ri). What is left comes from people asking for providers:
  - rd_p_1qzw2dx: "I went to a local area where group of labours area available and you can hire anyone directly."
  - rd_p_1h9bj18: "Should I go for a local guy or urban company?"
  This is fewer than the 3 quotes I normally require. I say so rather than pad it.

**Counter-evidence.**
- rd_p_1j0xdvr: "check urban company rates or call your service wala bhiya". UC is named as the first option.
- rd_c_pa64umh: "Urban Company. End of."
- Threads rd_p_1whyv3f ("Urban Company only") and rd_p_1hn7b7n (UC recommended).

**Sizing (low / mid / high).**
- Pool A1 = 0.48 of pool A (model, C026).
- Reactive need in window: 0.15 / 0.25 / 0.40. ASSUMPTION; C022 supports that reactive needs are common, not their rate.
- UC not considered: 0.25 / 0.45 / 0.89. High end is C023 (an upper bound); mid and low are ASSUMPTION.
- Reach 0.10 / 0.22 / 0.35. Lift 0.25 / 0.40 / 0.55. ASSUMPTION.
- Result per cohort month: 0.2k / 3.4k / 32.3k customers; 0.02 / 0.19 / 1.54 pp R90; NTV INR 0.03 / 0.46 / 4.68 Cr.
- Cross-check with the model: +1.67 pp at 100% reach across all of A, times A1 share 0.48 times reach 0.22 = about 0.18 pp, close to 0.19.

**Customer-side solvability.** Be present at the moment of a new need (show what UC covers and what a visit would involve). Reach is the open risk. This lever is about recall. It is not Card 3's lever.

**What would disprove it.** Interviewees say they did think of UC at the new need and chose something else for a reason (then it is Card 3). Or the diary test finds under 15% reachable moments.

### Card 3. Considered, then rejected on trust

**In short: for a planned AC or appliance job, the customer looks at UC and picks a brand centre or a known mechanic because they cannot tell in advance whether the diagnosis and price will hold.**

**Sub-segment and area.** A2 (repair and fix anchors) with a planned higher-value job. OA2 (planned job in another category; trust and scope), choice stage.

**Problem.** For A2 customers, when they plan a higher-value repair or servicing job and compare options, a UC booking does not happen because they cannot verify the diagnosis or price beforehand, so they choose a brand centre or a mechanic they know.

**Trigger.** A planned job (AC servicing, appliance repair) where options are compared. This is not Card 1: here UC is considered.

**Why it holds when the booking went fine.** The belief can form without any first-hand repair, through hearsay. The customer may have had a good UC cleaning and still not trust UC with an AC. Hypothesis, built on hearsay only.

**Workaround today.** A brand service centre, or a mechanic recommended by someone known. Value: someone accountable.

**Evidence, and its limits.**
- Claims C021 (A2 n = 27, raw 19%, Play-weighted 13%), C022. The belief is not a coded field, so it has no rate and cannot be Play-weighted.
- I removed the first-hand failure quotes and the price complaint (gp_9deb6059, rd_p_1txvsv6, as_14265085648). Hearsay and belief quotes that remain:
  - rd_p_1rg4zyo: "I have been hearing horror stories for AC servicing done from Urban Company"
  - rd_p_1t95152: "saw mixed reviews online about after sales service and support"
  - gp_42afab32-ba59-42ee-a57d-403cb5ba47a4: "I suggest UC only for cleaning not for repairs" (a 3-star review; unclear whether first-hand)
- Two of three are from people who had not booked, so they show the belief but not a customer who was lost after a fine booking.

**Counter-evidence.** rd_c_o2gpfxe says a UC MacBook repair beat the Apple service centre (cited by ID only; the record contains a personal name). UC already offers a consult for this kind of job, so part of the fix may exist.

**Sizing (low / mid / high).** Pool A2 = 0.485 of pool A (model). Planned repair need in window 0.15 / 0.25 / 0.40, rejects on trust 0.10 / 0.25 / 0.45, reach 0.15 / 0.30 / 0.50, lift 0.15 / 0.30 / 0.45. All ASSUMPTION; no claim anchors the trust share. Result per cohort month: 0.1k / 1.9k / 19.3k customers; 0.01 / 0.11 / 0.92 pp; NTV INR 0.01 / 0.26 / 2.79 Cr.

**Customer-side solvability.** Partly: proof before the visit (what is checked, a price range, what happens if the quote changes). A price cut is out of scope.

**What would disprove it.** Customers who chose a brand centre say the reason was warranty, habit or a landlord's rule, not doubt about UC.

### Card 5. The next service comes due and nothing prompts it

**In short: the next cleaning, pest or AC service comes due, the customer forgets or puts it off, and by the time they remember they use someone else.**

**Sub-segment and area.** A1 (cleaning and pest anchors). OA3, need-noticed stage (before any choice).

**Problem.** For A1 customers, when the next service falls due (about every 6 months, or before a festival or summer), a booking does not happen because nothing makes the need visible until it is late.

**Trigger.** A calendar or seasonal cycle.

**Why it holds when the booking went fine.** A fine job creates no reminder. The customer forgets, with no complaint at all. This is the card with the cleanest "nothing went wrong" logic.

**Workaround today.** A phone reminder, memory, or "your service wala bhiya".

**Evidence, and its limits.** Claims C021, C030. Cycle-due is coded in only 3 of 180 (1.7%, 1 to 5), too few to weight. A1 is 24 of 180 (13%, 9 to 19), Play-weighted 19% (10 to 33). Quotes (UC-linked in two of five; the others are from threads that do not mention UC and are context only):
- rd_p_1o8wdq8: "I need to get my kitchen deep cleaned for Diwali." (UC-linked)
- rd_p_1sok93p: "they don’t have any slots at all and can’t even book a future one" (UC-linked; a supply-side point)
- rd_c_mff07tj: "how often do you get your ACs serviced?" (thread names UC)
- rd_c_nf7z8uf: "if you’re someone who forgets to book services till last minute" (not UC)
- rd_c_mgfsylh: "Set a 6 months reminder in your phone and change filter." (not UC)

Slot or availability language is 136 hits in 7,736 records, about half genuine (8 of 15 read), mostly InstaHelp and salon. That is a supply-side confound and is not counted here.

**Counter-evidence.** Most cycles are longer than 90 days, so a due need may fall outside the R90 window. The obvious fix (a reminder) is the least informative.

**Sizing (low / mid / high).** Pool A1 = 0.48 of pool A (model, C026). Need in window 0.10 / 0.20 / 0.35, forgot or deferred 0.15 / 0.30 / 0.50, reach 0.30 / 0.50 / 0.70, lift 0.15 / 0.30 / 0.45. ASSUMPTION. Result per cohort month: 0.2k / 3.1k / 26.0k customers; 0.01 / 0.17 / 1.24 pp; NTV INR 0.02 / 0.42 / 3.76 Cr.

**Customer-side solvability.** Yes, easily. That is also why it may be weak.

**What would disprove it.** Non-returning A1 customers had no need inside 90 days. The interview screener asks this first.

### Card 4 (not a finalist). Wants the same pro again, inside the app

**In short: a happy customer wants the same pro again and either cannot get them or does not know how.**

**Sub-segment and area.** A1 (ASSUMPTION; category is unknown in the records). OA4.

**Problem.** For customers happy with one pro, when the same need comes again, a UC rebooking with that pro does not happen because they cannot get that pro or do not know how.

**Why it holds when the booking went fine.** The better the job, the stronger the pull. It holds in 5-star records with no failure.

**Evidence.** C025: same_pro_preference in 6 of 180 (3.3%, 2 to 7), Play-weighted 5% (2 to 16). Clean 5-star records:
- gp_64040011-40c7-4c5e-8741-f23238819a4a: "we prefer same person for next booking"
- gp_5bc893e9-ac31-4524-bea2-a97be13ef7e3: "pls allocate her slot to us for all our future bookings"
- gp_94534252-5009-4b23-96af-37a8ad7313c9: "Will definitely request her service again!"

**Counter-evidence.** rd_c_m3zufh9: "If the person is good, we can rebook the same person for subsequent requirements as well." A same-pro rebook already exists in the app.

**Set aside.** The earlier "pro gives their number and the customer calls direct" evidence (rd_p_1xeeuhy, rd_c_mgatexp, rd_c_m42vuhv) is mainly about avoiding UC's margin and about pro conduct. That is price and pro management, out of scope. A 1-star salon review (gp_cebb11f0) is Segment B and was dropped.

**Sizing (low / mid / high).** Same-category need 0.12 / 0.25 / 0.40 (ASSUMPTION); wants the same pro 0.02 / 0.03 / 0.07 (anchored to C025); reach 0.20 / 0.40 / 0.60; lift 0.15 / 0.30 / 0.50 (ASSUMPTION). Result per cohort month: 0.0k / 0.3k / 4.0k customers; 0.00 / 0.02 / 0.19 pp; NTV INR 0.00 / 0.04 / 0.57 Cr.

**Why it is not a finalist.** Narrowed to what a customer-side step can change, it is small, and the feature mostly exists. The gap is awareness, which Card 5's interview probe also touches.

**What would disprove it.** Interviewees who wanted the same pro say rebooking them was easy.

### Card 2 (not a finalist). UC means cleaning

**In short: customers think UC is a cleaning app and do not look to it for repairs.**

**Sub-segment and area.** A1 customers with a repair need. OA2, recall stage.

**Problem.** For A1 customers, when a repair or handyman need appears, a UC booking does not happen because they believe UC covers cleaning only.

**Why it holds when the booking went fine.** A good cleaning experience confirms "UC is for cleaning". Hypothesis only.

**Evidence.** Not a coded field: no n, no interval, no Play weighting. Three hand-picked quotes, two written after a failure. Hypothesis grade.
- gp_b450bd73-debd-435d-8fe7-f145ee23bb97: "urban company is good for bathroom cleaning only"
- as_13997933676: "Urban Company apparently only has the capacity to offer cleaning and household services"
- rd_c_negy8u3: "I have only used urban company for plumbing, and carpenter services." (same mechanism, a different anchor)

**Counter-evidence.** UC lists many categories in the app. The belief may be a rationalisation after a bad repair.

**Sizing.** Pool A1; need 0.10 / 0.20 / 0.35 x belief 0.10 / 0.25 / 0.45 x reach 0.15 / 0.30 / 0.50 x lift 0.10 / 0.20 / 0.35, all ASSUMPTION. Result per cohort month: 0.0k / 1.0k / 13.0k customers; 0.00 / 0.06 / 0.62 pp; NTV INR 0.00 / 0.14 / 1.88 Cr.

**Why it is not a finalist.** Same funnel stage as Card 1 (recall), thinner evidence.

### Card 6 (not a finalist). The move-in cascade

**In short: after a house move several set-up jobs arrive at once and the household sources them through the landlord, society or locals.**

**Sub-segment and area.** All of A. OA1 or OA2 as context.

**Problem.** For households that have just moved, when several set-up needs arrive within weeks, UC does not capture them because the household sources them elsewhere.

**Why it holds when the booking went fine.** The earlier booking was at the old address; the move resets the list of trusted providers.

**Evidence.** Coded in 1 of 180 (too few to weight). Move language appears in 29 of 569 Reddit UC posts (5%, 3.6 to 7.2), about 60% genuine in a 15-record read; this is Reddit only (C030).
- rd_p_1sy2o45: "Gonna be moving into a new (furnished) apartment and want to get it deep cleaned."
- rd_p_1nr0rs5: "I recently moved to a society in Attibele-Sarjapura road."
- rd_p_1u5uowt: "Owner is asking for Servicing AC from Voltas only"
- rd_p_1qzw2dx: "I recently shifted to the new flat in Hyderabad."
These show the trigger is real. They do not show a loss: no record shows a mover who went elsewhere.

**Counter-evidence.** A landlord who insists on a brand cannot be changed from the customer side.

**Sizing.** Moved in window 0.02 / 0.05 / 0.10 (C030 supports the mid), cascade sourced elsewhere 0.40 / 0.60 / 0.80, reach 0.15 / 0.30 / 0.50, lift 0.15 / 0.30 / 0.45. Result per cohort month: 0.1k / 1.9k / 17.7k customers; 0.01 / 0.11 / 0.84 pp; NTV INR 0.01 / 0.26 / 2.56 Cr.

**Why it is not a finalist.** Thin evidence and an unsourced move rate. Kept as a context trigger inside Card 1.

### Short-form cards, screened out

- Speed belief (rd_p_1jmq62r: "I don’t want to use urban company since they won’t do it same day"). Availability is mostly supply-side.
- Household and maid absorption (rd_c_nlzbhxw: "I use it when maid is on leave."). The need is not recurring; that is N90, not a lever.
- Landlord or owner as decision-maker (rd_p_1u5uowt). Not detectable in the data.

---

## 3. Card scoring and finalists

### Gate: "holds when nothing went wrong"

This is now a pass or fail gate, not a weight.
- **P (pass):** the mechanism works after a fine prior booking, and at least one record in the sample is consistent with it without a failure or complaint.
- **C (conditional):** the logic works but no clean record shows it. Carried, but flagged untested.
- **F (fail):** the mechanism needs a failure to operate. Dropped.

| Card | Gate | Reason |
|---|---|---|
| 1 | C | No UC customer record shows it (section 2) |
| 2 | C | Quotes mostly written after a failure |
| 3 | C | Hearsay logic works, but 2 of 3 quotes are from non-customers |
| 4 | P | Two clean 5-star records |
| 5 | P | Fine-job logic is direct; UC-linked records exist |
| 6 | C | Trigger real, no loss shown |

No card fails. Only Cards 4 and 5 pass on both parts. Finalists 1 and 3 are C and must be tested first in interviews.

### Scoring

Remaining criteria and weights, fixed in advance: size 25, evidence 20, solvable 15, non-obvious 10, MVP 10 (sum 80, scaled to 100). Size rubric (mid pp from the chain): 0.18 or more = 5, 0.125 to 0.18 = 4, 0.075 to 0.125 = 3, 0.05 to 0.075 = 2, under 0.05 = 1. I halved the earlier thresholds because each card now sits on a sub-segment whose pool is about half of A; this is a change from the first version.

| Card | Size (mid pp) | Evidence | Solvable | Non-obvious | MVP | Weighted | Gate |
|---|---|---|---|---|---|---|---|
| 1 Not on the call list | 5 (0.19) | 2 | 3 | 4 | 5 | 75.0 | C |
| 5 Next service comes due | 4 (0.17) | 2 | 4 | 1 | 4 | 62.5 | P |
| 3 Considered, rejected on trust | 3 (0.11) | 2 | 3 | 2 | 4 | 55.0 | C |
| 2 UC means cleaning | 2 (0.06) | 2 | 4 | 2 | 4 | 52.5 | C |
| 6 Move-in cascade | 3 (0.11) | 1 | 3 | 3 | 3 | 50.0 | C |
| 4 Same pro, inside the app | 1 (0.03) | 3 | 2 | 2 | 3 | 41.2 | P |

### Sensitivity, including without Size

| Test | Ranking (top to bottom) |
|---|---|
| As scored | 1, 5, 3, 2, 6, 4 |
| Without Size (sensitivity check) | 1 (63.6), 2 (58.2), 5 (54.5), 3 (52.7), 4 (50.9), 6 (45.5) |
| Equal weights | 1 (76), 5 (60), 3 (56), 2 (56), 6 (52), 4 (44) |

Card 1 is first in every test. Cards 5, 3 and 2 are within 10% of each other, and without Size Card 2 beats Cards 5 and 3. So Size drives some of the ranking, and the tie-break rule matters. Tie-break, written before scoring: within 10%, pick for diversity of funnel stage.

### Three finalists (Card 4 out, Card 5 in)

| Finalist | Stage | Where the customer is lost |
|---|---|---|
| Card 1 Not on the call list (A1, OA1) | recall | UC does not come to mind at a breakdown |
| Card 3 Considered, rejected on trust (A2, OA2) | choice | UC is considered, then rejected |
| Card 5 Next service comes due (A1, OA3) | need noticed | The need is never acted on in time |

Cards 1 and 3 do not overlap: Card 1 is "not considered" (breakdown, A1) and Card 3 is "considered and rejected" (planned job, A2). Their solutions differ: Card 1 needs presence at the moment, Card 3 needs proof before the visit.

### Why each other card dropped

- Card 4: narrowed to what a customer-side step can change, it is small (0.02 pp mid) and the same-pro rebook already exists.
- Card 2: same funnel stage as Card 1, thinner evidence, mostly post-failure quotes. It out-ranks Cards 3 and 5 without Size, so the interview guide carries a probe for it.
- Card 6: coded in 1 of 180, unsourced move rate. Stays as a context trigger inside Card 1.

---

## 4. Discriminating questions for the interviews

Done: 6 customer interviews recruited by the owner, 3 repeat customers (S1 to S3) and 3 one-job non-returners (N1 to N3), 5 of 6 with a fine anchor, run with `05_research/interview_guide.md` (findings in `05_research/synthesis.md`). The grid below is the design for a wider round (the diary test): rebookers and non-rebookers, more than one category, at least 2 A1 anchors and 2 A2 anchors, at least 2 who rebooked within 90 days. Ask about the most recent real event, in order: what happened, who you thought of first, what you did. No hypotheticals.

Note on independence: the 6 interviews are real customers, independent of the engine corpus the cards come from. They are n = 6 and directional: 3 are one-job non-returners, 5 of 6 anchors were fine and 1 mixed on price, so they say nothing about bad jobs.

**Screeners, asked first.**
1. "Since your last UC job, did you have any home need at all? What was it, and what did you do?" This separates "no need in 90 days" from a real miss. Anyone with no need is a different group and is counted as such.
2. "Was your last UC job fine, or did something go wrong?" This confirms the nothing-went-wrong frame. Interviewees whose job went wrong are marked and not used for the premise.

**Card 1 vs Card 3 (not considered vs considered and rejected).**
1. "For your most recent need, did you open the app or look at UC? What stopped you or what did you do instead?" No look at all is Card 1. A look and a stop is Card 3.
2. "Who did you think of first for that job?" A neighbour, shop or watchman is Card 1. A brand centre or named mechanic after comparing is Card 3.
3. "Before you booked or chose, what did you want to know that you could not find out?" Card 3 predicts diagnosis or price. Card 1 predicts a blank.
4. "What did you hear about UC for that kind of job, and from whom?" Card 3 predicts hearsay.

**Card 1 vs Card 5 (need noticed late vs UC not recalled).**
1. "When did you realise you needed it? Was it a breakdown, or was it due?" Breakdown points to Card 1, due points to Card 5.
2. "How long between realising and acting? What was going on in between?" A long gap with no event is Card 5.
3. "Did anything remind you? What did you do the last time?" A reminder or none, and what the customer actually did.

**Card 3 vs Card 5 (rejected on trust vs not noticed).**
1. "Did you compare options for this job?" Yes is Card 3. No is Card 5 or Card 1.
2. "Tell me about the last time this job came due. How did you decide who to use?" Card 3 predicts deliberate comparison. Card 5 predicts a late scramble.
3. "What would have made you book UC, thinking back on that moment?" Open, not a hypothetical about a feature.

**Carry-over probes.** Card 2: "What do you use UC for? What do you use something else for?" Card 4: "Was there a pro you wanted again? What happened when you tried?"

---

## 5. What the data cannot tell us

1. **Silent non-returners.** We read what people wrote. People who left without writing are absent.
2. **The core premise.** Of 51 nothing-went-wrong records, 2 are known lost and 43 have unknown outcomes. The sample cannot show that a fine booking leads to non-return.
3. **Negativity bias.** Store 5-star carries 86% of the Play weight, but the coded text of those reviews rarely mentions rebooking. Rebook status is unknown in 160 of 180 (89%, 83 to 93; 86% Play-weighted, 73 to 94).
4. **Triggers unknown in 155 of 180.** Only 25 (14%, 10 to 20) state one, 6.2% Play-weighted (2 to 17). The breakdown-dominant finding is Reddit-heavy and cannot be bias-adjusted.
5. **No UC customer in the sample shows Card 1's mechanism.** Evidence for it comes from people asking for providers.
6. **Category unknown** in 35% raw and 54% Play-weighted. City is known for 15% raw and 0.2% weighted. Household type and acquisition channel are essentially unobservable.
7. **Reddit non-customers are not returning customers.** What people tell strangers is not what they do.
8. **Beauty is invisible** (n = 4).
9. **No real 90-day rate.** UC has not disclosed one (C011). The 35 to 50% baseline is an assumption (A008).
10. **Reach is the biggest unknown.** Every chain multiplies a reach factor we have never measured.
11. **Time to return** is not disclosed. UC says only that slots are booked 3 to 4 hours ahead (D24).

---

## Revision r1

What changed, and why (from the cold review `06_problem/review_problem_cards_r1.md`):

1. **Premise stated plainly.** Section 2 now says the "holds when fine" premise rests on 2 known-lost of 51 records (4 rebooked, 43 unknown). Every card is labelled a hypothesis. "Holds when fine" became a pass, conditional or fail gate in section 3 instead of a 20% weight. Why: a weight let a card with no clean evidence still rank high.
2. **Card 1 quotes.** Dropped rd_c_nxu4dl4, rd_c_nq04hqx (threads not about UC) and rd_c_nquh6ri (thread about being scammed). Moved rd_p_1j0xdvr to counter-evidence. Clean replacement evidence from a UC customer does not exist; said so, and added rd_p_1h9bj18 as the one extra clean quote.
3. **Cards 3 and 4.** Removed first-hand failure quotes, price complaints, the direct-number quotes and the 1-star salon review from main evidence. Card 3 rebuilt on hearsay. Card 4 narrowed to the same pro inside the app. Re-scored: Card 4 falls to last on size and Card 5 is promoted. Finalists are now 1, 3, 5. Card 3 stays a finalist at gate C.
4. **Sub-segments.** Each card names A1 or A2 and one opportunity area. The A1 vs A2 scores (80 vs 81) are now printed by `problem_calcs.py` section 7, with each sub-segment's share of cohort and of the coded sample (n shown). Cards 1 and 3 no longer overlap (not considered vs considered and rejected).
5. **Sizing.** Every factor is labelled with a claim ID or ASSUMPTION and a range. Card 1's high "not considered" factor is anchored to C023 (89%) and flagged as an upper bound; Card 4's "wants same pro" factor is anchored to C025. Pools now use sub-segment shares. Ranking is re-run without Size and with equal weights.
6. **Smaller points.** One-line "in short" per card; workaround and customer value stated; hypotheticals removed from the interview questions; a "no need in 90 days" screener added; independence of the interviews stated; model notation reduced. Size rubric thresholds halved because card pools are about half of A (a stated change).

The Phase 6 "triangulated" bar is partly met by 6 interviews (n = 6, 3 of them one-job non-returners; C037); a wider round of non-returners is the next check, not more reading of the same corpus.

## Reproducibility

Run `.venv/bin/python -I 06_problem/problem_calcs.py`. Sections 1 to 6 are the first version; section 7 is revision r1 (sub-segment scores, claim-anchored chains, gate and ranking without Size). The held-out pool files are not opened.
