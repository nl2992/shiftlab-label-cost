# T16 prior-art matrix

Sources: `sota/FINAL_PRIOR_ART_AUDIT.md` (2026-12-15; 14 arXiv ids opened) and a 2026-12-22 check in which every paper below had its arXiv abstract page opened. DISCERN's reference stays BLOCKED on the user (arXiv:2609.17560 is the id used in `COMPARATOR_STATUS.md`; no citation is added to the paper until the user supplies it). A line says what the work covers and which of our ingredients it lacks (hard label budget, delayed labels, price per label and per switch, repeated promotion with rollback).

| Area | Work (verified) | Covers | Lacks relative to this paper |
|---|---|---|---|
| Sequential verdict on a challenger | DISCERN (arXiv:2609.17560; citation BLOCKED) | stop when the verdict is settled; label allocation | monitoring after the verdict, rollback, delay, switch cost |
| Anytime-valid model updates | SOLD arXiv:2611.29416; PROMOTE arXiv:2611.03384; Evidence-Gated Research arXiv:2610.01751 | e-process promotion with allocation across decisions; labelling design (SOLD) | label price with delay, hard cap per episode, rollback economics |
| Quickest change detection with observation control | Banerjee and Veeravalli, arXiv:1105.1361 (two-threshold on-off control); arXiv:1211.3729 (minimax variant); Geng, Bayraktar and Lai (sampling-right constraints); Hou, Bidkhori and Banerjee, arXiv:2412.20207 (robust, sampling control); Lubenia and Banerjee, arXiv:2509.14186 (experiment design) | detection delay against observation cost, thresholds on the posterior | delayed observations (none of the abstracts covers them), hard budget, loss-based deployment cost, switch cost, finite-sample level guarantee against the stable world |
| E-process change detection | Shin, Ramdas and Rinaldo, arXiv:2203.03532 (e-detectors); Ramdas et al. 2023 (game-theoretic statistics) | non-asymptotic run-length bounds; test supermartingales | acquisition under a budget, delay, cost; our rollback certificate is a Ville-type e-process, a standard tool |
| Monitoring deployed-model risk | Zhang, Cai, Yu and Simeone, arXiv:2602.02229 (prediction-powered risk monitoring) | anytime-valid lower bounds on running risk from few true labels; harmful-shift alarms | which labels to buy, delay, rollback decision, switch cost |
| Costly observations in sequential decisions | Krishnamurthy, arXiv:1208.3291 (when to look at a noisy Markov chain with costly measurements) | optimal sampling interval from the posterior; false-alarm, delay and measurement costs | label budget cap, delay, comparator-vs-incumbent losses |
| Budgeted evaluation and model selection | Model Picker (Karimi et al.), Online LLM Picker arXiv:2610.01592; Sawade et al. 2012; importance-weighted active learning | which examples to label; best model under budget | no switching or rollback; for two models and binary labels the rules collapse to disagreement-gated sampling (COMPARATOR_STATUS.md) |
| Optimal stopping and controlled sensing | Wald 1945; Shiryaev 1963; Roberts 1966 | sequential probability ratio and Bayesian change detection | the finite-horizon belief DP with budget, delay and switch cost in T06 is ours, with standard dynamic-programming technique |

## Standard results used here (not claimed as novel)
Ville's inequality and test supermartingales (rollback certificate, class-wise Bonferroni); Wald's identity and the data-processing inequality for the label-spend term of Proposition 5'; the union bound across the residue classes; binomial domination for the detection ceiling; backward induction for the DP.

## What is distinctive (provisional, after T01 to T13)
The economic accounting for repeated promotion and rollback under a hard label budget with delay (Proposition 5' and its label-free benchmark); the weak-versus-strong-null distinction for delayed feedback (T04) with the class-wise improvement and the negative result for block-level certificates (T05); the DP benchmark and its two-threshold structure in the stylised world (T06 to T08); the prevalence and break-even audit on natural drift (T11 to T13). The acquisition heuristic VE5b is not claimed as state of the art (T10 gate missed).

## Open
The DISCERN citation; SOLD, PROMOTE and EGR were read in full on 2026-12-15, the others in this table are abstract-level checks. Delayed-observation quickest change detection beyond the abstracts above was not searched exhaustively; the paper should say "to our knowledge".
