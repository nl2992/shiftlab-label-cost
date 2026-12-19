# N9 dev results (VE4 = VE3b; even-indexed episodes; seeds 0-49): reversal spliced into the real streams (protocol N9_PREREGISTRATION.md)

Rows: 54800; eligible episodes 137 over 20 streams; seeds as stated in the title; dataset-equal-weight means.

## spliced

| arm | mean cost | mean labels | detection rate | false rollbacks / episode |
|---|---|---|---|---|
| VE3 | 344.5 | 77.6 | 0.187 | 0.000 |
| VE3b | 328.5 | 84.4 | 0.354 | 0.000 |
| fr80_q05 | 359.7 | 72.2 | 0.001 | 0.000 |
| P7s_native | 327.1 | 140.2 | 0.417 | 0.002 |

VE3 minus reference, per-episode paired differences (averaged over seeds), dataset-equal-weight mean with family-clustered bootstrap 95% CI:

| ref | mean diff | 95% CI | datasets VE3 cheaper |
|---|---|---|---|
| VE3b | +15.95 | [+5.99, +56.23] | 4 / 20 |
| fr80_q05 | -15.25 | [-56.47, -3.54] | 14 / 20 |
| P7s_native | +17.37 | [+1.20, +86.26] | 11 / 20 |

## control

| arm | mean cost | mean labels | detection rate | false rollbacks / episode |
|---|---|---|---|---|
| VE3 | 269.0 | 72.5 | 0.000 | 0.008 |
| VE3b | 269.1 | 74.9 | 0.000 | 0.028 |
| fr80_q05 | 269.0 | 71.6 | 0.000 | 0.000 |
| P7s_native | 276.6 | 96.7 | 0.000 | 0.011 |

VE3 minus reference, per-episode paired differences (averaged over seeds), dataset-equal-weight mean with family-clustered bootstrap 95% CI:

| ref | mean diff | 95% CI | datasets VE3 cheaper |
|---|---|---|---|
| VE3b | -0.12 | [-0.68, +0.55] | 12 / 20 |
| fr80_q05 | -0.01 | [-0.27, +0.09] | 1 / 20 |
| P7s_native | -7.56 | [-20.66, +0.76] | 17 / 20 |

## Per-dataset VE3 minus fr80_q05 and VE3 minus P7s_native (spliced), with eligible episodes and detection

| stream | episodes | VE3-fr80 | VE3-native | det VE3 | det fr80 | det native |
|---|---|---|---|---|---|---|
| air_Dingling | 4 | +0.1 | -3.1 | 0.02 | 0.00 | 0.00 |
| air_Dongsi | 4 | -8.1 | +19.8 | 0.33 | 0.00 | 0.48 |
| air_Shunyi | 6 | -0.3 | -12.3 | 0.02 | 0.00 | 0.19 |
| air_Tiantan | 4 | -8.0 | -15.6 | 0.21 | 0.00 | 0.41 |
| air_Wanliu | 4 | -0.0 | -1.9 | 0.03 | 0.00 | 0.17 |
| air_quality_co | 1 | -0.3 | +19.8 | 0.06 | 0.00 | 0.98 |
| bike_hour | 3 | -16.8 | +65.4 | 0.49 | 0.00 | 0.97 |
| elec_MT_002 | 9 | +0.0 | -4.5 | 0.01 | 0.00 | 0.18 |
| elec_MT_009 | 10 | -3.1 | -0.4 | 0.16 | 0.00 | 0.39 |
| elec_MT_010 | 8 | -64.1 | +12.7 | 0.38 | 0.01 | 0.73 |
| elec_MT_011 | 8 | -0.9 | -2.0 | 0.10 | 0.00 | 0.26 |
| elec_MT_014 | 10 | +0.1 | -4.7 | 0.01 | 0.00 | 0.02 |
| elec_MT_022 | 10 | -0.6 | -3.9 | 0.03 | 0.00 | 0.14 |
| elec_MT_027 | 10 | -0.3 | -1.3 | 0.02 | 0.00 | 0.09 |
| elec_MT_041 | 6 | +0.0 | -10.0 | 0.00 | 0.00 | 0.00 |
| elec_MT_043 | 8 | +0.1 | +2.6 | 0.01 | 0.00 | 0.11 |
| metro | 8 | -32.7 | +144.7 | 0.53 | 0.00 | 1.00 |
| openml_ldpa | 15 | -13.2 | +19.5 | 0.32 | 0.01 | 0.49 |
| rialto | 8 | +0.0 | +2.4 | 0.00 | 0.00 | 0.72 |
| spam | 1 | -156.9 | +120.1 | 1.00 | 0.00 | 1.00 |

## Dev decision (pre-stated criterion in N9_PREREGISTRATION.md)
Criterion: VE4 spliced cost below VE3 AND control cost above VE3 by at most 2. Result: spliced 328.5 vs 344.5 (VE4 cheaper by 15.95 [5.99, 56.2], cheaper on 16 of 20 datasets; detection 0.35 vs 0.19), control 269.1 vs 269.0 (+0.1; false rollbacks 0.028 vs 0.008 per episode, still low). **Criterion met; VE4 advances to the single registered confirmation** (odd-indexed episodes, seeds 5000-5099, arms VE3, VE4(=VE3b), fr80_q05, P7s_native, P3b_ungated). VE4 is still 1.4 above P7s native on spliced (328.5 vs 327.1) with 40% fewer labels (84 vs 140), i.e. on this dev half it essentially closes the cost gap to native while using far fewer labels. Dev-only evidence; no claim until confirmation.
