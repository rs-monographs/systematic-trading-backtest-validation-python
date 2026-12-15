"""
RS Monographs — Verified Companion Python Script
Lecture: Combinatorial Purged Cross-Validation (CPCV) & Embargoing Against Leakage
Canonical URL: https://rsmonographs.com/learn/purged-cross-validation-embargo-financial-ml
Interactive Lab: https://rsmonographs.com/labs/ml-confusion-matrix-entropy
"""

import math
from itertools import combinations
import numpy as np

def cpcv_counts(N: int, k: int) -> tuple[int, int]:
    n_splits = math.comb(N, k)
    n_paths = math.comb(N - 1, k - 1)
    return n_splits, n_paths

def purge_and_embargo_indices(T: int, test_start: int, test_end: int, H: int, emb_pct: float) -> np.ndarray:
    # Observation i has label span [i, i + H]; test block is [test_start, test_end] inclusive
    h_emb = math.ceil(emb_pct * T)
    all_idx = np.arange(T)
    is_test = (all_idx >= test_start) & (all_idx <= test_end)
    # Purge any train observation whose [i, i + H] overlaps [test_start, test_end]
    overlaps_test = (all_idx <= test_end) & ((all_idx + H) >= test_start)
    # Embargo observations strictly in (test_end, test_end + h_emb]
    in_embargo = (all_idx > test_end) & (all_idx <= test_end + h_emb)
    keep_train = (~is_test) & (~overlaps_test) & (~in_embargo)
    return all_idx[keep_train]

# 1. Exact check for T=1000, Fold 2=[200, 399], H=12, embargo=2%
train_idx = purge_and_embargo_indices(T=1000, test_start=200, test_end=399, H=12, emb_pct=0.02)
print(f'Fold 2 [200..399] | Clean train size = {len(train_idx)} (purged+embargoed={800 - len(train_idx)})')

# 2. Verify CPCV combinatorial path count by explicit enumeration for N=6, k=2 and N=8, k=3
for N, k in [(6, 2), (8, 3)]:
    splits, paths = cpcv_counts(N, k)
    group_appearances = [0] * N
    for comb in combinations(range(N), k):
        for g in comb:
            group_appearances[g] += 1
    assert all(c == paths for c in group_appearances)
    print(f'CPCV(N={N}, k={k}) | Splits={splits} | Full OOS Paths={paths} | Per-group count={group_appearances[0]}')
