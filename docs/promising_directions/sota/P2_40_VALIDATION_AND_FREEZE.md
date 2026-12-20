# P2-40 validation of VE5b and freeze (before the fresh final block)

## Validation (worlds 101000-101499, 500 per cell; VE3t, VE4 (=VE3b) and VE5b via n38_run.py; rows runs/n40b_val.jsonl, runs/n40b_val_ve4.jsonl)
| cell | VE3 cost | VE4 cost | VE5b cost | VE5b - VE3 [95% CI] | VE5b - VE4 [95% CI] | labels VE3/VE4/VE5b | det promoted VE3/VE4/VE5b |
|---|---|---|---|---|---|---|---|
| center (onset 1000, adv 0.2) | 272.7 | 275.6 | 276.3 | +3.60 [+2.71,+4.50] | +0.77 [-0.09,+1.62] | 117/151/181 | 0.08/0.18/0.19 |
| onset=500 | 298.8 | 298.2 | 293.0 | -5.82 [-7.77,-3.88] | -5.27 [-7.38,-3.15] | 133/162/176 | 0.14/0.28/0.34 |
| adv=0.4 | 282.4 | 276.0 | 260.4 | -22.02 [-24.66,-19.39] | -15.59 [-18.01,-13.16] | 121/140/162 | 0.48/0.73/0.78 |
| stable | 217.3 | 217.7 | 220.3 | +2.99 [+2.71,+3.26] | +2.62 [+2.34,+2.89] | 98/102/128 | n/a |
| no_benefit | 236.5 | 236.5 | 236.5 | 0.00 | 0.00 | 119/119/119 | n/a |
False rollbacks 0 in every cell for all three; budget violations 0 (max labels 200).
Reading: VE5b dominates at strong early reversals (adv=0.4: -22.0 vs VE3, -15.6 vs VE4; detection 0.78) and in the early-onset cell, costs +3 to +4 in the stable and weak-reversal center cells (it buys about 30 more labels when nothing is wrong), and is identical when there is no benefit (no promotion). The earlier VE5 (ramp from R>1) is superseded by VE5b under Addendum 1 of the preregistration; the Addendum 2 gate (cost <= VE4 at adv=0.4; stable labels <= 130; no false rollback) is met.

## Freeze (2026-12-19)
VE5b is frozen with: floor 0.05, p1_ref 0.30, ramp start R0=3, full ramp at R=30, horizon gate 150, reserve 80, VE3 promotion and e-process rollback (alpha 0.05, gamma 0.97, n0 10). VE3 and VE4 code and constants unchanged. No retuning after this line.
Disclosure: one probe invocation of the reference-arm runner on final seeds 112000-112001 (cell center, 14 rows) was executed to check the command format; its output was deleted unread, and those two worlds are re-run in the final block.
Final-block plan (run once): worlds 112000-112499, cells center, onset=500, adv=0.4, regime=stable, regime=no_benefit; arms VE5b (n38_run.py, runs/n40b_final.jsonl) and the references VE3, VE3b (VE4), fr80_q05, P7s_native, P3b_ungated, P7s_stop, discern_literal (n5_run.py, runs/n40b_final_ref.jsonl). Primary readout: mean cost over the three reversal cells (center, onset=500, adv=0.4) of VE5b minus each reference with a 95% paired interval; secondary: stable-world labels, detection, false rollbacks (descriptive targets, not gates). Report whatever it shows.
