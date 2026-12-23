# T31 results: constrained released-label DP at the audit horizon (H 185 disagreements = 730 events at rho 0.253, Delta 0.27, q0 0.268 measured, c_q 0.05, c_s 5, B 200, delay 24, 500 worlds per cell, seeds 162000+)

Saving over Stop (positive = cheaper) with paired SE; z = saving / SE. Constrained = smallest mu with forward false-rollback frequency <= 0.05.

| pi | label-free | unconstrained (released label) | constrained: saving (z) | mu, forward false-rollback freq. | rollback share | VE5b | VE4 | DE-CuSum | constrained over label-free (z) |
|---|---|---|---|---|---|---|---|---|---|
| 0.02 | +0.0 | +0.0 | +0.0 (nan) | 0, 0.0000 | 0.00 | -0.7 | -0.6 | -2.0 | +0.0 (nan) |
| 0.04 | +0.0 | -0.3 | -0.3 (-3.1) | 0, 0.0005 | 0.02 | -0.7 | -0.7 | -1.9 | -0.3 (-3.1) |
| 0.063 | +0.0 | -0.2 | -0.2 (-1.1) | 0, 0.0002 | 0.03 | -0.7 | -0.7 | -1.8 | -0.2 (-1.1) |
| 0.1 | +0.0 | -0.1 | -0.1 (-0.3) | 0, 0.0008 | 0.06 | -0.7 | -0.6 | -1.8 | -0.1 (-0.3) |
| 0.17 | +0.0 | +0.5 | +0.5 (1.5) | 0, 0.0027 | 0.10 | -0.5 | -0.6 | -1.9 | +0.5 (1.5) |
| 0.25 | +0.0 | +1.4 | +1.4 (3.5) | 0, 0.0032 | 0.16 | -0.5 | -0.5 | -1.9 | +1.4 (3.5) |

Smallest pi in the sweep where the constrained optimum beats Stop by more than 2 SE: 0.25.
