# Metric tree v1.2 (pre-discovery, after review round 2)

Supersedes v1.1 and v1, both kept as the thinking record. v1.2 responds to `review_metric_tree_r1_verify.md`; resolutions are in §8. Reproduce every number with:

```
.venv/bin/python 02_metric/tree_model.py        # node model, scenarios, per-category, tornado
.venv/bin/python 02_metric/baseline_model.py    # frequency reconciliation (NBD)
```

UC facts cite `01_research/uc_disclosures.md` (Dxx) and `CLAIMS.md`. Every other number is ASSUMPTION (ranged, ledger A-row) or DERIVED (arithmetic shown).

## 0. Definition, cohort rules and interpretations

**R90 = anchor-cohort customers with ≥1 qualifying later booking within 90 days of the anchor ÷ anchor-cohort customers.**

- **Core categories (our interpretation):** UC's India consumer services other than InstaHelp. Grouped as beauty & wellness (women's salon, men's grooming, spa/massage), cleaning & pest control, AC & appliance repair (incl. water-purifier service), electrician/plumber/carpenter, painting & other home improvement. Native product purchases are product sales, not services, so they are not anchors.
- **Cohort month (placeholder): July 2026**, the first month of the latest disclosed quarter (Q2 FY27, D11–D12). Its window covers monsoon pest/leak season and the run-up to Diwali.
- **Anchor:** first *completed* core booking in the month. A redo or warranty visit is never an anchor. *Interpretation, not in the brief:* a booking that ends in a refund is treated as not completed, so the customer's next completed core booking that month becomes the anchor. Bias direction: this slightly raises R90 versus counting refunded anchors (those customers are likelier to leave).
- **Success:** any later completed booking in any category within 90 days, including later the same month. Redo, warranty and refunded bookings don't count.
- **InstaHelp:** excluded as an anchor. Default reading: it counts in the numerator ("any later booking, in any category"). Every number is shown both ways.
- **Cohort reading:** "first completed booking in that month" includes customers who booked before. The first-ever reading was considered and rejected on the wording. Both this reading and the InstaHelp reading are logged in PM_LOG as interpretations to state in the deck.
- **Measurement lag:** a cohort's R90 is final only at month + 90 days.

### Sub-cohorts (our terms; UC's "existing consumer" means first service more than 12 months ago, D04)

| Sub-cohort | Meaning | Share lo–mid–hi | Basis |
|---|---|---|---|
| New | first booking ever on UC | 8–11–14% | DERIVED range: ~0.25M first-time users/month (C005) × (1 − 15–35% InstaHelp entrants, D15) ÷ 1.5–2.1M cohort (A005) = 8–14% |
| Recent repeat | previous booking within 12 months | 68–76–84% | ASSUMPTION A004 (residual) |
| Lapsed returning | previous booking more than 12 months ago | 5–13–20% | ASSUMPTION A004 |

Monthly cohort (A005): Q2 FY27 core NTV INR 963 Cr (D12) ÷ INR 1,250–1,450 per order (D13 range) ÷ 3 months ÷ 1.2–1.5 orders per customer-month ≈ **1.5–2.1M customers**.

## 1. Formulation

```
For a customer in sub-cohort g with anchor category c:
  m_{g,c}   = λ_same,c × q_same + mult_g × (λ_cross × q_cross + λ_reactive × q_reactive)
  λ_same,c  = −ln(1 − p_c)                      p_c = P(same-category need within 90 days)
  q_k       = recall_g × choice_k × completion
  R_core    = 1 − (1 + m/α)^(−α)                 negative binomial; α = A010
  R90_{g,c} = 1 − (1 − R_core) × (1 − p_IH)      InstaHelp as a separate adoption path
  p_IH      = availability × adoption-in-90-days (0 when InstaHelp is not in the numerator)
Blended R90 = Σ share_g × share_c × R90_{g,c}
```

- Denominators: λ per customer-90-days; q per need; R per customer.
- p→λ is converted **per category before averaging** (the conversion is convex, so averaging first understates the rate).
- **Reactive needs are needs outside the anchor category.** A reactive need inside the anchor category (a second plumbing job) is inside p_c. No overlap.
- **Need multiplier** (A006) applies only to cross-category and reactive needs: recent repeaters are a size-biased group, likelier to be households that outsource many jobs. The same-category cycle is a property of the service, not of tenure, so it is not multiplied.
- **InstaHelp is an adoption path, not a need stream:** one adoption is enough to count, and adopters book often (retained InstaHelp users ~2.5 orders/month, D32).

## 2. The tree, mid case

```
R90 blended 42.1%   (38.8% without InstaHelp in numerator)                [A008]
├── New (11%)               32.7%  (28.9%)
├── Recent repeat (76%)     44.8%  (41.6%)
└── Lapsed returning (13%)  34.7%  (31.0%)
    per cell: m = λ_same,c × q_same + mult × (λ_cross × q_cross + λ_reactive × q_reactive)
    ├── p_same by category  beauty 0.75 | cleaning/pest 0.35 | AC/appliance 0.15 | handyman 0.25 | painting 0.02
    ├── λ cross-planned     0.30 / 90d      ├── λ reactive  0.40 / 90d
    ├── recall              new 0.50 | recent 0.78 | lapsed 0.55
    ├── choice              same 0.70 | cross 0.55 | reactive 0.45
    ├── completion          0.90            ├── need multiplier  new 1.0 | recent 1.2 | lapsed 1.0
    └── InstaHelp path      availability 0.45 × adoption 0.12 = 5.4%
```

**By anchor category (mid, with InstaHelp):**

| Anchor category | Recent repeat | New |
|---|---|---|
| Beauty & wellness | 57.2% | 43.7% |
| Cleaning & pest | 39.6% | 27.9% |
| AC & appliance | 32.7% | 22.3% |
| Electrician / plumber / carpenter | 36.0% | 25.0% |
| Painting & other | 28.5% | 19.0% |

The model's message: for long-cycle anchors, most of R90 comes from cross-category and reactive needs, not from the anchor service recurring.

## 3. Node table

| Node | lo–mid–hi | Ledger | Customer-side influence | Corpus can show | Only research/experiment can bound | Category | City | Household type | Acquisition channel |
|---|---|---|---|---|---|---|---|---|---|
| Sub-cohort shares | §0 | A004 | No (mix) | Tenure signals in posts | Shares | — | — | — | Unknown |
| p_same by category | §4 | A007 | **Partly**: can surface a real cycle-due need; can't create one | Which services customers call recurring | Actual vs recommended cycles | Main driver | Unknown | Kids/pets → cleaning/pest; working women → salon (D20, direction) | Unknown |
| λ cross-category planned | 0.15–0.30–0.50 | A006 | **Yes**: knowing UC does it when the need is noticed | Second-job category in returner stories | Rate | Key for long-cycle anchors | Unknown | Owners > renters (hypothesis) | Unknown |
| λ reactive (other category) | 0.20–0.40–0.60 | A006 | **Partly**: can't cause breakage; can shape where they turn | Triggers; "who do I call" posts | Rate | Handyman, appliance, pest | Monsoon cities (hypothesis) | Older homes, elderly parents (hypothesis) | Unknown |
| Need multiplier | new 0.8–1.2; recent 1.0–1.2–1.4; lapsed 0.8–1.2 | A006 | No (who the customer is) | Households describing many outsourced jobs | Value | — | — | Dual-income, larger homes (hypothesis) | — |
| recall | new 0.35–0.65; recent 0.65–0.90; lapsed 0.40–0.70 | A006 | **Yes** | Needs described with/without naming UC (wording, not a rate) | Rate | Lower for categories they haven't used (hypothesis) | Unknown | Joint families defer to helper/elders (hypothesis) | Referral-acquired may recall better (hypothesis) |
| choice | same 0.55–0.85; cross 0.40–0.70; reactive 0.30–0.60 | A006 | **Partly**: price/pro levers out; trust, fit, effort, timing in | Alternatives named, reasons | Rate | Handyman vs local pros; salon vs specialist apps | Society vendor ecosystems | Domestic help substitutes cleaning | Unknown |
| completion | 0.85–0.90–0.95 | A006 | Mostly no (ops) | Cancellation/no-show mentions (exclude redo/warranty/refund) | Rate | — | Supply density | — | — |
| InstaHelp availability × adoption (uncalibrated: no public adoption rate among core customers) | 0.25–0.45–0.65 × 0.05–0.12–0.25 | A011 | Partly (availability is supply-side) | Mentions of instant help | Rates | — | Only where it runs (D15) | Busy nuclear households (hypothesis) | ~45% of new users in co-located micro-markets enter via InstaHelp (D15) |
| α (heterogeneity within a cell) | 1–2–5 | A010 | No (model) | — | Calibrate from research/cohort data | — | — | — | — |

The corpus can show themes, mix and wording, not rates: public posts over-represent bad experiences and silent non-returners leave no trace (brief, Part 1).

## 4. Category mix and cycles (A007)

UC discloses no category mix (uc_disclosures.md gaps). Cycles are vendor-recommended intervals, mostly search-snippet grade and partly non-India (category_cycles.md), i.e. what one *should* do; ranges are widened for the gap to actual behaviour. The column is a probability p_c; the model converts it to a rate per category with λ = −ln(1 − p_c).

| Anchor category group | Share lo–mid–hi | Recommended cycle (grade) | p_same lo–mid–hi | vs 90 days |
|---|---|---|---|---|
| Beauty & wellness | 35–40–45% | ~20 days facial/waxing (India 2015-16); ~30 days men's (India, pending verify) | 60–75–90% | inside |
| Cleaning & pest | 25–30–35% | Deep clean 3–6 months; kitchen 3–6 months; pest quarterly | 20–35–50% | borderline |
| AC & appliance | 15–18–25% | AC twice a year; appliances reactive | 5–15–30% | outside, seasonal |
| Electrician / plumber / carpenter | 8–10–15% | No cycle; reactive (unsourced) | 15–25–40% | reactive |
| Painting & other | 1–2–4% | 3–10 years | 0–2–5% | outside |

Scenario shares don't sum to 100% at low/high (84% / 124%); the model renormalises them. The tornado varies the mix on its own with two explicit mixes (long-cycle-heavy and beauty-heavy).

## 5. Baseline and reconciliation with disclosed frequency

- `baseline_model.py` (C013): a gamma-Poisson model calibrated to 3.1–3.6 orders per annual transacting user gives R90 **54–60%** for a month-active cohort (size-biased toward frequent bookers) and 18–39% for an unbiased draw. It has no dropout, so these are upper references.
- **Dropout needed to reconcile:** the node model's mid (42.1%) equals the month-cohort reference if 22–30% of the cohort is effectively lapsing (won't book again within 90 days whatever their need rate): 1 − 42.1/54 = 22%; 1 − 42.1/60 = 30%. That is plausible for a cohort that includes first-timers and lapsed returners, and it is what research should probe.
- **Working baseline A008: blended R90 35–50%** (rule: node-model mid 42% ± 7 pp; the ±7 pp is a judgement width, not a computed interval). The frequency reference does **not** independently confirm it: the 22–30% dropout is back-solved from the node-model mid, so it is a testable implication (research should find roughly a quarter of the cohort effectively lapsing), not evidence. The only independent leg is the upper reference (54–60%) that the baseline must stay below. New customers **20–35%**. Without InstaHelp in the numerator, subtract about 3 pp.
- Scenario band (all inputs low / all high): 16.6% to 75.4%. A band, not a confidence interval.
- **v1 was wrong:** it put the baseline at 25–40% because it ignored size bias (logged).

## 6. Sensitivity (tornado: one input low→high, others at mid)

| Input | Blended R90 | Swing |
|---|---|---|
| p_same, all categories ×0.7 / ×1.25 (A007) | 36.3% → 49.4% | 13.1 pp |
| Cross-category planned need rate | 39.3% → 45.7% | 6.4 pp |
| **Recent-repeat recall at the moment of need** | 38.8% → 44.9% | 6.1 pp |
| Reactive need rate | 39.0% → 45.1% | 6.1 pp |
| InstaHelp adoption | 40.2% → 45.7% | 5.5 pp |
| Same-category choice | 39.4% → 44.7% | 5.3 pp |
| α (1 → 5) (A010) | 39.1% → 44.4% | 5.2 pp |
| Reactive choice | 40.1% → 44.1% | 4.0 pp |
| Recent-repeat need multiplier | 40.5% → 43.7% | 3.2 pp |
| Cross-category choice | 40.6% → 43.6% | 3.0 pp |

Category mix varied alone moves R90 only 41.0% → 43.2%. α = 0.5 (the population-level dispersion in baseline_model) would give 34.7%; we use 1–5 because each cell is already split by tenure and category, which removes much of the population's dispersion. α stays a named uncertainty to calibrate.

**Reading:** the largest input, how often the anchor service itself recurs, is mostly not customer-side. The customer-side inputs with most weight are **cross-category and reactive needs** and **whether recent repeaters recall UC when they arise**. Model sensitivity under assumptions, not a finding; it tells the engine where evidence matters most.

## 7. Hypotheses for the codebook (not the starting hypotheses)

- **H-tree-1 (cycle mismatch):** for long-cycle anchors, 90-day returners mostly come back for a different category or a reactive need.
- **H-tree-2 (recall at the moment of need):** satisfied customers still don't think of UC when a different or reactive need arises.
- **H-tree-3 (cohort mix):** new customers are ~8–14% of the cohort, so a new-user-only fix is capped.
- **Sub-cohort ordering** (recent repeat > lapsed ≈ new) is a hypothesis.

**Money translation** (DERIVED, carries A005): 1 pp of R90 on a 1.5–2.1M cohort = 15–21k extra returning customers per cohort month. At INR 1,250–1,450 per core booking that is **INR 1.9–3.0 Cr NTV**, or **INR 0.65–1.0 Cr revenue** at the FY26 ~34% revenue/NTV ratio (D14, derived), counting one booking per returning customer. An InstaHelp return is worth far less per order (INR 92–172, D15); sizing must price the marginal booking by its likely category.

Evidence notes: D08 (lifetime super-categories ~1.3 → ~2.4) covers retained consumers only and super-categories, so it is direction only. UC discloses no time-to-return or 90-day rate in any document read, including the Q4 FY26 letter and the Q1 FY27 press release (C011).

## 8. Review round 2 resolutions (`review_metric_tree_r1_verify.md`)

| Finding | Severity | Resolution |
|---|---|---|
| R1-02 (partly) category numbers | high | Core categories listed (§0); mix varied alone in the tornado; per-category R90 table (§2); p→λ per category (§1) |
| R1-10 (partly) need overlap | med | Overlap rule in the formulation and enforced: reactive = outside the anchor category (§1) |
| V-01 α hardcoded | high | Ledger A010 with range 1–5, in scenarios and tornado; α = 0.5 case reported with the reason for excluding it (§6) |
| V-02 average-then-log | med | Converted per category; documented (§1, §4); renormalisation documented (§4) |
| V-03 need multiplier undocumented | med | In node table and ledger A006; applied only to cross-category and reactive needs, with reason (§1, §3) |
| V-04 InstaHelp as a Poisson need | med | Now availability × adoption path (A011), calibrated to D15/D32 logic (§1) |
| V-05 new share range | low | 8–14%, derived from the stated arithmetic (§0) |
| V-06 A008 rule | low | Rule stated (§5) |
| V-07 gap to frequency reference | low | Dropout needed quantified: 22–30% (§5) |
| V-08 refund rule, PM_LOG note | low | Labelled interpretation with bias direction (§0); logged in PM_LOG |

## 9. Review round 3 (`review_metric_tree_r2.md`): decision

No high-severity finding open after round 2; per the loop rule, no further round. Med items: the circular dropout reconciliation is now stated as a testable implication, not evidence (§5); InstaHelp adoption is labelled uncalibrated (§3). Low items accepted as known limits: α = 0.5 excluded by argument (reported in §6 for transparency); the p_same stress (×0.7 / ×1.25) is narrower than the full A007 range, whose all-low/all-high effect is inside the 16.6–75.4% scenario band. Tree revised again after Phase 3.
