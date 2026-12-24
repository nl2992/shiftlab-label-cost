"""T43 per T43_PREREGISTRATION.md: burst-then-constant acquisition, plug-in or mixture e-process, selected on dev seeds."""
import sys
import multiprocessing as mp
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[3]
ALPHA, N0, DS, NW, H, B, Q0, CQ, CS = 0.05, 10.0, 6, 4000, 500, 120, 0.3, 0.10, 5.0
LAMS = np.arange(1, 10) / 10
DEV, FIN = 178000, 179000
CELLS = [(pi, p1) for pi in (0.05, 0.25, 0.5) for p1 in (0.15, 0.30, 0.40)]
FREQ = [(0.25, 0.15), (0.25, 0.30), (0.5, 0.15), (0.5, 0.30)]
POL = [(m, bet) for m in (0, 15, 30, 60, 120) for bet in ("plug", "mix")]


def slo():
    out = {}
    for ln in (ROOT / "docs/promising_directions/ijcai27/T33_RESULTS.md").read_text().splitlines():
        c = [x.strip() for x in ln.split("|")]
        try: out[(float(c[1]), float(c[2]))] = float(c[6].split("+-")[0])
        except (ValueError, IndexError): pass
    return out


def run(m, bet, pi, q1, seed):
    rng = np.random.default_rng(seed)
    rev = rng.random(NW) < pi
    ch = (rng.random((NW, H)) < np.where(rev[:, None], q1, Q0)).astype(float)
    kap = (B - m) / (H - m) if m < H else 0.0
    asked = rng.random((NW, H)) < kap
    asked[:, :m] = True
    inc = 1 - ch; tail = np.concatenate([np.cumsum(inc[:, ::-1], axis=1)[:, ::-1], np.zeros((NW, 1))], axis=1)
    cost = np.zeros(NW); alive = np.ones(NW, bool); logw = np.zeros(NW); lw = np.zeros((NW, len(LAMS)))
    S = np.zeros(NW); n = np.zeros(NW); used = np.zeros(NW, int); rbf = np.zeros(NW, bool); bought = np.zeros((NW, H), bool)
    for t in range(H):
        if t >= DS:
            u = alive & bought[:, t - DS]
            d = np.where(ch[:, t - DS] > 0, -1.0, 1.0)
            if bet == "plug":
                lam = np.clip(-(S / (n + N0)), 0, 0.5)
                logw = np.where(u, logw + np.log(1 - lam * d), logw)
            else:
                lw = np.where(u[:, None], lw + np.log(1 - LAMS[None, :] * d[:, None]), lw)
                mx = lw.max(1); logw = mx + np.log(np.exp(lw - mx[:, None]).mean(1))
            S = np.where(u, S + d, S); n = np.where(u, n + 1, n)
            rbk = u & (logw >= np.log(1 / ALPHA))
            cost[rbk] += CS + tail[rbk, t]; rbf |= rbk; alive &= ~rbk
        cost[alive] += ch[alive, t]
        buy = alive & asked[:, t] & (used < B)
        cost[buy] += CQ; used[buy] += 1; bought[buy, t] = True
    return ch.sum(1) - cost, rbf, rev


def cell(a):
    m, bet, pi, p1, seed = a
    s, rbf, rev = run(m, bet, pi, 1 - p1, seed)
    return m, bet, pi, p1, float(s.mean()), float(s.std(ddof=1) / np.sqrt(NW)), float(rbf[~rev].mean())


def sweep(pols, seed):
    jobs = [(m, bet, pi, p1, seed) for m, bet in pols for pi, p1 in CELLS]
    with mp.get_context("fork").Pool(9) as p: res = p.map(cell, jobs)
    return {(m, bet, pi, p1): (s, se, fr) for m, bet, pi, p1, s, se, fr in res}


if __name__ == "__main__":
    S = slo(); assert len(S) == 9
    dev = sweep(POL, DEV)
    L = ["# T43 burst acquisition with a certified e-process (no model knowledge)", "", "## Dev seeds 178000 (selection)", "",
         "| burst m | bet | max false-rollback | min saving / S_lo over four frequent cells | admissible |", "|---|---|---|---|---|"]
    best, bsc = None, -9
    for m, bet in POL:
        fr = max(dev[(m, bet, pi, p1)][2] for pi, p1 in CELLS)
        sc = min(dev[(m, bet, pi, p1)][0] / S[(pi, p1)] for pi, p1 in FREQ)
        ok = fr <= 0.05
        L.append(f"| {m} | {bet} | {fr:.3f} | {sc:.2f} | {'yes' if ok else 'no'} |")
        if ok and sc > bsc: best, bsc = (m, bet), sc
    m, bet = best
    fin = sweep([best], FIN)
    L += ["", f"Selected on dev: burst m = {m}, bet = {bet} (min ratio {bsc:.2f}).", "", "## Final seeds 179000 (selected policy, single run)", "",
          "| pi | q1 | saving over Stop +- SE | false rollback (stable) | S_lo (T33) | saving / S_lo |", "|---|---|---|---|---|---|"]
    rat, frs = [], []
    for pi, p1 in CELLS:
        s, se, fr = fin[(m, bet, pi, p1)]; r = s / S[(pi, p1)]; frs.append(fr)
        if (pi, p1) in FREQ: rat.append(r)
        L.append(f"| {pi} | {1 - p1:.2f} | {s:.2f} +- {se:.2f} | {fr:.3f} | {S[(pi, p1)]:.1f} | {r:.2f} |")
    ok = max(frs) <= 0.05 and min(rat) >= 0.8
    L += ["", f"Four frequent cells saving / S_lo: {', '.join('%.2f' % r for r in rat)}; max false-rollback frequency {max(frs):.3f}.",
          "Reading (preregistered): " + ("certified model-free policy captures at least 0.8 of the model-knowing delayed saving in the four frequent cells" if ok else "ratios reported; abstract keeps its current achievability wording")]
    (ROOT / "docs/promising_directions/ijcai27/T43_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
