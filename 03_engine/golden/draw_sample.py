"""Draw the 300-unit coded sample for the core-claim estimator (codebook.md, "Coded-sample estimator", pre-registered).
Structural frame only, never tagger output. Excludes every pilot, dev and test ID.
Writes sample_ids.json (committed) and data/golden/sample_units_b{1,2,3}.jsonl (text; gitignored).
Run: .venv/bin/python 03_engine/golden/draw_sample.py"""
import json, random, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from collectors.common import CLEAN, ENGINE, read_jsonl, write_jsonl
from pilot.run_pilot import build_unit

HERE = Path(__file__).resolve().parent
SEED = 300300
MIN_LEN = 60
STORE_FROM = "2026-09-09"   # common window of all five Play star pulls (review r1 M2)


def main():
    excl = set()
    for f in sorted((ENGINE / "pilot").glob("pilot*_ids.json")):
        excl |= set(json.load(open(f)))
    for f in ("golden_ids.json", "golden_ids_v0.json", "test_ids.json"):
        excl |= {x["id"] for x in json.load(open(HERE / f))}
    by_id = {r["id"]: r for r in read_jsonl(CLEAN / "corpus.jsonl")}
    eng = [r for r in read_jsonl(CLEAN / "engine_corpus.jsonl") if r["id"] not in excl and r["length_chars"] >= MIN_LEN]
    rng = random.Random(SEED)
    out = []
    store = [r for r in eng if r["source"] in ("play", "appstore") and (r["created_at"] or "") >= STORE_FROM]
    for star in range(1, 6):
        pool = sorted((r for r in store if r["rating"] == star), key=lambda r: r["id"])
        out += [(r, f"store_{star}") for r in rng.sample(pool, 48)]
    red = sorted((r for r in eng if r["source"] == "reddit" and r["mentions_uc"]), key=lambda r: r["id"])
    rng.shuffle(red)
    seen = set()
    for r in red:   # at most one record per thread
        if r["thread_id"] not in seen:
            seen.add(r["thread_id"])
            out.append((r, "reddit_uc"))
        if len(seen) == 60:
            break
    rng.shuffle(out)   # batches mix strata so a batch effect cannot masquerade as a stratum effect
    units = [{"id": r["id"], "stratum": s, "source": r["source"], "rating": r["rating"], "unit": build_unit(r, by_id)} for r, s in out]
    assert len(units) == 300 and len({u["id"] for u in units}) == 300
    json.dump([{"id": u["id"], "stratum": u["stratum"]} for u in units], open(HERE / "sample_ids.json", "w"), indent=0)
    for b in range(3):
        write_jsonl(ENGINE / "data" / "golden" / f"sample_units_b{b + 1}.jsonl", units[b * 100:(b + 1) * 100])
    print(Counter(u["stratum"] for u in units))


if __name__ == "__main__":
    main()
