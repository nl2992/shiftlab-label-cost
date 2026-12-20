# P2-40 real-stream check of the frozen VE5b: reversal spliced into the real streams, odd-indexed episodes, new seeds 6000-6099 (VE4 = VE3b)

Rows: 146400; eligible episodes 122 over 19 streams; seeds as stated in the title; dataset-equal-weight means.

## spliced

| arm | mean cost | mean labels | detection rate | false rollbacks / episode |
|---|---|---|---|---|
| VE5b | 300.9 | 101.6 | 0.347 | 0.012 |
| VE3 | 324.4 | 81.2 | 0.096 | 0.000 |
| VE3b | 316.0 | 88.3 | 0.235 | 0.001 |
| fr80_q05 | 328.7 | 77.6 | 0.000 | 0.000 |
| P7s_native | 314.2 | 127.2 | 0.299 | 0.001 |
| P3b_ungated | 310.8 | 156.8 | 0.446 | 0.011 |

VE5b minus reference, per-episode paired differences (averaged over seeds), dataset-equal-weight mean with family-clustered bootstrap 95% CI:

| ref | mean diff | 95% CI | datasets VE5b cheaper |
|---|---|---|---|
| VE3 | -23.52 | [-96.59, -5.16] | 13 / 19 |
| VE3b | -15.11 | [-64.68, -3.80] | 14 / 19 |
| fr80_q05 | -27.79 | [-116.29, -6.27] | 13 / 19 |
| P7s_native | -13.33 | [-44.00, -5.02] | 16 / 19 |
| P3b_ungated | -9.96 | [-31.79, -3.84] | 15 / 19 |

## control

| arm | mean cost | mean labels | detection rate | false rollbacks / episode |
|---|---|---|---|---|
| VE5b | 278.5 | 92.3 | 0.000 | 0.015 |
| VE3 | 277.6 | 77.5 | 0.000 | 0.000 |
| VE3b | 277.7 | 79.7 | 0.000 | 0.003 |
| fr80_q05 | 277.6 | 77.2 | 0.000 | 0.000 |
| P7s_native | 284.6 | 99.5 | 0.000 | 0.003 |
| P3b_ungated | 287.9 | 156.8 | 0.000 | 0.022 |

VE5b minus reference, per-episode paired differences (averaged over seeds), dataset-equal-weight mean with family-clustered bootstrap 95% CI:

| ref | mean diff | 95% CI | datasets VE5b cheaper |
|---|---|---|---|
| VE3 | +0.87 | [+0.46, +1.72] | 0 / 19 |
| VE3b | +0.73 | [+0.40, +1.53] | 1 / 19 |
| fr80_q05 | +0.89 | [+0.48, +1.77] | 0 / 19 |
| P7s_native | -6.12 | [-14.19, +0.23] | 16 / 19 |
| P3b_ungated | -9.44 | [-19.11, -3.61] | 18 / 19 |

## Per-dataset VE5b minus VE3b (VE4) and VE5b minus P7s_native (spliced)

| stream | episodes | VE5b-VE4 | VE5b-native | det VE5b | det VE4 | det native |
|---|---|---|---|---|---|---|
| air_Dingling | 6 | -0.0 | +5.9 | 0.35 | 0.18 | 0.10 |
| air_Dongsi | 2 | +2.3 | -3.6 | 0.00 | 0.00 | 0.03 |
| air_Shunyi | 3 | +0.3 | +3.9 | 0.11 | 0.17 | 0.07 |
| air_Tiantan | 4 | +0.3 | -3.4 | 0.12 | 0.02 | 0.05 |
| air_Wanliu | 3 | +8.1 | +3.5 | 0.04 | 0.02 | 0.00 |
| air_quality_co | 1 | -16.6 | -16.1 | 0.80 | 0.27 | 0.87 |
| bike_hour | 3 | -31.1 | -32.0 | 0.66 | 0.64 | 0.65 |
| elec_MT_002 | 8 | -0.5 | -4.3 | 0.18 | 0.11 | 0.12 |
| elec_MT_009 | 9 | -11.3 | -13.2 | 0.36 | 0.28 | 0.27 |
| elec_MT_010 | 9 | -38.7 | -46.0 | 0.46 | 0.42 | 0.49 |
| elec_MT_011 | 8 | -4.5 | -11.3 | 0.12 | 0.09 | 0.13 |
| elec_MT_014 | 8 | -8.9 | -1.4 | 0.33 | 0.26 | 0.12 |
| elec_MT_022 | 9 | -3.9 | -3.2 | 0.27 | 0.06 | 0.15 |
| elec_MT_027 | 7 | -2.1 | -0.8 | 0.32 | 0.23 | 0.22 |
| elec_MT_041 | 3 | +0.0 | -0.9 | 0.00 | 0.00 | 0.00 |
| elec_MT_043 | 8 | -1.0 | -2.3 | 0.21 | 0.09 | 0.14 |
| metro | 8 | -129.0 | -58.1 | 1.00 | 0.98 | 1.00 |
| openml_ldpa | 15 | -42.3 | -56.2 | 0.59 | 0.46 | 0.71 |
| rialto | 8 | -8.2 | -13.6 | 0.69 | 0.19 | 0.55 |

## Reading (honest)
- Spliced real streams (122 odd-indexed episodes, 19 streams, new seeds 6000-6099, VE5b frozen before): VE5b is cheapest of the six policies (300.9) and detects 0.35 of reversals at 102 labels, against VE4 316.0 / 0.235 / 88 labels, native 314.2 / 0.30 / 127 labels, ungated 310.8 / 0.45 / 157 labels. Family-clustered paired differences are negative against every reference (VE3 -23.5, VE4 -15.1, front reserve -27.8, native -13.3, ungated -10.0), cheaper on 13-16 of 19 datasets; the intervals are wide (dataset-heterogeneous: metro alone contributes -129 vs VE4).
- Control (no splice): VE5b costs +0.7 to +0.9 more than VE3/VE4/front reserve (CI above zero; 0 of 19 datasets cheaper than the front reserve), spends 92 labels vs 77-80, and raises 0.015 false rollbacks per episode (VE4 0.003, VE3 0); that is under the 0.05 descriptive target but is not zero, in contrast with 0 false rollbacks in 5,000 exactly-null synthetic worlds. Ungated is worse (0.022). On controls VE5b is cheaper than native (-6.1, interval touches zero) and ungated (-9.4).
- Caveats: the reversal is a synthetic full column swap on real streams; eligible episodes only; VE5b was selected on synthetic dev worlds (VE5 failed first), so real streams here are a genuine out-of-sample check of the frozen policy; some false rollbacks on real controls mean the e-process validity assumption (Thm 1: i.i.d.-like pre-onset disagreement outcomes) is only approximately met on real streams.
Raw rows: runs/n40_real.jsonl.gz.
