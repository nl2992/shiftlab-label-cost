# N5 validation block (synthetic worlds 101000-101499 for 5 primary cells, 101000-101099 for 16 others; 7 arms)

Numbers: N5_VAL_PRIMARY_RESULTS.json, N5_VAL_OTHER_RESULTS.json (n5_analysis.py, ref P7s_stop), raw runs in runs/n5_val_*.jsonl. Validation block: used here to select the comparator (Amendment 1) and to score gates DESCRIPTIVELY; no final-block data read. Synthetic worlds; no real-data claim. Paired CIs are normal-approximation over 500 paired worlds.

## Comparator selection (certified, reversible class; mean net cost over the 5 primary cells)
fr80_q05 262.19 < fr40_q05 262.88 < P7s_fix05 267.56 < P7s_native 268.46 < P3b ungated 269.35. DISCERN-literal 262.07 and P7s_stop 267.13 are irreversible references. **Selected strongest validation comparator: fr80_q05** (front-loaded, reserve 80, monitor 0.05), with a caveat: its detection probability is 0.00 in every cell, so its advantage is promotion timing and label thrift, not reversal detection.

## Where monitoring pays (gate G4: monitoring policy cheaper than stop-at-verdict, paired CI)
| cell | P3b ungated - stop | P7s native - stop | fix05 - stop | fr80 - stop |
|---|---|---|---|---|
| adv=0.4 (strong, onset 1000) | -16.16 [-20.03,-12.30] | -10.62 [-14.20,-7.03] | -0.07 [-3.3,+3.2] | -13.91 [-16.92,-10.91] |
| center (adv 0.2, onset 1000) | +11.08 [+8.21,+13.94] | +8.50 [+5.79,+11.21] | +1.23 | -13.10 [-15.2,-11.0] |
| onset=500 (adv 0.2) | +2.06 [-1.33,+5.44] | +4.87 [+1.50,+8.24] | -0.85 | +13.13 [+10.3,+16.0] |
Detection probability (reversal rolled back): adv=0.4: P3b 0.73, native 0.68, fix05 0.04, stop/fr/discern 0.00; center: P3b 0.20, native 0.14, others <=0.01; onset=500: P3b 0.22, native 0.16.
- Gate G4 MET only in the strong-reversal cell, and only by the arms that actually detect (P3b, P7s native). At the registered center and at onset=500, continued monitoring does NOT beat stopping (native +8.5, +4.9; CIs exclude 0 on the wrong side). fr80's negative values at center/adv=0.4 come with 0.00 detection, i.e. promotion timing, not monitoring; at onset=500 fr80 is worse than stop by +13.1 because it promotes too eagerly into the early reversal.
- Break-even reversal probability for native P7s against stop, between the stable world (d0 = +3.95) and the strong-reversal world (d1 = -10.62): pi* = d0/(d0 - d1) = 0.27; for ungated P3b: d0 = +14.0, d1 = -16.16, pi* = 0.46. Single validation block, no interval, defined only for the strong cell; no general pi* is claimed. Center: undefined (d1 > 0).
- Detection is the bottleneck: in 21 cells only the ungated policy and native P7s ever exceed 0.2, and they pay ~180-200 labels for it. Cheap monitoring (fix05, fr at q=0.05) detects ~0 to 0.04. This is the problem N6-N9 must address (stale cumulative evidence, monitoring rate, budget).

## Other gates (descriptive)
- G3 stable label saving vs Ungated (P3b 199.8 labels): P7s native 41%, fr80 52%, fr40 48%, stop 70%, DISCERN-literal 58%: all >= 25% (met).
- No-benefit world (challenger never better): fr80 spends 119 labels vs 198 for the P7s variants and P3b (no promotion occurs, so P7s spends the whole budget): fr80 is 40% cheaper in labels there and about 8 net-cost units cheaper than P7s native (-8.00 [-8.18,-7.82]).
- Budget violations: 0 (asserted in every run).
- Robustness sweeps (100 worlds): ordering of stop vs native does not flip across delay, price, switch cost, budget or rho in the non-reversal-dominated cells; stop is cheaper than native in 15 of 16 sweep cells (monitoring labels are cost), with detection near 0 except budget=400 (native 0.22, ungated 0.45), rho=0.5 (0.14/0.21).

## Verdict for the Phase 2 tree
Monitoring outperforms stopping in a defined but narrow regime (strong, persistent, early-enough reversals; adv=0.4 here), with an indicative break-even reversal probability 0.27 for P7s native; not at the registered center. Per the tree: quantify pi*, proceed to Phase 3, and diagnose why cheap monitoring does not detect (insufficient evidence accumulation / rate / stale evidence) before building V1-V3: next is N6.
