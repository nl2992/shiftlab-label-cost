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


def signed(v, fmt=".2f"):
    """Text-mode number with a proper minus sign."""
    return f"{v:{fmt}}" if v >= 0 else f"$-${abs(v):{fmt}}"


def pm(v):
    """Signed math-mode number; values that round to zero print as +0.00."""
    v = 0.0 if abs(v) < 0.005 else v
    return f"${v:+.2f}$"


def table1_order():
    """Stream order of Table 1 (by net cost saved), so appendix tables can be cross-read."""
    rows = (TAB / "table1_main.tex").read_text().split("\\midrule")[1].split("\\bottomrule")[0]
    return [ln.split("&")[0].strip().replace("\\_", "_") for ln in rows.strip().splitlines() if "&" in ln]


def main():
    r = json.loads(RES.read_text())
    names = table1_order()
    assert sorted(names) == sorted(r), "Table 1 and round-5 results cover different streams"
    variants = [
        ("P7s", "Settled-decision acquisition (ours)", "P3b"),
        ("P7s_settled", r"\textsc{settled} only", "P3b"),
        ("P7s_hopeless", r"\textsc{hopeless} only", "P3b"),
        ("P7s_stop", "Stop at verdict (no floor while settled)", "P3b"),
        ("P3b_matchB", r"\textsf{Ungated}, budget matched to ours", "P3b"),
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
            f"{signed(np.mean(cost_s))}\\% & {signed(np.median(cost_s))}\\% & {cheaper} / {dearer} \\\\"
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
        macros[f"RV{tag}CostMean"] = signed(np.mean(cost_s))
        macros[f"RV{tag}CostMed"] = signed(np.median(cost_s))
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
    max_pr_gap = max_tp_gap = max_dset = max_dhop = 0.0
    later_all = True
    vrows = []
    shares = []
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
        stl = stream_mean(e, "P7s", "mean_ev_settled")
        tp_m = stream_mean(e, "P3b_matchB", "mean_promotion_time")
        d_set = stream_mean(e, "P7s_settled", "mean_cost") - stream_mean(e, "P7s", "mean_cost")
        d_hop = stream_mean(e, "P7s_hopeless", "mean_cost") - stream_mean(e, "P3b", "mean_cost")
        max_dset = max(max_dset, abs(d_set))
        max_dhop = max(max_dhop, abs(d_hop))
        later_all = later_all and (np.isnan(tp_a) or tp_m > tp_a)
        d_full = b_cost = stream_mean(e, "P7s", "mean_cost") - stream_mean(e, "P3b", "mean_cost")
        if d_full < 0:
            shares.append((d_full + d_set) / d_full)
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
            + f" & {tp} & {tp_m:.0f} & {stl:.0f} & {hop:.0f} \\\\"
        )
        vrows.append(
            f"{tex_name(n)} & {pm(d_set)} & {pm(d_hop)} & {pm(d_stop)} & {pm(d_match)} \\\\"
        )
    (TAB / "table7_mechanism.tex").write_text(
        "\\begin{tabular}{lrrrrrrr}\n\\toprule\n"
        "& \\multicolumn{2}{c}{Rollbacks} & & \\multicolumn{2}{c}{Promotion event} & "
        "\\multicolumn{2}{c}{Events in state} \\\\\n"
        "\\cmidrule(lr){2-3}\\cmidrule(lr){5-6}\\cmidrule(lr){7-8}\n"
        "Stream & \\textsf{Ungated} & Ours & Promoted & \\textsf{Ungated} & Matched $B$ & \\textsc{settled} & \\textsc{hopeless} "
        "\\\\\n\\midrule\n" + "\n".join(mrows) + "\n\\bottomrule\n\\end{tabular}\n"
    )
    (TAB / "table8_variant_deltas.tex").write_text(
        "\\begin{tabular}{lrrrr}\n\\toprule\n"
        "Stream & \\textsc{settled} only $-$ ours & \\textsc{hopeless} only $-$ \\textsf{Ungated} & "
        "Stop $-$ ours & Matched $B$ $-$ ours \\\\\n\\midrule\n"
        + "\n".join(vrows) + "\n\\bottomrule\n\\end{tabular}\n"
    )
    macros["RVMaxSettledGap"] = f"{max_dset:.2f}"
    macros["RVMinSettledShare"] = f"{100 * min(shares):.0f}"
    macros["RVMaxHopelessEffect"] = f"{max_dhop:.2f}"
    macros["RVMatchBLaterAll"] = "yes" if later_all else "no"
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
