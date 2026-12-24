"""T46 per T46_T47_PREREGISTRATION.md: matched-promotion break-even over a price grid (T28 runs, costs recomputed)."""
import gzip, json, sys, collections
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t11_prevalence as P, t13_breakeven as T13  # noqa: E402
ROOT = Path(__file__).resolve().parents[3]; D_ = ROOT / "docs/promising_directions/ijcai27"
rng = np.random.default_rng(0)
new = collections.defaultdict(dict)
for l in gzip.open(D_ / "T28_RUNS.jsonl.gz", "rt"):
    r = json.loads(l); new[(r["stream"], r["episode"], r["arm"])][r["seed"]] = r
gt = P.ground_truth()
keys = [k for k in gt if (*k, "VE5b") in new and (*k, "StopMatched") in new]
fams = sorted({T13.fam(k[0]) for k in keys}); byf = {f: [k for k in keys if T13.fam(k[0]) == f] for f in fams}
CQ, CS = (0.0125, 0.025, 0.05, 0.10, 0.20), (1.25, 2.5, 5.0, 10.0, 20.0)
def ep(arm, k, cq, cs): return np.mean([r["cost"] + (cq - 0.05) * r["labels"] + (cs - 5.0) * r["n_rb"] for r in new[(*k, arm)].values()])
def stats(diff, ks):
    rev = [-diff[k] for k in ks if gt[k]["main"]]; non = [diff[k] for k in ks if not gt[k]["main"]]
    g, e = np.mean(rev), np.mean(non)
    return (e / (g + e) if g > 0 and g + e > 0 else float("nan")), g, e, np.mean([gt[k]["main"] for k in ks])
L = ["# T46 matched-promotion break-even over prices (c_q rows, c_s columns); each cell: pi* [95% family bootstrap], g, e", ""]
tab = {}; above = []
for cq in CQ:
    for cs in CS:
        diff = {k: ep("VE5b", k, cq, cs) - ep("StopMatched", k, cq, cs) for k in keys}
        ps, g, e, prev = stats(diff, keys); out = []
        for _ in range(1000):
            pick = rng.choice(len(fams), len(fams)); kk = [k for i in pick for k in byf[fams[i]]]
            r_ = [k for k in kk if gt[k]["main"]]; n_ = [k for k in kk if not gt[k]["main"]]
            if r_ and n_: out.append(stats(diff, kk)[0])
        out = np.array(out); out = out[~np.isnan(out)]
        tab[(cq, cs)] = (ps, np.percentile(out, 2.5), np.percentile(out, 97.5), g, e, prev)
        if not (prev < ps): above.append((cq, cs, ps))
L += ["| c_q \\ c_s | " + " | ".join(str(c) for c in CS) + " |", "|---|" + "---|" * len(CS)]
for cq in CQ:
    L.append(f"| {cq} | " + " | ".join(f"{tab[(cq, cs)][0]:.2f} [{tab[(cq, cs)][1]:.2f}, {tab[(cq, cs)][2]:.2f}]" for cs in CS) + " |")
vals = [v[0] for v in tab.values() if v[0] == v[0]]
L += ["", f"Prevalence {tab[(0.05, 5.0)][5]:.3f}. Reproduction of T28 at (0.05, 5): pi* {tab[(0.05, 5.0)][0]:.3f}, g {tab[(0.05, 5.0)][3]:.1f}, e {tab[(0.05, 5.0)][4]:.1f}.",
      f"pi* range over the grid: {min(vals):.2f} to {max(vals):.2f}. Price pairs with prevalence not below pi*: {above if above else 'none'}.",
      "Reading (preregistered): " + ("prevalence is below pi* in all 25 price pairs" if not above else "prevalence is below pi* except at the listed pairs; no robustness claim")]
(D_ / "T46_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
