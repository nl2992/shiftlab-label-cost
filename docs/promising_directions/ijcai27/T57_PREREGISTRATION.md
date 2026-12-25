# T57 preregistration (V2 item 6.2 / 2.4): VE5b component ablations, written before the run

Worlds (bench_core, immediate process, T 2000, rho 0.25, q0 0.3, delay 24, budget 200, c_q 0.05, c_s 5, alpha 0.05), four worlds:
strong-common (pi 0.5, p1 0.15), strong-rare (pi 0.1, p1 0.15), weak-common (pi 0.5, p1 0.35), weak-rare (pi 0.1, p1 0.35). 800 worlds each, seeds 1700000 + 1000 k + i, paired across arms.
Arms: VE5b (full), the twelve ablations of bench_core (no_floor, no_sr, no_ramp_full, fixed_bet, no_discount, prior_strong, reserve_0, reserve_100, hmin_0, hmin_400, floor_0.02, floor_0.10), Stop and the label-free oracle bound are analytic.
Reported per world: paired saving versus Stop with a bootstrap interval, difference in saving relative to full VE5b with a paired bootstrap interval, false-rollback in stable worlds (the stable twin of each world, 300 worlds per cell, seeds 1800000 + ...), detection frequency.
No component is declared necessary or unnecessary on a threshold; the table is read as it falls. No constant of VE5b is changed.

Amendment before the run: worlds with pi < 1 contain stable worlds, so false rollback is read from the non-reversed worlds of the same run (about 40 to 540 per cell) and the separate stable twin is dropped. Worlds per cell raised to 800 to give the rare cells at least 700 non-reversed and about 80 reversed worlds.
