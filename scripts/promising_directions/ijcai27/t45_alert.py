"""T45 per T45_PREREGISTRATION.md: alert-then-confirm certified policy; hazard-belief DP benchmark for onset worlds."""
import sys
import multiprocessing as mp
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t43_burst as T  # noqa: E402
ROOT, H, B, NW, Q0, CQ, CS, DS, GRID = T.ROOT, T.H, T.B, T.NW, T.Q0, T.CQ, T.CS, T.DS, 801
MUS = [0.0, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0]
Z = np.linspace(0, 1, GRID)
POLS = [(kf, w1) for kf in (0.08, 0.12, 0.16) for w1 in (1.5, 2.0, 3.0)]


def gen(mode, pi, q1, seed):
    rng = np.random.default_rng(seed)
    if mode == "promo":
        rev = rng.random(NW) < pi; ch = (rng.random((NW, H)) < np.where(rev[:, None], q1, Q0)).astype(float)
    else:
        h = 1 - (1 - pi) ** (1 / H); onset = rng.geometric(h, NW) - 1; rev = onset < H
        ch = (rng.random((NW, H)) < np.where(np.arange(H)[None, :] >= onset[:, None], q1, Q0)).astype(float)
    return rng, ch, rev


def policy(mode, kf, w1, pi, q1, seed):
    rng, ch, rev = gen(mode, pi, q1, seed)
    u01 = rng.random((NW, H))
    inc = 1 - ch; tail = np.concatenate([np.cumsum(inc[:, ::-1], axis=1)[:, ::-1], np.zeros((NW, 1))], axis=1)
    cost = np.zeros(NW); alive = np.ones(NW, bool); lw = np.zeros((NW, len(T.LAMS))); logw = np.zeros(NW)
    used = np.zeros(NW, int); rbf = np.zeros(NW, bool); bought = np.zeros((NW, H), bool); lw1 = np.log(w1)
    for t in range(H):
        if t >= DS:
            u = alive & bought[:, t - DS]; d = np.where(ch[:, t - DS] > 0, -1.0, 1.0)
            lw = np.where(u[:, None], lw + np.log(1 - T.LAMS[None, :] * d[:, None]), lw)
            mx = lw.max(1); logw = mx + np.log(np.exp(lw - mx[:, None]).mean(1))
            rbk = u & (logw >= np.log(1 / T.ALPHA)); cost[rbk] += CS + tail[rbk, t]; rbf |= rbk; alive &= ~rbk
        cost[alive] += ch[alive, t]
        buy = alive & ((logw >= lw1) | (u01[:, t] < kf)) & (used < B)
        cost[buy] += CQ; used[buy] += 1; bought[buy, t] = True
    return ch.sum(1) - cost, rbf, rev


def solve_h(q1, pi, mu):
    h = 1 - (1 - pi) ** (1 / H)
    V = np.zeros((GRID, B + 1)); act = np.zeros((H, B + 1, GRID), np.int8)
    pl = Z * q1 + (1 - Z) * Q0
    zl = Z * q1 / np.maximum(pl, 1e-300); zw = Z * (1 - q1) / np.maximum(1 - pl, 1e-300)
    pr = lambda z: z + (1 - z) * h
    for t in range(H - 1, -1, -1):
        n = H - t
        rb = CS + n * (1 - Q0) + (Q0 - q1) * (n - (1 - Z) * (1 - (1 - h) ** n) / h) + mu * (1 - Z)
        Vn = np.empty_like(V)
        for r in range(B + 1):
            best = pl + np.interp(pr(Z), Z, V[:, r]); a = np.zeros(GRID, np.int8)
            if r > 0 and t + 1 < H:
                c1 = pl + CQ + pl * np.interp(pr(zl), Z, V[:, r - 1]) + (1 - pl) * np.interp(pr(zw), Z, V[:, r - 1])
                a = np.where(c1 < best - 1e-12, 1, a); best = np.minimum(best, c1)
            a = np.where(rb < best - 1e-12, 2, a); best = np.minimum(best, rb)
            Vn[:, r] = best; act[t, r] = a
        V = Vn
    return act


def bench(act, pi, q1, seed):
    h = 1 - (1 - pi) ** (1 / H)
    rng, ch, rev = gen("onset", pi, q1, seed)
    inc = 1 - ch; tail = np.concatenate([np.cumsum(inc[:, ::-1], axis=1)[:, ::-1], np.zeros((NW, 1))], axis=1)
    z = np.full(NW, h); r = np.full(NW, B); alive = np.ones(NW, bool); cost = np.zeros(NW); released = np.zeros(NW, int)
    bought = np.zeros((NW, H), bool); rbf = np.zeros(NW, bool); nz = GRID - 1
    for t in range(H):
        if t > 0: z = z + (1 - z) * h
        if t >= DS:
            u = alive & bought[:, t - DS]; lose = ch[:, t - DS] > 0
            den = np.where(lose, z * q1 + (1 - z) * Q0, z * (1 - q1) + (1 - z) * (1 - Q0))
            z = np.where(u, z * np.where(lose, q1, 1 - q1) / np.maximum(den, 1e-300), z); released += u
        a = act[t, r, np.clip(np.rint(z * nz).astype(int), 0, nz)]; a = np.where(alive, a, 0)
        a = np.where((a == 2) & (released == 0), np.where(r > 0, 1, 0), a)
        rbk = alive & (a == 2); cost[rbk] += CS + tail[rbk, t]; rbf |= rbk; alive &= ~rbk
        cost[alive] += ch[alive, t]
        buy = alive & (a == 1) & (r > 0); cost[buy] += CQ; r[buy] -= 1; bought[buy, t] = True
    return ch.sum(1) - cost, rbf, rev


def bench_cell(a):
    pi, p1 = a; q1 = 1 - p1
    for mu in MUS:
        act = solve_h(q1, pi, mu); s, rbf, rev = bench(act, pi, q1, 182000); fr = rbf[~rev].mean()
        if fr <= 0.05 or mu == MUS[-1]:
            s2, rbf2, rev2 = bench(act, pi, q1, 183000)
            return pi, p1, mu, float(fr), float(rbf2[~rev2].mean()), float(s2.mean()), float(s2.std(ddof=1) / np.sqrt(NW))


def pcell(a):
    mode, kf, w1, pi, p1, seed = a
    s, rbf, rev = policy(mode, kf, w1, pi, 1 - p1, seed)
    return mode, kf, w1, pi, p1, float(s.mean()), float(s.std(ddof=1) / np.sqrt(NW)), float(rbf[~rev].mean())


def psweep(pols, seed):
    jobs = [(mode, kf, w1, pi, p1, seed) for kf, w1 in pols for mode in ("promo", "onset") for pi, p1 in T.CELLS]
    with mp.get_context("fork").Pool(9) as p: res = p.map(pcell, jobs)
    return {(mode, kf, w1, pi, p1): (s, se, fr) for mode, kf, w1, pi, p1, s, se, fr in res}


if __name__ == "__main__":
    S = T.slo()
    with mp.get_context("fork").Pool(9) as p: bc = p.map(bench_cell, T.CELLS)
    BO = {(pi, p1): s for pi, p1, mu, f1, f2, s, se in bc}
    L = ["# T45 alert-then-confirm certified policy", "", "## Onset benchmark (hazard-belief DP executed on delayed labels)", "",
         "| pi | q1 | mu | false rollback (selection) | false rollback (report) | saving over Stop +- SE |", "|---|---|---|---|---|---|"]
    for pi, p1, mu, f1, f2, s, se in bc: L.append(f"| {pi} | {1 - p1:.2f} | {mu} | {f1:.3f} | {f2:.3f} | {s:.1f} +- {se:.1f} |")
    ref = lambda mode, pi, p1: S[(pi, p1)] if mode == "promo" else BO[(pi, p1)]
    dev = psweep(POLS, 184000)
    L += ["", "## Dev seeds 184000 (selection)", "", "| kf | w1 | max false rollback | min saving / benchmark over 8 cells | admissible |", "|---|---|---|---|---|"]
    best, bsc = None, -9
    for kf, w1 in POLS:
        fr = max(dev[(m, kf, w1, pi, p1)][2] for m in ("promo", "onset") for pi, p1 in T.CELLS)
        sc = min(dev[(m, kf, w1, pi, p1)][0] / ref(m, pi, p1) for m in ("promo", "onset") for pi, p1 in T.FREQ)
        L.append(f"| {kf} | {w1} | {fr:.3f} | {sc:.2f} | {'yes' if fr <= 0.05 else 'no'} |")
        if fr <= 0.05 and sc > bsc: best, bsc = (kf, w1), sc
    if best is None: best = POLS[0]
    L += ["", f"Selected on dev: kf = {best[0]}, w1 = {best[1]} (min ratio {bsc:.2f})."]
    fin = psweep([best], 185000); rat, frs = [], []
    for mode in ("promo", "onset"):
        L += ["", f"## Final seeds 185000, {mode} worlds", "", "| pi | q1 | saving over Stop +- SE | false rollback | benchmark | saving / benchmark |", "|---|---|---|---|---|---|"]
        for pi, p1 in T.CELLS:
            s, se, fr = fin[(mode, *best, pi, p1)]; rf = ref(mode, pi, p1); frs.append(fr)
            if (pi, p1) in T.FREQ: rat.append(s / rf)
            L.append(f"| {pi} | {1 - p1:.2f} | {s:.2f} +- {se:.2f} | {fr:.3f} | {rf:.1f} | {s / rf:.2f} |")
    ok = max(frs) <= 0.05 and min(rat) >= 0.8
    L += ["", f"Eight frequent-cell ratios (promo then onset): {', '.join('%.2f' % r for r in rat)}; max false-rollback {max(frs):.3f}.",
          "Reading (preregistered): " + ("captures at least 0.8 of the model-knowing delayed benchmark in the frequent cells for both onset types" if ok else "ratios reported as measured; no achievability claim beyond them")]
    (ROOT / "docs/promising_directions/ijcai27/T45_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
