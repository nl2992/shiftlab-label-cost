# D2 Insects results: natural drift, frozen arms (protocol D2_INSECTS_PROTOCOL.md; seeds 9000-9099)

## Summary
On ten Insects streams with natural drift (151 eligible episodes), all eight policies finish within 0.4% of each other in net cost (pooled 1179.6 to 1185.3 per 2,000-event episode), and VE5b is statistically indistinguishable from VE3, VE4, the front reserve, native, ungated and DISCERN-literal (paired intervals all include zero). VE5b is no worse than the front-reserve family (-1.10 [-4.29, +1.08] vs VE3) and spends 110 labels against 87 to 91. Natural reversals are rare in these episodes: 12 of 151 show a rollback by some arm after the first 1,000 events, and VE5b, VE4 and native roll back at 0.013 to 0.018 per episode, against 0 for the front reserve and DISCERN-literal. Stop-at-verdict P7s has the lowest pooled cost (1179.6; +4.51 [-10.06, +22.00] relative to VE5b, not distinguishable). VE5b does not outperform on this family, and the data give no reason to prefer it over the cheaper policies here.

## Limits
The ten files derive from one sensor experiment, so the family count is one and the intervals are descriptive. The frozen incumbent and challenger are weak (error rates 0.2 to 0.86), so net cost is dominated by loss, which compresses every difference between policies. The protocol fixes the training windows without tuning, so how often the challenger turns worse after promotion is a property of this data (12 of 151 episodes) and sets the ceiling on what monitoring can gain.


## Pooled (episode-weighted)

| arm | cost | labels | promoted | rollbacks before event 1000 per episode | late rollbacks/ep (natural reversal detected) |
|---|---|---|---|---|---|
| VE5b | 1184.1 | 109.8 | 0.69 | 0.003 | 0.013 |
| VE3 | 1185.2 | 87.8 | 0.69 | 0.000 | 0.006 |
| VE3b | 1184.7 | 91.1 | 0.69 | 0.000 | 0.013 |
| fr80_q05 | 1185.3 | 87.1 | 0.69 | 0.000 | 0.000 |
| P7s_native | 1180.6 | 113.8 | 0.80 | 0.000 | 0.018 |
| P3b_ungated | 1183.8 | 181.0 | 0.80 | 0.000 | 0.016 |
| P7s_stop | 1179.6 | 68.2 | 0.80 | 0.000 | 0.000 |
| discern_literal | 1181.3 | 85.5 | 0.72 | 0.000 | 0.000 |

## File-equal-weight cost

| file | episodes | VE5b | VE3 | VE3b | fr80_q05 | P7s_native | P3b_ungated | P7s_stop | discern_literal |
|---|---|---|---|---|---|---|---|---|---|
| insects_abrupt_balanced | 18 | 891 | 890 | 891 | 890 | 889 | 891 | 888 | 891 |
| insects_abrupt_imbalanced | 13 | 419 | 419 | 419 | 419 | 422 | 422 | 422 | 422 |
| insects_gradual_balanced | 9 | 1397 | 1397 | 1397 | 1397 | 1395 | 1399 | 1394 | 1396 |
| insects_gradual_imbalanced | 4 | 587 | 587 | 587 | 587 | 590 | 590 | 590 | 588 |
| insects_incremental_abrupt_balanced | 17 | 1156 | 1170 | 1165 | 1171 | 1132 | 1134 | 1142 | 1170 |
| insects_incremental_abrupt_imbalanced | 18 | 1223 | 1221 | 1221 | 1221 | 1216 | 1220 | 1212 | 1201 |
| insects_incremental_balanced | 20 | 1461 | 1460 | 1460 | 1460 | 1473 | 1478 | 1469 | 1459 |
| insects_incremental_imbalanced | 20 | 1504 | 1504 | 1504 | 1504 | 1504 | 1508 | 1503 | 1504 |
| insects_incremental_reoccurring_balanced | 14 | 1416 | 1420 | 1419 | 1420 | 1402 | 1406 | 1400 | 1420 |
| insects_incremental_reoccurring_imbalanced | 18 | 1199 | 1197 | 1197 | 1197 | 1198 | 1202 | 1192 | 1183 |
| **mean over files** | | 1125.4 | 1126.4 | 1126.0 | 1126.5 | 1122.1 | 1125.0 | 1121.2 | 1123.3 |

## Paired VE5b minus reference (negative = VE5b cheaper); episode-level bootstrap 95% CI (descriptive: episodes within a file are dependent, files share one family)

| ref | pooled diff [CI] | file-equal-weight diff | files VE5b cheaper |
|---|---|---|---|
| VE3 | -1.10 [-4.29, +1.08] | -1.07 | 2 / 10 |
| VE3b | -0.61 [-2.59, +0.94] | -0.63 | 2 / 10 |
| fr80_q05 | -1.23 [-4.81, +1.08] | -1.18 | 2 / 10 |
| P7s_native | +3.50 [-10.63, +19.91] | +3.28 | 3 / 10 |
| P3b_ungated | +0.24 [-13.83, +17.76] | +0.32 | 7 / 10 |
| P7s_stop | +4.51 [-10.06, +22.00] | +4.13 | 3 / 10 |
| discern_literal | +2.77 [-2.23, +8.20] | +2.06 | 5 / 10 |

Episodes with a late rollback by at least one arm (natural reversal visible to a policy): 12 of 151 (promoted by at least one arm: 133).

## Where VE5b is not cheapest: files where another arm beats it (file-equal-weight)

- insects_abrupt_balanced: best P7s_stop (888.1) vs VE5b (890.7)
- insects_gradual_balanced: best P7s_stop (1394.1) vs VE5b (1397.3)
- insects_gradual_imbalanced: best fr80_q05 (586.5) vs VE5b (586.6)
- insects_incremental_abrupt_balanced: best P7s_native (1132.4) vs VE5b (1155.8)
- insects_incremental_abrupt_imbalanced: best discern_literal (1201.1) vs VE5b (1223.1)
- insects_incremental_balanced: best discern_literal (1459.3) vs VE5b (1461.2)
- insects_incremental_imbalanced: best P7s_stop (1503.1) vs VE5b (1504.5)
- insects_incremental_reoccurring_balanced: best P7s_stop (1399.8) vs VE5b (1416.3)
- insects_incremental_reoccurring_imbalanced: best discern_literal (1182.8) vs VE5b (1199.4)

Raw rows: results/d2/insects_runs.jsonl.gz.
