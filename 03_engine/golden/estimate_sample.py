"""Core-claim estimates from the hand-labelled coded sample (codebook.md, "Coded-sample estimator", pre-registered).
Shares are within gold relevance = uc_customer_experience, per stratum, plus one pooled store figure reweighted to the
public Play star histogram. Pooled intervals are Wilson on the Kish effective n of the weighted UC-customer units.
Writes golden/sample_estimates.json (aggregates only, no text).
Run: .venv/bin/python 03_engine/golden/estimate_sample.py"""
import json, math, sys
from collections import Counter
from itertools import combinations
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from collectors.common import ENGINE, read_jsonl
from golden.score_golden import canon, labels

HERE = Path(__file__).resolve().parent
D = ENGINE / "data" / "golden"
PLAY = {1: 0.029, 2: 0.004, 3: 0.011, 4: 0.094, 5: 0.862}
STRATA = [f"store_{s}" for s in range(1, 6)] + ["reddit_uc"]
LISTS = ["dissatisfaction_driver", "no_rebook_reason"]
CATS = ["rebook_status", "booking_episodes", "uc_tenure", "category"]
MIN_YIELD = 100   # PM_LOG commitment: below this, drivers are stated as present, not ranked


def wilson(k, n, z=1.96):
    if not n:
        return None
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(max(0, c - h), 3), round(min(1, c + h), 3)]


def values(f, lab):
    v = canon(f, lab.get(f))
    if f in LISTS:
        return set(v or ())
    return {str(v if v not in (None, "") else "unknown")}


def shares(units, w=None):
    """units: list of gold label dicts (UC customers). w: matching weights, or None for unweighted."""
    w = w or [1.0] * len(units)
    sw = sum(w)
    neff = sw * sw / sum(x * x for x in w) if units else 0
    out = {"n": len(units), "n_eff": round(neff, 1)}
    for f in LISTS + CATS:
        c = Counter()
        for lab, x in zip(units, w):
            for v in values(f, lab):
                c[v] += x
        out[f] = {v: {"share": round(k / sw, 3), "ci95": wilson(k / sw * neff, neff)} for v, k in c.most_common()}
    return out


def ranked(est, f):
    """Pairs of labels whose 95% intervals do not overlap (pre-registered ranking rule)."""
    items = [(v, s["ci95"]) for v, s in est[f].items() if s["ci95"]]
    return [[a, b] for (a, ca), (b, cb) in combinations(items, 2) if ca[0] > cb[1] or cb[0] > ca[1]]


def main():
    """Gold: the owner's hand labels for the 300 coded-sample posts (data/golden/sample_gold.jsonl)."""
    strat = {x["id"]: x["stratum"] for x in json.load(open(HERE / "sample_ids.json"))}
    gold = labels(D / "sample_gold.jsonl", [f"sample_units_b{b}.jsonl" for b in (1, 2, 3)])
    assert len(gold) == 300, len(gold)
    drawn = Counter(strat[i] for i in gold)
    cust = {s: [gold[i] for i in gold if strat[i] == s and gold[i]["relevance"] == "uc_customer_experience"] for s in STRATA}
    res = {"yield": {s: {"drawn": drawn[s], "uc_customers": len(cust[s]), "rate": round(len(cust[s]) / drawn[s], 3),
                         "rate_ci95": wilson(len(cust[s]), drawn[s])} for s in STRATA},
           "relevance_mix": {s: dict(Counter(gold[i]["relevance"] for i in gold if strat[i] == s)) for s in STRATA}}
    total = sum(len(v) for v in cust.values())
    res["yield"]["total_uc_customers"] = total
    res["per_stratum"] = {s: shares(cust[s]) for s in STRATA}
    res["store_1_2"] = shares(cust["store_1"] + cust["store_2"])
    pu, pw = [], []
    for s in range(1, 6):
        for lab in cust[f"store_{s}"]:
            pu.append(lab)
            pw.append(PLAY[s] / drawn[f"store_{s}"])   # unit weight = population share of the band / units drawn from it
    res["store_pooled_play_weighted"] = shares(pu, pw)
    res["ranking_allowed"] = total >= MIN_YIELD
    est = lambda k: res[k] if k in res else res["per_stratum"][k]
    res["ranked_pairs"] = {k: ranked(est(k), "dissatisfaction_driver") for k in ("store_pooled_play_weighted", "store_1_2", "reddit_uc")} \
        if res["ranking_allowed"] else "yield below %d: drivers stated as present, not ranked" % MIN_YIELD
    json.dump(res, open(HERE / "sample_estimates.json", "w"), indent=1)
    print("yield", {s: (v["uc_customers"], v["drawn"]) for s, v in res["yield"].items() if isinstance(v, dict)}, "total", total)
    for k in ("store_pooled_play_weighted", "store_1_2", "reddit_uc"):
        e = est(k)
        print(f"\n{k}  n={e['n']} n_eff={e['n_eff']}")
        for f in ("dissatisfaction_driver", "rebook_status", "no_rebook_reason"):
            print(f"  {f}: " + "; ".join(f"{v} {s['share']} {s['ci95']}" for v, s in list(e[f].items())[:6]))


if __name__ == "__main__":
    main()
