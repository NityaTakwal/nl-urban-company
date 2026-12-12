"""Build the discovery engine's data files for the web root (web/engine/):

- summary.json: aggregates only (volumes, field accuracy, coded-sample estimates, claims, pipeline numbers). No post
  text, so it is safe to commit. The page renders its overview from this file without waiting for the posts.
- engine.json: the name-redacted engine corpus (post text), with the tagger's validated fields and, for the 300
  coded-sample records, the owner's hand labels. Gitignored until the redaction precision/recall check (M8) passes.

The set-aside pool used to build agent-run personas is never included. The page (web/engine/index.html) is static; the only server code is web/api/.
Run: .venv/bin/python 03_engine/redact.py && .venv/bin/python 03_engine/site/build.py"""
import json, re, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from collectors.common import CLEAN, ENGINE, read_jsonl
from golden.estimate_sample import PLAY, wilson
from golden.score_golden import canon, labels

ROOT = ENGINE.parent
OUT = ROOT / "web" / "engine"
GOLD = ENGINE / "data" / "golden"
TAGS = ENGINE / "data" / "tagged" / "sample2000_tags_gemini-3.5-flash-lite_v3.jsonl"
EST_FIELDS = ["dissatisfaction_driver", "rebook_status", "no_rebook_reason", "booking_episodes", "uc_tenure", "category"]
MODEL = "gemini-3.5-flash-lite_v3"
# Hand labels attached to coded-sample records, so the page can list the exact posts behind an estimate.
CODED = {"relevance": "rel", "dissatisfaction_driver": "driver", "rebook_status": "rebook", "no_rebook_reason": "no_rebook",
         "booking_episodes": "episodes", "uc_tenure": "tenure", "category": "category", "need_trigger": "trigger",
         "redo_warranty_refund": "redo"}


def claims():
    rows = []
    for line in (ROOT / "CLAIMS.md").read_text().splitlines():
        m = re.match(r"\|\s*([CA]\d{3})\s*\|(.*)", line)
        if m:
            cells = [c.strip() for c in m.group(2).split("|")]
            rows.append({"id": m.group(1), "claim": cells[0], "source": cells[1], "n": cells[2], "method": cells[3], "confidence": cells[4]})
    return rows


def coded_labels():
    """Hand-labelled gold for the 300 coded-sample records: {id: {stratum, rel, driver, ...}}."""
    strat = {x["id"]: x["stratum"] for x in json.load(open(ENGINE / "golden" / "sample_ids.json"))}
    gold = labels(GOLD / "sample_gold.jsonl", [f"sample_units_b{b}.jsonl" for b in (1, 2, 3)])
    out = {}
    for i, lab in gold.items():
        row = {"stratum": strat[i]}
        for f, k in CODED.items():
            v = canon(f, lab.get(f))
            row[k] = list(v) if isinstance(v, tuple) else (v if v not in (None, "") else "unknown")
        out[i] = row
    return out


def main():
    tags = {r["id"]: r["tags"] for r in read_jsonl(TAGS) if r["tags"]} if TAGS.exists() else {}
    coded = coded_labels()
    recs, hidden = [], 0
    for r in read_jsonl(CLEAN / "engine_corpus_redacted.jsonl"):
        if not r.get("public_ok", True):   # records that may still hold a name are hidden
            hidden += 1
            continue
        rec = {"id": r["id"], "src": r["source"], "kind": r.get("kind"), "date": (r.get("created_at") or "")[:10],
               "stars": r.get("rating"), "lang": r.get("lang_guess"), "uc": bool(r.get("mentions_uc")),
               "title": (r.get("thread_title") or "")[:160], "text": r["text"], "tags": tags.get(r["id"])}
        if r["id"] in coded:
            rec["coded"] = coded[r["id"]]
        recs.append(rec)
    found = sum("coded" in r for r in recs)
    assert found == len(coded) == 300, f"coded-sample join: {found} of {len(coded)} found in the redacted corpus"

    test = json.load(open(ENGINE / "golden" / "test_scores.json"))
    dev = json.load(open(ENGINE / "golden" / "golden_scores.json"))
    est = json.load(open(ENGINE / "golden" / "sample_estimates.json"))
    counts = json.load(open(ENGINE / "tagging" / "sample2000_counts.json"))
    stats = json.load(open(CLEAN / "clean_stats.json"))
    pick = lambda e: {"n": e["n"], "n_eff": e["n_eff"], **{f: e[f] for f in EST_FIELDS if f in e}}
    uc_cust = [c for c in coded.values() if c["rel"] == "uc_customer_experience"]
    trig = Counter(c["trigger"] for c in uc_cust if c["trigger"] != "unknown")
    n_trig = sum(trig.values())
    src = [s for s in stats if not s.startswith("_")]

    summary = {
        "built": "redacted engine corpus; the held-out pool is excluded",
        "volumes": dict(Counter(r["src"] for r in recs)),
        "dates": {s: [min(d), max(d)] for s in {r["src"] for r in recs} if (d := [r["date"] for r in recs if r["src"] == s and r["date"]])},
        "tagged": sum(r["tags"] is not None for r in recs),
        "fields": {f: {"acc": v.get(MODEL, {}).get("acc"), "verdict": v.get(MODEL, {}).get("verdict"), "n": v.get(MODEL, {}).get("n"),
                       "precision": v.get(MODEL, {}).get("pos_precision"), "recall": v.get(MODEL, {}).get("pos_recall"),
                       "majority": v.get("majority_baseline_acc"), "kappa": v.get(MODEL, {}).get("kappa"),
                       "denominator": v.get("denominator")} for f, v in test.items()},
        "yield": est["yield"],
        "estimates": {"store_1_2": pick(est["store_1_2"]), "play_weighted": pick(est["store_pooled_play_weighted"]),
                      "reddit": pick(est["per_stratum"]["reddit_uc"])},
        "ranked": est["ranked_pairs"],
        "play_histogram": PLAY,
        "triggers": {"n_uc_customers": len(uc_cust), "n_stated": n_trig, "counts": dict(trig.most_common()),
                     "breakdown_share": {"share": round(trig["breakdown_or_fault"] / n_trig, 3), "ci95": wilson(trig["breakdown_or_fault"], n_trig)} if n_trig else None},
        "tagger_run": {"drawn": len(json.load(open(ENGINE / "tagging" / "sample2000_ids.json"))["ids"]), "tagged": counts["n_tagged"] - counts["missing"],
                       "by_source": counts["n_by_source"], "not_tagged": counts["not_tagged"],
                       "relevance_by_source": {s: p["shares"] for s, p in counts["fields"]["relevance"]["per_source"].items() if p["n"]}},
        "pipeline": {"raw": sum(stats[s]["raw"] for s in src), "clean": sum(stats[s]["clean_final"] for s in src),
                     "engine": len(recs), "hidden_for_names": hidden, "held_out_pool": sum(stats[s]["clean_final"] for s in src) - len(recs) - hidden,
                     "dev_n": dev["relevance"]["n"], "dev_kappa_relevance": dev["relevance"]["gemini-3.5-flash-lite_v2"]["kappa"],
                     "test_n": test["relevance"]["n"], "test_kappa_relevance": test["relevance"][MODEL]["kappa"],
                     "fields_tested": len(test), "fields_passed": sum(v.get(MODEL, {}).get("verdict") == "pass" for v in test.values()),
                     "coded_n": len(coded), "coded_uc_customers": est["yield"]["total_uc_customers"]},
        "claims": claims(),
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1))
    (OUT / "engine.json").write_text(json.dumps({"records": recs}, ensure_ascii=False, separators=(",", ":")))
    print(f"{len(recs)} records, {summary['tagged']} tagged, {found} coded; "
          f"engine.json {(OUT / 'engine.json').stat().st_size / 1e6:.1f} MB, summary.json {(OUT / 'summary.json').stat().st_size / 1e3:.0f} kB")


if __name__ == "__main__":
    main()
