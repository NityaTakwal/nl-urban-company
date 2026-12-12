"""Metric tree v1.2 node model: expected qualifying bookings per 90 days -> R90.

For a customer in sub-cohort g whose anchor is in category c:
    m_{g,c} = lam_same_c * q_same
            + mult_g * (lam_cross * q_cross + lam_reactive * q_reactive)
    lam_same_c = -ln(1 - p_c)                  p_c = P(same-category need within 90 days)
    q_k = recall_g * choice_k * completion
    R_core_{g,c} = 1 - (1 + m_{g,c}/alpha) ** (-alpha)      negative binomial, alpha = A010
    R90_{g,c} = 1 - (1 - R_core_{g,c}) * (1 - p_instahelp)  InstaHelp is a separate adoption path
    p_instahelp = availability * adoption_90d               (0 when InstaHelp is not in the numerator)
Blended R90 = sum_{g,c} share_g * share_c * R90_{g,c}   (shares renormalised to 1 within each scenario)

Reactive needs are needs OUTSIDE the anchor category; a reactive need in the anchor category is
inside p_c, so the two don't overlap. The need multiplier (A006) applies only to cross-category
and reactive needs: recent repeaters are size-biased toward households that outsource more, while
the same-category cycle is a property of the service, not of tenure.

Every input is an ASSUMPTION (ledger A004, A006, A007, A010, A011) unless noted. Low/high are scenario
bands (every input at its low/high), not confidence intervals. The tornado varies one input at a
time around the mid case.
Run: .venv/bin/python 02_metric/tree_model.py
"""
import math

LO, MID, HI = 0, 1, 2

ALPHA = (1.0, 2.0, 5.0)  # A010: residual heterogeneity within a (sub-cohort, category) cell

# A007: anchor category mix and P(same-category need within 90 days)
CATEGORIES = {
    #                       share (lo, mid, hi)    p_same (lo, mid, hi)
    "beauty_wellness":     ((0.35, 0.40, 0.45), (0.60, 0.75, 0.90)),
    "cleaning_pest":       ((0.25, 0.30, 0.35), (0.20, 0.35, 0.50)),
    "ac_appliance":        ((0.15, 0.18, 0.25), (0.05, 0.15, 0.30)),
    "electric_plumb_carp": ((0.08, 0.10, 0.15), (0.15, 0.25, 0.40)),
    "painting_other":      ((0.01, 0.02, 0.04), (0.00, 0.02, 0.05)),
}
# Alternative mixes for the tornado (category mix varied alone, p_same held at mid)
MIX_LONG_CYCLE = {"beauty_wellness": 0.35, "cleaning_pest": 0.30, "ac_appliance": 0.22,
                  "electric_plumb_carp": 0.11, "painting_other": 0.02}
MIX_BEAUTY_HEAVY = {"beauty_wellness": 0.45, "cleaning_pest": 0.28, "ac_appliance": 0.15,
                    "electric_plumb_carp": 0.10, "painting_other": 0.02}

# A004: sub-cohort shares; A006: recall and need multiplier
SUBCOHORTS = {
    "new":           {"share": (0.08, 0.11, 0.14), "recall": (0.35, 0.50, 0.65), "need_mult": (0.8, 1.0, 1.2)},
    "recent_repeat": {"share": (0.68, 0.76, 0.84), "recall": (0.65, 0.78, 0.90), "need_mult": (1.0, 1.2, 1.4)},
    "lapsed_return": {"share": (0.05, 0.13, 0.20), "recall": (0.40, 0.55, 0.70), "need_mult": (0.8, 1.0, 1.2)},
}

# A006: other need rates (per 90 days) and P(UC chosen | recalled)
NEEDS = {
    "same_category": {"rate": None,               "choice": (0.55, 0.70, 0.85)},
    "cross_planned": {"rate": (0.15, 0.30, 0.50), "choice": (0.40, 0.55, 0.70)},
    "reactive":      {"rate": (0.20, 0.40, 0.60), "choice": (0.30, 0.45, 0.60)},
}
COMPLETION = (0.85, 0.90, 0.95)

# A011: InstaHelp as an adoption path. Availability = share of cohort living where InstaHelp runs;
# adoption = P(first InstaHelp booking within 90 days | available). D15 says ~45% of new users in
# co-located micro-markets enter via InstaHelp; D32 says retained InstaHelp users book ~2.5x/month,
# so one adoption is enough to count as a return.
IH_AVAIL = (0.25, 0.45, 0.65)
IH_ADOPT = (0.05, 0.12, 0.25)


def r90(level=MID, include_instahelp=True, o=None, mix=None):
    o = o or {}
    alpha = o.get("alpha", ALPHA[level])
    comp = o.get("completion", COMPLETION[level])
    p_ih = 0.0
    if include_instahelp:
        p_ih = o.get("ih_avail", IH_AVAIL[level]) * o.get("ih_adopt", IH_ADOPT[level])
    cat_shares = mix or {c: v[0][level] for c, v in CATEGORIES.items()}
    cs_tot = sum(cat_shares.values())
    g_shares = {g: o.get(f"{g}.share", p["share"][level]) for g, p in SUBCOHORTS.items()}
    gs_tot = sum(g_shares.values())
    out, blended = {}, 0.0
    for g, p in SUBCOHORTS.items():
        recall = o.get(f"{g}.recall", p["recall"][level])
        mult = o.get(f"{g}.need_mult", p["need_mult"][level])
        r_g = 0.0
        for c, (share, pneed) in CATEGORIES.items():
            p_same = o.get("p_same_scale", 1.0) * pneed[MID if "p_same_scale" in o else level]
            p_same = min(o.get(f"p_same.{c}", p_same), 0.999)
            lam_same = -math.log(1 - p_same)
            m = lam_same * recall * o.get("same_category.choice", NEEDS["same_category"]["choice"][level]) * comp
            for k in ("cross_planned", "reactive"):
                rate = o.get(f"{k}.rate", NEEDS[k]["rate"][level])
                choice = o.get(f"{k}.choice", NEEDS[k]["choice"][level])
                m += mult * rate * recall * choice * comp
            r_core = 1 - (1 + m / alpha) ** (-alpha)
            r = 1 - (1 - r_core) * (1 - p_ih)
            w = cat_shares[c] / cs_tot
            out[(g, c)] = r
            r_g += w * r
        out[g] = r_g
        blended += g_shares[g] / gs_tot * r_g
    out["blended"] = blended
    out["shares"] = {g: s / gs_tot for g, s in g_shares.items()}
    out["p_ih"] = p_ih
    return out


def main():
    print("== Scenarios (blended and by sub-cohort) ==")
    for name, lvl in (("low", LO), ("mid", MID), ("high", HI)):
        for ih in (True, False):
            res = r90(lvl, ih)
            parts = ", ".join(f"{g} {res['shares'][g]:.0%}: {res[g]:.1%}" for g in SUBCOHORTS)
            print(f"{name:4s} {'with' if ih else 'no  '} InstaHelp | blended {res['blended']:.1%} | {parts}")

    print("\n== Mid case by anchor category (recent repeat / new), with InstaHelp ==")
    res = r90(MID, True)
    for c in CATEGORIES:
        print(f"{c:22s} recent_repeat {res[('recent_repeat', c)]:.1%} | new {res[('new', c)]:.1%}")
    print(f"p_instahelp (mid) = {res['p_ih']:.1%}")

    base = r90(MID)["blended"]
    sw = []

    def add(name, lo, hi):
        sw.append((name, lo, hi))

    add("alpha (A010)", r90(MID, o={"alpha": ALPHA[LO]})["blended"], r90(MID, o={"alpha": ALPHA[HI]})["blended"])
    add("category mix (A007)", r90(MID, mix=MIX_LONG_CYCLE)["blended"], r90(MID, mix=MIX_BEAUTY_HEAVY)["blended"])
    add("p_same all categories (A007)", r90(MID, o={"p_same_scale": 0.7})["blended"],
        r90(MID, o={"p_same_scale": 1.25})["blended"])
    for g, p in SUBCOHORTS.items():
        for key in ("recall", "need_mult", "share"):
            add(f"{g}.{key}", r90(MID, o={f"{g}.{key}": p[key][LO]})["blended"],
                r90(MID, o={f"{g}.{key}": p[key][HI]})["blended"])
    for k, n in NEEDS.items():
        for key in ("rate", "choice"):
            if n[key] is None:
                continue
            add(f"{k}.{key}", r90(MID, o={f"{k}.{key}": n[key][LO]})["blended"],
                r90(MID, o={f"{k}.{key}": n[key][HI]})["blended"])
    add("completion", r90(MID, o={"completion": COMPLETION[LO]})["blended"],
        r90(MID, o={"completion": COMPLETION[HI]})["blended"])
    add("InstaHelp availability", r90(MID, o={"ih_avail": IH_AVAIL[LO]})["blended"],
        r90(MID, o={"ih_avail": IH_AVAIL[HI]})["blended"])
    add("InstaHelp adoption", r90(MID, o={"ih_adopt": IH_ADOPT[LO]})["blended"],
        r90(MID, o={"ih_adopt": IH_ADOPT[HI]})["blended"])
    sw.sort(key=lambda x: abs(x[2] - x[1]), reverse=True)
    print(f"\n== Tornado around mid blended R90 = {base:.1%} (top 10) ==")
    for name, lo, hi in sw[:10]:
        print(f"{name:32s} {lo:.1%} -> {hi:.1%}  (swing {abs(hi - lo) * 100:.1f} pp)")


if __name__ == "__main__":
    main()
