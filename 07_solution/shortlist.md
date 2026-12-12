# Concept shortlist

Eight concepts came from three designers working blind to each other (`concepts/designer_A.md`, `designer_B.md`, `designer_C.md`). They are scored below on the criteria in `shortlist_criteria.md`, which were fixed before any concept existed.

**How lift becomes a score.** Expected lift is the mid case in percentage points (pp) of R90, through the C051 chain:
- 5 = 0.15 pp or more
- 4 = 0.10–0.14 pp
- 3 = 0.08–0.09 pp
- 2 = 0.05–0.07 pp
- 1 = under 0.05 pp

Every lift is an assumption, because reach before the need is unmeasured (C049).

## Scores

| Concept | Type | Root cause (25%) | Lift (20%) | Evidence (15%) | Novelty (15%) | Over-nudge (15%) | Feasibility (10%) | Weighted (of 5) |
|---|---|---|---|---|---|---|---|---|
| A1 Trade Slots | Default change | 5 | 4 (0.10) | 2 | 4 | 4 | 5 | **4.05** |
| B1 Slot Check | Cross-category | 5 | 4 (0.12) | 2 | 4 | 4 | 5 | **4.05** |
| C2 Home gap map | Uses the job record | 4 | 5 (0.17) | 2 | 4 | 3 | 4 | **3.75** |
| A3 Family Fix Sheet | Household reach | 4 | 2 (0.05) | 1 | 4 | 5 | 5 | 3.40 |
| B2 Home Runbook | The bold "10x" idea | 4 | 3 (0.09) | 1 | 3 | 5 | 3 | 3.25 |
| C1 Plan B card | Backup when away | 5 | 1 (0.04) | 2 | 4 | 3 | 4 | 3.20 |
| C3 Check-first card | "No pro needed" first | 3 | 3 (0.09) | 1 | 3 | 5 | 3 | 3.00 |
| A2 Close-out Note | No extra effort | 3 | 2 (0.06) | 2 | 3 | 4 | 4 | 2.90 |

**Why the key scores fall where they do:**
- **Root cause.** A 5 means UC gets a named slot before the need, either for an empty trade or as the backup. C3 and A2 inform rather than assign a slot.
- **Evidence.**
  - A 2 means a cited behavioural study with an effect size: if-then plans, d about 0.65 across 94 tests; a flu-shot prompt field trial, +4.2 pp; a home energy report, −2.0%.
  - A 1 means a precedent only, with no published outcome.
- **Novelty.**
  - B2 and C3 score 3 because UC already runs an AI diagnosis agent for its own Native devices.
  - A2 scores 3 because it sits close to a cross-sell.
- **Over-nudge.**
  - C2 scores 3 because a map of "empty" trades can invent needs.
  - C1 scores 3 because it sends reminders.

## Shortlist (3 finalists, each a different mechanism)

1. **Who-I-Call list** (A1 and B1 merged; A3's share step is an option inside it).
   - After a fine job, the customer marks each trade as "I have someone", "Nobody yet" or "Not needed".
   - UC becomes the name for empty trades and the backup for held ones.
   - It scores 4.05, the top score.
   - A1 and B1 were the same mechanism, so they are merged rather than counted twice.
2. **Home gap map** (C2).
   - The AI reads the job just done and shows which trades this home likely has, and asks which ones nobody covers.
   - It scores 3.75 and has the highest lift.
   - It differs from finalist 1 because the AI proposes the list; the customer doesn't fill it in from scratch.
3. **Home Runbook** (B2, which absorbs C3's three-outcome card). This is the bold "10x" idea.
   - It is a "what to do when X breaks" page for the home, built before anything breaks.
   - Its outcomes are "fix it yourself", "wait and watch" and "call your person, UC if they are away".
   - It scores 3.25. It wins its place over A3 (3.40) because A3 is a way to spread a concept, not a mechanism of its own. A3's share step lives inside finalist 1.

**Not taken forward:**
- **C1 Plan B card:** the backup role is already in finalist 1, and its lift is the lowest.
- **A2 Close-out Note:** the weakest root-cause fit, because a note read today fades before a need 30–90 days later. It stays as the no-effort fallback.

## Sensitivity check

Re-weighted with root cause at 15% and lift at 30%:

| Concept | Re-weighted score |
|---|---|
| A1 | 3.95 |
| B1 | 3.95 |
| C2 | 3.85 |
| A3 | 3.20 |
| B2 | 3.15 |

The top finalist does not change (A1 and B1 tie, being the same mechanism). The gap to C2 narrows from 0.30 to 0.10, so the concept test decides between finalists 1 and 2.

**The risk all three share:** they all ask for a short set-up step after a job, and that step's reach is unmeasured (C049). The concept test checks it first: would the customer do the set-up step at that moment, and would they find the result again when something breaks?

*Arithmetic correction, 10 Dec 2026 03:40 IST:* the first version of the table above showed B1 at 4.05 and B2 at 3.25 under the re-weighting. Recomputed from the scores in the main table (`phase7_calcs.py`), they are 3.95 and 3.15. No weight and no score was changed; the ranking is the same.

---

# Re-score after the concept test (version 3, after cold review r1)

**Result first.** Scored literally on the fixed criteria, the **Who-I-Call list leads (3.30)**. **Fault Check scores 2.60, 7th of 8 (tied with the check-first card, which is the same idea).** It is not a tie: the gap is 0.70. Weights are those in `shortlist_criteria.md`, unchanged. Reach inputs were updated from the concept test. Calculations: `phase7_calcs.py`.

**Order of events.** Concepts were scored before the concept test. Fault Check was added after the test (it merges the close-out note's delivery with the check-first card's content). A first re-score changed only the evidence column and the Who-I-Call list led. An input correction then made reach follow the funnel, and Fault Check led by 0.10 only because lift was rounded to 2 decimals before banding. This version applies the criteria wording literally and bands unrounded values.

## The three judgement calls (each applied literally)

| Cell | Score | Reason |
|---|---|---|
| Fault Check, root cause | 3 (was 4) | The criteria give 5 to acting before the need and naming a UC slot (empty trade, or backup when the person is away), and 1 to acting only once the need exists. Fault Check arrives before the need but acts at the fault, on the diagnosis step, not on the go-to slot. 4 is not supported by the wording. |
| Fault Check, evidence | 1 (was 2) | No precedent has a published outcome, and no concept-test persona (agent-run) was in the fine-job segment. The concept-test support is real but is the same support the other concepts' "maybes" had. The 6 interviews (5 of 6 fine anchor) show people already look the problem up first (5 of 20 needs) and 7 of 20 began as "is this a problem?", but they were not shown the concept (C079); the score is unchanged. |
| Fault Check, lift | 1 (was 3) | Banded on the unrounded 0.029 pp. The earlier 0.078 pp used one flat switch; the funnel below replaces it. |

The Who-I-Call list's evidence stays at 1 and the gap map's and Runbook's at 1 (0 of 6 would take the set-up step).

## Lift: one funnel, the same factors everywhere

Switch = opens the result at the fault × verdict is "call a pro" × UC chosen. All three are assumptions.

| Factor | Low | Mid | High | Applies to |
|---|---|---|---|---|
| Opens the result at the fault | 0.05 | 0.12 | 0.25 | Every concept |
| Completes a set-up step first | 0.05 | 0.15 | 0.35 | Concepts with a set-up step (0 of 6 committed; 95% upper bound for 0 of 6 is 39%) |
| Verdict is "call a pro" | 0.35 | 0.50 | 0.70 | Concepts that can say "no pro needed" (Fault Check, Runbook, check-first card) |
| UC chosen after that | 0.15 | 0.30 | 0.50 | Every concept |

A concept with no "no pro" outcome is not charged the "call a pro" factor, and a concept without set-up is not charged the set-up factor. Nobody is penalised for being honest about its outcomes, and nobody gets reach it cannot earn.

| Concept | Mid customers a cohort month | Mid pp of R90 | Lift score |
|---|---|---|---|
| Close-out note (no set-up, no triage) | 1,059 | 0.059 | 2 |
| Fault Check, check-first card | 529 | 0.029 | 1 |
| Who-I-Call list, gap map, Family Fix Sheet, Plan B card | 159 | 0.009 | 1 |
| Home Runbook | 79 | 0.004 | 1 |

(The close-out note is credited the same reach as Fault Check, which is generous: a note is not something a customer opens to work out a fault.)

## Scores

| Concept | Root (25%) | Lift (20%) | Evidence (15%) | Novelty (15%) | Over-nudge (15%) | Feasibility (10%) | Weighted | Root 15%, lift 30% | Equal weights |
|---|---|---|---|---|---|---|---|---|---|
| Who-I-Call list | 5 | 1 | 1 | 4 | 4 | 5 | **3.30** | 2.90 | 3.33 |
| Family Fix Sheet | 4 | 1 | 1 | 4 | 5 | 5 | 3.20 | 2.90 | 3.33 |
| Plan B card | 5 | 1 | 2 | 4 | 3 | 4 | 3.20 | 2.80 | 3.17 |
| Close-out note | 3 | 2 | 2 | 3 | 4 | 4 | 2.90 | 2.80 | 3.00 |
| Home Runbook | 4 | 1 | 1 | 3 | 5 | 3 | 2.85 | 2.55 | 2.83 |
| Home gap map | 4 | 1 | 1 | 4 | 3 | 4 | 2.80 | 2.50 | 2.83 |
| **Fault Check** | 3 | 1 | 1 | 3 | 5 | 3 | **2.60** | 2.40 | 2.67 |
| Check-first card | 3 | 1 | 1 | 3 | 5 | 3 | 2.60 | 2.40 | 2.67 |

Drop-one-weight checks (weights renormalised): the Who-I-Call list is first when lift, evidence or novelty is dropped (tied first with the Plan B card when feasibility is dropped); the Family Fix Sheet is first when root cause is dropped; the Plan B card is first when over-nudge is dropped. Fault Check is 7th or 8th in every check except when root cause is dropped, where it ties for fifth. Scoring it 4 on root cause gives 2.85, and 4 with evidence 2 gives 3.00; neither closes the gap.

## What the scorecard cannot tell us, and how the choice is made

The Who-I-Call list, Family Fix Sheet and Plan B card all need a set-up step after the job. The lift column now counts that cost, but every concept's lift is under 0.06 pp, so the column no longer separates them and the root-cause cell (5 for acting before the need) decides. The concept test says that cell is not reachable: 0 of 6 would take the set-up step, and `concept_test/results.md` cut it ("K and M as designed are out").

**Rule, stated in the memo and applied here in the open:** drop every concept that needs a set-up step 0 of 6 would take (Who-I-Call list, gap map, Runbook, Family Fix Sheet, Plan B card); among the rest, take the one whose riskiest assumption has grounded support. The rest are the close-out note, the check-first card and Fault Check. The note has no grounded support for being opened at a fault; the check-first card is Fault Check's content. Fault Check has the grounded support (2 of 6 agent-run maybes at the fault; YouTube, Reddit and hardware-store first steps in agent-run P4-Q18, P3-Q22 and P3-Q25; and in the interviews 5 of 20 needs started with a search, a manual or YouTube). The rule comes from the test result, not from this table, and it is the choice **against** the points. The chosen product also takes the Who-I-Call list's useful part: at a "call a pro" verdict the customer can note who they call for that trade, and an empty trade names UC. The two concepts overlap. **Open risk:** 3 of 3 repeat customers already keep numbers or lists and the non-returners keep a person instead (C084), which cuts against "0 of 6 (agent-run) would do a set-up step" and suggests a UC list competes with lists people already keep.
