# UC customer-app feature inventory

As of 10 Dec 2026. Purpose: check new feature ideas for novelty. "Not found" means not found in public sources; the logged-in app was never seen, and urbancompany.com and the UC app were not fetched (UC page facts come from search snippets only). 

## Coverage and limits

- Reddit: Arctic Shift failed on a TLS certificate error, also after trying the certifi bundle; no insecure fallback used. Web search restricted to reddit.com is blocked in this environment. Reddit: NOT checked.
- YouTube: yt-dlp failed on a TLS certificate error (self-signed in chain); not bypassed. YouTube: NOT checked.
- Done instead: web search on 2025-26 launches, press, IR posts, UC engineering blog, store listings.
- A five-minute check in the installed app is still the decider.

## Sources

| id | source | date |
|---|---|---|
| S1 | Play listing com.urbanclap.urbanclap (v7.6.94); App Store id1032480595 (v7.26, notes "Bug Fixes & Improvements") | 4-7 Dec 2026 |
| S2 | Q2 FY27 shareholder letter and call transcript (nsearchives.nseindia.com, URBANCO_16102026...) | 16 Oct 2026 |
| S3 | 1,600 latest Play reviews, keyword scan (unvalidated) | Dec 2026 |
| S4 | Native M3 Pro launch, investorrelations.urbancompany.com | 5 Aug 2026 |
| S5 | Digit interview on Native purifier AI agent, digit.in/features/home-appliances/urban-company-rishabhdhwaj-singh-interaction.html | updated 14 Aug 2026 |
| S6 | Native AC launch coverage (inc42, Business Standard); pre-booking via app from 26 Nov 2026 | Nov 2026 |
| S7 | Medium uxd-talks note on UC "My Booking" screen | 1 Mar 2024 |
| S9 | UC city pages (snippets): same-professional FAQ, "Most Frequently Rebooked" row, consultation items | Dec 2026 |
| S10 | Coupon and aggregator pages on Plus (conflicting prices) | 2026 |
| S11 | Third-party help pages and reviews on support routes | 2026 |
| S12 | Video consult launch (indiantelevision.com) | 2 Dec 2021 |

## The eleven checks

| # | Question | Verdict | Evidence | Confidence |
|---|---|---|---|---|
| a | Service-due or "next service" reminders, any category | Not found | Not in S1-S3 or S5. Only outreach: AI voice calls selling Native refresh kits at end of filter life (S2). Native shows filter status in-app, no change alert described (S5). | Medium |
| b | Saved home or appliance profile | Partial | Only for UC-owned devices: Native purifier and, from Nov 2026, Native AC show device data in the app (S4, S5, S6). No cross-brand appliance or home profile. | Medium |
| c | "Book again" or rebook shortcut | Partial | City pages show a "Most Frequently Rebooked" row (S9, a catalogue row, not personal). My Booking note lists call-partner, OTP, pay actions, no rebook button (S7, 2024). Reviews say repeat bookings are hard (S3). Prominence: low. | Low-medium |
| d | Request a specific or favourite professional | Partial | UC FAQ allows asking for the same professional; professional matching is algorithmic (availability, experience, rating) (S9). No favourites list found. | Medium |
| e | Cross-category suggestions after a booking | Not found | Nothing in S1, S2. S2 mentions wider catalogue only. | Low |
| f | Customer-facing diagnosis or "do I need a pro" help | Partial | Native purifier: AI agent reads device data, spotted low pressure and guided a fix (S5, Aug 2026). Paid consultation items on city pages; 2021 video consult, current status unknown (S12). Nothing for non-Native appliances or a free "need a pro?" flow. | Medium |
| g | Save or share a pro's contact | Not found | My Booking lets customers call the partner during a booking (S7). No save or share found. | Low |
| h | Subscription or plan beyond Plus and Native RO | Partial | Native AC pre-booking with 5-year zero-repair-cost warranty (S6, Nov 2026); a pre-launch report mentions AMC via platform, unconfirmed. Plus terms unverified, prices conflict (S10). | Low-medium |
| i | AI chat, voice, WhatsApp booking | Partial | AI chat resolves 90% of support queries (S2); many reviews complain it only offers cancel or reschedule (S3, S11). Voice control exists on Native AC (S6). Voice AI found only for professionals (S2). No WhatsApp booking found. | High for chat, medium rest |
| j | Household or family account | Not found | Nothing in any source. | Low |
| k | Home maintenance calendar or planner | Not found | Not in S1-S3. UC's calendar AI is professional-side (S2). | Medium |

Also already present: InstaHelp, instant slots, photo quotes (painting, Revamp), arrival face check, Native in-app monitoring.

## Competitor precedents

| player | relevant feature | date | confidence |
|---|---|---|---|
| Thumbtack | AI flow: describe, add photos, get matched | 30 Apr 2026 | High |
| Angi | AI Helper; app inside ChatGPT | Mar 2026 | Medium |
| Pronto | Recurring bookings with pause and reschedule; AI pilot is professional-side | 22 May 2026 | Medium |
| Yes Madam | Preferred beauty professional; monthly plans | 28 Nov 2026 | Medium |

## Implication for proposals

White space: (a), (e), (g), (j), (k). Risky for duplication: favourite pro (d), rebook (c), AI diagnosis (f; UC already does it for its own devices), any plan or warranty tied to Native hardware (h).
