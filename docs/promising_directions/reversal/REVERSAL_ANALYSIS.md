# Reversal economics: analysis and decision (Workstream B)

Evidence base: protocol `REVERSAL_PROTOCOL.md` (frozen, two amendments written before results), development split `REVERSAL_ANALYSIS_DEV.md`, confirmation split `REVERSAL_CONFIRMATION.md` (run once, code unchanged),
end-to-end secondary `REVERSAL_E2E_CONFIRM.md`. Primary numbers: `REVERSAL_RESULTS.json`. Provenance: `REVERSAL_PROVENANCE.json`. Reversals are semi-synthetic, built from real paired-loss streams; five streams are five clusters.

## Question
After a promotion, is it worth keeping a label stream open to catch a later reversal, and does the settled-decision rule (P7s) do it well?

## Results that stand (replicated on confirmation)
1. **Detection.** No arm reaches 80% detection at the moderate cell (swap 0.8, onset 50%). Best: P3b 44% (`bike_hour`), 42% (`openml_ldpa`), 41% (`rialto`); headline P7s 37%, 37%, 7%.
2. **P7s detects less than P3b on all five streams** (pooled −0.11 detection), and **more than a constant 0.05 floor on all five** (pooled +0.16). The constant floor detects at most 4%. The state-dependent pacer, not the floor, carries rollback detection.
3. **Where monitoring pays.** Finite break-even reversal probability `pi*` exists for strong, early reversals (4 of 5 streams: full swap, onset 20%), for a full swap at 50% in 2 to 3 of 5, for the moderate swap at 50% in 1 to 2 of 5, and essentially never for late onsets or weak swaps. `air_Dingling` never. The net-value sign agrees across splits in 41 of 45 cells.
4. **Cost shape (end-to-end).** Against P3b, headline P7s saves 4.5 cost units when nothing reverses (5 of 5 streams), is about even for a moderate reversal, and costs 5 to 12 units more under strong reversals at 50% or 20% onset. Stop-at-verdict is cheapest with no reversal and most expensive under strong early reversals. Global alpha spending is dominated by the per-segment headline in every reversal scenario.

## Results that did not replicate (reported as ranges)
`pi*` for P7s moved by a factor of 2 to 5 between splits (e.g. `bike_hour` 0.01 to 0.04, `rialto` 0.03 to 0.17, `elec_MT_002` 0.49 to 0.59 under a full swap at 20%), and several strong-early net-value intervals include zero. No single break-even figure is supportable.

## Conditional tree (protocol Section 9)
- *Monitoring pays across several regimes, frontier central, P7s principal*: **not met.** Regimes are narrow and the quantitative frontier is unstable.
- *Pays only above a risk threshold; conditional recommendation, no universal savings claim*: **adopted.** Stop at the verdict if reversals are unlikely, late or mild; monitor (P3b-style pacing, or P7s if label cost is the binding constraint) if a strong reversal early after promotion has probability above roughly 5 to 50% (stream-dependent; ranges in the tables). The paper must state the economics as a risk trade-off: P7s saves about 5 to 7 cost units (3 to 5%) with no or late reversal, and gives up 5 to 12 units under a strong early reversal; no region makes it dominate both alternatives.
- *Dominated by fixed 0.05 or P3b at comparable cost*: **not dominated.** P3b detects more but costs 2.2 to 8 units more with no reversal (premium 1/3 to 1/7 of P3b's for P7s); fixed 0.05 costs less but detects almost nothing. P7s remains a defensible Pareto point, but the method claim changes: P7s is a cost-saving variant whose price is weaker rollback power, not a method that "keeps monitoring alive".
- *Too slow or expensive, go to E once*: **E0 decision: SKIP E.** Even paced P3b with the full budget reaches 41 to 65% at the moderate cell, so the limit is test power under a 200-label budget rather than the floor schedule; an adaptive floor would be designed on five clusters and two to three usable episodes per stream on `air_Dingling` and `elec_MT_002`, with a high overfitting risk and a small credible upside. Reopen only if the user wants a monitoring-centred paper.

## Claims the paper may and may not make
May: the risk-trade-off statement above; the ordering of detection (P3b > P7s > floor); the qualitative region; that the guarantee (Ville per segment, A1 for global control) holds and the P7s modification does not alter Type-I control.
May not: a single break-even probability; that P7s "keeps rollback possible" without the detection numbers; any statement about real (non-synthetic) reversal frequency; wall-clock delay conversions.

## Open items
Delay-override sensitivity (24/50/100) not run; reversal frequency in real deployments unknown (can only be bracketed by the `pi*` range); `air_Dingling` and `elec_MT_002` have few usable episodes.
