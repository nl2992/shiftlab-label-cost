# ARIS loop for the IJCAI 2027 paper (opened 2026-12-23)

Goal: iterate reviewer (Opus) -> todos -> experiments and fixes -> checks until the Opus reviewer scores the paper at least 8/10 with no CRITICAL item, or the stop rules below fire. The user said to continue until it is deemed 8/10; the reviewer's score is the proxy, and the final judgement stays with the user.

## Models (user instruction 2026-12-23: run ARIS on Opus 5.5)
Every agent the loop spawns uses model opus (claude-opus-5-5): the reviewer (fresh agent each round, read-only) and the round worker (a separate agent that implements the accepted todos: preregistration, experiments, text edits). The orchestrating session only verifies: it re-reads diffs, reruns tests, builds and checksums, spot-checks numbers, commits and pushes. If Opus is rate-limited, wait for the reset; never substitute another model.

## Each round
1. Reviewer: Agent with model opus, read-only, zero-context on prior rounds except this rubric. Reads paper/main.pdf sources (paper/main.tex, tables) and nothing else except result files it needs to verify claims. Returns: score 1-10 (IJCAI main-track rubric: soundness, significance, novelty, clarity, evidence), CRITICAL/MAJOR/MINOR list with line numbers, and a ranked list of at most 6 todos each tagged TEXT or EXPERIMENT. Save verbatim to aris_loop/ROUND_n_REVIEW.md.
2. Triage by me: accept only todos that are about evidence or correctness; reject any that would require presenting a negative result as a contribution (standing user rule), weakening a registered result, or tuning on final data. Record accepted and rejected with reasons in aris_loop/ROUND_n_ACTIONS.md.
3. Worker (Opus): implements accepted todos. Experiments: preregister in docs/promising_directions/ijcai27/T27_*_PREREGISTRATION.md (fixed reading rules) and commit before running; fresh seeds only from 160000-169999 (verify unused with git grep first); never change a frozen constant; native h stays 8; run, analyse, report as the fixed reading says.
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
(none yet)
