# Redaction check: missed private-person names

## Method

A fixed-seed sample of 400 records was drawn from the 20,896-record corpus (seed 20261210, Python `random.sample` over the `web/engine/engine.json` records). Each record has fields i, src, title and text. All 400 were read in full, and a regex scan for capitalised mid-sentence words, honorifics (ji, didi, bhaiya), digit runs, handles and emails was used as a cross-check.

A MISSED NAME is a first name, surname or nickname of a private individual left unmasked in title or text. This covers service professionals, customers, family members, support agents, name-like handles, and Devanagari or Hinglish address forms.

Not counted: public figures and fictional characters, brands and apps, places, deities, product models, generic words that happen to be names, and "[name]" itself. Unclear cases are listed as borderline.

## Counts

| Measure | Value |
|---|---|
| Records with at least one masked [name] | 38 |
| Masked [name] spans (case-insensitive) | 62 |
| Records with at least one missed name | 1 (i=354) |
| Missed name spans | 1 |
| Borderline cases | 1 (i=21) |
| Other identifiers (phone, email, order or booking ID, flat address) | 0 |

The other-identifier check found only masked placeholders (`<phone>`, `<email>`, `<user>`, `<url>`). Three third-party posts name a society, PG or residency with a locality (i=40, 209, 335). These are not flat-level addresses, so they are not counted. The masker also over-masks. Some places (a Hauz Khas fragment, Hyderabad localities) and generic words became "[name]", which inflates the masked count and therefore recall.

## Estimates (Wilson 95%, python3)

| Estimate | Value | 95% interval |
|---|---|---|
| Span recall = 62 / (62 + 1) | 98.4% | 91.5% to 99.7% |
| Records with a missed name = 1 / 400 | 0.25% | 0.04% to 1.40% |

If the borderline case were counted as a miss, the record share would be 2 / 400 = 0.5%, with an upper bound of about 1.8%.

## Missed and borderline cases

| Record i | Source | Name (masked) | Context | Status |
|---|---|---|---|---|
| 354 | reddit | R*** | "confirmed with *** that [name] had cancelled" | Missed. A support agent or other private person. |
| 21 | play | H*** | "poor and *** has any customer service" | Borderline. Probably a typo for "hardly"; could be a name. |

## Verdict

The bar is no more than 1% of records holding a missed private name, judged on the upper bound of the 95% interval for "records with a missed name" being 2% or lower, or zero misses in 400. The upper bound is 1.40%, which is at or below 2%.

**PASS.**

Caveat: with one miss the interval is wide. A sample of 400 cannot rule out a true rate near 1.4%. Only the zero-miss route would have been unconditional.

**Follow-up (10 Dec 2026).** The one missed name (record i=354, a support agent's name) was masked by hand in `data/clean/engine_corpus_redacted.jsonl`, `site/engine.json` and `web/engine/engine.json`. A re-run of `redact.py` would restore it unless the LLM pass catches it, so re-apply this mask after any re-run.
