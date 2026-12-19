# N15 null check: frozen VE3, 5000 worlds per regime (seeds 106000-110999)

Registered in N15_NULL_PREREGISTRATION.md. Clopper-Pearson 95% intervals.

| regime | n | promotion rate | worlds with >=1 false rollback | mean labels | budget violations |
|---|---|---|---|---|---|
| regime=no_benefit | 5000 | 0.0000 [0.0000, 0.0007] | 0 (0.0000 [0.0000, 0.0007]) | 119.2 | 0 |
| regime=stable | 5000 | 0.8606 [0.8507, 0.8701] | 0 (0.0000 [0.0000, 0.0007]) | 97.0 | 0 |

Reading. Under the exact null (challenger no better than incumbent) VE3 never promoted in 5000 worlds (upper 95% bound 0.07%; the nominal target was 5%, so the certificate is conservative here because promotion also requires the front reserve's CS with eps=0 to exceed zero), and with no promotion there is nothing to roll back. In the stable world (challenger better) 86% promote and there were 0 false rollbacks in 5000 worlds (upper bound 0.07%, theoretical bound 5%), consistent with Theorem 1 but far below the bound, i.e. the e-process is conservative for these worlds rather than tight. 0 budget violations. The bounds are verified, not stress-tested; a tighter-null scenario (challenger worse after promotion) is the reversal cells.
