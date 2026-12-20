# Phase III roadmap: from a regime-specific result to a defensible IJCAI contribution (started 2026-12-20)

Source: external strength assessment pasted by the user (estimate 7.0-7.5 / 10; "go with the advice here"). Two facts postdate that assessment and are folded in: D3 (eight natural-drift datasets: VE5b is the most expensive policy, +15.1 vs VE3, 0.084 early rollbacks per episode) and the corrected delayed-feedback theorem (class-wise Bonferroni; the deployed single product is simulation-checked only). Numbers quoted in the assessment are re-verified against the result files before use (for example its "late reversal 241.7" is 249.1 for the front reserve in P2_47_FINAL.md).

WRITING STYLE (user rule): all prose follows the anti-defensive-writing skill; lead with the claim, state each necessary limit once, report negatives plainly.
RULES: preregister before running; dev -> validation -> final once; freeze before final runs; no tuning on validation or final data; fresh seed blocks (dev 140000-140099, validation 141000+, final 145000-145499, null 146000+; real seeds 11000+); one heavy job at a time; never edit b1_certified_switching.py (SHA pinned), historical results, or `decisive_result`; raw data stays outside the repo; any new download needs filename, source, size and the user's yes; push to research/label-cost-8of10-ijcai (never force) and merge to main by PR (user approved merging without asking).
DECISION RULE: do not keep tuning for empirical superiority. If a gate below is missed, record it and move to the theory-first narrative.

## Phase 1: correctness and scientific validity
- [x] P3-01 Audit theorem statements and proofs in the manuscript against THEORY_IJCAI.md (assumptions, delay, fresh segment, i.i.d. scope of the label bound); fix wording  -> done: null condition and bet range added to Thm 1, reversal model (p_-) added to the ceiling, i.i.d./stopping/power scope and p_1 defined in the label bound; label-bound constants re-derived (kl(0.8,0.05)=1.9065, 94.8 labels at p1=0.4)
- [x] P3-02 (result: class-wise certificate valid but detects 0.00 vs 0.77 at D=24, cost 296.3 vs 260.1; the paper states validity for the deployed event-order single product under the full-past null; see sota/P3_02_RESULTS.md) Delay-valid certificate: implement the class-wise (residue-class, Bonferroni) rollback detector as a policy variant; measure its power loss vs the single product; null validity under the weak null (shared-sign blocks) and in the stable-world null (>=20,000 worlds)
- [x] P3-03 (result: natural reversals are rare, 11 of 228 episodes (4.8%), 2/151 on Insects, 6/15 on Rialto; VE5b gains 35.0 per reversal but costs +12.5 per stable episode, break-even prevalence about 0.26; see confirmation/P3_03_RESULTS.md) Natural-reversal ground truth from offline paired-loss trajectories, independent of any policy (persistence and magnitude criteria preregistered); apply to Insects and the eight USP datasets; report prevalence, correct/unnecessary rollbacks, missed reversals, avoidable loss; retain stable episodes
- [x] P3-04 (result: ledger docs/promising_directions/NULL_COUNT_LEDGER.md; '20,000 rows' counts runs not worlds, '0 in 5,000' is VE3 in N15, early rollbacks on natural drift are not established false rollbacks; N48 note corrected: the Shiryaev-Roberts statistic sets acquisition only, the certificate is the e-process) Reconcile null-experiment denominators and intervals across the manuscript, N48 and P2-47 (what each 0-of-N counts)
- [x] P3-05 (result: Related Work section added with five verified references (DE-CuSum/Shiryaev on-off control as arXiv preprints, sampling-right constraints, e-detectors, comparing sequential forecasters); DISCERN reference still PENDING from the user, marked by a LaTeX comment, no citation invented) Related work and novelty section: quickest change detection with observation control (DE-CuSum), Bayesian change detection under sampling constraints, e-detectors, anytime-valid comparison of sequential predictions, DISCERN (user to supply its reference); verify every citation before adding; state what certified switching changes mathematically
- [x] P3-06 (result: early rollbacks sit in 12 episodes of 3 datasets; the challenger was losing in only 38% of those windows and won the next 500 events in 82%; dip-chasing acquisition plus transient dips, i.e. the recovery pattern, not a stationary-null failure; see sota/P3_06_DIAGNOSIS.md; D2/D3 now development data) Diagnose VE5b early false rollbacks on natural drift (0.084/episode): cause analysis on development data only

## Phase 2: one materially different method plus theory
- [x] P3-07 (result: theorem and proof in THEORY_IJCAI.md (Theorem 2''), stated in the paper; Monte-Carlo test passes in 5 configurations; the bound is loose, a ceiling rather than a power calculation) Generalise the detection ceiling to non-fresh wealth and pending labels: k_t = max{0, ceil((log(1/alpha) - log W_t)/log(1+lambda_max))}; theorem plus Monte-Carlo test
- [x] P3-08 (result: Proposition 5 gives a necessary condition for monitoring to pay, using the Wald lower bound on spend; at prevalence 5% a reversal must cost the challenger Delta >= 0.19-0.43 depending on horizon; numeric check on the deployed e-process passes)  Economic impossibility result: conditions under which further monitoring cannot pay (optimistic detection, instant action after delay, bounded saving); fix Theorem 3' (an upper bound on queries is not a lower bound on spend)
- [x] P3-09 (result: Proposition 6; feasibility f H + F <= B excludes H=10,000 at B=200; episode level <= K alpha, observed 0.03/0.09/0.14 at K=1/3/5; test passes) Budget-feasible reserve conditions; episode-level error control across repeated certified decisions (P1)
- [x] P3-10 (result: design note and frozen hyperparameters in sota/P3_10_VE6_DESIGN.md, written before any VE6 code) VE6 design note (one successor only): decision-value acquisition using remaining budget R_t, horizon H_t, delay D, wealth W_t, change evidence S_t, estimated gap g_t, prices c_q, c_s; horizon-adjusted reserve, no burst exhaustion, decision-value condition in place of the 150-event gate, restartable acquisition statistic, pending labels counted; preregistered before implementation
- [x] P3-11 (result: VE6 implemented and tested; dev: fewest labels in every cell (109 vs 164 for VE5b at the strong reversal) and 0 false rollbacks, but detection 0.19 vs 0.65 there and cost 283.4 vs 260.1; frozen, no tuning; sota/P3_11_RESULTS.md) Implement VE6; unit and budget tests; development scenarios only
- [ ] P3-12 Baselines that matter: DE-CuSum adaptation, budget-matched periodic monitoring, finite-window/discounted detection, DISCERN plus standardized rollback monitoring, oracle reversal onset, exact small-horizon decision model (DP) as optimum gap
- [ ] P3-13 Matched frontier: matched label spend, matched detection, matched false-rollback rate, fixed promotion time and inherited budget; preregistered gate: >=15-20% fewer labels at matched detection, or a clear detection gain at matched spend, vs the strongest monitoring comparator in more than one regime
- [ ] P3-14 Stylised optimal acquisition policy by dynamic programming (P2, high upside)

## Phase 3: robustness and confirmation
- [ ] P3-15 VE6 on late, repeated and recovering reversals; fixed-budget long-horizon exhaustion (protected reserve, budget-dependent ramp)
- [ ] P3-16 Independent natural-drift families (3-5): eligibility and reporting rules frozen before evaluation; no filtering on policy performance; downloads need user approval with size
- [ ] P3-17 Family-exclusion and concentration diagnostics (leave-one-family-out effects, excluding the largest family)
- [ ] P3-18 Freeze one policy; one independent confirmation block (synthetic, spliced real, natural drift)

## Phase 4: manuscript
- [ ] P3-19 Choose the primary contribution from the evidence (new certified acquisition algorithm if natural-drift evidence supports it; otherwise provable limits and economics of certified monitoring)
- [ ] P3-20 Regime-specific headline replaces the three-cell mean; theory tied to the algorithm; demote P7s/VE3 development history; related work restored; <=7 content pages
- [ ] P3-21 Final independent mathematical audit and reviewer-style audit (Codex), anonymisation checklist, PDF metadata check

## Conditional tree
- VE6 improves the matched-power frontier (P3-13): test scaling and hard scenarios (P3-15), freeze, confirm on independent natural drift (P3-16, P3-18).
- It does not: use the small-horizon oracle/DP (P3-12) to learn whether acquisition or detection limits performance; if the gap is fundamental, write the tighter limit instead of another heuristic.
- Natural-drift gains remain negligible after P3-18: stop tuning; the paper's narrative is limits and economics.
- Delay-valid certificate destroys power (P3-02): restrict the validity claim explicitly to the stronger null.
- VE6 beats VE5b but not DE-CuSum: isolate the contribution of decision costs, certification and hard budgets.
- VE6 wins only strong reversals: build an observable regime-adaptive policy; do not select by hindsight.

## Out of scope
More synthetic runs of VE5b unchanged; further loosely related online model-selection baselines; peripheral experiments.
