# Designer A: three concepts

Chain base used for every lift: segment 713k x need 0.25 x fine job 0.50 x first call goes to a go-to channel 0.33 = about 29k customers per cohort month (C046-C048, mid values, all assumptions). Only reach and switch change per concept. 1 pp of R90 = 15k / 18k / 21k customers (low / mid / high cohort). Customers below are recoverable customers per cohort month.

---

## Concept A1: Trade Slots (default change)

**Mechanism of action.** Today only the regular person sits in each trade slot, and UC is nowhere in the household's list. After a fine job, UC shows a "Who do you call?" sheet of 8 home trades. Every slot is pre-set to "My person first, UC if they are away". UC becomes the named backup before any need, and the if-then wording ("if away, then UC") is the plan. An empty slot ("nobody yet") makes UC first. This does not replace anyone.

**Moment.** The job-complete screen after a rating of 4 or 5, while the pro has just left and the job is fresh. It meets the trigger early: the need comes weeks later.

**Experience sketch.**
1. Job done, customer rates it 4 or 5.
2. A card: "Save your home's fix list. 30 seconds."
3. Eight trades listed, each already set to "My person, UC as backup".
4. Customer taps to change a slot to "Nobody yet" or "I handle it / not needed". Or types free text: "building electrician Mahesh, I fix taps myself".
5. Tap Save. The list lives as a tile on the home screen.
6. Later need: open the tile, see the slot, tap through. If the status says "not needed", it shows a short self-check and no booking button.

**AI role.** AI: reads Hinglish or free text and fills slots; adds a one-line self-check for a trade. Rules cannot parse who is who. Code: fixed trade list, the default state, saving only on tap. Code blocks: any booking, message or call; storing the regular's phone number; any wording that says "replace your person"; reminders or pushes from the list.

**Behavioural basis.** Defaults and if-then plans. [The Power of Suggestion: Inertia in 401(k) Participation and Savings Behavior, 2001](https://www.nber.org/papers/w7682): automatic enrolment raised participation significantly (exact numbers not verified here). [Implementation intentions and goal achievement: a meta-analysis, 2006](https://www.socmot.uni-konstanz.de/publications/implementation-intentions-and-goal-achievement-meta-analysis-effects-and-processes): d about 0.65 across 94 tests.

**Precedent.** Thumbtack Home Profile, a stored record of a home's systems and goals ([press release](https://press.thumbtack.com/announcements/thumbtack-debuts-first-ever-home-care-experience-to-partner-with-homeowners-in-the-continuous-care-of-their-largest-asset)). No published outcome.

**Expected lift.** Reach (sees and saves) 0.15 / 0.25 / 0.40. Switch (UC used when person away or slot empty) 0.15 / 0.25 / 0.40, lower than C050 because UC is backup, not first. Customers: 0.65k / 1.8k / 4.6k. R90: 0.04 / 0.10 / 0.22 pp.

**Novelty.** Inventory (b) is only UC-owned devices; (g) and (j) not found. No cross-trade "who I call" list exists. Not a UI over an existing feature: it is a new record.

**Constraint fit.** No plan, price, same-pro, rebook or pro-side change. Saves only a label, not a booking.

**Over-nudging risk.** Customers may feel pushed to list UC everywhere. Checks: "not needed" is a first-class status and removes UC from that slot; no outbound messages; track share of slots set "not needed" and cancellation rate.

**Feasibility.** Yes, about 6 hours: web form, fixed trade list, one LLM call, browser storage. No public data needed.

### Assumption map A1
| Type | Assumption | Evidence |
|---|---|---|
| Desirability | **(star) A saved "UC is backup" slot changes the first call when the regular is away** | None. Reach before need was never measured (C049); habits follow situations (C045) |
| Desirability | Customers will answer 8 slots after a fine job | None |
| Usability | Free text fills slots correctly in Hinglish | Testable in the MVP |
| Feasibility | One LLM call per sheet is cheap and fast | Likely |
| Viability | Backup use turns into booking, not just a saved list | Weak; C050 is an assumption |

---

## Concept A2: Close-out Note (no extra effort)

**Mechanism of action.** The customer does nothing extra. The existing job-complete message gets a short, evidence-based note: up to 2 things this home may need in 90 days, plus a default line "Nothing else needs a pro right now." Each item names who usually does it and says "UC can cover if your regular is away". UC takes a named backup slot before the need, without the customer lifting a finger.

**Moment.** The job receipt and summary, minutes after a fine job.

**Experience sketch.**
1. Job done, 4 or 5 stars.
2. Receipt arrives as usual.
3. A short note sits under it: "Seen on this visit: AC drain pipe is old (about 2 summers left). Fine for now."
4. Second line: "Geyser: nothing noticed. No pro needed."
5. One line: "If your usual person is away, UC can cover."
6. No button forced. A "not useful" tap hides notes.

**AI role.** AI: reads the pro's free-text job notes, photos, appliance age and home type, and picks only evidenced items. Rules cannot read notes. Code: allowed-item library per trade, max 2 items, the "nothing needed" line as the default, one send per job. Code blocks: items without a source line, prices, urgency words, safety claims on gas or live electrics beyond "call a licensed pro", any booking or message action.

**Behavioural basis.** Timely, salient information from a trusted source. [Social Norms and Energy Conservation, 2011](https://ceepr.mit.edu/workingpaper/social-norms-and-energy-conservation): a no-effort mailed note cut household use about 2.0% across about 600k households. It decays quickly, so the note is timed to the job.

**Precedent.** CARFAX Car Care reminders from service history ([App Store listing](https://apps.apple.com/us/app/-/id552472249)). No published outcome.

**Expected lift.** Reach (reads) 0.25 / 0.40 / 0.60. Switch (later picks UC) 0.05 / 0.10 / 0.20. Customers: 0.36k / 1.2k / 3.5k. R90: 0.02 / 0.06 / 0.17 pp.

**Novelty.** Inventory (e) cross-category suggestions: not found. (f) diagnosis: partial, UC-owned devices only. Honest note: close to a cross-sell if the "nothing needed" default is weakened.

**Constraint fit.** Passes all gates. No effort, no action on behalf.

**Over-nudging risk.** Risk of invented needs. Checks: "nothing needed" is the default output; target at least half of notes flag nothing; every item shows its evidence.

**Feasibility.** Yes, about 5 hours: paste job notes, LLM drafts note, a rule layer filters. Public appliance-lifespan guides suffice.

### Assumption map A2
| Type | Assumption | Evidence |
|---|---|---|
| Desirability | **(star) A note read today is recalled 30-90 days later at the need** | None; the energy-report effect decays quickly |
| Desirability | "UC can cover" reads as help, not as a pitch | None |
| Usability | Customers read receipts | Unknown |
| Feasibility | Pro job notes carry enough detail | Not seen; UC data is not public |
| Viability | Flags stay accurate enough to keep trust | Check in MVP with a rule layer |

---

## Concept A3: Family Fix Sheet (household reach)

**Mechanism of action.** The first person to hit a fault is often not the booker. In one agent-run persona the parent held the local guy's number. The sheet gives every household member a UC entry in a place they already look, the family chat, so UC is in the room when the regular is away.

**Moment.** After a fine job, one tap on the receipt: "Share the house fix sheet with family."

**Experience sketch.**
1. Job done, rating 4 or 5.
2. Card: "Your family can find this when something breaks."
3. Preview: trades, space for "our person" labels, "UC if away".
4. Three "check first, no pro needed" tips per trade.
5. Customer taps Share and picks the family chat in their phone's own share sheet.
6. Family sees a plain link or image. No account needed.

**AI role.** AI: writes the sheet in the family's language and picks tips that fit the job. Code: fixed template, tip library. Code blocks: UC sending anything (the customer's own share sheet does it), phone numbers of regulars, bookings, nudge repeats.

**Behavioural basis.** Households split "who remembers what" and rely on the keeper. [Transactive Memory in Close Relationships, 1991](https://scholar.harvard.edu/sites/scholar.harvard.edu/files/dwegner/files/wegnererberraymond1991.pdf): couples recalled better when they used their own division of memory.

**Precedent.** No close precedent found. Nearest is Thumbtack Home Profile, a single-owner record. No published outcome.

**Expected lift.** Reach (shared) 0.03 / 0.08 / 0.15. Switch (a member opens UC first) 0.20 / 0.35 / 0.50. Customers: 0.17k / 0.8k / 2.2k. R90: 0.01 / 0.05 / 0.10 pp. Reach to non-booker members is not counted.

**Novelty.** Inventory (j) household account: not found. This is a shareable page, not an account.

**Constraint fit.** Customer sends it. Passes all gates.

**Over-nudging risk.** Tips give a no-pro path; one-time share; no reminders.

**Feasibility.** Yes, about 4 hours: static page generator.

### Assumption map A3
| Type | Assumption | Evidence |
|---|---|---|
| Desirability | **(star) Customers share a fix sheet to family chats** | None; sharing rate guessed |
| Desirability | The non-booker is often the one who hits the fault | One agent-run persona (P1) |
| Usability | Sheet stays findable in a busy chat | Untested |
| Feasibility | Static page, simple | Yes |
| Viability | Tiny reach makes the lift small; works best bolted onto A1 | Reasoned |
