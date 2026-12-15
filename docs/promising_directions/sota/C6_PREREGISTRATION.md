# C6 pre-registration: P7s against published comparators (written before the run)

Registered 2026-12-15, before any 20-dataset comparison result was read. Preliminary 4-stream numbers in `DISCERN_C2.md` were seen and motivated the DISCERN-literal arm; they are not part of this analysis.

**Setting.** 20 retained datasets, 307 episodes, T=2000, B=200, c_q=0.05, c_s=5, alpha=0.05, p_min=0.05, eps=0, Tier 0 off, 100 paired seeds, label mode "zeros" (replays the cached losses exactly), native delays. Code: `sota/run_p7s_comparisons.py` on a clean commit.
**Policies.** gated_deployment, discern_literal, discern_style (diagnostic), SMCS+retain-incumbent, model_picker_adapter, model_selector_adapter, online_llm_picker, xu_acquisition_only, P7s_settled, plus the never-switch control (not a competitor).
**Statistic.** Per-episode mean over seeds of `cost(P7s) - cost(comparator)` (negative = P7s cheaper). Dataset value = mean over episodes; aggregate = equal weight over datasets; interval = family -> dataset -> episode bootstrap (`common_evaluator.cluster_bootstrap`, 4000 resamples, source families as defined there; elec_* and air_* collapse to one family each, so there are 7 clusters).
**Primary comparisons (two, no multiplicity correction needed beyond the pair; each tested at 0.025 two-sided equivalent, i.e. report 95% intervals and call a win only if the upper bound is below zero for BOTH):** P7s vs gated_deployment; P7s vs discern_literal. Strongest applicable comparator = the one with lower aggregate mean cost.
**Secondary:** every other comparator, Holm-adjusted across them; plus label use and switches.
**Gate.** Met only if P7s beats the strongest primary comparator with an aggregate interval below zero on at least 5 distinct datasets spanning at least 3 families (datasets where its own interval is below zero), and later holds on fresh data (D). Anything else is reported as not met.
**Splits.** All episodes are used; the dev (even) and confirm (odd) halves are also reported separately. No arm was tuned on these episodes; none will be.
**What would change the paper.** If P7s is not cheaper than the strongest primary comparator, the paper's method claim is narrowed to the economics of reversal and certificate maintenance, with the comparison reported as is.
