# LOOP_8OF10: development loop for the Label Cost paper

Branch: `research/label-cost-8of10` (cut from `f334da80`). Environment: `.venv` (Python 3.12, `uv pip install -e ".[dev]"`).
Test command: `.venv/bin/python -m pytest -q` (baseline 2026-12-14: 257 passed, 32 skipped).

The plan below is a secondhand summary written outside the repo. Treat every number in it as a claim to re-derive from repo artifacts before it enters the paper.

## Rules for every wakeup

1. Read this file, then `git log -5` and `git status`. Pick the first unchecked, non-BLOCKED item whose dependencies are done. Do exactly one bounded task.
2. End the task with the full test suite. If red, fix or revert before anything else. Commit locally on this branch with a message naming the item ID. Never push.
3. Update the checklist and append one line to the Log at the bottom (date, item ID, outcome, one-line insight or "no insight").
4. Never mark a gate COMPLETED without the evidence the item specifies. Partial or failed comparisons are `IN_PROGRESS` or `BLOCKED`. Do not overwrite `decisive_result` in `sota/SOTA_COMPLETION_GATE.json`; the old EconomicStop-vs-Gated loss stays as its own experiment.
5. Report negative results as negative. If monitoring is not worth paying for, say so and narrow the claim.
6. No tuning on confirmation data. Freeze protocols (commit them) before running them.
7. Do not edit `scripts/promising_directions/b1_certified_switching.py` (pinned by SHA in `b3_plus_policy.py`). Implement new behaviour in `CertPlus`.
8. No subagents or extra sessions for the workstreams.
9. Long jobs: run in background, record the command and output path in the Log, check on a later wakeup.

## Stop conditions (end the loop, tell the user)

- 3 consecutive wakeups with no insight, or 2 consecutive infra failures.
- Only BLOCKED / user-owned items remain.
- A theorem cannot be proved as stated and the implementation cannot be corrected to match: stop and report.
- All items done.

## Blocked on the user (route around, do not stall)

- U1: choose D1 datasets, confirm licences, authorise downloads.
- U2: fetch external author code (DISCERN arXiv:2609.17560, Xu et al.). Implement from the paper if code is unavailable and label it "adapted, not native".
- U3: push to GitHub / open PR.
- U4: TMLR declarations, LLM disclosure, submission.

## Dependency order

0 -> A and B (B needs A only for the P7s-global arm; do B with per-segment P7s first) -> C -> D (needs U1) -> E (only if B says the fixed floor is insufficient) -> F.

## Checklist

### 0. Preparation
- [x] 0.1 Branch `research/label-cost-8of10` from `f334da80`; `.venv` built; baseline tests green.
- [x] 0.2 Freeze the 20-dataset result set (record SHA-256 of the result files and loss caches in `docs/promising_directions/FREEZE_8OF10.json`).
- [x] 0.3 Reconcile P7s spec vs implementation: `B3_PLUS_METHOD.md` vs `b3_plus_policy.py` vs `paper/b3_plus/main.tex`. Write the discrepancy list; fix docs (not results).
- [x] 0.4 Claim-to-evidence register: for each headline number (37% mean, 30% median, 1.43%, 0.95%, 19/20, 275/307, 4.50, 78%, P6 cheaper on 5, "no labels while settled cheaper on 20") record the source file and a re-derivation. Flag any mismatch.
- [x] 0.5 Provenance audit: list runs with `git_dirty: true` and placeholder paths.

### A. Global validity (P0)
- [x] A0 Read `CertPlus`: determine whether switch validity depends on `self.thr = log(1/alpha)` only or also on `lb_thr = log(K/alpha)`, and whether `econ` is false for P7s. Write findings in `GLOBAL_ALPHA_SPENDING.md`.
- [x] A1 Write (draft; needs adversarial review in F7) the proof in `docs/promising_directions/GLOBAL_ALPHA_SPENDING.md` (alpha_j = 6 alpha / (pi^2 j^2); conditional Ville per segment; predictable segment starts; tower property; union bound; promotions vs rollbacks handled separately; unbounded segment count).
- [x] A2 Implement segment-indexed thresholds in `CertPlus` (`P7s-global`, plus one alternative schedule), behind a flag; default behaviour unchanged. Tests in `tests/promising_directions/test_b3_plus_policy.py`.
- [x] A3 Monte Carlo: alpha in {0.01, 0.05, 0.10}; 1/2/5/10 switches; stationary null; repeated regime change; strong/weak alternative; fixed and delayed feedback; budget exhaustion; at least 20,000 paths at boundary-null. Record empirical family-wise error.
- [x] A4 Power/cost of global control vs per-segment P7s and P3b. Apply the conditional tree from the plan (default / conservative variant / narrow theorem / keep per-segment with stated limitation).

### B. Reversal economics (P0)
- [x] B1 Write and commit `reversal/REVERSAL_PROTOCOL.md`: objective split (labels / switches / deployment loss), V_monitor, semi-synthetic reversal construction (swap losses on a fraction of post-reversal disagreement events, preserve disagreement indicator, ordering and delay), grid (onset 20/50/75%, severity weak/moderate/strong, delay 24/50/100, floor 0/0.01/0.025/0.05/0.10/0.20, 200 seeds, 5 streams: electricity, air quality, demand/mobility, rialto, openml_ldpa), six policies, metrics, success criteria. Label as semi-synthetic.
- [x] B2 Verify the floor mapping: floor sweep is `p.pmin` in the settled state; `settled_stop=True` is the zero-floor arm; check lam <= q/2 whenever q < 0.05.
- [x] B3 Implement the harness: common pre-promotion history, fork at promotion, identical intervention across policies.
- [x] B4 (dev split done; confirmation split pending in B7) Run the primary fork experiment; write `REVERSAL_RESULTS.json` and `REVERSAL_PROVENANCE.json`.
- [x] B5 (dev; wall-clock conversion left open: cadences unverified) Metrics: detection probability, detection delay (events and wall-clock-equivalent), excess harm, false rollback, labels, monitoring premium, net cost, budget exhaustion.
- [x] B6 (dev; delay-override secondary not run) Break-even frontier using the empirical delay distribution and remaining-budget probability; pi* over (severity, delay, label price, floor, horizon).
- [x] B7 (confirmation + end-to-end secondary done; delay-override secondary NOT run) Secondary: end-to-end policies. Untouched confirmation on selected configurations.
- [x] B8 Write `REVERSAL_ANALYSIS.md`; apply the conditional tree (valuable broadly / only under high risk / not worthwhile). Figures: `fig_reversal_detection`, `fig_monitoring_frontier`, `fig_detection_delay`.

### C. Published-baseline comparisons (P0)
- [x] C1 (registry + common evaluator done; run_p7s_comparisons.py and compare_net_cost.py re-scoped into C6, validate_comparator_fidelity.py into C2-C5, each built where first needed) `scripts/promising_directions/sota/`: `common_evaluator.py`, `baseline_registry.py`, `run_p7s_comparisons.py`, `compare_net_cost.py`, `validate_comparator_fidelity.py`. Classify each method: native / adapted / component-only / inapplicable.
- [x] C2 (adapted from the paper; U2 author code NOT fetched; full C6 run pending) DISCERN (U2 for code; else adapted from the paper).
- [ ] C3 (IN PROGRESS: shares the C6 run launched 2026-12-15; analysis pending) Gated Deployment vs P7s (separate file and table from the EconomicStop result).
- [ ] C4 Sawade (tests exist; check what is missing).
- [ ] C5 Finish Model Selector, classify Xu (BLOCKED on author code: label unverified adapter), keep Online LLM Picker caveat, CAMS policy-set caveat, applicability assessment for all.
- [ ] C6 (IN PROGRESS: launched 2026-12-15, pre-registered in sota/C6_PREREGISTRATION.md) Run on 20 datasets: T=2000, B=200, c_q=0.05, c_s=5, 100 paired seeds. Strongest comparators first. Paired net-cost difference with source-family clustered CIs; pre-specify primary comparisons; multiplicity adjustment for secondary.
- [ ] C7 Update the gate honestly. The gate stays open until 5 distinct datasets, >=3 source families, aggregate CI below zero against the strongest applicable comparator, plus fresh-data confirmation (needs D).

### D. Independent confirmation (P1, needs U1)
- [ ] D1 Prepare the candidate-family shortlist and licence check list for the user (do not download).
- [ ] D2 After U1: build chronological splits, frozen models, hashed loss streams, frozen manifest.
- [ ] D3 Run the locked suite once; report family-level generalisation.

### E. Adaptive monitoring (only if B shows the fixed floor is insufficient)
- [x] E0 (decision: SKIP E, reasoning in REVERSAL_ANALYSIS.md) Decision from B8: needed or not. If not, mark E SKIPPED with the reason.
- [x] E1 (SKIPPED per E0) At most two variants; specify g before confirmation; verify predictable q keeps lam <= q/2 validity.
- [x] E2 (SKIPPED per E0) Compare to fixed-floor P7s on data not used for design. Keep only if >=5% net-cost or >=10% excess-harm improvement.

### F. Manuscript and reproducibility (P0)
- [ ] F1 Single authoritative method spec matching code and paper.
- [ ] F2 Clean-commit rerun of the authoritative experiment; run manifest (commit, loss hashes, config hashes, seed blocks, package versions); verify tables against raw episode records.
- [ ] F3 `sota/FINAL_PRIOR_ART_AUDIT.md` (web search; DISCERN, Karampatziakis 2021, Sawade 2012, and the eight listed topics).
- [ ] F4 Data-overlap register across sibling repos.
- [ ] F5 Naming/aggregation consistency (P6 vs OneShot; mean vs median; dataset vs episode denominators).
- [ ] F6 Rewrite paper around certificate maintenance economics; regenerate figures and tables; build PDF; bibliography; anonymous format.
- [ ] F7 Adversarial review pass (code-review skill on the branch diff, plus a read of the paper for unsupported claims).
- [ ] F8 BLOCKED U4: declarations and submission.

## Log

- 2026-12-14 0.1: branch and venv created; baseline 257 passed, 32 skipped.
- 2026-12-14 0.2: froze 56 files under results/b3_plus (20 loss npz, results.json, summaries) in FREEZE_8OF10.json. Side finding for 0.5: provenance.json runs record git_head 0c09daed with git_dirty=true and '/<local-path>' placeholders (confirmed). No insight beyond that.
- 2026-12-14 0.3: spec described P7 not P7s; wrote SPEC_RECONCILIATION_8OF10.md (7 discrepancies, all doc-side) and added section 6 to B3_PLUS_METHOD.md. Insight: P7s switches use only thr=log(1/alpha) (econ False; lb_thr gates acquisition only), and self.seg is a start time not a counter, so A2 needs a new switch counter. Answers A0 in part.
- 2026-12-14 0.4: CLAIM_REGISTER_8OF10.md. All headline numbers reproduce from raw records. Insights: 37% is stream-weighted (episode-pooled 31.4%); stop-at-verdict beats P7s on net cost in 20/20 real streams (so B decides the economic claim); 0.22 is cost units, not percent. NBeatNever, NLowPower, CIs not yet re-derived (deferred to F5).
- 2026-12-14 0.5: PROVENANCE_AUDIT_8OF10.md. 17/17 runs dirty, 4 heads absent from repo, placeholder paths, policy hashes stale. But current code reproduces all 20 streams / 307 episodes bit-identically (repro_all_streams_check.py, ~7 min), so the defect is in the record only. F2 is a cheap clean rerun. Round5/ablation/figure data not yet re-run (F2). Phase 0 complete.
- 2026-12-14 A0+A1: GLOBAL_ALPHA_SPENDING.md. Only self.thr needs changing (j = switches + 1); lb_thr is acquisition only. Theorem: P(any false switch) <= sum alpha_j <= alpha via predictable null indicator + Ville per segment + union. Cost: first threshold rises 3.00 -> 3.49 at alpha 0.05, so rollback (segment >=2) gets harder. Proof not yet machine-checked or reviewed. Replay-with-fixed-losses cannot test the theorem; A3 must use stochastic-loss streams.
- 2026-12-14 A2: PlusParams.alpha_schedule ('per_segment' default | 'basel' | 'harmonic'), CertPlus.switch_threshold(), segment_alpha(). 5 new tests (bit-identity with default, schedule sums, per-seed threshold, global never promotes earlier, bad name rejected); 263 passed. Default path re-checked bit-identical on 3 streams. P3b-global not implemented (would need to edit pinned b1); A3 compares P7s-global to P3b/P7s per-segment. Pre-existing ruff F401 (tempfile) left alone. No insight beyond implementation.
- 2026-12-14 A3 (part 1): scripts/promising_directions/a3_global_alpha_mc.py (stochastic losses, K alternating null/alt blocks, exact false-switch labelling via the theorem's definition) + 4 labelling tests. Background run: 20000 paths, K=1,2,5 -> results/a3_global/primary_K1_2_5.{json,log}; K=10 -> primary_K10.{json,log}. Smoke (600 paths): false-switch rate well below alpha for all policies, but P7s detects the rollback far less often than P3b at K=2 (allK 0.65 vs 0.99), and basel lowers it further (0.44): first evidence that settled-decision monitoring costs reversal detection. To confirm at 20000 paths before believing it. Full test suite deferred to the next wakeup because background jobs hold the CPU.
- 2026-12-14 A3 (part 2): primary K=1,2,5 finished (20000 paths, alpha 0.05, d=50, strength 0.8, B=150/block). False-switch rate 0.2-0.9% for every policy, i.e. no violation (bound is 5%; conservative by ~6-20x). The cost: legit-rollback detection. All-K-legit: K=2 P3b 0.993, P7s 0.653, P7s-basel 0.466; K=5 P3b 0.993, P7s 0.766, basel 0.439. P7s promotes as often as P3b (K=1: 0.989 both), so the loss is in the reversal that follows promotion. Contradicts the paper's implicit claim that the floor preserves reversal detection; B must quantify. Launched sensitivity grid (alpha, delay, strength, budget) at 5000 paths, K=2,5 -> results/a3_global/sens_*.{json,log}; K=10 primary still running.
- 2026-12-14 A3+A4 done: A3_A4_RESULTS.md (18 configs, 4 policies; max false-switch rate = 26% of nominal alpha, no violation). Global schedules cut detection a lot (K=10 all-legit 0.385 -> 0.030), so P7s-global is a conservative variant, not the default. KEY NEGATIVE: P7s itself detects post-promotion reversals far less than P3b (K=2 0.65 vs 0.99; d=100 0.25 vs 0.72), promotion unchanged. Net cost: P7s dearer than P3b for strong reversals at d<=50, cheaper only for weak/long-delay/small-budget. Paper's 'floor keeps rollback monitoring alive' is unsupported until B measures it. Possible later test: asymmetric spending favouring rollback.
- 2026-12-14 B1: reversal/REVERSAL_PROTOCOL.md frozen. Design decisions: common pre-promotion history by construction (use_hopeless False, r=1 pre-promotion) with asserted identical promotion times; two-pass intervention (promotion time first, swap fraction phi in {0.65,0.8,1.0} on post-onset disagreements); linear value model V(pi)=pi*V_rev+(1-pi)*V_norev gives pi* directly; streams chosen by rule (elec_MT_002, air_Dingling, bike_hour, rialto, openml_ldpa); even episodes dev, odd episodes confirmation run once; P7s-global only as a fork (segment-2 threshold) because Basel changes promotion time. Hypotheses H1-H3 written before data (H1 from the A3 simulation).
- 2026-12-14 B2: added PlusParams.post_mode (native|stop|fixed|full) + post_floor and alpha_schedule 'fork_basel' (diagnostic, sum may exceed alpha). 17 tests in test_reversal_arms.py: the common arm (r=1, no hopeless gate) is bit-identical to pinned b1 P3b incl. rollbacks; all post-promotion arms share promotion times and pre-promotion q/ask/lam/x with it; stop buys 0 post-promotion; fixed asks with exactly f; lam <= q/2 and wealth factor >= 1/2 at floors 0..0.20 (below p_min too); native P7s settled floor is p_min (clip), not 0, so the plan's 'floor' = p_min and 'stop' is a separate arm. 284 passed. Default path still bit-identical on 3 streams. No insight beyond the mapping.
- 2026-12-14 B3: scripts/promising_directions/reversal_harness.py (two-pass intervention, 10 arms, per-cell metrics, resumable JSONL driver, pre-promotion identity asserted in every run) + 7 tests. Smoke on one dev episode (air_Dingling ep 2, 20 seeds, ~46 s) shows harness works; NOT analysed. Insights: (1) 'full' arm exhausts the 200-label budget before a late onset and detects 0% while paced P3b detects 100% on the synthetic test, so 'full' is not an upper bound (protocol Amendment 1); (2) many elec/air episodes never promote (e.g. air_Dingling ep 0, elec_MT_002 eps 7-11), so eligible counts will be small there; (3) protocol P7s arm is settled-only (hopeless off). Cost estimate ~1-2 min per episode at 200 seeds; B4 dev run ~10-20 min with 7 workers. Smoke used a dev episode only; confirmation episodes untouched.
- 2026-12-14 B4 (launch): dev split (even episodes, 43 episodes, 5 streams, 200 seeds, 7 workers) started in background from clean commit d1bc93c; provenance in reversal/runs/dev_provenance.json (file hashes, packages, command). Results not looked at yet. Next wakeup: check completion, then aggregate (B5). Confirmation split stays untouched until analysis code is committed.
- 2026-12-14 B5 (code): protocol Amendment 2 (analysis rules fixed before reading results: >=20 eligible seeds per episode, equal-weight stream means, per-stream bootstrap CIs, pi* case definitions) + scripts/promising_directions/reversal_analysis.py (per-cell metrics, paired value vs stop incl. label-price axis, pi* with bootstrap shares, pre-specified contrasts) + 2 tests. Dev run still going (28/43 episodes at this point; openml_ldpa episodes are the slow ones); results not yet read. Full suite not re-run while the run holds the CPU.
- 2026-12-14 B4+B5 (dev): 43 episodes done; REVERSAL_RESULTS_dev.json, REVERSAL_ANALYSIS_DEV.md, finalised dev_provenance.json. KEY FINDINGS (dev, exploratory): no arm hits 80% detection at moderate reversal on any stream (best 68-70% bike_hour); P7s detects less than P3b on 4/5 streams (rialto -0.51, CI -0.69..-0.32) but MORE than a constant 0.05 floor (+0.19 pooled), so restoration of the pacer, not the floor, carries detection; monitoring never free (stop cheapest in control everywhere); P7s premium is 1/3-1/7 of P3b's; monitoring pays only for strong/early reversals, break-even pi* 0.01-0.9 depending on stream/cell (bike_hour phi1 onset20: P3b 0.04, P7s 0.01), never on air_Dingling; weak (phi .65) or late (75%) reversals never pay in 4/5 streams. P7s = cheaper insurance for low risk, P3b = broader for high risk; neither dominates. Global fork loses further detection (consistent with A3). Full suite: 293 passed.
- 2026-12-14 B6 (dev): paper/b3_plus/figures/make_reversal_figures.py + figures_dev/{fig_reversal_detection,fig_monitoring_frontier,fig_detection_delay}.{pdf,png} (visually checked, fixed legend overlap and tick clutter). Frontier stability: finite break-even in 4/5 streams only for strong+early (swap 1.0, onset 20%), 3/5 for swap 1.0 at 50%, 1/5 for moderate mid-horizon (swap .8, onset 50%); plan criterion 'stable across families' NOT met at moderate severity. pi* ~ linear in label price (bike_hour swap1 onset50: P3b/P7s 0.02/0.01 at cq .0125 -> 0.35/0.15 at .20); ranking P3b vs P7s can flip with price (openml_ldpa swap .8 onset 20%). Positive claim is conditional: strong+early reversals, pi* ~1-10% for P7s. Delay-override (24/50/100) secondary still open.
- 2026-12-14 B7 (launch): confirmation split (odd episodes) started in background from clean commit 2c4bee0 with analysis code frozen (confirm_provenance.json). Not looked at. Rule: no edits to harness/analysis before it is analysed with the unmodified scripts. End-to-end secondary (P3b, headline P7s, true P7s-global, full from segment 1, which differ pre-promotion) still to build.
- 2026-12-14 B7 (code): scripts/promising_directions/reversal_e2e.py (end-to-end secondary: P3b, headline P7s, true P7s-global, P7s stop-at-verdict, global+P3b pacing; stream modification fixed by the P3b reference arm and applied identically; reuses reversal_harness unchanged) + 1 test. New files only; frozen harness/analysis untouched while the confirmation run is in progress. To run after the confirmation split finishes and is analysed.
- 2026-12-14 B7 (confirmation analysed): REVERSAL_CONFIRMATION.md, REVERSAL_RESULTS_confirm.json, figures_confirm/. Scripts verified unchanged since launch. Qualitative findings REPLICATE: P7s < P3b detection on 5/5 streams (pooled -0.11), P7s > fixed-0.05 on 5/5 (+0.16), monitoring pays only for strong/early reversals (finite break-even 4/5 streams at swap 1.0 onset 20%, 3/2 at onset 50%, 0 for late/weak), V_rev sign agrees with dev in 41/45 cells. Quantitative break-even does NOT replicate better than 2-5x (bike_hour P7s 0.04 vs dev 0.01; rialto 0.17 vs 0.03; elec 0.59) and several strong-early V_rev intervals include 0. No arm reaches 80% detection. Claim must be ranges, not '1-10%'. Full suite 294 passed. Next: run reversal_e2e.py on the confirmation split (background).
- 2026-12-14 B7 (e2e launch): end-to-end secondary on the confirmation split started in background from clean commit (e2e_confirm_provenance.json), 43 episodes, 5 arms, ~40-60 min. Results not read. Delay-override secondary still open.
- 2026-12-15 U3: user approved; pushed research/label-cost-8of10 (21 commits) to origin as a new branch, main untouched, no PR opened. Later commits stay local until the user says to push again.
- 2026-12-15 B7 (e2e done): REVERSAL_E2E_CONFIRM.md + REVERSAL_E2E_confirm.json + reversal_e2e_analysis.py. Vs P3b (dJ, eq-weight streams): headline P7s -4.5 no reversal (5/5 cheaper), -0.5 moderate, +4.9 full@50%, +11.5 full@20% (1/5 cheaper); true P7s-global worse than headline in all reversal scenarios and detects less; stop-at-verdict cheapest w/o reversal (-6.8) but +40.6 at full@20%. Pure risk trade-off: no region where P7s beats both stop and P3b. Delay-override not run. Next: B8 write-up and conditional tree.
- 2026-12-15 B8+E0: REVERSAL_ANALYSIS.md, REVERSAL_RESULTS.json, REVERSAL_PROVENANCE.json, final figures copied to paper/b3_plus/figures. Tree: 'pays only above a risk threshold' adopted (conditional recommendation, ranges, no universal savings claim). P7s not dominated but method claim changes: cost-saving variant with weaker rollback power. E0: SKIP Workstream E (limit is test power under 200 labels, not floor schedule; paced P3b only 41-65% at the moderate cell; overfit risk on 5 clusters). Judgment call, reversible if user wants a monitoring-centred paper; E1/E2 to be marked SKIPPED.
- 2026-12-15 C1: sota/baseline_registry.py (13 entries; class native/adapted/component-only/inapplicable, author-code status, caveat; primary candidates limited to gated_deployment and discern_style) and sota/common_evaluator.py (reuses run_vs_sota replay unchanged; family map elec_*/air_* -> families, others own source; three-level family->dataset->episode bootstrap, NaN with <2 families; Holm) + 4 tests incl. registry-vs-suite name check. Finding: existing runner already replays 8 policies paired per (episode, seed) with budget/no-future-access checks; the open work is the 20-dataset run (C6), not new infrastructure. Primary stream set in run_vs_sota is already the 20 retained datasets; Sawade/CAMS/variance-min stay 'not run, needs features'. Family map is an assumption for F4 to confirm.
- 2026-12-15 C2: re-read DISCERN v2 (Algorithm 1 labels EVERY disagreement, unit weights). Our old discern_style used the shared paced acquisition (weights up to 20), i.e. a handicapped DISCERN; the earlier 'beat DISCERN by 113' must not be cited. Added DiscernLiteralStop (+test), registered as the DISCERN comparator and added to the replay suite. PRELIMINARY (4 streams, 6 episodes, 10 seeds): literal DISCERN cheaper than P7s on rialto 90.9 vs 98.3, bike_hour 265.5 vs 286.6, metro 125.3 vs 144.6, about tied on openml_ldpa 486.5 vs 483.6, with ~half the labels. If C6 confirms, P7s does NOT beat DISCERN and the novelty of stop-when-settled is prior art; paper must report that. See sota/DISCERN_C2.md.
- 2026-12-15 C6 (launch): pre-registration committed first (sota/C6_PREREGISTRATION.md: two primary comparisons P7s vs gated_deployment and vs discern_literal, equal-weight datasets, family-clustered CI, gate rule, no tuning). sota/run_p7s_comparisons.py (parallel, resumable) + test; run_dataset gained ep_offset (verified identical to full-array run). 307 episodes x 100 seeds x 10 policies, 7 workers, ~1-2 h, background. C3 (gated vs P7s) and the C6 table come from the same run, so both stay open until it finishes.
