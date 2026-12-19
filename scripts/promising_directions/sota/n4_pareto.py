"""N4: net-cost decomposition and cost-vs-labels Pareto frontier over the 20-stream runs.

Reads runs/c6.jsonl (frozen suite), runs/n2.jsonl, runs/n3.jsonl. Per policy: dataset-equal-weight means of
loss, label cost (c_q*labels), switch cost (c_s*switches), net cost, labels. Pareto set = policies not dominated in
(labels, net cost). Usage: python n4_pareto.py --out N4_PARETO.json [--split all|dev|confirm] [--png fig.png]
Writes numbers only; interpretation goes in N4_ANALYSIS.md.
"""
from __future__ import annotations

import argparse, json
from pathlib import Path

import numpy as np

RUNS = Path(__file__).resolve().parents[3] / "docs/promising_directions/sota/runs"
CQ, CS = 0.05, 5.0


def load(name):
    p = RUNS / name
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()] if p.exists() else []


def collect(split):
    pol: dict[str, dict[str, dict[str, list]]] = {}
    for fname in ("c6.jsonl", "n2.jsonl", "n3.jsonl"):
        for r in load(fname):
            if split != "all" and r["split"] != split:
                continue
            for k in r["cost"]:
                d = pol.setdefault(k, {}).setdefault(r["dataset"], {m: [] for m in ("loss", "labels", "switches", "cost")})
                for m in d:
                    d[m].append(r[m][k])
    return pol


def summarise(pol):
    out = {}
    for k, ds in pol.items():
        if len(ds) < 20:
            continue  # incomplete policy (run still going): skip rather than mix coverage
        m = {x: float(np.mean([np.mean(v[x]) for v in ds.values()])) for x in ("loss", "labels", "switches", "cost")}
        m["label_cost"], m["switch_cost"] = CQ * m["labels"], CS * m["switches"]
        out[k] = m
    return out


def pareto(s):
    front = []
    for k, v in s.items():
        if not any(o["labels"] <= v["labels"] and o["cost"] <= v["cost"] and (o["labels"] < v["labels"] or o["cost"] < v["cost"]) for o in s.values()):
            front.append(k)
    return sorted(front, key=lambda k: s[k]["labels"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True); ap.add_argument("--split", default="all", choices=["all", "dev", "confirm"])
    ap.add_argument("--png", type=Path)
    a = ap.parse_args()
    s = summarise(collect(a.split))
    res = {"split": a.split, "policies": s, "pareto": pareto(s)}
    a.out.write_text(json.dumps(res, indent=1))
    for k in sorted(s, key=lambda k: s[k]["cost"]):
        v = s[k]
        print(f"{k:34s} net {v['cost']:7.2f} = loss {v['loss']:7.2f} + labels {v['label_cost']:5.2f} + switch {v['switch_cost']:5.2f}   labels {v['labels']:6.1f}{'  *' if k in res['pareto'] else ''}")
    if a.png:
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(6, 4))
        for k, v in s.items():
            ax.scatter(v["labels"], v["cost"], c="C3" if k in res["pareto"] else "0.6", s=18)
            ax.annotate(k, (v["labels"], v["cost"]), fontsize=5)
        f = [s[k] for k in res["pareto"]]
        ax.plot([v["labels"] for v in f], [v["cost"] for v in f], c="C3", lw=0.8)
        ax.set_xlabel("labels purchased"); ax.set_ylabel("net cost (dataset mean)")
        fig.tight_layout(); fig.savefig(a.png, dpi=200)


if __name__ == "__main__":
    main()
