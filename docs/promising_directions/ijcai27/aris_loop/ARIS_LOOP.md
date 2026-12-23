# ARIS loop for the IJCAI 2027 paper (opened 2026-12-23)

Goal: iterate reviewer (Opus) -> todos -> experiments and fixes -> checks until the Opus reviewer scores the paper at least 8/10 with no CRITICAL item, or the stop rules below fire. The user said to continue until it is deemed 8/10; the reviewer's score is the proxy, and the final judgement stays with the user.

## Models (user instruction 2026-12-23, corrected: Opus 5.5 on the reviewer only)
Only the reviewer runs on Opus 5.5 (model opus, claude-opus-5-5), a fresh read-only agent each round. The round work (preregistration, experiments, text edits, checks, commits) is done by the orchestrating session on its own model. If Opus is rate-limited, wait for the reset; never substitute another reviewer.

## Each round
1. Reviewer: Agent with model opus, read-only, zero-context on prior rounds except this rubric. Reads paper/main.pdf sources (paper/main.tex, tables) and nothing else except result files it needs to verify claims. Returns: score 1-10 (IJCAI main-track rubric: soundness, significance, novelty, clarity, evidence), CRITICAL/MAJOR/MINOR list with line numbers, and a ranked list of at most 6 todos each tagged TEXT or EXPERIMENT. Save verbatim to aris_loop/ROUND_n_REVIEW.md.
2. Triage by me: accept only todos that are about evidence or correctness; reject any that would require presenting a negative result as a contribution (standing user rule), weakening a registered result, or tuning on final data. Record accepted and rejected with reasons in aris_loop/ROUND_n_ACTIONS.md.
3. Experiments (orchestrating session): preregister in docs/promising_directions/ijcai27/T27_*_PREREGISTRATION.md (fixed reading rules) and commit before running; fresh seeds only from 160000-169999 (verify unused with git grep first); never change a frozen constant; native h stays 8; run, analyse, report as the fixed reading says.
4. Text fixes with every number traced to a result file.
5. Checks: full pytest, paper build (0 undefined, 0 overfull, content within 7 pages plus 2 reference pages), checksum regeneration, claim spot-check of every number touched.
6. Commit with trailer Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>; push only to research/label-cost-8of10-ijcai, never force.

## Stop rules
- Opus score >= 8 and no CRITICAL: stop and report.
- 5 rounds done, or two consecutive rounds whose score does not rise: stop and report.
- Opus usage limit: reschedule after the reset time stated in the error; do not substitute a weaker reviewer without telling the user.
- Never submit or publish anything; do not ask the user questions in-band; blocked items go to the report.

## Standing constraints
Narrative: positive methods paper, no negative result as a contribution; VE5b is an illustration. Seeds already used: 140000-141999 dev/validation, 145000-145499 final, 146000+ null, 147000-147499 T10, 148000-148499 DP, 149000-150499 T23, 150500-152000 T26. Raw data outside the repo. Do not edit b1_certified_switching.py, historical results or decisive_result. Open items needing the user (AI policy, DISCERN citation, human proof review, ORCIDs, reciprocal reviewer, checklist) are not loop work.

## Round log
Round 1 (2026-12-23): Opus 5.5 reviewer score 4/10, no CRITICAL, 7 MAJOR. Done: T27 A (bound loose by 1.8-3.4x, median 2.3), B (certificate price vs native h=8: 43.8/49.5/19.0), C (break-even robust: equal-family pi* 0.279 vs prevalence 0.162, 11/11 folds), D (class-wise power 0.76/0.66/0.25/0.02/0.00 at D=1,2,4,8,24); text fixes (scope of novelty with Joulani 2013, notation, repo paths removed, DISCERN-literal and human-check sentences removed, abstract lists late/long-horizon result, natural streams carry no level guarantee). Deferred: certificate-constrained DP with wealth state. Tests 364 passed, 32 skipped; paper 8 PDF pages (content ends p7).

Round 2 (2026-12-23): Opus 5.5 reviewer score 5/10, 2 CRITICAL (natural-drift break-even confounded by different promotion; Figure 4 shared-axis bug), 7 MAJOR. Done: T28 matched-promotion rerun of 379 episodes (promotion identical in 26,500 paired runs; VE5b reproduced exactly): break-even 0.278 matched (family interval 0.05-0.94) vs 0.204 end to end, equal-family 0.349, 11/11 folds below; Figure 4 axes fixed; abstract rewritten with class-wise zero power at D>=8; file paths replaced by supplement references; delay-exact DP claim reworded to the completed count; Delta comparison uses reversal duration (0.21 at 700 events). Rejected: demoting Theorem 2(a) and the ceiling (user decision). Deferred: onset-aware necessary condition, completing the 216-configuration grid, certificate-constrained DP.

Round 3 (2026-12-23): Opus 5.5 reviewer score 5/10 (no rise from round 2), no CRITICAL, 5 MAJOR. Done: promotion-direction error fixed; stable-episode rollback rates, leave-one-family-out range (0.19-0.79) and concentration (two Insects episodes = 86% of saving) reported; fig_natural right panel matched; three related-work citations; abstract and caption fixes. Rejected: promotion-conditional reversal redefinition. Deferred: certified DP-band acquisition, rollback-level sweep, audit-price condition, symbol renames. Rounds without a score rise so far: 1.

Round 4 (2026-12-23): Opus 5.5 reviewer score 5/10 (second round without a rise), no CRITICAL, 7 MAJOR. Text fixes applied (Figure 6 consistency, span 850 not 700, overclaim qualifiers, unexplained-cause wording). STOP: two rounds without a score increase (scores 4, 5, 5, 5). Remaining reviewer to-dos are in ROUND_4_ACTIONS.md for the authors.

Post-loop (2026-12-23, user: "Run it"): T29 audit-regime DP (preregistered before the run, seeds 161000+, 500 worlds per cell). At Delta 0.27, c_q 0.05, B 200, delay 24, H 700/850 the delay-24 optimum saves 1.3 / 3.0 over Stop at pi 0.063 (z 0.8 / 1.4, below 2), exceeds 2 SE only from pi about 0.10 where it equals label-free rollback; VE5b costs 6.7-6.9 more at 0.063. Preregistered reading: the detectability-and-efficiency sentence deleted; replaced by these numbers. Reviewer to-do 1 done; others still open.

Post-loop, user "Run them" (2026-12-23): T30 (preregistered before running). A: paired family bootstrap, break-even exceeds prevalence in 96% of resamples (5th percentile +0.011), directional claim stays. B: VE5b rerun on 15 window-stable ForestCoverType/Electricity episodes: 257 rollbacks, none inside events 1000-1999, median post-rollback challenger loss share 0.373; preregistered reading drops the word unnecessary for them; they are also not shown correct. C: measured span mean 727 / median 776 events (about 730), threshold 0.211 at pi 0.063 vs Delta 0.27, bound cleared; the earlier 700 was close, 850 was the remaining span. Figure 5 redrawn with audit-price boundary and a line over the 11-family interval. Not done: compressing Sections 4-9 by 25% and enlarging Figures 1, 3, 4 (competes for the 7-page budget; needs the authors' prose decisions).

Round 5 (2026-12-23, user: "Run round 5"): Opus 5.5 reviewer score 5/10 (scores 4, 5, 5, 5, 5), 1 CRITICAL (T29 sentence misdescribed the experiment) fixed in text; other items in ROUND_5_ACTIONS.md. Loop ends: 5 rounds run.

Post-loop, user "Run it" (2026-12-23): T31 constrained released-label DP at the audit horizon (preregistered before the run; H 185 disagreements = 730 events at measured rho 0.253, Delta 0.27, measured stable q0 0.268, seeds 162000+). The frequency-constrained optimum (the constraint was slack: mu 0, forward false-rollback frequency <= 0.003) beats Stop by more than 2 SE only at pi 0.25 (+1.4; -0.2 at 0.063); VE5b costs 0.5-0.7 more at every pi. Section 9 sentence replaced; supersedes T29 for the audit comparison. Constraint is the paper's frequency version of level alpha, not the anytime e-process.
