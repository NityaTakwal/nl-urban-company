# Phase 6 evidence sprint: finalists tested, merged, scored

Numbers come from `06_problem/phase6_calcs.py` (run with `-I`). Current figures: chain with a fine-job row gives 0.01 / 0.14 / 2.88 pp (C051); scores 70 / 63 / 58 / 41 (C052); kill test on the share of needs where UC was weighed before the fix: holds at 20% or less, stops at 40% or more, n of 60 or more one-job non-returners (C053). See `decision_memo.md`.

Research counts come from `05_research/synthesis.md` and always mean: 6 customer interviews recruited by the owner, in two groups: 3 repeat customers (S1 Bengaluru, S2 Gurugram, S3 Pune) and 3 one-job non-returners (N1 Hyderabad, N2 Chennai, N3 Mumbai); 5 anchor jobs fine, 1 mixed on price. Counts are out of 20 later needs (9 repeat, 11 non-returners) or out of 6 people, and needs are clustered in people, so every count is directional. Every chain factor is ASSUMPTION unless a claim ID is named.

## 0. The merged problem, stated up front

The three finalists are Card 1 (UC not on the call list), Card 3 (considered, lost on trust) and Card 5 (next service comes due, nothing prompts it). Cards 1 and 5 merge into one mechanism: *UC is the stand-in, not the go-to channel.* A household turns first to a channel it already has for a fix (the landlord, the society group or FM desk, the brand's maintenance contract) or looks the problem up. A one-off UC booking does not put UC in that frame, so UC is not in the picture for repairs. Reasons:

- The interviews find no forgetting of planned services (0 of 3 repeat customers; calendar entries and dated notes, C037). Planned services are booked from those; the later needs that arise are repairs, and they follow the same routing as Card 1's faults. So Card 5's "nothing prompts it" does not hold.
- "Not recalled" (Card 1) is the wrong verb. In 20 of 20 later needs the first thought was a channel or a search, and 0 of 6 had heard of UC for repair (C037, C078).
- Card 3 has 1 of 20 needs reaching UC at all (0 of 11 for the non-returners), and that one closed on the visit fee (C080), which is price and out of scope.

Segment is all of Segment A, because the evidence spans both sub-segments: one cleaning and pest customer routes electrical work to a local man (rd_c_n00t3sc), and the interviewees' repair needs span electrical, plumbing and appliances (C037). Sizing does **not** add Card 1 and Card 5 together. They draw on the same pool, so adding would double-count.

## 1. External evidence (fetched and checked on the page, 10 Dec 2026)

| ID | Source | What it says (paraphrased) | Type | Limits |
|---|---|---|---|---|
| X1 | US marketing research firm, *How Long Does It Take to Forget the Plumber?* (2019), https://www.zionandzion.com/?p=14217 | US survey of 863 homeowners aged 25+. 67% would call a plumber they used before; 87% of those say it is the first thing they would do. 52% would ask someone they know. 45% could not name their last plumbing company unprompted. | External survey | US, not India; plumbing only; stated intent, not behaviour |
| X2 | Entrepreneur India, profile of UC (6 Aug 2021), https://india.entrepreneur.com/entrepreneurs/this-app-is-everything-one-needs-to-run-a-household/379514 | Indian consumers mostly find home-service providers through word of mouth and friends and family. | Trade press | Secondary, dated, no n |
| X3 | *A New Look at Habits and the Habit–Goal Interface*, Psychological Review 114(4), 843–863 (2007) | Habits are context-to-response links. Once formed, the context triggers the response without a goal. The links build slowly and do not shift with occasional counter-habit acts. | Academic theory | General; not home services |
| X4 | *An Evaluation Cost Model of Consideration Sets*, J. Consumer Research 16(4), 393–408 (1990), https://ideas.repec.org/a/oup/jconrs/v16y1990i4p393-408.html | Consumers keep small consideration sets because evaluating each option costs effort. The model implies order-of-entry penalties: later entrants are disadvantaged. | Academic theory | Model, not a field rate |
| X5 | Ehrenberg-Bass Institute, *Category Entry Points* (LinkedIn B2B Institute), https://business.linkedin.com/marketing-solutions/b2b-institute/cep-in-b2b | A brand grows by being linked to the buying situations that send people into a category. The links are tracked as mental availability. | Academic or practitioner | B2B framing; no date on page |
| X6 | *A Disquieting Lack of Evidence for Disintermediation in a Home-Cleaning Platform* (working paper, 28 Aug 2023), https://www.kellogg.northwestern.edu/faculty/bray/doc/disintermediation/disintermediation.pdf | GPS data on 5,391 cleaners and 95,633 homes. At most 1 in 83 relationships went off-platform. | Academic, analogous marketplace | Not India; cleaning only |
| UC | UC disclosures (`01_research/uc_disclosures.md`) | Retained users use about 1.3 categories in year 1 and 2.4 in year 2 (D08). UC describes weekly bathroom cleaning as its first regular, high-frequency use case (D26). A significant portion of orders come from organic referrals (D22). International frequency is 2.6x India, with subscriptions about 72% and 50% of cleaning NTV in Singapore and UAE (D31). | Company disclosure | Self-reported; no 90-day rate (C011) |

**Searched, not found.** No LocalCircles or other Indian survey on how households find electricians or plumbers came up in three searches. This is the biggest external gap. X1 is the closest stand-in and it is American.

## 2. Causal maps (trigger, mechanism, outcome, with evidence on each arrow)

**M. UC is the stand-in, not the go-to channel (merged Cards 1 and 5)**

1. **First booking fine: no change to who handles the other needs.**
   - The booking is for one category; retained users average about 1.3 categories in year 1 (D08).
   - One fine job does not move a habit (X3).
   - Interviews: 6 of 6 use UC for scheduled, hard-to-do or no-channel jobs and 0 of 6 link it to repair (C078). The 3 non-returners say it was not a decision and could not name a trigger; UC stayed filed under their one job (C090).
   - Engine: a satisfied cleaning and pest user still calls a local electrician first (rd_c_n00t3sc).
2. **New fault: first move goes to the existing channel or a search.**
   - Interviews: 20 of 20 later needs had a first thought other than UC; building (group, FM desk or watchman) 6, landlord 4, family elder's tradespeople 4, brand contract 1, self-diagnosis 5 (C037).
   - US: 67% would call a past plumber, and 87% of them first (X1).
   - India: discovery is mostly by word of mouth (X2).
   - Engine: UC named in 2 of 18 service-request threads (C023).
3. **Channel available: UC never opened.**
   - Small consideration sets; late entrants lose (X4).
   - UC opened in 1 of 20 needs, to see a price, and closed on the visit fee (C080).
4. **Channel unavailable or uncertain fault: where UC could enter.**
   - Engine: "only use urban clap electrician service in emergency" (rd_c_n00t3sc).
   - The 4 needs unresolved after weeks are all "is this a problem?" needs, and none went to UC (C079). 7 of 20 needs began that way, including all 5 that started with a search.
5. **No R90 return.**
   - UC describes weekly bathroom cleaning as its first high-frequency use (D26); no interviewee has UC holding a repair slot (C050).

**Card 3. Considered, lost on trust.** Planned repair, compares options, cannot verify diagnosis or price, picks a brand centre.
- Arrow 2: 1 of 20 needs reached the UC app, and closed on the visit fee (S1, Q10; C080). 4 of 6 people doubt a diagnosis or price (C081), and 0 of 20 later needs ended in a UC diagnosis.
- Engine: the "trust" quotes are hearsay from non-customers (C035).

The chain breaks at its first arrow: UC is not considered.

**Card 5. Due service, nothing prompts it.** A cycle comes due, nothing makes it visible, late or never.
- Arrow 2: 0 of 3 forgot a planned service; S1 uses the calendar, S3 dated notes, S2 remembers AC service when summer starts (C037).

The chain breaks at the mechanism.

## 3. Five whys (M)

1. **Why did a customer whose job went fine not rebook when a repair came up?** They did not open UC. They turned to the landlord, the society group, the brand or a search (S1, Q9; S2, Q9; S3, Q9; C037).
2. **Why that channel?** It already exists, formed by the building, the landlord or the brand, not chosen by the customer (C084). S2: "Wo automatic hai, I didn't really think." (S2, Q9).
3. **Why did the UC booking not change that?** UC is linked to scheduled services, not to repair (C078). Habits keyed to a situation ("fan stopped, call the landlord") build slowly and do not shift with one off-pattern act (X3; D08).
4. **Why does UC not compete for that need?** UC appears when a category is booked and is absent until the next scheduled service. The channel is one message away. UC is an app the household links to "cleaning", not to "the fan stopped" (X5; S2, Q14; S3, Q14).
5. **Root cause.** Nothing after the first job puts UC into the household's "who do I turn to for a repair" frame before the next need. For 4 of 20 needs the landlord was the first call and UC cannot win (C082).

## 4. Critic attack on M

| Attack | Answer | Verdict |
|---|---|---|
| **Alternative: no need arose in 90 days**, so nothing to route. | Possible for many. The chain assumes 15 to 40% have a repair need (ASSUMPTION). In the interviews 10 of 20 later needs fell inside about 90 days of the anchor job, 3 undetermined (C086). Need incidence is a guardrail, not a lever (nsm synthesis). If most fine non-returners had no need, the problem is need incidence, not routing. | Open. This is the top kill test. |
| **Alternative: the anchor went wrong**, and "usual channel" is just where angry customers go. | 5 of 6 interviewees had a fine anchor (the sixth was mixed on price) and none thought of UC first (C037). In the engine record the local man held the slot before the UC job. Being used as a stand-in comes before the outcome of the job. | Answered for the 5 fine-anchor interviewees, 2 of them non-returners; prevalence among fine non-returners is unknown. |
| **Negativity bias** | Play 5-star is 86% of weight but rarely mentions rebooking. Quiet, happy non-returners are missing from the corpus, and only 3 of the 6 interviewees are non-returners. The mechanism, if real, sits mostly among them. | Unmeasurable here. Needs real new customers. |
| **Survivorship** | The corpus reads people who post about UC. People who never think of UC for a repair rarely post about UC at all. | Biases against finding M, not for it. |
| **Symptom of something deeper?** Maybe it is about price (locals cheaper) or supply (no slots). | The visit fee closed UC once (C080) and is out of scope. Supply-side slot language is mostly InstaHelp and salon (C030). The sharper root is *timing*: the channel is filled before UC competes. Price and slots matter only once UC is considered. | M sits upstream of both. |
| **Ownership, not habit.** The landlord was the first call for 4 of 20 needs. | True for those 4 (C082): who to call is decided by who owns the thing, so UC does not compete on equal terms. Landlord-owned is not landlord-handled: N1 and N3 rent and all 7 of their needs were on the owner's items, yet the landlord was the first call for 0 of 7. S3 owns, has no landlord, and still did not think of UC (0 of 3 needs). | A structural block for renters' fixtures; tenant-owned appliances and owner households remain. |
| **Holds when fine?** | Direct support: 5 of 6 interviewees with a fine anchor, 2 of them one-job non-returners, and 1 engine record (rd_c_n00t3sc, fine jobs, still local-first). | **Supported directly, n = 6.** |
| **Over-sizing** | Mid uses 0.33 routed first; the interviews sit above it (15 of 20, directional) and the US analog gives 0.58 (X1). The 0.89 high end is a biased upper bound (C023). Reach (22%) is never measured. Without the fine-job row the mid is 0.29 pp, with it 0.14 pp. | Range is wide (0.01 to 2.88 pp). Headline uses mid, after reach and lift. |
| **Pro capture, not channel** (S2 kept a UC AC technician's number, never used it) | Off-platform leakage with the same pro is small in an analogous marketplace (1 in 83 at most, X6) and in the corpus (6%, C025). The kept number was never used even for a fan, a tap and an inverter (C084). | Kept as a variant, not the headline. |

**Card 3 attacked:** the "trust" quotes are hearsay from non-customers (C035); the one UC open closed on the visit fee. It fails Holds-when-fine as built. **Card 5 attacked:** reminders exist widely, so the idea is not non-obvious, and 0 of 3 forgot a planned service. It is subsumed by M.

## 5. Scoring (criteria and weights fixed before scoring, in `phase6_calcs.py`)

**Weights:**

| Criterion | Weight |
|---|---|
| Size | 20 |
| Evidence strength across independent types | 20 |
| Root-cause depth | 15 |
| Customer-side solvability | 15 |
| UC's right to win | 10 |
| Fit with UC's stated priorities | 10 |
| Room for a non-obvious solution | 5 |
| MVP buildable in one day | 5 |

**Rubrics:**
- **Size (mid pp):** 0.30 or more = 5; 0.20 to 0.30 = 4; 0.12 to 0.20 = 3; 0.06 to 0.12 = 2; under 0.06 = 1.
- **Evidence:** count the independent types with at least one clean item. 4 types = 5, 3 = 4, 2 = 3, 1 = 2, 0 = 1.

| Option | Size (mid pp) | Evidence | Depth | Solvable | Right to win | Fit | Non-obvious | MVP | Score /100 |
|---|---|---|---|---|---|---|---|---|---|
| **M stand-in, not the go-to** | 3 (0.14) | 4 | 4 | 2 | 4 | 4 | 4 | 4 | **70.0** |
| Card 1 not on the call list (A1) | 2 (0.07) | 4 | 3 | 2 | 4 | 4 | 4 | 4 | 63.0 |
| Card 5 next service comes due | 3 (0.17) | 2 | 2 | 4 | 3 | 4 | 1 | 5 | 58.0 |
| Card 3 considered, lost on trust | 2 (0.11) | 1 | 2 | 2 | 3 | 3 | 2 | 3 | 41.0 |

**Why each score:**
- **M evidence = 4.** Four types have a clean item: engine (rd_c_n00t3sc), customer interviews (20 of 20 needs, 6 people; C037), UC disclosure (D08, D26) and external (X1, X3). Held at 4, not 5, because each type is thin and the interviews are n = 6.
- **M right to win = 4.** One app covers every trade a local man covers one at a time. UC also solves the "can't recall the name" gap; X1 found 45% could not name their last plumbing company.
- **M solvable = 2.** Reach before the need has never been measured, and no interviewee has UC holding a repair slot (C050).

**Sensitivity:**

| Test | M | Card 1 | Card 5 | Card 3 |
|---|---|---|---|---|
| Equal weights | 72.5 | 67.5 | 60.0 | 45.0 |
| Without Size | 72.5 | 68.8 | 57.5 | 41.2 |
| Without Evidence | 67.5 | 58.8 | 62.5 | 46.2 |

Without Evidence, M leads Card 5 by 5 points. No single weight at 0.5x or 1.5x changes the winner (C052).

**Honest caveat:** most of M's lead over Card 1 is the wider pool. On the same A1 pool the two chains are identical, and without Size the gap is under 4 points. M wins mainly on a deeper root cause and wider evidence. It is not a different lever.

## 6. Pre-mortem: we built for M and R90 did not move. Top 3 reasons

1. **Most fine non-returners had no repair need in 90 days.** The routing fix had nothing to act on. *Check first:* the diary test's need screener.
2. **We reached people at the moment of need, but they had already turned to their channel.** Reach must come *before* the need, or at the uncertain moment the channel does not settle. App reach is weak for the 3 non-returners (deleted app, swiped notifications, app holder is not the one who calls fixers; C092). *Check:* the solution must put UC in the frame ahead of the need, or at the "is this a problem?" moment.
3. **The fixture was landlord-owned, or UC got into the frame but the job went to the existing channel or failed on price.** *Check:* track on-platform completion and quote acceptance as guardrails, and report tenant-owned and owner households separately.

## 7. Phase 6 quality bar (self-check)

| Bar | Status | Why |
|---|---|---|
| Specific | Pass | Named segment, trigger (new repair or fix need), and mechanism (a channel already holds the need) |
| Causal | Pass | Five arrows, each with evidence |
| Holds when fine | **Supported, thin** | 5 of 6 interviewees with a fine anchor (2 of them one-job non-returners) and 1 engine record |
| Triangulated | **At risk** | Four types, but each is thin: interviews n = 6, engine one record, and the external sources are US or general theory with no Indian routing survey |
| Sized | Pass, wide | 0.01 / 0.14 / 2.88 pp per cohort month (C051); every factor labelled |
| Solvable | Pass | Customer-side, no price or pay change; reach before the need is unproven |
| Non-obvious | Pass | "Remind them" and "fix trust" are the obvious answers, and the interviews do not support either (0 of 3 repeat customers forgot; 1 of 20 needs reached UC) |
| Falsifiable | Pass | Diary: UC weighed before the fix in 20% or less of needs holds; 40% or more stops (C053; interviews 1 of 20, and 0 of 11 for one-job non-returners) |
| Memorable | Pass | "Stand-in, not the go-to channel" |
