# T26 results (C: guarantee-value stress test and alpha frontier; D: budget-paced floor)

## C. Stable worlds: share of promoted worlds with an unnecessary rollback (exact 95% interval), native h = 8 not recalibrated

| generator (rho, a_good) | Stop | VE5b | DECuSum | NativeDECuSum h=8 |
|---|---|---|---|---|
| A (0.25, 0.4) | 0/419 = 0.000 [0.000, 0.009] | 0/419 = 0.000 [0.000, 0.009] | 0/419 = 0.000 [0.000, 0.009] | 24/419 = 0.057 [0.037, 0.084] |
| B (0.25, 0.2) | 0/79 = 0.000 [0.000, 0.046] | 0/79 = 0.000 [0.000, 0.046] | 0/79 = 0.000 [0.000, 0.046] | 12/79 = 0.152 [0.081, 0.250] |
| C (0.25, 0.0) | 0/0 = 0.000 [nan, nan] | 0/0 = 0.000 [nan, nan] | 0/0 = 0.000 [nan, nan] | 0/0 = 0.000 [nan, nan] |
| D (0.5, 0.4) | 0/436 = 0.000 [0.000, 0.008] | 0/436 = 0.000 [0.000, 0.008] | 0/436 = 0.000 [0.000, 0.008] | 21/436 = 0.048 [0.030, 0.073] |
| E (0.1, 0.4) | 0/413 = 0.000 [0.000, 0.009] | 0/413 = 0.000 [0.000, 0.009] | 0/413 = 0.000 [0.000, 0.009] | 12/413 = 0.029 [0.015, 0.050] |

## C. Early strong reversal (onset 500, adv 0.4): mean net cost (detected share)

| generator | Stop | VE5b | DECuSum | NativeDECuSum h=8 |
|---|---|---|---|---|
| A | 318.0 (0.00) | 245.4 (0.78) | 260.4 (0.76) | 219.7 (0.82) |
| B | 222.4 (0.00) | 208.8 (0.14) | 211.7 (0.13) | 203.9 (0.16) |
| C | 187.6 (0.00) | 187.6 (0.00) | 187.6 (0.00) | 187.6 (0.00) |
| D | 612.8 (0.00) | 464.5 (0.63) | 526.0 (0.42) | 387.3 (0.85) |
| E | 106.8 (0.00) | 103.6 (0.21) | 104.9 (0.19) | 96.9 (0.27) |

Preregistered reading: native lower bound above 0.10 in at least one stable generator: False; every level-alpha arm upper bound at most 0.05 in all stable generators: True. Verdict: **no transfer failure shown**.

## C. alpha frontier, VE5b, generator A (seeds 151500-151999)

| alpha | stable: unnecessary-rollback share [exact 95%] | stable cost | early cost | early detected |
|---|---|---|---|---|
| 0.01 | 0/295 = 0.000 [0.000, 0.012] | 268.2 | 250.2 | 0.45 |
| 0.05 | 0/417 = 0.000 [0.000, 0.009] | 224.0 | 246.2 | 0.75 |
| 0.2 | 0/480 = 0.000 [0.000, 0.008] | 194.8 | 228.1 | 0.95 |

## D. Budget-paced floor (post-confirmation, seeds 150500-150999), paired cost difference VE5bPaced - VE5b (bootstrap 95%)

| scenario | Stop | VE5b | VE5bPaced | paced - VE5b [95%] | budget exhausted (VE5b / paced) |
|---|---|---|---|---|---|
| S01_stable | 215.8 | 220.7 | 220.7 | -0.0 [-0.3, +0.2] | 0.01 / 0.01 |
| S03_strong_early | 321.2 | 245.6 | 245.5 | -0.2 [-3.0, +2.6] | 0.06 / 0.06 |
| S04_strong_middle | 286.5 | 258.9 | 259.0 | +0.1 [-2.2, +2.3] | 0.19 / 0.20 |
| S10_long_fixed_budget | 1286.9 | 1297.1 | 1268.0 | -29.1 [-39.2, -19.2] | 0.86 / 0.82 |
