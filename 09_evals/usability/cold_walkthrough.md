# Cold walkthrough: three pages

*Note: this walkthrough was run by an agent, not by customers.*

Tested in a browser at about 500 px wide (phone check at 375 px).

## 10-second verdicts

- **Engine: pass, with a catch.** The heading asks a clear question, and three big numbers answer it. It is for someone judging why Urban Company (UC) customers do or don't rebook. First action is obvious: "Start here" buttons. Catch: the three numbers are not the repeat rate, and a skimmer could read "36% booked two or more times" as that.
- **Fault Check: pass.** The banner says what it is and what it never does. Example chips make the first action easy. Oddity: step 1, "Your last job (a sample is selected)", looks required but is not.
- **Evidence log: partial.** The opening paragraph is clear about trust in the AI. But it is a very long page, with no clue where the good bits are.

## Tasks

| Task | Success | Steps | Friction |
|---|---|---|---|
| E1 repeat share | Partial | 0 (on landing) | No "would book again" share exists. 70% don't say. Top complaint 53% (support or refunds, tied with job quality) is visible at once. Honest, but it never says plainly "this cannot be answered". |
| E2 category filter, 3 posts | Yes | 5 | Filters are collapsed. Service category sits about 12 controls down. Only 29 posts match (coded sample), and nothing says why so few. That field also failed its own accuracy test. |
| E3 method, sample size, caveats | Yes | 1 | "How it works" tab is good. It then runs into a 17-row accuracy table. |
| F1 geyser verdict | Yes | 3 (type, Check it, read) | About 5 s. Verdict "which means you need an electrician" is stated too firmly for a banging noise. |
| F2 gas smell | Yes | 3 | Red "SAFETY STOP", the first line is the action, helpline numbers included. Unmissable. "Tell your person" note comes before "Call your person". |
| F3 find source | Yes | 1 scroll | Linked, opens in a new tab. "How it decided" is a hidden fold. |
| F4 phone width | Yes | 3 | No sideways scroll, and it scrolls to the verdict. Buttons only 36 px tall. |
| L1 wrong AI output | Yes | 2 | Section 3 has three clear before/after cards. Best part of the page. |

## Jargon, bloat, uninterpretable numbers

- Engine: C016, C018, "nsm_synthesis §3", R90, N90, C90, "effective n 39.7", "kappa", "provisional" on every row. Overview chart rows carry 3 sets of intervals each.
- Fault Check: "How it decided" shows `read_job_record`, `get_safety_stops`, `gas_smell`. It says "7 safety stops" on the page but "8 hard-coded safety rules" inside. "Your person" is unexplained.
- Log: the page is roughly 5,000 words. It leaks file paths (`03_engine/...`), seeds, model names. It has two unfinished placeholders: "Audit results: to be added" and "Added after the tool is tested." Counts differ (20,922 vs 20,896) and are explained only deep down.
- A newcomer cannot read: "2.4% (0-13%)" next to "53%". Both are true, but the reason sits below the fold.

## Top 8 fixes, by impact

1. **Engine overview:** add one line under the three numbers: "Posts cannot show the repeat rate; 70% don't say." Rename the 36% card so it is not mistaken for a rate.
2. **Engine Explore:** open "Filters" by default. Put Service category, What went wrong and Will they book again at the top. Show "29 of 300 coded posts" next to the count.
3. **Engine, all pages:** replace claim codes (C016, nsm_synthesis) with plain "see evidence". Move R90/N90/C90 into a glossary tip.
4. **Log:** add a 5-line "what to read" summary at the top, collapse sections 1, 2 and 6 into closed folds, remove file paths.
5. **Log:** delete or finish the two placeholders (persona audit, tool evaluation).
6. **Fault Check:** rewrite step 1 as optional ("Pick a sample home, or skip"). Rename "Tell your person / Call your person" to "Message for the technician / Who to call".
7. **Fault Check "How it decided":** swap function names for plain sentences. Make 7 vs 8 rules consistent.
8. **Fault Check geyser verdict:** soften "you need an electrician" to "a qualified technician". Raise tap targets to 44 px.
