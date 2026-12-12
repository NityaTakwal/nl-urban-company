# Review r1: 03_engine collectors, clean, split, volumes (checker)

Reviewer: code-reviewer subagent (read-only; saved by the orchestrator because the reviewer had no write tool). Scope: collectors/*.py, clean.py, split_pool.py, volumes.py, run_collect.py, README.md, source_register.md, plus read-only greps over data/raw and data/clean. Counts come from ripgrep, not Python, and are approximate.

Summary: High 4, Medium 10, Low 10. Resolution status for each finding is in the "Fix log" at the end.

## Required checks

| # | Check | Result |
|---|---|---|
| 1 | Split stability and leakage | No leak now. H4; M10, L8 related |
| 2 | Cross-source dedup | Exact-normalised only. M9 |
| 3 | YouTube prefilter | H3 |
| 4 | Date window | H1 |
| 5 | Banned domains | Clean. No request to urbancompany.com, the UC API or any logged-in page. Trustpilot path constant is passed to `can_fetch` only, never fetched. Four YouTube videos are UC's own channel (youtube.com, allowed, brand-owned content) |
| 6 | Salt and author hashing | M5, L2. Play/App Store `author_hash` null by design (7,422 records); no raw usernames reach clean outputs |
| 7 | PII | M1, M8, L1 |
| 8 | `mentions_uc` | H2, L4, L10 |
| 9 | Play star windows | M2 |
| 10 | Reproducibility | M4, M5, M6 |
| 11 | Short-record drop | M3 |
| 12 | Robots and terms | L5, M7; otherwise sound |

## HIGH

- **H1 Date window not enforced for App Store and YouTube** (`clean.py`, `collectors/appstore.py`, `collectors/youtube.py`). 260/585 App Store records (earliest 2017) and 604/1,578 YouTube records (earliest 2019) predate 2024-11-01, about 6.7% of the corpus, while volumes.md claims a 2024-11 window. YouTube `created_at` is derived from "N years ago" and anchored to the collection day, so it has year precision. Fix: one window filter in clean.py for all sources with a drop stat; treat YouTube dates as approximate.
- **H2 `mentions_uc` inflated by thread/video title** (`clean.py` `mentions_uc`, `volumes.py`). YouTube shows 100% because every video title contains the search term; text-only is about 14%. Headline 27.7% would be about 17% text-only. Reddit replies under UC-titled posts are flagged too. Fix: separate text-only and title flags; report text-only.
- **H3 YouTube title prefilter drops on-topic comments** (`clean.py` `OFFTOPIC_VIDEO`). Native hardware, IPO and case-study videos were dropped by title keyword; a 74-comment sample shows most Native comments are UC service and after-sales experience ("No service in warranty", "technician not come till date"). Estimated 30–45% of the 1,164 dropped comments are on-topic. Fix: decide scope explicitly; tag by video topic instead of dropping; log drops.
- **H4 Eligibility can flip, moving threads from engine to pool** (`split_pool.py`). Hash assignment is stable but `eligible()` depends on comment counts and lengths that change on re-collection. A thread can move into the pool after the engine has used it. Fix: append-only pool manifest; once a unit is assigned it stays assigned.

## MEDIUM

- **M1** Spam regex runs after phone stripping, so "call me <phone>" solicitation spam survives (24 YouTube records, near-duplicate variants from 3 authors). Fix: run spam check on raw text; drop authors with repeated near-identical comments.
- **M2** Play star pulls cover different windows: 1-star from 2026-09-09, 5-star from 2026-08-26, 2–4 star from 2024-11-01. Clean mix 25/15/15/23/22 vs the store histogram 2.9/0.4/1.1/9.4/86.2. Fix: cut to the common window for any rating or time analysis; derive the note from data.
- **M3** Under-20-character drop removes 31% of Play reviews and is not neutral by star (5-star 3,200 raw vs 1,523 kept; 1-star 1,800 vs 1,661). Short texts carry signal ("the worker stole", "Too costly"). Fix: keep short records with a flag; split empty vs short.
- **M4** `collected_at` for store reviews is set at clean time, so outputs change on every `--skip-collect` run and file hashes cannot verify reproducibility.
- **M5** Salt silently regenerated if `.env` is missing; all author hashes change with no error. Fix: store a salt fingerprint and check it.
- **M6** Reddit `END = today + 1` feeds the cell cache key, so cells re-run after midnight; raw files are overwritten without a manifest. Fix: pin END; write a raw manifest with sha256.
- **M7** source_register.md counts are stale after the split change; video count and drop description are wrong.
- **M8** Named service professionals and phone fragments remain in clean text (rough 100–200 records); `source_url` slugs and `thread_title` are not scrubbed; `tagging/llm.py` sends corpus text to Gemini and OpenAI. Fix: tiered redaction (cue and honorific regex, then NER on hits, then a precision/recall sample), scrub titles, flag redacted records.
- **M9** Exact dedup across sources merges distinct users with identical short reviews ("Very good service") and can drop a Reddit post while keeping its comments. Fix: dedup within source; cross-source only for longer texts; never drop a post with comments.
- **M10** No author-level isolation between pool and engine; the same person can appear in both. Not measured.

## LOW

- **L1** Phone regex misses 4-6 digit grouping, matches price ranges like 60000-80000, and mangles digits inside image URLs.
- **L2** `author_hash` is pseudonymous; `source_url` carries public comment ids. README should say "pseudonymised"; strip ids in any public export.
- **L3** Timezones: Play naive local times and App Store offsets are both cut to `[:19]+"Z"`.
- **L4** play.py treats bare "uc" as a mention while clean.py needs service context; about 8 play_alt records are probably not about UC.
- **L5** `urllib.robotparser` ignores wildcards; AI-crawler blocks not checked; verdicts stored only in gitignored raw. Skipping the sites remains the conservative and correct outcome.
- **L6** Play loop breaks silently after 5 failures; truncated pulls recorded as complete.
- **L7** Records with `[deleted]` authors are dropped although they are real user content.
- **L8** Reddit pooled 32 of 185 eligible units (17%) vs the 25% target; probably chance. Report realised fractions.
- **L9** Hard-coded explanatory note in volumes.py; README pacing and window descriptions stale.
- **L10** `mentions_uc` misses "Urban Co", "UrbanCo", Devanagari spellings and typos; bare "UC" with any service word over-matches.

## Not verified by the reviewer
Author overlap between pool and engine; near-duplicate leakage across pool and engine; exact YouTube false-positive rate; Reddit pagination ties at page boundaries; `tagging/llm.py` beyond its outbound URLs.

## Fix log (orchestrator)

| Finding | Status | What changed |
|---|---|---|
| H1 | fixed | `clean.py` drops records before 2024-11-01 for every source (`drop_out_of_window`); YouTube kept only from 2025-11-01 and flagged `date_precision=approx_year` |
| H2 | fixed | `mentions_uc` is text-only; `thread_mentions_uc` carries the title signal; volumes.md reports text-only (all sources 10.2%) |
| H3 | fixed | no title-based drop; every YouTube comment carries `video_topic`; relevance is decided per comment by the tagger |
| H4 | fixed | `split_pool.py` keeps an append-only `pool_manifest.json`; a unit's side is frozen when first seen |
| M1 | fixed | spam regex runs on raw text; authors with ≥3 phone-number comments dropped (`drop_spam_repeat_author`, 83 YouTube) |
| M2 | deferred to analysis | any rating or time claim uses the common window 2026-09-09 onward; the store histogram is the reference distribution |
| M3 | fixed | only empty texts dropped; short texts kept with `short=true` |
| M4 | fixed | store `collected_at` from the raw file time; volumes.md has no timestamp |
| M5 | partly | salt fingerprint written to `clean_stats.json`; not yet enforced |
| M6 | fixed | Reddit `END` pinned to 2026-11-29 |
| M7 | fixed | source_register.md counts and YouTube description refreshed |
| M8 | partly | regex-tier redaction of cue-marked names, honorific names, `<Name> ji/bhaiya/...`; URLs replaced before phone matching; `pii_redacted` flag. NER tier and a precision/recall sample still to do before any quote export |
| M9 | fixed | store reviews deduped only when ≥40 normalised chars; other sources within source, cross-source only when long; posts never dropped |
| M10 | fixed | measured 2026-11-29: 329 of 2,050 Reddit pool authors (16%) and 50 of 157 YouTube pool authors (32%) also post in the engine corpus. The thread split stays frozen (H4). `split_pool.py` writes `persona_pool_independent.jsonl`, which drops pool records whose author appears in the engine (Reddit 3,118 → 2,576, YouTube 213 → 113), and persona building reads only that file. Store reviews carry no author hash, so their overlap cannot be measured; this is a stated limit |
| L1 | fixed | phone matcher needs a 10/11/12-digit phone shape, skips currency-prefixed numbers and URLs |
| L7 | fixed | `[deleted]` authors kept with a null hash |
| L2–L6, L8–L10 | accepted | known limits; L10 variants partly added to `UC_RE` |
