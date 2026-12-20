"""N5 exogenous synthetic reversal generator (protocols/N5_SYNTHETIC_REVERSAL_PREREG.md).

The loss matrix depends ONLY on (params, world_seed): never on any policy, label purchase or deployment, so every policy
faces the identical world. Returns (T, 2) 0/1 losses [incumbent, challenger]; agreement = equal losses (both 0, so the
stream is built exactly as for the real streams via run_vs_sota.build_stream).
"""
from __future__ import annotations

from dataclasses import dataclass, replace

import numpy as np


@dataclass(frozen=True)
class World:
    T: int = 2000
    rho: float = 0.25          # disagreement rate
    a_good: float = 0.40       # challenger advantage before onset (win prob 0.5 + a_good/2)
    adv: float = 0.20          # incumbent conditional advantage during reversal (challenger win prob 0.5 - adv/2)
    onset: int = 1000
    duration: int | None = None  # None = persistent
    kind: str = "step"         # step | gradual | recurring | stable | no_benefit
    ramp: int = 300            # gradual: events to reach full reversal
    window: int = 100          # recurring: reversal window length
    gap: int = 300             # recurring: recovery gap


def win_prob(w: World) -> np.ndarray:
    """Per-event probability that the challenger wins a disagreement."""
    t = np.arange(w.T)
    good, bad = 0.5 + w.a_good / 2, 0.5 - w.adv / 2
    if w.kind == "stable":
        return np.full(w.T, good)
    if w.kind == "no_benefit":
        return np.full(w.T, 0.45)
    p = np.full(w.T, good)
    if w.kind == "step":
        end = w.T if w.duration is None else w.onset + w.duration
        p[(t >= w.onset) & (t < end)] = bad
    elif w.kind == "gradual":
        frac = np.clip((t - w.onset) / w.ramp, 0.0, 1.0)
        p = np.where(t >= w.onset, good + frac * (bad - good), good)
    elif w.kind == "recurring":
        phase = (t - w.onset) % (w.window + w.gap)
        p[(t >= w.onset) & (phase < w.window)] = bad
    else:
        raise ValueError(w.kind)
    return p


def reversal_mask(w: World) -> np.ndarray:
    """Events in which the challenger is truly worse (ground truth for detection metrics)."""
    return win_prob(w) < 0.5


def generate(w: World, world_seed: int) -> np.ndarray:
    rng = np.random.default_rng(np.random.SeedSequence([int(world_seed), 0xA5]))
    dis = rng.random(w.T) < w.rho
    chall = rng.random(w.T) < win_prob(w)
    l = np.zeros((w.T, 2), dtype=int)
    l[dis & chall, 0] = 1     # incumbent wrong, challenger right
    l[dis & ~chall, 1] = 1    # challenger wrong, incumbent right
    return l


def core_cells() -> dict[str, World]:
    """The 17 registered cells: center plus one-factor sweeps (prereg section 'Registered core design')."""
    c = World()
    cells = {"center": c}
    for v in (500, 1500):
        cells[f"onset={v}"] = replace(c, onset=v)
    for v in (100, 300):
        cells[f"duration={v}"] = replace(c, duration=v)
    for v in (0.10, 0.50):
        cells[f"rho={v}"] = replace(c, rho=v)
    for v in (0.10, 0.40):
        cells[f"adv={v}"] = replace(c, adv=v)
    return cells  # budget, delay, price, switch-cost sweeps are run-time parameters, added by the harness
