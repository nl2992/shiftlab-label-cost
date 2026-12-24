# T43 burst acquisition with a certified e-process (no model knowledge)

## Dev seeds 178000 (selection)

| burst m | bet | max false-rollback | min saving / S_lo over four frequent cells | admissible |
|---|---|---|---|---|
| 0 | plug | 0.000 | 0.38 | yes |
| 0 | mix | 0.000 | 0.48 | yes |
| 15 | plug | 0.000 | 0.46 | yes |
| 15 | mix | 0.001 | 0.57 | yes |
| 30 | plug | 0.000 | 0.54 | yes |
| 30 | mix | 0.001 | 0.63 | yes |
| 60 | plug | 0.000 | 0.63 | yes |
| 60 | mix | 0.001 | 0.70 | yes |
| 120 | plug | 0.000 | 0.72 | yes |
| 120 | mix | 0.001 | 0.75 | yes |

Selected on dev: burst m = 120, bet = mix (min ratio 0.75).

## Final seeds 179000 (selected policy, single run)

| pi | q1 | saving over Stop +- SE | false rollback (stable) | S_lo (T33) | saving / S_lo |
|---|---|---|---|---|---|
| 0.05 | 0.85 | 4.78 +- 1.18 | 0.001 | 13.7 | 0.35 |
| 0.05 | 0.70 | -3.22 +- 0.64 | 0.001 | 6.5 | -0.49 |
| 0.05 | 0.60 | -10.47 +- 0.21 | 0.001 | 1.7 | -6.16 |
| 0.25 | 0.85 | 72.96 +- 2.35 | 0.001 | 80.5 | 0.91 |
| 0.25 | 0.70 | 31.80 +- 1.26 | 0.001 | 42.9 | 0.74 |
| 0.25 | 0.60 | -3.05 +- 0.45 | 0.001 | 17.9 | -0.17 |
| 0.5 | 0.85 | 156.64 +- 2.72 | 0.001 | 164.6 | 0.95 |
| 0.5 | 0.70 | 75.50 +- 1.49 | 0.001 | 90.0 | 0.84 |
| 0.5 | 0.60 | 5.09 +- 0.59 | 0.001 | 40.3 | 0.13 |

Four frequent cells saving / S_lo: 0.91, 0.74, 0.95, 0.84; max false-rollback frequency 0.001.
Reading (preregistered): ratios reported; abstract keeps its current achievability wording

## Addendum (round 11)
Declared deviation: the preregistration said the abstract would keep its achievability wording if the 0.8 reading failed. After the T43 run I replaced that clause by the T43 ratios; after the round-11 review the clause was rewritten again to state the scope (reversal from the promotion; the selected policy labels the first B disagreements and then stops, m = B, the largest burst of the grid). T44 (T44_RESULTS.md) measures the family in geometric-onset worlds: no policy is onset-robust.
