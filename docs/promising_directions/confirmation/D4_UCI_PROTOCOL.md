# D4 protocol: two independent natural-drift families (written BEFORE any loss is computed)

Data (user-approved download, D_DOWNLOAD_MANIFEST.json, key d4_uci): Beijing Multi-Site Air Quality (UCI 501, 12 station files, hourly, 2013-03 to 2017-02) and Appliances Energy Prediction (UCI 374, 10-minute readings, 19,735 rows). Neither is in the USP repository, so both are independent of D2 and D3.

Streams and labels (fixed here): Beijing, one stream per station; rows with missing PM2.5 dropped; class = PM2.5 > 75 ug/m3; features PM10, SO2, NO2, CO, O3, TEMP, PRES, DEWP, RAIN, WSPM, month, hour and one-hot wind direction; missing feature values set to 0. Appliances, one stream; class = Appliances > the median of rows 0-2999; features all numeric sensor columns except Appliances. Files are the unit of inference (13 files; the 12 stations share a city, so station-level results are reported with that caveat and the Appliances file is reported separately).

Models, episodes, eligibility, validity precondition, arms, budget, prices, delay and seeds are exactly D3's (D3_USP_PROTOCOL.md): frozen incumbent trained on rows [0,1000), challenger on [1000,3000), episodes of 2000 events from row 3000, at most 20 per stream, eligible when the challenger errs less on the first 1000 events, a file with pooled eligible disagreement below 2% is invalid and no arm is run on it. Arms: VE5b (frozen), VE3, VE4, front reserve, P7s native, P3b ungated, P7s stop, DISCERN-literal and VE6 (frozen as in P3_10 with c_q = 0.05, c_s = 5). B = 200, delay 24, 50 paired seeds 11000-11049.

No filtering on policy performance: every valid file and every eligible episode is reported. Analysis: file-clustered paired differences against VE5b with bootstrap intervals, as D3; plus the P3-03 ground-truth prevalence of natural reversals in these streams.

Expectation recorded in advance (from D2, D3 and P3-03): natural reversals are rare (about 5% of eligible episodes), so VE5b is expected to cost more than the non-monitoring policies here.
