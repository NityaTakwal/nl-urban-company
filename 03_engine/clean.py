"""Unify raw collections into data/clean/corpus.jsonl (no tagging). Stages are counted per source in clean_stats.json.
Schema: id, source, source_url, parent_id, created_at, collected_at, author_hash, rating, text, lang_guess,
thread_title, mentions_uc, query_family, length_chars  (+ kind, thread_id used by split_pool.py).
Review r1 fixes (03_engine/review_collectors_r1.md): one date window for all sources (H1); mentions_uc is text-only,
thread_mentions_uc carries the title signal (H2); YouTube videos are tagged by topic, not dropped (H3); spam checked on
raw text (M1); short records kept with a flag (M3); store collected_at from the raw file (M4); dedup within source (M9);
regex-tier name redaction (M8); deleted-author records kept (L7).
"""
import sys, re, hashlib, os, datetime as dt, unicodedata
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from collectors.common import *

load_env()
SALT = os.environ["AUTHOR_SALT"]
MIN_LEN = 20          # below this a record is kept but flagged short (excluded from tagging, kept for counts)
YT_MIN = (dt.date.fromisoformat(WINDOW_START) + dt.timedelta(days=365)).isoformat()   # YouTube dates are "N years ago": year precision

PHONE_CAND = re.compile(r"(?<![\w/=.])\+?\d[\d\s\-.()]{8,16}\d(?![\w])")
CURRENCY = re.compile(r"(rs\.?|inr|₹)\s*$", re.I)
EMAIL = re.compile(r"[\w.+\-]+@[\w\-]+(?:\.[\w\-]+)+")
HANDLE = re.compile(r"(?<![\w/])/?u/[A-Za-z0-9_\-]{3,}|(?<![\w.])@[A-Za-z0-9_.\-]{3,}")
URL = re.compile(r"https?://\S+|www\.\S+")
UC_RE = re.compile(r"urban\s*[- ]?company|urban\s*[- ]?clap|urbanclap|urbancompany|\burban\s*co\b|\burbanco\b|"
                   r"urb[ae]n\s*comp[a-z]{2,5}|अर्बन\s*(कंपनी|क्लैप)", re.I)
UC_ABBR = re.compile(r"\bUC\b")
SVC_CTX = re.compile(r"\b(book|booking|booked|app|service|services|pro|professional|cleaning|salon|ac|plumber|electrician|massage|"
                     r"waxing|facial|technician|partner|beautician|repair|pest|painting|maid)\b", re.I)
BOT_AUTHORS = {"automoderator"}
DELETED_AUTHORS = {"[deleted]", "deleted", "none", ""}
BOT_TEXT = re.compile(r"i am a bot|this is a bot|^\s*\*?i'?m a bot|beep boop|your post was removed|this comment was removed", re.I)
REMOVED = {"[removed]", "[deleted]", "removed", "deleted"}
SPAM = re.compile(r"(call|whatsapp|contact|dm)\s*(us|me|now)?\s*(on|at|for)?\s*[:\-]?\s*(\+?91|\d{5})|earn \$?\d+|free (iphone|recharge)|"
                  r"click (the )?link|subscribe to my|check my (channel|profile)|sub4sub|promo\s*code\s*[:=]", re.I)
HINGLISH = set("hai hain nahi nhi kya kaam acha accha bahut bohot bhi tha thi the ho kar kiya liya mera meri mujhe hum aap "
               "ke ki ka ko se par pe toh to ye woh wo abhi bas sirf lekin lekin kyunki kyun paisa paise bhai yaar ghar "
               "wala wali karo karna karne mat sab kuch koi aur bhot achha bura thoda jyada zyada ekdum sahi theek".split())


def hash_author(a):
    return hashlib.sha256((SALT + str(a)).encode()).hexdigest()[:12] if a else None


NAME_CUE = re.compile(r"\b(named|name is|name was|naam|ka naam)\s+(?:as\s+)?(?:mr\.?|ms\.?|mrs\.?)?\s*([A-Za-z]{3,}(?:\s+[A-Za-z]{3,})?)", re.I)
HONORIFIC = re.compile(r"\b(Mr|Ms|Mrs|Miss)\.?\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)?")
NAME_SUFFIX = re.compile(r"\b([A-Z][a-z]{2,})\s+(ji|bhaiya|bhaiyya|bhai|didi|madam|mam|maam|sir)\b")
NOT_NAMES = {"good", "thank", "thanks", "hello", "hi", "dear", "very", "respected", "yes", "no", "ok", "okay", "please",
             "sorry", "urban", "company", "the", "and", "but", "worst", "best", "nice", "great", "excellent", "service"}
CUE_STOP = {"urban", "company", "uc", "insta", "instahelp", "native", "the", "and", "but", "was", "who", "she", "he", "they"}


def _phone(m):
    raw = m.group(0)
    d = re.sub(r"\D", "", raw)
    is_phone = (len(d) == 10 and d[0] in "6789") or (len(d) == 12 and d.startswith("91")) or (len(d) == 11 and d[0] == "0")
    if not is_phone or CURRENCY.search(m.string[max(0, m.start() - 6):m.start()]):
        return raw
    return "<phone>"


def redact_names(t):
    def cue(m):
        words = m.group(2).split()
        if words[0].lower() in CUE_STOP:
            return m.group(0)
        if len(words) > 1 and words[1].lower() in CUE_STOP:
            return m.group(0).replace(words[0], "[NAME]", 1)
        return m.group(0)[:m.start(2) - m.start(0)] + "[NAME]"
    t = NAME_CUE.sub(cue, t)
    t = HONORIFIC.sub(lambda m: m.group(1) + " [NAME]", t)
    t = NAME_SUFFIX.sub(lambda m: m.group(0) if m.group(1).lower() in NOT_NAMES else "[NAME] " + m.group(2), t)
    t = re.sub(r"\[NAME\](\s+[A-Z][a-z]{2,})+", lambda m: m.group(0) if m.group(1).strip().lower() in NOT_NAMES | CUE_STOP else "[NAME]", t)
    return t


def strip_pii(t):
    t = URL.sub("<url>", t)
    t = EMAIL.sub("<email>", t)
    t = PHONE_CAND.sub(_phone, t)
    t = HANDLE.sub("<user>", t)
    return redact_names(t)


def lang_guess(t):
    dev = sum(1 for c in t if "ऀ" <= c <= "ॿ")
    if dev > 0.3 * max(1, len(t)):
        return "hi"
    nonlatin = sum(1 for c in t if ord(c) > 0x024f and not c.isspace() and not unicodedata.category(c).startswith(("P", "S")))
    if nonlatin > 0.3 * max(1, len(t)):
        return "other"
    w = re.findall(r"[a-z]+", t.lower())
    if not w:
        return "und"
    h = sum(1 for x in w if x in HINGLISH)
    if dev > 0 or h >= 3 or h / len(w) > 0.12:
        return "hinglish"
    return "en"


def mentions_uc(s):
    """Text-only. Bare "UC" counts only with a service word within 5 tokens either side."""
    if not s:
        return False
    if UC_RE.search(s):
        return True
    toks = re.findall(r"\w+", s)
    for i, w in enumerate(toks):
        if w == "UC" and any(SVC_CTX.fullmatch(x) for x in toks[max(0, i - 5):i + 6]):
            return True
    return False


def iso(ts_):
    return dt.datetime.fromtimestamp(float(ts_), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def norm(t):
    return re.sub(r"\W+", " ", t.lower()).strip()


VIDEO_TOPICS = [  # tag, not drop (review r1 H3): Native after-sales comments are customer experience
    ("native_hardware", re.compile(r"\bnative\b|water purifier", re.I)),
    ("investing", re.compile(r"\bipo\b|stock|share price|unicorn|case study|business model", re.I)),
    ("provider_side", re.compile(r"my earning|earning in|per month|\bjob\b|join urban|partner app", re.I)),
]


def video_topic(title):
    for tag, rx in VIDEO_TOPICS:
        if rx.search(title or ""):
            return tag
    return "service"


def file_time(p):
    return dt.datetime.fromtimestamp(Path(p).stat().st_mtime, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if Path(p).exists() else None


def build():
    out = []   # candidate records before filtering

    def add(**k):
        out.append(k)

    # --- Play (UC app + alt apps) ---
    pm = RAW / "play"
    ct_play, ct_alt, ct_as = file_time(pm / "uc_reviews.jsonl"), file_time(pm / "alt_reviews_uc_mentions.jsonl"), file_time(RAW / "appstore" / "uc_reviews.jsonl")
    for r in read_jsonl(pm / "uc_reviews.jsonl"):
        add(id=f"gp_{r['reviewId']}", source="play", source_url=f"https://play.google.com/store/apps/details?id={r['app_id']}",
            parent_id=None, created_at=r["at"][:19] + "Z", collected_at=ct_play, author=None, rating=r["rating"], text=r["text"],
            thread_title=None, query_family="store_review", kind="review", thread_id=f"gp_{r['reviewId']}")
    for r in read_jsonl(pm / "alt_reviews_uc_mentions.jsonl"):
        add(id=f"gpalt_{r['reviewId']}", source="play_alt", source_url=f"https://play.google.com/store/apps/details?id={r['app_id']}",
            parent_id=None, created_at=r["at"][:19] + "Z", collected_at=ct_alt, author=None, rating=r["rating"], text=r["text"],
            thread_title=f"alt app: {r['alt_app']}", query_family="alt_switching", kind="review", thread_id=f"gpalt_{r['reviewId']}")
    # --- App Store ---
    for r in read_jsonl(RAW / "appstore" / "uc_reviews.jsonl"):
        add(id=f"as_{r['reviewId']}", source="appstore", source_url=r["url"], parent_id=None, created_at=r["at"][:19] + "Z",
            collected_at=ct_as, author=None, rating=r["rating"], text=((r.get("title") or "") + ". " + r["text"]).strip(". "),
            thread_title=r.get("title"), query_family="store_review", kind="review", thread_id=f"as_{r['reviewId']}")
    # --- Reddit ---
    rd = RAW / "reddit"
    posts = {p["id"]: p for p in read_jsonl(rd / "posts.jsonl")}
    for p in posts.values():
        if p.get("_parent_only") and False:
            continue
        body = p.get("selftext") or ""
        if body.strip().lower() in REMOVED:
            body = ""
        add(id=f"rd_p_{p['id']}", source="reddit", source_url="https://www.reddit.com" + (p.get("permalink") or ""),
            parent_id=None, created_at=iso(p["created_utc"]), collected_at=p.get("_collected_at"), author=p.get("author"),
            rating=None, text=((p.get("title") or "") + "\n" + body).strip(), thread_title=p.get("title"),
            query_family=p.get("_family", "b"), kind="post", thread_id=f"rd_p_{p['id']}", num_comments=p.get("num_comments"),
            subreddit=p.get("subreddit"))
    for c in read_jsonl(rd / "comments.jsonl"):
        lk = (c.get("link_id") or "")[3:]
        par = c.get("parent_id") or ""
        pid = ("rd_c_" + par[3:]) if par.startswith("t1_") else ("rd_p_" + par[3:])
        add(id=f"rd_c_{c['id']}", source="reddit", source_url="https://www.reddit.com" + (c.get("permalink") or ""),
            parent_id=pid, created_at=iso(c["created_utc"]), collected_at=c.get("_collected_at"), author=c.get("author"),
            rating=None, text=c.get("body") or "", thread_title=(posts.get(lk) or {}).get("title"),
            query_family=c.get("_family", "b"), kind="comment", thread_id=f"rd_p_{lk}", subreddit=c.get("subreddit"))
    # --- YouTube ---
    for c in read_jsonl(RAW / "youtube" / "comments.jsonl"):
        top = c.get("parent") in (None, "root")
        tid = f"yt_{c['id']}" if top else f"yt_{c['parent']}"
        add(id=f"yt_{c['id']}", source="youtube", source_url=f"{c['video_url']}&lc={c['id']}", parent_id=(f"yt_v_{c['video_id']}" if top else f"yt_{c['parent']}"),
            created_at=iso(c["timestamp"]) if c.get("timestamp") else None, collected_at=c.get("collected_at"),
            author=c.get("author_id"), rating=None, text=c.get("text") or "", thread_title=c.get("video_title"),
            query_family="youtube_search", kind="comment" if top else "reply", thread_id=tid,
            video_topic=video_topic(c.get("video_title")))
    return out


def main():
    cands = build()
    ct = NOW()
    stats = defaultdict(Counter)
    kept, seen = [], set()
    phone_authors = Counter()
    for r in cands:
        if r["author"] and PHONE_CAND.search(r["text"] or "") and r["source"] in ("reddit", "youtube"):
            phone_authors[r["author"]] += 1
    for r in cands:
        s = r["source"]; stats[s]["raw"] += 1
        a = (str(r["author"]).lower() if r["author"] is not None else "")
        raw_text = r["text"] or ""
        if a in BOT_AUTHORS or (a.endswith("bot") and s == "reddit") or raw_text.strip().lower() in REMOVED:
            stats[s]["drop_removed_or_bot_author"] += 1; continue
        if a in DELETED_AUTHORS:
            r["author"] = None
        if BOT_TEXT.search(raw_text):
            stats[s]["drop_bot_text"] += 1; continue
        urls = len(URL.findall(raw_text))
        if SPAM.search(raw_text) or urls >= 3 or (urls and len(URL.sub("", raw_text).strip()) < 15) or re.search(r"(.)\1{15,}", raw_text):
            stats[s]["drop_spam"] += 1; continue
        if r["author"] and phone_authors[r["author"]] >= 3:
            stats[s]["drop_spam_repeat_author"] += 1; continue
        floor = YT_MIN if s == "youtube" else WINDOW_START
        if r["created_at"] and r["created_at"][:10] < floor:
            stats[s]["drop_out_of_window"] += 1; continue
        text = re.sub(r"[ \t]+", " ", strip_pii(raw_text)).strip()
        if len(re.findall(r"\w", text)) < 3:
            stats[s]["drop_empty"] += 1; continue
        short = len(text) < MIN_LEN or len(re.findall(r"\w", text)) < 12
        stats[s]["after_filters"] += 1
        k = norm(text)
        # Store reviews have unique ids and no author: identical short texts ("very good service") are distinct customers,
        # so only long identical texts (copy-paste) are deduped. Other sources: within source always, across sources if long.
        keys = ([] if r["kind"] == "review" else [(s, k)]) + ([("*", k)] if len(k) >= 40 else [])
        if r["kind"] != "post" and any(x in seen for x in keys):   # never drop a post: its comments would lose their context
            stats[s]["drop_exact_duplicate"] += 1; continue
        seen.update(keys)
        stats[s]["clean_final"] += 1
        stats[s]["flag_short"] += short
        title = strip_pii(r["thread_title"]) if r["thread_title"] else None
        rec = {"id": r["id"], "source": s, "source_url": r["source_url"], "parent_id": r["parent_id"], "created_at": r["created_at"],
               "collected_at": r["collected_at"] or ct, "author_hash": hash_author(r["author"]), "rating": r["rating"], "text": text,
               "lang_guess": lang_guess(text), "thread_title": title,
               "mentions_uc": mentions_uc(text), "thread_mentions_uc": bool(title) and r["kind"] != "review" and mentions_uc(title),
               "query_family": r["query_family"], "length_chars": len(text), "short": short,
               "pii_redacted": text != re.sub(r"[ \t]+", " ", raw_text).strip() and bool(re.search(r"<phone>|<email>|<user>|\[NAME\]", text)),
               "kind": r["kind"], "thread_id": r["thread_id"]}
        if r.get("num_comments") is not None: rec["thread_num_comments"] = r["num_comments"]
        if r.get("video_topic"): rec["video_topic"] = r["video_topic"]
        if s == "youtube": rec["date_precision"] = "approx_year"
        kept.append(rec)
    n = write_jsonl(CLEAN / "corpus.jsonl", kept)
    out = {k: dict(v) for k, v in stats.items()}
    out["_meta"] = {"window_start": WINDOW_START, "youtube_min": YT_MIN,
                    "salt_fingerprint": hashlib.sha256(SALT.encode()).hexdigest()[:8]}
    json.dump(out, open(CLEAN / "clean_stats.json", "w"), indent=1)
    for s, c in stats.items():
        log("clean", f"{s}: {dict(c)}")
    log("clean", f"corpus records={n}")


if __name__ == "__main__":
    main()
