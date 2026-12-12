"""Numbers behind 06_problem/problem_cards.md (claims C021 onward).

Run: .venv/bin/python -I 06_problem/problem_calcs.py
Reads: 03_engine/data/golden/sample_gold.jsonl + sample_units_b*.jsonl (hand-labelled coded sample, 300 units; UC-customer count is computed),
       03_engine/data/clean/engine_corpus_redacted.jsonl (20,922 public posts), 02_metric/tree_model.py (assumption model).
Does NOT read persona_pool*.jsonl (held out).
Every score below is a judgement against the rubric printed with it; every chain factor is an ASSUMPTION with a range.
"""
import sys, json, math, re, itertools, collections
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_ROOT / "03_engine"))
sys.path.insert(0, str(_ROOT / "02_metric"))
from collectors.common import ENGINE
from golden.score_golden import labels
import tree_model as t

C = collections.Counter
D = ENGINE / "data" / "golden"
strat = {x["id"]: x["stratum"] for x in json.load(open(ENGINE / "golden" / "sample_ids.json"))}
gold = labels(D / "sample_gold.jsonl", [f"sample_units_b{b}.jsonl" for b in (1, 2, 3)])
units = {}
for b in (1, 2, 3):
    for l in open(D / f"sample_units_b{b}.jsonl"):
        r = json.loads(l)
        units[r["id"]] = r
cust = {i: g for i, g in gold.items() if g["relevance"] == "uc_customer_experience"}
N = len(cust)
assert len(gold) == 300 and N > 0


def wilson(k, n, z=1.96):
    if not n:
        return None
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (round(100 * max(0, c - h)), round(100 * min(1, c + h)))


A_CATS = {"cleaning_pest", "ac_appliance", "electric_plumb_carp", "painting_other"}
PLAY = {1: 0.029, 2: 0.004, 3: 0.011, 4: 0.094, 5: 0.862}
drawn = C(strat[i] for i in gold)
store = [(i, g) for i, g in cust.items() if strat[i].startswith("store")]
w = {i: PLAY[int(strat[i][-1])] / drawn[strat[i]] for i, g in store}
sw = sum(w.values())
neff = sw * sw / sum(x * x for x in w.values())


def cut(name, pred):
    raw = sum(1 for g in cust.values() if pred(g))
    ws = sum(w[i] for i, g in store if pred(g)) / sw
    print(f"  {name:38s} raw {raw:3d}/{N} = {100*raw/N:4.1f}% {wilson(raw,N)} | Play-weighted {100*ws:4.1f}% {wilson(ws*neff,neff)} (n_eff {neff:.1f})")


print(f"== 1. Coded-sample cuts (UC customers, n={N}; store n={len(store)} reweighted to the public Play star histogram)")
cut("segment A long-cycle home-care", lambda g: g["category"] in A_CATS)
cut("  A1 cleaning & pest", lambda g: g["category"] == "cleaning_pest")
cut("  A2 AC/appliance + electric/plumb/carp", lambda g: g["category"] in ("ac_appliance", "electric_plumb_carp"))
cut("beauty & wellness", lambda g: g["category"] == "beauty_wellness")
cut("InstaHelp", lambda g: g["category"] == "instahelp")
cut("category unknown", lambda g: g["category"] == "unknown")
cut("city known", lambda g: g["city"] != "unknown")
cut("tenure known", lambda g: g["uc_tenure"] != "unknown")
cut("first_time (tenure)", lambda g: g["uc_tenure"] == "first_time")
cut("need trigger known", lambda g: g["need_trigger"] != "unknown")
cut("  trigger = breakdown_or_fault", lambda g: g["need_trigger"] == "breakdown_or_fault")
cut("  trigger = cycle_due", lambda g: g["need_trigger"] == "cycle_due")
cut("  trigger = move_or_new_home", lambda g: g["need_trigger"] == "move_or_new_home")
cut("planned_vs_reactive known", lambda g: g["planned_vs_reactive"] != "unknown")
cut("  reactive", lambda g: g["planned_vs_reactive"] == "reactive")
cut("same_pro_preference", lambda g: g["same_pro_preference"])
cut("one booking episode described", lambda g: g["booking_episodes"] == "one")
cut("two or more episodes", lambda g: g["booking_episodes"] == "two_or_more")
cut("rebook_status = rebooked", lambda g: g["rebook_status"] == "rebooked")
cut("rebook_status = lost", lambda g: g["rebook_status"] == "lost")
cut("rebook_status unknown", lambda g: g["rebook_status"] == "unknown")
nw = lambda g: (not g["dissatisfaction_driver"]) and not g["redo_warranty_refund"]
cut("nothing went wrong (no driver, no redo)", nw)
print(f"  nothing-went-wrong n={sum(1 for g in cust.values() if nw(g))}: rebook_status", dict(C(g["rebook_status"] for g in cust.values() if nw(g))),
      "| no_rebook_reason", dict(C(r for g in cust.values() if nw(g) for r in g["no_rebook_reason"])))
rd = [g for i, g in cust.items() if strat[i] == "reddit_uc"]
print(f"  Reddit UC customers n={len(rd)}: trigger known", sum(g["need_trigger"] != "unknown" for g in rd),
      "breakdown", sum(g["need_trigger"] == "breakdown_or_fault" for g in rd))
print(f"  rebook_status unknown among UC customers: {sum(1 for g in cust.values() if g['rebook_status']=='unknown')} of {N}; trigger unknown: {sum(1 for g in cust.values() if g['need_trigger']=='unknown')} of {N}")
print("  A split:", {nm: (sum(1 for g in cust.values() if g["category"] in cs)) for nm, cs in
      (("A1", {"cleaning_pest"}), ("A2", {"ac_appliance", "electric_plumb_carp"}))})
_tk = [g for g in cust.values() if g["need_trigger"] != "unknown"]
_pr = [g for g in cust.values() if g["planned_vs_reactive"] != "unknown"]
_b, _r = sum(g["need_trigger"] == "breakdown_or_fault" for g in _tk), sum(g["planned_vs_reactive"] == "reactive" for g in _pr)
print(f"  trigger breakdown among stated triggers: {_b}/{len(_tk)}", wilson(_b, len(_tk)), f"; reactive among stated planned/reactive: {_r}/{len(_pr)}", wilson(_r, len(_pr)))
_rtk = sum(1 for i, g in cust.items() if g["need_trigger"] != "unknown" and strat[i] == "reddit_uc")
print(f"  stated triggers from Reddit: {_rtk} of {len(_tk)}; from store: {len(_tk) - _rtk}")

print("\n== 2. Segment choice")
COH = {"lo": 1.5e6, "mid": 1.8e6, "hi": 2.1e6}
res = t.r90(t.MID, True)
sh = res["shares"]
mix = {c: v[0][1] for c, v in t.CATEGORIES.items()}
tot = sum(mix.values())
pool = {}
for c in t.CATEGORIES:
    r = sum(sh[g] * res[(g, c)] for g in t.SUBCOHORTS)
    pool[c] = COH["mid"] * mix[c] / tot * (1 - r)
poolA = sum(pool[c] for c in A_CATS)
pool_new = COH["mid"] * sh["new"] * (1 - res["new"])
pool_t2 = COH["mid"] * 0.10 * (1 - 0.42)  # UD18: top 10 cities >90% of net NTV, so non-top-10 <= 10% (upper bound)
print(f"  non-returners per cohort month (model mid, 1.8M cohort): A={poolA/1e3:.0f}k  (clean {pool['cleaning_pest']/1e3:.0f}k, "
      f"AC/app {pool['ac_appliance']/1e3:.0f}k, EPC {pool['electric_plumb_carp']/1e3:.0f}k, painting {pool['painting_other']/1e3:.0f}k) "
      f"beauty={pool['beauty_wellness']/1e3:.0f}k new={pool_new/1e3:.0f}k tier2<={pool_t2/1e3:.0f}k")
# share of modelled expected bookings that comes from cross-category + reactive needs (customer-side movable), recent repeaters, mid
rec, comp, mult = 0.78, 0.9, 1.2
mv = {}
for c, (shr, pn) in t.CATEGORIES.items():
    same = -math.log(1 - pn[1]) * rec * 0.70 * comp
    cross = mult * 0.30 * rec * 0.55 * comp
    react = mult * 0.40 * rec * 0.45 * comp
    mv[c] = (cross + react) / (same + cross + react)
wA = sum(mix[c] * mv[c] for c in A_CATS) / sum(mix[c] for c in A_CATS)
wNew = sum(mix[c] * mv[c] for c in mv) / tot
print("  movable share (cross+reactive of modelled bookings):", {c: round(v, 2) for c, v in mv.items()}, "A", round(wA, 2), "all-categories", round(wNew, 2))

SEG_CRIT = ["size", "lever", "visible", "evidence", "fit"]
SEG_W = [30, 20, 20, 15, 15]
SEG = {
    "A Long-cycle home-care anchor": [5, 4, 5, 5, 4],
    "B Beauty & wellness anchor": [4, 2, 1, 1, 3],
    "C First-time customers": [2, 3, 2, 1, 3],
    "D Tier-2 / smaller-city customers": [2, 2, 1, 1, 4],
}


def rank(scores, weights):
    tot_ = {k: sum(wt * s for wt, s in zip(weights, v)) / (5 * sum(weights)) * 100 for k, v in scores.items()}
    return tot_


def sensitivity(scores, weights, crits):
    base = rank(scores, weights)
    win = max(base, key=base.get)
    srt = sorted(base.values(), reverse=True)
    out = {"base": {k: round(v, 1) for k, v in base.items()}, "winner": win, "margin_pct": round(100 * (srt[0] - srt[1]) / srt[0], 1)}
    flips = []
    for k in scores:
        for j in range(len(crits)):
            for d in (-1, 1):
                s2 = {kk: list(vv) for kk, vv in scores.items()}
                s2[k][j] = min(5, max(1, s2[k][j] + d))
                if s2[k][j] == scores[k][j]:
                    continue
                r2 = rank(s2, weights)
                if max(r2, key=r2.get) != win:
                    flips.append((k, crits[j], d))
    out["single_score_flips"] = flips
    eq = rank(scores, [1] * len(crits))
    out["equal_weights"] = {k: round(v, 1) for k, v in eq.items()}
    out["equal_winner"] = max(eq, key=eq.get)
    drops = {}
    for j in range(len(crits)):
        wts = [x if i != j else 0 for i, x in enumerate(weights)]
        r2 = rank(scores, wts)
        drops[crits[j]] = max(r2, key=r2.get)
    out["drop_one_weight_winner"] = drops
    # pair stress test: on ONE criterion, winner -1 and runner-up +1
    ru = sorted(base, key=base.get, reverse=True)[1]
    pair = []
    for j in range(len(crits)):
        s2 = {kk: list(vv) for kk, vv in scores.items()}
        s2[win][j] = max(1, s2[win][j] - 1)
        s2[ru][j] = min(5, s2[ru][j] + 1)
        r2 = rank(s2, weights)
        pair.append((crits[j], max(r2, key=r2.get) != win))
    out["runner_up"] = ru
    out["pair_stress_flips_on_criterion"] = [c for c, f in pair if f]
    return out


s = sensitivity(SEG, SEG_W, SEG_CRIT)
print(json.dumps(s, indent=1))

print("\n== 3. Opportunity areas: modelled size of the lever (segment A only, +10 pts, 100% reach, mid case)")
A = A_CATS
L = 1


def blended(d_react=0, d_cross=0, d_same=0, c_same=0, c_cross=0, c_react=0, cats=A, level=L, ih=True):
    alpha = t.ALPHA[level]
    cmp_ = t.COMPLETION[level]
    p_ih = t.IH_AVAIL[level] * t.IH_ADOPT[level] if ih else 0
    cs = t.CATEGORIES
    mx = {c: v[0][level] for c, v in cs.items()}
    tt = sum(mx.values())
    gs = {g: p["share"][level] for g, p in t.SUBCOHORTS.items()}
    gt = sum(gs.values())
    out = 0
    for g, p in t.SUBCOHORTS.items():
        rc_, ml = p["recall"][level], p["need_mult"][level]
        for c, (shr, pn) in cs.items():
            on = c in cats
            lam = -math.log(1 - pn[level])
            rs, rc2, rr = (min(rc_ + (x if on else 0), 1) for x in (d_same, d_cross, d_react))
            ch_s = min(t.NEEDS["same_category"]["choice"][level] + (c_same if on else 0), 1)
            ch_c = min(t.NEEDS["cross_planned"]["choice"][level] + (c_cross if on else 0), 1)
            ch_r = min(t.NEEDS["reactive"]["choice"][level] + (c_react if on else 0), 1)
            m = lam * rs * ch_s * cmp_ + ml * (t.NEEDS["cross_planned"]["rate"][level] * rc2 * ch_c * cmp_ + t.NEEDS["reactive"]["rate"][level] * rr * ch_r * cmp_)
            rcore = 1 - (1 + m / alpha) ** (-alpha)
            out += gs[g] / gt * mx[c] / tt * (1 - (1 - rcore) * (1 - p_ih))
    return out


base = blended()
assert abs(base - t.r90(t.MID)["blended"]) < 1e-9
OA_LEV = {
    "OA1 Consideration + choice at a reactive need": dict(d_react=.10, c_react=.10),
    "OA2 Cross-category planned need (scope, trust)": dict(d_cross=.10, c_cross=.10),
    "OA3 Same-category cycle-due need noticed": dict(d_same=.10, c_same=.10),
    "OA4 Keeping the repeat on-platform (choice vs direct/local)": dict(c_same=.10, c_cross=.10),
}
oa_pp = {}
for k, kw in OA_LEV.items():
    oa_pp[k] = 100 * (blended(**kw) - base)
    print(f"  {k}: +{oa_pp[k]:.2f} pp blended R90 at 100% reach")
print("  (for reference: all recall +10 and all choice +10 together:", round(100 * (blended(d_react=.1, d_cross=.1, d_same=.1, c_same=.1, c_cross=.1, c_react=.1) - base), 2), "pp)")

OA_CRIT = ["size", "evidence", "solvable", "non_obvious", "fit", "mvp"]
OA_W = [25, 20, 20, 10, 10, 15]
OA = {
    # size rubric (pp at 100% reach): >=1.6 -> 5; 1.3-1.6 -> 4; 1.0-1.3 -> 3; <1.0 -> 2
    "OA1 Consideration + choice at a reactive need": [5, 3, 3, 4, 4, 5],
    "OA2 Cross-category planned need (scope, trust)": [4, 3, 4, 2, 5, 4],
    "OA3 Same-category cycle-due need noticed": [4, 2, 4, 1, 4, 4],
    "OA4 Keeping the repeat on-platform (choice vs direct/local)": [4, 3, 2, 5, 3, 2],
}
print(json.dumps(sensitivity(OA, OA_W, OA_CRIT), indent=1))

print("\n== 4. Addressability chains (pool x cause share x reach x lift); lo / mid / hi are ASSUMPTION scenarios")
# pool of non-returners in segment A, per cohort month: cohort x share of A x non-return rate in A
A_SHARE = {"lo": 0.58, "mid": 0.60, "hi": 0.64}     # from A007 mix shares renormalised
A_NONRET = {"lo": 0.58, "mid": 0.66, "hi": 0.73}    # A008 baseline 35-50% blended, A about 8 pp lower
POOL = {k: COH[k] * A_SHARE[k] * A_NONRET[k] for k in COH}
print("  pool A:", {k: round(v / 1e3) for k, v in POOL.items()}, "k per cohort month; cleaning&pest share of pool 0.48 (model mid 340/713)")
NTV = (1250, 1450)  # INR per core booking, D13 range


def chain(name, f1, f2, f3, f4=None, pool_scale=None):
    rec = {}
    for k in ("lo", "mid", "hi"):
        p = POOL[k] * (pool_scale[k] if pool_scale else 1)
        v = p * f1[k] * f2[k] * f3[k] * (f4[k] if f4 else 1)
        rec[k] = v
    pp = {k: 100 * rec[k] / COH[k] for k in rec}
    ntv_cr = {k: rec[k] * (NTV[0] if k == "lo" else NTV[1] if k == "hi" else 1350) / 1e7 for k in rec}
    print(f"  {name}: recovered customers/month lo {rec['lo']/1e3:.1f}k mid {rec['mid']/1e3:.1f}k hi {rec['hi']/1e3:.1f}k | "
          f"pp of cohort R90 lo {pp['lo']:.2f} mid {pp['mid']:.2f} hi {pp['hi']:.2f} | NTV INR Cr per cohort month lo {ntv_cr['lo']:.2f} mid {ntv_cr['mid']:.2f} hi {ntv_cr['hi']:.2f}")
    return rec, pp


def tri(lo, mid, hi):
    return {"lo": lo, "mid": mid, "hi": hi}


CARDS = {}
# Card 1 not on the call list: reactive need outside anchor category and UC not considered
CARDS["1"] = chain("Card 1 call list", tri(.15 * .25, .25 * .45, .40 * .65), tri(.10, .22, .35), tri(.25, .40, .55))
# Card 2 scope belief
CARDS["2"] = chain("Card 2 scope belief", tri(.10 * .10, .20 * .25, .35 * .45), tri(.15, .30, .50), tri(.10, .20, .35))
# Card 3 repair trust gap
CARDS["3"] = chain("Card 3 repair trust", tri(.15 * .10, .25 * .25, .40 * .45), tri(.15, .30, .50), tri(.15, .30, .45))
# Card 4 direct-to-pro bypass
CARDS["4"] = chain("Card 4 bypass", tri(.12 * .05, .25 * .15, .40 * .30), tri(.20, .40, .60), tri(.15, .30, .50))
# Card 5 cycle-due: cleaning & pest anchors only
CARDS["5"] = chain("Card 5 cycle-due", tri(.10 * .15, .20 * .30, .35 * .50), tri(.30, .50, .70), tri(.15, .30, .45), pool_scale=tri(.48, .48, .48))
# Card 6 move-in cascade
CARDS["6"] = chain("Card 6 move-in", tri(.02 * .40, .05 * .60, .10 * .80), tri(.15, .30, .50), tri(.15, .30, .45))

print("\n== 5. Finalist scoring (cards)")
CARD_CRIT = ["size", "evidence", "root_cause_holds_when_fine", "solvable", "non_obvious", "mvp"]
CARD_W = [25, 20, 20, 15, 10, 10]
CARD = {
    # size rubric (mid pp of cohort R90 from the chain): >=0.35 -> 5; 0.25-0.35 -> 4; 0.15-0.25 -> 3; 0.10-0.15 -> 2; <0.10 -> 1
    "1 Not on the call list": [5, 3, 4, 3, 4, 5],
    "2 UC means cleaning": [2, 2, 2, 4, 2, 4],
    "3 Repair trust gap": [3, 3, 3, 3, 3, 4],
    "4 One good pro, then direct": [3, 3, 5, 2, 4, 2],
    "5 Cycle-due arrives unprompted": [3, 2, 4, 4, 1, 4],
    "6 Move-in cascade": [2, 1, 4, 3, 4, 3],
}
print(json.dumps(sensitivity(CARD, CARD_W, CARD_CRIT), indent=1))
# ranking under pairwise tie: show top 3 under each equal-weight / drop-one run
eq = rank(CARD, [1] * 6)
print("  equal-weight ranking:", sorted(((round(v, 1), k) for k, v in eq.items()), reverse=True))
for j, cname in enumerate(CARD_CRIT):
    r2 = rank(CARD, [x if i != j else 0 for i, x in enumerate(CARD_W)])
    print("  drop", cname, "->", [k for k, v in sorted(r2.items(), key=lambda kv: -kv[1])][:3])

# ------------------------------------------------------------------ corpus keyword counts
print("\n== 6. Corpus keyword counts (descriptive counts of collected posts, not sample estimates)")
rows = [json.loads(l) for l in open(ENGINE / "data" / "clean" / "engine_corpus_redacted.jsonl")]
store_rows = [r for r in rows if r["source"] in ("play", "appstore") and not r["short"]]
rd_uc = [r for r in rows if r["source"] == "reddit" and r["mentions_uc"]]
print("  corpus", len(rows), "| store non-short", len(store_rows), "| reddit records that mention UC", len(rd_uc))
threads = collections.defaultdict(list)
for r in rows:
    if r["source"] == "reddit":
        threads[r["thread_id"]].append(r)
# hand-verified family-b service-request threads (read titles of all 31 regex hits; 13 were not requests)
FAMB_REQ = """rd_p_1qj7w48 rd_p_1r2omdg rd_p_1rypl8v rd_p_1vkgf3x rd_p_1x346lt rd_p_1ntmgk6 rd_p_1nyi9jd rd_p_1udgrw8 rd_p_1t7ednz
rd_p_1va3ex1 rd_p_1vzuk7x rd_p_1p2pqzv rd_p_1whyv3f rd_p_1xww0ai rd_p_1hn7b7n rd_p_1nskkec rd_p_1qhcxt7 rd_p_1qmf32s""".split()
k = sum(1 for tid in FAMB_REQ if any(x["mentions_uc"] for x in threads[tid]))
print(f"  family-b service-request threads (hand-checked): UC mentioned anywhere in thread {k}/{len(FAMB_REQ)} = {100*k/len(FAMB_REQ):.0f}% {wilson(k,len(FAMB_REQ))}")
BP = (r"(personal|direct|own|private) (number|contact|mobile)|(give|gave|given|ask(ed)?|told|tell).{0,40}(call|contact|book).{0,20}(him|her|them|me).{0,15}(directly|personally|outside|offline)"
      r"|call (me|him|her) (directly|personally)|outside (of )?(the )?(app|uc|urban ?company|platform)|off[- ]?(the )?(app|platform)"
      r"|directly (with|from) (the )?(technician|pro|professional|plumber|electrician|him|her)|keep my number")
bp_hits = [r for r in store_rows + rd_uc if re.search(BP, r["text"], re.I)]
GENUINE_BYPASS = ["gp_068464fb-d7cd-44c9-ae14-d3077f54741e", "gp_d87b8f23-d0f5-4a73-9502-29416472a009", "as_12514340986",
                  "as_14080981081", "rd_p_1tih1vv", "rd_p_1xeeuhy", "rd_c_n5397o8", "rd_c_mffadnd"]  # read by hand; 8 of the hits
print(f"  pro offers a direct number / pay or book outside the app: {len(bp_hits)} regex hits in {len(store_rows)+len(rd_uc)} records; "
      f"{sum(1 for r in bp_hits if r['id'] in GENUINE_BYPASS)} confirmed genuine by reading (rest: 'no direct number for UC', payment glitches)")
SL = r"(no|not|n't|without).{0,25}slots?|slots?.{0,25}(full|unavailable|not available|booked|filled)|fully booked|not providing slots|can'?t (even )?book|unable to book|no (one|partner|professional)s? (is |are )?available"
sl_hits = [r for r in store_rows + rd_uc if re.search(SL, r["text"], re.I)]
print(f"  slot/availability language: {len(sl_hits)} regex hits in {len(store_rows)+len(rd_uc)} records; about half genuine after a 15-record read (8 of 15); mostly InstaHelp and salon")
print("  same_pro_preference by stratum (UC customers):", {s_: sum(1 for i, g in cust.items() if strat[i] == s_ and g["same_pro_preference"]) for s_ in sorted(set(strat.values()))})
print("  A-segment records with a redo/warranty/refund flag:", sum(1 for g in cust.values() if g["category"] in A_CATS and g["redo_warranty_refund"]), "of", sum(1 for g in cust.values() if g["category"] in A_CATS), "; core-only no-redo A:", sum(1 for g in cust.values() if g["category"] in A_CATS and not g["redo_warranty_refund"]))

# ------------------------------------------------------------------ revision r1 (cold review fixes)
print("\n== 7. Revision r1: sub-segments, claim-anchored chains, gate, ranking without Size")
# 7a. A1 vs A2 scored with the section-2 rubric (fit is a judgement score). Pools are model-mid non-returners per month.
SUB_CRIT = ["size", "lever", "visible", "evidence", "fit"]
SUB_W = [30, 20, 20, 15, 15]
SUB = {"A1 cleaning and pest": [4, 4, 4, 4, 4],          # pool 340k=4; movable .58=4; A1 share of sample judged 4; n judged 4; fit judged 4 (D17 high repeat)
       "A2 repair and fix": [4, 5, 4, 4, 3]}             # pool 346k=4; movable ~.74=5; A2 share of sample judged 4; n judged 4; fit judged 3 (D17 appliances moderated)
print("  sub-segment scores:", {k: sum(w * s for w, s in zip(SUB_W, v)) / 5 for k, v in SUB.items()}, "(tie; fit column is judgement)")
print("  sub-segment share of cohort (A007 mix x pool mix, model mid): A1", round(.60 * 340 / 713, 3), "A2", round(.60 * (226 + 120) / 713, 3), "painting", round(.60 * 27 / 713, 3))
for nm, k_ in (("A1", sum(1 for g in cust.values() if g["category"] == "cleaning_pest")),
               ("A2", sum(1 for g in cust.values() if g["category"] in ("ac_appliance", "electric_plumb_carp")))):
    print(f"  coded sample {nm}: {k_}/{N} = {100*k_/N:.0f}% {wilson(k_, N)}")

# 7b. chains re-run with sub-segment pools. A1 share of pool A = .48 (340/713); A2 = .485 (346/713). Every factor is ASSUMPTION unless noted.
print("  -- revised chains")
A1S, A2S = tri(.48, .48, .48), tri(.485, .485, .485)
R = {}
# Card 1 (A1 anchors, reactive need outside anchor): 'not considered' high end = C023, 16 of 18 threads do not mention UC (89%, 67-97), a selection-biased upper bound
R["1"] = chain("r1 Card 1", tri(.15, .25, .40), tri(.25, .45, .89), tri(.10, .22, .35), tri(.25, .40, .55), pool_scale=A1S)
# Card 3 (A2 anchors, planned repair job, hearsay-based distrust): both shares ASSUMPTION
R["3"] = chain("r1 Card 3", tri(.15, .25, .40), tri(.10, .25, .45), tri(.15, .30, .50), tri(.15, .30, .45), pool_scale=A2S)
# Card 4 narrowed to 'wants the same pro, not offered / not aware inside the app' (A1 anchors, ASSUMPTION on sub-segment); wants-same-pro anchored to C025 (6/180 = 3%, 2-7; printed in section 1)
R["4"] = chain("r1 Card 4", tri(.12, .25, .40), tri(.02, .03, .07), tri(.20, .40, .60), tri(.15, .30, .50), pool_scale=A1S)
# Card 5 (A1 anchors; pool share anchored to C026)
R["5"] = chain("r1 Card 5", tri(.10, .20, .35), tri(.15, .30, .50), tri(.30, .50, .70), tri(.15, .30, .45), pool_scale=A1S)
# Card 2 (A1 anchors, repair need) and Card 6 (all of A): unchanged factors, Card 2 now uses the A1 pool
R["2"] = chain("r1 Card 2", tri(.10, .20, .35), tri(.10, .25, .45), tri(.15, .30, .50), tri(.10, .20, .35), pool_scale=A1S)
R["6"] = chain("r1 Card 6", tri(.02, .05, .10), tri(.40, .60, .80), tri(.15, .30, .50), tri(.15, .30, .45))

# 7c. scoring: 'holds when fine' is now a GATE (P pass: logic works with a fine prior job AND a record consistent with it; C conditional: logic only; F needs a failure)
# size rubric (mid pp, thresholds halved because sub-segment pools are about half of A): >=.18 5; .125-.18 4; .075-.125 3; .05-.075 2; <.05 1
def sz(pp):
    return 5 if pp >= .18 else 4 if pp >= .125 else 3 if pp >= .075 else 2 if pp >= .05 else 1
CRIT7 = ["size", "evidence", "solvable", "non_obvious", "mvp"]
W7 = [25, 20, 15, 10, 10]
GATE = {"1": "C", "2": "C", "3": "C", "4": "P", "5": "P", "6": "C"}
OTH = {"1": [2, 3, 4, 5], "2": [2, 4, 2, 4], "3": [2, 3, 2, 4], "4": [3, 2, 2, 3], "5": [2, 4, 1, 4], "6": [1, 3, 3, 3]}
SC = {k: [sz(R[k][1]["mid"])] + OTH[k] for k in R}
print("  size scores:", {k: (round(R[k][1]['mid'], 3), SC[k][0]) for k in SC})
full = {k: sum(w * s for w, s in zip(W7, v)) * 100 / (5 * sum(W7)) for k, v in SC.items()}
print("  weighted (out of 100), gate:", sorted(((round(v, 1), k, GATE[k]) for k, v in full.items()), reverse=True))
nosize = {k: sum(w * s for w, s in zip(W7[1:], v[1:])) * 100 / (5 * sum(W7[1:])) for k, v in SC.items()}
print("  without Size:", sorted(((round(v, 1), k, GATE[k]) for k, v in nosize.items()), reverse=True))
eq7 = {k: sum(v) * 20 / 5 for k, v in SC.items()}
print("  equal weights:", sorted(((round(v, 1), k) for k, v in eq7.items()), reverse=True))
