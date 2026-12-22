"""T06 realistic tier: belief-grid DP (zero delay, so an optimistic bound for every delayed policy) on H = 500 disagreement steps
(T = 2000 events at rho 0.25), post-promotion budget 120, c_q 0.10, c_s 5. Cells: pi x p1 at stable q0 = 0.3 (primary); q0 = 0.5 diagnostic.
Per cell: stop, best label-free policy, B2 (unconstrained), B3 (smallest mu whose forward false-rollback frequency is within alpha).
Output: docs/promising_directions/ijcai27/T06_REALISTIC.jsonl"""
import itertools
import json
import sys
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dp_core as d  # noqa: E402
import dp_grid as g  # noqa: E402

H, B, CQ, CS, GRID, REPS = 500, 120, 0.10, 5.0, 801, 6000
MUS = [0.0, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0]


def cell(args):
    q0, pi, p1 = args
    m = d.Model(H=H, B=B, pi=pi, q0=q0, q1=1 - p1, cq=CQ, cs=CS, D=1)
    blind, k = d.blind_best(m)
    row = dict(q0=q0, pi=pi, p1=p1, stop=d.stop_cost(m), blind=blind, blind_k=k, sweep=[])
    for mu in MUS:
        v, act, Z = g.solve(m, mu, GRID)
        s = g.summary(g.forward(m, act, Z, reps=REPS, seed=148000), H)
        s.update(mu=mu, backward=v)
        row["sweep"].append(s)
        if s["fr"] <= 0.05:
            break
    row["B2"] = row["sweep"][0]
    for a in (0.05, 0.10):
        ok = [s for s in row["sweep"] if s["fr"] <= a]
        row[f"B3_{a}"] = ok[0] if ok else None
    return row


if __name__ == "__main__":
    grid = list(itertools.product((0.3, 0.5), (0.05, 0.25, 0.5, 1.0), (0.15, 0.30, 0.40)))
    out = Path(__file__).resolve().parents[3] / "docs/promising_directions/ijcai27/T06_REALISTIC.jsonl"
    with Pool(9) as p, out.open("w") as f:
        for r in p.imap_unordered(cell, grid):
            f.write(json.dumps(r) + "\n"); f.flush()
    print("done", len(grid))
