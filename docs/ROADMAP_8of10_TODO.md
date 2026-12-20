# IJCAI-2027 roadmap to 8/10: loop todo list (reconciled 2026-12-18)
Deadlines: abstract Jan 4, paper Jan 11, 2027 (AoE). Targets are proposals, not results.
Operating rules live in docs/promising_directions/LOOP_8OF10.md (one bounded task per wakeup, tests green, commit locally, never push, preregister before running, no tuning on confirm data, negative results reported as negative).
LOOP CONTINUITY: every wakeup must end by scheduling the next one (ScheduleWakeup, <=3300 s while a background job runs) until ALL items, including Phase II (P2-36..P2-47) at the bottom, are [x], skipped-with-reason or [B]; the only valid stops are the stop rules in LOOP_8OF10.md (3 consecutive no-insight wakeups, 2 infra failures) or the user saying stop.
WRITING STYLE (user request 2026-12-20): all prose follows the installed anti-defensive-writing skill (lead with the claim, positive scope, each necessary limit stated once in a limitations/discussion position); real negatives and failed gates stay reported plainly, never omitted.
Status key: [x] done in repo (evidence cited) | [~] partial | [ ] open | [B] blocked on user.

## Key reconciliation finding (honest)
The earlier 8of10 loop already ran Phases 0, 1 (mostly), 2 (semi-synthetic) and a pace_horizon method variant. Outcome so far is NEGATIVE against the strongest comparator: P7s loses to DISCERN-literal (C6: +7.2 [+3.2,+17.0], 0/20 wins); the G variant E2 narrows but does not close it (confirm: +2.70 [-3.77,+8.47], 1 win/7 losses). Monitoring pays only for strong early reversals (REVERSAL_ANALYSIS.md; break-even pi* unstable across splits). Per roadmap Phase 6, "adaptive acquisition beats strong fixed-rate monitoring" is currently unsupported; the remaining work is to test it properly with V1-V3, or narrow the claim.

## Phase 0 Freeze
- [x] Freeze f334da8 as reference; branch research/label-cost-8of10 (FREEZE_8OF10.json, 0.1-0.2)
- [x] Reproduce 20-stream results exactly (F2: 20/20 streams, 307 episodes identical)
- [x] Freeze P7s comparator (METHOD_SPEC.md, F1)
- [x] Consolidated protocol: protocols/IJCAI_PROTOCOL.md (seed blocks dev 0-99, validation 1000-1499, final 5000+; gates fixed; notes the 20-stream confirm half is already SPENT, so fresh families are the only unspent test)  [N0 done 2026-12-18]
- [x] Data overlap vs sibling repos (DATA_OVERLAP_REGISTER; 7 source families, not 20)
- [x] Differences vs RBDP and Harm Budget: DIFFERENTIATION_HARM_RBDP.md (README-level; full-text recheck deferred to N17)  [N1 done 2026-12-18]
- [x] Negative results retained (EconomicStop, C6, C6b, G4)

## Phase 1 Baselines (20 streams, 100 paired seeds, B=200, c_q=.05, c_s=5)
- [x] Ungated, P7s, Gated deployment, Xu adapter, Model Picker adapter, DISCERN-literal (C6)
- [x] Stop-at-verdict, fixed-floor on 20 streams: main and swapped-role control done (sota/N2_ANALYSIS.md; stop -1.46 vs native when promotion is right; +0.81 [-0.23,+5.26] when wrong, so monitoring pays a little only under wrong promotion)  [N2 done]
- [x] Gated deployment + periodic monitoring: sota/N3_ANALYSIS.md, main and swapped-role control complete (no better than plain gated)  [N3 done]
- [x] Front-loaded + reserve: beats native P7s by ~6.7 on 17-18/20 datasets, within 0.4-1.1 of DISCERN-literal, no worse under wrong switching (negative for P7s as published)  [N3 done]
- [x] Cost decomposition and Pareto: sota/N4_ANALYSIS.md, N4_PARETO.json, N4_pareto.png; Pareto set = Model Picker adapter + never-switch; certified class comparison needed  [N4 done]
- [x] Decision tree outcome: P7s NOT competitive vs DISCERN-literal; gap = switch timing/pacing (G1)

## Phase 2 Value of monitoring
- [~] 2A (N5 in progress): generator+harness+runner+analysis built; dev pilot done (sota/N5_PILOT.md: reversal nearly undetectable at center for every arm); validation block DONE (sota/N5_VALIDATION.md: monitoring beats stop only in the strong-reversal cell, pi*~0.27 for native P7s; selected certified comparator fr80_q05 but it detects 0); final block after method freeze. Earlier: semi-synthetic fork harness done (B1-B8, 5 streams, 200 seeds). Roadmap's exogenous synthetic grid (horizon 2000, onset 500/1000/1500, duration 100/300/persistent, rho, advantage, B, delay, price, switch cost; 500 seeds) NOT done  <-- N5
- [~] 2B regimes: all seven regimes now in the N5 validation block (center/onset, duration=100/300, gradual, recurring, stable, no_benefit; see N5_VALIDATION.md); N6 diagnostic done (sota/N6_DIAGNOSTIC.md: staleness + 1/q weighting + reserve pacing; one corrected arm detects 0.20 at adv=0.4, vs 0.73 for ungated); controlled post-promotion evaluation still open  <-- N6b
- [x] End-to-end evaluation (B7); [ ] controlled post-promotion with identical promotion time and budget state  <-- N6
- [~] Metrics: detection, delay, excess harm, false rollback, labels, net cost, exhaustion exist; "unnecessary rollbacks" and "remaining budget at onset" check
- [x] Decision: monitoring pays only for strong early reversals; pi* unstable (diagnose: budget/evidence/delay in N5-N6)

## Phase 3 Method
- [x] V1 explicit reserve + paced q + unweighted windowed rollback, and V2 state-dependent multiplier: implemented, tested, validated; NEGATIVE (sota/N7_VALIDATION.md): detection 0.27/0.28 at adv=0.4 vs 0.68 for P7s native at equal labels; stable label saving 5.6% < 25%; registered rule selects none  [N7 done, negative]
- [x] V2 (see N7): done, negative  [N8 folded into N7]
- [x] V3 economic acquisition J(q): SUPERSEDED by P2-40 (activated by the oracle diagnosis); old note: DEFERRED, not built: N7 shows the deficit is detector power at equal labels, which acquisition changes cannot repair; revisit only if a stronger detector is adopted  <-- N9 (decision pending)
- [~] Ablation run SKIPPED (failed method); causal-information and hard-budget tests done for V1/V2 (tests/promising_directions/test_reversal_adaptive.py)  <-- N10

## Phase 4 Theory
- [x] Thm 1 (delayed-feedback extension Thm 1' written, order-preserving delays; random reordering delays explicitly NOT proved): A1 global alpha spending + per-segment conditional validity drafted (GLOBAL_ALPHA_SPENDING.md); needs delayed-feedback predictability, exhaustion, and adaptive-policy invariance written and reviewed  <-- N11
- [x] Thm 2 (full form = Thm 2' in THEORY_IJCAI.md, with Thm 1' delayed feedback and a Monte-Carlo test): 1-(1-rho q)^h extended to multiple observations, sequential evidence, delay, finite budget  <-- N12
- [x] Thm 3 (Thm 3' with finite budget and delay; one consistency check, one honest inconsistency for native vs stop): economic value of monitoring regime characterization (use pi* data as empirical check)  <-- N13

## Phase 5 Validation
- [ ] Matched-label and matched-detection comparisons vs validation-selected reversible baseline; gates >=20% labels at <=5pp detection, 0 budget violations, paired 95% CI  <-- N14
- [B] Fresh real data, NEW families only (Gas Sensor done, NYC TLC dropped by criterion; Insects and Wild-Time BLOCKED: file sizes unknown and per-file download authorisation needed from the user; ask again if desired) (user decision 2026-12-18: no reuse of sibling streams). Authorised families: Gas Sensor (already downloaded, CC BY 4.0), NYC TLC taxi, Insects (Google Drive zip, size unknown), Wild-Time (arXiv/HuffPost). Before each download list filename, source, size, licence in confirmation/D_DOWNLOAD_MANIFEST.json; raw data stays outside the repo; Insects and Wild-Time component terms to verify first; if a family fails the time-order/licence criteria, drop it and report  <-- D2/D3
- [~] Validity: A3 ran >=20,000 boundary-null paths; re-run for any new policy; leakage, delayed-label-across-segment and post-exhaustion tests  <-- N15

## Phase 6 / Submission
- [x] Final decision-tree outcome recorded (docs/promising_directions/DECISION_TREE_OUTCOME.md; operating-point method + theory branch; to be revised after P2-40/47)  <-- N16
- [x] Manuscript prep, limitations, reproducibility, anonymisation recheck  <-- N17 (PAPER_DRAFT_IJCAI.md refreshed with P2-47 numbers, SUBMISSION_AUDIT.md; the LaTeX manuscript itself is not in this repo)
- [B] F8 declarations/submission (user)

## Next wakeup order
N0, N1, N2, N3, N4 (finish Phase 1 on the 20 streams) -> N5, N6 (Phase 2) -> N7..N10 (Phase 3) -> N11..N13 (theory, can interleave) -> N14, N15, N16, N17.

- [x] N8 VE3 (evidence-ramped acquisition + e-process rollback): dev slabs A,B; validation (sota/N8_VALIDATION.md): mean3 cost 284.64 vs fr80_q05 285.76 (-1.11 [-1.71,-0.52]), stable labels 98, 0 violations, 0 false rollbacks; frozen (N8_FREEZE.md)
- [x] N8f final-block run of frozen VE3 (sota/N8_FINAL.md): replicates validation: mean3 -1.48 [-2.14,-0.82] vs fr80_q05, -6.1 at adv=0.4, 0 false rollbacks/violations; loses to DISCERN-literal by +19 in stable world
- [x] N11-N13 theory written: docs/promising_directions/THEORY_IJCAI.md (Thm 1 validity incl. e-process rollback + proof + tests; Thm 2 observability k*=8 and binomial ceiling; Thm 3 stylised economic value and pi*). Full-text/peer-check of proofs still open (N17).
- [x] N15 null check (sota/N15_NULL_RESULTS.md): VE3 5000 worlds each: false promotion 0/5000 under exact null, false rollbacks 0/5000 (stable), 0 budget violations
- [x] N14 matched label/detection reading (sota/N14_MATCHED.md): Pareto point shown; 20%-at-matched-detection NOT demonstrated
- [x] N6b spliced reversal on the 20 real streams (sota/N6B_RESULTS.md): VE3 -12.9 [-53.6,-2.5] vs fr80_q05, detects 16%; loses to P7s native (+17.1) and P3b (+23.7), which detect 38%/51%

## Phase II (queued AFTER every item above is [x] or explicitly skipped/blocked; details in docs/promising_directions/PHASE2_PLAN_36_47.md)
- [x] P2-36 Results registry (sota/RESULTS_REGISTRY.md, script p2_36_registry.py): VE3 mechanism in all three reversal cells = detector/allocation inefficiency (detects 27-53% of the onset-oracle ceiling at its own post-onset labels), never label exhaustion (0%); pending labels and certificate wealth at onset not yet recorded -> P2-39
- [x] P2-37 Information-theoretic lower bound (THEORY_IJCAI.md Theorem 4: E1[N] KL >= kl(1-beta,alpha); 23.2 labels at p1=0.3; NP fixed-n ceiling table; 8-label k* is a bet-cap artefact; VE3 at adv=0.4 uses ~38 post-onset labels, detects 0.43 vs onset-oracle ceiling 0.81); test passes
- [x] P2-38 Oracle frontier (sota/P2_38_RESULTS.md): onset oracle detects 0.89 vs VE3 0.45 at adv=0.4 (cost -46); acquisition share 0.95 (strong), 0.53-0.59 elsewhere
- [x] P2-39 Counterfactual diagnosis (same file): delay -2.6..-5.8 cost; reserve is a promotion-timing trade-off (stable +42/+103); staleness absent; decision: activate P2-40, skip P2-41
- [x] P2-42 Monitoring regime map (P2_42_RESULTS.md dev, P2_42_VAL_RESULTS.md validation: 128/144 cells identical; break-even vs DISCERN-literal VE4 0.50; monitoring pays only for strong reversals, long horizon, adequate budget, delay <=100, price <=0.25; interactions beyond the central point not mapped)
- [x] P2-40 (synthetic part done: P2_40_FINAL.md, VE5b mean3 275.3 vs VE3 282.4/VE4 282.7/DISCERN 286.6, -7.1 [-8.3,-5.9] vs VE3, fresh block 112000-112499; real-stream check DONE in P2_40_REAL.md: spliced 300.9 vs VE4 316.0 vs native 314.2; control false rb 0.015/episode) Economically adaptive acquisition (conditional on P2-39: acquisition timing dominant)
- [x] P2-41 Stronger detection: SKIPPED by the decision tree (detector share 0.05-0.47 < 0.5; P2_38_RESULTS.md)
- [x] P2-43 Robustness to unknown reversal distributions (P2_43_RESULTS.md: VE5b preferred for uniform/early/gradual reversals at pi>=50%; fails to be competitive for late, repeated and recovering reversals; criterion met 3 of 6)
- [x] P2-44 Horizon and budget scaling (P2_44_RESULTS.md: VE5b scales with a fraction budget (T=10000: -93 vs VE3); at fixed B=200 it exhausts its budget before onset at T=10000 (70% of worlds) and loses detection; VE4 more robust there)
- [x] P2-45 Leave-one-family-out evaluation (P2_45_RESULTS.md: 7 families with eligible episodes; LOFO vs frozen VE5b -0.21 [-1.39,+0.75]; choice weakly determined; frozen constants not overfit within the grid)
- [x] P2-46 Claim-evidence register (docs/promising_directions/CLAIM_EVIDENCE_REGISTER.md: 9 supported claims, 10 negatives/boundaries, narrative proposal)
- [x] P2-47 Freeze method and submission audit (P2_47_FINAL.md: all five preregistered claims held on fresh block 113000-113499 and real seeds 7000-7099; SUBMISSION_AUDIT.md; reproduce_all.sh; full suite 336 passed)
- [x] N9 VE4 (=VE3b) real-spliced iteration (N9_DEV.md, N9_CONFIRM.md, N9_SYNTH_VAL.md): confirmed on held-out real episodes (315.6 vs VE3 324.6; within 1.3 of P7s native at 89 vs 126 labels); synthetic validation: mean3 283.26 vs VE3 284.64 (-1.39 [-2.39,-0.38]), strong-cell detection 0.63; needs a fresh synthetic final block (P2-47)
