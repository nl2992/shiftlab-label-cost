"""P2-36: one results registry over the frozen final synthetic block (n8_final) with the diagnostic mechanism per regime."""
import json, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from p2_37_bounds import np_power  # noqa: E402

rows = [json.loads(l) for l in open(HERE.parents[2] / "docs/promising_directions/sota/runs/n8_final.jsonl")]
by = {}
for r in rows:
    by.setdefault((r["cell"], r["arm"]), []).append(r)
P1 = {"center": 0.4, "onset=500": 0.4, "adv=0.4": 0.3}
out = ["# Results registry (P2-36): frozen final synthetic block, 500 worlds per cell\n",
       "Metrics recorded by the harness: net cost, labels, switches, promotion, detection, detection delay (T-onset when undetected), unnecessary rollbacks, excess loss after onset, remaining budget at onset. NOT recorded (would need harness changes, listed for P2-39): pending labels at onset, certificate wealth at onset.\n",
       "| cell | arm | cost | labels | switches | promoted | detect (all) | detect (promoted) | delay | unnecessary rb | excess loss | budget left at onset | post-onset labels | NP ceiling at post-onset labels |", "|" + "---|" * 14]
diag = []
for cell in ["center", "onset=500", "adv=0.4"]:
    for arm in ["VE3", "fr80_q05", "P7s_native", "P3b_ungated", "P7s_stop", "discern_literal"]:
        R = by[(cell, arm)]; Pm = [r for r in R if r["promoted"]]
        m = lambda k, S=R: float(np.mean([float(r[k]) for r in S if r[k] is not None]))
        post = [r["labels"] - (200 - r["remaining_at_onset"]) for r in Pm]; n = float(np.mean(post)) if post else 0.0
        ceil = np_power(int(round(max(n, 1))), P1[cell])
        out.append("| %s | %s | %.1f | %.1f | %.2f | %.2f | %.2f | %.2f | %.0f | %.3f | %.1f | %.1f | %.1f | %.2f |" % (cell, arm, m("cost"), m("labels"), m("switches"), m("promoted"), m("detected"),
                   float(np.mean([r["detected"] for r in Pm])), m("detect_delay"), m("unnecessary_rollbacks"), m("excess_loss_after_onset"), m("remaining_at_onset"), n, ceil))
        if arm == "VE3":
            dp = float(np.mean([r["detected"] for r in Pm]))
            exh = float(np.mean([r["exhausted_before_onset"] for r in R]))
            if exh > 0.3: mech = "label shortage (budget exhausted before onset)"
            elif dp < 0.6 * ceil: mech = "detector/allocation inefficiency (detects %.0f%% of the %.0f%% onset-oracle ceiling at its own post-onset labels)" % (100 * dp / ceil, 100 * ceil)
            else: mech = "near ceiling at its label spend; remaining gap is label supply / uneconomic"
            diag.append("| %s | %s | %.2f of %.2f | %.2f |" % (cell, mech, dp, ceil, exh))
out += ["\n## Dominant mechanism for VE3 per synthetic regime (rule: exhaustion > 30% => label shortage; else detect/ceiling < 0.6 => detector or allocation; else near ceiling)\n", "| cell | mechanism | detect(promoted) of NP ceiling | P(exhausted before onset) |", "|---|---|---|---|"] + diag
out.append("""
Other regimes (from the registered runs, not re-computed here): stable and no-benefit worlds have no reversal; the mechanism there is promotion timing, VE3 equals the front reserve (cost +0.1) and trails DISCERN-literal by 19 in the stable world (conservative promotion: the CS with eps=0 and the reserve rule wait for evidence). Real spliced streams (N6B_RESULTS.md): VE3 detects 0.16 vs P7s native 0.38, P3b 0.51 at 79 vs 135/167 labels; mechanism label allocation/detector as in the synthetic strong cell (VE4 dev addresses it). Gas Sensor (D2): no reversal.
Honest caveat: NP ceilings assume a known onset and fixed n and use mean post-onset labels, so they are optimistic upper limits, and 'detect (promoted)' conditions on promotion.""")
(HERE.parents[2] / "docs/promising_directions/sota/RESULTS_REGISTRY.md").write_text("\n".join(out) + "\n")
print("\n".join(out[-12:]))
