# N4: cost decomposition and Pareto frontier (20 streams, all 307 episodes, dataset-equal-weight; N4_PARETO.json, N4_pareto.png)

Source runs: c6.jsonl (frozen suite), n2.jsonl, n3.jsonl. Net cost = loss + 0.05*labels + 5*switches. Weighting is dataset-equal here; N2/N3 tables of episode means use a different weighting and are not comparable number-for-number.

| policy | net | loss | label cost | switch cost | labels |
|---|---|---|---|---|---|
| model_picker_adapter | 260.3 | 247.4 | 2.1 | 10.8 | 41.8 |
| online_llm_picker | 261.9 | 246.2 | 3.2 | 12.5 | 63.7 |
| model_selector_adapter | 264.0 | 245.6 | 8.3 | 10.1 | 166.4 |
| discern_literal | 272.8 | 265.6 | 3.8 | 3.5 | 75.3 |
| front-reserve (fr40_q05 / fr80_q05) | 273.2 / 273.3 | 265.7 / 266.1 | 4.1 / 3.8 | 3.5 / 3.4 | 81.8 / 75.5 |
| P7s stop-at-verdict | 278.5 | 271.2 | 3.7 | 3.6 | 73.5 |
| P7s native | 280.0 | 271.2 | 5.1 | 3.7 | 102.8 |
| gated deployment (and gated+periodic) | 315.9 / 316.1 | 308.0 | 4.8 / 5.2 | 3.0 | 96.8 / 103.8 |
| never switch | 405.2 | 405.2 | 0 | 0 | 0 |

## Pareto set in (labels, net cost): model_picker_adapter and never-switch only.
Everything else is dominated by Model Picker (cheaper and fewer labels than all certified policies).

## Interpretation (honest)
- Label cost is a small part of net cost (2 to 8 of 260 to 316); the dominant term is prediction loss. Policies differ mainly in how early they switch to the (usually better) challenger. That is why uncertified, eager rules (Model Picker, Online LLM Picker, Model Selector) lead on these real streams: in the 20 retained streams the challenger is mostly better, so eager switching pays.
- Those rules give no certified error control; the harm control (C6b) shows they lose most when switching is wrong (+12.2 to +17.3 vs +4.9 for DISCERN-literal and +7.0 for P7s, over never-switching). So net cost alone on these streams favours uncertified rules; the defensible comparison class for a certified method is DISCERN-literal, front-reserve, gated deployment and P7s variants.
- Among certified rules the order is: DISCERN-literal ~ front-reserve < P7s stop < P7s native < gated. Label counts at equal net cost: front-reserve fr80_q05 spends 75.5 labels, the same as DISCERN-literal (75.3).
- Consequence for the registered gates (IJCAI_PROTOCOL section 4): "strongest validation-selected reversible baseline" must be defined within the certified class, with Model Picker/Online LLM Picker/Model Selector reported as uncertified references that win on net cost where switching is beneficial. This is a scope statement to add to the protocol before the validation selection, not a change of the gates.
