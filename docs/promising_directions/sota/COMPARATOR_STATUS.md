# Comparator status (C4 and C5 consolidation, 2026-12-15)

Source of truth for how each published method is used in the C6 comparison and what is unverified. Machine-readable twin: `scripts/promising_directions/sota/baseline_registry.py`.
All code is ours, written from the papers; **no author code was run for Sawade, DISCERN, Online LLM Picker, SMCS, Model Selector's epsilon rule or Xu et al.** (U2).

| Method | Class | In C6 suite | What is verified | What is BLOCKED or unverified |
|---|---|---|---|---|
| Gated deployment (Karampatziakis 2021) | adapted | yes, primary | confidence-sequence thresholds by tests | none located; our cap and pacing added |
| DISCERN literal (arXiv:2609.17560 v2) | adapted | yes, primary | Algorithm 1 re-read against v2 | no author code; eps/Tier-0 semantics under a switch cost are ours |
| DISCERN paced (`discern_style`) | diagnostic | yes | n/a | not the published protocol; do not cite as DISCERN |
| Sawade et al. 2012 | component-only | **no** | Derivation 4 radicals re-derived by hand; 11 tests | two-model only (Eq. 15 not ported); `window_frac` is ours; no calibrated posterior on a loss-only stream |
| Model Picker | adapted | yes | numerically checked against author code (clone) | budget cap is ours; query rule collapses to disagreement-gated sampling at m=2 |
| Model Selector | adapted (causal) | yes | native pool reproduction checked against clone | the rule mapping grid-search output to per-dataset epsilons is not in the repository (`metric` picks one rule); streaming use is an adaptation |
| Online LLM Picker | adapted | yes | formulas from the paper | `eps` in the learning rate not recoverable (ours: 1e-8); burn-in spends the cap early; m=2 untested by authors |
| Xu et al. acquisition | component-only | yes (acquisition only) | none numerically | author code has a syntax error as shipped and needs torch; normaliser reading unverified |
| SMCS (Arnold et al.) | component-only | yes (+ retain incumbent) | confidence-set construction by tests | a confidence set is not a switching policy; the attached rule is ours |
| CAMS | adapted | **no** | numerically checked against author code | needs a development-trained advice policy; ours, not the authors', so not reproducible as published |
| Variance minimisation | adapted | **no** | native pool path checked | LURE is exact only for pool sampling; needs a development surrogate |
| Drift2Act | inapplicable | no | applicability report | action space is recalibrate/TTA/rollback/retrain |
| Expert Advice with Costly Observations | inapplicable | no | applicability report | cost model charges per expert observed; one label reveals both models' losses |

## Structural caveat that applies to every row
Five acquisition rules (Model Picker, Online LLM Picker, variance minimisation, Xu acquisition-only, Model Selector) collapse to disagreement-gated sampling for two models and binary labels, and Sawade's `active!=` baseline is the same thing (his paper states it; credit his Section 3.2). So the comparison is among stopping and deployment rules and query-rate schedules, not among instance-level acquisition rules.

## What C4 and C5 conclude
- **C4 (Sawade):** nothing is missing that a loss-only replay could use. His acquisition reduces to the disagreement-gated sampler every policy here already shares, and his calibrated variant needs a posterior over features we do not have. It is reported as component-only, not run as a comparator, with the citation obligation met in the paper.
- **C5:** Model Selector, Xu, Online LLM Picker and CAMS keep the caveats above. Xu stays an "unverified adapter" until U2 supplies runnable author code.
- Registry/suite consistency is machine-checked (`test_sota_common_evaluator.py`).
