"""V2 item 2.1-2.5: unified synthetic benchmark runner.

One world generator (ten reversal processes, optional temporal dependence), one arm factory (frozen VE5b, its ablations, native and
certified detectors, simple acquisition baselines, analytic references), one metric record, and shared uncertainty tools.
It reuses the frozen event-level simulator (scripts/promising_directions/sota); nothing there is edited.

Conventions (as in t07_arms.py): T events, a disagreement occurs at each event with probability rho; the challenger loses a disagreement with
probability q_t; the label of a purchased event is released `delay` events after issue; promotion is forced at event 0 with `budget` labels
left; prices c_q (label) and c_s (switch). Onset is the first disagreement step whose loss law is the reversed law; the onset event is the
event index of that step. A rollback before the onset event (or in a world without reversal) is a false rollback; a rollback at or after it
is a detection.
"""
from __future__ import annotations

import math
import sys
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
SOTA = ROOT / "scripts/promising_directions/sota"
sys.path.insert(0, str(SOTA)); sys.path.insert(0, str(SOTA / "competitors"))
import run_vs_sota as rv  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402
from ve5 import VE5  # noqa: E402
import qcd_baselines as Q  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from native_decusum import NativeDECuSum  # noqa: E402
from ve5_cw import VE5CW  # noqa: E402

PROCESSES = ("stable", "immediate", "geometric", "uniform", "late", "gradual", "temporary", "multiple", "markov", "bursty")


@dataclass(frozen=True)
class Spec:
    T: int = 2000
    rho: float = 0.25          # disagreement rate per event
    q0: float = 0.3            # stable challenger loss probability per disagreement
    p1: float = 0.15           # challenger win probability after reversal (q1 = 1 - p1)
    pi: float = 0.25           # probability that a world reverses
    process: str = "geometric"
    delay: int = 24            # events
    budget: int = 120
    cq: float = 0.10
    cs: float = 5.0
    alpha: float = 0.05
    persist: float | None = None  # lag-1 persistence of a hidden regime (Markov dependence); None = independent steps
    dep_amp: float = 0.15      # loss-probability swing of the hidden regime (marginal loss probability is preserved)

    @property
    def H(self) -> int:
        return int(round(self.T * self.rho))


@dataclass
class World:
    l: np.ndarray            # (T, 2) loss record, column 1 = challenger
    onset_step: int | None   # first reversed disagreement step
    onset_event: int | None
    q: np.ndarray            # per-step challenger loss probability (reversed law inside the reversal)
    reversed_steps: np.ndarray  # bool per step: reversed law in force


def _reversed_mask(spec: Spec, rng) -> tuple[np.ndarray, int | None]:
    H = spec.H
    m = np.zeros(H, bool)
    if spec.process == "stable":
        return m, None
    if spec.process != "markov" and rng.random() >= spec.pi:     # reversing worlds occur with probability pi
        return m, None
    if spec.process == "immediate":
        m[:] = True; return m, 0
    if spec.process == "geometric":
        h = 1.0 - (1.0 - spec.pi) ** (1.0 / H) if spec.pi < 1 else 1.0
        # conditional on reversal the onset is the truncated geometric draw used by the DP
        u = rng.random()
        k = 0 if h >= 1 else int(min(max(math.ceil(math.log(1.0 - u * (1 - (1 - h) ** H)) / math.log(1.0 - h)) - 1, 0), H - 1))
        m[k:] = True; return m, k
    if spec.process == "uniform":
        k = int(rng.integers(0, H)); m[k:] = True; return m, k
    if spec.process == "late":
        k = int(0.8 * H); m[k:] = True; return m, k
    if spec.process == "gradual":   # mask marks the ramp and plateau; loss law interpolated in `_loss_prob`
        k = int(rng.integers(0, int(0.75 * H))); m[k:] = True; return m, k
    if spec.process == "temporary":
        k = int(rng.integers(0, int(0.8 * H))); m[k:k + max(H // 5, 1)] = True; return m, k
    if spec.process == "multiple":
        L = max(H // 8, 1)
        k1 = int(rng.integers(0, H // 2 - L)); k2 = int(rng.integers(H // 2, H - L))
        m[k1:k1 + L] = True; m[k2:k2 + L] = True; return m, k1
    if spec.process == "markov":     # regime chain; persistence 0.97 per step, started reversed with probability pi
        stay = 0.97; s = bool(rng.random() < spec.pi); first = 0 if s else None
        for t in range(H):
            m[t] = s
            if first is None and s: first = t
            s = s if rng.random() < stay else (not s)
        return m, first
    if spec.process == "bursty":     # reversed law arrives in short bursts inside a reversal window
        k = int(rng.integers(0, int(0.6 * H))); blk = max(H // 25, 2)
        for j in range(k, H, 2 * blk): m[j:j + blk] = True
        return m, k
    raise ValueError(spec.process)


def _loss_prob(spec: Spec, rev: np.ndarray, onset: int | None, rng) -> np.ndarray:
    H = spec.H
    q = np.full(H, spec.q0)
    q1 = 1.0 - spec.p1
    if spec.process == "gradual" and onset is not None:
        ramp = max(H // 4, 1)
        w = np.clip((np.arange(H) - onset) / ramp, 0, 1)
        q = np.where(rev, spec.q0 + w * (q1 - spec.q0), q)
    else:
        q = np.where(rev, q1, q)
    if spec.persist is not None:      # hidden-regime dependence, marginal mean preserved by symmetric swing
        s = bool(rng.random() < 0.5); sw = np.empty(H)
        for t in range(H):
            sw[t] = spec.dep_amp if s else -spec.dep_amp
            s = s if rng.random() < spec.persist else (not s)
        q = np.clip(q + sw, 0.01, 0.99)
    return q


def make_world(spec: Spec, seed: int) -> World:
    rng = np.random.default_rng(np.random.SeedSequence([seed, 0xB3]))
    H = spec.H
    pos = np.sort(rng.choice(spec.T, H, replace=False))
    rev, onset = _reversed_mask(spec, rng)
    q = _loss_prob(spec, rev, onset, rng)
    loses = rng.random(H) < q
    l = np.zeros((spec.T, 2), dtype=int)
    l[pos[loses], 1] = 1
    l[pos[~loses], 0] = 1
    return World(l, onset, int(pos[onset]) if onset is not None else None, q, rev)


# ---------------------------------------------------------------- arms
class _Ablated(VE5):
    """VE5b with one design choice removed (V2 item 2.4). The parent class and the e-process code are untouched."""

    def __init__(self, *a, ablate: str = "", **k):
        super().__init__(*a, **k)
        self._ablate = ablate
        if ablate == "no_discount":
            self._gamma = 1.0
        if ablate == "prior_strong":
            self._n0 = 40.0

    def change_ramp(self) -> float:
        if self._ablate == "no_ramp_full":     # always query at the top rate after promotion
            return 1.0
        if self._ablate == "no_sr":            # constant floor rate: no change-onset ramp
            return 0.0
        return super().change_ramp()

    def _ingest(self, w, d, event_ref):
        if self._ablate == "fixed_bet" and self.phase == "post" and d != 0:
            saved = (self._ds, self._dn)
            self._ds = -0.25 * (self._n0 + self._dn)       # forces lambda = 0.25 for this update
            super()._ingest(w, d, event_ref)
            self._ds, self._dn = saved[0] + d, self._gamma * saved[1] + 1.0
            return
        super()._ingest(w, d, event_ref)


VE5B_ABLATIONS = ("no_floor", "no_sr", "no_ramp_full", "fixed_bet", "no_discount", "prior_strong", "reserve_0", "reserve_100", "hmin_0", "hmin_400",
                  "floor_0.02", "floor_0.10")


def build_arm(arm: str, spec: Spec, rng, mu0: float, native_h: float | None = None):
    T, B, A = spec.T, spec.budget, spec.alpha
    if arm == "VE5b":
        p = VE5(T, B, A, rng=rng, start=3.0, full=30.0, name="VE5b")
    elif arm.startswith("VE5b-"):
        kind = arm.split("-", 1)[1]
        kw = dict(start=3.0, full=30.0, name=arm)
        ab = kind
        if kind == "no_floor": kw["floor"] = 0.0; ab = ""
        elif kind.startswith("floor_"): kw["floor"] = float(kind.split("_")[1]); ab = ""
        elif kind == "reserve_0": kw["reserve"] = 0; ab = ""
        elif kind == "reserve_100": kw["reserve"] = 100; ab = ""
        elif kind.startswith("pref_"): kw["p1_ref"] = float(kind.split("_")[1]); ab = ""
        elif kind == "hmin_0": kw["h_min"] = 0; ab = ""
        elif kind == "hmin_400": kw["h_min"] = 400; ab = ""
        p = _Ablated(T, B, A, rng=rng, ablate=ab, **kw)
    elif arm == "FixedRate":            # certified e-process, constant disagreement-gated query rate (uniform random querying)
        p = _Ablated(T, B, A, rng=rng, ablate="no_sr", start=3.0, full=30.0, name=arm)
    elif arm == "BudgetPaced":           # as above, rate that spends the budget evenly over the expected disagreements
        p = _Ablated(T, B, A, rng=rng, ablate="no_sr", start=3.0, full=30.0, floor=min(1.0, B / max(spec.H, 1)), name=arm)
    elif arm in ("VE5cw", "VE5cw-lam0.9"):      # class-wise certificate (Theorem 2b), optionally with a larger bet cap
        p = VE5CW(T, B, A, rng=rng, delay=spec.delay, start=3.0, full=30.0, name=arm)
        if arm.endswith("0.9"):
            p._lam_max = 0.9
    elif arm == "Periodic":
        p = Q.periodic(T, B, A, rng=rng)
    elif arm == "DECuSum":
        p = Q.DECuSum(T, B, A, rng=rng)
    elif arm == "NativeDECuSum":
        p = NativeDECuSum(T, B, A, rng=rng, h=3.0 if native_h is None else native_h)
    else:
        raise ValueError(arm)
    p._pre_s, p._pre_n = mu0 * 100.0, 100
    p._fire("safe", 0)
    p._mu0 = mu0
    return p


ANALYTIC = ("Stop", "LabelFree", "OracleOnset")


def analytic_costs(spec: Spec, w: World, blind_step: int) -> dict:
    """Costs of the reference arms on the realised losses, in disagreement steps (rho scales events to steps)."""
    pos = np.flatnonzero(w.l.sum(1))
    ch = w.l[pos, 1].astype(float); inc = 1.0 - ch
    H = len(ch)
    k = w.onset_step if w.onset_step is not None else H
    return {
        "Stop": dict(cost=float(ch.sum()), labels=0),
        "LabelFree": dict(cost=float(ch[:blind_step].sum() + (spec.cs + inc[blind_step:].sum() if blind_step < H else 0.0)), labels=0),
        "OracleOnset": dict(cost=float(ch[:k].sum() + (spec.cs + inc[k:].sum() if w.onset_step is not None else 0.0)), labels=0),
    }


def run_arm(arm: str, spec: Spec, seed: int, native_h: float | None = None) -> dict:
    """One policy on one world. Returns a metric record (all costs in units of one wrong prediction)."""
    w = make_world(spec, seed)
    mu0 = 1.0 - 2.0 * spec.q0
    preds, labels = rv.build_stream(w.l, "zeros", np.random.default_rng(0))
    pol = build_arm(arm, spec, policy_rng(7919, seed, arm), mu0, native_h)
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=spec.delay, budget=spec.budget, label_price=spec.cq, switch_cost=spec.cs,
                      initial_model=1, trace=True)
    dep = np.array([r["deployed_model"] for r in res.records])
    rb = np.flatnonzero(dep == 0)
    t_rb = int(rb[0]) if len(rb) else None
    t0 = w.onset_event
    rolled = t_rb is not None
    return dict(arm=arm, seed=seed, cost=float(res.net_cost), labels=int(res.requested_labels), rolled=rolled, t_rb=t_rb, onset_event=t0,
                reversed=t0 is not None, false_rb=bool(rolled and (t0 is None or t_rb < t0)),
                detect=bool(rolled and t0 is not None and t_rb >= t0), delay_events=(t_rb - t0) if (rolled and t0 is not None and t_rb >= t0) else None)


def run_world_arms(args) -> list[dict]:
    """Picklable job: every requested arm and the analytic references on one world, paired by construction (same world, same seed)."""
    spec, seed, arms, blind_step, native_h = args
    w = make_world(spec, seed)
    rows = []
    for name, v in analytic_costs(spec, w, blind_step).items():
        rev = w.onset_event is not None
        rows.append(dict(arm=name, seed=seed, cost=v["cost"], labels=v["labels"], rolled=(name == "OracleOnset" and rev) or name == "LabelFree",
                         t_rb=None, onset_event=w.onset_event, reversed=rev, false_rb=False, detect=bool(name == "OracleOnset" and rev), delay_events=None))
    for a in arms:
        rows.append(run_arm(a, spec, seed, native_h))
    return rows


# ---------------------------------------------------------------- metrics and uncertainty
def summarise(rows: list[dict], arm: str, baseline: str = "Stop") -> dict:
    """Per-arm summary with paired saving against `baseline` (same seeds) and a world-level percentile bootstrap interval."""
    by = {}
    for r in rows: by.setdefault(r["arm"], {})[r["seed"]] = r
    seeds = sorted(set(by[arm]) & set(by[baseline]))
    a = [by[arm][s] for s in seeds]; b = [by[baseline][s] for s in seeds]
    sav = np.array([y["cost"] - x["cost"] for x, y in zip(a, b)])
    rev = np.array([x["reversed"] for x in a]); fr = np.array([x["false_rb"] for x in a]); de = np.array([x["detect"] for x in a])
    delays = [x["delay_events"] for x in a if x["delay_events"] is not None]
    return dict(arm=arm, n=len(seeds), saving=float(sav.mean()), saving_ci=boot_ci(sav), labels=float(np.mean([x["labels"] for x in a])),
                false_rb=float(fr[~rev].mean()) if (~rev).any() else float("nan"), false_rb_ci=wilson(int(fr[~rev].sum()), int((~rev).sum())) if (~rev).any() else None,
                detect=float(de[rev].mean()) if rev.any() else float("nan"), detect_ci=wilson(int(de[rev].sum()), int(rev.sum())) if rev.any() else None,
                median_delay=float(np.median(delays)) if delays else None)


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0: return (float("nan"), float("nan"))
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


def boot_ci(x: np.ndarray, B: int = 2000, seed: int = 0, level: float = 0.95) -> tuple[float, float]:
    """Percentile bootstrap of the mean over worlds (the independent unit in synthetic experiments)."""
    rng = np.random.default_rng(seed); x = np.asarray(x, float)
    m = rng.choice(x, (B, len(x))).mean(1)
    return (float(np.quantile(m, (1 - level) / 2)), float(np.quantile(m, 1 - (1 - level) / 2)))


def family_boot_ci(means_by_family: dict[str, float], B: int = 4000, seed: int = 0, level: float = 0.95) -> tuple[float, float]:
    """Cross-dataset claims: resample families (not episodes or seeds) and average family means with equal weight."""
    rng = np.random.default_rng(seed); v = np.array(list(means_by_family.values()), float)
    m = rng.choice(v, (B, len(v))).mean(1)
    return (float(np.quantile(m, (1 - level) / 2)), float(np.quantile(m, 1 - (1 - level) / 2)))


def calibrate_threshold(spec: Spec, grid, seeds, target: float, arm: str = "NativeDECuSum") -> dict:
    """Matched-risk calibration (item 2.2): smallest threshold on `grid` whose false-rollback frequency in STABLE worlds of `spec`
    (process forced to stable) is at most `target`, using development seeds only. Returns the whole grid so the choice is auditable."""
    st = Spec(**{**spec.__dict__, "process": "stable"})
    table = []
    for h in grid:
        fr = float(np.mean([run_arm(arm, st, s, h)["false_rb"] for s in seeds]))
        table.append(dict(h=h, false_rb=fr))
    ok = [r for r in table if r["false_rb"] <= target]
    return dict(target=target, chosen=(ok[0]["h"] if ok else None), table=table, seeds=(seeds[0], seeds[-1], len(seeds)))
