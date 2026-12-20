# P3-02 delay-valid class-wise certificate (preregistered before any run)

Question: what does the delay-valid rollback certificate (one wealth process per residue class mod D, bets from labels released before issue, rollback at D/alpha) cost in power and net cost relative to the deployed single product, inside VE5b?
Arms: VE5b (frozen constants) and VE5b_CW (same acquisition, class-wise certificate; code competitors/ve5_cw.py). Same policy RNG stream, so runs are paired.
Development block (worlds 140000-140099): step worlds with adv 0.4 and adv 0.2 (T 2000, B 200, delay 24, price 0.10, switch 5, onset 1000), and stable worlds. Metrics: net cost, labels, detection of promoted reversals, unnecessary rollbacks.
Null block (stable worlds 146000-165999, 20,000 worlds, VE5b_CW only): false rollbacks and budget violations; exact (Clopper-Pearson) 95% upper bound.
Weak-null validity of the certificate itself is covered by tests/promising_directions/test_delay_validity.py (single product 64%, class-wise 0.4% crossing in the shared-sign block world).
Reading rule, fixed now: if VE5b_CW's detection at adv 0.4 is within 0.05 of VE5b's and its cost within 3 units, the manuscript can state the validity guarantee for the algorithm it analyses; if the loss is larger, the manuscript states validity for the deployed single-product certificate under the full-past null (Theorem on delayed feedback, part (a)) and reports the class-wise power loss as the price of the weaker null. No tuning of either arm follows from this block.
