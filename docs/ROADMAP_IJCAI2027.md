# IJCAI 2027 roadmap: remaining work (opened 2026-12-22)

Source: the user's pasted roadmap of 2026-12-22 (Phases 1-9, tasks P3-14A to P3-22). Narrative target: A (limits and economics); VE5b is an illustration, not the claimed state of the art.
Deadlines: abstract Jan 4, full paper Jan 11. Priorities: P0 mandatory, P1 high, P2 conditional, P3 optional.

STANDING RULES (inherited from `ROADMAP_PHASE3_TODO.md`, still in force): prose follows the anti-defensive-writing skill; preregister before running; no tuning on validation or final data; fresh seed blocks; one heavy job at a time; never edit `b1_certified_switching.py` or historical results; no new download without filename, source, size and the user's yes; push to `research/label-cost-8of10-ijcai`, never force; commit trailer `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>`.
Honesty rules for this roadmap: a tightened bound that a test violates stops the work until the proof or the test is fixed; thresholds for interpreting the DP are written down in `DP_PROTOCOL.md` before any DP result is read; every number in the paper comes from a committed file.

## How the loop works
Each wakeup: read this file, take the first unchecked task whose dependencies are met, finish it to its "Done when", tick it with a one-line result, commit, then schedule the next wakeup. Skip a task that needs the user (downloads, DISCERN reference, second human review) and record it under BLOCKED. Stop when everything is ticked or blocked, after three wakeups in a row without progress, or after two infrastructure failures.

## Queue (in execution order)
### Phase 1: mathematics (P0)
- [x] T01 P3-14A. Repair the economic proposition. New section "Proposition 5'" in `promising_directions/THEORY_IJCAI.md`: laws P0, P1, prevalence pi, E[N] = (1-pi)E0[N] + pi E1[N]; two-sided Wald bounds E1[N] >= kl(P,a)/KL(P1||P0) and E0[N] >= kl(a,P)/KL(P0||P1) with a the actual false-alarm probability; false-rollback loss and switch cost in both worlds; early-rollback convention stated. Script `scripts/promising_directions/ijcai27/t01_economic_bound.py` writes break-even tables; tests in `tests/promising_directions/test_economic_bound.py` (numerical unit tests plus Monte Carlo at pi in {0.05, 0.25, 0.5, 0.8}). Recompute every number derived from old Proposition 5 and strike what no longer follows. Done when the proof is written, tests pass, the old numbers are replaced or struck in THEORY_IJCAI.md and `paper/main.tex`.
- [x] T02 P3-14B. Theorem audit. `promising_directions/THEOREM_AUDIT.md`: table per theorem (assumptions, what is original vs standard technique, a counterexample or a stated reason none exists for each load-bearing assumption, indexing and delay conventions, numbers re-derived independently of the generating script); reconcile THEORY_IJCAI.md, `paper/main.tex`, code. Include reserve feasibility (event count vs disagreement count) and episode-level error (random number of promotions). Done when every row is filled and mismatches are fixed. A Codex read-only audit (`mcp__codex__codex`) stands in for the second reviewer; the human second review stays BLOCKED for the user.
- [x] T03 P3-14C. Detection ceiling: one-factor sweeps first (wealth, budget, pending, delay, p1, horizon), then combinations near the boundary; script plus `promising_directions/ijcai27/T03_CEILING.md` with the conditional action from the roadmap table applied. Any bound violation stops all other work.
- [x] T04 P3-16A. Weak vs strong null. `promising_directions/DELAY_NULLS.md`: the two filtrations, which implemented policy satisfies which, query/release/rollback-time information, variable vs constant delay, segment attribution of pending labels (test that a pending label from an earlier segment never enters a new certificate), reproduce the correlated-block counterexample. Done when the paper states the guarantee only for the setting it covers.
- [x] T05 P3-16B (P1, time-boxed to one iteration). Try to improve the class-wise detector with a proved block-level construction. If no valid improvement is proved, record the limitation and keep the strong-null guarantee.

### Phase 2: optimal policy (P1)
- [x] T06 P3-15A. Write `promising_directions/ijcai27/DP_PROTOCOL.md` (state, actions, grid, interpretation thresholds, fixed before results). Then build in the order listed in the roadmap: known onset, no delay; check against exhaustive enumeration at tiny horizons; budget; label cost; rollback cost; unknown onset with hazard; delay and pending states; false-rollback constraint via Lagrangian; certificate-constrained version. Tests at every step. Done when the three benchmarks exist for the initial grid, labelled exact or approximate.
- [x] T07 P3-15A/B. VE5b, VE3, VE4, VE6, periodic, DE-CuSum, stop-at-verdict versus the DP on the same stylised worlds; optimality gaps (oracle vs non-oracle); fraction of attainable improvement only where the denominator is meaningfully positive; apply the preregistered interpretation. Write `T07_DP_RESULTS.md`.
- [x] T08 P3-15C. Policy maps (belief x budget x time), monotonicity of thresholds, effect of delay, where VE5b over- and under-buys. Figures as vector PDF in `paper/figs/`. Prove a threshold structure only if one emerges under simplified assumptions.

### Phase 4: baselines and synthetic confirmation (P1)
- [x] T09 P3-17B. Baseline audit: DE-CuSum objective and adaptations written down (hard budget, delay, native vs common certificate); native-detector family vs common-certificate family; development-grid operating points. `sota/T09_BASELINE_AUDIT.md`.
- [ ] T10 P3-17A/C. Preregister margins and the scenario list (11 scenarios in the roadmap), freeze, run once on untouched seeds (new block 147000+; confirm it is unused), paired CIs, all scenarios retained. Fixed-promotion and end-to-end reported separately. Gate from the roadmap; if missed, no retuning. Heavy: one job at a time, in background.

### Phase 5: natural drift (P1)
- [x] T11 P3-18A. Reversal-prevalence audit: loose/primary/strict table with strength, duration, onset, per-family prevalence with clustered intervals (D4 included). `confirmation/T11_PREVALENCE.md`. Includes roadmap's remaining A1 to A4 items of `ROADMAP_PHASE3_REMAINING.md`.
- [ ] T12 P3-18B. Family-exclusion and leave-one-family-out with equal-dataset and equal-family weighting, medians, win rates; forest plot; decision tree applied. Extends `p3_17_family_diagnostics.py`.
- [ ] T13 P3-18D. Break-even prevalence per family with bootstrap CIs and sensitivity to label cost, switch cost, duration; compare with the corrected bound from T01.
- [ ] T14 P3-18C. Independent natural families: BLOCKED unless the user approves downloads (filename, source, size). Write the eligibility rules and a candidate list only.

### Phase 6: P2, conditional
- [ ] T15 P3-19. VE7 only if T07/T08 show an exploitable VE5b inefficiency reachable without onset knowledge; otherwise record "not built" with the reason in `T15_VE7_DECISION.md`.

### Phase 7-8: novelty and manuscript
- [ ] T16 P3-20A. Prior-art matrix (DISCERN, DE-CuSum, e-detectors, SOLD, deployed-model risk monitoring, cost-sensitive sequential testing, budgeted active learning, optimal stopping and controlled sensing); mark standard results (Ville, Wald, union bound). Verify citations by search before adding. DISCERN reference stays BLOCKED until the user supplies it.
- [ ] T17 P3-21A. Pick the narrative with the roadmap's tree, evidence in hand; write `NARRATIVE_DECISION.md`.
- [ ] T18 P3-21B/C. Rewrite `paper/main.tex` to the seven-page allocation and five figures (schematic, economic feasibility map, DP benchmark, detection-label frontier, natural vs spliced). History of N-series to appendix. Every number checked against its file.
- [ ] T19 Reviewer-style audit with the `pre-submission-reviewer` skill plus a Codex read-only audit; fold in or rebut each point in writing.

### Phase 9: submission (P0)
- [ ] T20 P3-22. Find the cause of the failing Online LLM Picker test and fix it; pin dependencies; clean-environment full test run; checksums of frozen models and loss caches; rebuild tables from committed outputs; regenerate headline results; README points to the rollback paper.
- [ ] T21 Anonymous artifact: export without Git history, strip absolute paths and user metadata, PDF metadata, supplementary identifiers; check the IJCAI supplement limit and generative-AI policy by reading the call for papers (fetch the page; do not rely on memory); AI-assistance disclosure drafted for the user to approve.
- [ ] T22 Final consistency: abstract, tables, figures and conclusion use identical definitions; page limit; every abstract claim traced to a file. Report to the user.

## BLOCKED (needs the user)
- DISCERN reference text.
- Downloads for independent natural families (T14).
- Second human mathematical review.
- Final AI-assistance disclosure wording and anything that submits or publishes.

## Log
(one line per finished task: date, task, result, commit)
2026-12-22 T01 done: Proposition 5' (two-sided, prevalence-weighted spend, false-rollback cost) proved in THEORY_IJCAI.md and stated in the paper; the old table fixed P = 0.8 and overstated spend at low pi; corrected 'any monitor' thresholds are much lower (pi 0.05: Delta >= 0.34, 0.20, 0.11 at H 300, 1000, 3000); 7 tests pass; T01_BREAKEVEN.md.
2026-12-22 T02 done: THEOREM_AUDIT.md plus a 15-point Codex audit, all accepted. Fixed: reserve feasibility counted events not disagreements (H <= 9600, not 2400, at rho 0.25); paper claimed delay validity under variable delay (now constant only); zero-detection corollary lost a positive part; Prop 5' assumptions tightened (label-only rollbacks, information model, M vs N). Two points handed to T04.
2026-12-22 T03 done: no bound violation in 48 cells; verdict LOOSE (vacuous in 40 of 48, informative only when R or h - D is near k* = 8); kept as an impossibility screen, not promoted.
2026-12-22 T04 done: deployed single product holds level under independent signs (0.006 per promoted episode) but not under the weak null (0.136 shared-sign blocks, 0.116 persistent sign, D = 24); paper claims level only under the full-past null; no pre-promotion label enters a post-promotion certificate (min issue gap = D in 4,442 episodes); variable delay unproved and not implemented.
2026-12-22 T05 done (negative): proved a valid block-level multi-chain certificate (K = ceil((D-1)/b)+1 chains, level alpha under the weak null); power falls as b grows, so the class-wise rule (b = 1) is the best valid member and detects ~nothing at the central cell; strong-null guarantee kept, limitation reported.
2026-12-22 T06 in progress: DP_PROTOCOL.md registered; dp_core.py (exact memoised expectimax for any delay, unmemoised brute force, belief-grid DP) verified: exact = brute to 1e-9 over 4 configs x 3 delays x 2 penalties, grid DP = exact within 2e-3 at D = 1. Left: constrained frontier (mu sweep), certificate-constrained tiny tier, realistic tier, grids. Note: delay convention D = 1 means feedback before the next step.
2026-12-22 T09 partial: sota/T09_BASELINE_AUDIT.md written (DE-CuSum originals re-read: two-threshold Bayesian on-off control, asymptotic guarantees; our DECuSum is a common-certificate adaptation, not native). Native-detector family and DECuSum operating grid move into T10 (development seeds only). T06 tiny grid (q0 = 0.3) running slowly on a shared machine.
2026-12-22 T11 done: prevalence over 379 eligible episodes in 11 source families: 24 reversals under the main definition (6.3%, family-bootstrap 95% [2.1%, 17.0%]; family-equal-weighted 16%); P3-03's 11 of 228 reproduced; D4 Reading appended (A1, A2 of the remaining list done; A3 goes with T12, A4 at its end).
2026-12-22 T06 done: realistic DP (H 500, B 120, grid 801, checked at 201/3201 within 0.15) at q0=0.3: optimal monitoring beats best label-free by 0.2-74 cost units (pi .05-.5), 0 at pi=1; false-rollback constraint never binds; q0=0.5 boundary: blind rollback optimal unless constrained (constraint costs 7.6-18.4). Tiny exact tier 144/216 configs (budget 8 at D>1 dropped, recorded): label-free optimal in 134/144, delay D=4 removes all gain, certificate-constrained DP never beats label-free at H=12. T06_DP_RESULTS.md.
2026-12-22 T07 done: 500 worlds x 12 cells x 8 arms through run_episode (forced promotion, delay 24) against T06 DP. VE5b captures 0.44-0.78 of attainable gain where frequent/strong (paired B3 replay on the same worlds, intervals reported; three cells straddle a rule boundary), negative at mild reversal p1=0.4 (VE arms +1.7 to +5.0, Periodic/DECuSum +9 to +11 vs label-free), arms never false-rollback (0.000); DP/label-free know pi, arms do not. T07_DP_RESULTS.md.
2026-12-22 T08 done: DP policy is a two-threshold rule in belief (rollback upper set, one label band, lower edge falls with budget; rollback threshold falls with t except in the last steps); idles 21-51 steps; VE5b over-buys in every cell (30-50% more labels at pi 0.5; double at mild reversal). Figure paper/figs/dp_policy_map.pdf. No theorem claimed. Label timing of VE5b not measured.
2026-12-22 T09 done: native DE-CuSum detector built (native_decusum.py), threshold h = 6 set on dev seeds 140000-140099 as the smallest h with stable-world false rollback <= 0.05 (h=5: 0.07; h=6: 0.00); frozen for T10 with all other arms at P3-12/P3-13 settings.
