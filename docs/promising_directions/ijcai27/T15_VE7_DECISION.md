# T15 VE7 decision: not built

Condition from the roadmap: build VE7 only if T07 and T08 show an exploitable VE5b inefficiency reachable without onset knowledge.

Evidence:
- T07 (paired, same worlds): VE5b captures 0.44 to 0.78 of the attainable gain where reversals are frequent or strong, with three of those intervals touching a rule boundary, so a gap exists. The same optimum is a zero-delay optimum that knows the prior prevalence and ignores the certificate, so the 22% to 56% unclaimed share is an upper bound on what any delayed, certified policy can add. At mild reversal (p1 = 0.4) the optimum gains 6 to 17 units but every certified arm loses 2 to 11 against label-free; detection is 0.01 to 0.17 there, and the gap lies in certifying a weak signal, not in where labels are placed.
- T08: the optimum waits 21 to 51 steps, then buys at every step while the belief is in a band and the budget lasts. VE5b buys 30% to several times more labels than the optimum in every cell, and the optimum's label timing depends on a belief that needs the onset hazard.
- T10 (frozen, untouched seeds): the comparator gate was missed 0 of 3; VE6, the decision-value variant, again lost to VE5b in the early and middle strong-reversal scenarios (S03 285.5 against 247.6; S04 284.3 against 258.8) and tied it within 3 cost units in the late one (S05 251.2 against 254.1, where neither beats stop-at-verdict).
- The only arm that beat VE5b in T10 is the native DE-CuSum detector, which is not alpha-valid (false-rollback share 0.04 to 0.14 on the final block).

Decision: VE7 is not built. A belief-threshold acquisition policy would need a hazard and strength model that the data do not supply, the paired DP shows the remaining gain is at best moderate and confined to a regime the certificate cannot reach, and the roadmap forbids tuning after the gate miss. The T08 two-threshold structure is reported as a benchmark, not turned into a method.
