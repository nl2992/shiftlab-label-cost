"""T25: pooled natural-drift prevalence over all 14 families (11 from T11 plus the three T14 families), family-cluster bootstrap.
Post hoc sensitivity requested by the ARIS-style review; the T11 interval remains the registered one.
Counts are the per-family table of T11_PREVALENCE.md (eligible, loose, main, strict reversals) and T14_RESULTS.md (17, 14, 13 eligible, 0 reversals)."""
import numpy as np
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
FAM = {  # name: (eligible, loose, main, strict)
 "beijing": (150, 21, 12, 8), "insects": (151, 6, 2, 2), "uci_appliances": (1, 1, 1, 0), "usp_Airlines": (11, 0, 0, 0),
 "usp_Electricity": (9, 3, 2, 0), "usp_ForestCoverType": (8, 1, 0, 0), "usp_NOAA": (2, 0, 0, 0), "usp_PokerHand": (15, 1, 1, 1),
 "usp_Powersupply": (9, 1, 0, 0), "usp_Rialto": (15, 7, 6, 3), "usp_SensorStream": (8, 0, 0, 0)}
NEW = {"t14_bank": (17, 0, 0, 0), "t14_onp": (14, 0, 0, 0), "t14_intel": (13, 0, 0, 0)}
def boot(fams, col, reps=4000, seed=0):
    rng = np.random.default_rng(seed); n = np.array([v[0] for v in fams.values()]); k = np.array([v[col] for v in fams.values()])
    est = k.sum() / n.sum(); out = []
    for _ in range(reps):
        i = rng.integers(0, len(n), len(n)); out.append(k[i].sum() / n[i].sum())
    return est, np.percentile(out, 2.5), np.percentile(out, 97.5), int(n.sum()), int(k.sum())
def loo(fams, col):
    r = []
    for f in fams:
        sub = {g: v for g, v in fams.items() if g != f}
        r.append((f, sum(v[col] for v in sub.values()) / sum(v[0] for v in sub.values())))
    return r
allf = {**FAM, **NEW}
L = ["# T25 pooled prevalence over 14 families (post hoc sensitivity)", "", "| definition | set | episodes | reversals | pooled | family bootstrap 95% |", "|---|---|---|---|---|---|"]
for name, col in (("loose", 1), ("main", 2), ("strict", 3)):
    for lab, fs in (("11 families (T11)", FAM), ("14 families", allf)):
        e, lo, hi, n, k = boot(fs, col)
        L.append(f"| {name} | {lab} | {n} | {k} | {e:.3f} | [{lo:.3f}, {hi:.3f}] |")
L += ["", "Leave-one-family-out, main definition, 14 families:", ""]
r = loo(allf, 2)
L.append("range " + f"{min(x for _, x in r):.3f} to {max(x for _, x in r):.3f}; without beijing {dict(r)['beijing']:.3f}; without usp_Rialto {dict(r)['usp_Rialto']:.3f}")
(ROOT / "docs/promising_directions/ijcai27/T25_POOLED_PREVALENCE.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
