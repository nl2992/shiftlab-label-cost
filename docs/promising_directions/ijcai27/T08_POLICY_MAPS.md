# T08 policy maps of the realistic-tier DP

Zero-delay, unconstrained optimum (equal to B3 at q0 = 0.3), H = 500, B = 120, c_q 0.10, c_s 5, belief grid 801. Actions: 0 continue, 1 buy a label, 2 roll back. Beliefs z on the grid; 'label band' = beliefs with action 1.

## pi 0.5, p1 0.15 (value 144.1)

- rollback region is an upper set in belief at every step (r = 120): True (violations: 0); label band is one contiguous interval below the rollback threshold: True
- rollback threshold at step 0: 0.986; at step 250: 0.978; at step 450: 0.922; non-increasing in t: False (largest upward step 0.0613, grid spacing 0.0013)
- label band lower edge at step 125 against remaining budget (r = 1, 11, ..., 111): [0.309, 0.106, 0.061, 0.044, 0.034, 0.03, 0.028, 0.028, 0.028, 0.028, 0.028, 0.028]; non-increasing in r (more budget buys at lower belief): True
- label band (step, lower, upper) at r = 120: [(0, 0.028, 0.985), (100, 0.028, 0.983), (250, 0.029, 0.976), (400, 0.028, 0.953), (480, 0.068, 0.868)]
- an agent with no labels has belief 1-(1-h)^t from the hazard h = 0.00139; it first enters the label band at step 21; the DP is therefore idle for about that many steps and then buys labels until the budget or the band is exhausted.

## pi 0.5, p1 0.3 (value 165.5)

- rollback region is an upper set in belief at every step (r = 120): True (violations: 0); label band is one contiguous interval below the rollback threshold: True
- rollback threshold at step 0: 0.985; at step 250: 0.975; at step 450: 0.916; non-increasing in t: False (largest upward step 0.0350, grid spacing 0.0013)
- label band lower edge at step 125 against remaining budget (r = 1, 11, ..., 111): [0.416, 0.165, 0.108, 0.079, 0.064, 0.055, 0.051, 0.048, 0.046, 0.045, 0.045, 0.045]; non-increasing in r (more budget buys at lower belief): True
- label band (step, lower, upper) at r = 120: [(0, 0.045, 0.984), (100, 0.045, 0.981), (250, 0.046, 0.974), (400, 0.046, 0.948), (480, 0.532, 0.884)]
- an agent with no labels has belief 1-(1-h)^t from the hazard h = 0.00139; it first enters the label band at step 34; the DP is therefore idle for about that many steps and then buys labels until the budget or the band is exhausted.

## pi 0.25, p1 0.3 (value 159.9)

- rollback region is an upper set in belief at every step (r = 120): True (violations: 0); label band is one contiguous interval below the rollback threshold: True
- rollback threshold at step 0: 0.988; at step 250: 0.978; at step 450: 0.919; non-increasing in t: False (largest upward step 0.0350, grid spacing 0.0013)
- label band lower edge at step 125 against remaining budget (r = 1, 11, ..., 111): [0.354, 0.101, 0.06, 0.042, 0.035, 0.032, 0.031, 0.03, 0.03, 0.03, 0.03, 0.03]; non-increasing in r (more budget buys at lower belief): True
- label band (step, lower, upper) at r = 120: [(0, 0.029, 0.986), (100, 0.03, 0.984), (250, 0.03, 0.976), (400, 0.03, 0.95), (480, 0.534, 0.885)]
- an agent with no labels has belief 1-(1-h)^t from the hazard h = 0.00058; it first enters the label band at step 51; the DP is therefore idle for about that many steps and then buys labels until the budget or the band is exhausted.

## Reading
- Structure (empirical, three cells): the rollback region is an upper set in belief at every step; the label region is one interval between a lower edge (about 0.03 to 0.05 once the budget is not scarce) and the rollback threshold; the lower edge falls as the remaining budget grows (monotone in all three cells); the rollback threshold falls with the step index (0.99 at step 0, 0.92 at step 450), with upward steps of up to 0.06 in the last few steps of the horizon where the end-of-horizon cutoff changes the continuation value. This is a two-threshold rule on the belief, as in Bayesian data-efficient change detection with on-off control (Banerjee and Veeravalli), but with budget- and time-dependent thresholds. No theorem is claimed; the grid is not exact below 0.0013 and the monotonicity in t is empirical and fails near the end.
- Timing: with no labels the belief drifts up only through the hazard, so the optimal agent idles 21 to 51 steps (about 4% to 10% of the horizon) before its belief enters the label band, then buys labels at every step until the belief leaves the band, the budget is spent or the horizon ends.
- Where VE5b over- and under-buys: at pi 0.5, p1 0.15 and 0.30 the DP buys 43 and 46 labels (T06) and VE5b buys 56 and 70 (T07), i.e. 30% to 50% more labels for a gain of 0.80 and 0.56 of the attainable. At pi 0.5, p1 0.4 the DP buys 41 labels and VE5b 81, doubling the labels for a negative gain. At pi 0.05 VE5b buys 56 to 58 labels where the DP buys 3 to 14. VE5b over-buys in every cell; it never runs out of budget before onset in these worlds. Whether its extra labels are spent too early (before the belief band) is not measured: T07 did not record label timing.
- Figure: paper/figs/dp_policy_map.pdf (three cells, label band and rollback threshold against step at full budget).
