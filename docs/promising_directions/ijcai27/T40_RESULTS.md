# T40 shuffle control and cross-family autocorrelation

- usp_ForestCoverType (events 0-999 shuffled): promoted 250 of 400 runs; rollback rate among promoted runs 0.000 (unshuffled: see T30_RESULTS.md)
- usp_Electricity (events 0-999 shuffled): promoted 200 of 350 runs; rollback rate among promoted runs 0.000 (unshuffled: see T30_RESULTS.md)

| family | mean lag-1 autocorrelation (events 0-999, window-stable) | VE5b rollback rate among promoted stable-episode runs | promoted runs |
|---|---|---|---|
| usp_ForestCoverType | 0.78 | 0.434 | 350 |
| usp_Electricity | 0.69 | 0.300 | 350 |
| usp_PokerHand | 0.48 | 0.109 | 450 |
| beijing | 0.46 | 0.038 | 5800 |
| usp_Airlines | 0.07 | 0.000 | 100 |
| insects | 0.01 | 0.009 | 10200 |
| usp_Powersupply | -0.05 | 0.000 | 300 |
| usp_SensorStream | -0.13 | 0.000 | 250 |
| usp_Rialto | -0.27 | 0.005 | 200 |

Spearman rank correlation across 9 families: 0.77; families with mean lag-1 autocorrelation at least 0.3: 4
Reading (preregistered): the serial-dependence sentence stays
