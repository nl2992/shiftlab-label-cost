# Reversal economics: end-to-end secondary (confirmation split, run once)

`reversal_e2e.py` on the 43 odd-indexed episodes, 200 seeds, from clean commit `afa767e` (`runs/e2e_confirm_provenance.json`). Analysis: `reversal_e2e_analysis.py`, results `REVERSAL_E2E_confirm.json`.
Unlike the fork analysis, arms differ before promotion. The reversal (onset, eligibility, swapped events) is fixed by P3b's promotion time and applied to every arm, so an arm that promotes later is scored as it behaves. Every arm promoted before the onset in more than 87% of eligible seeds (global alpha is lowest: `air_Dingling` 88%); nearly all at 98 to 100%.
Values are mean `J` difference to P3b, equal weight over the five streams; negative means cheaper than P3b. Five streams are five clusters; per-stream intervals are in the JSON.

| scenario | headline P7s | P7s global alpha | P7s stop-at-verdict | streams where headline P7s is cheaper |
|---|---|---|---|---|
| no reversal | −4.5 | −0.7 | −6.8 | 5/5 |
| onset 75%, full swap | −3.1 | +1.2 | −5.1 | 4/5 |
| onset 50%, swap 0.8 | −0.5 | +4.0 | −0.5 | 3/5 |
| onset 50%, full swap | +4.9 | +10.6 | +14.4 | 2/5 |
| onset 20%, swap 0.8 | +3.5 | +9.0 | +10.7 | 2/5 |
| onset 20%, full swap | +11.5 | +18.2 | +40.6 | 1/5 |

## Findings

1. **Headline P7s is a bet that reversals are late, mild or absent.** It saves 4.5 cost units against P3b when nothing reverses (all five streams), is about even for a moderate reversal at mid-horizon, and loses 5 to 12 units to P3b for strong reversals at 50% or 20%. For a full reversal at 20% onset the per-stream differences are +24.9 (`openml_ldpa`, interval 10 to 41) and +16.4 (`rialto`, 6 to 27); `air_Dingling` is −2.9 (−10 to 7) and `bike_hour` +14.0 (−1 to 24). This is the same economics as the fork analysis, now with real pre-promotion differences.
2. **Global alpha spending does not pay in this setting.** It is more expensive than the headline per-segment P7s in every reversal scenario and cheaper only in the no-reversal control by 0.7 units per P3b, and it detects less (`bike_hour` moderate reversal: 30% against 37%; `rialto`: 1% against 7%; its promotion share before onset falls to 88% on `air_Dingling`). Consistent with A4: it is a conservative variant, not a default. Whether the A1 theorem is needed for the headline claim is a separate question (the per-segment violation rate stayed far below nominal in A3).
3. **Stop-at-verdict is the cheapest policy absent a reversal and the most expensive under strong early reversals** (+40.6 against P3b at onset 20%, up to +94 on one stream). It is the right comparator to report beside any monitoring claim.
4. **The detection ordering matches the fork analysis** (headline P7s below P3b on all streams in the moderate cell), as expected since pre-promotion differences changed neither promotion times nor the claim.

## Implication for the paper
The defensible claim is a risk trade-off: a settled-decision gate buys a 5 to 7 unit saving per episode (3 to 5% of cost) when reversals are absent or late, at the price of a similar or larger loss when strong reversals occur early. There is no region where P7s beats both stop-at-verdict (no reversal) and P3b (strong early reversal), so the break-even reversal probability from B7 is the object to report, as a range, not a headline win.

Delay-override sensitivity (24/50/100) remains not run.
