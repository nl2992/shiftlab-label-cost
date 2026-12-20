# N9 results (VE4 = VE3b): reversal spliced into the real streams (protocol N9_PREREGISTRATION.md)

Rows: 122000; eligible episodes 122 over 19 streams; seeds as stated in the title; dataset-equal-weight means.

## spliced

| arm | mean cost | mean labels | detection rate | false rollbacks / episode |
|---|---|---|---|---|
| VE3 | 324.6 | 81.3 | 0.094 | 0.000 |
| VE3b | 315.6 | 89.0 | 0.242 | 0.002 |
| fr80_q05 | 328.7 | 78.1 | 0.000 | 0.000 |
| P7s_native | 314.3 | 126.4 | 0.292 | 0.002 |
| P3b_ungated | 310.9 | 156.8 | 0.448 | 0.010 |

VE3 minus reference, per-episode paired differences (averaged over seeds), dataset-equal-weight mean with family-clustered bootstrap 95% CI:

| ref | mean diff | 95% CI | datasets VE3 cheaper |
|---|---|---|---|
| VE3b | +8.99 | [+1.67, +38.39] | 5 / 19 |
| fr80_q05 | -4.08 | [-19.00, -0.47] | 11 / 19 |
| P7s_native | +10.28 | [-1.58, +54.94] | 8 / 19 |
| P3b_ungated | +13.68 | [-0.43, +70.64] | 7 / 19 |

## control

| arm | mean cost | mean labels | detection rate | false rollbacks / episode |
|---|---|---|---|---|
| VE3 | 277.6 | 77.7 | 0.000 | 0.000 |
| VE3b | 277.8 | 80.0 | 0.000 | 0.004 |
| fr80_q05 | 277.6 | 77.7 | 0.000 | 0.000 |
| P7s_native | 284.4 | 99.1 | 0.000 | 0.004 |
| P3b_ungated | 287.7 | 156.8 | 0.000 | 0.020 |

VE3 minus reference, per-episode paired differences (averaged over seeds), dataset-equal-weight mean with family-clustered bootstrap 95% CI:

| ref | mean diff | 95% CI | datasets VE3 cheaper |
|---|---|---|---|
| VE3b | -0.16 | [-0.35, -0.05] | 17 / 19 |
| fr80_q05 | +0.00 | [-0.03, +0.02] | 11 / 19 |
| P7s_native | -6.82 | [-14.90, -0.13] | 16 / 19 |
| P3b_ungated | -10.12 | [-20.30, -4.12] | 18 / 19 |

## Per-dataset VE3 minus fr80_q05 and VE3 minus P7s_native (spliced), with eligible episodes and detection

| stream | episodes | VE3-fr80 | VE3-native | det VE3 | det fr80 | det native |
|---|---|---|---|---|---|---|
| air_Dingling | 6 | +0.3 | +5.1 | 0.06 | 0.00 | 0.09 |
| air_Dongsi | 2 | -0.0 | -4.4 | 0.00 | 0.00 | 0.03 |
| air_Shunyi | 3 | +0.3 | +3.5 | 0.03 | 0.00 | 0.07 |
| air_Tiantan | 4 | +0.0 | -3.9 | 0.00 | 0.00 | 0.04 |
| air_Wanliu | 3 | +0.0 | -7.9 | 0.00 | 0.00 | 0.00 |
| air_quality_co | 1 | -0.0 | +1.8 | 0.00 | 0.00 | 0.82 |
| bike_hour | 3 | -8.4 | +23.5 | 0.32 | 0.00 | 0.63 |
| elec_MT_002 | 8 | -0.1 | -3.6 | 0.03 | 0.00 | 0.11 |
| elec_MT_009 | 9 | -2.5 | +6.4 | 0.11 | 0.00 | 0.26 |
| elec_MT_010 | 9 | -15.9 | +19.4 | 0.27 | 0.00 | 0.48 |
| elec_MT_011 | 8 | +0.1 | -5.2 | 0.02 | 0.00 | 0.14 |
| elec_MT_014 | 8 | -1.6 | +10.9 | 0.07 | 0.00 | 0.12 |
| elec_MT_022 | 9 | -0.0 | +1.2 | 0.00 | 0.00 | 0.15 |
| elec_MT_027 | 7 | +0.0 | +2.0 | 0.04 | 0.00 | 0.21 |
| elec_MT_041 | 3 | +0.0 | -0.9 | 0.00 | 0.00 | 0.00 |
| elec_MT_043 | 8 | +0.0 | -1.0 | 0.01 | 0.00 | 0.15 |
| metro | 8 | -43.5 | +149.9 | 0.58 | 0.00 | 1.00 |
| openml_ldpa | 15 | -6.1 | +2.2 | 0.23 | 0.00 | 0.70 |
| rialto | 8 | -0.1 | -3.7 | 0.01 | 0.00 | 0.55 |

## Reading (honest)
- VE4 (=VE3b) replicates its dev result on the held-out odd-indexed episodes (122 episodes, 19 streams, seeds 5000-5099): spliced cost 315.6 vs VE3 324.6 (VE3 minus VE4 = +8.99 [+1.67, +38.39], VE4 cheaper on 14 of 19 datasets), detection 0.24 vs 0.09, with 89 vs 81 labels. VE4 is within 1.3 units of P7s native (314.3) using 89 labels against 126, and 4.7 above ungated P3b (310.9, 157 labels, detection 0.45); it beats the front reserve by 13.1.
- No-reversal control: VE4 277.8 vs VE3 277.6 (+0.16 [+0.05, +0.35], below the 2-unit allowance); false rollbacks 0.004 per episode vs 0 for VE3 (P7s native 0.004, ungated 0.020).
- Caveats: (i) odd-indexed episodes with seeds 5000-5099 were also part of the N6b all-episode run for VE3 and the references, so this is a confirmation of VE4's dev result and not a fresh test; (ii) the eligible-episode count is 122 over 19 streams (one stream has no eligible odd-indexed episode); (iii) the real splice is a complete column swap, a stronger reversal than most synthetic cells, so it favours high-monitoring policies; (iv) VE4 equals the synthetic dev variant VE3b which failed its slab-B check, so its synthetic behaviour is checked next on the validation block (addendum below, registered before running).
Raw rows: runs/n9_confirm.jsonl.gz.
