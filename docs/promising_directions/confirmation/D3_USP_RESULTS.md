# D3 USP results: natural drift on eight independent datasets (protocol D3_USP_PROTOCOL.md; seeds 10000-10049)

## Summary
On eight real datasets with natural drift (77 eligible episodes, frozen models, file as the unit of inference), VE5b is the most expensive policy: +15.13 [+1.35, +30.69] against VE3, +14.34 [+0.86, +32.57] against VE4, +15.03 against the front reserve, +12.93 against P7s native, +16.03 against stop and +24.22 [+6.16, +45.38] against DISCERN-literal; the interval against ungated includes zero (+10.55 [-1.14, +23.96]). VE5b is cheaper than VE3 on none of the eight files. DISCERN-literal has the lowest mean cost over files (1160.5) and is cheapest on three files; stop-at-verdict is cheapest on four. VE5b's extra cost has two sources: it uses 113 labels against 85 to 91 for the non-monitoring policies, and it makes 0.084 rollbacks before event 1000 per episode (VE3: 0.000, VE4: 0.002, native 0.021, ungated 0.039). Natural reversals are rare: 18 of 77 episodes show a late rollback by some policy. KDDCUP99 failed the 2% disagreement precondition (0.5%) and no policy was run on it.

## Limits
The frozen models are weak (error rates 0.24 to 0.97) and the challenger is promoted in about 56% of eligible episodes, so costs are dominated by loss. Eight files from eight sources give a small cluster count, so the intervals are wide. The windows are spread across each stream by a fixed rule chosen before any loss was computed.


## Mean cost per file

| file | episodes | VE5b | VE3 | VE4 | front reserve | P7s native | ungated | stop | DISCERN-literal |
|---|---|---|---|---|---|---|---|---|---|
| Airlines | 11 | 976 | 976 | 976 | 976 | 960 | 962 | 958 | 979 |
| Electricity | 9 | 751 | 694 | 695 | 693 | 729 | 730 | 728 | 691 |
| ForestCoverType | 8 | 1053 | 1000 | 1002 | 1000 | 1058 | 1068 | 1043 | 975 |
| NOAA | 2 | 531 | 531 | 531 | 531 | 531 | 531 | 531 | 531 |
| PokerHand | 15 | 1071 | 1062 | 1066 | 1062 | 1042 | 1045 | 1038 | 1042 |
| Powersupply | 9 | 1754 | 1753 | 1754 | 1753 | 1749 | 1752 | 1747 | 1754 |
| Rialto | 15 | 1570 | 1569 | 1569 | 1571 | 1528 | 1526 | 1527 | 1542 |
| SensorStream | 8 | 1771 | 1771 | 1771 | 1771 | 1778 | 1778 | 1777 | 1770 |
| **mean over files** | | 1184.7 | 1169.6 | 1170.4 | 1169.7 | 1171.8 | 1174.2 | 1168.7 | 1160.5 |

## Labels, promotion, rollbacks (mean over files)

| arm | labels | promoted | rollbacks before event 1000 per episode | late rollbacks/ep (natural reversal) |
|---|---|---|---|---|
| VE5b | 113.1 | 0.56 | 0.084 | 0.017 |
| VE3 | 91.0 | 0.56 | 0.000 | 0.013 |
| VE4 | 98.7 | 0.56 | 0.002 | 0.032 |
| front reserve | 88.6 | 0.56 | 0.000 | 0.000 |
| P7s native | 131.6 | 0.59 | 0.021 | 0.024 |
| ungated | 165.6 | 0.60 | 0.039 | 0.028 |
| stop | 84.7 | 0.59 | 0.000 | 0.000 |
| DISCERN-literal | 87.8 | 0.59 | 0.000 | 0.000 |

## Paired VE5b minus reference (negative = VE5b cheaper); bootstrap over files

| reference | mean diff [95% CI] | files VE5b cheaper |
|---|---|---|
| VE3 | +15.13 [+1.35, +30.69] | 0 / 8 |
| VE4 | +14.34 [+0.86, +32.57] | 0 / 8 |
| front reserve | +15.03 [+0.88, +33.85] | 1 / 8 |
| P7s native | +12.93 [+1.99, +24.02] | 2 / 8 |
| ungated | +10.55 [-1.14, +23.96] | 2 / 8 |
| stop | +16.03 [+5.68, +26.93] | 1 / 8 |
| DISCERN-literal | +24.22 [+6.16, +45.38] | 2 / 8 |

Episodes with a late rollback by at least one arm (natural reversal): 18 of 77.

## Cheapest arm per file

- Airlines: stop (958.4); VE5b 976.3
- Electricity: DISCERN-literal (690.8); VE5b 751.4
- ForestCoverType: DISCERN-literal (974.7); VE5b 1052.5
- NOAA: stop (531.3); VE5b 531.3
- PokerHand: stop (1037.5); VE5b 1071.4
- Powersupply: stop (1746.9); VE5b 1754.0
- Rialto: ungated (1526.0); VE5b 1569.7
- SensorStream: DISCERN-literal (1770.4); VE5b 1770.9

Raw rows: results/d2/usp_runs.jsonl.gz.
