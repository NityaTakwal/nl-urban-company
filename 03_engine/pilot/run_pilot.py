"""Coverage pilot (prompt §5.2): ~50 engine-corpus records, stratified by source, tagged with codebook v0.
Draws ONLY from engine_corpus; pilot IDs are saved and excluded from the golden-set draw and prompt examples.
Coverage uses the denominators pre-registered in 03_engine/codebook.md.
Run: .venv/bin/python 03_engine/pilot/run_pilot.py [--model gemini-3.5-flash-lite] [--prompt v1]
v1: tags pass through tagging/validate.py (enum + evidence gate); coverage is computed on validated tags only."""
import argparse, json, random, re, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from collectors.common import CLEAN, ENGINE, read_jsonl, write_jsonl
from tagging.llm import call_json
from tagging.validate import GATED, DEFAULT, flatten, validate

HERE = Path(__file__).resolve().parent
SEED = 20261128
QUOTA = {"reddit": 20, "play": 12, "appstore": 8, "youtube": 7, "play_alt": 3}
MIN_LEN = 60          # pilot measures what a usable record can tell us; one-liners are measured separately


def subreddit(url):
    m = re.search(r"/r/([^/]+)/", url or "")
    return m.group(1) if m else None


def build_unit(r, by_id):
    ctx = []
    if r["source"] == "play_alt":
        alt = (r.get("thread_title") or "").replace("alt app: ", "")
        ctx.append(f"unit header: Google Play review of a COMPETING app ({alt}), not of UC; rating {r.get('rating')}/5. "
                   "UC appears only if the writer compares it.")
    elif r.get("thread_title"):
        ctx.append(("video title" if r["source"] == "youtube" else "thread title") + ": " + r["thread_title"])
    if r["source"] == "reddit":
        ctx.append(f"subreddit: r/{subreddit(r['source_url'])}")
        post = by_id.get(r["thread_id"])
        if post and post["id"] != r["id"]:
            ctx.append("post body: " + post["text"][:800])
        par = by_id.get(r.get("parent_id") or "")
        if par and par["kind"] == "comment":
            ctx.append("parent comment: " + par["text"][:500])
    if r.get("rating") and r["source"] in ("play", "appstore"):
        ctx.append(f"store rating: {r['rating']}/5 ({r['source']} review of the UC app)")
    return "CONTEXT:\n" + ("\n".join(ctx) or "(none)") + "\n\nTARGET:\n" + r["text"][:2500]


def sample(reddit_only=False, targeted=False, final=False):
    eng = read_jsonl(CLEAN / "engine_corpus.jsonl")
    if final:   # pilot 3b: the final pre-registered redraw (codebook.md, "Targeted Reddit re-test")
        from pilot.frame_reddit3b import frame
        excl = set()
        for f in ("pilot_ids.json", "pilot_reddit_ids.json", "pilot_reddit2_ids.json"):
            excl |= set(json.load(open(HERE / f)))
        excl |= {x["id"] for x in json.load(open(ENGINE / "golden" / "golden_ids.json"))}
        fr = frame()
        tids = sorted(t for t, v in fr.items() if v["post"]["id"] not in excl and any(c["id"] not in excl for c in v["comments"]))
        rng = random.Random(SEED + 3)
        out = []
        for t in rng.sample(tids, min(30, len(tids))):
            cs = sorted((c for c in fr[t]["comments"] if c["id"] not in excl), key=lambda r: r["id"])
            out += [fr[t]["post"], rng.choice(cs)]
        return out
    if targeted:   # third pilot: the one pre-registered re-test of moment-of-need fields on service-request threads (codebook.md)
        excl = set(json.load(open(HERE / "pilot_ids.json"))) | set(json.load(open(HERE / "pilot_reddit_ids.json"))) \
            | {x["id"] for x in json.load(open(ENGINE / "golden" / "golden_ids.json"))}
        pool = sorted((r for r in eng if r["source"] == "reddit" and r["query_family"] == "b" and r["length_chars"] >= MIN_LEN
                       and r["id"] not in excl), key=lambda r: r["id"])
        rng = random.Random(SEED + 2)
        rng.shuffle(pool)
        out, per_thread = [], defaultdict(int)
        for r in pool:   # at most 2 records per thread so a few large threads cannot dominate
            if per_thread[r["thread_id"]] < 2:
                per_thread[r["thread_id"]] += 1
                out.append(r)
            if len(out) == 40:
                break
        return out
    if reddit_only:   # second pilot: Reddit-only coverage (rule 2 of the decision rule); never overlaps golden or pilot 1
        excl = set(json.load(open(HERE / "pilot_ids.json"))) | {x["id"] for x in json.load(open(ENGINE / "golden" / "golden_ids.json"))}
        pool = sorted((r for r in eng if r["source"] == "reddit" and r["length_chars"] >= MIN_LEN and r["id"] not in excl),
                      key=lambda r: r["id"])
        rng = random.Random(SEED + 1)
        a = [r for r in pool if r["query_family"] == "a"]
        b = [r for r in pool if r["query_family"] == "b"]
        return rng.sample(a, 20) + rng.sample(b, 20)
    pools = defaultdict(list)
    for r in eng:
        if r["length_chars"] >= MIN_LEN:
            pools[r["source"]].append(r)
    rng = random.Random(SEED)
    out = []
    for src, k in QUOTA.items():
        out += rng.sample(sorted(pools[src], key=lambda r: r["id"]), k)
    return out


KNOWN_NEG = {"unknown", "nothing_stated", "", None, "none"}


def known(v):
    if isinstance(v, list):
        return any(x not in KNOWN_NEG for x in v)
    if isinstance(v, bool):
        return True
    return v not in KNOWN_NEG


DENOM_V0 = {  # pre-registered in codebook_v0.md
    "all": ["relevance", "post_type", "category", "redo_warranty_refund", "city"],
    "need": ["household_type", "acquisition_channel", "uc_tenure", "need_trigger", "planned_vs_reactive",
             "first_option_named", "next_turn_to", "off_app_alternatives", "other_categories"],
    "uc": ["post_job_expectation", "rebook_reason", "no_rebook_reason", "rebook_status"],
}
DENOM_V1 = {  # pre-registered in codebook.md (v1)
    "all": ["target_brand", "topic", "post_type", "category"],
    "relevant": ["city"],
    "need": ["need_trigger", "planned_vs_reactive", "first_option_stated", "next_will_use", "recommends",
             "off_app_alternatives", "household_type", "acquisition_channel"],
    "uc": ["uc_tenure", "booking_episodes", "gap_between_bookings", "rebook_status", "rebook_reason",
           "no_rebook_reason", "dissatisfaction_driver"],
}
BOOL_COVERAGE = {"need_without_uc", "same_pro_preference", "redo_warranty_refund"}   # reported as share true, not coverage


BASES = {"all": None, "relevant": None, "need": ("uc_customer_experience", "service_need_or_choice"),
         "uc": ("uc_customer_experience",)}


def coverage(rows, denom):
    res = {}
    for base, fields in denom.items():
        if base == "all":
            sel = rows
        elif base == "relevant":
            sel = [r for r in rows if r["tags"].get("relevance") != "not_relevant"]
        else:
            sel = [r for r in rows if r["tags"].get("relevance") in BASES[base]]
        for f in fields:
            by_src = defaultdict(lambda: [0, 0])
            for r in sel:
                by_src[r["source"]][1] += 1
                by_src[r["source"]][0] += known(r["tags"].get(f))
            k, n = sum(v[0] for v in by_src.values()), sum(v[1] for v in by_src.values())
            res[f] = {"denominator": base, "known": k, "n": n, "share": round(k / n, 3) if n else None,
                      "by_source": {s: f"{v[0]}/{v[1]}" for s, v in sorted(by_src.items())}}
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="gemini-3.5-flash-lite")
    ap.add_argument("--prompt", default="v1")
    ap.add_argument("--reddit-only", action="store_true")
    ap.add_argument("--reddit-targeted", action="store_true")
    ap.add_argument("--reddit-final", action="store_true")
    a = ap.parse_args()
    prompt = (ENGINE / "tagging" / f"prompt_{a.prompt}.md").read_text()
    denom = DENOM_V0 if a.prompt == "v0" else DENOM_V1
    corpus = read_jsonl(CLEAN / "corpus.jsonl")
    by_id = {r["id"]: r for r in corpus}
    recs = sample(a.reddit_only, a.reddit_targeted, a.reddit_final)
    suffix = "_reddit3b" if a.reddit_final else "_reddit2" if a.reddit_targeted else "_reddit" if a.reddit_only else ""
    json.dump(sorted(r["id"] for r in recs), open(HERE / f"pilot{suffix}_ids.json", "w"), indent=0)
    rows, metas = [], []
    for i, r in enumerate(recs, 1):
        unit = build_unit(r, by_id)
        raw, meta = call_json(a.model, prompt, unit)
        raw = flatten(raw)
        if a.prompt != "v0":
            tags, issues = validate(raw, r["text"], r["source"])
        else:
            tags, issues = raw, []
        rows.append({"id": r["id"], "source": r["source"], "unit": unit, "raw": raw, "tags": tags, "issues": issues})
        metas.append(meta)
        print(f"{i}/{len(recs)} {r['id']} {tags.get('relevance')}", flush=True)
    tag = f"{a.model}_{a.prompt}{suffix}"
    write_jsonl(ENGINE / "data" / "pilot" / f"pilot_tags_{tag}.jsonl", rows)   # contains raw text: gitignored
    cov = coverage(rows, denom)
    raw_cov = coverage([{**r, "tags": {**r["raw"], "relevance": r["tags"].get("relevance")}} for r in rows], denom) if a.prompt != "v0" else cov
    issues = defaultdict(int)
    for r in rows:
        for i in r["issues"]:
            issues[i.split(":")[0] + (": gate" if "evidence" in i else ": enum" if "invalid" in i else ": other")] += 1
    rel = defaultdict(int)
    for r in rows:
        rel[r["tags"].get("relevance")] += 1
    set_vals = [(f, r["raw"]) for r in rows for f in GATED if known(r["raw"].get(f)) and r["raw"].get(f) not in (False, DEFAULT.get(f), [])]
    omitted = sum(1 for f, raw in set_vals if not (raw.get("evidence") or {}).get(f))
    evidence_omission = {"set_values": len(set_vals), "no_evidence": omitted, "rate": round(omitted / max(1, len(set_vals)), 3)}
    booleans = {f: sum(bool(r["tags"].get(f)) for r in rows) for f in BOOL_COVERAGE} if a.prompt != "v0" else {}
    summary = {"model": a.model, "prompt": a.prompt, "n": len(rows), "relevance_mix": dict(rel), "coverage": cov,
               "coverage_before_validation": {f: v["share"] for f, v in raw_cov.items()}, "validation_issues": dict(issues),
               "boolean_true_counts": booleans, "evidence_omission": evidence_omission,
               "calls_uncached": sum(not m["cached"] for m in metas),
               "in_tok": sum(m.get("in_tok", 0) for m in metas), "out_tok": sum(m.get("out_tok", 0) for m in metas)}
    json.dump(summary, open(HERE / f"coverage_{tag}.json", "w"), indent=1)
    print(json.dumps({k: v for k, v in summary.items() if k not in ("coverage", "coverage_before_validation")}))
    for f, v in cov.items():
        print(f"{f:22s} {v['denominator']:8s} {v['known']:>3}/{v['n']:<3} {v['share']} (pre-gate {summary['coverage_before_validation'][f]})  {v['by_source']}")


if __name__ == "__main__":
    main()
