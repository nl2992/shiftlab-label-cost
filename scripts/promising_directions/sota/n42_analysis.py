"""P2-42 analysis: python n42_analysis.py runs/n42_dev.jsonl > P2_42_RESULTS.md (also writes P2_42_map.png)"""
import json, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
SUF = sys.argv[2] if len(sys.argv) > 2 else ""
rows = [json.loads(l) for l in open(sys.argv[1])]
POL = ["VE3", "VE4", "fr_q05", "P7s_native", "P3b_ungated", "P7s_stop", "discern_literal"]
PIS = [0.0, 0.10, 0.25, 0.50, 0.75, 1.0]
CENTRAL = dict(adv=0.4, T=2000, B=200, delay=24, price=0.10)
SW = {"adv": [0.05, 0.1, 0.2, 0.4, 0.6], "T": [250, 500, 1000, 2000], "B": [50, 100, 200, 400, 800], "delay": [1, 5, 24, 50, 100], "price": [0.01, 0.05, 0.10, 0.25, 0.50]}
D = {}
for r in rows:
    D.setdefault((r["adv"], r["T"], r["B"], r["delay"], r["price"], r["kind"], r["arm"]), {})[r["seed"]] = r["cost"]
key = lambda c: (c["adv"], c["T"], c["B"], c["delay"], c["price"])
def mixture(c, pol, pi):
    k = key(c); a, b = D[k + ("step", pol)], D[k + ("stable", pol)]
    s = sorted(set(a) & set(b))
    return np.array([pi * a[x] + (1 - pi) * b[x] for x in s]), s
def best(c, pi):
    cost = {p: mixture(c, p, pi)[0] for p in POL}
    mean = {p: v.mean() for p, v in cost.items()}
    b = min(mean, key=mean.get)
    # tie if the runner-up is within 1 paired SE of the best
    ties = [p for p in POL if p != b and (cost[p] - cost[b]).mean() < (cost[p] - cost[b]).std(ddof=1) / np.sqrt(len(cost[b]))]
    return b, ties, mean
sym = {"VE3": "3", "VE4": "4", "fr_q05": "f", "P7s_native": "n", "P3b_ungated": "u", "P7s_stop": "s", "discern_literal": "d"}
out = ["# P2-42 regime map (dev worlds 100000-100099; 100 pure-reversal + 100 pure-stable worlds per configuration)\n",
       "Mixture cost(pi) = pi * C_reversal + (1 - pi) * C_stable. Letters: 3 = VE3, 4 = VE4, f = front reserve, n = P7s native, u = ungated P3b, s = stop-at-verdict, d = DISCERN-literal; a '~' marks a tie (runner-up within 1 paired SE). Rows: factor value; columns: reversal probability pi.\n"]
changes = []
tab = {}
for f, vals in SW.items():
    out.append("## Preferred policy vs %s (other factors at central values)\n\n| %s | " % (f, f) + " | ".join("pi=%d%%" % (100 * p) for p in PIS) + " |\n|" + "---|" * (len(PIS) + 1))
    prev = None
    for v in vals:
        c = dict(CENTRAL); c[f] = v
        cells = []
        for p in PIS:
            b, ties, _ = best(c, p); cells.append(sym[b] + ("~" if ties else "")); tab[(f, v, p)] = b
        out.append("| %s | " % v + " | ".join(cells) + " |")
        if prev is not None:
            for p, (x, y) in zip(PIS, zip(prev, [tab[(f, v, q)] for q in PIS])):
                if x != y: changes.append((f, vals[vals.index(v) - 1], v, p, x, y))
        prev = [tab[(f, v, q)] for q in PIS]
    out.append("")
out.append("## Break-even reversal probability pi* (monitoring policy cheaper than the reference for pi >= pi*), central configuration\n\n| policy | vs stop-at-verdict (s) | vs front reserve (f) | vs DISCERN-literal (d) |\n|---|---|---|---|")
def breakeven(pol, ref, c):
    k = key(c); ar, as_ = np.mean(list(D[k + ("step", pol)].values())), np.mean(list(D[k + ("stable", pol)].values()))
    br, bs = np.mean(list(D[k + ("step", ref)].values())), np.mean(list(D[k + ("stable", ref)].values()))
    dr, ds = ar - br, as_ - bs                       # cost difference in reversal and stable worlds (pol - ref)
    if dr == ds: return "n/a"
    pi = -ds / (dr - ds)                              # pi*dr + (1-pi)*ds = 0
    if 0 <= pi <= 1: return "%.2f" % pi
    return "never (always %s)" % ("cheaper" if ds + pi * 0 < 0 and dr < 0 else "dearer" if ds > 0 and dr > 0 else "mixed")
for p in ("VE3", "VE4", "P7s_native", "P3b_ungated"):
    out.append("| %s | %s | %s | %s |" % (p, breakeven(p, "P7s_stop", CENTRAL), breakeven(p, "fr_q05", CENTRAL), breakeven(p, "discern_literal", CENTRAL)))
out.append("\n## Where the preferred policy changes between neighbouring sweep values (cells for a targeted validation follow-up)\n")
out += ["- %s: %s -> %s at pi=%d%%: %s -> %s" % (f, a, b, 100 * p, x, y) for f, a, b, p, x, y in changes]
# monitoring-pays region
pays = [(f, v, p) for (f, v, p), b in tab.items() if b in ("VE3", "VE4")]
out.append("\n## Monitoring-pays region (VE3 or VE4 preferred): %d of %d sweep cells\n" % (len(pays), len(tab)))
for f in SW:
    cells = sorted({(v, int(100 * p)) for (ff, v, p) in pays if ff == f})
    out.append("- %s: %s" % (f, ", ".join("%s@pi=%d%%" % c for c in cells) if cells else "none"))
(HERE.parents[2] / f"docs/promising_directions/sota/P2_42_RESULTS_tables{SUF}.md").write_text("\n".join(out))  # temporary; the results file wraps it
json.dump({"%s|%s|%s" % k: v for k, v in tab.items()}, open(HERE.parents[2] / f"docs/promising_directions/sota/runs/p2_42_tab{SUF}.json", "w"))
print("\n".join(out))
try:
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.colors import ListedColormap
    names = list(sym); cmap = ListedColormap(["#2a9d8f", "#264653", "#e9c46a", "#e76f51", "#8d99ae", "#f4a261", "#6d597a"])
    fig, axs = plt.subplots(1, 5, figsize=(20, 3.6))
    for ax, (f, vals) in zip(axs, SW.items()):
        Z = np.array([[names.index(tab[(f, v, p)]) for p in PIS] for v in vals])
        ax.imshow(Z, cmap=cmap, vmin=0, vmax=len(names) - 1, aspect="auto", origin="lower")
        ax.set_xticks(range(len(PIS))); ax.set_xticklabels(["%d" % (100 * p) for p in PIS]); ax.set_yticks(range(len(vals))); ax.set_yticklabels(vals)
        ax.set_xlabel("reversal probability (%)"); ax.set_title(f)
        for i, v in enumerate(vals):
            for j, p in enumerate(PIS): ax.text(j, i, sym[tab[(f, v, p)]], ha="center", va="center", color="white", fontsize=9)
    fig.suptitle("Preferred policy (3 VE3, 4 VE4, f front reserve, n P7s native, u ungated, s stop, d DISCERN-literal); dev worlds"); fig.tight_layout()
    fig.savefig(HERE.parents[2] / f"docs/promising_directions/sota/P2_42_map{SUF}.png", dpi=130)
except Exception as e:
    print("figure failed", e)
