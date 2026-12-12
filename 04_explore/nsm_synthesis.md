# North star and input metrics: synthesis of three independent analyses

Date: 2026-12-10. Three Opus analysts worked blind to each other and to the orchestrator's own view:

- **Corpus only** (`nsm_lens_corpus.md`): customer-voice data and the coded sample, with no model or research files.
- **Disclosures and economics** (`nsm_lens_economics.md`): UC's published figures, category repeat cycles, and an audit of the metric tree. No engine data.
- **Cold, full scope** (`nsm_lens_cold.md`): everything except the persona pool. It also recommends an MVP.

This file records where they converge, where they differ, what the orchestrator re-checked, and the decision.

## 1. Where all three agree

1. **R90 stays the business outcome.** Every analyst rejected the alternatives they considered:
   - 365-day bookings per customer: the most sensitive to category mix, and it rewards upsell.
   - Repeat-customer NTV: rewards upsell.
   - 365-day return rate: close to its ceiling, and slow to read.
2. **Raw R90 is confounded by category mix.** Only beauty and grooming cycle inside 90 days. Mix alone moves the modelled rate by about 2–3 pp, which is as large as a plausible MVP effect (derived, from the metric tree's assumptions). The fix agreed by the economics and cold analysts:
   - standardise R90 to a fixed trailing-12-month anchor mix;
   - report it with and without InstaHelp in the numerator. An InstaHelp order is worth about a tenth of a core order (UC disclosure), so InstaHelp cross-sell could lift R90 while core repeat stays flat.
3. **How often customers need a service is not a lever.** Raising it is the over-nudging failure mode the brief forbids, and every analyst made it a guardrail. The movable inputs are the same in all three reports:
   - **Consideration:** is UC thought of when a need appears?
   - **Conversion:** does the need end in a completed UC booking?
   - Both matter most for needs outside the anchor category.
4. **Over-nudging needs a hard counter-metric.** The proposals:
   - the share of suggestions the customer marks "not needed";
   - a pull-forward ratio (365-day lift ÷ 90-day lift against a holdout);
   - repeats arriving earlier than the category cycle;
   - redo, warranty and refund rates staying flat.

## 2. Where they differ

| Question | Corpus | Economics | Cold |
|---|---|---|---|
| North star | C90: share of households with a new need in 90 days who meet it through UC. R90 ≈ N90 × C90 | R90, mix-standardised, InstaHelp split out | R90, mix-adjusted, InstaHelp split out, under UC's retained-user NTV share |
| Leading metric for an MVP | Share of sessions ending with a saved, dated, self-confirmed next need | Same as corpus, plus at least one need outside the anchor category | Need-routing: share of reactive needs where the tool is opened first; then route-to-UC |
| MVP implied | Planner-like | Planner-like | Triage agent ("what's wrong at home?"); planner is the runner-up, 22 vs 18 on equal weights |
| Confidence | moderate-low | medium | low-medium |

## 3. Orchestrator checks on the analysts' numbers

The checks below were recomputed from the hand-labelled gold for the 300-post coded sample.

- **Cold claim: C016 rests partly on units that cannot count toward R90.** Confirmed.
  - Of the 73 low-star (1–2★) UC customers, 17 are InstaHelp and 15 involve a redo, warranty or refund.
  - On core-only units with no redo (n = 43), support/refund is 37% (24–52) and quality is 30% (19–45). These are comparable, as C016 already said for the full set.
  - The headline holds, on a thinner base. On core-only units support/refund does not rank above price (28%, 17–43), delay (19%, 10–33) or app/billing (19%, 10–33): all intervals overlap.
- **Corpus claim: repeat customers outside InstaHelp cite pro or slot unavailability more than one-booking customers.** Not established.
  - The figure counts every `other` driver as unavailability, but `other` also holds uncovered causes, so it is an upper bound.
  - On the hand labels, `other` is 19% (9–35) of 32 repeat customers against 6% (3–13) of 84 one-booking customers. The intervals overlap, so the difference is suggestive only.
- **Corpus claim: "need didn't recur" is coded in 0 of 180.** Confirmed.
- **Need triggers among coded UC customers.** Of the 180, the trigger is unknown for 155. Where it is stated:

  | Trigger | Customers |
  |---|---|
  | Breakdown or fault | 19 |
  | Cycle due | 3 |
  | Pest or hygiene event | 2 |
  | Move or new home | 1 |

  Reactive needs dominate the stated triggers. Public posts favour problems, so this over-represents reactive needs. Even so, it is the only direct evidence on the planned vs reactive split, and it weakens the planner case.

## 4. Decision (provisional, for Phase 4)

- **North star:** R90 as the brief defines it, reported in three ways: raw (official), mix-standardised, and with and without InstaHelp.
  - R90 is fixed by the brief, and none of the three analysts found a better outcome metric.
  - The corpus analyst's decomposition becomes the tree's top split: R90 = N90 (households with a new need) × C90 (share captured by UC).
  - C90 is not the north star because measuring N90 needs a survey of non-returners.
- **Inputs a customer-side product can move:**
  - consideration at the moment of need;
  - conversion from need to a completed booking;
  - cross-category reach.
  - Need incidence and completion quality are context and guardrails.
- **Guardrails:**
  - the "not needed" share;
  - the pull-forward ratio against a holdout;
  - redo, warranty and refund rates flat;
  - need incidence stable.
- **Leading metric:** chosen in Phase 7 with the solution. There are two candidates:
  - **saved next need**, which suits a planner;
  - **need-routing**, which suits a triage tool.
- **MVP direction:** triage at the moment of a reactive need now leads the planner.
  - For: reactive triggers dominate where triggers are stated, and UC appears in only about 1 in 10 Reddit service-request threads found without a UC query. This is a keyword count with precision spot-checked; it suggests the consideration gap is large.
  - Against: people may call their usual person before opening any app. This is the riskiest assumption; the cold analyst proposes a 3-week diary test, with pass at 30% or more and kill below 15%.
  - The planner stays as runner-up. The choice is made in Phases 4–7 with customer-interview and eval evidence, not here.

## 5. What would change this

- **Customer interviews (`05_research/synthesis.md`) found that in 20 of 20 later needs (6 interviewees, 3 of them one-job non-returners) the first thought went to a go-to channel (the building, the landlord, a family elder's tradespeople, the brand maintenance contract) or to a search, and UC was opened once.** That favours the planner (push reminders) on reach, with one caution: 3 of 3 non-returners have a weak in-app path (deleted app, swiped notifications, app holder is not the one who calls fixers; C092).
- **If UC logs showed R90's gap is mostly need incidence rather than capture,** no customer-side product could move R90 much. The honest claim would then shrink to capture.
