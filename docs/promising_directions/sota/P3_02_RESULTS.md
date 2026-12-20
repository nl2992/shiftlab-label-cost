# P3-02 results: the delay-valid class-wise certificate (prereg P3_02_PREREGISTRATION.md; dev worlds 140000-140099)

The class-wise certificate (one wealth process per residue class mod D = 24, rollback at D/alpha = 480) detects nothing: detection of promoted strong reversals falls from 0.77 (VE5b) to 0.00 (VE5b_CW), and mean net cost at adv 0.4 rises from 260.1 to 296.3.

| world | arm | cost | labels | detection (promoted) | unnecessary rollbacks |
|---|---|---|---|---|---|
| adv 0.4 | VE5b | 260.1 | 164.1 | 0.77 | 0.000 |
| adv 0.4 | VE5b_CW | 296.3 | 185.0 | 0.00 | 0.000 |
| adv 0.2 | VE5b | 276.9 | 179.7 | 0.08 | 0.000 |
| adv 0.2 | VE5b_CW | 278.7 | 181.7 | 0.00 | 0.000 |
| stable | VE5b | 222.1 | 128.0 | n/a | 0.000 |
| stable | VE5b_CW | 222.1 | 128.0 | n/a | 0.000 |

Reason: a class sees about 1/24 of the queried labels, and reaching wealth 480 needs at least 16 negative labels in one class (each factor is at most 1.5), against roughly 4 labels per class from a budget of about 100 to 200. The Bonferroni split over D classes is the price of validity under a null that allows arbitrary dependence among the D outcomes pending at issue time.

Reading (fixed in advance): the power loss exceeds the preregistered tolerance (0.05 detection, 3 cost units), so the manuscript states the validity guarantee for the deployed single-product certificate under the full-past null and reports the class-wise detector as the price of the weaker null. The 20,000-world null block was not run for VE5b_CW: a detector that never rolls back has trivially no false rollbacks, and the variant is not proposed as the algorithm.

Code-reading finding (relevant to the guarantee): the deployed certificate ingests released labels in event order through a queue (certificate_stops.py `_flush`), and each bet is a function of earlier ingested labels only. Its bets are therefore measurable with respect to the full past, so Theorem 1 applies to it under the full-past null, including under variable (reordering) delays, because the queue restores event order before ingestion.
