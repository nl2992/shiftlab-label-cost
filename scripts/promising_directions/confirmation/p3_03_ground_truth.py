"""P3-03: policy-independent natural-reversal ground truth and cross-tabulation (confirmation/P3_03_PREREGISTRATION.md)."""
import gzip, json
from collections import defaultdict
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]; R = ROOT / "docs/promising_directions/results/d2"; C = ROOT / "docs/promising_directions/confirmation"
meta = {**json.load(open(C / "D2_INSECTS_STREAMS.json")), **{k: v for k, v in json.load(open(C / "D3_USP_STREAMS.json")).items() if v["valid"]}}
VARS = {"loose": (0.52, 50, 5), "main": (0.55, 100, 10), "strict": (0.60, 100, 20)}
ARMS = ["VE5b", "VE3", "VE3b", "fr80_q05", "P7s_native", "P3b_ungated", "P7s_stop", "discern_literal"]
NAME = {"VE3b": "VE4", "fr80_q05": "front reserve", "P7s_native": "P7s native", "P3b_ungated": "ungated", "P7s_stop": "stop", "discern_literal": "DISCERN-literal"}
gt = {}
for name, m in meta.items():
    z = np.load(R / f"{name}.npz")
    for ep in m["eligible_episodes"]:
        a, b = z["l0"][ep][1000:2000].astype(int), z["l1"][ep][1000:2000].astype(int); dis = a != b; n = int(dis.sum()); lose = int((b > a).sum()); ex = int((b - a).sum())
        gt[(name, ep)] = {v: bool(n >= mn and lose / max(n, 1) >= fr and ex >= xs) for v, (fr, mn, xs) in VARS.items()} | {"excess": ex, "n_dis": n}
agg = defaultdict(lambda: defaultdict(list))
for f in ("insects_runs.jsonl.gz", "usp_runs.jsonl.gz"):
    for l in gzip.open(R / f, "rt"):
        r = json.loads(l); agg[(r["stream"], r["episode"], r["arm"])]["cost"].append(r["cost"])
        for k in ("promoted", "rb_early", "rb_late"): agg[(r["stream"], r["episode"], r["arm"])][k].append(r[k])
E = lambda s, e, a, k: float(np.mean(agg[(s, e, a)][k]))
out = ["# P3-03 results: policy-independent natural reversals (prereg P3_03_PREREGISTRATION.md)\n"]
eps = sorted(gt); fam = lambda s: "insects" if s.startswith("insects") else s
out.append("## Prevalence (eligible episodes: %d over %d files)\n\n| variant | reversal episodes | share |\n|---|---|---|" % (len(eps), len({e[0] for e in eps})))
for v in VARS: k = sum(gt[e][v] for e in eps); out.append("| %s | %d | %.3f |" % (v, k, k / len(eps)))
out.append("\nPer family (main variant): reversal episodes / eligible episodes\n")
for f in sorted({fam(e[0]) for e in eps}): ee = [e for e in eps if fam(e[0]) == f]; out.append("- %s: %d / %d" % (f, sum(gt[e]["main"] for e in ee), len(ee)))
for v in VARS:
    rev = [e for e in eps if gt[e][v]]; non = [e for e in eps if not gt[e][v]]
    out.append("\n## Variant %s: %d reversal and %d non-reversal episodes\n\n| arm | promoted (rev) | detected (share of runs) | missed (share of runs) | cost - stop (rev) | rollbacks/ep (non-rev, unnecessary) | cost - stop (non-rev) |\n|---|---|---|---|---|---|---|" % (v, len(rev), len(non)))
    for a in ARMS:
        pr = np.mean([E(*e, a, "promoted") for e in rev]) if rev else float("nan")
        det = np.mean([np.mean([(x > 0) for x in agg[(*e, a)]["rb_late"]]) for e in rev]) if rev else float("nan")
        miss = np.mean([np.mean([(p > 0) and (x == 0) for p, x in zip(agg[(*e, a)]["promoted"], agg[(*e, a)]["rb_late"])]) for e in rev]) if rev else float("nan")
        dr = np.mean([E(*e, a, "cost") - E(*e, "P7s_stop", "cost") for e in rev]) if rev else float("nan")
        un = np.mean([E(*e, a, "rb_early") + E(*e, a, "rb_late") for e in non]) if non else float("nan")
        dn = np.mean([E(*e, a, "cost") - E(*e, "P7s_stop", "cost") for e in non]) if non else float("nan")
        out.append("| %s | %.2f | %.3f | %.3f | %+.1f | %.3f | %+.1f |" % (NAME.get(a, a), pr, det, miss, dr, un, dn))
rev = [e for e in eps if gt[e]["main"]]
out.append("\nOffline avoidable-loss ceiling (main variant): mean excess loss of the challenger in events [1000, 2000) over reversal episodes = %.1f events (loss units; cost per label %.2f, switch %.1f)." % (np.mean([gt[e]["excess"] for e in rev]) if rev else float("nan"), 0.05, 5.0))
out.append("""
## Reading
Natural reversals are rare in these streams: 11 of 228 eligible episodes (4.8%) under the main definition, 6 under the strict one and 19 under the loose one, concentrated in Rialto (6 of 15) and Electricity (2 of 9); eight of the eighteen files have none. Where a reversal exists, monitoring pays: VE5b saves 35.0 against stop-at-verdict (VE4 17.3, native 19.9, ungated 24.9). Where it does not, every monitoring policy costs extra (VE5b +12.5, VE4 +7.3, ungated +6.1, native +2.8). The break-even reversal prevalence implied by these gains and costs is pi* = extra / (gain + extra): about 0.26 for VE5b, 0.30 for VE4, 0.20 for ungated and 0.12 for native, against an observed prevalence of 0.048. VE5b's gain per reversal is the largest of the monitoring policies and its price per stable episode is also the largest. Detection per run is modest for every policy (0.20 to 0.36), so the earlier statement that low detection power could mask low prevalence is answered by this ground truth: prevalence is low independently of any policy.
""")
(C / "P3_03_RESULTS.md").write_text("\n".join(out) + "\n"); print("\n".join(out))
