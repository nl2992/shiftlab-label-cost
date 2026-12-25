# T54 results: budget needed by the class-wise certificate

Preregistration: T54_PREREGISTRATION.md. T 10000, rho 0.25, q0 0.3, q1 0.85, alpha 0.05, 300 reversal worlds per cell.
Predicted minimal budget B* = D log(D/alpha)/G with G(0.5) = 0.241 (class count D; for D = 1 the single process needs log(1/alpha)/G).

| D | B | B* | VE5cw power | VE5cw-lam0.9 power | VE5b power | VE5cw labels | median delay (cw) |
|---|---|---|---|---|---|---|---|
| 1 | 120 | 12 | 1.00 | 1.00 | 1.00 | 21 | 225.5 |
| 1 | 400 | 12 | 1.00 | 1.00 | 1.00 | 22 | 249.0 |
| 1 | 1000 | 12 | 1.00 | 1.00 | 1.00 | 21 | 243.0 |
| 1 | 2500 | 12 | 1.00 | 1.00 | 1.00 | 21 | 230.5 |
| 2 | 120 | 31 | 1.00 | 1.00 | 1.00 | 35 | 306.0 |
| 2 | 400 | 31 | 1.00 | 1.00 | 1.00 | 35 | 297.0 |
| 2 | 1000 | 31 | 1.00 | 1.00 | 1.00 | 35 | 302.5 |
| 2 | 2500 | 31 | 1.00 | 1.00 | 1.00 | 35 | 300.5 |
| 4 | 120 | 73 | 1.00 | 1.00 | 1.00 | 61 | 415.0 |
| 4 | 400 | 73 | 1.00 | 1.00 | 1.00 | 61 | 399.0 |
| 4 | 1000 | 73 | 1.00 | 1.00 | 1.00 | 60 | 421.0 |
| 4 | 2500 | 73 | 1.00 | 1.00 | 1.00 | 62 | 440.5 |
| 8 | 120 | 169 | 0.67 | 0.73 | 1.00 | 107 | 571.0 |
| 8 | 400 | 169 | 1.00 | 1.00 | 1.00 | 115 | 640.0 |
| 8 | 1000 | 169 | 1.00 | 1.00 | 1.00 | 113 | 626.5 |
| 8 | 2500 | 169 | 1.00 | 1.00 | 1.00 | 116 | 629.5 |
| 16 | 120 | 383 | 0.00 | 0.01 | 1.00 | 120 | 891.0 |
| 16 | 400 | 383 | 1.00 | 1.00 | 1.00 | 224 | 1067.0 |
| 16 | 1000 | 383 | 1.00 | 1.00 | 1.00 | 226 | 1088.5 |
| 16 | 2500 | 383 | 1.00 | 1.00 | 1.00 | 230 | 1117.0 |
| 24 | 120 | 616 | 0.00 | 0.00 | 1.00 | 120 | None |
| 24 | 400 | 616 | 0.92 | 0.96 | 1.00 | 336 | 1529.0 |
| 24 | 1000 | 616 | 1.00 | 1.00 | 1.00 | 345 | 1566.5 |
| 24 | 2500 | 616 | 1.00 | 1.00 | 1.00 | 340 | 1564.0 |

False-rollback frequency in the stable twin (B 400):

| D | arm | false rb [CI] |
|---|---|---|
| 8 | VE5cw | 0.000 [0.000, 0.013] |
| 8 | VE5cw-lam0.9 | 0.000 [0.000, 0.013] |
| 8 | VE5b | 0.000 [0.000, 0.013] |
| 24 | VE5cw | 0.000 [0.000, 0.013] |
| 24 | VE5cw-lam0.9 | 0.000 [0.000, 0.013] |
| 24 | VE5b | 0.000 [0.000, 0.013] |

Reading. At this strength (q1 0.85) and a 10000-event horizon the class-wise certificate keeps full power at D = 24 once the budget is 400 or more (0.92 at 400 with the frozen bet cap, 0.96 with cap 0.9; 1.00 at 1000), and has none at budget 120 (D 16 and 24). The statement in the paper that it keeps useful power only for delays up to about 2 is therefore a statement about the budget of 120 and the horizon of 2000 events of the registered scenario, not a limit on delay as such. The predicted minimal budget B* = D log(D/alpha)/G overstates the observed 0.5-crossing by about a factor 1.5 to 2 (D 24: B* 616, power 0.92 at 400; D 16: B* 383, power 1.0 at 400 and 0.00 at 120), so it is a usable upper estimate of the budget the certificate needs. Detection takes longer as D grows (median delay 225 events at D 1 to about 1530 at D 24). The larger bet cap gains a few points of power only where the budget is tight (0.67 to 0.73 at D 8, B 120). All three arms keep false rollback at 0 of 300 stable worlds (upper 95 percent bound 0.013) in the cells examined.
