# T75 results: semi-real screen test (spliced real loss paths)

128 cells over 8 families (beijing, insects, usp_Airlines, usp_Electricity, usp_ForestCoverType, usp_PokerHand, usp_Powersupply, usp_Rialto), 150 worlds each; VE5b pays in 28, harmful in 81.

## spend-free timing-aware (headline)

Area 0.983; family bootstrap 5th percentile 0.964; intervals above the bound 0; no positive value in 0 cells, payers among them 0.

| band | cells | pays | harmful | families |
|---|---|---|---|---|
| <=0 | 0 | 0 | 0 | 0 |
| (0,5] | 35 | 0 | 35 | 5 |
| (5,20] | 42 | 0 | 33 | 7 |
| (20,80] | 38 | 15 | 13 | 7 |
| >80 | 13 | 13 | 0 | 3 |

## timing-aware with spend bracket (q0 5th pct)

Area 0.984; family bootstrap 5th percentile 0.964; intervals above the bound 0; no positive value in 0 cells, payers among them 0.

| band | cells | pays | harmful | families |
|---|---|---|---|---|
| <=0 | 0 | 0 | 0 | 0 |
| (0,5] | 37 | 0 | 37 | 5 |
| (5,20] | 43 | 1 | 33 | 7 |
| (20,80] | 35 | 14 | 11 | 6 |
| >80 | 13 | 13 | 0 | 3 |

## Proposition 5 (family mean q0, reference)

Area 0.843; family bootstrap 5th percentile 0.758; intervals above the bound 13; no positive value in 32 cells, payers among them 0.

| band | cells | pays | harmful | families |
|---|---|---|---|---|
| <=0 | 32 | 0 | 31 | 4 |
| (0,5] | 31 | 2 | 23 | 5 |
| (5,20] | 24 | 6 | 13 | 5 |
| (20,80] | 38 | 18 | 13 | 4 |
| >80 | 3 | 2 | 1 | 1 |

