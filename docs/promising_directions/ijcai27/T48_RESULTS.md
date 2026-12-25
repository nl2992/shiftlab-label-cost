# T48 results: feasibility map and matched-risk comparison

Preregistration: T48_T49_PREREGISTRATION.md (c207c7d). Design: 128 Sobol cells, process immediate, alpha 0.05, 300 confirmation worlds per cell, paired bootstrap 95 percent intervals. Budgets 25 and 50 are not applicable (frozen VE5b reserves 80).

## Part A: Proposition 5 against measured savings

- Cells with V* <= 0: 9 of 128. Cells in which a certified arm pays there (violations): 0 [].
- Measured saving exceeded V* (lower interval end above the bound): 0 cells for VE5b.
- VE5b among the 119 cells with V* > 0: pays 60 (0.42 to 0.59), marginal 27, harmful 32.
- FixedRate among the 119 cells with V* > 0: pays 25 (0.15 to 0.29), marginal 18, harmful 76.

### VE5b by size of the bound

| V* band | cells | VE5b pays | marginal | harmful | median saving / V* |
|---|---|---|---|---|---|
| (0, 5] | 44 | 4 | 13 | 27 | -0.60 |
| (5, 20] | 26 | 11 | 10 | 5 | 0.20 |
| (20, 80] | 26 | 22 | 4 | 0 | 0.38 |
| (80, inf] | 23 | 23 | 0 | 0 | 0.85 |

- Cells with V* > 0 where no certified arm pays: 59 of 119. The onset oracle pays in 107 of the 119; the best blind rollback step pays in 24.
- Harmful VE5b cells overall: 41 of 128; FixedRate: 85.

Harmful cells concentrate where the bound is small (V* up to 5): the condition is necessary and in this design only informative when it is large; the size of V* separates the regimes.

## Part B: matched false-rollback comparison (24 cells with V* > 0, 600 confirmation worlds)

Price of validity = saving(native) minus saving(VE5b), cost units, paired; positive means the uncertified native detector saves more.

| alpha | cells | median price | IQR | native saves more in | native false rollback > alpha in | VE5b false rollback > alpha in | median detection native / VE5b |
|---|---|---|---|---|---|---|---|
| 0.01 | 24 | 0.45 | [-0.42, 10.02] | 14 | 3 | 0 | 1.00 / 0.90 |
| 0.025 | 24 | 0.01 | [-1.70, 10.98] | 12 | 3 | 0 | 1.00 / 0.93 |
| 0.05 | 24 | -0.19 | [-3.09, 9.58] | 10 | 0 | 0 | 1.00 / 0.94 |
| 0.1 | 24 | -0.43 | [-4.92, 6.40] | 9 | 2 | 0 | 1.00 / 0.94 |

False-rollback frequencies of VE5b are far below alpha (the certificate is conservative on these worlds), so at matched nominal alpha the native detector spends its risk and VE5b does not; the price column is therefore a price at equal nominal risk, not at equal realised risk.

Per-cell rows: T48_cells.json.
