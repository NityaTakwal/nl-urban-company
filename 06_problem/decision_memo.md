# Decision memo: the problem we will solve for R90

*R90 is the share of customers who book again within 90 days.*

## Problem

**For home-care customers, when a new repair or service need arises within 90 days, even after a fine job, a UC booking doesn't happen because (hypothesis; the diary test checks it) the household turns first to a channel it already has for that fix (landlord, society group or FM desk, brand maintenance contract) or looks the problem up. UC is not in the frame for repairs: it is the stand-in, not the go-to channel.**

- **Who:** customers whose anchor booking was cleaning, pest control, AC or appliance work, or a repair. About 0.50 / 0.71 / 0.98M of them do not return each cohort month (C026, assumption). Where the landlord is the first call, fixtures are a structural block (4 of 20 interview needs, C082); where the tenant chooses the fixer, or owns the item, a product can matter. Their sizes are not estimated.
- **Why (hypothesis):** the next repair need goes to a channel the household already has, or to a search, and 0 of 6 link UC to repair (C037, C078). One UC booking does not shift a habit tied to a situation (C045). A satisfied customer uses UC's electrician "in an emergency" only (rd_c_n00t3sc; C039).
- **Outcome to move:** UC is recalled and chosen for a need outside the last job.

## Evidence

The primary research is 6 customer interviews recruited by the owner, in two groups: 3 repeat customers (S1 Bengaluru, S2 Gurugram, S3 Pune) and 3 one-job non-returners (N1 Hyderabad, N2 Chennai, N3 Mumbai). 5 of 6 anchor jobs went fine and 1 was mixed on price. The counts are out of 20 later needs (9 repeat, 11 non-returners) or out of 6 people; needs are clustered in people, so every count is directional (`05_research/synthesis.md`). The engine corpus is a second, independent source.

- **First thought:** in 20 of 20 later needs the first thought was not UC. 15 of 20 went to a go-to channel (building 6, landlord 4, family elder's tradespeople 4, brand contract 1; repeat 7 of 9, non-returners 8 of 11); 5 of 20 started with Google, a manual or YouTube (C037). UC was weighed (thought of or opened) in 1 of 20 needs and 0 of 11 for the non-returners; the one opening closed on the visit fee: "I just closed it." (S1, Q10; C080). UC was named in 2 of 18 service-request threads in the corpus (C023).
- **UC's place in mind:** 6 of 6 use UC for scheduled, hard-to-do or no-channel jobs; 0 of 6 had heard of UC for plumbing or electrical repair (C078). The 3 non-returners say not returning was not a decision, and could not name what would have made them book; their one job filled a trade with no channel or needed an invoice, and UC stayed filed under it (C090).
- **"Even after a fine job" is supported directly:** 5 of 6 interviewees had a fine anchor (2 of them non-returners), and none thought of UC first (C037). One engine record shows the same pattern (C039). The sizing pool still includes bad jobs, so it carries a fine-job row (C047).
- **Rival causes:**
  - Forgetting: 0 of 3 repeat customers forgot a planned service; each keeps a calendar entry or dated note (C037).
  - Distrust of UC: 4 of 6 people doubt a UC diagnosis or price, but 0 of 20 later needs ended in a UC diagnosis, so distrust shapes how advice would be received and has not stopped a need by itself (C081).
  - Price: the visit fee closed UC once (C080). Price is out of scope.
  - Ownership: the landlord was the first call for 4 of 20 needs (C082). Landlord-owned is not landlord-handled: N1 and N3 rent, all 7 of their needs were on the owner's items, and the landlord was the first call for 0 of 7.
- **What keeps a need open:** 7 of 20 needs began as "is this a problem?" (4 of 6 people), including all 5 that started with a search; 4 of those 5 stayed open for weeks and all 4 unresolved needs are in this group. The 13 plain faults went to a channel and were fixed within about 10 days (C079).
- **Reach and routing risks:** 3 of 3 non-returners have a weak in-app path to the fault moment (deleted app, swiped notifications, app holder is not the one who calls fixers; C092). In 1 of 6 households the person who booked UC is not the one who routes repairs (C093).
- **UC as the go-to:** no interviewee has UC holding a repair slot (C050). UC's own disclosure describes weekly bathroom cleaning as its first high-frequency use (C042).

## What the interviews cannot say

- n = 6, 20 needs, recruited by the owner; no rates.
- Half are repeat customers. R90 is read on a month's new customers, so what repeat customers do is a read on repeat habits, and the transfer to a first-time customer's first 90 days is an inference; the 3 non-returners are the closest read.
- Only 1 of 6 anchor jobs was mixed (on price), and none was bad, so what happens after a bad job is not covered.
- Six cities, 4 renting and 2 owning, one joint family, two households with a child.

## Sizing per cohort month

pp means percentage points of R90. NTV means money spent through UC. Each factor has a claim ID, and most are assumptions.

| Step | Claim | Low | Mid | High |
|---|---|---|---|---|
| Cohort size (what 1 pp means) | A005 | 1.5M | 1.8M | 2.1M |
| Segment A non-returners | C026 | 505k | 713k | 981k |
| × new need in 90 days (0.15 / 0.25 / 0.40) | C046 | 76k | 178k | 392k |
| × job went fine (0.28 / **0.50** / 0.90; mid is an assumption) | C047 | 21k | 89k | 353k |
| × first call goes to a go-to channel (0.25 / **0.33** / 0.89)* | C048 | 5.3k | 29k | 314k |
| × reached before the need (0.10 / 0.22 / 0.35; never measured) | C049 | 0.5k | 6.5k | 110k |
| × then try UC first (0.25 / 0.40 / 0.55) | C050 | **0.1k** | **2.6k** | **60k** |
| pp of R90 / INR Cr NTV | C051 | 0.01 / 0.02 | **0.14 / 0.35** | 2.88 / 8.77 |

\* The mid 0.33 is an assumption. In the interviews 15 of 20 needs went to a channel first (directional, n = 6; C048). The 0.89 high is a biased upper bound. The US figure of 0.58 is stated intent (C040).

**Value of 1 pp:** about 15–21k customers, or INR 1.9–3.0 Cr NTV (A009). Without the fine-job row, the mid would be 0.29 pp.

## What a product can do

None of these changes pricing, adds discounts, or touches the professionals' side.

1. **"Who I call" set-up after a good job.** Save UC for each trade as a phone contact, one tap away like the existing one. All 3 repeat customers already keep numbers or lists, and the 3 non-returners reach a fixer through a person, the watchman or a family elder (C084), so a UC list competes with what households already hold.
2. **Home list.** The customer lists their appliances and trades once. UC then holds a slot for each before anything breaks.
3. **"Something broke" button.** Starts from the problem, not from a category menu.
4. **Standing plan for a long-cycle service.** Only company disclosure supports it (C042). It may be hard to separate from pricing.

**Limits:**
- No interviewee has UC as the go-to for repair.
- Reaching people before the need has never been measured.

So Solvable is scored 2. The ranking still holds under every weight test: this problem 70, Card 1 63, Card 5 58, Card 3 41 (C052).

**Runners-up.** Card 1 (not on the call list) is absorbed: same lever, shallower cause, lead mostly from a wider pool. Card 5 (service comes due) and Card 3 (lost on trust) had no support in the interviews: 0 of 3 forgot a planned service, and the one UC close was on the visit fee.

## Confidence, switch, kill

**Confidence: low to medium.** Four kinds of evidence agree, but each is thin. The interviews are n = 6 and directional. The fine-job premise rests on 5 fine-anchor interviews and one engine record.

**Switch if:**
- real customers open UC and reject it on trust (Card 3);
- due needs go undone (Card 5);
- most fine non-returners had no need at all (then this is a need-incidence problem).

**Kill test (diary study):**
- **Sample:** at least 60 real customers with a fine home-care job and a new need within 90 days. Screen about 120 who report a recent need, or about 480 at random.
- **Pass:** at least 40% name a go-to channel or a search first and do not open UC.
- **Kill:** fewer than 20%.
- **Why 60:** at n = 30, 5/30 has a 95% interval of 7–34% and 9/30 of 17–48%, so 15% and 30% cannot be told apart. At n = 60, a true 20% almost never shows 40% or more (z = 3.9; C053).
- **Also kill the solution** if a pre-need set-up does not lift "UC first" against a control group.

## What the research says

The interviews agree with the engine (triggers are faults; UC is rarely first) and show where the first call goes: a channel the household already has, or a search. They find no forgetting of planned services and one visit-fee close. The finding trips the north-star rule: reach people before the need.
