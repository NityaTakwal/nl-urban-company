"""Draw the 40-item golden set (prompt §2.5 step 8, §5.2) from the engine corpus, stratified, before the codebook is
final, so the draw cannot be tuned to it. Excludes pilot records and anything used as a prompt example.
Writes golden_ids.json (committed) and data/golden/golden_units.jsonl (text; gitignored).
Run: .venv/bin/python 03_engine/golden/draw_golden.py"""
import json, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from collectors.common import CLEAN, ENGINE, read_jsonl, write_jsonl
from pilot.run_pilot import build_unit
from pilot.frame_reddit3b import frame

HERE = Path(__file__).resolve().parent
SEED = 4041   # v1 draw. v0 (seed 4040, golden_ids_v0.json) was never labelled; it predates the second Reddit collection and held threads that no longer exist
_SR = None


def service_request(r):
    """Reddit record in a service-request thread (same frame as pilot 3b, codebook.md)."""
    global _SR
    if _SR is None:
        _SR = set(frame())
    return r["thread_id"] in _SR
STRATA = [  # (name, filter, k)
    ("reddit_uc", lambda r: r["source"] == "reddit" and r["query_family"] == "a", 7),
    ("reddit_need", lambda r: r["source"] == "reddit" and r["query_family"] == "b" and service_request(r), 9),
    ("play_1_2", lambda r: r["source"] == "play" and r["rating"] in (1, 2), 5),
    ("play_3", lambda r: r["source"] == "play" and r["rating"] == 3, 2),
    ("play_4_5", lambda r: r["source"] == "play" and r["rating"] in (4, 5), 4),
    ("appstore", lambda r: r["source"] == "appstore", 5),
    ("youtube_service", lambda r: r["source"] == "youtube" and r.get("video_topic") == "service", 4),
    ("youtube_native", lambda r: r["source"] == "youtube" and r.get("video_topic") == "native_hardware", 2),
    ("play_alt", lambda r: r["source"] == "play_alt", 2),
]


def main():
    excl = set()
    for f in sorted((ENGINE / "pilot").glob("pilot*_ids.json")):   # every pilot draw, so tuned-on records cannot inflate agreement
        excl |= set(json.load(open(f)))
    ex_file = ENGINE / "tagging" / "prompt_example_ids.json"
    if ex_file.exists():
        excl |= set(json.load(open(ex_file)))
    corpus = read_jsonl(CLEAN / "corpus.jsonl")
    by_id = {r["id"]: r for r in corpus}
    eng = [r for r in read_jsonl(CLEAN / "engine_corpus.jsonl") if not r.get("short") and r["length_chars"] >= 60 and r["id"] not in excl]
    rng = random.Random(SEED)
    out = []
    for name, f, k in STRATA:
        pool = sorted((r for r in eng if f(r)), key=lambda r: r["id"])
        for r in rng.sample(pool, k):
            out.append({"id": r["id"], "stratum": name, "source": r["source"], "unit": build_unit(r, by_id)})
    assert len(out) == 40 and len({o["id"] for o in out}) == 40
    json.dump([{"id": o["id"], "stratum": o["stratum"]} for o in out], open(HERE / "golden_ids.json", "w"), indent=0)
    write_jsonl(ENGINE / "data" / "golden" / "golden_units.jsonl", out)
    print({n: sum(o["stratum"] == n for o in out) for n, _, _ in STRATA})


if __name__ == "__main__":
    main()
