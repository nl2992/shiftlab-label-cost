# T58 preregistration (V2 items 6.1 to 6.3): what is already solved, and the structure of the optimal policy, written before the run

6.1 and 6.2 use stored results only, no new simulation: T26-A (the zero-delay optimum executed under delay 24 with stale belief, an upper bound on the cost of the delayed optimum, so a lower bound on the saving it can reach), T07 (VE5b against the zero-delay optimum) and T26-B (necessary condition). A table of VE5b's share of the achievable saving is assembled from those files. An exact delayed DP is not solved beyond the tiny instances of dp_core.exact (brute-force verified); this is stated as a limitation, not claimed as done.
6.3 structure: backward induction on the zero-delay belief grid (as dp_core.zdp, 401 belief points, H 120 steps, B 20, q0 0.3, cq 0.10, cs 5, alpha-free), for pi in {0.05, 0.25, 0.5} and q1 in {0.85, 0.7, 0.6}, recording the optimal action (continue, query, roll back) at every (step t, labels left r, belief z).
Properties tested, each reported as the fraction of (t, r) slices for which it holds (slices with a single action excluded from the count where the property is vacuous):
P1 threshold structure in the belief: at fixed (t, r) the actions, ordered continue < query < roll back, are non-decreasing in z.
P2 the query region (in z) is an interval and its lower endpoint is non-increasing in r (more labels left, query earlier) at fixed t.
P3 the rollback threshold in z is non-decreasing in t after some point (late in the horizon rolling back is worth less).
P4 value of the first label: V(t, r) - V(t, r-1) is non-negative at every (t, z) (labels never hurt in the relaxed model).
No property is assumed to hold; the proportions are reported as they fall, and a failed property is reported as a failed property.
