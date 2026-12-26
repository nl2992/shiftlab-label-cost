# T76 results: chronological pilot, frozen upper confidence bound, held-out test

128 cells, 8 families, 150 test worlds per cell; VE5b pays in 30, harmful in 73; cells with n_rev < 2: 4.

## (b) frozen upper confidence bound

Area 0.931; family bootstrap 5th percentile 0.878; intervals above 0; point savings above 2; payers with value <= 5: 0 of 12 cells.

Coverage of the oracle: 86 of 128 cells at or above it; mean ratio to oracle among finite values 1.88.

| band | cells | pays | harmful | families |
|---|---|---|---|---|
| <=0 | 2 | 0 | 2 | 1 |
| (0,5] | 10 | 0 | 9 | 6 |
| (5,20] | 35 | 0 | 34 | 8 |
| (20,80] | 52 | 10 | 25 | 8 |
| >80 | 29 | 20 | 3 | 7 |

## (a) plug-in from the pilot

Area 0.960; family bootstrap 5th percentile 0.921; intervals above 2; point savings above 4; payers with value <= 5: 0 of 32 cells.

Coverage of the oracle: 47 of 128 cells at or above it; mean ratio to oracle among finite values 0.96.

| band | cells | pays | harmful | families |
|---|---|---|---|---|
| <=0 | 2 | 0 | 2 | 1 |
| (0,5] | 30 | 0 | 27 | 7 |
| (5,20] | 50 | 2 | 34 | 8 |
| (20,80] | 33 | 15 | 10 | 6 |
| >80 | 13 | 13 | 0 | 3 |

## (c) oracle (true pi, test-half paths)

Area 0.858; family bootstrap 5th percentile 0.724; intervals above 0; point savings above 0; payers with value <= 5: 0 of 28 cells.

| band | cells | pays | harmful | families |
|---|---|---|---|---|
| <=0 | 0 | 0 | 0 | 0 |
| (0,5] | 28 | 0 | 25 | 5 |
| (5,20] | 33 | 3 | 21 | 6 |
| (20,80] | 46 | 13 | 26 | 6 |
| >80 | 21 | 14 | 1 | 5 |

## (d) timing-blind comparator

Area 0.865; family bootstrap 5th percentile 0.753; intervals above 2; point savings above 2; payers with value <= 5: 0 of 19 cells.

| band | cells | pays | harmful | families |
|---|---|---|---|---|
| <=0 | 4 | 0 | 4 | 2 |
| (0,5] | 15 | 0 | 13 | 3 |
| (5,20] | 35 | 2 | 25 | 4 |
| (20,80] | 43 | 8 | 22 | 6 |
| >80 | 31 | 20 | 9 | 4 |

## (e) timing bound, unrestricted (oracle paths)

Area 0.919; family bootstrap 5th percentile 0.827; intervals above 0; point savings above 0; payers with value <= 5: 0 of 41 cells.

| band | cells | pays | harmful | families |
|---|---|---|---|---|
| <=0 | 2 | 0 | 2 | 1 |
| (0,5] | 39 | 0 | 34 | 6 |
| (5,20] | 36 | 3 | 25 | 7 |
| (20,80] | 36 | 13 | 12 | 6 |
| >80 | 15 | 14 | 0 | 4 |

## (e) timing bound, budget-restricted

Area 0.919; family bootstrap 5th percentile 0.827; intervals above 0; point savings above 0; payers with value <= 5: 0 of 41 cells.

| band | cells | pays | harmful | families |
|---|---|---|---|---|
| <=0 | 2 | 0 | 2 | 1 |
| (0,5] | 39 | 0 | 34 | 6 |
| (5,20] | 36 | 3 | 25 | 7 |
| (20,80] | 36 | 13 | 12 | 6 |
| >80 | 15 | 14 | 0 | 4 |

Budget restriction: bound falls by more than 1 in 0 cells, maximum fall 0.00, never negative: True.
