"""T34 per T34_PREREGISTRATION.md."""
import gzip, json, sys, collections
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t11_prevalence as P, t13_breakeven as T13  # noqa: E402
ROOT = Path(__file__).resolve().parents[3]; D_ = ROOT / "docs/promising_directions/ijcai27"
new = collections.defaultdict(dict)
for l in gzip.open(D_ / "T28_RUNS.jsonl.gz", "rt"):
    r = json.loads(l); new[(r["stream"], r["episode"], r["arm"])][r["seed"]] = r["cost"]
gt = P.ground_truth()
keys = [k for k in gt if (*k, "VE5b") in new and (*k, "StopMatched") in new]
diff = {k: np.mean(list(new[(*k, "VE5b")].values())) - np.mean(list(new[(*k, "StopMatched")].values())) for k in keys}
def fam(k): return T13.fam(k[0])
L = ["# T34 window sensitivity of the matched break-even", ""]
for name, drop in (("all families", set()), ("without ForestCoverType and Electricity", None)):
    allf = sorted({fam(k) for k in keys})
    if drop is None:
        drop = {"usp_Electricity", "usp_ForestCoverType"}
        L.append(f"Families removed: {sorted(drop)}")
    ks = [k for k in keys if fam(k) not in drop]
    rev = [-diff[k] for k in ks if gt[k]["main"]]; non = [diff[k] for k in ks if not gt[k]["main"]]
    g, e = np.mean(rev), np.mean(non); prev = np.mean([gt[k]["main"] for k in ks])
    fams = sorted({fam(k) for k in ks}); byf = {f: [k for k in ks if fam(k) == f] for f in fams}
    rng = np.random.default_rng(0); out = []
    for _ in range(4000):
        pick = rng.choice(len(fams), len(fams)); kk = [k for i in pick for k in byf[fams[i]]]
        r_ = [-diff[k] for k in kk if gt[k]["main"]]; n_ = [diff[k] for k in kk if not gt[k]["main"]]
        if not r_ or not n_: continue
        gg, ee = np.mean(r_), np.mean(n_)
        out.append((np.inf if ee > 0 else np.nan) if gg <= 0 else ee / (gg + ee) - np.mean([gt[k]["main"] for k in kk]))
    out = np.array(out, float); out = out[~np.isnan(out)]
    L += [f"- {name}: families {len(fams)}, episodes {len(ks)}; g {g:.1f}, e {e:.1f}, pi* {e / (g + e):.3f}, prevalence {prev:.3f}; 5th percentile of pi* - prevalence {np.percentile(out, 5):.3f}; share with pi* > prevalence {float((out > 0).mean()):.3f}"]
L += ["", "Reading (preregistered): see T34_PREREGISTRATION.md; the directional sentence stays for the full audit only if the 5th percentile without the two datasets is above 0."]
(D_ / "T34_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
