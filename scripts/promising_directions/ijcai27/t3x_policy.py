"""Shared constrained from-promotion policy solver and delayed executor for T35/T36 (extends the T33 construction)."""
import numpy as np


def solve(H, B, q0, q1, cq, cs, mu, grid):
    Z = np.linspace(0, 1, grid); V = np.zeros((grid, B + 1)); act = np.zeros((H, B + 1, grid), np.int8)
    pl = Z * q1 + (1 - Z) * q0
    zl = Z * q1 / np.maximum(pl, 1e-300); zw = Z * (1 - q1) / np.maximum(1 - pl, 1e-300)
    for t in range(H - 1, -1, -1):
        n = H - t
        rb = cs + n * (Z * (1 - q1) + (1 - Z) * (1 - q0)) + mu * (1 - Z)
        Vn = np.empty_like(V)
        for r in range(B + 1):
            best = pl + V[:, r]; a = np.zeros(grid, np.int8)
            if r > 0 and t + 1 < H:
                c1 = pl + cq + pl * np.interp(zl, Z, V[:, r - 1]) + (1 - pl) * np.interp(zw, Z, V[:, r - 1])
                a = np.where(c1 < best - 1e-12, 1, a); best = np.minimum(best, c1)
            a = np.where(rb < best - 1e-12, 2, a); best = np.minimum(best, rb)
            Vn[:, r] = best; act[t, r] = a
        V = Vn
    return act


def run(act, H, B, q0, q1, cq, cs, pi, nw, seed, release, onset=0, grid=801):
    """release: int array [nw,H] of the step at which the label bought at step t is released (H = never in horizon)."""
    rng = np.random.default_rng(seed)
    rev = rng.random(nw) < pi
    on = (np.arange(H)[None, :] >= onset) & rev[:, None]
    ch = (rng.random((nw, H)) < np.where(on, q1, q0)).astype(float)
    inc = 1 - ch; tail = np.concatenate([np.cumsum(inc[:, ::-1], axis=1)[:, ::-1], np.zeros((nw, 1))], axis=1)
    lr_l, lr_w = np.log(q1 / q0), np.log((1 - q1) / (1 - q0))
    pend = np.zeros((nw, H + 1)); cnt = np.zeros((nw, H + 1), int)
    logit = np.full(nw, np.log(pi / (1 - pi))); r = np.full(nw, B); alive = np.ones(nw, bool)
    cost = np.zeros(nw); released = np.zeros(nw, int); rbf = np.zeros(nw, bool); nz = grid - 1
    for t in range(H):
        logit = logit + pend[:, t]; released += cnt[:, t]
        z = 1 / (1 + np.exp(-logit))
        a = act[t, r, np.clip(np.rint(z * nz).astype(int), 0, nz)]
        a = np.where(alive, a, 0)
        a = np.where((a == 2) & (released == 0), np.where(r > 0, 1, 0), a)
        rbk = alive & (a == 2)
        cost[rbk] += cs + tail[rbk, t]; rbf |= rbk; alive &= ~rbk
        cost[alive] += ch[alive, t]
        buy = alive & (a == 1) & (r > 0)
        cost[buy] += cq; r[buy] -= 1
        idx = np.flatnonzero(buy); rel = release[idx, t]
        np.add.at(pend, (idx, rel), np.where(ch[idx, t] > 0, lr_l, lr_w)); np.add.at(cnt, (idx, rel), 1)
    return ch.sum(1) - cost, rbf, rev
