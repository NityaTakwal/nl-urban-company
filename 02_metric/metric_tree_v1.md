# Metric tree v1 (pre-discovery)

Status: first pass, built before the discovery engine. Revised after Phase 3. All UC facts cite `01_research/uc_disclosures.md` fact IDs (Dxx) and `CLAIMS.md` rows; they are pending the Phase 1 fact-check (`01_research/review_phase1_r1.md`). Every number not disclosed by UC is labelled ASSUMPTION with a range or DERIVED with the arithmetic.

## 0. The exact metric

**R90 = (anchor-cohort customers with ≥1 qualifying later booking within 90 days of the anchor) / (anchor-cohort customers)**

- Cohort month M (chosen in the experiment design, Phase 10). A customer is in the cohort if their **first completed booking in month M** is in a core category. Counted once.
- InstaHelp is excluded as an anchor (and, as written in the brief, the anchor must be core; a later booking in **any** category counts — we read "any category" as including InstaHelp for the numerator, and will test the reading both ways in sizing because InstaHelp is UC's highest-frequency product, D15).
- Qualifying later booking: completed; not a redo, not a warranty claim, not refunded.

### Who is actually in the cohort (a structural point the brief's wording hides)
"First completed booking **in that month**" is not "first booking ever". The cohort therefore mixes:

| Sub-cohort | Est. size per month | Basis | Expected R90 |
|---|---|---|---|
| New customers (first booking ever) | ~0.25M | DERIVED: first-time users ~0.76M in Q2 FY27 ÷ 3 (D11, C005) | lowest; no habit yet |
| Existing customers (returning in month M) | ~1.0–1.4M | ASSUMPTION A003: ~1.9M core orders/month (DERIVED C012) minus multi-order users, minus new | higher; already chose UC at least twice |

So new customers are roughly 15–20% of a monthly cohort (A003). **The headline metric is dominated by existing customers**, while most "will they come back" intuition is about new ones. Every opportunity sized later must say which sub-cohort it acts on.

## 1. Baseline (not disclosed)

UC discloses no 90-day or time-to-return rate (D24: "too early to quantify"). Triangulation:

- **Upper reference, DERIVED (C008, C009):** consolidated FY25 orders 24.49M ÷ annual transacting consumers 7.02M = 3.49 orders/user/year. If orders arrived at random at that average rate, P(≥1 order in 90 days) = 1 − e^(−3.49 × 90/365) = 58%. Real frequency is skewed (heavy users pull the mean up), so the typical anchor customer sits below this.
- **Bottom-up, ASSUMPTION (A002):** product of the four node ranges below = 13% / 25% / 45% (low / mid / high).
- **Working baseline, ASSUMPTION A001: R90 = 25–40% for the blended cohort; 12–25% for new customers.** To be replaced if any primary source or our corpus gives a better anchor.

## 2. The tree

```
R90 (blended anchor cohort)
├── [split] new vs existing customer anchor           (cohort mix, A003)
└── for each sub-cohort:
    N1  A new qualifying need arises within 90 days (any category)
        ├── N1a same-category need whose natural cycle is < 90 days
        ├── N1b different-category planned/seasonal need
        └── N1c reactive need (breakage, pest, leak, guests/occasion)
    N2  UC comes to mind at the moment of need
    N3  UC is chosen over alternatives (local pro, society vendor, referral, helper, DIY, other app)
    N4  The booking completes and qualifies (not cancelled, not redo/warranty/refund)
```

R90 ≈ N1 × N2 × N3 × N4 (a sequential funnel per need; with several needs in 90 days the customer gets several chances, which the "any need" framing in N1 already absorbs).

| Node | Range (low–mid–high) | Type | Customer-side influence | How to measure from customer-told or public data | Expected variation |
|---|---|---|---|---|---|
| N1 need arises in 90 days | 60–72–85% | ASSUMPTION A002a | **Partly.** Can't create a need ethically (over-nudge risk), but can help a customer notice a real, latent or planned need (e.g. a seasonal or cycle-due job they'd do anyway). | Corpus: `need_trigger`, `planned_vs_reactive`; interviews: needs since last booking. | Category: short-cycle anchors (salon, pest) high on N1a; long-cycle anchors (AC, painting, deep clean) depend on N1b/N1c (category_cycles.md). Household: families with kids/pets, elderly parents → more reactive needs; bachelors → fewer. |
| N1a same-category need < 90 days | high for salon/grooming, borderline pest/kitchen, ~0 for AC, painting, sofa, purifier, deep clean | Sourced cycles, vendor-grade | Partly | category_cycles.md | Category is the whole story here |
| N1b cross-category planned need | unknown | HYPOTHESIS H-tree-1 | Yes (awareness of UC's other categories) | Corpus `next_turn_to` + category mentions | Lifetime categories/user ~1.3 in year 1 → ~2.4 in year 2 (D08, C006): cross-category is how customers deepen, but mostly after year 1 |
| N1c reactive need | unknown | HYPOTHESIS | Partly (can't cause breakage; can shape where they turn) | Corpus `planned_vs_reactive=reactive` | Older homes, monsoon (category_cycles.md seasonality) |
| N2 UC comes to mind | 50–62–75% | ASSUMPTION A002b | **Yes.** Recall, cue, saved intent are customer-side. | Corpus: posts where a need is described and UC is/isn't mentioned; "who do you call" threads | Existing > new; metros with dense UC usage (top 10 cities >90% NTV, D18) > tier 2 |
| N3 UC chosen over alternatives | 50–62–75% | ASSUMPTION A002c | **Partly.** Price and pro levers are out of bounds; trust, fit, effort, timing are in bounds. | Corpus `off_app_alternatives`, `stated_rebook_reason`; UC-vs-local threads | Category: handyman jobs face cheap local substitutes; salon faces specialist apps; joint families with domestic help substitute cleaning |
| N4 completes and qualifies | 85–90–95% | ASSUMPTION A002d | **Mostly no.** Fulfilment, supply and slot availability are ops-side. Customer-side only via better-matched requests. | Corpus mentions of cancellations/no-shows (exclude redo/warranty/refund records from counts) | City supply density |

Bottom-up product: 0.60×0.50×0.50×0.85 = 12.8%; 0.72×0.62×0.62×0.90 = 24.9%; 0.85×0.75×0.75×0.95 = 45.4% (A002).

## 3. What this first pass already suggests (hypotheses, not findings)

- **H-tree-1 (cycle mismatch):** for most core home categories the natural same-category cycle is longer than 90 days (category_cycles.md), so a 90-day return for those anchors needs a *different* need (N1b/N1c) to arise **and** UC to be remembered and chosen for it. Test: corpus share of returners whose second job was cross-category.
- **H-tree-2 (recall at the moment of need):** N2 is the most customer-side-influenceable node and the one no price lever touches. Test: in "need a plumber/electrician/cleaner" posts by people who show prior UC use, how often UC is not the first option named, and why.
- **H-tree-3 (cohort mix):** an intervention aimed only at new customers moves at most ~15–20% of the cohort (A003). Sizing must say which sub-cohort it acts on.

These are not the starting hypotheses (those come after the engine, per the brief process); they shape the codebook so the engine can test them.

## 4. Money translation (for later sizing)

- India Consumer Services ex-InstaHelp NTV FY26 INR 3,167 Cr; revenue INR 1,087 Cr (D12, C002, C003).
- Approx. core orders FY26 = 3,167 Cr ÷ ~INR 1,400 per order ≈ 22.6M (≈1.9M/month), ≈3.1 orders per transacting user (DERIVED C012; order value ASSUMPTION based on D13 net order value 1,336 FY25).
- One extra qualifying booking per 1 percentage point of a ~1.2–1.6M monthly cohort ≈ 12–16k bookings/month ≈ INR 1.7–2.2 Cr NTV/month at ~INR 1,400 (DERIVED, ranges carry A003).

## 5. Open questions for Phase 3 codebook
1. What share of returners' next booking is cross-category vs same-category? (H-tree-1)
2. When a need arises and the customer has used UC before, what do they turn to first? (N2, N3)
3. Are city, household type and acquisition channel visible in the corpus at all? (segment visibility, 4.6)
4. How many records are redo/warranty/refund contexts that must be excluded?
