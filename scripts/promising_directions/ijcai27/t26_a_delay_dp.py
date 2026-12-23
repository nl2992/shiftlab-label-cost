"""T26-A: execute the stored zero-delay DP policy under delay 24 events (stale belief), on the T07 worlds. See T26_PREREGISTRATION.md section A."""
import gzip, itertools, json, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dp_core as d, dp_grid as g  # noqa: E402
import t07_arms as T  # noqa: E402
ROOT = Path(__file__).resolve().parents[3]


def replay_delay(m, act, Z, cl, pos, delay):
    H, h = m.H, m.hazard
    z, r, cost, labels = h, m.B, 0.0, 0
    inc = 1.0 - cl
    tail = np.concatenate([np.cumsum(inc[::-1])[::-1], [0.0]])
    pend = []   # (arrival step, lose)
    nz = len(Z) - 1
    for t in range(H):
        # arrivals first: labels whose event position + delay <= this step's event position
        keep = []
        for (arr_ev, lose) in pend:
            if arr_ev <= pos[t]:
                den = z * m.q1 + (1 - z) * m.q0 if lose else z * (1 - m.q1) + (1 - z) * (1 - m.q0)
                z = z * (m.q1 if lose else 1 - m.q1) / max(den, 1e-300)
            else:
                keep.append((arr_ev, lose))
        pend = keep
        a = act[t, r, int(np.clip(round(z * nz), 0, nz))] if r >= 0 else 0
        if a == 2:
            return cost + m.cs + tail[t], labels, t
        cost += cl[t]
        if a == 1 and r > 0:
            cost += m.cq; labels += 1; r -= 1
            pend.append((pos[t] + delay, bool(cl[t])))
        z = z + (1 - z) * h
    return cost, labels, -1


def cell(a):
    pi, p1, N = a
    m = d.Model(H=T.H, B=T.B, pi=pi, q0=T.Q0, q1=1 - p1, cq=T.CQ, cs=T.CS, D=1)
    _, act, Z = g.solve(m, 0.0, 801)
    c, lab, rb = [], [], []
    for i in range(N):
        l, k, _, cl = T.make_world(pi, p1, 148000 + i)
        pos = np.flatnonzero(np.asarray(l).sum(1) > 0)
        x = replay_delay(m, act, Z, cl.astype(float), pos, T.DELAY)
        c.append(x[0]); lab.append(x[1]); rb.append(x[2])
    return dict(pi=pi, p1=p1, cost=c, labels=lab, rolled_at=rb)


if __name__ == "__main__":
    N = 500
    cells = [(pi, p1, N) for pi, p1 in itertools.product((0.05, 0.25, 0.5), (0.15, 0.30, 0.40))]
    with Pool(9) as p:
        res = p.map(cell, cells)
    (ROOT / "docs/promising_directions/ijcai27/T26_A_DELAY_DP.json").write_text(json.dumps(res))
    paired = {(r["pi"], r["p1"]): r for r in json.load(open(ROOT / "docs/promising_directions/ijcai27/T07_DP_PAIRED.json"))}
    arms = {}
    for line in gzip.open(ROOT / "docs/promising_directions/ijcai27/T07_ARMS.jsonl.gz", "rt"):
        r = json.loads(line); arms[(r["arm"], r["pi"], r["p1"], r["i"])] = r["cost"]
    L = ["# T26-A zero-delay optimum executed under delay 24 (stale belief), T07 worlds, 500 per cell", "",
         "| pi | p1 | label-free | DP zero-delay | DP under delay | VE5b | retained R | VE5b share of (label-free - degraded DP) | labels (degraded) | rollbacks |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in res:
        key = (r["pi"], r["p1"]); lf = np.array([arms[("labelfree", *key, i)] for i in range(N)]); ve = np.array([arms[("VE5b", *key, i)] for i in range(N)])
        dp = np.array(paired[key]["cost"]); dd = np.array(r["cost"])
        gain0 = (lf - dp).mean(); gaind = (lf - dd).mean()
        R = gaind / gain0 if gain0 > 1e-9 else float("nan")
        sh = (lf - ve).mean() / gaind if abs(gaind) > 1e-9 else float("nan")
        rbk = np.mean(np.array(r["rolled_at"]) >= 0)
        L.append(f"| {key[0]} | {key[1]} | {lf.mean():.1f} | {dp.mean():.1f} | {dd.mean():.1f} | {ve.mean():.1f} | {R:.2f} (gain0 {gain0:.1f}) | {sh:.2f} (gain {gaind:.1f}) | {np.mean(r['labels']):.1f} | {rbk:.2f} |")
    (ROOT / "docs/promising_directions/ijcai27/T26_A_DELAY_DP.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
