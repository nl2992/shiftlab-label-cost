# T55 preregistration (V2 item 5.1): variable and out-of-order label delays, written before the run

Claim to test (Proposition 7, proof in docs/V2_THEORY_NOTES.md, written before this run).
(i) If labels are released in issue order (FIFO), with arbitrary delays that may depend on anything including the label, and each bet is a function of earlier-issued labels and issue-time information only, the rollback certificate has level alpha under the full-past null.
(ii) Without FIFO, with delays that depend on the label, the level fails; delays independent of the labels and the bets are outside (i) and are reported, not claimed.
Simulation (disagreement-step level, no events): H = 500 steps, query probability 0.3 on each step independently of the label, challenger loses a disagreement with probability q0 = 0.5 (the boundary of the null, label d = +1 with probability 0.5), 4000 worlds per regime, seeds 1400000 + i.
Certificate: e-process in release order, factor 1 - lambda d, lambda = clip(-m/(n + 10), 0, 0.5) with m the sum and n the count of labels released so far; rollback when W >= 1/alpha = 20.
Regimes: A constant delay 6 steps (FIFO by construction); B random delay uniform on 1..30 steps independent of the label, FIFO enforced (release_s = max(issue_s + delay_s, release_{s-1}) over queried labels); C outcome-dependent delay (1 step if d = -1, 40 steps if d = +1), FIFO enforced; D the same delays as C without FIFO; E random delay uniform on 1..30 independent of the label, no FIFO.
Report the frequency of any crossing with a Wilson interval. Expectation from (i): A, B, C at most 0.05; from (ii): D well above 0.05. E is exploratory and reported either way.
