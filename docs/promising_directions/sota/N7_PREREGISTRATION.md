# N7-N10 pre-registration: reversal-adaptive acquisition candidates V1, V2 (Phase 3)

Committed BEFORE any validation- or final-block run of V1/V2 (dev-block development runs are allowed and will be labelled). Design brief from N6_DIAGNOSTIC.md: cheap monitors fail because of (1) HT weight 1/q on the rollback test, (2) stale cumulative evidence, (3) the reserve being spent before onset.

## Common structure (both candidates; the promotion side is unchanged = DISCERN-literal CS, eps=0, as in FrontReserveStop)
- Pre-promotion: label every disagreement while remaining budget > R (R=80); then no labels (reserve kept).
- Promotion: first time the (weight-1) CS lower bound on G exceeds 0. The existing certificate and threshold are unchanged (Phase 3 task 1).
- Post-promotion acquisition (predictable, issue-time propensity frozen): on every disagreement query with probability q_t = clip(R_rem / (rho_hat_t * (T - t)), q_lo, 1), where R_rem = labels still available, rho_hat_t = (n_dis + 0.25*20)/(t + 20) (the repo's pacer prior), q_lo = 0.02. This spends the reserve evenly over the remaining horizon. Hard budget enforced by the simulator.
- Rollback test: unweighted CS on the queried-disagreement differences d in {-1,+1}, restarted after every K=50 queried disagreements; roll back (deploy incumbent, stop) when the current window's upper bound on G is below 0, at level alpha=0.05 per window (NOT alpha-allocated across windows; the false-rollback rate is measured in N15, the guarantee is not claimed).
## V1 = the common structure.
## V2 = V1 with a state-dependent multiplier m_t in {1, 2} on q_t: m_t = 2 while the current window has >=10 queried disagreements and its running mean of d is below +0.10 (a deterioration signal), else 1; q_t = min(1, m_t * q_t). Depends only on past labels (predictable).
## V3 (economic acquisition J(q)): NOT built unless V1/V2 show a tuned improvement worth explaining; decision recorded after N10.
Constants (R=80, K=50, q_lo=0.02, 0.10 threshold, 10-sample minimum, multiplier 2) are fixed now and are NOT tuned on validation or final data. Dev-block exploration may add candidates only before this file is committed; afterwards any change is a new, labelled candidate.

## Evaluation (validation block, seeds 101000:101500 primary cells: center, onset=500, adv=0.4, regime=stable, regime=no_benefit; other cells 101000:101100)
Arms: V1, V2, fr80_q05 (selected comparator), P7s_native, P3b_ungated, P7s_stop, discern_literal.
Selection rule V1 vs V2 (registered): lowest mean net cost over the three reversal cells (center, onset=500, adv=0.4) subject to (a) stable-world false rollbacks <= 0.05 per world and (b) stable-world label saving >= 25% vs P3b; ties (paired CI includes 0) go to V1. The selected candidate is frozen (commit hash recorded) before any final-block run.
Gates vs the selected comparator fr80_q05 and vs P3b/P7s_native (IJCAI_PROTOCOL section 4), reported honestly even if unmet: matched detection with fewer labels (>=20% fewer labels at detection within 5 pp of the strongest detecting comparator), net cost lower than stop-at-verdict in the strong cell with paired CI excluding 0, stable label saving >= 25%.

## Ablations (N10, validation block, adv=0.4 and stable cells only)
V1 minus each ingredient: weighted CS instead of unweighted; no restart (cumulative); constant q_mon=0.3 instead of paced; no reserve (R=0). Each is one arm; the claim "ingredient X matters" requires its removal to lose >=0.15 detection or >=5 net cost at adv=0.4 (paired CI excludes 0).

## Required unit tests (before any run)
Budget never exceeded; replay with future labels altered leaves all past decisions unchanged (causality); each queried record carries the frozen issue-time propensity; V2 multiplier depends only on past labels; determinism.
