# N14: matched-label and matched-detection reading, frozen final block (n8_final.jsonl, 500 worlds per cell)

Strong reversal cell (adv=0.4), and stable cell for label thrift. Descriptive; no interpolation between policies.

| arm | labels adv=0.4 | detection adv=0.4 | cost adv=0.4 | detections per 100 labels | labels stable | cost per label-equivalent: (cost - fr80 cost) |
|---|---|---|---|---|---|---|
| P7s_stop | 65.1 | 0.00 | 303.0 | 0.00 | 57.9 | +14.6 |
| fr80_q05 | 97.4 | 0.00 | 288.4 | 0.00 | 97.4 | +0.0 |
| VE3 | 119.3 | 0.36 | 282.3 | 0.30 | 98.6 | -6.1 |
| P7s_native | 193.1 | 0.72 | 294.5 | 0.37 | 118.1 | +6.1 |
| P3b_ungated | 199.8 | 0.76 | 285.2 | 0.38 | 199.8 | -3.2 |
| discern_literal | 85.5 | 0.00 | 296.6 | 0.00 | 85.5 | +8.2 |

Matched label expenditure (G1): at about 120 labels VE3 detects 0.36 whereas the only comparators at similar labels (fr80_q05, 97 labels; stop-at-verdict, 65) detect 0.00; the arms that detect more (P7s native 0.72, P3b 0.76) spend 193-200 labels, so no arm detects more than VE3 at equal labels, but VE3 is not matched against them in labels and the gap between its 0.36 and their 0.72-0.76 is paid for with 70-80 labels.
Matched detection (G2): no certified arm in the study reaches VE3's detection with fewer labels; to reach 0.72 P7s native uses 193 labels, 62% more than VE3 uses for half of that detection. Label saving at equal detection cannot be quantified without a policy at matched detection; this is the missing frontier point (a VE3 variant with more monitoring, e.g. VE3b in dev, detects more at more labels).
Stable-world thrift (G3): VE3 98.6 labels vs 199.8 for ungated P3b (51% fewer) and 118.1 for P7s native (17% fewer).
Honest status: the 20% label saving at matched detection target is not demonstrated; what is shown is a Pareto-useful point (detection 0.36 for about 120 labels, cost-best at the strong cell, ties fr80 elsewhere).
