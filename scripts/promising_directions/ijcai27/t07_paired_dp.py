"""T07 follow-up: replay the stored zero-delay DP policy (B2 = B3 here, mu = 0) on each T07 world, so that DP, label-free and every arm are paired per world.
Realised losses: staying costs the challenger's realised loss, a label costs c_q and updates the belief with the realised challenger loss, rollback costs c_s plus
the incumbent's realised losses for the remaining steps (the same accounting as the analytic arms in t07_arms.py). Output: T07_DP_PAIRED.json (per-cell per-world costs)."""
import itertools
import json
import sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dp_core as d, dp_grid as g  # noqa: E402
import t07_arms as T  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]


def replay(m, act, Z, cl):
    H, h = m.H, m.hazard
    z, r, cost, labels = h, m.B, 0.0, 0
    inc = 1.0 - cl
    tail = np.concatenate([np.cumsum(inc[::-1])[::-1], [0.0]])
    for t in range(H):
        a = act[t][r, int(np.clip(round(z * (len(Z) - 1)), 0, len(Z) - 1))] if False else act[t, r, int(np.clip(round(z * (len(Z) - 1)), 0, len(Z) - 1))]
        if a == 2:
            return cost + m.cs + tail[t], labels, t
        cost += cl[t]
        if a == 1:
            cost += m.cq; labels += 1; r -= 1
            lose = bool(cl[t])
            den = z * m.q1 + (1 - z) * m.q0 if lose else z * (1 - m.q1) + (1 - z) * (1 - m.q0)
            z = z * (m.q1 if lose else 1 - m.q1) / max(den, 1e-300)
        z = z + (1 - z) * h
    return cost, labels, -1


def cell(a):
    pi, p1, N = a
    m = d.Model(H=T.H, B=T.B, pi=pi, q0=T.Q0, q1=1 - p1, cq=T.CQ, cs=T.CS, D=1)
    _, act, Z = g.solve(m, 0.0, 801)
    c, lab, rb = [], [], []
    for i in range(N):
        _, k, _, cl = T.make_world(pi, p1, 148000 + i)
        x = replay(m, act, Z, cl.astype(float))
        c.append(x[0]); lab.append(x[1]); rb.append(x[2])
    return dict(pi=pi, p1=p1, cost=c, labels=lab, rolled_at=rb)


if __name__ == "__main__":
    N = 500
    with Pool(6) as p:
        res = p.map(cell, [(pi, p1, N) for pi, p1 in itertools.product((0.05, 0.25, 0.5, 1.0), (0.15, 0.30, 0.40))])
    (ROOT / "docs/promising_directions/ijcai27/T07_DP_PAIRED.json").write_text(json.dumps(res))
    for r in res:
        print(r["pi"], r["p1"], round(float(np.mean(r["cost"])), 1), round(float(np.mean(r["labels"])), 1))
