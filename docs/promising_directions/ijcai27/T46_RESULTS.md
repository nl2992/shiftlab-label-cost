# T46 matched-promotion break-even over prices (c_q rows, c_s columns); each cell: pi* [95% family bootstrap], g, e

| c_q \ c_s | 1.25 | 2.5 | 5.0 | 10.0 | 20.0 |
|---|---|---|---|---|---|
| 0.0125 | 0.16 [0.01, 0.74] | 0.17 [0.02, 0.76] | 0.18 [0.02, 0.80] | 0.21 [0.02, 0.86] | 0.28 [0.02, 0.93] |
| 0.025 | 0.19 [0.03, 0.77] | 0.20 [0.02, 0.78] | 0.21 [0.03, 0.83] | 0.24 [0.03, 0.92] | 0.33 [0.03, 0.91] |
| 0.05 | 0.25 [0.04, 0.85] | 0.26 [0.04, 0.93] | 0.28 [0.05, 0.95] | 0.32 [0.04, 0.97] | 0.44 [0.04, 0.92] |
| 0.1 | 0.40 [0.07, 0.96] | 0.41 [0.06, 0.97] | 0.44 [0.07, 0.96] | 0.51 [0.06, 0.95] | 0.72 [0.08, 0.93] |
| 0.2 | 0.84 [0.11, 0.95] | 0.87 [0.11, 0.94] | 0.95 [0.12, 0.95] | nan [0.11, 0.95] | nan [0.12, 0.95] |

Prevalence 0.063. Reproduction of T28 at (0.05, 5): pi* 0.278, g 13.9, e 5.4.
pi* range over the grid: 0.16 to 0.95. Price pairs with prevalence not below pi*: [(0.2, 10.0, nan), (0.2, 20.0, nan)].
Reading (preregistered): prevalence is below pi* except at the listed pairs; no robustness claim
