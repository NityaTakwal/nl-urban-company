# Verification of review r1 against metric_tree_v1_1

Method: read v1.1 (all sections), `tree_model.py`, `baseline_model.py`, ledger rows C008, C009, C013, A001-A009. Both scripts rerun from the repo root: output matches every number in §2, §5, §6 of v1.1 (blended 42.7% / 39.4%; sub-cohort 30.1 / 46.5 / 32.3%; tornado values; reconciliation 54-60% and 18-39%). Hand checks: recent-repeat m = 0.7325 and R90 = 46.4-46.5% reproduce; cohort size 963 Cr ÷ 1,250-1,450 ÷ 3 ÷ 1.2-1.5 = 1.5-2.1M reproduces; money translation (15-21k × INR 1,250-1,450 = 1.9-3.0 Cr; ×34% = 0.65-1.0 Cr) reproduces; C008 24.49 ÷ 6.78 = 3.61 and 58.9% reproduce. Net-new subsidiary: D09 column order not re-opened.

## Verdicts on the 17 findings

| finding_id | verdict | one-line reason |
|---|---|---|
| R1-01 funnel | closed | Rate formulation per sub-cohort, one denominator per level. Residual: ALPHA is an unlabelled assumption (see V-01). |
| R1-02 category numbers | partly closed | Category table with shares and ranges, deep clean no longer "~0". But "core categories" are not listed, mix and cycle are fused into one scalar so mix cannot be varied alone, and the scalar is built by averaging P before the log transform (V-02). |
| R1-03 InstaHelp | closed | Node added, both-ways baselines everywhere, gaming caveat, anchor-side rule explicit. Modelling gaps are new (V-04). |
| R1-04 frequency reconciliation | closed | NBD reconciliation reproduces; size bias identified; baseline raised. Caveat: no dropout, so references are upper bounds (stated). |
| R1-05 sub-cohort nodes, A001 | closed | Nodes per sub-cohort; blended is a weighted sum; A008 mid 42.7% reproduces. A008 range 35-50% has no stated rule (V-06, low). |
| R1-06 ATC denominator | closed | C008 corrected, C009 superseded by C013. |
| R1-07 cohort size, AOV | closed | One period, AOV ranged, orders-per-customer ratio labelled. New-share high end does not reproduce (V-05). |
| R1-08 reading, term clash, same-month | closed | First-ever reading argued and rejected, sub-cohorts renamed and mapped to UC's >12-month term, same-month counts, ordering labelled hypothesis. Claim that the reading is logged for confirmation is not visible in PM_LOG (V-08, low). |
| R1-09 corpus can't measure rates | closed | Node table splits "corpus can show" from "research/experiment bounds"; tornado added. |
| R1-10 N1 sub-nodes | partly closed | Need types now rates with ranges. Overlap rule ("reactive same-category counted once") appears only in the §8 table, not in the tree body or ledger, and the numbers do not enforce it (V-03). |
| R1-11 anchor eligibility, censoring | closed | Anchor, refund, redo, InstaHelp-first and lag rules stated. The refunded-anchor "next completed booking becomes anchor" rule is an interpretation, unlabelled (V-08). |
| R1-12 cycles are recommended, not observed | closed | Caveat and widened ranges in §4. |
| R1-13 D08 survivor bias | closed | Direction-only note in §7. |
| R1-14 compounded endpoints | closed | Called a scenario band; second leg is the frequency model. |
| R1-15 marginal booking value | closed | NTV and revenue shown; InstaHelp value caveat. |
| R1-16 absence claim | closed | Cites gaps section and unread documents. |
| R1-17 variation columns | closed | Four dimensions per node, unknowns marked. The need-rate multiplier is missing from the table (V-03). |

No high-severity r1 finding remains fully open. R1-02 (high) is partly closed; its residual is a modelling-order issue, not a missing structure.

## New issues introduced by the rebuild

| id | severity | where | issue | evidence | fix |
|---|---|---|---|---|---|
| V-01 | high | `tree_model.py` ALPHA = 2; v1.1 §1, §6 | The negative-binomial dispersion is a hardcoded assumption that is in no ledger row and no tornado, yet it moves the answer more than any tornado input. It also sits oddly with baseline_model's population shape of 0.3-1.0, which is far more dispersed. | Rerun with ALPHA varied, everything else mid: 0.5 → 33.7%; 1 → 39.0%; 2 → 42.7%; 5 → 45.3%; Poisson → 47.4% (blended). Swing 13.7 pp vs the largest tornado swing of 10.0 pp. | Add a ledger row (new A-number) and a tornado line for ALPHA; justify against the baseline model's shape, or fit alpha so that the sub-cohort reproduces the reconciliation. Report the headline as a range that includes alpha. |
| V-02 | med | `same_cat_rate()`; §4 | Weighted-average of P(need in 90d) is converted to a rate with −ln(1−p) after averaging. Averaging after converting is the correct order (convex transform). §4 does not mention the conversion, so the table column headed P is silently reused as a rate. | Mid: average-then-log = 0.61 (as published); log-then-average = 0.74 (+0.13 rate, blended R90 45.4% vs 42.7%). Per-category-first blend gives 43.8%. Low/high scenario shares also sum to 84% / 124% and are renormalised, undocumented. | Document the P→rate conversion and compute per category; ideally blend per-category R90 (the original R1-02 ask); state share renormalisation. |
| V-03 | med | §2-§3, `need_mult` | The need-rate multiplier (new 1.0, recent 1.2, lapsed 1.0; ranges 0.8-1.4 in the script) is the third-largest tornado driver but has no row in the §3 node table, no ledger row, and no basis. It also multiplies the cycle-derived same-category rate, which is not obviously tenure-dependent. Overlap between same-category P for plumbers/electricians/AC (15-25%) and reactive λ 0.40 applied to everyone is asserted away in §8 only. | `SUBCOHORTS` need_mult; tornado 38.8% → 46.0%. | Add the multiplier to §3 and the ledger as an assumption with a reason; apply it to non-cycle needs only, or state why not; build the overlap rule into the inputs (e.g. reactive λ excludes the anchor's own reactive category). |
| V-04 | med | λ InstaHelp | Modelled as an ordinary independent need (mid 0.15 per 90d, 0-0.40) for the whole cohort, with no availability share (the node table says "only where it runs"), no consistency check against D15 volume, and the same recall as other needs. InstaHelp adoption is a habit (adopt once, then high frequency), not a Poisson need stream. | D15: 6.2M InstaHelp orders in Q2 FY27 vs ~6.9M core orders derived in §0. Tornado: second-largest driver (8.0 pp). | Add an availability fraction and an adoption-then-frequency term, or at least calibrate λ against D15; keep the both-ways reporting. |
| V-05 | low | A004 new share | New-share high end of 18% is not reproducible from the stated basis: 0.25M × (1−0.15..0.35) ÷ 1.5-2.1M = 8-14%. Mid 12% is also above the derived ~10-11%. | A004 text; §0. | Align the range to the arithmetic or label 18% as a judgement stretch. Recent-repeat and lapsed shares have no cross-check against the D05/D01 NTV shares. |
| V-06 | low | A008 | Range 35-50% has no stated rule; the node-model band is 15-73%. The recall input is single-valued across need types (cross-category awareness is distinct from re-recall for the same service). | §5; `tree_model.py`. | State how 35-50 was chosen (e.g. mid ± 7 pp, or overlap with the frequency reference); optionally add a separate cross-category recall factor. |
| V-07 | low | baseline_model vs tree | The mid blended R90 (42.7%) is 12-17 pp below the month-cohort reference (54-60%); the gap is attributed qualitatively to no-dropout and size-bias but not quantified. | §5. | Add one line quantifying how much dropout would close the gap, so the baseline is not read as anchored to the model alone. |
| V-08 | low | §0 | Refunded-anchor rule (next completed booking becomes the anchor) is an interpretive choice, not in the brief and not labelled as such; the cohort-reading confirmation said to be "logged in PM_LOG" is not visible there. | PM_LOG entries scanned. | Label the rule as an interpretation with its bias direction; log the confirmation request. |

Counts: 17 findings - 15 closed, 2 partly closed (R1-02, R1-10), 0 open; new issues - 1 high, 3 med, 4 low.
