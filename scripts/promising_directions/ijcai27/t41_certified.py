"""T41 per T41_PREREGISTRATION.md: constant-rate query, e-process rollback, no model knowledge."""
import sys
import multiprocessing as mp
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t01_economic_bound as E  # noqa: E402
ROOT = Path(__file__).resolve().parents[3]
ALPHA, N0, DS, NW = 0.05, 10.0, 6, 4000


def run(H, B, q0, q1, cq, cs, pi, seed):
    rng = np.random.default_rng(seed)
    rev = rng.random(NW) < pi
    ch = (rng.random((NW, H)) < np.where(rev[:, None], q1, q0)).astype(float)       # 1 = challenger loses
    kappa = min(1.0, B / H)
    asked = rng.random((NW, H)) < kappa
    inc = 1 - ch; tail = np.concatenate([np.cumsum(inc[:, ::-1], axis=1)[:, ::-1], np.zeros((NW, 1))], axis=1)
    cost = np.zeros(NW); alive = np.ones(NW, bool); logw = np.zeros(NW); S = np.zeros(NW); n = np.zeros(NW); used = np.zeros(NW, int); rbf = np.zeros(NW, bool)
    bought = np.zeros((NW, H), bool)
    for t in range(H):
        if t >= DS:
            u = alive & bought[:, t - DS]
            d = np.where(ch[:, t - DS] > 0, -1.0, 1.0)
            lam = np.clip(-(S / (n + N0)), 0, 0.5)
            logw = np.where(u, logw + np.log(1 - lam * d), logw)
            S = np.where(u, S + d, S); n = np.where(u, n + 1, n)
            rbk = u & (logw >= np.log(1 / ALPHA))
            cost[rbk] += cs + tail[rbk, t]; rbf |= rbk; alive &= ~rbk
        cost[alive] += ch[alive, t]
        buy = alive & asked[:, t] & (used < B)
        cost[buy] += cq; used[buy] += 1; bought[buy, t] = True
    return ch.sum(1) - cost, rbf, rev


def cell(a):
    tag, H, B, q0, q1, cq, cs, pi, Hev, seed = a
    s, rbf, rev = run(H, B, q0, q1, cq, cs, pi, seed)
    v = E.best_advantage(pi, Hev, q0, q1, alpha=0.05, c_q=cq)[0]
    return tag, pi, q1, float(s.mean()), float(s.std(ddof=1) / np.sqrt(NW)), float(rbf[~rev].mean()), float(v)


if __name__ == "__main__":
    cells = [("main", 500, 120, 0.3, 1 - p1, 0.10, 5.0, pi, 2000, 176000) for pi in (0.05, 0.25, 0.5) for p1 in (0.15, 0.30, 0.40)]
    thr = {Hev: E.min_delta(0.05, Hev, q0=0.5, c_q=0.05) for Hev in (1000, 3000)}
    cells += [("thr", Hev // 4, 200, 0.5, 0.5 + m * thr[Hev] / 2, 0.05, 5.0, 0.05, Hev, 177000) for Hev in (1000, 3000) for m in (2.0, 3.0)]
    with mp.get_context("fork").Pool(9) as p: res = p.map(cell, cells)
    L = ["# T41 certified model-free policy (constant query rate B/H, e-process rollback at 1/alpha 0.05, six-step delay)", "",
         "| cells | pi | q1 | saving over Stop +- SE | false-rollback frequency (stable worlds) | bound | bound / saving |", "|---|---|---|---|---|---|---|"]
    rat, lvl = [], []
    for tag, pi, q1, s, se, fr, v in res:
        r = v / s if s > 0.5 else float("nan")
        if tag == "main": rat.append(r); lvl.append(fr)
        L.append(f"| {tag} | {pi} | {q1:.3f} | {s:.2f} +- {se:.2f} | {fr:.3f} | {v:.2f} | {('%.2f' % r) if r == r else 'n.r.'} |")
    ok = max(lvl) <= 0.05 and sum(1 for r in rat if r == r and r <= 2) >= 6
    L += ["", f"Level check: max false-rollback frequency over the nine main cells {max(lvl):.3f}. Cells with bound / saving at most 2: {sum(1 for r in rat if r == r and r <= 2)} of {len(rat)}.",
          "Reading (preregistered): " + ("a certified model-free policy attains within a factor 2 of the bound in those cells" if ok else "range reported; the gap is the price of certification and ignorance")]
    (ROOT / "docs/promising_directions/ijcai27/T41_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
