# N6 diagnostic (dev block, worlds 100000-100049, 50 paired worlds; 12 arms x 3 cells; runs/n6_diag.jsonl, N6_DIAG_SUMMARY.json)

Scored strictly by the criteria in N6_DIAGNOSTIC_PREREG.md. Baseline fr80_q05. Detection at the strong cell (adv=0.4) and the stable-world false-rollback rate:

| arm | det (adv=0.4) | labels | remaining budget at onset | exhausted before onset | stable false rollbacks |
|---|---|---|---|---|---|
| fr80_q05 | 0.00 | 101.5 | 109 | 0.00 | 0.00 |
| fr80_q10 | 0.00 | 118.7 | 101 | 0.00 | 0.00 |
| fr80_q20 | 0.00 | 152.6 | 88 | 0.00 | 0.00 |
| fr80_q50 | 0.00 | 185.6 | 45 | 0.02 | 0.00 |
| fr80_q100 | 0.00 | 185.6 | 14 | 0.82 | 0.00 |
| fr40_q20 / fr120_q20 / fr160_q20 | 0.00 / 0.00 / 0.00 | 164 / 114 / 59 | 79 / 113 / 152 | 0.00 | 0.00 |
| fr80_q20, q50 with CS restart every 20 or 50 labels | 0.00 | same as unrestarted | same | 0.00-0.02 | 0.00 |
Detection is exactly 0.00 in all 12 arms (50/50 worlds undetected), paired difference vs fr80_q05 = 0.00 everywhere.

## Verdicts (registered criteria: detection gain >= 0.15 on adv=0.4 with stable false rollbacks <= 0.05)
- **H-rate: NOT SUPPORTED.** Raising q_mon from 0.05 to 1.00 never produced a detection. Mechanism seen in the table: for q >= 0.5 the post-promotion budget is spent before onset (remaining 45 and 14 labels at onset; exhausted in 2% and 82% of worlds), so higher rates trade rate for budget.
- **H-budget: NOT SUPPORTED as the binding cause.** At q <= 0.2 the budget is NOT exhausted at onset (88-152 labels remain) and detection is still 0. Larger reserves change label counts but not detection. (Budget exhaustion does explain why high q fails.)
- **H-stale: NOT SUPPORTED in the tested form.** Restarting the CS every 20 or 50 labels changed nothing (identical costs and detection). Note the restart windows are short in labels relative to the weight 1/q: a restarted window with weights 1/q = 5 to 20 cannot cross zero in 20-50 labels, so this test cannot separate staleness from weight size.
- Reading: all three tested explanations fail, and the one common feature of every failing arm is the Horvitz-Thompson weight 1/q_mon on a CS whose increment range is [-1/q, 1/q] (the post-promotion rule uses c = 1/q_mon). The CS width scales like (1/q)^1.5 in the label rate, and no q in the feasible range gives both a tight CS and enough budget. This is a hypothesis generated AFTER seeing these results (post-hoc, exploratory) and is tested next as H-weight in the addendum below.

## Addendum (post-hoc, exploratory; written before the H-weight run)
**H-weight.** Rollback needs only the SIGN of the post-promotion gain. With constant propensity q_mon on disagreements, the queried disagreements are a uniform sample of disagreements and E[d_t | F_{t-1}, queried] = E[d_t | F_{t-1}] (the query is independent of d_t given the past), so an UNWEIGHTED confidence sequence on the queried disagreement differences d in {-1,+1} (increment range 2, c = 1) is valid for the running mean of the per-disagreement gain, with width ~ 1/sqrt(N_queried) instead of ~ (1/q)/sqrt(N). Test: new arms `fr80_q05_c`, `fr80_q10_c`, `fr80_q20_c` (post-promotion rollback on the unweighted queried-disagreement CS), plus `fr80_q20_c_r20` (restarted every 20 queried disagreements), same 50 dev worlds and cells. Criteria unchanged: detection gain >= 0.15 vs fr80_q05 on adv=0.4 and stable false rollbacks <= 0.05 per world. Status of any positive result: exploratory dev-block evidence; it must be re-registered and confirmed on the validation block in N7 before it counts, and its false-rollback behaviour must be checked under a null (N15), since an unweighted CS with a data-dependent stopping rule needs its level checked and the target is the per-disagreement mean, not the per-event gain.

## H-weight result and a defect in the restart tests (found after the H-weight run)
H-weight arms (unweighted post-promotion CS; fr80_q05_c, q10_c, q20_c): detection 0.00 on adv=0.4 and center, stable false rollbacks 0.00; costs identical to the weighted arms within 0.1-0.2. NOT SUPPORTED at these rates and horizons.
**Defect:** the CS-restart option counted every ingested record (agreements and unqueried disagreements included), so "restart every 20/50" meant every 20/50 EVENTS, i.e. tiny windows that cannot cross zero. The earlier H-stale arms (r20, r50) and fr80_q20_c_r20 were therefore NOT valid tests of staleness. Their "no change" result is retracted as evidence on H-stale; the verdict above on H-stale is replaced by "not tested validly". Fixed in monitoring_baselines.py (count only queried disagreements, d != 0).
**Corrected H-stale test (registered here before running):** unweighted restarted CS, windows of K queried disagreements: arms fr80_q20_c_r50, fr80_q30_c_r50, fr80_q30_c_r100; and the corrected weighted restarts fr80_q20_r50, fr80_q50_r50 (labels counted). Same 50 dev worlds, same cells and criteria. Expected power note: a window of K queried disagreements with per-disagreement mean -0.4 can only cross zero when the CS half-width falls below 0.4, roughly K >= 50, so K=20 is not expected to work.

## Corrected H-stale result (runs/n6_stale_fixed.jsonl; 50 dev worlds, adv=0.4 / center / stable)
| arm | detection (adv=0.4) | delay | labels | center detection | stable false rollbacks |
|---|---|---|---|---|---|
| fr80_q20_c_r50 (unweighted, K=50, q 0.2) | 0.10 | 984 | 152 | 0.00 | 0.00 |
| fr80_q30_c_r50 (unweighted, K=50, q 0.3) | 0.20 | 923 | 176 | 0.00 | 0.00 |
| fr80_q30_c_r100 (unweighted, K=100, q 0.3) | 0.12 | 975 | 178 | 0.00 | 0.00 |
| fr80_q20_r50 (weighted, K=50) | 0.06 | 987 | 152 | 0.00 | 0.00 |
| fr80_q50_r50 (weighted, K=50) | 0.00 | 1000 | 186 | 0.00 | 0.00 |
- **H-stale: SUPPORTED, narrowly, by the registered criterion** for exactly one arm: fr80_q30_c_r50 gains +0.20 detection over fr80_q05 (SE about 0.057 at n=50 worlds), false rollbacks 0.00. The weighted restarts do not reach it (0.06, 0.00). Caveat: 1 of 5 arms passes, n=50, dev block, and detection 0.20 is still far below the ungated policy's 0.73 which buys ~200 labels; at the center cell (adv 0.2) every arm detects 0.00.
- Combined picture: three ingredients each matter and none is sufficient alone: (1) unweighted post-promotion evidence (no 1/q weight), (2) forgetting of pre-reversal evidence (restart/window), (3) enough labels remaining after onset (q=0.3 spends 176 of 200 labels, almost all before onset in the strong cell, so the fix must also PACE the reserve over the remaining horizon). This is the design brief for Phase 3 (N7): V1 = reserve held for the post-promotion life and spent at a paced rate with an unweighted, windowed rollback test.
- Validity caveats to carry forward (not yet established): the unweighted queried-disagreement CS is valid for the running per-disagreement mean (query independent of d given the past, any predictable q), but restarts and the repeated rollback tests are not alpha-allocated; false rollback under a null must be checked in N15 and the level allocation derived in Thm 1.
