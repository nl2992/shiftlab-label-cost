# N5/N6 pre-registration: exogenous synthetic reversal benchmark (Experiments 2A, 2B)

Committed BEFORE the generator or any run exists. Extends IJCAI_PROTOCOL.md sections 2-6. Synthetic, so no real-data claim is made from it.

## Generator (exogenous: identical for every policy, fixed by (world seed) only)
Per event t in 1..T=2000: disagreement indicator D_t ~ Bernoulli(rho), independent. On a disagreement the challenger is better w.p. p_t (loss difference d_t = +1 challenger better, -1 incumbent better), else agreement (both losses equal). Pre-onset p_t = p_good = 0.5 + a_good/2 with a_good = 0.40 (challenger clearly better, so promotion is plausible). In a reversal window [onset, onset+duration) p_t = 0.5 - adv/2 (incumbent better by conditional advantage adv); persistent = to horizon. Gradual deterioration: p_t falls linearly from p_good to 0.5 - adv/2 over 300 events from onset. Recurring: reversal windows of 100 events with 300-event recovery gaps from onset, repeating. Stable challenger: no reversal. No beneficial promotion: p_good = 0.5 - 0.05 throughout (challenger never really better). Labels and losses reveal d_t; the stream is replayed through the existing simulator interface with the real delay.

## Registered core design (center cell, then one-factor sweeps; NOT the full factorial)
Center: T=2000, onset 1000, duration persistent, rho 0.25, adv 0.20, B=200, delay 24, label price 0.10, switch cost 5, a_good 0.40.
Sweeps (one factor at a time, others at center): onset {500,1000,1500}; duration {100,300,persistent}; rho {0.10,0.25,0.50}; adv {0.10,0.20,0.40}; B {100,200,400}; delay {5,24,100}; price {0.05,0.10,0.25}; switch cost {1,5,20}. Total 1 + 8*2 = 17 cells. Seven regimes of 2B are named scenarios at the center cell.

## Policies (all from existing code, no new tuning)
Ungated (P3b), P7s native, P7s_stop, P7s_fix05, DISCERN-literal-with-rollback is NOT built (DISCERN stops at verdict; reported as stop-at-verdict reference), gated_periodic and front_reserve (N3 configurations, 6), plus the new method candidates when they exist (N7-N9, evaluated on separate seed blocks).

## Two evaluations
1. End-to-end: every policy decides its own promotion time; episodes with no promotion are scored as incumbent-only.
2. Controlled post-promotion: reference-arm P3b fixes the promotion time tau; every policy starts at tau with the same remaining budget R_tau = B - labels spent by P3b before tau (capped at 0.5B) and the same evidence state reset; isolates monitoring.

## Metrics (per cell, mean over paired world seeds)
net cost (loss + price*labels + switch*switches); labels bought; detection probability of each reversal window (rollback within the window or <=200 events after onset for persistent); time from onset to rollback (censored at T); excess loss after onset vs an oracle that rolls back at onset; unnecessary rollbacks (rollbacks in stable/no-reversal worlds or after recovery); remaining budget at onset; budget-exhausted-before-onset frequency; net cost relative to stop-at-verdict and to continuous monitoring (q=1 after promotion, hard cap).

## Seeds and power
World seeds: dev block 100000-100099, validation block 101000-101499, final 105000-105499 (offsets from IJCAI_PROTOCOL section 2). Pilot on dev block with 100 worlds at the center cell: compute SD of paired net-cost difference between the strongest two fixed-rate arms; set n_final = max(500, 2*(1.96+0.84)^2*SD^2/delta^2) with delta = 5% of mean net cost; if n_final > 2000 report with n=2000 and state power.

## Registered gates for this stage (from IJCAI_PROTOCOL section 4; not adjustable)
Stable regimes keep >=25% label saving vs Ungated; in sufficiently harmful detectable regimes (center cell and onset 500/1000 with adv >= 0.20, duration persistent) a monitoring policy has lower net cost than stop-at-verdict (paired CI excludes 0); detection within 5 pp of strongest matched comparator at matched label spend. Break-even reversal probability pi* = P(reversal) at which monitored net cost equals stopped net cost, reported per cell with a bootstrap interval; no single pi* is claimed if it varies >2x across validation/final.

## Decision rule (Phase 2 tree)
If monitoring beats stopping somewhere reproducibly: quantify pi*, proceed to Phase 3. Else diagnose in order: budget exhausted before onset (-> reserve, V1); labels collected too slowly (-> adaptive acquisition, V2); labels arrive but rollback fails (-> stale evidence / certificate design). If no credible regime benefits: abandon the superiority claim (Phase 6).

## Amendment 1 (2026-12-19, after the dev-block pilot, before any validation/final run)
Primary cells (500 worlds each): center, onset=500, adv=0.40, regime=stable, regime=no_benefit. All other cells: 100 worlds. gated_periodic dropped from validation/final blocks (promotes in 7% of pilot worlds). n_final = 500 from the power rule (sota/N5_PILOT.md). Gates, metrics and decision rule unchanged.
