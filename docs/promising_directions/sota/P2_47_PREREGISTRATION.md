# P2-47 pre-registration: freeze and final fresh block (before any run)

Frozen: VE5b = VE5(floor 0.05, p1_ref 0.30, ramp start 3, full 30, horizon gate 150, reserve 80, VE3 promotion and e-process rollback alpha 0.05); VE3, VE4 (=VE3b) as in N8/N9; all harness code as committed at the time of this file. Nothing is changed after this line.
Fresh data never used before: synthetic worlds 113000-113499 (block 105000-105499 spent on N8, 112000-112499 on P2-40); real episodes seeds 7000-7099 (odd-indexed eligible episodes of the 20 streams).
Runs, each once, sequentially:
1. Synthetic 5-cell block (center, onset=500, adv=0.4, regime=stable, regime=no_benefit), worlds 113000-113499: VE5b via n38_run.py (runs/n47_final.jsonl); references VE3, VE3b, fr80_q05, P7s_native, P3b_ungated, P7s_stop, discern_literal via n5_run.py (runs/n47_final_ref.jsonl).
2. Unknown-distribution scenarios S0-S6 of P2-43 on worlds 113000-113299 via n43_run.py (runs/n47_scen.jsonl).
3. Real spliced and control streams, odd episodes, seeds 7000-7099, arms VE5b, VE3, VE3b, fr80_q05, P7s_native, P3b_ungated via n40_real_run.py (runs/n47_real.jsonl).
Claims tested are those of CLAIM_EVIDENCE_REGISTER.md A3-A6 and the boundaries B4, B6, B7: (i) mean3 of VE5b is below VE3, VE4 and the front reserve with a 95% paired interval excluding zero; (ii) adv=0.4 detection of VE5b exceeds VE4's; (iii) stable-world labels of VE5b at most 130, false rollbacks 0; (iv) the three P2-43 negatives (late, repeated, recovery) reproduce; (v) real spliced cost of VE5b below VE4, native and ungated, control false rollbacks below 0.05 per episode. These are descriptive targets; every result is reported whichever way it falls. No tuning, no reruns.
Submission audit: anonymisation grep of scripts, docs and tests for absolute paths, names and email, a reproducibility script listing the commands in order; historical result files are not edited.
