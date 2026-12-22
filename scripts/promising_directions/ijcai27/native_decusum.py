"""T09: native-detector family. A data-efficient CUSUM monitor whose own statistic z (the DECuSum statistic, clipped log-likelihood-ratio CUSUM on released labels)
triggers the rollback when z >= h, with no e-process certificate. Acquisition is the on/off control of DECuSum. h is set on development seeds only
(calibrate_native.py) to the smallest value whose stable-world false-rollback frequency is at most alpha = 0.05. Not alpha-valid in general: it is a
threshold detector, so its false-rollback rate is whatever the calibration world gives."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "promising_directions/sota/competitors"))
import qcd_baselines as Q  # noqa: E402


class NativeDECuSum(Q.DECuSum):
    def __init__(self, *a, h=3.0, **k):
        k.setdefault("name", "NativeDECuSum")
        super().__init__(*a, **k)
        self.h = float(h)

    def _check(self):
        if self.phase == "post":
            return "regression" if self.z >= self.h else ""
        return super()._check()
