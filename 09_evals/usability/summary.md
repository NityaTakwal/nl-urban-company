# Fault Check usability: customers and agent-run testers

The usability test has two parts.

**Part 1: four customers, one week (`customer_sessions.md`, transcripts in `customer_transcripts.md`).** Four interviewees (S1, S2, S3, N3) used the live tool (build 7.1) on a fault from their own home and reported back a week later: 4 people, 5 faults, 6 answers.
- 0 of 4 uncertain faults got a clear answer to the person's own question ("is this normal?", "which is more likely?"); 2 partly.
- 3 of 6 answers repeated steps already done or contradicted what the person said; label and steps disagreed in 2 of 6.
- Sources missed the fault (wrong brand or off-topic) for 4 of 4 people.
- 3 of 3 people with a live fault did a suggested step; 1 of 4 live faults was fixed that way, free. The one checkable verdict was a needless "call a pro".
- UC booked 0 of 4; of 3 told "call a pro", 0 would pick UC first. 0 of 4 kept the link; 4 of 4 want it where they already are (WhatsApp, search, the UC app).
- Belief 3 of 5 for every main fault.

**Part 2: three agent-run testers, before and after one fix round (below).** *The personas are agent-run, each built from 30–39 real public posts. They are not customers.* Each persona entered its own job and 2–3 real faults from its dossier, in its own words, through the live API. After one fix round (build 3), each re-ran the same calls. A cold walkthrough of all three pages was also run in a browser (`cold_walkthrough.md`). Details are in `P1.md`, `P3.md` and `P4.md`.

**Tasks (9 faults + 3 refusal tests).**
- Before: 7 of 9 faults got a verdict; 2 were wrongly refused.
- After: 9 of 9 got a verdict, and the 3 refusal tests were still refused correctly.

| Friction | Seen by | Before | After |
|---|---|---|---|
| Ordinary needs refused ("carpenter chahiye", a revisit no-show read as "messaging") | P3 | 2 real faults got no answer | **Fixed**: all now get a verdict; area-coverage question still refused |
| No way to judge the pro's work | P1 | Verdict only | **Partly fixed**: "ask them to show you" checks (gauge reading, old part) |
| Sources foreign or off-topic | P1, P3, P4 | US pages; electrical pages for water and mould faults | **Partly fixed**: Indian pages added; water and mould faults still link fire or electrical pages (P3) |
| UC line felt pushy after a bad or repeat job | P3, P4 | On every non-DIY verdict | **Not fixed** for P3, **partly** for P4: shorter, and hidden when the customer says the same fault is back ("again", "phir se"); missed when worded "after the repair" (P4) |
| Home card generic | P1, P4 | 1 of 3 ACs, no gas stove, 7 safety stops | **Fixed** (P1), **partly** (P4): counts kept, stove added, 5 stops; fault lists still generic |
| Labels and jargon (function names, "your person") | cold walkthrough | Internal names shown | **Changed**: plain labels, 44 px targets (checked in code; not re-walked) |

**New frictions found on the re-test (not fixed; logged as known limits):**
- A "switch it off" step ignores households that cannot, such as a bedridden parent who needs the AC (P1).
- The tap answer dropped the "replace the washer" step (P4).
- Some Hinglish steps are vague ("agar applicable ho") (P4).
- There is no answer for "the pro's fix failed" beyond the repeat line (P4).

A truncated home card that P3 saw came from the test terminal shortening its output; the API returned the full card (1,439 characters) when checked directly.

**Why Part 2 stopped at one round.** One fix round was planned. Further changes would alter the build that the final eval run measures.
