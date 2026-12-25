# V2 positioning (Phase 1)

## 1.1 Central question and three pillars
Central question: when is continued statistical monitoring worth paying for after a model has been promoted, and how should a limited label budget be spent when it is?

1. Validity. Can post-promotion monitoring keep a formal false-rollback guarantee under adaptive label acquisition and delayed feedback? (Theorems 1, 2)
2. Feasibility. Under what conditions can any level-alpha monitor have positive net value? (Theorem 3 ceiling, Theorem 4 label bound, Proposition 5 necessary condition, Proposition 6 constructive lower bound.) A valid monitor and a profitable monitor are different objects; the feasibility region is a computable condition that says when to monitor, and the paper reports its position relative to measured prevalence.
3. Planning. Given that monitoring can pay, how should labels be allocated? (Dynamic program benchmark, VE5b as a practical heuristic.)

## 1.2 Theorem, assumption and contribution map
| Result | Role | Main assumptions | Relaxed by |
|---|---|---|---|
| Theorem 1 | validity foundation | full-past conditional null; predictable acquisition; bets in [0,1/2] | none |
| Theorem 2(a) | validity under constant delay; counterexample for null given only released information | full-past null; delay constant; labels released in issue order | variable delay (open, item 5.1) |
| Theorem 2(b) | class-wise certificate for the weaker null | E[d_t given I_t] >= 0 | power falls with D (item 5.3) |
| Theorem 3 | detection ceiling of the bounded-bet certificate | bets <= lambda_max | Proposition 6 uses larger bets with a mixture |
| Theorem 4 | information-theoretic label lower bound | iid queried outcomes at the null boundary | i.i.d. restriction (item 5.5) |
| Proposition 5 | economic necessary condition | common non-label law; reversal from promotion or geometric onset | delayed and onset variants in supplement |
| Proposition 6 | certified model-free policy saves at least the stated amount | reversal from promotion; independence; q1>1/2 | geometric onset (not onset-robust) |
| DP | planning benchmark | stylised stationary world, zero delay (delayed variant approximate) | item 6.1 |
| VE5b | practical heuristic | none for validity beyond Theorems 1, 2(a) | ablations (item 2.4) |

## 1.3 Claim audit of the abstract and introduction (state at commit 74e0723)
Each claim with its evidence file.
| Claim | Evidence | Status |
|---|---|---|
| level alpha for predictable acquisition under delay, full-past null | Theorems 1, 2(a); tests | proved |
| class-wise variant useful only to D about 2 | T27 class-wise power 0.76/0.66/0.25/0.02/0.00 | supported, one setting |
| necessary condition bounds any level-alpha monitor | Proposition 5 | proved under stated assumptions |
| within 1.03 to 1.74 of a delayed model-knowing policy | paper Section 5, source file to be pinned in item 7.5 | supported, reversal from promotion only |
| Proposition 6 within 1.2 to 1.4 in strong frequent cells | T47 | proved; informative in 2 of 9 cells |
| VE5b captures 0.47 to 0.78 of the DP gain where frequent and moderate or strong | T26, T06/T07 (source file to be pinned in item 7.5) | supported in four cells; interval wide at pi=0.05 |
| 6.3 percent of 379 episodes reversed; break-even 0.28 | T28 and audit files (to be pinned in item 7.5) | rests on window-defined underperformance, not promotion-matched (item 4.2) |
| ordering rests on two serially dependent datasets | paper Section 9 (source to be pinned in item 7.5) | stated |

Open claim risks found: the audit's reversal is window-defined rather than conditional on a certified promotion; the break-even uses the matched arm only; DP delayed solution is exact on a 12-step horizon only. These are addressed by items 4.2, 6.1.

## 1.4 Primary empirical claims the revised paper must establish
Each is stated with a pass criterion that is fixed before the experiment.
- E1 (matched risk). At matched false-rollback rates 0.01, 0.025, 0.05, 0.10 on independent calibration seeds, report cost, power, delay and labels of the certified policy against uncertified detectors; the claim is a measured price of validity with intervals, not a ranking.
- E2 (feasibility map). Across a space-filling design, the Proposition 5 boundary classifies cells: no level-alpha arm saves where the bound is non-positive (zero violations required), and the fraction of bound-positive cells where VE5b saves is reported.
- E3 (delay and dependence). With marginal strength and prevalence fixed, report how detection, labels and saving change with delay and with lag-1 dependence.
- E4 (ablation and gap). Each VE5b design choice is removed in strong and weak worlds; the gain captured relative to the DP is reported for eight regimes.
- E5 (promotion-matched audit). On episodes where the actual promotion rule fires, the reversal rate, onset, duration and net cost against the same promotion with no monitoring, with family-level resampling and leave-family-out results.
