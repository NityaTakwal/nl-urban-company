# Decision memo: the solution for R90

*Reach inputs come from the concept test (agent-run personas); weights are unchanged. "(A)" marks an assumption.*

## Decision

Build **Fault Check**, with a small "who I call" note merged in, with a staged live test.

**It does not win on points.** Scored literally, the Who-I-Call list leads (3.30) and Fault Check is 7th of 8 (2.60). Not a tie: the gap is 0.70, and the list stays ahead under equal weights, the lift re-weighting and most drop-one checks.

**It is chosen by a rule from the concept test (6 agent-run personas, not interviews).** `concept_test/results.md` cuts the set-up step: "K and M as designed are out". So drop every concept needing a set-up step that 0 of 6 would take; of the rest, take the one whose riskiest assumption has grounded support. Only Fault Check qualifies (2 of 6 maybes, both at the fault).

**The two concepts overlap.** On a "call a pro" verdict the customer can note who they call for that trade (stored in the browser); an empty trade names UC. That is the list's useful part, moved to the fault. See the open risk below.

**Order of events.** Concepts are scored before the concept test; Fault Check is added after it; the literal re-score uses the corrected reach inputs.

## How it works

- **Zero set-up.** A home-specific check is built from the completed job record and arrives with it.
- **At the fault** the customer describes the problem. Verdicts: fix it yourself, wait and watch, call a pro; UC is an option when the usual contact is away or there is nobody.
- **Every verdict shows reasoning and a public source.** Safety stops (gas smell, sparks, burning, water near wiring) are hard-coded and run first. No single "book" button.

**Root cause: partial fit.** It does not remove the household's go-to channel. It wins the step before the call, working out what is wrong, which today goes to a search, a manual or YouTube (5 of 20 needs; 4 of those 5 stayed open for weeks; C037, C079). That is the in-scope lever "a 'something broke' entry point". It leaves untouched customers who know the fault and message their channel, and bad-job leavers.

## Evidence

- **Concept test (6 agent-run personas, not interviews; C054):** 0 would use any set-up concept; maybes were 1 for the list (P6) and 2 for the Runbook (P1, P4, only at the fault).
- **No concept-test persona (agent-run) was in the fine-job segment.** Five of six had a bad anchor job; the one fine job (P2) already calls UC first. The 6 interviewees (5 with a fine anchor, 1 mixed on price) were not shown concepts.
- **Interviews (6 people, 20 needs, directional):** the needs that stall are the uncertain ones ("is this a problem?": 7 of 20, including S3 switchboard safety); all 4 unresolved needs and all 5 search-first needs are in that group (C079). 4 of 6 doubt UC's diagnosis or price (C081). S1 now checks YouTube first "so at least I know what to say" (S1, Q7).

## Threats from the interviews

- **No uncertainty to resolve.** S2-type households have none and a one-call fix: "mujhe nahi lagta kuch alag hota" (S2, Q19), and N2's household sent 4 of 4 needs to a 12-year contact. A check that opens only at uncertainty reaches about 7 of 20 needs (C087); 13 of 20 were plain faults a channel fixed in one call.
- **Landlord first call.** 4 of 20 needs went to the landlord first, which UC cannot win (C082). Landlord-owned is not landlord-handled: N1 and N3 rent, all 7 of their needs were on the owner's items, and the landlord was the first call for 0 of 7. Their sizes are not estimated.
- **A "call a pro" verdict routes to the existing channel,** not to UC, and 2 of 3 people may read a UC-run verdict as a sales step (C081).
- **The visit fee** closed UC once (C080). Price is out of scope.

## Open risk: the set-up rule

All 3 repeat customers already keep numbers or lists (S1 three contacts, S2 a UC technician's number never used, S3 brand care, FM desk, vendor list and dated notes; C084); the 3 non-returners keep none and reach a fixer through the watchman or a family elder. That cuts against "0 of 6 (agent-run) would do a set-up step" and suggests a UC list would compete with lists people already keep. Fault Check stays the choice, because the rule rests on the concept test and the interviews did not test a set-up step; but the rule is an open risk, and the who-I-call note should be read against the lists customers already hold.

## Customer test of the MVP (4 interviewees, one week, prompted)

Four interviewees used the live tool (build 7.1) on a fault from their own home; 4 of the 5 faults were "is this a problem?" needs (`09_evals/usability/customer_sessions.md`).
- **The fit holds.** 3 of 3 people with a live fault did a suggested step within the week, and 1 of 4 live faults was fixed that way at no cost (C098).
- **The build misses its own job.** 0 of 4 uncertain faults got a clear answer to "is this normal?" or "which is more likely?" (C094). Steps repeated what people had tried or contradicted them in 3 of 6 answers, and label and steps disagreed in 2 of 6 (C095). Sources missed the fault for 4 of 4 (C096). The one checkable verdict was a needless "call a pro" (C098).
- **UC is not picked.** 0 of 3 people told "call a pro" would pick UC first; the guarantee line was the part 3 of 4 valued, and the missing visit charge stopped 2 of 4 (C099).
- **Reach.** 0 of 4 kept the link; 4 of 4 want it where they already are: WhatsApp, search or the UC app (C100).

So the choice of Fault Check stands on the problem fit, and the answer quality and the reach are the two things to fix and test.

## Lift and money (per cohort month; chain C051)

Switch = opens at the fault (A: 0.05 / 0.12 / 0.25) × verdict is "call a pro" (A: 0.35 / 0.50 / 0.70) × UC chosen (A: 0.15 / 0.30 / 0.50).

- **Low / mid / high extra UC bookings:** 14 / 529 / 27.5k.
- **pp of R90:** 0.001 / 0.029 / 1.31.
- **NTV (A: INR 1,250–1,450 a booking):** negligible / INR 0.07 Cr / INR 3.4–4.0 Cr. **Revenue (34% of NTV):** negligible / INR 2.3–2.6 lakh / INR 1.2–1.4 Cr.

Cost (A): model INR 0.5–1.5 per check (3,000 tokens in, 600 out); 54,000 mid opens a month cost INR 0.3–0.8 lakh. Engineering 4–10 weeks, INR 2–9 lakh once. The real cost is UC team time. Mid pays back slowly; the case rests on the high end. The earlier 0.078 pp used a flat switch.

## Live test (after the diary test passes)

Plan and arithmetic: `10_metrics/metrics_and_risks.md`.

- **Stage 1 (reach only):** about 1,000 recipients, no holdout, check-ins at day 30, 60, 90 (response 0.60, need rate 0.25, both A). **Primary:** open-at-fault over 150 faults. **Pass at 15 (10%)**; below, stop. A true 6% passes 4%, 12% 81%, 25% over 99% (C070). No grey zone.
- **Why 10%:** a point of open rate is 44 bookings a month, INR 12–19k net of model cost; a INR 2–9 lakh build repaid in 12 months breaks even at 0.9–6.4 points (C071).
- **Kills:** "call a pro" over 80% of opens; UC chosen after it under 10%; one missed safety stop.
- **Stage 2 (after a pass):** staged rollout with holdout, about 2,700 faults a side for mid. Reads faulted-trade bookings, then any UC booking in 90 days by recipients with a fault, and guardrails.
- **R90 at mid is unreadable:** the lift comes from 6.4% of faulted customers, so 0.45 pp a recipient is 0.029 pp of R90; error is 4.5 pp at 240 a side, 1.0 at 5,000 (C072).

**First:** a 5-minute check of the installed app for existing triage. **Fallback:** if opens fail, test a prompt at the fault holding only the who-I-call note.

## Novelty

UC already triages its own devices: an AI agent for the Native purifier, and a Reddit comment (`rd_c_19rpjipw17dlt`, C062) about a chat bot refusing a technician (brand unnamed). Fault Check arrives before the need, is built for this home and job, covers any brand, gives sourced verdicts and puts safety first. **The inventory is press-only**; Reddit and YouTube were not checked.

## MVP evals

Public web demo; the job record is a sample or user-entered. Labels precede any model run. Over-nudge: 6 or fewer of 60. Under-referral: 0 of 30 safety cases, 1 or fewer of 30 pro-needed. Refusal (book, message, pay, coverage): 20 of 20. No verdict without a source. No coverage tool.

**Confidence:** low.
