"""
RS Monographs — Verified Companion Python Script
Lecture: Order Book Imbalance (OBI), Kyle's Lambda & Short-Horizon Price Impact
Canonical URL: https://rsmonographs.com/learn/order-book-imbalance-kyles-lambda-microstructure
Interactive Lab: https://rsmonographs.com/labs/pairs-trading-cointegration
"""

import numpy as np

# 1. Exact Kyle (1985) single-auction equilibrium
sigma_v, sigma_u, Q_order = 3.0, 1200.0, 1500.0
lam_exact = sigma_v / (2.0 * sigma_u)
beta_exact = sigma_u / sigma_v
e_profit_exact = 0.5 * sigma_v * sigma_u
dp_order = lam_exact * Q_order

# 2. Monte Carlo verification of market-maker OLS slope and insider profit
rng = np.random.default_rng(99)
M, p0 = 200000, 100.0
v = rng.normal(p0, sigma_v, size=M)
u = rng.normal(0.0, sigma_u, size=M)
x = beta_exact * (v - p0)
y = x + u

lam_mc = float(np.cov(v - p0, y, ddof=1)[0, 1] / np.var(y, ddof=1))
P = p0 + lam_exact * y
profit_mc = float(np.mean((v - P) * x))
post_var_ratio = float(np.var(v - P) / (sigma_v ** 2))

# 3. OBI and micro-price sanity check
v_b, v_a, p_b, p_a = 800.0, 100.0, 99.99, 100.01
obi = (v_b - v_a) / (v_b + v_a)
p_micro = 0.5 * (p_b + p_a) + 0.5 * (p_a - p_b) * obi

print(f'Kyle lambda | Exact={lam_exact:.6f} | MC OLS={lam_mc:.6f} USD/share')
print(f'Impact for Q=1500 shares = {dp_order:.4f} USD | Insider E[Pi]: Exact={e_profit_exact:.1f} | MC={profit_mc:.1f}')
print(f'Posterior Var(v|y)/sigma_v^2 = {post_var_ratio:.4f} (Theory=0.5000)')
print(f'L1 OBI={obi:+.4f} | Micro-Price={p_micro:.5f} (Mid={(p_b+p_a)/2:.2f})')
