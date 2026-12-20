import json, numpy as np
from pathlib import Path
R = Path(__file__).resolve().parents[3] / "docs/promising_directions/sota/runs"
d = {}
for f in ("n40b_final.jsonl", "n40b_final_ref.jsonl"):
    for l in open(R / f):
        r = json.loads(l); d[(r["cell"], r["arm"], r["seed"])] = r
cells = ["center", "onset=500", "adv=0.4", "regime=stable", "regime=no_benefit"]; rev = cells[:3]
arms = ["VE5b", "VE3", "VE3b", "fr80_q05", "P7s_native", "P3b_ungated", "P7s_stop", "discern_literal"]
S = range(112000, 112500)
print("# P2-40 final block (fresh worlds 112000-112499, run once; VE5b frozen)\n")
print("| cell | arm | cost | labels | det promoted | unnecessary rb/world |\n|---|---|---|---|---|---|")
for c in cells:
    for a in arms:
        Rr = [d[(c, a, s)] for s in S]; P = [r for r in Rr if r["promoted"]]
        dp = np.mean([r["detected"] for r in P]) if P and c in rev else float("nan")
        print("| %s | %s | %.1f | %.1f | %.2f | %.3f |" % (c, a, np.mean([r["cost"] for r in Rr]), np.mean([r["labels"] for r in Rr]), dp, np.mean([r["unnecessary_rollbacks"] for r in Rr])))
def m3(a): return np.array([np.mean([d[(c, a, s)]["cost"] for c in rev]) for s in S])
print("\n## mean3 (center, onset=500, adv=0.4) and paired difference VE5b - reference\n\n| reference | ref mean3 | VE5b mean3 | diff [95% CI] |\n|---|---|---|---|")
v = m3("VE5b")
for a in arms[1:]:
    x = v - m3(a); se = x.std(ddof=1) / np.sqrt(len(x))
    print("| %s | %.2f | %.2f | %+.2f [%+.2f,%+.2f] |" % (a, m3(a).mean(), v.mean(), x.mean(), x.mean() - 1.96 * se, x.mean() + 1.96 * se))
print("\n## Per-cell paired difference VE5b - VE3 / VE4\n")
for c in cells:
    out = []
    for a in ("VE3", "VE3b"):
        x = np.array([d[(c, "VE5b", s)]["cost"] - d[(c, a, s)]["cost"] for s in S]); se = x.std(ddof=1) / np.sqrt(len(x))
        out.append("%s %+.2f [%+.2f,%+.2f]" % (a, x.mean(), x.mean() - 1.96 * se, x.mean() + 1.96 * se))
    print("- %s: %s" % (c, "; ".join(out)))
print("\nbudget violations:", sum(r["labels"] > r["budget"] for r in d.values()), "; rows:", len(d))
