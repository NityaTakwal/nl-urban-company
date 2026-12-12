"""Minimal JSON-mode LLM client for Gemini and OpenAI. Keys come from .env via dotenv and are sent only in
request headers; nothing here prints or logs them. Responses are cached on disk by (model, prompt) hash so
re-runs reproduce the same tags without new calls."""
import hashlib, json, os, sys, threading, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from collectors.common import ENGINE, load_env
import requests

CACHE = ENGINE / "data" / "llm_cache"
_last = [0.0]


class RateLimited(RuntimeError):
    """429. daily=True when the per-day quota is spent (waiting minutes will not help); delay = server's retryDelay in s."""
    def __init__(self, msg, daily, delay):
        super().__init__(msg)
        self.daily, self.delay = daily, delay


def _rate_limited(r):
    err = (r.json() if r.headers.get("content-type", "").startswith("application/json") else {}).get("error", {})
    ids, delay = [], 30.0
    for d in err.get("details", []):
        ids += [v.get("quotaId", "") for v in d.get("violations", [])]
        if d.get("retryDelay"):
            delay = float(d["retryDelay"].rstrip("s"))
    return RateLimited(f"429 {ids or err.get('message', '')[:120]}", any("PerDay" in q for q in ids), delay)


_lock = threading.Lock()


def _pace():
    """Thread-safe: each caller reserves the next slot (spaced 60/LLM_RPM s apart) under a lock, then sleeps outside it."""
    gap = 60.0 / float(os.environ.get("LLM_RPM", "14"))
    with _lock:
        slot = max(time.time(), _last[0] + gap)
        _last[0] = slot
    wait = slot - time.time()
    if wait > 0:
        time.sleep(wait)


def _gemini(model, system, user):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    body = {"systemInstruction": {"parts": [{"text": system}]},
            "contents": [{"role": "user", "parts": [{"text": user}]}],
            "generationConfig": {"temperature": 0, "responseMimeType": "application/json"}}
    r = requests.post(url, json=body, headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]}, timeout=120)
    if r.status_code == 429:
        raise _rate_limited(r)
    if r.status_code != 200:
        raise RuntimeError(f"gemini {r.status_code}: {r.text[:200]}")
    d = r.json()
    u = d.get("usageMetadata", {})
    return d["candidates"][0]["content"]["parts"][0]["text"], u.get("promptTokenCount", 0), u.get("candidatesTokenCount", 0)


def _openai(model, system, user):
    body = {"model": model, "response_format": {"type": "json_object"},
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    r = requests.post("https://api.openai.com/v1/chat/completions", json=body,
                      headers={"Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}"}, timeout=120)
    if r.status_code != 200:
        raise RuntimeError(f"openai {r.status_code}: {r.text[:200]}")
    d = r.json()
    u = d.get("usage", {})
    return d["choices"][0]["message"]["content"], u.get("prompt_tokens", 0), u.get("completion_tokens", 0)


def call_json(model, system, user, retries=4, max_waits=20):
    """Returns (parsed_json, meta). meta = {model, cached, latency_s, in_tok, out_tok}.
    A per-minute 429 waits the server's retryDelay and does not use up a retry; a per-day 429 is raised at once."""
    load_env()
    key = hashlib.sha256(f"{model}\n{system}\n{user}".encode()).hexdigest()[:24]
    f = CACHE / model.replace("/", "_") / f"{key}.json"
    if f.exists():
        c = json.loads(f.read_text())
        return c["out"], {**c["meta"], "cached": True}
    fn = _openai if model.startswith(("gpt-", "o")) else _gemini
    err, i, waits = None, 0, 0
    while i < retries:
        _pace()
        t0 = time.time()
        try:
            text, tin, tout = fn(model, system, user)
            out = json.loads(text)
            meta = {"model": model, "latency_s": round(time.time() - t0, 2), "in_tok": tin, "out_tok": tout}
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(json.dumps({"out": out, "meta": meta}, ensure_ascii=False))
            return out, {**meta, "cached": False}
        except RateLimited as e:
            if e.daily or waits >= max_waits:
                raise
            waits += 1
            time.sleep(e.delay + 1)
        except (RuntimeError, requests.RequestException, json.JSONDecodeError, KeyError) as e:
            err = e
            time.sleep(min(60, 5 * 2 ** i))
            i += 1
    raise RuntimeError(f"{model} failed after {retries} tries: {str(err)[:200]}")
