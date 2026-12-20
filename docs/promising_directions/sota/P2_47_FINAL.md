# P2-47 final block (fresh worlds 113000-113499; scenarios 113000-113299; real seeds 7000-7099), frozen VE5b, each run once

## Result
VE5b has the lowest mean net cost over the three reversal cells of the fresh synthetic block (277.1, against 284.7 for VE3, 284.5 for VE4 and 286.0 for the front reserve), detects 78% of promoted strong reversals at 160 labels, and is the cheapest of six policies on the spliced real streams (300.8, against 316.1 for VE4 and 311.0 for ungated monitoring). All five preregistered claims held.

## Preregistered claims
| # | Claim | Outcome | Numbers |
|---|---|---|---|
| i | mean3 of VE5b below VE3, VE4 and the front reserve, interval excluding zero | held | -7.60 [-8.77,-6.44] vs VE3; -7.43 [-8.63,-6.24] vs VE4; -8.92 [-10.09,-7.75] vs the front reserve |
| ii | adv=0.4 detection of VE5b above VE4 | held | 0.78 vs 0.72 (160.5 vs 142.6 labels); cost 260.0 vs 276.7 |
| iii | stable-world labels at most 130, false rollbacks 0 | held | 124.8 labels; 0 false rollbacks; 0 budget violations in 20,000 rows |
| iv | late, repeated and recovering reversals remain unfavourable | held (reproduced) | vs VE3: late +1.63, repeated +6.05, recovery +24.64; DISCERN-literal is preferred at every reversal probability in those three scenarios |
| v | real spliced cost of VE5b below VE4, native and ungated; control false rollbacks below 0.05 per episode | held | spliced 300.8 vs 316.1, 314.4, 311.0; control false rollbacks 0.012 per episode |

## Real streams: reading
Family-clustered paired differences are negative against every reference (VE3 -23.96, VE4 -15.26, front reserve -27.85, native -13.54, ungated -10.21), with VE5b cheaper on 13 to 16 of 19 datasets. VE5b detects 0.348 of spliced reversals at 101 labels; native detects 0.299 at 127 labels and ungated 0.449 at 157. The gain concentrates in metro (-128 vs VE4), openml_ldpa, bike_hour and elec_MT_010. On unspliced control episodes VE5b costs 0.67 more than VE4 and 0.81 more than VE3 and raises 0.012 false rollbacks per episode (VE4 0.003, VE3 0.001).

## Limits
- The reversal in the real-stream block is a synthetic column swap on real streams, and its episodes are the odd-indexed episodes that the P2-40 check also used; the seeds are fresh (7000-7099 against 6000-6099), the episodes are not. This block therefore replicates P2-40 across seeds (300.8 vs 300.9 spliced) and does not add new episodes.
- VE5b was chosen after VE5 missed its dev targets; the synthetic block (113000-113499) and the scenario block were never used before this run, and nothing was tuned afterwards.
- Real control streams carry a small non-zero false-rollback rate (0.012 per episode), unlike the exact-null synthetic worlds (0 in 5,000), so the validity theorem's assumption holds approximately on real data.
- Scope of the benefit: persistent, strong, not-late reversals with a horizon-scaled budget (P2-43, P2-44).

## Tables: synthetic 5-cell block
| cell | arm | cost | labels | det promoted | unnecessary rb/world |
|---|---|---|---|---|---|
| center | VE5b | 276.3 | 179.8 | 0.17 | 0.000 |
| center | VE3 | 272.4 | 115.7 | 0.07 | 0.000 |
| center | VE3b | 275.9 | 154.0 | 0.14 | 0.000 |
| center | fr80_q05 | 270.8 | 96.8 | 0.00 | 0.000 |
| center | P7s_native | 292.5 | 178.5 | 0.15 | 0.000 |
| center | P3b_ungated | 293.6 | 199.8 | 0.24 | 0.000 |
| center | P7s_stop | 282.3 | 65.4 | 0.00 | 0.000 |
| center | discern_literal | 271.2 | 82.3 | 0.00 | 0.000 |
| onset=500 | VE5b | 295.0 | 178.2 | 0.30 | 0.000 |
| onset=500 | VE3 | 298.4 | 129.7 | 0.20 | 0.000 |
| onset=500 | VE3b | 301.0 | 166.5 | 0.29 | 0.000 |
| onset=500 | fr80_q05 | 298.2 | 96.7 | 0.00 | 0.000 |
| onset=500 | P7s_native | 291.1 | 187.5 | 0.29 | 0.000 |
| onset=500 | P3b_ungated | 287.0 | 199.8 | 0.36 | 0.000 |
| onset=500 | P7s_stop | 284.3 | 100.6 | 0.00 | 0.000 |
| onset=500 | discern_literal | 299.5 | 86.4 | 0.00 | 0.000 |
| adv=0.4 | VE5b | 260.0 | 160.5 | 0.78 | 0.000 |
| adv=0.4 | VE3 | 283.3 | 120.1 | 0.42 | 0.000 |
| adv=0.4 | VE3b | 276.7 | 142.6 | 0.72 | 0.000 |
| adv=0.4 | fr80_q05 | 289.1 | 96.8 | 0.00 | 0.000 |
| adv=0.4 | P7s_native | 293.8 | 190.6 | 0.73 | 0.000 |
| adv=0.4 | P3b_ungated | 284.1 | 199.8 | 0.85 | 0.000 |
| adv=0.4 | P7s_stop | 300.4 | 64.8 | 0.00 | 0.000 |
| adv=0.4 | discern_literal | 295.3 | 82.3 | 0.00 | 0.000 |
| regime=stable | VE5b | 217.8 | 124.8 | nan | 0.000 |
| regime=stable | VE3 | 215.0 | 97.2 | nan | 0.000 |
| regime=stable | VE3b | 215.5 | 101.9 | nan | 0.000 |
| regime=stable | fr80_q05 | 215.0 | 96.8 | nan | 0.000 |
| regime=stable | P7s_native | 223.7 | 117.1 | nan | 0.000 |
| regime=stable | P3b_ungated | 236.4 | 199.8 | nan | 0.000 |
| regime=stable | P7s_stop | 219.5 | 59.3 | nan | 0.000 |
| regime=stable | discern_literal | 197.4 | 82.3 | nan | 0.000 |
| regime=no_benefit | VE5b | 237.1 | 119.4 | nan | 0.000 |
| regime=no_benefit | VE3 | 237.1 | 119.4 | nan | 0.000 |
| regime=no_benefit | VE3b | 237.1 | 119.4 | nan | 0.000 |
| regime=no_benefit | fr80_q05 | 237.1 | 119.4 | nan | 0.000 |
| regime=no_benefit | P7s_native | 245.0 | 197.9 | nan | 0.000 |
| regime=no_benefit | P3b_ungated | 245.1 | 199.8 | nan | 0.000 |
| regime=no_benefit | P7s_stop | 245.2 | 197.3 | nan | 0.000 |
| regime=no_benefit | discern_literal | 244.9 | 197.9 | nan | 0.000 |

## mean3 (center, onset=500, adv=0.4) and paired difference VE5b - reference

| reference | ref mean3 | VE5b mean3 | diff [95% CI] |
|---|---|---|---|
| VE3 | 284.71 | 277.11 | -7.60 [-8.77,-6.44] |
| VE3b | 284.54 | 277.11 | -7.43 [-8.63,-6.24] |
| fr80_q05 | 286.03 | 277.11 | -8.92 [-10.09,-7.75] |
| P7s_native | 292.48 | 277.11 | -15.37 [-17.26,-13.48] |
| P3b_ungated | 288.21 | 277.11 | -11.10 [-13.06,-9.15] |
| P7s_stop | 289.04 | 277.11 | -11.94 [-13.85,-10.03] |
| discern_literal | 288.69 | 277.11 | -11.58 [-13.07,-10.09] |

## Per-cell paired difference VE5b - VE3 / VE4

- center: VE3 +3.90 [+2.97,+4.82]; VE3b +0.36 [-0.58,+1.30]
- onset=500: VE3 -3.39 [-5.50,-1.29]; VE3b -5.94 [-7.97,-3.90]
- adv=0.4: VE3 -23.31 [-25.92,-20.71]; VE3b -16.73 [-19.35,-14.10]
- regime=stable: VE3 +2.77 [+2.52,+3.01]; VE3b +2.29 [+2.04,+2.55]
- regime=no_benefit: VE3 +0.00 [+0.00,+0.00]; VE3b +0.00 [+0.00,+0.00]

budget violations: 0 ; rows: 20000

## Tables: unknown-distribution scenarios (300 worlds)

## final worlds (300 per scenario)

| scenario | arm | cost | labels | det (promoted) | false rb/world | rank of cost |
|---|---|---|---|---|---|---|
| stable | VE5b | 219.7 | 124.0 | nan | 0.000 | 5 |
| stable | VE3 | 217.1 | 97.6 | nan | 0.000 | 3 |
| stable | VE4 | 217.6 | 102.6 | nan | 0.000 | 4 |
| stable | fr80_q05 | 217.0 | 97.0 | nan | 0.000 | 2 |
| stable | P7s_native | 225.7 | 118.7 | nan | 0.000 | 7 |
| stable | P3b_ungated | 236.7 | 199.8 | nan | 0.000 | 8 |
| stable | P7s_stop | 220.4 | 60.4 | nan | 0.000 | 6 |
| stable | discern_literal | 198.3 | 83.9 | nan | 0.000 | 1 |
| uniform onset | VE5b | 245.2 | 146.6 | 0.67 | 0.000 | 1 |
| uniform onset | VE3 | 267.7 | 114.0 | 0.49 | 0.000 | 5 |
| uniform onset | VE4 | 261.6 | 131.4 | 0.65 | 0.000 | 3 |
| uniform onset | fr80_q05 | 287.6 | 97.2 | 0.00 | 0.000 | 7 |
| uniform onset | P7s_native | 265.3 | 182.1 | 0.59 | 0.000 | 4 |
| uniform onset | P3b_ungated | 258.0 | 199.8 | 0.72 | 0.000 | 2 |
| uniform onset | P7s_stop | 285.5 | 82.0 | 0.00 | 0.000 | 6 |
| uniform onset | discern_literal | 291.1 | 90.5 | 0.00 | 0.000 | 8 |
| early onset | VE5b | 233.3 | 134.8 | 0.81 | 0.000 | 2 |
| early onset | VE3 | 266.9 | 117.8 | 0.70 | 0.000 | 6 |
| early onset | VE4 | 257.4 | 130.3 | 0.80 | 0.000 | 4 |
| early onset | fr80_q05 | 301.5 | 97.3 | 0.00 | 0.000 | 7 |
| early onset | P7s_native | 239.2 | 183.4 | 0.77 | 0.000 | 3 |
| early onset | P3b_ungated | 232.8 | 199.8 | 0.86 | 0.000 | 1 |
| early onset | P7s_stop | 264.3 | 117.5 | 0.00 | 0.000 | 5 |
| early onset | discern_literal | 303.7 | 104.6 | 0.00 | 0.000 | 8 |
| late onset | VE5b | 250.8 | 146.0 | 0.16 | 0.000 | 5 |
| late onset | VE3 | 249.2 | 102.6 | 0.05 | 0.000 | 3 |
| late onset | VE4 | 249.7 | 119.8 | 0.22 | 0.000 | 4 |
| late onset | fr80_q05 | 249.1 | 97.0 | 0.00 | 0.000 | 2 |
| late onset | P7s_native | 269.3 | 164.7 | 0.19 | 0.000 | 7 |
| late onset | P3b_ungated | 271.6 | 199.8 | 0.35 | 0.000 | 8 |
| late onset | P7s_stop | 261.8 | 60.8 | 0.00 | 0.000 | 6 |
| late onset | discern_literal | 241.7 | 83.9 | 0.00 | 0.000 | 1 |
| repeated | VE5b | 255.3 | 154.6 | 0.01 | 0.003 | 5 |
| repeated | VE3 | 249.2 | 99.5 | 0.00 | 0.000 | 3 |
| repeated | VE4 | 250.8 | 115.6 | 0.00 | 0.000 | 4 |
| repeated | fr80_q05 | 249.0 | 96.7 | 0.00 | 0.000 | 2 |
| repeated | P7s_native | 270.6 | 149.5 | 0.00 | 0.003 | 7 |
| repeated | P3b_ungated | 278.1 | 199.8 | 0.01 | 0.003 | 8 |
| repeated | P7s_stop | 266.9 | 92.4 | 0.00 | 0.000 | 6 |
| repeated | discern_literal | 242.1 | 89.5 | 0.00 | 0.000 | 1 |
| gradual | VE5b | 249.5 | 153.1 | 0.66 | 0.000 | 1 |
| gradual | VE3 | 274.7 | 116.2 | 0.42 | 0.000 | 5 |
| gradual | VE4 | 267.1 | 136.7 | 0.64 | 0.000 | 3 |
| gradual | fr80_q05 | 287.7 | 97.1 | 0.00 | 0.000 | 7 |
| gradual | P7s_native | 272.1 | 181.5 | 0.60 | 0.000 | 4 |
| gradual | P3b_ungated | 266.8 | 199.8 | 0.72 | 0.000 | 2 |
| gradual | P7s_stop | 285.9 | 78.7 | 0.00 | 0.000 | 6 |
| gradual | discern_literal | 293.6 | 86.9 | 0.00 | 0.000 | 8 |
| recovery | VE5b | 265.5 | 150.4 | 0.27 | 0.037 | 7 |
| recovery | VE3 | 240.8 | 100.4 | 0.01 | 0.007 | 3 |
| recovery | VE4 | 243.2 | 111.7 | 0.03 | 0.010 | 4 |
| recovery | fr80_q05 | 239.7 | 97.0 | 0.00 | 0.000 | 2 |
| recovery | P7s_native | 256.8 | 137.9 | 0.05 | 0.013 | 6 |
| recovery | P3b_ungated | 269.9 | 199.8 | 0.15 | 0.037 | 8 |
| recovery | P7s_stop | 247.4 | 72.8 | 0.00 | 0.000 | 5 |
| recovery | discern_literal | 230.4 | 86.9 | 0.00 | 0.000 | 1 |

Paired VE5b minus reference (negative = VE5b cheaper), 95%% interval:

| scenario | VE3 | VE4 | fr80_q05 | P7s_native | P3b_ungated | P7s_stop | discern_literal |
|---|---|---|---|---|---|---|---|
| stable | +2.64 [+2.32,+2.96] | +2.14 [+1.82,+2.47] | +2.70 [+2.38,+3.01] | -5.97 [-12.55,+0.61] | -17.04 [-23.74,-10.34] | -0.75 [-7.28,+5.78] | +21.40 [+16.43,+26.37] |
| uniform onset | -22.59 [-27.08,-18.10] | -16.41 [-20.02,-12.80] | -42.40 [-49.25,-35.55] | -20.13 [-24.96,-15.29] | -12.80 [-17.09,-8.51] | -40.33 [-47.97,-32.69] | -45.99 [-53.06,-38.92] |
| early onset | -33.59 [-38.83,-28.34] | -24.06 [-28.20,-19.91] | -68.15 [-76.36,-59.95] | -5.90 [-11.82,+0.02] | +0.52 [-4.43,+5.46] | -30.95 [-40.38,-21.53] | -70.32 [-78.27,-62.38] |
| late onset | +1.63 [+0.45,+2.81] | +1.07 [-0.09,+2.23] | +1.64 [+0.49,+2.79] | -18.53 [-22.38,-14.67] | -20.84 [-24.93,-16.75] | -11.05 [-15.39,-6.71] | +9.10 [+6.78,+11.43] |
| repeated | +6.05 [+5.28,+6.81] | +4.44 [+3.70,+5.17] | +6.32 [+5.57,+7.08] | -15.36 [-19.71,-11.01] | -22.82 [-27.13,-18.51] | -11.61 [-16.36,-6.86] | +13.21 [+11.23,+15.19] |
| gradual | -25.21 [-29.57,-20.86] | -17.58 [-20.85,-14.31] | -38.18 [-44.08,-32.28] | -22.58 [-27.15,-18.01] | -17.29 [-21.49,-13.08] | -36.36 [-42.81,-29.92] | -44.07 [-50.28,-37.85] |
| recovery | +24.64 [+20.05,+29.23] | +22.33 [+17.81,+26.85] | +25.76 [+21.30,+30.22] | +8.66 [+2.96,+14.35] | -4.46 [-10.41,+1.48] | +18.10 [+11.63,+24.58] | +35.06 [+30.28,+39.83] |

### Mixture preferred policy by reversal probability (letters: 5 VE5b, 3 VE3, 4 VE4, f front reserve, n native, u ungated, s stop, d DISCERN-literal; ~ = tie within 1 paired SE)

| scenario | pi=10% | pi=25% | pi=50% | pi=75% | pi=90% |
|---|---|---|---|---|---|
| uniform onset | d | d | 5 | 5 | 5 |
| early onset | d | 5~ | 5 | 5 | 5~ |
| late onset | d | d | d | d | d |
| repeated | d | d | d | d | d |
| gradual | d | d | 5 | 5 | 5 |
| recovery | d | d | d | d | d |

## Descriptive criterion (validation): VE5b within 1 paired SE of or better than the best of VE3, VE4, front reserve at every pi >= 0.5

- uniform onset: met
- early onset: met
- late onset: VIOLATED at pi = 50%, 75%, 90%
- repeated: VIOLATED at pi = 50%, 75%, 90%
- gradual: met
- recovery: VIOLATED at pi = 50%, 75%, 90%

## Tables: real spliced and control streams

Rows: 146400; eligible episodes 122 over 19 streams; seeds as stated in the title; dataset-equal-weight means.

## spliced

| arm | mean cost | mean labels | detection rate | false rollbacks / episode |
|---|---|---|---|---|
| VE5b | 300.8 | 101.3 | 0.348 | 0.009 |
| VE3 | 324.8 | 81.7 | 0.095 | 0.000 |
| VE3b | 316.1 | 89.0 | 0.236 | 0.003 |
| fr80_q05 | 328.7 | 77.7 | 0.000 | 0.000 |
| P7s_native | 314.4 | 127.2 | 0.299 | 0.001 |
| P3b_ungated | 311.0 | 156.7 | 0.449 | 0.012 |

VE5b minus reference, per-episode paired differences (averaged over seeds), dataset-equal-weight mean with family-clustered bootstrap 95% CI:

| ref | mean diff | 95% CI | datasets VE5b cheaper |
|---|---|---|---|
| VE3 | -23.96 | [-98.28, -5.29] | 13 / 19 |
| VE3b | -15.26 | [-64.32, -4.06] | 13 / 19 |
| fr80_q05 | -27.85 | [-116.34, -6.41] | 13 / 19 |
| P7s_native | -13.54 | [-45.60, -4.98] | 16 / 19 |
| P3b_ungated | -10.21 | [-32.37, -3.87] | 15 / 19 |

## control

| arm | mean cost | mean labels | detection rate | false rollbacks / episode |
|---|---|---|---|---|
| VE5b | 278.4 | 91.9 | 0.000 | 0.012 |
| VE3 | 277.6 | 77.9 | 0.000 | 0.001 |
| VE3b | 277.8 | 80.0 | 0.000 | 0.003 |
| fr80_q05 | 277.6 | 77.2 | 0.000 | 0.000 |
| P7s_native | 284.6 | 99.6 | 0.000 | 0.001 |
| P3b_ungated | 287.7 | 156.7 | 0.000 | 0.023 |

VE5b minus reference, per-episode paired differences (averaged over seeds), dataset-equal-weight mean with family-clustered bootstrap 95% CI:

| ref | mean diff | 95% CI | datasets VE5b cheaper |
|---|---|---|---|
| VE3 | +0.81 | [+0.42, +1.63] | 1 / 19 |
| VE3b | +0.67 | [+0.36, +1.40] | 1 / 19 |
| fr80_q05 | +0.85 | [+0.47, +1.69] | 1 / 19 |
| P7s_native | -6.20 | [-14.91, +0.31] | 16 / 19 |
| P3b_ungated | -9.27 | [-19.30, -3.18] | 17 / 19 |

## Per-dataset VE5b minus VE3b (VE4) and VE5b minus P7s_native (spliced)

| stream | episodes | VE5b-VE4 | VE5b-native | det VE5b | det VE4 | det native |
|---|---|---|---|---|---|---|
| air_Dingling | 6 | +0.1 | +6.4 | 0.34 | 0.18 | 0.11 |
| air_Dongsi | 2 | +1.2 | -4.1 | 0.00 | 0.00 | 0.04 |
| air_Shunyi | 3 | +0.5 | +4.3 | 0.12 | 0.15 | 0.06 |
| air_Tiantan | 4 | +0.3 | -3.5 | 0.08 | 0.02 | 0.05 |
| air_Wanliu | 3 | +6.0 | +2.6 | 0.04 | 0.01 | 0.00 |
| air_quality_co | 1 | -14.7 | -14.1 | 0.82 | 0.27 | 0.86 |
| bike_hour | 3 | -30.3 | -35.4 | 0.66 | 0.63 | 0.64 |
| elec_MT_002 | 8 | -0.7 | -4.4 | 0.18 | 0.11 | 0.12 |
| elec_MT_009 | 9 | -10.6 | -13.3 | 0.37 | 0.31 | 0.28 |
| elec_MT_010 | 9 | -41.3 | -45.9 | 0.46 | 0.43 | 0.46 |
| elec_MT_011 | 8 | -4.6 | -11.7 | 0.12 | 0.10 | 0.13 |
| elec_MT_014 | 8 | -10.2 | -0.9 | 0.33 | 0.27 | 0.13 |
| elec_MT_022 | 9 | -4.0 | -3.3 | 0.29 | 0.05 | 0.17 |
| elec_MT_027 | 7 | -1.6 | -0.3 | 0.32 | 0.26 | 0.24 |
| elec_MT_041 | 3 | +0.0 | -0.9 | 0.00 | 0.00 | 0.00 |
| elec_MT_043 | 8 | -0.9 | -2.5 | 0.22 | 0.08 | 0.14 |
| metro | 8 | -128.2 | -58.3 | 1.00 | 0.97 | 1.00 |
| openml_ldpa | 15 | -43.0 | -58.6 | 0.59 | 0.47 | 0.71 |
| rialto | 8 | -8.0 | -13.4 | 0.69 | 0.18 | 0.55 |

Raw rows: runs/n47_final.jsonl.gz, runs/n47_final_ref.jsonl.gz, runs/n47_scen.jsonl.gz, runs/n47_real.jsonl.gz.
