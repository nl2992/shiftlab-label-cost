"""T28 analysis per T28_PREREGISTRATION.md. Writes T28_RESULTS.md."""
import gzip, json, sys, collections
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t11_prevalence as P, t13_breakeven as T13  # noqa: E402
ROOT = Path(__file__).resolve().parents[3]; D_ = ROOT / "docs/promising_directions/ijcai27"
rng = np.random.default_rng(0)
new = collections.defaultdict(dict)
for l in gzip.open(D_ / "T28_RUNS.jsonl.gz", "rt"):
    r = json.loads(l); new[(r["stream"], r["episode"], r["arm"])][r["seed"]] = r
old = collections.defaultdict(dict)
for f in ("insects_runs.jsonl.gz", "usp_runs.jsonl.gz", "uci_runs.jsonl.gz"):
    for l in gzip.open(T13.R / f, "rt"):
        r = json.loads(l)
        if r["arm"] in ("VE5b", "P7s_stop"): old[(r["stream"], r["episode"], r["arm"])][r["seed"]] = r
bad_rep = bad_prom = n = 0
for k, d in new.items():
    if k[2] != "VE5b": continue
    m = new[(k[0], k[1], "StopMatched")]
    for s, r in d.items():
        n += 1
        bad_rep += abs(r["cost"] - old[k][s]["cost"]) > 1e-9
        bad_prom += (r["promoted"] != m[s]["promoted"]) or (r["t_prom"] != m[s]["t_prom"])
L = ["# T28 results (ARIS round 2): matched-promotion break-even", "",
     f"Checks: {n} paired runs; VE5b reproduction mismatches {bad_rep}; promotion differences between VE5b and Stop-matched {bad_prom}.", ""]
gt = P.ground_truth()
keys = [k for k in gt if (*k, "VE5b") in new and (*k, "StopMatched") in new]
fams = sorted({T13.fam(k[0]) for k in keys})
def ep_mean(arm, k): return np.mean([r["cost"] for r in new[(*k, arm)].values()])
mdiff = {k: ep_mean("VE5b", k) - ep_mean("StopMatched", k) for k in keys}
ediff = {k: np.mean([r["cost"] for r in old[(*k, "VE5b")].values()]) - np.mean([r["cost"] for r in old[(*k, "P7s_stop")].values()]) for k in keys}
def stats(diff, ks):
    rev = [-diff[k] for k in ks if gt[k]["main"]]; non = [diff[k] for k in ks if not gt[k]["main"]]
    g, e = np.mean(rev), np.mean(non)
    return (e / (g + e) if g > 0 and g + e > 0 else float("nan")), g, e, np.mean([gt[k]["main"] for k in ks])
byf = {f: [k for k in keys if T13.fam(k[0]) == f] for f in fams}
def boot(diff):
    out = []
    for _ in range(2000):
        pick = rng.choice(len(fams), len(fams)); kk = [k for i in pick for k in byf[fams[i]]]
        r_ = [k for k in kk if gt[k]["main"]]; n_ = [k for k in kk if not gt[k]["main"]]
        if r_ and n_: out.append(stats(diff, kk)[0])
    out = np.array(out); out = out[~np.isnan(out)]
    return np.percentile(out, 2.5), np.percentile(out, 97.5)
for name, diff in (("Matched promotion (VE5b minus Stop-matched)", mdiff), ("End to end (VE5b minus P7s_stop, as in T13)", ediff)):
    ps, g, e, prev = stats(diff, keys); lo, hi = boot(diff)
    gf = [np.mean([-diff[k] for k in ks if gt[k]["main"]]) for ks in byf.values() if any(gt[k]["main"] for k in ks)]
    ef = [np.mean([diff[k] for k in ks if not gt[k]["main"]]) for ks in byf.values() if any(not gt[k]["main"] for k in ks)]
    pse = np.mean(ef) / (np.mean(gf) + np.mean(ef)) if np.mean(gf) > 0 else float("nan")
    folds = []
    for f in fams:
        ks = [k for k in keys if T13.fam(k[0]) != f]; psf, _, _, pr = stats(diff, ks); folds.append((f, pr, psf, pr < psf))
    L += [f"## {name}", "", f"- Episode weighting: g {g:.1f}, e {e:.1f}, pi* {ps:.3f} (family bootstrap 95% [{lo:.2f}, {hi:.2f}]); prevalence {prev:.3f}.",
          f"- Equal-family weighting: g {np.mean(gf):.1f}, e {np.mean(ef):.1f}, pi* {pse:.3f}.",
          f"- Leave-one-family-out: prevalence below pi* in {sum(x[3] for x in folds)} of {len(folds)} folds.", ""]
    if "Matched" in name:
        matched = (ps, sum(x[3] for x in folds), folds)
    L += ["| family | n episodes | reversals | mean cost change on reversal episodes | on stable episodes |", "|---|---|---|---|---|"]
    for f in fams:
        ks = byf[f]; r_ = [-diff[k] for k in ks if gt[k]["main"]]; s_ = [diff[k] for k in ks if not gt[k]["main"]]
        L.append(f"| {f} | {len(ks)} | {len(r_)} | {('%.1f' % -np.mean(r_)) if r_ else 'n/a'} | {('%.1f' % np.mean(s_)) if s_ else 'n/a'} |")
    L.append("")
ps, nok, folds = matched
keep = ps > 0.063 and nok >= 10
L += [f"Reading (preregistered): matched pi* {ps:.3f}; leave-one-out folds with prevalence below pi*: {nok} of 11. The sentence 'prevalence lies below break-even' " + ("stays." if keep else "does NOT stay; report the matched reading.")]
(D_ / "T28_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))

# Post hoc diagnostics requested by the round 3 review (descriptive, not registered)
M = ["", "## Post hoc diagnostics (round 3; descriptive, not preregistered)", ""]
fl = [x[2] for x in matched[2]]
M.append(f"- Matched leave-one-family-out pi* range: {min(fl):.2f} to {max(fl):.2f}.")
revk = [k for k in keys if gt[k]["main"]]; tot = sum(-mdiff[k] for k in revk)
top = sorted(revk, key=lambda k: -mdiff[k] * -1)[:0]
sv = sorted(((-mdiff[k], k) for k in revk), reverse=True)
M.append(f"- Reversal episodes with a positive matched saving: {sum(1 for v, _ in sv if v > 0)} of {len(sv)}; the two largest savings ({sv[0][0]:.1f}, {sv[1][0]:.1f}; {sv[0][1][0]}, {sv[1][1][0]}) are {(sv[0][0] + sv[1][0]) / (len(sv) * np.mean([v for v, _ in sv])) :.0%} of the total saving.")
rb = collections.defaultdict(lambda: [0, 0])
for k in keys:
    if gt[k]["main"]: continue
    for r in new[(*k, "VE5b")].values():
        if r["promoted"]: rb[T13.fam(k[0])][0] += 1; rb[T13.fam(k[0])][1] += r["n_rb"] > 0
M.append("- Share of promoted VE5b runs with a rollback on window-stable episodes, by family: " + "; ".join(f"{f} {v[1] / v[0]:.2f} ({v[0]} runs)" for f, v in sorted(rb.items())) + f"; overall {sum(v[1] for v in rb.values()) / sum(v[0] for v in rb.values()):.3f}.")
# source-level matched panel for the paper figure
src = {"usp": [k for k in keys if k[0].startswith("usp")], "insects": [k for k in keys if k[0].startswith("insects")], "uci": [k for k in keys if k[0].startswith("uci")]}
fig = {}
for s_, ks in src.items():
    ff = sorted({T13.fam(k[0]) for k in ks}); vals = [np.mean([mdiff[k] for k in ks if T13.fam(k[0]) == f]) for f in ff]
    bs = [np.mean(rng.choice(vals, len(vals))) for _ in range(2000)]
    fig[s_] = [float(np.mean(vals)), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5)), len(ff)]
json.dump(fig, open(D_ / "T28_FIG.json", "w"))
M.append("- Source-level matched VE5b minus Stop-matched, equal-family mean [family bootstrap] (fig_natural right panel): " + "; ".join(f"{k} {v[0]:+.1f} [{v[1]:+.1f}, {v[2]:+.1f}] ({v[3]} families)" for k, v in fig.items()))
open(D_ / "T28_RESULTS.md", "a").write("\n".join(M) + "\n"); print("\n".join(M))
