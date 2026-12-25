# T53: the economic necessary condition, simplified, with sensitivities

Analytic and numeric; no seeds. Delta = 2 q1 - 1 is the reversal strength; the table entries are the smallest Delta at which Proposition 5 can hold (nan: never).
Base point: {'pi': 0.05, 'H': 2000, 'q0': 0.5, 'alpha': 0.05, 'rho': 0.25, 'D': 24, 'c_q': 0.05, 'c_s': 5.0}.

## Special cases (closed forms, checked against the numeric boundary)

Let g = rho * Delta (excess loss per event while reversed), gross = pi * P * (g (H - D) - c_s) and harm = (1 - pi) a (c_s + g0 ell), spend = c_q (pi kl(P,a)/KL1 + (1 - pi) kl(a,P)/KL0).
1. Free labels and no false rollback (c_q = 0, a = 0, P = 1): the condition reduces to rho * Delta * (H - D) > c_s, that is H > D + c_s / (rho Delta): the horizon must outlast the delay plus the switch cost divided by the per-event excess loss. Prevalence drops out.
2. Immediate feedback (D = 0): same with D = 0.
3. Zero switch cost (c_s = 0): the gross term is positive for any Delta > 0 and the condition is carried by the spend term, c_q kl(P,a)/KL1 against pi P rho Delta H.
4. Rare reversals (pi small): the spend on stable worlds, c_q (1 - pi) kl(a,P)/KL0, does not vanish while the gross term scales with pi, so a small a and a large P must be traded; the label-free benchmark alpha * max(L, 0) with L = pi (g (H - D) - c_s) - (1 - pi) c_s is then the reference.

Check of case 1 (c_q 0, a 0, P 1, pi 1): H, Delta, closed-form horizon, numeric bound, sign agrees

| H | Delta | D + c_s/(rho Delta) | V | agrees |
|---|---|---|---|---|
| 100 | 0.2 | 124 | -1.2 | True |
| 100 | 0.4 | 74 | 2.6 | True |
| 100 | 0.8 | 49 | 10.2 | True |
| 300 | 0.2 | 124 | 8.8 | True |
| 300 | 0.4 | 74 | 22.6 | True |
| 300 | 0.8 | 49 | 50.2 | True |
| 1000 | 0.2 | 124 | 43.8 | True |
| 1000 | 0.4 | 74 | 92.6 | True |
| 1000 | 0.8 | 49 | 190.2 | True |
| 3000 | 0.2 | 124 | 143.8 | True |
| 3000 | 0.4 | 74 | 292.6 | True |
| 3000 | 0.8 | 49 | 590.2 | True |

## Sensitivity of the boundary (elasticities of the smallest Delta, by finite difference at the base point)

| parameter | base | smallest Delta at base | elasticity d log Delta / d log x |
|---|---|---|---|
| pi | 0.05 | 0.137 | -0.56 |
| H | 2000 | 0.137 | -0.60 |
| rho | 0.25 | 0.137 | -0.59 |
| D | 24 | 0.137 | 0.01 |
| c_q | 0.05 | 0.137 | 0.20 |
| c_s | 5.0 | 0.137 | 0.39 |
| alpha | 0.05 | 0.137 | 0.00 |

## Dependence on delay and on the false-rollback tolerance

| D (events) | alpha 0.01 | alpha 0.025 | alpha 0.05 | alpha 0.1 |
|---|---|---|---|---|
| 0 | 0.137 | 0.136 | 0.136 | 0.136 |
| 4 | 0.137 | 0.137 | 0.137 | 0.137 |
| 8 | 0.137 | 0.137 | 0.137 | 0.137 |
| 24 | 0.137 | 0.137 | 0.137 | 0.137 |
| 100 | 0.141 | 0.141 | 0.141 | 0.141 |
| 300 | 0.150 | 0.150 | 0.150 | 0.150 |

## Smallest Delta over prevalence and horizon (q0 0.5, base prices)

| pi | H 300 | H 1000 | H 3000 | H 10000 |
|---|---|---|---|---|
| 0.01 | 0.533 | 0.348 | 0.234 | 0.134 |
| 0.025 | 0.414 | 0.258 | 0.158 | 0.071 |
| 0.05 | 0.339 | 0.199 | 0.106 | 0.039 |
| 0.1 | 0.275 | 0.143 | 0.062 | 0.020 |
| 0.25 | 0.195 | 0.076 | 0.027 | 0.008 |
| 0.5 | 0.132 | 0.041 | 0.013 | 0.004 |

Reading. The boundary is driven by horizon, prevalence and per-event excess loss (elasticities about -0.6 each) and, more weakly, by the switch cost (0.39) and the label price (0.20). It is insensitive to the false-rollback tolerance alpha because the maximiser of the bound sits at a false-rollback probability well inside the allowed range, and nearly insensitive to the delay until the delay is a sizeable share of the horizon (Delta 0.137 at D 24, 0.141 at 100, 0.150 at 300). The bound is necessary only: the measured regimes of T48 are smaller than the region it allows.
