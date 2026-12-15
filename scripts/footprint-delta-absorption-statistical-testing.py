"""
RS Monographs — Verified Companion Python Script
Lecture: Footprint Delta Absorption & Auction Market Theory: Statistical Testing vs. Noise
Canonical URL: https://rsmonographs.com/learn/footprint-delta-absorption-statistical-testing
Interactive Lab: https://rsmonographs.com/labs/hypothesis-testing-t-z-chi2
"""

import math
import numpy as np
from scipy import stats

def welch_t_summary(m1: float, s1: float, n1: int, m0: float, s0: float, n0: int) -> tuple[float, float, float]:
    v1, v0 = (s1 ** 2) / n1, (s0 ** 2) / n0
    se = math.sqrt(v1 + v0)
    t_stat = (m1 - m0) / se
    df = ((v1 + v0) ** 2) / ((v1 ** 2) / (n1 - 1) + (v0 ** 2) / (n0 - 1))
    p_two = float(2.0 * stats.t.sf(abs(t_stat), df))
    return t_stat, df, p_two

# 1. Analytical Welch t-test for absorption study (n1=64, n0=400)
t_val, df_val, p_val = welch_t_summary(3.2, 12.0, 64, 0.2, 10.0, 400)

# 2. Cross-check against scipy.stats.ttest_ind_from_stats
res = stats.ttest_ind_from_stats(3.2, 12.0, 64, 0.2, 10.0, 400, equal_var=False)

# 3. Multiple-testing false positive simulation across M=15 pure-noise footprint rules
rng = np.random.default_rng(42)
M_rules, n_sims = 15, 30000
z_null = rng.standard_normal((n_sims, M_rules))
fwer_unadj = float(np.mean(np.max(np.abs(z_null), axis=1) > 1.959964))
bonf_crit = float(stats.norm.ppf(1.0 - 0.05 / (2.0 * M_rules)))
fwer_bonf = float(np.mean(np.max(np.abs(z_null), axis=1) > bonf_crit))

print(f'Welch t={t_val:.6f} (SciPy={res.statistic:.6f}) | df={df_val:.2f} | two-sided p={p_val:.5f}')
print(f'M={M_rules} noise rules | Unadjusted FWER={fwer_unadj:.4f} (Theory={1-0.95**M_rules:.4f})')
print(f'Bonferroni crit |z|>{bonf_crit:.4f} | Controlled FWER={fwer_bonf:.4f}')
