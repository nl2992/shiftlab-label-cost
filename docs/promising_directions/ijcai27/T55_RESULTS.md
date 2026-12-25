# T55 results: level under variable and out-of-order release

Preregistration: T55_PREREGISTRATION.md. H 500 steps, query probability 0.3, q0 0.5 (null boundary), alpha 0.05, 4000 worlds per regime, plug-in bet cap 0.5.

| regime | release | crossing frequency [95% CI] | within level 0.05 |
|---|---|---|---|
| A | constant delay 6, FIFO | 0.0182 [0.0145, 0.0229] | yes |
| B | uniform 1..30, label-independent, FIFO | 0.0100 [0.0074, 0.0136] | yes |
| C | outcome-dependent (1 or 40), FIFO | 0.0182 [0.0145, 0.0229] | yes |
| D | outcome-dependent (1 or 40), not FIFO | 0.1092 [0.1000, 0.1193] | no |
| E | uniform 1..30, label-independent, not FIFO | 0.0103 [0.0076, 0.0139] | yes |

Reading. Under in-order (FIFO) release the crossing frequency stays below alpha = 0.05 for constant, label-independent random and outcome-dependent delays (0.018, 0.010, 0.018), as Proposition 7(i) states. Without FIFO and with outcome-dependent delays the level fails (0.109, interval 0.100 to 0.119), as 7(ii) states. Label-independent random delays without FIFO (regime E, outside the claim) were also within level in this i.i.d. setting (0.010); no claim is made for dependent labels.
