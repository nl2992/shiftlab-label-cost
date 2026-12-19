# N6b results: reversal spliced into the real streams (protocol N6B_PREREGISTRATION.md)

Rows: 310800; eligible episodes 259 over 20 streams; seeds 5000-5099; dataset-equal-weight means.

## spliced

| arm | mean cost | mean labels | detection rate | false rollbacks / episode |
|---|---|---|---|---|
| VE3 | 340.6 | 79.3 | 0.163 | 0.000 |
| fr80_q05 | 353.5 | 74.7 | 0.001 | 0.000 |
| P7s_native | 323.5 | 135.4 | 0.377 | 0.002 |
| P7s_stop | 360.2 | 66.1 | 0.000 | 0.000 |
| P3b_ungated | 316.9 | 167.3 | 0.510 | 0.006 |
| discern_literal | 353.5 | 70.7 | 0.000 | 0.000 |

VE3 minus reference, per-episode paired differences (averaged over seeds), dataset-equal-weight mean with family-clustered bootstrap 95% CI:

| ref | mean diff | 95% CI | datasets VE3 cheaper |
|---|---|---|---|
| fr80_q05 | -12.89 | [-53.58, -2.45] | 17 / 20 |
| P7s_native | +17.12 | [+1.72, +80.23] | 8 / 20 |
| P7s_stop | -19.59 | [-65.27, -6.35] | 16 / 20 |
| P3b_ungated | +23.69 | [+5.27, +100.14] | 6 / 20 |
| discern_literal | -12.93 | [-54.14, -2.72] | 16 / 20 |

## control

| arm | mean cost | mean labels | detection rate | false rollbacks / episode |
|---|---|---|---|---|
| VE3 | 272.8 | 74.3 | 0.000 | 0.004 |
| fr80_q05 | 272.8 | 74.2 | 0.000 | 0.000 |
| P7s_native | 280.4 | 97.0 | 0.000 | 0.008 |
| P7s_stop | 278.5 | 64.2 | 0.000 | 0.000 |
| P3b_ungated | 284.4 | 167.3 | 0.000 | 0.041 |
| discern_literal | 271.8 | 69.7 | 0.000 | 0.000 |

VE3 minus reference, per-episode paired differences (averaged over seeds), dataset-equal-weight mean with family-clustered bootstrap 95% CI:

| ref | mean diff | 95% CI | datasets VE3 cheaper |
|---|---|---|---|
| fr80_q05 | +0.01 | [-0.10, +0.12] | 13 / 20 |
| P7s_native | -7.53 | [-16.35, -2.00] | 17 / 20 |
| P7s_stop | -5.63 | [-13.53, +0.07] | 16 / 20 |
| P3b_ungated | -11.53 | [-22.16, -6.24] | 18 / 20 |
| discern_literal | +1.06 | [+0.05, +4.39] | 7 / 20 |

## Per-dataset VE3 minus fr80_q05 and VE3 minus P7s_native (spliced), with eligible episodes and detection

| stream | episodes | VE3-fr80 | VE3-native | det VE3 | det fr80 | det native |
|---|---|---|---|---|---|---|
| air_Dingling | 10 | +0.2 | +1.9 | 0.04 | 0.00 | 0.05 |
| air_Dongsi | 6 | -5.6 | +11.2 | 0.20 | 0.00 | 0.34 |
| air_Shunyi | 9 | -0.4 | -6.9 | 0.04 | 0.00 | 0.13 |
| air_Tiantan | 8 | -4.0 | -8.1 | 0.10 | 0.00 | 0.23 |
| air_Wanliu | 7 | -0.1 | -4.2 | 0.03 | 0.00 | 0.09 |
| air_quality_co | 2 | -0.4 | +10.5 | 0.03 | 0.00 | 0.91 |
| bike_hour | 6 | -11.8 | +47.4 | 0.39 | 0.00 | 0.81 |
| elec_MT_002 | 17 | -0.1 | -4.0 | 0.02 | 0.00 | 0.14 |
| elec_MT_009 | 19 | -2.7 | +2.2 | 0.13 | 0.00 | 0.32 |
| elec_MT_010 | 17 | -35.9 | +18.2 | 0.32 | 0.00 | 0.59 |
| elec_MT_011 | 16 | -0.5 | -3.7 | 0.07 | 0.00 | 0.21 |
| elec_MT_014 | 18 | -0.7 | +2.3 | 0.04 | 0.00 | 0.06 |
| elec_MT_022 | 19 | -0.4 | -1.6 | 0.02 | 0.00 | 0.14 |
| elec_MT_027 | 17 | -0.0 | +0.1 | 0.04 | 0.00 | 0.13 |
| elec_MT_041 | 9 | +0.0 | -6.9 | 0.00 | 0.00 | 0.00 |
| elec_MT_043 | 16 | +0.0 | +0.6 | 0.01 | 0.00 | 0.13 |
| metro | 16 | -37.0 | +149.4 | 0.55 | 0.00 | 1.00 |
| openml_ldpa | 30 | -9.4 | +12.1 | 0.27 | 0.02 | 0.60 |
| rialto | 16 | -0.0 | -0.4 | 0.00 | 0.00 | 0.62 |
| spam | 1 | -149.1 | +122.4 | 0.96 | 0.01 | 1.00 |

## Reading (honest)
- Real-data check of the monitoring claim: on 259 eligible episodes from all 20 real streams with a genuine column-swap reversal at t=1000, VE3 is cheaper than the front-reserve baseline (-12.9 [-53.6, -2.5], cheaper on 17/20 datasets), than stop-at-verdict (-19.6) and than DISCERN-literal (-12.9). It detects 16% of reversals against 0% for those baselines. This supports the monitoring claim on real data against the cheap certified baselines.
- VE3 is NOT best: P7s native (+17.1 [+1.7, +80.2]) and ungated P3b (+23.7 [+5.3, +100.1]) are cheaper under this reversal because they detect 38% / 51%. A complete swap at t=1000 is a stronger reversal than most synthetic cells, so it favours high-label policies; VE3 under-monitors here.
- Control (no reversal): VE3 equals fr80_q05 (+0.01), is cheaper than native/stop/ungated (-7.5/-5.6/-11.5), 1.06 dearer than DISCERN-literal; false rollbacks 0.004 per episode (versus 0.041 for ungated).
- Next: a pre-registered VE4 (more effort under weakly favourable early evidence) developed on seeds 0-99 and even-indexed episodes only, then confirmed once on odd-indexed episodes, seeds 5000-5099.
Raw rows: runs/n6b.jsonl.gz.
