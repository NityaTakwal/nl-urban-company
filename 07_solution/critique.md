# Critic teardown

Written 10 Dec 2026, 03:50 IST by the critic role. The job is to find the strongest reason each option fails. Scores and evidence are in `shortlist.md`; test answers are in `concept_test/`. All P1 to P6 evidence comes from the concept test: 6 agent-run personas, each built from public posts (not customers, not interviews). The 6 customer interviews (3 repeat customers S1 to S3 and 3 one-job non-returners N1 to N3, `05_research/synthesis.md`) are cited separately.

## Part 1. The strongest attack on each option

### Finalist 1: Who-I-Call list (K)

**Attack: it asks for the one thing the test showed nobody will do.** The whole design is a set-up step on the thank-you screen. 0 of 6 would use it and all 6 were unsure they would fill it in or remember it (P1, P2, P3, P4, P5, P6). The thank-you screen is also the worst moment: P6 and P4 were still annoyed about the job. Its first-pass score of 3.90 assumed reach before the need (C049), the assumption the test went against. With set-up completion counted, its lift falls to about 0.009 pp; it still leads the points table (3.30) because its root-cause cell is 5.

**Second hit.** The only "maybe" (P6) matched the behaviour, "regular person first, UC only when away", not the tile. A tile that says "UC is your backup" tells people what they already do. It adds nothing at the moment of choice. P4 and P6 also worried about UC being named as their backup, after an overcharge on valves (P4) and at the door (P6).

**Does it kill K?** It cannot be rescued as designed. As a fallback it needs a different delivery: a prompt at the fault, not after the job.

### Finalist 2: Home gap map (M)

**Attack: it invents a problem the customer does not have, and nobody asked for it.** It lists trades "homes like yours" need and asks who covers each. 0 of 6 would use it and there was no "maybe" at all. The respondents' real needs were a part to buy (P2), a refused warranty claim (P5), a missing plumber's name (P3) and price (P4). None was "I did not know which trade my home needs".

**Second hit.** Built from one job, it guesses the household. P2 (a renter with a toddler and a dog) called it generic. P1 feared a "what usually goes wrong" card would sound like a sales push. It is also the concept most likely to over-nudge: a map of "empty" trades creates needs. Its top lift score (0.17 pp) rests on reach and switch that are both pure assumption.

**Does it kill M?** Yes, for this problem. It informs rather than gives UC a role at a moment of choice.

### Finalist 3: Home Runbook (R)

**Attack: nobody keeps a manual for their home.** The page has to be made ahead and found again at the fault. 0 of 6 would do the two-minute set-up. P4 said it sounded like a chat bot, and had seen one say no technician was needed. P2 would "skip" the ticking. P1 and P3 would go to their mother's contact or Reddit anyway.

**Second hit.** If it works, it works by sending people to their own person, which wins UC nothing unless the person is away. And "call a pro" can be wrong: a generic page applied to a specific home is a liability, and P1 already doubts what technicians say about gas on an AC.

**Does it kill R?** As a made-ahead page, yes. The part that got "maybes" (the check at the fault) survives, and is what Fault Check keeps.

### The leader: Fault Check

**Attack: it is a better answer to a question the customer will not ask us.** The customer opens it only if, at the moment something breaks, they think of it before YouTube, Reddit, a neighbour or their person. That is a recall problem. The test said exactly this: 0 of 6 committed to remembering a saved thing, and both "maybes" (P1, P4) were conditional. Zero set-up removes the form but not the recall.

**Second hit: even when opened, it mostly sends people elsewhere.** By design most verdicts are "fix it yourself", "wait and watch" or "call your person". On our own funnel the mid lift is 0.029 pp (about 530 customers a cohort month, about INR 2.3–2.6 lakh revenue). A reviewer can fairly say we built a good public service with no business effect.

**Third hit: the free first-check is crowded.** A general assistant, a video, or a search already gives a free answer. UC's slot is only valuable if UC's check is better for this home (it knows the appliance and brand from the job). That edge is untested.

**Fourth hit: the downside is lopsided.** One wrong "wait and watch" on a gas smell or a hot socket does more harm to trust than ten right answers do good. P4 had seen a bot do exactly this.

**Does it kill Fault Check?** Not yet. These attacks have a number each in the live test and the evals (see the memo). It does not win the scorecard: read literally it scores 2.60 against the Who-I-Call list at 3.30. It is chosen by a rule from the concept test (no set-up step that 0 of 6 would take; grounded riskiest assumption), as the memo says. If the open-at-fault rate comes in low, K, rebuilt as a prompt at the fault, is the fallback.

## Part 2. Pre-mortem on Fault Check

*It is 6 months later and it failed. Why?* The top 5 causes, most likely first.

| # | Cause | What happened | Early signal | What we do now |
|---|---|---|---|---|
| 1 | **The customer never opens it at the fault** (main cause; this is the kill metric) | At the fault people went to YouTube, Reddit, a neighbour or their usual channel: in the interviews 5 of 20 needs started with a search, a manual or YouTube (C037), and UC was weighed in 1 of 20 needs and 0 of 11 for the non-returners; 3 of 3 non-returners also have a weak in-app path (deleted app, swiped notifications, app holder is not the fixer-caller; C092), and in the agent-run test P4-Q18, P3-Q22 and P3-Q25 say the same. A link buried in a job summary 30 to 90 days old was not found. Open-at-fault stayed under 10%. | Open rate in the first 7 days after delivery is high but falls to near zero by day 30. Few opens are tagged "had a fault". | Live test with a hard cut-off (below). Test a second delivery (a saved link in the home screen) only if the first fails and the kill rule allows. |
| 2 | **A wrong verdict hurt someone, or looked like it would** | A "wait and watch" or "fix it yourself" on something that needed a pro, or a verdict from a generic source for a different model. One screenshot travels. Trust in the check, and in UC, falls. | Any safety-stop miss in the eval set. Reviewer disagreement above the bar on "no pro" answers. | Hard-coded safety stops that the AI cannot lower. The model may only raise severity. Zero-miss release bar. Every verdict shows its source. |
| 3 | **It works, but wins UC almost no bookings** | Open rate was fine. Most verdicts correctly sent people to self-fix, wait, or their own person. R90 lift was around the 0.03 pp mid case or below, and the team shelved it. | The share of opens ending "call a pro" is under 35% or the share choosing UC after it is under 10%. | Report the booking effect honestly. Count only the three metrics in the memo. Do not add a book button to rescue the number. |
| 4 | **The slot is already taken, or UC ships the same thing** | A free assistant or video became the first-check habit, or UC's own diagnosis (now Native-only) widens, making this redundant. The novelty check was press-only, so this was missed. | A five-minute look in the installed app and a check of Reddit and YouTube (neither was done) finds a similar flow. | Do the app check before the live test, not after. If found, the contribution is the "call your person" honesty, and the case must be remade. |
| 5 | **The premise was wrong: fine-job customers are not the ones leaking** | The diary test (still to run) finds UC weighed before the fix in 40% or more of needs, or the real non-returners are bad-job customers (5 of 6 agent-run personas; 5 of 6 interviewees had a fine anchor and 1 was mixed on price, C037), for whom a UC-branded check changes nothing. P6 said a page ending in UC would put them off. | Diary test result. The live test's recipients who had a bad job open less. | The diary test is the gate before the live test. Do not run the live test if the diary test kills the problem. |

**Kill metric for the live test: the open-at-fault rate.** Of recipients who report a new fault within 90 days, the share who opened the check before they called anyone or booked. Pass at 25% or more, kill below 10%, over at least 60 faults (about 240 recipients at a 25% need rate). Details and power are in `decision_memo.md` and `phase7_calcs.py` (C059).
