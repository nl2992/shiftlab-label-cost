"""T27 analysis per T27_PREREGISTRATION.md (A, B, C, D). Writes T27_RESULTS.md."""
import gzip, json, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parents[3]; D_ = ROOT / "docs/promising_directions/ijcai27"
rng = np.random.default_rng(0)
L = ["# T27 results (ARIS round 1)", ""]

# A: tightness
paired = {(r["pi"], r["p1"]): r for r in json.load(open(D_ / "T07_DP_PAIRED.json"))}
stop = defaultdict(list)
for l in gzip.open(D_ / "T07_ARMS.jsonl.gz", "rt"):
    r = json.loads(l)
    if r["arm"] == "stop": stop[(r["pi"], r["p1"])].append((r["i"], r["cost"]))
bound = {}
for l in open(D_ / "T26_B_BOUND.md"):
    if l.startswith("| 0."):
        c = [x.strip() for x in l.strip().strip("|").split("|")]; bound[(float(c[0]), float(c[1]))] = float(c[2])
L += ["## A. Bound against the zero-delay optimum's saving over Stop (T07 worlds, c_q 0.10)", "", "| pi | p1 | bound | DP saving over Stop | ratio |", "|---|---|---|---|---|"]
ratios = []
for (pi, p1), b in sorted(bound.items()):
    s = np.array([c for _, c in sorted(stop[(pi, p1)])]); dp = np.array(paired[(pi, p1)]["cost"])
    sav = (s - dp).mean(); ratio = b / sav if sav > 0.5 else float("nan"); ratios.append(ratio)
    L.append(f"| {pi} | {p1} | {b:.1f} | {sav:.1f} | {ratio:.2f} |")
ok = sum(1 for r in ratios if r == r and r <= 2); med = np.nanmedian(ratios)
L += ["", f"Cells with ratio at most 2: {ok} of 9 (cells with DP saving below 0.5 have no ratio). Median ratio {med:.2f}. Reading: " + ("within a factor 2 in at least 6 of 9 cells" if ok >= 6 else "loose; the paper reports the median ratio"), ""]

# B: native h=8 on the frozen block
base = defaultdict(dict)
for l in gzip.open(D_ / "T10_RUNS.jsonl.gz", "rt"):
    r = json.loads(l)
    if r["scn"] in ("S03_strong_early", "S04_strong_middle", "S05_strong_late"): base[(r["scn"], r["arm"])][r["seed"]] = r["cost"]
nat = defaultdict(dict)
for l in gzip.open(D_ / "T27_NATIVE8.jsonl.gz", "rt"):
    r = json.loads(l); nat[r["scn"]][r["seed"]] = r["cost"]
def pb(x):
    x = np.asarray(x); bs = [x[rng.integers(0, len(x), len(x))].mean() for _ in range(2000)]; return x.mean(), np.percentile(bs, 2.5), np.percentile(bs, 97.5)
L += ["## B. Frozen block (seeds 147000-147499), mean paired cost difference [95% bootstrap]", "", "| scenario | Native h=8 mean cost | DECuSum - Native8 | VE5b - Native8 | VE5b - VE4 |", "|---|---|---|---|---|"]
for scn in ("S03_strong_early", "S04_strong_middle", "S05_strong_late"):
    seeds = sorted(nat[scn]); g = lambda a: np.array([base[(scn, a)][s] for s in seeds]); n8 = np.array([nat[scn][s] for s in seeds])
    cells = []
    for x in (g("DECuSum") - n8, g("VE5b") - n8, g("VE5b") - g("VE4")):
        m, lo, hi = pb(x); cells.append(f"{m:+.1f} [{lo:+.1f}, {hi:+.1f}]")
    L.append(f"| {scn} | {n8.mean():.1f} | " + " | ".join(cells) + " |")
L.append("")

# C: break-even under weightings and leave-one-out
import t13_breakeven as T13, t11_prevalence as P
gt = P.ground_truth(); d = T13.load()
keys = [k for k in gt if (*k, "VE5b") in d and (*k, "P7s_stop") in d]
fams = sorted({T13.fam(k[0]) for k in keys})
diff = {k: T13.episode_diff(d, k, 0.05, 5.0) for k in keys}
def stats(ks):
    rev = [-diff[k] for k in ks if gt[k]["main"]]; non = [diff[k] for k in ks if not gt[k]["main"]]
    g, e = np.mean(rev), np.mean(non); return (e / (g + e) if g > 0 and g + e > 0 else float("nan")), g, e, np.mean([gt[k]["main"] for k in ks])
ps, g, e, prev = stats(keys)
byf = {f: [k for k in keys if T13.fam(k[0]) == f] for f in fams}
gf = [np.mean([-diff[k] for k in ks if gt[k]["main"]]) for ks in byf.values() if any(gt[k]["main"] for k in ks)]
ef = [np.mean([diff[k] for k in ks if not gt[k]["main"]]) for ks in byf.values() if any(not gt[k]["main"] for k in ks)]
ge, ee = np.mean(gf), np.mean(ef); pse = ee / (ge + ee) if ge > 0 else float("nan"); preve = np.mean([np.mean([gt[k]["main"] for k in ks]) for ks in byf.values()])
folds = []
for f in fams:
    ks = [k for k in keys if T13.fam(k[0]) != f]; psf, _, _, pr = stats(ks); folds.append((f, pr, psf, pr < psf))
nok = sum(x[3] for x in folds)
L += ["## C. Break-even robustness (11 registered families, main definition, c_q 0.05, c_s 5)", "",
      f"- Episode weighting: prevalence {prev:.3f}, g {g:.1f}, e {e:.1f}, pi* {ps:.3f}.",
      f"- Equal-family weighting: prevalence {preve:.3f}, g {ge:.1f} (over {len(gf)} families with reversals), e {ee:.1f}, pi* {pse:.3f}.",
      f"- Leave-one-family-out (episode weighting): prevalence below pi* in {nok} of {len(folds)} folds.", "", "| left out | prevalence | pi* | below |", "|---|---|---|---|"]
L += [f"| {f} | {pr:.3f} | {psf:.3f} | {b} |" for f, pr, psf, b in folds]
keep = (prev < ps) and (preve < pse) and nok >= 10
L += ["", "Reading: the claim 'prevalence lies below break-even' " + ("stays" if keep else "is indeterminate; quote both weightings"), ""]

# D: class-wise across D
rows = defaultdict(list)
for l in gzip.open(D_ / "T27_CW.jsonl.gz", "rt"):
    r = json.loads(l); rows[(r["kind"], r["arm"], r["D"])].append(r)
L += ["## D. Class-wise certificate across delay (fresh seeds 160000-160199, 200 worlds per cell)", "", "| D | arm | early: detected | early: mean cost | stable: unnecessary-rollback worlds | stable: mean cost |", "|---|---|---|---|---|---|"]
for D in (1, 2, 4, 8, 24):
    for arm in ("VE5b", "VE5bCW"):
        e_, s_ = rows[("early", arm, D)], rows[("stable", arm, D)]
        L.append(f"| {D} | {arm} | {np.mean([r['detected'] for r in e_]):.2f} | {np.mean([r['cost'] for r in e_]):.1f} | {sum(r['unnecessary_rb'] > 0 for r in s_)}/{sum(r['promoted'] for r in s_)} | {np.mean([r['cost'] for r in s_]):.1f} |")
det4 = [np.mean([r["detected"] for r in rows[("early", "VE5bCW", D)]]) for D in (1, 2, 4)]
L += ["", f"Class-wise detection at D = 1, 2, 4: {det4[0]:.2f}, {det4[1]:.2f}, {det4[2]:.2f}. Reading: " + ("useful power (>= 0.5) at D <= 4" if min(det4) >= 0.5 else "not at least 0.5 at every D <= 4; weak-null validity is not practically attainable at these budgets beyond the delay range where detection stays above 0.5 (see table)")]
(D_ / "T27_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
