"""P3-12 baselines (sota/P3_12_PREREGISTRATION.md)."""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from monitoring_baselines import ReversalAdaptiveStop  # noqa: E402


def periodic(horizon, budget, alpha, *, rng, name="Periodic"):
    return ReversalAdaptiveStop(horizon, budget, alpha, rng=rng, variant="V1", detector="eproc", window=None, ramp=False, reserve=80, name=name)


def discern_monitor(horizon, budget, alpha, *, rng, name="DISCERNmon"):
    return ReversalAdaptiveStop(horizon, budget, alpha, rng=rng, variant="V1", detector="eproc", window=None, ramp=False, reserve=80, const_q=0.05, name=name)


def windowed(horizon, budget, alpha, *, rng, name="Windowed"):
    return ReversalAdaptiveStop(horizon, budget, alpha, rng=rng, variant="V1", detector="cs", window=50, reserve=80, name=name)


class _DEAcq:
    def __init__(self, owner, n_disagree, floor, q_on):
        self.owner, self.n_disagree, self.floor, self.q_on, self.p_min = owner, int(n_disagree), float(floor), float(q_on), float(floor)

    def propensity(self, t, remaining, disagree):
        if not disagree or remaining <= 0:
            return 0.0
        return self.q_on if self.owner.z >= 0.0 else self.floor

    def note_event(self, disagree):
        self.n_disagree += int(disagree)
        if disagree and self.owner.z < 0.0:            # off: the statistic recovers towards the observe region
            self.owner.z = min(self.owner.z + self.owner.recover, 0.0)


class DECuSum(ReversalAdaptiveStop):
    def __init__(self, horizon, budget, alpha, *, rng, floor=0.05, q_on=0.5, p1_ref=0.30, barrier=2.0, recover=0.1, name="DECuSum"):
        super().__init__(horizon, budget, alpha, rng=rng, variant="V1", detector="eproc", window=None, ramp=False, reserve=80, name=name)
        self.floor, self.q_on, self.p1_ref, self.barrier, self.recover = float(floor), float(q_on), float(p1_ref), float(barrier), float(recover)
        self.z, self._inc_win, self._inc_loss = 0.0, 0.0, 0.0

    def _fire(self, verdict, ref):
        was_pre, n_dis = self.phase == "pre", self.acq.n_disagree
        super()._fire(verdict, ref)
        if was_pre and self.phase == "post":
            p_good = min(max((1.0 + self._mu0) / 2.0, 0.55), 0.90)
            self._inc_win, self._inc_loss = math.log(self.p1_ref / p_good), math.log((1.0 - self.p1_ref) / (1.0 - p_good))
            self.z = 0.0
            self.acq = _DEAcq(self, n_dis, self.floor, self.q_on)

    def _ingest(self, w, d, event_ref):
        if self.phase == "post" and d != 0 and self._inc_win != 0.0:
            self.z = max(self.z + (self._inc_win if d > 0 else self._inc_loss), -self.barrier)
        super()._ingest(w, d, event_ref)
