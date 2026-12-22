# T03 detection ceiling against simulation

Reading rule fixed in `t03_ceiling_sweeps.py` before the run. Baseline: {"W0": 1.0, "m": 0, "R": 100, "D": 24, "pwin": 0.3, "h": 500, "rho": 0.25, "qbar": 0.5}. 4000 runs per cell per bet.

Summary: {"verdict": "LOOSE", "n_cells": 48, "n_violations": 0, "n_mid": 7, "median_gap_maxbet": 0.32553278639999983, "median_gap_adaptive": 0.38278278639999985, "n_ruled_out": 1}

| sweep | W0 | m | R | D | p_win | h | bound | max-bet power | adaptive power |
|---|---|---|---|---|---|---|---|---|---|
| W0 | 0.25 | 0 | 100 | 24 | 0.3 | 500 | 1.000 | 0.654 | 0.421 |
| W0 | 0.5 | 0 | 100 | 24 | 0.3 | 500 | 1.000 | 0.734 | 0.531 |
| W0 | 1 | 0 | 100 | 24 | 0.3 | 500 | 1.000 | 0.801 | 0.640 |
| W0 | 3 | 0 | 100 | 24 | 0.3 | 500 | 1.000 | 0.891 | 0.817 |
| W0 | 10 | 0 | 100 | 24 | 0.3 | 500 | 1.000 | 0.968 | 0.961 |
| R | 1.0 | 0 | 10 | 24 | 0.3 | 500 | 0.383 | 0.057 | 0.000 |
| R | 1.0 | 0 | 25 | 24 | 0.3 | 500 | 1.000 | 0.471 | 0.146 |
| R | 1.0 | 0 | 50 | 24 | 0.3 | 500 | 1.000 | 0.742 | 0.534 |
| R | 1.0 | 0 | 100 | 24 | 0.3 | 500 | 1.000 | 0.801 | 0.640 |
| R | 1.0 | 0 | 200 | 24 | 0.3 | 500 | 1.000 | 0.801 | 0.640 |
| m | 1.0 | 0 | 100 | 24 | 0.3 | 500 | 1.000 | 0.801 | 0.640 |
| m | 1.0 | 1 | 100 | 24 | 0.3 | 500 | 1.000 | 0.840 | 0.707 |
| m | 1.0 | 3 | 100 | 24 | 0.3 | 500 | 1.000 | 0.900 | 0.836 |
| m | 1.0 | 8 | 100 | 24 | 0.3 | 500 | 1.000 | 1.000 | 1.000 |
| D | 1.0 | 0 | 100 | 0 | 0.3 | 500 | 1.000 | 0.813 | 0.666 |
| D | 1.0 | 0 | 100 | 5 | 0.3 | 500 | 1.000 | 0.811 | 0.659 |
| D | 1.0 | 0 | 100 | 24 | 0.3 | 500 | 1.000 | 0.801 | 0.640 |
| D | 1.0 | 0 | 100 | 100 | 0.3 | 500 | 1.000 | 0.746 | 0.536 |
| pwin | 1.0 | 0 | 100 | 24 | 0.1 | 500 | 1.000 | 1.000 | 1.000 |
| pwin | 1.0 | 0 | 100 | 24 | 0.2 | 500 | 1.000 | 0.994 | 0.978 |
| pwin | 1.0 | 0 | 100 | 24 | 0.3 | 500 | 1.000 | 0.801 | 0.640 |
| pwin | 1.0 | 0 | 100 | 24 | 0.4 | 500 | 1.000 | 0.277 | 0.125 |
| pwin | 1.0 | 0 | 100 | 24 | 0.45 | 500 | 1.000 | 0.115 | 0.035 |
| h | 1.0 | 0 | 100 | 24 | 0.3 | 100 | 0.347 | 0.082 | 0.004 |
| h | 1.0 | 0 | 100 | 24 | 0.3 | 300 | 1.000 | 0.607 | 0.302 |
| h | 1.0 | 0 | 100 | 24 | 0.3 | 500 | 1.000 | 0.801 | 0.640 |
| h | 1.0 | 0 | 100 | 24 | 0.3 | 1000 | 1.000 | 0.928 | 0.910 |
| R x pwin | 1.0 | 0 | 10 | 24 | 0.1 | 500 | 0.930 | 0.427 | 0.000 |
| R x pwin | 1.0 | 0 | 10 | 24 | 0.3 | 500 | 0.383 | 0.057 | 0.000 |
| R x pwin | 1.0 | 0 | 10 | 24 | 0.45 | 500 | 0.100 | 0.008 | 0.000 |
| R x pwin | 1.0 | 0 | 25 | 24 | 0.1 | 500 | 1.000 | 0.996 | 0.929 |
| R x pwin | 1.0 | 0 | 25 | 24 | 0.3 | 500 | 1.000 | 0.471 | 0.146 |
| R x pwin | 1.0 | 0 | 25 | 24 | 0.45 | 500 | 0.994 | 0.068 | 0.009 |
| R x pwin | 1.0 | 0 | 50 | 24 | 0.1 | 500 | 1.000 | 1.000 | 1.000 |
| R x pwin | 1.0 | 0 | 50 | 24 | 0.3 | 500 | 1.000 | 0.742 | 0.534 |
| R x pwin | 1.0 | 0 | 50 | 24 | 0.45 | 500 | 1.000 | 0.105 | 0.028 |
| R x pwin | 1.0 | 0 | 100 | 24 | 0.1 | 500 | 1.000 | 1.000 | 1.000 |
| R x pwin | 1.0 | 0 | 100 | 24 | 0.3 | 500 | 1.000 | 0.801 | 0.640 |
| R x pwin | 1.0 | 0 | 100 | 24 | 0.45 | 500 | 1.000 | 0.115 | 0.035 |
| D x h | 1.0 | 0 | 100 | 0 | 0.3 | 100 | 0.656 | 0.166 | 0.018 |
| D x h | 1.0 | 0 | 100 | 0 | 0.3 | 300 | 1.000 | 0.637 | 0.346 |
| D x h | 1.0 | 0 | 100 | 0 | 0.3 | 1000 | 1.000 | 0.929 | 0.910 |
| D x h | 1.0 | 0 | 100 | 24 | 0.3 | 100 | 0.347 | 0.082 | 0.004 |
| D x h | 1.0 | 0 | 100 | 24 | 0.3 | 300 | 1.000 | 0.607 | 0.302 |
| D x h | 1.0 | 0 | 100 | 24 | 0.3 | 1000 | 1.000 | 0.928 | 0.910 |
| D x h | 1.0 | 0 | 100 | 100 | 0.3 | 100 | 0.000 | 0.000 | 0.000 |
| D x h | 1.0 | 0 | 100 | 100 | 0.3 | 300 | 0.997 | 0.459 | 0.158 |
| D x h | 1.0 | 0 | 100 | 100 | 0.3 | 1000 | 1.000 | 0.928 | 0.907 |

## Reading (rule applied as preregistered)
Verdict LOOSE: 0 violations in 48 cells (4000 runs per cell per bet), median gap between bound and the most favourable constant bet 0.33 on the 7 cells where the bound is neither near 0 nor near 1, and 1 cell with bound at or below 0.01. The bound is at least 0.99 in 40 of 48 cells (exactly 1 in 6) and is below 0.5 in 6 cells, all of them with a remaining budget near k* = 8 labels (R = 10, or R = 25 at weak reversal), or a window h - D near k* (h = 100 at D = 24, D = 100 with h = 100 or 300). Its zero region is exact (R + m < k_tau, or m + (h - D)+ < k_tau; checked by simulation at D = 100, h = 100 and in the unit test). The deployed adaptive bet reaches 0.64 where the bound is 1 and the most favourable bet reaches 0.80, so the bound says nothing about the power of the deployed rule outside the budget and window corners.
Action under the roadmap table: not promoted to a main theorem; kept as an impossibility screen. The paper already calls it "a ceiling, not a power calculation"; its use is to explain budget exhaustion before the reversal (R below k*) and delay-consumed windows, not the loss of power at adequate budgets.
