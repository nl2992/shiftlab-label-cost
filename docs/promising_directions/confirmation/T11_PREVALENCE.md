# T11 natural-reversal prevalence audit (all natural-drift files)

Eligible episodes: 379 over 31 files in 11 source families (beijing, insects, uci_appliances, usp_Airlines, usp_Electricity, usp_ForestCoverType, usp_NOAA, usp_PokerHand, usp_Powersupply, usp_Rialto, usp_SensorStream). Definitions: loose (loss share >= 0.52, >= 50 disagreements, excess >= 5), main (0.55, 100, 10), strict (0.60, 100, 20), on events [1000, 2000) of the paired loss trajectories; policy-independent. Intervals: bootstrap over source families, 4000 resamples.

| metric | loose | main | strict |
|---|---|---|---|
| eligible episodes | 379 | 379 | 379 |
| reversal episodes | 41 | 24 | 14 |
| pooled prevalence [family bootstrap 95%] | 0.108 [0.052, 0.230] | 0.063 [0.021, 0.170] | 0.037 [0.011, 0.076] |
| family-equal-weighted prevalence [95%] | 0.208 [0.066, 0.398] | 0.162 [0.025, 0.359] | 0.030 [0.002, 0.068] |
| mean loss share of the challenger on disagreements (reversals) | 0.617 | 0.633 | 0.679 |
| mean excess loss, events (reversals) | 51.9 | 71.9 | 86.1 |
| mean estimated onset within the window, events (reversals) | 155.2 | 152.2 | 131.6 |
| mean persistence to window end, events (reversals) | 844.8 | 847.8 | 868.4 |

## Per source family (reversal episodes / eligible episodes)

| family | files | eligible | loose | main | strict |
|---|---|---|---|---|---|
| beijing | 12 | 150 | 21 | 12 | 8 |
| insects | 10 | 151 | 6 | 2 | 2 |
| uci_appliances | 1 | 1 | 1 | 1 | 0 |
| usp_Airlines | 1 | 11 | 0 | 0 | 0 |
| usp_Electricity | 1 | 9 | 3 | 2 | 0 |
| usp_ForestCoverType | 1 | 8 | 1 | 0 | 0 |
| usp_NOAA | 1 | 2 | 0 | 0 | 0 |
| usp_PokerHand | 1 | 15 | 1 | 1 | 1 |
| usp_Powersupply | 1 | 9 | 1 | 0 | 0 |
| usp_Rialto | 1 | 15 | 7 | 6 | 3 |
| usp_SensorStream | 1 | 8 | 0 | 0 | 0 |

## Per file (main definition)

| file | eligible | reversals |
|---|---|---|
| insects_abrupt_balanced | 18 | 0 |
| insects_abrupt_imbalanced | 13 | 0 |
| insects_gradual_balanced | 9 | 0 |
| insects_gradual_imbalanced | 4 | 0 |
| insects_incremental_abrupt_balanced | 17 | 2 |
| insects_incremental_abrupt_imbalanced | 18 | 0 |
| insects_incremental_balanced | 20 | 0 |
| insects_incremental_imbalanced | 20 | 0 |
| insects_incremental_reoccurring_balanced | 14 | 0 |
| insects_incremental_reoccurring_imbalanced | 18 | 0 |
| uci_appliances | 1 | 1 |
| uci_beijing_Aotizhongxin | 13 | 1 |
| uci_beijing_Changping | 15 | 0 |
| uci_beijing_Dingling | 15 | 0 |
| uci_beijing_Dongsi | 12 | 2 |
| uci_beijing_Guanyuan | 13 | 1 |
| uci_beijing_Gucheng | 10 | 2 |
| uci_beijing_Huairou | 12 | 0 |
| uci_beijing_Nongzhanguan | 13 | 2 |
| uci_beijing_Shunyi | 14 | 1 |
| uci_beijing_Tiantan | 15 | 0 |
| uci_beijing_Wanliu | 9 | 0 |
| uci_beijing_Wanshouxigong | 9 | 3 |
| usp_Airlines | 11 | 0 |
| usp_Electricity | 9 | 2 |
| usp_ForestCoverType | 8 | 0 |
| usp_NOAA | 2 | 0 |
| usp_PokerHand | 15 | 1 |
| usp_Powersupply | 9 | 0 |
| usp_Rialto | 15 | 6 |
| usp_SensorStream | 8 | 0 |

Query seeds do not add independent reversals: the paired loss trajectory of an episode is fixed by the frozen models and the data; seeds only change which labels a policy buys. The unit of independence is the source family, so the intervals above resample families, not episodes or seeds. The onset estimate is the argmin of the cumulative paired loss excess inside the window (not used by any policy).

## Reading
The earlier count reproduces (Insects 2 and USP 9 give the 11 of 228 of P3-03; loose 19). Adding the D4 UCI files (151 eligible episodes, 13 reversals under the main definition, 12 of them in Beijing stations from one city) gives 24 reversal episodes in 379 (6.3%; family-bootstrap interval 2.1% to 17.0%), and 16% when the 11 source families are weighted equally (interval 2.5% to 36%) because Rialto, Electricity and Appliances have high shares in small samples. Under every definition and weighting the point estimate sits below the 26% break-even prevalence of VE5b estimated in P3-03 (T13 recomputes the break-even with the D4 data). A reversal lasts about 850 of the 1000 window events on average and starts about 150 events into the window, so detection inside the window is feasible when it happens; the issue is how rarely it happens. The 12 Beijing stations are not independent, which is why they enter as one family.
