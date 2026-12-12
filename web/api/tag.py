"""POST /api/tag: run the discovery engine's tagger on one pasted post and return validated tags.

Request:  {"text": "...", "source": "play" | "appstore" | "reddit" | "youtube" | "other"}   (source optional)
Response: {"tags": {...}, "field_notes": {...}, "cached": bool}  or  {"error": code, "message": friendly text}

Same set-up the held-out test scored: gemini-3.5-flash-lite, temperature 0, JSON mode, system prompt v3, output passed
through the same validator (allowed values + evidence gate). GEMINI_API_KEY is read from the environment on each
request, sent only in a request header to Google, never returned or logged.

Limits are in memory, so they are best effort: each warm serverless instance keeps its own counters. The hard backstop
is the key's own quota at Google. Per IP: 10 requests per 10 minutes. Global: TAG_DAILY_CAP model calls per UTC day
(default 200); cached answers do not count toward it. Input: at most 2,000 characters."""
import datetime as dt, hashlib, json, os, sys, threading, time, urllib.error, urllib.request
from collections import OrderedDict, deque
from http.server import BaseHTTPRequestHandler

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib.fields import notes  # noqa: E402
from _lib.prompt_v3 import PROMPT  # noqa: E402
from _lib.validate import flatten, validate  # noqa: E402

MODEL = "gemini-3.5-flash-lite"
MAX_CHARS, MIN_CHARS, MAX_BODY = 2000, 15, 20_000
IP_LIMIT, IP_WINDOW_S = 10, 600
CACHE_MAX = 500
SOURCES = {"play", "appstore", "reddit", "youtube", "other"}

_lock = threading.Lock()
_ip_hits = {}                       # ip -> deque of request times
_day = {"date": None, "calls": 0}   # model calls today (UTC)
_cache = OrderedDict()              # sha256(source, text) -> response body


def _send(h, status, body):
    data = json.dumps(body, ensure_ascii=False).encode()
    h.send_response(status)
    h.send_header("Content-Type", "application/json; charset=utf-8")
    h.send_header("Cache-Control", "no-store")
    h.send_header("Content-Length", str(len(data)))
    h.end_headers()
    h.wfile.write(data)


def _err(h, status, code, message):
    _send(h, status, {"error": code, "message": message})


def _client_ip(h):
    fwd = h.headers.get("x-forwarded-for") or h.headers.get("x-real-ip") or ""
    return fwd.split(",")[0].strip() or h.client_address[0]


def _ip_allowed(ip):
    now = time.time()
    with _lock:
        q = _ip_hits.setdefault(ip, deque())
        while q and now - q[0] > IP_WINDOW_S:
            q.popleft()
        if len(q) >= IP_LIMIT:
            return False, int(IP_WINDOW_S - (now - q[0])) + 1
        q.append(now)
        if len(_ip_hits) > 10_000:   # keep memory bounded: drop idle IPs
            for k in [k for k, v in _ip_hits.items() if not v or now - v[-1] > IP_WINDOW_S]:
                del _ip_hits[k]
        return True, 0


def _take_daily_slot():
    cap = int(os.environ.get("TAG_DAILY_CAP", "200") or 200)
    today = dt.datetime.now(dt.timezone.utc).date().isoformat()
    with _lock:
        if _day["date"] != today:
            _day.update(date=today, calls=0)
        if _day["calls"] >= cap:
            return False
        _day["calls"] += 1
        return True


def _unit(text, source):
    """Same CONTEXT/TARGET shape the tagger was tested on (03_engine/pilot/run_pilot.build_unit); a pasted post has no thread."""
    ctx = f"store rating: not given ({source} review of the UC app)" if source in ("play", "appstore") else "(none)"
    return f"CONTEXT:\n{ctx}\n\nTARGET:\n{text}"


class Upstream(Exception):
    def __init__(self, code, message, status=503):
        super().__init__(code)
        self.code, self.message, self.status = code, message, status


def _gemini(user):
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        raise Upstream("not_configured", "The tagger is not switched on here yet. The rest of the page still works.")
    body = {"systemInstruction": {"parts": [{"text": PROMPT}]},
            "contents": [{"role": "user", "parts": [{"text": user}]}],
            "generationConfig": {"temperature": 0, "responseMimeType": "application/json"}}
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        data=json.dumps(body).encode(), method="POST",
        headers={"Content-Type": "application/json", "x-goog-api-key": key})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            d = json.loads(r.read())
    except urllib.error.HTTPError as e:
        if e.code == 429:
            try:
                detail = e.read().decode("utf-8", "replace")
            except Exception:
                detail = ""
            if "PerDay" in detail:
                raise Upstream("quota", "Today's free tagging allowance is used up. Please try again tomorrow, "
                                        "or browse the tagged posts in the Explore tab.", 429)
            if "spend" in detail.lower():   # the key's billing cap: waiting a minute will not help
                raise Upstream("quota", "The tagger has used up its allowance for now. Please try again later, "
                                        "or browse the tagged posts in the Explore tab.", 429)
            raise Upstream("busy", "The tagger is busy right now. Please wait a minute and try again.", 429)
        raise Upstream("unavailable", "The tagging model did not answer properly. Please try again in a minute.")
    except (urllib.error.URLError, TimeoutError):
        raise Upstream("unavailable", "The tagging model took too long to answer. Please try again in a minute.")
    try:
        return json.loads(d["candidates"][0]["content"]["parts"][0]["text"])
    except (KeyError, IndexError, TypeError, json.JSONDecodeError):
        raise Upstream("unreadable", "The model's answer could not be read. Please try again, or try a different post.")


def handle_post(h):
    try:
        size = int(h.headers.get("Content-Length") or 0)
    except ValueError:
        size = 0
    if size <= 0 or size > MAX_BODY:
        return _err(h, 413 if size > MAX_BODY else 400, "too_long" if size > MAX_BODY else "empty",
                    f"Please paste a post of up to {MAX_CHARS:,} characters." if size > MAX_BODY else "Please paste a post first.")
    try:
        req = json.loads(h.rfile.read(size))
        text = str(req.get("text") or "").strip()
        source = req.get("source") if req.get("source") in SOURCES else "other"
    except (json.JSONDecodeError, AttributeError, UnicodeDecodeError):
        return _err(h, 400, "bad_request", "That request could not be read. Please paste plain text.")
    if len(text) > MAX_CHARS:
        return _err(h, 413, "too_long", f"That post is {len(text):,} characters. Please shorten it to {MAX_CHARS:,} or fewer.")
    if len(text) < MIN_CHARS:
        return _err(h, 400, "too_short", "Please paste a longer post: at least a sentence.")

    ok, wait = _ip_allowed(_client_ip(h))
    if not ok:
        return _err(h, 429, "rate_limited", f"You have tried 10 posts in 10 minutes, the limit per visitor. "
                                            f"Please try again in about {max(1, wait // 60)} minute(s).")

    key = hashlib.sha256(f"{source}\n{text}".encode()).hexdigest()
    with _lock:
        hit = _cache.get(key)
        if hit:
            _cache.move_to_end(key)
    if hit:
        return _send(h, 200, {**hit, "cached": True})

    if not _take_daily_slot():
        return _err(h, 429, "daily_cap", "Today's tagging allowance for this site is used up. Please try again tomorrow, "
                                         "or browse the tagged posts in the Explore tab.")
    try:
        raw = _gemini(_unit(text, source))
    except Upstream as e:
        with _lock:   # a refused or failed call did not use the allowance: give the slot back
            _day["calls"] = max(0, _day["calls"] - 1)
        print(f"tag: upstream {e.code}", file=sys.stderr)   # error class only: never the key, never the text
        return _err(h, e.status, e.code, e.message)

    tags, issues = validate(flatten(raw), text, source if source != "other" else None)
    tags.pop("quote", None)
    body = {"tags": tags, "field_notes": notes(tags), "validator_changes": len(issues), "model": MODEL}
    with _lock:
        _cache[key] = body
        while len(_cache) > CACHE_MAX:
            _cache.popitem(last=False)
    return _send(h, 200, {**body, "cached": False})


class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        handle_post(self)

    def do_GET(self):
        _err(self, 405, "method", "Send a POST with {\"text\": \"...\"} to tag a post.")
