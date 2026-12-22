"""T04 (P3-16A): weak-null and strong-null behaviour of the deployed certificate (VE3 e-process) under delay D = 24.
Stream: challenger wins 85% of disagreements for t < 100 (promotion), then a null law for the sign of each disagreement.
  iid            sign fair, independent                      (full-past null holds; boundary null)
  blocks         one fair sign shared by each block of D events  (weak null only)
  markov         sign persists with probability 0.9, fair stationary (weak null only)
Reports the false-rollback frequency of the deployed policy and the segment-attribution check (every post-promotion ingested
label was issued after the promotion decision time).
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
SOTA = ROOT / "scripts/promising_directions/sota"
sys.path.insert(0, str(SOTA)); sys.path.insert(0, str(SOTA / "competitors"))
from monitoring_baselines import ReversalAdaptiveStop  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402

T, B, D, ALPHA, PRE = 1500, 200, 24, 0.05, 100


def make_stream(kind, rng):
    dis = rng.random(T) < 0.5
    win = np.zeros(T, bool)
    win[:PRE] = rng.random(PRE) < 0.85
    if kind == "iid":
        win[PRE:] = rng.random(T - PRE) < 0.5
    elif kind == "blocks":
        z = rng.random(T // D + 2) < 0.5
        win[PRE:] = np.repeat(z, D)[PRE:T]
    elif kind == "markov":
        s = rng.random() < 0.5
        for t in range(PRE, T):
            if rng.random() > 0.9:
                s = rng.random() < 0.5
            win[t] = s
    l0 = np.zeros(T, int); l1 = np.zeros(T, int)
    l0[dis & win] = 1; l1[dis & ~win] = 1
    labels = np.zeros(T, int)
    return np.stack([l0, l1], 1) ^ labels[:, None], labels


class Traced(ReversalAdaptiveStop):
    def __init__(self, *a, **k):
        super().__init__(*a, **k); self.post_refs = []

    def _ingest(self, w, d, event_ref):
        if self.phase == "post" and d != 0:
            self.post_refs.append(int(event_ref))
        super()._ingest(w, d, event_ref)


def episode(kind, seed):
    rng = np.random.default_rng(seed)
    preds, labels = make_stream(kind, rng)
    pol = Traced(T, B, ALPHA, rng=policy_rng(147, seed, "t04"), variant="V1", detector="eproc", window=None, ramp=True, reserve=80, name="VE3")
    run_episode(pol, model_predictions=preds, labels=labels, delay=D, budget=B, label_price=0.05, switch_cost=5.0, trace=False)
    return pol


def run(kind, reps):
    promoted = rolled = 0; min_gap = 10**9
    for s in range(reps):
        p = episode(kind, {'iid': 0, 'blocks': 100000, 'markov': 200000}[kind] + s)
        if p.promote_event >= 0:
            promoted += 1; rolled += bool(p.rolled_back)
            if p.post_refs:
                min_gap = min(min_gap, min(p.post_refs) - p.promote_event)
    return dict(kind=kind, reps=reps, promoted=promoted, false_rollbacks=rolled, rate_per_promoted=rolled / max(promoted, 1), min_issue_minus_promotion=min_gap)


if __name__ == "__main__":
    reps = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    out = [run(k, reps) for k in ("iid", "blocks", "markov")]
    dest = ROOT / "docs/promising_directions/ijcai27/T04_DEPLOYED_NULLS.json"
    dest.write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))
