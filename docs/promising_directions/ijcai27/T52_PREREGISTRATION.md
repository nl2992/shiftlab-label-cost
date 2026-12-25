# T52 preregistration (V2 item 5.5): label efficiency against the information-theoretic lower bound, written before the run

Question: how many labels does VE5b buy before it rolls back, relative to the Wald lower bound on labels for any level-alpha detector with the same power?
Worlds: bench_core immediate process, pi = 1 (reversal worlds) and a stable twin (process stable), q0 = 0.3, T = 2000, rho 0.25, budget 400 (so the budget never binds), delay 24 events, c_q 0.10, c_s 5, alpha 0.05.
Reversal strength p1 in {0.05, 0.10, 0.15, 0.25, 0.35, 0.40} (q1 = 1 - p1). 500 reversal worlds and 500 stable worlds per p1, seeds 1000000 + 1000 k + i (reversal) and 1100000 + 1000 k + i (stable).
Arms: VE5b, FixedRate (certified, constant query rate), NativeDECuSum (h = 6, the Part C value; uncertified, shown for reference).
Quantities: measured power P (rollback after onset in reversal worlds), measured false-rollback frequency a (stable twin), mean labels purchased in reversal worlds that roll back, and the bound
N* = kl(P, alpha) / KL(Bern(q1) || Bern(q0)) (Theorem 4; level alpha, not the realised a, since the bound is for any level-alpha detector), and the registered-power bound at P = 0.8.
Efficiency = mean labels purchased in rolled-back reversal worlds / N*. Labels purchased include those still in flight at the rollback (at most about delay x query rate), so the ratio is conservative for VE5b by that amount; the in-flight bound is reported.
Reported as measured, with a bootstrap interval over worlds for the label mean. No pass threshold. Where P < alpha the bound is vacuous and the cell is marked so.
