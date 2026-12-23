# T27 results (ARIS round 1)

## A. Bound against the zero-delay optimum's saving over Stop (T07 worlds, c_q 0.10)

| pi | p1 | bound | DP saving over Stop | ratio |
|---|---|---|---|---|
| 0.05 | 0.15 | 16.3 | 7.7 | 2.12 |
| 0.05 | 0.3 | 8.3 | 2.6 | 3.23 |
| 0.05 | 0.4 | 2.9 | 0.2 | nan |
| 0.25 | 0.15 | 84.2 | 41.7 | 2.02 |
| 0.25 | 0.3 | 46.4 | 19.5 | 2.39 |
| 0.25 | 0.4 | 21.0 | 6.2 | 3.36 |
| 0.5 | 0.15 | 169.5 | 92.6 | 1.83 |
| 0.5 | 0.3 | 94.7 | 45.2 | 2.10 |
| 0.5 | 0.4 | 44.5 | 16.7 | 2.66 |

Cells with ratio at most 2: 1 of 9 (cells with DP saving below 0.5 have no ratio). Median ratio 2.25. Reading: loose; the paper reports the median ratio

## B. Frozen block (seeds 147000-147499), mean paired cost difference [95% bootstrap]

| scenario | Native h=8 mean cost | DECuSum - Native8 | VE5b - Native8 | VE5b - VE4 |
|---|---|---|---|---|
| S03_strong_early | 219.3 | +43.8 [+40.8, +46.9] | +28.2 [+25.7, +30.9] | -33.8 [-37.6, -29.9] |
| S04_strong_middle | 229.3 | +49.5 [+47.1, +52.1] | +29.5 [+27.1, +32.0] | -18.2 [-20.7, -15.6] |
| S05_strong_late | 240.4 | +19.0 [+17.3, +20.8] | +13.7 [+12.1, +15.2] | +1.9 [+1.2, +2.7] |

## C. Break-even robustness (11 registered families, main definition, c_q 0.05, c_s 5)

- Episode weighting: prevalence 0.063, g 32.2, e 8.2, pi* 0.204.
- Equal-family weighting: prevalence 0.162, g 45.9 (over 6 families with reversals), e 17.8, pi* 0.279.
- Leave-one-family-out (episode weighting): prevalence below pi* in 11 of 11 folds.

| left out | prevalence | pi* | below |
|---|---|---|---|
| beijing | 0.052 | 0.270 | True |
| insects | 0.096 | 0.324 | True |
| uci_appliances | 0.061 | 0.201 | True |
| usp_Airlines | 0.065 | 0.198 | True |
| usp_Electricity | 0.059 | 0.189 | True |
| usp_ForestCoverType | 0.065 | 0.203 | True |
| usp_NOAA | 0.064 | 0.205 | True |
| usp_PokerHand | 0.063 | 0.179 | True |
| usp_Powersupply | 0.065 | 0.204 | True |
| usp_Rialto | 0.049 | 0.129 | True |
| usp_SensorStream | 0.065 | 0.210 | True |

Reading: the claim 'prevalence lies below break-even' stays

## D. Class-wise certificate across delay (fresh seeds 160000-160199, 200 worlds per cell)

| D | arm | early: detected | early: mean cost | stable: unnecessary-rollback worlds | stable: mean cost |
|---|---|---|---|---|---|
| 1 | VE5b | 0.77 | 240.8 | 0/166 | 217.5 |
| 1 | VE5bCW | 0.76 | 241.0 | 0/166 | 217.7 |
| 2 | VE5b | 0.77 | 240.8 | 0/166 | 217.7 |
| 2 | VE5bCW | 0.66 | 260.0 | 0/166 | 217.8 |
| 4 | VE5b | 0.75 | 243.1 | 0/166 | 218.0 |
| 4 | VE5bCW | 0.25 | 303.3 | 0/166 | 218.1 |
| 8 | VE5b | 0.77 | 242.1 | 0/166 | 218.7 |
| 8 | VE5bCW | 0.02 | 322.9 | 0/166 | 218.7 |
| 24 | VE5b | 0.79 | 243.4 | 0/166 | 221.2 |
| 24 | VE5bCW | 0.00 | 325.6 | 0/166 | 221.5 |

Class-wise detection at D = 1, 2, 4: 0.76, 0.66, 0.25. Reading: not at least 0.5 at every D <= 4; weak-null validity is not practically attainable at these budgets beyond the delay range where detection stays above 0.5 (see table)
