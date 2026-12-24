# T46 and T47 preregistration (written before either run)

Round 13 reviewers asked for (i) price sensitivity of the break-even and (ii) an achievability result that is provable, not only simulated.

## T46: break-even against prices, matched promotion
Data: T28_RUNS.jsonl.gz (VE5b and StopMatched, 26,500 paired runs; stored prices c_q 0.05, c_s 5). For each price pair the cost of every run is recomputed as cost + (c_q - 0.05) * labels + (c_s - 5) * n_rb, with the T28 analysis otherwise unchanged (episode weighting, matched promotion, prevalence 0.063, family bootstrap with seed 0, 2000 resamples). Grid: c_q in {0.0125, 0.025, 0.05, 0.10, 0.20} crossed with c_s in {1.25, 2.5, 5, 10, 20}. Reported: pi*, its 95% interval, and whether the audit prevalence 0.063 lies below pi*.
Reading fixed now: the paper states the range of pi* over the grid and the price pairs at which prevalence exceeds pi* (if any); it does not claim the ordering is robust to prices unless prevalence is below pi* in all 25 pairs. The 5, 0.05 cell must reproduce T28 (0.278).

## T47: a provable lower bound on the saving of the certified burst policy
Proposition 6 (stated in the paper, proved in the appendix): in a from-promotion world with independent disagreement steps (challenger loses with probability q0 <= 1/2 if stable and q1 > 1/2 if reversed, reversal with probability pi), the policy that labels the first B steps, releases labels d steps later, and rolls back when the mixture wealth over the lambda grid Lambda (|Lambda| = L, bets 0.1,...,0.9) reaches 1/alpha has false-rollback probability at most alpha and, for every lambda in Lambda with mu = E log(1 - lambda d) > 0 under the reversal and B mu > kappa = log(L/alpha), saving over Stop at least
 pi [ (1 - p)(g (H - d) - c_s) - g (kappa + log(1 + lambda)) / mu ] - c_q B - (1 - pi) alpha [ c_s + (1 - 2 q0) H ],
with g = 2 q1 - 1, p = exp(-2 (B mu - kappa)^2 / (B r^2)), r = log((1 + lambda)/(1 - lambda)), assuming g (H - B - d) >= c_s. The script maximises over lambda.
Numerical check (the nine T43 cells; B 120, H 500, d 6, c_q 0.10, c_s 5, alpha 0.05, q0 0.3): the lower bound must not exceed the T43 final-seed saving by more than 2 SE in any cell (a violation means an error in the statement or the proof and is reported as such). Reported: lower bound, T43 saving, Proposition 5 bound, and bound / lower bound.
Reading fixed now: if the check passes, the paper states the proposition and the cells in which the lower bound is positive and within a factor 2 of the Proposition 5 bound; cells where the lower bound is vacuous are reported as vacuous.
