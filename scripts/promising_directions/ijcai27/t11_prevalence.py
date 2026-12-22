"""T11 (P3-18A): policy-independent natural-reversal prevalence over every natural-drift file (Insects, USP, UCI/D4).
Definitions as preregistered in confirmation/P3_03_PREREGISTRATION.md (loose / main / strict) computed on the paired losses in events [1000, 2000) of each eligible episode.
Source families: Insects (10 streams, one sensor family), each USP dataset, Beijing (12 stations of one city), Appliances.
Uncertainty: bootstrap over source families (pooled prevalence) and the family-equal-weighted mean."""
import gzip
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
R = ROOT / "docs/promising_directions/results/d2"
C = ROOT / "docs/promising_directions/confirmation"
VARS = {"loose": (0.52, 50, 5), "main": (0.55, 100, 10), "strict": (0.60, 100, 20)}


def family(name):
    if name.startswith("insects"):
        return "insects"
    if name.startswith("uci_beijing"):
        return "beijing"
    return name


def load_meta():
    meta = {}
    for f in ("D3_USP_STREAMS.json", "D4_UCI_STREAMS.json"):
        for k, v in json.load(open(C / f)).items():
            if v.get("valid"):
                meta[k] = v
    # Insects metadata stores only the count of eligible episodes; the episodes are those that appear in the run file
    ins = defaultdict(set)
    for line in gzip.open(R / "insects_runs.jsonl.gz", "rt"):
        r = json.loads(line); ins[r["stream"]].add(r["episode"])
    for k, eps in ins.items():
        meta[k] = dict(eligible_episodes=sorted(eps), valid=True)
    return meta


def episode_stats(z, ep):
    a, b = z["l0"][ep][1000:2000].astype(int), z["l1"][ep][1000:2000].astype(int)
    dis = a != b
    n = int(dis.sum()); lose = int((b > a).sum()); ex = int((b - a).sum())
    d = (b - a)
    cum = np.cumsum(d)
    onset = int(np.argmin(cum)) if n else 0          # change-point estimate: where the cumulative excess (challenger minus incumbent) starts its final rise
    return dict(n_dis=n, lose_share=lose / max(n, 1), excess=ex, onset=onset, duration=1000 - onset,
                **{v: bool(n >= mn and lose / max(n, 1) >= fr and ex >= xs) for v, (fr, mn, xs) in VARS.items()})


def ground_truth():
    gt = {}
    for name, m in load_meta().items():
        z = np.load(R / f"{name}.npz")
        for ep in m["eligible_episodes"]:
            gt[(name, ep)] = episode_stats(z, ep)
    return gt


def boot_prev(gt, v, reps=4000, seed=0):
    rng = np.random.default_rng(seed)
    fams = sorted({family(k[0]) for k in gt})
    by = {f: [gt[k][v] for k in gt if family(k[0]) == f] for f in fams}
    pooled = np.mean([x for f in fams for x in by[f]])
    eq = np.mean([np.mean(by[f]) for f in fams])
    bp, be = [], []
    for _ in range(reps):
        pick = rng.choice(len(fams), len(fams))
        allx = [x for i in pick for x in by[fams[i]]]
        bp.append(np.mean(allx)); be.append(np.mean([np.mean(by[fams[i]]) for i in pick]))
    q = lambda x: (float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5)))
    return pooled, q(bp), eq, q(be), by


def main():
    gt = ground_truth()
    eps = sorted(gt)
    fams = sorted({family(k[0]) for k in eps})
    L = ["# T11 natural-reversal prevalence audit (all natural-drift files)", "",
         f"Eligible episodes: {len(eps)} over {len({k[0] for k in eps})} files in {len(fams)} source families ({', '.join(fams)}). Definitions: loose (loss share >= 0.52, >= 50 disagreements, excess >= 5), main (0.55, 100, 10), strict (0.60, 100, 20), on events [1000, 2000) of the paired loss trajectories; policy-independent. Intervals: bootstrap over source families, 4000 resamples.", "",
         "| metric | loose | main | strict |", "|---|---|---|---|"]
    res = {v: boot_prev(gt, v) for v in VARS}
    L.append("| eligible episodes | " + " | ".join(str(len(eps)) for _ in VARS) + " |")
    L.append("| reversal episodes | " + " | ".join(str(sum(gt[k][v] for k in eps)) for v in VARS) + " |")
    L.append("| pooled prevalence [family bootstrap 95%] | " + " | ".join(f"{res[v][0]:.3f} [{res[v][1][0]:.3f}, {res[v][1][1]:.3f}]" for v in VARS) + " |")
    L.append("| family-equal-weighted prevalence [95%] | " + " | ".join(f"{res[v][2]:.3f} [{res[v][3][0]:.3f}, {res[v][3][1]:.3f}]" for v in VARS) + " |")
    for lab, key in (("mean loss share of the challenger on disagreements (reversals)", "lose_share"), ("mean excess loss, events (reversals)", "excess"),
                     ("mean estimated onset within the window, events (reversals)", "onset"), ("mean persistence to window end, events (reversals)", "duration")):
        vals = []
        for v in VARS:
            xs = [gt[k][key] for k in eps if gt[k][v]]
            vals.append(f"{np.mean(xs):.3f}" if key == "lose_share" else f"{np.mean(xs):.1f}" if xs else "-")
        L.append(f"| {lab} | " + " | ".join(vals) + " |")
    L += ["", "## Per source family (reversal episodes / eligible episodes)", "", "| family | files | eligible | loose | main | strict |", "|---|---|---|---|---|---|"]
    for f in fams:
        ks = [k for k in eps if family(k[0]) == f]
        L.append(f"| {f} | {len({k[0] for k in ks})} | {len(ks)} | " + " | ".join(f"{sum(gt[k][v] for k in ks)}" for v in VARS) + " |")
    L += ["", "## Per file (main definition)", "", "| file | eligible | reversals |", "|---|---|---|"]
    for n in sorted({k[0] for k in eps}):
        ks = [k for k in eps if k[0] == n]
        L.append(f"| {n} | {len(ks)} | {sum(gt[k]['main'] for k in ks)} |")
    L += ["", "Query seeds do not add independent reversals: the paired loss trajectory of an episode is fixed by the frozen models and the data; seeds only change which labels a policy buys. The unit of independence is the source family, so the intervals above resample families, not episodes or seeds. The onset estimate is the argmin of the cumulative paired loss excess inside the window (not used by any policy)."]
    (ROOT / "docs/promising_directions/confirmation/T11_PREVALENCE.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
