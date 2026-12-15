"""
RS Monographs — Verified Companion Python Script
Lecture: Cross-Margin Liquidation Price & Auto-Deleveraging (ADL) Math on Perpetuals
Canonical URL: https://rsmonographs.com/learn/perpetual-futures-liquidation-price-cross-margin
Interactive Lab: https://rsmonographs.com/labs/perpetual-funding-rate
"""

import numpy as np

def linear_liq_and_bankruptcy(side: str, Q: float, P0: float, W_eff: float, mmr: float) -> tuple[float, float]:
    if side == 'long':
        p_liq = (Q * P0 - W_eff) / (Q * (1.0 - mmr))
        p_bank = P0 - W_eff / Q
    else:
        p_liq = (Q * P0 + W_eff) / (Q * (1.0 + mmr))
        p_bank = P0 + W_eff / Q
    return p_liq, p_bank

# 1. Exact check for 2 BTC long at 60,000, W=12,000 (10x), MMR=0.5%
Q, P0, W, mmr = 2.0, 60000.0, 12000.0, 0.005
p_liq_l, p_bank_l = linear_liq_and_bankruptcy('long', Q, P0, W, mmr)
p_liq_s, p_bank_s = linear_liq_and_bankruptcy('short', Q, P0, W, mmr)

# 2. Independent residual check: at P_liq, Equity - MaintenanceMargin must equal 0
equity_at_liq = W + Q * (p_liq_l - P0)
mm_at_liq = mmr * Q * p_liq_l
residual = equity_at_liq - mm_at_liq

# 3. Cross-margin contagion check: a -$3,000 loss on an altcoin leg shrinks W_eff to 9,000
p_liq_contagion, _ = linear_liq_and_bankruptcy('long', Q, P0, W - 3000.0, mmr)

print(f'10x Long  | P_liq={p_liq_l:,.4f} | P_bank={p_bank_l:,.4f} | Margin residual={residual:.2e}')
print(f'10x Short | P_liq={p_liq_s:,.4f} | P_bank={p_bank_s:,.4f}')
print(f'Cross-margin -$3k altcoin drawdown shifts BTC P_liq to {p_liq_contagion:,.4f}')
