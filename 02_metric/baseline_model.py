"""Reconcile R90 with disclosed order frequency under a gamma-Poisson (NBD) model.

Customers have a booking rate lambda (per year) drawn from Gamma(shape=a, scale=s).
Calibrate s so that orders per annual transacting user, E[lambda] / P(N_year >= 1),
matches the disclosed 3.1-3.6. Then compute R90 for:
  - a month-active cohort (customers with >=1 booking in month M; size-biased toward heavy users)
  - an idealised new-customer cohort (rate drawn from the population, no size bias)
The NBD ignores dropout (customers who stop for good), so both outputs are upper references.
Run: python3 02_metric/baseline_model.py
"""
import numpy as np
from scipy.optimize import brentq

rng = np.random.default_rng(7)
N = 2_000_000

def orders_per_atu(a, s):
    return (a * s) / (1 - (1 + s) ** (-a))

def r90(a, s):
    lam = rng.gamma(a, s, N)
    p_month = 1 - np.exp(-lam / 12)          # chance of being in the month-M cohort
    p_90 = 1 - np.exp(-lam * 90 / 365)       # chance of >=1 later booking in 90 days
    month_cohort = (p_month * p_90).sum() / p_month.sum()
    new_like = p_90.mean()
    return month_cohort, new_like

print("shape a | target orders/ATU | R90 month cohort | R90 population draw")
for a in (0.3, 0.5, 1.0):
    for target in (3.1, 3.6):
        s = brentq(lambda s: orders_per_atu(a, s) - target, 1e-4, 1e3)
        mc, nl = r90(a, s)
        print(f"{a:7.1f} | {target:17.1f} | {mc:16.1%} | {nl:19.1%}")
