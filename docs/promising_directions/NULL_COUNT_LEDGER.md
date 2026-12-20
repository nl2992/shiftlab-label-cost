# Null-count ledger (P3-04): what each 'zero of N' counts

Exact two-sided 95% Clopper-Pearson upper bound for 0 events in N trials is 1 - 0.025^(1/N) (one-sided 95%: 1 - 0.05^(1/N)).

| experiment | policy | N counts | N | result | upper bound (two-sided 95%) |
|---|---|---|---|---|---|
| N15 (sota/N15_NULL_RESULTS.md) | VE3 only | worlds, per regime (no_benefit: challenger no better; stable) | 5,000 + 5,000 | 0 false promotions (no_benefit); 0 worlds with a false rollback (stable) | 0.00074 |
| P2-47 final, stable cell (P2_47_FINAL.md) | each of 8 arms | stable worlds per arm | 500 | 0 false rollbacks | 0.00735 |
| P2-47 final, 'budget violations' (P2_47_FINAL.md claim iii) | all 8 arms | runs (5 cells x 8 arms x 500 worlds) | 20,000 runs | 0 budget violations | 0.00018 |
| N48 (sota/N48_NULL_VALIDITY.md) | VE5b, VE4, VE3 (each) | stable worlds per arm, seeds 120000-139999 | 20,000 | 0 false rollbacks; 0 budget violations in 60,000 runs | 0.00018 |

Counts that are rates, not zeros:
- Real control streams (unspliced episodes of 19 datasets; P2_40_REAL.md, P2_47_FINAL.md, P2_45_RESULTS.md): VE5b 0.012 to 0.015 rollbacks per control episode (VE4 0.003, VE3 0.001). Rate per episode, with episodes clustered in datasets.
- D3 and D2 natural-drift episodes: VE5b makes 0.084 (USP) and 0.003 (Insects) rollbacks before event 1000 of an eligible episode (VE3: 0.000 and 0.000). These are early rollbacks, not established false rollbacks: the null (challenger not worse) is unknown on natural streams, and a rollback inside the first 1000 events can be correct. Established false-rollback counts exist only on synthetic stable worlds (rows above).

Reconciliation notes:
- The '20,000 rows' of P2-47 claim (iii) counts runs across five cells and eight arms, not 20,000 worlds; the VE5b stable-world false-rollback evidence in that block is 500 worlds (upper bound 0.0074), and the 20,000-world evidence is the separate N48 experiment (upper bound 0.00018).
- The '0 in 5,000' of PAPER_DRAFT_IJCAI.md and P2_47_FINAL.md refers to VE3 in N15 (5,000 worlds per regime), not to VE5b.
- VE5b's rollback certificate is the e-process; the Shiryaev-Roberts statistic only sets the query rate, which Theorem 1 allows to be any predictable rule. N48_NULL_VALIDITY.md (which said the rollback rule is a Shiryaev-Roberts ramp) is corrected accordingly.

