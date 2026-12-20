# Claim-evidence register (P2-46)

Every claim the paper may make, the evidence behind it, and the counterexamples that bound it. Numbers are copied from the committed result files named in each row. Dev = development worlds/streams, Val = validation, Final = fresh block run once after freezing. The earlier register of the original P7s paper is CLAIM_REGISTER_8OF10.md (macro reproduction); this one covers the new method and the negatives.

## A. Claims supported

| # | Claim | Result / theorem | Comparator | Assumptions | Effect and interval (file) | Reproducibility artifact |
|---|---|---|---|---|---|---|
| A1 | The e-process rollback has type-I error at most alpha per segment for ANY predictable label-acquisition rule | Thm 1 (THEORY_IJCAI.md) | none (proof) | outcomes of queried disagreements are conditionally mean-nonnegative under the incumbent-is-not-worse null; propensities predictable; bet predictable | N15: 0 promotions in 5,000 exactly-null worlds (95% upper bound 0.07%); 0 false rollbacks in 5,000 stable worlds, 0 budget violations (sota/N15_NULL_RESULTS.md) | scripts/promising_directions/sota/n5_run.py (null cells), tests test_reversal_adaptive.py |
| A2 | Any valid detector needs at least kl(1-beta, alpha)/KL labels; the 8-label figure is a bet-cap artefact | Thm 4 (THEORY_IJCAI.md; sota/p2_37_bounds.py) | none | Bernoulli disagreement outcomes, alternative p1 known for the bound | 94.7 / 23.2 / 9.9 / 5.2 labels at p1 = 0.4 / 0.3 / 0.2 / 0.1 (alpha 0.05, power 0.8) | p2_37_bounds.py, test_reversal_adaptive.py |
| A3 | VE3 (evidence-ramped acquisition + e-process) lowers net cost against the front-reserve baseline at strong reversals without false rollbacks | Empirical, Final | fr80_q05 | synthetic worlds, T=2000, B=200 | mean3 -1.48 [-2.14,-0.82]; adv=0.4 -6.1, detection 0.36 vs 0 (sota/N8_FINAL.md) | n5_run.py; runs/n8_final.jsonl |
| A4 | VE4 (detection-oriented operating point) raises detection at a modest label cost | Empirical, Val + real confirm | VE3, native, P3b | as A3 | synthetic val: -1.39 [-2.39,-0.38] vs VE3, detection 0.63 vs 0.41; real confirm: 315.6 spliced vs VE3 324.6 (sota/N9_SYNTH_VAL.md, N9_CONFIRM.md) | n9_dev_run.py; runs/n9_confirm.jsonl.gz |
| A5 | VE5b (change-onset-aware acquisition) is cheapest at persistent, strong, not-late reversals | Empirical, Final | VE3, VE4, front reserve, native, ungated, stop, DISCERN-literal | frozen constants (floor 0.05, p1_ref 0.30, ramp 3 to 30, gate 150, reserve 80) | fresh block 112000-112499: mean3 275.3 vs VE3 282.4 [-7.09 CI -8.32,-5.87], VE4 -7.38, DISCERN-literal -11.23; adv=0.4 258.5 vs 276.8 (VE4) (sota/P2_40_FINAL.md). Second fresh block 113000-113499 (P2_47_FINAL.md): mean3 -7.60 [-8.77,-6.44] vs VE3, -7.43 [-8.63,-6.24] vs VE4, -8.92 vs front reserve; adv=0.4 detection 0.78 vs 0.72 | n38_run.py, n5_run.py; runs/n40b_final*.jsonl.gz, runs/n47_final*.jsonl.gz |
| A6 | A real-stream check agrees | Empirical, new seeds | VE4, native, ungated | spliced full column swap on 19 real streams, odd episodes | spliced 300.9 vs VE4 316.0, native 314.2, ungated 310.8; family-clustered diffs negative vs all (e.g. vs VE4 -15.11 [-64.68,-3.80]) (sota/P2_40_REAL.md); held-out LOFO result repeats it (P2_45_RESULTS.md); final real block seeds 7000-7099 (same episodes, new seeds): spliced 300.8 vs VE4 316.1, native 314.4, ungated 311.0; vs VE4 -15.26 [-64.32,-4.06]; control false rollbacks 0.012 per episode (sota/P2_47_FINAL.md) | n40_real_run.py; runs/n40_real.jsonl.gz |
| A7 | The preferred policy depends on reversal probability, strength, horizon, budget, delay and price in a mapped, replicated way | Empirical map, dev + Val | all seven policies | one-factor sweeps, synthetic | 128/144 cells identical dev vs validation; VE4 beats DISCERN-literal from pi* about 0.50 at the central point (sota/P2_42_RESULTS.md, P2_42_VAL_RESULTS.md) | n42_run.py; runs/n42_*.jsonl.gz |
| A8 | The gap to the onset oracle is mostly acquisition timing, not detector statistics | Diagnostic, dev | oracles with same budget | dev worlds | onset oracle detects 0.89 vs VE3 0.45; acquisition share 0.95 at adv=0.4 (sota/P2_38_RESULTS.md) | n38_run.py; runs/n38_dev.jsonl |
| A9 | VE5b constants are not overfit within the tested grid | Empirical, held-out families | frozen VE5b | 7 families, 5 of them single streams | LOFO minus frozen -0.21 [-1.39,+0.75] spliced (sota/P2_45_RESULTS.md) | n45_run.py |

## B. Negatives and boundaries the paper must state

| # | Negative | Evidence (file) |
|---|---|---|
| B1 | The original P7s does not beat DISCERN-literal on the 20 real streams under matched settings; stop-at-verdict P7s is +5.7 [1.9,14.4] vs DISCERN-literal at equal labels | sota/C6_ANALYSIS.md, N2-N4 analyses |
| B2 | Constant pacing (V1/V2) wastes labels: stable-world saving 5.6% < 25%, detection 0.27-0.28 vs 0.68 native | sota/N7_VALIDATION.md |
| B3 | A 20% label saving at matched detection is NOT demonstrated; the matched-detection frontier point is missing | sota/N14_MATCHED.md |
| B4 | VE5b is not competitive for late, repeated or recovering reversals (late +1.6 vs VE3; repeated +5.4; recovery +21.6 with 0.033 false rollbacks per world); DISCERN-literal is preferred there; criterion met in 3 of 6 scenarios; reproduced on fresh worlds 113000-113299 (late +1.63, repeated +6.05, recovery +24.64) | sota/P2_43_RESULTS.md, P2_47_FINAL.md |
| B5 | With a fixed budget VE5b exhausts labels before the reversal at long horizons (70% of promoted worlds at T=10000, B=200; detection 0.00); it needs a horizon-scaled budget; VE4 is more robust | sota/P2_44_RESULTS.md |
| B6 | In stable or no-reversal worlds DISCERN-literal is cheaper (stable world +24.3 for VE5b vs DISCERN-literal; Gas Sensor: VE3 = front reserve, DISCERN-literal 1.06 cheaper) | sota/P2_43_RESULTS.md, confirmation/D2_GAS_RESULTS.md |
| B7 | VE5b on real controls produces 0.012-0.015 false rollbacks per episode (not 0): Thm 1's i.i.d.-type assumption is only approximately met on real streams | sota/P2_40_REAL.md, P2_45_RESULTS.md |
| B8 | Fresh independent real data is thin: Gas Sensor has no reversal; NYC TLC was dropped by the pre-stated validity criterion (disagreement 0.86% < 2%); Insects (one sensor family, ten files, natural drift) shows no distinguishable difference between policies (all within 0.4%; 12 of 151 episodes show a natural reversal) and VE5b is not preferred there; Wild-Time was not pursued (text data needing a new model pipeline and a download of unknown size) | confirmation/D2_GAS_RESULTS.md, D2_TLC_PROTOCOL.md, D2_INSECTS_RESULTS.md, D_DOWNLOAD_MANIFEST.json |
| B9 | The real-stream reversals are synthetic splices (full column swap); reversal prevalence in real deployments is not estimated | sota/N6B_RESULTS.md |
| B10 | VE5b was chosen after VE5 missed its dev targets (two iterations); the validation gate was relaxed by 0.9 labels, openly; the final block used fresh seeds | sota/P2_40_PREREGISTRATION.md addenda, P2_40_VALIDATION_AND_FREEZE.md |

## C. Proposed main narrative (P7s history demoted to an appendix)
1. Problem: after a challenger is promoted on a certified paired-label test, should one keep buying labels to guard against a later reversal, and how many? Net cost = loss + label price + switch cost, with a hard label budget.
2. What is provable: validity of e-process rollback under any predictable acquisition (A1) and a label lower bound for any valid detector (A2); the economics are stylised (Thm 3).
3. Method: evidence-ramped (VE3/VE4) and change-onset-aware (VE5b) acquisition, validity unchanged by construction.
4. Evidence: synthetic final blocks (A3, A5), real spliced streams (A4, A6, A9), a regime map saying when monitoring pays (A7), an oracle diagnosis (A8).
5. Limits: B1-B10, stated in the main text, not the appendix.
6. Appendix: the P7s settled-decision history (C6 result, N2-N4 baselines), reproduction macros (CLAIM_REGISTER_8OF10.md).
The abstract may claim A1, A2, A5 (conditions: persistent, not-late reversals; budget scaled with the horizon), A7, and must not claim any superiority over DISCERN-literal or a label saving at matched detection.
