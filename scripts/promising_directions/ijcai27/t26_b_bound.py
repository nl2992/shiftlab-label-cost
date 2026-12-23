"""T26-B: necessary condition at the synthetic prices, value-of-labels form, and a check against the T07 level-alpha arms. See T26_PREREGISTRATION.md section B."""
import gzip, json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t01_economic_bound as E  # noqa: E402
ROOT = Path(__file__).resolve().parents[3]
LEVEL = ("VE3", "VE4", "VE5b", "VE6", "Periodic", "DISCERNmon", "DECuSum")
H_EV, Q0, N = 2000, 0.3, 500
rows = {}
for line in gzip.open(ROOT / "docs/promising_directions/ijcai27/T07_ARMS.jsonl.gz", "rt"):
    r = json.loads(line); rows[(r["arm"], r["pi"], r["p1"], r["i"])] = r["cost"]
L = ["# T26-B necessary condition at c_q 0.10, c_s 5, rho 0.25, D 24, alpha 0.05, H = 2000 events, q0 0.3", "",
     "| pi | p1 | bound on saving over Stop | label-free part | value-of-labels part (bound - label-free) | best arm | its saving +- SE | violation |", "|---|---|---|---|---|---|---|---|"]
viol = []
for pi in (0.05, 0.25, 0.5):
    for p1 in (0.15, 0.30, 0.40):
        v, P, a = E.best_advantage(pi, H_EV, Q0, 1 - p1, alpha=0.05, c_q=0.10)
        lf = E.label_free_value(pi, H_EV, 1 - p1, alpha=0.05)
        stop = np.array([rows[("stop", pi, p1, i)] for i in range(N)])
        best = None
        for arm in LEVEL:
            x = stop - np.array([rows[(arm, pi, p1, i)] for i in range(N)])
            m, se = x.mean(), x.std(ddof=1) / np.sqrt(N)
            if best is None or m > best[1]: best = (arm, m, se)
        bad = best[1] > v + 2 * best[2]
        if bad: viol.append((pi, p1, best))
        L.append(f"| {pi} | {p1} | {v:.1f} | {lf:.1f} | {max(v - lf, 0):.1f} | {best[0]} | {best[1]:.1f} +- {best[2]:.1f} | {'YES' if bad else 'no'} |")
L += ["", f"Violations (arm saving above bound + 2 SE): {len(viol)}"]
(ROOT / "docs/promising_directions/ijcai27/T26_B_BOUND.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
