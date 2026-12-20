"""VE5b with the delay-valid class-wise rollback certificate (P3-02; Theorem 'Delayed feedback', part (b)).

One wealth process per residue class (event id mod D). The bet for event t uses only labels of events <= t - D, i.e. labels released before
t was issued, so each class wealth is a supermartingale under the weak null E[d_t | I_t] >= 0. Rollback when any class wealth reaches D/alpha."""
from __future__ import annotations

import math
import sys
from collections import deque
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ve5 import VE5  # noqa: E402


class VE5CW(VE5):
    def __init__(self, horizon, budget, alpha, *, delay=24, **kw):
        super().__init__(horizon, budget, alpha, **kw)
        self.D = max(int(delay), 1)
        self._cw_thr = math.log(self.D / alpha)
        self._cw_reset()

    def _cw_reset(self):
        self._cw_logw = {}
        self._cw_buf = deque()
        self._cw_dn = self._cw_ds = 0.0

    def _ingest(self, w, d, event_ref):
        if self.phase == "post" and d != 0 and self._lr_win is not None:
            self.sr = min((1.0 + self.sr) * (self._lr_win if d > 0 else self._lr_loss), 1e6)
            while self._cw_buf and self._cw_buf[0][0] <= event_ref - self.D:      # labels released before this event was issued
                _, dd = self._cw_buf.popleft()
                self._cw_dn = self._gamma * self._cw_dn + 1.0
                self._cw_ds = self._gamma * self._cw_ds + dd
            lam = min(max(-self._cw_ds / (self._n0 + self._cw_dn), 0.0), self._lam_max)
            r = event_ref % self.D
            self._cw_logw[r] = self._cw_logw.get(r, 0.0) + math.log(1.0 - lam * d)
            self._cw_buf.append((event_ref, d))
            return
        super(VE5, self)._ingest(w, d, event_ref)

    def _check(self) -> str:
        if self.phase == "post":
            return "regression" if self._cw_logw and max(self._cw_logw.values()) >= self._cw_thr else ""
        return super()._check()

    def _fire(self, verdict, ref):
        super()._fire(verdict, ref)
        self._cw_reset()
