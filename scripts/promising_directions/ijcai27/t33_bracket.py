"""T33 per T33_PREREGISTRATION.md: delayed, constrained, executable policy in the T32 from-promotion worlds."""
import sys
import multiprocessing as mp
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t01_economic_bound as E  # noqa: E402
ROOT = Path(__file__).resolve().parents[3]
H, B, Q0, CQ, CS, GRID, DS, NW = 500, 120, 0.3, 0.10, 5.0, 801, 6, 4000
MUS = [0.0, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0]
Z = np.linspace(0, 1, GRID)


def solve(q1, mu):
    V = np.zeros((GRID, B + 1)); act = np.zeros((H, B + 1, GRID), np.int8)
    pl = Z * q1 + (1 - Z) * Q0
    zl = Z * q1 / np.maximum(pl, 1e-300); zw = Z * (1 - q1) / np.maximum(1 - pl, 1e-300)
    stay = pl
    for t in range(H - 1, -1, -1):
        n = H - t
        rb = CS + n * (Z * (1 - q1) + (1 - Z) * (1 - Q0)) + mu * (1 - Z)
        Vn = np.empty_like(V)
        for r in range(B + 1):
            best = stay + V[:, r]; a = np.zeros(GRID, np.int8)
            if r > 0 and t + 1 < H:
                c1 = stay + CQ + pl * np.interp(zl, Z, V[:, r - 1]) + (1 - pl) * np.interp(zw, Z, V[:, r - 1])
                a = np.where(c1 < best - 1e-12, 1, a); best = np.minimum(best, c1)
            a = np.where(rb < best - 1e-12, 2, a); best = np.minimum(best, rb)
            Vn[:, r] = best; act[t, r] = a
        V = Vn
    return act


def run(act, pi, q1, seed):
    rng = np.random.default_rng(seed)
    rev = rng.random(NW) < pi
    ch = (rng.random((NW, H)) < np.where(rev[:, None], q1, Q0)).astype(float)
    inc = 1 - ch; tail = np.concatenate([np.cumsum(inc[:, ::-1], axis=1)[:, ::-1], np.zeros((NW, 1))], axis=1)
    z = np.full(NW, pi); r = np.full(NW, B); alive = np.ones(NW, bool); cost = np.zeros(NW); released = np.zeros(NW, int)
    bought = np.zeros((NW, H), bool); rb_flag = np.zeros(NW, bool); nz = GRID - 1
    for t in range(H):
        if t >= DS:
            u = alive & bought[:, t - DS]
            lose = ch[:, t - DS] > 0
            den = np.where(lose, z * q1 + (1 - z) * Q0, z * (1 - q1) + (1 - z) * (1 - Q0))
            znew = z * np.where(lose, q1, 1 - q1) / np.maximum(den, 1e-300)
            z = np.where(u, znew, z); released += u
        a = act[t, r, np.clip(np.rint(z * nz).astype(int), 0, nz)]
        a = np.where(alive, a, 0)
        a = np.where((a == 2) & (released == 0), np.where(r > 0, 1, 0), a)
        rbk = alive & (a == 2)
        cost[rbk] += CS + tail[rbk, t]; rb_flag |= rbk; alive &= ~rbk
        st = alive
        cost[st] += ch[st, t]
        buy = st & (a == 1) & (r > 0)
        cost[buy] += CQ; r[buy] -= 1; bought[buy, t] = True
    stop = ch.sum(1)
    return stop - cost, rb_flag, rev


def cell(args):
    pi, p1 = args; q1 = 1 - p1
    out = None
    for mu in MUS:
        act = solve(q1, mu)
        sav, rbf, rev = run(act, pi, q1, 163000)
        fr = rbf[~rev].mean()
        if fr <= 0.05 or mu == MUS[-1]:
            sav2, rbf2, rev2 = run(act, pi, q1, 164000)
            out = (pi, p1, mu, fr, rbf2[~rev2].mean(), sav2.mean(), sav2.std(ddof=1) / np.sqrt(NW)); break
    return out


if __name__ == "__main__":
    cells = [(pi, p1) for pi in (0.05, 0.25, 0.5) for p1 in (0.15, 0.30, 0.40)]
    with mp.get_context("fork").Pool(9) as p: res = p.map(cell, cells)
    L = ["# T33 admissible delayed constrained policy in the T32 from-promotion worlds (delay 24 events = 6 steps, false-rollback frequency <= 0.05 on selection seeds)", "",
         "| pi | p1 | mu | false-rollback (selection) | false-rollback (report) | S_lo (saving over Stop) +- SE | bound (T26-B) | bound / S_lo | T32 ratio (zero-delay optimum) |", "|---|---|---|---|---|---|---|---|---|"]
    ratios = []
    t32 = {}
    for line in open(ROOT / "docs/promising_directions/ijcai27/T32_RESULTS.md"):
        c = [x.strip() for x in line.split("|")]
        if len(c) > 8 and c[1].replace(".", "").isdigit(): t32[(float(c[1]), float(c[2]))] = c[7]
    for pi, p1, mu, fr, fr2, s, se in res:
        v, P, a = E.best_advantage(pi, 2000, Q0, 1 - p1, alpha=0.05, c_q=CQ)
        r = v / s if s > 0.5 else float("nan"); ratios.append(r)
        L.append(f"| {pi} | {p1} | {mu} | {fr:.3f} | {fr2:.3f} | {s:.1f} +- {se:.1f} | {v:.1f} | {('%.2f' % r) if r == r else 'n.r.'} | {t32.get((pi, p1), '?')} |")
    ok = sum(1 for r in ratios if r == r and r <= 1.5)
    L += ["", f"Cells with bound / S_lo at most 1.5: {ok} of {len(ratios)}. Range {np.nanmin(ratios):.2f}-{np.nanmax(ratios):.2f}, median {np.nanmedian(ratios):.2f}.",
          "Reading (preregistered): " + ("within a factor 1.5 of a feasible delayed constrained monitor" if ok >= 6 else "range and median reported; tightness against admissible monitors is bracketed between the T32 ratio and this ratio")]
    (ROOT / "docs/promising_directions/ijcai27/T33_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
