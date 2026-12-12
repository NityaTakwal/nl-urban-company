# Fault Check with customers: coded findings

**Method.** Four interviewees used the live Fault Check (build 7.1) on a fault from their own home: S1, S2 and S3 (repeat customers) and N3 (one-job non-returner). N1 and N2 did not take part. Each answered Part A before using it, Part B right after the answer, and Part C about a week later. Transcripts are in `customer_transcripts.md`. All four are the person in their home who finds and calls fixers, so the split between who books and who fixes (N2's home) is not tested.

**Units.** 4 people, 5 faults, 6 answers. S3 asked twice about the same chimney fault. N3 asked about two faults (washing machine, geyser). S2 had nothing broken that week and re-entered October's inverter fault, which had already been fixed, so S2 counts for reading the answer, the UC card and set-up, but not for outcomes.

**Which needs.** 4 of the 5 faults are needs the interviews coded as "is this a problem?" (S1 fridge, S3 chimney, N3 washing machine, N3 geyser; `05_research/synthesis.md`, needs 3, 7, 17 and 19). These are the needs Fault Check was chosen for, still open weeks later.

This is a prompted test: people were asked to open the tool. It measures whether the answer fits and is acted on, not whether anyone opens it at a fault.

## What each answer said and what happened

| Person | Fault | Answer (build 7.1) | Their own question | Answered? | Steps fit what they said? | Within a week |
|---|---|---|---|---|---|---|
| S1 | Fridge clicking at night; cooling fine | Call a pro | "Is this normal defrost or not?" | No | No: "not cooling" steps after "cooling is fine" | Cleaned dusty coil, levelled feet; quieter 2 nights, back on night 5. Nobody called |
| S2 | Inverter backup short (re-entered; nothing broken) | Call a pro | None | n/a | Partly: a wire check they would not do | Nothing; backup fine in a power cut |
| S3 (1st) | Chimney auto-clean light on | Fix it yourself | "Reminder or fault?" | No: steps about filters, nothing on the light | No: filter steps already done | n/a |
| S3 (2nd) | Same | Call a pro, with DIY steps (hold the button 3–5 s) | Same | Partly: gave the reset, not the meaning | Label and steps disagree | Held the button on day 4; light went off. Nobody called |
| N3 | Washing machine thumping on spin | Call a pro, with level-it and coin steps | "Just the load, or a costly part?" | No | No: levelling already tried; label and steps disagree | Checked hoses; still thumps. Asked the watchman informally |
| N3 | Geyser slow to heat | Wait and watch | "Is 40–45 minutes normal? Descaling?" | Partly: "winter is slower" | Yes | Kept switching on earlier; fine for a week |

## Findings

1. **It did not settle the question it exists for.** Across the 4 uncertain faults, 0 got a clear answer to the person's own question ("is this normal?" or "which is more likely?"); 2 got a partial one (S3's reset, N3's "winter is slower"). S1, S3 and N3 each asked for this in their own words (B13).
2. **Steps ignored what people said.** 3 of 6 answers gave steps the person had already done or that contradicted the stated symptom (S1, S3 first, N3 washing machine).
3. **Label and steps disagreed** in 2 of 6 answers (S3 second, N3 washing machine). Cause found in code: a rule raises the verdict to "call a pro" when the person says they already tried something and it persists, but the model's DIY steps stay on screen (`08_mvp/build_notes.md`, fix 4 after eval run 1).
4. **Sources missed the fault for 4 of 4 people.** Wrong brand or off-topic: an LG "not cooling" page for a Samsung noise (S1), a fire-safety PDF for a battery (S2), other brands' chimney blogs that never explain the light (S3), two drainage pages for a noise (N3). 2 of 4 opened one (S3, N3); neither answered their question, and N3's said "uneven load" first, against the tool's "call a pro".
5. **Belief was middling.** 3 of 5 from all four people on their main fault; 4 of 5 for N3's geyser ("what I wanted to hear").
6. **People acted on the steps.** 3 of 3 people with a live fault did at least one suggested step within the week (S1, S3, N3). 1 of 4 live faults was fixed that way, at no cost (S3's light). S1's coil cleaning helped for two nights.
7. **One verdict can be checked, and it was a needless "call a pro".** S3's second answer said call a pro; the reset on screen fixed it. No pro visited for any fault, so the other "call a pro" answers are unverified.
8. **Nobody booked, tapped or called.** UC booked 0 of 4; "Book on UC" tapped 0 of 4; any fixer called 0 of 4. When a pro was needed, each named someone else first: brand service (S1, S3), the landlord (S2), the owner and the watchman (N3). S2 put UC second, "if uncle is away".
9. **The UC card was read correctly and was not seen as hidden.** All 4 expected "Book on UC" to open the app with the note attached, a slot and a visit charge. Not pushy for 2 (S2, S3); "the push at the end of an ad" for 1 (N3). The guarantee line was the part 3 of 4 liked (S1, S2, N3). The missing visit charge stopped 2 of 4 (S1, N3), as in the interviews.
10. **The go-to card was found by 4 of 4**, and each would write a channel, not a person (brand service, society group, landlord, owner or watchman). None needed it: numbers already sit on WhatsApp or with the watchman.
11. **Reach.** 0 of 4 kept the link. S1's noise came back on night five and they did not reopen the tool ("I'd just google again"). N3 reopened it once, to show the geyser answer, not for a fault. Asked where it would have to be at the moment of a fault, 4 of 4 named a place they already are: WhatsApp (4), Google (2: S1, N3), inside the UC app after a booking (3: S1, S2, S3). 0 of 4 would open a separate link or app.
12. **Set-up friction.** Appliance age unknown for 3 of 4 (S1, S2, N3); ownership of the fridge not asked (S1). The home card's fault list missed the person's fault for 2 of 4 (washing machine noise, N3; a generic line for the inverter, S2).
13. **Smaller issues.** Jargon ("battery gravity/voltage testing report", S2); a step pasted in brackets inside the note (S3); the verdict changed between two near-identical asks (S3); "make it shorter, call a pro and the note on top" (S2). Speed was 1.5 to 3 seconds for all; S1 trusted it slightly less for being so fast.

## What this means

- **The problem fits; build 7.1 does not yet.** The tool reached the right needs and people acted on its steps, but it skipped the one thing they asked: is this normal, and what is most likely.
- **What helps the customer can cut against UC.** The best outcome in the week was a free self-fix. Of 3 people told "call a pro", 0 would pick UC first. That is direct, if tiny, evidence against the 3-in-10 "UC chosen" assumption on slide 9 (C056).
- **UC's edge is assurance, not access.** The guarantee line and "ask them to show you the part" were the parts people valued. Every tester already has a channel.
- **Reach is the open risk.** It has to live where the fault is noticed (WhatsApp, search, the UC app). Stage 1 (open at the fault) is still the real test; this session cannot measure it.

## Limits

n = 4 people, 6 answers, 1 checked outcome. People were prompted to use it, recruited by the owner, and had been interviewed before. One week is short for slow faults. Coded by one person.
