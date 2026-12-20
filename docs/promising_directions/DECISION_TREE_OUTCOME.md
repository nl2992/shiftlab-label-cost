# Decision-tree outcome (N16): phase-by-phase, evidence on disk as of 2026-12-19

Gates are development targets; this record states what each phase shows and which claims follow.

| Phase | Question | Evidence | Outcome |
|---|---|---|---|
| 0 Freeze/reproduce | Are earlier results reproducible? | F2 clean rerun (20/20 streams, 307 episodes identical); FREEZE_8OF10.json; protocol IJCAI_PROTOCOL.md + Amendment 1 (certified comparator class) | Done |
| 1 Baselines | Is P7s competitive with strong reversible baselines? | N2-N4: stop-at-verdict P7s +5.7 [1.9,14.4] vs DISCERN-literal at equal labels; front reserve beats native P7s by ~6.7; Pareto set = uncertified Model-Picker adapter and never-switch; C6 gate vs DISCERN-literal not met | P7s as published is NOT the contribution; the reference to beat is a certified front-reserve policy (fr80_q05) |
| 2 Reversal value | Does post-promotion monitoring ever pay? | N5 (500-world blocks): pays only for strong early reversals (adv=0.4: -16 vs stop); pi* 0.27-0.46; N6b real splice: P7s native/ungated beat stop and front reserve by detecting 38-51% | Yes, conditionally; monitoring has value mainly for strong reversals |
| 3 New method | Can acquisition be made budget-aware without wasting labels? | N7 V1/V2 negative (labels wasted: stable 189); N8 VE3 validated and replicated on a fresh block: mean3 -1.48 [-2.14,-0.82] vs fr80_q05, stable labels 98.6, 0/5000 false promotions and rollbacks; N9 VE4 (=VE3b): validation mean3 -1.39 [-2.39,-0.38] vs VE3, detection 0.63 vs 0.41; real splice 315.6 vs VE3 324.6, within 1.3 of P7s native at 89 vs 126 labels | Method contributions: VE3 (conservative operating point), VE4 (detection-oriented operating point); both certified and dominated only by high-label policies in detection |
| 4 Theory | Validity, observability, economics | THEORY_IJCAI.md: Thm 1 (valid for any predictable acquisition, e-process rollback; machine-checked null); Thm 2 (k*=8 is a bet-cap artefact); Thm 4 (Wald/data-processing label lower bound E1[N] KL >= kl(1-beta,alpha); NP ceiling); Thm 3 stylised | Validity and a general label lower bound proved; Thm 2/3 full forms (delay, finite budget, economics) still partly open; Thm 1 delayed-feedback extension open |
| 5 Validation | Matched-label/detection gates, fresh data, null checks | N14: 20% saving at matched detection NOT demonstrated; fresh families: Gas Sensor (no reversal; VE3=fr80), NYC TLC dropped by pre-stated criterion, Insects/Wild-Time not obtained (sizes unknown, per-file authorisation required); N15 null 0/5000; real splice (N6b/N9) | Mixed: validity strong; independent real-family evidence thin (1 usable family + 20 existing streams spliced) |
| P2 diagnosis | Why is VE3 not at the oracle frontier? | P2-37 lower bound; P2-38/39: onset oracle detects 0.89 vs VE3 0.45 (cost -46 at adv=0.4); acquisition timing share 0.95 / 0.53 / 0.59; detector share small; delay -2.6..-5.8; reserve trades promotion vs monitoring; no staleness | Remaining headroom is in WHEN labels are bought after promotion; P2-40 activated, P2-41 skipped |

## Which tree branch applies
- Not the superiority branch: no certified policy dominates in cost and detection; high-label policies (P7s native, ungated) detect more and win under strong early reversals, and DISCERN-literal is cheaper where nothing reverses (stable world +19 vs VE3, Gas -1).
- The defensible branch is **a characterised operating-point method plus theory**: a family of valid monitoring policies (VE3/VE4) that dominate the certified cheap baselines on reversal cells and real spliced streams at about half the labels of the high-detection policies, a general lower bound separating algorithmic from statistical difficulty, an oracle-gap diagnosis that shows where improvement is possible, and honest negatives (P7s vs DISCERN-literal, V1/V2, TLC).

## Claims that can be made now (each with its evidence file)
1. Rollback validity under any predictable acquisition (THEORY_IJCAI.md Thm 1; N15_NULL_RESULTS.md).
2. Any valid detector needs at least kl(1-beta,alpha)/KL labels; the 8-label figure is an artefact of the bet cap (Thm 4).
3. VE3 reduces net cost relative to the best cheap certified baseline at strong reversals without false rollbacks (N8_VALIDATION.md, N8_FINAL.md); VE4 raises detection at a modest label cost (N9_*).
4. On 20 real streams with a spliced reversal, VE4/VE3 beat the front reserve and stop-at-verdict and are close to P7s native at fewer labels (N6B_RESULTS.md, N9_CONFIRM.md). The splice is synthetic in its reversal.
5. VE3 reaches about half of the onset-oracle detection at its label spend; most of the remaining gap is acquisition timing (P2_38_RESULTS.md; dev worlds).

## Claims that cannot be made
- Superiority over DISCERN-literal or an uncertified selector on real streams; 20% label saving at matched detection; any real-world reversal prevalence; generalisation across independent real families beyond Gas Sensor; optimality; final-block validation of VE4.

## Next decisions (as queued)
P2-42 regime map, P2-40 acquisition timing (activated), P2-43/44/45 robustness/scaling/leave-one-family-out, P2-46 claim-evidence register, P2-47 fresh final block and freeze.

## Addendum (2026-12-20, after P2-40 to P2-47)
The branch is unchanged: an operating-point method family with theory. VE5b (frozen, evaluated on two fresh synthetic blocks and two real-stream checks) lowers mean reversal-cell cost by about 7 against VE3 and VE4 and is the cheapest of six policies on spliced real streams (300.8 against 316.1 for VE4). The theory now covers valid rollback under any predictable acquisition and constant feedback delay (Thm 1, 1'), a detection ceiling with finite budget and delay (Thm 2'), a label lower bound for any valid detector (Thm 4) and a regime bound (Thm 3'). The regime map (89% of cells replicated) and the oracle diagnosis (acquisition timing carries the gap) locate where the method works. Boundaries stated in the paper: late, repeated and recovering reversals; fixed budgets at long horizons; stable worlds, where DISCERN-literal is cheaper; no label saving at matched detection (N14); thin independent real data. The claim list is CLAIM_EVIDENCE_REGISTER.md; the final-block report is sota/P2_47_FINAL.md.

