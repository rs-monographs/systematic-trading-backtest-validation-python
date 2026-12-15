"""
RS Monographs — Verified Companion Python Script
Lecture: Minimum Backtest Length (MinBTL) Formula: Years Needed to Reject False Strategies
Canonical URL: https://rsmonographs.com/learn/minimum-backtest-length-minbtl-derivation
Interactive Lab: https://rsmonographs.com/labs/deflated-sharpe-overfitting
"""

import math
import numpy as np
from scipy.stats import norm

EULER_GAMMA = 0.5772156649015329

def min_btl_bound(N: int, sr_star: float) -> float:
    return (2.0 * math.log(N)) / (sr_star ** 2)

def min_btl_evt(N: int, sr_star: float) -> float:
    e_max_z = (1.0 - EULER_GAMMA) * norm.ppf(1.0 - 1.0 / N) + EULER_GAMMA * norm.ppf(1.0 - 1.0 / (N * math.e))
    return (e_max_z / sr_star) ** 2

# 1. Exact check for N=50 trials at SR*=1.2 and N=100 at SR*=1.5
for N, sr in [(50, 1.2), (100, 1.5), (1000, 1.5)]:
    b_yrs = min_btl_bound(N, sr)
    e_yrs = min_btl_evt(N, sr)
    print(f'N={N:4d}, SR*={sr:.1f} | Upper Bound={b_yrs:.4f} yrs | EVT Exact={e_yrs:.4f} yrs')

# 2. Monte Carlo verification that sampling frequency f cancels in annualized SR variance
rng = np.random.default_rng(7)
years = 3.60  # EVT MinBTL for N=50, SR*=1.2
for label, f in [('Daily (f=252)', 252), ('Hourly (f=2016)', 2016)]:
    T = int(round(years * f))
    # Simulate 2000 batches of N=50 zero-skill Gaussian strategies
    rets = rng.standard_normal((1500, 50, T))
    sr_ann = math.sqrt(f) * (rets.mean(axis=2) / rets.std(axis=2, ddof=1))
    print(f'{label:16s} | MC E[max_50 SR_ann] over {years:.2f}y = {sr_ann.max(axis=1).mean():.4f} (Target=1.20)')
