# T66 results: eight new natural-drift families (T51 four, T62 two, T66 two)

Protocol: T51, T62 and T66 protocols. Runs: T51_RUNS, T62_RUNS, T66_RUNS. Existing 11 families from T28_RUNS.jsonl.gz.

| family | rows | eligible episodes | loose | main | strict | mean matched cost change on main-reversal episodes | on stable episodes |
|---|---|---|---|---|---|---|---|
| metro_uci492 | 48204 | 14 | 2 | 1 | 1 | 0.0 | 4.5 |
| tetouan_uci849 | 52416 | 18 | 1 | 0 | 0 | n/a | 3.7 |
| steel_uci851 | 35040 | 6 | 3 | 3 | 3 | 12.5 | 11.0 |
| bike_uci275 | 17379 | 6 | 0 | 0 | 0 | n/a | 1.0 |
| t62_household_uci235 | 2049280 | 20 | 0 | 0 | 0 | n/a | 63.0 |
| t62_occupancy_uci357 | 20560 | 5 | 2 | 2 | 2 | 154.6 | 0.1 |
| t66_gas_uci270 | 13910 | 4 | 0 | 0 | 0 | n/a | 2.6 |
| t66_dodgers_uci157 | 47497 | 12 | 10 | 9 | 4 | -32.6 | 52.5 |

## Matched break-even (VE5b minus Stop-matched; c_q 0.05, c_s 5)

| sample | definition | weighting | episodes | pi* | g | e | prevalence |
|---|---|---|---|---|---|---|---|
| eight new families | loose | episode | 85 | 0.911 | 2.3 | 23.6 | 0.212 |
| eight new families | loose | family | 85 | 0.440 | 25.9 | 20.3 | 0.241 |
| eight new families | main | episode | 85 | 0.865 | 3.6 | 22.7 | 0.176 |
| eight new families | main | family | 85 | 0.340 | 33.6 | 17.3 | 0.215 |
| eight new families | strict | episode | 85 | 0.472 | 26.9 | 24.1 | 0.118 |
| eight new families | strict | family | 85 | 0.310 | 36.9 | 16.6 | 0.163 |
| registered 11 + eight new (19 families) | loose | episode | 464 | 0.541 | 7.4 | 8.7 | 0.127 |
| registered 11 + eight new (19 families) | loose | family | 464 | 0.504 | 18.8 | 19.1 | 0.222 |
| registered 11 + eight new (19 families) | main | episode | 464 | 0.453 | 9.9 | 8.2 | 0.084 |
| registered 11 + eight new (19 families) | main | family | 464 | 0.346 | 30.9 | 16.3 | 0.184 |
| registered 11 + eight new (19 families) | strict | episode | 464 | 0.241 | 26.8 | 8.5 | 0.052 |
| registered 11 + eight new (19 families) | strict | family | 464 | 0.254 | 41.9 | 14.3 | 0.086 |

Leave-one-family-out over the 19 families (main, episode weighting): prevalence below pi* in 19 of 19 folds; pi* range 0.259 to 0.812.

Family bootstrap (19 families, 4000 resamples): pi* minus prevalence, 5th percentile 0.045, share above zero 0.994.

Reading. Gas sensor drift (4 eligible episodes) shows no reversal. Dodgers loop sensor is the first family where reversals are common (9 of 12 episodes under the main definition, because a time-only model of vehicle counts drifts away from the incumbent's) and also the first where VE5b does worse than Stop-matched on them (mean saving -32.6 on reversal episodes, +52.5 extra cost on the other three), so the family supplies cost on both sides; its high prevalence comes with a negative gain, which the break-even formula cannot reward (g < 0 within the family). Pooled over 19 families the break-even is 0.453 against prevalence 0.084 (episode weighting, main), the margin holds in 19 of 19 leave-one-family-out folds (break-even 0.259 to 0.812), and the 5th percentile of the family-bootstrap margin is 0.045. With family weighting the margin is 0.346 against 0.184. 19 matched families is still short of the 20 targeted.
