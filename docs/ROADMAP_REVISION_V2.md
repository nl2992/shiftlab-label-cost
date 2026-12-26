# IJCAI revision roadmap V2 (33 items)

Source: the user's revision roadmap (six workstreams, seven phases). Working rules for every item: preregister before running (fresh seeds from 186000), never tune on confirmation data, report every result faithfully, change paper text only after results, keep 7 body pages with References from page 8, commit as the repo owner with no Claude trailer, push only through the tmp-branch route, never submit.

Framing rule carried from earlier feedback: a negative result is reported and explained but is never itself presented as a contribution. The feasibility boundary (Proposition 5) is presented as a computable condition that tells a deployer when to monitor.

Status key: [ ] open, [~] in progress, [x] done, [b] blocked (reason given).

## Phase 1: research positioning
- [x] 1.1 Rewrite the central question and three pillars (validity, feasibility, planning)
- [x] 1.2 Theorem / assumption / contribution map (docs/V2_POSITIONING.md)
- [x] 1.3 Audit every claim in the abstract and introduction
- [x] 1.4 Define the primary empirical claims the paper must establish

## Phase 2: experimental infrastructure
- [x] 2.1 Unified synthetic benchmark runner
- [x] 2.2 Matched-risk calibration with independent test seeds
- [x] 2.3 Standardised cost, power, delay and label metrics
- [x] 2.4 Baseline suite and VE5b ablations
- [x] 2.5 Paired statistical uncertainty estimates

## Phase 3: core experiments
- [x] 3.1 Prevalence x strength x delay benchmark -- T48 Part A: 128-cell Sobol design, zero violations of Proposition 5 (9 cells with bound <= 0, none pays); VE5b pays in 60 of 119 bound-positive cells, harmful in 32, concentrated where the bound is below 5
- [x] 3.2 Alternative onset and recovery processes -- T49 Part C: ten processes; monitoring (VE5b and native) loses on temporary, multiple, bursty and late reversals, even the onset oracle loses on temporary and multiple
- [x] 3.3 Dependence stress tests (fixed marginals, vary temporal dependence) -- T49 Parts D and D2: certified arm keeps level while regimes stay below one half; fails when regimes exceed one half with persistence (0.054 at swing 0.35 persistence 0.95, 0.314 at 0.99); native detector fails earlier
- [x] 3.4 Matched-false-rollback baseline comparisons -- T48 Part B: 24 cells x 4 alphas; median price of validity within 0.5 cost units of zero, IQR roughly -3 to +10, native saves more in 9 to 14 of 24 cells; VE5b realised false rollback 0
- [~] 3.5 Economic feasibility map and validity-cost plots -- data in T48_cells.json; the plots are made in item 7.2

## Phase 4: real-data validation
- [x] 4.1 Audit of the current 14-family protocol -- docs/V2_NATURAL_AUDIT_PROTOCOL.md: steps 1,3,5,8 met; 2 not met; 4,6,7 partly
- [x] 4.2 Promotion-matched episodes -- T50 kinds of underperformance done (17 persistent, 7 temporary, 66 fluctuation of 379; persistent episodes save 23.5 on average, temporary and fluctuation episodes cost 9.6 and 5.0); still open: prevalence restricted to promoted episodes, time-resolved plots
- [~] 4.3 More independent source families (target 20) -- T51: four new UCI families (traffic, city power, steel plant, bike share; 44 episodes), 15 families with the registered 11; matched break-even above prevalence in 15 of 15 leave-one-out folds, 5th percentile of the family-bootstrap difference 0.036; new families alone: prevalence 0.091, pi* 0.303; T14 families still lack matched runs and 5 more families would be needed for 20 -- T62: two more (household power, occupancy), 17 matched families; margin holds in 17 of 17 folds, bootstrap 5th percentile 0.025 -- T66: gas drift and Dodgers, 19 matched families, 19 of 19 folds, bootstrap 5th percentile 0.045
- [x] 4.4 Leave-family-out and influence analysis -- T50: 3586 specifications, break-even above prevalence in 99.0 percent; without Electricity and ForestCoverType under family weighting it fails in 9 of 18 main-definition specifications
- [x] 4.5 Temporally held-out evaluation

## Phase 5: theory
- [x] 5.1 Variable and out-of-order feedback -- T55 + Proposition 7 (docs/V2_THEORY_NOTES.md): level alpha under any FIFO release; fails without FIFO if delays depend on labels (0.109 vs 0.05); paper text still to be written in 7.3 (validity construction or precise limitation)
- [x] 5.2 Dependence-aware validity (finite memory, Markov, blockwise) -- Proposition 8 notes + T56: valid under conditional null; without it a smaller nominal alpha buys back level (0.287 to 0.047 at alpha 5e-2 to 4e-4 in the worst cell) at no measured power cost; no general blockwise construction claimed
- [x] 5.3 Stronger class-wise construction (overlapping blocks, delay-adaptive) -- T54: no better construction found (cap 0.9 gains a few points where the budget is tight); the characterisation is a budget requirement B* = D log(D/alpha)/G, 1.5 to 2 times conservative; power at D 24 is 0.92 at budget 400
- [x] 5.4 Simplified and plotted economic necessary condition -- T53: closed forms in four special cases (verified numerically), elasticities (horizon, prevalence, excess loss about -0.6; switch cost 0.39; label price 0.20; delay and alpha near zero); plots in 7.2
- [x] 5.5 Label lower bound against VE5b efficiency -- T52: VE5b buys 5.8 to 6.3 times the Wald bound at strong reversals, 9.1 at p1 0.35 and 17.3 at p1 0.40; native detector 2.2 to 3.8 times

## Phase 6: optimisation
- [~] 6.1 Delayed DP on tractable instances -- exact delayed DP only on tiny verified instances (dp_core.exact); stale-belief delayed policy (T26-A) used as degraded benchmark; stated as limitation
- [x] 6.2 Systematic VE5b optimality-gap table -- T57 ablations plus T58 consolidation of T26-A/T07/T26-B (nine regimes; VE5b positive share in 5 of 9)
- [x] 6.3 Structural properties of optimal policies -- T58: monotone in belief and interval query region (98-100 percent), labels never hurt; threshold-in-reserve is a tendency (85-100 percent); late-rollback monotonicity not supported (38-97 percent)
- [~] 6.4 Parameter uncertainty and adaptive reservation (stretch) -- T61 p1_ref sensitivity done (level unaffected, saving within 1.5 for low values, loses up to 9 for high); adaptive reservation not implemented; the reserve ablation (T57: reserve 0/100 within noise) is the only evidence; the roadmap marks it optional

## Phase 7: final paper
- [~] 7.1 Reorganise around the three research questions
- [~] 7.2 Redesign main figures (decision framework overview, feasibility map, price of validity, delay-dependence frontier)
- [x] 7.3 Rewrite abstract, introduction, conclusion
- [x] 7.4 Assumptions and limitations tables -- supplement section (body has no space)
- [~] 7.5 Claim-by-claim consistency and reproducibility audit -- docs/V2_CLAIM_AUDIT.md covers all V2 results; older body claims audited in earlier rounds

## Loop log

- Iteration 1: tracker created; Phase 1 documents written in docs/V2_POSITIONING.md (items 1.1 to 1.4; paper text deliberately unchanged until experiments finish, per the roadmap).
- Iteration 2: Phase 2 infrastructure built and unit tested (tests/promising_directions/test_bench_core.py, 6 tests). Smoke run reproduces the known pattern (VE5b saves 74 at pi 0.5, p1 0.15; uncalibrated native h=3 rolls back falsely in 38 percent of stable worlds, so calibration is required). Phase 3 experiments each need a preregistration first.
- Iteration 3: T48 and T49 preregistered, run and reported (T48_RESULTS.md, T49_RESULTS.md, T49B_RESULTS.md). Items 3.1 to 3.4 done, 3.5 data ready.
- Iteration 4: T50 preregistered and run (T50_RESULTS.md); protocol audit written. Items 4.1, 4.4 done, 4.2 partly. 4.3 (more families) and 4.5 (held-out) need new data.
- Iteration 5: T51 protocol written before any loss, four families downloaded (sha256 in the protocol), built, run and analysed (T51_RESULTS.md). 4.3 partly done. Next: Phase 5 theory items and 4.5 temporal split.
- Iteration 6: T52 (label efficiency, item 5.5) and T53 (necessary-condition special cases and sensitivities, item 5.4) done.
- Iteration 7: T54 (class-wise, 5.3) and T55 / Proposition 7 (variable delay, 5.1) done. Next: 5.2 dependence-aware validity, Phase 6, Phase 4 remainder, Phase 7.
- Iteration 8: T56 (dependence, 5.2) done; Phase 5 theory items all done. Pushed through T55 (remote tip updated). Next: Phase 6 (6.1 delayed DP, 6.2 ablations and optimality-gap table, 6.3, 6.4), then 4.2/4.5, then Phase 7.
- Iteration 9: T57 ablations (2.4, part of 6.2) done.
- Iteration 10: T58 (6.1 to 6.3). Remaining: 6.4 (stretch), 4.2/4.3/4.5, Phase 7.
- Iteration 11: T59 temporal hold-out (4.5): prevalence 0.064 vs frozen pi* 0.487 and own pi* 0.189; g unstable across halves.
- Iteration 12: paper/supplement.tex written (Propositions 7 and 8, T48-T59 summaries; 3 pages, separate from the 7+2 page paper); two body sentences updated for variable delay (page fit unchanged: references on page 8). Body rewrite items 7.1-7.5 remain: the body has no spare space, so any restructure must trade existing text.
- Iteration 13: supplement figure (feasibility map, class-wise power, label efficiency) via paper/make_supp_figs.py; 7.2 partly (price-of-validity plot and body Figure 1 unchanged).
- Iteration 14: 7.4 (supplement table) done, 7.5 evidence map written. Open: 7.1, 7.3 (blocked: no body space, owner declined restructure), 6.4, 4.2 remainder, 4.3 extra families.
- Iteration 15: T60 promoted-episode prevalence (4.2); rollback-event time resolution not available from stored runs.
- Iteration 16: remaining items are blocked or optional: 7.1/7.3 (body has no spare page; owner declined restructuring around one claim; wording of body claims already matches results), 6.4 (optional stretch), 4.3 reached 15 matched families of the 20 targeted (more families need further downloads and a new protocol). Loop stopped.
- Iteration 17 (user: continue, all permissions given): T61 sensitivity to p1_ref (6.4 partly).
- Iteration 18: T62 (4.3): 17 matched families.
- Iteration 19 (owner now allows restructuring around one positive claim): abstract, introduction claim paragraph, a screen paragraph in Section 5 (T48), and conclusion rewritten around the claim 'whether a monitoring reserve pays can be settled in advance'; spliced-versus-natural and audit policy-benchmark paragraphs moved to the supplement to keep 7+2 pages. Section order unchanged (7.1 partly).
- Iteration 20: ARIS round on the single-claim paper (Opus): 5/10. Reviewer's numeric checks confirmed (point estimates above bound in cells 17 and 27; V*<=5 is 53 cells; gross-term AUC 0.938 vs 0.946). Claim rescoped (no 'settled/decided'; immediate onset stated; bands post hoc; 'no 95% interval above the bound'); supplement review notes added. Open per reviewer: cross-onset rerun of the 128-cell design with misestimated parameters, a design where the spend term binds, and a frozen-on-earlier-data test that V* ranks held-out matched savings by family.
- Iteration 21: reviewer experiments run: T63 (frozen bound vs held-out natural savings: no ranking, no exceedance), T64 (screen holds for persistent onsets, fails by premise for late/temporary/multiple/bursty; robust to pi x0.5/x2 and Delta +-0.1; spend-binding design AUC 0.992 vs 0.984). Paper screen paragraph and audit paragraph updated.
- Iteration 22: ARIS round 2 (Opus): 5/10. Verified: bound>20 and first term>20 select the same 49 cells; non-positive cells 9 vs 5. Paper screen paragraph rewritten around exclusion, ceiling, ranking; process scope, Markov exceedance and natural-test limits stated; abstract scope fixed (immediate onset, replicates for geometric/uniform/gradual); stray margin claim removed. Open: possible proof that Proposition 5 covers arbitrary reversal timing; first-term vs full-bound value is small (AUC +0.008).
- Iteration 23: Proposition 5' (arbitrary reversal timing) proved (V2_THEORY_NOTES.md) and checked by T65: bound at the simulated reversal-world probability exceeded in 0 cells for all eight processes (Markov: 21 at nominal pi, 0 at pi_eff, about 10x pi). Body and supplement updated; claim now: the bound holds for any reversal timing and is tight only for early persistent reversals.
- Iteration 24: ARIS round 3 (Opus): 6/10 conditional on abstract fix and a complete statement of Proposition 5'. Done: proposition restated with all imported assumptions, 'label-driven monitor' wording, above-80 tie for replication, Markov probability reported, FixedRate AUC 0.962 added, window-defined prevalence caveat for the audit, stale supplement text corrected.
- Iteration 25: fixes from ARIS round 3 applied (screen table by process/band, spend-design exclusion 26 vs 7, audit sensitivity); T66: 19 matched families.
- Iteration 26: body and abstract updated to the 19 matched families (22 in all, 508 episodes, prevalence 7.7%; matched break-even 0.45 vs 0.084, 19 of 19 folds); class-wise sentence rewritten around the budget law (T54); relabelling, looseness and batching details moved to the supplement. Body ends on page 7; references follow.
- Iteration 27: ARIS round 4 (Opus) 6/10. T67 run: timing-aware bound (Proposition 9), pooled AUC 0.953 vs 0.856, 0 intervals above, 195 non-positive cells none paid; body Section 5 and abstract updated; text mismatches fixed (36/49/49/34 above 20, 850 events, 19 families, 6-17x).
- Iteration 28: ARIS round 5 (Opus) 6.5/10. T68 (bounds only): offset corrected, onset law from 100 pilot paths gives area 0.949 with ~3 of 1152 intervals above (10 and 30 paths worse), spend term excludes 199 vs 135, replication 44/49 harmful 0. Section 5 rewritten with Proposition 9 stated and a band table; shape/constraint, tightness, stress, diagnostics moved to the supplement.
- Iteration 29: ARIS round 6 (Opus) 7/10. T69 (onset law from n reversal paths; T68's world-sampling rule disclosed as the cause of its exceedances): 30 paths suffice. Proposition 9 stated in the body; within-process areas and first-term parity reported; wording fixed (no interval above, spend adds 64, gradual 18/23); supplement numbering fixed.
- Iteration 30: ARIS round 7 (Opus) 7/10. T70 (zero delay offset): same area 0.953, 199 exclusions, 0 payers. Proposition 9 statement fixed (whole factor P(g(H-D)-c_s)), no-spend bound 0.951/135, onset-law wording, Figure 1c text, label source for 36/49/49/34.
- Iteration 31: ARIS round 8 (Opus) 7/10. Exact exclusion criterion (concavity along rays) stated in the body, proved in the supplement and checked (T71: 0 disagreements in 128 and 1152 cells); no-spend area 0.951 script; T70 moved to supplement; Prop 9 body assumptions point to 5'.
- Iteration 32: abstract trimmed; Proposition 5 assumptions numbered A1-A5; timing-aware paragraph split (ranking, spend term, estimated law); audit gain renamed G; T72: Proposition 9 at the audit from the 24 empirical reversal paths gives 4.7/3.3 at pi 0.063 (13.4/11.2 at 0.17), still below 20.
- Iteration 33: ARIS round 9 (Opus) 7/10. T73: spend-free audit bound 5.2 (pi 24/379), 1.7, 14.0 (no q1 needed); audit paragraph rewritten; supplement naming of first-term quantities.
- Iteration 34: audit table, Proposition 5 restated setup-first with KL_1/KL_0 defined, Claim paragraph split into Claim/Evidence/What is new; native-detector paragraph moved to the supplement.
- Iteration 35: ARIS round 10 (Opus) 7/10; reviewer: 7.5 needs a preregistered real or semi-real test with several streams above 20, not revision alone. T74: audit bound from all 379 episodes' realised paths = 9.0 (50 episodes with positive net excess loss); audit table rewritten; abstract states nine cells.
- Iteration 36: T75 semi-real screen test (spliced real loss paths, 8 families, 128 cells): spend-free timing-aware bound area 0.983 (family-bootstrap 5th pct 0.964), no interval above, above-80 13/13 pays, (20,80] 15 pay/13 harmful; Proposition 5 at the family mean q0 has 13 exceedances (single-q0 assumption violated by real heterogeneity). Added to Section 5 and the supplement.
- Iteration 37: ARIS round 11 (Opus) 7/10 (7.5 once corrected). T75b: fixed the Proposition 5 call (H in events), added the stable-world term; corrected semi-real results: area 0.977 (5th pct 0.951), none above, above-80 13/13 pays, tightness median 0.46 max 0.93.
- Iteration 38: ARIS round 12 (Opus) 7/10, 7.5 not reached. Added the pathwise bound for the semi-real test, onset breakdown, onset-blind comparator (0.893), wording fixes.
- Iteration 39: notation cleanup (presentation only): path omega, onset law Q, budget terms A_1/A_2, remaining budget B_rem, log threshold ell (was kappa), per-step g_d and H_d in the bounded-bet proposition and the DP, likelihood ratio L_N. No result or claim changed.
- Iteration 40: ARIS via Codex 6.5/10. Fixed: 198 of 250 cells above 20, support-supremum exclusion 197 (T71b, none paying), interval wording for cells 17 and 27, pre-onset rollback wording. Open (Codex): chronological pilot with coverage, preregistered corrected pathwise bound on untouched families, budget constraints in the screen, audit window from the matched promotion.

## Iteration 41 (T76)
Codex items 2, 3, 4: chronological pilot, frozen upper confidence bound, held-out test on later episodes, budget-restricted bound. Results in docs/promising_directions/ijcai27/T76_RESULTS.md: UCB area 0.931 (5th pct 0.878), blind comparator 0.865, no interval above; budget constraints never bind. Text: body semi-real paragraph, supplement "Held-out version (T76)"; A3 conditional-kernel wording and concavity wording fixed in the supplement proofs.

## Iteration 42 (T77, Opus round 13 = 6.5)
Reviewer found T76 split mixed streams (beijing stations, insects variants). T77 (preregistered): within-stream chronological split, paired intervals, decision value at fixed cut 20, onset-mismatch pilot. Results: plug-in area 0.953, UCB 0.891, blind 0.909 (paired differences include 0), reserve-iff-bound>20 beats always by +3.96 (plug-in) / +2.75 (UCB), blind difference not significant; 9-11 intervals above the estimated bounds; mismatched pilot onset law 0.665. T76 text replaced. Abstract: scope of 45 of 49 stated (immediate onset, post hoc cut), q0 listed, audit conclusion rests on matched break-even; Ranking: exactness qualified.

## Iteration 43 (T78, Opus round 14 = 6.8)
T78 preregistered replication, primary endpoint (plug-in minus blind with same estimated prevalence, cut 20) +2.27 [0.90, 3.71], positive with any family dropped; plug-in minus always +6.50; area 0.957 vs 0.854; mismatch removes the advantage (onset +0.10, joint -2.19). Text: Claim scope, audit interval, body T78 sentence, supplement T78 paragraph, neutral headings.

## Iteration 44 (T78b post hoc, Opus round 15 = 7.0)
Post hoc on saved T78 cells: gain concentrated in late onset (+5.96; without late +0.43), mean-onset closed form 11.12 vs plug-in 10.69 (area 0.961), cut sweep. Body claim reworded (timing information carries the ranking; bound adds validity and exclusion); abstract break-even sentence disambiguated; supplement labels fixed.

## Iteration 45 (Opus round 16 = 7.2)
Text: closed form "does slightly better", bound adds cap on every label-driven monitor with known law, cut sweep sentence, endpoint marked preregistered, VE5b-specific ranking wording, abstract ends with the screen gain (T78) and drops the 1.03-1.74 range, VE4 description cut for space.

## Iteration 46 (Opus round 17 = 7.3)
Fig 2 moved to supplement, Fig 3 enlarged, abstract wording on what is estimated, onset-only mismatch and post hoc labels in body, screen sentence in intro and conclusion, decision-rule counts in prose (table in supplement).

## Iteration 47 (Opus round 18 = 7.4)
Exclusion inequality printed in body, regime-map figure regenerated (larger text) at 0.85 column width, closed-form interval, input qualifiers in intro/conclusion, audit caption cleaned, C1-C4 detail moved to supplement.

## Iteration 48 (Opus round 19 = 7.4)
Supplement support for pointers: T04 weak-null runs and shared-sign counterexample, T26-A delay-24 table; unsupported pointers removed; 197/199 reconciled in Table 1 caption; replication heading.

## Iteration 49 (Opus round 20 = 7.0)
Abstract rewritten around the ceiling with fewer numbers; pilot described as reversal paths from the deployment law; unsupported burst pointer removed; variable-delay wording 'can fail'; VE3 named for T04.

## Iteration 50 (Opus round 21 = 7.0)
Abstract cut to the main numbers with the non-label-signal assumption and late-onset attribution; closed form presented as the bound's gross term with mean onset, spend term's role (199 vs 135 exclusions).
