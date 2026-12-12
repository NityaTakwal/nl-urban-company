# Metric tree v1.1 (pre-discovery, revised after review r1)

Supersedes `metric_tree_v1.md` (kept for the thinking record). Changes respond to `review_metric_tree_r1.md`; the resolution table is in §8. Numbers reproduce with:

```
.venv/bin/python 02_metric/tree_model.py        # node model, scenarios, tornado
.venv/bin/python 02_metric/baseline_model.py    # frequency reconciliation (NBD)
```

UC facts cite `01_research/uc_disclosures.md` (Dxx) and `CLAIMS.md`; they are pending the Phase 1 fact-check. Every other number is ASSUMPTION (ranged) or DERIVED (arithmetic shown).

## 0. Definition and cohort rules

**R90 = anchor-cohort customers with ≥1 qualifying later booking within 90 days of the anchor ÷ anchor-cohort customers.** One denominator: customers in the anchor cohort.

- **Cohort month (placeholder for sizing): July 2026**, the first month of the latest disclosed quarter (Q2 FY27, D11–D12). Its 90-day window covers monsoon pest/leak season and the run-up to Diwali, so seasonal triggers are inside it. The experiment design (Phase 10) may pick another month and must restate this.
- **Anchor:** the customer's first *completed* booking in the month, in a core category. A redo or warranty visit is not an anchor. A booking that ends in a refund is not treated as completed; the customer's next completed core booking that month becomes the anchor, if any. If the first completed booking of the month is InstaHelp, the customer is not in the cohort (the brief excludes InstaHelp; we read this as anchor-side).
- **Success:** any later completed booking in any category within 90 days, including later that same month. Redo, warranty and refunded bookings don't count.
- **InstaHelp in the numerator.** The brief says a later booking counts "in any category"; the InstaHelp exclusion sentence sits with the cohort definition. Default reading: InstaHelp counts in the numerator. Because the reading is ambiguous and a solution that just pushes InstaHelp could look like gaming, every baseline and sizing is shown **both ways**.
- **Measurement lag:** a cohort's R90 and refund status are final only after month + 90 days (~4 months).

### Who is in the cohort
"First completed booking **in that month**" is not "first ever". We considered the first-ever reading and rejected it: Appendix A says "Every customer whose first completed booking in that month…", which qualifies "first" by the month. To confirm with the brief owner if possible; logged in PM_LOG.

Sub-cohorts (our own terms; note UC's "existing consumer" means first service more than 12 months ago, D04 — a different axis):

| Sub-cohort | Meaning | Share of cohort (lo–mid–hi) | Basis |
|---|---|---|---|
| New | first booking ever on UC | 8–12–18% | ASSUMPTION A004, from C005: ~0.25M first-time users/month (Q2 FY27), minus an assumed 15–35% who enter via InstaHelp (D15: ~45% in co-located micro-markets) and so are not core anchors; ÷ monthly cohort below |
| Recent repeat | previous booking within 12 months | 65–75–82% | ASSUMPTION A004 |
| Lapsed returning | previous booking more than 12 months ago | 5–13–20% | ASSUMPTION A004 |

Monthly cohort size (DERIVED + ASSUMPTION A005): Q2 FY27 core NTV INR 963 Cr (D12) ÷ order value INR 1,250–1,450 (range around disclosed consolidated net order values 1,278–1,336, D13) = 6.6–7.7M orders/quarter = 2.2–2.6M/month; ÷ 1.2–1.5 orders per unique customer in a month = **~1.5–2.1M customers per monthly cohort**. Which sub-cohort an opportunity acts on must be stated in its sizing.

## 1. Formulation

N1 in v1 was a per-customer probability multiplied by per-need conversion rates, which mixes denominators and understates R90 (review R1-01). v1.1 uses rates:

```
For a customer in sub-cohort g:
  m_g  = Σ_k  λ_{g,k} × q_{g,k}                       expected qualifying bookings in 90 days
  λ_{g,k} = needs of type k per 90 days                (denominator: customer-90-days)
  q_{g,k} = recall_g × choice_k × completion           (denominator: needs)
  R90_g = 1 − (1 + m_g/α)^(−α)                         negative binomial, α = 2 (residual heterogeneity)
R90 = Σ_g share_g × R90_g
```

Need types k: same-category (cycle-driven), cross-category planned, reactive (breakage, pests, leaks, guests/occasions), InstaHelp.

## 2. The tree with numbers (mid case; ranges in §3)

```
R90 blended 42.7%  (39.4% without InstaHelp in numerator)                  [A006]
├── New (12%)            m 0.39 → R90 30.1%  (27.4%)
├── Recent repeat (75%)  m 0.73 → R90 46.5%  (43.1%)
└── Lapsed returning (13%) m 0.43 → R90 32.3%  (29.5%)
    each sub-cohort: m = Σ_k  λ_k × recall × choice_k × completion
    ├── λ same-category   0.61/90d (from category mix × cycle table, §4)
    ├── λ cross-planned   0.30/90d
    ├── λ reactive        0.40/90d
    ├── λ InstaHelp       0.15/90d (only where available)
    ├── recall            new 0.50 / recent 0.78 / lapsed 0.55
    ├── choice            same-cat 0.70 / cross 0.55 / reactive 0.45 / InstaHelp 0.65
    └── completion        0.90
    need rates × multiplier: new 1.0 / recent 1.2 / lapsed 1.0
```

## 3. Node table

| Node | lo–mid–hi | Type | Customer-side influence | What the corpus can show | What only research/experiment can bound | Category | City | Household type | Acquisition channel |
|---|---|---|---|---|---|---|---|---|---|
| Sub-cohort shares | see §0 | A004 | No (mix) | Signals of tenure in posts ("first time", "been using for years") | Shares | — | — | — | Channel may differ by tenure (unknown) |
| λ same-category | 0.40–0.61–0.86 /90d | DERIVED from A007 | **Partly**: can surface a real cycle-due need; can't create one | Which categories customers describe as recurring | Actual cycles vs recommended | The main driver (§4) | Metro vs tier 2 unknown | Kids/pets raise cleaning/pest; working women raise salon (D20, direction only) | Unknown |
| λ cross-category planned | 0.15–0.30–0.50 /90d | A006 | **Yes**: awareness of other categories at the moment a need is noticed | Second-job category in returner stories | Rate | Long-cycle anchors depend on it | Unknown | Larger homes, owners > renters (hypothesis) | Unknown |
| λ reactive | 0.20–0.40–0.60 /90d | A006 | **Partly**: can't cause breakage; can shape where they turn | Trigger descriptions, "who do I call" posts | Rate | Handyman, appliance, pest | Monsoon cities (hypothesis) | Older homes, elderly parents (hypothesis) | Unknown |
| λ InstaHelp | 0.00–0.15–0.40 /90d | A006 | Partly (availability is supply-side, by micro-market) | Mentions of instant/quick help | Rate | — | Only where InstaHelp runs (D15) | Busy nuclear households (hypothesis) | ~45% of new users in co-located micro-markets (D15) |
| recall | new 0.35–0.65; recent 0.65–0.90; lapsed 0.40–0.70 | A006 | **Yes** | Needs described with/without naming UC (direction and wording, not a rate: selection bias) | Rate | Low for rarely-used categories (hypothesis) | Unknown | Joint families defer to helper/elders (hypothesis) | Referral-acquired may recall better (hypothesis) |
| choice | same 0.55–0.85; cross 0.40–0.70; reactive 0.30–0.60; IH 0.50–0.80 | A006 | **Partly**: price/pro levers out of bounds; trust, fit, effort, timing in bounds | Alternatives named and reasons given | Rate | Handyman faces cheap local pros; salon faces specialist apps | Society vendor ecosystems in large gated complexes | Domestic help substitutes cleaning | Unknown |
| completion | 0.85–0.90–0.95 | A006 | Mostly no (ops) | Cancellation/no-show mentions (exclude redo/warranty/refund) | Rate | — | Supply density by city | — | — |

The corpus can show themes, relative mix and wording; it cannot estimate rates, because public posts over-represent bad experiences and silent non-returners leave no trace (brief, Part 1). Rates stay labelled assumptions until research or an experiment bounds them.

## 4. Category mix and cycles (A007)

UC does not disclose a category NTV or order mix (uc_disclosures.md gaps). Cycles are vendor-recommended intervals, mostly search-snippet grade and partly non-India (category_cycles.md), i.e. how often one *should* service, not observed rebooking; ranges are widened for that gap.

| Anchor category group | Share of core anchors (lo–mid–hi) | Recommended cycle (source grade) | P(same-category need in 90 days) lo–mid–hi | vs 90 days |
|---|---|---|---|---|
| Beauty & wellness (women's salon, men's grooming, spa) | 35–40–45% | ~20 days facial/waxing (India, 2015-16); 4–6 weeks haircut (non-India) | 60–75–90% | inside |
| Cleaning & pest control | 25–30–35% | Deep clean 3–6 months; kitchen 3–6 months; pest quarterly | 20–35–50% | borderline |
| AC & appliance repair | 15–18–25% | AC twice a year (pre/post summer); appliances reactive | 5–15–30% | outside, seasonal |
| Electrician, plumber, carpenter | 8–10–15% | No cycle; reactive (unsourced) | 15–25–40% | reactive |
| Painting & other | 1–2–4% | 4–10 years | 0–2–5% | outside |

Category-weighted same-category need rate: 0.40 / 0.61 / 0.86 needs per 90 days (lo/mid/hi). For long-cycle anchors (AC, painting, most cleaning) a 90-day return mostly needs a cross-category or reactive need **and** UC to be recalled and chosen.

## 5. Reconciliation with disclosed frequency (review R1-04)

`baseline_model.py`: if each customer's booking rate is gamma-distributed (shape 0.3–1.0) and calibrated so orders per annual transacting user = 3.1–3.6 (C008 corrected, C012), then:
- a **month-active cohort** has R90 = **54–60%** (it is size-biased toward frequent bookers: heavy users are more likely to book in any given month);
- a customer drawn from the population without that bias (closest to a new customer) has R90 = **18–39%**.

The model has no dropout (customers who stop for good), so both are upper references. The mid case of the node model (42.7% blended; recent repeat 46.5%, i.e. m = 0.73 ≈ 2.9 bookings/year) sits below the size-biased reference and implies a frequency close to the disclosed 3.1–3.6 orders per user. **v1's working baseline (25–40%) was too low**: it ignored size bias.

**Working baseline A008: blended R90 35–50% (mid ~43%); new customers 20–35%.** Scenario band from the node model: 15% (all inputs low) to 73% (all high) — a band, not a confidence interval, since inputs won't all sit at an extreme together.

## 6. Sensitivity (tornado, one input low→high, others at mid)

| Input | Blended R90 | Swing |
|---|---|---|
| Same-category need rate (category mix × cycles) | 37.8% → 47.8% | 10.0 pp |
| InstaHelp need rate | 39.4% → 47.4% | 8.0 pp |
| Recent-repeat need multiplier | 38.8% → 46.0% | 7.2 pp |
| **Recent-repeat recall at moment of need** | 38.8% → 45.8% | 7.0 pp |
| Cross-category planned need rate | 40.0% → 46.0% | 6.0 pp |
| Same-category choice | 39.6% → 45.4% | 5.8 pp |
| Reactive need rate | 39.7% → 45.4% | 5.7 pp |
| Reactive choice | 40.7% → 44.5% | 3.8 pp |

The top two inputs are mostly not customer-side levers (category mix; InstaHelp supply). Among customer-side inputs, **recall of recent repeaters at the moment of need** and **cross-category/reactive needs** carry the most weight. This is model sensitivity under assumptions, not a finding; it tells the discovery engine where evidence matters most.

## 7. Hypotheses for the codebook to test (not the starting hypotheses)

- **H-tree-1 (cycle mismatch):** for long-cycle anchors, 90-day returners mostly come back for a different category or a reactive need. Corpus: second-job category in returner stories.
- **H-tree-2 (recall at the moment of need):** customers who were satisfied still don't think of UC when a different or reactive need arises. Corpus: need posts by prior UC users, and what they turned to first.
- **H-tree-3 (cohort mix):** new customers are ~8–18% of the cohort (A004), so a new-user-only fix is capped.
- **Ordering of R90 by sub-cohort** (recent repeat > lapsed ≈ new) is itself a hypothesis.

Money translation (DERIVED, carries A005): 1 pp of R90 on a 1.5–2.1M cohort = 15–21k extra customers returning per cohort month. At INR 1,250–1,450 per core booking that is **INR 1.9–3.0 Cr NTV**, or **INR 0.65–1.0 Cr revenue** at the FY26 ~34% revenue/NTV ratio (D14, derived), per cohort month, counting one booking per returning customer. A returning customer whose next booking is InstaHelp is worth far less per order (net order value INR 92–172, D15); sizing must price the marginal booking by its likely category.

Notes on evidence used: D08 (lifetime super-categories ~1.3 in year 1 → ~2.4 in year 2) is for retained consumers only (survivors) and super-categories, not categories; cited for direction only. The absence of a disclosed 90-day rate rests on the digest's gaps section; the Q4 FY26 and Q1 FY27 letters and the FY26 annual report are not yet read (C011).

## 8. Review r1 resolutions

| Finding | Severity | Resolution |
|---|---|---|
| R1-01 funnel mixes denominators | high | Fixed: rate formulation, NB per sub-cohort (§1) |
| R1-02 no category numbers; "~0" contradicts cycles | high | Fixed: category table with shares and ranged probabilities; deep clean now 20–50% borderline group (§4) |
| R1-03 no InstaHelp node | high | Fixed: λ InstaHelp node; every baseline shown with and without InstaHelp in numerator; gaming risk noted (§0) |
| R1-04 baseline not reconciled with frequency | high | Fixed: NBD reconciliation; size bias dominates; baseline raised to 35–50% (§5) |
| R1-05 per-sub-cohort nodes missing; A001 not derivable | high | Fixed: nodes per sub-cohort, blended = weighted sum, script reproduces A008 (§2) |
| R1-06 wrong ATC denominator | med | Fixed: C008/C009 corrected to FY25 6.78M → 3.61 orders/user, 58.9% |
| R1-07 cohort size mixes periods; AOV unsupported | med | Fixed: one period (Q2 FY27), AOV range 1,250–1,450, orders→customers ratio stated, InstaHelp entrants removed from new (§0) |
| R1-08 alternative reading; term collision; same-month booking | med | Fixed: reading argued and rejected; sub-cohorts renamed and mapped to UC's term; same-month booking counts (§0); ordering labelled hypothesis (§7) |
| R1-09 corpus can't measure rates | med | Fixed: measurement split into corpus-can-show vs research-bounds; tornado added (§3, §6) |
| R1-10 N1 sub-nodes overlap, no numbers | med | Fixed: need types are rates with ranges; reactive same-category needs counted in same-category only (assumption, noted) |
| R1-11 anchor eligibility, censoring | med | Fixed (§0) |
| R1-12 cycles are recommended, not behavioural | low | Fixed: grade carried, ranges widened (§4) |
| R1-13 D08 survivor/granularity | low | Fixed: direction-only note (§7) |
| R1-14 compounded endpoints | low | Fixed: called a scenario band; second leg is the frequency reconciliation (§5) |
| R1-15 marginal booking value | low | Fixed: NTV and revenue shown; InstaHelp value noted (§7) |
| R1-16 absence claim mis-cited | low | Fixed: cites gaps section and unread documents (§7, C011) |
| R1-17 variation columns incomplete | low | Fixed: all four dimensions per node, unknowns marked (§3) |
