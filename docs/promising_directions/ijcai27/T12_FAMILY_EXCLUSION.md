# T12 family-exclusion and leave-one-family-out (existing data, no new runs)

Cost difference VE5b minus reference, averaged within file, then within family (file means), then across families. Negative favours VE5b. Families: Beijing air-quality stations are one family in every source; Insects is one family; each USP dataset is its own family; electricity meters are one family. 'DS' = equal weight per file, 'EQ' = equal weight per family; intervals bootstrap over families (4000 draws) and are undefined with fewer than two families.
Decision rule (fixed in the script before the output was read): robust / concentrated / driven by one family / null as defined in `decide()`.

## spliced

| reference | files | families | DS mean | EQ mean [95% CI] | median over files | win rate over files | EQ excluding largest family | worst leave-one-family-out | reading |
|---|---|---|---|---|---|---|---|---|---|
| fr80_q05 | 19 | 7 | -27.85 | -60.47 [-130.56, -14.33] | -4.08 | 0.68 | -28.67 | -28.67 | robust (sign stable, family interval excludes 0) |
| VE3b | 19 | 7 | -15.26 | -32.97 [-67.70, -9.43] | -3.97 | 0.68 | -17.11 | -17.11 | robust (sign stable, family interval excludes 0) |
| VE3 | 19 | 7 | -23.96 | -52.28 [-109.66, -13.75] | -4.11 | 0.68 | -25.70 | -25.70 | robust (sign stable, family interval excludes 0) |

## insects

| reference | files | families | DS mean | EQ mean [95% CI] | median over files | win rate over files | EQ excluding largest family | worst leave-one-family-out | reading |
|---|---|---|---|---|---|---|---|---|---|
| fr80_q05 | 10 | 1 | -1.18 | -1.18 [+nan, +nan] | +0.20 | 0.20 | +nan | -1.18 | concentrated (sign stable, family interval includes 0) |
| VE3b | 10 | 1 | -0.63 | -0.63 [+nan, +nan] | +0.10 | 0.20 | +nan | -0.63 | null (|equal-family mean| <= 1) |
| VE3 | 10 | 1 | -1.07 | -1.07 [+nan, +nan] | +0.19 | 0.20 | +nan | -1.07 | concentrated (sign stable, family interval includes 0) |
| P7s_stop | 10 | 1 | +4.13 | +4.13 [+nan, +nan] | +2.89 | 0.30 | +nan | +4.13 | concentrated (sign stable, family interval includes 0) |
| discern_literal | 10 | 1 | +2.06 | +2.06 [+nan, +nan] | +0.07 | 0.50 | +nan | +2.06 | concentrated (sign stable, family interval includes 0) |

## usp

| reference | files | families | DS mean | EQ mean [95% CI] | median over files | win rate over files | EQ excluding largest family | worst leave-one-family-out | reading |
|---|---|---|---|---|---|---|---|---|---|
| fr80_q05 | 8 | 8 | +15.03 | +15.03 [+0.98, +33.78] | +0.68 | 0.12 | +8.87 | +8.87 | robust (sign stable, family interval excludes 0) |
| VE3b | 8 | 8 | +14.34 | +14.34 [+0.85, +32.60] | +0.49 | 0.00 | +8.29 | +8.29 | robust (sign stable, family interval excludes 0) |
| VE3 | 8 | 8 | +15.13 | +15.13 [+1.29, +34.09] | +0.64 | 0.00 | +9.02 | +9.02 | robust (sign stable, family interval excludes 0) |
| P7s_stop | 8 | 8 | +16.03 | +16.03 [+5.26, +26.81] | +13.72 | 0.12 | +12.28 | +12.28 | robust (sign stable, family interval excludes 0) |
| discern_literal | 8 | 8 | +24.22 | +24.22 [+6.27, +45.52] | +14.26 | 0.25 | +16.57 | +16.57 | robust (sign stable, family interval excludes 0) |

## uci

| reference | files | families | DS mean | EQ mean [95% CI] | median over files | win rate over files | EQ excluding largest family | worst leave-one-family-out | reading |
|---|---|---|---|---|---|---|---|---|---|
| fr80_q05 | 13 | 2 | +2.21 | +1.20 [+0.00, +2.40] | +1.35 | 0.15 | +0.00 | +0.00 | driven by one family (sign flips under leave-one-family-out) |
| VE3b | 13 | 2 | +2.04 | +1.10 [+0.00, +2.20] | +1.30 | 0.08 | +0.00 | +0.00 | driven by one family (sign flips under leave-one-family-out) |
| VE3 | 13 | 2 | +2.18 | +1.18 [+0.00, +2.37] | +1.33 | 0.15 | +0.00 | +0.00 | driven by one family (sign flips under leave-one-family-out) |
| P7s_stop | 13 | 2 | -2.43 | -10.06 [-19.07, -1.05] | -5.08 | 0.54 | -1.05 | -1.05 | robust (sign stable, family interval excludes 0) |
| discern_literal | 13 | 2 | +4.60 | +1.00 [-3.25, +5.25] | +2.59 | 0.23 | -3.25 | -3.25 | null (|equal-family mean| <= 1) |


## Reading
- Sign by source, against the front-reserve monitor (fr80_q05): spliced streams favour VE5b (equal-family mean -60.5, 7 families; the sign survives dropping any family and the interval excludes 0; the median file gains only 4.1 and 68% of files gain, so the mean is dominated by a few: dropping the largest family halves it to -28.7). Insects is a single family, with a mean of -1.2 and a median file at +0.2 (null). USP disfavours VE5b (+15.0, 8 families, interval [+1.0, +33.8]; 1 of 8 files favours VE5b). UCI favours the reference by +1.2 (2 families) and is not separable from zero.
- The same direction holds against stop-at-verdict where it exists: USP +16.0 (robust), Insects +4.1, UCI -10.1 (one family, Beijing, drives it; the two-family interval is degenerate).
- Cautions fixed by construction: UCI has two families and Insects one, so their intervals and leave-one-family-out entries carry no information; the 'driven by one family' label on UCI reflects that dropping either of two families empties the estimate, not a sign reversal of a real effect. Spliced and USP carry the family-level evidence (7 and 8 families).
- Takeaway for the manuscript: VE5b's natural-data advantage appears only on spliced streams (a synthetic reversal inserted into real data), where it is robust to family exclusion; on natural drift (USP, Insects, UCI) it is neutral or costs extra, consistent with the low reversal prevalence of T11. Forest plot: `paper/figs/family_forest.pdf`.
