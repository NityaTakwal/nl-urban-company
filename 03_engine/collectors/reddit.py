"""Reddit via Arctic Shift (public research archive API; https://arctic-shift.photon-reddit.com).

Endpoints used: /api/posts/search, /api/comments/search, /api/posts/ids.
Server constraints observed: `query` (posts) / `body` (comments) need `subreddit`; wide windows return
HTTP 422 "Timeout" (query cost, not a rate limit) -> we bisect the date window; HTTP 429 -> sleep.
Idempotent: every (kind, sub, term, window) result is cached under data/raw/reddit/cells/; reruns skip done cells.
Query family a = UC mentions; family b = silent-non-returner traces (vendor/service asks, UC not required).
"""
import hashlib, json, os, re, signal, sys, time, datetime as dt
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from collectors.common import *
import requests

B = "https://arctic-shift.photon-reddit.com"
OUT = RAW / "reddit"
CELLS = OUT / "cells"
SUBS_A = ["bangalore", "mumbai", "delhi", "pune", "hyderabad", "chennai",
          "gurgaon", "noida", "bengaluru", "kolkata", "ahmedabad", "india"]
SUBS_B = ["bangalore", "mumbai", "delhi", "pune", "hyderabad", "chennai", "gurgaon", "noida"]
TERMS_A = ["urban company", "urbanclap"]
TERMS_B = ["plumber", "electrician", "maid", "AC service", "pest control", "salon at home", "carpenter", "deep cleaning", "painter"]
END = "2026-11-29"   # pinned collection end (review r1 M6): feeds the cell cache key, so it must not drift daily
KEEP_P = ["id", "author", "created_utc", "subreddit", "title", "selftext", "score", "num_comments", "permalink", "over_18"]
KEEP_C = ["id", "author", "created_utc", "subreddit", "body", "score", "permalink", "parent_id", "link_id"]
PAUSE = 1.0
DEADLINE = time.time() + 60 * float(os.environ.get('REDDIT_BUDGET_MIN', '110'))   # polite time-box; rerun resumes from cache
MAX_TREE_POSTS_B = 400
SERVICE_T = re.compile(r"plumb|electrician|maid|cook\b|house ?help|\bac\b|a\.c\.|air ?condition|pest|cockroach|termite|salon|parlou?r|"
                       r"beautician|waxing|massage|carpent|painter|painting|deep clean|cleaning|seepage|leak|waterproof|technician|"
                       r"repair|servic|urban ?(company|clap)|handyman|ro purifier|geyser|washing machine", re.I)
ASK = re.compile(r"\?|recommend|suggest|looking for|need (a|an|some|help)|any(one| one)? (know|used|tried)|where (can|to|do)|"
                 r"who do you|reliable|trusted|good (plumber|electrician|maid|cook|salon|painter|carpenter)|help me|advice|experience with|vs\b", re.I)
MAX_COMMENTS_PER_THREAD = 300


def ts(s):
    return int(dt.datetime.strptime(s, "%Y-%m-%d").replace(tzinfo=dt.timezone.utc).timestamp())


class HardTimeout(Exception):
    pass


def _alarm(signum, frame):
    raise HardTimeout()


signal.signal(signal.SIGALRM, _alarm)


def api(path, **p):
    """One request against a budgeted API (~10 req/min; costly text searches burn it faster).
    429 or a FAST 422 (<2.5s) = budget exhausted -> sleep until x-ratelimit-reset, retry the same request.
    SLOW 422 (>=2.5s) = the query itself timed out -> return None so the caller bisects the date window."""
    fast422 = 0
    for i in range(12):
        if time.time() > DEADLINE:
            return None
        t0 = time.time()
        try:
            signal.alarm(15)            # wall-clock cap: the server can trickle bytes and defeat requests' read timeout
            try:
                r = requests.get(B + path, params=p, headers=HEADERS, timeout=(6, 10))
            finally:
                signal.alarm(0)
        except (requests.Timeout, HardTimeout):        # server still scanning after 20s: query too costly for this window -> bisect
            if os.environ.get("REDDIT_DEBUG"): log("reddit", f"dbg timeout {path} {p.get('subreddit')} {p.get('after')}-{p.get('before')}")
            time.sleep(PAUSE)
            return None
        except requests.RequestException:
            time.sleep(2 ** min(i, 5)); continue
        dt_ = time.time() - t0
        if os.environ.get('REDDIT_DEBUG'):
            log('reddit', f"dbg {r.status_code} {dt_:.1f}s reset={r.headers.get('x-ratelimit-reset')} {path} {p.get('subreddit')} {p.get('query') or p.get('body')} {p.get('after')}-{p.get('before')}")
        if r.status_code == 200:
            time.sleep(PAUSE)
            return r.json().get("data") or []
        if r.status_code == 422 and dt_ < 2.5:
            fast422 += 1
            if fast422 >= 2:           # repeated fast 422 = server-cached timeout for this exact query: bisect instead of waiting
                time.sleep(PAUSE)
                return None
            time.sleep(min(65, int(r.headers.get("x-ratelimit-reset", 10)) + 1.5)); continue
        if r.status_code == 429:
            time.sleep(min(65, int(r.headers.get("x-ratelimit-reset", 10)) + 1.5)); continue
        if r.status_code == 422:
            time.sleep(PAUSE)
            return None
        time.sleep(2 ** min(i, 5))
    return None


def paged(path, a, b, **p):
    """All rows in [a,b) epoch window, sort asc, paginating by created_utc. None => timeout/fail."""
    rows, seen, after = [], set(), a
    while True:
        d = api(path, after=after, before=b, limit=100, sort="asc", **p)
        if d is None:
            return None
        new = [x for x in d if x["id"] not in seen]
        for x in new:
            seen.add(x["id"]); rows.append(x)
        if len(d) < 100 or not new:
            return rows
        after = max(x["created_utc"] for x in d)


FAILS = []   # (path, window, params) the server could not serve even at the minimum (~45-day) window


def windowed(path, a, b, min_span=45 * 86400, **p):
    r = paged(path, a, b, **p)
    if r is not None:
        return r
    if b - a <= min_span:
        FAILS.append({"path": path, "after": a, "before": b, **p})
        return []
    m = (a + b) // 2
    return windowed(path, a, m, min_span, **p) + windowed(path, m, b, min_span, **p)


def cell(kind, sub, term, a, b):
    key = hashlib.md5(f"{kind}|{sub}|{term}|{a}|{b}".encode()).hexdigest()[:16]
    f = CELLS / f"{kind}_{sub}_{key}.jsonl"
    if f.exists():
        return read_jsonl(f)
    pf = f.with_suffix(".partial")
    if pf.exists() and not os.environ.get("RETRY_PARTIAL"):
        return read_jsonl(pf)       # known-partial: do not hammer the server again unless RETRY_PARTIAL=1
    nfail = len(FAILS)
    if kind == "post":
        rows = windowed("/api/posts/search", a, b, subreddit=sub, query=term)
        rows = [{k: x.get(k) for k in KEEP_P} for x in rows]
    else:
        rows = windowed("/api/comments/search", a, b, subreddit=sub, body=term)
        rows = [{k: x.get(k) for k in KEEP_C} for x in rows]
    for x in rows:
        x["_term"] = term
    if time.time() > DEADLINE:      # time-box hit mid-cell: cache nothing, a rerun resumes this cell
        return rows
    if len(FAILS) > nfail:    # partial cell: keep rows but do not mark complete; retried on next run
        write_jsonl(f.with_suffix(".partial"), rows)
        log("reddit", f"partial cell {kind} {sub} {term}: {len(FAILS) - nfail} unserved windows")
        return rows
    write_jsonl(f, rows)
    log("reddit", f"cell {kind} {sub} '{term}' {a}-{b}: {len(rows)} rows")
    return rows


def thread_comments(link_id):
    f = CELLS / f"thread_{link_id}.jsonl"
    if f.exists():
        return read_jsonl(f)
    if time.time() > DEADLINE:
        return []
    rows, after, seen, ok = [], None, set(), True
    while len(rows) < MAX_COMMENTS_PER_THREAD:
        kw = dict(link_id=link_id, limit=100, sort="asc")
        if after is not None:
            kw["after"] = after
        d = api("/api/comments/search", **kw)
        if d is None:
            ok = False
            break
        new = [x for x in d if x["id"] not in seen]
        for x in new:
            seen.add(x["id"]); rows.append({k: x.get(k) for k in KEEP_C})
        if len(d) < 100 or not new:
            break
        after = max(x["created_utc"] for x in d)
    if ok:                               # cache only fully-served threads (a failed fetch is retried on rerun)
        write_jsonl(f, rows)
    return rows


def main():
    global DEADLINE
    DEADLINE = time.time() + 60 * float(os.environ.get('REDDIT_BUDGET_MIN', '45'))
    CELLS.mkdir(parents=True, exist_ok=True)
    # verify which subreddits exist (some may not)
    ok_subs = json.load(open(OUT / "subs_verified.json")) if (OUT / "subs_verified.json").exists() else {}
    for s in sorted(set(SUBS_A + SUBS_B)):
        if s not in ok_subs:
            d = api("/api/posts/search", subreddit=s, limit=1)
            ok_subs[s] = bool(d)
    log("reddit", "subreddit exists: " + json.dumps(ok_subs))
    json.dump(ok_subs, open(OUT / "subs_verified.json", "w"), indent=1)
    start = ts(WINDOW_START); end = ts(END)
    # 6-month base windows
    wins, a = [], start
    while a < end:
        b = min(end, a + 366 * 86400); wins.append((a, b)); a = b
    jobs = []
    order = lambda l: sorted(l, key=lambda x: x == "india")   # heaviest sub last
    def tier(subs, terms, fam):
        for t in terms:
            for s in order(subs):
                if not ok_subs.get(s): continue
                for a, b in wins:
                    jobs.append(("post", s, t, a, b, fam))
    # priority tiers so a time-boxed run still covers both families (comment-body search is too costly on the archive;
    # comments are obtained through full-thread fetches below)
    rounds = [(["urban company"], []), ([], ["plumber", "maid"]), (["urbanclap"], ["electrician"]), ([], ["AC service", "pest control", "salon at home"]), ([], ["carpenter", "deep cleaning", "painter"])]
    for ta, tb in rounds:                      # round-robin by round then sub, so any stopping point has balanced coverage
        for s in order(SUBS_A):
            if not ok_subs.get(s): continue
            for t in ta:
                for a, b in wins:
                    jobs.append(("post", s, t, a, b, "a"))
            if s in SUBS_B:
                for t in tb:
                    for a, b in wins:
                        jobs.append(("post", s, t, a, b, "b"))
    log("reddit", f"{len(jobs)} cells")
    posts, comments = {}, {}
    def run(j):
        kind, s, t, a, b, fam = j
        return j, cell(kind, s, t, a, b)
    done = 0
    if True:
        for j, rows in map(run, jobs):
            done += 1
            for x in rows:
                d = posts if j[0] == "post" else comments
                x["_family"] = j[5]
                if x["id"] in d:
                    if j[5] == "a": d[x["id"]]["_family"] = "a"
                else:
                    d[x["id"]] = x
            if done % 50 == 0:
                log("reddit", f"{done}/{len(jobs)} cells; posts={len(posts)} comments={len(comments)}")
    DEADLINE = time.time() + 60 * float(os.environ.get('REDDIT_THREAD_BUDGET_MIN', '30'))   # separate budget for thread fetches
    # Full comment chains for threads with >=3 comments
    cand = [p for p in posts.values() if (p.get("num_comments") or 0) >= 3]
    fa = [p for p in cand if p["_family"] == "a"]
    # Family b threads: only service-request threads (service word in the TITLE and an ask cue). Pilot v1 showed that
    # picking the most-commented threads that merely mention "maid" etc. pulled viral off-topic threads (28/40 not relevant).
    fb = sorted([p for p in cand if p["_family"] == "b" and SERVICE_T.search(p.get("title") or "")
                 and ASK.search((p.get("title") or "") + " " + (p.get("selftext") or "")[:400])],
                key=lambda p: -(p["num_comments"] or 0))[:MAX_TREE_POSTS_B]
    tp = fa + fb
    log("reddit", f"fetching comment chains for {len(tp)} threads (a={len(fa)}, b={len(fb)})")
    if True:
        for p, rows in zip(tp, map(lambda p: thread_comments(p["id"]), tp)):
            for x in rows:
                x["_family"] = p["_family"]
                comments.setdefault(x["id"], x)
    # titles for orphan comment hits: fetch parent posts
    missing = sorted({c["link_id"][3:] for c in comments.values() if c.get("link_id") and c["link_id"][3:] not in posts})
    log("reddit", f"fetching {len(missing)} parent posts for comment hits")
    for i in range(0, len(missing), 50):
        d = api("/api/posts/ids", ids=",".join(missing[i:i + 50])) or []
        for x in d:
            posts.setdefault(x["id"], {**{k: x.get(k) for k in KEEP_P}, "_family": "a", "_parent_only": True})
    ct = collected_at = NOW()
    for x in posts.values(): x["_collected_at"] = ct
    for x in comments.values(): x["_collected_at"] = ct
    n1 = write_jsonl(OUT / "posts.jsonl", posts.values())
    n2 = write_jsonl(OUT / "comments.jsonl", comments.values())
    status = {"done": 0, "partial": 0, "not_run": 0}
    not_run = Counter()
    for kind, sb, t, a_, b_, fam in jobs:
        key = hashlib.md5(f"{kind}|{sb}|{t}|{a_}|{b_}".encode()).hexdigest()[:16]
        f = CELLS / f"{kind}_{sb}_{key}"
        if f.with_suffix(".jsonl").exists(): status["done"] += 1
        elif f.with_suffix(".partial").exists(): status["partial"] += 1
        else:
            status["not_run"] += 1; not_run[f"{sb}|{t}"] += 1
    threads_total, threads_done = len(tp), sum(1 for p_ in tp if (CELLS / f"thread_{p_['id']}.jsonl").exists())
    json.dump({"planned_cells": len(jobs), **status, "not_run_by_sub_term": dict(not_run), "threads_wanted": threads_total,
               "threads_fetched": threads_done, "note": "cells are (subreddit, term, ~12-month window); partial = some sub-windows unserved by the archive API"},
              open(OUT / "coverage_gaps.json", "w"), indent=1)
    log("reddit", f"raw posts={n1} comments={n2}; cells {status}; threads {threads_done}/{threads_total}")


if __name__ == "__main__":
    main()
