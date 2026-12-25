# T64 results: the screen across onset processes, with misestimated inputs and a spend-binding design

Preregistration: T64_PREREGISTRATION.md.

## geometric

Cells with a 95% interval above V*: 0. AUC(V*) 0.955, AUC(gross term) 0.952. VE5b pays in 42 of 128, harmful in 59.

| V* band | cells | VE5b pays | harmful |
|---|---|---|---|
| <=0 | 9 | 0 | 9 |
| (0,5] | 44 | 0 | 38 |
| (5,20] | 26 | 4 | 9 |
| (20,80] | 26 | 16 | 3 |
| >80 | 23 | 22 | 0 |

## uniform

Cells with a 95% interval above V*: 0. AUC(V*) 0.955, AUC(gross term) 0.953. VE5b pays in 38 of 128, harmful in 58.

| V* band | cells | VE5b pays | harmful |
|---|---|---|---|
| <=0 | 9 | 0 | 9 |
| (0,5] | 44 | 0 | 36 |
| (5,20] | 26 | 3 | 11 |
| (20,80] | 26 | 13 | 2 |
| >80 | 23 | 22 | 0 |

## late

Cells with a 95% interval above V*: 0. AUC(V*) 0.924, AUC(gross term) 0.923. VE5b pays in 9 of 128, harmful in 114.

| V* band | cells | VE5b pays | harmful |
|---|---|---|---|
| <=0 | 9 | 0 | 9 |
| (0,5] | 44 | 0 | 44 |
| (5,20] | 26 | 0 | 25 |
| (20,80] | 26 | 1 | 24 |
| >80 | 23 | 8 | 12 |

## gradual

Cells with a 95% interval above V*: 0. AUC(V*) 0.932, AUC(gross term) 0.929. VE5b pays in 33 of 128, harmful in 65.

| V* band | cells | VE5b pays | harmful |
|---|---|---|---|
| <=0 | 9 | 0 | 9 |
| (0,5] | 44 | 0 | 35 |
| (5,20] | 26 | 2 | 13 |
| (20,80] | 26 | 13 | 6 |
| >80 | 23 | 18 | 2 |

## temporary

Cells with a 95% interval above V*: 0. AUC(V*) nan, AUC(gross term) nan. VE5b pays in 0 of 128, harmful in 128.

| V* band | cells | VE5b pays | harmful |
|---|---|---|---|
| <=0 | 9 | 0 | 9 |
| (0,5] | 44 | 0 | 44 |
| (5,20] | 26 | 0 | 26 |
| (20,80] | 26 | 0 | 26 |
| >80 | 23 | 0 | 23 |

## multiple

Cells with a 95% interval above V*: 0. AUC(V*) nan, AUC(gross term) nan. VE5b pays in 0 of 128, harmful in 128.

| V* band | cells | VE5b pays | harmful |
|---|---|---|---|
| <=0 | 9 | 0 | 9 |
| (0,5] | 44 | 0 | 44 |
| (5,20] | 26 | 0 | 26 |
| (20,80] | 26 | 0 | 26 |
| >80 | 23 | 0 | 23 |

## markov

Cells with a 95% interval above V*: 21. AUC(V*) 0.771, AUC(gross term) 0.763. VE5b pays in 51 of 128, harmful in 62.

| V* band | cells | VE5b pays | harmful |
|---|---|---|---|
| <=0 | 9 | 0 | 9 |
| (0,5] | 44 | 9 | 29 |
| (5,20] | 26 | 13 | 12 |
| (20,80] | 26 | 12 | 7 |
| >80 | 23 | 17 | 5 |

## bursty

Cells with a 95% interval above V*: 0. AUC(V*) 0.963, AUC(gross term) 0.963. VE5b pays in 7 of 128, harmful in 110.

| V* band | cells | VE5b pays | harmful |
|---|---|---|---|
| <=0 | 9 | 0 | 9 |
| (0,5] | 44 | 0 | 44 |
| (5,20] | 26 | 0 | 23 |
| (20,80] | 26 | 0 | 23 |
| >80 | 23 | 7 | 11 |

## Misestimated inputs (immediate-onset T48 cells)

| perturbation | cells with V*>20 | of which VE5b paid | AUC |
|---|---|---|---|
| true | 49 | 45 | 0.946 |
| pi x0.5 | 34 | 33 | 0.948 |
| pi x2 | 63 | 52 | 0.941 |
| Delta -0.1 | 42 | 39 | 0.951 |
| Delta +0.1 | 55 | 48 | 0.937 |

## Spend-binding design (64 cells, rare reversals, short horizons, higher label prices)

VE5b pays in 2 of 64, harmful in 59. AUC(V*) 0.992; AUC(gross term) 0.984. Median share of the gross term removed by the spend term (cells with gross > 0): 0.88. Cells with V* <= 0: 26; with a 95% interval above V*: 0.

| V* band | cells | VE5b pays | harmful |
|---|---|---|---|
| <=0 | 26 | 0 | 26 |
| (0,5] | 33 | 0 | 32 |
| (5,20] | 4 | 1 | 1 |
| (20,80] | 1 | 1 | 0 |
| >80 | 0 | 0 | 0 |

Reading. Where the reversal persists once it starts (immediate, geometric, uniform, gradual onsets) VE5b pays in 23, 22, 22 and 18 of the 23 configurations with a bound above 80 and is harmful in none of them except gradual (2 cells); the bound is never beaten by an interval (0 cells) and ranks paying configurations with area 0.92 to 0.96. Where the reversal does not persist from the promotion (late, temporary, multiple, bursty) the premise of the bound fails: VE5b is harmful in 114, 128, 128 and 110 of 128 cells, and the onset oracle itself is negative for temporary and multiple reversals (T49). Markov onset breaks the bound's premise in another way (the reversal flips back): 21 cells have an interval above it. Misestimating pi by a factor 0.5 or 2 or Delta by 0.1 leaves 33 of 34, 52 of 63, 39 of 42 and 48 of 55 configurations above 20 paying (45 of 49 at the true inputs), so the screen tolerates errors of that size. In the 64 spend-binding cells the spend term removes a median 88 percent of the gross term, the bound is non-positive in 26 and no certified arm pays there, VE5b pays in 2 of 64 (both with a bound above 5), and the bound's area is 0.992 against 0.984 for the gross term: the full bound separates the cells where a reserve cannot pay from those where it can, and the gross term alone does so slightly less well.
