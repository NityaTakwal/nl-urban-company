"""Draw the 70-unit held-out TEST set (codebook.md, "Held-out test set: pass rule and draw (pre-registered)").
Selection uses record structure only, never tagger output. Excludes golden v0/v1 and every pilot ID.
Writes test_ids.json (committed) and data/golden/test_units.jsonl (text; gitignored).
Run: .venv/bin/python 03_engine/golden/draw_test.py"""
import json, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from collectors.common import CLEAN, ENGINE, read_jsonl, write_jsonl
from pilot.frame_reddit3b import frame
from pilot.run_pilot import build_unit

HERE = Path(__file__).resolve().parent
SEED = 7070
MIN_LEN = 60


def main():
    excl = set()
    for f in sorted((ENGINE / "pilot").glob("pilot*_ids.json")):
        excl |= set(json.load(open(f)))
    for f in ("golden_ids.json", "golden_ids_v0.json"):
        excl |= {x["id"] for x in json.load(open(HERE / f))}
    by_id = {r["id"]: r for r in read_jsonl(CLEAN / "corpus.jsonl")}
    eng = [r for r in read_jsonl(CLEAN / "engine_corpus.jsonl") if r["id"] not in excl and r["length_chars"] >= MIN_LEN]
    rng = random.Random(SEED)
    out = []

    fr = frame()
    sr_recs = sorted((r for r in eng if r["source"] == "reddit" and r["thread_id"] in fr), key=lambda r: r["id"])
    rng.shuffle(sr_recs)
    seen = set()
    for r in sr_recs:   # at most one record per thread
        if r["thread_id"] not in seen:
            seen.add(r["thread_id"])
            out.append((r, "sr_frame"))
        if len(seen) == 40:
            break

    store = [r for r in eng if r["source"] in ("play", "appstore")]
    for name, stars in (("uc_store_1_2", (1, 2)), ("uc_store_3", (3,)), ("uc_store_4", (4,)), ("uc_store_5", (5,))):
        pool = sorted((r for r in store if r["rating"] in stars), key=lambda r: r["id"])
        out += [(r, name) for r in rng.sample(pool, 5)]

    uc_text = sorted((r for r in eng if r["source"] == "reddit" and r["mentions_uc"] and r["thread_id"] not in fr), key=lambda r: r["id"])
    out += [(r, "reddit_uc_text") for r in rng.sample(uc_text, 10)]

    units = [{"id": r["id"], "stratum": s, "source": r["source"], "unit": build_unit(r, by_id)} for r, s in out]
    assert len(units) == 70 and len({u["id"] for u in units}) == 70
    json.dump([{"id": u["id"], "stratum": u["stratum"]} for u in units], open(HERE / "test_ids.json", "w"), indent=0)
    write_jsonl(ENGINE / "data" / "golden" / "test_units.jsonl", units)
    from collections import Counter
    print(Counter(u["stratum"] for u in units))


if __name__ == "__main__":
    main()
