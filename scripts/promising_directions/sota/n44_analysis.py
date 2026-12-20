"""P2-44 analysis: python n44_analysis.py > P2_44_RESULTS.md"""
import json
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[3] / "docs/promising_directions/sota/runs"
ARMS = ["VE5b", "VE3", "VE4", "fr80_q05", "P7s_native", "P3b_ungated", "P7s_stop", "discern_literal"]
d = {}
for l in open(R / "n44_dev.jsonl"):
    r = json.loads(l); d[(r["var"], r["T"], r["B"], r["kind"], r["seed"], r["arm"])] = r
CF = sorted({(k[0], k[1], k[2]) for k in d}, key=lambda c: (c[0] != "abs", c[1]))
S = range(100000, 100100)
cost = lambda c, k, a: np.array([d[(*c, k, s, a)]["cost"] for s in S])
def ci(x):
    se = x.std(ddof=1) / np.sqrt(len(x)); return "%+.1f [%+.1f,%+.1f]" % (x.mean(), x.mean() - 1.96 * se, x.mean() + 1.96 * se)
print("# P2-44 horizon and budget scaling (prereg P2_44_PREREGISTRATION.md; dev worlds 100000-100099; no retuning)\n")
print("Net cost is total over T events; cost/T in brackets. 'abs' = budget 200 with reserve 80; 'frac' = budget 0.1 T with reserve 0.4 B.\n")
for k in ("step", "stable"):
    print("## %s world: mean net cost (cost per 1000 events)\n" % k)
    print("| budget | T | B | " + " | ".join(ARMS) + " |\n|---|---|---|" + "---|" * len(ARMS))
    for c in CF:
        print("| %s | %d | %d | " % c + " | ".join("%.0f (%.0f)" % (cost(c, k, a).mean(), 1000 * cost(c, k, a).mean() / c[1]) for a in ARMS) + " |")
    print()
print("## Reversal world: labels, promoted-conditional detection, false rollbacks (stable)\n")
print("| budget | T | B | " + " | ".join("%s labels/det" % a for a in ("VE5b", "VE4", "P7s_native", "P3b_ungated")) + " | VE5b false rb (stable) |\n|---|---|---|---|---|---|---|---|")
for c in CF:
    out = []
    for a in ("VE5b", "VE4", "P7s_native", "P3b_ungated"):
        rr = [d[(*c, "step", s, a)] for s in S]; P = [r for r in rr if r["promoted"]]
        out.append("%.0f / %.2f" % (np.mean([r["labels"] for r in rr]), np.mean([r["detected"] for r in P]) if P else float("nan")))
    fb = np.mean([d[(*c, "stable", s, "VE5b")]["unnecessary_rollbacks"] for s in S])
    print("| %s | %d | %d | " % c + " | ".join(out) + " | %.3f |" % fb)
print("\n## Paired VE5b minus reference in the reversal world (total cost; negative = VE5b cheaper)\n")
print("| budget | T | B | VE3 | VE4 | front reserve | native | DISCERN-literal |\n|---|---|---|---|---|---|---|---|")
for c in CF:
    print("| %s | %d | %d | " % c + " | ".join(ci(cost(c, "step", "VE5b") - cost(c, "step", a)) for a in ("VE3", "VE4", "fr80_q05", "P7s_native", "discern_literal")) + " |")
sym = {"VE5b": "5", "VE3": "3", "VE4": "4", "fr80_q05": "f", "P7s_native": "n", "P3b_ungated": "u", "P7s_stop": "s", "discern_literal": "d"}
print("\n## Mixture preferred policy (5 VE5b, 3 VE3, 4 VE4, f front reserve, n native, u ungated, s stop, d DISCERN-literal; ~ tie)\n")
PIS = [0.25, 0.5, 0.75, 1.0]
print("| budget | T | B | " + " | ".join("pi=%d%%" % (100 * p) for p in PIS) + " |\n|---|---|---|" + "---|" * len(PIS))
for c in CF:
    cells = []
    for p in PIS:
        C = {a: p * cost(c, "step", a) + (1 - p) * cost(c, "stable", a) for a in ARMS}
        b = min(ARMS, key=lambda a: C[a].mean())
        tie = any((C[a] - C[b]).mean() < (C[a] - C[b]).std(ddof=1) / 10 for a in ARMS if a != b)
        cells.append(sym[b] + ("~" if tie else ""))
    print("| %s | %d | %d | " % c + " | ".join(cells) + " |")
