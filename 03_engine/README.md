# 03_engine: collection layer

Collects public voice-of-customer data about Urban Company (UC) home services, cleans it into one corpus, and sets aside a pool of
posts to build the agent-run personas used in concept tests. An AI tagger codes the remaining posts on a fixed codebook, and the
tagger is scored against hand labels before any number is used. Nothing here fetches urbancompany.com, the UC app or any
logged-in page.

## Run everything

```bash
python3 -m venv .venv && .venv/bin/pip install -r 03_engine/requirements.txt
.venv/bin/python 03_engine/run_collect.py            # collect -> clean -> split -> volumes
.venv/bin/python 03_engine/run_collect.py --skip-collect          # rerun only clean/split/volumes on existing raw data
.venv/bin/python 03_engine/run_collect.py --only play,appstore    # subset of collectors
```

Run from the repo root. First run creates `AUTHOR_SALT` in the gitignored `.env` (append-only, never printed). The Reddit step
is slow by design (the Arctic Shift API throttles; collector paces at ~3 s/request and caches every cell, so an interrupted
run resumes). `RETRY_PARTIAL=1` retries date windows the archive could not serve.

## Layout

| path | purpose |
|---|---|
| `collectors/play.py` | Google Play reviews (UC app, star-stratified) + alt-app reviews that mention UC |
| `collectors/appstore.py` | Apple App Store customer-reviews RSS JSON (India) |
| `collectors/reddit.py` | Arctic Shift API; query family a (UC mentions) and b (silent-non-returner traces) |
| `collectors/youtube.py` | yt-dlp comments on searched UC/home-service videos |
| `collectors/reviewsites.py` | robots.txt verdicts for Trustpilot / consumercomplaints.in / MouthShut (records the decision; skips if not clearly permitted) |
| `collectors/common.py` | shared helpers (OS trust store, backoff, paths) |
| `clean.py` | raw -> `data/clean/corpus.jsonl` |
| `split_pool.py` | `persona_pool.jsonl` (set aside for agent-run personas) + `engine_corpus.jsonl` |
| `codebook.md` | field definitions, pass rules, validation results and coded-sample estimates |
| `tagging/` | tagger prompts (v0 to v3), output validator, the 2,000-post tagger run |
| `golden/` | hand-label gold builder, scoring and estimate scripts, score and estimate JSON |
| `volumes.py` | writes `volumes.md` |
| `source_register.md` | source, endpoint, method, access date, access basis, record counts |

`data/raw/` is gitignored. `data/clean/*.jsonl` carry no usernames (author = `sha256(AUTHOR_SALT + username)[:12]`), phone numbers or emails.

## Corpus schema (`data/clean/corpus.jsonl`)

`id, source, source_url, parent_id, created_at, collected_at, author_hash, rating, text, lang_guess, thread_title, mentions_uc,
query_family, length_chars` plus two helper fields: `kind` (review/post/comment/reply) and `thread_id` (the holdout unit).
`source` in {play, appstore, play_alt, reddit, youtube}. `query_family`: reddit `a` (UC-mention query) or `b` (service/vendor query);
`store_review`, `alt_switching`, `youtube_search` otherwise. `lang_guess`: en / hi / hinglish / other (wordlist heuristic, not a classifier).
`mentions_uc`: regex on text (+ thread title for Reddit/YouTube); bare "UC" counts only next to service-context words.

## Cleaning rules

Drop: removed/deleted, AutoModerator and `*bot` authors, bot boilerplate, texts < 20 chars (after PII stripping), spam
(3+ URLs, URL-only, promo/phone-contact patterns, long character runs), exact duplicates (case/punctuation-normalised). Keep Hinglish.
Strip: Indian and 10-12 digit phone numbers, emails, `u/name` and `@handle` mentions. Play `userName`/`userImage` are never stored.

## Pool split (`split_pool.py`)

Unit = thread: Reddit `link_id` (post plus all its comments); YouTube top-level comment plus its replies; reviews = the review.
Eligible units: Reddit thread with >= 3 comments (or any record >= 600 chars); YouTube chain with >= 1 reply (or >= 600 chars);
review >= 400 chars. 25% of eligible units per source are sampled with seed 20261128. Pool = all records in sampled units, set aside to
build the agent-run personas used in concept tests; engine corpus = everything else, so no pooled thread leaks into the engine. Stats in
`data/clean/split_stats.json`.

## Tagging and validation

The engine corpus is coded on about 17 fields defined in `codebook.md`. Three post sets are labelled by hand and carry the validation.

| Set | Posts | Use |
|---|---|---|
| Tuning set | 40 | Choose the tagger and write the prompt. Never reported as accuracy. |
| Held-back test set | 70 | Score the tagger once, per field, against the pass line in `codebook.md`. |
| Coded sample | 300 | Estimate population shares (trigger, rebook status, drivers, category). Not a tagger test. |

**Gold.** One labeller, the owner, labels every post in all three sets in a blind labelling tool: the tool shows the post and its context
only, never tagger output, and every field starts at the codebook default. There is no second human labeller, so there is no
human-to-human agreement figure. The labels are `golden_set/labels/engine_{heldback,coded,tuning}.json` (parsed by
`golden_set/parse_labels.py`). `golden/build_gold.py` writes them to `data/golden/{test_gold,sample_gold,tuning_gold}.jsonl`.

**Tagger.** `gemini-3.5-flash-lite`, prompt v3 (`tagging/prompt_v3.md`). A field gets a non-default value only with an evidence span
copied from the post (`tagging/validate.py`).

**Scores.** The tagger's output on the held-back posts (`data/golden/test_tags_*.jsonl`) is compared with the hand labels per field:
accuracy on the field's denominator, majority baseline, Cohen's kappa, positive precision and recall. A field passes if accuracy is at
least 0.80, beats the majority baseline, positive precision and recall are at least 0.70, and there are at least 10 gold positives.
Four of 17 fields pass: `target_brand`, `uc_use_shown`, `topic`, `city`.

**Estimates.** Shares among UC customers come from the hand-labelled 300-post coded sample, per star band, with a Play-weighted pooled
store figure and Wilson 95% intervals (`golden/estimate_sample.py`).

```bash
python3 03_engine/golden/build_gold.py                      # hand labels -> gold files
.venv/bin/python 03_engine/golden/score_golden.py score --set test   # golden/test_scores.json
.venv/bin/python 03_engine/golden/score_golden.py score --set dev    # golden/golden_scores.json (tuning set)
.venv/bin/python 03_engine/golden/estimate_sample.py        # golden/sample_estimates.json
.venv/bin/python 03_engine/tagging/tag_sample.py report     # tagging/sample2000_counts.json
```

## Known limits (details in `volumes.md`, `source_register.md`)

- Apple RSS caps at ~500 reviews per sort order; Play 1-star and 5-star "newest first" pulls cover only the latest weeks/months once ~1,500 usable texts are reached.
- Arctic Shift throttles hard (about 10 requests/minute, text search often times out). The Reddit collector is time-boxed (`REDDIT_BUDGET_MIN`, `REDDIT_THREAD_BUDGET_MIN`), caches every search cell and resumes on rerun: `python 03_engine/run_collect.py --only reddit` repeatedly (or on a quieter day) fills more subreddits/terms. Current coverage is r/bangalore and r/mumbai only; treat Reddit as a floor. Comment-body search is not used; comments come from full-thread fetches.
- Reddit public `.json` returned 403 here; Trustpilot and consumercomplaints.in blocked robots.txt; MouthShut carries AI-use content signals. All skipped, none bypassed.
- Public posts over-represent complaints; silent non-returners leave no trace except indirectly (family `b`).
- `mentions_uc` for YouTube is inflated by the thread (video) title; use `thread_title` and `text` separately downstream if needed.
