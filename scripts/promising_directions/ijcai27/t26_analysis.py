"""T26-C and T26-D analysis per T26_PREREGISTRATION.md. Writes T26_RESULTS.md."""
import gzip, json
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.stats import beta
ROOT = Path(__file__).resolve().parents[3]; D = ROOT / "docs/promising_directions/ijcai27"
def load(n):
    out = defaultdict(list)
    for l in gzip.open(D / n, "rt"):
        r = json.loads(l); out[(r["tag"], r["arm"], r["alpha"])].append(r)
    return out
def cp(k, n):
    lo = 0.0 if k == 0 else beta.ppf(0.025, k, n - k + 1); hi = 1.0 if k == n else beta.ppf(0.975, k + 1, n - k)
    return lo, hi
def share(rs):   # unnecessary rollback among promoted worlds
    pr = [r for r in rs if r["promoted"]]; k = sum(r["unnecessary_rb"] > 0 for r in pr)
    return k, len(pr)
L = ["# T26 results (C: guarantee-value stress test and alpha frontier; D: budget-paced floor)", ""]
S = load("T26_STRESS.jsonl.gz")
L += ["## C. Stable worlds: share of promoted worlds with an unnecessary rollback (exact 95% interval), native h = 8 not recalibrated", "",
      "| generator (rho, a_good) | Stop | VE5b | DECuSum | NativeDECuSum h=8 |", "|---|---|---|---|---|"]
GEN = {"A": (0.25, 0.4), "B": (0.25, 0.2), "C": (0.25, 0.0), "D": (0.5, 0.4), "E": (0.10, 0.4)}
nat_fail = False; lvl_ok = True
for g, (rho, ag) in GEN.items():
    row = []
    for arm in ("Stop", "VE5b", "DECuSum", "NativeDECuSum"):
        k, n = share(S[(f"{g}_stable", arm, 0.05)]); lo, hi = cp(k, n) if n else (float("nan"),) * 2
        row.append(f"{k}/{n} = {k / max(n, 1):.3f} [{lo:.3f}, {hi:.3f}]")
        if arm == "NativeDECuSum" and n and lo > 0.10: nat_fail = True
        if arm != "NativeDECuSum" and n and hi > 0.05: lvl_ok = False
    L.append(f"| {g} ({rho}, {ag}) | " + " | ".join(row) + " |")
L += ["", "## C. Early strong reversal (onset 500, adv 0.4): mean net cost (detected share)", "", "| generator | Stop | VE5b | DECuSum | NativeDECuSum h=8 |", "|---|---|---|---|---|"]
for g in GEN:
    row = []
    for arm in ("Stop", "VE5b", "DECuSum", "NativeDECuSum"):
        rs = S[(f"{g}_early", arm, 0.05)]; row.append(f"{np.mean([r['cost'] for r in rs]):.1f} ({np.mean([r['detected'] for r in rs]):.2f})")
    L.append(f"| {g} | " + " | ".join(row) + " |")
verdict = "the guarantee is what transfers" if (nat_fail and lvl_ok) else ("no transfer failure shown" if not nat_fail else "mixed")
L += ["", f"Preregistered reading: native lower bound above 0.10 in at least one stable generator: {nat_fail}; every level-alpha arm upper bound at most 0.05 in all stable generators: {lvl_ok}. Verdict: **{verdict}**.", ""]
A = load("T26_ALPHA.jsonl.gz")
L += ["## C. alpha frontier, VE5b, generator A (seeds 151500-151999)", "", "| alpha | stable: unnecessary-rollback share [exact 95%] | stable cost | early cost | early detected |", "|---|---|---|---|---|"]
for al in (0.01, 0.05, 0.20):
    k, n = share(A[("A_stable", "VE5b", al)]); lo, hi = cp(k, n)
    L.append(f"| {al} | {k}/{n} = {k / n:.3f} [{lo:.3f}, {hi:.3f}] | {np.mean([r['cost'] for r in A[('A_stable','VE5b',al)]]):.1f} | {np.mean([r['cost'] for r in A[('A_early','VE5b',al)]]):.1f} | {np.mean([r['detected'] for r in A[('A_early','VE5b',al)]]):.2f} |")
P = load("T26_PACED.jsonl.gz")
L += ["", "## D. Budget-paced floor (post-confirmation, seeds 150500-150999), paired cost difference VE5bPaced - VE5b (bootstrap 95%)", "", "| scenario | Stop | VE5b | VE5bPaced | paced - VE5b [95%] | budget exhausted (VE5b / paced) |", "|---|---|---|---|---|---|"]
rng = np.random.default_rng(0)
for scn in ("S01_stable", "S03_strong_early", "S04_strong_middle", "S10_long_fixed_budget"):
    g = {a: {r["seed"]: r for r in P[(scn, a, 0.05)]} for a in ("Stop", "VE5b", "VE5bPaced")}
    seeds = sorted(g["VE5b"]); d = np.array([g["VE5bPaced"][s]["cost"] - g["VE5b"][s]["cost"] for s in seeds])
    bs = [d[rng.integers(0, len(d), len(d))].mean() for _ in range(2000)]
    L.append(f"| {scn} | {np.mean([g['Stop'][s]['cost'] for s in seeds]):.1f} | {np.mean([g['VE5b'][s]['cost'] for s in seeds]):.1f} | {np.mean([g['VE5bPaced'][s]['cost'] for s in seeds]):.1f} | {d.mean():+.1f} [{np.percentile(bs,2.5):+.1f}, {np.percentile(bs,97.5):+.1f}] | {np.mean([g['VE5b'][s]['exhausted'] for s in seeds]):.2f} / {np.mean([g['VE5bPaced'][s]['exhausted'] for s in seeds]):.2f} |")
(D / "T26_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
