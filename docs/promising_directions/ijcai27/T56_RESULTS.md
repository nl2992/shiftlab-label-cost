# T56 results: smaller nominal alpha under violated conditional null

Preregistration: T56_PREREGISTRATION.md. 1000 stable worlds per cell; VE5b.

| swing | persistence | nominal alpha | false rollback [95% CI] |
|---|---|---|---|
| 0.35 | 0.95 | 0.05 | 0.049 [0.037, 0.064] |
| 0.35 | 0.95 | 0.01 | 0.018 [0.011, 0.028] |
| 0.35 | 0.95 | 0.002 | 0.006 [0.003, 0.013] |
| 0.35 | 0.95 | 0.0004 | 0.002 [0.001, 0.007] |
| 0.35 | 0.99 | 0.05 | 0.287 [0.260, 0.316] |
| 0.35 | 0.99 | 0.01 | 0.175 [0.153, 0.200] |
| 0.35 | 0.99 | 0.002 | 0.070 [0.056, 0.088] |
| 0.35 | 0.99 | 0.0004 | 0.047 [0.036, 0.062] |
| 0.25 | 0.99 | 0.05 | 0.022 [0.015, 0.033] |
| 0.25 | 0.99 | 0.01 | 0.007 [0.003, 0.014] |
| 0.25 | 0.99 | 0.002 | 0.000 [0.000, 0.004] |
| 0.25 | 0.99 | 0.0004 | 0.000 [0.000, 0.004] |

Power and saving in reversal worlds (immediate, pi 1, p1 0.15, 500 worlds):

| nominal alpha | detection [CI] | saving vs Stop |
|---|---|---|
| 0.05 | 1.00 [0.99, 1.00] | 286.2 |
| 0.01 | 1.00 [0.99, 1.00] | 280.2 |
| 0.002 | 1.00 [0.99, 1.00] | 274.7 |
| 0.0004 | 1.00 [0.99, 1.00] | 268.8 |

Reading. In the violated-null regimes a smaller nominal alpha lowers the realised false rollback roughly in proportion to the square root of alpha, not in proportion to alpha: in the worst cell (swing 0.35, persistence 0.99) the realised rate falls from 0.287 (alpha 0.05) to 0.175, 0.070 and 0.047 (alpha 0.0004), so a realised rate of 0.05 needs a nominal alpha about 125 times smaller there, and for swing 0.25 the rate is within 0.05 already at the usual alpha. The power in reversal worlds does not fall (1.00 throughout; saving 286 to 269), so on this world the cost of a conservative alpha is small. This supports Proposition 8(ii) (no guarantee without the conditional null) and gives a practical remedy: choose a stricter alpha when slow hidden regimes are plausible. It is a remedy tested on one reversal strength, not a guarantee.
