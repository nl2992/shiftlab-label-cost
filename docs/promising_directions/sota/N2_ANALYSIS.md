# N2 analysis (main run, 307 episodes x 100 paired seeds; swapped-role harm control PENDING)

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

## Pending
Swapped-role harm control (runs/n2_swap.jsonl) and its analysis; to be appended here.
