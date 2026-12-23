# T26 preregistration: computations from the ARIS-style review (written 2026-12-22, before any T26 run)

Scope: four computations. The review's class-count prescription is already covered by T05_BLOCKWISE.md (b in {1,2,4,8,24}); it is cited, not rerun. No constant of any arm is changed. Native threshold stays at h = 8 (T23, chosen on seeds 149500-149799). Seeds 151000-152999 are unused (checked with git grep before the run).

## A. Zero-delay optimum executed under delay (seeds 148000-148499, the T07 worlds; deterministic replay, no tuning)
Execute the stored zero-delay DP policy with delay 24 events: a purchased label updates the belief when it arrives (first disagreement step at or after position + 24 events); purchases are decided from the stale belief; budget decrements at purchase. Cells: pi in {0.05, 0.25, 0.5} x p1 in {0.15, 0.30, 0.40}. Output: cost, retained share R = (labelfree - degradedDP)/(labelfree - DP) per cell, and VE5b's share of (labelfree - degradedDP).
Fixed reading: in cells where the zero-delay gain exceeds 5, if R >= 0.8 in all of them the paper says the zero-delay optimum is nearly delay-robust; if R < 0.5 in any of them it says delay removes that share of the zero-delay gain and quotes VE5b against both references; otherwise it reports the range.

## B. Necessary condition at the synthetic prices (analytic)
Evaluate the Proposition's bound at c_q = 0.10, c_s = 5, rho = 0.25, D = 24, alpha = 0.05, H = 2000 events (500 disagreements), q0 = 0.3, q1 = 1 - p1, pi in {0.05, 0.25, 0.5}, with a value-of-labels form (bound minus the bound's value at P = a). Check against the T07 arms: for every cell and arm, the mean saving over Stop must not exceed the bound plus 2 standard errors. A violation is reported as a failure of the bound and stops the paper's use of it.

## C. Guarantee-value stress test (seeds 151000-151499; 500 worlds per cell and arm)
Stable worlds (challenger not worse: a_good > 0) and early strong-reversal worlds (onset 500, adv 0.4) under four generators: A (rho 0.25, a_good 0.4, the calibration generator), B (rho 0.25, a_good 0.2), C (rho 0.25, a_good 0.0, the null boundary), D (rho 0.5, a_good 0.4), E (rho 0.10, a_good 0.4). Arms: Stop, VE5b, DECuSum, NativeDECuSum at h = 8 (not recalibrated). Budget 200, T 2000.
Fixed reading: "the guarantee is what transfers" if the native detector's unnecessary-rollback share has an exact 95% lower bound above 0.10 in at least one stable generator while every level-alpha arm has an exact upper bound at most 0.05 in all stable generators; "no transfer failure shown" if the native detector stays within 0.10 in all; otherwise "mixed", reported as is.
alpha frontier: VE5b with alpha in {0.01, 0.05, 0.20} on generator A, stable and early reversal (seeds 151500-151999), reporting cost and unnecessary-rollback share.

## D. Budget-paced floor (seeds 150500-150999; scenarios S01, S03, S04, S10)
VE5b-paced: same as VE5b except the post-promotion floor is min(0.05, 0.5 * remaining_budget / (expected remaining disagreements)), with the expected number from the observed disagreement rate and the remaining horizon; predictable, so Theorem 1 applies. Labelled post-confirmation. Arms: Stop, VE5b, VE5b-paced. Fixed reading: report the paired cost difference VE5b-paced minus VE5b with a bootstrap interval; the paper says the pacing "helps" in a scenario only if the interval excludes 0 in the favourable direction, and states that it was added after the frozen block.

## E. Regime map figure
From existing numbers only (T01/T07/T10/T11): the (pi, Delta) plane with the necessary-condition boundary at the synthetic prices, the T07 cells coloured by the sign of VE5b minus label-free, and the natural prevalence interval and observed Delta. No new inference.
