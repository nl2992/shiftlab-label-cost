# T61 results: sensitivity to the reference reversal strength

Preregistration: T61_PREREGISTRATION.md. 800 paired worlds per cell; frozen value p1_ref = 0.30 (arm VE5b).

## pi 0.5, true p1 0.15

| arm | saving | diff vs frozen [CI] | false rb | detection | labels |
|---|---|---|---|---|---|
| VE5b | 143.6 | +0.0 [+0.0, +0.0] | 0.000 | 1.00 | 43 |
| VE5b-pref_0.15 | 143.1 | -0.5 [-2.1, +1.3] | 0.000 | 1.00 | 35 |
| VE5b-pref_0.2 | 144.4 | +0.8 [-0.7, +2.3] | 0.000 | 1.00 | 37 |
| VE5b-pref_0.4 | 141.5 | -2.1 [-3.8, -0.4] | 0.000 | 1.00 | 54 |
| VE5b-pref_0.5 | 137.1 | -6.6 [-8.2, -4.9] | 0.000 | 1.00 | 89 |

## pi 0.5, true p1 0.35

| arm | saving | diff vs frozen [CI] | false rb | detection | labels |
|---|---|---|---|---|---|
| VE5b | 35.1 | +0.0 [+0.0, +0.0] | 0.000 | 0.92 | 77 |
| VE5b-pref_0.15 | 34.1 | -1.1 [-3.1, +0.8] | 0.000 | 0.93 | 70 |
| VE5b-pref_0.2 | 34.7 | -0.4 [-2.3, +1.6] | 0.000 | 0.92 | 71 |
| VE5b-pref_0.4 | 34.4 | -0.8 [-2.5, +0.9] | 0.000 | 0.94 | 91 |
| VE5b-pref_0.5 | 30.9 | -4.3 [-6.2, -2.3] | 0.000 | 0.93 | 125 |

## pi 0.1, true p1 0.15

| arm | saving | diff vs frozen [CI] | false rb | detection | labels |
|---|---|---|---|---|---|
| VE5b | 26.2 | +0.0 [+0.0, +0.0] | 0.000 | 1.00 | 55 |
| VE5b-pref_0.15 | 27.8 | +1.5 [+0.8, +2.3] | 0.000 | 1.00 | 42 |
| VE5b-pref_0.2 | 27.2 | +1.0 [+0.2, +1.7] | 0.000 | 1.00 | 46 |
| VE5b-pref_0.4 | 24.2 | -2.0 [-2.8, -1.3] | 0.000 | 1.00 | 74 |
| VE5b-pref_0.5 | 17.2 | -9.0 [-9.9, -8.2] | 0.000 | 1.00 | 140 |

## pi 0.1, true p1 0.35

| arm | saving | diff vs frozen [CI] | false rb | detection | labels |
|---|---|---|---|---|---|
| VE5b | 2.1 | +0.0 [+0.0, +0.0] | 0.000 | 0.97 | 61 |
| VE5b-pref_0.15 | 2.7 | +0.7 [-0.3, +1.6] | 0.000 | 0.91 | 49 |
| VE5b-pref_0.2 | 3.2 | +1.1 [+0.4, +1.8] | 0.000 | 0.97 | 51 |
| VE5b-pref_0.4 | -0.2 | -2.2 [-2.9, -1.5] | 0.000 | 0.97 | 81 |
| VE5b-pref_0.5 | -6.9 | -9.0 [-9.8, -8.2] | 0.000 | 0.96 | 150 |

Reading. Level is untouched by the choice of p1_ref (false rollback 0.000 everywhere, as the validity argument says it must be: p1_ref only shapes when labels are bought). Misspecifying it low (0.15 to 0.20) changes the saving by at most 1.5 in either direction, and a high value (0.40 to 0.50) costs 0.4 to 9.0 because the ramp then buys many more labels (up to 150 against 61). The frozen 0.30 is neither best nor worst. Adaptive reservation was not implemented; the reserve ablation of T57 (reserve 0 and 100 within noise) is the only evidence on it.
