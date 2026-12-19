# IJCAI-2027 consolidated protocol (N0). Frozen on commit of this file, before any N1+ run.

## 1. Data and split status (what is spent)
- 20 retained streams, 307 episodes: dev = even episodes, confirm = odd (C6 prereg). Confirm is SPENT: C6, C6b, reversal confirm, E2e confirm and G4 all read it. It may be re-reported, never used for selection.
- Fresh streams (D2/D3): Gas Sensor, NYC TLC, Insects, Wild-Time. The ONLY unspent test data. Final-test use is single-shot after the method is frozen.
- Synthetic (N5+): generated from seeds, so splits are by seed block.

## 2. Seed blocks (query seeds j, paired across all arms)
| Block | Seeds | Use |
|---|---|---|
| dev | 0-99 | design, thresholds, selection of any new knob |
| validation | 1000-1499 | choose the "strongest validation-selected reversible baseline"; pick V1/V2/V3 |
| final | 5000-5499 (synthetic), 5000-5099 (real) | one run per frozen method on the fresh families and final synthetic grid |
Synthetic world seeds (reversal generator) use separate blocks offset by +100000 per block. No block is read for a purpose other than its row.

## 3. Common setting (unchanged from C6 unless a grid says otherwise)
T=2000, B=200, c_q=0.05, c_s=5, alpha=0.05, delay as in stream, net_cost = loss + c_q*labels + c_s*switches; report actual labels, loss/label/switch decomposition.

## 4. Primary comparisons and gates (fixed now)
Comparator = strongest reversible baseline chosen on validation seeds by net cost (candidates: DISCERN-literal, gated+periodic monitoring, fixed-floor, front-loaded+reserve, Model Picker adapter, Xu adapter). Report stop-at-verdict and Ungated as references.
- G1 matched label expenditure: new policy has higher reversal detection or lower excess loss.
- G2 matched detection: >=20% fewer labels at detection within 5 pp.
- G3 stable regimes: >=25% label saving vs Ungated.
- G4 persistent harmful detectable reversals: lower net cost than stop-at-verdict.
- G5 budget violations = 0 in every run; paired 95% CI (source-family clustered for real data) on net-cost difference excludes 0 on the registered cohort.
Adverse regimes are reported separately. Thresholds are not adjusted after reading results.

## 5. Statistics
Paired seeds; family-clustered bootstrap for real data (families, not streams, are clusters; <5 clusters -> descriptive only, stated). Multiplicity: 5 primary gates unadjusted, all else labelled secondary. 500 paired seeds per primary synthetic config subject to a pilot power check (pilot on dev block, effect SD, then fix n). Null validity: >=5000 paths per null config (A3 used >=20000 for P7s); re-run for every new acquisition policy.

## 6. Core synthetic design (N5), registered, not full factorial
Horizon 2000; onset {500,1000,1500}; duration {100,300,persistent}; disagreement rho {0.10,0.25,0.50}; post-reversal advantage {0.10,0.20,0.40}; B {100,200,400}; delay {5,24,100}; label price {0.05,0.10,0.25}; switch cost {1,5,20}. Core = center cell (onset 1000, persistent, rho .25, adv .20, B 200, delay 24, price .10, cost 5) plus one-factor-at-a-time sweeps. Seven regimes of 2B added as named scenarios.

## 7. Method change rules
Any new acquisition policy: acts on information available at the event; preserves pathwise hard budget; validity argument written (Thm 1) before the final run; ablations registered with it. Existing P7s (METHOD_SPEC.md) and scripts/.../b1_certified_switching.py stay frozen. Historical results, including EconomicStop and C6/C6b/G4 negatives, are never edited.

## 8. Decision rule (Phase 6, binding)
Adaptive policy beats strongest validation-selected fixed-rate baseline on G1/G2 and G5 on final data -> proceed to IJCAI with theory. Otherwise narrow the claim (7/10) or, if no operating regime where monitoring pays is reproducible on fresh data, stop and report.

## Amendment 1 (2026-12-19, written after N4 and before any validation-seed selection)
Scope of "strongest validation-selected reversible baseline": the CERTIFIED class only (DISCERN-literal, front_reserve configurations, gated deployment and gated_periodic, P7s variants). Model Picker, Online LLM Picker and Model Selector adapters carry no error control; they win net cost on the retained streams (N4: Pareto set) and lose most under wrong switching (C6b), so they are reported as uncertified references in every table, never as the selected comparator and never dropped. The gates in section 4 are unchanged.
