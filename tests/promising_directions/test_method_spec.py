"""Keeps METHOD_SPEC.md honest: the JSON block must equal the code's P7s configuration."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts/promising_directions"))
import b3_plus_experiments as b3x  # noqa: E402
import b3_plus_policy as b3p  # noqa: E402

SPEC = (ROOT / "docs/promising_directions/METHOD_SPEC.md").read_text()


def _block():
    m = re.search(r"```json\n(.*?)\n```", SPEC, re.S)
    assert m, "no machine-checked JSON block"
    return json.loads(m.group(1))


def test_spec_constants_match_code():
    s = _block()
    plus = b3x._plus_params("P7s")
    for k in ("variant", "acq_shape", "r_max", "r_floor", "settled_floor", "use_hopeless", "settled_stop",
              "persist_gamma", "lb_K", "lb_M", "lb_step", "lb_offset", "alpha_schedule", "post_mode"):
        assert getattr(plus, k) == s[k], k
    p = b3p.b1.Params()
    for spec_key, code_key in (("T", "T"), ("alpha", "alpha"), ("pmin", "pmin"), ("gamma", "gamma"), ("n0", "n0"),
                               ("prior_rate", "prior_rate"), ("prior_w", "prior_w")):
        assert getattr(p, code_key) == s[spec_key], spec_key


def test_p7s_has_no_economic_gate_and_switches_at_log_inverse_alpha():
    import math

    import numpy as np

    plus = b3x._plus_params("P7s")
    obj = b3p.CertPlus(2, 200, 5.0, 0.05, b3p.b1.Params(T=100, delay=5), plus)
    assert obj.econ is False
    assert np.allclose(obj.switch_threshold(), math.log(1 / 0.05))
