# N3 analysis (main run, 307 episodes x 100 paired seeds; swapped-role harm control PENDING)

Pre-registered in N3_PREREGISTRATION.md; numbers in N3_RESULTS.json (n3_analysis.py). Differences are arm minus reference, negative = arm cheaper, dataset-equal-weight for differences, family-clustered 95% CI. All 6 configurations reported; none dropped. These runs use the frozen C6 seeds (episode-paired), so they are NOT the validation block: no arm is selected here (selection for the primary gates must repeat on seeds 1000-1499). The confirm half is spent; dev/confirm are in the JSON.

## Means over all 307 episodes (episode-weighted; the paired differences below are dataset-equal-weight, so the two weightings differ, see N4)
| arm | net cost | labels | switches | promoted | rolled back |
|---|---|---|---|---|---|
| gp_q05 | 321.08 | 103.3 | 0.59 | 0.59 | 0.00 |
| gp_q10 | 321.79 | 109.6 | 0.59 | 0.59 | 0.00 |
| fr40_q05 | 282.52 | 84.2 | 0.67 | 0.67 | 0.00 |
| fr40_q10 | 283.00 | 93.8 | 0.67 | 0.67 | 0.00 |
| fr80_q05 | 282.52 | 77.9 | 0.66 | 0.66 | 0.00 |
| fr80_q10 | 283.00 | 87.5 | 0.66 | 0.66 | 0.00 |

## Paired differences (all episodes)
| arm | vs native P7s | vs P7s stop | vs DISCERN-literal | vs gated deployment |
|---|---|---|---|---|
| gp_q05 | +36.11 [15.5,107.4] | +37.57 | +43.28 [20.0,123.9] | +0.16 [-2.0,+1.2] |
| gp_q10 | +37.33 | +38.79 | +44.50 | +1.39 [+0.5,+4.2] |
| fr40_q05 | -6.75 [-15.3,-2.95] (18/20) | -5.29 [-13.0,-1.6] | +0.42 [+0.04,+1.7] (5/20 cheaper) | -42.69 |
| fr40_q10 | -6.21 | -4.75 | +0.96 [+0.4,+2.9] | -42.16 |
| fr80_q05 | -6.64 [-15.3,-2.3] (17/20) | -5.19 | +0.52 [-0.2,+2.4] (9/20 cheaper) | -42.59 |
| fr80_q10 | -6.11 | -4.65 | +1.06 [+0.2,+3.3] | -42.06 |

## Scoring of pre-stated expectations
(i) front_reserve may fail to promote on weak streams: weakly HOLDS (promotion rate 0.66-0.67 vs 0.71 switches for native P7s), but it costs little.
(ii) gated_periodic slow rollback after a late reversal: NOT TESTED here (no reversals injected; the property is in the unit test); rollback rate is 0.00 for every arm, so false rollbacks on these real streams are nil in the 20-stream replay.
(iii) neither beats DISCERN-literal on net cost: HOLDS. Front-reserve is within 0.4-1.1 units (fr80_q05 interval includes 0, cheaper on 9/20 datasets).

## What it means (honest, and bad news for P7s)
- A simple heuristic, "label every disagreement until a reserve remains, certify, then monitor from the reserve", beats native P7s by about 6.7 net cost units on 17-18 of 20 datasets (interval excludes 0) and is nearly tied with DISCERN-literal. P7s's adaptive pacing is therefore dominated on stable streams by a front-loaded heuristic, which the roadmap listed as a mandatory baseline. This reinforces N2 and G1: the P7s deficit is certification timing, and eager acquisition fixes most of it (fr loses only 0.4-1.1 to DISCERN, vs +7.2 for P7s).
- Gated deployment with periodic monitoring is no better than plain gated deployment (+0.16 / +1.39); gated deployment's own certificate is the weak part (about +36 to +43 worse than P7s and DISCERN).
- The front-reserve arms keep a monitoring reserve and still cost no more than 0.5-1.1 above DISCERN-literal, so a reserve is cheap on stable streams. Whether the reserve buys detection is the N5/N6 question.
- Phase 1 conditional: P7s as published does NOT remain competitive against strong reversible baselines; the roadmap's "No" branch applies (gap from delayed certification / acquisition pacing). The new method (Phase 3) must be compared against front_reserve, not only P7s.

## Swapped-role harm control (incumbent/challenger exchanged, switching is wrong; N3_RESULTS_SWAP.json; reference = frozen C6b)
Complete, 307 episodes. Cost vs reference, dataset-equal-weight, family-clustered CI:
| arm | switches | vs native P7s | vs DISCERN-literal | vs gated |
|---|---|---|---|---|
| gp_q05 | 0.04 | -0.88 [-3.9,+2.4] | +1.18 [-0.7,+2.8] | +0.02 |
| fr40_q05 | 0.05 | -2.26 [-5.2,+0.9] | -0.21 [-0.42,0.0] (12/20) | -1.36 |
| fr80_q05 | 0.05 | -2.57 [-5.3,+0.6] | -0.51 [-0.9,-0.01] (16/20) | -1.67 |
| fr80_q10 | 0.06 | -2.72 [-5.3,0.0] | -0.67 [-1.65,-0.01] (15/20) | -1.82 |
Rollback rate 0.00 throughout. Reading: the front-reserve arms are no more harmful than DISCERN-literal or P7s when switching is the wrong move; their label spend is lower (69-75 vs the 97 of gp). Intervals against native P7s mostly include 0 here, so the harm-side evidence is "no worse", not "better". Caveat: the swap replay has no reversal events inside the episode; it measures wrong-switch loss, not detection.
