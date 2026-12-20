"""P2-40 dev analysis: VE5 vs VE3t, VE3b (=VE4), oracles on dev worlds 100000-100099. python n40_analysis.py > P2_40_DEV.md"""
import json
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[3] / "docs/promising_directions/sota/runs"
rows = {}
for f, arms in (("n38_dev.jsonl", ("VE3t", "O_onset", "O_strength")), ("n40_dev.jsonl", ("VE5",)), ("n40b_dev.jsonl", ("VE5b",)), ("ve3_dev_variants.jsonl", ("VE3b",))):
    for l in open(R / f):
        r = json.loads(l)
        if r["arm"] in arms: rows[(r["cell"], r["arm"], r["seed"])] = r
cells = ["center", "onset=500", "adv=0.4", "regime=stable"]
arms = ["VE3t", "VE3b", "VE5", "VE5b", "O_onset", "O_strength"]
seeds = range(100000, 100100)
S = {}
print("# P2-40 dev result: VE5 (prereg P2_40_PREREGISTRATION.md; dev worlds 100000-100099)\n")
print("| cell | arm | n | cost | labels | det promoted | det all | post-onset labels | unnecessary rb / world |\n|---|---|---|---|---|---|---|---|---|")
for c in cells:
    for a in arms:
        Rr = [rows[(c, a, s)] for s in seeds if (c, a, s) in rows]
        if not Rr: continue
        P = [r for r in Rr if r["promoted"]]; rev = c != "regime=stable"
        dp = np.mean([r["detected"] for r in P]) if (rev and P) else float("nan")
        post = np.mean([r["labels"] - (r["budget"] - r["remaining_at_onset"]) for r in P]) if (rev and P and "remaining_at_onset" in P[0]) else float("nan")
        S[(c, a)] = (np.mean([r["cost"] for r in Rr]), dp)
        print("| %s | %s | %d | %.1f | %.1f | %.2f | %.2f | %.1f | %.3f |" % (c, a, len(Rr), S[(c, a)][0], np.mean([r["labels"] for r in Rr]), dp, np.mean([r["detected"] for r in Rr]) if rev else 0, post, np.mean([r["unnecessary_rollbacks"] for r in Rr])))
def ci(c, a, b):
    d = np.array([rows[(c, a, s)]["cost"] - rows[(c, b, s)]["cost"] for s in seeds if (c, a, s) in rows and (c, b, s) in rows]); se = d.std(ddof=1) / np.sqrt(len(d))
    return "%+.1f [%+.1f,%+.1f]" % (d.mean(), d.mean() - 1.96 * se, d.mean() + 1.96 * se)
print("\n## Paired cost differences (negative = VE5 cheaper)\n\n| cell | VE5b - VE3t | VE5b - VE3b (VE4) | VE5b - VE5 |\n|---|---|---|---|")
for c in cells: print("| %s | %s | %s | %s |" % (c, ci(c, "VE5b", "VE3t"), ci(c, "VE5b", "VE3b"), ci(c, "VE5b", "VE5")))
print("\n## Gap closed to the onset oracle (cost / promoted-conditional detection)\n\n| cell | VE3t | VE4 (VE3b) | VE5b | O_onset | cost-gap closed VE4 / VE5b | detection-gap closed VE4 / VE5b |\n|---|---|---|---|---|---|---|")
for c in cells[:3]:
    v, b, f, o = (S[(c, a)] for a in ("VE3t", "VE3b", "VE5b", "O_onset"))
    gc = lambda x: (v[0] - x[0]) / (v[0] - o[0]) if v[0] - o[0] > 1e-9 else float("nan")
    gd = lambda x: (x[1] - v[1]) / (o[1] - v[1]) if o[1] - v[1] > 1e-9 else float("nan")
    print("| %s | %.1f / %.2f | %.1f / %.2f | %.1f / %.2f | %.1f / %.2f | %.2f / %.2f | %.2f / %.2f |" % (c, v[0], v[1], b[0], b[1], f[0], f[1], o[0], o[1], gc(b), gc(f), gd(b), gd(f)))
