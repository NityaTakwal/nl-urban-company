"""Pre-registered tagger count run (codebook.md, "Tagger counts for the passing fields"): tag a 2,000-record
source-proportional sample with flash-lite / prompt v3 and report shares for the five fields that passed the test set.
Run:  .venv/bin/python 03_engine/tagging/tag_sample.py draw
      .venv/bin/python 03_engine/tagging/tag_sample.py tag      (resumable; LLM responses are cached on disk)
      .venv/bin/python 03_engine/tagging/tag_sample.py report   (writes tagging/sample2000_counts.json, aggregates only)"""
import datetime as dt, json, random, sys, time
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from collectors.common import CLEAN, ENGINE, read_jsonl
from golden.estimate_sample import wilson
from golden.score_golden import canon
from pilot.run_pilot import build_unit
from tagging.llm import RateLimited, call_json
from tagging.validate import derive_relevance, flatten, validate

HERE = Path(__file__).resolve().parent
OUT = ENGINE / "data" / "tagged"
IDS, TAGS = HERE / "sample2000_ids.json", OUT / "sample2000_tags_gemini-3.5-flash-lite_v3.jsonl"
SEED, N, MIN_LEN = 2000200, 2000, 60
MODEL, PROMPT = "gemini-3.5-flash-lite", "v3"
FIELDS = ["relevance", "target_brand", "uc_use_shown", "topic", "city"]
VALIDATED = {"reddit", "play", "appstore"}   # sources present in the held-out test set


def excluded():
    ex = set()
    for f in sorted((ENGINE / "pilot").glob("pilot*_ids.json")):
        ex |= set(json.load(open(f)))
    for f in ("golden_ids.json", "golden_ids_v0.json", "test_ids.json", "sample_ids.json"):
        ex |= {x["id"] for x in json.load(open(ENGINE / "golden" / f))}
    return ex


def draw():
    ex = excluded()
    frame = sorted((r for r in read_jsonl(CLEAN / "engine_corpus.jsonl") if r["length_chars"] >= MIN_LEN and r["id"] not in ex),
                   key=lambda r: r["id"])
    by_src = Counter(r["source"] for r in frame)
    alloc = {s: round(N * k / len(frame)) for s, k in by_src.items()}
    alloc[max(alloc, key=alloc.get)] += N - sum(alloc.values())   # rounding remainder to the largest source
    rng = random.Random(SEED)
    ids = []
    for s in sorted(alloc):
        ids += rng.sample([r["id"] for r in frame if r["source"] == s], alloc[s])
    json.dump({"frame": dict(by_src), "alloc": alloc, "ids": ids}, open(IDS, "w"), indent=0)
    print("frame", len(frame), dict(by_src), "alloc", alloc)


def _sleep_to_quota_reset():
    """Gemini per-day quotas reset at midnight Pacific; wait until 10 minutes past it (UTC-8, so up to 1 h late in PDT)."""
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=-8)))
    reset = (now + dt.timedelta(days=1)).replace(hour=0, minute=10, second=0, microsecond=0)
    print(f"daily quota spent; sleeping {(reset - now).seconds // 60} min to reset", flush=True)
    time.sleep((reset - now).total_seconds())


def tag():
    ids = json.load(open(IDS))["ids"]
    by_id = {r["id"]: r for r in read_jsonl(CLEAN / "corpus.jsonl")}
    prompt = (HERE / f"prompt_{PROMPT}.md").read_text()
    done = {r["id"] for r in read_jsonl(TAGS) if r["tags"] is not None} if TAGS.exists() else set()   # failed rows are retried
    OUT.mkdir(parents=True, exist_ok=True)
    with open(TAGS, "a") as fh:
        for n, i in enumerate(ids):
            if i in done:
                continue
            r = by_id[i]
            unit = build_unit(r, by_id)
            while True:   # a 429 is never recorded as missing: wait it out and call again
                try:
                    raw, _ = call_json(MODEL, prompt, unit)
                    tags, issues = validate(flatten(raw), unit.split("TARGET:\n", 1)[1], r["source"])
                    row = {"id": i, "source": r["source"], "tags": {f: tags.get(f) for f in FIELDS}, "issues": issues}
                except RateLimited as e:
                    if e.daily:
                        _sleep_to_quota_reset()
                    else:
                        time.sleep(300)   # call_json already waited max_waits retryDelays; back off longer
                    continue
                except Exception as e:   # counted as missing in the report, never imputed (stop rule)
                    row = {"id": i, "source": r["source"], "tags": None, "error": type(e).__name__}
                break
            fh.write(json.dumps(row) + "\n")
            fh.flush()
            if n % 100 == 0:
                print(n, flush=True)


def report():
    meta = json.load(open(IDS))
    rows = list({r["id"]: r for r in read_jsonl(TAGS)}.values())   # a retried failure is appended; keep the latest row per id
    test = json.load(open(ENGINE / "golden" / "test_scores.json"))
    frame = meta["frame"]
    total = sum(frame.values())
    res = {"n_tagged": len(rows), "missing": sum(r["tags"] is None for r in rows), "frame": frame, "fields": {},
           "n_by_source": {s: sum(r["source"] == s and r["tags"] is not None for r in rows) for s in sorted(frame)},
           "not_tagged": [s for s in sorted(frame) if not any(r["source"] == s and r["tags"] for r in rows)]}
    for f in FIELDS:
        per = {}
        for s in sorted(frame):
            vals = [str(canon(f, r["tags"].get(f))) for r in rows if r["source"] == s and r["tags"]]
            c = Counter(vals)
            per[s] = {"n": len(vals), "validated_source": s in VALIDATED,
                      "shares": {v: {"share": round(k / len(vals), 3), "ci95": wilson(k, len(vals))} for v, k in c.most_common()}}
        pooled = Counter()
        covered = sum(frame[s] for s, p in per.items() if p["n"])   # sources with no tagged rows are left out, weights renormalised
        for s, p in per.items():
            for v, x in p["shares"].items():
                pooled[v] += x["share"] * frame[s] / covered
        res["fields"][f] = {"test_acc": test[f]["gemini-3.5-flash-lite_v3"]["acc"], "test_verdict": test[f]["gemini-3.5-flash-lite_v3"]["verdict"],
                            "per_source": per, "pooled_frame_weighted": {v: round(x, 3) for v, x in pooled.most_common()}}
    json.dump(res, open(HERE / "sample2000_counts.json", "w"), indent=1)
    print("tagged", res["n_tagged"], "missing", res["missing"], "by source", res["n_by_source"], "not tagged", res["not_tagged"])
    for f in FIELDS:
        print(f, res["fields"][f]["test_verdict"], list(res["fields"][f]["pooled_frame_weighted"].items())[:6])


if __name__ == "__main__":
    {"draw": draw, "tag": tag, "report": report}[sys.argv[1]]()
