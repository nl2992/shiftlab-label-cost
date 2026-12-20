"""N6b analysis per sota/N6B_PREREGISTRATION.md. Usage: python n6b_analysis.py runs/n6b.jsonl > N6B_RESULTS.md"""
import json, sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common_evaluator as ce  # noqa: E402

import gzip
rows = [json.loads(l) for l in (gzip.open(sys.argv[1], 'rt') if sys.argv[1].endswith('.gz') else open(sys.argv[1]))]
REFS = ["VE3", "VE3b", "fr80_q05", "P7s_native", "P3b_ungated"]
ARMS = ["VE5b", "VE3", "VE3b", "fr80_q05", "P7s_native", "P3b_ungated"]
agg = defaultdict(lambda: defaultdict(list))  # (kind, arm, stream, episode) -> metric -> list over seeds
for r in rows:
    k = (r["kind"], r["arm"], r["stream"], r["episode"])
    for m in ("cost", "labels", "detected", "false_rb", "promoted"):
        agg[k][m].append(float(r[m]))
streams = sorted({k[2] for k in agg})
eps = {s: sorted({k[3] for k in agg if k[2] == s}) for s in streams}
mean = lambda kind, arm, s, m: np.mean([np.mean(agg[(kind, arm, s, e)][m]) for e in eps[s]])
print("# P2-47 final real-stream block of the frozen VE5b: reversal spliced into the real streams, odd-indexed episodes, new seeds 7000-7099 (VE4 = VE3b)\n")
print("Rows: %d; eligible episodes %d over %d streams; seeds as stated in the title; dataset-equal-weight means.\n" % (len(rows), sum(len(v) for v in eps.values()), len(streams)))
for kind in ("spliced", "control"):
    print("## %s\n" % kind)
    print("| arm | mean cost | mean labels | detection rate | false rollbacks / episode |\n|---|---|---|---|---|")
    for a in ARMS:
        print("| %s | %.1f | %.1f | %.3f | %.3f |" % (a, np.mean([mean(kind, a, s, "cost") for s in streams]), np.mean([mean(kind, a, s, "labels") for s in streams]),
              np.mean([mean(kind, a, s, "detected") for s in streams]), np.mean([mean(kind, a, s, "false_rb") for s in streams])))
    print("\nVE5b minus reference, per-episode paired differences (averaged over seeds), dataset-equal-weight mean with family-clustered bootstrap 95% CI:\n")
    print("| ref | mean diff | 95% CI | datasets VE5b cheaper |\n|---|---|---|---|")
    rng = np.random.default_rng(0)
    for b in REFS:
        diffs = {s: np.array([np.mean(agg[(kind, "VE5b", s, e)]["cost"]) - np.mean(agg[(kind, b, s, e)]["cost"]) for e in eps[s]]) for s in streams}
        m, lo, hi, nd, nf = ce.cluster_bootstrap(diffs, rng)
        wins = sum(1 for s in streams if diffs[s].mean() < 0)
        print("| %s | %+.2f | [%+.2f, %+.2f] | %d / %d |" % (b, m, lo, hi, wins, nd))
    print()
print("## Per-dataset VE5b minus VE3b (VE4) and VE5b minus P7s_native (spliced)\n")
print("| stream | episodes | VE5b-VE4 | VE5b-native | det VE5b | det VE4 | det native |\n|---|---|---|---|---|---|---|")
for s in streams:
    f = lambda a, m: mean("spliced", a, s, m)
    print("| %s | %d | %+.1f | %+.1f | %.2f | %.2f | %.2f |" % (s, len(eps[s]), f("VE5b", "cost") - f("VE3b", "cost"), f("VE5b", "cost") - f("P7s_native", "cost"), f("VE5b", "detected"), f("VE3b", "detected"), f("P7s_native", "detected")))
