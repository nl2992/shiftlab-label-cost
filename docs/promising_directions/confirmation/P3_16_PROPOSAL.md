# P3-16 proposal: independent natural-drift families (no download made)

Already held (not candidates): USP repository (Insects and eight USP datasets), Airlines (OpenML 1169), Gas Sensor (UCI 270), NYC TLC yellow-cab months. The USP set already includes Electricity, Forest Cover Type, NOAA, Poker Hand, Powersupply, Rialto and SensorStream, so those would not be independent.

| candidate | source | size | task and drift | status |
|---|---|---|---|---|
| Beijing Multi-Site Air Quality (UCI 501) | https://archive.ics.uci.edu/dataset/501/beijing+multi+site+air+quality | 7.6 MB zip (PRSA2017_Data_20130301-20170228.zip) | hourly pollutants at 12 stations over four years; discretise PM2.5 into a high/low class, seasonal and station drift | verified by search |
| Appliances Energy Prediction (UCI 374) | https://archive.ics.uci.edu/dataset/374/appliances-energy-prediction | 11.4 MB (energydata_complete.csv) | 4.5 months of building energy; high/low appliance load class, slow drift | verified by search |
| Wild-Time (Yao et al. 2022) | github.com/huaxiuyao/Wild-Time | not stated in any source found | temporal classification tasks (for example yearly splits) | size unknown; approved earlier as part of the Phase II download list but not fetched |

Eligibility rule (frozen before any evaluation, no filtering on policy results): two frozen models trained on the first 10% of each stream (a linear model and a small tree), the stream cut into episodes of 2000 events as in D3, an episode is eligible if the two models disagree on at least 2% of events and the challenger is promoted by the oracle front reserve rule, exactly the D3 rule. All eligible episodes are reported. Pipeline: reuse `d3_usp_build.py` and `d3_usp_run.py` with new seeds 11000+.

Honest expectation from P3-03: natural reversals occur in about 5% of eligible episodes, so a new block of 2-3 datasets will most likely repeat the null or negative D2/D3 result for VE5b; its value is an independent confirmation of that limit, not a rescue.
