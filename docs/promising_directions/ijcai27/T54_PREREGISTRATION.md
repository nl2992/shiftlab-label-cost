# T54 preregistration (V2 item 5.3): the budget the class-wise certificate needs, written before the run

Setting: reversal from the promotion (process immediate, pi = 1) and a stable twin, q0 = 0.3, p1 = 0.15 (q1 = 0.85), T = 10000 events, rho 0.25 (2500 disagreement steps), c_q 0.10, c_s 5, alpha 0.05.
Arms (class-wise certificate of Theorem 2(b), one wealth per residue class, threshold D/alpha): VE5cw (bet cap 0.5, the frozen construction) and VE5cw-lam0.9 (bet cap 0.9, same validity argument, predictable bets in [0, 0.9]); reference VE5b (product certificate, full-past null only).
Grid: delay D in {1, 2, 4, 8, 16, 24} events, budget B in {120, 400, 1000, 2500}. 300 reversal worlds per cell (seeds 1200000 + 1000 k + i) and 300 stable worlds for the cells with D in {8, 24} and B 400 (seeds 1300000 + 1000 k + i).
Prediction written now (not tuned): the class-wise certificate needs about log(D/alpha) / G labels per class, with G the expected log-growth per label at the bet used (0.24 per label at cap 0.5 and q1 = 0.85, 0.27 at the unconstrained optimum 0.7),
so its minimal budget is about B*(D) = D log(D/alpha) / G; the budget at which detection first exceeds 0.5 should be of that order. B* = 12, 57, 30 x ... is computed in the report.
Reported: detection probability with Wilson interval, mean labels used, median detection delay, and false-rollback frequency in the stable twin cells. The comparison of B* with the observed 0.5-crossing budget is reported whichever way it falls.
