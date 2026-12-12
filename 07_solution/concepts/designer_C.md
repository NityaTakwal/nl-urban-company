# Designer C: three concepts for the empty and absent slot

Seed gaps from the agent-run concept test: the regular guy was on vacation (P6-Q06), the saved number belonged to a man who was not reachable or not the right fit (P1-Q09), no one for the trade so ask neighbours and online (P3), "local electrician was not available" so UC only in an emergency (rd_c_n00t3sc). Persona counts are 6 review-grounded composites, not real customers.

All three: customer-side only, no price, no plan, no same-pro, no action taken for the customer. The customer always makes the call or taps "book" themselves.

Shared chain (C051 inputs): pool 505k / 713k / 981k, x need 0.15 / 0.25 / 0.40, x fine job 0.28 / 0.50 / 0.90. Extra factors are named per card and are all assumptions. Cohorts 1.5M / 1.8M / 2.1M.

---

## Concept 1: Plan B card ("when your usual person is away")

**Mechanism.** The slot stays held because nothing names a fallback. A one-time "if my person is away, then I call ___" plan makes UC the pre-chosen answer to one specific situation, so the away moment does not start a fresh search.

**Moment.** At job completion (rating screen), plus a prompt before a stated away period or a public festival and vacation window. Trigger: the need arrives while the regular is unreachable.

**Experience.**
1. After a good job: "Who do you call for [trade] at home?" (name, or "nobody").
2. "When are they usually away or slow?" (picker: festivals, summer, don't know).
3. UC shows a Plan B card: "If [name] is not free, call UC [trade]: here is how, what it covers, what to have ready."
4. Customer saves the card (phone wallet or a share to the family chat).
5. Before a stated window, one reminder: "Ramesh is away in May. Your Plan B is saved."
6. At the need, the card is one tap away; booking is the customer's own tap.

**AI role.** AI reads free text ("my bhaiya, he goes to village in summer"), maps it to a trade and window, and writes the Plan B card in the customer's words. Rules cannot parse that. Code: dates, reminder schedule, the cap of one reminder per window. Code blocks: any booking, any message sent to the regular person, any reminder with no customer-stated window, any second reminder.

**Behavioural basis.** If-then plans link a situation to an action; a field trial with a date-and-time prompt raised flu-shot uptake 4.2 pp over 33.1% (https://www.nber.org/papers/W17183).

**Precedent.** Bright Horizons Back-Up Care: employer-paid backup when regular care falls through. Vendor-reported usage up 33% in 2011 (https://prnewswire.com/news-releases/demand-for-back-up-dependent-care-surges-33-percent-in-2011-as-families-struggle-to-fill-gaps-in-child-care-and-elder-care-coverage-138122638.html). No independent outcome.

**Expected lift.** Extra factor: regular is away or slow at need time 0.10 / 0.20 / 0.35; reach 0.10 / 0.22 / 0.35; try UC 0.25 / 0.40 / 0.55. Customers: 65 / 780 / 23.8k per cohort month. R90: 0.004 / 0.04 / 1.13 pp.

**Novelty.** Not in the inventory (g save a contact: not found; a), and not a rebook, "same pro" or reminder to book. Named fallback is new.

**Constraint fit.** Acts before the need; does not replace the regular person; no booking action.

**Over-nudging risk.** Reminders could feel like sales. Check: only on customer-stated windows, max one per window; "my person is back" ends it; the card says "if not free" and never "book now".

**Feasibility.** Yes. Web form, LLM parse, static card, a festival calendar from public data. About 6 hours.

---

## Concept 2: Home gap map

**Mechanism.** The anchor job tells UC which neighbouring trades the household probably has no one for. Showing the customer their own empty trades, and a named UC slot in each, weakens "the slot is already held" for the trades where it is not held.

**Moment.** The day after a completed job, when the customer opens the job summary they already get (parts, model, notes), and at move-in cleaning jobs.

**Experience.**
1. Job summary shows: "From this job: split AC, 2 years old, 1 BHK, flat."
2. A map of 6 trades likely in that home, each marked Held (UC), Unknown, or Empty.
3. Customer taps one line per trade: "I have someone" / "nobody yet" / "ask neighbours".
4. For "nobody yet" and "ask neighbours": a card with the trade, what usually goes wrong in a home like theirs, and what a UC visit covers.
5. Customer can save "UC first for this trade" as a note for themselves (a preference label, not a booking).
6. Map reopens only when a new job is booked or the customer opens it.

**AI role.** AI turns the job record and the customer's tap answers into the list of likely trades and home-specific faults. Rules cannot link "split AC, 2 years, flat" to a likely wiring and geyser need. Code: the list of trades, the three states, the no-reminder rule. Code blocks: reading anything pro-side, auto-filling "Empty" without the customer's tap, any push to book.

**Behavioural basis.** Consideration sets stay small because evaluating options costs effort, and options already evaluated before a need enter the set (https://ideas.repec.org/a/oup/jconrs/v16y1990i4p393-408.html).

**Precedent.** Thumbtack Home Profile with personalised seasonal guides (https://www.thumbtack.com/guide/content/the-biggest-product-update-in-our-history). Early testing: guides were 80% of projects planned, per search summary. No published repeat-booking outcome.

**Expected lift.** Extra factor: need falls in an empty trade 0.25 / 0.40 / 0.55; reach 0.10 / 0.22 / 0.35; try UC 0.25 / 0.40 / 0.55. Customers: 161 / 3.1k / 37k per cohort month. R90: 0.011 / 0.17 / 1.78 pp.

**Novelty.** Inventory (b) is partial for UC-owned devices only; (k) planner is white space. This differs by being derived from the job record and marking empty slots, not a list the customer keeps.

**Constraint fit.** Before the need; targets empty slots only; customer-side data.

**Over-nudging risk.** A map that shows many "Empty" trades can manufacture needs. Check: only trades in the home type the AI is unsure about; "Nothing needed here" is a valid state shown for each trade; no counts of "gaps" and no scores.

**Feasibility.** Yes with a pasted sample job summary, a small trade table, an LLM call. About 7 hours.

---

## Concept 3: Check-first card ("no pro needed" is the main outcome)

**Mechanism.** In empty trades, people today ask neighbours or post online. A saved check-first card puts UC in that moment with an honest answer that often says "no pro needed", so UC becomes the named first stop for deciding, and a pro only when the card says so.

**Moment.** Saved at job completion for the trade the customer marks "nobody yet" (shared with Concept 2); opened by the customer when a fault shows up.

**Experience.**
1. Customer picks a trade with no usual provider.
2. Gets a card of the 5 faults most likely in a home like theirs.
3. Each fault ends in one of three outcomes: "Do this yourself, no pro needed" / "Watch it, call if X" / "Call a pro; here is what to tell them".
4. Only the third outcome shows a booking button, and the customer taps it.
5. A "did this fix it?" tap after use.
6. If fixed, nothing more is shown.

**AI role.** AI writes the cards from public repair guidance for the customer's home type and decides the outcome per fault, with its reasoning shown. Rules alone cannot adapt to home type. Code: three-outcome format, the "pro needed" list reviewed by a person, the follow-up tap. Code blocks: advice on gas, mains wiring, structure or anything unsafe other than "call a pro"; a booking button on outcomes 1 and 2; any diagnosis claim.

**Behavioural basis.** Same as Concept 2: pre-evaluated options enter the consideration set (https://ideas.repec.org/a/oup/jconrs/v16y1990i4p393-408.html).

**Precedent.** Manufacturer and retailer self-check guides such as Frontdoor's printable checklist (https://frontdoor.com/contentassets/bb1473c7ed7a42c48960fae02f5d8300/printable-checklist.pdf). No published outcome.

**Expected lift.** Extra factor: card ends in "call a pro" 0.40 / 0.50 / 0.60 on top of Concept 2's empty-trade and reach figures; try UC 0.25 / 0.40 / 0.55. Customers: 65 / 1.6k / 22.4k per cohort month. R90: 0.004 / 0.09 / 1.07 pp. Lower than Concept 2 because honest "no pro" outcomes cost bookings.

**Novelty.** Partly overlaps (f): UC does AI diagnosis for its own devices. New part: pre-need, any appliance, and "no pro needed" shown first.

**Constraint fit.** Before the need; nothing booked for the customer; no pricing.

**Over-nudging risk.** The card could be tuned to say "call a pro" too often. Check: log the outcome split; if "call a pro" exceeds an agreed ceiling the card set is reviewed; the "did this fix it?" tap measures wrong advice.

**Feasibility.** Partly. Public guidance is enough for 5 trades, but safety review of cards takes time. Under 8 hours for 3 trades.

---

## Assumption map

Star = most important and least evidenced.

| | Plan B card | Home gap map | Check-first card |
|---|---|---|---|
| Desirability | People will name a fallback they have not thought of (none found in research). **\* They will do this at the end of a job, when reach before the need was never measured (C049).** | Customers want to see a list of empty trades (none found). **\* After a fine job, "Empty" trades are real and the customer will tap honestly.** | People open a card instead of asking neighbours (P3 weak; P4 DIY 1/6). **\* A card read before the fault still gets found at the fault.** |
| Usability | Away windows are known and typed in a few seconds. | Customer understands the three tap states. | Outcomes 1 to 3 are clear without a chat. |
| Feasibility | LLM parse of free text is reliable enough. | AI infers likely trades from the job summary. UC job summary content is unknown. | Public repair guidance is good and safe enough to reuse. |
| Viability | Backup use gives UC bookings it would otherwise lose, not cannibalised ones. | Slots turn into bookings without raising unneeded ones. | Honest "no pro needed" gives enough "call a pro" bookings to matter. |

The starred item for all three is the same: reach before the need (C049, never measured). It decides every lift range. Test it first with a mock set-up screen shown to about 60 real customers right after a good job.

## What the brief should have questioned

The three concepts share the "tell UC about your trades" step. If customers will not do that step at the end of a job, all three fail together. A different framing is to find the moment the household is already thinking about trades, such as a move or a festival cleaning, and put the step there.
