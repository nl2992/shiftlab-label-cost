# T17 narrative decision

Decision: narrative A, limits and economics of paying for labels to monitor a promoted model. VE5b is an illustration of what a heuristic achieves against the benchmarks, not a claimed state-of-the-art method.

## Evidence in hand and what each piece supports
| Claim | Evidence | Strength |
|---|---|---|
| Corrected economic necessary condition: reversal strength, prevalence, horizon and label cost jointly bound any monitor's value; the label-spend term binds only for rare reversals and short horizons | T01 (Prop. 5'), 7 tests; label-free break-even column | proved, standard assumptions A1-A6 |
| Under the strong (full-past) null the class-wise certificate has level alpha; the deployed single-product certificate has false-rollback 0.116 to 0.136 under the weak null at delay 24; no block-level certificate beats class-wise | T04, T05 (negative) | simulated plus proved validity |
| Finite-budget detection is limited: the ceiling is vacuous except at budget or window corners | T03 (48 cells, 0 violations, LOOSE) | negative / diagnostic |
| An optimal belief-based monitor (paired replay, same worlds as the arms) beats the best label-free policy by 77.0 +- 2.4 cost units at prevalence 0.5 with a strong reversal, by 16.7 to 45.2 at prevalence 0.5 with weaker reversal, and by 0.2 to 7.7 at prevalence 0.05; the policy is a two-threshold rule in belief | T06 to T08 (paired numbers from T07) | stylised world, approximate DP verified against exact |
| VE5b's paired fraction of the attainable gain: 0.47 and 0.58 (two cells, intervals inside 30-80%), 0.77 and 0.78 (intervals touch 80%), 0.44 with interval [-0.05, 0.65] at prevalence 0.05; negative for mild reversal (p1 = 0.4); VE5b and all other arms pay to learn prevalence | T07 | paired, stylised |
| On untouched seeds VE5b beats stop-at-verdict by 23% and 10% (early, middle onset), not late onset, not long fixed-budget horizon. Confirmatory gate missed 0 of 3 because the native DE-CuSum detector is cheaper (6-15%) but spends 4-14% false rollback. Exploratory: against the strongest level-alpha comparator the same margins would be met in 2 of 3 scenarios (S03 -5.9%, S04 -6.6%) | T10 | frozen confirmatory plus labelled exploratory addendum |
| Natural reversals are rare: 6.3% of 379 episodes (family bootstrap [2.1%, 17.0%]); VE5b's break-even prevalence is 0.20; on natural drift it does not pay on average | T11, T12, T13 | 11 families |

## Alternatives rejected
B (VE5b as a method contribution): the preregistered gate was missed 0 of 3 against the native detector, and VE5b's natural-drift effect is neutral or negative outside spliced streams (T12). C (a negative-results-only paper): the economic bound, validity analysis and DP benchmark are positive, checkable contributions.

## Claims the paper may make
- Proposition 5' and its regimes; the weak-versus-strong null distinction with the deployed numbers; the class-wise certificate and the negative block-level result; the DP benchmark and optimality gaps in the stylised world; the prevalence and break-even audit; VE5b as an illustration that captures a large part of the attainable gain in strong, frequent reversals and leaves the mild-reversal regime to label-free rollback.
## Claims it may not make
- That VE5b is state of the art or beats DE-CuSum-style detectors; that monitoring pays on natural drift; that the detection ceiling is tight; any end-to-end superiority claim from fixed-promotion tables; novelty for Ville-type certificates, union bounds or Wald-type bounds.

## Open dependencies
Second human review of the proofs (BLOCKED, user); DISCERN citation (BLOCKED, user); independent natural families (BLOCKED, user approval for downloads).
