# P2-42 validation of the regime map (worlds 101000-101199, 200 per kind per configuration; 20 configurations x 2 kinds x 200 worlds x 7 policies = 56 000 runs)

Same 20 configurations and 7 policies as the dev map (P2_42_RESULTS.md); tables: P2_42_RESULTS_tables_val.md; figure: P2_42_map_val.png; preferred-policy arrays: runs/p2_42_tab.json (dev) and runs/p2_42_tab_val.json (validation).

## Agreement with the dev map
128 of 144 sweep cells (89%) have the same preferred policy. The 16 mismatches:
- 7 are at reversal probability pi = 50% (plus pi = 25% at adv=0.6) where VE4 and DISCERN-literal are within about one standard error (dev ties marked '~'; break-even against DISCERN-literal 0.50 in both maps): adv=0.4, adv=0.6, T=2000, B=200, delay=24, price=0.1 flip to DISCERN-literal on the larger sample, i.e. the break-even is slightly above 50% at the central configuration.
- 3 are at pi = 100% in cells with strong reversals and ample budget (adv=0.6, B=400, B=800): ungated P3b becomes the preferred policy, i.e. when a reversal is certain, strong and the budget is large, buying every label is cheapest (it was already close in dev).
- 6 are weak or edge cells: T=250 (stop-at-verdict vs DISCERN-literal; too few events to matter), T=1000 at pi=100% (stop-at-verdict in dev, VE4 in validation), B=50 (DISCERN-literal vs native/stop; budget too small for any monitoring), price=0.5 at pi=75%.

## Validation map in one paragraph
Break-even against DISCERN-literal: VE4 0.50, VE3 0.57, P7s native 0.85, ungated 0.75 (dev: 0.50 / 0.59 / 0.86 / 0.79). Against the front reserve VE3/VE4 are cheaper from pi of about 0.02-0.04; against stop-at-verdict they are always cheaper; ungated is cheaper than stop-at-verdict from pi of about 0.43 and than the front reserve from 0.83. The monitoring-pays region (VE3 or VE4 preferred) covers 37 of 144 cells, concentrated at pi >= 50-75%, strong reversals (adv >= 0.4), T = 2000, B = 200-800, delay <= 100, price <= 0.25.

## Honest status
The dev map's qualitative structure is confirmed on independent worlds (89% identical cells; the disagreements are at ties and boundaries). The map is one-factor-at-a-time on synthetic binary-regime worlds with a single onset at T/2; interactions beyond the central configuration are not covered; the preferred policy in a region depends on the cost metric (net cost at a fixed price).
Raw rows: runs/n42_dev.jsonl.gz, runs/n42_val.jsonl.gz.
