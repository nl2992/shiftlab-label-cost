# F5: naming and aggregation consistency (2026-12-15)

Independent re-derivation (`scripts/promising_directions/f5_consistency_check.py`, not importing the figure/table generator) of every aggregate macro in `paper/b3_plus/tables/numbers_all.tex` from the raw per-episode records `results/b3_plus/all_streams/results.json`. Test: `tests/promising_directions/test_f5_consistency.py`. Output: `F5_CONSISTENCY_CHECK.json`.

## Result: all 19 macros reproduce exactly (0 mismatches)
This includes the three the claim register had deferred: **NBeatNever = 19**, NIncBeatNever = 19, **NLowPower = 2** (the streams with fewer than 5 episodes: `spam`, K = 1; `air_quality_co`, K = 2). The per-stream intervals (10,000 paired episode-bootstrap resamples in the paper, 20,000 here with a different seed) agree in sign: 17 of the 18 streams with K >= 5 have an interval entirely below zero (P7s cheaper than Ungated), none entirely above, 1 includes zero. So "cheaper on 19 of 20" is a point-estimate count, and 17 of 18 testable streams support it with an interval, which the text should say.

## Naming map (paper name = code key)
| Paper | Code | Meaning |
|---|---|---|
| Never | `P0` | frozen incumbent, never switches |
| Ungated | `P3b` | certified switching, shared pacer, no acquisition gate |
| OneShot | `P6` | fixed-sample paired batch test (the paper never says "P6") |
| Ours | `P7s` | settled-decision acquisition (this spec: `METHOD_SPEC.md`) |
| CostAware | `P4ref` | economic promotion gate |
Rule for F6: use the paper names throughout the prose and tables; mention the code keys once, in an appendix mapping.

## Aggregation conventions (verified against the code)
- Seeds are averaged within an episode, episodes within a stream, and streams get **equal weight** in every cross-stream mean, median and the cost-saving percentage. Statement at `main.tex` line 360 matches the code.
- "Mean 37% fewer labels" is the equal-stream-weight mean. Label saving pooled over episodes is **34.1%** (labels summed, episodes as the unit); cost saving is **1.43%** stream-weighted against **1.05%** episode-pooled. The earlier claim-register figure of 31.4% was a different pooled definition (mean of per-episode ratios); the paper must name which definition it uses and not mix them.
- "Cost saved" per stream is relative to Ungated's net cost, so the 1.43% is a percentage of cost, while the "0.22" maximum dearer difference is in cost units (about 0.09%): the text must keep units on every number.
- The interval column in Table 5 excludes the two low-power streams (dashes); the headline counts include them.

## Remaining inconsistency to fix in F6 (not a numerical error)
The paper's comparison set is Never, Ungated and OneShot. The pre-registered C6 comparison shows the strongest published comparator is DISCERN as printed (`sota/C6_ANALYSIS.md`), which the paper does not include, so the headline "versus the state of the art" language must be changed or the DISCERN result added.
