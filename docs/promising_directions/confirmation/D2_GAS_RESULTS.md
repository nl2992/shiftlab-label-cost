# D2 result: Gas Sensor Array Drift (fresh real family; 4 episodes, 100 paired seeds, results/d2/gas_sensor_runs.jsonl)

Protocol D2_GAS_PROTOCOL.md (fixed before losses). Stream: incumbent trained on rows 0-999, challenger on rows 0-3999, error 0.570 vs 0.354 on the evaluation rows; disagreement rate 0.229. Arms and settings as in the final synthetic run (B=200, c_q=0.05, c_s=5, delay 24).

| arm | mean net cost (4 episodes) | labels (ep0..ep3) | promoted | rollbacks |
|---|---|---|---|---|
| DISCERN-literal | 746.9 | 41, 31, 18, 41 | 1.00 | 0 |
| VE3 | 748.0 | 72, 52, 46, 46 | 1.00 | 0 |
| fr80_q05 | 748.0 | 73, 53, 47, 46 | 1.00 | 0 |
| P7s stop | 753.9 | 30, 36, 17, 36 | 1.00 | 0 |
| P7s native | 755.6 | 69, 70, 53, 62 | 1.00 | ~0 |
| P3b ungated | 762.8 | 180, 199, 197, 118 | 1.00 | 0.06 |

Paired differences VE3 minus reference (seed-level, descriptive; one family so intervals are not family-clustered): vs fr80_q05 -0.04 [-0.09,+0.01]; vs P3b -14.8 [-15.4,-14.2]; vs P7s native -7.6 [-7.9,-7.4]; vs P7s stop -6.0 [-6.3,-5.7]; vs DISCERN-literal +1.06 [+1.03,+1.10].

Reading. The challenger is better throughout, so there is no reversal to find: monitoring has nothing to detect, VE3 behaves like fr80_q05 (identical cost), and the cheapest policy is DISCERN-literal (promote and stop asking) by about 1 unit (0.14%). VE3 does not hurt and saves 5-8 units against P7s variants; it provides no benefit from monitoring on this stream. This is one family with 4 episodes; it says nothing about reversal. Reversal-prone real streams are required to test the monitoring claim.
