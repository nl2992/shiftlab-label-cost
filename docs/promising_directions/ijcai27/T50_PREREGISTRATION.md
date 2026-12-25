# T50 preregistration (V2 items 4.1, 4.2, 4.4), written before the run

No new simulation: the analysis reuses the stored T28 runs (VE5b and Stop-matched, same promotion, 379 episodes, 11 families) and the stored paired loss trajectories.

## Influence and robustness (4.4)
Specifications: reversal definition in {loose, main, strict} (T11 definitions on events 1000-1999); weighting in {episode, equal-family}; prices from stored labels and rollbacks
(cost + (c_q - 0.05) labels + (c_s - 5) rollbacks) at c_q in {0.025, 0.05, 0.10} and c_s in {2.5, 5, 10}; family exclusion in {none, each single family, each pair of families,
Electricity and ForestCoverType together}. For each specification: matched pi* = e/(g+e), prevalence, and pi* minus prevalence (undefined when g <= 0 or no reversal/stable episode remains; counted as undefined, not as agreement).
Reported: number of defined specifications, share with pi* above prevalence, and the range and quartiles of pi* minus prevalence overall and by exclusion type. No threshold is set; the sentence in the paper is rewritten to the share and magnitude found.

## Kinds of underperformance (4.2)
From the paired trajectories on events 1000-1999: persistent = main reversal and the challenger still worse in the final 250 events (loss share on disagreements >= 0.55 with at least 20 disagreements and positive excess);
temporary = main reversal that is not persistent; fluctuation = not a main reversal but some 250-event window with loss share >= 0.60, at least 20 disagreements and excess >= 5; stable = none of these.
Per family and category: episode count, mean matched cost change (VE5b minus Stop-matched), and the share of promoted VE5b runs that rolled back. Also onset (T11 estimate) and duration for the persistent and temporary categories.

## Protocol audit (4.1)
A written comparison of the stored pipeline with the eight steps of the roadmap, in docs/V2_NATURAL_AUDIT_PROTOCOL.md, listing which steps are met, which are not, and the consequence for the claim.
