# T77 results: within-stream chronological split

128 cells, 8 families (beijing, insects, usp_Airlines, usp_Electricity, usp_ForestCoverType, usp_PokerHand, usp_Powersupply, usp_Rialto); test episodes per family [62, 68, 5, 3, 4, 7, 4, 4]; VE5b pays in 36, harmful in 65; cells with n_rev < 2: 8.

## ucb

Area 0.891 (5th pct 0.836); on cells with defined UCB 0.962; intervals above 9; point savings above 11; payers with value <= 5: 0 of 14; within onset: immediate 0.861, uniform 0.893, late 0.889

Coverage of the oracle on cells with defined UCB: 84 of 120.

| band | cells | pays | harmful | families |
|---|---|---|---|---|
| <=0 | 2 | 0 | 2 | 1 |
| (0,5] | 12 | 0 | 12 | 5 |
| (5,20] | 31 | 0 | 27 | 8 |
| (20,80] | 45 | 9 | 20 | 7 |
| >80 | 38 | 27 | 4 | 6 |

## plugin

Area 0.953 (5th pct 0.878); on cells with defined UCB 0.972; intervals above 11; point savings above 14; payers with value <= 5: 1 of 41; within onset: immediate 0.914, uniform 0.995, late 0.957

Coverage of the oracle on cells with defined UCB: 42 of 120.

| band | cells | pays | harmful | families |
|---|---|---|---|---|
| <=0 | 4 | 0 | 3 | 2 |
| (0,5] | 37 | 1 | 31 | 6 |
| (5,20] | 34 | 0 | 25 | 7 |
| (20,80] | 37 | 19 | 6 | 7 |
| >80 | 16 | 16 | 0 | 3 |

## oracle

Area 0.940 (5th pct 0.886); on cells with defined UCB 0.945; intervals above 0; point savings above 1; payers with value <= 5: 0 of 36; within onset: immediate 0.932, uniform 0.945, late 0.983

| band | cells | pays | harmful | families |
|---|---|---|---|---|
| <=0 | 1 | 0 | 1 | 1 |
| (0,5] | 35 | 0 | 31 | 5 |
| (5,20] | 34 | 2 | 20 | 7 |
| (20,80] | 32 | 11 | 13 | 5 |
| >80 | 26 | 23 | 0 | 3 |

## blind

Area 0.909 (5th pct 0.838); on cells with defined UCB 0.916; intervals above 5; point savings above 7; payers with value <= 5: 0 of 19; within onset: immediate 0.948, uniform 0.985, late 0.983

| band | cells | pays | harmful | families |
|---|---|---|---|---|
| <=0 | 4 | 0 | 4 | 2 |
| (0,5] | 15 | 0 | 15 | 3 |
| (5,20] | 38 | 2 | 25 | 5 |
| (20,80] | 39 | 9 | 17 | 6 |
| >80 | 32 | 25 | 4 | 3 |

## blind_hat

Area 0.903 (5th pct 0.818); on cells with defined UCB 0.916; intervals above 5; point savings above 8; payers with value <= 5: 1 of 25; within onset: immediate 0.930, uniform 0.993, late 0.983

| band | cells | pays | harmful | families |
|---|---|---|---|---|
| <=0 | 5 | 0 | 4 | 3 |
| (0,5] | 20 | 1 | 15 | 4 |
| (5,20] | 32 | 1 | 23 | 4 |
| (20,80] | 37 | 7 | 19 | 6 |
| >80 | 34 | 27 | 4 | 3 |

## oracle_tb

Area 0.950 (5th pct 0.911); on cells with defined UCB 0.957; intervals above 0; point savings above 1; payers with value <= 5: 0 of 46; within onset: immediate 0.943, uniform 0.950, late 0.983

| band | cells | pays | harmful | families |
|---|---|---|---|---|
| <=0 | 2 | 0 | 2 | 1 |
| (0,5] | 44 | 0 | 39 | 5 |
| (5,20] | 27 | 2 | 13 | 6 |
| (20,80] | 31 | 12 | 11 | 5 |
| >80 | 24 | 22 | 0 | 3 |

## oracle_tb_budget

Area 0.950 (5th pct 0.911); on cells with defined UCB 0.957; intervals above 0; point savings above 1; payers with value <= 5: 0 of 46; within onset: immediate 0.943, uniform 0.950, late 0.983

| band | cells | pays | harmful | families |
|---|---|---|---|---|
| <=0 | 2 | 0 | 2 | 1 |
| (0,5] | 44 | 0 | 39 | 5 |
| (5,20] | 27 | 2 | 13 | 6 |
| (20,80] | 31 | 12 | 11 | 5 |
| >80 | 24 | 22 | 0 | 3 |

## ucb_mis

Area 0.665 (5th pct 0.483); on cells with defined UCB 0.710; intervals above 9; point savings above 15; payers with value <= 5: 0 of 6; within onset: immediate 0.636, uniform 0.717, late 0.778

Coverage of the oracle on cells with defined UCB: 78 of 120.

| band | cells | pays | harmful | families |
|---|---|---|---|---|
| <=0 | 3 | 0 | 3 | 1 |
| (0,5] | 3 | 0 | 2 | 2 |
| (5,20] | 27 | 4 | 18 | 6 |
| (20,80] | 52 | 15 | 27 | 8 |
| >80 | 43 | 17 | 15 | 8 |

## Paired differences of area (family bootstrap 95 percent interval)

- ucb minus blind: -0.018 [-0.110, +0.103]
- plugin minus blind: +0.044 [-0.014, +0.110]
- ucb minus blind_hat: -0.012 [-0.094, +0.112]
- plugin minus blind_hat: +0.050 [+0.014, +0.111]

## Decision value at cut 20 (mean VE5b saving per cell, all cells)

- always: reserves in 128 cells, mean saving 26.89
- never: reserves in 0 cells, mean saving 0.00
- blind > 20: reserves in 71 cells, mean saving 29.00
- plug-in > 20: reserves in 53 cells, mean saving 30.85
- UCB > 20: reserves in 83 cells, mean saving 29.64
- oracle bound > 20: reserves in 58 cells, mean saving 29.75
- UCB > 20 minus always: +2.75 [+1.25, +4.40]
- UCB > 20 minus blind > 20: +0.65 [-0.67, +2.46]
- plug-in > 20 minus always: +3.96 [+1.85, +6.31]

Budget restriction changes the timing bound in 0 cells.
