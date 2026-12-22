# T06 DP benchmark results

Protocol: DP_PROTOCOL.md (with Amendment 1). Costs are expected deployment cost over the horizon (lower is better); gain = best label-free cost minus policy cost.

## Realistic tier (H = 500 disagreement steps, budget 120, c_q 0.10, c_s 5, zero label delay, belief grid 801)

Grid check at three cells (mu = 0): grid 201 / 801 / 3201 values 165.23 / 165.46 / 165.47 (q0 .3, pi .5, p1 .3), 150.97 / 151.51 / 151.65 (pi .05, p1 .15), 164.98 / 165.11 / 165.13 (pi .25, p1 .4); 801 differs from 3201 by at most 0.15, inside the 0.5 tolerance. Forward Monte Carlo (6000 worlds, seed 148000) matches the backward value within 1.5 SE.

| q0 | pi | p1 | stop | label-free | B2 cost +- SE | gain | labels | detect | false rollback | B3(0.05) cost | B3 gain |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.3 | 0.05 | 0.15 | 156.9 | 156.9 | 151.7 +- 0.09 | 5.3 | 14 | 0.77 | 0.001 | 151.7 | 5.3 |
| 0.3 | 0.05 | 0.3 | 155.1 | 155.1 | 153.3 +- 0.16 | 1.7 | 10 | 0.53 | 0.001 | 153.3 | 1.7 |
| 0.3 | 0.05 | 0.4 | 153.8 | 153.8 | 153.6 +- 0.22 | 0.2 | 3 | 0.15 | 0.000 | 153.6 | 0.2 |
| 0.3 | 0.25 | 0.15 | 186.1 | 186.1 | 150.0 +- 0.19 | 36.1 | 33 | 0.90 | 0.003 | 150.0 | 36.1 |
| 0.3 | 0.25 | 0.3 | 176.2 | 176.2 | 159.9 +- 0.18 | 16.4 | 32 | 0.81 | 0.003 | 159.9 | 16.4 |
| 0.3 | 0.25 | 0.4 | 169.7 | 169.7 | 165.0 +- 0.33 | 4.6 | 25 | 0.61 | 0.002 | 165.0 | 4.6 |
| 0.3 | 0.5 | 0.15 | 226.8 | 218.1 | 144.3 +- 0.28 | 73.9 | 43 | 0.93 | 0.007 | 144.3 | 73.9 |
| 0.3 | 0.5 | 0.3 | 205.8 | 205.8 | 165.3 +- 0.18 | 40.6 | 46 | 0.88 | 0.007 | 165.3 | 40.6 |
| 0.3 | 0.5 | 0.4 | 191.9 | 191.9 | 177.3 +- 0.35 | 14.5 | 41 | 0.77 | 0.006 | 177.3 | 14.5 |
| 0.3 | 1.0 | 0.15 | 425.0 | 80.0 | 80.0 +- 0.00 | 0.0 | 0 | 1.00 | 0.000 | 80.0 | 0.0 |
| 0.3 | 1.0 | 0.3 | 350.0 | 155.0 | 155.0 +- 0.00 | 0.0 | 0 | 1.00 | 0.000 | 155.0 | 0.0 |
| 0.3 | 1.0 | 0.4 | 300.0 | 205.0 | 205.0 +- 0.00 | 0.0 | 0 | 1.00 | 0.000 | 205.0 | 0.0 |
| 0.5 | 0.05 | 0.15 | 254.4 | 250.6 | 250.2 +- 0.20 | 0.4 | 15 | 0.63 | 0.090 | 250.2 | 0.4 |
| 0.5 | 0.05 | 0.3 | 252.5 | 252.5 | 251.9 +- 0.12 | 0.5 | 7 | 0.32 | 0.124 | 252.0 | 0.5 |
| 0.5 | 0.05 | 0.4 | 251.3 | 251.3 | 251.2 +- 0.08 | 0.0 | 0 | 0.00 | 0.000 | 251.2 | 0.0 |
| 0.5 | 0.25 | 0.15 | 273.0 | 232.0 | 232.3 +- 0.60 | -0.3 | 0 | 0.00 | 0.751 | 240.5 | -8.5 |
| 0.5 | 0.25 | 0.3 | 263.1 | 241.9 | 242.0 +- 0.34 | -0.2 | 0 | 0.00 | 0.751 | 252.1 | -10.2 |
| 0.5 | 0.25 | 0.4 | 256.6 | 248.4 | 248.5 +- 0.17 | -0.1 | 0 | 0.00 | 0.751 | 256.0 | -7.6 |
| 0.5 | 0.5 | 0.15 | 298.9 | 206.1 | 206.5 +- 0.78 | -0.4 | 0 | 0.00 | 0.504 | 221.2 | -15.0 |
| 0.5 | 0.5 | 0.3 | 277.9 | 227.1 | 227.3 +- 0.44 | -0.2 | 0 | 0.00 | 0.504 | none within the mu grid | - |
| 0.5 | 0.5 | 0.4 | 264.0 | 241.0 | 241.2 +- 0.22 | -0.1 | 0 | 0.00 | 0.504 | 259.4 | -18.4 |
| 0.5 | 1.0 | 0.15 | 425.0 | 80.0 | 80.0 +- 0.00 | 0.0 | 0 | 1.00 | 0.000 | 80.0 | 0.0 |
| 0.5 | 1.0 | 0.3 | 350.0 | 155.0 | 155.0 +- 0.00 | 0.0 | 0 | 1.00 | 0.000 | 155.0 | 0.0 |
| 0.5 | 1.0 | 0.4 | 300.0 | 205.0 | 205.0 +- 0.00 | 0.0 | 0 | 1.00 | 0.000 | 205.0 | 0.0 |

## Reading (primary world q0 = 0.3)

- Optimal monitoring beats the best label-free policy by 0.2 to 73.9 cost units at pi in [0.05, 0.5]; the gain is largest at pi = 0.5 with a strong reversal (p1 = 0.15: 73.9) and is below its own standard error (0.2 to 0.3) when the reversal is mild and rare (pi 0.05, p1 0.4).
- At pi = 1 every policy ties with blind rollback (reversal is certain, labels add nothing): the label-free optimum is optimal, B2 buys 0 labels.
- Without a false-rollback constraint the optimal policy's false-rollback frequency is already at most 0.007 here, so B3 = B2 in all 12 primary cells: the constraint does not bind when the stable challenger wins 70% of disagreements.
- Boundary world q0 = 0.5 (challenger exactly as good as incumbent): at pi >= 0.25 the unconstrained optimum is blind rollback with false-rollback frequency 0.50 to 0.75 and no labels bought. A false-rollback constraint of 0.05 forces monitoring, at a price of 7.6 to 18.4 cost units over label-free (B3 minus label-free). There the certified-monitoring problem is a price paid for the guarantee, not a gain.
- These are zero-delay values, so each is an optimistic bound for any delayed policy (T07 measures how much of this gain the registered VE arms capture, on the same worlds).

## Tiny exact tier (H = 12, B in {4, 8}, c_s 2, q0 = 0.3; 144 of 216 planned configurations)

The remaining 72 configurations (budget 8 at delays 2 and 4) were stopped: exact memoised expectimax over information states took hours each on a shared machine. B = 4 is complete at D in {1, 2, 4}; B = 8 only at D = 1. This cut is recorded here and not hidden.

| D | configs | B2 (delay-exact) beats label-free by > 0.01 | mean gain | B2 zero-delay beats label-free by > 0.01 | B4 certificate-constrained beats label-free |
|---|---|---|---|---|---|
| 1 | 72 | 8 | 0.024 | 8 | 0 |
| 2 | 36 | 2 | 0.008 | 4 | 0 |
| 4 | 36 | 0 | 0.000 | 4 | 0 |

Reading. At H = 12 the horizon is too short for monitoring to repay a label, so label-free rollback is optimal in 134 of 144 configurations; the ten exceptions have pi >= 0.5. Delay removes the gain: at D = 4 no configuration benefits from labels while the zero-delay value of the same configurations is positive in some, which is the decision-relevant effect of delay. A certificate-constrained policy (wealth >= 1/alpha before rollback) never beats label-free rollback at this horizon, because 8 or more consecutive favourable disagreements cannot complete within the budget before the horizon ends. The tiny tier verifies the solvers (exact = brute force = grid, tests/test_dp_core.py) and shows the delay effect; the realistic tier carries the quantitative claims.
