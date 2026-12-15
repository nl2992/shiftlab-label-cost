# G2: pre-registration of method candidates (written before any candidate was run)

Motivation: `G1_ANALYSIS.md`. On the dev split P7s is 8.3 cost units above DISCERN-literal; label spend after promotion explains ~1.9; the rest is later switching, hypothesised to come from pacing the 200-label budget over the whole remaining horizon.

## Change (single knob, default off)
`PlusParams.pace_horizon` (default `None` = published P7s). With value H the pacer is `q = clip(r * rem / (rate * min(T - t, H)), p_min, 1)`. Propensities remain predictable, q >= p_min = 0.05, bets stay lam <= q/2, so Proposition 1 is untouched; only label spend and timing change. Frozen results are unchanged when the knob is off (checked by the existing tests).

## Candidates (exactly three; no others may be added after seeing results)
- E1: H = 500
- E2: H = 200
- E3: H = 1 (label every disagreement until the budget ends, the DISCERN acquisition rule inside P7s's certificate)

## Evaluation (dev split = even episodes, 20 streams; 100 paired seeds; dataset-weighted)
1. Net cost vs DISCERN-literal and vs native P7s (C6 objective, delay per dataset).
2. Harm control (C6b, swapped roles): harm = cost minus never switch.
3. Reversal detection and end-to-end cost on the five reversal streams (REVERSAL_PROTOCOL moderate cell, plus full reversal at 50% onset), vs native P7s.

## Selection rule (fixed now)
A candidate survives only if on dev: (a) net cost is lower than native P7s; (b) harm is not more than 2.0 units worse than native P7s; (c) pooled moderate-cell detection is not more than 0.05 below native P7s (0.03 native on air_Dingling etc.; pooled value taken from the reversal harness). Among survivors choose the lowest dev net cost. If none survives, G is reported as negative and the narrow framing stands.

## Then
One confirm-split run of the single chosen candidate with the unchanged C6 rule (beat the strongest primary comparator on >= 5 datasets in >= 3 families, aggregate interval below zero). Confirm-split use happens once. A pass is still development-family evidence; independent confirmation stays blocked on D.

## Known risks stated in advance
- Eager acquisition exhausts the budget earlier, which may weaken reversal detection after promotion.
- The 7 families are shared with development, so dev-split tuning on a three-point grid is mild but not independent selection.
