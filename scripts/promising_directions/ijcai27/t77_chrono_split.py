"""T77 per T77_PREREGISTRATION.md (T76 with a within-stream chronological split): chronological pilot, frozen UCB, held-out test, budget constraints."""
import json, multiprocessing as mp, sys
from pathlib import Path
import numpy as np
from scipy.stats import qmc, beta
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bench_core as bc  # noqa: E402
import t11_prevalence as P  # noqa: E402
import t64_screen_robust as R  # noqa: E402
import t67_timing_bound as B  # noqa: E402
import t75_semireal as S  # noqa: E402
OUT = S.OUT; T, D, NW = S.T, S.D, S.NW
HALF = {}


def load_halves():
    gt = P.ground_truth(); fam = {}
    for k, v in gt.items():
        if v["main"] or v["n_dis"] < 50: continue
        fam.setdefault(P.family(k[0]), []).append(k)
    out = {}
    for f, ks in fam.items():
        if len(ks) < 7: continue
        ks = sorted(ks); eps = []; shares = []; fid = []
        for k in ks:
            z = np.load(P.R / f"{k[0]}.npz"); a, b = z["l0"][k[1]][1000:2000].astype(int), z["l1"][k[1]][1000:2000].astype(int)
            eps.append((b > a, a > b)); shares.append(float((b > a).sum() / max((a != b).sum(), 1))); fid.append(k[0])
        pi_, ti_ = [], []
        for fl in sorted(set(fid)):
            ix = [i for i in range(len(ks)) if fid[i] == fl]; h = (len(ix) + 1) // 2; pi_ += ix[:h]; ti_ += ix[h:]
        if not ti_ or not pi_: continue
        def pack(ix):
            return dict(eps=[eps[i] for i in ix], rho=float(np.mean([(eps[i][0] | eps[i][1]).mean() for i in ix])), q0_5=float(np.percentile([shares[i] for i in ix], 5)), q0_mean=float(np.mean([shares[i] for i in ix])))
        out[f] = dict(pilot=pack(pi_), test=pack(ti_))
    return out


def Mpath(ch, ins):
    d = np.where(ch, 1.0, np.where(ins, -1.0, 0.0)); s = np.append(np.cumsum(d[::-1])[::-1], 0.0); return max(0.0, s.max())


def rev_path(f, c, rng):
    ch_l, in_l = f["eps"][int(rng.integers(len(f["eps"])))]; ch = ch_l.copy(); ins = in_l.copy()
    k = {"immediate": 0, "uniform": int(rng.integers(0, T)), "late": 800}[c["proc"]]
    dis = np.flatnonzero(ch | ins); after = dis[dis >= k]
    if len(after):
        loses = rng.random(len(after)) < (1 - c["p1"]); ch[after] = loses; ins[after] = ~loses
    return Mpath(ch, ins)


def tb(c, pi, M, q0, q1, budget=None):
    m = np.sort(M)[::-1] - c["cs"]; cs = np.concatenate([[0], np.cumsum(m)]) / len(m)
    g = np.interp(B.P, np.arange(len(m) + 1) / len(m), cs)
    k1 = B.klv(np.array(q1), np.array(q0)); k0 = B.klv(np.array(q0), np.array(q1))
    v = pi * g[None, :] - (1 - pi) * B.AA * c["cs"] - c["cq"] * (pi * B.klv(B.PP, B.AA) / k1 + (1 - pi) * B.klv(B.AA, B.PP) / k0)
    ok = B.PP >= B.AA
    if budget is not None: ok = ok & (B.klv(B.PP, B.AA) <= budget * k1) & (B.klv(B.AA, B.PP) <= budget * k0)
    return float(np.where(ok, v, -1e9).max())


def job(a):
    c, f, ci = a; H = HALF[f]; pil, tst = H["pilot"], H["test"]
    sp = bc.Spec(T=T, rho=pil["rho"], q0=pil["q0_5"], p1=c["p1"], pi=c["pi"], process=c["proc"], delay=D, budget=c["budget"], cq=c["cq"], cs=c["cs"], alpha=0.05)
    S.POOL[f] = tst; S.CUR["fam"] = f
    rows = [r for i in range(NW) for r in bc.run_world_arms((sp, 8000000 + 1000 * ci + i, ("VE5b",), sp.H, None))]
    s = bc.summarise(rows, "VE5b"); out = dict(saving=s["saving"], ci=s["saving_ci"], verdict=R.verdict(s), fam=f, cell=c)
    pi = c["pi"]; q1 = 1 - c["p1"]; q0 = pil["q0_5"]; cs = c["cs"]
    # oracle on the test half
    Ms = []
    for i in range(2000):
        w = S.splice_world(bc.Spec(**{**sp.__dict__, "pi": 1.0}), 9000000 + 1000 * ci + i)
        if w.onset_event is None: continue
        pos = np.flatnonzero(w.l.sum(1)); d = 2 * w.l[pos, 1].astype(float) - 1; s_ = np.append(np.cumsum(d[::-1])[::-1], 0.0); Ms.append(max(0.0, s_.max()))
    M = np.array(Ms); M0t = np.array([Mpath(*e) for e in tst["eps"]])
    stab = float(np.maximum(M0t - cs, 0).mean())
    out["oracle"] = pi * float(np.maximum(M - cs, 0).mean()) + (1 - pi) * stab if len(M) else (1 - pi) * stab
    out["oracle_tb"] = tb(c, pi, M, q0, q1) if len(M) else 0.0; out["oracle_tb_budget"] = tb(c, pi, M, q0, q1, c["budget"]) if len(M) else 0.0
    # pilot
    rng = np.random.default_rng(np.random.SeedSequence([186500, ci])); NP = 60
    isrev = rng.random(NP) < pi; nrev = int(isrev.sum())
    Mp = np.array([rev_path(pil, c, rng) for _ in range(nrev)]); M0p = np.array([Mpath(*pil["eps"][int(rng.integers(len(pil["eps"])))]) for _ in range(NP - nrev)])
    ph = nrev / NP
    mean_stab = float(np.maximum(M0p - cs, 0).mean()) if len(M0p) else 0.0
    out["nrev"] = nrev
    out["plugin"] = ph * float(np.maximum(Mp - cs, 0).mean()) + (1 - ph) * mean_stab if nrev >= 1 else (1 - ph) * mean_stab
    if nrev >= 2 and len(M0p) >= 2:
        hi = beta.ppf(0.975, nrev + 1, NP - nrev) if nrev < NP else 1.0; lo = beta.ppf(0.025, nrev, NP - nrev + 1) if nrev > 0 else 0.0
        e1 = [float(np.maximum(rng.choice(Mp, len(Mp)) - cs, 0).mean()) for _ in range(200)]; e0 = [float(np.maximum(rng.choice(M0p, len(M0p)) - cs, 0).mean()) for _ in range(200)]
        out["ucb"] = hi * float(np.percentile(e1, 95)) + (1 - lo) * float(np.percentile(e0, 95))
    else: out["ucb"] = 1e9
    # mismatch: pilot reversal paths from a shifted onset rule and strength
    SH = {"immediate": "uniform", "uniform": "immediate", "late": "uniform"}; P1 = [0.10, 0.20, 0.30, 0.40]
    c2 = {**c, "proc": SH[c["proc"]], "p1": P1[(P1.index(c["p1"]) + 1) % 4]}
    if nrev >= 2 and len(M0p) >= 2:
        Mp2 = np.array([rev_path(pil, c2, rng) for _ in range(nrev)])
        e1 = [float(np.maximum(rng.choice(Mp2, len(Mp2)) - cs, 0).mean()) for _ in range(200)]
        out["ucb_mis"] = hi * float(np.percentile(e1, 95)) + (1 - lo) * float(np.percentile(e0, 95))
    else: out["ucb_mis"] = 1e9
    out["blind_hat"] = ph * (pil["rho"] * (2 * q1 - 1) * (T - D) - cs)
    out["blind"] = pi * (pil["rho"] * (2 * q1 - 1) * (T - D) - cs)
    return out


if __name__ == "__main__":
    HALF.update(load_halves()); fams = sorted(HALF); print({f: (len(HALF[f]["pilot"]["eps"]), len(HALF[f]["test"]["eps"])) for f in fams}, flush=True)
    keys = list(S.LEV); u = qmc.Sobol(d=len(keys), scramble=True, seed=186400).random(16 * len(fams))
    cells = [{k: S.LEV[k][min(int(x * len(S.LEV[k])), len(S.LEV[k]) - 1)] for k, x in zip(keys, row)} for row in u]
    jobs = [(c, fams[i % len(fams)], i) for i, c in enumerate(cells)]
    with mp.get_context("fork").Pool(9) as pool: res = pool.map(job, jobs, chunksize=1)
    json.dump(res, open(OUT / "T77_cells.json", "w"))
    pay = np.array([r["verdict"] == "pays" for r in res]); harm = np.array([r["verdict"] == "harmful" for r in res]); lo = np.array([r["ci"][0] for r in res]); sv = np.array([r["saving"] for r in res]); fa = np.array([r["fam"] for r in res]); on = np.array([r["cell"]["proc"] for r in res])
    rng = np.random.default_rng(0); L = ["# T77 results: within-stream chronological split", "", f"{len(res)} cells, {len(fams)} families ({', '.join(fams)}); test episodes per family {[len(HALF[f]['test']['eps']) for f in fams]}; VE5b pays in {int(pay.sum())}, harmful in {int(harm.sum())}; cells with n_rev < 2: {sum(r['nrev'] < 2 for r in res)}.", ""]
    V = {k: np.array([r[k] for r in res]) for k in ("ucb", "plugin", "oracle", "blind", "blind_hat", "oracle_tb", "oracle_tb_budget", "ucb_mis")}
    ok = V["ucb"] < 1e8
    def boot(fn):
        out = []
        for _ in range(4000):
            pick = rng.choice(fams, len(fams)); idx = np.concatenate([np.flatnonzero(fa == f) for f in pick]); x = fn(idx); out += [x] if x == x else []
        return np.array(out)
    for key in V:
        v = V[key]; bs = boot(lambda ix: R.auc(v[ix], pay[ix])); fin = v < 1e8
        L += [f"## {key}", "", f"Area {R.auc(v, pay):.3f} (5th pct {np.percentile(bs, 5):.3f}); on cells with defined UCB {R.auc(v[ok], pay[ok]):.3f}; intervals above {int(((lo > v) & fin).sum())}; point savings above {int(((sv > v) & fin).sum())}; payers with value <= 5: {int((pay & (v <= 5)).sum())} of {int((v <= 5).sum())}; within onset: " + ", ".join(f"{o} {R.auc(v[on == o], pay[on == o]):.3f}" for o in ("immediate", "uniform", "late")), ""]
        if key in ("ucb", "plugin", "ucb_mis"): L += [f"Coverage of the oracle on cells with defined UCB: {int((v[ok] >= V['oracle'][ok]).sum())} of {int(ok.sum())}.", ""]
        L += ["| band | cells | pays | harmful | families |", "|---|---|---|---|---|"]
        for n, l_, h_ in R.BANDS:
            ix = (v > l_) & (v <= h_) if n != "<=0" else (v <= 0)
            L.append(f"| {n} | {int(ix.sum())} | {int((pay & ix).sum())} | {int((harm & ix).sum())} | {len(set(fa[ix]))} |")
        L.append("")
    L.append("## Paired differences of area (family bootstrap 95 percent interval)\n")
    for a_, b_ in (("ucb", "blind"), ("plugin", "blind"), ("ucb", "blind_hat"), ("plugin", "blind_hat")):
        d = boot(lambda ix: R.auc(V[a_][ix], pay[ix]) - R.auc(V[b_][ix], pay[ix])); L.append(f"- {a_} minus {b_}: {R.auc(V[a_], pay) - R.auc(V[b_], pay):+.3f} [{np.percentile(d, 2.5):+.3f}, {np.percentile(d, 97.5):+.3f}]")
    L += ["", "## Decision value at cut 20 (mean VE5b saving per cell, all cells)", ""]
    rules = {"always": np.ones(len(res), bool), "never": np.zeros(len(res), bool), "blind > 20": V["blind"] > 20, "plug-in > 20": V["plugin"] > 20, "UCB > 20": V["ucb"] > 20, "oracle bound > 20": V["oracle"] > 20}
    for n, m in rules.items(): L.append(f"- {n}: reserves in {int(m.sum())} cells, mean saving {float((sv * m).mean()):.2f}")
    for a_, b_ in (("UCB > 20", "always"), ("UCB > 20", "blind > 20"), ("plug-in > 20", "always")):
        d = boot(lambda ix: float((sv[ix] * rules[a_][ix]).mean() - (sv[ix] * rules[b_][ix]).mean())); L.append(f"- {a_} minus {b_}: {float((sv * rules[a_]).mean() - (sv * rules[b_]).mean()):+.2f} [{np.percentile(d, 2.5):+.2f}, {np.percentile(d, 97.5):+.2f}]")
    dd = V["oracle_tb"] - V["oracle_tb_budget"]; L.append(f"\nBudget restriction changes the timing bound in {int((dd > 1).sum())} cells.")
    (OUT / "T77_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
