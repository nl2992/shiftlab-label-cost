# N3 pre-registration: gated + periodic monitoring and front-loaded + reserve baselines

Written and committed BEFORE any N3 run. Code: `sota/competitors/monitoring_baselines.py` (tests: tests/promising_directions/test_monitoring_baselines.py, 3 pass).

**Arms (both ADAPTED, our constructions; published guarantees do not transfer; see module docstring):**
- `gated_periodic` (q_mon in {0.05, 0.10}): gated deployment promotion, then constant-propensity monitoring on disagreements with a fresh CS and rollback when the CS upper bound on G < 0.
- `front_reserve` (reserve in {40, 80} of B=200, q_mon in {0.05, 0.10}): label every disagreement until `reserve` labels remain, promote on the DISCERN-literal CS (eps=0), then spend the reserve at q_mon with fresh-CS rollback.
Total 2 + 4 = 6 pre-specified configurations; no others will be added after seeing results.

**Setting:** C6 setting, dev seed block per IJCAI_PROTOCOL (seeds 0-99, paired with frozen C6 construction), all 307 episodes, plus swapped-role harm control, as in N2.

**Role:** these are comparator candidates. Selection of the single "strongest validation-selected reversible baseline" uses the validation seed block (1000-1499) on dev episodes only; confirm episodes are spent and descriptive.

**Pre-stated expectations:** (i) front_reserve with reserve < labels needed to certify may fail to promote on weak streams (stays incumbent) and so shows lower label spend but misses benefit; (ii) gated_periodic detects reversals slowly when the reversal comes long after promotion (stale-evidence limitation, test_gated_periodic_stale_evidence...); (iii) neither beats DISCERN-literal on net cost without reversals, since monitoring costs labels. Scored and reported either way.

**Metrics:** net cost, labels actually purchased, switches, loss, promotion rate, rollback rate (no reversals injected here; false-rollback rate on real streams is reported as a by-product).
Reversal value of these arms is measured in N5/N6.
