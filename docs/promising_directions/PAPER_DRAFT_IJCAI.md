# IJCAI paper: working draft of claims, abstract and anonymisation checklist (N17; living document; rewritten after Phase II)

## Working title
Paying for labels after a settled decision: valid rollback monitoring, its limits, and when it pays

## Abstract draft (numbers from docs/promising_directions/CLAIM_EVIDENCE_REGISTER.md; update the real-data lines after P2_47_FINAL.md)
Systems that promote a challenger model after a statistical certificate often stop paying for labels at the verdict. We ask whether a budgeted monitoring reserve that can roll the promotion back is worth its cost. We show that an e-process rollback test is valid at level alpha per segment for any predictable label-acquisition rule, including under constant feedback delay (Theorems 1 and 1'), and that any valid detector needs at least kl(1-beta, alpha)/KL labels, so the commonly cited "eight labels" is an artefact of the bet cap (Theorem 4); a finite-budget, delay-aware ceiling on detection explains when monitoring cannot work (Theorem 2'). We propose evidence-ramped (VE3, VE4) and change-onset-aware (VE5b) acquisition policies. On fresh synthetic reversal worlds VE5b lowers mean net cost over three reversal cells by 7.1 [5.9, 8.3] against VE3 and 11.2 against DISCERN-literal, detecting 79% of promoted strong reversals at 160 labels, where P7s native needs 191 labels for 73%; on 19 real streams with a spliced reversal it is cheapest of six policies (300.9 against 316.0 for VE4). A regime map shows that monitoring pays only for strong, early or mid-horizon, persistent reversals with an adequate budget, short delay and cheap labels. We also report where it does not: late, repeated and recovering reversals, fixed budgets at long horizons, and stable worlds where DISCERN-literal is cheaper.

## Contributions that can be claimed now
1. Theory: acquisition-invariant validity (Thm 1, 1'), observability ceilings (Thm 2'), label lower bound for any valid detector (Thm 4), a regime bound (Thm 3').
2. Methods: VE3 (conservative), VE4 (detection-oriented) and VE5b (change-onset-aware), the last frozen before a fresh final block.
3. Evidence: fresh synthetic final blocks (N8, P2-40, P2-47), real spliced streams (N9, P2-40, P2-45), a replicated regime map (P2-42, 89% of cells agree), an oracle diagnosis (P2-38/39), null checks (0 of 5,000 false promotions and rollbacks).
4. Negatives stated in the main text: P7s as published does not beat DISCERN-literal (C6); late, repeated, recovering reversals; fixed-budget exhaustion; no label saving at matched detection (N14); thin fresh real data (Gas Sensor has no reversal, NYC TLC dropped by criterion, Insects/Wild-Time not obtained).

## Not claimable
- Superiority over DISCERN-literal on real streams or in stable worlds; a 20% label saving at matched detection; the prevalence of reversals in deployments; optimality of any policy; generalisation beyond the synthetic worlds and the spliced real streams; that real-data false-rollback rates are zero (0.012-0.015 per control episode).

## Section plan
1 Introduction; 2 Setting and cost model; 3 Valid rollback (Thm 1, 1'); 4 What monitoring can and cannot buy (Thm 2', 4, 3'); 5 Policies VE3/VE4/VE5b; 6 Experiments (synthetic finals, real splices, regime map, robustness, scaling, leave-one-family-out); 7 Limits; Appendix: P7s settled-decision history and the C6 benchmark.

## Anonymisation checklist (IJCAI double blind; tick before submission)
- [ ] Sibling papers by the same author cited in third person only (DIFFERENTIATION_HARM_RBDP.md note).
- [ ] No repository URL, author name, institution, user path (/Users/nigelli/...) or e-mail in the manuscript, supplementary code, figures, PDF metadata.
- [x] Absolute data paths removed from the two data-build scripts (env var CONFIRM_RAW_ROOT); see SUBMISSION_AUDIT.md for the remaining occurrences (logs, loop notes) and for the git-author caveat: export with `git archive`, not the branch history.
- [ ] Supplementary zip excludes docs/promising_directions/LOOP_8OF10.md, reversal/runs/*.log, confirmation/D_DOWNLOAD_MANIFEST.json (contain home paths).
- [ ] Acknowledgements and funding removed; dataset citations kept.
- [ ] Deadlines: abstract Jan 4, paper Jan 11, 2027 (AoE).
- [ ] U4 declarations (user-owned): submission, reproducibility checklist, AI-use statement.

## Update (VE4, selected on real dev data)
VE4 (VE3 with theta_hi 0.30 and n0_r 4) is a detection-oriented operating point: on held-out real spliced episodes it costs 315.6 vs VE3 324.6 and is within 1.3 of P7s native at 89 vs 126 labels (N9_CONFIRM.md); on the synthetic validation block it detects 63% at the strong cell versus 41% for VE3 with 140 vs 121 labels and gives mean reversal-cell cost -1.39 [-2.39, -0.38] vs VE3 (N9_SYNTH_VAL.md). It was chosen using real dev episodes, so it needs a fresh final block before any claim; false rollbacks stay at 0 in 500 stable worlds.
