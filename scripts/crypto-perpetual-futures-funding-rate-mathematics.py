"""
RS Monographs — Verified Companion Python Script
Lecture: Crypto Perpetual Futures Funding Rate Mechanics: Premium Index, Clamp & Carry
Canonical URL: https://rsmonographs.com/learn/crypto-perpetual-futures-funding-rate-mathematics
Interactive Lab: https://rsmonographs.com/labs/perpetual-funding-rate
"""

import math
import numpy as np

def funding_rate_8h(premium: float, interest: float = 0.0001, clamp_w: float = 0.0005,
                    cap: float = 0.0075) -> float:
    clamped = max(-clamp_w, min(clamp_w, interest - premium))
    raw_rate = premium + clamped
    return max(-cap, min(cap, raw_rate))

def annualize_funding(f_8h: float, intervals_per_year: int = 1095) -> tuple[float, float]:
    apr = f_8h * intervals_per_year
    apy = (1.0 + f_8h) ** intervals_per_year - 1.0
    return apr, apy

# 1. Exact check across deadband, bullish surge (+0.11%), and bearish discount (-0.15%)
for p_bps in (-15.0, -4.0, 2.0, 6.0, 11.0):
    f = funding_rate_8h(p_bps / 1e4)
    apr, apy = annualize_funding(f)
    print(f'Premium={p_bps:+6.1f} bps | F_8h={f*1e4:+6.2f} bps | APR={apr*100:+7.2f}% | APY={apy*100:+7.2f}%')

# 2. Numerical derivative dF/dP verifying flat slope 0 inside deadband and slope 1 outside
eps = 1e-7
slope_in = (funding_rate_8h(0.0002 + eps) - funding_rate_8h(0.0002 - eps)) / (2 * eps)
slope_out = (funding_rate_8h(0.0011 + eps) - funding_rate_8h(0.0011 - eps)) / (2 * eps)
print(f'Sensitivity dF/dP | Inside deadband={slope_in:.4f} | Outside deadband={slope_out:.4f}')
