# T22 abstract claim trace (2026-12-22)

| Abstract claim | Source |
|---|---|
| (moved to Section 4 on 2026-12-22; abstract no longer quotes it) 13.6% false rollback, shared-sign blocks, single product (D=24, 202/1485) | T04_DELAY_NULLS.md, T04_DEPLOYED_NULLS.json |
| class-wise certificate restores level at a cost in power (0.00 vs 0.77 detection) | sota/P3_02_RESULTS.md (class-wise certificate, dev worlds: detection 0.77 to 0.00, cost 260.1 to 296.3 at adv 0.4) |
| thresholds 0.11 to 0.34 at pi=0.05 (H=3000..300) | T01_BREAKEVEN.md/.json (q0=0.5, any monitor) |
| up to 77 units over best label-free policy | T07_DP_PAIRED.json, T07_DP_RESULTS.md (T06: 73.9 on its own sample) |
| VE5b share 0.47-0.78 (cells pi 0.25/0.5, p1 0.15/0.30) | table in paper from T07_ARMS + T07_DP_PAIRED (make_t18_assets.py) |
| (removed from abstract 2026-12-22; kept in Section 7) loses to label-free for mild reversals | T07_DP_RESULTS.md (p1=0.4 rows) |
| VE5b vs Stop -23% and -10% (S03, S04). Gate and native-detector results are no longer in the abstract (Section 8, 'Price of the level guarantee') | T10_RESULTS.md (C1, C3, C2 sections) |
| 6.3% of 379 episodes, [2.1%, 17.0%] | confirmation/T11_PREVALENCE.md |
| break-even 0.20 (abstract); the pooled +5.7 per episode, interval 1.1 to 24.6 is no longer in the abstract | `t22_pooled_diff.py` (T13 loaders): pooled mean VE5b minus Stop +5.67 per episode, family bootstrap [+1.05, +24.58]; equal-family mean +10.24 |

Definitions held constant across abstract, tables, figures and conclusion: Stop = stop-at-verdict on the same promotion; DISCERN-literal reported separately; reversal in Sec. 9 = window-defined underperformance; "level-alpha arms" = arms sharing the common certificate; oracle = onset-informed certified monitor. Page count: body and appendix end on page 6, references on page 7 (limit 7 + 2).
Full pytest before this task: 363 passed, 32 skipped; T20 checksum test added.
