"""T06 tiny exact tier (protocol section 2): exact expectimax over information states, H = 12 with B in {4, 8}, D in {1, 2, 4}, pi, p1, c_q grid.
Output: docs/promising_directions/ijcai27/T06_TINY_GRID.jsonl (one row per configuration)."""
import itertools
import json
import sys
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dp_core as d  # noqa: E402

Q0 = 0.3   # stable world: the promoted challenger wins 70% of disagreements (the simulator's advantage 0.4); 0.5 is the boundary diagnostic
MUS = [0.0, 0.5, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0]
CS = 2.0


def one(args):
    H, B, D, pi, p1, cq = args
    m = d.Model(H=H, B=B, pi=pi, q0=Q0, q1=1 - p1, cq=cq, cs=CS, D=D)
    stop = d.stop_cost(m)
    blind, k = d.blind_best(m)
    row = dict(H=H, B=B, D=D, pi=pi, p1=p1, cq=cq, stop=stop, blind=blind, blind_k=k)
    row["B2_zero_delay"] = d.exact(d.Model(H=H, B=B, pi=pi, q0=Q0, q1=1 - p1, cq=cq, cs=CS, D=1))["value"]
    sweep = []
    for mu in MUS:
        r = d.exact(m, mu, want_policy=True)
        sweep.append(dict(mu=mu, value=r["value"], cost=r["cost"], labels=r["labels"], detect=r["detect"], fr=r["false_rollback"], early=r["early"]))
    row["B2_delay"] = sweep[0]["value"]
    row["sweep"] = sweep
    for a in (0.05, 0.10):
        ok = [s for s in sweep if s["fr"] <= a + 1e-12]
        row[f"B3_{a}"] = min(ok, key=lambda s: s["mu"]) if ok else None
    row["B4_cert"] = d.exact(m, cert_alpha=0.05)["value"]
    return row


if __name__ == "__main__":
    grid = list(itertools.product((12,), (4, 8), (1, 2, 4), (0.05, 0.25, 0.5, 0.8), (0.15, 0.30, 0.40), (0.05, 0.2, 0.5)))
    out = Path(__file__).resolve().parents[3] / "docs/promising_directions/ijcai27/T06_TINY_GRID.jsonl"
    with Pool(9) as p, out.open("w") as f:
        for i, r in enumerate(p.imap_unordered(one, grid)):
            f.write(json.dumps(r) + "\n"); f.flush()
    print("done", len(grid))
