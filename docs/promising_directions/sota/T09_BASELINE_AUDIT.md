# T09 baseline audit (2026-12-22)

## What the originals optimise (re-read 2026-12-22)
- Banerjee and Veeravalli, "Data-efficient quickest change detection with on-off observation control" (arXiv:1105.1361): minimise expected detection delay subject to a false-alarm probability bound and an average-number-of-observations bound, by Lagrangian relaxation; the optimal rule is a two-threshold policy on the posterior probability of change p_k: observe while p_k lies in [B, A), skip observations while it is below B (p drifts up by the prior hazard until it crosses B), stop when p_k exceeds A. The paper calls it the two-threshold algorithm; the CUSUM-type DE-CuSum is the minimax variant (arXiv:1211.3729, cited in refs.bib). Guarantees are asymptotic (delay against false-alarm rate, a fraction of observations saved); there is no finite horizon, no hard budget, no label delay, no per-switch cost and no deployment-loss objective.
- Our setting adds: a deployed model whose per-event loss is the objective, a hard label budget, delayed labels, a price per label and per switch, and a rollback decision certified by an e-process.

## Implemented arms and their class
| Arm | Acquisition rule | Detection / rollback rule | Class |
|---|---|---|---|
| DECuSum (`qcd_baselines.DECuSum`) | on/off control from a clipped CUSUM statistic z on released labels: log-likelihood-ratio increments (p1_ref 0.30 against a good-state win rate from the pre-promotion mean), clipped at -barrier (2.0); off state recovers by 0.1 per disagreement; floor 0.05, on-rate 0.5 | the common e-process certificate at level alpha | adapted, common certificate. Not native: the original stops when its statistic crosses a threshold, with no level-alpha guarantee against the stable world |
| Periodic | constant floor-rate sampling | common certificate | simple reference |
| DISCERNmon | DISCERN-literal promotion, then constant 0.05 | common certificate | adapted (DISCERN reading verified against v2 per COMPARATOR_STATUS.md; citation pending from the user) |
| Windowed | window of 50 queried labels, restarted | confidence-sequence upper bound below 0 | diagnostic; level not alpha-allocated across windows |
| VE3, VE4, VE5b, VE6 | ours | common certificate | ours |
| Onset oracle | knows the onset | common certificate | diagnostic upper benchmark |
Modifications for the hard budget: sampling stops at budget exhaustion in every arm. For delay: statistics update at release, not at issue. The DE-CuSum constants (barrier 2.0, recovery 0.1, floor 0.05, on-rate 0.5, p1_ref 0.30) were fixed from the development run P3-12 and are not the original's Lagrangian-optimal thresholds; the original gives them as functions of the delay and observation-cost multipliers that have no counterpart here.

## Two comparison families (decided now, executed in T10)
1. Common-certificate family (isolates the acquisition rule): all arms above share the e-process certificate. This is what P3-12, P3-13 and D3/D4 report.
2. Native-detector family (end-to-end method comparison): `ijcai27/native_decusum.py`, the DECuSum statistic z with rollback when z >= h and no e-process. h is calibrated on development seeds 140000-140099 to the nominal level, not to the certificate's observed rate (which is 0.000 and would push h to infinity): the smallest h on {1, 2, 3, 4, 5, 6, 8, 10, 12, 15} whose stable-world false-rollback frequency is at most 0.05. Result: h = 6 (h = 5 gives 0.07, h = 6 gives 0.00; `T09_NATIVE_CALIBRATION.json`). The native detector therefore spends error that the certificate leaves unused, and its false-rollback guarantee is only the calibration-world one. Frozen at h = 6 for T10.

## Checks still owed
- Operating-point grid for the common-certificate DECuSum (barrier, recovery, on-rate): not run; the P3-12 point is kept frozen and is not claimed optimal. Recorded here, not tuned.
- A sanity benchmark of the observation-control behaviour: on a stationary stream the statistic should spend near the floor rate and on a change should switch to the on-rate; covered informally by P3-12 (stable cell 162.8 labels against 128.0 for VE5b), not by a dedicated test.
- DISCERN citation: BLOCKED on the user.

Note added after T10: the h = 6 calibration used the T07 world generator and did not transfer to the T10 generator (dev-seed false-rollback share 0.10 there, 0.14 on the final block). See T10_RESULTS.md.
