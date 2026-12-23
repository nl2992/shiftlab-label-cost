"""T29 per T29_PREREGISTRATION.md. Re-parameterises the T07 world machinery (module globals) to the audit regime."""
import gzip, itertools, json, sys
import multiprocessing as mp
Pool = mp.get_context("fork").Pool
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dp_core as d, dp_grid as g  # noqa: E402
import t07_arms as T  # noqa: E402
import t26_a_delay_dp as A  # noqa: E402
ROOT = Path(__file__).resolve().parents[3]
CQ, CS, Q0, B, DELAY, N = 0.05, 5.0, 0.5, 200, 24, 500
POLICY = {}


def setp(H):
    T.T, T.H, T.B, T.CQ, T.CS, T.Q0, T.DELAY = 4 * H, H, B, CQ, CS, Q0, DELAY
    T.MU0 = 1.0 - 2.0 * Q0


def dp_cell(a):
    pi, p1, H = a
    setp(H)
    m = d.Model(H=H, B=B, pi=pi, q0=Q0, q1=1 - p1, cq=CQ, cs=CS, D=1)
    _, act, Z = g.solve(m, 0.0, 801)
    k = d.blind_best(m)[1]
    return (pi, p1, H), (act, Z, k, m)


def world(a):
    (pi, p1, H), i = a
    setp(H)
    act, Z, kb, m = POLICY[(pi, p1, H)]
    seed = 161000 + i
    l, k, t0, cl = T.make_world(pi, p1, seed)
    ch = cl.astype(float); inc = 1.0 - ch
    pos = np.flatnonzero(np.asarray(l).sum(1) > 0)
    r = dict(pi=pi, p1=p1, H=H, i=i, k=k, stop=float(ch.sum()),
             labelfree=float(ch[:kb].sum() + (CS + inc[kb:].sum() if kb < H else 0.0)))
    r["dp0"] = float(A.replay_delay(m, act, Z, ch, pos, 0)[0])
    r["dp24"] = float(A.replay_delay(m, act, Z, ch, pos, DELAY)[0])
    for arm in ("VE5b", "VE4", "DECuSum"):
        r[arm] = float(T.run_arm(arm, pi, p1, i, seed0=161000)["cost"])
    return r


if __name__ == "__main__":
    cells = [(pi, 0.365, H) for pi in (0.02, 0.04, 0.063, 0.10, 0.17, 0.25) for H in (700, 850)] + [(pi, 0.30, 850) for pi in (0.063, 0.17, 0.25)]
    with Pool(9) as p:
        for key, v in p.imap_unordered(dp_cell, cells): POLICY[key] = v
    print("dp solved", flush=True)
    tasks = [(c, i) for c in cells for i in range(N)]
    with Pool(9) as p, gzip.open(ROOT / "docs/promising_directions/ijcai27/T29_RUNS.jsonl.gz", "wt") as f:
        for r in p.imap_unordered(world, tasks, chunksize=8): f.write(json.dumps(r) + "\n")
