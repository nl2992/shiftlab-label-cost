# P3-12 preregistration: baselines that matter (written before any baseline run)

Arms added to the synthetic harness (all use the VE3 front reserve 80, weight-1 promotion certificate and, except Windowed, the same adaptive-bet e-process rollback, so every difference is in post-promotion acquisition or detection):
- **Periodic** (budget-matched periodic monitoring): constant paced propensity q = clip(R / (rho_hat (T - t)), 0.02, 1), no ramp.
- **DISCERNmon** (DISCERN-literal plus standardised rollback monitoring): promotion, then constant propensity 0.05 and the same e-process.
- **Windowed** (finite-window detection): V1 of N7, restarted unweighted confidence-sequence test, window 50.
- **DECuSum** (data-efficient CUSUM adaptation, after Banerjee and Veeravalli): reflected CUSUM statistic Z on the released disagreement outcomes with the log-likelihood increments of VE5b (p1_ref 0.30); observe at propensity 0.5 while Z >= 0, at the floor 0.05 while Z < 0; Z has lower barrier -2 and recovers by 0.1 per disagreement event while off. Constants fixed here, not tuned. Rollback by the e-process (the CUSUM statistic drives observation only, as in VE5b).
- **O_onset** oracle with the reversal onset (exists).

Run: development block only, seeds 140000-140099, cells adv0.4, adv0.2, stable (runner n51_baselines_dev.py), arms VE4, VE5b, VE6, Periodic, DISCERNmon, Windowed, DECuSum, O_onset. Reading rule: report cost, labels, detection, false rollbacks; no tuning from this run. Unit tests: budget never exceeded, no rollback in stable worlds.

Known limitation recorded in advance: DECuSum here is an adaptation (the original controls on/off for a sensor with a fixed pre-change cost and no certificate); it is the closest published observation-control comparator, not a reproduction.
