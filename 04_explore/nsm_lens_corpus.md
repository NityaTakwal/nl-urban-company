# North star and inputs: the customer-voice lens

**Scope.** This analysis uses only the collected corpus:
- `engine_corpus_redacted.jsonl` (20,922 records);
- the 300-post hand-labelled coded sample (180 UC customers);
- the interim tagger run (1,300 of 2,000 rows), counting only the four validated fields (`relevance` is read with its 77% test accuracy).

**Method labels:**
- **coded sample:** hand-labelled gold, reported per stratum. The strata were drawn equally by star band, so an unweighted pooled share would be a design artefact. One store figure is reweighted to the Play histogram (Kish n_eff 43.3).
- **tagger (validated field)**
- **keyword count (unvalidated):** spot-read precision is given with each count. Keyword rates across star bands use records of at least 60 characters, so one-line 5★ ratings do not deflate them.
- **derived**

**Intervals.** Every interval is a Wilson 95% interval. Two shares are called "different" only if their intervals do not overlap (the pre-registered rule). Otherwise they are called "suggestive".

Scripts: a temporary scratch folder (not kept).

## Findings behind the pick (Q1–Q4)

**Visible vs invisible (Q2), the spine.**
- "Nothing went wrong, I just didn't come back" is structurally invisible in public text:
  - `need_not_recurred` is 0 of 180 coded UC customers (0–2.1%), and `cheaper_local` is 0 of 180;
  - `rebook_status` is unknown for 88% (78–93) of 1–2★ UC customers and 86% (73–94) of the Play-weighted store figure;
  - explicit `lost` is 6% (2–13) in 1–2★ and 10% (3–29) on Reddit;
  - a keyword probe for "rarely need / once in a while / reminder / forgot" found 24 records, only about 3 of them on topic.
- So the metric must come from logs plus asking non-returners. Ratings, sentiment and complaint shares cannot stand in for it.
- What text *does* show is:
  - failed attempts to get served again;
  - distrust of being sold work that is not needed;
  - needs going to a contact who is already to hand.

**Triggers, mechanisms and outcomes (Q1).**
- **Triggers:** when stated, they are mostly reactive. Reddit UC customers state a trigger in 11 of 21 (52%, 32–72): `breakdown_or_fault` 33% (17–55), `cycle_due` 10% (3–29).
- **Mechanisms:**
  - the next need goes to a local or direct contact;
  - UC cannot serve the re-attempt;
  - the customer distrusts the diagnosis.
- **Outcomes:** text almost never states them.

**What a repeat booking represents (Q3).** UC as the dependable default when the home needs something: need-driven, on-and-off use across categories. A 5★ reviewer:

> "using UC on and off and every time I need" (gp_fd64eda2)

Attachment to a specific professional is real but secondary. Cadence-style habit appears mainly in InstaHelp, used as a backup to the household's own help:

> "I use it when maid is on leave." (rd_c_nlzbhxw)

**Segments (Q4).**
- **Low-star authors are often repeat users.** 29% (20–40) of 1–2★ UC customers describe two or more bookings, against 17% (8–33) of 5★ (suggestive). Tenure phrases do not differ by band once length is controlled: 0.9% against 0.7%. So a complaint is not churn.
- **5★ text says nothing about return:** drivers are empty in 97% (86–99).
- **Reddit carries the triggers and comparisons with alternatives.** Local or alternative-provider cues appear in 19% (17–22) of 981 UC-mention records (keyword, precision about 15/20).
- **InstaHelp vs core:** two or more bookings in 44% (28–61) of InstaHelp customers against 21% (13–32) of core (suggestive). InstaHelp is 23% (15–34) of 1–2★ UC customers but 7% (2–18) Play-weighted.
- **Cities: cannot be answered.** Store reviews carry no city, and Reddit city follows which subreddits were collected.

---

## 1. Recommended north star: Next-Need Capture rate (C90)

**Recommendation.** Keep R90 as the brief-fixed **business outcome**. Do not make it the product north star. Make the north star C90.

**Definition.**
- **Cohort:** the brief's anchor-month cohort (core-category first completed booking, each customer once).
- **N90:** the share of the cohort whose household had at least one new home-service need within 90 days, met anywhere.
- **C90:** of the households in N90, the share whose need was done through a qualifying UC booking. A qualifying booking is:
  - completed, any category;
  - not a redo, warranty claim or refund;
  - **not disowned:** the customer did not answer "No" to a one-tap post-job question, "Did your home actually need this?". Silence counts as needed.
- **Unit:** the customer account, as a proxy for the household.
- **Window:** 90 days, so that, up to the disowned bookings:

> R90 ≈ N90 × C90

**Why not R90 itself.**
- R90 multiplies two things:
  - whether the house needed anything, which the corpus says is invisible and mostly reactive;
  - whether UC got the job.
- A customer-side team optimising R90 directly has a cheap lever, which is to manufacture need: nudges, upsell, InstaHelp cross-sell. Customers already resent this (§3).
- A naive C90 would only dampen that lever, not block it, because a nudged booking also enters N90. Worked example:

| | Before | After nudging 5% of no-need households into a booking |
|---|---|---|
| N90 | 0.50 | 0.55 |
| C90 | 0.60 | 0.636 |
| R90 | 0.30 | 0.35 |

R90 rises 17% and C90 rises 6%. Removing disowned bookings from both the numerator and N90 closes most of the gap. What remains, need the customer does not notice was manufactured, is policed by G1 and G4 as **hard** guards.

**How UC measures it.**
- **Numerator:** from logs, plus the one-tap question on return bookings.
- **N90:**
  - every non-disowned returner counts as having had a need;
  - for non-returners, a day-91 micro-survey of a random sample asks three things: did one of these needs arise; how was it handled (UC, local pro, society vendor, help, DIY, other app); is it still pending.
  - N90 = R90′ + (1 − R90′) × p̂(need | non-returner), where R90′ excludes disowned bookings. Then C90 = R90′ / N90.
- **Bonus:** the survey also shows where lost needs went, which the corpus cannot.
- **Weekly log-only proxy:** I2.

**Checks:**

| Check | Result |
|---|---|
| (a) UC-computable | Logs plus a survey of non-returners only. Survey-calibrated, not pure-log. |
| (b) Doesn't penalise long-cycle categories | An AC that needed nothing is outside the denominator. |
| (c) Can't be inflated by InstaHelp or redos | Redos are excluded. The InstaHelp-only return share is guardrail G2. |
| (d) Can't be inflated by manufactured need | Disowned bookings are excluded. G1 and G4 are hard guards. |

---

## 2. Input metric tree

R90 = N90 (need incidence; not a product target) × **C90**. C90 has five inputs:

| # | Input | Definition | Behaviour | Measurability |
|---|---|---|---|---|
| I1 | **Moment-of-need consideration** | Share of households with a new need whose first option was UC | Is UC the default when something breaks? | Day-91 survey; log proxy: app open within 48h of a self-reported need |
| I2 | **Intent-to-booking conversion** | Share of in-app need sessions (category search or view, rebook tap, slot request) that end in a qualifying booking within 7 days. Failures are split: no slot or pro, UC cancel or reschedule, abandoned | Customers who came back and could not be served | Fully log-based, weekly |
| I3 | **Planned-need capture** | In cyclical items (AC pre-summer, pest re-treatment, RO filter, deep clean, salon), share of households with a self-confirmed next-due date who book within 14 days of it | A known cycle turned into an on-UC booking instead of a direct call | In-app |
| I4 | **Cross-category reach** | Share viewing or booking a second category within 90 days | UC as the home's general default | Log-based |
| I5 | **Continuity success** (secondary) | Share of "rebook this professional" attempts served by that professional | Attachment to a professional | Log-based; supply-side levers, so a health input |

**I2 has the strongest corpus support.**
- Coded sample, excluding InstaHelp. A cause coded `other`, which includes pro or slot unavailability, is cited by:

| Group | Cite unavailability |
|---|---|
| Two or more bookings | 6 of 32 (19%, 9–35) |
| One booking | 5 of 84 (6%, 3–13) |

The intervals overlap, so this is suggestive only: repeaters may complain more about failing to get served again. `other` also holds causes that are not unavailability, so the share is an upper bound.
- Keyword "no slots / no professional available", records of 60+ characters (precision about 19/20, mostly InstaHelp packs):

| Band | Records | Share |
|---|---|---|
| 1–2★ | 34 of 2,217 | 1.5% (1.1–2.1) |
| 4–5★ | 4 of 1,364 | 0.3% (0.1–0.8) |

The difference holds.

> "regular user and slots not available for over a month" (gp_8597e966)

**I1 is the largest unknown.**
- In Reddit service-request threads found by the service-or-vendor query, not the UC query (n = 105):
  - UC is named in 9.5% (5–17), with 9 of 10 genuine;
  - local or personal-network cues appear in 22% (15–31), with 10 of 23 genuine.
  - After precision, both run at about 1 in 10. The usual post simply asks for a reliable person's contact:

> "best way to find a reliable electrician, plumber, or AC repair technician" (rd_p_1whyv3f)

- UC use appears in only 12% (8–18) of 154 home-service-relevant Reddit records (tagger, interim run; the relevance field scores 77% on the test set).
- Contacts leak cyclical needs off-platform:

> "through urban company first and called him personally next time" (rd_c_mgatexp)

**I3 is a small slice.**
- Planned needs appear in 1% (0–7) of 1–2★ UC customers and 14% (5–35) on Reddit, against reactive at 43% (24–64) on Reddit. This is suggestive only.
- It is the one place a reminder serves a real need.

**I4 is a hypothesis.** `multiple` appears in 5 of 46 repeaters, while same-category core repeats are rare (3 of 46 are cleaning).

**I5 is weak.** A preferred professional is stated by 4% (1–14) of repeaters against 3% (1–9) of one-booking customers. The intervals overlap.

> "I want to only rebook with her" (gp_cebb11f0)

---

## 3. Guardrails and counter-metrics

| # | Guardrail | Definition |
|---|---|---|
| G1 | **Over-nudge** (hard) | Share of reminder- or plan-originated bookings that are cancelled, refunded or disowned. Also notification opt-out and uninstall rates among nudged users |
| G2 | **InstaHelp-only return share** | Share of R90 successes that are InstaHelp-only. Stops a mix shift from inflating R90 or C90 |
| G3 | **Redo, warranty and refund rate** | Must not rise. Coded: 21% (13–31) of 1–2★ UC customers and 33% (17–55) on Reddit discuss a redo, warranty or refund; 5★ 0 of 35 |
| G4 | **N90 stability** (hard) | Survey need incidence must not rise in treated cohorts. A rise is the fingerprint of manufactured need |
| G5 | **Off-platform share of lost needs** | From the survey. Catches gains that come from pushing customers to direct-dial professionals |

**Over-nudging is a voiced risk:**

> "Sometimes we don't need deep cleaning." (gp_92334a7c)

> "I didn't need another 12 services. I needed only 4 more." (gp_29b3665d)

A keyword count for "unnecessary / scam / cheat / gas refill / replace the whole…" (unvalidated) finds:
- 6.3% (5.5–7.3) of 2,930 1–2★ reviews;
- 9.3% (7.6–11.3) of 981 Reddit UC-mention records.

Only about 7 of 25 spot-reads are "pushed work I didn't need". The derived rate is about 2% of 1–2★ reviews, so treat it as qualitative.

> "only motor gasket needed replacing. The total repair cost me Rs.500" (rd_c_nviq1o4)

---

## 4. Leading metrics for a customer-side, no-money MVP

The MVP cannot book, touch the account, or see UC data, so these are measured inside the MVP. Their link to C90 is a hypothesis to check against UC logs.

1. **Next-need plan saved rate.** Share of sessions ending with at least one dated, self-confirmed item: what, when, and the trigger to watch. It moves within one session, so it can move in weeks. It targets I1 and I3.
   - "Not needed" conclusions are **not** in the numerator.
   - They are reported separately as an informed-no-need rate. That gives the MVP its own G1: a falling no-need rate while plan saves rise is a warning.
2. **Moment-of-need return rate.** Share of users who come back within 30 days when a need arises and leave with a decision, plus a 1–5 confidence rating. This is the MVP's proxy for I1. The decision mix (UC, local, DIY) checks that the tool is not steering everything to UC.

---

## 5. Evidence table

| Claim | Evidence | n | Method | Strength |
|---|---|---|---|---|
| Non-return reasons are invisible in text | rebook unknown 88% (78–93) in 1–2★; 86% (73–94) Play-weighted | 73; n_eff 43.3 | coded sample | Strong |
| "Need didn't recur" is never stated | 0 of 180 (0–2.1%) | 180 | coded sample | Strong (an absence) |
| Repeaters may fail on being served again | `other` 19% (9–35) vs 6% (3–13), excluding InstaHelp | 32 vs 84 | coded sample | Weak (suggestive) |
| Slot failure concentrates in low stars | 1.5% (1.1–2.1) vs 0.3% (0.1–0.8), 60+ characters | 2,217 vs 1,364 | keyword, precision about 95% | Moderate |
| Stated triggers are reactive | breakdown 33% (17–55) vs cycle 10% (3–29) | 21 | coded sample | Weak to moderate |
| UC is rarely named at public moments of need | about 9 vs about 10 of 105, precision-adjusted | 105 threads | keyword (unvalidated) | Weak |
| Little UC use in Reddit home-service talk | 12% (8–18) | 154 | tagger (relevance field, 77% on the test set), interim | Weak to moderate |
| Low-star authors are often repeat users | 2+ bookings 29% (20–40) vs 17% (8–33) | 73 vs 35 | coded sample | Weak (suggestive) |
| Same-professional preference is secondary | 4% (1–14) vs 3% (1–9) | 46 vs 97 | coded sample | Weak |
| InstaHelp is the habit product | 44% (28–61) vs 21% (13–32) | 32 vs 72 | coded sample | Weak to moderate |
| Customers resent unneeded work | about 2% of 1–2★ (derived from 6.3% at about 28% precision) | 2,930 | keyword, derived | Qualitative |
| Off-platform leakage is rare in text | 34 hits, about 4 of 20 genuine; 2 of 180 coded | — | keyword; coded sample | Weak |

---

## 6. What would change this, and the strongest counter-argument

**Disconfirming evidence:**
1. **The survey shows almost no non-returner had a need.** Then C90 ≈ 1 and R90 is limited by incidence. The legitimate lever becomes discovering real maintenance needs. I would revert to R90 as the north star, with G1 and G4 as hard guards.
2. **UC logs show core inter-booking gaps well under 90 days.** Then the window problem disappears. The corpus cannot size cycle lengths: `gap_between_bookings` was declared unanswerable.
3. **Most non-returners never reopened the app but had a need.** Then I1 is the main gap, ahead of I2.
4. **Interviews show attachment to a professional driving return.** Then I5 is promoted.

**Strongest counter-argument.**
- R90 is what UC already tracks, what the brief grades, and it is pure-log.
- C90 adds a survey with non-response bias (people who went elsewhere may answer less often), lag, and a second number to explain.
- The N90 × C90 split could simply be reported as a diagnosis under an R90 north star.

My reply: keep R90 as the scoreboard. A team steering by R90 alone cannot tell serving demand from manufacturing it, and the corpus shows customers notice the difference. If the survey proves infeasible, the fallback is an R90 north star with I2 as the primary input and G1, G2 and G4 enforced.

**Confidence: moderate-low on the north star, moderate on the inputs.** The corpus shows *why* R90 is confounded. It cannot size the crux, how R90's gap splits between need incidence and capture. Only UC logs plus the non-returner survey can.

---

Quotes used: 9. Each is 12 words or fewer, taken from `engine_corpus_redacted.jsonl`, with no personal names.
