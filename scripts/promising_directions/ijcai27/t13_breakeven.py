"""T13: break-even reversal prevalence of VE5b against stop-at-verdict on natural-drift data, per source family, with bootstrap intervals and price sensitivity,
compared with the T01 necessary-condition threshold. pi* = e / (g + e), g = mean cost saving per reversal episode, e = mean extra cost per non-reversal episode
(VE5b minus P7s_stop, averaged over seeds within episode). Reversal episodes use the main definition of T11. Duration is not varied (it needs re-simulation of the runs)."""
import gzip
import json
import collections
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t11_prevalence as P  # noqa: E402
import t01_economic_bound as E  # noqa: E402
R = ROOT / "docs/promising_directions/results/d2"
rng = np.random.default_rng(0)
CQ0, CS0 = 0.05, 5.0                                   # prices used when the runs were made


def load():
    d = collections.defaultdict(list)
    for f in ("insects_runs.jsonl.gz", "usp_runs.jsonl.gz", "uci_runs.jsonl.gz"):
        for l in gzip.open(R / f, "rt"):
            r = json.loads(l)
            if r["arm"] in ("VE5b", "P7s_stop"):
                d[(r["stream"], r["episode"], r["arm"])].append((r["cost"], r["labels"], int(r["promoted"]) + r["rb_early"] + r["rb_late"]))
    return d


def fam(name):
    return P.family(name)


def episode_diff(d, k, cq, cs):
    a, b = d[(*k, "VE5b")], d[(*k, "P7s_stop")]
    adj = lambda rows: np.mean([c + (cq - CQ0) * n + (cs - CS0) * s for c, n, s in rows])
    return adj(a) - adj(b)


def pi_star(diffs_rev, diffs_non):
    g, e = -np.mean(diffs_rev), np.mean(diffs_non)
    return (e / (g + e)) if g + e > 0 and g > 0 else (0.0 if e <= 0 else np.nan), g, e


def main():
    gt = P.ground_truth(); d = load()
    keys = [k for k in gt if (*k, "VE5b") in d and (*k, "P7s_stop") in d]
    fams = sorted({fam(k[0]) for k in keys})
    out = ["# T13 break-even prevalence (VE5b against stop-at-verdict, natural drift)", "",
           f"Episodes: {len(keys)} over {len(fams)} source families (the D2, D3 and D4 runs; the spliced streams have no natural ground truth). Reversal = main definition (T11). Costs recomputed at the stated prices from the stored cost, labels and switches (stored runs used c_q 0.05 and c_s 5). pi* = e / (g + e); g = saving per reversal episode, e = extra cost per non-reversal episode. Intervals: bootstrap over source families (pooled) or over episodes (within a family). Duration is not varied.", ""]
    for cq, cs in ((0.05, 5.0), (0.025, 2.5), (0.10, 5.0), (0.05, 10.0), (0.20, 20.0)):
        diffs = {k: episode_diff(d, k, cq, cs) for k in keys}
        rev = [k for k in keys if gt[k]["main"]]; non = [k for k in keys if not gt[k]["main"]]
        ps, g, e = pi_star([diffs[k] for k in rev], [diffs[k] for k in non])
        bs = []
        for _ in range(2000):
            pick = rng.choice(len(fams), len(fams))
            kk = [k for i in pick for k in keys if fam(k[0]) == fams[i]]
            r_ = [diffs[k] for k in kk if gt[k]["main"]]; n_ = [diffs[k] for k in kk if not gt[k]["main"]]
            if r_ and n_:
                bs.append(pi_star(r_, n_)[0])
        bs = np.array([b for b in bs if b == b])
        prev = len(rev) / len(keys)
        out += [f"## Prices c_q {cq}, c_s {cs}", "", f"Pooled: gain per reversal episode g = {g:+.1f}, extra per non-reversal episode e = {e:+.1f}, break-even pi* = {ps:.3f} [{np.percentile(bs,2.5):.3f}, {np.percentile(bs,97.5):.3f}] (family bootstrap), observed prevalence {prev:.3f}; VE5b {'pays' if prev > ps else 'does not pay'} on average at these prices.", ""]
        if (cq, cs) == (0.05, 5.0):
            out += ["| family | episodes | reversal episodes | observed prevalence | g (saving per reversal) | e (extra per non-reversal) | pi* [95% CI over episodes] | prevalence above pi* |", "|---|---|---|---|---|---|---|---|"]
            for f in fams:
                ks = [k for k in keys if fam(k[0]) == f]; r_ = [diffs[k] for k in ks if gt[k]["main"]]; n_ = [diffs[k] for k in ks if not gt[k]["main"]]
                if not r_:
                    out.append(f"| {f} | {len(ks)} | 0 | 0.000 | n/a | {np.mean(n_):+.1f} | n/a (no reversal observed) | no |"); continue
                ps_, g_, e_ = pi_star(r_, n_ if n_ else [0.0])
                bs_ = []
                for _ in range(1000):
                    rr = rng.choice(r_, len(r_)); nn = rng.choice(n_, len(n_)) if n_ else [0.0]
                    bs_.append(pi_star(rr, nn)[0])
                bs_ = np.array([b for b in bs_ if b == b])
                out.append(f"| {f} | {len(ks)} | {len(r_)} | {len(r_)/len(ks):.3f} | {g_:+.1f} | {e_:+.1f} | {ps_:.3f} [{np.percentile(bs_,2.5):.3f}, {np.percentile(bs_,97.5):.3f}] | {'yes' if len(r_)/len(ks) > ps_ else 'no'} |")
            out.append("")
    # comparison with T01: Delta needed vs Delta observed
    rev = [k for k in keys if gt[k]["main"]]
    obs_delta = 2 * (np.mean([gt[k]["lose_share"] for k in rev]) - 0.5)
    prev = len(rev) / len(keys)
    out += ["## Comparison with the corrected necessary condition (T01, Proposition 5')", "",
            f"Observed: pooled prevalence {prev:.3f}, mean reversal strength Delta = 2(loss share - 1/2) = {obs_delta:.3f}. T01's smallest reversal strength at which any level-alpha monitor with c_q 0.05, rho 0.25, D 24, c_s 5 could beat stop-at-verdict (necessary condition, q0 = 1/2), by horizon H (events after promotion):", "",
            "| H | Delta needed at pi = observed | at pi = 0.02 | at pi = 0.17 | Delta observed |", "|---|---|---|---|---|"]
    for H in (300, 1000, 3000):
        out.append(f"| {H} | {E.min_delta(prev, H):.3f} | {E.min_delta(0.02, H):.3f} | {E.min_delta(0.17, H):.3f} | {obs_delta:.3f} |")
    out += ["", "Reading: where the needed Delta exceeds the observed one, no monitor can pay at that prevalence regardless of design; the table reports where observed strength sits against the bound."]
    (ROOT / "docs/promising_directions/ijcai27/T13_BREAKEVEN.md").write_text("\n".join(out) + "\n"); print("\n".join(out))


if __name__ == "__main__":
    main()
