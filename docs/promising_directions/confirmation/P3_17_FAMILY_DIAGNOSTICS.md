# P3-17 family-exclusion and concentration diagnostics (existing data, no new runs)

Cost differences are VE5b minus the reference, averaged within file (episode and seed), then bootstrapped across files (4000 draws). Negative favours VE5b.

## Real spliced streams (P2-47 block, 19 datasets)

| reference | files | mean diff [95% CI] | excluding largest-effect family | worst leave-one-out (file dropped) | sign changes under leave-one-out |
|---|---|---|---|---|---|
| VE3 | 19 | -23.96 [-49.53, -6.46] | -13.53 [-24.70, -4.13] (dropped metro) | -13.53 (metro) | 0 |
| VE3b | 19 | -15.26 [-30.41, -4.41] | -8.98 [-15.95, -3.04] (dropped metro) | -8.98 (metro) | 0 |
| fr80_q05 | 19 | -27.85 [-57.78, -6.78] | -15.44 [-28.57, -4.52] (dropped metro) | -15.44 (metro) | 0 |
| P7s_native | 19 | -13.54 [-22.92, -5.29] | -11.04 [-19.39, -3.80] (dropped openml_ldpa) | -11.04 (openml_ldpa) | 0 |
| P3b_ungated | 19 | -10.21 [-17.04, -4.07] | -8.47 [-15.05, -3.28] (dropped metro) | -8.47 (metro) | 0 |

## D3 USP natural drift (8 files)

| reference | files | mean diff [95% CI] | excluding largest-effect family | worst leave-one-out (file dropped) | sign changes under leave-one-out |
|---|---|---|---|---|---|
| VE3 | 8 | +15.13 [+1.37, +34.15] | +9.02 [+0.29, +23.80] (dropped usp_Electricity) | +9.02 (usp_Electricity) | 0 |
| VE3b | 8 | +14.34 [+0.39, +32.64] | +8.29 [+0.20, +22.76] (dropped usp_Electricity) | +8.29 (usp_Electricity) | 0 |
| fr80_q05 | 8 | +15.03 [+0.98, +33.36] | +8.87 [-0.12, +23.88] (dropped usp_Electricity) | +8.87 (usp_Electricity) | 0 |
| P7s_native | 8 | +12.93 [+1.90, +24.50] | +8.75 [-0.70, +18.67] (dropped usp_Rialto) | +8.75 (usp_Rialto) | 0 |
| P3b_ungated | 8 | +10.55 [-1.42, +23.99] | +5.80 [-4.63, +16.67] (dropped usp_Rialto) | +5.80 (usp_Rialto) | 0 |
| P7s_stop | 8 | +16.03 [+5.52, +27.05] | +12.28 [+3.04, +21.71] (dropped usp_Rialto) | +12.28 (usp_Rialto) | 0 |
| discern_literal | 8 | +24.22 [+6.54, +45.77] | +16.57 [+3.01, +34.13] (dropped usp_ForestCoverType) | +16.57 (usp_ForestCoverType) | 0 |

## D2 Insects natural drift (10 files)

| reference | files | mean diff [95% CI] | excluding largest-effect family | worst leave-one-out (file dropped) | sign changes under leave-one-out |
|---|---|---|---|---|---|
| VE3 | 10 | -1.07 [-4.40, +1.10] | +0.38 [-0.71, +1.33] (dropped insects_incremental_abrupt_balanced) | +0.38 (insects_incremental_abrupt_balanced) | 1 |
| VE3b | 10 | -0.63 [-2.75, +0.94] | +0.29 [-0.66, +1.15] (dropped insects_incremental_abrupt_balanced) | +0.29 (insects_incremental_abrupt_balanced) | 1 |
| fr80_q05 | 10 | -1.18 [-4.55, +1.11] | +0.39 [-0.66, +1.33] (dropped insects_incremental_abrupt_balanced) | +0.39 (insects_incremental_abrupt_balanced) | 1 |
| P7s_native | 10 | +3.28 [-1.83, +9.19] | +1.04 [-3.27, +5.44] (dropped insects_incremental_abrupt_balanced) | +1.04 (insects_incremental_abrupt_balanced) | 0 |
| P3b_ungated | 10 | +0.32 [-5.22, +6.65] | -2.05 [-6.78, +2.32] (dropped insects_incremental_abrupt_balanced) | -2.05 (insects_incremental_abrupt_balanced) | 2 |
| P7s_stop | 10 | +4.13 [-0.48, +8.98] | +2.76 [-1.34, +7.14] (dropped insects_incremental_reoccurring_balanced) | +2.76 (insects_incremental_reoccurring_balanced) | 0 |
| discern_literal | 10 | +2.06 [-3.43, +8.40] | -0.15 [-4.99, +4.97] (dropped insects_incremental_abrupt_imbalanced) | -0.15 (insects_incremental_abrupt_imbalanced) | 1 |

## Reading
- Real spliced result: VE5b is cheaper than every reference with no sign change under leave-one-file-out. The metro file carries the largest share (VE3: -23.96 overall, -13.53 without metro), so the size of the advantage depends on one file; its sign and its interval (upper bound below zero) do not.
- D3 USP natural drift: VE5b is dearer than every reference under every leave-one-file-out; without Electricity the VE3 gap falls from +15.1 to +9.0 and the intervals against the fr80, native and ungated references then include zero. The direction holds; the size depends on Electricity and Rialto.
- D2 Insects: against VE3, VE3b and the front reserve the sign of the mean difference flips once when `insects_incremental_abrupt_balanced` is dropped (-1.07 to +0.38); every interval includes zero. The Insects result is a null, not a VE5b advantage, and the one file with late rollbacks decides its small negative mean.
- Net: the spliced advantage and the natural-drift disadvantage are each robust in sign to dropping any one file; their magnitudes are concentrated in metro (spliced) and Electricity and Rialto (USP), and the Insects difference is not distinguishable from zero.
