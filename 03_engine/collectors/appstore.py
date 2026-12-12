"""Apple App Store reviews via the public customer-reviews RSS JSON feed (India storefront).
UC app id 1032480595 (found via the public iTunes Search API). Feed hard-caps at 10 pages x 50 reviews per sort order,
so we pull both `mostrecent` and `mosthelpful` and dedupe by review id. Store rating via iTunes Lookup API.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from collectors.common import *

APP_ID = 1032480595


def page(sort, p):
    url = f"https://itunes.apple.com/in/rss/customerreviews/page={p}/id={APP_ID}/sortby={sort}/json"
    for _ in range(6):
        r = get(url, sleep=1.0)
        if r is not None and r.status_code == 200:
            try:
                e = r.json()["feed"].get("entry") or []
            except ValueError:
                e = []
            if e:
                return e
        time.sleep(3)     # pages sometimes come back empty (flaky feed); retry
    return []


def main():
    rows = {}
    for sort in ("mostrecent", "mosthelpful"):
        for p in range(1, 11):
            e = page(sort, p)
            if not e:
                continue
            for x in e:
                if "im:rating" not in x:   # skip the app-metadata entry
                    continue
                rid = x["id"]["label"]
                rows.setdefault(rid, {
                    "reviewId": rid, "rating": int(x["im:rating"]["label"]), "at": x["updated"]["label"],
                    "appVersion": x.get("im:version", {}).get("label"), "title": x["title"]["label"],
                    "text": x["content"]["label"], "voteSum": x.get("im:voteSum", {}).get("label"),
                    "voteCount": x.get("im:voteCount", {}).get("label"), "sort_seen": sort,
                    "url": f"https://apps.apple.com/in/app/id{APP_ID}"})
            log("appstore", f"{sort} p{p}: +{len(e)} total unique={len(rows)}")
    r = get("https://itunes.apple.com/lookup", params={"id": APP_ID, "country": "in"})
    info = {}
    if r is not None and r.status_code == 200:
        res = r.json()["results"][0]
        info = {"app_id": APP_ID, "title": res.get("trackName"), "averageUserRating": res.get("averageUserRating"),
                "userRatingCount": res.get("userRatingCount"), "collected_at": NOW()}
    json.dump(info, open(RAW / "appstore_meta.json", "w"), indent=1)
    n = write_jsonl(RAW / "appstore" / "uc_reviews.jsonl", rows.values())
    log("appstore", f"raw unique reviews={n}")


if __name__ == "__main__":
    RAW.mkdir(parents=True, exist_ok=True)
    main()
