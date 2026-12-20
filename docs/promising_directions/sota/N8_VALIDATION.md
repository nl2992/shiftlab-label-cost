# N8 validation: VE3 (original registered spec) on the validation block (worlds 101000-101499, 5 primary cells, 500 paired worlds)

Raw: runs/n8_val_primary.jsonl (VE3), joined with runs/n5_val_primary.jsonl (references) and runs/n7_val_primary.jsonl (V1/V2). Synthetic worlds, validation block only; final block not yet run. Constants are exactly those of N8_PREREGISTRATION.md section 1 (no tuning on this block). Paired normal-approximation CIs.

| arm | center | onset=500 | adv=0.4 | regime=stable | regime=no_benefit | det center/onset/adv0.4 | labels adv0.4 / stable | mean3 cost | stable false rollbacks |
|---|---|---|---|---|---|---|---|---|---|
| VE3 | 272.7 | 298.8 | 282.4 | 217.3 | 236.5 | 0.07 / 0.12 / 0.41 | 121.0 / 98.3 | 284.64 | 0.000 |
| V2 | 280.1 | 304.2 | 287.7 | 226.4 | 236.5 | 0.02 / 0.06 / 0.28 | 183.7 / 188.7 | 290.66 | 0.000 |
| fr80_q05 | 271.2 | 297.2 | 288.9 | 217.2 | 236.5 | 0.00 / 0.00 / 0.00 | 96.9 / 96.9 | 285.76 | 0.000 |
| P3b_ungated | 295.4 | 286.1 | 286.6 | 234.0 | 244.7 | 0.20 / 0.22 / 0.73 | 199.8 / 199.8 | 289.37 | 0.000 |
| P7s_native | 292.8 | 288.9 | 292.2 | 223.9 | 244.5 | 0.14 / 0.16 / 0.68 | 192.2 / 118.7 | 291.30 | 0.000 |
| P7s_stop | 284.3 | 284.0 | 302.8 | 219.9 | 244.5 | 0.00 / 0.00 / 0.00 | 66.6 / 59.9 | 290.38 | 0.000 |
| discern_literal | 272.3 | 299.2 | 296.8 | 197.8 | 244.2 | 0.00 / 0.00 / 0.00 | 84.0 / 84.0 | 289.46 | 0.000 |

Paired cost difference VE3 - ref [95% CI]:

| ref | center | onset=500 | adv=0.4 | regime=stable | regime=no_benefit | mean over 3 reversal cells |
|---|---|---|---|---|---|---|
| fr80_q05 | +1.5 [+1.2,+1.9] | +1.6 [+0.8,+2.4] | -6.5 [-7.9,-5.1] | +0.1 [+0.1,+0.2] | +0.0 [+0.0,+0.0] | -1.11 [-1.71,-0.52] |
| P3b_ungated | -22.7 [-24.9,-20.4] | +12.7 [+9.1,+16.3] | -4.2 [-7.6,-0.8] | -16.6 [-22.0,-11.2] | -8.2 [-8.4,-8.0] | -4.73 [-6.88,-2.59] |
| P7s_native | -20.1 [-22.1,-18.0] | +9.9 [+6.5,+13.3] | -9.8 [-13.0,-6.5] | -6.6 [-11.9,-1.2] | -8.0 [-8.2,-7.8] | -6.66 [-8.59,-4.73] |
| P7s_stop | -11.6 [-13.8,-9.4] | +14.7 [+11.7,+17.7] | -20.4 [-23.5,-17.3] | -2.6 [-8.0,+2.7] | -8.1 [-8.3,-7.9] | -5.74 [-7.73,-3.75] |
| V2 | -7.4 [-7.9,-6.8] | -5.4 [-6.6,-4.2] | -5.3 [-7.5,-3.1] | -9.0 [-9.4,-8.7] | +0.0 [+0.0,+0.0] | -6.02 [-6.93,-5.10] |

Budget violations: 0. Stable false rollbacks: 0.000.

## Plain reading
- Against the strongest cheap comparator (front-reserve fr80_q05), VE3 is cheaper on average over the three reversal cells by 1.11 [0.52, 1.71] net-cost units: a gain of 6.5 [5.1, 7.9] at the strong cell (adv=0.4, detection 0.41 vs 0.00) paid for by about 1.5 units at the center and onset=500 cells, where reversal is too weak or too early to detect and extra monitoring labels (121 vs 97) do not repay. In the stable and no-benefit worlds VE3 costs the same as fr80 (+0.1, 0.0) and spends the same labels (98).
- Against ungated P3b and native P7s the average advantage is 4.7 and 6.7 units, from spending about half the labels; they still detect more at the strong cell (0.73 / 0.68 vs 0.41) and win at onset=500 (+12.7 / +9.9 for VE3), where early reversal makes continued expensive labelling worthwhile.
- Against stop-at-verdict P7s_stop VE3 is cheaper on average (-5.74) with big wins at adv=0.4 (-20.4) and a loss at onset=500 (+14.7).
- V1/V2 (constant pacing) are dominated by VE3 on every cell (V2: -6.02 on average).
- Honest limits: the gain over fr80_q05 is small in absolute terms (about 0.4% of net cost) and the net-cost gain is concentrated in one regime; detection of moderate reversals remains low (0.07-0.12). These are synthetic exogenous worlds and the numbers come from a single design; they are not evidence about real streams (that is Phase 5).

## Decision
Development target stated in the N8 hand-off (VE3 at or below fr80_q05 mean cost on the 3 reversal cells with stable labels <= 120 and 0 budget violations) is satisfied: 284.64 vs 285.76; stable labels 98.3; 0 violations. VE3 is FROZEN (see FREEZE note, N8_FREEZE.md) and queued for one final-block run (worlds 105000-105499; no further changes).
