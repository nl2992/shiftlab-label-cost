"""T18: figures and tables of the rewritten manuscript, built from committed result files (docs/promising_directions/ijcai27 and confirmation). Vector PDF; numbers in tables come from the files, not from the text."""
import gzip
import json
import re
from collections import defaultdict
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "docs/promising_directions/ijcai27"
OUT = Path(__file__).parent / "figures"
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"], "font.size": 7.5, "axes.linewidth": 0.6,
                     "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42, "savefig.bbox": "tight"})
C = {"VE5b": "#c0392b", "VE4": "#e67e22", "DECuSum": "#7f8c8d", "NativeDECuSum": "#2980b9", "Periodic": "#8e44ad", "Stop": "#2c3e50", "O_onset": "#16a085", "VE3": "#f1c40f", "DISCERNmon": "#95a5a6", "Windowed": "#bdc3c7", "VE6": "#d35400"}

# ---- F1 schematic
fig, ax = plt.subplots(figsize=(3.3, 1.35)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 4)
def box(x, w, t, fc):
    ax.add_patch(FancyBboxPatch((x, 1.9), w, 1.3, boxstyle="round,pad=0.04", fc=fc, ec="#333", lw=0.6)); ax.text(x + w / 2, 2.55, t, ha="center", va="center", fontsize=6.2)
box(0.1, 2.3, "certified\npromotion", "#dfe6e9"); box(3.0, 3.6, "monitoring reserve:\nbuy labels, delay $D$", "#fadbd8"); box(7.2, 2.6, "roll back\n(cost $c_s$)", "#d5f5e3")
for a, b in ((2.5, 3.0), (6.7, 7.2)): ax.add_patch(FancyArrowPatch((a, 2.55), (b, 2.55), arrowstyle="-|>", mutation_scale=7, lw=0.6))
ax.text(4.8, 1.2, "e-process $W_t\\geq1/\\alpha$ (level $\\alpha$ under the full-past null)", ha="center", fontsize=5.8)
ax.text(4.8, 0.45, "labels cost $c_q$; budget $B$; economic bound: Sec. 5, DP benchmark: Sec. 7", ha="center", fontsize=5.8)
fig.savefig(OUT / "fig_schematic.pdf"); plt.close(fig)

# ---- F2 economic feasibility
T1 = json.load(open(D / "T01_BREAKEVEN.json"))["q0=0.5"]
fig, ax = plt.subplots(figsize=(3.3, 2.2))
for H, c in ((300, "#c0392b"), (1000, "#e67e22"), (3000, "#2980b9")):
    r = [x for x in T1 if x["H"] == H]; pis = [x["pi"] for x in r]
    ax.plot(pis, [x["new_any_P"] for x in r], "o-", color=c, ms=3, lw=1, label=f"any monitor, $H$={H}")
    ax.plot(pis, [min(x["label_free"], 1) for x in r], "--", color=c, lw=0.7)
ax.set_xlabel("reversal prevalence $\\pi$"); ax.set_ylabel("smallest reversal strength $\\Delta=2q_1-1$"); ax.set_xscale("log"); ax.set_ylim(0, 0.6)
ax.plot([], [], "k--", lw=0.7, label="label-free break-even"); ax.legend(fontsize=5.5, frameon=False, loc="upper right")
ax.axvspan(0.021, 0.17, color="#f5b7b1", alpha=0.35, lw=0); ax.text(0.06, 0.02, "natural drift\n(11 families, 95% CI)", fontsize=5.3, ha="center")
fig.savefig(OUT / "fig_econ.pdf"); plt.close(fig)

# ---- T10 data
by = defaultdict(dict)
for l in gzip.open(D / "T10_RUNS.jsonl.gz", "rt"):
    r = json.loads(l); by[(r["scn"], r["arm"])][r["seed"]] = r
def mean(scn, arm, f): return float(np.mean([x[f] for x in by[(scn, arm)].values()]))
def det(scn, arm):
    d = [x for x in by[(scn, arm)].values() if x["has_reversal"] and x["promoted"]]
    return float(np.mean([x["detected"] for x in d]))

# ---- F4 frontier
fig, axes = plt.subplots(1, 3, figsize=(7.0, 2.1), sharey=False)
for ax, (scn, ttl) in zip(axes, (("S03_strong_early", "early onset 500"), ("S04_strong_middle", "onset 1000"), ("S05_strong_late", "late onset 1500"))):
    for a in ("Stop", "DECuSum", "NativeDECuSum", "Periodic", "VE4", "VE5b", "VE6", "O_onset"):
        if a == "Stop": continue
        ax.plot(mean(scn, a, "labels"), det(scn, a), "o", color=C[a], ms=4); ax.annotate(a.replace("NativeDECuSum", "Native (no guarantee)").replace("DECuSum", "DE-CuSum"), (mean(scn, a, "labels"), det(scn, a)), fontsize=5, xytext=(2, 2), textcoords="offset points")
    ax.set_title(ttl, fontsize=7); ax.set_xlabel("labels used")
axes[0].set_ylabel("detection (promoted reversal worlds)")
plt.tight_layout(); fig.savefig(OUT / "fig_frontier.pdf"); plt.close(fig)

# ---- F5 natural vs spliced (from T12 table)
T12 = (D / "T12_FAMILY_EXCLUSION.md").read_text()
def eq_rows(ref):
    out, src = {}, None
    for line in T12.splitlines():
        m = re.match(r"## (\w+)", line)
        if m: src = m.group(1)
        if line.startswith(f"| {ref} |") and src:
            c = [x.strip() for x in line.strip("|").split("|")]
            mm = re.match(r"([+-][\d.]+) \[([+-][\d.]+|\+?nan), ([+-][\d.]+|\+?nan)\]", c[4])
            if mm: out[src] = (float(mm.group(1)), mm.group(2), mm.group(3), int(c[2]))
    return out
fig, axes = plt.subplots(1, 2, figsize=(3.3, 1.9), sharey=False)
for ax, ref in zip(axes, ("fr80_q05", "P7s_stop")):
    rr = eq_rows(ref); names = [s for s in ("spliced", "usp", "insects", "uci") if s in rr]
    if ref == "P7s_stop":
        mm = json.load(open(D / "T28_FIG.json")); rr = {k: (v[0], f"{v[1]:+.1f}", f"{v[2]:+.1f}", v[3]) for k, v in mm.items()}; names = [s for s in ("usp", "insects", "uci") if s in rr]
    for i, s in enumerate(names):
        v, lo, hi, nf = rr[s]
        ok = nf >= 3
        ax.errorbar(v, i, xerr=[[v - float(lo)], [float(hi) - v]] if ok else None, fmt="o" if ok else "o", mfc="#c0392b" if ok else "white", mec="#c0392b", color="#c0392b", ms=4, lw=0.8)
    ax.axvline(0, color="k", lw=0.5); ax.set_ylim(-0.6, len(names) - 0.4); ax.set_yticks(range(len(names))); ax.set_yticklabels([f"{n} ({rr[n][3]})" for n in names], fontsize=6)
    ax.set_title("vs front reserve" if ref == "fr80_q05" else "vs stop, same promotion", fontsize=6.5); ax.tick_params(labelsize=6); ax.set_xlabel("VE5b $-$ ref. (cost)", fontsize=6)
plt.tight_layout(); fig.savefig(OUT / "fig_natural.pdf"); plt.close(fig)

# ---- tables
arms_main = ["Stop", "VE4", "VE5b", "DECuSum", "NativeDECuSum", "O_onset"]
hdr = {"Stop": "stop", "VE4": "VE4", "VE5b": "VE5b", "DECuSum": "DE-CuSum", "NativeDECuSum": "Native", "O_onset": "oracle"}
scn_rows = [("S01_stable", "stable"), ("S02_weak_persistent", "weak persistent"), ("S03_strong_early", "strong, onset 500"), ("S04_strong_middle", "strong, onset 1000"), ("S05_strong_late", "strong, onset 1500"),
            ("S06_gradual", "gradual"), ("S07_temporary_recovery", "temporary"), ("S08_multiple_reversals", "multiple"), ("S09_uncertain_onset", "uncertain onset"),
            ("S10_long_fixed_budget", "long, fixed $B$"), ("S11_long_proportional_budget", "long, $B\\propto T$")]
t = ["\\begin{table}[t]\\centering\\footnotesize\\setlength{\\tabcolsep}{2.5pt}\\resizebox{\\columnwidth}{!}{\\begin{tabular}{l" + "r" * len(arms_main) + "r}\\toprule", "scenario & " + " & ".join(hdr[a] for a in arms_main) + " & Native fr.\\\\\\midrule"]
for s, nm in scn_rows:
    cs = {a: mean(s, a, "cost") for a in arms_main}; best = min(cs[a] for a in arms_main if a not in ("O_onset", "NativeDECuSum"))
    cells = [("\\textbf{%.0f}" % cs[a]) if (cs[a] == best and a not in ("O_onset", "NativeDECuSum")) else "%.0f" % cs[a] for a in arms_main]
    fr = float(np.mean([x["unnecessary_rb"] > 0 for x in by[(s, "NativeDECuSum")].values()]))
    t.append(nm + " & " + " & ".join(cells) + f" & {fr:.2f}\\\\")
t.append("\\bottomrule\\end{tabular}}\\caption{Frozen confirmation (seeds 147000--147499, 500 worlds per cell, fixed promotion): mean net cost. Bold: cheapest of the level-$\\alpha$ arms shown (oracle and native detector excluded); oracle: the onset-informed certified monitor. The last column is the share of worlds in which the native detector rolls back at an event without a reversal (after a recovery included); every level-$\\alpha$ arm has 0.00 in the stable world.}\\label{tab:final}\\end{table}")
open(Path(__file__).parent / "tables_t18_final.tex", "w").write("\n".join(t) + "\n")

# DP table (T07 paired)
rows = [json.loads(l) for l in gzip.open(D / "T07_ARMS.jsonl.gz", "rt")]
PAIR = {(r["pi"], r["p1"]): np.array(r["cost"]) for r in json.load(open(D / "T07_DP_PAIRED.json"))}
byc = defaultdict(dict)
for r in rows: byc[(r["pi"], r["p1"], r["arm"])][r["i"]] = r["cost"]
rng = np.random.default_rng(0)
t = ["\\begin{table}[t]\\centering\\footnotesize\\setlength{\\tabcolsep}{2.5pt}\\resizebox{\\columnwidth}{!}{\\begin{tabular}{llrrrrrl}\\toprule", "$\\pi$ & $p_1$ & label-free & DP & VE5b & VE4 & onset monitor & VE5b share of gain\\\\\\midrule"]
for pi, p1 in ((0.05, 0.15), (0.25, 0.15), (0.25, 0.30), (0.25, 0.40), (0.5, 0.15), (0.5, 0.30), (0.5, 0.40)):
    ids = sorted(byc[(pi, p1, "labelfree")]); lf = np.array([byc[(pi, p1, "labelfree")][i] for i in ids]); v5 = np.array([byc[(pi, p1, "VE5b")][i] for i in ids]); v4 = np.array([byc[(pi, p1, "VE4")][i] for i in ids]); oo = np.array([byc[(pi, p1, "O_onset")][i] for i in ids]); dp = PAIR[(pi, p1)][ids]
    num, den = lf - v5, lf - dp; bs = []
    for _ in range(2000):
        j = rng.integers(0, len(ids), len(ids)); bs.append(num[j].mean() / den[j].mean())
    lo, hi = np.percentile(bs, [2.5, 97.5]); thr = max(2 * den.std(ddof=1) / np.sqrt(len(ids)), 5.0)
    share = f"{num.mean() / den.mean():.2f} [{lo:.2f}, {hi:.2f}]" if den.mean() >= thr else "n.r."
    t.append(f"{pi} & {p1} & {lf.mean():.1f} & {dp.mean():.1f} & {v5.mean():.1f} & {v4.mean():.1f} & {oo.mean():.1f} & {share}\\\\")
t.append("\\bottomrule\\end{tabular}}\\caption{Stylised world ($H=500$ disagreements, $B=120$, $c_q=0.10$, $c_s=5$, $q_0=0.3$; 500 paired worlds): expected net cost of the best label-free policy, the zero-delay DP optimum, the delayed arms and the onset-informed certified monitor (onset-monitor column; not an optimum). The last column is VE5b's share of the label-free-to-DP gap with a 95\\% bootstrap interval; the two cells with $\\pi=0.05$ and $p_1\\in\\{0.3,0.4\\}$, whose gap is below $\\max(2\\,\\mathrm{SE},c_s)$, are omitted.}\\label{tab:dp}\\end{table}")
open(Path(__file__).parent / "tables_t18_dp.tex", "w").write("\n".join(t) + "\n")
print("ok")
