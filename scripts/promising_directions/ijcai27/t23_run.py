"""T23 per T23_PREREGISTRATION.md. Modes: oracle OUT n s0 | calib OUT | confirm OUT.  Reuses t10_confirm's generator and arms unchanged."""
import gzip, json, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t10_confirm as t  # noqa: E402
from n5_synth import generate, reversal_mask  # noqa: E402
import run_vs_sota as rv  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402

HS = [6, 8, 10, 12, 15, 20, 25, 30]


def pure_oracle(a):
    """Stop's trajectory with the incumbent restored from the onset (one switch cost); also returns Stop's own cost."""
    scn, seed = a
    w, B = t.world_for(scn, seed)
    mask = reversal_mask(w); has = bool(mask.any()); onset = int(np.flatnonzero(mask)[0]) if has else -1
    l = np.asarray(generate(w, seed))
    preds, labels = rv.build_stream(l, "zeros", np.random.default_rng(0))
    pol = t.build("Stop", w, B, policy_rng(7919, seed, "Stop"), has, onset)
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=t.DELAY, budget=B, label_price=t.PRICE, switch_cost=t.SWITCH, trace=True)
    dep = np.array([r["deployed_model"] for r in res.records], dtype=int)
    T = len(dep); idx = np.arange(T)
    base_loss = float(l[idx, dep].sum())
    prom = np.flatnonzero(dep == 1); t_prom = int(prom[0]) if len(prom) else -1
    dep2 = dep.copy(); extra_sw = 0
    if has and t_prom >= 0 and t_prom < onset:
        dep2[onset:] = 0; extra_sw = 1
    pure = res.net_cost - base_loss + float(l[idx, dep2].sum()) + t.SWITCH * extra_sw
    return dict(scn=scn, seed=seed, stop_cost=res.net_cost, o_pure=float(pure), loss_check=abs(base_loss - res.prediction_loss), promoted=t_prom >= 0, has_reversal=has)


def native(a):
    scn, arm, seed, h = a
    t.NATIVE_H = float(h)
    r = t.run_one((scn, arm, seed)); r["h"] = h
    return r


if __name__ == "__main__":
    mode, out = sys.argv[1], sys.argv[2]
    if mode == "oracle":
        n = int(sys.argv[3]); s0 = int(sys.argv[4])
        scns = ["S01_stable", "S02_weak_persistent", "S03_strong_early", "S04_strong_middle", "S05_strong_late", "S09_uncertain_onset", "S10_long_fixed_budget"]
        tasks = [(s, seed) for s in scns for seed in range(s0, s0 + n)]
        fn = pure_oracle
    elif mode == "calib":
        tasks = [("S01_stable", "NativeDECuSum", seed, h) for h in HS for seed in range(149500, 149800)]; fn = native
    elif mode == "oraclearms":
        scns = ["S01_stable", "S02_weak_persistent", "S03_strong_early", "S04_strong_middle", "S05_strong_late", "S09_uncertain_onset", "S10_long_fixed_budget"]
        tasks = [(s, a, seed, 0) for s in scns for a in ("VE5b", "O_onset") for seed in range(149000, 149500)]; fn = native
    else:
        hstar = float(sys.argv[3])
        tasks = [(s, a, seed, hstar if a == "NativeDECuSum" else 0) for s in ("S01_stable", "S03_strong_early", "S04_strong_middle", "S05_strong_late") for a in ("Stop", "VE5b", "DECuSum", "NativeDECuSum") for seed in range(150000, 150500)]
        tasks += [(s, "NativeDECuSum", seed, 6) for s in ("S01_stable", "S03_strong_early", "S04_strong_middle", "S05_strong_late") for seed in range(150000, 150500)]
        fn = native
    with Pool(9) as p, gzip.open(out, "wt") as f:
        for r in p.imap_unordered(fn, tasks, chunksize=20):
            f.write(json.dumps(r) + "\n")
