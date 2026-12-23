"""T26-E: (pi, Delta) regime map from committed numbers only (T01 bound code at the synthetic prices, T07 arms, T25 prevalence)."""
import gzip, json, sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "scripts/promising_directions/ijcai27"))
import t01_economic_bound as E  # noqa: E402
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"], "font.size": 7.5, "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42, "savefig.bbox": "tight"})
rows = {}
for l in gzip.open(ROOT / "docs/promising_directions/ijcai27/T07_ARMS.jsonl.gz", "rt"):
    r = json.loads(l); rows[(r["arm"], r["pi"], r["p1"], r["i"])] = r["cost"]
fig, ax = plt.subplots(figsize=(3.3, 2.3))
pis = np.geomspace(0.02, 1.0, 25)
for H, ls in ((2000, "-"), (1000, "--")):
    ax.plot(pis, [E.min_delta(p, H, q0=0.3, c_q=0.10) for p in pis], "k" + ls, lw=0.9, label=f"necessary-condition boundary, $H={H}$")
for pi in (0.05, 0.25, 0.5):
    for p1 in (0.15, 0.30, 0.40):
        d = np.mean([rows[("VE5b", pi, p1, i)] - rows[("labelfree", pi, p1, i)] for i in range(500)])
        ax.scatter(pi, 1 - 2 * p1, s=26, marker="o", facecolor="#c0392b" if d < 0 else "white", edgecolor="#c0392b", lw=0.9, zorder=3)
ax.scatter([], [], s=26, facecolor="#c0392b", edgecolor="#c0392b", label="VE5b cheaper than label-free")
ax.scatter([], [], s=26, facecolor="white", edgecolor="#c0392b", label="VE5b dearer than label-free")
ax.plot(pis, [E.min_delta(p, 730, q0=0.5, c_q=0.05) for p in pis], color="#2980b9", ls=":", lw=1.0, label="boundary at the audit's prices, $H=730$")
ax.plot([0.021, 0.170], [0.27, 0.27], color="#2980b9", lw=2.0, label="natural-drift audit (11 families, interval)")
ax.scatter([0.063], [0.27], s=22, color="#2980b9", zorder=4)
ax.set_xscale("log"); ax.set_xlabel(r"reversal prevalence $\pi$"); ax.set_ylabel(r"reversal strength $\Delta=2q_1-1$"); ax.set_ylim(0, 0.8)
ax.legend(fontsize=5.5, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.28), ncol=2)
fig.savefig(Path(__file__).parent / "figures/fig_regime.pdf")
