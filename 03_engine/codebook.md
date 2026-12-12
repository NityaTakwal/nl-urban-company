# Codebook v1

Supersedes `codebook_v0.md`. Every change traces to a finding in the 20-record review (`pilot/review_codebook_r1.md`, H1–H6, M1–M7).

## Coding principle: evidence-gated fields

A field gets a value only if the tagger returns a span of at most 12 words, copied from the TARGET text, that states it. `tagging/validate.py` checks each span against the TARGET; normalising quotes and whitespace is allowed. A missing span, a span found only in the context, a value outside the allowed list, or the literal `unknown` inside a list all turn the field into `unknown`, and the reason is logged.

This replaces v0's "do not over-fill" instruction. In the review, both models broke that instruction, and gpt-5.4-nano did so on most fields. A gate in code is enforceable; an instruction is not (H2, H5, M1, M2).

Unit of coding is unchanged from v0. Store review: the review text. YouTube: the comment, with the video title as context. Reddit: the target text, with the thread title, the post body and the parent comment as context.

One change to the unit: Google Play reviews of competitor apps are labelled as such in the unit header. In v0 they were mislabelled as reviews of the UC app (H3).

## Fields set by the tagger

| # | Field | Values | Gate / definition |
|---|---|---|---|
| 1 | `target_brand` | `uc` · `competitor` · `multiple` · `none` | Brand the TARGET is about. Reviews of competitor apps are `competitor` unless the TARGET itself discusses UC use |
| 2 | `uc_use_shown` | `true` · `false` · `unclear` | `true` only if the TARGET says the writer booked, used or bought from UC. A review on UC's page counts only if the text describes a booking or use. Span required for `true` |
| 3 | `topic` | `home_service` · `product_purchase` (Native, purifiers, locks bought as goods) · `domestic_employment` (own maid or cook, not a marketplace) · `provider_or_investor` · `other` | — |
| 4 | `post_type` | `complaint` · `praise` · `mixed` · `suggestion_or_feedback` · `decision_or_question` · `advice_to_others` · `other` | — |
| 5 | `category` | `beauty_wellness` · `cleaning_pest` · `ac_appliance` · `electric_plumb_carp` · `painting_other` · `instahelp` · `multiple` · `unknown` | From the TARGET only. `instahelp` means UC InstaHelp or Insta Maids, not the writer's own domestic help |
| 6 | `city` | city name or `unknown`; `city_basis`: `text` · `subreddit` · `none` | Cities only, not states. A subreddit counts as a basis only for Reddit records |
| 7 | `uc_tenure` | `first_time` · `repeat_user` · `former_user` · `unknown` | `first_time` only if stated. `repeat_user` if the text says they used UC more than once. `former_user` only on an explicit stop: deleted the app, switched, "stopped using" (M4) |
| 8 | `booking_episodes` | `one` · `two_or_more` · `none` | Number of UC bookings described in the TARGET. Separates "came back" from "complained after one use" |
| 9 | `gap_between_bookings` | `days` · `weeks` · `months` · `years` · `unknown` | Stated time between bookings. Tests the 90-day window directly |
| 10 | `need_trigger` | `cycle_due` · `breakdown_or_fault` · `occasion_or_guests` · `move_or_new_home` · `seasonal` · `pest_or_hygiene_event` · `self_care_routine` · `unknown` | Span required |
| 11 | `planned_vs_reactive` | `planned` · `reactive` · `unknown` | `planned` = the text says scheduled, recurring or routine. `reactive` = triggered by a fault or event. "Planning to call someone" is `unknown` (M6) |
| 12 | `first_option_stated` | `uc` · `local_pro` · `society_vendor` · `referral_contact` · `domestic_help` · `diy` · `other_app` · `unknown` | Only with an explicit order cue: "first", "tried X then", "searched", "called X before". A UC booking alone is NOT `uc` (H1) |
| 13 | `next_will_use` | same codes as field 12, plus `undecided` · `unknown` | What the writer says they will use next |
| 14 | `recommends` | list of the field 12 codes | What the writer recommends to others (M7) |
| 15 | `off_app_alternatives` | list of `local_pro` · `society_vendor` · `referral_contact` · `domestic_help` · `diy` · `other_app` | Used or seriously considered instead of UC |
| 16 | `rebook_status` | `rebooked` · `intends_to` · `at_risk` · `lost` · `unknown` | `at_risk` = considering alternatives. `lost` = will not come back, or has stopped; `lost_basis` is `action` or `intent`. A complaint alone is `unknown` (H6) |
| 17 | `rebook_reason` | list of `pro_quality` · `convenience` · `trust_safety` · `value` · `same_pro_available` · `other` | Only when the writer says why they used UC again or will |
| 18 | `no_rebook_reason` | list of `price_or_fees` · `pro_quality_or_damage` · `cancellation_or_no_show` · `cheaper_local` · `pro_went_off_platform` · `policy_or_support` · `need_not_recurred` · `other` | Only if `rebook_status` = `lost` or `at_risk`, or the text states a reason for not coming back (H6) |
| 19 | `dissatisfaction_driver` | list of `price_or_fees` · `quality` · `damage_or_safety` · `delay_or_no_show` · `support_or_refund` · `app_or_billing` · `other` | What the complaint is about, whether or not return is stated |
| 20 | `same_pro_preference` | `true` · `false` | Writer wants the same or a chosen professional |
| 21 | `need_without_uc` | `true` · `false` | Writer names a concrete home-service need with no UC use shown. This is the pool of needs UC could win |
| 22 | `redo_warranty_refund` | `true` · `false` | The record is about a redo, warranty claim or refund of the service it discusses, whatever the brand (M3) |
| 23 | `household_type`, `acquisition_channel` | as v0 | Kept for opportunistic Reddit counts only; not a segment axis (see coverage decision) |
| 24 | `evidence` | object mapping each set field to its span | Validated by substring check |
| 25 | `quote` | best single verbatim span on choice or return, at most 25 words, no ellipses; private names become `[NAME]`, phone numbers `[PHONE]` | Used in deliverables after a manual check |

## Fields derived in code (not by the tagger)

- **`relevance`:**
  - `uc_customer_experience` if `uc_use_shown` = true, `target_brand` ∈ {uc, multiple} and `topic` = home_service;
  - `uc_product_experience` if `uc_use_shown` = true and `topic` = product_purchase;
  - `service_need_or_choice` if `topic` = home_service and `uc_use_shown` ≠ true;
  - `provider_or_investor` if `topic` = provider_or_investor;
  - otherwise `not_relevant`.

  v0 asked the model for relevance in one step and got it right on only 12–13 of 20. It is now built from three narrower judgements (H4).
- **Star rating** comes from the record, not the tagger.

## Coverage denominators (pre-registered; unchanged in intent from v0)

| Field(s) | Denominator |
|---|---|
| `target_brand`, `topic`, `post_type`, `category`, `redo_warranty_refund` | all records |
| `city` | relevant records (`relevance` ≠ `not_relevant`); also Reddit-only |
| `need_trigger`, `planned_vs_reactive`, `first_option_stated`, `next_will_use`, `recommends`, `off_app_alternatives`, `need_without_uc`, `household_type`, `acquisition_channel` | `relevance` ∈ {`uc_customer_experience`, `service_need_or_choice`} |
| `uc_tenure`, `booking_episodes`, `gap_between_bookings`, `rebook_status`, `rebook_reason`, `no_rebook_reason`, `dissatisfaction_driver`, `same_pro_preference` | `relevance` = `uc_customer_experience` |

The coverage decision uses only the **validated** (strict) figure (review §4.10).

## Coverage decision from the v0 pilot and the 20-record review

| Field | Decision | Where the question is answered instead |
|---|---|---|
| `household_type` | Unanswerable from public posts as a segment axis (0–3% coverage; 0 of 13 in the review coding) | Customer interviews (05_research); limitation in the deck |
| `acquisition_channel` | Unanswerable (0–7%) | Customer interviews (05_research); limitation |
| `other_categories` (v0) | Dropped. Cross-category return needs user-level booking logs, not single posts | UC disclosure D08 (lifetime categories per user); limitation |
| `post_job_expectation` (v0) | Unanswerable (0% strict; nano's 33% was fabricated) | Customer interviews (05_research) |
| `first_option_named` (v0) | Replaced by `first_option_stated` with an order cue; expected under 10%, so Reddit-only if it passes | Customer interviews (05_research) for the moment-of-need question |
| `need_trigger`, `planned_vs_reactive`, `next_will_use` | Re-test under v1 strict validation; keep overall, Reddit-only, or drop by the v0 rule | — |

Pilot n is 50, so each coverage figure has a 95% interval of about ±13 pp. Borderline fields (20–40%) are re-checked on the tuning set.

## Pilot results under v1 (strict, validated; gemini-3.5-flash-lite)

Two pilots:
- **Pilot 1:** 50 records stratified across sources (`pilot/coverage_gemini-3.5-flash-lite_v1.json`).
- **Pilot 2:** 40 Reddit records (`pilot/coverage_gemini-3.5-flash-lite_v1_reddit.json`), drawn to exclude pilot 1 and the tuning set.

Denominators are as pre-registered above.

| Field | Pilot 1 | Pilot 2 (Reddit) | Decision |
|---|---|---|---|
| `dissatisfaction_driver` | 13/18 (72%) | 4/7 | keep |
| `booking_episodes` | 11/18 (61%) | 2/7 | keep |
| `rebook_status` | 8/18 (44%) | 5/7 | keep |
| `no_rebook_reason` | 7/18 (39%) | 3/7 | keep |
| `uc_tenure` | 6/18 (33%) | 2/7 | keep (borderline; re-check on the tuning set) |
| `category` | 22/50 (44%) | 12/40 | keep |
| `city` | 4/31 (13%) | 10/12 relevant (83%) | Reddit only (rule 2) |
| `rebook_reason` | 1/18 (6%) | 2/7 | re-test on targeted Reddit; otherwise unanswerable |
| `need_trigger`, `planned_vs_reactive`, `next_will_use` | 12%, 12%, 16% | 1/11 each | re-test on targeted Reddit; otherwise customer interviews (05_research) |
| `first_option_stated`, `recommends`, `off_app_alternatives` | 8%, 0%, 4% | 0/11 | same |
| `gap_between_bookings` | 1/18 | 1/7 | unanswerable from the corpus; limitation |
| `household_type`, `acquisition_channel` | 0/25 | 0/11 | unanswerable (already decided) |

Pilot 2 is not a fair test of Reddit. 28 of its 40 records were not relevant, because the family-b thread pick took the most-commented threads that merely mention a service word: viral posts about crime, rent or caste.

The collector now fetches only service-request threads, which need a service word in the title and an ask cue. The moment-of-need fields get one re-test on a Reddit pilot drawn from those threads. This rule is fixed before the re-test: a field under 30% there is declared unanswerable from public text and answered by customer interviews (05_research).

What this means for the study: single public posts are mostly complaint snapshots. They state dissatisfaction and sometimes return status. They rarely state the trigger, the first option considered, or who the writer will turn to next. The engine therefore answers "what drives stated non-return", and customer interviews (05_research) carry the moment-of-need questions (H-tree-2, recall).

## Targeted Reddit re-test: frame bug and the final redraw (spec fixed before the draw)

**Pilot 3a was inconclusive** (`pilot/pilot_reddit2_ids.json`, `pilot/coverage_gemini-3.5-flash-lite_v1_reddit2.json`; kept on file):
- 35 of 40 records came out `not_relevant`, so the need denominator was 4.
- The draw did not implement the pre-registered frame. It took every family-b engine record, including raw search-hit posts that only mention a service word (flatmate and rent ads that mention a maid). Only the comment chains had passed the service-request filter.
- A pilot with n = 4 has not failed the fields. It has failed to test them.
- The rule above also lacked a minimum-n clause. That clause is added here, before any new data is seen.

**Pilot 3b is the final redraw. Spec, fixed before the draw:**
- **Frame:** Reddit engine records whose thread passes the collector's own predicate. That is `SERVICE_T` on the thread title and `ASK` on the title plus the first 400 characters of the post body, both imported from `collectors/reddit.py`.
- **Excluded threads:** threads whose title matches `SERVICE_T` only through domestic-employment terms (maid, cook, house help, japa, didi, bai). These are `domestic_employment` as already defined above, and they fall outside the need denominator anyway. Excluding them adds power without changing what is measured.
- **Excluded records:** all IDs in pilot 1, pilot 2, pilot 3a and the tuning set.
- **Size:** 30 qualifying threads, chosen with seed 20261131 (`SEED + 3`). Each thread contributes its post plus one comment of at least 60 characters, so 60 records. The post carries the request and trigger; the comment carries recommendations and options. If fewer than 30 threads qualify, every qualifying thread is used, and that shortfall is itself a finding.
- **Threshold:** unchanged. A field under 30% on the point estimate is declared unanswerable from public text and goes to customer interviews (05_research). The 95% interval is reported but does not move the line.
- **Minimum n:** if the need denominator is under 20, every moment-of-need field is declared unanswerable. That is the same outcome as a fail.
- **No further draws.** This is the last one.
- **Frame count, recorded before the draw** (`pilot/frame_reddit3b.py`):
  - 384 qualifying threads across 12 subreddits; 130 of them have at least one comment of 60+ characters.
  - The 30 threads are drawn from those 130 so that each contributes a post and a comment.
  - The comment is chosen with the same seed.

**Pilot 3b, first tagging pass, recorded as an instrument defect, not a result** (`coverage_gemini-3.5-flash-lite_v1_reddit3b.json`):
- The need denominator was 54, so the minimum-n clause was met. Validated coverage was 4–13% for every moment-of-need field. Pre-gate coverage was 15–43%.
- Of 39 gate rejections on `need_trigger`, `planned_vs_reactive` and `next_will_use`, almost all had **no evidence key at all**. Only one had a span that failed the substring check.
- The model filled the separate `evidence` object for about 3 fields per record (mostly `city`, `target_brand`, `need_without_uc`) and skipped the rest.
- Many of the dropped values are visibly right: "sick of these cockroaches" → pest event, reactive; AC "stopped working properly and cooling" → breakdown; "paint started peeling" → breakdown. Some are wrong: a warranty-advice comment was coded as a pest event.
- So under v1 the gate measures whether the model returned evidence, not whether the text states the fact. Every strict figure is biased low.

**Repair, fixed before re-tagging** (`tagging/prompt_v2.md`):
- Every gated field is returned as `{"value", "evidence"}`, so a value cannot be emitted without its own evidence slot beside it. `tagging/validate.py` flattens the pairs; the substring gate itself is unchanged.
- The same 60 pilot 3b records are re-tagged. This is not a new draw.
- **The v2 validated figure decides, under the same 30% / minimum-n rules.**
- Both passes are reported. v2 is accepted only if its evidence-omission rate falls below 10% of set values. Otherwise the fields are declared unanswerable.

**Pilot 3b result under prompt v2** (`pilot/coverage_gemini-3.5-flash-lite_v2_reddit3b.json`; n = 60, need denominator 56, evidence omission 6.1%, so v2 is accepted):

| Field | v1 strict | v2 strict | Decision (30% on the point estimate) |
|---|---|---|---|
| `planned_vs_reactive` | 6/54 | 21/56 (38%) | **keep, Reddit service-request threads only** |
| `need_trigger` | 7/54 | 14/56 (25%) | unanswerable from public text; customer interviews (05_research) |
| `first_option_stated` | 7/54 | 14/56 (25%) | unanswerable; customer interviews (05_research) |
| `off_app_alternatives` | 2/54 | 13/56 (23%) | unanswerable as a coverage field; quoted qualitatively only |
| `next_will_use` | 6/54 | 8/56 (14%) | unanswerable; customer interviews (05_research) |
| `recommends` | 6/54 | 4/56 (7%) | unanswerable |
| `rebook_reason` | 0/17 | 0/15 | unanswerable |
| `household_type`, `acquisition_channel` | 1/54, 0/54 | 0/56, 0/56 | unanswerable (confirmed) |

At n = 56 the 95% interval is about ±12 pp. `need_trigger` and `first_option_stated` (25%) are within that distance of the line, but the rule is on the point estimate and is not moved.

**Coverage is not accuracy.** `planned_vs_reactive` passing means the text states it often enough to count. Whether the tagger codes it correctly is decided on the held-out test set, using the same ≥80% bar as the headline fields. In v1 the 20-record review found `first_option` mostly inferred, so a v2 coverage of 25% says nothing about its accuracy.

**Prompt v2 replaces v1 for all further tagging** (tuning set, full corpus). The keep / drop decisions from pilot 1 still stand: v2 can only raise strict coverage for fields that already passed, and the dropped fields were at 0–6%.

**What this means for the metric tree:**
- `planned_vs_reactive` on service-request threads speaks to H-tree-1 (cycle mismatch): is the need that brings people to ask for help planned, or a reaction to a fault?
- H-tree-2 (recall at the moment of need: trigger, first option, next choice) stays with customer interviews (05_research). Public posts are too thin there even on threads that ask for a service.

## Gold labels and scoring

**Gold.** One labeller, the owner, labels every post in the engine's labelling sets by hand: the 70-post held-back test set, the 300-post coded sample and the 40-post tuning set. The labelling tool is blind: it shows the post text and context only, with no tagger output and no other label. Every field starts at the codebook default (`unknown`, `none`, `false`, an empty list, `other` for `topic` and `post_type`) and the labeller changes the fields the text supports. A field the labeller is unsure about is marked uncertain; the label still counts. The labels are parsed by `golden_set/parse_labels.py` and written by `golden/build_gold.py` to `data/golden/{test_gold,sample_gold,tuning_gold}.jsonl`. `relevance` is derived from the labelled fields by the same code that derives it for the tagger.

**No second human labeller.** There is no human-to-human agreement figure. The score for each field is the tagger's agreement with the hand label: accuracy, Cohen's kappa (single-valued fields), and positive precision and recall.

**What the hand labels are.** One person's reading of the codebook. A field where the tagger and the hand label differ is an error on the tagger's side only if the hand label is right. The sets are small, so a kappa on a field with few positives is unstable.

**Scripts.** `golden/score_golden.py score --set test` writes `golden/test_scores.json`; `--set dev` writes `golden/golden_scores.json`; `golden/estimate_sample.py` writes `golden/sample_estimates.json`.

## Tuning set (40 posts)

The tuning set is used to choose between taggers and to write prompt v2 and v3. It is never reported as accuracy. Scores of prompt v2 against the hand labels (`golden/golden_scores.json`):

| Field | n | Majority baseline | flash-lite v2 | nano v2 |
|---|---|---|---|---|
| relevance | 40 | 0.28 | 0.78 | 0.35 |
| topic | 40 | 0.70 | 0.98 | 0.48 |
| category | 40 | 0.58 | 0.90 | 0.75 |
| city | 29 | 0.69 | 1.00 | 0.90 |
| uc_use_shown | 40 | 0.73 | 0.88 (precision 0.71) | 0.78 (recall 0.18) |
| planned_vs_reactive | 22 | 0.86 | 0.86 (= baseline; 3 positives) | 0.82 |
| uc_tenure | 11 | 0.55 | 0.82 | 0.64 |
| booking_episodes | 11 | 0.45 | 0.64 | 0.36 |
| rebook_status | 11 | 0.91 | 0.73 (below baseline) | 0.64 |
| no_rebook_reason | 11 | 0.82 | 0.55 (below baseline) | 0.82 |
| dissatisfaction_driver | 11 | 0.18 | 0.64 | 0.45 |
| need_without_uc | 40 | 0.78 | 0.78 (recall 0.11) | 0.65 |

What the tuning set shows:
- **nano is dropped.** It returns invalid values often: 9 for `topic` and 20 for `same_pro_preference`. That is a format failure. The model's judgement is not tested.
- **Prompt v2 lacks the v1.1 definitions below.** That probably explains `need_without_uc` recall of 0.11.
- **Too few cases for some fields.** The UC-customer fields have n = 11, and `planned_vs_reactive` has 3 positives. An accuracy bar cannot separate skill from guessing the majority value at that size.

Because the definitions below are written after these errors are studied, the tuning set validates nothing. It is used for development only.

## Codebook v1.1 (fixed before the held-out set is drawn)

1. **`uc_use_shown` = true** when the TARGET describes using UC: booking, a visit, a finished job, judging the UC professional's work, or a support contact about one's own booking or order. **Not** true for: a failed or attempted booking, a third-person account, an opinion with no own experience, or a feature request with no use described. Other cases are `unclear`; `false` is not used.
2. **`relevance` bucket `uc_app_feedback`:** a Play or App Store review of the UC app with `topic` = home_service and `uc_use_shown` ≠ true. It is excluded from need denominators. App reviewers are not "needs UC could win".
3. **`need_without_uc` = true** when the TARGET names a concrete home-service need with no UC use shown. This includes needs met by a competitor or local professional, and failed booking attempts on any platform.
4. **Further definitions:**
   - professional or slot unavailability is `other` under `dissatisfaction_driver`, not `delay_or_no_show`;
   - stated repeated use is `booking_episodes` = two_or_more;
   - a dated event that prompts the booking is `occasion_or_guests`;
   - moving and other unlisted services are `painting_other`;
   - furniture assembly is `electric_plumb_carp`;
   - with two cities, code the one where the writer lives or works now;
   - a provider-side complaint is `dissatisfaction_driver` = other;
   - `mixed` only when one brand is praised in substance;
   - price stated as the limit on how often the writer returns counts as `no_rebook_reason` = price_or_fees, even when the writer has rebooked.
5. **City names are compared after aliasing** (Gurugram→Gurgaon, Bengaluru→Bangalore).
6. **Scoring treats `uc_use_shown` `false` and `unclear` as one value.** Only `true` drives `relevance`.

Prompt v3 = prompt v2 plus items 1–4, worded from this section. Nothing is reworded to fix particular tuning-set errors.

## Held-out test set: pass rule and draw (pre-registered)

**Pass rule per field (flash-lite v3, on the test set):**
- accuracy ≥ 0.80 on the field's pre-registered denominator;
- beats the majority baseline;
- positive precision and positive recall ≥ 0.70;
- at least 10 gold positives.

A field with fewer than 10 gold positives is reported as **unvalidated**, not as passed. A field that fails is either reported with a stated error rate or dropped from the deck's claims. The held-out set is scored once and the prompt is never tuned on it.

**Draw:**
- **Size and seed:** 70 units, seed 7070.
- **Exclusions:** the tuning set, golden v0 and every pilot ID.
- **Selection by structure only.** Tagger output is never used.
- **Strata:**
  - `sr_frame`: 40 from the service-request frame (`pilot/frame_reddit3b.py`), at most 1 per thread;
  - `uc_store`: 20 UC app Play and App Store reviews of at least 60 characters (5 each from 1–2★, 3★, 4★, 5★);
  - `reddit_uc_text`: 10 Reddit records with a text-only UC mention, outside the frame.
- **Labelling:** the owner labels all 70 by hand in the blind tool (see "Gold labels and scoring").

## Held-out test set result (flash-lite v3; scored once, under the rule above)

70 units, scored against the hand labels. Full figures are in `golden/test_scores.json`. κ is the tagger-versus-hand-label kappa. Four of 17 fields pass.

| Field | n | Majority | flash-lite v3 accuracy | κ | Positive P / R | Gold positives | Verdict |
|---|---|---|---|---|---|---|---|
| target_brand | 70 | 0.50 | 0.80 | 0.66 | 0.78 / 0.85 | 47 | **pass** |
| uc_use_shown | 70 | 0.70 | 0.93 | 0.83 | 0.90 / 0.86 | 21 | **pass** |
| topic | 70 | 0.74 | 0.81 | 0.44 | 0.81 / 0.96 | 56 | **pass** |
| city | 52 | 0.42 | 1.00 | 1.00 | 1.00 / 1.00 | 30 | **pass** |
| relevance | 70 | 0.34 | 0.77 | 0.68 | 0.77 / 0.77 | 70 | fail (accuracy) |
| post_type | 70 | 0.23 | 0.76 | 0.71 | 0.75 / 0.86 | 59 | fail (accuracy) |
| category | 70 | 0.43 | 0.70 | 0.64 | 0.65 / 0.93 | 40 | fail (accuracy, precision) |
| booking_episodes | 21 | 0.52 | 0.71 | 0.52 | 0.80 / 0.80 | 15 | fail (accuracy) |
| dissatisfaction_driver | 21 | 0.33 | 0.52 | 0.43 | 0.38 / 0.36 | 14 | fail |
| planned_vs_reactive | 45 | 0.76 | 0.87 | 0.69 | 0.67 / 0.91 | 11 | fail (precision) |
| need_trigger | 45 | 0.78 | 0.80 | 0.55 | 0.47 / 0.70 | 10 | fail (precision) |
| need_without_uc | 70 | 0.81 | 0.86 | 0.53 | 0.62 / 0.62 | 13 | fail (precision, recall) |
| uc_tenure | 21 | 0.95 | 0.76 | −0.07 | 0.00 / 0.00 | 1 | unvalidated |
| rebook_status | 21 | 0.81 | 0.62 | 0.31 | 0.20 / 0.50 | 4 | unvalidated |
| no_rebook_reason | 21 | 0.90 | 0.67 | 0.23 | 0.13 / 0.50 | 2 | unvalidated |
| redo_warranty_refund | 70 | 0.93 | 0.99 | 0.88 | 1.00 / 0.80 | 5 | unvalidated |
| same_pro_preference | 70 | 0.97 | 0.99 | 0.66 | 1.00 / 0.50 | 2 | unvalidated |

**Reading the failures.** `relevance` is derived from `uc_use_shown`, `target_brand` and `topic`, so its errors combine theirs. The UC-customer fields (`booking_episodes`, `dissatisfaction_driver`, `uc_tenure`, `rebook_status`, `no_rebook_reason`) are scored on the 21 test posts the hand labels mark as UC-customer experiences. Several definitions were still being tightened when the test set was drawn (see "Codebook v1.2"), so some failures reflect the definition as well as the tagger.

## Codebook v1.2 (frozen 2026-11-29, before the coded sample is drawn)

v1.2 = v1.1 plus nine definitions written after the test run:

- `rebook_status` and `no_rebook_reason` need the writer to be at least an implied prior UC customer. A price objection from a non-user, or a failed first checkout, goes to `dissatisfaction_driver` and `need_without_uc`.
- `repeat_user` needs more than one delivered UC service, or a stated pattern of repeated use. A booking cancelled before service, or a redo that was never served, does not count.
- `booking_episodes` is `one` when a specific visit or job is described, `none` when UC use rests only on a general judgement, and `two_or_more` only when repetition is stated.
- Naming a grooming service alone is not `self_care_routine`; a routine or trigger cue must be stated. A stated repair is `breakdown_or_fault`.
- A maid request with no app or marketplace named is `domestic_employment`, with category `unknown` and `need_without_uc` false.
- A bad experience with no stated cause leaves `dissatisfaction_driver` and `no_rebook_reason` empty; `other` is not a catch-all.
- A named non-UC provider business is `competitor`. An unnamed individual professional is `none`.
- Category is the service type, so an instant-maid booking on a competitor app is `instahelp`. The exclusion covers only the writer's own domestic help.
- Professional conduct during the job (rudeness, idling, leaving early) is `quality`, not `other`.

**The full-corpus tagger stays flash-lite with prompt v3**, the version the verdicts apply to. The four fields that pass are `target_brand`, `uc_use_shown`, `topic` and `city`. Failing and unvalidated fields carry no deck claims. The engine page either hides them or flags them with their error rates. `relevance` is also tagged in the corpus run because the page uses it to sort posts for browsing; it scores 0.77 on the test set and is shown with that accuracy.

## Coded-sample estimator for the core claims (pre-registered 2026-11-29)

**Purpose.** These fields fail or cannot be validated as a tagger: `dissatisfaction_driver`, `rebook_status`, `no_rebook_reason`, `booking_episodes`, `uc_tenure`, `category`. Their population shares are estimated from a random sample labelled directly by hand under v1.2. The sample is an estimator, not a tagger validation, and v3 is not scored on it.

**Frame.** Structural, never derived from tagger output. Engine corpus records of at least 60 characters, excluding every pilot, tuning and test ID:
- **Store:** UC app Play and App Store reviews created 2026-09-09 or later, the window all five star pulls share (review r1 M2).
- **Reddit:** records with a text-only UC mention.

YouTube service comments are left out: they yielded 0 of 4 UC customers in the tuning set.

**Size and strata:** 300 units, seed 300300.
- Store: 48 each from 1★, 2★, 3★, 4★ and 5★, i.e. 240.
- Reddit: 60 UC-mention records, at most one per thread.

**Coding.** The owner labels all 300 by hand in the blind tool and decides relevance from the fields.

**Estimates reported:**
- Shares within `uc_customer_experience`, per star band and for Reddit.
- One pooled store figure reweighted to the public Play histogram (1★ 2.9%, 2★ 0.4%, 3★ 1.1%, 4★ 9.4%, 5★ 86.2%). The assumption is stated: within a star band, reviewers with text resemble those without.
- Wilson 95% intervals throughout; the pooled figure uses the Kish effective n.

**Ranking rule.** Two drivers are called ranked only if their 95% intervals do not overlap. Otherwise the deck says they are "comparable".

**Quotes.** No quote from the sample is exported before the NER redaction pass (review r1 M8).

## Tagger counts (pre-registered 2026-11-29, before any run)

**Purpose.** Corpus-level counts for `target_brand`, `uc_use_shown`, `topic` and `city`, which pass the held-out test, and `relevance`, which scores 0.77 and is reported as AI-tagged with that accuracy beside it. The tagger is flash-lite with prompt v3. No other field is reported from this run.

**Frame.** Engine corpus records of at least 60 characters: 11,703, or 11,090 after excluding every pilot, tuning, test and coded-sample ID. Shorter records, 9,219, are mostly one-line store ratings. They are reported only as a structural count, never tagged.

**Draw.** 2,000 records, seed 2000200, allocated to sources in proportion to the frame:
- Reddit, Play, YouTube, App Store, `play_alt`;
- simple random within each source;
- no thread cap, because counts are per record, not per thread.

**Estimates.** Each field's value shares per source, with Wilson 95% intervals. Corpus-level shares are reweighted to the frame's source mix. Raw tagger shares are reported. The test-set accuracy for each field is printed beside them, and no misclassification correction is applied: with 70 test units, the per-class confusion matrix is too thin to invert.

**Validation scope.** The test set holds Reddit and store records only. Shares for YouTube and `play_alt` are labelled "tagger unvalidated for this source" and carry no deck claim.

**Stop rule.** The run is not repeated with a changed prompt. Calls that fail validation after retries are counted and reported as missing; they are not imputed.

**Result** (`tagging/sample2000_counts.json`). All 2,000 records are tagged with 0 missing (YouTube 144, Reddit 1,127). Pooled shares: relevance not relevant 42.3%, UC customer experience 22.4%; target brand UC 51.1%; UC use shown 24.6%.

## Coded-sample result

Source: `golden/sample_estimates.json`, aggregates only, from the 300 hand-labelled posts.

**UC-customer yield:**

| Stratum | UC customers | Drawn |
|---|---|---|
| 1★ | 40 | 48 |
| 2★ | 33 | 48 |
| 3★ | 31 | 48 |
| 4★ | 20 | 48 |
| 5★ | 35 | 48 |
| Reddit | 21 | 60 |
| **Total** | **180** | **300** |

The total is above the 100 needed for ranking.

**Drivers among 1–2★ UC customers** (n = 73; 1★ and 2★ pooled unweighted):

| Driver | Share | 95% CI |
|---|---|---|
| `support_or_refund` | 42% | 32–54 |
| `quality` | 32% | 22–43 |
| `price_or_fees` | 30% | 21–41 |
| `other` | 22% | 14–33 |
| `delay_or_no_show` | 20% | 13–31 |
| `app_or_billing` | 12% | 7–22 |
| `damage_or_safety` | 6% | 2–13 |

- Under the non-overlap rule, `support_or_refund` ranks above `delay_or_no_show`, `app_or_billing` and `damage_or_safety`. `quality` ranks above `app_or_billing` and `damage_or_safety`. `price_or_fees` and `other` rank above `damage_or_safety`.
- `support_or_refund`, `quality`, `price_or_fees` and `other` are comparable with one another.

**Pooled store figure** (Play-weighted, n = 159, Kish effective n = 43.3):
- Each driver is stated by 5% or fewer of reviewing UC customers, because the 5★ band (86% of the weight) states almost none.
- No ranking is possible.
- Short reviews (under 60 characters, mostly 5★) are outside the frame, so these shares are upper bounds for all reviewers.

**Reddit** (n = 21): `quality` 33% (17–55); `damage_or_safety`, `support_or_refund` and `price_or_fees` 19% each (8–40). All intervals overlap, so no ranking.

**Rebooking is mostly not observable in text:**
- `rebook_status` is unknown for 88% of 1–2★ UC customers (78–93), 86% of the pooled store figure (73–94), and 81% on Reddit (60–92).
- Explicit `lost` is 6% (2–13) in 1–2★ and 10% (3–29) on Reddit. `at_risk` is 7% (3–15) in 1–2★.
- `rebooked` is 0 of 73 in 1–2★ (0–5%). In the pooled store figure it is 8% (3–20).

**Tenure and episodes (1–2★):**
- 29% (20–40) describe two or more bookings.
- 19% (12–30) are coded `repeat_user`.

**Category (1–2★):**
- Not stated 37% (27–48).
- InstaHelp 23% (15–34).
- Cleaning and pest 14% (8–23).

**Stated triggers** (`need_trigger`, UC customers): 25 of 180 state a trigger; 19 of the 25 (76%, 57–89) are a breakdown or fault.
