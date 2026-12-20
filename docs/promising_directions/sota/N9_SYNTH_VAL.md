# N9 synthetic check of VE4 (=VE3b) on the validation block (worlds 101000-101499, 500 paired worlds)

Registered in the N9_PREREGISTRATION.md addendum. Raw: runs/n9_synth_val.jsonl joined with n8_val_primary.jsonl (VE3) and n5_val_primary.jsonl (references).

| arm | center | onset=500 | adv=0.4 | regime=stable | regime=no_benefit | det center/onset/adv0.4 | labels adv0.4 / stable | mean3 cost | stable false rb |
|---|---|---|---|---|---|---|---|---|---|
| VE4 (VE3b) | 275.6 | 298.2 | 276.0 | 217.7 | 236.5 | 0.15 / 0.24 / 0.63 | 139.7 / 102.0 | 283.26 | 0.000 |
| VE3 | 272.7 | 298.8 | 282.4 | 217.3 | 236.5 | 0.07 / 0.12 / 0.41 | 121.0 / 98.3 | 284.64 | 0.000 |
| fr80_q05 | 271.2 | 297.2 | 288.9 | 217.2 | 236.5 | 0.00 / 0.00 / 0.00 | 96.9 / 96.9 | 285.76 | 0.000 |
| P3b_ungated | 295.4 | 286.1 | 286.6 | 234.0 | 244.7 | 0.20 / 0.22 / 0.73 | 199.8 / 199.8 | 289.37 | 0.000 |
| P7s_native | 292.8 | 288.9 | 292.2 | 223.9 | 244.5 | 0.14 / 0.16 / 0.68 | 192.2 / 118.7 | 291.30 | 0.000 |
| P7s_stop | 284.3 | 284.0 | 302.8 | 219.9 | 244.5 | 0.00 / 0.00 / 0.00 | 66.6 / 59.9 | 290.38 | 0.000 |

Paired cost difference VE4 - ref [95% CI]:

| ref | center | onset=500 | adv=0.4 | regime=stable | regime=no_benefit | mean3 |
|---|---|---|---|---|---|---|
| VE3 | +2.8 [+2.2,+3.5] | -0.6 [-2.1,+1.0] | -6.4 [-8.5,-4.4] | +0.4 [+0.3,+0.5] | +0.0 [+0.0,+0.0] | -1.39 [-2.39,-0.38] |
| fr80_q05 | +4.4 [+3.8,+5.0] | +1.1 [-0.3,+2.4] | -12.9 [-14.7,-11.1] | +0.5 [+0.4,+0.6] | +0.0 [+0.0,+0.0] | -2.50 [-3.41,-1.59] |
| P7s_native | -17.2 [-19.3,-15.2] | +9.3 [+5.7,+12.9] | -16.2 [-19.4,-13.0] | -6.2 [-11.6,-0.8] | -8.0 [-8.2,-7.8] | -8.05 [-10.04,-6.05] |
| P3b_ungated | -19.8 [-22.1,-17.6] | +12.1 [+8.5,+15.7] | -10.7 [-14.1,-7.2] | -16.3 [-21.6,-10.9] | -8.2 [-8.4,-8.0] | -6.12 [-8.24,-4.00] |
| P7s_stop | -8.7 [-10.9,-6.6] | +14.2 [+11.1,+17.3] | -26.8 [-30.2,-23.5] | -2.2 [-7.6,+3.1] | -8.1 [-8.3,-7.9] | -7.13 [-9.22,-5.04] |

Violations: 0. Criterion for 'detection-oriented operating point' (stable labels <= 125, false rollbacks <= 0.05): labels 102.0, false rb 0.000 -> MET.

## Reading (honest)
- On the synthetic validation block VE4 (=VE3b) is better than VE3 where it matters: mean cost over the three reversal cells 283.26 vs 284.64 (-1.39 [-2.39,-0.38]), strong cell -6.4 [-8.5,-4.4] with detection 0.63 vs 0.41, onset=500 -0.6 (n.s.), but +2.8 [+2.2,+3.5] at the weak centre cell, +0.4 in the stable world (102 vs 98 labels). It beats the front reserve by 2.5 [1.6, 3.4] on average and by 12.9 at the strong cell, and ungated/native/stop by 6-8 on average. Stable false rollbacks 0.000; budget violations 0.
- The earlier dev slab-B check (VE3b mean3 284.3 vs VE3 282.8, 1.4 SE worse) did not replicate on 500 validation worlds; the dev slabs (100 worlds each) were noisy, and the slab-B rule that excluded VE3b was applied correctly but its verdict was not borne out by the larger validation sample. This is reported as is; VE4 is nevertheless a variant selected on real dev data (N9) and cannot be called untouched by tuning, so it needs a fresh synthetic final block (P2-47) before any claim.
- Operating-point statement (criterion MET: stable labels 102 <= 125, false rollbacks 0.000): VE4 is the detection-oriented operating point (0.63 detection at the strong cell, 140 labels) between VE3 (0.41, 121) and P7s native / ungated (0.68-0.73, 192-200).
Raw: runs/n9_synth_val.jsonl.
