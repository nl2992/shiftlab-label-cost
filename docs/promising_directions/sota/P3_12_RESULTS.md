# P3-12 baselines, development run (seeds 140000-140099, 100 worlds per cell and arm)

Preregistered in P3_12_PREREGISTRATION.md; code `competitors/qcd_baselines.py`, runner `n51_baselines_dev.py`, runs `runs/n51_baselines_dev.jsonl.gz`. No false rollbacks in any arm and cell.

| arm | strong cost / labels / detection | weak cost / labels | stable cost / labels |
|---|---|---|---|
| O_onset (oracle) | 236.0 / 135.4 / 0.78 | 274.0 / 179.8 | 217.4 / 80.8 |
| VE5b | 260.1 / 164.1 / 0.65 | 276.9 / 179.7 | 222.1 / 128.0 |
| VE4 | 276.6 / 141.5 / 0.62 | 275.3 / 154.1 | 219.8 / 104.6 |
| DECuSum | 279.6 / 176.9 / 0.45 | 279.1 / 186.3 | 225.6 / 162.8 |
| VE6 | 283.4 / 109.1 / 0.19 | 270.8 / 106.6 | 219.4 / 101.1 |
| DISCERNmon | 287.7 / 99.0 / 0.00 | 270.4 / 99.0 | 219.2 / 99.0 |
| Windowed | 288.7 / 180.6 / 0.31 | 279.1 / 186.8 | 228.0 / 187.1 |
| Periodic | 291.6 / 183.2 / 0.32 | 279.1 / 187.0 | 228.0 / 187.1 |

Reading. At the strong reversal VE5b is the cheapest non-oracle arm and VE4 is next on detection at fewer labels (141.5 vs 164.1). The data-efficient CUSUM adaptation detects 0.45 at 176.9 labels, below VE4 and VE5b on both axes. Budget-matched periodic monitoring and windowed detection spend 180+ labels for 0.31-0.32 detection. DISCERNmon never detects at the floor rate of 0.05 over this horizon, and is cheapest on weak and stable worlds, where nothing is gained by monitoring. The oracle with known onset reaches 236.0, 24 below VE5b, which bounds what better acquisition timing can buy at this cell. These are development numbers, not claims; P3-13 compares the frontier on validation seeds.
