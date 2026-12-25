"""T59 per T59_PREREGISTRATION.md."""
"""T51 analysis per T51_PROTOCOL.md: prevalence and matched break-even on four new families, alone and pooled with the 11 registered families."""
import collections, gzip, json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import t11_prevalence as P, t13_breakeven as T13  # noqa: E402
ROOT = HERE.parents[2]; D = ROOT / "docs/promising_directions/ijcai27"; R = ROOT / "docs/promising_directions/results/d2"
meta = json.load(open(D / "T51_STREAMS.json"))


def load(path):
    out = collections.defaultdict(dict)
    for l in gzip.open(path, "rt"):
        r = json.loads(l); out[(r["stream"], r["episode"], r["arm"])][r["seed"]] = r
    return out


new, old = load(D / "T51_RUNS.jsonl.gz"), load(D / "T28_RUNS.jsonl.gz")
gt_old = P.ground_truth()
gt_new = {}
for name, m in meta.items():
    if not m["valid"]: continue
    z = np.load(R / f"{name}.npz")
    for ep in m["eligible_episodes"]: gt_new[(name, ep)] = P.episode_stats(z, ep)


def fam(n): return n[4:] if n.startswith("t51_") else T13.fam(n)


def diffs(runs, gt):
    return {k: np.mean([r["cost"] for r in runs[(*k, "VE5b")].values()]) - np.mean([r["cost"] for r in runs[(*k, "StopMatched")].values()]) for k in gt if (*k, "VE5b") in runs}


dn, do = diffs(new, gt_new), diffs(old, gt_old)
rows = [(k, dn[k], gt_new[k]) for k in dn] + [(k, do[k], gt_old[k]) for k in do]
newrows = rows[:len(dn)]
rows = [(k, dn[k], gt_new[k]) for k in dn] + [(k, do[k], gt_old[k]) for k in do]

def be(sel):
    rev = [r for r in sel if r[2]["main"]]; non = [r for r in sel if not r[2]["main"]]
    if not rev or not non: return None
    g, e = np.mean([-r[1] for r in rev]), np.mean([r[1] for r in non])
    return (e / (g + e) if g > 0 and g + e > 0 else float("nan")), g, e, len(rev) / len(sel)


bystream = collections.defaultdict(list)
for r in rows: bystream[r[0][0]].append(r)
dev, hold = [], []
for name, rs in bystream.items():
    rs = sorted(rs, key=lambda r: r[0][1]); k = len(rs) // 2
    dev += rs[:k]; hold += rs[k:]
bd, bh = be(dev), be(hold)
L = ["# T59 results: temporal hold-out", "", "Preregistration: T59_PREREGISTRATION.md. Episodes ordered by start row within each of 15 families; earlier half = development, later half = hold-out.", "",
     "| part | episodes | pi* | g | e | prevalence |", "|---|---|---|---|---|---|",
     f"| development | {len(dev)} | {bd[0]:.3f} | {bd[1]:.1f} | {bd[2]:.1f} | {bd[3]:.3f} |", f"| hold-out | {len(hold)} | {bh[0]:.3f} | {bh[1]:.1f} | {bh[2]:.1f} | {bh[3]:.3f} |", "",
     f"Hold-out prevalence {bh[3]:.3f} against the frozen development break-even {bd[0]:.3f}: " + ("below" if bh[3] < bd[0] else "NOT below") + f"; against its own break-even {bh[0]:.3f}: " + ("below." if bh[3] < bh[0] else "NOT below."), ""]
by = collections.defaultdict(list)
for r in hold: by[fam(r[0][0])].append(r)
fl = sorted(by); cnt = sum(np.mean([r[2]["main"] for r in by[f]]) < bd[0] for f in fl)
L.append(f"Families with hold-out prevalence below the frozen threshold: {cnt} of {len(fl)}.")
rng = np.random.default_rng(0); out = []
for _ in range(4000):
    pick = rng.choice(len(fl), len(fl)); sel = [r for i in pick for r in by[fl[i]]]
    out.append(bd[0] - np.mean([r[2]["main"] for r in sel]))
out = np.array(out)
L.append(f"Family bootstrap of (frozen pi* minus hold-out prevalence): 5th percentile {np.percentile(out, 5):.3f}, share above zero {np.mean(out > 0):.3f}.")
(D / "T59_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
