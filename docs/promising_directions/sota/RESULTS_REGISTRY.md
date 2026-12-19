# Results registry (P2-36): frozen final synthetic block, 500 worlds per cell

Metrics recorded by the harness: net cost, labels, switches, promotion, detection, detection delay (T-onset when undetected), unnecessary rollbacks, excess loss after onset, remaining budget at onset. NOT recorded (would need harness changes, listed for P2-39): pending labels at onset, certificate wealth at onset.

| cell | arm | cost | labels | switches | promoted | detect (all) | detect (promoted) | delay | unnecessary rb | excess loss | budget left at onset | post-onset labels | NP ceiling at post-onset labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| center | VE3 | 272.7 | 116.3 | 0.91 | 0.84 | 0.07 | 0.08 | 987 | 0.000 | 41.4 | 112.6 | 34.2 | 0.31 |
| center | fr80_q05 | 271.3 | 97.4 | 0.84 | 0.84 | 0.00 | 0.00 | 1000 | 0.000 | 42.1 | 112.9 | 12.2 | 0.16 |
| center | P7s_native | 294.2 | 178.5 | 1.00 | 0.89 | 0.11 | 0.13 | 972 | 0.000 | 43.0 | 129.5 | 109.4 | 0.67 |
| center | P3b_ungated | 294.9 | 199.8 | 1.09 | 0.89 | 0.20 | 0.23 | 928 | 0.000 | 40.8 | 99.6 | 99.1 | 0.64 |
| center | P7s_stop | 284.0 | 65.4 | 0.88 | 0.88 | 0.00 | 0.00 | 1000 | 0.000 | 44.2 | 146.0 | 0.0 | 0.06 |
| center | discern_literal | 272.6 | 85.5 | 0.98 | 0.98 | 0.00 | 0.00 | 1000 | 0.000 | 49.0 | 114.5 | 0.0 | 0.06 |
| onset=500 | VE3 | 297.2 | 129.7 | 1.02 | 0.84 | 0.18 | 0.22 | 1428 | 0.000 | 59.4 | 118.4 | 57.0 | 0.45 |
| onset=500 | fr80_q05 | 296.9 | 97.4 | 0.84 | 0.84 | 0.00 | 0.00 | 1500 | 0.000 | 63.0 | 118.4 | 18.5 | 0.21 |
| onset=500 | P7s_native | 289.6 | 187.0 | 0.71 | 0.58 | 0.13 | 0.23 | 1423 | 0.000 | 39.6 | 154.6 | 137.8 | 0.76 |
| onset=500 | P3b_ungated | 287.0 | 199.8 | 0.77 | 0.57 | 0.20 | 0.35 | 1360 | 0.000 | 35.6 | 149.5 | 148.8 | 0.79 |
| onset=500 | P7s_stop | 283.5 | 103.6 | 0.57 | 0.57 | 0.00 | 0.00 | 1500 | 0.000 | 42.9 | 159.4 | 0.2 | 0.06 |
| onset=500 | discern_literal | 299.8 | 89.7 | 0.88 | 0.88 | 0.00 | 0.00 | 1500 | 0.000 | 66.2 | 119.6 | 0.3 | 0.06 |
| adv=0.4 | VE3 | 282.3 | 119.3 | 1.20 | 0.84 | 0.36 | 0.43 | 902 | 0.000 | 74.4 | 112.6 | 37.9 | 0.81 |
| adv=0.4 | fr80_q05 | 288.4 | 97.4 | 0.84 | 0.84 | 0.00 | 0.00 | 1000 | 0.000 | 84.2 | 112.9 | 12.2 | 0.39 |
| adv=0.4 | P7s_native | 294.5 | 193.1 | 1.61 | 0.89 | 0.72 | 0.81 | 744 | 0.000 | 63.2 | 129.5 | 126.4 | 1.00 |
| adv=0.4 | P3b_ungated | 285.2 | 199.8 | 1.65 | 0.89 | 0.76 | 0.85 | 641 | 0.000 | 52.8 | 99.6 | 99.1 | 0.99 |
| adv=0.4 | P7s_stop | 303.0 | 65.1 | 0.88 | 0.88 | 0.00 | 0.00 | 1000 | 0.000 | 88.2 | 146.0 | 0.0 | 0.07 |
| adv=0.4 | discern_literal | 296.6 | 85.5 | 0.98 | 0.98 | 0.00 | 0.00 | 1000 | 0.000 | 98.0 | 114.5 | 0.0 | 0.07 |

## Dominant mechanism for VE3 per synthetic regime (rule: exhaustion > 30% => label shortage; else detect/ceiling < 0.6 => detector or allocation; else near ceiling)

| cell | mechanism | detect(promoted) of NP ceiling | P(exhausted before onset) |
|---|---|---|---|
| center | detector/allocation inefficiency (detects 27% of the 31% onset-oracle ceiling at its own post-onset labels) | 0.08 of 0.31 | 0.00 |
| onset=500 | detector/allocation inefficiency (detects 49% of the 45% onset-oracle ceiling at its own post-onset labels) | 0.22 of 0.45 | 0.00 |
| adv=0.4 | detector/allocation inefficiency (detects 53% of the 81% onset-oracle ceiling at its own post-onset labels) | 0.43 of 0.81 | 0.00 |

Other regimes (from the registered runs, not re-computed here): stable and no-benefit worlds have no reversal; the mechanism there is promotion timing, VE3 equals the front reserve (cost +0.1) and trails DISCERN-literal by 19 in the stable world (conservative promotion: the CS with eps=0 and the reserve rule wait for evidence). Real spliced streams (N6B_RESULTS.md): VE3 detects 0.16 vs P7s native 0.38, P3b 0.51 at 79 vs 135/167 labels; mechanism label allocation/detector as in the synthetic strong cell (VE4 dev addresses it). Gas Sensor (D2): no reversal.
Honest caveat: NP ceilings assume a known onset and fixed n and use mean post-onset labels, so they are optimistic upper limits, and 'detect (promoted)' conditions on promotion.
