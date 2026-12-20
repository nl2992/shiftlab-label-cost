"""Build the four paper figures from the result tables in docs/promising_directions/sota (vector PDF, sans-serif, one palette)."""
import re, sys
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]; S = ROOT / "docs/promising_directions/sota"; OUT = Path(__file__).parent / "figures"
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"], "font.size": 7.5, "axes.linewidth": 0.6,
                     "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42, "savefig.bbox": "tight"})
COL = {"VE5b": "#c0392b", "VE4": "#e67e22", "VE3": "#f1c40f", "fr80_q05": "#7f8c8d", "P7s_native": "#2980b9", "P3b_ungated": "#8e44ad", "P7s_stop": "#16a085", "discern_literal": "#2c3e50"}
NAME = {"VE5b": "VE5b", "VE4": "VE4", "VE3": "VE3", "VE3b": "VE4", "fr80_q05": "front reserve", "P7s_native": "P7s native", "P3b_ungated": "ungated", "P7s_stop": "stop", "discern_literal": "DISCERN-literal"}

def rows(path, header_start):
    """Markdown table rows following the first line that starts with header_start."""
    L = path.read_text().splitlines(); i = next(k for k, l in enumerate(L) if l.startswith(header_start)); out = []
    for l in L[i + 2:]:
        if not l.startswith("|"): break
        out.append([c.strip() for c in l.strip("|").split("|")])
    return out

# Fig 1/2: P2-47 synthetic block
blk = rows(S / "P2_47_FINAL.md", "## Tables: synthetic 5-cell block"); blk = rows(S / "P2_47_FINAL.md", "| cell | arm")
D = {}
for cell, arm, cost, labels, det, rb in blk: D[(cell, "VE4" if arm == "VE3b" else arm)] = (float(cost), float(labels), float("nan") if det == "nan" else float(det))
arms = ["VE5b", "VE4", "VE3", "fr80_q05", "P7s_native", "P3b_ungated", "P7s_stop", "discern_literal"]
cells = ["center", "onset=500", "adv=0.4"]
fig, ax = plt.subplots(figsize=(6.6, 2.5)); w = 0.1
for j, a in enumerate(arms):
    ax.bar(np.arange(len(cells)) + (j - 3.5) * w, [D[(c, a)][0] for c in cells], w, color=COL[a], label=NAME[a])
ax.set_xticks(range(len(cells))); ax.set_xticklabels(["central reversal", "early onset (500)", "strong reversal (adv 0.4)"]); ax.set_ylim(240, 305); ax.set_ylabel("mean net cost per world")
ax.legend(ncol=8, frameon=False, fontsize=6, loc="lower center", bbox_to_anchor=(0.5, 1.0), columnspacing=0.8, handlelength=1); fig.savefig(OUT / "fig1_final_cost.pdf"); plt.close(fig)

fig, ax = plt.subplots(figsize=(3.2, 2.5))
for a in arms:
    c, l, d = D[("adv=0.4", a)]; ax.scatter(l, d, s=34, color=COL[a], zorder=3)
    off = {"P7s_stop": (-4, 7), "discern_literal": (-6, -14), "fr80_q05": (4, 7)}.get(a, (4, 3)); ax.annotate(NAME[a], (l, d), textcoords="offset points", xytext=off, fontsize=6)
ax.set_xlabel("labels used"); ax.set_ylabel("detection of promoted reversals"); ax.set_xlim(55, 235); ax.set_ylim(-0.12, 0.95); fig.savefig(OUT / "fig2_detection_labels.pdf"); plt.close(fig)

# Fig 3: P2-44 scaling (cost per 1000 events, step world)
def scaling(kind):
    t = rows(S / "P2_44_RESULTS.md", "| budget | T | B | VE5b | VE3 | VE4"); hdr = [l for l in (S / "P2_44_RESULTS.md").read_text().splitlines() if l.startswith("| budget | T | B | VE5b | VE3 | VE4")][0]
    names = [c.strip() for c in hdr.strip("|").split("|")][3:]; out = {n: [] for n in names}; Ts = []
    for r in t:
        if r[0] != kind: continue
        Ts.append(int(r[1]))
        for n, v in zip(names, r[3:]): out[n].append(float(re.search(r"\((\d+)\)", v).group(1)))
    return Ts, out
fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.4), sharey=True)
for ax, kind, ttl in zip(axs, ["abs", "frac"], ["fixed budget B = 200", "budget B = 0.1 T"]):
    Ts, out = scaling(kind)
    for a in ["VE5b", "VE4", "VE3", "P7s_native", "P7s_stop", "discern_literal"]: ax.plot(Ts, out[a], marker="o", ms=3, lw=1, color=COL[a], label=NAME[a])
    ax.set_xscale("log"); ax.set_title(ttl, fontsize=7.5); ax.set_xlabel("horizon T")
axs[0].set_ylabel("net cost per 1000 events"); axs[0].legend(frameon=False, fontsize=6); fig.savefig(OUT / "fig3_scaling.pdf"); plt.close(fig)

# Fig 4: P2-42 regime map (preferred policy vs adv and vs T at central values), validation block
F = S / "P2_42_RESULTS_tables_val.md"; fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.3))
for ax, key, lab in zip(axs, ["Preferred policy vs adv", "Preferred policy vs T"], ["reversal strength (adv)", "horizon T"]):
    L = F.read_text().splitlines(); i = next(k for k, l in enumerate(L) if key in l); t = []
    for l in L[i + 4:]:
        if not l.startswith("|"): break
        t.append([c.strip() for c in l.strip("|").split("|")])
    pis = [0, 10, 25, 50, 75, 100]; letters = {"3": "VE3", "4": "VE4", "f": "fr80_q05", "n": "P7s_native", "u": "P3b_ungated", "s": "P7s_stop", "d": "discern_literal"}
    for yi, r in enumerate(t):
        for xi, c in enumerate(r[1:]):
            k = letters[c.replace("~", "")]; ax.add_patch(plt.Rectangle((xi, yi), 1, 1, color=COL[k], alpha=0.35 if "~" in c else 0.9, lw=0)); ax.text(xi + .5, yi + .5, c, ha="center", va="center", fontsize=6.5, color="white" if "~" not in c else "black")
    ax.set_xlim(0, 6); ax.set_ylim(len(t), 0); ax.set_xticks(np.arange(6) + .5); ax.set_xticklabels([f"{p}%" for p in pis]); ax.set_yticks(np.arange(len(t)) + .5); ax.set_yticklabels([r[0] for r in t])
    ax.set_xlabel("probability that the promotion later reverses"); ax.set_ylabel(lab); ax.spines[:].set_visible(False); ax.tick_params(length=0)
h = [plt.Rectangle((0, 0), 1, 1, color=COL[k]) for k in ["VE4", "fr80_q05", "P7s_native", "P3b_ungated", "P7s_stop", "discern_literal"]]
fig.legend(h, ["VE4", "front reserve", "P7s native", "ungated", "stop", "DISCERN-literal"], ncol=6, frameon=False, fontsize=6, loc="lower center", bbox_to_anchor=(0.5, -0.12))
fig.savefig(OUT / "fig4_regime_map.pdf"); plt.close(fig); print("ok")
