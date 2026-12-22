"""T06 realistic tier: belief-grid backward induction (zero delay, D = 1) with stored decisions, forward Monte Carlo of the stored policy.
Actions: 0 continue, 1 buy a label, 2 roll back. Belief z = P(reversed at the current step)."""
from __future__ import annotations

import numpy as np

import dp_core as d


def solve(m: d.Model, mu: float = 0.0, grid: int = 801):
    H, B, h = m.H, m.B, m.hazard
    Z = np.linspace(0, 1, grid)
    V = np.zeros((grid, B + 1))
    act = np.zeros((H, B + 1, grid), np.int8)
    pl = Z * m.q1 + (1 - Z) * m.q0
    zl = Z * m.q1 / np.maximum(pl, 1e-300)
    zw = Z * (1 - m.q1) / np.maximum(1 - pl, 1e-300)
    nl, nw, zn = zl + (1 - zl) * h, zw + (1 - zw) * h, Z + (1 - Z) * h
    stay = Z * m.q1 + (1 - Z) * m.q0
    for t in range(H - 1, -1, -1):
        n = H - t
        g = (1 - (1 - h) ** n) / h if h > 0 else float(n)           # sum_{k<n} (1-h)^k
        # sum_s [zs (1-q1) + (1-zs)(1-q0)], zs = Z + (1-Z)(1 - (1-h)^k), k = s - t
        sum_stable_part = (1 - Z) * g                                # sum (1 - zs) = sum (1-Z)(1-h)^k
        sum_z = n - sum_stable_part
        inc = sum_z * (1 - m.q1) + sum_stable_part * (1 - m.q0)
        rb = m.cs + inc + mu * (1 - Z) * (1 - h) ** (H - t)
        Vn = np.empty_like(V)
        for r in range(B + 1):
            c0 = stay + np.interp(zn, Z, V[:, r])
            best, a = c0, np.zeros(grid, np.int8)
            if r > 0 and t + 1 < H:
                c1 = stay + m.cq + pl * np.interp(nl, Z, V[:, r - 1]) + (1 - pl) * np.interp(nw, Z, V[:, r - 1])
                a = np.where(c1 < best - 1e-12, 1, a); best = np.minimum(best, c1)
            a = np.where(rb < best - 1e-12, 2, a); best = np.minimum(best, rb)
            Vn[:, r] = best; act[t, r] = a
        V = Vn
    return float(np.interp(h, Z, V[:, B])), act, Z


def forward(m: d.Model, act, Z, reps=4000, seed=0):
    """Monte Carlo of the stored policy on worlds drawn from the model; returns per-world arrays for paired comparison."""
    rng = np.random.default_rng(seed)
    H, h = m.H, m.hazard
    tau = np.where(rng.random(reps) < m.pi, np.minimum(rng.geometric(h if h < 1 else 1.0, reps) - 1, H - 1), H)
    # condition on onset inside the horizon with prior mass pi: resample geometric truncated properly
    inside = rng.random(reps) < m.pi
    u = rng.random(reps)
    tau_in = np.minimum(np.floor(np.log1p(-u * (1 - (1 - h) ** H)) / np.log1p(-h)).astype(int), H - 1) if h < 1 else np.zeros(reps, int)
    tau = np.where(inside, tau_in, H)
    z = np.full(reps, h); r = np.full(reps, m.B); alive = np.ones(reps, bool)
    cost = np.zeros(reps); labels = np.zeros(reps); rolled_at = np.full(reps, -1)
    for t in range(H):
        idx = np.abs(z[:, None] - Z[None, :]).argmin(axis=1) if False else np.clip(np.rint(z * (len(Z) - 1)).astype(int), 0, len(Z) - 1)
        a = act[t][np.minimum(r, m.B), idx]
        a = np.where(alive, a, 0)
        rev = tau <= t
        # rollback
        rb = alive & (a == 2)
        if rb.any():
            s = np.arange(t, H)[None, :]
            inc = np.where(tau[rb][:, None] <= s, 1 - m.q1, 1 - m.q0).sum(axis=1)
            cost[rb] += m.cs + inc
            rolled_at[rb] = t; alive[rb] = False
        stay = alive
        cost[stay] += np.where(rev[stay], m.q1, m.q0)
        buy = stay & (a == 1)
        cost[buy] += m.cq; labels[buy] += 1; r = r - buy
        loss = rng.random(reps) < np.where(rev, m.q1, m.q0)
        zp = np.where(loss, z * m.q1 / np.maximum(z * m.q1 + (1 - z) * m.q0, 1e-300), z * (1 - m.q1) / np.maximum(z * (1 - m.q1) + (1 - z) * (1 - m.q0), 1e-300))
        z = np.where(buy, zp, z)
        z = z + (1 - z) * h
    rolled = rolled_at >= 0
    return dict(tau=tau, cost=cost, labels=labels, rolled_at=rolled_at, rolled=rolled,
                fr=rolled & (tau >= H), detect=rolled & (tau < H) & (rolled_at >= tau), early=rolled & (tau < H) & (rolled_at < tau))


def summary(res, H):
    n = len(res["cost"])
    det = res["detect"]
    return dict(cost=float(res["cost"].mean()), se=float(res["cost"].std() / np.sqrt(n)), labels=float(res["labels"].mean()),
                detect_given_rev=float(det.sum() / max((res["tau"] < H).sum(), 1)), fr=float(res["fr"].mean()), early=float(res["early"].mean()),
                delay=float((res["rolled_at"] - res["tau"])[det].mean()) if det.any() else float("nan"))


def stop_blind(m: d.Model):
    return d.stop_cost(m), d.blind_best(m)
