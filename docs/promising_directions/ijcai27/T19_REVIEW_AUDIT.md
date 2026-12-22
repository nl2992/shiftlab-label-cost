# T19 reviewer audit (2026-12-22)

Sources: mechanical scan (em-dash, banned vocabulary, citation tilde, fonts) and a Codex read-only audit of `paper/main.tex` against the result files. The Codex note on a "separate Codex with ChatGPT review" is unverified and not used.

## Mechanical scan (whole paper, not sampled)
- Em-dashes: none. Banned vocabulary: "reveals" (setting, literal use) and "superiority" (in "no superiority claim") only; both kept.
- Every `\cite` has a tilde or thin space. Type 3 fonts: `figs/dp_policy_map.pdf` embedded Type 3 (IJCAI forbids); regenerated with TrueType, PDF now has none.

## Codex findings and disposition
| # | Severity | Finding | Disposition |
|---|---|---|---|
| 1 | MAJOR | Abstract "12-14%" mixes two generators | Fixed: 13.6% shared-sign blocks, single-product certificate; Markov row relabelled stress test |
| 2 | MAJOR | Ceiling "vacuous in 40 of 48" contradicts JSON (6 equal 1, 40 at least 0.99) | Verified in T03_CEILING.json; fixed in paper and in T03_CEILING.md |
| 3 | MINOR | 0.26 at H=1000, power 0.8 | Fixed to 0.255 with a=0.05 |
| 4 | MAJOR | "Collapses to label-free" overstated | Fixed: "approaches", differences quoted (0.090 vs 0.091; 0.076 vs 0.082) |
| 5 | MAJOR | q0=0.5 constraint range lacks cell scope | Fixed: pi>=0.25, five cells with a feasible solution, over label-free |
| 6 | MINOR | Table intervals differ from T07 in the second decimal | Rebutted: the table draws its own bootstrap (seed 0); differences are at most 0.01 and no reading changes |
| 7 | MINOR | Mild-reversal detection mixes oracle | Fixed: VE5b 0.15 and 0.17 at pi 0.25 and 0.5 |
| 8 | MAJOR | Native "cheaper than VE5b" direction | Fixed: registered denominator stated |
| 9 | MAJOR | Algorithm 1 "query 80 labels at the start" misdescribes the reserve | Fixed: reserve of 80 protected for monitoring. Not fixed: release processing on agreement events and the SR cap 1e6 are not yet in the algorithm box (OPEN, T22 check) |
| 10 | MINOR | T=10000 and S11 budget exceptions; C4 scenario list | Fixed in text |
| 11 | CRITICAL | Proposition needs a conditional model for labels and future losses | Partly fixed: conditional assumptions stated in the proposition and numerical-zero-crossing wording; formal conditional model (history, N<=B stopping time, Wald under adaptive sampling) written into the proposition and proof on 2026-12-22; still wants the second human math review |
| 12 | MAJOR | Maximiser does not identify a monitor; grid is not a certificate | Fixed by wording; tightening E1N >= P not added (OPEN) |
| 13 | MAJOR | Delay theorem filtration/independence | Partly fixed (coin independent of full issue history); filtration proof written (issue-order filtration for (a), nested I_t per class for (b)) 2026-12-22; still wants human review |
| 14 | MAJOR | Persistent-sign row is not a weak-null counterexample | Fixed: relabelled stress test; block construction remains the counterexample |
| 15 | MAJOR | Ceiling needs the burst assumption inside the theorem and running-maximum argument | Partly fixed: live segment added; burst bound moved into the theorem statement 2026-12-22 (running-maximum argument was already the W_{tau+h} bound) |
| 16 | MINOR | Wald power condition dropped | Fixed |
| 17 | MAJOR | DP accuracy and structure scope | Fixed: grid approximation, three cells, 144/216, pi=1 immediate onset |
| 18 | MAJOR | T11 event is window-defined, not post-promotion reversal | Fixed: wording; the family-bootstrap interval on the pooled cost difference is OPEN |
| 19 | MAJOR | Matched-risk native comparison missing | Not run: post hoc and would not change the registered 0/3 outcome; stated in Limitations |
| 20 | MAJOR | Stop vs DISCERN-literal; oracle naming | Fixed in Related Work, table caption wording; B5 pure rollback oracle not shown (OPEN) |
| 21 | MINOR | Controlled-sensing precedent understated | Fixed |
| 22 | MAJOR | Abstract vs body | Fixed (four edits applied) |
