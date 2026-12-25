# V2 item 4.1: audit of the natural-drift protocol against the roadmap's eight steps

Pipeline (T14_PROTOCOL.md, D4 recipe, and the earlier D2/D3 recipes): frozen incumbent fitted on rows [0, 1000), challenger on rows [1000, 3000); episodes of 2,000 events from row 3,000;
an episode is eligible if the challenger errs less on its first 1,000 events; VE5b runs the pre-promotion phase and promotes with its own weight-1 certificate on the stream;
Stop-matched uses the identical promotion and then buys nothing and never rolls back (T28 checks: zero promotion differences in 26,500 paired runs).

| Roadmap step | Status | Detail and consequence |
|---|---|---|
| 1. train incumbent and challenger on an earlier window | met | rows [0,1000) and [1000,3000) |
| 2. evaluate on a separate promotion-certification window | not met as stated | certification happens online inside the episode with purchased labels, not on a held-out window; eligibility uses the episode's own first 1,000 events |
| 3. apply the actual promotion rule | met | VE5b's own rule, shared by the matched baseline |
| 4. retain only episodes where the challenger is promoted | partly met | prevalence is policy-independent over eligible episodes; promoted runs are flagged in the stored runs but prevalence is not restricted to them |
| 5. begin monitoring after promotion | met | post-promotion phase of VE5b |
| 6. evaluate later challenger-versus-incumbent performance | partly met | main reversal is defined on events 1,000 to 1,999; T39 re-defines it on [median promotion, episode end) (prevalence 0.026, matched break-even 0.152) |
| 7. measure whether the monitor detects genuine deterioration | partly met | matched cost change on reversal episodes and rollback shares (T50 by kind of underperformance); no per-episode time-resolved detection plots |
| 8. net cost against the same promotion without monitoring | met | Stop-matched, g and e estimators of T28 |

Open consequences for the claim. (a) The audit's prevalence is window-defined and policy-independent; restricting it to promoted episodes and to the span after promotion is done only in T39. (b) Certification is online, so the promotion event is itself noisy; this is the intended deployment but it differs from a held-out certification window. (c) The time-resolved onset, detection and rollback plot is not yet made.
