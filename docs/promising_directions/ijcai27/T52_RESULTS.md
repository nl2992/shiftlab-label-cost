# T52 results: label efficiency against the Wald lower bound

Preregistration: T52_PREREGISTRATION.md. Reversal worlds (immediate), q0 0.3, budget 400, delay 24, alpha 0.05, 500 + 500 worlds per strength. Labels are labels purchased in rolled-back reversal worlds (includes labels in flight).

| p1 | KL(q1,q0) | bound at P=0.8 | arm | power P | false rb (stable twin) | mean labels [CI] | bound N* at measured P | labels / N* |
|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.963 | 2.0 | VE5b | 1.00 | 0.000 | 19.7 [19.5, 20.0] | 3.1 | 6.3 |
| 0.05 | 0.963 | 2.0 | FixedRate | 0.97 | 0.000 | 14.3 [14.1, 14.5] | 2.9 | 5.0 |
| 0.05 | 0.963 | 2.0 | NativeDECuSum | 1.00 | 0.016 | 11.8 [11.6, 12.0] | 3.1 | 3.8 |
| 0.1 | 0.794 | 2.4 | VE5b | 1.00 | 0.000 | 22.7 [22.2, 23.1] | 3.8 | 6.0 |
| 0.1 | 0.794 | 2.4 | FixedRate | 0.88 | 0.000 | 16.0 [15.6, 16.3] | 2.8 | 5.6 |
| 0.1 | 0.794 | 2.4 | NativeDECuSum | 1.00 | 0.018 | 12.8 [12.5, 13.0] | 3.8 | 3.4 |
| 0.15 | 0.654 | 2.9 | VE5b | 1.00 | 0.000 | 26.6 [26.0, 27.2] | 4.6 | 5.8 |
| 0.15 | 0.654 | 2.9 | FixedRate | 0.74 | 0.000 | 17.8 [17.4, 18.3] | 2.5 | 7.0 |
| 0.15 | 0.654 | 2.9 | NativeDECuSum | 1.00 | 0.014 | 14.0 [13.7, 14.4] | 4.6 | 3.1 |
| 0.25 | 0.430 | 4.4 | VE5b | 1.00 | 0.000 | 43.4 [41.8, 44.9] | 7.0 | 6.2 |
| 0.25 | 0.430 | 4.4 | FixedRate | 0.29 | 0.000 | 20.7 [19.8, 21.5] | 0.7 | 30.2 |
| 0.25 | 0.430 | 4.4 | NativeDECuSum | 1.00 | 0.018 | 18.3 [17.7, 18.9] | 7.0 | 2.6 |
| 0.35 | 0.260 | 7.3 | VE5b | 0.99 | 0.000 | 102.6 [96.8, 108.0] | 11.3 | 9.1 |
| 0.35 | 0.260 | 7.3 | FixedRate | 0.06 | 0.000 | 20.2 [18.4, 22.1] | 0.0 | 5293.2 |
| 0.35 | 0.260 | 7.3 | NativeDECuSum | 1.00 | 0.016 | 25.7 [24.7, 26.7] | 11.5 | 2.2 |
| 0.4 | 0.192 | 9.9 | VE5b | 0.80 | 0.000 | 171.5 [162.3, 180.4] | 9.9 | 17.3 |
| 0.4 | 0.192 | 9.9 | FixedRate | 0.02 | 0.000 | 22.5 [20.0, 25.1] | vacuous | - |
| 0.4 | 0.192 | 9.9 | NativeDECuSum | 1.00 | 0.016 | 34.0 [32.3, 35.9] | 15.6 | 2.2 |

Reading. VE5b buys about 6 times the Wald bound at strong reversals (labels / N* 5.8 to 6.3 for p1 0.05 to 0.25), 9.1 at p1 0.35 and 17.3 at p1 0.40 (power 0.80), where the bound itself is only 9.9 at power 0.8. The uncertified native detector buys 2.2 to 3.8 times the bound. FixedRate rows are not informative where its power is low (the bound at its measured power is near zero), so its ratio is an artefact of detecting only the easiest worlds. A hypothesis for the factor 6 (not tested here): bets are capped at 1/2, so the wealth of the certificate grows at most at the rate of Theorem 3, which needs more labels than the unrestricted sequential test behind the Wald bound; the mixture over bets of Proposition 6 would be the place to test it.
