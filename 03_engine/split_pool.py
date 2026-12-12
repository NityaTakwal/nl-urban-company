"""Hold out the persona pool BEFORE any analysis. Unit of holdout = a thread:
  reddit  -> link_id thread (post + all comments)       eligible: >=3 comments (reported or collected) or any record >=600 chars
  youtube -> top-level comment + its replies (chain)      eligible: chain has >=1 reply or top comment >=600 chars
  reviews -> the single review                            eligible: >=400 chars (play, appstore, play_alt)
A unit goes to the pool iff sha256(f"{SEED}|{source}|{thread_id}") falls in the bottom 25% of the hash space.
Hash assignment is stable: re-collecting more data never moves an already-seen unit between pool and engine
(a seeded shuffle of the unit list would). Pool = every record in a pooled unit;
engine corpus = everything else (so no pooled thread leaks into the engine).
"""
import sys, hashlib
from collections import defaultdict, Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from collectors.common import *

SEED = 20261128
FRAC = 0.25


def pooled(src, tid):
    h = int(hashlib.sha256(f"{SEED}|{src}|{tid}".encode()).hexdigest()[:12], 16)
    return h < FRAC * 16 ** 12


def eligible(src, recs):
    mx = max(r["length_chars"] for r in recs)
    if src == "reddit":
        reported = max((r.get("thread_num_comments") or 0) for r in recs)
        ncom = sum(1 for r in recs if r["kind"] == "comment")
        return reported >= 3 or ncom >= 3 or mx >= 600
    if src == "youtube":
        return len(recs) >= 2 or mx >= 600
    return mx >= 400


def main():
    corpus = read_jsonl(CLEAN / "corpus.jsonl")
    units = defaultdict(list)
    for r in corpus:
        units[(r["source"], r["thread_id"])].append(r)
    by_src = defaultdict(list)
    for (src, tid), recs in units.items():
        if eligible(src, recs):
            by_src[src].append(tid)
    # Append-only manifest (review r1 H4): a unit's side is frozen the first time the split sees it, so a thread
    # that becomes eligible after re-collection never moves from the engine into the pool (or back).
    mf = CLEAN / "pool_manifest.json"
    man = json.load(open(mf)) if mf.exists() else {"pool": [], "engine": []}
    was_pool, was_eng = {tuple(x) for x in man["pool"]}, {tuple(x) for x in man["engine"]}
    elig = {(src, t) for src, ts in by_src.items() for t in ts}
    pool_units = set()
    for u in units:
        if u in was_pool or (u not in was_eng and u in elig and pooled(*u)):
            pool_units.add(u)
    report = {}
    for src in sorted(set(by_src) | {s for s, _ in units}):
        report[src] = {"eligible_units": sum(1 for u in elig if u[0] == src),
                       "pooled_units": sum(1 for u in pool_units if u[0] == src)}
    lost = was_pool - set(units)
    man = {"pool": sorted(map(list, was_pool | pool_units)), "engine": sorted(map(list, was_eng | (set(units) - pool_units)))}
    json.dump(man, open(mf, "w"))
    pool = [r for r in corpus if (r["source"], r["thread_id"]) in pool_units]
    eng = [r for r in corpus if (r["source"], r["thread_id"]) not in pool_units]
    assert not ({(r["source"], r["thread_id"]) for r in pool} & {(r["source"], r["thread_id"]) for r in eng})
    write_jsonl(CLEAN / "persona_pool.jsonl", pool)
    write_jsonl(CLEAN / "engine_corpus.jsonl", eng)
    # Review r1 M10: an author with records on both sides would let personas echo engine findings. The thread split stays
    # frozen (H4); persona building reads only the author-independent pool. Store reviews have no author hash (unknowable).
    eng_authors = {r["author_hash"] for r in eng if r.get("author_hash")}
    indep = [r for r in pool if not (r.get("author_hash") and r["author_hash"] in eng_authors)]
    write_jsonl(CLEAN / "persona_pool_independent.jsonl", indep)
    for src, v in report.items():
        v["pool_records"] = sum(1 for r in pool if r["source"] == src)
        v["engine_records"] = sum(1 for r in eng if r["source"] == src)
        v["pool_records_author_independent"] = sum(1 for r in indep if r["source"] == src)
    json.dump({"seed": SEED, "fraction": FRAC, "method": "sha256 hash threshold", "by_source": report}, open(CLEAN / "split_stats.json", "w"), indent=1)
    if lost:
        log("split", f"warning: {len(lost)} pooled units no longer in corpus (kept in manifest)")
    log("split", f"seed={SEED} pool={len(pool)} engine={len(eng)} {report}")


if __name__ == "__main__":
    main()
