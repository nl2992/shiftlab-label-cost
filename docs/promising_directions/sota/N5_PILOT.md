# N5 pilot (dev block only: worlds 100000-100099; center cell and regime=stable; 8 arms; no gate scored, nothing selected)

Numbers: N5_PILOT_RESULTS.json (n5_analysis.py, ref P7s_stop). Center = onset 1000, persistent reversal, adv 0.20, rho 0.25, B=200, delay 24, price 0.10, switch 5.

## Means (100 worlds)
| arm | center cost | labels | promoted | detected reversal | stable cost | stable labels |
|---|---|---|---|---|---|---|
| P3b ungated | 294.2 | 199.8 | 0.85 | 0.15 | 236.1 | 199.8 |
| P7s native | 290.4 | 179.3 | 0.89 | 0.07 | 218.1 | 114.2 |
| P7s stop | 281.9 | 69.1 | 0.85 | 0.00 | 218.0 | 59.7 |
| P7s fix05 | 281.9 | 79.0 | 0.90 | 0.02 | 217.1 | 73.7 |
| DISCERN-literal | 271.1 | 85.5 | 0.99 | 0.00 | 197.3 | 85.5 |
| fr40_q05 | 270.7 | 103.5 | 0.93 | 0.00 | 206.5 | 103.5 |
| fr80_q05 | 268.8 | 96.8 | 0.85 | 0.00 | 217.3 | 96.8 |
| gated_periodic q05 | 295.9 | 192.6 | 0.07 | 0.00 | 356.5 | 189.3 |

## Findings (pilot, dev block, descriptive)
1. At the center cell NO arm detects the reversal with useful probability: best is the ungated P3b at 0.15 while buying about 200 labels; every monitoring arm is at 0.00-0.07. The adv=0.20 persistent reversal at onset 1000 is, for these certificates, close to undetectable in the remaining 1000 events. Break-even pi* is therefore undefined at the center (monitoring never beats stopping; reported None). Hypothesis consistent with the earlier unit test and the roadmap's diagnosis: stale cumulative evidence (about 250 disagreements at 70% challenger wins accumulate before the reversal and must be overturned) plus low monitoring rates (weights 1/q). To be tested in N6 diagnostics, not asserted.
2. Net-cost differences at the center come from promotion timing, not detection: fr80_q05 beats P7s_stop by 13 with the same detection (0.00). Do not read this as a monitoring win.
3. gated deployment's certificate promotes in only 7-17% of worlds here (budget 200, a_good 0.4) and is hopeless in this synthetic setting; kept as a reference.

## Power decision (prereg rule)
Paired net-cost difference SD at center: P7s_fix05 - fr80_q05: mean +13.10, SD 22.71; P7s_native - fr80_q05: SD 23.28; fr40 - fr80: SD 6.58. Mean cost about 269, delta = 5% = 13.4. n = 2*(1.96+0.84)^2*SD^2/delta^2 = 2*7.84*515.7/180 ~ 45 < 500, so n_final = 500 worlds per primary configuration (floor of the rule). Detection-probability comparisons at p ~ 0.1 have SE ~ 0.013 at n=500, adequate for the 5 pp tolerance.

## Compute-driven design amendment (written before the validation block is run)
The pilot ran 1600 world-policy runs in about 20 minutes, so the full 21 cells x 8 arms x 500 worlds (84,000 runs) is about 17 h per block. The prereg's "registered core design first, robustness along single dimensions after" is applied as: PRIMARY cells (500 worlds) = center, onset=500, adv=0.40, regime=stable, regime=no_benefit; ALL OTHER cells (100 worlds). gated_periodic q05 is dropped from the validation and final blocks (7% promotion rate in the pilot, dominated); it stays reported from the pilot and from the 20-stream runs. The primary cells were chosen before any validation data exist and include the strong and early reversal settings required by the "sufficiently harmful, detectable" gate; the center is retained because it is the registered center.
