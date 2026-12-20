"""G3c: compare P7s detection and end-to-end reversal cost across pace_horizon runs (dev split).

Usage: g3_reversal_compare.py native=a.jsonl E1=b.jsonl ... --out F.json
Per stream: mean over episodes with >= 20 eligible seeds (reversal_analysis.MIN_ELIGIBLE), then equal stream weight.
Each run has its own eligibility (promotion times move with the pacing horizon), so this is NOT a paired comparison;
differences are descriptive. J = loss + 0.05 labels + 5 switches.
"""
import argparse, json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import reversal_analysis as ra  # noqa: E402

CELLS = [("0.5", "0.8", "moderate (onset .5, phi .8)"), ("0.5", "1.0", "full reversal, onset .5"), ("0.2", "1.0", "full reversal, onset .2")]


def summarize(rows, arm):
    out = {}
    streams = sorted({r["stream"] for r in rows})
    for rho, phi, lab in CELLS:
        det, J, ctrl = [], [], []
        for s in streams:
            use = [r for r in rows if r["stream"] == s and ra.usable(r, rho)]
            if not use:
                continue
            a = [r["cells"][rho]["phi"][phi]["arms"][arm] for r in use]
            c = [r["cells"][rho]["control"][arm] for r in use]
            det.append(np.mean([x["detected"] for x in a]))
            J.append(np.mean([x["J"] for x in a]))
            ctrl.append(np.mean([x["J"] for x in c]))
        out[lab] = {"detection": float(np.mean(det)), "J_reversal": float(np.mean(J)), "J_control": float(np.mean(ctrl)), "n_streams": len(det)}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    res = {}
    for spec in a.runs:
        tag, path = spec.split("=")
        rows = ra.load(path)
        res[tag] = {arm: summarize(rows, arm) for arm in ("P3b", "P7s", "stop")}
    a.out.write_text(json.dumps(res, indent=1))
    for lab in [c[2] for c in CELLS]:
        print(lab)
        for tag, r in res.items():
            p, g = r["P7s"][lab], r["P3b"][lab]
            print(f"  {tag:7s} P7s det {p['detection']:.3f} (P3b {g['detection']:.3f})  J_rev {p['J_reversal']:.1f} J_ctrl {p['J_control']:.1f}  P7s-P3b J_rev {p['J_reversal']-g['J_reversal']:+.1f} ctrl {p['J_control']-g['J_control']:+.1f}")


if __name__ == "__main__":
    main()
