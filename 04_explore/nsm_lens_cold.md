# North star, input metrics and MVP: a cold review

Independent review, 2026-12-10. Earlier conclusions were treated as claims to test. Own cuts: scratchpad `nsm_cold/` (`cuts.py`, `recut.py`, `need.py`, `kw.py`, `lever.py`).

Method labels: **CS** = coded sample (300 posts, hand-labelled gold), **TV** = tagger output (validated field, or `relevance` read with its 77% test accuracy), **KW** = keyword count (unvalidated, precision spot-checked), **UCD** = UC disclosure, **EXT** = external research, **DER** = derived, **ASM** = assumption (ranged). All intervals are Wilson 95%.

---

## 1. North star

**Recommendation: keep R90 as the team's north star.** It sits under UC's company-level outcome, the repeat-user share of NTV: 83–84% (UCD, D01/D28). It needs two reporting fixes and one companion metric.

**Definition (the brief's).**
- Cohort: every customer whose first completed booking in month M was in a core category. InstaHelp is excluded as an anchor.
- Numerator: cohort customers with at least one later completed booking, in any category, within 90 days of the anchor. Redos, warranty visits and refunded bookings do not count.
- Unit: the customer. Window: anchor + 90 days. The number is final at M + 4 months.

**Two reporting fixes.**
1. **Mix-adjusted R90.** Compute R90 per (anchor category × tenure) cell, then reweight to a fixed base-period mix. The category mix alone moves modelled R90 by 2.2 pp (41.0→43.2%, DER, tree tornado), and the cohort mix changes by season (monsoon pest in July, Diwali cleaning in October). Without the adjustment, the team gets credit or blame for seasonality.
2. **Report R90 with and without InstaHelp in the numerator.** The brief's wording counts an InstaHelp return. An InstaHelp order is worth INR 92–172 (UCD, D15) against INR 1,250–1,450 for a core order (DER, D13). A team could raise headline R90 by pushing InstaHelp trials while core repeat stays flat. The InstaHelp path is about 3 pp of the modelled 42% (ASM, A011, uncalibrated).

**Companion metric:** qualifying repeat bookings per anchor customer within 90 days. It shows depth, which the binary R90 hides. It is a diagnostic, not the target.

**Alternatives I rejected.**
- **Repeat-customer NTV** (what UC reports): money-weighted, so it rewards AOV and upsell, against the no-pricing constraint and the unneeded-recommendation guardrail.
- **Bookings per customer:** size-biased toward heavy bookers (month-active cohort 54–60% vs 18–39% for a random draw, DER, C013); it can rise while R90 stays flat.
- **Share of household needs captured by UC:** conceptually right but not measurable from logs; it sits one level down as an input, measured by survey.

**How R90 maps to the inputs.** R90 ≈ 1 − P(no captured need in 90 days). A need is captured only if all of these happen: it arises, UC comes to mind, UC is chosen, and the booking completes as qualifying. The team owns the middle two.

**Why the window matters.** Beauty is the only category whose natural cycle sits clearly inside 90 days. Cleaning and pest control are borderline (quarterly pest control sits right at 90 days), and AC, handyman and painting fall outside (ASM/EXT, category_cycles). For long-cycle anchors, R90 is earned through a *different* need: a reactive repair, or a planned job in another category. If the team tries to win R90 by pulling a same-category booking forward into 90 days, it gets the metric by over-servicing. That single observation drives both the guardrails and the MVP choice below.

## 2. Input metric tree

```
R90 (mix-adjusted; ± InstaHelp)
├─ I1  Needs arising per customer in 90 days (same-cat cycle, other-cat planned, reactive)   context, mostly not movable
├─ I2  UC considered at the moment of need (recall / first option)                           customer-side: YES
├─ I3  UC chosen | considered (vs local pro, society vendor, DIY, domestic help)              customer-side: PARTLY
├─ I4  Booking completes as qualifying (not cancelled, redo, warranty or refund)              customer-side: MOSTLY NO
└─ I5  Effective lapse: share of the cohort that won't return whatever the need               diagnostic, back-solved
```

**I1 · Need incidence.**
- Model mid values: reactive 0.40 per 90 days (0.20–0.60), other-category planned 0.30 (0.15–0.50) (ASM, A006).
- Reactive needs dominate the public voice. Among core UC customers on Reddit, 5 of 12 describe a reactive need, 42% (19–68), against 2 of 12 planned (CS). On Reddit service-need records the keyword split is 27% reactive-only vs 5% planned-only, n = 135 (KW; precision about 7/10 and 5/7). That frame skews toward problems, so this is direction only.
- Lever size: none directly. A product can only surface a need that already exists.

**I2 · Consideration at the moment of need.**
- On Reddit, 62 of 135 service-need records (46%, 38–54) name no brand at all, and 49 (36%) name UC (TV: relevance, target_brand).
- The tree's largest customer-side lever is recall: 6.1 pp swing for recent repeaters (ASM). The corpus has no direct measure of it: `first_option_stated` coverage was 25% and was ruled unanswerable (PM_LOG).
- Lever size, I2×I3 at reactive moments: the model sets capture q = recall × choice. Multiplying q for reactive needs by 1.10–1.25 at full reach adds 0.6–1.5 pp of R90 (DER, `lever.py` on the v1.2 model; 0.5–1.75 pp across the low/high scenarios). Movable by product: yes.

**I3 · Choice given consideration.**
- The local provider is the named default. "local guy/plumber/electrician…" appears in 129 records, 83 of which also mention UC (KW, precision 11/12).
- The engine cannot code choice reasons that aren't about price; the evidence comes from wording only.
- Lever size, I2×I3 at other-category planned moments: q ×1.10–1.25 adds 0.55–1.4 pp (DER).
- Movable by product: partly. Price and professionals are out of bounds. Scope certainty, trust and effort are in bounds.

**I4 · Qualifying completion.**
- 15% (10–21) of UC-customer records involve a redo, warranty claim or refund (CS, n = 180). Delay or no-show is cited by 17% (12–23) (CS).
- Mostly operations: a guardrail, not a lever.

**I5 · Effective lapse.**
- The tree's 42% mid matches the frequency reference only if 22–30% of the cohort is effectively lapsed (DER). That figure is back-solved, so it is circular.
- The tree has no node for lapse. Treat it as the largest unmodelled quantity.

**The tornado cannot choose the MVP.** The customer-side swings cluster within 0.4 pp of one another: cross-planned need rate 6.4, recall 6.1, reactive need rate 6.1, same-category choice 5.3 pp (ASM). The MVP choice therefore has to rest on the evidence and on the invocation and AI-versus-rules tests in §5, not on node size.

## 3. Guardrails

1. **Unneeded-recommendation rate (the over-nudging guardrail).**
   - Numerator: agent sessions that recommend a professional where a blind expert audit judges that DIY or no action was enough. Denominator: audited sessions, about 200 a week.
   - Target: under 10%.
   - Companion: the share of sessions ending in "no pro needed" or "DIY" must stay inside its baseline band. If it collapses, the agent has learned to sell.
2. **Pull-forward check.** For exposed versus control users, track the share of same-category rebookings made sooner than half the category's public cycle. This catches R90 bought through over-servicing.
3. **Quality of attributed bookings.** The redo, warranty and refund rate on bookings that follow the MVP must stay within 1 pp of control.
4. **Core-only R90.** The ex-InstaHelp numerator must not fall in the treatment arm.
5. **AI safety and quality.**
   - Recall on safety escalation (gas smell, sparking, water near wiring): at least 99% on a red-team set.
   - Tool-selection accuracy: at least 90% on a labelled scenario set.

## 4. Leading metrics (move in weeks)

- **Need-routing rate (invocation).** One definition is used everywhere: the share of a customer's reactive needs where the agent is opened *before* anyone is contacted. This is the "reach" in the §5 sizing and the quantity in the diary pass rule.
  - In logs it shows up as a 30-day open rate among exposed customers: open rate ≈ need-routing × P(a reactive need within 30 days).
  - At the model's 0.40 reactive needs per 90 days, P(a reactive need within 30 days) ≈ 12% (ASM). So 30% need-routing shows up as only about a 3–4% 30-day open rate. The target is set at 3% or more, not at a headline-looking 30%.
- **Route-to-UC rate.** Among sessions that end with "a pro is needed", the share where the customer taps through to the matching UC category, and the share of those who book within 14 days (UC logs).
- **R30-cross.** Share of the anchor cohort with a qualifying booking outside the anchor category within 30 days, treatment versus control.
  - For long-cycle anchors this is the main path into R90.
  - Calibrate the R30-to-R90 relationship on historical cohorts so the test can call a decision at 30–45 days and confirm at 90.
- **Monthly pulse survey on the exposed cohort.** Question: "For your last home job, what did you try first?" Measures UC-first share (I2 directly).

**Experiment sizing (DER).** Settings: 42% baseline, α = 0.05, 80% power, n ≈ 38,240 × (1 pp / Δ)² per arm.

| Effect on R90 | n per arm | Feasible? |
|---|---|---|
| +1.0 pp | ~38k | Yes, but above what this MVP can plausibly deliver |
| +0.45 pp (top of the §5 range) | ~189k | Yes |
| +0.2 pp | ~956k | Takes about a whole cohort month (1.5–2.1M, A005) |
| +0.06 pp (bottom of the range) | ~10.6M | No |

An intention-to-treat read on R90 is underpowered across most of the predicted range, so the decision rule cannot rest on it.

**Decision rule.**
- Randomise the post-job card at anchor completion.
- Estimate the effect on customers who actually opened the agent (complier average causal effect, CACE), with the card as the instrument, on R30-cross and route-to-UC.
- Ship if the effect on openers is at least +3 pp on R30-cross and guardrails 1–3 hold.
- Pool 3 or more cohort months only to confirm the R90 direction.

## 5. The MVP: a "what's wrong at home?" triage agent

**What it is.** A customer-side agent the customer opens when something in the home goes wrong: a leak, an AC dripping or not cooling, a tripping MCB, a jammed lock, a sudden pest problem. The customer describes it in text, Hinglish or a photo. In 2–4 turns the agent:
1. checks safety, with an emergency path;
2. says whether a professional is needed at all, with DIY steps when one isn't;
3. names the trade, and whether it is a UC category;
4. explains what a sound job should include, which questions to ask, and the red flags of over-scoping, using public information only;
5. offers a link to that UC category, which the customer taps themselves.

**Mechanism of action.** Its target is I2 × I3 at reactive moments, which the model and the public voice both put at the centre of R90 for long-cycle anchors.
- At those moments today, the default is a remembered local provider: "I have a local guy for AC repair" (rd_c_mmq1gwt); "Just dial ..the good old friend before these app circus" (rd_c_ogtovr8); "i take his number, call him directly" (rd_c_owl63hg).
- When the trade isn't obvious, people search generically: "simply google plumber near you" (rd_c_om4zo6z).
- The agent puts UC into the decision at the moment the decision is made, and it lowers the scope uncertainty that makes repairs feel risky.

**The moment and the entry point (invocation).** A tool that must be remembered at the moment of need assumes the very recall it is meant to fix. So the entry point is planted at the end of the anchor booking: a post-job card that says "next time something breaks, describe it here first, even if it's not a UC job". It is also reachable from UC's existing search box as "describe your problem", where customers already type.

**What the AI does that rules cannot.**
- Turns messy, multi-symptom, Hinglish or photo descriptions into fault hypotheses and the right trade. Water dripping from an AC indoor unit is a drain-line issue for AC service, not a plumber.
- Asks discriminating follow-ups and picks the right tool each turn (safety escalation, DIY guide, trade mapper, scope checklist, "not a home-service need"); tool-selection accuracy is directly measurable. A rules tree covers ~20 common faults and breaks on the long tail.
- Gives an honest "you don't need anyone". That answer builds trust and is the guardrail.

**Constraint fit.**
- It uses only what the customer provides plus public information.
- It never books, never messages UC or professionals, and never touches the account. The customer taps the link.
- No discounts, price changes or professional levers; it explains scope, not price.
- It does not depend on a bad experience: a new need arises, and nothing about the last job has to have gone wrong.

**Size (DER, ranged).**
- At full reach, capture of reactive needs ×1.10–1.25 is worth 0.6–1.5 pp of R90 (mid model).
- At a realistic 10–30% need-routing rate, that is about 0.06–0.45 pp of R90. At A009, that is about INR 0.1–1.4 Cr NTV per cohort month.
- That is the ceiling: an MVP at the scale of a fraction of a point. "Most impactful" here means the largest *defensible* move, not a large one.
- The gain is largest for long-cycle anchors. For recent-repeat cells at ×1.25: +1.8–2.3 pp for long-cycle anchors against +1.1 pp for beauty. At ×1.10: +0.7–0.9 pp against +0.4 pp.
- It addresses households, not anchor categories. So the beauty-share contradiction (§7) cuts its upside but does not cap its reach.

**Riskiest assumption: invocation.** The assumption is that customers will open it before calling their usual person. "Local guy" is the incumbent habit (KW, 129 records).
- **Cheap test.** A 3-week diary with 30–50 people who had a UC booking in the last 6 months. Give them the link and the post-job card copy. Each time a real household issue comes up, they log what they did first.
- **Pass:** at least 30% of participants who had an issue opened the agent before contacting anyone.
- **Kill:** under 15%.
- **Second risk: leakage.** Honest triage might send people to a local provider better informed. In one Reddit case, a UC customer refused a repair, called a local technician, and found "only motor gasket needed replacing" (rd_c_nviq1o4). Measure the split between routes. It is acceptable only if route-to-UC beats the no-tool baseline in the pulse survey.

**Runner-up: a cross-category "home due-list" planner.** The customer describes the home (ACs, RO, pets, flat age, city), gets a 90-day due-list and saves the reminders to their own calendar.
- It wins on invocation, because a reminder is push, not pull.
- The model rates its lever about equal: other-category capture ×1.25 = 1.4 pp versus 1.5 pp.
- It lost on three counts:
  1. **AI versus rules.** The core is an interval lookup table; AI adds only the parsing of the home description.
  2. **Over-nudging.** Vendor-grade cycles (category_cycles) are what one *should* do, and they come from sellers. For long-cycle anchors, the only way into 90 days is to pull the booking forward.
  3. **Evidence.** Planned needs are the rarer moment in public talk: 2 of 12 versus 5 of 12 (CS).
- **Scoring.** Criteria and the 1–5 scale were fixed before scoring.

  | Criterion | Triage | Planner |
  |---|---|---|
  | Evidence | 3 | 2 |
  | Modelled lever | 3 | 3 |
  | AI necessity | 5 | 2 |
  | Over-nudge safety | 4 | 2 |
  | Invocation | 2 | 4 |
  | Constraint fit | 5 | 5 |
  | **Equal-weight total** | **22** | **18** |

  - With equal weights, triage wins 22 to 18 (+22%).
  - With each criterion dropped in turn, triage still wins. The narrowest margin is 17 to 16 (+6%), with AI necessity dropped.
  - With invocation weighted ×2, triage wins 24 to 22 (+9%).
  - So the winner never flips, but it wins by under 10% in two re-ranks, and the result leans on the AI-necessity criterion. If the invocation test fails, switch to the planner.
- Precedent only (EXT, no lift data): Thumbtack built seasonal plans and rebooking; Frontdoor built expert video triage then a pro list.

**Rejected: a support and refund recovery assistant**, the coded-sample headline. Recovery is the "bad experience" framing the brief rules out, and redo, warranty and refund bookings don't count toward R90.

## 6. Evidence table

| Claim | Evidence | n / source | Method | Strength |
|---|---|---|---|---|
| UC values repeat users | Repeat-user share of NTV 84.2% (9M FY26), 83% (FY26) | D01, D28 | UCD | High (NTV share, not a customer rate) |
| No 90-day rate is public | No time-to-return figure in any document read | C011, D24 | UCD (absence) | Medium |
| Category expansion is slow early | Retained consumers average about 1.3 super-categories in year 1, about 2.4 in year 2 | D08 (survivors only) | UCD | Medium |
| Beauty inside 90 days; cleaning/pest borderline; others outside | Vendor intervals; Redseer chart | category_cycles, D20 | EXT | Low–medium (vendor-grade) |
| Reactive needs dominate the public voice | 5/12 reactive vs 2/12 planned, core Reddit UC customers; 42% (19–68) | 12 | CS | Low (small n, Reddit skew) |
| UC often absent from need talk | 46% (38–54) of Reddit service-need records name no brand | 135 | TV | Medium (frame-dependent) |
| The local provider is the default rival | "local guy/…" in 129 records, 83 with a UC mention | 20,922 | KW (precision 11/12) | Medium (counts, not rates) |
| Satisfied customers are silent | 4–5★ core UC customers: no driver stated 78% (65–87); rebook unknown 90% (79–96) | 50 | CS | Medium |
| Flagship driver is out of scope | 1–2★ core-only (InstaHelp and redo/refund removed): support/refund 37% (24–52) vs quality 30% (19–45), comparable | 43 | CS | Medium |
| InstaHelp is heavy in the voice | 18% (13–24) of UC-customer records | 180 | CS | Medium |
| Redo/warranty/refund is common | 15% (10–21) of UC-customer records | 180 | CS | Medium |
| Lever size (reactive) | +0.6–1.5 pp at full reach, ×1.10–1.25 | v1.2 model | DER on ASM | Low (assumption-driven) |
| 1 pp of R90 is worth | INR 1.9–3.0 Cr NTV per cohort month | A009 | DER | Low–medium |
| Incumbents build triage and plans | Frontdoor video-expert triage; Thumbtack plans and rebook | press releases | EXT | Low (no lift data) |

Quotes (5, under the cap of 8): rd_c_mmq1gwt, rd_c_ogtovr8, rd_c_owl63hg, rd_c_om4zo6z, rd_c_nviq1o4.

## 7. Where the evidence is weakest or contradicts itself

1. **The flagship finding answers the wrong question.**
   - C016 (support/refund 42% among 1–2★) is drawn from units of which 23% are InstaHelp and 21% are redo, warranty or refund. None of those can sit in R90's anchor or count toward its numerator.
   - Restricted to core customers with no redo or refund, n falls to 43 and support/refund (37%) is comparable with quality (30%), price (28%), delay (19%) and app/billing (19%): all intervals overlap.
   - It is also the forbidden "bad experience" framing: deck context, not root cause.
2. **The engine cannot see the moment of need.**
   - `first_option_stated`, `need_trigger` and `next_will_use` failed on coverage or precision.
   - Satisfied customers state nothing: no driver in 78%, rebook status unknown in 90%.
   - The node that matters most (I2, consideration) therefore has only indirect, frame-dependent support (TV 46% no-brand). Customer interviews cannot validate invocation either, because they recall past need moments rather than observe them.
3. **The metric tree is assumption-only.**
   - Every rate is in ledger A006–A011. The baseline (35–50%) is a ±7 pp judgement, and the dropout reconciliation is circular.
   - Lapse (I5) is missing as a node even though it implies 22–30% of the cohort.
4. **The category mix contradicts itself.**
   - A007 assumes beauty is 35–45% of anchors. Beauty is 3% (1–8) of core coded UC customers (CS, n = 125).
   - Either A007 is off or reviews under-sample salon customers. If A007 is right, R90 headroom sits in the 55–65% long-cycle share; if beauty is smaller, R90 is below 42% and cross-category capture matters more. Both readings favour this MVP's target.
5. **D08 conflicts with the model for new customers.** The model implies ~0.6 other-category bookings a year; D08's survivors add only ~0.3 super-categories in year 1. Not strictly comparable, but the tree probably overstates new customers' cross-category capture.
6. **The tagger run is incomplete.** 1,280 of 2,000 pre-registered records are tagged so far, with no YouTube, and the file was still growing while I read it. Every TV share above is a snapshot with a shifted source mix.
7. **Most keyword patterns were noise.** Off-platform (about 2/12), reminder/forget (1/12), recurring (1/12), same-professional (2/12) and recommendation-ask (5/12) were dropped. The society/WhatsApp pattern was NoBroker-brand hits. The "unaware UC does X" pattern returned 0 hits; that is a regex result, not evidence either way.

**What would change my recommendation.**
- **Invocation diary under 15%:** switch to the planner (push beats pull), with the pull-forward guardrail made binding.
- **UC cohort data shows most non-returners are first-timers:** the target becomes new-customer second-booking, not reactive capture. The tree's 8–14% new share would then be wrong, or their lapse very high.
- **Beauty confirmed at 40% or more of anchors and leaking to at-home beauticians or specialist apps:** move to same-category beauty continuity. Nothing in the corpus supports that yet (beauty is 3% of records).
- **A real time-to-return distribution showing most 90-day returns are same-category:** this falsifies H-tree-1 and weakens the case for cross-category and reactive capture.

Sources (EXT): Frontdoor video chat, https://www.nasdaq.com/press-release/american-home-shield-launches-innovative-video-chat-expert-2025-03-04 ; Thumbtack home care, https://press.thumbtack.com/announcements/thumbtack-debuts-first-ever-home-care-experience-to-partner-with-homeowners-in-the-continuous-care-of-their-largest-asset ; Thumbtack app redesign, https://www.businesswire.com/news/home/20240402253139/en/One-App-for-Your-Home-Introducing-a-New-Thumbtack-for-a-New-Generation-of-Homeowners (all accessed 2026-12-10).
