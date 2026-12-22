# T01 break-even tables (minimal Delta = 2 q1 - 1 for which the corrected necessary condition can hold)

Parameters: c_q 0.05, rho 0.25, D 24, c_s 5, alpha 0.05, g0 ell = 0 (valid for every detector). `vs stop, any monitor`: maximum over a <= alpha and P of the advantage over stop-at-verdict; at high pi this is the break-even of a label-free blind rollback (g (H - D) > c_s / pi), where the labels play no role; `label-free break-even`: c_s / (pi rho (H - D)), the Delta at which a rollback that uses no labels breaks even; the first column falls below it only where the label-spend term binds (pi <= 0.5) and equals it up to rounding at pi >= 0.8, where the bound cannot exclude buying a small amount of information; `P=0.8`: a = alpha, P = 0.8; `old`: superseded Proposition 5 at P = 0.8. NaN: no Delta <= 1 works.

## stable world q0=0.5

| pi | H | vs stop, any monitor | label-free break-even | vs stop, P=0.8 | old, P=0.8 |
|---|---|---|---|---|---|
| 0.05 | 300 | 0.339 | 1.000 | 0.418 | 0.431 |
| 0.05 | 1000 | 0.199 | 0.410 | 0.255 | 0.275 |
| 0.05 | 3000 | 0.106 | 0.134 | 0.171 | 0.188 |
| 0.25 | 300 | 0.195 | 0.290 | 0.252 | 0.266 |
| 0.25 | 1000 | 0.076 | 0.082 | 0.153 | 0.164 |
| 0.25 | 3000 | 0.027 | 0.027 | 0.102 | 0.111 |
| 0.5 | 300 | 0.132 | 0.145 | 0.209 | 0.217 |
| 0.5 | 1000 | 0.041 | 0.041 | 0.126 | 0.132 |
| 0.5 | 3000 | 0.013 | 0.013 | 0.084 | 0.088 |
| 0.8 | 300 | 0.090 | 0.091 | 0.188 | 0.191 |
| 0.8 | 1000 | 0.026 | 0.026 | 0.112 | 0.114 |
| 0.8 | 3000 | 0.008 | 0.008 | 0.075 | 0.076 |
| 1.0 | 300 | 0.072 | 0.072 | 0.179 | 0.179 |
| 1.0 | 1000 | 0.020 | 0.020 | 0.106 | 0.106 |
| 1.0 | 3000 | 0.007 | 0.007 | 0.071 | 0.071 |

## stable world q0=0.4

| pi | H | vs stop, any monitor | label-free break-even | vs stop, P=0.8 | old, P=0.8 |
|---|---|---|---|---|---|
| 0.05 | 300 | 0.243 | 1.000 | 0.329 | - |
| 0.05 | 1000 | 0.112 | 0.410 | 0.155 | - |
| 0.05 | 3000 | 0.050 | 0.134 | 0.075 | - |
| 0.25 | 300 | 0.137 | 0.290 | 0.166 | - |
| 0.25 | 1000 | 0.048 | 0.082 | 0.067 | - |
| 0.25 | 3000 | 0.017 | 0.027 | 0.027 | - |
| 0.5 | 300 | 0.106 | 0.145 | 0.130 | - |
| 0.5 | 1000 | 0.033 | 0.041 | 0.048 | - |
| 0.5 | 3000 | 0.011 | 0.013 | 0.018 | - |
| 0.8 | 300 | 0.086 | 0.091 | 0.114 | - |
| 0.8 | 1000 | 0.025 | 0.026 | 0.040 | - |
| 0.8 | 3000 | 0.008 | 0.008 | 0.015 | - |
| 1.0 | 300 | 0.072 | 0.072 | 0.108 | - |
| 1.0 | 1000 | 0.020 | 0.020 | 0.037 | - |
| 1.0 | 3000 | 0.007 | 0.007 | 0.014 | - |
