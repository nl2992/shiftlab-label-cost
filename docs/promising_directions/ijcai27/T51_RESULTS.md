# T51 results: four more natural-drift families

Protocol: T51_PROTOCOL.md. Runs: T51_RUNS.jsonl.gz (VE5b and Stop-matched, seeds 700000-700049, 4400 runs). Existing 11 families from T28_RUNS.jsonl.gz.

| family | rows | eligible episodes | loose | main | strict | mean matched cost change on main-reversal episodes | on stable episodes |
|---|---|---|---|---|---|---|---|
| metro_uci492 | 48204 | 14 | 2 | 1 | 1 | 0.0 | 4.5 |
| tetouan_uci849 | 52416 | 18 | 1 | 0 | 0 | n/a | 3.7 |
| steel_uci851 | 35040 | 6 | 3 | 3 | 3 | 12.5 | 11.0 |
| bike_uci275 | 17379 | 6 | 0 | 0 | 0 | n/a | 1.0 |

## Matched break-even (VE5b minus Stop-matched; c_q 0.05, c_s 5)

| sample | definition | weighting | episodes | pi* | g | e | prevalence |
|---|---|---|---|---|---|---|---|
| four new families | loose | episode | 44 | 0.452 | 5.0 | 4.1 | 0.136 |
| four new families | loose | family | 44 | 0.759 | 1.6 | 5.1 | 0.175 |
| four new families | main | episode | 44 | 0.303 | 9.4 | 4.1 | 0.091 |
| four new families | main | family | 44 | 0.446 | 6.2 | 5.0 | 0.143 |
| four new families | strict | episode | 44 | 0.303 | 9.4 | 4.1 | 0.091 |
| four new families | strict | family | 44 | 0.446 | 6.2 | 5.0 | 0.143 |
| registered 11 + four new (15 families) | loose | episode | 423 | 0.383 | 9.1 | 5.6 | 0.111 |
| registered 11 + four new (15 families) | loose | family | 423 | 0.569 | 10.9 | 14.4 | 0.199 |
| registered 11 + four new (15 families) | main | episode | 423 | 0.283 | 13.2 | 5.2 | 0.066 |
| registered 11 + four new (15 families) | main | family | 423 | 0.350 | 23.3 | 12.6 | 0.157 |
| registered 11 + four new (15 families) | strict | episode | 423 | 0.186 | 22.8 | 5.2 | 0.043 |
| registered 11 + four new (15 families) | strict | family | 423 | 0.242 | 33.4 | 10.6 | 0.060 |

Leave-one-family-out over the 15 families (main, episode weighting): prevalence below pi* in 15 of 15 folds; pi* range 0.211 to 0.693.

Family bootstrap (15 families, 4000 resamples): pi* minus prevalence, 5th percentile 0.036, share above zero 0.999.
