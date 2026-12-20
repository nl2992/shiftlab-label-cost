"""P2-43 analysis: python n43_analysis.py > P2_43_RESULTS.md"""
import json
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[3] / "docs/promising_directions/sota/runs"
ARMS = ["VE5b", "VE3", "VE4", "fr80_q05", "P7s_native", "P3b_ungated", "P7s_stop", "discern_literal"]
SC = ["S0", "S1", "S2", "S3", "S4", "S5", "S6"]
NAME = {"S0": "stable", "S1": "uniform onset", "S2": "early onset", "S3": "late onset", "S4": "repeated", "S5": "gradual", "S6": "recovery"}
PIS = [0.1, 0.25, 0.5, 0.75, 0.9]
def load(f):
    d = {}
    for l in open(R / f):
        r = json.loads(l); d[(r["scen"], r["arm"], r["seed"])] = r
    return d
def cost(d, sc, a, seeds): return np.array([d[(sc, a, s)]["cost"] for s in seeds])
def ci(x):
    se = x.std(ddof=1) / np.sqrt(len(x)); return "%+.2f [%+.2f,%+.2f]" % (x.mean(), x.mean() - 1.96 * se, x.mean() + 1.96 * se)
sym = {"VE5b": "5", "VE3": "3", "VE4": "4", "fr80_q05": "f", "P7s_native": "n", "P3b_ungated": "u", "P7s_stop": "s", "discern_literal": "d"}
viol = {}
print("# P2-43 robustness to unknown reversal distributions (prereg P2_43_PREREGISTRATION.md; no retuning)\n")
for blk, f, s0, n in (("dev", "n43_dev.jsonl", 100000, 100), ("validation", "n43_val.jsonl", 101000, 300)):
    d = load(f); seeds = range(s0, s0 + n)
    print("## %s worlds (%d per scenario)\n" % (blk, n))
    print("| scenario | arm | cost | labels | det (promoted) | false rb/world | rank of cost |\n|---|---|---|---|---|---|---|")
    for sc in SC:
        means = {a: cost(d, sc, a, seeds).mean() for a in ARMS}; rank = {a: i + 1 for i, a in enumerate(sorted(ARMS, key=means.get))}
        for a in ARMS:
            P = [d[(sc, a, s)] for s in seeds if d[(sc, a, s)]["promoted"]]
            dp = np.mean([r["detected"] for r in P]) if P and sc != "S0" else float("nan")
            print("| %s | %s | %.1f | %.1f | %.2f | %.3f | %d |" % (NAME[sc], a, means[a], np.mean([d[(sc, a, s)]["labels"] for s in seeds]), dp, np.mean([d[(sc, a, s)]["unnecessary_rollbacks"] for s in seeds]), rank[a]))
    print("\nPaired VE5b minus reference (negative = VE5b cheaper), 95%% interval:\n\n| scenario | " + " | ".join(a for a in ARMS[1:]) + " |\n|---|" + "---|" * 7)
    for sc in SC:
        print("| %s | " % NAME[sc] + " | ".join(ci(cost(d, sc, "VE5b", seeds) - cost(d, sc, a, seeds)) for a in ARMS[1:]) + " |")
    print("\n### Mixture preferred policy by reversal probability (letters: 5 VE5b, 3 VE3, 4 VE4, f front reserve, n native, u ungated, s stop, d DISCERN-literal; ~ = tie within 1 paired SE)\n")
    print("| scenario | " + " | ".join("pi=%d%%" % (100 * p) for p in PIS) + " |\n|---|" + "---|" * len(PIS))
    for sc in SC[1:]:
        cells = []
        for p in PIS:
            C = {a: p * cost(d, sc, a, seeds) + (1 - p) * cost(d, "S0", a, seeds) for a in ARMS}
            b = min(ARMS, key=lambda a: C[a].mean())
            tie = [a for a in ARMS if a != b and (C[a] - C[b]).mean() < (C[a] - C[b]).std(ddof=1) / np.sqrt(n)]
            cells.append(sym[b] + ("~" if tie else ""))
            if p >= 0.5 and blk == "validation":
                ref = min(("VE3", "VE4", "fr80_q05"), key=lambda a: C[a].mean()); x = C["VE5b"] - C[ref]
                if x.mean() > x.std(ddof=1) / np.sqrt(n): viol.setdefault(sc, []).append(p)
        print("| %s | " % NAME[sc] + " | ".join(cells) + " |")
    print()
print("## Descriptive criterion (validation): VE5b within 1 paired SE of or better than the best of VE3, VE4, front reserve at every pi >= 0.5\n")
for sc in SC[1:]: print("- %s: %s" % (NAME[sc], "VIOLATED at pi = %s" % ", ".join("%d%%" % (100 * p) for p in viol[sc]) if sc in viol else "met"))
