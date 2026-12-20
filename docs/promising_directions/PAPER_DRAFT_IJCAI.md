# IJCAI paper: working draft of claims, abstract and anonymisation checklist (N17; living document)

## Working title
Label acquisition after a settled decision: when is it worth continuing to pay for labels?

## Abstract draft (claims limited to evidence on disk; update after N6b)
Systems that promote a challenger model after a statistical certificate often stop paying for labels at the verdict. We study whether keeping a budgeted monitoring reserve is worth its cost. We give (i) a rollback test that is valid for any predictable acquisition policy (Theorem 1), (ii) a hard observability limit: with a bet cap of 1/2 and alpha = 0.05, any rollback needs at least 8 queried negative disagreements, so floor-rate monitoring cannot detect moderate reversals (Theorem 2), and (iii) a stylised break-even for the value of monitoring (Theorem 3). We introduce VE3, a front-loaded reserve with evidence-ramped post-promotion acquisition. In pre-registered synthetic reversal worlds VE3 is cheaper than the strongest cheap certified baseline (front reserve with a low floor) by 1.5 net-cost units [0.8, 2.1] over reversal cells (a 6.1-unit gain at strong reversals with 36% detection versus 0%), with no false promotions or rollbacks in 5000 null worlds each. It does not match the detection of a high-label policy (72-76%) and does not beat DISCERN-literal in settings with no reversal. On one fresh real drift family (Gas Sensor) there is no reversal and VE3 equals the front reserve.
On the 20 real streams with a reversal spliced in at a pre-registered onset, VE3 is cheaper than the front reserve (-12.9 [-53.6, -2.5], 17 of 20 datasets) and detects 16% of reversals, but P7s native and ungated monitoring are cheaper (+17.1, +23.7) because they detect 38% and 51%.

## Contributions that can be claimed now
1. Taxonomy and comparison: certified vs uncertified comparators (Protocol Amendment 1), cost decomposition, Pareto (N2-N4).
2. Theory: Thm 1 validity (proof, tests), Thm 2 observability (proof), Thm 3 economic value (stylised).
3. Method VE3 with ablation-style evidence in dev only (N7 V1/V2 negative result retained: constant pacing wastes labels; N8 ramp fixes it).
4. Honest negatives: P7s as originally published does not beat DISCERN-literal on the 20-stream benchmark (C6); monitoring pays only for strong early reversals (reversal study, N5); fresh-data families that fail screening (Airlines, NYC TLC) reported.

## Not claimable now
- Superiority over DISCERN-literal on real streams; 20% label saving at matched detection (N14); real-world prevalence of reversals; optimality.

## Anonymisation checklist (IJCAI double blind; tick before submission)
- [ ] Sibling papers by the same author cited in third person only (DIFFERENTIATION_HARM_RBDP.md note).
- [ ] No repository URL, author name, institution, user path (/Users/nigelli/...) or e-mail in the manuscript, supplementary code, figures, PDF metadata.
- [ ] Supplementary code zip scrubbed (git author, absolute paths in scripts such as scripts/promising_directions/confirmation/d2_gas_build.py RAW path).
- [ ] Acknowledgements and funding removed; dataset citations kept.
- [ ] Deadlines: abstract Jan 4, paper Jan 11, 2027 (AoE).
- [ ] U4 declarations (user-owned): submission, reproducibility checklist, AI-use statement.

## Update (VE4, selected on real dev data)
VE4 (VE3 with theta_hi 0.30 and n0_r 4) is a detection-oriented operating point: on held-out real spliced episodes it costs 315.6 vs VE3 324.6 and is within 1.3 of P7s native at 89 vs 126 labels (N9_CONFIRM.md); on the synthetic validation block it detects 63% at the strong cell versus 41% for VE3 with 140 vs 121 labels and gives mean reversal-cell cost -1.39 [-2.39, -0.38] vs VE3 (N9_SYNTH_VAL.md). It was chosen using real dev episodes, so it needs a fresh final block before any claim; false rollbacks stay at 0 in 500 stable worlds.
