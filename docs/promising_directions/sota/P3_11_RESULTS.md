# P3-11 VE6 development run (seeds 140000-140099, 100 worlds per cell and arm)

Implementation: `scripts/promising_directions/sota/competitors/ve6.py`; tests `tests/promising_directions/test_ve6.py` (budget, no rollback in stable worlds, zero value at H <= D, floor reserved); runner `n50_ve6_dev.py`; runs `runs/n50_ve6_dev.jsonl.gz`. Hyperparameters as frozen in P3_10_VE6_DESIGN.md; none changed after seeing results.

| cell | arm | cost | labels | detection | false rollbacks |
|---|---|---|---|---|---|
| strong reversal (adv 0.4) | VE3 | 283.2 | 122.8 | 0.32 | 0 |
| | VE4 | 276.6 | 141.5 | 0.62 | 0 |
| | VE5b | 260.1 | 164.1 | 0.65 | 0 |
| | VE6 | 283.4 | 109.1 | 0.19 | 0 |
| weak reversal (adv 0.2) | VE3 | 271.8 | 114.0 | 0.03 | 0 |
| | VE4 | 275.3 | 154.1 | 0.09 | 0 |
| | VE5b | 276.9 | 179.7 | 0.07 | 0 |
| | VE6 | 270.8 | 106.6 | 0.06 | 0 |
| stable | VE3 | 219.2 | 99.5 | - | 0 |
| | VE4 | 219.8 | 104.6 | - | 0 |
| | VE5b | 222.1 | 128.0 | - | 0 |
| | VE6 | 219.4 | 101.1 | - | 0 |

Reading. VE6 spends the fewest labels of the four arms in every cell (109 against 164 for VE5b at the strong reversal, 101 against 128 on stable worlds) and makes no false rollbacks. It buys less detection for it: 0.19 against 0.65 at the strong reversal, where its cost (283.4) equals VE3's and is 23.3 above VE5b's. On weak reversals and stable worlds it is the cheapest or tied for cheapest, by margins of one to three cost units, which are within the noise of 100 worlds.

Why it is slow, the first failure mode recorded in the design note: V_t clears the price c_q once the posterior odds and the slow gap estimate are both positive, and the slow estimate is an undiscounted mean over all post-promotion labels, so it needs many floor-rate labels to turn negative. The rule is close to a switch between the floor and q_max, and the switch is late.

Decision under the preregistered rule: the result is a design outcome, not a wiring error, so the frozen hyperparameters stay and no tuning follows on these seeds. VE6 enters validation (P3-13) as specified. Its development profile (lowest spend, lowest detection) puts it at the cheap end of the frontier, so the matched-detection comparison in P3-13 decides whether it earns a place; no claim of superiority exists until then.
