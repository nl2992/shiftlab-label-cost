"""T44 per T44_PREREGISTRATION.md: the frozen T43 policy family in geometric-onset worlds."""
import sys
import multiprocessing as mp
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t01_economic_bound as E  # noqa: E402
import t43_burst as T  # noqa: E402
ROOT = T.ROOT
H, NW = T.H, T.NW


def run_onset(m, bet, pi, q1, seed):
    rng = np.random.default_rng(seed)
    h = 1 - (1 - pi) ** (1 / H)
    onset = rng.geometric(h, NW) - 1                      # step index of onset; >= H means stable
    rev = onset < H
    on = np.arange(H)[None, :] >= onset[:, None]
    ch = (rng.random((NW, H)) < np.where(on, q1, T.Q0)).astype(float)
    # reuse T43 machinery by monkeypatching the generator: replicate run() with given ch
    kap = (T.B - m) / (H - m) if m < H else 0.0
    asked = rng.random((NW, H)) < kap; asked[:, :m] = True
    inc = 1 - ch; tail = np.concatenate([np.cumsum(inc[:, ::-1], axis=1)[:, ::-1], np.zeros((NW, 1))], axis=1)
    cost = np.zeros(NW); alive = np.ones(NW, bool); logw = np.zeros(NW); lw = np.zeros((NW, len(T.LAMS)))
    S = np.zeros(NW); n = np.zeros(NW); used = np.zeros(NW, int); rbf = np.zeros(NW, bool); bought = np.zeros((NW, H), bool)
    for t in range(H):
        if t >= T.DS:
            u = alive & bought[:, t - T.DS]
            d = np.where(ch[:, t - T.DS] > 0, -1.0, 1.0)
            if bet == "plug":
                lam = np.clip(-(S / (n + T.N0)), 0, 0.5); logw = np.where(u, logw + np.log(1 - lam * d), logw)
            else:
                lw = np.where(u[:, None], lw + np.log(1 - T.LAMS[None, :] * d[:, None]), lw)
                mx = lw.max(1); logw = mx + np.log(np.exp(lw - mx[:, None]).mean(1))
            S = np.where(u, S + d, S); n = np.where(u, n + 1, n)
            rbk = u & (logw >= np.log(1 / T.ALPHA))
            cost[rbk] += T.CS + tail[rbk, t]; rbf |= rbk; alive &= ~rbk
        cost[alive] += ch[alive, t]
        buy = alive & asked[:, t] & (used < T.B)
        cost[buy] += T.CQ; used[buy] += 1; bought[buy, t] = True
    return ch.sum(1) - cost, rbf, rev


def cell(a):
    m, bet, pi, p1, seed, mode = a
    s, rbf, rev = (run_onset if mode == "onset" else T.run)(m, bet, pi, 1 - p1, seed)
    return m, bet, pi, p1, float(s.mean()), float(s.std(ddof=1) / np.sqrt(NW)), float(rbf[~rev].mean()), int((~rev).sum())


def sweep(pols, seed, mode):
    jobs = [(m, bet, pi, p1, seed, mode) for m, bet in pols for pi, p1 in T.CELLS]
    with mp.get_context("fork").Pool(9) as p: res = p.map(cell, jobs)
    return {(m, bet, pi, p1): (s, se, fr, ns) for m, bet, pi, p1, s, se, fr, ns in res}


if __name__ == "__main__":
    bound = {(pi, p1): E.best_advantage(pi, 2000, T.Q0, 1 - p1, alpha=0.05, c_q=T.CQ)[0] for pi, p1 in T.CELLS}
    S = T.slo()
    dev = sweep(T.POL, 180000, "onset")
    L = ["# T44 T43 policy family in geometric-onset worlds", "", "## Dev seeds 180000 (selection)", "",
         "| burst m | bet | max false-rollback | min saving / bound, four frequent cells | admissible |", "|---|---|---|---|---|"]
    best, bsc = None, -9
    for m, bet in T.POL:
        fr = max(dev[(m, bet, pi, p1)][2] for pi, p1 in T.CELLS)
        sc = min(dev[(m, bet, pi, p1)][0] / bound[(pi, p1)] for pi, p1 in T.FREQ)
        L.append(f"| {m} | {bet} | {fr:.3f} | {sc:.2f} | {'yes' if fr <= 0.05 else 'no'} |")
        if fr <= 0.05 and sc > bsc: best, bsc = (m, bet), sc
    L += ["", f"Selected on dev: burst m = {best[0]}, bet = {best[1]} (min saving / bound {bsc:.2f})."]
    finpol = [best] if best == (120, "mix") else [best, (120, "mix")]
    fin = sweep(finpol, 181000, "onset"); ok = {}
    for pol in finpol:
        L += ["", f"## Final seeds 181000, onset worlds, policy m = {pol[0]}, bet = {pol[1]}", "",
              "| pi | q1 | saving over Stop +- SE | false rollback (stable worlds, n) | bound | bound / saving |", "|---|---|---|---|---|---|"]
        frs, rr = [], []
        for pi, p1 in T.CELLS:
            s, se, fr, ns = fin[(*pol, pi, p1)]; r = bound[(pi, p1)] / s if s > 0.5 else float("nan"); frs.append(fr)
            if (pi, p1) in T.FREQ: rr.append(r)
            L.append(f"| {pi} | {1 - p1:.2f} | {s:.2f} +- {se:.2f} | {fr:.3f} ({ns}) | {bound[(pi, p1)]:.2f} | {('%.2f' % r) if r == r else 'n.r.'} |")
        ok[pol] = max(frs) <= 0.05 and all(r == r and r <= 2 for r in rr)
        L.append(f"Four frequent cells bound / saving: {', '.join('%.2f' % r for r in rr)}; onset-robust by the registered rule: {'yes' if ok[pol] else 'no'}.")
    c = sweep([(0, "mix"), (120, "mix")], 179000, "promo")
    L += ["", "## T43 final seeds 179000, from-promotion worlds (round 11 M3: like-for-like comparator and losing cells)", "",
          "| pi | q1 | (m=0, mix) saving +- SE | (m=120, mix) saving +- SE | S_lo | stable worlds |", "|---|---|---|---|---|---|"]
    for pi, p1 in T.CELLS:
        a, b = c[(0, "mix", pi, p1)], c[(120, "mix", pi, p1)]
        L.append(f"| {pi} | {1 - p1:.2f} | {a[0]:.2f} +- {a[1]:.2f} | {b[0]:.2f} +- {b[1]:.2f} | {S[(pi, p1)]:.1f} | {b[3]} |")
    L += ["", "Reading (preregistered): " + ("; ".join(f"policy {p}: {'onset-robust' if v else 'not onset-robust (T43 achievability is for from-promotion worlds only)'}" for p, v in ok.items()))]
    (ROOT / "docs/promising_directions/ijcai27/T44_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
