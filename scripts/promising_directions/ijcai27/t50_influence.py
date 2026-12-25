"""T50 per T50_PREREGISTRATION.md: influence and robustness of the matched break-even, kinds of underperformance."""
import collections
import gzip
import itertools
import json
import sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import t11_prevalence as P, t13_breakeven as T13  # noqa: E402
D = HERE.parents[2] / "docs/promising_directions/ijcai27"
runs = collections.defaultdict(dict)
for l in gzip.open(D / "T28_RUNS.jsonl.gz", "rt"):
    r = json.loads(l); runs[(r["stream"], r["episode"], r["arm"])][r["seed"]] = r
gt = P.ground_truth()
keys = [k for k in gt if (*k, "VE5b") in runs and (*k, "StopMatched") in runs]
fams = sorted({T13.fam(k[0]) for k in keys})


def mdiff(k, cq, cs):
    def c(arm):
        return np.mean([r["cost"] + (cq - 0.05) * r["labels"] + (cs - 5.0) * r["n_rb"] for r in runs[(*k, arm)].values()])
    return c("VE5b") - c("StopMatched")


def spec(ks, var, weight, cq, cs):
    dif = {k: mdiff(k, cq, cs) for k in ks}
    rev = [k for k in ks if gt[k][var]]; non = [k for k in ks if not gt[k][var]]
    if not rev or not non: return None
    if weight == "episode":
        g, e = np.mean([-dif[k] for k in rev]), np.mean([dif[k] for k in non]); prev = len(rev) / len(ks)
    else:
        by = collections.defaultdict(list)
        for k in ks: by[T13.fam(k[0])].append(k)
        gf = [np.mean([-dif[k] for k in v if gt[k][var]]) for v in by.values() if any(gt[k][var] for k in v)]
        ef = [np.mean([dif[k] for k in v if not gt[k][var]]) for v in by.values() if any(not gt[k][var] for k in v)]
        g, e = np.mean(gf), np.mean(ef); prev = np.mean([np.mean([gt[k][var] for k in v]) for v in by.values()])
    if g <= 0 or g + e <= 0: return None
    ps = e / (g + e)
    return ps, prev, ps - prev


excl = [("none", [])] + [("one", [f]) for f in fams] + [("two", list(p)) for p in itertools.combinations(fams, 2)] + [("EF", ["usp_Electricity", "usp_ForestCoverType"])]
res = []
for etype, drop in excl:
    ks = [k for k in keys if T13.fam(k[0]) not in drop]
    for var in P.VARS:
        for w in ("episode", "family"):
            for cq in (0.025, 0.05, 0.10):
                for cs in (2.5, 5.0, 10.0):
                    s = spec(ks, var, w, cq, cs)
                    res.append(dict(etype=etype, drop=drop, var=var, w=w, cq=cq, cs=cs, out=s))
L = ["# T50 results: influence and robustness of the matched break-even, and kinds of underperformance", "", "Preregistration: T50_PREREGISTRATION.md. Reuses T28 runs; no new simulation.", "",
     "## Influence over specifications", "", "| exclusion | specifications | defined | pi* above prevalence | quartiles of pi* minus prevalence | min | max |", "|---|---|---|---|---|---|---|"]
for et in ("none", "one", "two", "EF"):
    rr = [r for r in res if r["etype"] == et]; df = [r["out"][2] for r in rr if r["out"]]
    q = np.quantile(df, [0.25, 0.5, 0.75]) if df else [np.nan] * 3
    L.append(f"| {et} | {len(rr)} | {len(df)} | {sum(x > 0 for x in df)} | {q[0]:.3f}, {q[1]:.3f}, {q[2]:.3f} | {min(df):.3f} | {max(df):.3f} |")
alld = [r["out"][2] for r in res if r["out"]]
L += ["", f"All specifications: defined {len(alld)} of {len(res)}; pi* above prevalence in {sum(x > 0 for x in alld)} ({np.mean([x > 0 for x in alld]):.3f}); median difference {np.median(alld):.3f}.", "",
      "By reversal definition and weighting (no exclusion, price 0.05 and 5):", "", "| definition | weighting | pi* | prevalence | difference |", "|---|---|---|---|---|"]
for var in P.VARS:
    for w in ("episode", "family"):
        r = [x for x in res if x["etype"] == "none" and x["var"] == var and x["w"] == w and x["cq"] == 0.05 and x["cs"] == 5.0][0]["out"]
        L.append(f"| {var} | {w} | {r[0]:.3f} | {r[1]:.3f} | {r[2]:.3f} |" if r else f"| {var} | {w} | undefined | | |")
neg = [r for r in res if r["out"] and r["out"][2] <= 0]
cnt = collections.Counter((r["etype"], r["var"], r["w"]) for r in neg)
L += ["", "Specifications with pi* at or below prevalence, by (exclusion, definition, weighting): " + ("; ".join(f"{k} x{v}" for k, v in cnt.most_common(12)) if cnt else "none"), ""]
# kinds of underperformance
rows = []
for k in keys:
    z = np.load(P.R / f"{k[0]}.npz"); a, b = z["l0"][k[1]][1000:2000].astype(int), z["l1"][k[1]][1000:2000].astype(int)
    dis = a != b
    def win(lo, hi):
        n = int(dis[lo:hi].sum()); ex = int((b[lo:hi] - a[lo:hi]).sum()); return n, (int((b[lo:hi] > a[lo:hi]).sum()) / n if n else 0.0), ex
    n, sh, ex = win(750, 1000)
    main = gt[k]["main"]
    pers = main and n >= 20 and sh >= 0.55 and ex > 0
    fluct = (not main) and any((lambda w: w[0] >= 20 and w[1] >= 0.60 and w[2] >= 5)(win(s, s + 250)) for s in range(0, 751, 50))
    cat = "persistent" if pers else ("temporary" if main else ("fluctuation" if fluct else "stable"))
    rb = [r["n_rb"] > 0 for r in runs[(*k, "VE5b")].values() if r["promoted"]]
    rows.append(dict(f=T13.fam(k[0]), cat=cat, d=mdiff(k, 0.05, 5.0), rb=np.mean(rb) if rb else np.nan, onset=gt[k]["onset"], dur=gt[k]["duration"]))
L += ["## Kinds of underperformance (events 1000-1999, T11 main definition)", "", "| family | persistent | temporary | fluctuation | stable |", "|---|---|---|---|---|"]
for f in fams:
    c = collections.Counter(r["cat"] for r in rows if r["f"] == f)
    L.append(f"| {f} | {c['persistent']} | {c['temporary']} | {c['fluctuation']} | {c['stable']} |")
L += ["", "| category | episodes | mean matched cost change (VE5b minus Stop-matched) | share of promoted runs with a rollback | mean onset | mean duration |", "|---|---|---|---|---|---|"]
for cat in ("persistent", "temporary", "fluctuation", "stable"):
    rr = [r for r in rows if r["cat"] == cat]
    L.append(f"| {cat} | {len(rr)} | {np.mean([r['d'] for r in rr]):.1f} | {np.nanmean([r['rb'] for r in rr]):.2f} | {np.mean([r['onset'] for r in rr if cat in ('persistent', 'temporary')]) if cat in ('persistent', 'temporary') and rr else float('nan'):.0f} | {np.mean([r['dur'] for r in rr if cat in ('persistent', 'temporary')]) if cat in ('persistent', 'temporary') and rr else float('nan'):.0f} |")
(D / "T50_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
