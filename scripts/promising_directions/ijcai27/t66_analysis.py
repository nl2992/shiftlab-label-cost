"""T51 analysis per T51_PROTOCOL.md: prevalence and matched break-even on eight new families, alone and pooled with the 11 registered families."""
import collections, gzip, json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import t11_prevalence as P, t13_breakeven as T13  # noqa: E402
ROOT = HERE.parents[2]; D = ROOT / "docs/promising_directions/ijcai27"; R = ROOT / "docs/promising_directions/results/d2"
meta = {**json.load(open(D / "T51_STREAMS.json")), **json.load(open(D / "T62_STREAMS.json")), **json.load(open(D / "T66_STREAMS.json"))}


def load(path):
    out = collections.defaultdict(dict)
    for l in gzip.open(path, "rt"):
        r = json.loads(l); out[(r["stream"], r["episode"], r["arm"])][r["seed"]] = r
    return out


new = load(D / "T51_RUNS.jsonl.gz"); new.update(load(D / "T62_RUNS.jsonl.gz")); new.update(load(D / "T66_RUNS.jsonl.gz")); old = load(D / "T28_RUNS.jsonl.gz")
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
L = ["# T66 results: eight new natural-drift families (T51 four, T62 two, T66 two)", "", "Protocol: T51, T62 and T66 protocols. Runs: T51_RUNS, T62_RUNS, T66_RUNS. Existing 11 families from T28_RUNS.jsonl.gz.", "",
     "| family | rows | eligible episodes | loose | main | strict | mean matched cost change on main-reversal episodes | on stable episodes |", "|---|---|---|---|---|---|---|---|"]
for name, m in meta.items():
    ks = [k for k in gt_new if k[0] == name]
    rev = [-dn[k] for k in ks if gt_new[k]["main"]]; non = [dn[k] for k in ks if not gt_new[k]["main"]]
    L.append(f"| {fam(name)} | {m['rows']} | {len(ks)} | {sum(gt_new[k]['loose'] for k in ks)} | {sum(gt_new[k]['main'] for k in ks)} | {sum(gt_new[k]['strict'] for k in ks)} | "
             f"{np.mean(rev):.1f}" if rev else f"| {fam(name)} | {m['rows']} | {len(ks)} | {sum(gt_new[k]['loose'] for k in ks)} | {sum(gt_new[k]['main'] for k in ks)} | {sum(gt_new[k]['strict'] for k in ks)} | n/a")
    L[-1] += f" | {np.mean(non):.1f} |" if non else " | n/a |" if rev else ""
    if rev: pass
def be(sel, var="main", weight="episode"):
    rev = [r for r in sel if r[2][var]]; non = [r for r in sel if not r[2][var]]
    if not rev or not non: return None
    if weight == "episode":
        g, e, prev = np.mean([-r[1] for r in rev]), np.mean([r[1] for r in non]), len(rev) / len(sel)
    else:
        by = collections.defaultdict(list)
        for r in sel: by[fam(r[0][0])].append(r)
        gf = [np.mean([-r[1] for r in v if r[2][var]]) for v in by.values() if any(r[2][var] for r in v)]
        ef = [np.mean([r[1] for r in v if not r[2][var]]) for v in by.values() if any(not r[2][var] for r in v)]
        g, e, prev = np.mean(gf), np.mean(ef), np.mean([np.mean([r[2][var] for r in v]) for v in by.values()])
    return (e / (g + e), g, e, prev) if g > 0 and g + e > 0 else (float("nan"), g, e, prev)
L += ["", "## Matched break-even (VE5b minus Stop-matched; c_q 0.05, c_s 5)", "", "| sample | definition | weighting | episodes | pi* | g | e | prevalence |", "|---|---|---|---|---|---|---|---|"]
for lab, sel in (("eight new families", newrows), ("registered 11 + eight new (19 families)", rows)):
    for var in P.VARS:
        for w in ("episode", "family"):
            b = be(sel, var, w)
            L.append(f"| {lab} | {var} | {w} | {len(sel)} | " + (f"{b[0]:.3f} | {b[1]:.1f} | {b[2]:.1f} | {b[3]:.3f} |" if b else "undefined | | | |"))
fl = sorted({fam(r[0][0]) for r in rows}); fo = []
for f in fl:
    b = be([r for r in rows if fam(r[0][0]) != f]); fo.append((f, b[0], b[3]))
L += ["", f"Leave-one-family-out over the 19 families (main, episode weighting): prevalence below pi* in {sum(p < q for _, q, p in fo)} of {len(fo)} folds; pi* range {min(q for _, q, _ in fo):.3f} to {max(q for _, q, _ in fo):.3f}.", ""]
rng = np.random.default_rng(0); by = collections.defaultdict(list)
for r in rows: by[fam(r[0][0])].append(r)
out = []
for _ in range(4000):
    pick = rng.choice(len(fl), len(fl)); sel = [r for i in pick for r in by[fl[i]]]
    b = be(sel)
    if b and b[0] == b[0]: out.append(b[0] - b[3])
out = np.array(out)
L += [f"Family bootstrap (19 families, 4000 resamples): pi* minus prevalence, 5th percentile {np.percentile(out, 5):.3f}, share above zero {np.mean(out > 0):.3f}."]
(D / "T66_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
