"""T75b: post-run corrections to T75 (disclosed): (1) Proposition 5 called with H = T events (T75 passed round(T*rho) and best_advantage multiplies by rho again);
(2) the spend-free bound completed with the stable-world term (1-pi) E[(M0 - c_s)^+] from the unmodified real episodes; (3) tightness among payers."""
import json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import t75_semireal as S  # noqa: E402
import t64_screen_robust as R  # noqa: E402
import t01_economic_bound as E  # noqa: E402
OUT = S.OUT
if __name__ == "__main__":
    S.POOL.update(S.load_pool()); res = json.load(open(OUT / "T75_cells.json"))
    M0 = {}
    for f, v in S.POOL.items():
        m = []
        for ch, ins in v["eps"]:
            d = np.where(ch, 1.0, np.where(ins, -1.0, 0.0)); s = np.append(np.cumsum(d[::-1])[::-1], 0.0); m.append(max(0.0, s.max()))
        M0[f] = np.array(m)
    pay = np.array([r["verdict"] == "pays" for r in res]); harm = np.array([r["verdict"] == "harmful" for r in res]); lo = np.array([r["ci"][0] for r in res]); sv = np.array([r["saving"] for r in res]); fa = np.array([r["fam"] for r in res])
    vs, comp = [], []
    for r in res:
        c = r["cell"]; f = S.POOL[r["fam"]]; q1 = 1 - c["p1"]
        vs.append(float(E.best_advantage(c["pi"], S.T, f["q0_mean"], q1, alpha=0.05, rho=f["rho"], D=S.D, c_q=c["cq"], c_s=c["cs"])[0]))
        comp.append(r["spendfree"] + (1 - c["pi"]) * float(np.maximum(M0[r["fam"]] - c["cs"], 0).mean()))
    rng = np.random.default_rng(0); fams = sorted(set(fa)); L = ["# T75b results: post-run corrections to T75", ""]
    for name, v in (("Proposition 5, H = T events, family mean q0 (corrected)", np.array(vs)), ("spend-free timing-aware plus stable-world term", np.array(comp))):
        bs = []
        for _ in range(4000):
            pick = rng.choice(fams, len(fams)); idx = np.concatenate([np.flatnonzero(fa == f) for f in pick]); x = R.auc(v[idx], pay[idx]); bs += [x] if x == x else []
        L += [f"## {name}", "", f"Area {R.auc(v, pay):.3f}; family bootstrap 5th percentile {np.percentile(bs, 5):.3f}; intervals above {int((lo > v).sum())}; point savings above {int((sv > v).sum())}; no positive value {int((v <= 0).sum())}, payers among them {int((pay & (v <= 0)).sum())}.", "", "| band | cells | pays | harmful | families |", "|---|---|---|---|---|"]
        for n, l_, h_ in R.BANDS:
            ix = (v > l_) & (v <= h_) if n != "<=0" else (v <= 0)
            L.append(f"| {n} | {int(ix.sum())} | {int((pay & ix).sum())} | {int((harm & ix).sum())} | {len(set(fa[ix]))} |")
        L.append("")
        if "plus" in name:
            rt = sv[pay & (v > 0)] / v[pay & (v > 0)]; L.append(f"Saving divided by bound among payers: median {np.median(rt):.2f}, maximum {rt.max():.2f}.\n")
    v = np.array(comp); on = np.array([r["cell"]["proc"] for r in res]); cs_ = np.array([r["cell"]["cs"] for r in res])
    L.append("## Breakdown by onset (spend-free plus stable term)\n")
    for o in ("immediate", "uniform", "late"):
        ix = on == o; hi = ix & (v > 20)
        L.append(f"- {o}: cells {int(ix.sum())}, area {R.auc(v[ix], pay[ix]):.3f}; above 20: cells {int(hi.sum())}, pays {int((pay & hi).sum())}, harmful {int((harm & hi).sum())}")
    simple = np.array([r["cell"]["pi"] * (S.POOL[r["fam"]]["rho"] * (2 * (1 - r["cell"]["p1"]) - 1) * (S.T - S.D) - r["cell"]["cs"]) for r in res])
    L.append(f"\nComparator without the bound's machinery, pi (rho (2 q1 - 1)(T - D) - c_s): area {R.auc(simple, pay):.3f}.")
    (OUT / "T75B_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
