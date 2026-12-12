# Designer B: two concepts

Both act before the next need. Neither books, messages or pays for the customer. Neither touches price or the professional side. Neither tries to replace the household's regular person.

Lift maths uses the C051 chain per cohort month. Before reach, the chain gives 6.4k / 29k / 314k customers (low / mid / high: need x fine job x go-to-first). I change only reach and switch. pp is on cohorts of 1.5M / 1.8M / 2.1M. All reach and switch values are assumptions, as in C049 and C050.

---

## Concept 1: Slot Check (cross-category)

**Mechanism of action.** The customer says, trade by trade, who covers it. An empty trade gets UC as its named person. A trade with a regular person gets UC as the named backup for when that person is away. The slot is set before the need, so the next fault does not start with a blank "who do I call".

**Moment.** Once, at job completion, on the thank-you screen after a fine job. This is the anchor job in cleaning, pest, AC or appliance, or a repair. It is tied to the trigger because it names slots for needs that are in a different category from the anchor.

**Experience sketch.**
1. After a good rating: "Who do you call when these break?" shows 8 trades as cards.
2. Per trade, one tap: "I have someone", "Nobody yet", or "I do it myself / not needed".
3. "I have someone": the customer may type who, in any language ("my plumber does my taps").
4. UC says "Keep us as cover for when they are away" or "We'll be your name for this".
5. A one-screen card is saved in the account: trade, your person, UC's role.
6. "Not needed" and "I have someone" end the flow. Exactly one reminder later, only on a trade marked "Nobody yet".

**AI role.**
- AI: reads free-text answers in mixed Hindi and English and maps them to a trade and a state. Rules cannot parse that.
- Code: owns the fixed trade list, the state machine, the one-reminder cap and the copy templates.
- Code blocks: any booking, message, or payment; any price or discount line; any claim of availability or ETA; any trade the home cannot have; any wording that says "replace your person"; a second reminder.

**Behavioural basis.** A specific if-then plan made ahead raises follow-through (d = 0.65 across 94 tests; lab and health studies, not services). Source: [Implementation intentions and goal achievement: a meta-analysis](https://www.socmot.uni-konstanz.de/publications/implementation-intentions-and-goal-achievement-meta-analysis-effects-and-processes).

**Precedent.** Back-up care that employers buy for families when regular childcare falls through. Bright Horizons reported use up 33% in 2011 (vendor figure; no outcome on repeat use). [Source](https://prnewswire.com/news-releases/demand-for-back-up-dependent-care-surges-33-percent-in-2011-as-families-struggle-to-fill-gaps-in-child-care-and-elder-care-coverage-138122638.html).

**Expected lift.** Reach 0.10 / 0.22 / 0.35; switch 0.25 / 0.35 / 0.55 (lower than C050 because a stated slot is a weak commitment).
- Low: 6.4k x 0.10 x 0.25 = 0.16k customers = 0.01 pp.
- Mid: 29k x 0.22 x 0.35 = 2.2k customers = 0.12 pp.
- High: 314k x 0.35 x 0.55 = 60k customers = 2.88 pp.

**Novelty.** Inventory (g) save a pro's contact, (j) household and (k) planner are not found. (b) is partial, for UC devices only. (e) cross-category suggestion is not found, and this is a slot ask, not a suggestion. Not a favourite-pro list (d): it names trades, not people.

**Constraint fit.** Acts before the need. Gives UC empty slots or the backup role. The regular person stays. No excluded lever.

**Over-nudging risk.** The risk is a nag. Built in: "not needed" and "I have someone" are final outcomes. One reminder, only for empty slots. No push at all on a trade the home cannot have. We track the share of cards ending as "not needed" and expect it to be large.

**Feasibility.** Yes. A static web page, 8 trade cards, one AI parse call, browser storage. About 5 hours. No data source is needed.

---

## Concept 2: Home Runbook (the 10x)

**Mechanism of action.** UC becomes the household's own "what to do when X fails" page, before X fails. For each appliance and trade it holds the shut-off steps, the first two checks, "wait and watch" signs, and "your person first, UC if they are away". The household's recall for any fault now starts at UC's page. UC holds the slot as the home's reference, not as one more pro.

**Moment.** Offered at job completion: "Make your home's fault page in 2 minutes". It is opened again at the fault, from a saved link or a printed one-page card.

**Experience sketch.**
1. Customer ticks the appliances they own (about 10 tiles: AC, geyser, fridge, washing machine, purifier, chimney, MCB, water tank, taps, pest).
2. Customer types, optionally, who they call for each.
3. A page is made: top 3 safety stops, per-appliance first checks, and a plain verdict list: "fix yourself", "wait 24 hours", "call a pro".
4. For "call a pro": "Call your person. If they are away, UC is here" with no booking made.
5. Save as image or link. Share to family on WhatsApp by the customer's own hand.
6. At the fault, the customer re-opens it and gets the verdict.

**AI role.**
- AI: turns a household's appliance list and local text into a plain-language page, and sorts a described fault into the three verdicts. Rules cannot write per-home wording or read a free-text fault.
- Code: fixed safety stops (gas smell, burning smell, sparks, water near live wiring) are hard-coded and always first; citations to the public source shown on every check.
- Code blocks: any instruction to open live panels or gas parts; any diagnosis stated as certain; any price; any booking or message; any appliance outside the curated list.

**Behavioural basis.** People judge what to do by what comes to mind easily. A page they hold makes UC come to mind first at the fault. Source: [Availability: a heuristic for judging frequency and probability](https://www.cambridge.org/core/product/identifier/CBO9780511809477A023/type/BOOK_PART).

**Precedent.** Thumbtack Home Profile (Apr 2024): a record of home systems with reminders. No published outcome. Its own survey says 64% of US homeowners would feel better prepared with a personalised owners manual (stated intent, company-sourced). [Source](https://thumbtack.com/guide/content/survey-home-maintenance-stress-454171293741948943).

**Expected lift.** Reach is lower (it asks more effort): 0.05 / 0.12 / 0.25. Switch is higher when saved: 0.30 / 0.45 / 0.60.
- Low: 6.4k x 0.05 x 0.30 = 0.1k = 0.006 pp.
- Mid: 29k x 0.12 x 0.45 = 1.6k = 0.09 pp.
- High: 314k x 0.25 x 0.60 = 47k = 2.24 pp.
It is not 10x on the chain. The "10x" is the role (UC as the home's reference), not the lift.

**Novelty.** (f) diagnosis is partial: Native devices only. This covers any brand and is made before the fault. Overlap with Native's AI agent is the risk. (b), (j), (k) not found.

**Constraint fit.** Acts before the need. "Your person first" keeps the regular person. UC is the named backup.

**Over-nudging risk.** The risk is that "call a pro" becomes the default verdict. Built in: "fix yourself" and "wait" are first-class outcomes, shown before "call a pro". We track the share of faults that end with no pro and expect it above half.

**Feasibility.** Tight but yes, in about 8 hours. 8 appliances, hand-written safety text, public manufacturer and government safety guidance only, a single AI call, no booking.

---

# Assumption maps

Star (*) marks the most important, least-evidenced assumption.

## Concept 1: Slot Check

| Type | Assumption | Evidence |
|---|---|---|
| Desirability | Customers are willing to name their trades in a 60-second step right after a job | None; stated only |
| *Desirability | A slot named in this step is still recalled, and opened, months later when the regular person is away | One agent-run persona (P6) and one engine record; never measured |
| Usability | The 8-card layout and one-tap states are understood without help | Untested; a 5-user test settles it |
| Usability | Free-text "who" is not a barrier | Optional by design |
| Feasibility | AI maps mixed-language free text to the trade list with few errors | Plausible; check on 50 samples |
| Viability | The tiny bump from a stated slot beats the cost of one extra screen at job completion | Chain mid 0.12 pp; assumption |

Test for the starred item: in the diary study, show the card to half of the 60 and ask both groups at day 30 who they called first.

## Concept 2: Home Runbook

| Type | Assumption | Evidence |
|---|---|---|
| Desirability | Households want a fault page for their own home | US stated intent only (64%) |
| *Desirability | The saved page is the thing they open at the fault, not a search or a call | None; the weakest link |
| Usability | A page with three verdicts is read under stress | Untested |
| Feasibility | Public sources can cover the curated appliance list safely | Plausible; needs a safety read |
| Feasibility | AI wording never loosens a hard-coded safety stop | Code check, testable |
| Viability | The page does not duplicate Native's agent and adds recall for non-Native needs | Unknown; ask the product team |

Test for the starred item: give 30 households the page; at day 30, ask whether it was opened at the next fault and what they did.
