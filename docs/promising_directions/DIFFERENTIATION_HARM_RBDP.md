# N1: differences from Pathwise Harm Budget and RB-DP

Source: README-level reading of `shiftlab-harm-budget`, `shiftlab-rbdp-v2`, `rbdp-v3` (2026-12-18). NOT yet a full-text read of their manuscripts or proofs; before any statement enters the paper, re-check against the sibling PDFs (item N17). Sibling papers are by the same author: under IJCAI double-blind rules cite them in the third person and verify no self-identifying text.

| Axis | Harm Budget (shield) | RB-DP (v2/v3) | This paper (P7s and successors) |
|---|---|---|---|
| Decision | When to promote/switch; a shield wraps ANY promotion rule | When to promote a challenger under a small label budget (exact DP) | How to buy labels for certification and for post-promotion monitoring |
| Guarantee | Realised harm (excess loss vs never switching + switching fees) <= R at every round w.p. >= 1-delta, any fixed loss sequence, admissible delays; matching lower bound for first promotion | Type-I risk <= alpha under the ADAPTIVE null (win prob <= 1/2 depending on history); exact optimum via DP over time, belief, labels, risk budget | Segment-level validity of a sequential certificate under predictable acquisition and delayed labels; hard per-episode label budget; global alpha-spending variant (A1) |
| Role of labels | Feedback is delayed, purchased or missing; harm bound holds regardless | Labels bought on disagreement rounds; budget enters the DP state | Acquisition probability is the policy: fixed floor (P7s), pacing (E2), and the planned reserve-aware V1-V3 |
| After promotion | Shield bounds harm; rollback is the shield's mechanism | Single promotion decision (first promotion) | Continued monitoring and rollback detection is the object of study (Phase 2) |
| Optimality | Lower bound for first promotion | Exact optimal cost; price of safety V_A - V_I, price of restriction V_G - V_A | None claimed; empirical, plus planned Thm 2 (observability) and Thm 3 (economic value of monitoring) |
| Evidence base | 14- and 100-stream real screens, registered simulation | Synthetic scaling grid, real-data scaling | 20 streams (shared with Harm Budget: 7 source families), fresh families to come |

## Where this paper must NOT claim novelty
- Pathwise harm control and shielding any promotion rule: Harm Budget.
- Exact risk-allocation under adaptive nulls with label budgets: RB-DP.
- Weighted/lifetime alpha allocation across promotions: PROMOTE (FINAL_PRIOR_ART_AUDIT.md) and our own A1.
- Cost-aware sequential promotion with labelling: SOLD, EGR (same audit).

## Defensible distinct question
When is continued label acquisition after a certified promotion worth its price, and how should a hard label budget be split between certification and reversal monitoring? Neither sibling optimises post-promotion acquisition; Harm Budget bounds the harm of a switch but does not price monitoring labels, and RB-DP solves the pre-promotion allocation. Caveat: the shared 20-stream evidence base means results on it are not independent of Harm Budget; fresh families are the independent test.

## Open checks for N17
1. Confirm whether Harm Budget's shield already includes any post-promotion acquisition schedule.
2. Confirm RB-DP does not model rollback/re-promotion (v3 README suggests a single decision).
3. Decide whether RB-DP's exact DP is a usable comparator for the pre-promotion half (probably a component, not a drop-in: different null and budget semantics).
