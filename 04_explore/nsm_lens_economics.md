# North star and input metrics: the disclosures and category-economics lens

Scope: UC's own disclosures (`01_research/uc_disclosures.md`, Dxx), category cycles (`01_research/category_cycles.md`), the teardown inventory, the v1.2 metric tree and its scripts (audited, not adopted), CLAIMS C001–C015, and public external evidence. Engine data, logs and other explore files were not read. Derivations were run in session scratch scripts (`nsm_econ/econ.py`, `nsm_econ/spread.py`), outside the repo.

Labels: **UC** = UC disclosure; **EXT** = external research; **DER** = derived (arithmetic shown); **ASM** = assumption (ranged).

## 1. Recommended north star

**North star: category-standardised 90-day core return rate (R90-std).**

- **Unit:** customers. **Window:** 90 days from the anchor. **Read:** monthly, by anchor-month cohort. Each cohort is final at month + 90 days.
- **Cohort:** the brief's anchor rules. First completed core booking in month M, InstaHelp excluded as an anchor, and each customer counted once.
- **Success:** a later completed *core* booking in any category within 90 days. Redo, warranty and refunded bookings do not count. An InstaHelp-only return is reported as a separate line. It does not count as success in the north star.
- **Standardisation:** compute R90 inside each anchor-category group (beauty, cleaning & pest, AC & appliance, handyman, painting/other). Then weight the groups by a fixed reference mix, the trailing-12-month anchor mix, frozen for the year. Trend comparisons are always same calendar month, year on year.
- **Reported alongside:** raw R90 exactly as the brief defines it (InstaHelp in the numerator). That is the official business metric, and R90-std must move it in the same direction.
- **Measured by UC** from booking tables (anchor, category, status, refund/redo flags). No new instrumentation is needed. The MVP cannot see these tables, so section 4 gives the MVP its own leading metrics.

So the answer is **R90, but not raw R90.** I keep the 90-day return rate as the north star and make three changes, plus one guardrail, so that it stops measuring things the team does not control.

**Why a return rate is the right shape.** UC's growth engine is repeat behaviour: repeat users' share of India core NTV rose from 72.1% (FY22) to 83.1% (FY26) (D02, D28; UC), management expects growth "predominantly from higher transaction frequency, with AOV largely stable" (D10; UC), and retained users add categories (~1.3 → ~2.4, D08; UC, survivors only) and spend 5–8% more a year (D30; UC). The second booking is the gate into that compounding base, and a binary return rate measures crossing it, where a booking count would mostly measure how heavy the heavy users are. It also counts customers, not rupees, which keeps price and AOV (out of bounds here) out of the metric.

**Why not UC's own headline metrics as the team's north star**

UC reports only 12-month, value-weighted lenses (retained NTV share, the 12-month "retained" definition, cohort NTV retention, annual transacting users: D01, D04, D07, D09, D29), and no 90-day figure (C011; UC, absence). Retained NTV share rises when acquisition slows, and cohort NTV retention mixes in price and allows one experiment read a year, so both stay company outcomes that R90-std is *intended* to lead (an untested link, section 6).

**What comparables do (Q3).** No comparable low-frequency home-services marketplace publishes a north star. The closest analogue is Angi: its shareholder letters headline "homeowner repeat rate", but publish only year-on-year growth (about +21–24% in H1 2026), with no definition or window (EXT, search-snippet). Thumbtack's 2022 "what's due" Home Care plans report no repeat outcome. Handy said in 2015 that 80% of bookings came from existing customers, which parallels UC's ~84%. So peers headline repeat rates, but none publishes a window or a way to handle category cycles. The standardisation here fills that gap.

**Why the standardisation is required**

The 90-day window sits inside some category cycles and outside others:
- **Inside:** salon (~20–30 days).
- **Borderline:** pest (quarterly), kitchen cleaning (3–6 months).
- **Outside:** AC (~6 months), sofa (6–12 months), painting (years).

(category_cycles.md; EXT, vendor-grade, weak.) Using the v1.2 tree's own mid inputs, per-anchor-category R90 runs from 26% (painting) to 54% (beauty) (DER from ASM, `econ.py`). Holding behaviour fixed and changing only the anchor mix to a pre-summer, AC-heavy month (AC 35%, beauty 30%; ASM) moves blended R90 from 42.1% to 39.4%. A wedding-season, beauty-heavy month moves it to 44.2%. That is about 2–3 pp each way, and about 5 pp between two peak months, with zero change in customer behaviour (DER). Under low cross-category need rates the spread widens to 17–50% by category (DER). A plausible MVP effect is 1–3 pp (section 2), so raw R90 can hide or fake the whole effect. Direct standardisation removes mix from the trend by construction.

## 2. Input metric tree

```
R90-std (core, standardised)
├─ [context, NOT movable] Need incidence per 90 days (same-category due + other-category planned + reactive)
├─ I1 Recall at need: share of real needs where the customer considers UC first   (movable)
├─ I2 Second-category trial: share of anchors with a completed booking in a category ≠ anchor within 90 days   (movable)
├─ I3 Due-need return: share of customers with a cycle-due need (salon, pest, kitchen) who book within due date ± grace   (partly movable)
├─ I4 Need-to-booking conversion: considered needs that end in a completed core booking within 7 days   (partly movable)
└─ [separate line] InstaHelp adoption within 90 days   (reported, not in north star)
```

| Input | Definition (denominator) | Rough lever size on R90 | Customer-side movable? |
|---|---|---|---|
| Need incidence | Real household needs per customer per 90 days | Largest driver. In the tree, scaling every category's same-category probability by 0.7–1.25 swings R90 by 13 pp, and other-category need rates swing it by ~6 pp each (ASM, tree tornado) | **No.** The product can surface a need that already exists but cannot create one. Trying to raise it is the over-nudge failure mode |
| I1 Recall at need | Needs where UC was considered ÷ needs that arose (survey or diary; in-app proxy: category search within 7 days of a need signal) | Recent-repeater recall 0.65→0.90 moves R90 by 6.1 pp (ASM, tree). Realistic MVP slice: 1–3 pp (ASM) | **Yes:** information, timing and a customer-owned plan |
| I2 Second-category trial | Anchors with a different-category booking in 90 days ÷ anchors | Other-category choice plus rate: 3–6 pp swing (ASM, tree). D08 (1.3→2.4 categories) shows breadth is how survivors grow (UC, survivor-biased) | **Yes:** awareness that UC covers the need, and trust transfer |
| I3 Due-need return | Due customers who book in the window ÷ customers whose real cycle falls due in the 90 days | Same-category choice swing 5.3 pp (ASM, tree). Medical reminder/recall trials: attendance risk ratio ~1.2–1.4 (EXT, Cochrane; weak transfer to discretionary home services, so discount to ~1.05–1.2, ASM) | **Partly:** the reminder of a *real* due date is movable, the cycle length is not |
| I4 Need-to-booking conversion | Completed core bookings ÷ category searches or "considered" needs | Choice plus completion: 3–5 pp (ASM, tree) | **Partly:** trust, fit and effort information are in bounds. Price, slots and professional supply are out |

**Audit of the v1.2 tree, the source of every lever size above.** Its structure is sound (need × recall × choice × completion, plus a negative-binomial outcome). Three of its foundations are weak:

- **Cross-category need rates are unsourced.** About 0.7 other-category needs per 90 days (cross 0.30 + reactive 0.40; ASM) is what makes mix look small. At its own low values the category spread nearly doubles.
- **Same-category probabilities are not observed behaviour.** They come from vendor-recommended cycles, which describe what customers should do.
- **The dropout figure is circular.** The "22–30% dropout" is back-solved from the model's own mid case. The tree also hand-picks α = 1–5, and its 3.1–3.6 orders-per-user calibration mixes consolidated scope (International at 2.6× India frequency, D31) with an assumed order value (C008, C012).

**Use of the tree here:** its sensitivities rank where evidence matters, and its levels are not baselines. The lever ranking (need incidence ≫ recall ≈ other-category ≈ due-return > conversion) is robust to these issues. The absolute pp values are not.

## 3. Guardrails and counter-metrics

1. **Pull-forward ratio (the over-nudging guardrail).** R90 can rise with no new value. Take a customer on a 100–180-day cycle. A nudge pulls the next booking to day 85, R90 flips from 0 to 1, and bookings in 365 days stay the same (DER, toy model in `econ.py`). For every experiment, keep a holdout, then measure:
   - **Pull-forward ratio** = incremental core bookings in 365 days ÷ incremental core bookings in 90 days, treatment vs holdout. Under 0.5 means mostly timing shift, and the lift should be treated as not real (threshold is ASM).
   - **Cycle-compression index:** share of same-category repeats that land earlier than 0.7× (ASM threshold) the customer's own previous interval (or the category median), treatment vs holdout.
2. **"Not needed" rate.** Of needs the MVP surfaces, the share the customer marks "not needed / not now". Paired with it: the cancellation rate within 24 h of a nudge-attributed booking. These are leading over-nudge signals the MVP can see.
3. **Quality.** Rating of nudge-attributed bookings vs the 4.79 average (D21; UC), plus their redo, warranty and refund rate (excluded from the metric, but a rise means the wrong job was booked).
4. **Attention cost and no upsell.** Notification opt-out, mute and uninstall rates; order value per core booking flat (UC expects AOV "largely stable", D10).
5. **Segment honesty.** New-customer R90-std on its own line, so gains cannot come only from heavy repeaters (~76% of the cohort vs 8–14% new in the tree; ASM/DER).
6. **InstaHelp substitution.** InstaHelp-only returns reported separately: an InstaHelp order is worth INR 92–172 vs ~INR 1,250–1,450 for core (D13, D15; UC), so a core-to-InstaHelp swap is not a win.

## 4. Leading metrics a customer-side, no-money MVP could move in weeks

The MVP cannot read UC accounts, so its leading metrics must be observable inside the MVP:

- **L1 Confirmed next-need plan rate:** share of MVP sessions that end with the customer saving at least one dated upcoming need they confirmed as real, with at least one outside the anchor category. It feeds I1, I2 and I3. It is read daily, and its counter is guardrail 2 (the "not needed" share of suggestions).
- **L2 Return-at-need rate:** share of users who come back to the tool unprompted within 30 days with a new need, or who report at a 30-day check-in that they considered or booked UC for their next need. The self-reported part must be labelled as self-report. It is the closest observable proxy for I1.

**MVP time to signal:** L1 is visible inside one test session. L2 needs about 30 days. Only UC could confirm the link to R90-std, by joining MVP users to bookings under a holdout. Until then, L1 and L2 are leading hypotheses, not proven drivers.

## 5. Evidence table

| Claim | Evidence | Source | Strength |
|---|---|---|---|
| UC's growth is repeat- and frequency-led | Retained NTV share 72.1%→83.1% FY22–FY26; growth "predominantly from higher transaction frequency" with AOV stable; spend per retained user +5–8% | D02, D28, D10, D30 (UC) | Strong (primary), but NTV-weighted |
| UC measures retention on 12-month windows | "Retained" = repeat within 12 months; ATU trailing 12 months; TTM and fiscal cohort NTV retention | D04, D09, D07, D29 (UC) | Strong |
| UC discloses no 90-day or time-to-return figure | Absent in every document read; "too early to quantify" Instant's effect on time to return | C011, D24 (UC) | Medium (absence; some documents unread) |
| Breadth grows with tenure | 1.3→2.4→3.0 lifetime super-categories, retained consumers | D08 (UC) | Medium (survivors only) |
| 90-day window cuts across cycles | Salon ~20–30 d inside; pest and kitchen borderline; AC, sofa, purifier, painting outside | category_cycles.md (EXT) | Weak (vendor blogs, partly non-India, dated) |
| Mix alone moves raw R90 by ~2–3 pp each way (~5 pp between peak months) | Per-category R90 26–54%; seasonal mixes 39.4% vs 44.2% | `econ.py` on tree mid (DER from ASM) | Weak–medium (direction robust, size assumed) |
| A 365-day booking count is *more* mix-sensitive than R90 | Max/min across anchor categories (excl. painting): R90 1.9–2.6×, R180 1.6–2.1×, R365 1.3–1.6×, 365-day count 2.6–4.2× | `spread.py` (DER from ASM). R365's low ratio is partly a ceiling effect (beauty reaches 89–92% with no dropout), which also makes R365 less sensitive to interventions | Medium (ordering holds in all four runs) |
| A 12-month user return rate would sit near its ceiling | India ATU 8.6M (+22.4% YoY → 7.03M a year earlier); new users ~2.5–3.0M in the trailing year (0.76M in the quarter, +28% YoY); returning ÷ prior ATU ≈ 80–87% | D11 (UC) + DER | Low (period and scope of the new-user figure are inferred; reactivated lapsed users inflate it) |
| A peer home-services marketplace headlines repeat rate | Angi shareholder letters report "homeowner repeat rate" year-on-year growth (~+10% Q4 2025, +24% Q1 2026, +21% Q2 2026). The definition is not found. It is a headline KPI, not a stated north star | ir.angi.com letters (403 to fetch; search-snippet only), e.g. https://ir.angi.com/static-files/af4b2655-6627-482c-9f63-2e8a0fe5d5b0 | Weak–medium |
| Low-frequency home services live on existing customers | Handy: "80% of bookings come from existing customers" (2015) | https://fortune.com/2015/11/02/handy-50-million | Weak (dated, single quote) |
| Peers try "know what's due" products, but outcomes are unpublished | Thumbtack Home Care (May 2022): seasonal, location-specific maintenance plans. No repeat outcome reported | https://press.thumbtack.com/announcements/thumbtack-debuts-first-ever-home-care-experience-to-partner-with-homeowners-in-the-continuous-care-of-their-largest-asset | Weak (no outcome) |
| Reminders of real due dates raise attendance | Patient reminder/recall: risk ratio ~1.2–1.4 for immunisation; TB clinic 66% vs 50% | https://www.cochrane.org/CD003941/PUBHLTH_patient-reminder-and-recall-interventions-improve-immunization-rates ; https://www.cochrane.org/evidence/CD006594_reminder-systems-improve-patient-attendance-tuberculosis-clinics | Strong in its domain, weak transfer |
| A north star should express customer value, be influenceable and lead revenue. In non-contractual settings churn is latent, so dropout must be modelled, which makes the tree's no-dropout baseline an upper bound | Practitioner criteria, including "represents the value users get"; "buy till you die" model family (BG/NBD, BG/BB) | https://www.amplitude.com/blog/good-bad-north-star-metric ; https://en.wikipedia.org/wiki/Buy_Till_you_Die | Medium (practitioner) / strong (academic) |

## 6. What would change the recommendation, and the strongest counter-argument

**Evidence that would change the pick:**

- **R90 fails to predict the 12-month outcome.** If, across UC's anchor cohorts, R90-std correlates weakly with 365-day core bookings or with 12-month cohort NTV retention (D07/D29 style), the 90-day read is not leading anything. The north star should then move to **R180-std**. A 180-day window covers 6-month cycles (AC, deep clean) and is less mix-sensitive (1.6–2.1×, DER), at the cost of half as many read cycles per year.
- **Real category spread is small.** If R90 differs by less than ~5 pp (ASM threshold) across anchor categories, standardisation adds complexity for little gain, and raw R90 is fine.
- **InstaHelp makes up a large share of raw R90.** If InstaHelp-only returns exceed ~20% of raw-R90 successes (ASM threshold), the official metric is being driven by a different-cadence product. Decks must then lead with the core version.
- **Experiments show pull-forward.** If pull-forward ratios come in under 0.5, R90 is unsafe as a target. The north star should then be a 365-day measure with R90 only as a diagnostic.

**Strongest counter-argument:** UC's business compounds on *frequency* and NTV, which a binary 90-day rate under-weights. That pattern shows in three places:
- International users transact 2.6× as often as India users (D31).
- Retained users' spend keeps rising (D30).
- Management names frequency as the growth source (D10).

A return rate gives the same credit to a household that books once more as to one that becomes a monthly multi-category user. A 90-day window also calls a loyal AC customer who returns at month 6 a failure.

**My answer:** a booking count is the most mix-sensitive candidate (2.6–4.2× spread vs 1.9–2.6× for R90, DER), and it rewards exactly the upsell and over-nudging the brief forbids. After standardisation, AC anchors are judged only against AC anchors, and for them R90 asks whether UC captured the household's *next different need*. Breadth is how survivors grow (D08), so that is the right question for a consumer-growth team. Frequency stays in view as the 365-day pull-forward guardrail and as UC's company-level outcome, not as the team's north star.

**Confidence: medium.** The direction is well supported (UC's frequency and breadth disclosures, the cycle mismatch, the ordering of mix-sensitivity). The magnitudes rest on assumption-grade cycles and an unvalidated tree. The link from R90 to 12-month value is the main untested assumption, and only UC data can settle it.
