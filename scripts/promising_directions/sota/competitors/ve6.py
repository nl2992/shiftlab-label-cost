"""VE6 (P3-10, sota/P3_10_VE6_DESIGN.md): VE5 with decision-value acquisition after promotion.

Rollback certificate, front reserve and promotion are VE3/VE5's, so Theorem 1 applies: only the predictable query propensity changes.
q_t = f + (1-f) min(1, V_t/c_q) if V_t >= c_q else f, capped at q_max, with
V_t = pi_t * max(0, (H_t - D) * ghat_t - c_s) / k_t and a reserve that keeps f*H_t labels for the floor rate."""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ve5 import VE5  # noqa: E402


class _VE6Acq:
    def __init__(self, owner, horizon, n_disagree, floor):
        self.owner, self.T, self.n_disagree, self.floor = owner, int(horizon), int(n_disagree), float(floor)
        self.p_min = float(floor)

    def propensity(self, t, remaining, disagree):
        if not disagree or remaining <= 0:
            return 0.0
        o, H = self.owner, max(self.T - t, 0)
        if remaining - self.floor * H <= 0:       # no burst exhaustion: the floor rate keeps its labels
            return self.floor
        v = o.decision_value(t, H, self.n_disagree)
        if v < o.c_q:
            return self.floor
        return min(o.q_max, self.floor + (1.0 - self.floor) * min(1.0, v / o.c_q))

    def note_event(self, disagree):
        self.n_disagree += int(disagree)


class VE6(VE5):
    def __init__(self, horizon, budget, alpha, *, rng, reserve=80, floor=0.05, p1_ref=0.30, q_max=0.5, n0_slow=10.0,
                 c_q=0.10, c_s=5.0, delay=24, name="VE6"):
        super().__init__(horizon, budget, alpha, rng=rng, reserve=reserve, floor=floor, p1_ref=p1_ref, name=name)
        self.q_max, self.n0_slow, self.c_q, self.c_s, self.delay = float(q_max), float(n0_slow), float(c_q), float(c_s), int(delay)
        self._sn, self._ss = 0, 0.0

    def decision_value(self, t, H, n_disagree):
        pi = self.sr / (1.0 + self.sr)
        mbar = self._ss / (self.n0_slow + self._sn)                  # undiscounted, shrunk to 0
        rho = (n_disagree + 5.0) / (t + 20.0)
        ghat = max(0.0, -mbar) * rho
        k = max(1, math.ceil((math.log(1.0 / self.alpha) - self._logw) / math.log(1.5) - 1e-12))
        k = max(1, k - len(self._pending))                           # pending labels counted at their worst case
        return pi * max(0.0, (H - self.delay) * ghat - self.c_s) / k

    def _fire(self, verdict, ref):
        was_pre = self.phase == "pre"
        n_dis = self.acq.n_disagree
        super()._fire(verdict, ref)
        if was_pre and self.phase == "post":
            self._sn, self._ss = 0, 0.0
            self.acq = _VE6Acq(self, self.horizon, n_dis, self.floor)

    def _ingest(self, w, d, event_ref):
        if self.phase == "post" and d != 0:
            self._sn += 1
            self._ss += d
        super()._ingest(w, d, event_ref)
