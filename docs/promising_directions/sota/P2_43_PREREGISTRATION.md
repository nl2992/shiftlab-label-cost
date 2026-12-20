# P2-43 pre-registration: robustness to unknown reversal distributions (before any run)

Question: do the frozen policies (VE5b, VE3, VE4) keep their ranking when the reversal's onset, shape and strength are unknown, with NO per-distribution retuning? All constants frozen as in P2-40; nothing is tuned in this task.
Scenarios (T=2000, B=200, delay 24, price 0.10, switch 5, rho 0.25, a_good 0.40). In every reversal scenario the strength adv is drawn per world uniformly from {0.2, 0.3, 0.4, 0.5, 0.6} (seeded by the world seed), so strength is unknown to every policy:
- S1 uniform onset: step reversal, onset uniform on [200, 1600].
- S2 early onset: step, onset uniform on [200, 600].
- S3 late onset: step, onset uniform on [1400, 1700].
- S4 repeated: recurring reversal, window 100, gap 300, first onset uniform on [300, 700].
- S5 gradual: ramp 300 events, onset uniform on [200, 1400].
- S6 recovery: step reversal of duration 300 (the challenger recovers), onset uniform on [300, 1200].
- S0 stable control: challenger better throughout (used for mixtures).
Misspecified reversal probability: for each scenario and each assumed-versus-true reversal probability pi in {0.1, 0.25, 0.5, 0.75, 0.9}, the mixture cost pi*C_scenario + (1-pi)*C_S0 is reported (exact by linearity; no extra runs); the preferred policy is read off as in P2-42.
Policies: VE5b, VE3, VE4 (=VE3b), front reserve fr80_q05, P7s_native, P3b_ungated, P7s_stop, DISCERN-literal.
Blocks: dev worlds 100000-100099 (100 per scenario) then validation worlds 101000-101299 (300 per scenario); the same code and constants, so validation is a replication, not a tuning step. No final block is used (P2-47 reserves seeds 113000-113499 synthetic and real 7000+).
Outputs: per scenario net cost, labels, detection (promoted-conditional), false rollbacks for each policy; paired difference VE5b minus each other policy with 95% interval; mixture/preferred-policy tables; a ranking-stability statement (rank of VE5b per scenario, dev vs validation). Descriptive criterion: VE5b is within 1 paired SE of or better than the best of {VE3, VE4, front reserve} in every scenario at pi >= 0.5, and the stable-world cost is unchanged from P2-40.
Report whatever it shows; a scenario where VE5b loses is a finding, not a failure to be tuned away.
