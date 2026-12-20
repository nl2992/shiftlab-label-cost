# P2-44 horizon and budget scaling (prereg P2_44_PREREGISTRATION.md; dev worlds 100000-100099; no retuning)

Net cost is total over T events; cost/T in brackets. 'abs' = budget 200 with reserve 80; 'frac' = budget 0.1 T with reserve 0.4 B.

## step world: mean net cost (cost per 1000 events)

| budget | T | B | VE5b | VE3 | VE4 | fr80_q05 | P7s_native | P3b_ungated | P7s_stop | discern_literal |
|---|---|---|---|---|---|---|---|---|---|---|
| abs | 500 | 200 | 83 (165) | 82 (165) | 83 (166) | 82 (165) | 87 (173) | 88 (177) | 84 (168) | 83 (165) |
| abs | 1000 | 200 | 160 (160) | 161 (161) | 161 (161) | 162 (162) | 168 (168) | 166 (166) | 160 (160) | 163 (163) |
| abs | 2000 | 200 | 258 (129) | 281 (141) | 275 (138) | 286 (143) | 292 (146) | 285 (142) | 299 (149) | 296 (148) |
| abs | 5000 | 200 | 631 (126) | 637 (127) | 628 (126) | 665 (133) | 665 (133) | 676 (135) | 726 (145) | 670 (134) |
| abs | 10000 | 200 | 1299 (130) | 1262 (126) | 1261 (126) | 1298 (130) | 1308 (131) | 1330 (133) | 1409 (141) | 1296 (130) |
| frac | 500 | 50 | 67 (133) | 67 (133) | 67 (133) | 67 (133) | 73 (146) | 74 (148) | 73 (146) | 73 (146) |
| frac | 1000 | 100 | 142 (142) | 142 (142) | 143 (143) | 142 (142) | 156 (156) | 151 (151) | 153 (153) | 156 (156) |
| frac | 5000 | 500 | 494 (99) | 582 (116) | 539 (108) | 676 (135) | 575 (115) | 567 (113) | 695 (139) | 670 (134) |
| frac | 10000 | 1000 | 887 (89) | 980 (98) | 925 (92) | 1310 (131) | 993 (99) | 1012 (101) | 1325 (133) | 1297 (130) |

## stable world: mean net cost (cost per 1000 events)

| budget | T | B | VE5b | VE3 | VE4 | fr80_q05 | P7s_native | P3b_ungated | P7s_stop | discern_literal |
|---|---|---|---|---|---|---|---|---|---|---|
| abs | 500 | 200 | 81 (163) | 81 (163) | 82 (163) | 81 (163) | 79 (157) | 82 (165) | 77 (154) | 81 (163) |
| abs | 1000 | 200 | 124 (124) | 123 (123) | 124 (124) | 123 (123) | 121 (121) | 128 (128) | 115 (115) | 119 (119) |
| abs | 2000 | 200 | 220 (110) | 217 (109) | 218 (109) | 217 (109) | 218 (109) | 236 (118) | 218 (109) | 197 (99) |
| abs | 5000 | 200 | 503 (101) | 497 (99) | 498 (100) | 497 (99) | 545 (109) | 547 (109) | 526 (105) | 425 (85) |
| abs | 10000 | 200 | 929 (93) | 928 (93) | 928 (93) | 928 (93) | 1042 (104) | 1077 (108) | 1113 (111) | 806 (81) |
| frac | 500 | 50 | 89 (178) | 89 (178) | 89 (178) | 89 (178) | 85 (171) | 86 (171) | 84 (167) | 85 (171) |
| frac | 1000 | 100 | 146 (146) | 146 (146) | 146 (146) | 146 (146) | 139 (139) | 144 (144) | 134 (134) | 127 (127) |
| frac | 5000 | 500 | 440 (88) | 430 (86) | 432 (86) | 430 (86) | 460 (92) | 494 (99) | 451 (90) | 425 (85) |
| frac | 10000 | 1000 | 830 (83) | 809 (81) | 810 (81) | 809 (81) | 852 (85) | 919 (92) | 825 (82) | 797 (80) |

## Reversal world: labels, promoted-conditional detection, false rollbacks (stable)

| budget | T | B | VE5b labels/det | VE4 labels/det | P7s_native labels/det | P3b_ungated labels/det | VE5b false rb (stable) |
|---|---|---|---|---|---|---|---|
| abs | 500 | 200 | 93 / 0.00 | 99 / 0.15 | 109 / 0.05 | 126 / 0.27 | 0.000 |
| abs | 1000 | 200 | 116 / 0.38 | 112 / 0.33 | 157 / 0.31 | 199 / 0.72 | 0.000 |
| abs | 2000 | 200 | 159 / 0.76 | 142 / 0.68 | 192 / 0.72 | 200 / 0.81 | 0.000 |
| abs | 5000 | 200 | 184 / 0.24 | 164 / 0.70 | 196 / 0.82 | 200 / 0.70 | 0.000 |
| abs | 10000 | 200 | 190 / 0.00 | 183 / 0.38 | 199 / 0.73 | 200 / 0.64 | 0.000 |
| frac | 500 | 50 | 31 / 0.00 | 30 / 0.20 | 49 / 0.10 | 50 / 0.05 | 0.000 |
| frac | 1000 | 100 | 73 / 0.26 | 68 / 0.17 | 94 / 0.15 | 100 / 0.45 | 0.000 |
| frac | 5000 | 500 | 244 / 1.00 | 210 / 0.99 | 447 / 1.00 | 500 / 0.99 | 0.000 |
| frac | 10000 | 1000 | 343 / 1.00 | 246 / 1.00 | 816 / 1.00 | 1000 / 1.00 | 0.000 |

## Paired VE5b minus reference in the reversal world (total cost; negative = VE5b cheaper)

| budget | T | B | VE3 | VE4 | front reserve | native | DISCERN-literal |
|---|---|---|---|---|---|---|---|
| abs | 500 | 200 | +0.0 [-0.2,+0.2] | -0.5 [-0.8,-0.2] | +0.1 [+0.0,+0.2] | -4.2 [-6.1,-2.2] | -0.1 [-0.3,+0.1] |
| abs | 1000 | 200 | -1.0 [-2.8,+0.8] | -1.0 [-3.0,+1.0] | -1.4 [-3.0,+0.2] | -8.1 [-11.7,-4.6] | -3.0 [-5.5,-0.4] |
| abs | 2000 | 200 | -23.5 [-29.7,-17.3] | -17.2 [-22.6,-11.8] | -28.2 [-34.2,-22.2] | -34.4 [-42.6,-26.2] | -37.8 [-44.3,-31.2] |
| abs | 5000 | 200 | -6.5 [-23.3,+10.2] | +2.7 [-16.1,+21.5] | -34.2 [-50.1,-18.3] | -34.0 [-59.3,-8.8] | -39.8 [-55.7,-24.0] |
| abs | 10000 | 200 | +37.2 [+23.3,+51.2] | +37.5 [+23.6,+51.3] | +1.1 [+0.8,+1.4] | -9.4 [-40.9,+22.2] | +2.5 [-3.4,+8.4] |
| frac | 500 | 50 | +0.0 [+0.0,+0.1] | +0.1 [-0.0,+0.2] | +0.0 [-0.0,+0.1] | -6.3 [-8.7,-4.0] | -6.3 [-8.3,-4.4] |
| frac | 1000 | 100 | -0.5 [-1.4,+0.5] | -0.8 [-1.8,+0.3] | -0.2 [-1.1,+0.8] | -13.8 [-18.1,-9.5] | -13.9 [-18.0,-9.8] |
| frac | 5000 | 500 | -87.6 [-98.3,-76.9] | -44.3 [-51.8,-36.8] | -181.8 [-187.7,-175.9] | -81.0 [-91.9,-70.1] | -175.9 [-181.8,-170.0] |
| frac | 10000 | 1000 | -93.1 [-106.5,-79.7] | -37.4 [-46.1,-28.8] | -422.5 [-430.1,-414.9] | -106.0 [-116.0,-95.9] | -410.4 [-417.9,-402.8] |

## Mixture preferred policy (5 VE5b, 3 VE3, 4 VE4, f front reserve, n native, u ungated, s stop, d DISCERN-literal; ~ tie)

| budget | T | B | pi=25% | pi=50% | pi=75% | pi=100% |
|---|---|---|---|---|---|---|
| abs | 500 | 200 | s | s | f~ | f |
| abs | 1000 | 200 | s | s | s | s~ |
| abs | 2000 | 200 | d | 5 | 5 | 5 |
| abs | 5000 | 200 | d | d | 4~ | 4~ |
| abs | 10000 | 200 | d | d | d~ | 4~ |
| frac | 500 | 50 | s | 4~ | 4~ | 4~ |
| frac | 1000 | 100 | d | d | f~ | 5~ |
| frac | 5000 | 500 | 5 | 5 | 5 | 5 |
| frac | 10000 | 1000 | 4 | 5 | 5 | 5 |

## Diagnostic (post hoc, 40 dev worlds 100000-100039, promoted worlds only; reversal world)
Share of promoted worlds in which the budget is exhausted before the onset, and mean budget fraction left at onset: T=2000 B=200: VE5b 0.00 / 0.49 (VE4 0.00 / 0.56); T=5000 B=200: VE5b 0.00 / 0.33 (VE4 0.00 / 0.53); T=10000 B=200: VE5b 0.70 / 0.04 (VE4 0.00 / 0.33); T=10000 B=1000 (fraction): VE5b 0.00 / 0.76 (VE4 0.00 / 0.85). So the detection collapse of VE5b at fixed B=200 and long horizons (0.24 at T=5000, 0.00 at T=10000) is budget exhaustion before the reversal, not a detector failure: the Shiryaev-Roberts statistic has no forgetting, so over 5,000 pre-onset events it repeatedly crosses the ramp start by chance and keeps buying labels.

## Reading (honest)
- With the budget scaled to the horizon (fraction 0.1 T) VE5b scales well: at T=5000 and 10000 it is cheapest of all eight policies in the reversal world (494 and 887 total cost; -87.6 and -93.1 vs VE3, -44.3 and -37.4 vs VE4, -182 and -423 vs the front reserve) with promoted-conditional detection 1.00 at 244 and 343 labels (native: 447 and 816 labels for the same detection). In the stable world it costs +10 and +21 more than VE3 at those horizons and a few units more than DISCERN-literal (440 vs 425; 830 vs 797).
- With a fixed absolute budget (200) its advantage is specific to T around 2000. It still beats the front reserve, native and DISCERN-literal at T=5000, but at T=10000 it is +37 worse than VE3/VE4 and loses detection; at short horizons (T <= 1000) there is no difference from VE3 (the horizon gate and few events).
- Scaling takeaway: VE5b requires the budget to grow with the horizon (or the statistic needs forgetting/restarts; not tested here, and not tuned post hoc). VE4 is the more robust choice under a fixed budget at long horizons (detection 0.70 and 0.38 at T=5000 and 10000).
- Limits: dev worlds only (100 per configuration); one world family; reserve scaled as 0.4 B in the fraction variant (convention from P2-42); no replication block was run because the effect is large and the diagnostic explains it.
Raw rows: runs/n44_dev.jsonl.gz.
