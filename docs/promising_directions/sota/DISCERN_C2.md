# C2: DISCERN comparator (source re-read 2026-12-15, arXiv:2609.17560 v2, revised 9 Dec 2026)

Status: **adapted, not native** (U2 open: no author code fetched or run). Built from the printed construction only.

## What the paper's algorithm is (Algorithm 1, Section 4)
Per event: score both models, set `A_t = 1{f != g}`; update a CS on the disagreement rate (Tier 0: `B * rho_upper < eps` issues SAFE with zero labels); on a disagreement **request the label** and set `Z_t = D_t`, otherwise `Z_t = 0`; update a CS on `Delta`; SAFE if upper < eps, REGRESSION if lower > 0.
Labels **every** disagreement by default (pre-registered open-weight runs use `pi = 1/2`, floor `1/4`; a learned judge only routes). It has no label budget, no switch cost and no delay. It is a verdict protocol, not an economic policy.

## Fidelity finding (changes earlier results)
The earlier `discern_style` comparator replaced the printed acquisition with this repository's shared paced acquisition (propensity below 1, Horvitz-Thompson weights, increment range `1/p_min = 20`). That is **not** the published protocol, and it loses a factor of about 20 in CS width. The earlier "we beat DISCERN-style by 113 cost units" is therefore a result against a handicapped reading and **must not be cited as a comparison with DISCERN**.
New: `DiscernLiteralStop` (`competitors/certificate_stops.py`) labels every disagreement until the budget is spent, with unit weights and `c = 1`. Only the hard 200-label cap is ours. It is registered as the DISCERN comparator (`baseline_registry.py`); `discern_style` stays as a diagnostic.

## Preliminary comparison (NOT a result: 4 streams, first 6 episodes, 10 seeds, T=2000, B=200, cq .05, cs 5)
| stream | gated deployment | discern_style (paced) | P7s | discern_literal |
|---|---|---|---|---|
| rialto | 94.4 (34 labels) | 210.6 | 98.3 (55) | **90.9 (34)** |
| openml_ldpa | 601.0 | 698.2 | **483.6 (139)** | 486.5 (71) |
| bike_hour | 407.5 | 503.0 | 286.6 (88) | **265.5 (53)** |
| metro | 315.8 | 421.2 | 144.6 (60) | **125.3 (26)** |

If this holds in the full C6 run, **P7s does not beat the literal DISCERN protocol**: literal DISCERN is cheaper on three of four streams and about tied on the fourth, using about half the labels. The mechanism would be that the budget (200) is seldom binding for a stop-when-settled rule, so pacing adds weight variance without buying anything. This weakens the novelty claim for the "stop buying once settled" component (DISCERN is the precedent) and is a negative result to carry into the paper unless C6 reverses it.

## Caveats
Small K and seed counts; episodes used here overlap the development set; DISCERN's semantics with `eps = 0` and a switch cost are our adaptation (it never defines a switch cost); Tier 0 is off. Variants to run in C6 under one pre-specified rule: `eps = 0`, Tier 0 off (primary); Tier 0 on and `eps > 0` as secondaries, fixed before data.
