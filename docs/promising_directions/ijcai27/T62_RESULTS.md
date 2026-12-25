# T62 results: six new natural-drift families (T51 four, T62 two)

Protocol: T51_PROTOCOL.md, T62_PROTOCOL.md. Runs: T51_RUNS and T62_RUNS (seeds 700000-700049 and 720000-720049). Existing 11 families from T28_RUNS.jsonl.gz.

| family | rows | eligible episodes | loose | main | strict | mean matched cost change on main-reversal episodes | on stable episodes |
|---|---|---|---|---|---|---|---|
| metro_uci492 | 48204 | 14 | 2 | 1 | 1 | 0.0 | 4.5 |
| tetouan_uci849 | 52416 | 18 | 1 | 0 | 0 | n/a | 3.7 |
| steel_uci851 | 35040 | 6 | 3 | 3 | 3 | 12.5 | 11.0 |
| bike_uci275 | 17379 | 6 | 0 | 0 | 0 | n/a | 1.0 |
| t62_household_uci235 | 2049280 | 20 | 0 | 0 | 0 | n/a | 63.0 |
| t62_occupancy_uci357 | 20560 | 5 | 2 | 2 | 2 | 154.6 | 0.1 |

## Matched break-even (VE5b minus Stop-matched; c_q 0.05, c_s 5)

| sample | definition | weighting | episodes | pi* | g | e | prevalence |
|---|---|---|---|---|---|---|---|
| six new families | loose | episode | 69 | 0.354 | 42.4 | 23.2 | 0.116 |
| six new families | loose | family | 69 | 0.258 | 39.8 | 13.9 | 0.183 |
| six new families | main | episode | 69 | 0.281 | 57.8 | 22.6 | 0.087 |
| six new families | main | family | 69 | 0.199 | 55.7 | 13.9 | 0.162 |
| six new families | strict | episode | 69 | 0.281 | 57.8 | 22.6 | 0.087 |
| six new families | strict | family | 69 | 0.199 | 55.7 | 13.9 | 0.162 |
| registered 11 + six new (17 families) | loose | episode | 448 | 0.361 | 15.0 | 8.5 | 0.109 |
| registered 11 + six new (17 families) | loose | family | 448 | 0.420 | 22.9 | 16.5 | 0.199 |
| registered 11 + six new (17 families) | main | episode | 448 | 0.260 | 22.6 | 7.9 | 0.067 |
| registered 11 + six new (17 families) | main | family | 448 | 0.283 | 37.9 | 14.9 | 0.162 |
| registered 11 + six new (17 families) | strict | episode | 448 | 0.179 | 36.0 | 7.9 | 0.045 |
| registered 11 + six new (17 families) | strict | family | 448 | 0.205 | 50.7 | 13.1 | 0.077 |

Leave-one-family-out over the 17 families (main, episode weighting): prevalence below pi* in 17 of 17 folds; pi* range 0.186 to 0.448.

Family bootstrap (17 families, 4000 resamples): pi* minus prevalence, 5th percentile 0.025, share above zero 0.985.

Reading. Adding household power (20 eligible episodes, no reversal, but the mean cost change on stable episodes is +63.0: the frozen incumbent errs 75 percent of the time on this target because the power level drifts across years, so promotion is certain and monitoring is expensive there) and occupancy detection (5 episodes, 2 reversals with a mean saving of 154.6) leaves the conclusion unchanged: prevalence 0.067 against a break-even of 0.260 (episode weighting, main), the margin holds in 17 of 17 leave-one-family-out folds, and the 5th percentile of the family-bootstrap margin falls to 0.025 (from 0.036 with 15 families). Family weighting gives prevalence 0.162 against 0.283. Household is a stress case for e (the cost of monitoring when nothing reverses), not a typical family, and the margin is thinner than in the 15-family analysis. 17 matched families is still short of the 20 targeted.
