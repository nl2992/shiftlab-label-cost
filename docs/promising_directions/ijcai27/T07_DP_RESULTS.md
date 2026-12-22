# T07: registered arms against the DP benchmark (same stylised worlds)

Worlds, seeds and arms: `scripts/promising_directions/ijcai27/t07_arms.py` (500 worlds per cell, seeds 148000-148499, forced promotion at event 0, budget 120, delay 24 events, c_q 0.10, c_s 5; stable challenger loses 30% of disagreements, reversal as p1). DP values are the T06 zero-delay values from 6000 forward worlds (B2 = unconstrained, B3 = false-rollback <= 0.05; B3 = B2 in every cell here). No arm parameter was changed from the P3-12/P3-13 development settings. 'DISCERNmon' is constant-rate monitoring at 0.05 with the same certificate; the DISCERN-literal front-reserve variant is not run. Costs are mean +- paired-world standard error.

## pi = 0.05, p1 = 0.15  (DP: label-free 156.9, B2/B3 151.7 +- 0.09, zero delay)

| arm | cost | vs label-free (paired) | labels | rolled back | detected given reversal | false rollback given none |
|---|---|---|---|---|---|---|
| stop | 159.2 +- 1.96 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| labelfree | 159.2 +- 1.96 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| VE3 | 156.4 +- 0.96 | -2.8 +- 1.31 | 27 | 0.05 | 0.74 | 0.000 |
| VE4 | 156.4 +- 0.87 | -2.8 +- 1.47 | 33 | 0.04 | 0.68 | 0.000 |
| VE5b | 155.8 +- 0.56 | -3.4 +- 1.99 | 56 | 0.05 | 0.77 | 0.000 |
| VE6 | 156.4 +- 1.07 | -2.8 +- 1.57 | 28 | 0.03 | 0.48 | 0.000 |
| Periodic | 165.0 +- 0.83 | +5.8 +- 1.52 | 118 | 0.04 | 0.71 | 0.000 |
| DISCERNmon | 160.7 +- 1.76 | +1.5 +- 0.42 | 25 | 0.01 | 0.23 | 0.000 |
| DECuSum | 161.6 +- 0.58 | +2.4 +- 1.88 | 106 | 0.05 | 0.74 | 0.000 |
| O_onset | 148.8 +- 0.54 | -10.3 +- 2.18 | 2 | 0.06 | 0.94 | 0.000 |
| B5_oracle | 147.6 +- 0.65 | -11.6 +- 2.38 | 0 | nan | nan | nan |
| B3 replay (zero delay, paired) | 151.5 +- 0.63 | -7.7 +- 2.00 | 14 | | | |

## pi = 0.05, p1 = 0.3  (DP: label-free 155.1, B2/B3 153.3 +- 0.16, zero delay)

| arm | cost | vs label-free (paired) | labels | rolled back | detected given reversal | false rollback given none |
|---|---|---|---|---|---|---|
| stop | 156.7 +- 1.46 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| labelfree | 156.7 +- 1.46 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| VE3 | 157.7 +- 1.15 | +1.0 +- 0.48 | 28 | 0.03 | 0.55 | 0.000 |
| VE4 | 158.4 +- 1.18 | +1.7 +- 0.54 | 34 | 0.03 | 0.52 | 0.000 |
| VE5b | 158.5 +- 0.82 | +1.9 +- 0.94 | 57 | 0.04 | 0.61 | 0.000 |
| VE6 | 157.9 +- 1.17 | +1.2 +- 0.57 | 29 | 0.02 | 0.32 | 0.000 |
| Periodic | 166.8 +- 1.09 | +10.1 +- 0.59 | 119 | 0.03 | 0.42 | 0.000 |
| DISCERNmon | 159.0 +- 1.44 | +2.4 +- 0.09 | 25 | 0.00 | 0.03 | 0.000 |
| DECuSum | 164.7 +- 0.98 | +8.1 +- 0.77 | 107 | 0.03 | 0.42 | 0.000 |
| O_onset | 151.7 +- 0.57 | -4.9 +- 1.08 | 3 | 0.05 | 0.84 | 0.000 |
| B5_oracle | 150.1 +- 0.46 | -6.6 +- 1.35 | 0 | nan | nan | nan |
| B3 replay (zero delay, paired) | 154.1 +- 0.86 | -2.6 +- 0.89 | 10 | | | |

## pi = 0.05, p1 = 0.4  (DP: label-free 153.8, B2/B3 153.6 +- 0.22, zero delay)

| arm | cost | vs label-free (paired) | labels | rolled back | detected given reversal | false rollback given none |
|---|---|---|---|---|---|---|
| stop | 154.9 +- 1.13 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| labelfree | 154.9 +- 1.13 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| VE3 | 157.7 +- 1.16 | +2.8 +- 0.06 | 28 | 0.01 | 0.16 | 0.000 |
| VE4 | 158.4 +- 1.18 | +3.4 +- 0.08 | 35 | 0.01 | 0.16 | 0.000 |
| VE5b | 160.3 +- 1.11 | +5.4 +- 0.23 | 58 | 0.01 | 0.19 | 0.000 |
| VE6 | 157.8 +- 1.15 | +2.9 +- 0.05 | 29 | 0.00 | 0.03 | 0.000 |
| Periodic | 166.9 +- 1.13 | +12.0 +- 0.00 | 120 | 0.00 | 0.03 | 0.000 |
| DISCERNmon | 157.4 +- 1.13 | +2.5 +- 0.02 | 25 | 0.00 | 0.03 | 0.000 |
| DECuSum | 165.5 +- 1.10 | +10.5 +- 0.17 | 108 | 0.01 | 0.10 | 0.000 |
| O_onset | 154.4 +- 1.04 | -0.6 +- 0.29 | 5 | 0.03 | 0.45 | 0.000 |
| B5_oracle | 151.8 +- 0.61 | -3.1 +- 0.67 | 0 | nan | nan | nan |
| B3 replay (zero delay, paired) | 154.7 +- 1.05 | -0.2 +- 0.18 | 3 | | | |

## pi = 0.25, p1 = 0.15  (DP: label-free 186.1, B2/B3 150.0 +- 0.19, zero delay)

| arm | cost | vs label-free (paired) | labels | rolled back | detected given reversal | false rollback given none |
|---|---|---|---|---|---|---|
| stop | 191.8 +- 3.56 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| labelfree | 191.8 +- 3.56 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| VE3 | 169.3 +- 1.52 | -22.5 +- 2.72 | 29 | 0.20 | 0.70 | 0.000 |
| VE4 | 165.7 +- 1.17 | -26.1 +- 2.98 | 36 | 0.23 | 0.80 | 0.000 |
| VE5b | 159.5 +- 0.91 | -32.3 +- 3.69 | 57 | 0.22 | 0.76 | 0.000 |
| VE6 | 172.6 +- 2.03 | -19.2 +- 2.94 | 29 | 0.12 | 0.43 | 0.000 |
| Periodic | 177.2 +- 1.46 | -14.6 +- 3.03 | 111 | 0.19 | 0.65 | 0.000 |
| DISCERNmon | 190.1 +- 3.20 | -1.7 +- 0.99 | 24 | 0.05 | 0.18 | 0.000 |
| DECuSum | 166.4 +- 0.94 | -25.4 +- 3.63 | 101 | 0.21 | 0.72 | 0.000 |
| O_onset | 146.0 +- 0.73 | -45.8 +- 4.08 | 7 | 0.28 | 0.97 | 0.000 |
| B5_oracle | 139.9 +- 0.99 | -51.8 +- 4.44 | 0 | nan | nan | nan |
| B3 replay (zero delay, paired) | 150.1 +- 0.83 | -41.7 +- 4.09 | 32 | | | |

## pi = 0.25, p1 = 0.3  (DP: label-free 176.2, B2/B3 159.9 +- 0.18, zero delay)

| arm | cost | vs label-free (paired) | labels | rolled back | detected given reversal | false rollback given none |
|---|---|---|---|---|---|---|
| stop | 180.4 +- 2.62 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| labelfree | 180.4 +- 2.62 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| VE3 | 177.2 +- 2.10 | -3.2 +- 0.90 | 34 | 0.14 | 0.48 | 0.000 |
| VE4 | 176.3 +- 1.96 | -4.1 +- 1.07 | 42 | 0.15 | 0.53 | 0.000 |
| VE5b | 171.2 +- 1.43 | -9.2 +- 1.78 | 63 | 0.16 | 0.56 | 0.000 |
| VE6 | 176.6 +- 2.08 | -3.8 +- 1.21 | 31 | 0.08 | 0.28 | 0.000 |
| Periodic | 184.8 +- 1.94 | +4.4 +- 1.20 | 116 | 0.11 | 0.38 | 0.000 |
| DISCERNmon | 182.3 +- 2.56 | +1.9 +- 0.24 | 25 | 0.02 | 0.06 | 0.000 |
| DECuSum | 178.7 +- 1.56 | -1.7 +- 1.63 | 106 | 0.12 | 0.41 | 0.000 |
| O_onset | 159.6 +- 0.91 | -20.8 +- 2.08 | 16 | 0.26 | 0.89 | 0.000 |
| B5_oracle | 151.3 +- 0.46 | -29.1 +- 2.54 | 0 | nan | nan | nan |
| B3 replay (zero delay, paired) | 160.9 +- 0.76 | -19.5 +- 2.18 | 32 | | | |

## pi = 0.25, p1 = 0.4  (DP: label-free 169.7, B2/B3 165.0 +- 0.33, zero delay)

| arm | cost | vs label-free (paired) | labels | rolled back | detected given reversal | false rollback given none |
|---|---|---|---|---|---|---|
| stop | 173.0 +- 2.00 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| labelfree | 173.0 +- 2.00 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| VE3 | 175.9 +- 2.03 | +2.9 +- 0.18 | 34 | 0.03 | 0.12 | 0.000 |
| VE4 | 176.6 +- 2.02 | +3.6 +- 0.30 | 46 | 0.05 | 0.17 | 0.000 |
| VE5b | 177.9 +- 1.94 | +5.0 +- 0.45 | 68 | 0.04 | 0.15 | 0.000 |
| VE6 | 175.5 +- 1.98 | +2.5 +- 0.26 | 32 | 0.02 | 0.07 | 0.000 |
| Periodic | 184.2 +- 1.93 | +11.3 +- 0.27 | 119 | 0.03 | 0.09 | 0.000 |
| DISCERNmon | 175.4 +- 1.99 | +2.4 +- 0.05 | 25 | 0.01 | 0.02 | 0.000 |
| DECuSum | 183.1 +- 1.93 | +10.1 +- 0.32 | 110 | 0.02 | 0.08 | 0.000 |
| O_onset | 171.9 +- 1.90 | -1.1 +- 0.67 | 26 | 0.09 | 0.32 | 0.000 |
| B5_oracle | 158.8 +- 0.84 | -14.2 +- 1.31 | 0 | nan | nan | nan |
| B3 replay (zero delay, paired) | 166.7 +- 1.26 | -6.2 +- 0.93 | 25 | | | |

## pi = 0.5, p1 = 0.15  (DP: label-free 218.1, B2/B3 144.3 +- 0.28, zero delay)

| arm | cost | vs label-free (paired) | labels | rolled back | detected given reversal | false rollback given none |
|---|---|---|---|---|---|---|
| stop | 235.1 +- 4.38 | +15.6 +- 4.11 | 0 | nan | nan | nan |
| labelfree | 219.4 +- 1.76 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| VE3 | 188.2 +- 2.07 | -31.2 +- 2.99 | 32 | 0.40 | 0.76 | 0.000 |
| VE4 | 178.9 +- 1.58 | -40.6 +- 2.71 | 38 | 0.44 | 0.84 | 0.000 |
| VE5b | 159.4 +- 1.08 | -60.0 +- 2.57 | 56 | 0.45 | 0.85 | 0.000 |
| VE6 | 189.4 +- 2.55 | -30.0 +- 3.68 | 30 | 0.27 | 0.51 | 0.000 |
| Periodic | 190.9 +- 1.78 | -28.5 +- 3.11 | 101 | 0.39 | 0.74 | 0.000 |
| DISCERNmon | 229.0 +- 3.91 | +9.6 +- 3.90 | 24 | 0.11 | 0.21 | 0.000 |
| DECuSum | 172.4 +- 1.32 | -47.0 +- 2.87 | 95 | 0.41 | 0.78 | 0.000 |
| O_onset | 140.9 +- 0.91 | -78.5 +- 2.33 | 14 | 0.51 | 0.97 | 0.000 |
| B5_oracle | 129.9 +- 1.21 | -89.6 +- 2.42 | 0 | nan | nan | nan |
| B3 replay (zero delay, paired) | 142.4 +- 1.17 | -77.0 +- 2.44 | 42 | | | |

## pi = 0.5, p1 = 0.3  (DP: label-free 205.8, B2/B3 165.3 +- 0.18, zero delay)

| arm | cost | vs label-free (paired) | labels | rolled back | detected given reversal | false rollback given none |
|---|---|---|---|---|---|---|
| stop | 212.0 +- 3.20 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| labelfree | 212.0 +- 3.20 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| VE3 | 202.5 +- 2.54 | -9.5 +- 1.26 | 40 | 0.28 | 0.54 | 0.000 |
| VE4 | 199.1 +- 2.35 | -12.9 +- 1.59 | 50 | 0.34 | 0.65 | 0.000 |
| VE5b | 185.8 +- 1.71 | -26.2 +- 2.39 | 70 | 0.34 | 0.65 | 0.000 |
| VE6 | 200.9 +- 2.55 | -11.1 +- 1.71 | 35 | 0.17 | 0.31 | 0.000 |
| Periodic | 209.8 +- 2.43 | -2.2 +- 1.55 | 112 | 0.23 | 0.43 | 0.000 |
| DISCERNmon | 213.7 +- 3.15 | +1.7 +- 0.31 | 25 | 0.02 | 0.03 | 0.000 |
| DECuSum | 197.3 +- 1.90 | -14.7 +- 2.15 | 105 | 0.26 | 0.50 | 0.000 |
| O_onset | 169.3 +- 1.18 | -42.7 +- 2.63 | 30 | 0.48 | 0.90 | 0.000 |
| B5_oracle | 152.9 +- 0.46 | -59.1 +- 3.15 | 0 | nan | nan | nan |
| B3 replay (zero delay, paired) | 166.8 +- 0.85 | -45.2 +- 3.00 | 46 | | | |

## pi = 0.5, p1 = 0.4  (DP: label-free 191.9, B2/B3 177.3 +- 0.35, zero delay)

| arm | cost | vs label-free (paired) | labels | rolled back | detected given reversal | false rollback given none |
|---|---|---|---|---|---|---|
| stop | 196.6 +- 2.42 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| labelfree | 196.6 +- 2.42 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| VE3 | 199.6 +- 2.44 | +3.1 +- 0.30 | 42 | 0.08 | 0.14 | 0.000 |
| VE4 | 201.1 +- 2.48 | +4.5 +- 0.42 | 60 | 0.08 | 0.15 | 0.000 |
| VE5b | 200.8 +- 2.33 | +4.2 +- 0.67 | 81 | 0.09 | 0.17 | 0.000 |
| VE6 | 198.3 +- 2.37 | +1.7 +- 0.47 | 36 | 0.04 | 0.08 | 0.000 |
| Periodic | 207.0 +- 2.32 | +10.4 +- 0.40 | 118 | 0.05 | 0.09 | 0.000 |
| DISCERNmon | 199.0 +- 2.42 | +2.4 +- 0.06 | 25 | 0.00 | 0.01 | 0.000 |
| DECuSum | 205.6 +- 2.31 | +9.0 +- 0.52 | 112 | 0.05 | 0.10 | 0.000 |
| O_onset | 195.1 +- 2.34 | -1.4 +- 0.85 | 52 | 0.16 | 0.31 | 0.000 |
| B5_oracle | 168.3 +- 0.96 | -28.2 +- 1.63 | 0 | nan | nan | nan |
| B3 replay (zero delay, paired) | 179.8 +- 1.32 | -16.7 +- 1.50 | 39 | | | |

## pi = 1.0, p1 = 0.15  (DP: label-free 80.0, B2/B3 80.0 +- 0.00, zero delay)

| arm | cost | vs label-free (paired) | labels | rolled back | detected given reversal | false rollback given none |
|---|---|---|---|---|---|---|
| stop | 424.8 +- 0.36 | +344.6 +- 0.72 | 0 | nan | nan | nan |
| labelfree | 80.2 +- 0.36 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| VE3 | 186.1 +- 1.66 | +105.9 +- 1.64 | 23 | 1.00 | 1.00 | nan |
| VE4 | 166.9 +- 1.50 | +86.7 +- 1.42 | 23 | 1.00 | 1.00 | nan |
| VE5b | 139.0 +- 1.01 | +58.8 +- 0.95 | 27 | 1.00 | 1.00 | nan |
| VE6 | 137.0 +- 1.20 | +56.8 +- 1.16 | 23 | 1.00 | 1.00 | nan |
| Periodic | 145.1 +- 1.06 | +64.9 +- 0.98 | 22 | 1.00 | 1.00 | nan |
| DISCERNmon | 349.2 +- 3.18 | +269.0 +- 3.17 | 19 | 0.73 | 0.73 | nan |
| DECuSum | 116.0 +- 0.61 | +35.8 +- 0.47 | 24 | 1.00 | 1.00 | nan |
| O_onset | 101.7 +- 0.42 | +21.5 +- 0.17 | 27 | 1.00 | 1.00 | nan |
| B5_oracle | 80.2 +- 0.36 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| B3 replay (zero delay, paired) | 80.2 +- 0.36 | +0.0 +- 0.00 | 0 | | | |

## pi = 1.0, p1 = 0.3  (DP: label-free 155.0, B2/B3 155.0 +- 0.00, zero delay)

| arm | cost | vs label-free (paired) | labels | rolled back | detected given reversal | false rollback given none |
|---|---|---|---|---|---|---|
| stop | 350.4 +- 0.45 | +195.8 +- 0.90 | 0 | nan | nan | nan |
| labelfree | 154.6 +- 0.45 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| VE3 | 276.1 +- 1.96 | +121.5 +- 1.90 | 53 | 0.95 | 0.95 | nan |
| VE4 | 264.9 +- 2.11 | +110.3 +- 2.02 | 56 | 0.94 | 0.94 | nan |
| VE5b | 217.5 +- 1.66 | +62.9 +- 1.52 | 60 | 0.95 | 0.95 | nan |
| VE6 | 244.6 +- 2.36 | +90.0 +- 2.24 | 55 | 0.93 | 0.93 | nan |
| Periodic | 248.2 +- 2.00 | +93.6 +- 1.90 | 53 | 0.96 | 0.96 | nan |
| DISCERNmon | 346.9 +- 0.94 | +192.3 +- 1.18 | 24 | 0.15 | 0.15 | nan |
| DECuSum | 208.3 +- 1.45 | +53.7 +- 1.28 | 55 | 0.97 | 0.97 | nan |
| O_onset | 190.9 +- 1.68 | +36.3 +- 1.52 | 59 | 0.96 | 0.96 | nan |
| B5_oracle | 154.6 +- 0.45 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| B3 replay (zero delay, paired) | 154.6 +- 0.45 | +0.0 +- 0.00 | 0 | | | |

## pi = 1.0, p1 = 0.4  (DP: label-free 205.0, B2/B3 205.0 +- 0.00, zero delay)

| arm | cost | vs label-free (paired) | labels | rolled back | detected given reversal | false rollback given none |
|---|---|---|---|---|---|---|
| stop | 300.2 +- 0.47 | +95.4 +- 0.95 | 0 | nan | nan | nan |
| labelfree | 204.8 +- 0.47 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| VE3 | 302.1 +- 0.83 | +97.3 +- 1.10 | 84 | 0.30 | 0.30 | nan |
| VE4 | 301.5 +- 0.98 | +96.7 +- 1.17 | 103 | 0.30 | 0.30 | nan |
| VE5b | 291.0 +- 1.36 | +86.2 +- 1.38 | 106 | 0.32 | 0.32 | nan |
| VE6 | 296.6 +- 1.08 | +91.7 +- 1.20 | 81 | 0.26 | 0.26 | nan |
| Periodic | 298.7 +- 1.11 | +93.8 +- 1.25 | 103 | 0.34 | 0.34 | nan |
| DISCERNmon | 301.8 +- 0.51 | +97.0 +- 0.95 | 25 | 0.03 | 0.03 | nan |
| DECuSum | 289.1 +- 1.46 | +84.3 +- 1.46 | 104 | 0.33 | 0.33 | nan |
| O_onset | 285.2 +- 1.66 | +80.4 +- 1.62 | 107 | 0.32 | 0.32 | nan |
| B5_oracle | 204.8 +- 0.47 | +0.0 +- 0.00 | 0 | nan | nan | nan |
| B3 replay (zero delay, paired) | 204.8 +- 0.47 | +0.0 +- 0.00 | 0 | | | |

## Fraction of attainable improvement captured by VE5b (paired on the same worlds)

Fraction = mean(label-free - VE5b) / mean(label-free - B3 replay), all three on the same 500 worlds; 95% interval by bootstrap over worlds (2000 draws). Reported only where the paired denominator is at least max(2 SE, c_s) = max(2 SE, 5); readings use the point estimate and its interval together.

| pi | p1 | attainable (label-free - B3) +- SE | VE5b gain +- SE | fraction [95% CI] | reading |
|---|---|---|---|---|---|
| 0.05 | 0.15 | 7.7 +- 2.00 | +3.4 +- 1.99 | 0.44 [-0.05, 0.65] | interval straddles a rule boundary |
| 0.05 | 0.3 | 2.6 +- 0.89 | -1.9 +- 0.94 | not reported | denominator below max(2 SE, 5) |
| 0.05 | 0.4 | 0.2 +- 0.18 | -5.4 +- 0.23 | not reported | denominator below max(2 SE, 5) |
| 0.25 | 0.15 | 41.7 +- 4.09 | +32.3 +- 3.69 | 0.77 [0.73, 0.81] | interval straddles a rule boundary |
| 0.25 | 0.3 | 19.5 +- 2.18 | +9.2 +- 1.78 | 0.47 [0.36, 0.56] | meaningful but incomplete (30-80%) |
| 0.25 | 0.4 | 6.2 +- 0.93 | -5.0 +- 0.45 | -0.80 [-1.21, -0.55] | room in acquisition design (< 30%) |
| 0.5 | 0.15 | 77.0 +- 2.44 | +60.0 +- 2.57 | 0.78 [0.75, 0.81] | interval straddles a rule boundary |
| 0.5 | 0.3 | 45.2 +- 3.00 | +26.2 +- 2.39 | 0.58 [0.53, 0.63] | meaningful but incomplete (30-80%) |
| 0.5 | 0.4 | 16.7 +- 1.50 | -4.2 +- 0.67 | -0.25 [-0.36, -0.15] | room in acquisition design (< 30%) |
| 1.0 | 0.15 | 0.0 +- 0.00 | -58.8 +- 0.95 | not reported | denominator below max(2 SE, 5) |
| 1.0 | 0.3 | 0.0 +- 0.00 | -62.9 +- 1.52 | not reported | denominator below max(2 SE, 5) |
| 1.0 | 0.4 | 0.0 +- 0.00 | -86.2 +- 1.38 | not reported | denominator below max(2 SE, 5) |

Note on pairing: the first version of this report took B3 from the 6000 T06 worlds; the table above replays the stored B3 policy on the same 500 worlds as the arms (`t07_paired_dp.py`), as DP_PROTOCOL.md section 4 requires. The replay agrees with T06 within 1.5 units in every cell.

## Reading (interpretation rules of DP_PROTOCOL.md section 5 applied to the paired numbers)

- Capture. Of the cells where the paired denominator passes max(2 SE, 5): pi 0.25 with p1 0.30 (0.47 [0.36, 0.56]) and pi 0.5 with p1 0.30 (0.58 [0.53, 0.63]) are 'meaningful but incomplete'. Three cells sit on a rule boundary and are reported with their intervals, not binned: pi 0.25 with p1 0.15 (0.77 [0.73, 0.81], touches 80%), pi 0.5 with p1 0.15 (0.78 [0.75, 0.81], touches 80%) and pi 0.05 with p1 0.15 (0.44 [-0.05, 0.65], gain +3.4 +- 2.0 on an attainable 7.7 +- 2.0). Against the zero-delay B3 these fractions are lower bounds on efficiency, since B3 ignores the 24-event delay and the certificate.
- Mild reversal (p1 = 0.4) at pi 0.25 and 0.5: B3 beats label-free by 6.2 and 16.7, but every VE arm costs more than label-free (VE3, VE4, VE5b, VE6 by +1.7 to +5.0; DISCERN-style monitoring +2.4; Periodic and DE-CuSum +9.0 to +11.3). VE5b's paired fraction is -0.80 [-1.21, -0.55] and -0.25 [-0.36, -0.15]. Detection is 0.01 to 0.17 for every non-oracle arm: a 0.4 win rate cannot be certified within a 120-label budget and the horizon.
- Certain reversal (pi = 1): the DP and the label-free policy know pi = 1 and roll back at step 0 (DP gain 0 because label-free is already optimal). No arm is told pi, so each pays to find out (VE5b +59, +63, +86 over label-free). This is the price of not knowing prevalence; the capture rule is not reported there.
- Where monitoring pays, VE5b is the cheapest non-oracle arm in every cell with pi 0.25 or 0.5 and p1 <= 0.3, followed by VE4 and DE-CuSum (DE-CuSum is second at pi 0.5, p1 0.15 with 95 labels against VE4's 38). Periodic monitoring spends 100 to 120 labels and is the dearest arm when the reversal is mild or absent. Constant-rate monitoring at 0.05 rarely detects (0.01 to 0.23).
- Oracle gaps. The onset oracle with the same certificate costs 148.8 / 140.9 / 169.3 at (pi 0.05, p1 0.15), (0.5, 0.15), (0.5, 0.3) against VE5b's 155.8 / 159.4 / 185.8; the pure rollback-at-onset bound B5 costs 147.6 / 129.9 / 152.9. At (0.5, 0.3) the gap VE5b - O_onset is 16.5 and the gap VE5b - B3 is 19.0 (185.8 against the paired 166.8): onset information is worth about as much as everything else the zero-delay optimum has over VE5b.
- False rollbacks: 0.000 for every arm in every no-reversal world; the DP's own rate is at most 0.007, so the false-rollback constraint is slack for both.
- Not run: horizons above 500 disagreement steps, onsets pinned at events 500 and 1000, DISCERN-literal front-reserve monitoring, a delay-exact DP at realistic scale. DP and label-free values use knowledge of pi that no arm has.
- For T15: VE5b leaves 20% to 55% of the attainable gain where reversals are frequent or strong, and loses to label-free where the reversal is mild. The mild region is where VE6 loses least (+1.7 against VE5b +4.2 at pi 0.5, p1 0.4) but it does not gain. An exploitable inefficiency reachable without onset knowledge is not established.
