# C6 / C3 / C7: P7s against published comparators on the 20 retained datasets

Pre-registered in `C6_PREREGISTRATION.md` (committed before the run). Run `runs/c6.jsonl` (307 episodes, 100 paired seeds, 10 policies), provenance `runs/c6_provenance.json`, analysis `compare_net_cost.py`, results `C6_RESULTS.json`. No validation problems (budget feasibility, no-future-access) in any run. Net cost = loss + 0.05 x labels + 5 x switches; negative differences mean P7s is cheaper. Intervals resample families (7), datasets, episodes; equal dataset weight.

## Result: the gate is not met
| comparator | P7s minus comparator [95% interval] | datasets P7s wins / loses (of 20) | families won | status |
|---|---|---|---|---|
| **discern_literal** (primary) | **+7.2 [+3.2, +17.0]** | 0 / 7 | 0 | **P7s worse** |
| **gated_deployment** (primary) | **−36.0 [−107.7, −15.1]** | 8 / 1 | 5 | P7s better |
| xu_acquisition_only | −3.1 [−9.8, −0.9] (Holm p = 0.004) | 7 / 0 | 5 | P7s slightly better; component only |
| SMCS + retain incumbent | +3.4 [−3.0, +9.1] (Holm 0.27) | 0 / 6 | 0 | not distinguishable |
| model_picker_adapter | +19.7 [+11.9, +37.6] (Holm < 0.001) | 0 / 13 | 0 | P7s worse |
| online_llm_picker | +18.1 [+10.0, +38.5] | 0 / 11 | 0 | P7s worse |
| model_selector_adapter | +16.0 [+8.3, +33.7] | 0 / 11 | 0 | P7s worse |
| discern_style (paced, diagnostic) | −88.1 [−226.4, −53.5] | 16 / 0 | 6 | handicapped DISCERN; not citable |
| never-switch control | −125.2 [−400.5, −58.1] | 13 / 1 | 6 | P7s far better than doing nothing |

Strongest primary comparator by mean cost: **DISCERN as printed** (282.0 against P7s 289.4, with 78.6 labels against 106.9). Aggregate interval is above zero, P7s wins on 0 datasets and 0 families, so the pre-registered rule (P7s beats the strongest primary on at least 5 datasets across at least 3 families, aggregate interval below zero) fails by a clear margin. The result holds in both halves (development +7.9 [+2.9, +19.4]; confirmation +6.0 [−0.06, +16.6]).

## Mean cost, labels, switches (20 datasets, 307 episodes)
Model Picker adapter 268.5 (42 labels, 2.19 switches); Online LLM Picker 270.4; Model Selector 272.3; **DISCERN literal 282.0 (79, 0.68)**; SMCS 284.1; **P7s 289.4 (107, 0.71)**; Xu 292.1; gated deployment 320.5; DISCERN paced 367.1; never switch 392.1.

## C3 (Gated Deployment against P7s, separate table)
P7s is cheaper than gated deployment by 36.0 [15.1, 107.7] and wins 8 datasets in 5 families (metro −156, `elec_MT_010` −123, bike −119, `openml_ldpa` −58, `elec_MT_009` −55), loses significantly on `rialto` only (+3.85). This is a real win, but gated deployment is not the strongest comparator, and the earlier EconomicStop-versus-gated stop result (`SOTA_COMPLETION_GATE.json`) concerned a different policy and is left untouched.

## What the result does and does not say
1. **P7s is not cost-dominant.** DISCERN as printed is cheaper by 7 units with fewer labels, and three uncertified selectors are cheaper by 16 to 20 units. The 'stop buying once settled' idea is DISCERN's; P7s's pacing adds weight variance without paying for itself when the 200-label budget is rarely binding.
2. **The benchmark favours eager switching.** The 20 streams were screened for headroom: never switching costs 392, the best policy 268. Heuristics that switch fast on a small label sample (Model Picker adapter: 2.2 switches, 42 labels) profit when the challenger is nearly always better, and they carry no false-switch guarantee. This set does not contain streams where switching is wrong, so it cannot show what a certificate protects against.
3. **Not a null result for the paper, but a change of claim.** The defensible statement is: P7s is a certified switching rule (Ville per segment; global A1 variant) that beats every other certified rule except DISCERN-literal (which is cheaper here), and beats a no-switch policy by 32% of cost; it does not beat uncertified selectors on net cost on a headroom-screened benchmark. The harm side is untested: see open item.

## Open items
- **C6b (harm control, added to the checklist):** replay the same 307 episodes with incumbent and challenger roles swapped (switching is then wrong), pre-registered before running, to measure what each rule loses when switching is harmful. Without it, uncertified selectors cannot be fairly compared with certified ones.
- C6 fresh-data confirmation (Workstream D) is still required by the gate and has not been run.
- Datasets with 1 to 2 episodes (`spam`, `air_quality_co`) have no or degenerate intervals.
- DISCERN is adapted from the printed algorithm (U2 author code not fetched); the epsilon/Tier-0 variants were not run.
