"""T31 analysis per T31_PREREGISTRATION.md. Writes T31_RESULTS.md."""
import gzip, json, collections
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[3]; D_ = ROOT / "docs/promising_directions/ijcai27"
meta = json.load(open(D_ / "T31_META.json")); rows = collections.defaultdict(list)
for l in gzip.open(D_ / "T31_RUNS.jsonl.gz", "rt"):
    r = json.loads(l); rows[r["pi"]].append(r)
def pd(rs, a, b):
    x = np.array([r[a] - r[b] for r in rs]); return x.mean(), x.std(ddof=1) / np.sqrt(len(x))
L = [f"# T31 results: constrained released-label DP at the audit horizon (H {meta['H']} disagreements = {meta['span']} events at rho {meta['rho']}, Delta {meta['delta']}, q0 {meta['q0']:.3f} measured, c_q 0.05, c_s 5, B 200, delay 24, 500 worlds per cell, seeds 162000+)", "",
     "Saving over Stop (positive = cheaper) with paired SE; z = saving / SE. Constrained = smallest mu with forward false-rollback frequency <= 0.05.", "",
     "| pi | label-free | unconstrained (released label) | constrained: saving (z) | mu, forward false-rollback freq. | rollback share | VE5b | VE4 | DE-CuSum | constrained over label-free (z) |", "|---|---|---|---|---|---|---|---|---|---|"]
first = None
for pi in sorted(rows):
    rs = rows[pi]; s = {a: pd(rs, "stop", a) for a in ("labelfree", "unc", "con", "VE5b", "VE4", "DECuSum")}
    cl = pd(rs, "labelfree", "con"); c = meta["cells"][str(pi)]
    z = s["con"][0] / s["con"][1] if s["con"][1] > 0 else float("nan"); zl = cl[0] / cl[1] if cl[1] > 0 else float("nan")
    if first is None and z > 2: first = pi
    rb = np.mean([r["con_rb"] >= 0 for r in rs])
    L.append(f"| {pi} | {s['labelfree'][0]:+.1f} | {s['unc'][0]:+.1f} | {s['con'][0]:+.1f} ({z:.1f}) | {c['mu_con']:g}, {c['fr_con']:.4f} | {rb:.2f} | {s['VE5b'][0]:+.1f} | {s['VE4'][0]:+.1f} | {s['DECuSum'][0]:+.1f} | {cl[0]:+.1f} ({zl:.1f}) |")
L += ["", f"Smallest pi in the sweep where the constrained optimum beats Stop by more than 2 SE: {first if first else 'none up to 0.25'}."]
(D_ / "T31_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
