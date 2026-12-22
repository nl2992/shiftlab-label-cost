"""T09: set the native DE-CuSum threshold h on development seeds 140000-140099 (stable worlds of the T07 generator, pi = 0), smallest h on the grid with
false-rollback frequency <= 0.05; report the grid with detection on reversal worlds (pi = 1, p1 = 0.30) for context. Seeds 140000-140099 only."""
import json
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t07_arms as T  # noqa: E402
import native_decusum as N  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402
import run_vs_sota as rv  # noqa: E402


def one(h, pi, p1, i):
    seed = 140000 + i
    l, k, t0, _ = T.make_world(pi, p1, seed)
    preds, labels = rv.build_stream(l, "zeros", np.random.default_rng(0))
    p = N.NativeDECuSum(T.T, T.B, T.ALPHA, rng=policy_rng(7919, seed, "native"), h=h)
    p._pre_s, p._pre_n = T.MU0 * 100.0, 100
    p._fire("safe", 0); p._mu0 = T.MU0
    res = run_episode(p, model_predictions=preds, labels=labels, delay=T.DELAY, budget=T.B, label_price=T.CQ, switch_cost=T.CS, initial_model=1, trace=True)
    rb = any(r["deployed_model"] == 0 for r in res.records)
    return rb, res.net_cost, res.requested_labels


if __name__ == "__main__":
    HS = [1, 2, 3, 4, 5, 6, 8, 10, 12, 15]
    rows = []
    for h in HS:
        fr = np.mean([one(h, 0.0, 0.3, i)[0] for i in range(100)])
        det = [one(h, 1.0, 0.30, i) for i in range(100)]
        rows.append(dict(h=h, false_rollback=float(fr), detect=float(np.mean([d[0] for d in det])), cost_rev=float(np.mean([d[1] for d in det])), labels_rev=float(np.mean([d[2] for d in det]))))
        print(rows[-1], flush=True)
    ok = [r for r in rows if r["false_rollback"] <= 0.05]
    chosen = ok[0]["h"] if ok else None
    Path(__file__).resolve().parents[3].joinpath("docs/promising_directions/ijcai27/T09_NATIVE_CALIBRATION.json").write_text(json.dumps(dict(grid=rows, chosen_h=chosen, seeds="140000-140099 (stable pi=0 and reversal pi=1, p1=0.30)")))
    print("chosen h", chosen)
