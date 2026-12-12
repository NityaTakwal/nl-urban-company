# Deploying the web root to Vercel

One Vercel site serves everything under `web/`:

| Path | What |
|---|---|
| `/engine/` | the discovery engine (static page + `summary.json`, `opportunities.json`, `engine.json`) |
| `/app/` | placeholder for the AI assistant (built separately) |
| `/log/` | placeholder for the evidence page |
| `/api/tag` | Python serverless function: tags one pasted post with Gemini |
| `/` | redirects to `/engine/` |

## Before any public deploy

1. **Redaction check (M8): passed on 10 Dec 2026.** In a random sample of 400 records, 1 had a missed name, which is 0.25% (95% interval 0.04% to 1.4%), against a bar of at most 2%. Span recall was 98.4%. That one name is now masked by hand. Details are in `03_engine/redaction_check.md`. `web/engine/engine.json` is no longer gitignored, so a Git import ships it.
2. **Do not rebuild the data before deploying** unless you have to. If you re-run `03_engine/redact.py` and `03_engine/site/build.py`, re-apply the hand mask listed in `redaction_check.md` afterwards.

## Steps

1. In Vercel, choose **Add New… → Import** and pick this Git repository.
2. Set **Root Directory** to `web`. Framework preset: **Other**. Leave the build and output settings empty (there is no build step).
3. Under **Environment Variables**, add:
   - `GEMINI_API_KEY`: the Gemini key. Paste it only into Vercel, never into a file in the repo.
   - `OPENAI_API_KEY`: the OpenAI key (used as the fallback model).
   - `TAG_DAILY_CAP`: the most tagger calls per day, for example `200`.
   - `AGENT_DAILY_CAP`: the most Fault Check calls per day, for example `500`.
4. Click **Deploy**.

**Note on `engine.json`.** A Git import deploys only**Note on `engine.json`.** It is committed with the rest of `web/`, so a Git import serves the Explore tab's posts. Commit it before the first deploy, or the Explore tab shows only its short notice.

y `.env` out of the upload.

## Check the deployed site

1. **No personal name in the URL.** Vercel builds addresses from the site name and the team name, e.g. `name-team.vercel.app`, and preview links add a hash.
   - Open **Settings → Domains**. Make sure the production address contains no personal name.
   - Rename the site, or add a neutral domain, if it does.
   - Check one preview link as well: it carries the team slug.
2. Open `/engine/`. The three headline numbers should appear within a second or two.
3. Open **Try the tagger** and click one example. Tags should appear in a few seconds.
4. Confirm the key stays secret: open the browser's developer tools, then the **Network** tab. Requests to `/api/tag` must not contain the key.

## Limits and what they protect

- **Per visitor:** 10 tag requests per 10 minutes.
- **Site-wide:** `TAG_DAILY_CAP` model calls per day (UTC). Repeated identical posts are answered from memory and do not count.
- **Post length:** at most 2,000 characters.

These counters live in memory, so they are best effort. Each warm serverless instance keeps its own count, and a cold start resets it. The hard backstop is the Gemini key's own quota, so set a quota or budget alert on the key in Google AI Studio.

## Local run

From the repo root: `.venv/bin/python web/dev.py`, then open http://127.0.0.1:8765/engine/.

The dev server reads `.env` from the repo root, so the key stays on the server side, exactly as on Vercel.
