# A3/A4 results: global alpha spending, Monte Carlo (2026-12-14)

Script: `scripts/promising_directions/a3_global_alpha_mc.py`; raw output: `results/a3_global/*.json|log`.
World: stochastic paired losses, disagreement rate 0.4, K blocks of 300 null events then 300 alternative events, alternative direction
alternating, so a well-behaved policy makes K legitimate switches. Budget 150 labels per block unless stated. A switch is **false** under the
theorem's definition (deployed model never worse in conditional mean over the events the crossing used). Primary: 20,000 paths per
configuration (K = 1, 2, 5, 10; alpha 0.05; delay 50; strength 0.8). Sensitivity: 5,000 paths, K = 2 and 5, one factor changed at a time.
Same streams for all four policies within a configuration. P3b is the pinned per-segment policy; "P7s" is per-segment; "-Basel" and "-harm" are
the global schedules `6a/(pi^2 j^2)` and `a/(j(j+1))`.

## Results

| run | K | alpha | delay | strength | B | paths | policy | P(any false) +- 95% | all-K legit | switches | labels | net cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| primary_K1_2_5 | 1 | 0.05 | 50 | 0.8 | 150 | 20000 | P3b | 0.65% +- 0.11 | 0.989 | 1.00 | 150 | 143.9 |
| primary_K1_2_5 | 1 | 0.05 | 50 | 0.8 | 150 | 20000 | P7s | 0.65% +- 0.11 | 0.989 | 1.00 | 138 | 143.3 |
| primary_K1_2_5 | 1 | 0.05 | 50 | 0.8 | 150 | 20000 | P7s-Basel | 0.30% +- 0.08 | 0.989 | 0.99 | 139 | 146.2 |
| primary_K1_2_5 | 1 | 0.05 | 50 | 0.8 | 150 | 20000 | P7s-harm | 0.22% +- 0.07 | 0.988 | 0.99 | 140 | 147.3 |
| primary_K1_2_5 | 2 | 0.05 | 50 | 0.8 | 300 | 20000 | P3b | 0.60% +- 0.11 | 0.993 | 2.00 | 300 | 287.3 |
| primary_K1_2_5 | 2 | 0.05 | 50 | 0.8 | 300 | 20000 | P7s | 0.58% +- 0.11 | 0.653 | 1.66 | 275 | 306.0 |
| primary_K1_2_5 | 2 | 0.05 | 50 | 0.8 | 300 | 20000 | P7s-Basel | 0.32% +- 0.08 | 0.466 | 1.47 | 276 | 314.8 |
| primary_K1_2_5 | 2 | 0.05 | 50 | 0.8 | 300 | 20000 | P7s-harm | 0.26% +- 0.07 | 0.475 | 1.48 | 276 | 315.6 |
| primary_K1_2_5 | 5 | 0.05 | 50 | 0.8 | 750 | 20000 | P3b | 0.58% +- 0.11 | 0.993 | 5.00 | 750 | 717.8 |
| primary_K1_2_5 | 5 | 0.05 | 50 | 0.8 | 750 | 20000 | P7s | 0.85% +- 0.13 | 0.766 | 4.51 | 694 | 737.1 |
| primary_K1_2_5 | 5 | 0.05 | 50 | 0.8 | 750 | 20000 | P7s-Basel | 0.24% +- 0.07 | 0.439 | 3.76 | 679 | 747.3 |
| primary_K1_2_5 | 5 | 0.05 | 50 | 0.8 | 750 | 20000 | P7s-harm | 0.17% +- 0.06 | 0.462 | 3.81 | 680 | 748.5 |
| primary_K10 | 10 | 0.05 | 50 | 0.8 | 1500 | 20000 | P3b | 0.71% +- 0.12 | 0.991 | 10.00 | 1500 | 1435.5 |
| primary_K10 | 10 | 0.05 | 50 | 0.8 | 1500 | 20000 | P7s | 1.20% +- 0.15 | 0.385 | 8.66 | 1355 | 1495.2 |
| primary_K10 | 10 | 0.05 | 50 | 0.8 | 1500 | 20000 | P7s-Basel | 0.34% +- 0.08 | 0.030 | 6.48 | 1324 | 1514.3 |
| primary_K10 | 10 | 0.05 | 50 | 0.8 | 1500 | 20000 | P7s-harm | 0.27% +- 0.07 | 0.040 | 6.62 | 1327 | 1516.5 |
| sens_alpha | 2 | 0.01 | 50 | 0.8 | 300 | 5000 | P3b | 0.06% +- 0.07 | 0.987 | 1.99 | 300 | 304.1 |
| sens_alpha | 2 | 0.01 | 50 | 0.8 | 300 | 5000 | P7s | 0.06% +- 0.07 | 0.492 | 1.49 | 277 | 319.8 |
| sens_alpha | 2 | 0.01 | 50 | 0.8 | 300 | 5000 | P7s-Basel | 0.04% +- 0.06 | 0.339 | 1.34 | 278 | 325.4 |
| sens_alpha | 2 | 0.01 | 50 | 0.8 | 300 | 5000 | P7s-harm | 0.02% +- 0.04 | 0.345 | 1.34 | 279 | 326.0 |
| sens_alpha | 2 | 0.1 | 50 | 0.8 | 300 | 5000 | P3b | 1.80% +- 0.37 | 0.981 | 2.00 | 300 | 278.9 |
| sens_alpha | 2 | 0.1 | 50 | 0.8 | 300 | 5000 | P7s | 1.78% +- 0.37 | 0.721 | 1.73 | 272 | 298.0 |
| sens_alpha | 2 | 0.1 | 50 | 0.8 | 300 | 5000 | P7s-Basel | 0.72% +- 0.23 | 0.527 | 1.53 | 274 | 309.3 |
| sens_alpha | 2 | 0.1 | 50 | 0.8 | 300 | 5000 | P7s-harm | 0.60% +- 0.21 | 0.535 | 1.54 | 274 | 310.1 |
| sens_alpha | 5 | 0.01 | 50 | 0.8 | 750 | 5000 | P3b | 0.02% +- 0.04 | 0.988 | 4.99 | 750 | 760.0 |
| sens_alpha | 5 | 0.01 | 50 | 0.8 | 750 | 5000 | P7s | 0.04% +- 0.06 | 0.546 | 3.98 | 684 | 750.2 |
| sens_alpha | 5 | 0.01 | 50 | 0.8 | 750 | 5000 | P7s-Basel | 0.00% +- 0.00 | 0.263 | 3.26 | 667 | 747.3 |
| sens_alpha | 5 | 0.01 | 50 | 0.8 | 750 | 5000 | P7s-harm | 0.00% +- 0.00 | 0.281 | 3.31 | 668 | 748.9 |
| sens_alpha | 5 | 0.1 | 50 | 0.8 | 750 | 5000 | P3b | 2.00% +- 0.39 | 0.979 | 5.00 | 750 | 698.1 |
| sens_alpha | 5 | 0.1 | 50 | 0.8 | 750 | 5000 | P7s | 2.64% +- 0.44 | 0.827 | 4.68 | 692 | 724.9 |
| sens_alpha | 5 | 0.1 | 50 | 0.8 | 750 | 5000 | P7s-Basel | 0.74% +- 0.24 | 0.511 | 3.94 | 681 | 744.7 |
| sens_alpha | 5 | 0.1 | 50 | 0.8 | 750 | 5000 | P7s-harm | 0.54% +- 0.20 | 0.535 | 3.99 | 682 | 745.7 |
| sens_delay | 2 | 0.05 | 24 | 0.8 | 300 | 5000 | P3b | 0.88% +- 0.26 | 0.991 | 2.00 | 300 | 257.3 |
| sens_delay | 2 | 0.05 | 24 | 0.8 | 300 | 5000 | P7s | 0.88% +- 0.26 | 0.857 | 1.86 | 268 | 279.1 |
| sens_delay | 2 | 0.05 | 24 | 0.8 | 300 | 5000 | P7s-Basel | 0.50% +- 0.20 | 0.720 | 1.72 | 270 | 291.0 |
| sens_delay | 2 | 0.05 | 24 | 0.8 | 300 | 5000 | P7s-harm | 0.38% +- 0.17 | 0.726 | 1.73 | 271 | 291.8 |
| sens_delay | 2 | 0.05 | 100 | 0.8 | 300 | 5000 | P3b | 0.38% +- 0.17 | 0.715 | 1.71 | 300 | 337.8 |
| sens_delay | 2 | 0.05 | 100 | 0.8 | 300 | 5000 | P7s | 0.36% +- 0.17 | 0.247 | 1.25 | 283 | 341.0 |
| sens_delay | 2 | 0.05 | 100 | 0.8 | 300 | 5000 | P7s-Basel | 0.14% +- 0.10 | 0.118 | 1.11 | 284 | 344.8 |
| sens_delay | 2 | 0.05 | 100 | 0.8 | 300 | 5000 | P7s-harm | 0.10% +- 0.09 | 0.124 | 1.12 | 284 | 345.4 |
| sens_delay | 5 | 0.05 | 24 | 0.8 | 750 | 5000 | P3b | 0.76% +- 0.24 | 0.993 | 5.00 | 750 | 643.0 |
| sens_delay | 5 | 0.05 | 24 | 0.8 | 750 | 5000 | P7s | 0.90% +- 0.26 | 0.864 | 4.73 | 652 | 677.6 |
| sens_delay | 5 | 0.05 | 24 | 0.8 | 750 | 5000 | P7s-Basel | 0.48% +- 0.19 | 0.629 | 4.23 | 664 | 710.5 |
| sens_delay | 5 | 0.05 | 24 | 0.8 | 750 | 5000 | P7s-harm | 0.34% +- 0.16 | 0.648 | 4.27 | 665 | 710.2 |
| sens_delay | 5 | 0.05 | 100 | 0.8 | 750 | 5000 | P3b | 0.54% +- 0.20 | 0.730 | 4.73 | 750 | 848.3 |
| sens_delay | 5 | 0.05 | 100 | 0.8 | 750 | 5000 | P7s | 0.46% +- 0.19 | 0.386 | 3.49 | 690 | 789.0 |
| sens_delay | 5 | 0.05 | 100 | 0.8 | 750 | 5000 | P7s-Basel | 0.00% +- 0.00 | 0.050 | 2.45 | 661 | 757.7 |
| sens_delay | 5 | 0.05 | 100 | 0.8 | 750 | 5000 | P7s-harm | 0.00% +- 0.00 | 0.061 | 2.49 | 662 | 759.7 |
| sens_strength | 2 | 0.05 | 50 | 0.3 | 300 | 5000 | P3b | 0.72% +- 0.23 | 0.076 | 0.44 | 300 | 268.0 |
| sens_strength | 2 | 0.05 | 50 | 0.3 | 300 | 5000 | P7s | 0.72% +- 0.23 | 0.033 | 0.40 | 290 | 267.6 |
| sens_strength | 2 | 0.05 | 50 | 0.3 | 300 | 5000 | P7s-Basel | 0.34% +- 0.16 | 0.006 | 0.30 | 291 | 265.5 |
| sens_strength | 2 | 0.05 | 50 | 0.3 | 300 | 5000 | P7s-harm | 0.30% +- 0.15 | 0.007 | 0.28 | 292 | 264.8 |
| sens_strength | 2 | 0.05 | 50 | 0.5 | 300 | 5000 | P3b | 0.70% +- 0.23 | 0.601 | 1.48 | 300 | 295.1 |
| sens_strength | 2 | 0.05 | 50 | 0.5 | 300 | 5000 | P7s | 0.68% +- 0.23 | 0.260 | 1.13 | 281 | 298.3 |
| sens_strength | 2 | 0.05 | 50 | 0.5 | 300 | 5000 | P7s-Basel | 0.34% +- 0.16 | 0.103 | 0.92 | 283 | 298.6 |
| sens_strength | 2 | 0.05 | 50 | 0.5 | 300 | 5000 | P7s-harm | 0.32% +- 0.16 | 0.104 | 0.90 | 283 | 298.0 |
| sens_strength | 5 | 0.05 | 50 | 0.3 | 750 | 5000 | P3b | 0.92% +- 0.26 | 0.005 | 0.96 | 750 | 665.8 |
| sens_strength | 5 | 0.05 | 50 | 0.3 | 750 | 5000 | P7s | 0.72% +- 0.23 | 0.001 | 0.78 | 686 | 657.9 |
| sens_strength | 5 | 0.05 | 50 | 0.3 | 750 | 5000 | P7s-Basel | 0.28% +- 0.15 | 0.000 | 0.55 | 689 | 654.9 |
| sens_strength | 5 | 0.05 | 50 | 0.3 | 750 | 5000 | P7s-harm | 0.16% +- 0.11 | 0.000 | 0.52 | 694 | 655.2 |
| sens_strength | 5 | 0.05 | 50 | 0.5 | 750 | 5000 | P3b | 1.24% +- 0.31 | 0.419 | 3.81 | 750 | 733.5 |
| sens_strength | 5 | 0.05 | 50 | 0.5 | 750 | 5000 | P7s | 0.76% +- 0.24 | 0.175 | 2.74 | 667 | 702.5 |
| sens_strength | 5 | 0.05 | 50 | 0.5 | 750 | 5000 | P7s-Basel | 0.28% +- 0.15 | 0.007 | 1.78 | 650 | 687.0 |
| sens_strength | 5 | 0.05 | 50 | 0.5 | 750 | 5000 | P7s-harm | 0.16% +- 0.11 | 0.009 | 1.80 | 652 | 688.2 |
| sens_budget | 2 | 0.05 | 50 | 0.8 | 80 | 5000 | P3b | 0.66% +- 0.22 | 0.302 | 1.02 | 80 | 301.1 |
| sens_budget | 2 | 0.05 | 50 | 0.8 | 80 | 5000 | P7s | 0.56% +- 0.21 | 0.270 | 0.99 | 80 | 302.0 |
| sens_budget | 2 | 0.05 | 50 | 0.8 | 80 | 5000 | P7s-Basel | 0.20% +- 0.12 | 0.077 | 0.71 | 80 | 300.0 |
| sens_budget | 2 | 0.05 | 50 | 0.8 | 80 | 5000 | P7s-harm | 0.16% +- 0.11 | 0.081 | 0.68 | 80 | 297.4 |
| sens_budget | 5 | 0.05 | 50 | 0.8 | 200 | 5000 | P3b | 0.88% +- 0.26 | 0.129 | 2.66 | 200 | 736.0 |
| sens_budget | 5 | 0.05 | 50 | 0.8 | 200 | 5000 | P7s | 0.88% +- 0.26 | 0.114 | 2.50 | 192 | 722.6 |
| sens_budget | 5 | 0.05 | 50 | 0.8 | 200 | 5000 | P7s-Basel | 0.16% +- 0.11 | 0.000 | 1.50 | 189 | 694.9 |
| sens_budget | 5 | 0.05 | 50 | 0.8 | 200 | 5000 | P7s-harm | 0.12% +- 0.10 | 0.001 | 1.50 | 189 | 695.6 |

## Reading

1. **No violation.** Across 18 configurations and four policies the empirical probability of any false switch is at most **26% of the nominal alpha**
   (largest ratio over all rows), including the per-segment policies. The theorem is not contradicted; the per-segment rule is also far inside
   alpha in this world. This is not evidence that per-segment control is globally valid: its false-switch rate does grow with K for P7s
   (0.65% at K=1, 0.86% at K=5, 1.20% at K=10 at alpha 0.05), which is the direction the union bound predicts. The simulated worlds are too benign to
   approach alpha, so absence of violations is weak evidence, and the proof, not these runs, carries the guarantee.
2. **Global spending halves the false-switch rate and removes a large share of detection.** Fraction of paths with all K legitimate switches
   (alpha 0.05, d 50): K=2 0.65 (P7s) vs 0.47 (Basel); K=5 0.77 vs 0.44; K=10 0.385 vs 0.030. Harmonic behaves like Basel. The loss is
   exactly where the theory says: rollback is always segment 2 or later and faces a higher bar (e.g. 4.9 vs 3.0 in log-wealth at segment 2).
3. **Separate finding, larger than the cost of global control: P7s detects reversals much less often than P3b even with per-segment alpha.**
   All-K-legit: K=2 0.65 vs 0.99; K=5 0.77 vs 0.99; K=10 0.39 vs 0.99 (d 50, strength 0.8). Promotion detection is unchanged (K=1: 0.989 vs 0.989),
   so the loss is in post-promotion rollback. It is worse with longer delay (K=2, d=100: 0.25 vs P3b 0.72) and under budget exhaustion. Net cost is mixed: P7s is
   cheaper than P3b in the weak-signal runs (K=5: 658 vs 666) and at K=5 with d=100 (789 vs 848) or a small budget (723 vs 736), and slightly dearer at K=2 for d=100 and for the small budget (341 vs 338; 302 vs 301); at d=24 to 50 with a strong
   reversal P7s costs more (K=5 d=50: 737 vs 718; K=10: 1495 vs 1436). This is a single semi-synthetic family, and the real-stream experiments of
   workstream B decide how far it transfers, but it directly qualifies the paper's statement that the floor keeps rollback monitoring alive.
4. Budget exhaustion (40 labels per block) leaves the ordering unchanged and makes every method detect little; at K=5 the fraction of paths with all five legitimate switches falls to 0.114 (P7s) and 0.000 (global), against 0.129 for P3b.

## A4 decision (conditional tree from the plan)

- Global validity: proved (A1), implemented (A2), no empirical violation (A3). **Established.**
- Power: validity holds but power falls substantially (point 2). Branch taken: **keep P7s-global as a certified conservative variant, do not make it the
  default.** The headline method stays the per-segment P7s with the limitation stated prominently ("each segment is controlled at alpha; the
  episode-level guarantee requires spending and costs detection"), and the paper reports the global variant's cost. No better predictable allocation has been found:
  the two summable schedules are close, and any schedule with `sum alpha_j <= alpha` raises the segment-2 threshold above 3.0 at alpha 0.05.
- A cheaper allocation worth one test later (not now): spend alpha asymmetrically (a larger share on rollback, which is the safety action), since
  promotions are the only segment-1 test. It needs its own proof of the same union form and is listed for the end if time remains.
- Reporting rule going forward: the paper must not describe the global variant as costless, and must not describe P7s as preserving reversal
  detection until B has measured it.
