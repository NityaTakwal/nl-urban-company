"""Redaction check (M8): reproducible samples + recall/precision of redact.py against hand labels.
Usage (from repo root, .venv python):
  redaction_check.py sample 1|2        draw round-n samples (seed 1000+n); round 2 excludes all round-1 ids
  redaction_check.py show N a|b LO HI  print records LO..HI of sample a (random) or b (name-cue enriched) for hand labelling
  redaction_check.py label N a|b       read stdin lines "idx<TAB>substring[<TAB>occurrence]"; stores char offsets only
  redaction_check.py sample 3          round 3: 300 cue-enriched (3 strata) + 200 random, excluding rounds 1-2
  redaction_check.py label 3 a|b       same stdin format; stores offsets in data/clean/redaction_labels_r3.jsonl
  redaction_check.py score3            round 3 recall/precision for rules alone, LLM alone, union (needs llm_names.jsonl)
  redaction_check.py score N           recall / precision per sample against data/clean/redaction_labels.jsonl
Labels hold ids and offsets only (data/ is gitignored)."""
import json, random, re, sys
from pathlib import Path
D = Path(__file__).resolve().parent / "data" / "clean"
CUE = re.compile(r"\b(bhaiya|bhaiyya|bhai|didi|ji|technician|professional named|named|mr|ms|mrs|miss|uncle|aunty|auntie|sir|madam|his name|her name|their name)\b", re.I)
N_A, N_B = 200, 100


def rows(p):
    return [json.loads(l) for l in open(p, encoding="utf-8")]


S1 = re.compile(r"\b(technician|professional|partner|executive|agent|manager|bhaiya|bhaiyya|bhai|didi|anna|garu|akka|madam|sir|uncle|aunty|mr|ms|mrs|named|his name|her name)\b", re.I)
S2 = re.compile(r"\b(thanks to|thank you|thanks|spoke to|talked to|along with|from support|customer care|name is|called)\b", re.I)
S3 = re.compile(r"(?<=[a-z,;] )[A-Z][a-z]{2,}")


def sample3():
    orig = rows(D / "engine_corpus.jsonl")
    rng = random.Random(1003)
    used = set()
    for r in (1, 2):
        s = json.load(open(D / f"redaction_samples_r{r}.json"))
        used |= set(s["a"]) | set(s["b"])
    pool = [r for r in orig if r["id"] not in used]
    a = [r["id"] for r in rng.sample(pool, 200)]
    taken = set(a)
    b = []
    for rx in (S1, S2, S3):
        cand = [r["id"] for r in pool if r["id"] not in taken and rx.search(r["text"])]
        pick = rng.sample(cand, 100)
        taken |= set(pick)
        b += pick
        print(f"stratum pool {len(cand)}")
    json.dump({"a": a, "b": b}, open(D / "redaction_samples_r3.json", "w"))
    print(f"round 3: a={len(a)} b={len(b)}")


def sample(rnd):
    if rnd == 3:
        return sample3()
    orig = rows(D / "engine_corpus.jsonl")
    rng = random.Random(1000 + rnd)
    used = set()
    if rnd > 1:
        for r in range(1, rnd):
            s = json.load(open(D / f"redaction_samples_r{r}.json"))
            used |= set(s["a"]) | set(s["b"])
    pool = [r["id"] for r in orig if r["id"] not in used]
    a = rng.sample(pool, 200 if True else 0)
    cue = [r["id"] for r in orig if r["id"] not in used and r["id"] not in set(a) and CUE.search(r["text"])]
    b = rng.sample(cue, N_B)
    json.dump({"a": a, "b": b}, open(D / f"redaction_samples_r{rnd}.json", "w"))
    print(f"round {rnd}: a={len(a)} b={len(b)} (cue pool {len(cue)})")


def load(rnd, part):
    s = json.load(open(D / f"redaction_samples_r{rnd}.json"))[part]
    o = {r["id"]: r["text"] for r in rows(D / "engine_corpus.jsonl")}
    return s, o


def show(rnd, part, lo, hi):
    ids, o = load(rnd, part)
    for i in range(lo, min(hi, len(ids))):
        print(f"#{i}: {o[ids[i]]}\n")


def label(rnd, part):
    ids, o = load(rnd, part)
    lf = D / ("redaction_labels_r3.jsonl" if rnd == 3 else "redaction_labels.jsonl")
    keep = [json.loads(l) for l in open(lf)] if lf.exists() else []
    keep = [k for k in keep if not (k["round"] == rnd and k["part"] == part and k["id"] in set(ids) and k.get("_batch") == 1)]
    out = []
    for line in sys.stdin:
        line = line.rstrip("\n")
        if not line.strip():
            continue
        f = line.split("\t")
        i, sub, nth = int(f[0]), f[1], int(f[2]) if len(f) > 2 else 0
        t = o[ids[i]]
        pos = [m.start() for m in re.finditer(re.escape(sub), t)]
        if len(pos) <= nth:
            print(f"LABEL NOT FOUND idx {i}"); continue
        out.append({"round": rnd, "part": part, "id": ids[i], "start": pos[nth], "end": pos[nth] + len(sub)})
    with open(lf, "a") as fh:
        for r in out:
            fh.write(json.dumps(r) + "\n")
    print(f"stored {len(out)} spans")


def mask_gaps(orig, red):
    """Offsets in orig covered by [name] masks, recovered by aligning the unchanged pieces."""
    parts = red.split("[name]")
    gaps, pos = [], 0
    for k, p in enumerate(parts):
        if k == 0:
            pos = len(p); continue
        nxt = orig.find(p, pos) if p else len(orig)
        if p == "" and k < len(parts) - 1:
            nxt = pos  # adjacent masks cannot occur (spans merge); be safe
        gaps.append((pos, nxt))
        pos = nxt + len(p)
    return gaps


def score(rnd):
    s = json.load(open(D / f"redaction_samples_r{rnd}.json"))
    o = {r["id"]: r["text"] for r in rows(D / "engine_corpus.jsonl")}
    rd = {r["id"]: r["text"] for r in rows(D / "engine_corpus_redacted.jsonl")}
    labs = [json.loads(l) for l in open(D / "redaction_labels.jsonl")]
    for part in "ab":
        ids = set(s[part])
        L = [l for l in labs if l["round"] == rnd and l["part"] == part and l["id"] in ids]
        hit = miss = masks = good = 0
        bad_rec = set()
        for i in s[part]:
            g = mask_gaps(o[i], rd[i])
            ls = [(l["start"], l["end"]) for l in L if l["id"] == i]
            for a, b in ls:
                cov = sum(max(0, min(b, e) - max(a, st)) for st, e in g)
                if cov * 2 >= (b - a):
                    hit += 1
                else:
                    miss += 1; bad_rec.add(i)
            masks += len(g)
            good += sum(1 for st, e in g if any(min(e, b) > max(st, a) for a, b in ls))
        n = hit + miss
        print(f"round {rnd} sample {part}: records={len(ids)} names={n} recall={hit}/{n}={hit/max(n,1):.3f} "
              f"precision={good}/{masks}={good/max(masks,1):.3f} records_with_miss={len(bad_rec)}")


def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / d
    return (c - h, c + h)


def score3():
    """Recall/precision on the round-3 sample for rules alone, LLM alone and the union; a and b pooled and separately."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import spacy
    from redact import redact
    from redact_llm import load_names
    nlp = spacy.load("en_core_web_sm", disable=["parser", "lemmatizer", "tagger", "attribute_ruler"])
    names = load_names()
    s = json.load(open(D / "redaction_samples_r3.json"))
    o = {r["id"]: r["text"] for r in rows(D / "engine_corpus.jsonl")}
    labs = [json.loads(l) for l in open(D / "redaction_labels_r3.jsonl")]
    for method, kw in (("rules", dict(use_rules=True, llm=False)), ("llm", dict(use_rules=False, llm=True)), ("union", dict(use_rules=True, llm=True))):
        for part in ("a", "b", "ab"):
            hit = n = masks = good = 0
            for pt in part:
                for i in s[pt]:
                    t = o[i]
                    red, _ = redact(t, nlp(t), names.get(i, []) if kw["llm"] else [], use_rules=kw["use_rules"])
                    g = mask_gaps(t, red)
                    ls = [(l["start"], l["end"]) for l in labs if l["id"] == i]
                    for a_, b_ in ls:
                        n += 1
                        hit += sum(max(0, min(b_, e) - max(a_, st)) for st, e in g) * 2 >= (b_ - a_)
                    masks += len(g)
                    good += sum(1 for st, e in g if any(min(e, b_) > max(st, a_) for a_, b_ in ls))
            lo, hi = wilson(hit, n)
            print(f"{method:5s} {part:2s}: recall {hit}/{n}={hit/max(n,1):.3f} (95% Wilson {lo:.3f}-{hi:.3f}); precision {good}/{masks}={good/max(masks,1):.3f}")


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "sample": sample(int(sys.argv[2]))
    elif c == "show": show(int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]))
    elif c == "label": label(int(sys.argv[2]), sys.argv[3])
    elif c == "score3": score3()
    elif c == "score": score(int(sys.argv[2]))
