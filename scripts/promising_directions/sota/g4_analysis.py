"""G4 analysis: P7s with pace_horizon=200 (key P7s_E2) vs the frozen C6 comparators, CONFIRM split only, paired.

Same statistic, bootstrap and gate rule as compare_net_cost.py (OURS replaced by P7s_E2); native P7s stays in as a comparator.
Usage: g4_analysis.py --out docs/promising_directions/sota/G4_RESULTS.json
"""
import argparse, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare_net_cost as cn  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
C6 = ROOT / "docs/promising_directions/sota/runs/c6.jsonl"
G4 = ROOT / "docs/promising_directions/sota/runs/g4_confirm_E2.jsonl"


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", type=Path, required=True); a = ap.parse_args()
    new = {(r["dataset"], r["episode"]): r for r in cn.load(G4)}
    rows = []
    for r in cn.load(C6):
        if r["split"] != "confirm":
            continue
        e = new[(r["dataset"], r["episode"])]
        assert e["n_seeds"] == r["n_seeds"] and e["delay"] == r["delay"]
        for m in ("cost", "labels", "switches", "loss"):
            r[m]["P7s_E2"] = e[m]["P7s_E2"]
        rows.append(r)
    assert len(rows) == len(new)
    cn.OURS = "P7s_E2"
    res = cn.analyse(rows)
    a.out.write_text(json.dumps(res, indent=1) + "\n")
    print("episodes", len(rows))
    print("mean cost", {k: round(v, 1) for k, v in sorted(res["mean_cost"].items(), key=lambda x: x[1])})
    print("mean labels", {k: round(v, 1) for k, v in res["mean_labels"].items()})
    for c, s in res["all"].items():
        print(f"{c:26s} E2-comp {s['aggregate']:+7.2f} [{s['lo']:+7.2f},{s['hi']:+7.2f}] win {s['n_win_datasets']} fam {s['n_win_families']} loss {s['n_loss_datasets']}")
    print("gate", res["gate"])


if __name__ == "__main__":
    main()
