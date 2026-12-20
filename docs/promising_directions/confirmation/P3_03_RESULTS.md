# P3-03 results: policy-independent natural reversals (prereg P3_03_PREREGISTRATION.md)

## Prevalence (eligible episodes: 228 over 18 files)

| variant | reversal episodes | share |
|---|---|---|
| loose | 19 | 0.083 |
| main | 11 | 0.048 |
| strict | 6 | 0.026 |

Per family (main variant): reversal episodes / eligible episodes

- insects: 2 / 151
- usp_Airlines: 0 / 11
- usp_Electricity: 2 / 9
- usp_ForestCoverType: 0 / 8
- usp_NOAA: 0 / 2
- usp_PokerHand: 1 / 15
- usp_Powersupply: 0 / 9
- usp_Rialto: 6 / 15
- usp_SensorStream: 0 / 8

## Variant loose: 19 reversal and 209 non-reversal episodes

| arm | promoted (rev) | detected (share of runs) | missed (share of runs) | cost - stop (rev) | rollbacks/ep (non-rev, unnecessary) | cost - stop (non-rev) |
|---|---|---|---|---|---|---|
| VE5b | 0.63 | 0.206 | 0.425 | -23.8 | 0.024 | +13.3 |
| VE3 | 0.63 | 0.119 | 0.513 | -2.7 | 0.000 | +6.9 |
| VE4 | 0.63 | 0.247 | 0.385 | -8.7 | 0.003 | +7.5 |
| front reserve | 0.63 | 0.000 | 0.632 | -0.3 | 0.000 | +6.9 |
| P7s native | 0.49 | 0.240 | 0.246 | -10.2 | 0.009 | +2.8 |
| ungated | 0.48 | 0.233 | 0.245 | -9.9 | 0.011 | +6.0 |
| stop | 0.49 | 0.000 | 0.493 | +0.0 | 0.000 | +0.0 |
| DISCERN-literal | 0.63 | 0.000 | 0.632 | -0.5 | 0.000 | -0.4 |

## Variant main: 11 reversal and 217 non-reversal episodes

| arm | promoted (rev) | detected (share of runs) | missed (share of runs) | cost - stop (rev) | rollbacks/ep (non-rev, unnecessary) | cost - stop (non-rev) |
|---|---|---|---|---|---|---|
| VE5b | 0.82 | 0.271 | 0.547 | -35.0 | 0.033 | +12.5 |
| VE3 | 0.82 | 0.200 | 0.618 | -7.1 | 0.001 | +6.8 |
| VE4 | 0.82 | 0.361 | 0.457 | -17.3 | 0.007 | +7.3 |
| front reserve | 0.82 | 0.000 | 0.818 | -2.8 | 0.000 | +6.7 |
| P7s native | 0.61 | 0.311 | 0.304 | -19.9 | 0.016 | +2.8 |
| ungated | 0.60 | 0.303 | 0.295 | -24.9 | 0.022 | +6.1 |
| stop | 0.63 | 0.000 | 0.629 | +0.0 | 0.000 | +0.0 |
| DISCERN-literal | 0.82 | 0.000 | 0.818 | -4.0 | 0.000 | -0.3 |

## Variant strict: 6 reversal and 222 non-reversal episodes

| arm | promoted (rev) | detected (share of runs) | missed (share of runs) | cost - stop (rev) | rollbacks/ep (non-rev, unnecessary) | cost - stop (non-rev) |
|---|---|---|---|---|---|---|
| VE5b | 1.00 | 0.497 | 0.503 | -50.9 | 0.032 | +11.8 |
| VE3 | 1.00 | 0.353 | 0.647 | +2.5 | 0.001 | +6.2 |
| VE4 | 1.00 | 0.615 | 0.385 | -16.9 | 0.008 | +6.7 |
| front reserve | 1.00 | 0.000 | 1.000 | +10.9 | 0.000 | +6.1 |
| P7s native | 0.74 | 0.547 | 0.197 | -36.6 | 0.017 | +2.7 |
| ungated | 0.72 | 0.508 | 0.212 | -46.9 | 0.023 | +6.0 |
| stop | 0.74 | 0.000 | 0.743 | +0.0 | 0.000 | +0.0 |
| DISCERN-literal | 1.00 | 0.000 | 1.000 | +9.4 | 0.000 | -0.7 |

Offline avoidable-loss ceiling (main variant): mean excess loss of the challenger in events [1000, 2000) over reversal episodes = 100.3 events (loss units; cost per label 0.05, switch 5.0).

## Reading
Natural reversals are rare in these streams: 11 of 228 eligible episodes (4.8%) under the main definition, 6 under the strict one and 19 under the loose one, concentrated in Rialto (6 of 15) and Electricity (2 of 9); eight of the eighteen files have none. Where a reversal exists, monitoring pays: VE5b saves 35.0 against stop-at-verdict (VE4 17.3, native 19.9, ungated 24.9). Where it does not, every monitoring policy costs extra (VE5b +12.5, VE4 +7.3, ungated +6.1, native +2.8). The break-even reversal prevalence implied by these gains and costs is pi* = extra / (gain + extra): about 0.26 for VE5b, 0.30 for VE4, 0.20 for ungated and 0.12 for native, against an observed prevalence of 0.048. VE5b's gain per reversal is the largest of the monitoring policies and its price per stable episode is also the largest. Detection per run is modest for every policy (0.20 to 0.36), so the earlier statement that low detection power could mask low prevalence is answered by this ground truth: prevalence is low independently of any policy.

