"""
RS Monographs — Verified Companion Python Script
Lecture: Deflated Sharpe Ratio (DSR): Adjusting Backtest Sharpe for Multiple Testing
Canonical URL: https://rsmonographs.com/learn/deflated-sharpe-ratio-multiple-testing-python
Interactive Lab: https://rsmonographs.com/labs/deflated-sharpe-overfitting
"""

import math
import numpy as np
from scipy.stats import norm

EULER_GAMMA = 0.5772156649015329

def expected_max_sr(n_trials: int, sr_var: float) -> float:
    z1 = norm.ppf(1.0 - 1.0 / n_trials)
    z2 = norm.ppf(1.0 - 1.0 / (n_trials * math.e))
    return math.sqrt(sr_var) * ((1.0 - EULER_GAMMA) * z1 + EULER_GAMMA * z2)

def deflated_sharpe_ratio(sr: float, sr0: float, T: int, skew: float, kurt: float) -> float:
    denom = math.sqrt(1.0 - skew * sr + 0.25 * (kurt - 1.0) * (sr ** 2))
    z = (sr - sr0) * math.sqrt(T - 1) / denom
    return float(norm.cdf(z))

# 1. Exact DSR for daily SR=0.12 (ann ~1.90), SR0=0.08, T=252, skew=-0.5, kurt=5.0
dsr_val = deflated_sharpe_ratio(sr=0.12, sr0=0.08, T=252, skew=-0.5, kurt=5.0)
psr_val = deflated_sharpe_ratio(sr=0.12, sr0=0.00, T=252, skew=-0.5, kurt=5.0)

# 2. Monte Carlo check of EVT Expected Max SR for N=50 independent trials with sd=0.035
rng = np.random.default_rng(42)
n_trials, sr_sd = 50, 0.035
evt_sr0 = expected_max_sr(n_trials, sr_sd ** 2)
mc_max = rng.normal(0.0, sr_sd, size=(40000, n_trials)).max(axis=1).mean()

print(f'PSR (SR0=0.00, T=252) = {psr_val:.6f}')
print(f'DSR (SR0=0.08, T=252) = {dsr_val:.6f}')
print(f'Expected Max SR (N={n_trials}) | EVT={evt_sr0:.6f} | MC={mc_max:.6f}')
