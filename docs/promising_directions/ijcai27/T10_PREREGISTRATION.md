# T10 preregistration: final synthetic confirmation (fixed promotion)

Written and committed before the run. Seeds 147000-147499 (500 worlds per scenario and arm); the block was checked unused (no file in the repository mentions a seed in 147000-147999 except this tracker's reservation). One run, no re-run, nothing retuned on this block. Code: `scripts/promising_directions/ijcai27/t10_confirm.py`, analysis `t10_analysis.py` (to be written against this document, before the first read of the run file).

## What is compared
Fixed-promotion comparison: every arm except the labelled reference shares the same promotion rule (front reserve 80, DISCERN-literal-style verdict), the same inherited budget, label price 0.10, switch cost 5, delay 24, loss trajectory and seed. T = 2000 events, rho 0.25, a_good 0.40 unless a scenario says otherwise. The end-to-end comparison (each method with its own promotion rule) is not rerun here; the paper reports the earlier end-to-end files as they are and makes no new end-to-end claim.

Arms (settings frozen at their P3-12/P3-13 values; no parameter moved): Stop (same promotion, then no labels and no rollback), DISCERN_literal (its own promotion rule, reference only, not comparable in cost), DISCERNmon (constant 0.05 plus the common certificate), Periodic (Bernoulli sampling at the budget-paced rate plus the common certificate; this is also the random-acquisition arm, since the implementation samples disagreements at random), Windowed (windowed confidence-sequence detector, restarts not alpha-allocated), DECuSum (on/off control, common certificate), NativeDECuSum (same acquisition; rolls back when its own statistic z >= 6; h = 6 was set on development seeds 140000-140099 as the smallest value with stable-world false rollback <= 0.05, T09), VE3, VE4, VE5b, VE6, O_onset (onset oracle, diagnostic only). The DP is not an arm here (it is stylised-world only, T06-T08).

## Scenarios (11, all retained in the report whatever the outcome)
| id | world | budget B |
|---|---|---|
| S01 stable challenger | no reversal | 200 |
| S02 weak persistent | step, adv 0.2, onset 1000 | 200 |
| S03 strong early | step, adv 0.4, onset 500 | 200 |
| S04 strong middle | step, adv 0.4, onset 1000 | 200 |
| S05 strong late | step, adv 0.4, onset 1500 | 200 |
| S06 gradual | ramp 300 events from onset 1000, adv 0.4 | 200 |
| S07 temporary then recovery | step adv 0.4 at 1000, duration 300 | 200 |
| S08 multiple reversals | recurring: onset 500, window 100, gap 300, adv 0.4 | 200 |
| S09 uncertain onset | step adv 0.4, onset uniform on 500..1500 drawn per world | 200 |
| S10 long horizon, fixed budget | T = 10000, onset 5000, adv 0.4 | 200 |
| S11 long horizon, proportional budget | T = 10000, onset 5000, adv 0.4 | 1000 (reserve stays 80) |

## Metrics
Primary: expected net cost; detection probability among promoted worlds with a reversal; post-reversal detection delay (events from onset to rollback among detections); unnecessary rollbacks per world (rollback in an event with no reversal, including rollbacks before onset); total labels; post-promotion labels. Secondary: budget exhausted, switches, prediction loss separate from label and switch cost, cost conditional on reversal and on no reversal, detection among all worlds, cost relative to O_onset. All worlds are analysed (promoted or not); unpromoted worlds keep the incumbent.

## Confirmatory comparisons (fixed now; everything else is exploratory and labelled so)
Paired by seed; 95% intervals from a 2000-draw bootstrap over worlds (seed 0); rare-event rates with exact Clopper-Pearson intervals.

C1 Value of monitoring. In S03, S04, S05 and S10: VE5b cost minus Stop cost, as a share of Stop cost. Claim "monitoring pays" in a scenario when the share is <= -8% and the interval upper bound is below 0.
C2 Cost ceiling in the stable world. In S01: (VE5b cost - Stop cost) / Stop cost <= +10%, and the Clopper-Pearson upper bound of VE5b's unnecessary-rollback rate per world <= 0.05. Same two checks for VE3, VE4, DECuSum, Periodic and NativeDECuSum, reported.
C3 Comparator gate (the roadmap gate). In each of S03, S04, S05, the strongest relevant non-oracle comparator is the arm with the lowest mean cost among VE4, DECuSum, NativeDECuSum, Periodic, DISCERNmon, Windowed. VE5b earns the claim in that scenario if one of: (a) cost lower by at least 5% of the comparator's cost with the paired interval excluding 0 and detection no lower than the comparator's minus 0.05; (b) labels within 10% of the comparator's and detection higher by at least 0.10; (c) labels at least 15% lower, detection within 0.05 and cost not higher by more than the interval half-width. Gate: met if earned in at least two of the three scenarios; partial if one; missed if none. If missed or partial, VE5b is reported as an illustrative heuristic, not as the claimed best method, and nothing is retuned.
C4 Direction check (exploratory-confirmatory): VE5b's cost advantage over Stop in S02, S06, S07, S08, S09 is reported with intervals; the sign is the claim, no margin.

## Fixed analysis rules
Native-detector rows are reported next to the common-certificate rows and labelled; an arm that is not alpha-valid (Windowed, NativeDECuSum) carries that label in every table. Fixed-promotion tables are never merged with end-to-end numbers. Failed scenarios stay in the tables. Seeds are the only source of independence here; synthetic worlds are not natural episodes, so no claim about natural prevalence follows from this block.
