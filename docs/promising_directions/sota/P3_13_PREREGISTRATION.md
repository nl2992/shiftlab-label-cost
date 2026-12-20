# P3-13 preregistration: matched frontier on validation seeds (written before the run)

Seeds 141000-141499 (500 worlds per cell and arm), one run, no re-run. Arms: VE4, VE5b, VE6 (frozen as in P3_10), DECuSum, Periodic, DISCERNmon, Windowed, O_onset (reference only). Cells (T=2000, B=200, delay 24, price 0.10, switch 5, a_good 0.40): onset 500 / 1000 / 1500 at adv 0.4; onset 1000 at adv 0.2; recovery (adv 0.4, onset 1000, duration 300); stable. Fixed promotion rule and inherited budget in every arm.

Metrics: net cost, labels, detection rate among promoted reversal worlds, false rollbacks per stable world. Paired differences by seed with 2000-draw bootstrap 95% intervals.

Frontier and gate (a development target, reported as measured). The comparator set is VE4, VE5b and DECuSum; "strongest" at a regime is the one with the lowest mean cost there. A new arm (VE6) earns a frontier claim in a regime if either (a) its detection is within 0.05 of the strongest comparator's and it uses at least 15% fewer labels, or (b) at labels within 10% of the strongest comparator's its detection is higher by at least 0.10; and its cost is not higher by more than the bootstrap half-width. The gate holds if the claim is earned in more than one regime. A miss is recorded and sends the paper to the theory-and-regime-map narrative (P3-19); VE6 is not retuned.
