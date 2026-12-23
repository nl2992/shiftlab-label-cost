"""T30 analysis per T30_PREREGISTRATION.md (A, B, C). Writes T30_RESULTS.md."""
import gzip, json, sys, collections
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t11_prevalence as P, t13_breakeven as T13, t01_economic_bound as E  # noqa: E402
ROOT = Path(__file__).resolve().parents[3]; D_ = ROOT / "docs/promising_directions/ijcai27"
rng = np.random.default_rng(0)
L = ["# T30 results (ARIS round 4 todos 3, 4, 5)", ""]
# A
new = collections.defaultdict(dict)
for l in gzip.open(D_ / "T28_RUNS.jsonl.gz", "rt"):
    r = json.loads(l); new[(r["stream"], r["episode"], r["arm"])][r["seed"]] = r["cost"]
gt = P.ground_truth()
keys = [k for k in gt if (*k, "VE5b") in new and (*k, "StopMatched") in new]
diff = {k: np.mean(list(new[(*k, "VE5b")].values())) - np.mean(list(new[(*k, "StopMatched")].values())) for k in keys}
fams = sorted({T13.fam(k[0]) for k in keys}); byf = {f: [k for k in keys if T13.fam(k[0]) == f] for f in fams}
out, drop = [], 0
for _ in range(4000):
    pick = rng.choice(len(fams), len(fams)); kk = [k for i in pick for k in byf[fams[i]]]
    rev = [-diff[k] for k in kk if gt[k]["main"]]; non = [diff[k] for k in kk if not gt[k]["main"]]
    if not rev or not non: drop += 1; continue
    g, e = np.mean(rev), np.mean(non)
    if g <= 0: out.append(np.inf if e > 0 else np.nan); continue            # no saving and a positive cost: VE5b never pays, so break-even exceeds any prevalence
    out.append(e / (g + e) - np.mean([gt[k]["main"] for k in kk]))
out = np.array(out, dtype=float); out = out[~np.isnan(out)]
fin = out[np.isfinite(out)]
p5 = np.percentile(out, 5); sh = float((out > 0).mean())
L += ["## A. Paired family bootstrap of pi* - prevalence (matched promotion, 11 families, 4000 resamples)", "",
      f"Discarded resamples (no reversal or no stable episode): {drop}. Resamples with no saving (g <= 0, e > 0: VE5b never pays; counted as break-even above prevalence): {int((out == np.inf).sum())}.",
      f"5th percentile of pi* - prevalence: {p5:.3f}; median {np.median(out):.3f}; share of resamples with pi* > prevalence: {sh:.3f}.",
      "Reading (preregistered): " + ("the directional claim stays" if p5 > 0 else "the abstract drops the directional claim; the body reports the share above"), ""]
# B
rows = [json.loads(l) for l in gzip.open(D_ / "T30_B_RUNS.jsonl.gz", "rt")]
rbs = [(r["stream"], r["episode"], t, s) for r in rows for t, s in zip(r["rollbacks"], r["post_share"]) if r["t_prom"] >= 0]
prom = [r for r in rows if r["t_prom"] >= 0]
inside = [x for x in rbs if 1000 <= x[2] < 2000]
sh_ = [x[3] for x in rbs if x[3] is not None]
L += ["## B. Rollback timing on window-stable ForestCoverType and Electricity episodes (VE5b rerun, seeds 10000-10049)", "",
      f"Promoted runs {len(prom)} of {len(rows)}; runs with a rollback {sum(1 for r in prom if r['rollbacks'])}; rollbacks {len(rbs)}; inside events 1000-1999: {len(inside)} ({len(inside) / max(len(rbs), 1):.2f}).",
      f"Median post-rollback challenger loss share over the next 300 events: {np.median(sh_):.3f} (n {len(sh_)}); share of rollbacks with loss share > 0.5: {np.mean(np.array(sh_) > 0.5):.2f}.", "",
      "| dataset | episode | promoted runs | runs with rollback | median rollback index | median post-rollback loss share |", "|---|---|---|---|---|---|"]
for k in sorted({(r["stream"], r["episode"]) for r in rows}):
    rr = [r for r in prom if (r["stream"], r["episode"]) == k]; x = [(t, s) for r in rr for t, s in zip(r["rollbacks"], r["post_share"])]
    L.append(f"| {k[0]} | {k[1]} | {len(rr)} | {sum(1 for r in rr if r['rollbacks'])} | {np.median([t for t, _ in x]) if x else '-'} | {('%.2f' % np.median([s for _, s in x if s is not None])) if x else '-'} |")
cond = np.median(sh_) > 0.5 or len(inside) < 0.5 * len(rbs)
L += ["", "Reading (preregistered): " + ("responses to underperformance; the word 'unnecessary' is dropped for these rollbacks" if cond else "the word 'unnecessary' stays for these rollbacks"), ""]
# C
spans, rem = [], []
for k in gt:
    if not gt[k]["main"]: continue
    z = np.load(P.R / f"{k[0]}.npz"); a, b = z["l0"][k[1]][1000:2000].astype(int), z["l1"][k[1]][1000:2000].astype(int)
    cum = np.cumsum(b - a); on = int(np.argmin(cum)); end = on + int(np.argmax(cum[on:]))
    spans.append(end - on); rem.append(1000 - on)
spans, rem = np.array(spans), np.array(rem)
thr = lambda H: E.min_delta(0.063, int(H), q0=0.5, c_q=0.05)
L += ["## C. Measured reversal span (main-definition reversal episodes, events 1000-1999)", "",
      f"Episodes {len(spans)}. Span (onset to the maximum of the cumulative excess): mean {spans.mean():.0f}, median {np.median(spans):.0f} events. Remaining span 1000 - onset: mean {rem.mean():.0f}.",
      f"Proposition 5 threshold at pi 0.063, c_q 0.05, q0 0.5: at the mean measured span {thr(spans.mean()):.3f}; at the median span {thr(np.median(spans)):.3f}; at the mean remaining span {thr(rem.mean()):.3f}; observed Delta 0.27.",
      "Reading (preregistered): " + ("the observed strength clears the any-monitor bound at the measured span" if 0.27 > thr(spans.mean()) else "the bound is NOT cleared at the measured span")]
(D_ / "T30_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))

M = ["", "## Post hoc additions (round 5 review; descriptive)", ""]
pre, rho = [], []
for r in prom:
    z = np.load(P.R / f"{r['stream']}.npz"); a_, b_ = z["l0"][r["episode"]].astype(int), z["l1"][r["episode"]].astype(int)
    for t in r["rollbacks"]:
        x, y = a_[r["t_prom"]:t], b_[r["t_prom"]:t]; dis = x != y
        if dis.sum(): pre.append(float((y > x).sum() / dis.sum()))
M.append(f"- Challenger loss share on disagreements from promotion to rollback: median {np.median(pre):.3f} (n {len(pre)}), share above 0.5: {np.mean(np.array(pre) > 0.5):.2f}; median promotion-to-rollback {np.median([t - r['t_prom'] for r in prom for t in r['rollbacks']]):.0f} events.")
for k in gt:
    if gt[k]["main"]:
        z = np.load(P.R / f"{k[0]}.npz"); a_, b_ = z["l0"][k[1]][1000:2000].astype(int), z["l1"][k[1]][1000:2000].astype(int); rho.append(float((a_ != b_).mean()))
M.append(f"- Measured disagreement rate of the 24 reversal episodes (window 1000-1999): median {np.median(rho):.3f}, mean {np.mean(rho):.3f}, range {min(rho):.2f}-{max(rho):.2f}; the t01 threshold at the median is {E.min_delta(0.063, 730, q0=0.5, c_q=0.05, rho=float(np.median(rho))):.3f}.")
open(D_ / "T30_RESULTS.md", "a").write("\n".join(M) + "\n"); print("\n".join(M))
