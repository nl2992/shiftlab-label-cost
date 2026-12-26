"""T75 per T75_PREREGISTRATION.md: semi-real screen test on spliced real loss paths."""
import json, multiprocessing as mp, sys
from pathlib import Path
import numpy as np
from scipy.stats import qmc
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bench_core as bc  # noqa: E402
import t11_prevalence as P  # noqa: E402
import t64_screen_robust as R  # noqa: E402
import t67_timing_bound as B  # noqa: E402
import t01_economic_bound as E  # noqa: E402
OUT = HERE.parents[2] / "docs/promising_directions/ijcai27"
T, D, NW = 1000, 24, 150
LEV = dict(pi=[0.05, 0.10, 0.25, 0.5, 0.75], p1=[0.10, 0.20, 0.30, 0.40], proc=["immediate", "uniform", "late"], cq=[0.05, 0.10, 0.25], cs=[5.0, 10.0, 20.0, 40.0], budget=[100, 200, 400])
CUR = {"fam": None, "proc": None, "p1": None, "pi": None}
POOL = {}


def load_pool():
    gt = P.ground_truth(); fam = {}
    for k, v in gt.items():
        if v["main"] or v["n_dis"] < 50: continue
        fam.setdefault(P.family(k[0]), []).append(k)
    out = {}
    for f, ks in fam.items():
        if len(ks) < 7: continue
        eps = []; shares = []
        for k in ks:
            z = np.load(P.R / f"{k[0]}.npz"); a, b = z["l0"][k[1]][1000:2000].astype(int), z["l1"][k[1]][1000:2000].astype(int)
            eps.append((b > a, a > b)); shares.append(float((b > a).sum() / max((a != b).sum(), 1)))
        out[f] = dict(eps=eps, rho=float(np.mean([(e[0] | e[1]).mean() for e in eps])), q0_5=float(np.percentile(shares, 5)), q0_mean=float(np.mean(shares)))
    return out


def splice_world(spec, seed):
    rng = np.random.default_rng(np.random.SeedSequence([seed, 0xB5]))
    f = POOL[CUR["fam"]]; ch_l, in_l = f["eps"][int(rng.integers(len(f["eps"])))]
    ch = ch_l.copy(); ins = in_l.copy(); onset_event = None; onset_step = None
    if rng.random() < spec.pi and spec.process != "stable":
        k = {"immediate": 0, "uniform": int(rng.integers(0, T)), "late": 800}[spec.process]
        dis = np.flatnonzero(ch | ins); after = dis[dis >= k]
        if len(after):
            loses = rng.random(len(after)) < (1 - spec.p1); ch[after] = loses; ins[after] = ~loses
            onset_event = int(after[0]); onset_step = int(np.searchsorted(dis, after[0]))
    l = np.zeros((T, 2), dtype=int); l[:, 1] = ch; l[:, 0] = ins
    n = int((ch | ins).sum())
    return bc.World(l, onset_step, onset_event, np.full(n, 0.5), np.zeros(n, bool))


bc.make_world = splice_world


def mkspec(c, f):
    return bc.Spec(T=T, rho=POOL[f]["rho"], q0=POOL[f]["q0_5"], p1=c["p1"], pi=c["pi"], process=c["proc"], delay=D, budget=c["budget"], cq=c["cq"], cs=c["cs"], alpha=0.05)


def job(a):
    c, f, ci = a; CUR["fam"] = f; sp = mkspec(c, f); fam = POOL[f]
    rows = [r for i in range(NW) for r in bc.run_world_arms((sp, 4000000 + 1000 * ci + i, ("VE5b",), sp.H, None))]
    s = bc.summarise(rows, "VE5b"); out = dict(saving=s["saving"], ci=s["saving_ci"], verdict=R.verdict(s), fam=f, cell=c)
    Ms = []
    for i in range(2000):
        w = splice_world(bc.Spec(**{**sp.__dict__, "pi": 1.0}), 5000000 + 1000 * ci + i)
        if w.onset_event is None: continue
        pos = np.flatnonzero(w.l.sum(1)); chs = w.l[pos, 1].astype(float); d = 2 * chs - 1
        s_ = np.append(np.cumsum(d[::-1])[::-1], 0.0); Ms.append(max(0.0, s_.max()))
    M = np.array(Ms); pi = c["pi"]
    out["spendfree"] = pi * float(np.maximum(M - c["cs"], 0).mean()) if len(M) else 0.0
    q1 = 1 - c["p1"]; q0 = fam["q0_5"]
    out["timing"] = B.timing_bound(dict(p1=c["p1"], cs=c["cs"], cq=c["cq"]), pi, M) if False else _tb(c, pi, M, q0, q1) if len(M) else 0.0
    out["vstar"] = float(E.best_advantage(pi, int(round(T * fam["rho"])), fam["q0_mean"], q1, alpha=0.05, rho=fam["rho"], D=D, c_q=c["cq"], c_s=c["cs"])[0])
    return out


def _tb(c, pi, M, q0, q1):
    m = np.sort(M)[::-1] - c["cs"]; cs = np.concatenate([[0], np.cumsum(m)]) / len(m)
    g = np.interp(B.P, np.arange(len(m) + 1) / len(m), cs)
    v = pi * g[None, :] - (1 - pi) * B.AA * c["cs"] - c["cq"] * (pi * B.klv(B.PP, B.AA) / B.klv(np.array(q1), np.array(q0)) + (1 - pi) * B.klv(B.AA, B.PP) / B.klv(np.array(q0), np.array(q1)))
    return float(np.where(B.PP >= B.AA, v, -1e9).max())


if __name__ == "__main__":
    POOL.update(load_pool()); fams = sorted(POOL); print({f: len(POOL[f]["eps"]) for f in fams}, flush=True)
    keys = list(LEV); u = qmc.Sobol(d=len(keys), scramble=True, seed=186100).random(16 * len(fams))
    cells = [{k: LEV[k][min(int(x * len(LEV[k])), len(LEV[k]) - 1)] for k, x in zip(keys, row)} for row in u]
    jobs = [(c, fams[i % len(fams)], i) for i, c in enumerate(cells)]
    with mp.get_context("fork").Pool(9) as pool: res = pool.map(job, jobs, chunksize=1)
    json.dump(res, open(OUT / "T75_cells.json", "w"))
    pay = np.array([r["verdict"] == "pays" for r in res]); harm = np.array([r["verdict"] == "harmful" for r in res]); lo = np.array([r["ci"][0] for r in res]); fa = np.array([r["fam"] for r in res])
    L = ["# T75 results: semi-real screen test (spliced real loss paths)", "", f"{len(res)} cells over {len(fams)} families ({', '.join(fams)}), {NW} worlds each; VE5b pays in {int(pay.sum())}, harmful in {int(harm.sum())}.", ""]
    rng = np.random.default_rng(0)
    for name, key in (("spend-free timing-aware (headline)", "spendfree"), ("timing-aware with spend bracket (q0 5th pct)", "timing"), ("Proposition 5 (family mean q0, reference)", "vstar")):
        v = np.array([r[key] for r in res]); a = R.auc(v, pay)
        bs = []
        for _ in range(4000):
            pick = rng.choice(fams, len(fams)); idx = np.concatenate([np.flatnonzero(fa == f) for f in pick]); x = R.auc(v[idx], pay[idx])
            if x == x: bs.append(x)
        L += [f"## {name}", "", f"Area {a:.3f}; family bootstrap 5th percentile {np.percentile(bs, 5):.3f}; intervals above the bound {int((lo > v).sum())}; no positive value in {int((v <= 0).sum())} cells, payers among them {int((pay & (v <= 0)).sum())}.", "", "| band | cells | pays | harmful | families |", "|---|---|---|---|---|"]
        for n, l_, h_ in R.BANDS:
            ix = (v > l_) & (v <= h_) if n != "<=0" else (v <= 0)
            L.append(f"| {n} | {int(ix.sum())} | {int((pay & ix).sum())} | {int((harm & ix).sum())} | {len(set(fa[ix]))} |")
        L.append("")
    (OUT / "T75_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
