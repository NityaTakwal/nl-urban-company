# Concept test results

*Note: the personas in this file are agent-run, each built from 30–39 real public posts. They are not customers.*

**Method:** 6 agent-run persona concept tests.
- Ideas: K (Who-I-Call list), M (Home gap map) and R (Home Runbook), shown neutrally in a different order to each respondent.
- Each respondent answered only from their own dossier, citing quote IDs. Claims without dossier support are tagged [inferred].
- Only grounded reactions are counted. Full answers are in `P1.md` to `P6.md`.

## Headline

| Idea | Would use | Maybe | Grounded basis for the maybes |
|---|---|---|---|
| K Who-I-Call list | 0/6 | 1/6 (P6) | It matches P6's own pattern: their regular person first, UC only when he was away [P6-Q06] |
| M Home gap map | 0/6 | 0/6 | none |
| R Home Runbook | 0/6 | 2/6 (P1, P4) | Both maybes were only for use at the fault, not as a list made ahead of time. P4 already checks YouTube for small faults first [P4-Q18]. P1 wanted a "check this first" step for the AC [Q07]. |

**The set-up step after the job: 0 of 6 committed to doing it**, and most were unsure they would remember it at the fault. This is the riskiest shared assumption (reach before the need, C049), and the test goes against it.

## Objections, split by scope

**In scope** (these affect the design):
- **Set-up effort and forgetting** (6/6 unsure). The value has to arrive without a form.
- **Who writes the checks, and canned bot answers** (P1, P4). P4 has seen a bot say no technician was needed [P4-Q25]. Every verdict needs visible reasoning and a public source.
- **"Call your person" points to nobody when there is no person** (P3). An empty trade needs its own ending.
- **At the fault, people go first to YouTube [P4-Q18], Reddit [P3-Q22] or a hardware store [P3-Q25].** This is the step before any call, and no one owns it today.

**Out of scope** (real, but outside the locked problem or the allowed levers):
- **Broken trust after a bad anchor job** (P3 no-show revisit; P5 warranty refused; P6 "never again").
- **Price:** P4 paid Rs 998 for valves, and was quoted Rs 2,224 against Rs 500 at the market.
- **No phone number, only chat** (P4).
- **The part had to be bought online** (P2).

## What this test cannot tell us

- **No respondent is in the target segment.** Five of the six had a bad anchor job. P2, the one fine job, already calls UC first.
- **What follows:** whether customers who had a fine job want this is untested. That question moves to the MVP test and the diary test.
- **The "none" answers rest mostly on out-of-scope reasons.** They show the ideas don't fix a broken relationship, which they were never meant to do.

## What changes

1. **The set-up step is cut.** K and M as designed are out.
2. **R's value is used at the fault, without its set-up.** The check is built from the job record and delivered with the completed job, as in A2. Verdicts come with visible reasoning and a source. Safety stops are hard-coded.
3. **The slot UC aims to win is the first place to decide what's wrong.** This is the step people take to YouTube, Reddit or neighbours, before they call their regular person. It sits inside the in-scope lever "a 'something broke' entry point" (`06_problem/decision_memo.md`).
4. **K is kept as the fallback.** It is the only idea that matched a real pattern.
