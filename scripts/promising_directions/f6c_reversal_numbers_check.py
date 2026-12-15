"""F6c: recompute the numbers quoted in the paper's reversal section from REVERSAL_RESULTS.json and REVERSAL_E2E_confirm.json."""
import json
from pathlib import Path
import numpy as np
D = Path(__file__).resolve().parents[2] / "docs/promising_directions/reversal"
R = json.load(open(D / "REVERSAL_RESULTS.json")); E = json.load(open(D / "REVERSAL_E2E_confirm.json"))
S = R["meta"]["streams"]
out = {}
out["detect_P3b_moderate"] = {s: R["cells"][s]["0.5"]["0.8"]["P3b"]["detected"] for s in S}
out["detect_P7s_moderate"] = {s: R["cells"][s]["0.5"]["0.8"]["P7s"]["detected"] for s in S}
out["max_detect_fixed005_all_cells"] = max(R["cells"][s][r][p]["fixed_0.05"]["detected"] for s in S for r in R["cells"][s] for p in R["cells"][s][r])
out["max_any_arm_moderate"] = max(R["cells"][s]["0.5"]["0.8"][a]["detected"] for s in S for a in ("P3b", "P7s", "full") if a in R["cells"][s]["0.5"]["0.8"])
out["pooled_P7s_minus_P3b"] = R["contrasts"]["detected: P7s - P3b"]["_pooled_equal_stream_weight"]["mean"]
out["pooled_P7s_minus_fixed005"] = R["contrasts"]["detected: P7s - fixed_0.05"]["_pooled_equal_stream_weight"]["mean"]
def pooled(rho, phi, arm):
    v = [E["vs_P3b"][s][rho][phi][arm]["dJ_vs_P3b"] for s in S]; return float(np.mean(v)), sum(x < 0 for x in v)
for name, (rho, phi) in {"control": ("0.5", "control") , "moderate": ("0.5", "0.8"), "full50": ("0.5", "1.0"), "full20": ("0.2", "1.0")}.items():
    rr = "0.5" if name == "control" else rho
    out[f"e2e_{name}_headline_vs_P3b"] = pooled(rr, phi, "P7s_headline")
    out[f"e2e_{name}_stop_minus_headline"] = float(np.mean([E["vs_P3b"][s][rr][phi]["P7s_stop_at_verdict"]["dJ_vs_P3b"] - E["vs_P3b"][s][rr][phi]["P7s_headline"]["dJ_vs_P3b"] for s in S]))
if __name__ == "__main__":
    print(json.dumps(out, indent=1))
