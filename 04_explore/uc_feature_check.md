# Does UC already have the candidate features? (checked 2026-12-10)

This checks the two MVP directions (triage at the moment of need, and a household service planner) against what UC already offers.

## Sources and what they can and cannot show

| # | Source | What it covers |
|---|---|---|
| 1 | Phase 1 teardown (`01_research/teardown_inventory.md`) | — |
| 2 | Google Play listing, via `google-play-scraper` | Version 7.6.94, updated 4 Dec 2026 |
| 3 | App Store lookup API | Version 7.26, released 7 Dec 2026, release notes "Bug Fixes & Improvements" |
| 4 | Engine corpus keyword search | UC-related records, last record 28 Nov 2026 |
| 5 | Web search on news, filings, vendor case studies and competitors | — |

- **Not fetched:** urbancompany.com and the UC app were not fetched, per the no-fetch rule. Facts about UC's own pages come only from search-result summaries.
- **Not visible:** logged-in app screens cannot be seen from any of these sources. Absence below means "not found in public sources", not proof that the feature is missing.

## Verdict by feature

| Feature | Exists at UC? | Evidence | Grade |
|---|---|---|---|
| Service-due reminders (AC, pest, cleaning) | Not found | No mention in either store listing (2, 3), in news (5) or in the teardown (1). Customer reviews mention notifications only for bookings, payments and cancellations (4). | absence in public sources |
| Device-side service tracking | Yes, Native RO purifier only | Both listings describe IoT tracking of water and filter quality (2, 3). It covers one owned product, not the household. | listing text |
| Cross-category "what is due at home" view | Not found | Not in either listing (2, 3) or the teardown (1). Single-category cadence booking exists at Pronto and Yes Madam, not UC (1). | absence in public sources |
| Household device list that feeds fault advice | Not found | Neither store listing nor a fresh web search (5, 10 Dec 2026; UC pages blocked) mentions saving the appliances in a home. The only device-side feature is Native RO tracking (2, 3). | store listings + search |
| Request the same professional again | Partly | An FAQ answer on UC service pages (1, search snippet). Some customers say they cannot rebook a professional they liked (4). | search snippet + reviews |
| Self-serve AI triage ("describe the problem, get told whether a pro is needed and which") | Not found | No UC source describes one (5). UC's published AI use covers support chatbots (85–90% of queries resolved by bots, vendor write-up), photo-based quality checks, and a voice assistant for service professionals (5). | absence in public sources |
| Paid at-home diagnosis ("Plumber consultation", "Electrician consultation") | **Yes** | UC city pages list a ₹49 visit of 35–45 minutes. The professional assesses the problem on arrival and quotes before work starts (5, search snippets). Reviews mention paid inspection visits for geysers and RO purifiers (4). | search snippet + reviews |
| AI customer support | **Yes** | Store reviews that complain about an AI or chatbot support agent rose from about 1–6 a month before September 2026 to 46, 56 and 34 a month in September–November 2026 (4, keyword count). Store reviews in the corpus also rose about sevenfold in September, so the rise in complaints is roughly proportional to volume. The Q1 FY27 coverage credits AI-led support savings for margin gains (5). | keyword count (unvalidated) + press |

## What this means for the two MVP directions

- **Planner (service-due list and reminders):** no overlap found with any UC feature. Precedents for single-category cadence exist at Pronto, Yes Madam, AMCs and device alarms. Its novelty claim, a cross-category household view, still stands in public sources.
- **Triage at the moment of need:** partly overlaps with UC's ₹49 consultation.
  - **What UC does:** UC's answer to "I don't know what's wrong" is to book a paid professional visit.
  - **What triage would add:**
    1. It is free and instant, before any booking.
    2. It can say "you don't need a professional", or give a safety step.
    3. It routes to the right trade, or to the consultation when diagnosis truly needs a visit.

    It would sit in front of the consultation, not replace it.
  - **Customer reaction to UC's AI:** UC already runs an AI support bot, and reviews resent it. Any AI surface we propose must be clearly distinct from post-booking support. Distrust of UC's bot is a desirability risk to test with customers.
- **External precedent for triage:** Thumbtack (US) replaced search with an AI flow in 2026. The customer describes the problem in plain language, adds photos and answers questions, and the AI matches professionals (Fast Company; Thumbtack guide, 30 Apr 2026). This is precedent for the concept card. It also means the idea is not new globally, only in this market.

## Still unverifiable from our side

Logged-in app screens are not visible to us. These include notification settings, the search box behaviour, the post-job screen, and any "book again" or "due soon" prompts. A five-minute look by someone with the app installed would close this.

## Sources

- https://apps.apple.com/app/id1032480595 (and the iTunes lookup API for the same id)
- Google Play listing `com.urbanclap.urbanclap` (via google-play-scraper)
- https://www.microsoft.com/en-in/aifirstmovers/urban-company
- https://bestmediainfo.com/urban-companys-customer-marketing-spend-hits-rs-80-cr-india-services-near-flat-at-rs-25-cr
- https://www.thumbtack.com/guide/content/a-first-look-at-our-new-ai-powered-experience
- https://www.fastcompany.com/91534514/
- UC city listing pages showing ₹49 consultations, seen only as search summaries and not fetched: https://urbancompany.com/mumbai-electricians-mulund-west, https://www.urbancompany.com/delhi-ncr-electricians-sector-49-gurgaon
