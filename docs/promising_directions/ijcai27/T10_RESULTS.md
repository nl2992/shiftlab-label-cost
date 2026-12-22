# T10 results: final synthetic confirmation (fixed promotion), seeds 147000-147499

Frozen by T10_PREREGISTRATION.md; one run; nothing retuned. 500 worlds per scenario and arm, all worlds analysed. Cost is mean net cost +- SE; detection is among promoted reversal worlds; 'unnecessary' is the share of worlds with at least one rollback in an event without a reversal.

## S01_stable

| arm | cost | labels | post-promotion labels | detection | detection (all reversal worlds) | delay (events) | unnecessary rollback share | switches | exhausted | promoted |
|---|---|---|---|---|---|---|---|---|---|---|
| Stop | 211.7 +- 2.5 | 76 | 0 | nan | nan | nan | 0.000 | 0.87 | 0.00 | 0.87 |
| DISCERN_literal (own promotion; reference) | 197.8 +- 1.2 | 81 | 0 | nan | nan | nan | 0.000 | 0.98 | 0.02 | 0.98 |
| DISCERNmon | 213.6 +- 2.5 | 94 | 19 | nan | nan | nan | 0.000 | 0.87 | 0.00 | 0.87 |
| Periodic | 223.1 +- 2.3 | 190 | 114 | nan | nan | nan | 0.000 | 0.87 | 0.79 | 0.87 |
| Windowed (not alpha-allocated) | 223.1 +- 2.3 | 190 | 114 | nan | nan | nan | 0.000 | 0.87 | 0.79 | 0.87 |
| DECuSum | 220.4 +- 2.4 | 163 | 87 | nan | nan | nan | 0.000 | 0.87 | 0.10 | 0.87 |
| NativeDECuSum (native detector, not alpha-valid) | 234.8 +- 2.7 | 152 | 76 | nan | nan | nan | 0.140 | 1.01 | 0.06 | 0.87 |
| VE3 | 213.6 +- 2.5 | 95 | 19 | nan | nan | nan | 0.000 | 0.87 | 0.00 | 0.87 |
| VE4 | 214.2 +- 2.5 | 100 | 25 | nan | nan | nan | 0.000 | 0.87 | 0.00 | 0.87 |
| VE5b | 216.9 +- 2.4 | 128 | 52 | nan | nan | nan | 0.000 | 0.87 | 0.02 | 0.87 |
| VE6 | 213.8 +- 2.5 | 97 | 21 | nan | nan | nan | 0.000 | 0.87 | 0.00 | 0.87 |
| O_onset (oracle; diagnostic) | 211.7 +- 2.5 | 76 | 0 | nan | nan | nan | 0.000 | 0.87 | 0.00 | 0.87 |

## S02_weak_persistent

| arm | cost | labels | post-promotion labels | detection | detection (all reversal worlds) | delay (events) | unnecessary rollback share | switches | exhausted | promoted |
|---|---|---|---|---|---|---|---|---|---|---|
| Stop | 267.8 +- 0.8 | 76 | 0 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.00 | 0.87 |
| DISCERN_literal (own promotion; reference) | 270.0 +- 0.9 | 81 | 0 | 0.00 | 0.00 | nan | 0.000 | 0.98 | 0.02 | 0.98 |
| DISCERNmon | 269.7 +- 0.8 | 94 | 19 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.00 | 0.87 |
| Periodic | 279.2 +- 0.7 | 190 | 114 | 0.02 | 0.02 | 852 | 0.000 | 0.89 | 0.77 | 0.87 |
| Windowed (not alpha-allocated) | 279.1 +- 0.7 | 189 | 114 | 0.05 | 0.05 | 806 | 0.000 | 0.92 | 0.75 | 0.87 |
| DECuSum | 278.2 +- 0.7 | 188 | 112 | 0.08 | 0.07 | 656 | 0.000 | 0.94 | 0.74 | 0.87 |
| NativeDECuSum (native detector, not alpha-valid) | 248.5 +- 1.1 | 131 | 56 | 0.88 | 0.77 | 263 | 0.078 | 1.72 | 0.03 | 0.87 |
| VE3 | 271.2 +- 0.8 | 113 | 37 | 0.09 | 0.08 | 796 | 0.000 | 0.96 | 0.04 | 0.87 |
| VE4 | 274.6 +- 0.8 | 150 | 75 | 0.13 | 0.12 | 754 | 0.000 | 0.99 | 0.17 | 0.87 |
| VE5b | 275.7 +- 0.8 | 182 | 107 | 0.16 | 0.14 | 511 | 0.000 | 1.01 | 0.66 | 0.87 |
| VE6 | 270.1 +- 0.8 | 101 | 26 | 0.03 | 0.02 | 660 | 0.000 | 0.90 | 0.00 | 0.87 |
| O_onset (oracle; diagnostic) | 269.2 +- 0.9 | 175 | 99 | 0.33 | 0.29 | 336 | 0.000 | 1.16 | 0.61 | 0.87 |

## S03_strong_early

| arm | cost | labels | post-promotion labels | detection | detection (all reversal worlds) | delay (events) | unnecessary rollback share | switches | exhausted | promoted |
|---|---|---|---|---|---|---|---|---|---|---|
| Stop | 322.8 +- 2.2 | 76 | 0 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.00 | 0.87 |
| DISCERN_literal (own promotion; reference) | 326.4 +- 2.1 | 85 | 0 | 0.00 | 0.00 | nan | 0.000 | 0.89 | 0.11 | 0.89 |
| DISCERNmon | 323.7 +- 2.3 | 94 | 19 | 0.04 | 0.04 | 1152 | 0.000 | 0.91 | 0.00 | 0.87 |
| Periodic | 284.5 +- 2.1 | 152 | 77 | 0.89 | 0.77 | 853 | 0.000 | 1.64 | 0.09 | 0.87 |
| Windowed (not alpha-allocated) | 311.8 +- 2.4 | 172 | 97 | 0.50 | 0.44 | 982 | 0.000 | 1.31 | 0.40 | 0.87 |
| DECuSum | 263.2 +- 1.8 | 150 | 75 | 0.91 | 0.79 | 595 | 0.000 | 1.66 | 0.10 | 0.87 |
| NativeDECuSum (native detector, not alpha-valid) | 215.2 +- 0.8 | 102 | 27 | 0.95 | 0.83 | 181 | 0.042 | 1.74 | 0.00 | 0.87 |
| VE3 | 298.4 +- 2.2 | 124 | 48 | 0.75 | 0.65 | 997 | 0.000 | 1.52 | 0.02 | 0.87 |
| VE4 | 281.4 +- 2.1 | 134 | 58 | 0.93 | 0.80 | 866 | 0.000 | 1.67 | 0.03 | 0.87 |
| VE5b | 247.6 +- 1.7 | 141 | 66 | 0.93 | 0.81 | 439 | 0.000 | 1.68 | 0.08 | 0.87 |
| VE6 | 285.5 +- 2.2 | 123 | 48 | 0.72 | 0.62 | 786 | 0.000 | 1.49 | 0.00 | 0.87 |
| O_onset (oracle; diagnostic) | 226.7 +- 1.3 | 128 | 52 | 0.97 | 0.84 | 234 | 0.000 | 1.71 | 0.03 | 0.87 |

## S04_strong_middle

| arm | cost | labels | post-promotion labels | detection | detection (all reversal worlds) | delay (events) | unnecessary rollback share | switches | exhausted | promoted |
|---|---|---|---|---|---|---|---|---|---|---|
| Stop | 286.5 +- 1.0 | 76 | 0 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.00 | 0.87 |
| DISCERN_literal (own promotion; reference) | 293.8 +- 0.9 | 81 | 0 | 0.00 | 0.00 | nan | 0.000 | 0.98 | 0.02 | 0.98 |
| DISCERNmon | 288.4 +- 1.0 | 94 | 19 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.00 | 0.87 |
| Periodic | 291.3 +- 1.1 | 184 | 108 | 0.45 | 0.39 | 795 | 0.000 | 1.27 | 0.45 | 0.87 |
| Windowed (not alpha-allocated) | 290.2 +- 1.1 | 184 | 108 | 0.34 | 0.30 | 718 | 0.000 | 1.17 | 0.53 | 0.87 |
| DECuSum | 278.9 +- 1.2 | 178 | 102 | 0.57 | 0.49 | 589 | 0.000 | 1.37 | 0.40 | 0.87 |
| NativeDECuSum (native detector, not alpha-valid) | 226.4 +- 1.0 | 124 | 49 | 0.91 | 0.79 | 179 | 0.078 | 1.74 | 0.01 | 0.87 |
| VE3 | 282.5 +- 1.0 | 118 | 42 | 0.44 | 0.38 | 731 | 0.000 | 1.26 | 0.01 | 0.87 |
| VE4 | 277.0 +- 1.2 | 142 | 66 | 0.73 | 0.64 | 697 | 0.000 | 1.51 | 0.07 | 0.87 |
| VE5b | 258.8 +- 1.3 | 161 | 86 | 0.79 | 0.69 | 425 | 0.000 | 1.57 | 0.21 | 0.87 |
| VE6 | 284.3 +- 1.1 | 104 | 29 | 0.18 | 0.16 | 643 | 0.000 | 1.03 | 0.00 | 0.87 |
| O_onset (oracle; diagnostic) | 231.7 +- 1.1 | 128 | 53 | 0.96 | 0.84 | 236 | 0.000 | 1.72 | 0.04 | 0.87 |

## S05_strong_late

| arm | cost | labels | post-promotion labels | detection | detection (all reversal worlds) | delay (events) | unnecessary rollback share | switches | exhausted | promoted |
|---|---|---|---|---|---|---|---|---|---|---|
| Stop | 249.2 +- 1.2 | 76 | 0 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.00 | 0.87 |
| DISCERN_literal (own promotion; reference) | 245.8 +- 0.9 | 81 | 0 | 0.00 | 0.00 | nan | 0.000 | 0.98 | 0.02 | 0.98 |
| DISCERNmon | 251.1 +- 1.2 | 94 | 19 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.00 | 0.87 |
| Periodic | 260.6 +- 1.0 | 190 | 114 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.79 | 0.87 |
| Windowed (not alpha-allocated) | 260.4 +- 1.0 | 189 | 114 | 0.06 | 0.05 | 415 | 0.000 | 0.93 | 0.74 | 0.87 |
| DECuSum | 259.5 +- 1.1 | 181 | 105 | 0.08 | 0.07 | 416 | 0.000 | 0.95 | 0.38 | 0.87 |
| NativeDECuSum (native detector, not alpha-valid) | 239.5 +- 1.6 | 145 | 70 | 0.84 | 0.73 | 178 | 0.112 | 1.72 | 0.04 | 0.87 |
| VE3 | 251.1 +- 1.2 | 102 | 26 | 0.10 | 0.09 | 377 | 0.000 | 0.96 | 0.00 | 0.87 |
| VE4 | 252.2 +- 1.2 | 121 | 46 | 0.22 | 0.19 | 375 | 0.000 | 1.07 | 0.02 | 0.87 |
| VE5b | 254.1 +- 1.1 | 157 | 81 | 0.28 | 0.24 | 317 | 0.000 | 1.12 | 0.17 | 0.87 |
| VE6 | 251.2 +- 1.2 | 97 | 21 | 0.00 | 0.00 | 166 | 0.000 | 0.88 | 0.00 | 0.87 |
| O_onset (oracle; diagnostic) | 236.2 +- 1.4 | 129 | 53 | 0.93 | 0.81 | 225 | 0.000 | 1.69 | 0.04 | 0.87 |

## S06_gradual

| arm | cost | labels | post-promotion labels | detection | detection (all reversal worlds) | delay (events) | unnecessary rollback share | switches | exhausted | promoted |
|---|---|---|---|---|---|---|---|---|---|---|
| Stop | 275.1 +- 0.8 | 76 | 0 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.00 | 0.87 |
| DISCERN_literal (own promotion; reference) | 279.3 +- 0.9 | 81 | 0 | 0.00 | 0.00 | nan | 0.000 | 0.98 | 0.02 | 0.98 |
| DISCERNmon | 277.0 +- 0.8 | 94 | 19 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.00 | 0.87 |
| Periodic | 284.6 +- 0.8 | 188 | 112 | 0.22 | 0.19 | 712 | 0.000 | 1.07 | 0.63 | 0.87 |
| Windowed (not alpha-allocated) | 282.0 +- 0.9 | 186 | 110 | 0.26 | 0.23 | 624 | 0.000 | 1.10 | 0.59 | 0.87 |
| DECuSum | 278.1 +- 0.9 | 183 | 107 | 0.41 | 0.36 | 584 | 0.000 | 1.23 | 0.49 | 0.87 |
| NativeDECuSum (native detector, not alpha-valid) | 232.7 +- 1.2 | 134 | 58 | 0.87 | 0.76 | 205 | 0.102 | 1.73 | 0.02 | 0.87 |
| VE3 | 274.9 +- 0.8 | 114 | 38 | 0.31 | 0.27 | 642 | 0.000 | 1.15 | 0.01 | 0.87 |
| VE4 | 272.0 +- 0.9 | 140 | 65 | 0.60 | 0.53 | 618 | 0.000 | 1.40 | 0.06 | 0.87 |
| VE5b | 263.7 +- 1.1 | 169 | 93 | 0.64 | 0.56 | 426 | 0.000 | 1.44 | 0.30 | 0.87 |
| VE6 | 275.6 +- 0.8 | 100 | 24 | 0.08 | 0.07 | 529 | 0.000 | 0.94 | 0.00 | 0.87 |
| O_onset (oracle; diagnostic) | 245.8 +- 1.1 | 150 | 74 | 0.88 | 0.77 | 326 | 0.000 | 1.64 | 0.14 | 0.87 |

## S07_temporary_recovery

| arm | cost | labels | post-promotion labels | detection | detection (all reversal worlds) | delay (events) | unnecessary rollback share | switches | exhausted | promoted |
|---|---|---|---|---|---|---|---|---|---|---|
| Stop | 234.2 +- 1.7 | 76 | 0 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.00 | 0.87 |
| DISCERN_literal (own promotion; reference) | 226.7 +- 1.0 | 81 | 0 | 0.00 | 0.00 | nan | 0.000 | 0.98 | 0.02 | 0.98 |
| DISCERNmon | 236.0 +- 1.7 | 94 | 19 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.00 | 0.87 |
| Periodic | 245.6 +- 1.5 | 190 | 114 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.79 | 0.87 |
| Windowed (not alpha-allocated) | 245.8 +- 1.5 | 190 | 114 | 0.00 | 0.00 | 254 | 0.002 | 0.88 | 0.79 | 0.87 |
| DECuSum | 246.5 +- 1.6 | 185 | 109 | 0.02 | 0.02 | 276 | 0.006 | 0.89 | 0.54 | 0.87 |
| NativeDECuSum (native detector, not alpha-valid) | 291.4 +- 1.2 | 126 | 50 | 0.85 | 0.74 | 165 | 0.108 | 1.70 | 0.02 | 0.87 |
| VE3 | 236.8 +- 1.7 | 98 | 22 | 0.01 | 0.01 | 273 | 0.002 | 0.88 | 0.00 | 0.87 |
| VE4 | 239.6 +- 1.7 | 113 | 37 | 0.03 | 0.03 | 271 | 0.004 | 0.90 | 0.00 | 0.87 |
| VE5b | 256.7 +- 1.9 | 159 | 84 | 0.23 | 0.20 | 265 | 0.056 | 1.07 | 0.25 | 0.87 |
| VE6 | 237.3 +- 1.7 | 100 | 24 | 0.01 | 0.01 | 254 | 0.002 | 0.88 | 0.00 | 0.87 |
| O_onset (oracle; diagnostic) | 282.2 +- 1.5 | 136 | 60 | 0.76 | 0.66 | 192 | 0.050 | 1.53 | 0.21 | 0.87 |

## S08_multiple_reversals

| arm | cost | labels | post-promotion labels | detection | detection (all reversal worlds) | delay (events) | unnecessary rollback share | switches | exhausted | promoted |
|---|---|---|---|---|---|---|---|---|---|---|
| Stop | 241.5 +- 1.4 | 76 | 0 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.00 | 0.87 |
| DISCERN_literal (own promotion; reference) | 239.5 +- 1.3 | 85 | 0 | 0.00 | 0.00 | nan | 0.000 | 0.92 | 0.10 | 0.92 |
| DISCERNmon | 243.4 +- 1.4 | 94 | 19 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.00 | 0.87 |
| Periodic | 252.9 +- 1.2 | 189 | 114 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.78 | 0.87 |
| Windowed (not alpha-allocated) | 252.9 +- 1.2 | 189 | 114 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.79 | 0.87 |
| DECuSum | 252.4 +- 1.3 | 185 | 109 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.58 | 0.87 |
| NativeDECuSum (native detector, not alpha-valid) | 290.0 +- 1.4 | 130 | 55 | 0.70 | 0.61 | 459 | 0.386 | 1.52 | 0.12 | 0.87 |
| VE3 | 243.9 +- 1.4 | 98 | 22 | 0.00 | 0.00 | 113 | 0.002 | 0.87 | 0.00 | 0.87 |
| VE4 | 245.4 +- 1.4 | 113 | 37 | 0.00 | 0.00 | 134 | 0.002 | 0.87 | 0.00 | 0.87 |
| VE5b | 250.6 +- 1.3 | 161 | 86 | 0.01 | 0.01 | 100 | 0.004 | 0.87 | 0.27 | 0.87 |
| VE6 | 244.2 +- 1.4 | 100 | 25 | 0.00 | 0.00 | 128 | 0.002 | 0.87 | 0.00 | 0.87 |
| O_onset (oracle; diagnostic) | 262.8 +- 1.6 | 175 | 100 | 0.15 | 0.13 | 106 | 0.080 | 1.00 | 0.73 | 0.87 |

## S09_uncertain_onset

| arm | cost | labels | post-promotion labels | detection | detection (all reversal worlds) | delay (events) | unnecessary rollback share | switches | exhausted | promoted |
|---|---|---|---|---|---|---|---|---|---|---|
| Stop | 287.2 +- 1.6 | 76 | 0 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.00 | 0.87 |
| DISCERN_literal (own promotion; reference) | 291.2 +- 1.6 | 81 | 0 | 0.00 | 0.00 | nan | 0.000 | 0.97 | 0.03 | 0.97 |
| DISCERNmon | 289.0 +- 1.6 | 94 | 19 | 0.01 | 0.01 | 1176 | 0.000 | 0.88 | 0.00 | 0.87 |
| Periodic | 285.0 +- 1.4 | 179 | 103 | 0.43 | 0.37 | 822 | 0.000 | 1.25 | 0.47 | 0.87 |
| Windowed (not alpha-allocated) | 288.9 +- 1.6 | 182 | 106 | 0.33 | 0.29 | 756 | 0.000 | 1.16 | 0.53 | 0.87 |
| DECuSum | 273.6 +- 1.3 | 174 | 99 | 0.57 | 0.50 | 594 | 0.000 | 1.38 | 0.35 | 0.87 |
| NativeDECuSum (native detector, not alpha-valid) | 227.6 +- 1.2 | 124 | 49 | 0.90 | 0.79 | 183 | 0.078 | 1.74 | 0.01 | 0.87 |
| VE3 | 280.3 +- 1.4 | 117 | 41 | 0.45 | 0.40 | 799 | 0.000 | 1.27 | 0.01 | 0.87 |
| VE4 | 274.7 +- 1.4 | 138 | 63 | 0.67 | 0.59 | 720 | 0.000 | 1.46 | 0.06 | 0.87 |
| VE5b | 257.2 +- 1.3 | 158 | 82 | 0.75 | 0.65 | 419 | 0.000 | 1.53 | 0.18 | 0.87 |
| VE6 | 279.2 +- 1.4 | 107 | 31 | 0.25 | 0.22 | 720 | 0.000 | 1.09 | 0.00 | 0.87 |
| O_onset (oracle; diagnostic) | 232.7 +- 1.3 | 128 | 52 | 0.95 | 0.83 | 229 | 0.000 | 1.71 | 0.05 | 0.87 |

## S10_long_fixed_budget

| arm | cost | labels | post-promotion labels | detection | detection (all reversal worlds) | delay (events) | unnecessary rollback share | switches | exhausted | promoted |
|---|---|---|---|---|---|---|---|---|---|---|
| Stop | 1285.2 +- 1.7 | 76 | 0 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.00 | 0.87 |
| DISCERN_literal (own promotion; reference) | 1293.0 +- 1.6 | 81 | 0 | 0.00 | 0.00 | nan | 0.000 | 0.98 | 0.02 | 0.98 |
| DISCERNmon | 1282.5 +- 2.3 | 174 | 98 | 0.15 | 0.13 | 4023 | 0.000 | 1.01 | 0.30 | 0.87 |
| Periodic | 1273.1 +- 2.8 | 186 | 111 | 0.30 | 0.26 | 4077 | 0.000 | 1.13 | 0.62 | 0.87 |
| Windowed (not alpha-allocated) | 1262.5 +- 3.5 | 185 | 109 | 0.27 | 0.24 | 3541 | 0.000 | 1.11 | 0.62 | 0.87 |
| DECuSum | 1296.7 +- 1.7 | 190 | 114 | 0.00 | 0.00 | nan | 0.000 | 0.87 | 0.87 | 0.87 |
| NativeDECuSum (native detector, not alpha-valid) | 1279.3 +- 2.8 | 178 | 102 | 0.00 | 0.00 | nan | 0.138 | 1.01 | 0.74 | 0.87 |
| VE3 | 1255.0 +- 3.5 | 181 | 106 | 0.39 | 0.34 | 3747 | 0.000 | 1.21 | 0.50 | 0.87 |
| VE4 | 1251.5 +- 3.9 | 181 | 106 | 0.39 | 0.34 | 3653 | 0.000 | 1.22 | 0.53 | 0.87 |
| VE5b | 1295.0 +- 2.1 | 190 | 114 | 0.00 | 0.00 | 422 | 0.000 | 0.88 | 0.87 | 0.87 |
| VE6 | 1275.1 +- 2.8 | 175 | 99 | 0.23 | 0.20 | 3958 | 0.000 | 1.07 | 0.28 | 0.87 |
| O_onset (oracle; diagnostic) | 892.6 +- 7.1 | 129 | 53 | 0.97 | 0.85 | 240 | 0.000 | 1.72 | 0.04 | 0.87 |

## S11_long_proportional_budget

| arm | cost | labels | post-promotion labels | detection | detection (all reversal worlds) | delay (events) | unnecessary rollback share | switches | exhausted | promoted |
|---|---|---|---|---|---|---|---|---|---|---|
| Stop | 1294.3 +- 1.7 | 81 | 0 | 0.00 | 0.00 | nan | 0.000 | 1.00 | 0.00 | 1.00 |
| DISCERN_literal (own promotion; reference) | 1294.3 +- 1.7 | 81 | 0 | 0.00 | 0.00 | nan | 0.000 | 1.00 | 0.00 | 1.00 |
| DISCERNmon | 1286.4 +- 2.5 | 199 | 118 | 0.23 | 0.23 | 4118 | 0.000 | 1.23 | 0.00 | 1.00 |
| Periodic | 948.2 +- 2.0 | 616 | 535 | 1.00 | 1.00 | 944 | 0.000 | 2.00 | 0.00 | 1.00 |
| Windowed (not alpha-allocated) | 997.3 +- 4.9 | 659 | 578 | 0.98 | 0.98 | 1324 | 0.000 | 1.98 | 0.02 | 1.00 |
| DECuSum | 916.4 +- 1.8 | 445 | 363 | 1.00 | 1.00 | 797 | 0.000 | 2.00 | 0.00 | 1.00 |
| NativeDECuSum (native detector, not alpha-valid) | 901.9 +- 5.4 | 323 | 242 | 0.78 | 0.78 | 197 | 0.218 | 2.00 | 0.00 | 1.00 |
| VE3 | 971.2 +- 3.1 | 234 | 153 | 1.00 | 1.00 | 1558 | 0.000 | 2.00 | 0.00 | 1.00 |
| VE4 | 921.0 +- 2.2 | 246 | 165 | 1.00 | 1.00 | 1049 | 0.000 | 2.00 | 0.00 | 1.00 |
| VE5b | 881.7 +- 1.5 | 348 | 267 | 1.00 | 1.00 | 550 | 0.000 | 2.00 | 0.00 | 1.00 |
| VE6 | 1249.5 +- 4.4 | 206 | 125 | 0.37 | 0.37 | 3394 | 0.000 | 1.37 | 0.00 | 1.00 |
| O_onset (oracle; diagnostic) | 831.3 +- 1.4 | 143 | 62 | 1.00 | 1.00 | 247 | 0.000 | 2.00 | 0.00 | 1.00 |

## Confirmatory comparisons

### C1 value of monitoring (VE5b minus Stop, share of Stop cost)

| scenario | VE5b - Stop | share of Stop [95% CI] | claim (<= -8% and upper bound < 0) |
|---|---|---|---|
| S03_strong_early | -75.3 | -0.233 [-0.243, -0.223] | yes |
| S04_strong_middle | -27.7 | -0.097 [-0.105, -0.088] | yes |
| S05_strong_late | +4.9 | +0.020 [+0.017, +0.023] | no |
| S10_long_fixed_budget | +9.7 | +0.008 [+0.005, +0.009] | no |

### C2 cost ceiling in the stable world (S01)

| arm | cost - Stop, share of Stop [95% CI] | unnecessary rollback share [Clopper-Pearson 95%] | ceiling met (<= +10% and upper bound <= 0.05) |
|---|---|---|---|
| VE5b | +0.025 [+0.023, +0.027] | 0.000 [0.000, 0.007] | yes |
| VE3 | +0.009 [+0.009, +0.010] | 0.000 [0.000, 0.007] | yes |
| VE4 | +0.012 [+0.011, +0.012] | 0.000 [0.000, 0.007] | yes |
| DECuSum | +0.041 [+0.039, +0.044] | 0.000 [0.000, 0.007] | yes |
| Periodic | +0.054 [+0.051, +0.057] | 0.000 [0.000, 0.007] | yes |
| NativeDECuSum (native detector, not alpha-valid) | +0.109 [+0.091, +0.129] | 0.140 [0.111, 0.174] | no |
| DISCERNmon | +0.009 [+0.008, +0.009] | 0.000 [0.000, 0.007] | yes |
| Windowed (not alpha-allocated) | +0.054 [+0.051, +0.057] | 0.000 [0.000, 0.007] | yes |
| VE6 | +0.010 [+0.009, +0.011] | 0.000 [0.000, 0.007] | yes |

### C3 comparator gate (VE5b against the strongest non-oracle comparator)

| scenario | strongest comparator (lowest cost) | VE5b cost / comparator cost | paired diff share [95% CI] | labels ratio | detection VE5b / comparator | route | claim earned |
|---|---|---|---|---|---|---|---|
| S03_strong_early | NativeDECuSum | 247.6 / 215.2 | +0.150 [+0.138, +0.162] | 1.38 | 0.93 / 0.95 | - | no |
| S04_strong_middle | NativeDECuSum | 258.8 / 226.4 | +0.143 [+0.133, +0.154] | 1.30 | 0.79 / 0.91 | - | no |
| S05_strong_late | NativeDECuSum | 254.1 / 239.5 | +0.061 [+0.052, +0.070] | 1.08 | 0.28 / 0.84 | - | no |

Gate: earned in 0 of 3 scenarios, so the gate is **missed**. VE5b is reported as an illustrative heuristic, not as the best method; nothing is retuned.

### C4 direction check (VE5b minus Stop, exploratory)

| scenario | VE5b - Stop [95% CI] |
|---|---|
| S02_weak_persistent | +7.9 [+6.9, +8.8] |
| S06_gradual | -11.4 [-13.5, -9.5] |
| S07_temporary_recovery | +22.6 [+19.9, +25.1] |
| S08_multiple_reversals | +9.1 [+8.4, +9.9] |
| S09_uncertain_onset | -30.0 [-33.2, -26.7] |
| S11_long_proportional_budget | -412.6 [-415.8, -409.2] |

## Reading (written after the frozen analysis; the first two bullets are the confirmatory outcome, the rest is exploratory)
- Gate missed (0 of 3). The strongest non-oracle comparator in S03, S04 and S05 is the native DE-CuSum detector (cost 215.2 / 226.4 / 239.5 against VE5b's 247.6 / 258.8 / 254.1; VE5b is 15%, 14% and 6% dearer, intervals exclude 0). VE5b is therefore reported as an illustrative heuristic. Nothing was retuned.
- C1: monitoring pays by the preregistered margin in S03 (-23.3% of Stop cost) and S04 (-9.7%), not in S05 (+2.0%) or S10 (+0.8%). C2: every certificate-based arm stays within +10% of Stop in the stable world with zero unnecessary rollbacks in 500 worlds (upper bound 0.007); VE5b costs +2.5%. The native detector exceeds the false-rollback target on the final block: 0.140 in S01 (CP interval 0.111 to 0.174), 0.042 / 0.078 / 0.112 in S03 / S04 / S05, although h = 6 gave 0.00 on the 100 development worlds. The cause is a change of world family, not noise: h = 6 was calibrated on the T07 generator (promotion forced at event 0, mean label difference known, budget 120); on development seeds 140000-140099 under the T10 generator (natural promotion, estimated pre-promotion mean, budget 200) the same detector gives 0.10 (`t10_native_check.py`). h was not changed after the run. The native detector's cost advantage is bought with unvalidated false-rollback risk of 4% to 14%.
- Exploratory, not part of the gate: among the alpha-valid arms (VE3, VE4, VE5b, VE6, DECuSum, Periodic, DISCERNmon) VE5b is the cheapest non-oracle arm in S03 (247.6) and S04 (258.8); in S05 no monitoring arm beats Stop, and in the late-onset world only the native detector and the oracle do (detection 0.84 and 0.93 against VE5b's 0.28).
- C4 and the other scenarios: VE5b beats Stop in gradual deterioration (-11.4), uncertain onset (-30.0) and the proportional-budget long horizon (-412.6), and loses to Stop in weak persistent reversal (+7.9), temporary reversal with recovery (+22.6) and multiple short reversals (+9.1). The fixed-budget long horizon (S10) is a +9.7 loss (the 200-label budget is spread over 10000 events; whether it is spent before onset was not stored in the run file).
- Scope: fixed promotion only; DISCERN-literal is a reference with its own promotion (its cost is not comparable); 'Periodic' is also the random-acquisition arm. End-to-end comparisons are not rerun.

## Exploratory addendum (not part of the frozen gate; computed from the same run file, no new run)
The roadmap asks for comparable false-rollback constraints. The preregistered comparator set included the native detector, which does not meet that constraint on this block. Against the strongest level-alpha comparator (VE4, DECuSum, Periodic, DISCERNmon, Windowed): S03 DECuSum, VE5b cost lower by 5.9% [4.8%, 7.1%], detection 0.93 against 0.91, labels 141 against 150 (route a: earned); S04 VE4, lower by 6.6% [5.7%, 7.5%], detection 0.79 against 0.73, labels 161 against 142 (route a: earned); S05 DISCERNmon, VE5b is 1.2% dearer [1.0%, 1.5%] (not earned). So by the preregistered margins the gate would be met in 2 of 3 scenarios against level-alpha comparators, and missed against the native detector. Reported as exploratory: the confirmatory outcome stays "missed", and VE5b stays an illustrative heuristic.
