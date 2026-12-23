"""T27 per T27_PREREGISTRATION.md. Modes: native8 OUT (B) | cw OUT (D)."""
import gzip, json, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t10_confirm as t  # noqa: E402
import t26_cd_run as c  # noqa: E402
from n5_synth import World, generate, reversal_mask  # noqa: E402
import run_vs_sota as rv  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402
from ve5_cw import VE5CW  # noqa: E402


def native8(a):
    scn, seed = a
    t.NATIVE_H = 8.0
    r = t.run_one((scn, "NativeDECuSum", seed)); r["h"] = 8
    return r


def cw(a):
    kind, arm, D, seed = a
    extra = dict(kind="stable") if kind == "stable" else dict(kind="step", adv=0.4, onset=500)
    w = World(T=2000, **extra); B = 200
    mask = reversal_mask(w); has = bool(mask.any()); onset = int(np.flatnonzero(mask)[0]) if has else -1
    l = generate(w, seed)
    preds, labels = rv.build_stream(l, "zeros", np.random.default_rng(0))
    rng = policy_rng(7919, seed, arm)
    pol = VE5CW(w.T, B, t.ALPHA, rng=rng, delay=D, start=3.0, full=30.0, name="VE5bCW") if arm == "VE5bCW" else t.build("VE5b", w, B, rng, has, onset)
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=D, budget=B, label_price=t.PRICE, switch_cost=t.SWITCH, trace=True)
    dep = np.array([r["deployed_model"] for r in res.records], dtype=int)
    prom = np.flatnonzero(dep == 1); t_prom = int(prom[0]) if len(prom) else -1
    rb = np.flatnonzero((dep[1:] == 0) & (dep[:-1] == 1)) + 1
    det = has and t_prom >= 0 and bool((rb >= onset).any())
    return dict(kind=kind, arm=arm, D=D, seed=seed, cost=res.net_cost, promoted=t_prom >= 0, detected=bool(det), has_reversal=has,
                unnecessary_rb=int((~mask[rb]).sum()) if len(rb) else 0, labels=int(res.requested_labels))


if __name__ == "__main__":
    mode, out = sys.argv[1], sys.argv[2]
    if mode == "native8":
        tasks = [(s, seed) for s in ("S03_strong_early", "S04_strong_middle", "S05_strong_late") for seed in range(147000, 147500)]; fn = native8
    else:
        tasks = [(k, a, D, s) for k in ("early", "stable") for a in ("VE5b", "VE5bCW") for D in (1, 2, 4, 8, 24) for s in range(160000, 160200)]; fn = cw
    with Pool(9) as p, gzip.open(out, "wt") as f:
        for r in p.imap_unordered(fn, tasks, chunksize=10):
            f.write(json.dumps(r) + "\n")
