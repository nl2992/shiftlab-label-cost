"""T26-C (guarantee-value stress test, alpha frontier) and T26-D (budget-paced floor). See T26_PREREGISTRATION.md.
Modes: stress OUT | alpha OUT | paced OUT. Reuses t10_confirm's arms; no constant changed."""
import gzip, json, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t10_confirm as t  # noqa: E402
from n5_synth import World, generate, reversal_mask  # noqa: E402
import run_vs_sota as rv  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402
from ve5 import VE5, _VE5Acq  # noqa: E402

GEN = {"A": (0.25, 0.4), "B": (0.25, 0.2), "C": (0.25, 0.0), "D": (0.5, 0.4), "E": (0.10, 0.4)}   # rho, a_good
NATIVE_H = 8.0


class _PacedAcq(_VE5Acq):
    def propensity(self, t_, remaining, disagree):
        if not disagree or remaining <= 0:
            return 0.0
        rho_hat = max(self.n_disagree / (t_ + 1), 1e-3)
        fl = min(self.floor, 0.5 * remaining / max(rho_hat * (self.T - t_), 1.0))
        if self.T - t_ < self.h_min:
            return fl
        return fl + self.owner.change_ramp() * (1.0 - fl)


class VE5Paced(VE5):
    def _fire(self, verdict, ref):
        was_pre = self.phase == "pre"
        n_dis = self.acq.n_disagree
        super()._fire(verdict, ref)
        if was_pre and self.phase == "post":
            self.acq = _PacedAcq(self, self.horizon, n_dis, self.floor, self.h_min)


def build(arm, w, B, rng, has, onset, alpha):
    if arm == "VE5bPaced":
        return VE5Paced(w.T, B, alpha, rng=rng, start=3.0, full=30.0, name="VE5bPaced")
    if arm == "VE5b" and alpha != t.ALPHA:
        return VE5(w.T, B, alpha, rng=rng, start=3.0, full=30.0, name="VE5b")
    return t.build(arm, w, B, rng, has, onset)


def run(a):
    tag, w, B, arm, seed, alpha = a
    t.NATIVE_H = NATIVE_H
    mask = reversal_mask(w); has = bool(mask.any()); onset = int(np.flatnonzero(mask)[0]) if has else -1
    l = generate(w, seed)
    preds, labels = rv.build_stream(l, "zeros", np.random.default_rng(0))
    pol = build(arm, w, B, policy_rng(7919, seed, arm), has, onset, alpha)
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=t.DELAY, budget=B, label_price=t.PRICE, switch_cost=t.SWITCH, trace=True)
    rec = res.records
    dep = np.array([r["deployed_model"] for r in rec], dtype=int)
    prom = np.flatnonzero(dep == 1); t_prom = int(prom[0]) if len(prom) else -1
    rb = np.flatnonzero((dep[1:] == 0) & (dep[:-1] == 1)) + 1
    det = has and t_prom >= 0 and bool((rb >= onset).any())
    return dict(tag=tag, arm=arm, seed=seed, alpha=alpha, cost=res.net_cost, labels=int(res.requested_labels), promoted=t_prom >= 0, has_reversal=has,
                detected=bool(det), unnecessary_rb=int((~mask[rb]).sum()) if len(rb) else 0, rollbacks=int(len(rb)), exhausted=bool(rec[-1]["budget_remaining"] <= 0))


if __name__ == "__main__":
    mode, out = sys.argv[1], sys.argv[2]
    tasks = []
    if mode == "stress":
        for g, (rho, ag) in GEN.items():
            for kind, extra in (("stable", dict(kind="stable")), ("early", dict(kind="step", adv=0.4, onset=500))):
                w = World(T=2000, rho=rho, a_good=ag, **extra)
                for arm in ("Stop", "VE5b", "DECuSum", "NativeDECuSum"):
                    tasks += [(f"{g}_{kind}", w, 200, arm, s, t.ALPHA) for s in range(151000, 151500)]
    elif mode == "alpha":
        for kind, extra in (("stable", dict(kind="stable")), ("early", dict(kind="step", adv=0.4, onset=500))):
            w = World(T=2000, **extra)
            for al in (0.01, 0.05, 0.20):
                tasks += [(f"A_{kind}", w, 200, "VE5b", s, al) for s in range(151500, 152000)]
    else:
        for scn in ("S01_stable", "S03_strong_early", "S04_strong_middle", "S10_long_fixed_budget"):
            for arm in ("Stop", "VE5b", "VE5bPaced"):
                for s in range(150500, 151000):
                    w, B = t.world_for(scn, s)
                    tasks.append((scn, w, B, arm, s, t.ALPHA))
    with Pool(9) as p, gzip.open(out, "wt") as f:
        for r in p.imap_unordered(run, tasks, chunksize=20):
            f.write(json.dumps(r) + "\n")
