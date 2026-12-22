"""T22: pooled per-episode cost difference VE5b minus stop-at-verdict on natural drift (stored prices), with a family-bootstrap interval. Reuses the T13 loaders."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
import t13_breakeven as t

gt = t.P.ground_truth(); d = t.load()
keys = [k for k in gt if (*k, "VE5b") in d and (*k, "P7s_stop") in d]
fams = sorted({t.fam(k[0]) for k in keys})
diffs = {k: t.episode_diff(d, k, 0.05, 5.0) for k in keys}
mean = np.mean(list(diffs.values()))
rng = np.random.default_rng(2201)
byf = {f: [diffs[k] for k in keys if t.fam(k[0]) == f] for f in fams}
bs = []
for _ in range(4000):
    pick = rng.choice(len(fams), len(fams))
    v = [x for i in pick for x in byf[fams[i]]]
    bs.append(np.mean(v))
eq = np.mean([np.mean(v) for v in byf.values()])
print(f"episodes {len(keys)}, families {len(fams)}")
print(f"pooled mean VE5b - Stop per episode: {mean:+.2f} [{np.percentile(bs, 2.5):+.2f}, {np.percentile(bs, 97.5):+.2f}] (family bootstrap, 4000)")
print(f"equal-family mean: {eq:+.2f}")
print("per family:", {f: round(float(np.mean(v)), 2) for f, v in byf.items()})
