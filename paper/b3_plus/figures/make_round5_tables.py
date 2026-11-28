"""Tables and macros for the round-5 diagnostics (mechanism, attribution, controls).

Reads docs/promising_directions/results/b3_plus/round5/results.json, written by
scripts/promising_directions/b3_plus_round5.py, and writes
  tables/numbers_round5.tex   macros used in the text
  tables/table6_variants.tex  dataset-level summary of every variant against P3b
  tables/table7_mechanism.tex per-stream rollbacks, promotion and state occupancy
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
RES = ROOT / "docs/promising_directions/results/b3_plus/round5/results.json"
TAB = Path(__file__).resolve().parents[1] / "tables"
CQ, CS = 0.05, 5.0


def stream_mean(eps, pol, key):
    vals = [e[pol][key] for e in eps if e[pol][key] is not None]
    return float(np.mean(vals)) if vals else float("nan")


def pct_saving(eps, pol, ref, key):
    a, b = stream_mean(eps, pol, key), stream_mean(eps, ref, key)
    return 100.0 * (b - a) / b if b else 0.0


def tex_name(s):
    return s.replace("_", r"\_")


def main():
    r = json.loads(RES.read_text())
    names = sorted(r)
    variants = [
        ("P7s", "Settled-decision acquisition (ours)", "P3b"),
        ("P7s_settled", r"\textsc{settled} only", "P3b"),
        ("P7s_hopeless", r"\textsc{hopeless} only", "P3b"),
        ("P7s_stop", "Stop after promotion (no floor)", "P3b"),
        ("P3b_matchB", "Ungated, budget = ours' labels", "P3b"),
        ("P7s_pmin0.02", r"Ours, $p_{\min}=0.02$", "P3b_pmin0.02"),
        ("P7s_pmin0.1", r"Ours, $p_{\min}=0.10$", "P3b_pmin0.1"),
    ]
    macros = {}
    rows = []
    for key, label, ref in variants:
        cost_s = [pct_saving(r[n]["episodes"], key, ref, "mean_cost") for n in names]
        lab_s = [pct_saving(r[n]["episodes"], key, ref, "mean_labels") for n in names]
        dcost = [
            stream_mean(r[n]["episodes"], key, "mean_cost")
            - stream_mean(r[n]["episodes"], ref, "mean_cost")
            for n in names
        ]
        cheaper = sum(d < -1e-9 for d in dcost)
        dearer = sum(d > 1e-9 for d in dcost)
        rows.append(
            f"{label} & {np.mean(lab_s):.0f}\\% & {np.median(lab_s):.0f}\\% & "
            f"{np.mean(cost_s):.2f}\\% & {np.median(cost_s):.2f}\\% & {cheaper} / {dearer} \\\\"
        )
        tag = {
            "P7s": "Ours",
            "P7s_settled": "Settled",
            "P7s_hopeless": "Hopeless",
            "P7s_stop": "Stop",
            "P3b_matchB": "MatchB",
            "P7s_pmin0.02": "PminLo",
            "P7s_pmin0.1": "PminHi",
        }[key]
        macros[f"RV{tag}LabMean"] = f"{np.mean(lab_s):.0f}"
        macros[f"RV{tag}CostMean"] = f"{np.mean(cost_s):.2f}"
        macros[f"RV{tag}CostMed"] = f"{np.median(cost_s):.2f}"
        macros[f"RV{tag}Cheaper"] = str(cheaper)
        macros[f"RV{tag}Dearer"] = str(dearer)

    (TAB / "table6_variants.tex").write_text(
        "\\begin{tabular}{lrrrrc}\n\\toprule\n"
        "& \\multicolumn{2}{c}{Labels saved} & \\multicolumn{2}{c}{Net cost saved} & \\\\\n"
        "\\cmidrule(lr){2-3}\\cmidrule(lr){4-5}\n"
        "Variant & Mean & Median & Mean & Median & Cheaper / dearer \\\\\n\\midrule\n"
        + "\n".join(rows)
        + "\n\\bottomrule\n\\end{tabular}\n"
    )

    # per-stream mechanism table
    mrows = []
    n_rb_streams = n_prom_same = 0
    max_pr_gap = max_tp_gap = 0.0
    prem_a, prem_b, removed, floor_lab = [], [], [], []
    stop_dearer = []
    for n in names:
        e = r[n]["episodes"]
        rb_a, rb_b = stream_mean(e, "P3b", "mean_rollbacks"), stream_mean(e, "P7s", "mean_rollbacks")
        pr_a, pr_b = stream_mean(e, "P3b", "promotion_rate"), stream_mean(e, "P7s", "promotion_rate")
        tp_a, tp_b = (
            stream_mean(e, "P3b", "mean_promotion_time"),
            stream_mean(e, "P7s", "mean_promotion_time"),
        )
        hop = stream_mean(e, "P7s", "mean_ev_hopeless")
        d_stop = stream_mean(e, "P7s_stop", "mean_cost") - stream_mean(e, "P7s", "mean_cost")
        d_match = stream_mean(e, "P3b_matchB", "mean_cost") - stream_mean(e, "P7s", "mean_cost")
        n_rb_streams += rb_a > 0
        same = abs(pr_a - pr_b) < 0.005 and (np.isnan(tp_a) or abs(tp_a - tp_b) < 0.5)
        n_prom_same += same
        max_pr_gap = max(max_pr_gap, abs(pr_a - pr_b))
        max_tp_gap = max(max_tp_gap, 0.0 if np.isnan(tp_a) else abs(tp_a - tp_b))
        a, b = stream_mean(e, "P3b", "mean_cost"), stream_mean(e, "P7s", "mean_cost")
        s_ = stream_mean(e, "P7s_stop", "mean_cost")
        prem_a.append(a - s_)
        prem_b.append(b - s_)
        removed.append((a - b) / (a - s_))
        floor_lab.append(
            stream_mean(e, "P7s", "mean_labels") - stream_mean(e, "P7s_stop", "mean_labels")
        )
        if d_stop > 1e-9:
            stop_dearer.append(n)
        tp = "--" if np.isnan(tp_a) else f"{tp_a:.0f}" if same else f"{tp_a:.0f}/{tp_b:.0f}"
        mrows.append(
            f"{tex_name(n)} & {rb_a:.3f} & {rb_b:.3f} & {pr_a:.2f}"
            + ("" if abs(pr_a - pr_b) < 0.005 else f"/{pr_b:.2f}")
            + f" & {tp} & {hop:.0f} & ${d_stop:+.2f}$ & ${d_match:+.2f}$ \\\\"
        )
    (TAB / "table7_mechanism.tex").write_text(
        "\\begin{tabular}{lrrrrrrr}\n\\toprule\n"
        "& \\multicolumn{2}{c}{Rollbacks} & & & & \\multicolumn{2}{c}{$\\Delta$ cost vs.\\ ours} \\\\\n"
        "\\cmidrule(lr){2-3}\\cmidrule(lr){7-8}\n"
        "Stream & P3b & Ours & Promoted & Promotion event & \\textsc{hopeless} events & Stop & "
        "Matched $B$ \\\\\n\\midrule\n" + "\n".join(mrows) + "\n\\bottomrule\n\\end{tabular}\n"
    )
    macros["RVRollbackStreams"] = str(n_rb_streams)
    macros["RVPromSameStreams"] = str(n_prom_same)
    macros["RVStopDearerStreams"] = str(len(stop_dearer))
    macros["RVMaxPromRateGap"] = f"{max_pr_gap:.2f}"
    macros["RVMaxPromTimeGap"] = f"{max_tp_gap:.0f}"
    macros["RVPremUngated"] = f"{np.mean(prem_a):.2f}"
    macros["RVPremOurs"] = f"{np.mean(prem_b):.2f}"
    macros["RVPremRemovedMean"] = f"{100 * np.mean(removed):.0f}"
    macros["RVPremRemovedMed"] = f"{100 * np.median(removed):.0f}"
    macros["RVFloorLabels"] = f"{np.mean(floor_lab):.0f}"
    macros["RVMaxRollbacks"] = f"{max(stream_mean(r[n]['episodes'], 'P3b', 'mean_rollbacks') for n in names):.2f}"
    (TAB / "numbers_round5.tex").write_text(
        "".join(f"\\newcommand{{\\{k}}}{{{v}}}\n" for k, v in macros.items())
    )
    print("stop dearer on:", stop_dearer)
    for k, v in macros.items():
        print(k, v)


if __name__ == "__main__":
    main()
