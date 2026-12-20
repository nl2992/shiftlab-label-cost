# N48: VE5b false-rollback validity re-run (N15)

VE5b made 0 false rollbacks in 20,000 stable worlds (no reversal; seeds 120000-139999; T = 2000, B = 200, adv 0.4, delay 24, price 0.10, switch cost 5). The exact 95% upper bound on the per-world false-rollback rate is 0.00018 (Clopper-Pearson). VE4 and VE3 also made 0, and no arm exceeded its label budget (0 violations in 60,000 runs).

| arm | worlds | false rollbacks | upper bound (95%) | labels | promoted | mean cost |
|---|---|---|---|---|---|---|
| VE5b | 20,000 | 0 | 0.00018 | 126.3 | 0.858 | 219.6 |
| VE4 | 20,000 | 0 | 0.00018 | 101.7 | 0.858 | 217.2 |
| VE3 | 20,000 | 0 | 0.00018 | 97.1 | 0.858 | 216.7 |

VE5b spends 25 to 29 more labels than VE4 and VE3 in stable worlds and costs 2.4 to 2.9 more per world; promotion and switching are identical across the three arms.

Scope: the bound covers this stable-world configuration. VE5b's rollback certificate is the same adaptive-bet e-process as VE3's; the Shiryaev-Roberts statistic only sets the query rate, which Theorem 1 allows to be any predictable rule, so the certificate's level guarantee applies to VE5b under the full-past null. On real control streams VE5b raised 0.012 false rollbacks per episode (P2-47), above this synthetic rate. The bound is two-sided exact (Clopper-Pearson); see NULL_COUNT_LEDGER.md for what each null count in the project counts.

Run: scripts/promising_directions/sota/n48_null_validity.py; rows in sota/runs/n48_null_validity.jsonl.gz.
