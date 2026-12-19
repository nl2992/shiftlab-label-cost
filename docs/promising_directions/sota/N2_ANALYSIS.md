# N2 analysis (main run and swapped-role harm control, 307 episodes x 100 paired seeds each)

Pre-registered in N2_PREREGISTRATION.md; numbers in N2_RESULTS.json (script n2_analysis.py). Native P7s arm reproduces frozen C6 exactly (max abs diff 0.0 over 307 episodes). Differences are arm minus reference, negative = arm cheaper; dataset-equal-weight, family-clustered 95% CI. Confirm half is spent; dev/confirm splits are in the JSON and agree in sign.

## Means over all episodes
| arm | net cost | labels | switches | loss |
|---|---|---|---|---|
| P7s native (fixed floor 0.05 settled=native) | 289.44 | 106.9 | 0.71 | 280.53 |
| stop-at-verdict (P7s_stop) | 287.96 | 77.9 | 0.70 | 280.55 |
| fixed 0.01 | 288.05 | 79.7 | 0.70 | 280.55 |
| fixed 0.05 | 288.42 | 87.0 | 0.70 | 280.55 |
| fixed 0.10 | 288.86 | 96.0 | 0.71 | 280.53 |
| DISCERN-literal (C6) | 282.04 | 78.6 | 0.68 | 274.72 |

## Paired differences
- vs native P7s: stop -1.46 [-2.42, -1.04] (cheaper on 19/20 datasets); fix01 -1.36 [-2.19,-0.96]; fix05 -0.95 [-1.38,-0.60]; fix10 -0.46 [-0.79,+0.19] (interval includes 0).
- vs DISCERN-literal: stop +5.71 [+1.87,+14.38]; fix01 +5.81; fix05 +6.22; fix10 +6.71; arm cheaper on only 3/20 datasets.
- vs gated deployment: about -37 [-110,-16] for every arm (cheaper on 17/20).

## Scoring of pre-stated expectations
(i) P7s_stop cheaper than native on net cost: HOLDS (-1.46, CI excludes 0). On these streams monitoring labels are pure cost: there are no reversals in the replay.
(ii) Higher floors cost more: HOLDS monotonically (stop < 0.01 < 0.05 < 0.10 < native in cost).

## What it means (honest)
- With no reversals, buying fewer labels after promotion is strictly cheaper, so the native floor is the reason P7s trails the other arms here; the premium for keeping rollback possible is about 1.5 cost units, which the reversal study (B) is meant to price.
- Even at 78 labels, equal to DISCERN-literal's 78.6, stop-at-verdict P7s loses to DISCERN by 5.7. The gap is therefore not label spend: loss is 280.5 vs 274.7 (5.8 units), i.e. P7s promotes later or less often. This confirms G1 (switch timing) and shows that no post-promotion acquisition rule, including stopping, can close the gap on these streams. Any claim that adaptive post-promotion acquisition beats DISCERN here would be inconsistent with this result; the case for the paper must rest on reversal regimes, not on stable-stream net cost.
- Phase 1 conditional tree: P7s is not competitive with the strongest reversible comparator on stable streams; the gap arises from delayed certification, not inefficient post-promotion acquisition.

## Swapped-role harm control (switching is the wrong move; runs/n2_swap.jsonl vs frozen C6b; N2_RESULTS_SWAP.json)
Means over 307 episodes: native P7s cost 253.36 (labels 141.2, switches 0.11); stop 255.11 (136.4, 0.08); fix05 254.68; fix10 254.08; DISCERN-literal 251.93 (78.6 labels, 0.06 switches).
Paired differences, arm minus reference: stop vs native +0.81 [-0.23,+5.26] (cheaper on only 7/20 datasets); fix05 vs native +0.62 [-0.19,+3.87]; fix10 vs native +0.32 [-0.18,+2.17]; stop vs DISCERN-literal +2.87 [-0.11,+7.18] (3/20). Dev and confirm agree in sign.
Reading: when the challenger is actually worse, the pre-stated expectation (i) FAILS for the net-cost sign: stop-at-verdict is not cheaper than native (point estimate +0.81, interval includes 0). The native floor's monitoring labels are recovered through loss: native P7s deploys the challenger slightly more often (0.11 vs 0.08 switches) but loses less (loss 245.8 vs 247.9), i.e. its monitoring catches some wrong promotions. Consistent with the Phase 2 premise that monitoring has value when promotion is wrong, but the effect is small (about 1 to 2 loss units), the interval includes zero, and P7s still spends 141 labels here vs DISCERN-literal's 79. Net: monitoring pays a little under wrong promotion and costs about 1.5 under right promotion on these streams; no sign-robust break-even claim is made from this.
