# T50 results: influence and robustness of the matched break-even, and kinds of underperformance

Preregistration: T50_PREREGISTRATION.md. Reuses T28 runs; no new simulation.

## Influence over specifications

| exclusion | specifications | defined | pi* above prevalence | quartiles of pi* minus prevalence | min | max |
|---|---|---|---|---|---|---|
| none | 54 | 54 | 54 | 0.175, 0.220, 0.317 | 0.082 | 0.519 |
| one | 594 | 586 | 586 | 0.156, 0.216, 0.338 | 0.012 | 0.879 |
| two | 2970 | 2892 | 2872 | 0.135, 0.211, 0.367 | -0.120 | 0.943 |
| EF | 54 | 54 | 38 | -0.023, 0.034, 0.102 | -0.120 | 0.400 |

All specifications: defined 3586 of 3672; pi* above prevalence in 3550 (0.990); median difference 0.210.

By reversal definition and weighting (no exclusion, price 0.05 and 5):

| definition | weighting | pi* | prevalence | difference |
|---|---|---|---|---|
| loose | episode | 0.375 | 0.108 | 0.267 |
| loose | family | 0.558 | 0.208 | 0.350 |
| main | episode | 0.278 | 0.063 | 0.215 |
| main | family | 0.349 | 0.162 | 0.187 |
| strict | episode | 0.166 | 0.037 | 0.129 |
| strict | family | 0.213 | 0.030 | 0.182 |

Specifications with pi* at or below prevalence, by (exclusion, definition, weighting): ('two', 'main', 'family') x13; ('EF', 'main', 'family') x9; ('two', 'loose', 'family') x6; ('EF', 'loose', 'family') x6; ('two', 'strict', 'family') x1; ('EF', 'strict', 'family') x1

## Kinds of underperformance (events 1000-1999, T11 main definition)

| family | persistent | temporary | fluctuation | stable |
|---|---|---|---|---|
| beijing | 6 | 6 | 36 | 102 |
| insects | 2 | 0 | 17 | 132 |
| uci_appliances | 0 | 1 | 0 | 0 |
| usp_Airlines | 0 | 0 | 0 | 11 |
| usp_Electricity | 2 | 0 | 2 | 5 |
| usp_ForestCoverType | 0 | 0 | 2 | 6 |
| usp_NOAA | 0 | 0 | 0 | 2 |
| usp_PokerHand | 1 | 0 | 3 | 11 |
| usp_Powersupply | 0 | 0 | 3 | 6 |
| usp_Rialto | 6 | 0 | 3 | 6 |
| usp_SensorStream | 0 | 0 | 0 | 8 |

| category | episodes | mean matched cost change (VE5b minus Stop-matched) | share of promoted runs with a rollback | mean onset | mean duration |
|---|---|---|---|---|---|
| persistent | 17 | -23.5 | 0.50 | 147 | 853 |
| temporary | 7 | 9.6 | 0.51 | 164 | 836 |
| fluctuation | 66 | 5.0 | 0.19 | nan | nan |
| stable | 289 | 5.4 | 0.02 | nan | nan |
