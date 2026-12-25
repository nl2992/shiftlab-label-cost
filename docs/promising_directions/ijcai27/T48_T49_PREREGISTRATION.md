# T48 / T49 preregistration (V2 items 3.1 to 3.5), written before any run

Code: scripts/promising_directions/ijcai27/bench_core.py (frozen VE5b and detectors, committed at 3f121de), t48_benchmark.py, t49_processes.py.
Fresh seeds only. Nothing below is tuned on confirmation seeds; thresholds of uncertified detectors are set on development seeds only.

## T48 Part A: feasibility map across a space-filling design (E2)
Design. 128 points of a scrambled Sobol sequence (scipy.stats.qmc, seed 186001) on eight coordinates, each snapped to the nearest level:
prevalence pi in {0.01, 0.025, 0.05, 0.10, 0.25, 0.50, 0.75}; reversal law p1 in {0.05, 0.10, 0.15, 0.25, 0.35, 0.40} (q1 = 1 - p1; q0 = 0.3 fixed);
budget in {100, 200, 400} (the frozen VE5b reserves 80 labels, so budgets 25 and 50 are not applicable and are reported as such); delay in events
in {1, 2, 4, 8, 16, 24}; disagreement rate rho in {0.05, 0.10, 0.25, 0.50}; label price c_q in {0.01, 0.05, 0.10, 0.25}; switch cost c_s in
{0, 1, 5, 10, 20}; horizon T in {500, 1000, 2000, 5000}. alpha = 0.05. Process: immediate (reversal from the promotion with probability pi),
the setting Proposition 5 assumes.
Arms: Stop, LabelFree (best fixed rollback step chosen on 150 development worlds per cell from {never} and ten equally spaced steps), OracleOnset,
and the certified arms VE5b and FixedRate. 300 confirmation worlds per cell, paired by seed.
Seeds: development 186000 + 1000 c + i (i < 150); confirmation 400000 + 1000 c + i (i < 300), c the cell index.
Per cell the Proposition 5 bound V* is computed with best_advantage (t01_economic_bound.py) at (pi, H = T, q0, q1, alpha, rho, D = delay, c_q, c_s).
Verdict per arm and cell from the paired 95 percent bootstrap interval of saving over Stop: pays (lower > 0), harmful (upper < 0), marginal otherwise.
Registered checks: (a) violations: cells with V* <= 0 in which a certified arm pays; the count must be zero, otherwise the cell is listed and the
assumption mismatch or the bug is diagnosed before any text claims the condition holds; (b) the fraction of V* > 0 cells in which VE5b pays,
and the fraction in which it is harmful, with Wilson intervals over cells; (c) the cells where V* > 0 but no certified arm pays are listed as the
gap between necessary and attained. No pass/fail threshold is set on (b) and (c); they are reported.

## T48 Part B: matched-risk comparison (E1)
Cells: the first 24 Part A cells with V* > 0 in design order. For alpha in {0.01, 0.025, 0.05, 0.10}: VE5b run at that alpha, against
NativeDECuSum with threshold h chosen per cell and alpha as the smallest value on {2,3,4,5,6,8,10,12,15,20} whose false-rollback frequency in 200
development stable worlds (process forced stable) is at most alpha. Development seeds 186000 + 1000 c + 200 + i; confirmation worlds 400000 + 1000 c + 300 + i,
i < 600, process immediate with the cell's pi (stable worlds supply the false-rollback estimate). Reported per cell, alpha and arm: false-rollback
frequency with Wilson interval, detection probability with Wilson interval, median detection delay, mean labels, saving over Stop with paired
bootstrap interval; and the price of validity = saving(native) - saving(VE5b) with paired interval. The comparison is a measurement of that price, not a
ranking claim. Where the native false-rollback frequency on confirmation exceeds alpha the calibration did not transfer and the cell is flagged.
Aggregation across cells uses the cell as the unit (median and interquartile range of the price, number of cells where native saves more).

## T49 Part C: reversal processes (3.2)
Ten processes (stable, immediate, geometric, uniform, late, gradual, temporary, multiple, markov, bursty) at T = 2000, rho 0.25, B 120, delay 24, c_q 0.10,
c_s 5, alpha 0.05, for (pi, p1) in {(0.25, 0.15), (0.5, 0.30), (0.10, 0.15)}. Arms: VE5b, FixedRate, NativeDECuSum (h from the matched-risk rule at alpha 0.05
on 200 development stable worlds per cell, seeds 186000 + 150000 + ...), Stop, LabelFree, OracleOnset. 500 worlds per process and cell, seeds 600000 + 1000 k + i.
Report saving with paired interval, detection, false rollback and median delay.

## T49 Part D: dependence at fixed marginals (3.3)
Process stable and geometric, (pi, p1) = (0.25, 0.15), persistence of the hidden regime in {None, 0.8, 0.95, 0.99}, regime swing 0.15 (the marginal
loss probability is preserved by a symmetric swing; verified in tests). 1000 worlds per setting, seeds 800000 + 1000 k + i. Report the false-rollback frequency
of certified and native arms in stable worlds, detection and saving in geometric worlds. Statement under test: with marginals fixed, dependence changes
the false-rollback frequency of the certified arm (the weaker-null failure of Theorem 2) and the economics; reported with intervals whatever the direction.

## T49 Part D2 (addendum written after Part D results and before any D2 run)
Part D kept every hidden regime below one half (swing 0.15 around q0 = 0.3), so the full-past null of Theorem 1 still held and the certified arm kept its level.
D2 raises the swing so the high regime exceeds one half while the marginal loss probability stays 0.3: swing in {0.25, 0.35} (high regime 0.55 and 0.65),
persistence in {0.95, 0.99}, stable process only, 1000 worlds per setting, seeds 900000 + 1000 k + i (k = 0..3), native threshold h from Part C (alpha 0.05, independent steps).
Statement under test: when regimes violate the conditional null the certified arm's false-rollback frequency exceeds alpha as the native detector's did in Part D; reported with Wilson intervals whatever the outcome.
