"""P2-38/P2-39 diagnostic oracle policies and a neutral tracing subclass of VE3 (see sota/P2_38_PREREGISTRATION.md).

These are NOT deployable competitors: they receive declared extra information (onset time, reversal strength, or whether a reversal
will happen). They keep the same hard budget and the same alpha = 0.05 false-rollback bound (the detector for the post-onset segment
is either the repository's adaptive-bet e-process or an exact likelihood-ratio e-process with the known alternative, both started at
a deterministic time, hence valid by Theorem 1).
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from monitoring_baselines import ReversalAdaptiveStop  # noqa: E402


class TracedVE3(ReversalAdaptiveStop):
    """Behaviourally identical to VE3 (same constructor arguments); additionally records the e-process log-wealth per ingested event."""

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.wealth_trace = {}

    def _ingest(self, w, d, event_ref):
        super()._ingest(w, d, event_ref)
        if self.phase == "post":
            self.wealth_trace[int(event_ref)] = self._logw


class _OracleAcq:
    """Post-promotion acquisition for the oracles. mode 'onset': q = 0 before t0, 1 from t0 (until the budget is spent);
    mode 'pace': V1-style pacing over the remaining horizon (allocation oracle that knows a reversal will come but not when);
    mode 'off': no post-promotion labels (allocation oracle in a world that will not reverse)."""

    def __init__(self, owner, mode, t0, horizon, n_disagree, q_lo=0.02):
        self.owner, self.mode, self.t0, self.T, self.n_disagree, self.p_min, self.q_lo = owner, mode, t0, int(horizon), int(n_disagree), q_lo, q_lo

    def propensity(self, t, remaining, disagree):
        if not disagree or remaining <= 0 or self.mode == "off":
            return 0.0
        if self.mode == "onset":
            # q = 1e-6 (not 0) before onset: the base class treats q = 0 on a disagreement as budget exhaustion and stops for good
            return 1.0 if (self.t0 is not None and t >= self.t0) else 1e-6
        rho = (self.n_disagree + 5.0) / (t + 20.0)
        return float(min(1.0, max(self.q_lo, remaining / max(rho * (self.T - t), 1e-9))))

    def note_event(self, disagree):
        self.n_disagree += int(disagree)


class OracleMonitor(ReversalAdaptiveStop):
    """kind: 'onset'   knows onset t0: no post-promotion labels before t0, every disagreement labelled from t0; adaptive-bet e-process on labels from t0 only.
             'strength' as 'onset' but the detector is the exact likelihood-ratio e-process for known p1 (challenger win prob after reversal).
             'alloc'   knows only whether a reversal will occur (reversal=True/False): paced reserve + adaptive-bet e-process if True, no monitoring if False."""

    def __init__(self, horizon, budget, alpha, *, rng, kind="onset", t0=None, p1=0.3, reversal=True, reserve=80, name=None):
        super().__init__(horizon, budget, alpha, rng=rng, variant="V1", detector="eproc", window=None, reserve=reserve, name=name or f"oracle_{kind}")
        self.kind, self.t0, self.p1, self.reversal = kind, t0, float(p1), bool(reversal)
        self._lr = 0.0

    def _fire(self, verdict, ref):
        was_pre = self.phase == "pre"
        n_dis = self.acq.n_disagree
        super()._fire(verdict, ref)
        if was_pre and self.phase == "post":
            if self.kind == "alloc":
                mode = "pace" if self.reversal else "off"
            else:
                mode = "onset" if self.t0 is not None else "off"
            self.acq = _OracleAcq(self, mode, self.t0, self.horizon, n_dis)

    def _ingest(self, w, d, event_ref):
        if self.phase == "post" and self.kind in ("onset", "strength"):
            if d == 0 or self.t0 is None or event_ref < self.t0:
                return                                   # evidence starts fresh at the (declared) onset
            if self.kind == "strength":
                self._lr += math.log(2 * self.p1) if d > 0 else math.log(2 * (1 - self.p1))   # E0[factor] = 1 at p = 1/2, <= 1 for p >= 1/2
                self._logw = self._lr
                return
        super()._ingest(w, d, event_ref)
