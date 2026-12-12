# Codebook / tagger review r1 (insight reviewer, blind-first)

Method: coded all 20 TARGETs blind (target text only, strict "unknown unless stated"), then opened model tags. A = gemini-3.5-flash-lite, B = gpt-5.4-nano. n = 20, so every count is +-1-2 records; read direction and size, not decimals. Blank cell = unknown/empty.

## 1. My blind codes (rel: UC=uc_customer_experience, SN=service_need_or_choice, PS=provider_side, NR=not_relevant)

| # | id | rel | type | cat | city (basis) | tenure | trigger | p/r | first_opt | next_turn | status | no_rebook_reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | rd_c_lvoexkt | NR | other | | Bangalore (sub) | | | | | | | |
| 2 | rd_c_mas5tpu | NR | advice | | Bangalore (sub) | | | | | | | |
| 3 | rd_c_mysb2yh | NR | advice | | Bangalore (sub) | | | | | | | |
| 4 | rd_c_o05gl8e | SN | question | ac_appl | Bangalore (sub) | | | | | | | |
| 5 | rd_c_o07vuc3 | NR | advice | | Bangalore (sub) | | | | | | | |
| 6 | rd_c_odo6ot7 | SN | advice | ac_appl | Bangalore (sub) | | | | | | | |
| 7 | rd_c_oxq54f7 | UC | complaint | cleaning | Mumbai (sub) | | | | | | | |
| 8 | rd_c_pd062wp | SN | question | cleaning | Mumbai (sub) | | pest_hyg | | uc | | | |
| 9 | gp_170b... | UC | complaint | | | repeat | | | | undecided | | pro_quality |
| 10 | gp_2be8... | UC | complaint | | | | | | | | | |
| 11 | gp_3d1c... | UC | praise | cleaning | | | | | | | | |
| 12 | gp_590d... | UC | other | | | | | | | | | |
| 13 | gp_6a96... | UC | other | beauty | | | | | | | | |
| 14 | as_1269... | UC | complaint | ac_appl | | | | | | | will_not | off_platform, pro_quality |
| 15 | as_1402... | UC | complaint | ac_appl | | | | | | | | |
| 16 | as_1422... | UC | complaint | ac_appl | | | | | | | stopped | price_fees, policy_support |
| 17 | yt_Ugx5... | PS (weak) | complaint | | | | | | | | | |
| 18 | yt_UgxJ... | NR | question | | | | | | | | | |
| 19 | gpalt_8151... | SN | complaint | | | | | | | | | |
| 20 | gpalt_99fb... | SN | complaint+advice | instahelp | | | | | | uc + other_app | | |

Check after seeing the tagger output: #16 "deleted the app" does support `former_user`/`stopped_using`; my blind tenure for #16 was an under-fill and I count A correct there. #3 B `household_type=single_or_flatmates` is defensible (writer says they live alone). #2/#5 category is a genuine codebook gap (see 3.1).

## 2. Per-field table (n=20; "wrong" includes invalid enum values)

| field | A agree/over/under/wrong | B agree/over/under/wrong | note |
|---|---|---|---|
| relevance | 12/6/1/1 | 13/5/1/1 | A over-includes maid/PG/hygiene threads as SN; B misses #7 (plain UC order) |
| post_type | 18/0/0/2 | 15/0/0/5 | #12, #13 app-feature feedback; B "complaint" for advice-type |
| category | 17/2/1/0 | 16/4/0/0 | B takes category from CONTEXT (#1 instahelp, #12 multiple) |
| other_categories | 20/0/0/0 | 20/0/0/0 | nothing to fill in 20; no signal |
| city | 16/1/3/0 | 17/0/3/0 | A "Gujarat" (a state, #18); both miss subreddit city on some Reddit rows |
| household_type | 19/1/0/0 | 19/1/0/0 | both copy "bachelor" from post body in #1 (context leak) |
| acquisition_channel | 20/0/0/0 | 18/2/0/0 | B infers search_or_app_store from "used the app" (#14, #16) |
| uc_tenure | 17/3/0/0 | 17/2/0/1 | #9 "was using this from years" -> both say former_user; no stop is stated. #19 A repeat_user is about a different app. B #16 repeat_user from one booking |
| post_job_expectation | 20/0/0/0 | 15/5/0/0 | B invents follow_up/warranty/reminder in #11, #13, #14, #15, #19 |
| need_trigger | 18/2/0/0 | 11/9/0/0 | B fills breakdown_or_fault from context (#4,#5,#6) or from "AC servicing" (#16) |
| planned_vs_reactive | 17/3/0/0 | 16/4/0/0 | "planning to call" #8: A reactive, B planned = field unstable |
| first_option_named | 11/9/0/0 | 12/8/0/0 | see 2.1 |
| next_turn_to | 16/2/1/1 | 11/5/1/3 | B emits `will_not` (not a legal value) in #14, #16; `uc` next turn in #15 while status will_not |
| off_app_alternatives | 19/1/0/0 | 19/0/0/1 | B returns the literal list ["unknown"] in #5 (counts as "known" in a naive script) |
| rebook_reason | 19/1/0/0 | 19/1/0/0 | both set convenience on #11 (a 5-star praise, no rebook stated) |
| no_rebook_reason | 17/3/0/0 | 12/7/0/1 | B fills from non-UC or context text (#5, #6, #20) and from praise-less feedback (#12, #13) |
| rebook_status | 17/2/0/1 | 14/5/0/1 | #14 will_not vs stopped_using blur; B #11 `rebooked` from "if you book" (hypothetical) |
| redo_warranty_refund | 19/0/1/0 | 19/0/1/0 | #20 "never refunded it" -> true by codebook text; both say false. B's own field_evidence quotes it, yet value is false |

### 2.1 first_option_named = uc for store reviews: your suspicion is right
Neither the app-store text nor the codebook definition shows what the writer reached for FIRST. Models set `uc` when the review (a) is on the UC page or (b) shows a UC booking. Of 9 A over-fills, only #8 states it ("planning to call"); #7, #9, #14, #15, #16 show a UC booking (loose reading) and #2, #11, #13, #19 have no support at all. B: 8 over-fills, 3 loose (#14-16), 5 unsupported (#5 other_app from a brand recommendation, #11, #12, #13, #20 other_app from context). Strict reading gives about 1 of 13 need-denominator records (8%). Pilot 61% / 66% is not evidence the field is answerable; it measures "the writer used UC".

## 3. Findings

### HIGH
H1. **first_option_named is an artifact** (both models). Coverage 61%/66% would pass the 30% rule only because `uc` is inferred from the page. Fix: restrict to explicit sequencing language (tried X first, searched, then UC); else unknown. Expect true coverage under 10%; then drop as headline field or keep as Reddit-only.

H2. **B over-fills need_trigger, planned_vs_reactive, post_job_expectation, next_turn_to, no_rebook_reason, rebook_status.** B's 48% need_trigger and 33% post_job_expectation (pilot) are mostly inference from context or a service word. By my blind codes need_trigger is known in about 1 of 13 need-denominator records (8%), post_job_expectation 0 of 20, next_turn_to 2 of 13. A is closer to strict (3 over-fills at most per field). The coverage decision must use A-like strictness; otherwise B's high coverage would wrongly keep fields.

H3. **play_alt records are reviews of competitor apps but the unit header says "review of the UC app".** #19 and #20 come from a Snabbit page. A (#19) and B (#19, #20) coded them as UC customer experience; A coded #19 `repeat_user`. This pollutes the UC-return denominator (`uc_customer_experience`) and any return rate. Fix the unit template: "review of a competing app (<name>); UC appears only as a comparison", and add `target_brand` (uc | competitor | unclear).

H4. **relevance is not reliable enough as the single denominator gate.** Disagreement with me: A 8/20, B 7/20. Errors go both ways: A pushes maid/PG/hygiene chatter into SN (inflating the need denominator and diluting coverage), B drops a clear UC order (#7) and marks UC when only context shows UC (#6). #6 shows the real problem: the target talks about "uc purifier" with no stated use. Use a two-step gate: (1) `uc_use_shown` true/false/unclear stated in TARGET; (2) topic = home service (y/n). Report coverage with and without borderline rows.

H5. **Context leakage.** Rule 1 forbids it, yet #1 household_type (both models, from post body), #4-#6 need_trigger (B, from thread title), #1 category instahelp (B). Add an evidence rule: `field_evidence` must be a span found in TARGET; reject programmatically (substring check) and set the field to unknown.

H6. **rebook_status / no_rebook_reason conflate dissatisfaction with non-return.** A complaint is not a statement of not rebooking. Models fill no_rebook_reason for #7, #10, #15 etc. If used raw, `no_rebook_reason` coverage (58%/82%) overstates stated non-return and biases the headline negative. Add a precondition: fill only if rebook_status in {will_not, stopped_using} or the text states a reason for not coming back.

### MEDIUM
M1. Invalid enum values: B `next_turn_to="will_not"` (#14, #16), `off_app_alternatives=["unknown"]` (#5), A `city="Gujarat"` (state). Add a validator; treat as unknown and log. Check how the coverage script counts `["unknown"]`.
M2. B's `field_evidence` is boilerplate: #12 reuses one sentence as evidence for 9 fields, many unset; #14, #16 evidence contains span for fields with a value not in the legal set. Pilot evidence is not a proof of support; require one span per non-unknown field, found in TARGET.
M3. `redo_warranty_refund`: both false on #20 even though text says money not refunded (other-app). Define scope: refund/redo of the service this record discusses, regardless of brand, plus a separate `brand_of_record`. Also add `redo_or_refund_requested` vs `refund_received`.
M4. `uc_tenure` boundary: "was using this from years, now worse" (#9) is repeat_user lapsing, not former_user. Define former_user only on an explicit stop (deleted app, switched, "stopped"); a 'considering alternatives' is `repeat_user` + `at_risk` flag. Single bookings (#16 "booked AC servicing") are never first_time unless stated.
M5. `post_type` mixing: #12/#13 are app-feature feedback (suggestion with 4-star praise). Add `suggestion_or_feature_feedback`, and split `mixed` from `complaint` for 3-4 star reviews.
M6. `planned_vs_reactive` is defined only by name. "Planning to call UC" is deliberation, not a planned need. Define: planned = text says scheduled/recurring/routine; reactive = triggered by a fault/event; "planning to call" = unknown.
M7. `next_turn_to` is a multi-value problem: #20 writer recommends both UC and Pronto. Make it a list and separate `recommends` from `will_use`.

### LOW
L1. Redaction check on the 20 records: no private name or phone number leaked in any A or B quote or evidence. The #7 post body contains a person's name; neither model quoted it. Only 20 records tested; keep the automated regex check for names (capitalised bigram next to 'Mrs/Mr/Ms/bhaiya' etc.) and 10-digit numbers.
L2. B quotes use curly quotes and ellipses ("..."), so they are not contiguous verbatim spans. Substring check will fail; normalise or forbid ellipses.
L3. field_evidence limit (12 words) exceeded twice in B (#12: 14 words, #16: 13 words).

## 3.1 Ambiguous definitions (two reasonable coders would differ)
- **instahelp scope**: "maids" is in the instahelp definition, so a Reddit thread about employing a domestic cook (#1, #2) is `instahelp` by the text but not UC at all. Split `domestic_employment` (own maid/cook, not marketplace) out of `service_need_or_choice`, or tag NR.
- **Product vs service**: water-purifier brand talk (#4, #5, #6) is product purchase, not home service. Add `product_purchase` as relevance value or a flag; category `ac_appliance` then stays for repair/service.
- **provider_side vs not_relevant**: #17 (workers pay for own uniform) and #18 (investor query) look alike to A (both PS). Narrow PS to "writer is a partner/pro or speaks about partner earnings/conditions"; IPO/investor chatter = NR (`investor_or_ipo`).
- **will_not vs stopped_using**: merge to `lost` with `lost_basis`: `action` (deleted, switched, cancelled) vs `intent` (will not). Models split the same text two ways (#14, #16).
- **city_basis=subreddit** gives a city for NR rows (#3 PG advice). Report city coverage on relevant rows only.

## 3.2 Coverage rule: which fields fail regardless of model
Pilot shows 0-7% in both models on 33/29 need-denominator records; by my blind reading also 0 of 13.
| field | pilot A/B | recommendation |
|---|---|---|
| household_type | 3% / 0% | declare unanswerable from public posts as a segment; keep only an opportunistic list for Reddit; source = survey / UC partner CRM |
| acquisition_channel | 0% / 7% | unanswerable (B 7% is inference). Source: survey; or app-store install-source data not public |
| other_categories | 0% / 3% | unanswerable from single-post text; cross-category return needs booking logs or user-level join, not text. Declare as limitation |
| off_app_alternatives | 6% / 10% | fails; keep for Reddit-only if Reddit-only coverage >= 30% on a larger set |
| post_job_expectation | 0% / 33% | fails (B is fabricated, see H2); declare unanswerable; reminder/follow-up questions go to survey |
| rebook_reason | 12% / 11% | fails overall; praise-heavy sources (YouTube/Reddit recommend threads) may lift it; re-test after fix |
| need_trigger, planned_vs_reactive | 12% / 48%; 12% / 24% | likely fails under strict coding; keep for Reddit-only if >= 30% there (B shows 5/5 on Reddit but with context leakage) |
| next_turn_to | 18% / 48% | borderline after strict rule; re-check on golden set |
| city | 26% / 24% overall | passes only through subreddit basis; label as "Reddit-only" per rule 2 |

Suggested source for the unanswerable group: a short opt-in survey of UC users (acquisition, household, trigger, post-job expectation) or an interview panel; do not mine app reviews for these.

## 3.3 Missing fields the study needs
1. `episode_count_in_text`: does the record describe a second or later booking episode (none, first_only, second_or_later). Needed to split "returned" from "complained after one use".
2. `gap_between_bookings`: stated time (days/weeks/months/years) between bookings (e.g. "years" in #9). Directly tests the 90-day window.
3. `need_without_uc`: writer names a specific home-service need without UC (e.g. #8). Needed for the planned-return pool.
4. `target_brand`: uc | competitor | multiple | none (H3).
5. `uc_use_shown`: used UC as customer stated in TARGET (H4).
6. `same_pro_preference`: wants the same/selected professional (#19 says guiding a new pro each time is a hassle; this is the repeat driver the study may care about).
7. `product_vs_service`: Native/purifier product purchase vs service booking.
8. `dissatisfaction_driver` (separate from no_rebook_reason): price, quality, billing, support, safety, delay, other. Without this, complaint text feeds the wrong field (H6).
9. `star_rating` as a structured field for store reviews (already in context; keep out of the tagger and join later).
10. `mixed_sentiment` flag for 3-4 star text (#12, #13).

## 3.4 Which model to trust, by field
| field | prefer | why |
|---|---|---|
| relevance, post_type | A (post_type); relevance neither | A matches me more on post_type; relevance errors both ways |
| category, city, acquisition, post_job_expectation, need_trigger, planned_vs_reactive, next_turn_to, no_rebook_reason, rebook_status, uc_tenure | A | B over-fills; A within 1-3 records of strict |
| first_option_named | neither | both infer from page |
| city | B slightly | A put a state in city (#18), both miss some subreddit cities |
| uc_tenure | tie | both over-fill on #9 |
| redo_warranty_refund | tie | both miss #20 |
Do not take B's higher coverage as better recall: nearly every extra known value was unsupported by TARGET.

## 4. Proposed prompt / codebook changes (concrete)
1. Prompt rule 2: replace "Over-filling is the worst error" with a per-field gate: set a value only if you can quote a TARGET span of <= 12 words that states it; no span = unknown. Return the span in the same JSON key and verify by substring.
2. Prompt: add header rule "Reviews from play_alt / alt-app pages are about the NAMED COMPETITOR app. Do not code UC use unless TARGET names UC."
3. `first_option_named`: rename `first_option_stated`; allowed only with explicit sequence cue ("first", "searched", "tried X then"). Remove the implicit "UC booking = uc".
4. `no_rebook_reason`: fill only if `rebook_status` in {lost, will_not, stopped_using} or explicit reason for not returning; else empty. New `dissatisfaction_driver` list.
5. `rebook_status`: add `lost` (merge will_not/stopped_using) with `lost_basis` action/intent; add `at_risk` for "considering alternatives".
6. `relevance`: add `uc_use_shown`, `target_brand`, `topic_is_home_service`; keep the four-way value as derived.
7. `next_turn_to`: make list; add `recommends` vs `will_use`.
8. Validation layer before coverage: enum check, substring-check of evidence, reject lists containing "unknown", count only validated values.
9. Add fields in 3.3 (1-3, 6, 8).
10. Pre-register that coverage for each field is also reported under the strict (validated) rule, and that the decision uses the strict figure only.

## 5. Caveats
n=20; my codes are one coder's; an independent second coder on these 20 would estimate the disagreement between "strict" and "loose" readings. #17 and #20 are the two records where I am least sure. Redaction check covers these 20 only.
