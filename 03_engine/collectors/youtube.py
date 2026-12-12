"""YouTube comments via yt-dlp (library form of `yt-dlp --write-comments --skip-download`), public videos only,
no cookies / no login. Videos found with yt-dlp's `ytsearch` on the queries below; records video URL + title.
Idempotent: per-video cache in data/raw/youtube/videos/<id>.json; reruns skip cached videos.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from collectors.common import *
import yt_dlp

OUT = RAW / "youtube"
QUERIES = [
    "urban company review india", "urban company honest review", "urban company experience hindi",
    "urbanclap review", "urban company vs local", "urban company vs local plumber electrician",
    "urban company deep cleaning review", "urban company home deep cleaning experience",
    "urban company ac service review", "urban company ac repair experience", "urban company salon at home review",
    "urban company men's salon at home", "urban company bathroom cleaning", "urban company pest control review",
    "urban company worth it", "urban company scam complaint", "urban company professional behaviour experience",
    "urban company prices high why", "urban company vs yes madam", "urban company vs snabbit",
    "home deep cleaning service india experience", "ac service at home india honest review",
    "salon at home vs salon india", "kaam wali bai vs urban company",
]
PER_QUERY = 4
MAX_VIDEOS = 40
YT_ARGS = {"youtube": {"max_comments": ["500", "300", "all", "30"]}}   # total,parents,replies,per-thread


def main():
    (OUT / "videos").mkdir(parents=True, exist_ok=True)
    vids = {}
    with yt_dlp.YoutubeDL({"quiet": True, "extract_flat": True, "skip_download": True, "no_warnings": True}) as y:
        for q in QUERIES:
            try:
                r = y.extract_info(f"ytsearch{PER_QUERY}:{q}", download=False)
            except Exception as e:
                log("youtube", f"search failed {q}: {str(e)[:80]}"); continue
            for e in r.get("entries", []):
                vids.setdefault(e["id"], {"id": e["id"], "title": e.get("title"), "query": q})
            time.sleep(1)
    ids = list(vids)[:MAX_VIDEOS]
    log("youtube", f"{len(vids)} candidate videos; using {len(ids)}")
    opts = {"quiet": True, "skip_download": True, "getcomments": True, "no_warnings": True,
            "extractor_args": YT_ARGS, "sleep_interval_requests": 1}
    for vid in ids:
        f = OUT / "videos" / f"{vid}.json"
        if f.exists():
            continue
        try:
            with yt_dlp.YoutubeDL(opts) as y:
                info = y.extract_info(f"https://www.youtube.com/watch?v={vid}", download=False)
        except Exception as e:
            log("youtube", f"{vid} failed: {str(e)[:100]}")
            json.dump({"id": vid, "failed": str(e)[:200], "comments": []}, open(f, "w")); continue
        cs = [{"id": c["id"], "parent": c.get("parent"), "text": c.get("text"), "like_count": c.get("like_count"),
               "timestamp": c.get("timestamp"), "author_id": c.get("author_id")} for c in info.get("comments") or []]
        json.dump({"id": vid, "url": f"https://www.youtube.com/watch?v={vid}", "title": info.get("title"),
                   "channel": info.get("channel"), "upload_date": info.get("upload_date"),
                   "view_count": info.get("view_count"), "comment_count_reported": info.get("comment_count"),
                   "query": vids[vid]["query"], "comments": cs, "collected_at": NOW()},
                  open(f, "w"), ensure_ascii=False)
        log("youtube", f"{vid} {len(cs)} comments  {(info.get('title') or '')[:60]}")
        time.sleep(2)
    rows, vrows = [], []
    for f in sorted((OUT / "videos").glob("*.json")):
        d = json.load(open(f))
        if d.get("failed"): continue
        vrows.append({k: d[k] for k in ("id", "url", "title", "channel", "upload_date", "view_count", "query")} | {"n_comments": len(d["comments"])})
        for c in d["comments"]:
            rows.append(c | {"video_id": d["id"], "video_url": d["url"], "video_title": d["title"], "collected_at": d["collected_at"]})
    write_jsonl(OUT / "videos.jsonl", vrows)
    n = write_jsonl(OUT / "comments.jsonl", rows)
    log("youtube", f"raw comments={n} across {len(vrows)} videos")


if __name__ == "__main__":
    main()
