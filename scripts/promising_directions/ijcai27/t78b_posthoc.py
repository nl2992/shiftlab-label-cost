"""T78b (post hoc, disclosed): onset split of the T78 decision-value contrast, mean-onset closed-form baseline, cut sweep. Uses saved T78 cells only."""
import json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import t78_replication as M  # noqa: E402
OUT = M.OUT; T, D = M.T, M.D
res = json.load(open(OUT / "T78_cells.json")); H = M.load_halves()
sv = np.array([r["saving"] for r in res]); fa = np.array([r["fam"] for r in res]); on = np.array([r["cell"]["proc"] for r in res]); fams = sorted(set(fa))
V = {k: np.array([r[k] for r in res]) for k in ("plugin", "ucb", "blind_hat")}
ONS = {"immediate": 0, "uniform": T / 2, "late": 800}
simple = []
for r in res:
    c = r["cell"]; rho = H[r["fam"]]["pilot"]["rho"]; q1 = 1 - c["p1"]; ph = r["nrev"] / 60
    simple.append(ph * (rho * (2 * q1 - 1) * max(T - D - ONS[c["proc"]], 0) - c["cs"]))
V["simple"] = np.array(simple); V["blind_nolate"] = np.where(on == "late", 0.0, V["blind_hat"])
rng = np.random.default_rng(0)
def boot(fn, sel=None):
    out = []; idx0 = np.arange(len(res)) if sel is None else np.flatnonzero(sel)
    for _ in range(4000):
        pick = rng.choice(fams, len(fams)); idx = np.concatenate([idx0[fa[idx0] == f] for f in pick]); x = fn(idx); out += [x] if x == x else []
    return np.array(out)
def dv(a, b, cut=20): return lambda ix: float((sv[ix] * (V[a][ix] > cut)).mean() - (sv[ix] * (V[b][ix] > cut)).mean())
def line(name, fn, sel=None):
    d = boot(fn, sel); ix = np.arange(len(res)) if sel is None else np.flatnonzero(sel); return f"- {name}: {fn(ix):+.2f} [{np.percentile(d, 2.5):+.2f}, {np.percentile(d, 97.5):+.2f}]"
L = ["# T78b (post hoc): onset split, mean-onset baseline, cut sweep", "", "Decision-value contrast plug-in minus blind (estimated prevalence), cut 20, by onset:"]
for o in ("immediate", "uniform", "late"): L.append(line(f"{o} ({int((on == o).sum())} cells, paying {int(sum(r['verdict'] == 'pays' for r, x in zip(res, on) if x == o))})", dv("plugin", "blind_hat"), on == o))
L.append(line("without late cells", dv("plugin", "blind_hat"), on != "late"))
tot = float((sv * (V["plugin"] > 20)).mean() - (sv * (V["blind_hat"] > 20)).mean()); late = float(((sv * (V["plugin"] > 20) - sv * (V["blind_hat"] > 20)) * (on == "late")).mean()); L.append(f"- late cells' share of the total gain: {late / tot:.2f}")
L += ["", "Closed-form mean-onset baseline pi_hat (rho (2 q1 - 1)(T - D - onset) - c_s), onset 0 / 500 / 800:", f"- rule mean saving {float((sv * (V['simple'] > 20)).mean()):.2f}, plug-in {float((sv * (V['plugin'] > 20)).mean()):.2f}, blind {float((sv * (V['blind_hat'] > 20)).mean()):.2f}, blind plus never-under-late {float((sv * (V['blind_nolate'] > 20)).mean()):.2f}"]
from t64_screen_robust import auc  # noqa: E402
pay = np.array([r["verdict"] == "pays" for r in res]); L.append(f"- areas: simple {auc(V['simple'], pay):.3f}, plug-in {auc(V['plugin'], pay):.3f}, blind {auc(V['blind_hat'], pay):.3f}")
L.append(line("plug-in minus simple", dv("plugin", "simple"))); L.append(line("simple minus blind", dv("simple", "blind_hat")))
L += ["", "Cut sweep, plug-in minus blind (estimated prevalence):"]
for cut in (10, 20, 30, 40, 60, 80): L.append(line(f"cut {cut}", dv("plugin", "blind_hat", cut)))
(OUT / "T78B_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
harm = np.array([r["verdict"] == "harmful" for r in res])
L2 = ["", "Counts at cut 20 (reserved / paying / harmful; mean saving):"]
for k in ("blind_hat", "plugin", "simple"): m = V[k] > 20; L2.append(f"- {k}: {int(m.sum())} / {int((pay & m).sum())} / {int((harm & m).sum())}; {float((sv * m).mean()):.2f}")
L2.append(f"- always: {len(res)} / {int(pay.sum())} / {int(harm.sum())}; {float(sv.mean()):.2f}")
open(OUT / "T78B_RESULTS.md", "a").write("\n".join(L2) + "\n"); print("\n".join(L2))
