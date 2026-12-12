# Category repeat cycles vs the 90-day window

Access date: 2026-11-28. Almost all intervals come from vendor blogs with a commercial interest; none is independent research. Evidence grades: `fetched` or `search-snippet` (see teardown_inventory.md). "Window" classes: inside (typical gap < ~75 days), borderline (about 60-120 days), outside (> ~120 days or no fixed cycle).

## Cycle table

| category | typical repeat interval | sourced / assumed | source URL | grade | vs 90 days |
|---|---|---|---|---|---|
| Deep / home cleaning | 3-6 months (NoBroker apartments); 3-4 months (Indian cleaning blog); 6-12 months (US sources). Range 3-12 mo | sourced (vendor) | https://www.nobroker.in/blog/how-to-deep-clean-apartment ; https://www.aquuamarine.com/blog/?p=1115 ; https://www.angi.com/articles/how-often-deep-clean-house.htm | search-snippet | borderline to outside |
| Bathroom / kitchen cleaning | Kitchen 3-6 mo, quarterly if heavy cooking (NoBroker); no India source for bathroom, assumed same as kitchen | kitchen sourced; bathroom assumed | https://www.nobroker.in/cleaning-services/home-cleaning-tips/kitchen-cleaning/ | search-snippet | borderline |
| Sofa / carpet cleaning | 6-12 mo (Homes & Gardens: depends on pets or children); 3-4 mo for pets/kids and 12-18 mo light use appear in other non-India snippets. Range 3-18 mo | sourced (non-India) | https://www.housedigest.com/786775/heres-how-often-you-need-to-clean-your-sofa ; https://www.homesandgardens.com/solved/how-often-should-you-clean-a-couch | search-snippet | outside (borderline for pets/kids) |
| Pest control (general) | Quarterly standard; treatment effective 60-90 days (Rentokil India); 4-6 mo or 6 mo for low-risk (ServiceSutra, HiCare); cockroach every 2-3 mo in spring/summer | sourced (vendor) | https://www.rentokil-pestcontrolindia.com/blog/pest-solutions/how-long-should-a-pest-control-treatment-last ; https://hicare.in/blogs/home-pest-control/how-often-should-you-get-general-pest-control-for-your-home | search-snippet | borderline. Caution: follow-up visits inside a treatment may count as redo/warranty and be excluded from the metric |
| Termite | Annual inspection; preventive treatment every 3-5 yrs | sourced (vendor, Delhi firms) | https://www.enviroindia.in/blog/?p=1632 | search-snippet | outside |
| AC service and repair | Twice a year (pre- and post-summer) and at least every 6 months per brand blogs; annual deep clean. Singapore UC blog says 3 months for 4-8 h/day use (non-India, not used for the window) | sourced | https://www.haier.com/in/blogs/how-often-should-you-service-your-air-conditioner.shtml ; https://www.croma.com/unboxed/how-often-should-one-service-an-ac | search-snippet | outside for a single season; the 2-per-year cycle is about 6 months |
| Appliance repair (washing machine, fridge, geyser etc.) | No fixed cycle; reactive. Maintenance guidance: monthly self-clean; fridge professional servicing every 6-12 months (single vendor blog, corrected per r1); OEM AMC plans are 1-2 yr contracts | partly sourced, mostly reactive (assumed) | https://www.mannubhai.com/blog/how-often-service-refrigerator ; https://www.godrejenterprises.com/support/appliances/washing-machines/amc | search-snippet | outside |
| Electrician | Reactive. India guide: periodic inspection "every few years (sooner for older homes)", citing IS 732:2019; the 3-5 yr / 2-3 yr figures are US/vendor | reactive (assumed); inspection sourced weakly | https://www.studiomatrx.org/guides/home-electrical-maintenance-guide-india ; https://blog.se.com/buildings/retail/2019/09/13/how-frequently-you-should-get-your-electrical-fittings-checked | search-snippet | outside / no cycle |
| Plumber | No frequency source found | reactive (assumed) | none | unverified | outside / no cycle |
| Carpenter | No frequency source found | reactive (assumed) | none | unverified | outside / no cycle |
| Painting | Asian Paints guide: interior 7-10 yrs, exterior 5-10 yrs. Berger: exterior 4-5 yrs, no fixed interior rule. Redseer (in UC RHP, per review r1): high-income households repaint/upgrade every 3-5 yrs. Both outside 90 days | sourced | https://www.asianpaints.com/guides/home-painting-guide.html ; https://www.bergerpaints.com/blogs/heres-how-often-you-should-paint-a-room | search-snippet | outside |
| Women's salon | About every 20 days for facial, hair removal, pedicure, manicure (BeauPal.com 2015-16 vendor-platform survey via IANS; not haircuts; dated); US all-beauty average about 3 months is context only | sourced (dated) | https://www.business-standard.com/article/news-ians/men-increasingly-availing-salon-services-survey-116092500571_1.html | search-snippet | inside (India figure) |
| Men's salon / grooming | India: average visit about once in 30 days (same IANS/BeauPal survey, per review r1; dated, vendor). Context only: US 2015 study 3.8-5.1 weeks (URL not re-verifiable), blogs 4-6 weeks | sourced (India, dated) | https://www.business-standard.com/article/news-ians/men-increasingly-availing-salon-services-survey-116092500571_1.html | search-snippet / reviewer-verified | inside |
| Massage / spa | No standard interval: the cited Healthline page says there are no standard guidelines. The "once or twice a month" range came from other non-India sources in the search and is not attributed to Healthline | unverified / assumed | https://www.healthline.com/health/pain-relief/how-often-should-you-get-a-massage | search-snippet | unknown; discretionary, so inside to outside |
| Water purifier service | Kent: sediment and carbon filter at least yearly; alarm at about 700 h; RO pre-filter 3-4 months (third-party); 6-12 months general; Native claims 2-3 yr no service | sourced | https://www.kent.co.in/blog/maintaining-your-ro-water-purifier/amp ; https://apps.apple.com/app/id1032480595 | search-snippet / fetched | pre-filter borderline; the rest outside |

Count: 15 rows in the table (termite is a sub-row of pest; 14 distinct categories). Of the 14 categories, 10 have a cited interval or range (massage now unverified, so 9 firm); plumber and carpenter have none (assumed reactive); electrician and appliance repair are reactive with weak guidance.

## Implication for the 90-day metric
- Only salon, grooming, and possibly massage have sourced cycles that land inside 90 days. Pest and kitchen/bathroom cleaning are borderline. Most home categories (AC, sofa, purifier, deep clean, painting) cycle at 6 months or longer, so a same-category return inside 90 days is unlikely; a completed anchor in those categories converts mainly through a different category.
- Reactive categories (plumber, electrician, carpenter, appliance repair) return on a breakage event, not a calendar; the cycle cannot be sourced.
- Redo, warranty claims and refunded bookings are excluded, so pest follow-ups and 30/90-day guarantee visits (inventory, UC guarantee row) do not count.
- Company data point: see uc_disclosures.md D01-D03 and the UC RHP retained-NTV chart (FY23 76.46%, FY25 81.98%, 3M FY26 85.67%). These are NTV shares by cohort, not a 90-day rate; no official 90-day figure was found.

## Seasonality in India

| season | category | evidence | grade |
|---|---|---|---|
| March-April (pre-summer); October (post-season, unverified) | AC service | The cooling-insights guide advises service in March-April and avoiding the May-June rush. October (post-season) service advice is on neither cited page: unverified, treated as an assumption. digit.in reports 5-15% peak-season price rises, not 30-50%. | search-snippet; https://coolinginsights.com/guides/ac-maintenance-calendar ; https://www.digit.in/how-to/general/how-to-book-ac-service-online-before-the-seasonal-price-hike-complete-guide.html |
| Monsoon (June-September) | Pest control (mosquito, cockroach, rodent, bed bug); electrical/plumbing leakage checks | Rentokil and HiCare monsoon pest content (vendor claims); housing.com guide on electrical fittings in monsoon. No independent demand data. | search-snippet; https://www.rentokil-pestcontrolindia.com/blog/pest-solutions/monsoon-pest-control-expert-tips-to-protect-your-home-by-rentokil- ; https://housing.com/news/checking-electrical-fittings-during-monsoon |
| Pre-Diwali (October-November) | Deep and kitchen cleaning; instant help | Inc42 (27 Oct 2025, unnamed sources): instant home services segment about 8 lakh transactions in October 2025; Urban Company about 4.5 lakh across four cities (scope unstated, not labelled InstaHelp); Snabbit volume doubled. UC publishes a Diwali cleaning guide. | fetched (Inc42): https://inc42.com/features/urban-company-snabbit-pronto-festive-diwali-frenzy-quick-services ; https://www.urbancompany.com/ar/blog/ultimate-diwali-cleaning-guide |
| Year-end (December) | Cleaning (Bengaluru) | Deccan Herald headline reports demand peak for year-end cleaning. | search-snippet: https://www.deccanherald.com/india/karnataka/bengaluru/demand-peaks-in-bengaluru-for-year-end-cleaning-3842895 |
| Wedding season (about Nov-Feb, varies by region) | Women's and men's salon | No source found. Assumed. | assumed |

Implication: a customer whose anchor is in a seasonal month (AC in March-April, cleaning in October) has a next seasonal trigger 6 months away, outside the window, but a cross-category trigger (e.g. Diwali cleaning after October AC) may fall inside it. This is a hypothesis, not tested here.

## Open issues
- No independent (non-vendor) interval sources; India-specific salon data is from 2015-16.
- Plumber, carpenter: no source; electrician and appliance repair: reactive only.
- Wedding-season salon seasonality: assumed.

## Revisions after review r1

| finding | action |
|---|---|
| R1-09 | Fixed: Inc42 4.5 lakh labelled as the article does (Urban Company, scope unstated, unnamed sources). |
| R1-10 | Fixed: Healthline attribution corrected; massage marked unverified/assumed. |
| R1-11 | Fixed: India men's figure (30 days) is primary; US figure is context; dated/vendor caveats kept on both salon rows. Men's figure taken from reviewer's reading; I had seen only a truncated snippet. |
| R1-12 | Fixed: weaker bullet replaced with pointer to uc_disclosures.md and RHP chart. |
| R1-14 | Fixed in painting row: Redseer 3-5 yrs (high-income) added next to Asian Paints; both outside 90 days. Taken from the review, RHP not re-opened by me. |
| R1-22 | Fixed: sofa, electrician and AC wording tightened. AC row no longer asserts October advice from the cited page; October advice came from another snippet (digit.in) and the 30-50% claim stays unverified. |
| R1-23 | Fixed: recount (15 rows, 14 categories). |
| R1-24 | Fixed: fridge range is 6-12 months. |
| R1-01, R1-02, R1-13, R1-15 to R1-21 | Not applicable to these two files (uc_disclosures.md). |
- R1-22 (verify pass): October advice marked unverified; price-rise figure corrected to digit.in's 5-15%; fixed by the orchestrator.
