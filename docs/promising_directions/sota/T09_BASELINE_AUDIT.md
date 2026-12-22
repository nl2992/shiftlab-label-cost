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
2. Native-detector family (end-to-end method comparison): a native DE-CuSum monitor that rolls back when its own statistic crosses a threshold h, with the threshold set on development worlds to match the common certificate's stable-world false-rollback frequency, plus a native CUSUM with fixed floor sampling. Not built yet; to be implemented, tuned on development seeds only (block 140000-140099) and frozen in the T10 preregistration. If it is not built before the freeze, the paper says the native detector was not compared and states the common-certificate comparison only.

## Checks still owed
- Operating-point grid for DECuSum on development seeds (barrier, recovery, on-rate) before the T10 freeze; the P3-12 point is not claimed optimal.
- A sanity benchmark of the observation-control behaviour: on a stationary stream the statistic should spend near the floor rate and on a change should switch to the on-rate; covered informally by P3-12 (stable cell 162.8 labels against 128.0 for VE5b), not by a dedicated test.
- DISCERN citation: BLOCKED on the user.
