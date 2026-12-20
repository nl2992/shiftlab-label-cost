# P3-13 matched frontier, validation seeds 141000-141499 (500 worlds per cell and arm)

Preregistered in P3_13_PREREGISTRATION.md; analysis `n52_analysis.py`; runs `runs/n52_frontier_validation.jsonl.gz`.

## adv0.4_on500

| arm | cost | labels | detection (promoted reversal worlds) | false rollbacks / world |
|---|---|---|---|---|
| O_onset | 230.0 | 130.3 | 0.93 | 0.000 |
| VE5b | 247.6 | 140.6 | 0.92 | 0.000 |
| VE4 | 280.1 | 133.4 | 0.90 | 0.000 |
| DECuSum | 265.1 | 152.9 | 0.87 | 0.000 |
| VE6 | 285.0 | 124.4 | 0.70 | 0.000 |
| DISCERNmon | 320.9 | 97.3 | 0.03 | 0.000 |
| Windowed | 307.8 | 169.4 | 0.53 | 0.000 |
| Periodic | 286.5 | 154.1 | 0.87 | 0.000 |

Strongest comparator by cost: VE5b. VE6 minus VE5b: cost +37.4 [+33.7, +41.0], labels -12%, detection -0.22. Frontier claim (a) False, (b) False.

## adv0.4_on1000

| arm | cost | labels | detection (promoted reversal worlds) | false rollbacks / world |
|---|---|---|---|---|
| O_onset | 236.3 | 132.4 | 0.92 | 0.000 |
| VE5b | 260.4 | 161.0 | 0.75 | 0.000 |
| VE4 | 276.8 | 141.3 | 0.73 | 0.000 |
| DECuSum | 278.9 | 175.7 | 0.57 | 0.000 |
| VE6 | 285.2 | 108.5 | 0.18 | 0.000 |
| DISCERNmon | 288.5 | 97.6 | 0.00 | 0.000 |
| Windowed | 290.0 | 181.1 | 0.34 | 0.000 |
| Periodic | 291.1 | 181.4 | 0.43 | 0.000 |

Strongest comparator by cost: VE5b. VE6 minus VE5b: cost +24.8 [+22.4, +27.4], labels -33%, detection -0.57. Frontier claim (a) False, (b) False.

## adv0.4_on1500

| arm | cost | labels | detection (promoted reversal worlds) | false rollbacks / world |
|---|---|---|---|---|
| O_onset | 239.8 | 130.3 | 0.91 | 0.000 |
| VE5b | 257.2 | 156.6 | 0.21 | 0.000 |
| VE4 | 255.8 | 125.1 | 0.22 | 0.000 |
| DECuSum | 262.2 | 179.9 | 0.08 | 0.000 |
| VE6 | 254.4 | 100.1 | 0.00 | 0.000 |
| DISCERNmon | 254.1 | 97.6 | 0.00 | 0.000 |
| Windowed | 262.9 | 187.1 | 0.05 | 0.000 |
| Periodic | 263.1 | 187.4 | 0.01 | 0.000 |

Strongest comparator by cost: VE4. VE6 minus VE4: cost -1.4 [-1.8, -0.9], labels -20%, detection -0.22. Frontier claim (a) False, (b) False.

## adv0.2

| arm | cost | labels | detection (promoted reversal worlds) | false rollbacks / world |
|---|---|---|---|---|
| O_onset | 270.7 | 174.3 | 0.35 | 0.000 |
| VE5b | 276.7 | 179.3 | 0.14 | 0.000 |
| VE4 | 275.5 | 150.6 | 0.14 | 0.000 |
| DECuSum | 279.1 | 185.9 | 0.07 | 0.000 |
| VE6 | 271.7 | 105.1 | 0.01 | 0.000 |
| DISCERNmon | 270.9 | 97.6 | 0.00 | 0.000 |
| Windowed | 279.6 | 186.6 | 0.04 | 0.000 |
| Periodic | 280.0 | 187.3 | 0.03 | 0.000 |

Strongest comparator by cost: VE4. VE6 minus VE4: cost -3.8 [-4.4, -3.3], labels -30%, detection -0.13. Frontier claim (a) False, (b) False.

## recover

| arm | cost | labels | detection (promoted reversal worlds) | false rollbacks / world |
|---|---|---|---|---|
| O_onset | 284.0 | 138.1 | 0.74 | 0.052 |
| VE5b | 261.4 | 158.2 | 0.26 | 0.058 |
| VE4 | 242.8 | 114.4 | 0.02 | 0.004 |
| DECuSum | 249.6 | 182.6 | 0.02 | 0.010 |
| VE6 | 241.0 | 103.1 | 0.00 | 0.002 |
| DISCERNmon | 240.1 | 97.6 | 0.00 | 0.000 |
| Windowed | 249.8 | 186.9 | 0.01 | 0.006 |
| Periodic | 249.1 | 187.4 | 0.00 | 0.000 |

Strongest comparator by cost: VE4. VE6 minus VE4: cost -1.8 [-2.7, -1.0], labels -10%, detection -0.01. Frontier claim (a) False, (b) False.

## stable

| arm | cost | labels | detection (promoted reversal worlds) | false rollbacks / world |
|---|---|---|---|---|
| O_onset | 217.6 | 79.3 | nan | 0.000 |
| VE5b | 222.5 | 128.4 | nan | 0.000 |
| VE4 | 219.9 | 103.0 | nan | 0.000 |
| DECuSum | 225.9 | 163.1 | nan | 0.000 |
| VE6 | 219.6 | 99.9 | nan | 0.000 |
| DISCERNmon | 219.4 | 97.6 | nan | 0.000 |
| Windowed | 228.4 | 187.4 | nan | 0.000 |
| Periodic | 228.4 | 187.4 | nan | 0.000 |
## Gate
Frontier claim earned in 0 of 5 reversal regimes ([]). Gate (more than one regime): missed.


## Reading
The gate is missed in all five reversal regimes. VE6 spends 10-33% fewer labels than the strongest comparator everywhere, but where reversals are detectable it loses detection by 0.22 to 0.57 and costs 25 to 37 more than VE5b (onset 500 and 1000). Where monitoring cannot pay (onset 1500, weak reversal, recovery) VE6 is cheaper than VE4 by 1 to 4 cost units, and DISCERNmon, which stops monitoring early, matches or beats it. VE5b stays the lowest-cost monitoring arm on early and mid-horizon strong reversals (247.6 and 260.4, against 265.1 and 278.9 for the DE-CuSum adaptation and 286.5 and 291.1 for budget-matched periodic monitoring), and on recovery worlds VE5b is the most expensive monitoring arm (261.4 against 240-250) with 0.058 false rollbacks per world. VE6 is not retuned. Per the decision rule the paper reports the frontier as measured: monitoring pays in a regime (strong, early or mid-horizon, persistent reversals), VE5b is its best detector among the tested designs, and no label-saving successor is claimed.
