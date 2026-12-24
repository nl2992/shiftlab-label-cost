"""T39 per T39_PREREGISTRATION.md."""
import gzip, json, sys, collections
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t11_prevalence as P, t13_breakeven as T13  # noqa: E402
ROOT = Path(__file__).resolve().parents[3]; D_ = ROOT / "docs/promising_directions/ijcai27"
cost = collections.defaultdict(dict); tp = collections.defaultdict(list)
for l in gzip.open(D_ / "T28_RUNS.jsonl.gz", "rt"):
    r = json.loads(l); cost[(r["stream"], r["episode"], r["arm"])][r["seed"]] = r["cost"]
    if r["arm"] == "VE5b" and r["t_prom"] >= 0: tp[(r["stream"], r["episode"])].append(r["t_prom"])
gt = P.ground_truth()
keys = [k for k in gt if (*k, "VE5b") in cost and (*k, "StopMatched") in cost]
diff = {k: np.mean(list(cost[(*k, "VE5b")].values())) - np.mean(list(cost[(*k, "StopMatched")].values())) for k in keys}
fr, mn, xs = P.VARS["main"]; lab = {}; changed = 0
for k in keys:
    if k in tp:
        z = np.load(P.R / f"{k[0]}.npz"); t0 = int(np.median(tp[k]))
        a, b = z["l0"][k[1]][t0:].astype(int), z["l1"][k[1]][t0:].astype(int); n = int((a != b).sum())
        lab[k] = bool(n >= mn and (b > a).sum() / max(n, 1) >= fr and (b - a).sum() >= xs)
    else: lab[k] = gt[k]["main"]
    changed += lab[k] != gt[k]["main"]
DROP = {"usp_Electricity", "usp_ForestCoverType"}
def variant(ks0):
    fams = sorted({T13.fam(k[0]) for k in ks0}); byf = {f: [k for k in ks0 if T13.fam(k[0]) == f] for f in fams}
    def st(ks):
        rev = [-diff[k] for k in ks if lab[k]]; non = [diff[k] for k in ks if not lab[k]]
        return np.mean(rev), np.mean(non), np.mean([lab[k] for k in ks])
    g, e, prev = st(ks0); rng = np.random.default_rng(0); out = []
    for _ in range(4000):
        pick = rng.choice(len(fams), len(fams)); kk = [k for i in pick for k in byf[fams[i]]]
        if not any(lab[k] for k in kk) or all(lab[k] for k in kk): continue
        gg, ee, pv = st(kk); out.append((np.inf if ee > 0 else np.nan) if gg <= 0 else ee / (gg + ee) - pv)
    out = np.array(out, float); out = out[~np.isnan(out)]
    return g, e, e / (g + e), prev, float(np.percentile(out, 5)), float((out > 0).mean())
V9 = variant([k for k in keys if T13.fam(k[0]) not in DROP])
fams = sorted({T13.fam(k[0]) for k in keys}); byf = {f: [k for k in keys if T13.fam(k[0]) == f] for f in fams}
def stats(ks):
    rev = [-diff[k] for k in ks if lab[k]]; non = [diff[k] for k in ks if not lab[k]]
    return np.mean(rev), np.mean(non), np.mean([lab[k] for k in ks])
g, e, prev = stats(keys)
rng = np.random.default_rng(0); out = []
for _ in range(4000):
    pick = rng.choice(len(fams), len(fams)); kk = [k for i in pick for k in byf[fams[i]]]
    if not any(lab[k] for k in kk) or all(lab[k] for k in kk): continue
    gg, ee, pv = stats(kk)
    out.append((np.inf if ee > 0 else np.nan) if gg <= 0 else ee / (gg + ee) - pv)
out = np.array(out, float); out = out[~np.isnan(out)]
folds = []
for f in fams:
    ks = [k for k in keys if T13.fam(k[0]) != f]
    if any(lab[k] for k in ks):
        gg, ee, pv = stats(ks); folds.append((gg > 0 and pv < ee / (gg + ee)))
L = ["# T39 span-matched break-even (labels over [median promotion, episode end))", "",
     f"Episodes {len(keys)}; labels changed from the 1000-1999 window: {changed}; reversal episodes {sum(lab.values())}; prevalence {prev:.3f}; "
     f"matched g {g:.1f}, e {e:.1f}, pi* {e / (g + e):.3f}" if g > 0 else f"g {g:.1f}, e {e:.1f}",
     f"5th percentile of pi* - prevalence {np.percentile(out, 5):.3f}; share with pi* > prevalence {float((out > 0).mean()):.3f}; leave-one-family-out folds with prevalence below pi*: {sum(folds)} of {len(folds)}", "",
     "Reading (preregistered): " + ("the directional sentence stays" if np.percentile(out, 5) > 0 else "the directional sentence is replaced by the span-matched values")]
L.append(f"\nWithout ForestCoverType and Electricity (span labels): g {V9[0]:.1f}, e {V9[1]:.1f}, pi* {V9[2]:.3f}, prevalence {V9[3]:.3f}, 5th percentile of pi* - prevalence {V9[4]:.3f}, share above {V9[5]:.3f} (post hoc, round 9).")
(D_ / "T39_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
