"""
RS Monographs — Verified Companion Python Script
Lecture: Cointegration vs. Correlation in Pairs Trading: Ornstein-Uhlenbeck Half-Life
Canonical URL: https://rsmonographs.com/learn/pairs-trading-cointegration-ou-half-life
Interactive Lab: https://rsmonographs.com/labs/pairs-trading-cointegration
"""

import math
import numpy as np

# 1. Exact continuous-time OU half-life vs linear approximation for beta_hat = -0.045
beta_hat = -0.045
dt = 1.0
theta_exact = -math.log(1.0 + beta_hat) / dt
half_life_exact = math.log(2.0) / theta_exact
half_life_approx = -math.log(2.0) / beta_hat

# 2. Simulate exact discrete OU process and recover theta & half-life via OLS
rng = np.random.default_rng(2026)
T = 10000
mu_true, sigma_true = 0.0, 0.20
phi = math.exp(-theta_exact * dt)
sig_eps = sigma_true * math.sqrt((1.0 - phi ** 2) / (2.0 * theta_exact))

X = np.zeros(T)
for t in range(1, T):
    X[t] = mu_true * (1.0 - phi) + phi * X[t - 1] + rng.normal(0.0, sig_eps)

dX = np.diff(X)
X_lag = X[:-1]
A = np.column_stack([np.ones_like(X_lag), X_lag])
alpha_ols, beta_ols = np.linalg.lstsq(A, dX, rcond=None)[0]
hl_ols = -math.log(2.0) / math.log(1.0 + beta_ols)
eq_sd_exact = sigma_true / math.sqrt(2.0 * theta_exact)

print(f'Exact OU Half-Life (beta=-0.045) = {half_life_exact:.4f} days (Linear approx={half_life_approx:.4f})')
print(f'Simulated OLS Recovery | beta_ols={beta_ols:.5f} | Half-Life={hl_ols:.4f} days')
print(f'Equilibrium Spread SD  | Exact={eq_sd_exact:.5f} | Empirical={X.std():.5f}')
