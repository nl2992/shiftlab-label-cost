# DP protocol (T06/T07/T08), written 2026-12-22 before any new DP result is read

Existing reference only: `sota/P3_14_DP.md` (belief DP, no delay, optimum 109.2 in reward units). Nothing from it is reused as a result here.

## 0. Questions
Q1. Where, if anywhere, does monitoring beat the best label-free policy under the most optimistic information model? (fundamental)
Q2. How much of the attainable improvement over the best label-free policy does VE5b capture in the regimes where it was tested? (algorithmic)
Q3. What does the optimal acquisition rule look like (belief, budget, time)? (structure)

## 1. Stylised model (both tiers)
Clock = disagreement steps (the DP never sees agreements). A promotion has just been certified. Challenger deployed; incumbent is the rollback target.
World: stable with probability 1 - pi; reversed with probability pi at a geometric onset (per-step hazard h so that P(onset within H) = pi; the hazard is a deterministic function of t, hence the belief that the reversal has occurred is one-dimensional). Persistent after onset.
Labels: a queried disagreement shows d in {win, loss} for the challenger: P(loss) = q0 = 0.5 stable (boundary; q0 = 0.4 as a diagnostic), q1 = 1 - p1 after onset, p1 in {0.15, 0.30, 0.40} (win probability after reversal).
Cost units = mistakes per disagreement plus prices (as the simulator): staying with the challenger costs P(loss) per step in expectation, the incumbent 1 - P(loss) after a switch, so a reversed challenger costs (2 q1 - 1) = Delta extra per step and a stable one gains (1 - 2 q0)... = 0 at the boundary (a rollback in a stable world costs only c_s plus the lost gain g0 = 1 - 2 q0 per step, 0 at q0 = 0.5, 0.2 at q0 = 0.4). Label price c_q, switch cost c_s, one rollback ends the episode (absorbing).
Actions each step: continue (no label), buy a label (if budget left), roll back.
Objective: minimise expected net cost (loss + c_q labels + c_s switches) over the horizon.

## 2. Two tiers
**Tiny exact tier** (H in {12, 20, 30}, B in {4, 8, 12}, D in {0, 1, 3}, pi in {0.05, 0.25, 0.5, 0.8}, p1 in {0.15, 0.30, 0.40}, c_q in {0.05, 0.2, 0.5} relative to c_s = 2, alpha 0.05 primary / 0.10 diagnostic). State enumerated exactly including pending labels (outcome-unknown, issue age) for D >= 1. Purposes: verify the solver against brute-force expectimax over the full history tree (must agree to 1e-9), measure the effect of delay and of the constraint exactly, and build the certificate-constrained DP (constant bet lam = 1/2 wealth state, if the state space stays under 5e6; otherwise recorded as not built).
**Realistic tier** (belief grid; H from 500 to 2000 disagreement steps scaled from T = 2000 events at rho 0.25; B = 120 post-promotion labels; p1 in {0.15, 0.30, 0.40}; onsets matching VE5b's tested cells: early, 500, 1000 events; pi in {0.05, 0.25, 0.5, 1.0}; c_q 0.10, c_s 5; D = 24 events). Labelled approximate. Grid checked at 201, 801, 3201 belief points; the reported value is the 801-point one and the difference to 3201 must be below 0.5 cost units, else 3201 is used. Delay is not modelled at scale: a zero-delay agent can mimic any delayed agent by ignoring labels, so the zero-delay DP value is an upper bound on the attainable improvement for every delayed policy (an optimistic denominator). Delay-exact values come from the tiny tier only.

## 3. Benchmarks (all report expected net cost, labels, detection, false-rollback probability, expected detection delay, budget use)
B0 stop-at-verdict (never label, never roll back).
B1 best label-free policy: blind rollback at the best fixed step (including never). The value of monitoring is C(B1) - C(DP), not C(stop) - C(DP).
B2 non-oracle DP, unconstrained, zero delay, exact belief: the optimistic bound used for any claim "monitoring cannot pay".
B3 non-oracle DP with the false-rollback constraint, Lagrangian: penalty mu times P(rollback in a world with no reversal by H) at the rollback action; sweep mu on a grid until the constraint (0.05, diagnostic 0.10) holds; report the frontier. This is the comparator for claims about VE5b's efficiency.
B4 certificate-constrained DP (tiny tier only, constant bet), isolates acquisition inefficiency given the certificate.
B5 oracle onset: unconstrained (rolls back at onset, buys nothing; equals the existing onset oracle, not rebuilt) and onset-known plus the level constraint (separates the cost of onset uncertainty from the cost of certification).
Delay-exact variant of B2 and B3 on the tiny tier.

## 4. Policies run against the same worlds (realistic tier)
Worlds sampled from the model above; every arm through `run_episode` with promotion forced at a fixed event, the same inherited remaining budget, the same prices, delay 24, paired seeds. Arms: stop, DISCERN-literal plus monitoring, periodic, DE-CuSum adaptation, VE3, VE4, VE5b, VE6, onset oracle, plus the DP policies (B2, B3) evaluated by forward simulation on the same seeds. Forward-simulated DP value must match backward induction within 3 Monte Carlo standard errors (this verifies the implementation). Seeds: forward-simulation block 148000-148499; solver tests use fixed small seeds. No VE5b parameter is changed. VE5b cannot act on the tiny tier (needs 8 negatives, 80-label reserve), so VE-series gaps are reported on the realistic tier only.

## 5. Interpretation rules (copied from the roadmap, fixed now)
Fraction captured = (C(B1) - C(VE5b)) / (C(B1) - C(B3)); reported only where the denominator is at least max(2 SE, c_s) = 5 cost units on the realistic tier (2 SE, or 0.1 c_s on the tiny tier).
>= 80%: VE5b reasonably efficient in that regime. 30-80%: meaningful but incomplete. < 30%: acquisition design leaves substantial room.
C(B2) >= C(B1) within the rule above (optimal monitoring cannot beat label-free): structural or economic limitation within the model.
Oracle onset wins, B3 does not beat B1: insufficient information about onset is the central limitation.
Alongside: gap to the information-advantaged oracle reported separately from gap to B3.
Constraint matters check: C(B3) - C(B2) is reported (the price of certification).

## 6. Done criteria
T06: tiny-tier solver verified against brute force, B2 and B3 and the delay-exact variants built, B4 built or recorded not built with the reason, the realistic-tier solver with grid refinement and forward-simulation agreement. T07: the arms run and the interpretation applied in `T07_DP_RESULTS.md`. T08: policy maps and threshold structure.

## Amendment 1 (2026-12-22, after the first 108 tiny-tier rows at q0 = 0.5, before any realistic-tier or VE-arm result)
Reason: at q0 = 0.5 a stable challenger is exactly as good as the incumbent, so a rollback in a stable world costs only c_s and a blind rollback at step 0 was optimal in every one of the 108 configurations completed (and at H = 60-500 even with free labels): that stable world does not represent a certified promotion. The primary stable world is now q0 = 0.3 (challenger wins 70% of disagreements, the simulator's advantage 0.4); q0 = 0.5 stays as the boundary diagnostic and its partial results are kept in T06_TINY_GRID_q05_partial.jsonl. The tiny grid is rerun with q0 = 0.3. Delay convention: D = 1 means feedback before the next step; the tiny grid uses D in {1, 2, 4}; H = 12 exact only (H = 20 exact cost minutes per configuration), H = 20 and 30 via the belief grid at D = 1 in the realistic-tier code. Fix found during verification: the closed-form incumbent-cost term in the grid solver had two sums swapped; the verified values are those after the fix (grid = exact = brute force; backward = forward Monte Carlo).
