"""Phase 5-6 calculations: merged finalist chain, pre-fixed scoring, sensitivity.

Run: .venv/bin/python -I 06_problem/phase6_calcs.py
Pools and NTV copy the constants in 06_problem/problem_calcs.py section 4 (ASSUMPTION, A005-A008, D13).
Every chain factor has a claim ID (C046-C050) in CLAIMS.md; most are ASSUMPTION.
"""
import math

COH = {"lo": 1.5e6, "mid": 1.8e6, "hi": 2.1e6}
A_SHARE = {"lo": 0.58, "mid": 0.60, "hi": 0.64}
A_NONRET = {"lo": 0.58, "mid": 0.66, "hi": 0.73}
POOL = {k: COH[k] * A_SHARE[k] * A_NONRET[k] for k in COH}
NTV = {"lo": 1250, "mid": 1350, "hi": 1450}


def tri(lo, mid, hi):
    return {"lo": lo, "mid": mid, "hi": hi}


def chain(name, factors, scale=None):
    """pool x factors; returns stages so the addressability chain can be printed."""
    out = {}
    for k in ("lo", "mid", "hi"):
        v = POOL[k] * (scale[k] if scale else 1)
        stages = [v]
        for f in factors:
            v *= f[k]
            stages.append(v)
        out[k] = stages
    rec = {k: out[k][-1] for k in out}
    pp = {k: 100 * rec[k] / COH[k] for k in rec}
    cr = {k: rec[k] * NTV[k] / 1e7 for k in rec}
    print(f"\n{name}")
    for i in range(len(factors) + 1):
        print("   stage", i, " ".join(f"{k} {out[k][i]/1e3:7.1f}k" for k in ("lo", "mid", "hi")))
    print(f"   pp of cohort R90: lo {pp['lo']:.2f} mid {pp['mid']:.2f} hi {pp['hi']:.2f} | NTV INR Cr/cohort month: lo {cr['lo']:.2f} mid {cr['mid']:.2f} hi {cr['hi']:.2f}")
    return pp


print("pool A non-returners per cohort month:", {k: round(v / 1e3) for k, v in POOL.items()}, "k")

# Revision r1 (cold review 06_problem/review_phase6_r1.md). Claim IDs for every factor are in CLAIMS.md.
NEED = tri(.15, .25, .40)       # C046: a new repair or service need inside 90 days (ASSUMPTION; C022 shows needs are mostly faults, not their rate)
FINE = tri(.28, .50, .90)       # C047: anchor job went fine. lo = C024 raw 51/180 = 0.283; hi = C024 Play-weighted 89.5% (rounds to 0.90); mid 0.50 = ASSUMPTION (halves the case;
                                #       bad jobs concentrate among non-returners, so the share among non-returners sits below the weighted 90%)
ROUTED = tri(.25, .33, .89)     # C048: first move goes to a go-to person. mid 0.33 kept = an assumption
                                #       (15 of 20 interview needs went to a channel first, directional; mid kept); hi = C023 upper bound; US 0.58 (C040) is stated intent, cross-check only
REACH = tri(.10, .22, .35)      # C049: a customer-side step reaches them before the need (ASSUMPTION, never measured)
SWITCH = tri(.25, .40, .55)     # C050: share of reached who then try UC first (ASSUMPTION)

print("cohort size behind each pp column (A005):", {k: f"{v/1e6:.1f}M" for k, v in COH.items()})
pp_M = chain("M  stand-in, not the go-to (all of segment A, fine jobs only)", [NEED, FINE, ROUTED, REACH, SWITCH])
pp_M_all = chain("M-all  same, without the fine-job row (r0 basis, routed mid 0.33)", [NEED, ROUTED, REACH, SWITCH])
pp_M1 = chain("M-A1 cleaning/pest anchors only (0.48 of A)", [NEED, FINE, ROUTED, REACH, SWITCH], scale=tri(.48, .48, .48))
pp_M18 = {k: v * COH[k] / 1.8e6 for k, v in pp_M.items()}
print("   same recovered customers on one 1.8M cohort, pp:", {k: round(v, 2) for k, v in pp_M18.items()})

# Kill-test power: why 30 people cannot separate 15% from 30%, and why 60 with pass >=40% / kill <20% can.
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return round(100 * (c - h)), round(100 * (c + h))
print("\nKill test")
print("  n=30: SE at p=0.22 =", round(100 * math.sqrt(.22 * .78 / 30), 1), "pts; 95% CI if 5/30 (17%):", wilson(5, 30), "; if 9/30 (30%):", wilson(9, 30), "-> overlap")
print("  n=60: SE at p=0.30 =", round(100 * math.sqrt(.30 * .70 / 60), 1), "pts; 95% CI if 12/60 (20%):", wilson(12, 60), "; if 24/60 (40%):", wilson(24, 60))
# probability a true 20% shows >=40% at n=60, and a true 40% shows <20% (normal approx)
for true, cut_, side in ((0.20, 0.40, ">="), (0.40, 0.20, "<")):
    se = math.sqrt(true * (1 - true) / 60); z = (cut_ - true) / se
    p = 0.5 * math.erfc(abs(z) / math.sqrt(2))
    print(f"  n=60: true {true:.0%} observed {side}{cut_:.0%}: z = {z:.1f}, chance about {p:.4f}")
print("  screening: 60 / (need 0.25 x fine 0.50) =", round(60 / (.25 * .5)), "at random; 60 / fine 0.50 =", round(60 / .5), "if recruited from customers reporting a recent need")

# ---------------------------------------------------------------------------------------------------------------
# Scoring. Criteria and weights fixed BEFORE any option was scored (written first in this file, then the scores).
CRITS = ["size", "evidence_types", "root_depth", "customer_solvable", "right_to_win", "fit_priorities", "non_obvious", "mvp_1day"]
W = dict(size=20, evidence_types=20, root_depth=15, customer_solvable=15, right_to_win=10, fit_priorities=10, non_obvious=5, mvp_1day=5)
# Size rubric (mid pp from the chain): >=0.30 5; 0.20-0.30 4; 0.12-0.20 3; 0.06-0.12 2; <0.06 1
# Evidence rubric: number of independent types that support the mechanism with at least one clean item
#   (bias-adjusted engine, customer interviews, UC disclosure, external research): 4 types = 5, 3 = 4, 2 = 3, 1 = 2, 0 = 1
S = {
    #                                   size ev depth solv right fit nonob mvp
    # r1: Solvable lowered 3 -> 2 for M and Card 1 (same lever; only a weekly plan shows UC holding the slot; reach before the need unmeasured)
    # r1: Size re-scored from the revised chain with the same rubric (M mid 0.14 pp -> 3; Card 1 = same chain on the A1 pool, 0.07 pp -> 2).
    #     Cards 5 and 3 keep their r1 sizes (0.17, 0.11): they were not re-run with the fine-job row, which flatters them slightly.
    "M stand-in, not the go-to":        [3,  4,  4,   2,   4,    4,  4,    4],
    "Card 1 not on call list (A1)":     [2,  4,  3,   2,   4,    4,  4,    4],
    "Card 5 next service comes due":    [3,  2,  2,   4,   3,    4,  1,    5],
    "Card 3 considered, lost on trust": [2,  1,  2,   2,   3,    3,  2,    3],
}


def rank(scores, w):
    tot = sum(w.values())
    r = {k: sum(v[i] * w[c] for i, c in enumerate(CRITS)) / (5 * tot) * 100 for k, v in scores.items()}
    return sorted(r.items(), key=lambda x: -x[1])


def show(label, w):
    print(f"  {label:34s}", " | ".join(f"{k.split()[0]}{' '+k.split()[1] if k.startswith('Card') else ''} {v:.1f}" for k, v in rank(S, w)))


print("\nScores (0-100):")
show("as fixed", W)
show("equal weights", {c: 1 for c in CRITS})
show("without size", {**W, "size": 0})
show("without evidence", {**W, "evidence_types": 0})
for c in CRITS:
    for f in (0.5, 1.5):
        r = rank(S, {**W, c: W[c] * f})
        margin = r[0][1] - r[1][1]
        if not r[0][0].startswith("M") or margin < 2:
            print(f"  {c} x{f}: top {r[0][0]} {r[0][1]:.1f}, second {r[1][0]} {r[1][1]:.1f} (margin {margin:.1f})")
# What would flip M vs Card 1: M's size advantage comes from the wider pool; same-pool comparison
print("  same pool check: M-A1 mid pp", round(pp_M1["mid"], 2), "(Card 1 r1 used 0.19 on the old factors)")
