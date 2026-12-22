# T13 break-even prevalence (VE5b against stop-at-verdict, natural drift)

Episodes: 379 over 11 source families (the D2, D3 and D4 runs; the spliced streams have no natural ground truth). Reversal = main definition (T11). Costs recomputed at the stated prices from the stored cost, labels and switches (stored runs used c_q 0.05 and c_s 5). pi* = e / (g + e); g = saving per reversal episode, e = extra cost per non-reversal episode. Intervals: bootstrap over source families (pooled) or over episodes (within a family). Duration is not varied.

## Prices c_q 0.05, c_s 5.0

Pooled: gain per reversal episode g = +32.2, extra per non-reversal episode e = +8.2, break-even pi* = 0.204 [0.074, 0.846] (family bootstrap), observed prevalence 0.063; VE5b does not pay on average at these prices.

| family | episodes | reversal episodes | observed prevalence | g (saving per reversal) | e (extra per non-reversal) | pi* [95% CI over episodes] | prevalence above pi* |
|---|---|---|---|---|---|---|---|
| beijing | 150 | 12 | 0.080 | +30.6 | +1.5 | 0.048 [-0.476, 0.330] | yes |
| insects | 151 | 2 | 0.013 | +175.6 | +6.9 | 0.038 [-0.042, 0.122] | no |
| uci_appliances | 1 | 1 | 1.000 | +19.1 | +0.0 | 0.000 [0.000, 0.000] | yes |
| usp_Airlines | 11 | 0 | 0.000 | n/a | +18.0 | n/a (no reversal observed) | no |
| usp_Electricity | 9 | 2 | 0.222 | +23.6 | +36.6 | 0.608 [-2.417, 0.919] | no |
| usp_ForestCoverType | 8 | 0 | 0.000 | n/a | +9.5 | n/a (no reversal observed) | no |
| usp_NOAA | 2 | 0 | 0.000 | n/a | +0.0 | n/a (no reversal observed) | no |
| usp_PokerHand | 15 | 1 | 0.067 | +34.2 | +38.8 | 0.532 [-0.635, 0.744] | no |
| usp_Powersupply | 9 | 0 | 0.000 | n/a | +7.1 | n/a (no reversal observed) | no |
| usp_Rialto | 15 | 6 | 0.400 | -7.8 | +65.2 | nan [0.000, 0.993] | no |
| usp_SensorStream | 8 | 0 | 0.000 | n/a | -5.7 | n/a (no reversal observed) | no |

## Prices c_q 0.025, c_s 2.5

Pooled: gain per reversal episode g = +35.1, extra per non-reversal episode e = +7.4, break-even pi* = 0.174 [0.056, 0.853] (family bootstrap), observed prevalence 0.063; VE5b does not pay on average at these prices.

## Prices c_q 0.1, c_s 5.0

Pooled: gain per reversal episode g = +28.9, extra per non-reversal episode e = +10.3, break-even pi* = 0.262 [0.095, 0.830] (family bootstrap), observed prevalence 0.063; VE5b does not pay on average at these prices.

## Prices c_q 0.05, c_s 10.0

Pooled: gain per reversal episode g = +29.5, extra per non-reversal episode e = +7.8, break-even pi* = 0.210 [0.070, 0.828] (family bootstrap), observed prevalence 0.063; VE5b does not pay on average at these prices.

## Prices c_q 0.2, c_s 20.0

Pooled: gain per reversal episode g = +14.6, extra per non-reversal episode e = +13.2, break-even pi* = 0.476 [0.121, 0.907] (family bootstrap), observed prevalence 0.063; VE5b does not pay on average at these prices.

## Comparison with the corrected necessary condition (T01, Proposition 5')

Observed: pooled prevalence 0.063, mean reversal strength Delta = 2(loss share - 1/2) = 0.266. T01's smallest reversal strength at which any level-alpha monitor with c_q 0.05, rho 0.25, D 24, c_s 5 could beat stop-at-verdict (necessary condition, q0 = 1/2), by horizon H (events after promotion):

| H | Delta needed at pi = observed | at pi = 0.02 | at pi = 0.17 | Delta observed |
|---|---|---|---|---|
| 300 | 0.316 | 0.440 | 0.228 | 0.266 |
| 1000 | 0.179 | 0.279 | 0.102 | 0.266 |
| 3000 | 0.090 | 0.176 | 0.039 | 0.266 |

Reading: where the needed Delta exceeds the observed one, no monitor can pay at that prevalence regardless of design; the table reports where observed strength sits against the bound.

## Reading
- Pooled over the 11 families the break-even prevalence of VE5b against stop-at-verdict is 0.20 (interval 0.07 to 0.85 over families) at the stored prices and 0.17 to 0.48 across the price grid, against an observed prevalence of 0.063: VE5b does not pay on average on natural drift at any price pair tried. The ranking of prices behaves as expected (cheaper labels and switches lower pi*; 4x prices raise it to 0.48). Gain per reversal episode is +32 against +8 extra per non-reversal episode.
- Per family the picture is mixed: Beijing (prevalence 0.080 above pi* 0.048) is the only family with enough reversal episodes where VE5b pays, and its interval is wide and not clipped at zero (negative lower limits come from resampling extra costs below zero, so they are not informative); Insects has two reversal episodes with a large gain (+176) and 149 stable episodes with a small extra (+6.9), pi* 0.038 against prevalence 0.013; Rialto has the highest prevalence (0.40) but VE5b loses in its reversal episodes (g = -7.8), so pi* is undefined there. Families with no reversal episode show only the extra cost. Counts of 0 to 2 reversal episodes make every family-level pi* an anecdote; only the pooled value carries a claim.
- Against the T01 necessary condition: the observed reversal strength (Delta = 0.27) clears the any-monitor threshold at the observed prevalence only for horizons of about 1000 events or more (0.18 at H = 1000, 0.09 at H = 3000) and fails at H = 300 (0.32). The windows here are 1000 events, so the bound does not rule out a gain; the measured failure to pay is therefore an efficiency and detectability limit of the policy and its 120 to 200 labels, not a consequence of the necessary condition.
- Duration was not varied: it needs re-simulation of the runs and is covered by the T01 horizon column.
