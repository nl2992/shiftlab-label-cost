"""Theorem 1' (delayed feedback): a weak-null counterexample for the single issue-order product, and level-alpha validity of the
Bonferroni-over-residue-classes detector. Outcomes within a block of D consecutive events share one fair sign Z (so the null holds
given released information, which only covers earlier blocks, but fails given the full past)."""
import numpy as np

ALPHA, D, BLOCKS, REPS, LAM = 0.05, 8, 60, 20000, 0.5


def crossing_rates(seed=0):
    rng = np.random.default_rng(seed)
    z = rng.choice([-1.0, 1.0], size=(REPS, BLOCKS))
    d = np.repeat(z, D, axis=1)                                   # (REPS, T) outcomes, T = BLOCKS * D
    f = 1.0 - LAM * d                                              # per-event factor, every event queried, bet LAM
    single = np.cumprod(f, axis=1).max(axis=1) >= 1 / ALPHA        # one product over all events
    cls = f.reshape(REPS, BLOCKS, D)                               # class r = position within block = t mod D
    wealth = np.cumprod(cls, axis=1)                               # (REPS, BLOCKS, D): per-class wealth over time
    bonf = (wealth.max(axis=(1, 2)) >= D / ALPHA)                  # any class crosses D / alpha
    return single.mean(), bonf.mean()


def test_single_product_is_invalid_and_class_detector_is_valid():
    single, bonf = crossing_rates()
    assert single > 0.3, single                                    # the issue-order product crosses 1/alpha far above alpha
    se = np.sqrt(ALPHA * (1 - ALPHA) / REPS)
    assert bonf <= ALPHA + 4 * se, bonf                            # per-class wealth + Bonferroni stays at or below alpha
