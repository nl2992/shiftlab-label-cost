# Reversal economics: confirmation split (run once, analysis code frozen)

43 odd-indexed episodes, 200 seeds, native delays, launched 2026-12-14 from clean commit `2c4bee0`; harness, analysis and policy files verified unchanged
since launch (`runs/confirm_provenance.json`). Analysis is `reversal_analysis.py` unmodified; results in `REVERSAL_RESULTS_confirm.json`, figures in `figures_confirm/`.
Same caveats as the development write-up: semi-synthetic reversals, five streams are five clusters, per-stream episode counts are small.
Episodes used (at least 20 eligible seeds, primary cell): `air_Dingling` 5 of 6, `bike_hour` 3 of 3, `elec_MT_002` 5 of 10, `openml_ldpa` 13 of 16, `rialto` 8 of 8.

## Pre-specified hypotheses against the confirmation data

- **H1 (P7s detects less than P3b, and less than a fixed 0.05 floor).** First half **confirmed**: P7s minus P3b detection is negative on all five streams (primary cell, swap 0.8, onset 50%):
  `air_Dingling` −0.04, `bike_hour` −0.07, `elec_MT_002` −0.04, `openml_ldpa` −0.05, `rialto` −0.34; pooled −0.11 (development −0.14). Second half **refuted, again**: P7s detects *more* than a fixed 0.05
  floor on all five streams (pooled +0.16; development +0.19; `bike_hour` +0.35, `openml_ldpa` +0.33). A constant 5% floor detects almost nothing (at most 4%), so what matters is the state-dependent restoration, not a floor.
- **H2 (detection grows with the floor).** Consistent: fixed floors 0.05 to 0.20 give detection 0.03 to 0.25 on `bike_hour` and 0.04 to 0.35 on `openml_ldpa`; the full monotonicity check is in `fig_detection_delay`.
- **H3 (a region where monitoring pays).** Supported with the same shape as development: finite break-even reversal probabilities in 4 of 5 streams for a full swap at 20% onset (P3b and P7s), 3 and 2 of 5 for a full swap at 50%, 2 and 1 of 5 for the moderate swap at 50%, none for late (75%) onsets or the weak swap. The sign of the P7s net value `V_rev` agrees with development in 41 of 45 (stream, onset, severity) cells.
- **80% detection target (moderate reversal, 50% onset): not reached by any arm on any stream.** Best: P3b 44% on `bike_hour` and 42% on `openml_ldpa`; P7s 37% on both.

## What did not replicate cleanly (reported, not smoothed)

| strong, early reversal (swap 1.0, onset 20%) | `pi*` P3b / P7s, confirmation | development |
|---|---|---|
| bike_hour | 0.08 / 0.04 | 0.04 / 0.01 |
| elec_MT_002 | 0.45 / 0.59 | 0.42 / 0.49 |
| openml_ldpa | 0.08 / 0.06 | 0.17 / 0.10 |
| rialto | 0.21 / 0.17 | 0.12 / 0.03 |
| air_Dingling | never / never | never / never |

- The break-even probabilities move by a factor of two to five between splits. Only the ordering (strong and early pays, weak or late does not; `air_Dingling` never) is stable. A single number such as "1 to 10%" is not supported; the confirmation range for P7s is 4% to 59% across the four streams where it pays.
- Bootstrap intervals for the strong-early net value `V_rev` of P7s include zero on `bike_hour` (80, interval −6 to 204), `elec_MT_002` (1.4, −3.5 to 8.0) and `rialto` (5.3, −6.1 to 18.3); only `openml_ldpa` (61, 28 to 97) is clearly positive. In 20 to 32% of resamples `elec_MT_002` and `rialto` have no finite break-even at all.
- Net costs per stream moved between splits because the episodes differ; only within-split paired comparisons are meaningful.
- The P3b-versus-P7s ordering of `pi*` differs across streams and splits (`rialto`, full swap, onset 50%: P7s never pays in confirmation against 0.78 in development; `elec_MT_002`: P7s 0.59 against P3b 0.45, the reverse of `bike_hour`). Neither policy dominates on break-even risk.

## Status

Confirmation of the *qualitative* findings (detection ordering, 'floor is not the mechanism', where monitoring pays) is good. Quantitative frontier claims are **not** confirmed to better than a factor of a few and must be reported as ranges with intervals. The end-to-end secondary analysis (`reversal_e2e.py`) has not been run. The delay-override secondary has not been run.
