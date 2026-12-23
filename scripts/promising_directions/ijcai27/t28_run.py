"""T28 per T28_PREREGISTRATION.md: VE5b rerun (reproduction check) and Stop-matched (VE5b's promotion, then no labels and no rollback)."""
import gzip, json, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[3]
SOTA = ROOT / "scripts/promising_directions/sota"
sys.path.insert(0, str(SOTA)); sys.path.insert(0, str(SOTA / "competitors")); sys.path.insert(0, str(ROOT / "scripts/promising_directions"))
import run_vs_sota as rv  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402
from ve5 import VE5  # noqa: E402

BUDGET, PRICE, SWITCH = 200, 0.05, 5.0
FAMS = [("D2_INSECTS_STREAMS.json", range(9000, 9100), False), ("D3_USP_STREAMS.json", range(10000, 10050), True), ("D4_UCI_STREAMS.json", range(11000, 11050), True)]


class _Zero:
    def __init__(self, base):
        self.n_disagree = base.n_disagree
    def propensity(self, t, remaining, disagree):
        return 0.0
    def note_event(self, disagree):
        self.n_disagree += int(disagree)


class VE5Matched(VE5):
    def _fire(self, verdict, ref):
        was_pre = self.phase == "pre"
        super()._fire(verdict, ref)
        if was_pre and self.phase == "post":
            self.acq = _Zero(self.acq)

    def _check(self):
        return "" if self.phase == "post" else super()._check()


def task(a):
    stream, ep, losses, delay, seed, arm = a
    preds, labels = rv.build_stream(losses, "zeros", np.random.default_rng(0))
    rng = policy_rng(7919, seed, "VE5b")
    cls = VE5 if arm == "VE5b" else VE5Matched
    pol = cls(losses.shape[0], BUDGET, 0.05, rng=rng, start=3.0, full=30.0, name="VE5b")
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=delay, budget=BUDGET, label_price=PRICE, switch_cost=SWITCH, trace=True)
    dep = np.array([r["deployed_model"] for r in res.records]); prom = np.flatnonzero(dep == 1)
    rb = np.flatnonzero((dep[1:] == 0) & (dep[:-1] == 1)) + 1
    return {"stream": stream, "episode": ep, "seed": seed, "arm": arm, "cost": float(res.net_cost), "labels": int(res.requested_labels),
            "promoted": bool(len(prom)), "t_prom": int(prom[0]) if len(prom) else -1, "n_rb": int(len(rb))}


if __name__ == "__main__":
    out = sys.argv[1]; tasks = []
    for fn, seeds, has_valid in FAMS:
        meta = json.load(open(ROOT / "docs/promising_directions/confirmation" / fn))
        for name, m in meta.items():
            if has_valid and not m["valid"]: continue
            z = np.load(ROOT / f"docs/promising_directions/results/d2/{name}.npz")
            for ep in m["eligible_episodes"]:
                L = np.stack([z["l0"][ep], z["l1"][ep]], 1).astype(float)
                for s in seeds:
                    for arm in ("VE5b", "StopMatched"): tasks.append((name, ep, L, m["delay"], s, arm))
    print(len(tasks), "tasks", flush=True)
    with Pool(9) as p, gzip.open(out, "wt") as f:
        for r in p.imap_unordered(task, tasks, chunksize=40): f.write(json.dumps(r) + "\n")
