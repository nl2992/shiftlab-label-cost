# C6b: harm control with swapped roles (pre-registered; run once)

Pre-registration `C6B_PREREGISTRATION.md` (committed before the run). 307 episodes, 100 paired seeds, incumbent and challenger columns exchanged so every switch is wrong. Run `runs/c6b.jsonl`, provenance `runs/c6b_provenance.json`, analysis `compare_harm.py`, results `C6B_RESULTS.json`. No validation problems. Harm = cost minus never-switch cost (dataset-weighted, family-clustered intervals as in C6).

## Harm per policy (swapped roles)
| policy | harm [95% interval] | mean switches | mean labels | benefit case (C6, cost minus never switch) |
|---|---|---|---|---|
| discern_literal | +4.9 [+2.1, +10.2] | 0.06 | 79 | −132.4 |
| gated_deployment | +6.1 [+4.0, +9.9] | 0.04 | 97 | −89.3 |
| **P7s** | **+7.0 [+4.1, +10.5]** | 0.11 | 141 | **−125.2** |
| xu_acquisition_only | +7.7 [+5.8, +10.7] | 0.07 | 158 | −122.1 |
| SMCS + retain incumbent | +11.8 [+8.6, +18.2] | 0.12 | 162 | −128.7 |
| model_picker_adapter | +12.2 [+4.8, +16.0] | 1.80 | 42 | −144.9 |
| online_llm_picker | +15.2 [+6.8, +19.1] | 2.21 | 62 | −143.3 |
| model_selector_adapter | +17.3 [+10.6, +21.3] | 1.72 | 162 | −141.2 |
Every policy loses against never switching in 93 to 99% of episodes by more than one cost unit, so no policy is harmless. For the certified rules the harm is mostly **label spend** (0.05 × 80 to 160 labels is 4 to 8 units; they switch on 0.04 to 0.12 episodes). The uncertified selectors make about 1.7 to 2.2 wrong switches per episode.

## Pre-registered primary comparisons (P7s harm minus comparator harm; a win needs an upper bound below zero)
- vs discern_literal: **+2.05 [−1.27, +5.02]**, no win.
- vs model_picker_adapter: **−5.28 [−8.14, +2.62]**, interval includes zero, **no win** under the registered rule (P7s has the lower harm on 10 datasets).
Secondary: P7s has clearly lower harm than the model selector adapter (−10.4 [−13.4, −3.9]) and than SMCS (−4.8 [−10.8, −1.8]); not distinguishable from gated deployment (+0.9), Xu (−0.8) or Online LLM Picker (−8.2 [−11.5, +1.0]).

## Decision rule outcome
The registered rule said: if uncertified selectors incur large harm while certified ones do not, claim a trade; if P7s also incurs substantial harm, narrow the claim. Result: the uncertified selectors do incur 2 to 3 times P7s's harm, but P7s's own harm is not small relative to the best certified rules, and neither primary comparison clears the registered bar. The honest statement is therefore:

**P7s offers lower harm than uncertified selectors but gives away more benefit-case saving than it saves in harm, and DISCERN as printed is better than P7s in both cases.**

## Expected cost when a fraction pi of updates is harmful (dataset-weighted; not pre-registered, derived from the two runs)
Difference P7s minus comparator in the benefit case and in the harm case, and the harmful-update share at which P7s is cheaper in expectation:
| comparator | benefit-case diff | harm-case diff | P7s cheaper in expectation when |
|---|---|---|---|
| discern_literal | +7.2 | +2.1 | **never** (DISCERN is cheaper in both cases) |
| gated_deployment | −36.0 | +0.9 | pi below 0.98 (almost always) |
| model_picker_adapter | +19.7 | −5.3 | pi above 0.79 |
| online_llm_picker | +18.1 | −8.2 | pi above 0.69 |
| model_selector_adapter | +16.0 | −10.4 | pi above 0.61 |
| SMCS + retain incumbent | +3.4 | −4.8 | pi above 0.42 |
| xu_acquisition_only | −3.1 | −0.8 | always (component only) |
So protection against harmful updates does not rescue P7s against the uncertified selectors unless most updates are harmful, and DISCERN as printed is never beaten. The benefit/harm split rests on swapped real streams (a synthetic harm scenario) and a headroom-screened benefit set.

## What this means for the paper
The method claim now reads: P7s is a certified, budget-capped, switch-cost-aware promotion and rollback rule that beats gated deployment on cost in both cases of this benchmark and beats the other certified rules except DISCERN as printed; it does not beat DISCERN. The paper cannot claim state-of-the-art net cost or that its certificate pays for itself against uncertified selectors outside harm-dominated regimes. The contribution has to be framed around the economics (switch cost, delay, budget, repeated promotion and rollback, reversal analysis) and the negative result relative to DISCERN, or the method must be improved (a path the plan does not currently include).
