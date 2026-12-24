# T44 T43 policy family in geometric-onset worlds

## Dev seeds 180000 (selection)

| burst m | bet | max false-rollback | min saving / bound, four frequent cells | admissible |
|---|---|---|---|---|
| 0 | plug | 0.000 | -0.16 | yes |
| 0 | mix | 0.000 | -0.16 | yes |
| 15 | plug | 0.000 | -0.20 | yes |
| 15 | mix | 0.000 | -0.20 | yes |
| 30 | plug | 0.000 | -0.21 | yes |
| 30 | mix | 0.000 | -0.21 | yes |
| 60 | plug | 0.000 | -0.20 | yes |
| 60 | mix | 0.000 | -0.21 | yes |
| 120 | plug | 0.000 | -0.19 | yes |
| 120 | mix | 0.000 | -0.20 | yes |

Selected on dev: burst m = 0, bet = mix (min saving / bound -0.16).

## Final seeds 181000, onset worlds, policy m = 0, bet = mix

| pi | q1 | saving over Stop +- SE | false rollback (stable worlds, n) | bound | bound / saving |
|---|---|---|---|---|---|
| 0.05 | 0.85 | -8.39 +- 0.43 | 0.001 (3794) | 16.25 | n.r. |
| 0.05 | 0.70 | -11.00 +- 0.16 | 0.001 (3794) | 8.27 | n.r. |
| 0.05 | 0.60 | -11.68 +- 0.09 | 0.001 (3794) | 2.93 | n.r. |
| 0.25 | 0.85 | 5.23 +- 0.91 | 0.001 (2978) | 84.24 | 16.10 |
| 0.25 | 0.70 | -7.60 +- 0.35 | 0.001 (2978) | 46.44 | n.r. |
| 0.25 | 0.60 | -11.19 +- 0.13 | 0.001 (2978) | 20.99 | n.r. |
| 0.5 | 0.85 | 26.29 +- 1.29 | 0.001 (1976) | 169.51 | 6.45 |
| 0.5 | 0.70 | -2.68 +- 0.49 | 0.001 (1976) | 94.71 | n.r. |
| 0.5 | 0.60 | -10.66 +- 0.15 | 0.001 (1976) | 44.46 | n.r. |
Four frequent cells bound / saving: 16.10, nan, 6.45, nan; onset-robust by the registered rule: no.

## Final seeds 181000, onset worlds, policy m = 120, bet = mix

| pi | q1 | saving over Stop +- SE | false rollback (stable worlds, n) | bound | bound / saving |
|---|---|---|---|---|---|
| 0.05 | 0.85 | -10.71 +- 0.32 | 0.000 (3794) | 16.25 | n.r. |
| 0.05 | 0.70 | -11.72 +- 0.13 | 0.000 (3794) | 8.27 | n.r. |
| 0.05 | 0.60 | -12.00 +- 0.07 | 0.000 (3794) | 2.93 | n.r. |
| 0.25 | 0.85 | -3.48 +- 0.79 | 0.000 (2978) | 84.24 | n.r. |
| 0.25 | 0.70 | -9.86 +- 0.32 | 0.000 (2978) | 46.44 | n.r. |
| 0.25 | 0.60 | -11.73 +- 0.11 | 0.000 (2978) | 20.99 | n.r. |
| 0.5 | 0.85 | 7.83 +- 1.19 | 0.001 (1976) | 169.51 | 21.66 |
| 0.5 | 0.70 | -6.48 +- 0.49 | 0.001 (1976) | 94.71 | n.r. |
| 0.5 | 0.60 | -11.30 +- 0.15 | 0.001 (1976) | 44.46 | n.r. |
Four frequent cells bound / saving: nan, nan, 21.66, nan; onset-robust by the registered rule: no.

## T43 final seeds 179000, from-promotion worlds (round 11 M3: like-for-like comparator and losing cells)

| pi | q1 | (m=0, mix) saving +- SE | (m=120, mix) saving +- SE | S_lo | stable worlds |
|---|---|---|---|---|---|
| 0.05 | 0.85 | 3.57 +- 1.08 | 4.78 +- 1.18 | 13.7 | 3803 |
| 0.05 | 0.70 | -5.25 +- 0.50 | -3.22 +- 0.64 | 6.5 | 3803 |
| 0.05 | 0.60 | -10.89 +- 0.15 | -10.47 +- 0.21 | 1.7 | 3803 |
| 0.25 | 0.85 | 65.72 +- 2.14 | 72.96 +- 2.35 | 80.5 | 3006 |
| 0.25 | 0.70 | 21.19 +- 1.01 | 31.80 +- 1.26 | 42.9 | 3006 |
| 0.25 | 0.60 | -6.29 +- 0.33 | -3.05 +- 0.45 | 17.9 | 3006 |
| 0.5 | 0.85 | 142.02 +- 2.49 | 156.64 +- 2.72 | 164.6 | 2029 |
| 0.5 | 0.70 | 52.89 +- 1.21 | 75.50 +- 1.49 | 90.0 | 2029 |
| 0.5 | 0.60 | -1.50 +- 0.43 | 5.09 +- 0.59 | 40.3 | 2029 |

Reading (preregistered): policy (0, 'mix'): not onset-robust (T43 achievability is for from-promotion worlds only); policy (120, 'mix'): not onset-robust (T43 achievability is for from-promotion worlds only)
