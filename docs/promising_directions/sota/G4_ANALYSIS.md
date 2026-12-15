# G4: confirm-split run of the selected candidate (E2: P7s with pace_horizon = 200)

Pre-registered in `G_PREREGISTRATION.md`; selection on dev only (`G3_NET_DEV.json`, `G3_HARM_DEV.json`, `G3_REVERSAL_DEV_partial.json`). One run on the 152 confirm episodes of the 20 retained streams, 100 paired seeds, seeds and policy RNG names identical to the frozen C6 run (`runs/g4_confirm_E2.jsonl`, `G4_RESULTS.json`, `g4_analysis.py`). Statistic, bootstrap and gate rule as in `compare_net_cost.py`; negative = E2 cheaper.

## Result: the gate is still not met
| comparator | E2 minus comparator [95% interval] | datasets E2 wins / loses | families won |
|---|---|---|---|
| **discern_literal** (strongest primary) | **+2.70 [-3.77, +8.47]** | 1 / 7 | 1 |
| gated_deployment | -32.0 [-104.4, -12.8] | 7 / 3 | 4 |
| P7s native (same seeds) | -3.34 [-12.4, -0.97] | 5 / 2 | 5 |
| SMCS + retain incumbent | -0.30 [-11.2, +4.8] | 3 / 1 | 3 |
| Xu acquisition only | -5.87 [-19.8, -1.69] | 7 / 0 | 5 |
| Model Picker adapter | +13.3 [+5.3, +24.7] | 0 / 9 | 0 |
| Online LLM Picker | +11.2 [+2.7, +23.8] | 0 / 8 | 0 |
| Model Selector adapter | +9.9 [+0.9, +19.8] | 0 / 6 | 0 |
| never switch (control) | -91.0 [-315.8, -37.5] | 9 / 1 | 5 |

Confirm-split mean cost: Model Picker 271.2, Online LLM 273.4, Model Selector 274.8, DISCERN literal 283.4, SMCS 286.2, **E2 286.6**, native P7s 290.0, Xu 292.5, gated 319.0, never switch 383.3. Labels: E2 127.8, native P7s 110.1, DISCERN 83.3.

## Reading
1. The method change helps, as intended: E2 is cheaper than native P7s by 3.3 [-12.4, -1.0], and the confirm-split gap to DISCERN narrows from +6.0 (C6) to +2.7.
2. It does not beat the strongest primary comparator. The interval against DISCERN includes zero (the C6 gate needs it below zero and wins on at least 5 datasets in 3 families; E2 wins on 1 dataset). On the pre-registered rule this is a negative result. E2 and DISCERN are statistically indistinguishable on aggregate net cost, with DISCERN ahead on 7 datasets.
3. E2 buys 45 more labels than DISCERN (128 vs 83) for the same certificate-type guarantee; the remaining difference is the cost of keeping monitoring alive, which is the rationale for the reversal results, not something this benchmark rewards.
4. The uncertified selectors remain 10 to 13 units cheaper on this headroom-screened benchmark (harm control C6b, dev: E2 harm +7.6 against 6.9 for native P7s and 4.3 for DISCERN).

## Caveats
Selection used a three-point grid on dev; the families are shared between dev and confirm, so this is not independent confirmation (Workstream D remains blocked). The H=1 reversal run was still finishing at selection time and cannot change the selection (E3 net cost on dev 267.07 > E2 266.76). Reversal and harm checks for E2 were dev-only and unpaired across runs (`G3_REVERSAL_DEV_partial.json`).
