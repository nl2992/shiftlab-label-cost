# G1: where P7s loses to DISCERN-literal (dev split only)

Script `scripts/promising_directions/sota/g1_label_diagnostic.py`, raw `G1_DIAGNOSTIC.json`. Even-index (dev) episodes of the 20 retained streams, 10 paired seeds per episode (the C6 run used 100), dataset-weighted means. The confirm split was not read. Seeds differ from C6, so levels differ slightly from `C6_ANALYSIS.md`.

| policy | net cost | labels | switches |
|---|---|---|---|
| P7s native | 272.8 | 101.8 | 0.77 |
| P7s, no labels after promotion | 271.0 | 68.1 | 0.76 |
| P7s, fixed 0.02 after promotion | 271.2 | 72.5 | 0.76 |
| DISCERN as printed | 264.5 | 71.1 | 0.76 |

## Findings
1. Dev gap to DISCERN is 8.3 cost units. Removing post-promotion labels cuts P7s labels to DISCERN's level (68 vs 71) but closes only 1.9 units (about 23%). Buying fewer labels after promotion cannot make P7s competitive on its own, and it costs reversal detection (REVERSAL_ANALYSIS.md).
2. The remaining ~6.5 units are not label spend. Switch counts are equal, so the difference is the loss incurred before the switch, i.e. switching later.
3. Mechanism (from reading code, not yet tested): DISCERN-literal labels every disagreement (`p_min=1`, `_LabelEveryDisagreement`); P7s sets `pace = rem / (rate * (T - t))` and `q = clip(r*pace, 0.05, 1)`, spreading the 200-label budget over the whole horizon, so evidence accrues more slowly and the switch fires later. Candidate G2 change: shorten the pacing horizon before promotion.
4. P7s is cheaper than DISCERN on air_Dingling only (269.9 vs 283.7).

Not shown: whether faster early acquisition keeps the budget for later reversals. That is what G2/G3 must measure.
