"""T31 per T31_PREREGISTRATION.md."""
import gzip, json, sys
import multiprocessing as mp
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dp_core as d, dp_grid as g  # noqa: E402
import t07_arms as T  # noqa: E402
import t11_prevalence as P  # noqa: E402
ROOT = Path(__file__).resolve().parents[3]
Pool = mp.get_context("fork").Pool
CQ, CS, B, DELAY, N, ALPHA = 0.05, 5.0, 200, 24, 500, 0.05
RHO, SPAN, DELTA = 0.253, 730, 0.27
H = int(round(SPAN * RHO)); Q1 = (1 + DELTA) / 2
MUS = [0.0, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0]
POLICY = {}


def stable_q0():
    gt = P.ground_truth(); meta = P.load_meta(); lose = dis = 0
    for (name, ep), s in gt.items():
        if s["main"]: continue
        z = np.load(P.R / f"{name}.npz"); a, b = z["l0"][ep][1000:2000].astype(int), z["l1"][ep][1000:2000].astype(int)
        lose += int((b > a).sum()); dis += int((a != b).sum())
    return lose / dis


def setp(q0):
    T.T, T.H, T.B, T.CQ, T.CS, T.Q0, T.DELAY = SPAN, H, B, CQ, CS, q0, DELAY
    T.MU0 = 1.0 - 2.0 * q0


def replay_release(m, act, Z, cl, pos, delay):
    """T26-A replay with the rule: a rollback requires at least one released label."""
    Hh, h = m.H, m.hazard
    z, r, cost, labels, released = h, m.B, 0.0, 0, 0
    inc = 1.0 - cl
    tail = np.concatenate([np.cumsum(inc[::-1])[::-1], [0.0]])
    pend = []; nz = len(Z) - 1
    for t in range(Hh):
        keep = []
        for (arr_ev, lose) in pend:
            if arr_ev <= pos[t]:
                den = z * m.q1 + (1 - z) * m.q0 if lose else z * (1 - m.q1) + (1 - z) * (1 - m.q0)
                z = z * (m.q1 if lose else 1 - m.q1) / max(den, 1e-300); released += 1
            else: keep.append((arr_ev, lose))
        pend = keep
        a = act[t, r, int(np.clip(round(z * nz), 0, nz))] if r >= 0 else 0
        if a == 2 and released == 0:
            a = 1 if r > 0 else 0
        if a == 2:
            return cost + m.cs + tail[t], labels, t
        cost += cl[t]
        if a == 1 and r > 0:
            cost += m.cq; labels += 1; r -= 1; pend.append((pos[t] + delay, bool(cl[t])))
        z = z + (1 - z) * h
    return cost, labels, -1


def dp_cell(a):
    pi, q0 = a
    m = d.Model(H=H, B=B, pi=pi, q0=q0, q1=Q1, cq=CQ, cs=CS, D=1)
    pols = {}; chosen = None
    for mu in MUS:
        v, act, Z = g.solve(m, mu, 801)
        s = g.summary(g.forward(m, act, Z, reps=6000, seed=162000), H)
        if mu == 0.0: pols["unc"] = (act, Z, mu, s["fr"])
        if s["fr"] <= ALPHA: chosen = (act, Z, mu, s["fr"]); break
    pols["con"] = chosen or (act, Z, mu, s["fr"])
    return pi, (m, pols, d.blind_best(m)[1])


def world(a):
    pi, i, q0 = a
    setp(q0)
    m, pols, kb = POLICY[pi]
    seed = 162000 + i
    l, k, t0, cl = T.make_world(pi, 1 - Q1, seed)
    ch = cl.astype(float); inc = 1.0 - ch
    pos = np.flatnonzero(np.asarray(l).sum(1) > 0)
    r = dict(pi=pi, i=i, k=k, stop=float(ch.sum()), labelfree=float(ch[:kb].sum() + (CS + inc[kb:].sum() if kb < H else 0.0)))
    for nm in ("unc", "con"):
        act, Z, mu, fr = pols[nm]; c, lab, rb = A_replay(m, act, Z, ch, pos)
        r[nm] = float(c); r[nm + "_rb"] = int(rb); r[nm + "_labels"] = int(lab)
    for arm in ("VE5b", "VE4", "DECuSum"):
        r[arm] = float(T.run_arm(arm, pi, 1 - Q1, i, seed0=162000)["cost"])
    return r


def A_replay(m, act, Z, ch, pos):
    return replay_release(m, act, Z, ch, pos, DELAY)


if __name__ == "__main__":
    q0 = stable_q0(); print("q0", q0, "H", H, flush=True)
    pis = (0.02, 0.04, 0.063, 0.10, 0.17, 0.25)
    with Pool(6) as p:
        for pi, v in p.map(dp_cell, [(pi, q0) for pi in pis]): POLICY[pi] = v
    meta = {pi: dict(mu_con=POLICY[pi][1]["con"][2], fr_con=POLICY[pi][1]["con"][3], fr_unc=POLICY[pi][1]["unc"][3], blind_k=POLICY[pi][2]) for pi in pis}
    json.dump(dict(q0=q0, H=H, rho=RHO, span=SPAN, delta=DELTA, cells=meta), open(ROOT / "docs/promising_directions/ijcai27/T31_META.json", "w"))
    print(meta, flush=True)
    with Pool(9) as p, gzip.open(ROOT / "docs/promising_directions/ijcai27/T31_RUNS.jsonl.gz", "wt") as f:
        for r in p.imap_unordered(world, [(pi, i, q0) for pi in pis for i in range(N)], chunksize=8): f.write(json.dumps(r) + "\n")
