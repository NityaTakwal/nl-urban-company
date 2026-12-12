# Codebook v0 (pre-pilot)

Status: draft for the 50-record coverage pilot. Fields come from the brief's discovery questions (prompt §5.2) and the open questions of metric tree v1.2. Every field allows `unknown`; the tagger must never infer a value the text does not support.

Unit of coding:
- Store review: the review text.
- YouTube: the comment, with the video title as context only.
- Reddit: the target post or comment, plus the thread title, the post body and the parent comment as context. Only the target text is coded. Context resolves references such as "them" or "this app".

## Fields

| # | Field | Values | Brief question / tree node |
|---|---|---|---|
| 1 | `relevance` | `uc_customer_experience` (writer used UC as a customer) · `service_need_or_choice` (writer describes a home-service need or choice, no UC use shown) · `provider_side` (pro or partner view) · `not_relevant` | filter |
| 2 | `post_type` | `complaint` · `praise` · `decision_or_question` · `advice_to_others` · `other` | negativity-bias split (4.8) |
| 3 | `category` | `beauty_wellness` · `cleaning_pest` · `ac_appliance` · `electric_plumb_carp` · `painting_other` · `instahelp` · `multiple` · `unknown` | segment; tree category mix |
| 4 | `other_categories` | list of the same codes, excluding the main one | cross-category return (H-tree-1) |
| 5 | `city` | a city name or `unknown`; `city_basis`: `text` · `subreddit` · `none` | segment |
| 6 | `household_type` | `family_with_kids` · `couple` · `single_or_flatmates` · `elderly_in_home` · `joint_family` · `unknown` | segment |
| 7 | `acquisition_channel` | `referral` · `ad_or_social` · `search_or_app_store` · `offline_or_society` · `switched_from_other_app` · `unknown` | "how they first found UC" |
| 8 | `uc_tenure` | `first_time` · `repeat_user` · `lapsed_returning` · `former_user` · `unknown` | sub-cohort (A004) |
| 9 | `post_job_expectation` | list: `follow_up_or_check` · `warranty_or_redo` · `reminder_next_due` · `same_pro_next_time` · `nothing_stated` | "what they expected after the job" |
| 10 | `need_trigger` | `cycle_due` · `breakdown_or_fault` · `occasion_or_guests` · `move_or_new_home` · `seasonal` · `pest_or_hygiene_event` · `self_care_routine` · `unknown` | "what triggered the need" |
| 11 | `planned_vs_reactive` | `planned` · `reactive` · `unknown` | same |
| 12 | `first_option_named` | the first option the writer names or reaches for at the moment of need: `uc` · `local_pro` · `society_vendor` · `referral_contact` · `domestic_help` · `diy` · `other_app` · `unknown` | recall at the moment of need (H-tree-2) |
| 13 | `next_turn_to` | who they turn to for the next need, same codes plus `undecided` | "who or what they turn to next" |
| 14 | `off_app_alternatives` | list of the codes in field 12, excluding `uc` | "off-app alternatives used" |
| 15 | `rebook_reason` | list: `pro_quality` · `convenience` · `trust_safety` · `value` · `same_pro_available` · `other` | "stated reason for rebooking" |
| 16 | `no_rebook_reason` | list: `price_or_fees` · `pro_quality_or_damage` · `cancellation_or_no_show` · `cheaper_local` · `pro_went_off_platform` · `policy_or_support` · `need_not_recurred` · `other` | "stated reason for not rebooking" |
| 17 | `rebook_status` | `rebooked` · `intends_to` · `will_not` · `stopped_using` · `unknown` | "did they rebook" |
| 18 | `redo_warranty_refund` | `true` · `false` (true if the record is about a redo, warranty claim or refund) | exclusion rule for the metric |
| 19 | `evidence_quote` | shortest verbatim span supporting fields 12–17; private person names become `[NAME]`, phone numbers `[PHONE]` | quotes |

Field 18 matters for the metric definition: redo, warranty and refunded bookings never count as returns.

## Pre-registered coverage denominators

These were fixed before any pilot output was read. Choosing a denominator after seeing coverage is a forking-paths error: the threshold could then be met by redefining the base.

| Field(s) | Denominator |
|---|---|
| `relevance`, `post_type`, `category`, `redo_warranty_refund` | all pilot records |
| `city` | all records; also reported for Reddit only, because the subreddit gives a city |
| `household_type`, `acquisition_channel`, `uc_tenure` | `relevance` ∈ {`uc_customer_experience`, `service_need_or_choice`} |
| `need_trigger`, `planned_vs_reactive`, `first_option_named`, `next_turn_to`, `off_app_alternatives`, `other_categories` | same as the row above |
| `post_job_expectation`, `rebook_reason`, `no_rebook_reason`, `rebook_status` | `relevance` = `uc_customer_experience` |

"Known" means any value other than `unknown`, `nothing_stated` or an empty list.

## Decision rule (prompt §5.2)

1. A field known in at least 30% of its denominator is kept.
2. A field under 30% overall but at least 30% in one source is kept for that source only and labelled with it.
3. Otherwise the field gets a new source, or is declared unanswerable from public data and stated as a limitation.

With n = 50, a 30% coverage estimate has a 95% interval of roughly ±13 pp. Borderline fields (20–40%) are re-checked on the golden set before they are dropped.
