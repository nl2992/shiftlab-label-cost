# T58 results: structure of the zero-delay optimal policy

Preregistration: T58_PREREGISTRATION.md. H 120, B 20, q0 0.3, c_q 0.10, c_s 5, 401 belief points.

| pi | q1 | P1 threshold in z | P2a query region is an interval | P2b lower endpoint non-increasing in r | P3 rollback threshold non-decreasing in t (late half) | P4 labels never hurt | slices with a query | slices with a rollback |
|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.85 | 2260/2260 | 2240/2240 | 2057/2128 | 0.38 (53 steps) | True | 2240 | 113 |
| 0.05 | 0.7 | 2154/2160 | 2114/2120 | 1944/2014 | 0.64 (48 steps) | True | 2120 | 108 |
| 0.05 | 0.6 | 1900/1900 | 1840/1840 | 1748/1748 | 0.91 (35 steps) | True | 1840 | 95 |
| 0.25 | 0.85 | 2251/2260 | 2231/2240 | 2060/2128 | 0.38 (53 steps) | True | 2240 | 113 |
| 0.25 | 0.7 | 2131/2160 | 2091/2120 | 1821/2014 | 0.64 (48 steps) | True | 2120 | 108 |
| 0.25 | 0.6 | 1877/1900 | 1817/1840 | 1616/1748 | 0.91 (35 steps) | True | 1840 | 95 |
| 0.5 | 0.85 | 2247/2260 | 2227/2240 | 2085/2128 | 0.48 (53 steps) | True | 2240 | 113 |
| 0.5 | 0.7 | 2135/2160 | 2095/2120 | 1857/2014 | 0.70 (48 steps) | True | 2120 | 108 |
| 0.5 | 0.6 | 1875/1900 | 1815/1840 | 1529/1748 | 0.97 (35 steps) | True | 1840 | 95 |

Reading (6.3). Labels never hurt in the relaxed model (P4 holds in all nine cells), and the optimal action is monotone in the belief (continue, then query, then roll back) in 98.5 to 100 percent of the slices with more than one action (P1), with the query region an interval in 98 to 100 percent (P2a). That the query threshold falls with more labels in reserve (P2b) holds in 85 to 100 percent of comparisons, with most violations at pi 0.25 and 0.5, so it is a tendency, not a theorem. The rollback threshold rising late in the horizon (P3) holds in only 38 to 97 percent of steps (weakest at q1 0.85), so it is not supported as stated. The deployed VE5b mirrors P1 and P2a by construction (a floor of queries while the belief is low, a ramp when the Shiryaev-Roberts statistic rises, a rollback at the threshold) but is not derived from the DP.

## Items 6.1 and 6.2 from stored results (no new simulation; sources T26_A_DELAY_DP.md, T07_DP_RESULTS.md, T26_B_BOUND.md)
Under delay 24 the zero-delay optimum executed with a stale belief retains 0.48 to 0.91 of its zero-delay gain over the label-free policy (T26-A). VE5b realises a positive share of the degraded optimum's gain in 5 of 9 regimes (0.58 to 0.88; shares 0.66 at pi 0.05, p1 0.15, 0.88 and 0.58 at pi 0.25, 0.87 and 0.64 at pi 0.5) and a negative one in the other four (pi 0.05 with p1 0.3; all three regimes at p1 0.4), where the achievable gain is under 5. The exact delayed optimum is not computed except on tiny instances verified against brute force (dp_core.exact); the stale-belief policy gives a lower bound on the saving a delayed optimum can reach, so these shares are upper bounds on VE5b's efficiency. This is a limitation of the optimality-gap table, to be stated as such.
