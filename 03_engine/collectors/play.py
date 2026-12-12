"""Google Play reviews via google-play-scraper (reads the public Play listing; unofficial, no login).
UC customer app id found from the Play search/listing: com.urbanclap.urbanclap (India storefront, en).
Stratified by star 1..5, newest first, stops at WINDOW_START or when enough usable (>=20 char) texts per star.
Alt apps (switching traces): full newest-first pull, later filtered to texts that mention Urban Company / UC.
Idempotent: overwrites data/raw/play/*.jsonl each run. `userName`/`userImage` are dropped at source (PII).
"""
import sys, re, datetime as dt
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from collectors.common import *
from google_play_scraper import app, reviews, Sort

UC = "com.urbanclap.urbanclap"
ALTS = {"yesmadam": "yesmadamservices.app.com.yesmadamservices", "snabbit": "com.snabbit.customer",
        "nobroker_homeservices": "com.nobroker.homeservices"}
TARGET_USABLE = 1500
MAX_RAW_PER_STAR = 8000
UC_RE = re.compile(r"urban\s*company|urban\s*clap|urbanclap|\buc\b", re.I)
CUT = dt.datetime.strptime(WINDOW_START, "%Y-%m-%d")


def pull(app_id, star=None, target_usable=None, max_raw=MAX_RAW_PER_STAR, text_filter=None):
    out, token, usable = [], None, 0
    while len(out) < max_raw:
        for attempt in range(5):
            try:
                batch, token = reviews(app_id, lang="en", country="in", sort=Sort.NEWEST, count=200,
                                       filter_score_with=star, continuation_token=token)
                break
            except Exception as e:
                time.sleep(2 ** attempt); batch = None
        if not batch:
            break
        stop = False
        for r in batch:
            if r["at"] < CUT:
                stop = True; continue
            txt = (r.get("content") or "")
            out.append({"reviewId": r["reviewId"], "rating": r["score"], "at": r["at"].isoformat(),
                        "thumbsUp": r["thumbsUpCount"], "appVersion": r.get("appVersion"), "text": txt,
                        "app_id": app_id, "hasDeveloperReply": bool(r.get("replyContent"))})
            if len(txt.strip()) >= 20 and (text_filter is None or text_filter(txt)):
                usable += 1
        if stop or token is None or (target_usable and usable >= target_usable):
            break
        time.sleep(1.0)
    return out, usable


def main():
    meta = app(UC, lang="en", country="in")
    info = {"app_id": UC, "title": meta["title"], "score": meta["score"], "ratings": meta["ratings"],
            "histogram": meta["histogram"], "collected_at": NOW()}
    json.dump(info, open(RAW / "play_meta.json", "w") if (RAW.mkdir(exist_ok=True) or True) else None, indent=1)
    allrows, shortfall = [], {}
    for star in (1, 2, 3, 4, 5):
        rows, usable = pull(UC, star, TARGET_USABLE)
        for r in rows: r["star_stratum"] = star
        allrows += rows
        shortfall[star] = {"raw": len(rows), "usable_ge20": usable}
        log("play", f"UC star={star} raw={len(rows)} usable(>=20ch)={usable}")
    n = write_jsonl(RAW / "play" / "uc_reviews.jsonl", allrows)
    json.dump(shortfall, open(RAW / "play" / "uc_stratum_stats.json", "w"), indent=1)
    alts = []
    for name, aid in ALTS.items():
        try:
            rows, _ = pull(aid, None, None, max_raw=6000)
        except Exception as e:
            log("play", f"alt {name} failed: {e}"); continue
        hit = [r for r in rows if UC_RE.search(r["text"])]
        for r in hit: r["alt_app"] = name
        alts += hit
        log("play", f"alt {name}: raw={len(rows)} mentioning UC={len(hit)}")
    m = write_jsonl(RAW / "play" / "alt_reviews_uc_mentions.jsonl", alts)
    log("play", f"uc raw={n} alt-hit raw={m}")


if __name__ == "__main__":
    main()
