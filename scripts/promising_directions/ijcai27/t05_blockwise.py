"""T05 (P3-16B): block-level certificate under the weak null E[d_t | I_t] >= 0 with constant delay D.

Construction. Split events into batches of b consecutive events. Batch j has sum S_j = sum of queried d_t in the batch. A chain is
the set of batches j = r (mod K), K = ceil((D-1)/b) + 1, so that the previous batch of a chain was fully released before the next
one starts. Wealth per chain: W^r = prod (1 - lam S_j), lam <= 1/b so every factor >= 0.
Validity (proof in T05_BLOCKWISE.md): E[S_j | I_{jb}] >= 0 by the tower property, lam is I_{jb}-measurable, the chain filtration is
sampled at batch starts, so each W^r is a nonnegative supermartingale; rolling back when max_r W^r >= K/alpha has level alpha.
b = 1 is the class-wise rule of Theorem 1'(b); b = D gives K = 2.
"""
import math
import numpy as np


def run(b, D, p_neg, rho_q, T, reps, lam_scale, alpha=0.05, seed=0, shared_block=False):
    rng = np.random.default_rng(seed)
    K = math.ceil((D - 1) / b) + 1
    nb = T // b
    if shared_block:   # weak null: one fair sign per block of D events, labels all queried (rho_q = 1)
        z = np.repeat(np.where(rng.random((reps, T // D + 2)) < 0.5, -1.0, 1.0), D, axis=1)[:, :T]
        d = z * (rng.random((reps, T)) < rho_q)
    else:
        q = rng.random((reps, T)) < rho_q
        neg = rng.random((reps, T)) < p_neg
        d = np.where(q, np.where(neg, -1.0, 1.0), 0.0)
    S = d[:, : nb * b].reshape(reps, nb, b).sum(axis=2)
    lam = lam_scale / b
    logf = np.log(np.maximum(1 - lam * S, 1e-300))
    thr = math.log(K / alpha)
    hit = np.zeros(reps, bool)
    for r in range(K):
        w = np.cumsum(logf[:, r::K], axis=1)
        hit |= (w >= thr).any(axis=1)
    return float(hit.mean()), K


if __name__ == "__main__":
    D, T, reps = 24, 500, 4000
    print("power at p_neg, rho_q = 0.25; null = shared-sign blocks, rho_q 1")
    for b in (1, 2, 4, 8, 24):
        row = []
        for lam_scale in (0.5, 0.9):
            pw = [run(b, D, pn, 0.25, T, reps, lam_scale)[0] for pn in (0.7, 0.9, 1.0)]
            nul = run(b, D, 0.5, 1.0, 480, reps, lam_scale, shared_block=True)[0]
            row.append((lam_scale, [round(x, 3) for x in pw], round(nul, 4)))
        print(b, run(b, D, .7, .25, T, 10, 0.5)[1], row)
