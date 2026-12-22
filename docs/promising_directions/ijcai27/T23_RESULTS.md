# T23 results: pure rollback-at-onset oracle and matched-risk native comparison

Protocol `T23_PREREGISTRATION.md`, committed before any run. Seeds 149000-149499 (oracle), 149500-149799 (calibration), 150000-150499 (confirmation).

## A. Pure rollback-at-onset oracle (O_pure)

O_pure: Stop's promotion, no labels, incumbent restored at the true onset (one switch). Diagnostic floor, not deployable. Mean net cost over 500 worlds.

| scenario | Stop | O_pure | O_onset (labels from onset) | VE5b | gap Stop - O_pure | share of gap closed by VE5b |
|---|---|---|---|---|---|---|
| S01_stable | 214.7 | 214.7 | 214.7 | 219.5 | 0.0 | n/a (gap <= 10) |
| S02_weak_persistent | 267.8 | 229.7 | 268.7 | 275.3 | 38.1 | -0.20 |
| S03_strong_early | 319.4 | 198.5 | 227.1 | 245.4 | 120.9 | 0.61 |
| S04_strong_middle | 285.4 | 204.7 | 232.7 | 257.2 | 80.7 | 0.35 |
| S05_strong_late | 250.0 | 212.2 | 238.3 | 255.0 | 37.8 | -0.13 |
| S09_uncertain_onset | 286.6 | 204.3 | 231.8 | 254.4 | 82.3 | 0.39 |
| S10_long_fixed_budget | 1287.9 | 861.0 | 906.6 | 1298.9 | 426.9 | -0.03 |

## B. Matched-risk native DE-CuSum

Calibration (S01 of the T10 generator, 300 worlds, seeds 149500-149799): unnecessary-rollback share per world by threshold h.

| h | share | promoted |
|---|---|---|
| 6 | 0.083 | 0.84 |
| 8 | 0.033 | 0.84 |
| 10 | 0.013 | 0.84 |
| 12 | 0.003 | 0.84 |
| 15 | 0.003 | 0.84 |
| 20 | 0.003 | 0.84 |
| 25 | 0.000 | 0.84 |
| 30 | 0.000 | 0.84 |

Chosen h* = 8 (smallest with share <= 0.05); h = 6 is the T10 value.

Confirmation (500 worlds per scenario, seeds 150000-150499, paired by seed).

| scenario | arm | cost | detection (promoted reversal worlds) | labels | unnecessary-rollback share [CP 95%] |
|---|---|---|---|---|---|
| S01_stable | DECuSum | 225.0 | - | 161 | 0.000 [0.000, 0.007] |
| S01_stable | Native h=6 | 233.1 | - | 156 | 0.092 [0.068, 0.121] |
| S01_stable | Native h=8 | 229.5 | - | 159 | 0.042 [0.026, 0.063] |
| S01_stable | Stop | 216.7 | - | 79 | 0.000 [0.000, 0.007] |
| S01_stable | VE5b | 221.2 | - | 123 | 0.000 [0.000, 0.007] |
| S03_strong_early | DECuSum | 261.6 | 0.90 | 151 | 0.000 [0.000, 0.007] |
| S03_strong_early | Native h=6 | 216.4 | 0.98 | 105 | 0.014 [0.006, 0.029] |
| S03_strong_early | Native h=8 | 220.4 | 0.99 | 110 | 0.010 [0.003, 0.023] |
| S03_strong_early | Stop | 319.0 | 0.00 | 79 | 0.000 [0.000, 0.007] |
| S03_strong_early | VE5b | 246.3 | 0.92 | 138 | 0.000 [0.000, 0.007] |
| S04_strong_middle | DECuSum | 278.7 | 0.60 | 176 | 0.000 [0.000, 0.007] |
| S04_strong_middle | Native h=6 | 227.9 | 0.95 | 128 | 0.044 [0.028, 0.066] |
| S04_strong_middle | Native h=8 | 231.3 | 0.96 | 133 | 0.026 [0.014, 0.044] |
| S04_strong_middle | Stop | 285.6 | 0.00 | 79 | 0.000 [0.000, 0.007] |
| S04_strong_middle | VE5b | 261.5 | 0.76 | 161 | 0.000 [0.000, 0.007] |
| S05_strong_late | DECuSum | 261.1 | 0.08 | 179 | 0.000 [0.000, 0.007] |
| S05_strong_late | Native h=6 | 238.9 | 0.88 | 148 | 0.068 [0.048, 0.094] |
| S05_strong_late | Native h=8 | 241.8 | 0.87 | 154 | 0.036 [0.021, 0.056] |
| S05_strong_late | Stop | 251.2 | 0.00 | 79 | 0.000 [0.000, 0.007] |
| S05_strong_late | VE5b | 255.5 | 0.22 | 151 | 0.000 [0.000, 0.007] |

Native(h*) cost minus VE5b cost, as a share of VE5b cost (paired bootstrap, 2000 draws):

| scenario | share [95%] | native unnecessary-rollback CP upper bound |
|---|---|---|
| S01_stable | +0.037 [+0.028, +0.047] | 0.063 |
| S03_strong_early | -0.105 [-0.117, -0.095] | 0.023 |
| S04_strong_middle | -0.115 [-0.124, -0.107] | 0.044 |
| S05_strong_late | -0.053 [-0.059, -0.047] | 0.056 |

Preregistered reading: the native detector stays cheaper than VE5b when matched.


## Reading

- Oracle floor: with onset known and no labels, the rollback-only oracle saves 38 to 121 units over Stop in every reversal scenario (S10: 427). VE5b closes 0.61 (early), 0.35 (middle) and 0.39 (uncertain onset) of that gap, and none of it for weak (-0.20), late (-0.13) or the long fixed-budget scenario (-0.03). The oracle that also buys labels from the onset (O_onset) costs 13 to 45 units more than the pure oracle, which is the price of the label evidence a certified rollback needs.
- Matched risk: h* = 8 is chosen on independent stable worlds; at that threshold the native detector's stable-world unnecessary-rollback share on the confirmation block is 0.042 [0.026, 0.063], with a Clopper-Pearson upper bound 0.063 at or below the registered tolerance of 0.10 but above the nominal 0.05, so it is matched within tolerance, not at level alpha. Its cost advantage over VE5b survives (-10.5%, -11.5%, -5.3% of VE5b cost in S03, S04, S05, intervals excluding 0), and in the stable world it costs 3.7% more than VE5b. The native detector remains not alpha-valid (no guarantee under other worlds).
- The preregistered reading is "stays cheaper when matched". The claim in the paper is therefore that VE5b's role is the guarantee, not lower cost.
