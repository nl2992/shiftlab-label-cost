"""Reversal-economics figures from the reversal analysis JSON (semi-synthetic controlled reversals).

Usage: python paper/b3_plus/figures/make_reversal_figures.py RESULTS.json OUTDIR [--tag "development split"]
Writes fig_reversal_detection, fig_monitoring_frontier, fig_detection_delay (pdf + png) to OUTDIR.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from matplotlib.ticker import NullFormatter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from style import PALETTE, apply_style, plt  # noqa: E402

STREAM_LABEL = {"air_Dingling": "air quality", "bike_hour": "bike demand", "elec_MT_002": "electricity",
                "openml_ldpa": "OpenML-LDPA", "rialto": "Rialto"}
ARM_STYLE = {
    "P3b": ("Ungated (P3b)", PALETTE["blue_main"], "o"),
    "P7s": ("Settled gate (P7s)", PALETTE["red_strong"], "s"),
    "P7s_global_fork": ("P7s, global alpha (fork)", PALETTE["violet"], "^"),
    "fixed_0.05": ("Fixed 0.05", PALETTE["grey"], "v"),
    "fixed_0.2": ("Fixed 0.20", PALETTE["teal"], "D"),
}
FLOORS = ["fixed_0.01", "fixed_0.025", "fixed_0.05", "fixed_0.1", "fixed_0.2"]
FLOOR_X = [0.01, 0.025, 0.05, 0.10, 0.20]


def save(fig, outdir, name):
    for ext in ("pdf", "png"):
        fig.savefig(Path(outdir) / f"{name}.{ext}", bbox_inches="tight")
    plt.close(fig)


def fig_detection(r, outdir, tag):
    streams = r["meta"]["streams"]
    arms = ["P3b", "P7s", "P7s_global_fork", "fixed_0.05", "fixed_0.2"]
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.7), gridspec_kw={"width_ratios": [1.5, 1]})
    w = 0.16
    for i, arm in enumerate(arms):
        y = [r["cells"][s]["0.5"]["0.8"][arm]["detected"] if arm in r["cells"][s]["0.5"]["0.8"] else np.nan for s in streams]
        a.bar(np.arange(len(streams)) + (i - 2) * w, y, w, color=ARM_STYLE[arm][1], label=ARM_STYLE[arm][0])
    a.axhline(0.8, color=PALETTE["dark"], lw=0.7, ls=":")
    a.text(-0.45, 0.81, "80% target", ha="left", va="bottom", fontsize=7)
    a.set_xticks(range(len(streams)), [STREAM_LABEL[s] for s in streams], rotation=20, ha="right")
    a.set_ylabel("Reversal detected before episode end")
    a.set_title("(a) Moderate reversal, onset at 50% of horizon")
    a.set_ylim(0, 1)
    a.legend(ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.30), fontsize=6.5)
    for arm in ("P3b", "P7s", "fixed_0.2"):
        ys = []
        for rho in r["meta"]["rhos"]:
            v = [r["cells"][s][rho]["1.0"][arm]["detected"] for s in streams if arm in r["cells"][s][rho]["1.0"]]
            ys.append(np.mean(v))
        b.plot([float(x) for x in r["meta"]["rhos"]], ys, marker=ARM_STYLE[arm][2], color=ARM_STYLE[arm][1], label=ARM_STYLE[arm][0])
    b.set_xlabel("Reversal onset (share of post-promotion horizon)")
    b.set_ylabel("Detected (mean over streams)")
    b.set_title("(b) Full reversal")
    b.set_ylim(0, 1)
    fig.suptitle(f"Semi-synthetic controlled reversals on real streams ({tag})", fontsize=8, y=1.03)
    save(fig, outdir, "fig_reversal_detection")


def fig_frontier(r, outdir, tag):
    streams = r["meta"]["streams"]
    rhos, phis = r["meta"]["rhos"], r["meta"]["phis"]
    fig, axes = plt.subplots(2, len(streams), figsize=(7.4, 3.6), sharex=True, sharey=True)
    for row, arm in enumerate(["P3b", "P7s"]):
        for col, s in enumerate(streams):
            ax = axes[row, col]
            mat = np.full((len(rhos), len(phis)), np.nan)
            txt = [[""] * len(phis) for _ in rhos]
            for i, rho in enumerate(rhos):
                for j, phi in enumerate(phis):
                    v = r["value"][s][rho][phi].get(arm, {}).get("0.05")
                    if v is None:
                        txt[i][j] = "n/a"
                    elif v["pi_star"] is None:
                        txt[i][j] = "never"
                        mat[i, j] = 1.0
                    else:
                        mat[i, j] = min(v["pi_star"], 1.0)
                        txt[i][j] = f"{v['pi_star']:.2f}"
            ax.imshow(mat, vmin=0, vmax=1, cmap="Blues_r", aspect="auto")
            for i in range(len(rhos)):
                for j in range(len(phis)):
                    col_t = "white" if (not np.isnan(mat[i, j]) and mat[i, j] < 0.45) else PALETTE["dark"]
                    ax.text(j, i, txt[i][j], ha="center", va="center", fontsize=6.2, color=col_t)
            ax.set_xticks(range(len(phis)), [f"{float(p):.2f}" for p in phis])
            ax.set_yticks(range(len(rhos)), [f"{float(x):.2f}" for x in rhos])
            if row == 0:
                ax.set_title(STREAM_LABEL[s], fontsize=7.5)
            if col == 0:
                ax.set_ylabel(f"{ARM_STYLE[arm][0]}\nonset")
            if row == 1:
                ax.set_xlabel("swap fraction")
    fig.suptitle(f"Break-even reversal probability (dark = monitoring pays at low risk; 'never' = does not pay), {tag}", fontsize=8, y=1.02)
    save(fig, outdir, "fig_monitoring_frontier")


def fig_delay(r, outdir, tag):
    streams = r["meta"]["streams"]
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.7))
    cm = [PALETTE["blue_main"], PALETTE["red_strong"], PALETTE["teal"], PALETTE["violet"], PALETTE["grey"]]
    for c, s in zip(cm, streams):
        d = [r["cells"][s]["0.5"]["1.0"][f]["delay"] / (r["cells"][s]["0.5"]["1.0"]["stop"]["delay"]) for f in FLOORS]
        a.plot(FLOOR_X, d, marker="o", color=c, label=STREAM_LABEL[s])
    a.set_xscale("log")
    a.set_xticks(FLOOR_X, [f"{x:g}" for x in FLOOR_X])
    a.xaxis.set_minor_formatter(NullFormatter())
    a.set_xlabel("Fixed monitoring floor")
    a.set_ylabel("Restricted detection delay\n(relative to no monitoring)")
    a.set_title("(a) Delay against the fixed floor")
    a.legend(fontsize=6.5)
    hs = [25, 50, 100, 200, 400, 800]
    for arm in ("P3b", "P7s", "fixed_0.2"):
        y = [np.mean([r["cells"][s]["0.5"]["1.0"][arm][f"det_within_{h}"] for s in streams]) for h in hs]
        b.plot(hs, y, marker=ARM_STYLE[arm][2], color=ARM_STYLE[arm][1], label=ARM_STYLE[arm][0])
    b.set_xscale("log")
    b.set_xticks(hs, [str(h) for h in hs])
    b.xaxis.set_minor_formatter(NullFormatter())
    b.set_xlabel("Events after reversal onset")
    b.set_ylabel("Detected within h events (mean)")
    b.set_title("(b) Detection by horizon, full reversal")
    b.legend(fontsize=6.5)
    fig.suptitle(f"Detection delay ({tag})", fontsize=8, y=1.03)
    save(fig, outdir, "fig_detection_delay")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("results", type=Path)
    ap.add_argument("outdir", type=Path)
    ap.add_argument("--tag", default="development split")
    a = ap.parse_args()
    r = json.loads(a.results.read_text())
    a.outdir.mkdir(parents=True, exist_ok=True)
    apply_style()
    fig_detection(r, a.outdir, a.tag)
    fig_frontier(r, a.outdir, a.tag)
    fig_delay(r, a.outdir, a.tag)
    print("wrote", sorted(p.name for p in a.outdir.iterdir()))


if __name__ == "__main__":
    main()
