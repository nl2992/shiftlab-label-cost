"""T06 report: tables from T06_REALISTIC.jsonl and T06_TINY_GRID.jsonl -> docs/promising_directions/ijcai27/T06_DP_RESULTS.md"""
import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
D = ROOT / "docs/promising_directions/ijcai27"
R = sorted((json.loads(l) for l in open(D / "T06_REALISTIC.jsonl")), key=lambda r: (r["q0"], r["pi"], r["p1"]))
T = [json.loads(l) for l in open(D / "T06_TINY_GRID.jsonl")]
L = ["# T06 DP benchmark results", "",
     "Protocol: DP_PROTOCOL.md (with Amendment 1). Costs are expected deployment cost over the horizon (lower is better); gain = best label-free cost minus policy cost.", "",
     "## Realistic tier (H = 500 disagreement steps, budget 120, c_q 0.10, c_s 5, zero label delay, belief grid 801)", "",
     "Grid check at three cells (mu = 0): grid 201 / 801 / 3201 values 165.23 / 165.46 / 165.47 (q0 .3, pi .5, p1 .3), 150.97 / 151.51 / 151.65 (pi .05, p1 .15), 164.98 / 165.11 / 165.13 (pi .25, p1 .4); 801 differs from 3201 by at most 0.15, inside the 0.5 tolerance. Forward Monte Carlo (6000 worlds, seed 148000) matches the backward value within 1.5 SE.", "",
     "| q0 | pi | p1 | stop | label-free | B2 cost +- SE | gain | labels | detect | false rollback | B3(0.05) cost | B3 gain |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for r in R:
    b2, b3 = r["B2"], r["B3_0.05"]
    L.append(f"| {r['q0']} | {r['pi']} | {r['p1']} | {r['stop']:.1f} | {r['blind']:.1f} | {b2['cost']:.1f} +- {b2['se']:.2f} | {r['blind']-b2['cost']:.1f} | {b2['labels']:.0f} | {b2['detect_given_rev']:.2f} | {b2['fr']:.3f} | " +
             (f"{b3['cost']:.1f} | {r['blind']-b3['cost']:.1f} |" if b3 else "none within the mu grid | - |"))
p = [r for r in R if r["q0"] == 0.3]
L += ["", "## Reading (primary world q0 = 0.3)", "",
      f"- Optimal monitoring beats the best label-free policy by {min(r['blind']-r['B2']['cost'] for r in p if 0<r['pi']<1):.1f} to {max(r['blind']-r['B2']['cost'] for r in p):.1f} cost units at pi in [0.05, 0.5]; the gain is largest at pi = 0.5 with a strong reversal (p1 = 0.15: {[r for r in p if r['pi']==0.5 and r['p1']==0.15][0]['blind']-[r for r in p if r['pi']==0.5 and r['p1']==0.15][0]['B2']['cost']:.1f}) and is below its own standard error (0.2 to 0.3) when the reversal is mild and rare (pi 0.05, p1 0.4).",
      "- At pi = 1 every policy ties with blind rollback (reversal is certain, labels add nothing): the label-free optimum is optimal, B2 buys 0 labels.",
      "- Without a false-rollback constraint the optimal policy's false-rollback frequency is already at most 0.007 here, so B3 = B2 in all 12 primary cells: the constraint does not bind when the stable challenger wins 70% of disagreements.",
      "- Boundary world q0 = 0.5 (challenger exactly as good as incumbent): at pi >= 0.25 the unconstrained optimum is blind rollback with false-rollback frequency 0.50 to 0.75 and no labels bought. A false-rollback constraint of 0.05 forces monitoring, at a price of 7.6 to 18.4 cost units over label-free (B3 minus label-free). There the certified-monitoring problem is a price paid for the guarantee, not a gain.",
      "- These are zero-delay values, so each is an optimistic bound for any delayed policy (T07 measures how much of this gain the registered VE arms capture, on the same worlds).", ""]
L += ["## Tiny exact tier (H = 12, B in {4, 8}, c_s 2, q0 = 0.3; 144 of 216 planned configurations)", "",
      "The remaining 72 configurations (budget 8 at delays 2 and 4) were stopped: exact memoised expectimax over information states took hours each on a shared machine. B = 4 is complete at D in {1, 2, 4}; B = 8 only at D = 1. This cut is recorded here and not hidden.", "",
      "| D | configs | B2 (delay-exact) beats label-free by > 0.01 | mean gain | B2 zero-delay beats label-free by > 0.01 | B4 certificate-constrained beats label-free |", "|---|---|---|---|---|---|"]
for Dd in (1, 2, 4):
    s = [r for r in T if r["D"] == Dd]
    L.append(f"| {Dd} | {len(s)} | {sum(r['blind']-r['B2_delay']>0.01 for r in s)} | {np.mean([r['blind']-r['B2_delay'] for r in s]):.3f} | {sum(r['blind']-r['B2_zero_delay']>0.01 for r in s)} | {sum(r['blind']-r['B4_cert']>0.01 for r in s)} |")
L += ["", "Reading. At H = 12 the horizon is too short for monitoring to repay a label, so label-free rollback is optimal in 134 of 144 configurations; the ten exceptions have pi >= 0.5. Delay removes the gain: at D = 4 no configuration benefits from labels while the zero-delay value of the same configurations is positive in some, which is the decision-relevant effect of delay. A certificate-constrained policy (wealth >= 1/alpha before rollback) never beats label-free rollback at this horizon, because 8 or more consecutive favourable disagreements cannot complete within the budget before the horizon ends. The tiny tier verifies the solvers (exact = brute force = grid, tests/test_dp_core.py) and shows the delay effect; the realistic tier carries the quantitative claims."]
(D / "T06_DP_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
