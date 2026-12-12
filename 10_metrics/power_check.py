"""Power and break-even checks for the Fault Check live test (CLAIMS C070-C072). Standard library only.
Run: python3 10_metrics/power_check.py"""
import math

def cdf(k, n, p):
    return sum(math.comb(n, i) * p**i * (1 - p)**(n - i) for i in range(k + 1))

def pass_prob(k, n, p):  # P(at least k of n)
    return 1 - cdf(k - 1, n, p)

def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n)
    a = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return round((c - a) / d, 3), round((c + a) / d, 3)

ZA, ZB = 1.96, 0.8416

print("== Stage 1: open-at-fault, recipients only, one rule ==")
for k, n in ((19, 100), (15, 150)):
    print(f"pass at {k} of {n} ({k/n:.0%}): " + ", ".join(f"true {int(t*100)}% -> {pass_prob(k, n, t):.2f}" for t in (.05, .06, .10, .12, .15, .20, .25)))
print("Wilson 15/150:", wilson(15, 150), " 19/100:", wilson(19, 100))
need, resp = .25, .60
print("recipients for 150 observed faults at need 0.25, response 0.60 (A):", round(150 / (need * resp)))
print("  same at need 0.15 / 0.40:", round(150 / (.15 * resp)), round(150 / (.40 * resp)))

print("\n== Break-even open rate (mid funnel: call-a-pro 0.50 x UC chosen 0.30 = 0.15 per open) ==")
cohort, need_r = 1.8e6, .25
faults = cohort * need_r
pool = 29e3                                      # C051 mid pool, the base of C057's 529 bookings
bk_per_pp = pool * .01 * .50 * .30               # extra bookings a month per 1 pp of open rate
for aov in (1250, 1450):
    rev = bk_per_pp * aov * .34
    print(f"order INR {aov}: {bk_per_pp:.0f} bookings and INR {rev:,.0f} revenue per pp of open rate per cohort month")
opens_per_pp = faults * .01
for c in (.5, 1.5):
    print(f"model cost per pp at INR {c}/check: INR {opens_per_pp*c:,.0f}")
net_lo = bk_per_pp * 1250 * .34 - opens_per_pp * 1.5
net_hi = bk_per_pp * 1450 * .34 - opens_per_pp * .5
print(f"net per pp per month: INR {net_lo:,.0f} to {net_hi:,.0f}")
for build in (2e5, 9e5):
    print(f"build INR {build:,.0f} over 12 months = INR {build/12:,.0f} a month -> break-even open rate {build/12/net_hi:.1f} to {build/12/net_lo:.1f} pp")

print("\n== Dilution: why 0.018 per fault is 0.45 pp per recipient but 0.029 pp of R90 ==")
per_fault = .12 * .50 * .30
print("per fault:", round(per_fault, 4), " per recipient (x0.25 need):", round(per_fault * need_r * 100, 2), "pp")
mid_gain = 529
print("R90 gain per cohort:", mid_gain, "=", round(mid_gain / cohort * 100, 3), "pp; pool share of faulted customers:", round(pool / faults, 3))
print("R90-aligned effect per faulted recipient:", round(mid_gain / faults * 100, 3), "pp")

print("\n== Stage 2 sizes (80% power, alpha 0.05, per arm) ==")
def n_unpooled(p1, p2): return (ZA + ZB) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p1 - p2) ** 2
def n_pooled(p1, p2):
    pb = (p1 + p2) / 2
    return (ZA * math.sqrt(2 * pb * (1 - pb)) + ZB * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2 / (p1 - p2) ** 2
for name, p2 in (("mid", .068), ("high", .1375)):
    print(f"faulted-trade bookings, control 0.05, {name}: unpooled {n_unpooled(.05, p2):.0f}, pooled {n_pooled(.05, p2):.0f} faults a side; customers at need 0.25: {n_pooled(.05, p2)/need:,.0f}")
p0 = .42
for name, gain in (("mid", mid_gain), ("high", 27.5e3)):
    d = gain / faults
    n = n_pooled(p0, p0 + d)
    print(f"any UC booking among faulted (base 0.42), {name}: effect {d*100:.2f} pp -> {n:,.0f} faults a side, {n/need:,.0f} customers")
print("SE of an R90 difference, pp, at 240 / 5,000 a side:", [round(math.sqrt(2 * .42 * .58 / n) * 100, 1) for n in (240, 5000)])

print("\n== Safety set size: 95% upper bound on the true miss rate after 0 misses ==")
for n in (30, 300):
    print(n, round(1 - .05 ** (1 / n), 3))
