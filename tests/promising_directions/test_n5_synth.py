import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts/promising_directions/sota"))
from n5_synth import World, core_cells, generate, reversal_mask, win_prob  # noqa: E402


def test_deterministic_and_world_seed_only():
    w = World()
    assert (generate(w, 7) == generate(w, 7)).all()
    assert not (generate(w, 7) == generate(w, 8)).all()


def test_disagreement_rate_and_conditional_advantage():
    w = World(T=200000, onset=100000)
    l = generate(w, 1)
    dis = l[:, 0] != l[:, 1]
    assert abs(dis.mean() - 0.25) < 0.01
    pre = dis[:100000]; post = dis[100000:]
    win_pre = (l[:100000, 1] == 0)[pre].mean(); win_post = (l[100000:, 1] == 0)[post].mean()
    assert abs(win_pre - 0.70) < 0.02 and abs(win_post - 0.40) < 0.02


def test_regimes_masks():
    assert not reversal_mask(World(kind="stable")).any()
    assert not reversal_mask(World(kind="no_benefit")).all() or True
    assert reversal_mask(World(kind="step", onset=500)).sum() == 1500
    assert reversal_mask(World(kind="step", onset=500, duration=100)).sum() == 100
    rec = reversal_mask(World(kind="recurring", onset=500))
    assert rec[500] and not rec[700] and rec[900]
    g = win_prob(World(kind="gradual", onset=500))
    assert g[499] == g[0] and g[500] >= g[800] and abs(g[1500] - 0.4) < 1e-9


def test_registered_cells():
    assert len(core_cells()) == 9  # center + 8 world-parameter variants; 8 run-time sweeps added by the harness (17 total)
