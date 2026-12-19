# N7 validation: V1 and V2 on the validation block (worlds 101000-101499, 5 primary cells; 500 paired worlds each)

Registered in N7_PREREGISTRATION.md; constants unchanged. Raw: runs/n7_val_primary.jsonl (V1, V2) joined with runs/n5_val_primary.jsonl (other arms, same worlds); summary N7_VAL_SUMMARY.json. Synthetic worlds, validation block only; final block NOT run. Paired normal-approximation CIs.

## Table (mean over 500 worlds)
| arm | cost center | onset=500 | adv=0.4 | stable | no_benefit | detection center / onset500 / adv0.4 | labels adv=0.4 | labels stable | mean cost over 3 reversal cells |
|---|---|---|---|---|---|---|---|---|---|
| V1 | 280.0 | 304.9 | 291.0 | 226.4 | 236.5 | 0.04 / 0.06 / 0.27 | 183.1 | 188.7 | 291.99 |
| V2 | 280.1 | 304.2 | 287.7 | 226.4 | 236.5 | 0.02 / 0.06 / 0.28 | 183.7 | 188.7 | 290.66 |
| fr80_q05 (selected comparator) | 271.2 | 297.2 | 288.9 | 217.2 | 236.5 | 0.00 / 0.00 / 0.00 | 96.9 | 96.9 | 285.76 |
| P3b ungated | 295.4 | 286.1 | 286.6 | 234.0 | 244.7 | 0.20 / 0.22 / 0.73 | 199.8 | 199.8 | 289.37 |
| P7s native | 292.8 | 288.9 | 292.2 | 223.9 | 244.5 | 0.14 / 0.16 / 0.68 | 192.2 | 118.7 | 291.30 |
| P7s stop | 284.3 | 284.0 | 302.8 | 219.9 | 244.5 | 0 / 0 / 0 | 66.6 | 59.9 | 290.38 |
| DISCERN-literal | 272.3 | 299.2 | 296.8 | 197.8 | 244.2 | 0 / 0 / 0 | 84.0 | 84.0 | 289.46 |

## Registered selection rule: NEITHER candidate qualifies
Condition (b) stable-world label saving vs P3b >= 25%: V1 and V2 save 5.6% (they spend about 189 of 200 labels in the stable world, because the paced reserve is spent whatever happens). Condition (a) false rollbacks <= 0.05 holds (0.000). Per the rule no candidate is selected; constants and rule are not changed.
Independently of the rule, they do not beat the comparators: mean net cost over the three reversal cells is 291.99 (V1) and 290.66 (V2) against 285.76 for fr80_q05 and 289.37 for ungated P3b.

## Paired differences, cost (candidate minus reference; negative = candidate cheaper)
| ref | center | onset=500 | adv=0.4 | stable | no_benefit |
|---|---|---|---|---|---|
| V1 - fr80_q05 | +8.8 [8.3,9.2] | +7.8 [7.1,8.5] | +2.1 [0.7,3.6] | +9.2 | 0.0 |
| V1 - P3b ungated | -15.4 [-17.6,-13.2] | +18.8 [15.2,22.4] | +4.4 [0.9,7.9] | -7.6 | -8.2 |
| V1 - P7s native | -12.8 [-14.8,-10.8] | +16.0 [12.6,19.5] | -1.2 [-4.5,+2.2] | +2.5 | -8.0 |
| V1 - P7s stop | -4.3 [-6.5,-2.2] | +20.9 [17.9,23.9] | -11.8 [-15.1,-8.5] | +6.4 | -8.1 |
| V2 - fr80_q05 | +8.9 | +7.0 | -1.2 [-2.9,+0.5] | +9.2 | 0.0 |
| V2 - P3b ungated | -15.3 | +18.1 | +1.1 [-2.4,+4.5] | -7.6 | -8.2 |
| V2 - P7s native | -12.7 | +15.3 | -4.5 [-7.8,-1.1] | +2.5 | -8.0 |
| V2 - P7s stop | -4.2 | +20.1 | -15.1 [-18.5,-11.7] | +6.4 | -8.1 |
| V2 - V1 | +0.1 | -0.8 | -3.3 [-5.3,-1.4] | 0.0 | 0.0 |
(V1/V2 stable and no_benefit cost differences vs P3b/native reflect label spend and promotion timing, not detection.)

## Gates scored descriptively (IJCAI_PROTOCOL section 4)
- G1 matched label expenditure: at adv=0.4 V1/V2 (183-184 labels) vs P7s native (192) and P3b (200): detection 0.27/0.28 vs 0.68/0.73. Worse at equal labels. NOT MET.
- G2 matched detection with >=20% fewer labels: no candidate matches the detection of P3b/native. NOT MET.
- G3 stable label saving >=25% vs ungated: 5.6%. NOT MET.
- G4 cheaper than stop-at-verdict where monitoring should pay: adv=0.4 met (V1 -11.8, V2 -15.1), but fr80_q05 achieves -13.9 with zero detection, so this is not evidence of useful monitoring; center met, onset=500 not met (+20 to +21).
- G5 budget violations: 0.
Only V2's adv=0.4 improvement over V1 (-3.3 [-5.3,-1.4], detection 0.28 vs 0.27) is positive, and it is small.

## Reading (honest)
- The N6 design brief is not sufficient. V1/V2 detect 0.27-0.28 at the strong cell spending ~183 labels; P7s native detects 0.68 spending 192 labels with the SAME pacing idea (native acquisition spreads the remaining budget over the remaining horizon). At equal label spend, the certificate/detector, not the acquisition schedule, accounts for the gap: the unweighted restarted CS with a "upper bound < 0" rollback rule is a much weaker detector than the P7s/P3b certificate. Acquisition that is adaptive to evidence (V2) adds about 0.01 detection.
- Stability: V1/V2 never roll back wrongly (0.000), but at the price of a stable-world label spend of ~189, so they sit on the wrong side of both the cost and the label frontiers: cheaper-labelled arms (fr80, stop, DISCERN) and better-detecting arms (P3b, native) both dominate them in at least one coordinate that matters.
- Phase 6 consequence (see ROADMAP): "adaptive acquisition improves the cost-detection frontier over strong fixed-rate monitoring" is NOT supported by V1/V2.

## What was not run
Final block (not run, because no candidate qualifies and freezing a failing method would waste the single-shot data); N10 ablations (not informative for a failed method; skipped, recorded); V3 (economic acquisition) deferred: the evidence says the deficit is detector power at equal labels, which a cleverer acquisition rule on the same detector cannot repair.
