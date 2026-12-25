"""Supplement figure: (a) feasibility map from the economic condition (T53), (b) class-wise power against delay and budget (T54), (c) labels over the Wald bound (T52)."""
import json, sys
from pathlib import Path
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "scripts/promising_directions/ijcai27"))
from t01_economic_bound import min_delta
D = ROOT / "docs/promising_directions/ijcai27"
plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.4))
pis = [0.01, 0.025, 0.05, 0.1, 0.25, 0.5]; Hs = [300, 1000, 3000, 10000]
M = np.array([[min_delta(p, h, q0=0.5) for h in Hs] for p in pis])
im = ax[0].imshow(M, origin="lower", cmap="Blues_r", aspect="auto", vmin=0, vmax=0.6)
ax[0].set_xticks(range(len(Hs))); ax[0].set_xticklabels(Hs); ax[0].set_yticks(range(len(pis))); ax[0].set_yticklabels(pis)
for i in range(len(pis)):
    for j in range(len(Hs)): ax[0].text(j, i, f"{M[i,j]:.2f}", ha="center", va="center", fontsize=6, color="w" if M[i, j] < 0.3 else "k")
ax[0].set_xlabel("horizon $H$ (events)"); ax[0].set_ylabel("prevalence $\\pi$"); ax[0].set_title("(a) smallest $\\Delta$ allowed", fontsize=8)
cells = json.loads((D / "T54_cells.json").read_text()); Bs = sorted({c["B"] for c in cells}); cols = plt.cm.viridis(np.linspace(0, .9, len(Bs)))
for b, c in zip(Bs, cols):
    cc = [x for x in cells if x["B"] == b]; ax[1].plot([x["D"] for x in cc], [x["VE5cw"]["P"] for x in cc], "o-", ms=3, color=c, label=f"B={b}")
ax[1].set_xlabel("delay $D$ (events)"); ax[1].set_ylabel("detection"); ax[1].set_title("(b) class-wise power", fontsize=8); ax[1].legend(fontsize=6, frameon=False)
e = json.loads((D / "T52_cells.json").read_text())
for arm, c in (("VE5b", "#3b6ea5"), ("NativeDECuSum", "#c9792c")):
    xs = [r["p1"] for r in e if r[arm]["eff"]]; ax[2].plot(xs, [r[arm]["eff"] for r in e if r[arm]["eff"]], "o-", ms=3, color=c, label=arm)
ax[2].set_xlabel("reversal strength $p_1$"); ax[2].set_ylabel("labels / Wald bound"); ax[2].set_title("(c) label efficiency", fontsize=8); ax[2].legend(fontsize=6, frameon=False)
fig.tight_layout(); fig.savefig(ROOT / "paper/figures/supp_feasibility.pdf")
