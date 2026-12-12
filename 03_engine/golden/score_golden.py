"""Golden-set evaluation (prompt §5.2): tag the 40 golden units with each model, then score the taggers against the
hand-labelled gold.
Run: .venv/bin/python 03_engine/golden/score_golden.py tag [--model M] [--prompt v2]
     .venv/bin/python 03_engine/golden/score_golden.py score
Accuracy is reported three ways per field, because "unknown" agreements inflate plain accuracy on sparse fields:
  all-40 exact match; exact match on the field's pre-registered denominator (gold relevance); and positive
  precision / recall (non-default values only)."""
import argparse, json, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from collectors.common import ENGINE, read_jsonl, write_jsonl
from tagging.llm import call_json
from tagging.validate import DEFAULT, derive_relevance, flatten, validate

HERE = Path(__file__).resolve().parent
DATA = ENGINE / "data" / "golden"
MODELS = ["gemini-3.5-flash-lite", "gpt-5.4-nano"]
# Field -> denominator (gold relevance values), as pre-registered in codebook.md; None = all units
FIELDS = {
    "relevance": None, "target_brand": None, "uc_use_shown": None, "topic": None, "post_type": None, "category": None,
    "city": ("uc_customer_experience", "service_need_or_choice", "uc_product_experience", "provider_or_investor", "uc_app_feedback"),
    "uc_tenure": ("uc_customer_experience",), "booking_episodes": ("uc_customer_experience",),
    "rebook_status": ("uc_customer_experience",), "no_rebook_reason": ("uc_customer_experience",),
    "dissatisfaction_driver": ("uc_customer_experience",),
    "planned_vs_reactive": ("uc_customer_experience", "service_need_or_choice"),
    "need_trigger": ("uc_customer_experience", "service_need_or_choice"),
    "need_without_uc": None, "redo_warranty_refund": None, "same_pro_preference": None,
}
HEADLINE = ["relevance", "category", "dissatisfaction_driver", "rebook_status", "booking_episodes", "no_rebook_reason",
            "uc_tenure", "planned_vs_reactive", "city"]


CITY_ALIAS = {"gurugram": "gurgaon", "bengaluru": "bangalore", "bombay": "mumbai", "new delhi": "delhi", "calcutta": "kolkata",
              "madras": "chennai", "hyd": "hyderabad", "blr": "bangalore", "ggn": "gurgaon"}
BOOLS = {"uc_use_shown", "need_without_uc", "redo_warranty_refund", "same_pro_preference"}


def canon(f, v):
    if isinstance(v, str) and v.lower() in ("true", "false"):
        v = v.lower() == "true"
    if f == "uc_use_shown":   # only `true` drives relevance; the codebook never separated false from unclear (A used one, B the other)
        return v is True
    if isinstance(v, list):
        return tuple(sorted(set(x for x in v if x not in ("unknown", "none", ""))))
    if f == "city":
        c = (v or "unknown").strip().lower()
        return CITY_ALIAS.get(c, c)
    return v


def is_default(f, v):
    return v in (None, "unknown", "none", (), "", False) or v == DEFAULT.get(f)


def tag(model, prompt_name, units="golden_units.jsonl", prefix="tags"):
    prompt = (ENGINE / "tagging" / f"prompt_{prompt_name}.md").read_text()
    rows = []
    for u in read_jsonl(DATA / units):
        raw, _ = call_json(model, prompt, u["unit"])
        target = u["unit"].split("TARGET:\n", 1)[1]
        tags, issues = validate(flatten(raw), target, u["source"])
        rows.append({"id": u["id"], "tags": tags, "issues": issues})
    write_jsonl(DATA / f"{prefix}_{model}_{prompt_name}.jsonl", rows)
    print(f"tagged {len(rows)} with {model} {prompt_name}")


def labels(path, units="golden_units.jsonl"):
    src = {u["id"]: u["source"] for fn in ([units] if isinstance(units, str) else units) for u in read_jsonl(DATA / fn)}
    out = {}
    for r in read_jsonl(path):
        lab = {k: (v.lower() == "true" if isinstance(v, str) and v.lower() in ("true", "false") and k in BOOLS else v)
               for k, v in r["labels"].items()}
        lab.setdefault("relevance", derive_relevance({**DEFAULT, **lab}, src.get(r["id"])))
        out[r["id"]] = lab
    return out


def compare(pred, gold, f, base):
    ids = [i for i in gold if base is None or gold[i].get("relevance") in base]
    n = len(ids)
    hit = sum(canon(f, pred[i].get(f)) == canon(f, gold[i].get(f)) for i in ids)
    tp = sum(not is_default(f, canon(f, gold[i].get(f))) and canon(f, pred[i].get(f)) == canon(f, gold[i].get(f)) for i in ids)
    pp = sum(not is_default(f, canon(f, pred[i].get(f))) for i in ids)
    gp = sum(not is_default(f, canon(f, gold[i].get(f))) for i in ids)
    return {"n": n, "acc": round(hit / n, 3) if n else None, "pos_precision": round(tp / pp, 3) if pp else None,
            "pos_recall": round(tp / gp, 3) if gp else None, "gold_positive": gp}


def kappa(a, b, f, ids):
    xa, xb = [str(canon(f, a[i].get(f))) for i in ids], [str(canon(f, b[i].get(f))) for i in ids]
    n = len(ids)
    if not n:
        return None
    po = sum(x == y for x, y in zip(xa, xb)) / n
    ca, cb = Counter(xa), Counter(xb)
    pe = sum(ca[k] * cb[k] for k in ca) / n / n
    return round((po - pe) / (1 - pe), 3) if pe < 1 else None


def verdict(m):
    """Pre-registered pass rule (codebook.md, held-out test set)."""
    if (m["gold_positive"] or 0) < 10:
        return "unvalidated"
    ok = (m["acc"] or 0) >= 0.80 and m["acc"] > m["majority"] and (m["pos_precision"] or 0) >= 0.70 and (m["pos_recall"] or 0) >= 0.70
    return "pass" if ok else "fail"


def score(which="test"):
    """Tagger output against the hand-labelled gold. test = 70 held-back posts (the accuracy figures);
    dev = 40 tuning posts (prompt work only, never reported as accuracy)."""
    pre = "" if which == "dev" else "test_"
    units = "golden_units.jsonl" if which == "dev" else "test_units.jsonl"
    gold = labels(DATA / ("tuning_gold.jsonl" if which == "dev" else "test_gold.jsonl"), units)
    preds = {p.stem[len(pre) + 5:]: {r["id"]: r["tags"] for r in read_jsonl(p)} for p in sorted(DATA.glob(f"{pre}tags_*.jsonl"))}
    res = {}
    for f, base in FIELDS.items():
        ids = sorted(i for i in gold if base is None or gold[i].get("relevance") in base)
        majority = Counter(str(canon(f, gold[i].get(f))) for i in ids).most_common(1)
        maj = round(majority[0][1] / len(ids), 3) if ids else None
        res[f] = {"denominator": "all" if base is None else "/".join(base), "n": len(ids), "majority_baseline_acc": maj}
        for m, pr in preds.items():
            c = compare(pr, gold, f, base)
            res[f][m] = {**c, "kappa": kappa(pr, gold, f, ids), "verdict": verdict({**c, "majority": maj or 0})}
    json.dump(res, open(HERE / ("golden_scores.json" if which == "dev" else "test_scores.json"), "w"), indent=1)
    print(f"{'field':24s} {'n':>3s} {'major':>6s}  " + "  ".join(f"{m[:26]:>48s}" for m in sorted(preds)))
    for f, v in res.items():
        print(f"{f:24s} {v['n']:>3} {v['majority_baseline_acc']!s:>6}  "
              + "  ".join(f"{str(v[m]['acc']) + ' k' + str(v[m]['kappa']) + ' P' + str(v[m]['pos_precision']) + ' R' + str(v[m]['pos_recall']) + ' +' + str(v[m]['gold_positive']) + ' ' + v[m]['verdict']:>48}" for m in sorted(preds)))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["tag", "score"])
    ap.add_argument("--model")
    ap.add_argument("--prompt", default="v3")
    ap.add_argument("--set", choices=["dev", "test"], default="test")
    a = ap.parse_args()
    if a.cmd == "tag":
        for m in ([a.model] if a.model else MODELS[:1]):   # nano dropped after the dev set (codebook.md)
            tag(m, a.prompt, *(("test_units.jsonl", "test_tags") if a.set == "test" else ("golden_units.jsonl", "tags")))
    else:
        score(a.set)
