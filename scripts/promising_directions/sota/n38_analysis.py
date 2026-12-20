"""P2-38/39 analysis per sota/P2_38_PREREGISTRATION.md. Usage: python n38_analysis.py runs/n38_dev.jsonl > P2_38_RESULTS.md"""
import json, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from p2_37_bounds import np_power  # noqa: E402

rows = [json.loads(l) for l in open(sys.argv[1])]
by = {}
for r in rows:
    by.setdefault((r["cell"], r["arm"]), {})[r["seed"]] = r
cells = ["center", "onset=500", "adv=0.4", "regime=stable"]
arms = ["VE3t", "O_onset", "O_strength", "O_alloc", "VE3t_d1", "VE3_R120", "VE3_R160"]
P1 = {"center": 0.4, "onset=500": 0.4, "adv=0.4": 0.3}
print("# P2-38 / P2-39 results (dev worlds 100000-100099; prereg P2_38_PREREGISTRATION.md)\n")
print("| cell | arm | cost | labels | det (all) | det (promoted) | post-onset labels | pending@onset | logw@onset | unnecessary rb | NP ceiling at post-onset labels |\n|" + "---|" * 11)
S = {}
for c in cells:
    for a in arms:
        R = list(by[(c, a)].values()); P = [r for r in R if r["promoted"]]
        m = lambda k, S_=R: float(np.mean([float(r[k]) for r in S_ if r.get(k) is not None]))
        post = float(np.mean([r["labels"] - (200 - r["remaining_at_onset"]) for r in P])) if c != "regime=stable" and P else float("nan")
        dp = float(np.mean([r["detected"] for r in P])) if c != "regime=stable" else float("nan")
        S[(c, a)] = dict(dp=dp, cost=m("cost"), post=post)
        ceil = np_power(int(round(max(post, 1))), P1[c]) if c != "regime=stable" else float("nan")
        pend = m("pending_at_onset") if c != "regime=stable" else float("nan")
        lw = float(np.nanmean([r["logw_at_onset"] for r in R if "logw_at_onset" in r])) if any("logw_at_onset" in r for r in R) else float("nan")
        print("| %s | %s | %.1f | %.1f | %.2f | %.2f | %.1f | %.1f | %.2f | %.3f | %.2f |" % (c, a, m("cost"), m("labels"), m("detected") if c != "regime=stable" else 0, dp, post, pend, lw, m("unnecessary_rollbacks"), ceil))
print("\n## Paired cost differences vs VE3t (arm - VE3t), 95% CI\n\n| arm | " + " | ".join(cells) + " |\n|" + "---|" * (len(cells) + 1))
for a in arms[1:]:
    cs = []
    for c in cells:
        s = sorted(set(by[(c, a)]) & set(by[(c, "VE3t")])); d = np.array([by[(c, a)][x]["cost"] - by[(c, "VE3t")][x]["cost"] for x in s]); se = d.std(ddof=1) / np.sqrt(len(d))
        cs.append("%+.1f [%+.1f,%+.1f]" % (d.mean(), d.mean() - 1.96 * se, d.mean() + 1.96 * se))
    print("| %s | %s |" % (a, " | ".join(cs)))
print("\n## Attribution of the detection gap (promoted worlds): VE3t -> O_onset -> O_strength\n\n| cell | VE3t | O_onset | O_strength | acquisition share | detector share | cost-based acquisition share |\n|---|---|---|---|---|---|---|")
for c in cells[:3]:
    v, o, st = S[(c, "VE3t")]["dp"], S[(c, "O_onset")]["dp"], S[(c, "O_strength")]["dp"]
    cv, co, cs_ = S[(c, "VE3t")]["cost"], S[(c, "O_onset")]["cost"], S[(c, "O_strength")]["cost"]
    sh = (o - v) / (st - v) if st - v > 1e-9 else float("nan"); shc = (cv - co) / (cv - cs_) if abs(cv - cs_) > 1e-9 else float("nan")
    print("| %s | %.2f | %.2f | %.2f | %.2f | %.2f | %.2f |" % (c, v, o, st, sh, 1 - sh, shc))
print("\n## Staleness: VE3t detection among promoted worlds by tercile of logw@onset (adv=0.4)\n")
R = [r for r in by[("adv=0.4", "VE3t")].values() if r["promoted"] and "logw_at_onset" in r]
x = np.array([r["logw_at_onset"] for r in R]); y = np.array([r["detected"] for r in R], float); q = np.quantile(x, [1 / 3, 2 / 3])
for name, mk in (("low", x <= q[0]), ("mid", (x > q[0]) & (x <= q[1])), ("high", x > q[1])):
    print("- %s tercile (logw %.2f..%.2f): n=%d, detection %.2f" % (name, x[mk].min(), x[mk].max(), mk.sum(), y[mk].mean()))
