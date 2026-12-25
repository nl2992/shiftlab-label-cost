"""Figure 1: process schematic (promotion, label-gated monitoring with delayed labels, e-process rollback, what the paper establishes).
Wealth curves are a seeded simulation of the paper's rollback e-process (bet lambda=clip(-mhat,0,1/2), level alpha=0.05); illustrative, not a result."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Polygon, Ellipse
from matplotlib.colors import LinearSegmentedColormap

OUT = Path(__file__).parent / "figures"
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"], "mathtext.fontset": "dejavusans",
                     "pdf.fonttype": 42, "axes.linewidth": 0.7})
GREEN, BLUE, RED, GREY, PURP, AMB = "#dcebd0", "#cfe3f7", "#f6d2cf", "#e6e6e6", "#e5d8ec", "#fbecc4"
GREEN_D, BLUE_D, RED_D, GREY_D, PURP_D, AMB_D = "#3f7d3a", "#1f5fa8", "#b83a32", "#6b6b6b", "#6b3f86", "#9a7412"
INK = "#222222"


def wealth_path(rng, q, n, alpha=0.05, delay=6):
    """Adaptive-bet e-process on released disagreement labels; returns log10 wealth per step and crossing step."""
    W, hist, d_seen, out, cross = 1.0, [], [], [], None
    for t in range(n):
        d = -1 if rng.random() < q else 1  # -1: challenger loses the disagreement
        hist.append(d)
        if t >= delay:  # label released after the delay
            dd = hist[t - delay]
            m = np.sum(d_seen[-30:]) / (len(d_seen[-30:]) + 10) if d_seen else 0.0
            lam = float(np.clip(-m, 0, 0.5))
            W *= 1 - lam * dd
            d_seen.append(dd)
        out.append(W)
        if cross is None and W >= 1 / alpha:
            cross = t
    return np.array(out), cross


def grad_arrow(ax, x0, x1, y, c0, c1, h=1.5, hl=1.6):
    n = 24
    cm = LinearSegmentedColormap.from_list("g", [c0, c1])
    xs = np.linspace(x0, x1 - hl, n + 1)
    for i in range(n):
        ax.add_patch(Polygon([[xs[i], y - h / 2], [xs[i + 1], y - h / 2], [xs[i + 1], y + h / 2], [xs[i], y + h / 2]], fc=cm(i / n), ec="none", zorder=2))
    ax.add_patch(Polygon([[x1 - hl, y - h], [x1, y], [x1 - hl, y + h]], fc=c1, ec="none", zorder=2))


def rbox(ax, x, y, w, h, fc, ec, lw=0.9, r=1.0, z=1):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw, zorder=z))


fig = plt.figure(figsize=(7.0, 2.2))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 36.4); ax.axis("off")

# panel letters
for x, l in ((0.6, "a"), (47.3, "b"), (74.3, "c")):
    ax.text(x, 35.2, l, fontsize=13, fontweight="bold", va="top", color=INK)
ax.text(3.4, 35.0, "Monitor a promoted model with bought, delayed labels", fontsize=7.2, va="top", color=INK, fontweight="bold")
ax.text(50.0, 35.0, "Rollback e-process", fontsize=7.2, va="top", color=INK, fontweight="bold")
ax.text(77.0, 35.0, "What the paper establishes", fontsize=7.2, va="top", color=INK, fontweight="bold")

# ---------- panel a: timeline
rbox(ax, 1.0, 20.2, 8.6, 8.2, GREY, GREY_D); ax.text(5.3, 24.3, "incumbent\nserving", ha="center", va="center", fontsize=6.5, color=INK)
grad_arrow(ax, 9.9, 14.5, 24.3, "#bdbdbd", "#8a8a8a")
rbox(ax, 14.8, 20.2, 8.8, 8.2, GREEN, GREEN_D); ax.text(19.2, 24.3, "certificate\nfires", ha="center", va="center", fontsize=6.5, color=INK)
ax.text(19.2, 29.7, r"challenger promoted", ha="center", fontsize=6.2, color=GREEN_D, style="italic")
grad_arrow(ax, 23.9, 28.4, 24.3, "#a6cf93", "#d97f78")
# monitoring block
rbox(ax, 28.7, 13.0, 17.2, 18.0, "#fdf3f2", RED_D, lw=1.0, r=1.2)
ax.text(37.3, 29.0, "monitoring reserve", ha="center", fontsize=6.8, color=RED_D, fontweight="bold")
# event strip with disagreements
rng = np.random.default_rng(3)
ax.plot([29.8, 44.8], [24.9, 24.9], color="#999", lw=0.7, zorder=1)
xs = np.linspace(30.4, 44.3, 15)
dis = np.array([0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1], bool)
queried = np.array([0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0], bool)
for x, dd, qq in zip(xs, dis, queried):
    if dd:
        ax.add_patch(Ellipse((x, 24.9), 1.56, 1.56 * 1.16, fc="#ffffff" if not qq else RED_D, ec=RED_D, lw=0.7, zorder=3))
    else:
        ax.add_patch(Ellipse((x, 24.9), 0.9, 0.9 * 1.16, fc="#c9c9c9", ec="none", zorder=3))
ax.text(37.3, 27.3, "agree / disagree events", ha="center", fontsize=5.6, color=GREY_D)
ax.text(37.3, 22.3, r"coin $\kappa_t$ buys a label", ha="center", fontsize=5.9, color=INK)
ax.text(37.3, 20.7, r"price $c_q$, budget $B$", ha="center", fontsize=5.9, color=INK)
# delay chip
rbox(ax, 30.2, 14.3, 14.2, 4.3, AMB, AMB_D, lw=0.7, r=0.8)
ax.text(37.3, 16.45, r"labels arrive $D$ events late", ha="center", va="center", fontsize=5.9, color=INK)
ax.add_patch(FancyArrowPatch((37.3, 19.6), (37.3, 18.7), arrowstyle="-|>", mutation_scale=5, lw=0.6, color=AMB_D))
grad_arrow(ax, 46.2, 50.2, 24.3, "#d97f78", "#e6b6b1", h=1.3, hl=1.4) if False else None

# baseline strip under timeline
ax.add_patch(FancyArrowPatch((19.2, 19.6), (19.2, 9.8), arrowstyle="-", lw=0.7, color=GREY_D, ls=(0, (3, 2))))
rbox(ax, 1.0, 4.2, 27.0, 6.0, "#f3f3f3", GREY_D, lw=0.7, r=0.9)
ax.text(14.5, 7.2, "Stop: no labels after the verdict", ha="center", va="center", fontsize=6.2, color=GREY_D)
ax.text(1.2, 1.6, r"loss $g$ per event if a reversal goes unseen", fontsize=5.9, color=RED_D, style="italic")
# outcome fork from monitoring box
ax.add_patch(FancyArrowPatch((37.3, 12.9), (37.3, 10.0), arrowstyle="-|>", mutation_scale=6, lw=0.8, color=RED_D))
rbox(ax, 29.4, 4.2, 16.0, 5.6, GREEN, GREEN_D, lw=0.9, r=0.9)
ax.text(37.4, 7.0, r"roll back: pay $c_s$" "\n" r"when $W_t\geq1/\alpha$", ha="center", va="center", fontsize=5.9, color=INK)

# ---------- panel b: wealth curves
axb = fig.add_axes([0.512, 0.30, 0.205, 0.52])
n = 160
rs = np.random.default_rng(11)
best = None
for sd in range(40):
    r1 = np.random.default_rng(100 + sd); W1, c1 = wealth_path(r1, 0.72, n)
    if c1 is not None and 80 < c1 < 125:
        best = sd; break
W_rev, cross = wealth_path(np.random.default_rng(100 + (best or 0)), 0.72, n)
W_st1, _ = wealth_path(np.random.default_rng(201), 0.46, n)
W_st2, _ = wealth_path(np.random.default_rng(207), 0.46, n)
t = np.arange(n)
axb.axhspan(np.log10(20), 3.0, color="#fbe3e1", zorder=0, lw=0)
axb.axhline(np.log10(20), color=RED_D, lw=0.9, ls=(0, (4, 2)), zorder=1)
axb.plot(t, np.log10(W_st1), color="#8b8b8b", lw=1.0); axb.plot(t, np.log10(W_st2), color="#b5b5b5", lw=1.0)
axb.plot(t[: cross + 1], np.log10(W_rev[: cross + 1]), color=BLUE_D, lw=1.5)
axb.plot(t[cross:], np.log10(np.maximum(W_rev[cross:], 1e-3)), color=BLUE_D, lw=0.8, ls=":", alpha=0.0)
axb.scatter([cross], [np.log10(W_rev[cross])], s=26, color=RED_D, zorder=5, marker="*")
axb.text(cross, 1.55, "rollback", fontsize=6.2, color=RED_D, ha="center", va="bottom")
axb.text(n - 3, -0.97, "stable challenger", fontsize=5.9, color=GREY_D, ha="right")
axb.text(4, 1.36, "reversed from promotion", fontsize=5.9, color=BLUE_D, ha="left", va="bottom")
axb.set_xlim(0, n); axb.set_ylim(-1.1, 1.95)
axb.set_yticks([-1, 0, 1, np.log10(20)]); axb.set_yticklabels(["0.1", "1", "10", r"$1/\alpha$"], fontsize=5.9)
axb.get_yticklabels()[-1].set_color(RED_D)
axb.set_xticks([0, 80, 160]); axb.set_xticklabels(["0", "80", "160"], fontsize=5.9)
axb.set_xlabel("disagreement steps after promotion", fontsize=6.2, labelpad=1.5)
axb.set_ylabel(r"wealth $W_t$ (log scale)", fontsize=6.2, labelpad=1)
for s in ("top", "right"):
    axb.spines[s].set_visible(False)
axb.tick_params(length=2, width=0.5, pad=1.2)
ax.text(59.6, 5.6, r"level $\alpha$ under the full-past null (Thm 1)", ha="center", fontsize=5.9, color=INK, style="italic")
ax.text(59.6, 3.7, r"for any predictable acquisition rule", ha="center", fontsize=5.9, color=INK, style="italic")
ax.text(59.6, 1.8, r"Ville: stable curves cross with prob. $\leq\alpha$", ha="center", fontsize=5.9, color=INK, style="italic")
grad_arrow(ax, 45.6, 48.4, 24.3, "#d97f78", "#9fc3e8", h=1.2, hl=1.2)

# ---------- panel c: result tiles
tiles = [
    (GREEN, GREEN_D, "Validity", r"level $\alpha$ under delay;" "\n" r"class-wise, weaker null"),
    (BLUE, BLUE_D, "Necessary condition", "when no monitor can pay (Wald);" "\n" "burst-policy lower bound"),
    (PURP, PURP_D, "Optimal benchmark", "dynamic program; VE5b gets" "\n" "0.47 to 0.78 of its gain"),
    (AMB, AMB_D, "Audit", r"reversals in 6.3% of 379" "\n" r"episodes, below $\pi^*=0.28$"),
]
y = 31.8
for fc, ec, head, body in tiles:
    rbox(ax, 74.6, y - 6.4, 25.0, 7.2, fc, ec, lw=0.9, r=1.0)
    ax.text(75.9, y + 0.3, head, fontsize=6.2, fontweight="bold", color=ec, va="top")
    ax.text(75.9, y - 1.9, body, fontsize=5.9, color=INK, va="top", linespacing=1.25)
    y -= 8.2
ax.add_patch(FancyArrowPatch((72.4, 17.0), (74.2, 17.0), arrowstyle="-|>", mutation_scale=7, lw=0.9, color="#666"))

fig.savefig(OUT / "fig1_process.pdf")
print("ok")
