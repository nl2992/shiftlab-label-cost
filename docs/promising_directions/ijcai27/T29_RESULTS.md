# T29 results: audit-regime DP (q0 0.5, c_q 0.05, c_s 5, B 200, delay 24, 500 worlds per cell, seeds 161000+)

Entries are mean cost saving over Stop (positive = cheaper than Stop) with paired SE; z = saving / SE.

| Delta | H | pi | label-free | DP zero-delay | DP delay-24 (z) | VE5b | VE4 | DE-CuSum | VE5b share of (label-free - DP24 gap)* |
|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 700 | 0.02 | +0.0 | +0.0 | +0.0 (nan) | -9.2 | -8.8 | -9.4 | n.r. |
| 0.27 | 700 | 0.04 | +0.0 | +0.1 | -0.6 (-1.2) | -8.3 | -8.7 | -9.0 | n.r. |
| 0.27 | 700 | 0.063 | +1.5 | +1.3 | +1.3 (0.8) | -6.9 | -7.8 | -8.6 | n.r. |
| 0.27 | 700 | 0.1 | +5.9 | +5.9 | +5.9 (3.0) | -4.9 | -6.8 | -7.2 | n.r. |
| 0.27 | 700 | 0.17 | +12.9 | +12.9 | +12.9 (5.4) | -1.9 | -4.4 | -3.8 | n.r. |
| 0.27 | 700 | 0.25 | +20.1 | +20.1 | +20.1 (7.6) | +1.6 | -1.7 | -0.6 | n.r. |
| 0.27 | 850 | 0.02 | +0.0 | +0.0 | +0.0 (nan) | -8.0 | -8.3 | -8.7 | n.r. |
| 0.27 | 850 | 0.04 | +0.0 | +1.0 | +1.0 (1.2) | -7.8 | -7.7 | -8.4 | n.r. |
| 0.27 | 850 | 0.063 | +2.9 | +3.0 | +3.0 (1.4) | -6.7 | -6.8 | -7.8 | n.r. |
| 0.27 | 850 | 0.1 | +8.0 | +7.9 | +7.9 (3.3) | -4.2 | -5.6 | -6.1 | n.r. |
| 0.27 | 850 | 0.17 | +16.7 | +16.7 | +16.7 (5.9) | -0.1 | -2.8 | -3.8 | n.r. |
| 0.27 | 850 | 0.25 | +26.0 | +26.0 | +26.0 (8.1) | +2.1 | -0.2 | +0.5 | n.r. |
| 0.40 | 850 | 0.063 | +7.4 | +7.5 | +7.5 (2.7) | -0.6 | -1.7 | -2.7 | n.r. |
| 0.40 | 850 | 0.17 | +27.9 | +27.9 | +27.9 (7.0) | +11.7 | +8.6 | +8.2 | n.r. |
| 0.40 | 850 | 0.25 | +41.7 | +41.7 | +41.7 (9.2) | +20.3 | +15.7 | +17.0 | n.r. |

*n.r. when the delayed-optimum gain over label-free is below 2 SE.

Preregistered check at pi = 0.063: delay-24 optimum beats Stop by more than 2 SE: H=700 False, H=850 False.
Optimal-policy (delay-24) break-even prevalence, Delta 0.27: smallest pi in the sweep with z > 2: H=700 0.1, H=850 0.1.
Reading: delete that sentence; report the optimal-policy break-even prevalence
