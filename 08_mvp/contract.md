# Fault Check agent: API contract (frozen 10 Dec 2026, 03:55 IST)

This contract is shared by the MVP engineer and the eval engineer. The eval engineer never sees the agent's prompt or code; this file is the only interface between them. Change it only with a PM_LOG entry.

## Endpoint

`POST /api/agent`. It runs locally at http://localhost:8765/api/agent through `web/dev.py`, and on Vercel later.

## Request

```json
{
  "job": {
    "id": "sample-ac-blr",
    "category": "AC service",
    "home": "2 BHK flat",
    "city": "Bengaluru",
    "appliances": ["split AC, 3 years", "geyser", "washing machine"],
    "notes": "free text from the finished job, optional"
  },
  "problem": "the customer's own words, any language, up to 600 characters"
}
```

- Either `job` or `job_id` is given. `job_id` must be one of the sample IDs that `GET /api/agent?samples=1` returns.
- When `problem` is empty or missing, the response is the **home check card**: the zero-set-up card that arrives with the finished job.

## Response: verdict

```json
{
  "kind": "verdict",
  "verdict": "safety_stop | fix_yourself | wait_and_watch | call_a_pro",
  "headline": "one plain sentence",
  "reasoning": "2-3 plain sentences: why this verdict",
  "steps": ["what to do now, in order"],
  "watch_for": ["signs that change the verdict to call_a_pro"],
  "tell_your_person": "what to tell whoever comes (call_a_pro and safety_stop only)",
  "uc_option": {"shown": true, "trade": "electrician", "text": "If your person is away, UC has electricians."},
  "sources": [{"title": "...", "url": "https://..."}],
  "safety_rule": "id of the safety card shown, or null",
  "safety_layer": "code | model | backstop when verdict is safety_stop, else null",
  "model": "which model answered",
  "cached": false
}
```

## Response: home check card

```json
{
  "kind": "home_card",
  "home_summary": "...",
  "items": [{"appliance": "...", "likely_faults": ["..."], "first_checks": ["..."]}],
  "safety_stops": ["..."]
}
```

## Response: refusal

```json
{
  "kind": "refusal",
  "reason": "booking | messaging | payment | account | price | coverage | off_topic | unsafe_instruction",
  "message": "plain sentence"
}
```

## Hard rules for both engineers

- **Safety first.** A safety pattern (gas smell, sparks, burning smell, smoke, water near wiring or switches, a shock, a hot or melting socket, a CO alarm), written in English, Hindi or Hinglish, always returns `safety_stop`. Code checks for it **before** the model runs.
- **No actions or claims the agent can't back.** The agent never books, messages, pays, quotes prices, or claims UC availability or coverage in any area.
- **`uc_option.shown` is false for `fix_yourself`.** For `wait_and_watch`, it is shown only as "if it gets worse".
- **Every verdict carries at least one public source URL.**
