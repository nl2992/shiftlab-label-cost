"""F6c: recompute Table 'published' of the paper from C6_RESULTS.json and C6B_RESULTS.json; fail on any mismatch with paper/b3_plus/main.tex."""
import json, re
from pathlib import Path
R = Path(__file__).resolve().parents[2]
c = json.load(open(R / "docs/promising_directions/sota/C6_RESULTS.json")); b = json.load(open(R / "docs/promising_directions/sota/C6B_RESULTS.json"))
tex = open(R / "paper/b3_plus/main.tex").read()
rows = {"model_picker_adapter": "Model Picker (adapter, no certificate)", "online_llm_picker": "Online LLM Picker (adapter)", "model_selector_adapter": "Model Selector (adapter)",
        "discern_literal": "DISCERN as printed", "SMCS+retain-incumbent": "Certified switching, retained incumbent", "P7s_settled": "\\textsf{Ours}",
        "gated_deployment": "Gated deployment", "CONTROL_never_switch": "Never switch"}
bad = []
def f(x, d=1): return f"{x:.{d}f}".replace("-", "$-$")
for k, label in rows.items():
    line = next((l for l in tex.splitlines() if l.startswith(label + " &")), None)
    if line is None: bad.append((k, "row missing")); continue
    exp = [f"{c['mean_cost'][k]:.1f}", str(round(c["mean_labels"][k]))]
    if k in c["all"] and k != "P7s_settled":
        a = c["all"][k]; exp += [(f"$-{-a['aggregate']:.1f}$" if a["aggregate"] < 0 else f"$+{a['aggregate']:.1f}$")]
    if k in b["harm"]: exp.append(f"$+{b['harm'][k]['harm']:.1f}$")
    # paper's difference column is Ours minus rule; JSON 'aggregate' is the same sign convention (P7s minus comparator)
    for e in exp:
        if e not in line: bad.append((k, e, line))
print("mismatches:", len(bad))
for x in bad: print(x)
