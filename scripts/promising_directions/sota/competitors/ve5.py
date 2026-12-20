"""VE5 (P2-40, sota/P2_40_PREREGISTRATION.md): VE3 with Shiryaev-Roberts change-onset-aware post-promotion acquisition."""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from monitoring_baselines import ReversalAdaptiveStop  # noqa: E402


class _VE5Acq:
    def __init__(self, owner, horizon, n_disagree, floor, h_min):
        self.owner, self.T, self.n_disagree, self.floor, self.h_min = owner, int(horizon), int(n_disagree), float(floor), int(h_min)
        self.p_min = float(floor)

    def propensity(self, t, remaining, disagree):
        if not disagree or remaining <= 0:
            return 0.0
        if self.T - t < self.h_min:
            return self.floor
        return self.floor + self.owner.change_ramp() * (1.0 - self.floor)

    def note_event(self, disagree):
        self.n_disagree += int(disagree)


class VE5(ReversalAdaptiveStop):
    def __init__(self, horizon, budget, alpha, *, rng, reserve=80, floor=0.05, p1_ref=0.30, full=10.0, h_min=150, start=1.0, name="VE5"):
        super().__init__(horizon, budget, alpha, rng=rng, variant="V1", detector="eproc", window=None, ramp=False, reserve=reserve, name=name)
        self.floor, self.p1_ref, self.full, self.h_min, self.start = float(floor), float(p1_ref), float(full), int(h_min), float(start)
        self.sr = 0.0
        self._lr_win = self._lr_loss = None

    def change_ramp(self) -> float:
        if self.sr <= self.start:
            return 0.0
        return float(min(max(math.log(self.sr / self.start) / math.log(self.full / self.start), 0.0), 1.0))

    def _fire(self, verdict, ref):
        was_pre = self.phase == "pre"
        n_dis = self.acq.n_disagree
        super()._fire(verdict, ref)
        if was_pre and self.phase == "post":
            p_good = min(max((1.0 + self._mu0) / 2.0, 0.55), 0.90)
            self._lr_win, self._lr_loss = self.p1_ref / p_good, (1.0 - self.p1_ref) / (1.0 - p_good)
            self.sr = 0.0
            self.acq = _VE5Acq(self, self.horizon, n_dis, self.floor, self.h_min)

    def _ingest(self, w, d, event_ref):
        if self.phase == "post" and d != 0 and self._lr_win is not None:
            self.sr = min((1.0 + self.sr) * (self._lr_win if d > 0 else self._lr_loss), 1e6)
        super()._ingest(w, d, event_ref)
