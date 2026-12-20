# N8 final block: frozen VE3 (worlds 105000-105499, 5 primary cells, 500 paired worlds)

Run once after the freeze (N8_FREEZE.md), no retuning. Raw: runs/n8_final.jsonl. Synthetic exogenous worlds only. Paired normal-approximation CIs.

| arm | center | onset=500 | adv=0.4 | regime=stable | regime=no_benefit | det center/onset/adv0.4 | labels adv0.4 / stable | mean3 cost | stable false rollbacks |
|---|---|---|---|---|---|---|---|---|---|
| VE3 | 272.7 | 297.2 | 282.3 | 219.2 | 237.2 | 0.07 / 0.18 / 0.36 | 119.3 / 98.6 | 284.04 | 0.000 |
| fr80_q05 | 271.3 | 296.9 | 288.4 | 219.1 | 237.2 | 0.00 / 0.00 / 0.00 | 97.4 / 97.4 | 285.52 | 0.000 |
| P3b_ungated | 294.9 | 287.0 | 285.2 | 233.3 | 245.4 | 0.20 / 0.20 / 0.76 | 199.8 / 199.8 | 289.04 | 0.000 |
| P7s_native | 294.2 | 289.6 | 294.5 | 224.6 | 245.3 | 0.11 / 0.13 / 0.72 | 193.1 / 118.1 | 292.74 | 0.000 |
| P7s_stop | 284.0 | 283.5 | 303.0 | 218.4 | 245.3 | 0.00 / 0.00 / 0.00 | 65.1 / 57.9 | 290.17 | 0.000 |
| discern_literal | 272.6 | 299.8 | 296.6 | 200.0 | 244.9 | 0.00 / 0.00 / 0.00 | 85.5 / 85.5 | 289.65 | 0.000 |

Paired cost difference VE3 - ref [95% CI]:

| ref | center | onset=500 | adv=0.4 | regime=stable | regime=no_benefit | mean over 3 reversal cells |
|---|---|---|---|---|---|---|
| fr80_q05 | +1.4 [+1.0,+1.8] | +0.3 [-0.7,+1.2] | -6.1 [-7.5,-4.7] | +0.1 [+0.1,+0.2] | +0.0 [+0.0,+0.0] | -1.48 [-2.14,-0.82] |
| P3b_ungated | -22.3 [-24.4,-20.1] | +10.1 [+6.6,+13.7] | -2.9 [-6.0,+0.2] | -14.1 [-19.3,-8.9] | -8.2 [-8.3,-8.0] | -5.00 [-7.05,-2.95] |
| P7s_native | -21.5 [-23.6,-19.3] | +7.6 [+4.2,+11.0] | -12.2 [-15.5,-8.8] | -5.4 [-10.4,-0.3] | -8.1 [-8.3,-7.9] | -8.69 [-10.77,-6.62] |
| P7s_stop | -11.3 [-13.6,-9.0] | +13.7 [+10.5,+16.8] | -20.7 [-23.9,-17.6] | +0.8 [-4.5,+6.2] | -8.1 [-8.4,-7.9] | -6.12 [-8.08,-4.17] |
| discern_literal | +0.1 [-1.0,+1.2] | -2.6 [-4.5,-0.7] | -14.3 [-16.9,-11.8] | +19.3 [+15.4,+23.1] | -7.7 [-7.8,-7.6] | -5.61 [-7.13,-4.08] |

Budget violations (VE3): 0

## Does validation replicate?
Yes, in direction and size. Mean cost over the three reversal cells: VE3 284.04 vs fr80_q05 285.52 = -1.48 [-2.14,-0.82] (validation: -1.11 [-1.71,-0.52]). Strong cell adv=0.4: -6.1 [-7.5,-4.7] with detection 0.36 vs 0.00 (validation -6.5, 0.41). Center +1.4 [+1.0,+1.8] (validation +1.5). Onset=500: +0.3 [-0.7,+1.2] (validation +1.6). Stable and no-benefit: +0.1 and 0.0, labels 98.6 vs 97.4, zero false rollbacks, zero budget violations.
Against ungated P3b and native P7s VE3 is cheaper on average (-5.0, -8.7) with about half the labels, but they detect more at adv=0.4 (0.76/0.72 vs 0.36) and are cheaper at onset=500 (VE3 +10.1 / +7.6). Against stop-at-verdict VE3 is cheaper on average (-6.1) and at adv=0.4 (-20.7), costlier at onset=500 (+13.7). Against DISCERN-literal (the strongest literal comparator) VE3 is -5.6 on average [-7.1,-4.1] with -14.3 at adv=0.4, equal at center, -2.6 at onset=500, but +19.3 [+15.4,+23.1] in the stable world, where DISCERN-literal's early commitment to a good challenger is far cheaper (200.0 vs 219.2).

## Honest limits
The gain over the best cheap certified baseline (fr80_q05) is about 0.5% of net cost and comes from one regime (strong reversals); detection of moderate reversals stays low (0.07-0.18). DISCERN-literal is still better in the stable world by 19 units (a promotion-timing effect VE3 inherits from the certificate, not monitoring). These are synthetic worlds; real-stream evidence is Phase 5.
