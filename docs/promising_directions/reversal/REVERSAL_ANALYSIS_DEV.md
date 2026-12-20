# Reversal economics: development-split results (exploratory)

Run 2026-12-14 from clean commit `d1bc93c`: 43 even-numbered episodes across five streams, 200 query seeds, native delays, semi-synthetic
controlled reversals (swap fraction `phi` of post-onset disagreements; see `REVERSAL_PROTOCOL.md`). Numbers are from
`REVERSAL_RESULTS_dev.json`; provenance in `runs/dev_provenance.json`. **This is the development split. Headline claims wait for the confirmation split,
which has not been run.** Per Amendment 2, an episode needs at least 20 eligible seeds to count; `air_Dingling` contributes 2 of 6 episodes and
`elec_MT_002` 4 to 5 of 10 (the others rarely promote), so those two streams are thin. `bike_hour` has three episodes. Intervals are over episodes.

## Primary cell (phi 0.80, onset 50% of the post-promotion horizon): detection probability and net cost

| stream (episodes used) | stop J | P3b det / J | P7s det / J | fixed 0.05 det / J | fixed 0.20 det / J | no-reversal premium P3b / P7s |
|---|---|---|---|---|---|---|
| air_Dingling (2) | 292.1 | 0.025 / 297.1 | 0.000 / 293.3 | 0.000 / 292.4 | 0.003 / 293.2 | 4.9 / 0.8 |
| bike_hour (3) | 401.2 | 0.677 / 379.2 | 0.695 / 381.5 | 0.073 / 400.9 | 0.508 / 387.9 | 8.2 / 2.2 |
| elec_MT_002 (4) | 235.6 | 0.149 / 240.7 | 0.038 / 238.5 | 0.000 / 236.0 | 0.034 / 237.1 | 5.1 / 1.6 |
| openml_ldpa (15) | 545.2 | 0.241 / 547.0 | 0.152 / 549.0 | 0.010 / 546.0 | 0.151 / 547.5 | 10.4 / 3.7 |
| rialto (8) | 115.3 | 0.648 / 118.9 | 0.139 / 117.9 | 0.001 / 115.6 | 0.122 / 116.6 | 6.8 / 0.9 |

Premium = extra cost of the arm over stop-at-verdict in the no-reversal control. J = realised loss + 0.05 labels + 5 switches.

## What the development data say

1. **No arm reaches the 80% detection target in the primary cell on any stream.** The best are P3b and P7s on `bike_hour` (68% and 70%) and P3b on `rialto` (65%). On `air_Dingling` and `elec_MT_002` almost nothing is detected by anyone. Disagreements are sparse after promotion and the delay is 24 to 100 events, so a moderate reversal rarely accumulates a certificate in the remaining horizon.
2. **H1 (P7s detects less than P3b and less than a fixed 0.05 floor): half supported.** P7s detects less than P3b on four of five streams (difference −0.51 on `rialto`, interval −0.69 to −0.32; −0.09 on `openml_ldpa`; pooled equal-weight −0.14, stream range −0.51 to +0.02) and equal on `bike_hour`. It detects **more** than the constant floor 0.05 (pooled +0.19; `bike_hour` +0.62): the state-dependent restoration of the pacer is what carries detection, and a constant 5% floor is nearly useless (detection ≤ 7% everywhere). Since the real streams are not the A3 world, this is the first real-data evidence for the A3 warning, and it also corrects the intuition that "some monitoring at the floor" is enough.
3. **H2 (detection non-increasing in delay as the floor falls): consistent with the floor sweep.** Detection grows with the fixed floor on `bike_hour` (0.00 at 0.01, 0.07 at 0.05, 0.29 at 0.10, 0.51 at 0.20) and on `openml_ldpa` (0.00, 0.01, 0.05, 0.15). Restricted delay shortens in the same order. A formal monotonicity check is left to the confirmation analysis.
4. **Monitoring is never free.** In the no-reversal control stop-at-verdict has the lowest cost in every stream (premium column above), so a nonzero `pi*` always exists only if reversals are costly enough. P7s's premium is a third to a seventh of P3b's (0.8 to 3.7 vs 4.9 to 10.4 cost units).
5. **H3 (a region where monitoring pays): supported, but narrow.** At cost 0.05 per label the value of an arm against stop (`V_rev`) is positive only for strong or early reversals. Break-even reversal probabilities `pi*` (P3b / P7s):
   - `bike_hour`: phi 0.8, onset 20%: 0.09 / 0.03; phi 1.0, onset 20%: 0.04 / 0.01; phi 0.8, onset 50%: 0.27 / 0.10; phi 1.0, onset 50%: 0.09 / 0.03.
   - `rialto`: phi 1.0, onset 20%: 0.12 / 0.03; phi 0.8, onset 20%: 0.33 / 0.24; phi 1.0, onset 50%: 0.30 / 0.78.
   - `openml_ldpa`: phi 1.0, onset 20%: 0.17 / 0.10; phi 0.8, onset 20%: 0.41 / 0.39; phi 1.0, onset 50%: 0.46 / 0.90.
   - `air_Dingling`: monitoring never pays in any cell. `elec_MT_002`: pays only for phi 1.0 at onset 20% (`pi*` 0.42 / 0.49).
   - Onset at 75% of the horizon or the weak swap (phi 0.65): never pays in 4 of 5 streams for either policy.
6. **P7s is cheaper insurance, P3b is broader insurance.** P7s has the lower `pi*` when the reversal is strong and early (premium dominates), P3b has the larger `V_rev` and the lower `pi*` in some mid-range cells (`rialto`, phi 1.0, onset 50%: 0.30 vs 0.78). A user with a low prior reversal risk and strong-reversal concern is better off with P7s; a user with high risk is better off with P3b. Neither dominates, and neither beats stopping when reversals are rare or weak.
7. **`full` sampling and `P7s_global_fork`.** `full` spends the budget before the reversal (exhausted in 100% of `bike_hour` episodes) and detects almost nothing there (Amendment 1). The global-spending fork loses further detection against P7s on every stream (`bike_hour` 0.695 to 0.590, `rialto` 0.139 to 0.034, `openml_ldpa` 0.152 to 0.077), consistent with A3.
8. **False rollbacks in the no-reversal control are rare** (0 to 0.09 rollbacks per episode; P3b `openml_ldpa` 0.09, `full` 0.14), so the control premium is almost entirely label spend.

## Caveats (kept in view for the write-up)

- Semi-synthetic reversals; the swap fraction is not an effect size, and the realised post-swap challenger win rate depends on the episode (reported per cell in the JSON).
- Five streams are five clusters; pooled numbers are descriptive. Streams with few eligible episodes carry wide intervals (some bootstrap intervals are degenerate with 2 episodes).
- Development split only. Every statement above is exploratory until the confirmation episodes are run once with this analysis code frozen.
- Wall-clock delay conversion is not done: source cadences are not verified in the repository (B5 item left open: report in events only unless the data card gives the cadence).

## Consequence for the plan (not yet a decision)

By the plan's conditional tree this is the "yes, only under high reversal risk" branch, with an extra twist: the headline P7s is a cheaper but weaker insurance than P3b, and its advantage is confined to low reversal probability. Whether a risk-adaptive floor (Workstream E) is justified depends on the confirmation run; E0 should wait for it.

## B6: break-even frontier (development split)

Figures (development split, regenerated from the confirmation analysis before use in the paper): `figures_dev/fig_reversal_detection`,
`fig_monitoring_frontier`, `fig_detection_delay` (pdf and png), made by `paper/b3_plus/figures/make_reversal_figures.py`. Axes covered:
reversal probability (through `pi*`), severity (swap fraction), onset (remaining horizon), label price (0.0125 to 0.2 per label, re-priced from stored loss, labels
and switches), monitoring floor (fixed-floor arms). **Not covered: delay.** Only native delays were run; the 24/50/100 override on `air_Dingling` and `rialto` listed as
secondary in the protocol has not been run and stays open.

**Stability across source families (cost 0.05; streams with a finite break-even, of 5; identical counts for P3b and P7s unless noted).**

| onset | swap 0.65 | swap 0.80 | swap 1.00 |
|---|---|---|---|
| 20% | 1 | 3 | 4 |
| 50% | 0 | 1 | 3 (P7s: 3, but only 1 at or below 0.5) |
| 75% | 0 | 0 | 1 |

The frontier is therefore stable across families only for strong, early reversals. For the moderate, mid-horizon case of the primary comparison, only one stream
(`bike_hour`) shows a positive value, so the plan's success criterion "stable across multiple source families" is **not met** at moderate severity.

**Label price.** `pi*` scales roughly linearly with the label price. Example, full reversal at onset 50%, `bike_hour` (P3b / P7s): 0.02 / 0.01 at 0.0125 per label,
0.09 / 0.03 at 0.05, 0.35 / 0.15 at 0.20. `rialto`, full reversal at 20%: 0.03 / 0.01 at 0.0125; 0.12 / 0.03 at 0.05; 0.47 / 0.21 at 0.20. A weaker reversal on `openml_ldpa`
(swap 0.8, onset 20%) is price-sensitive in a way that reverses the ranking: 0.41 / 0.39 at 0.05, 0.65 / 0.90 at 0.10, never at 0.20 for either.

**Uncertainty (episode bootstrap, dev).** Strong early reversal: `bike_hour` P7s `V_rev` 178 (interval 65 to 235) against premium 2.2 (1.9 to 2.5), `pi*` 0.012; `rialto` P7s `V_rev` 27 (15 to 37), premium 0.9, `pi*` 0.032;
`openml_ldpa` P7s `V_rev` 35 (11 to 62), premium 3.7 (2.1 to 6.0), `pi*` 0.097. No bootstrap resample produced "never" in these cells. These intervals resample 3 to 15 episodes per stream and describe
the development episodes only.

**Reading for the paper's claim.** The honest positive statement is conditional: *when a reversal is strong and early, a settled-decision gate with a floor pays for itself
at reversal probabilities of about 1 to 10% in three of five source families; for moderate or late reversals, it generally does not pay, and stopping at the verdict is cheaper.* The
statement "the floor keeps rollback monitoring alive" is true only in the weak sense that detection is possible; its probability is often under 20% within the horizon.
