# T51 protocol: four more independent natural-drift families (V2 item 4.3), written before any loss was computed

Approval: standing approval from the user in chat for all downloads (recorded 2026-12-22, repeated for this task). Only file headers and the first rows were read to write the parsing rules; no loss, error rate or reversal count existed when this was written. Eligibility rules are those of T14_INDEPENDENT_FAMILIES.md.

## Downloads (raw files outside the repository, data_confirmation_raw/v2_*)
| family | source | file | bytes | sha256 |
|---|---|---|---|---|
| Metro Interstate Traffic Volume | UCI 492, https://archive.ics.uci.edu/static/public/492/metro+interstate+traffic+volume.zip | data.zip | 405547 | b99aeabcbd6cc86f642da3a79d90883425798f58abd3b3302da2fa19dda73768 |
| Tetouan City power consumption | UCI 849, .../849/power+consumption+of+tetouan+city.zip | data.zip | 1401688 | 3c4bf684161180937043a9fb65701a83d44b740b0d42f0492b6e7aec57ddbbfe |
| Steel industry energy consumption | UCI 851, .../851/steel+industry+energy+consumption.zip | data.zip | 481973 | d82d28b33780ff1582507fcf08ae764ff648af459d58234370c551e62aadeaef |
| Bike sharing (hourly) | UCI 275, .../275/bike+sharing+dataset.zip | data.zip | 279992 | b70182d0d0508e9abbb79306ce5c0cec34869000f8220175ac83d11dbe845401 |
Rows: 48,203; 52,416; 35,040; 17,379. Each is a different source and collection process from the 14 families already used and from each other (a road sensor, a city's power grid, a steel plant, a bike-share system).

## Binary target (fixed now; threshold from rows 0-999 only)
y = 1 when the measured quantity exceeds its median over rows [0, 1000): traffic_volume (Metro), Zone 1 power (Tetouan), Usage_kWh (Steel), cnt (Bike).
## Features (fixed now)
Metro: temp, rain_1h, snow_1h, clouds_all, holiday != None, one-hot weather_main, hour, weekday. Tetouan: temperature, humidity, wind speed, general diffuse flows, diffuse flows, hour, weekday. Steel: lagging and leading reactive power, lagging and leading power factor, NSM, WeekStatus indicator (CO2 is excluded because it is a near-copy of the target). Bike: hr, weekday, workingday, weathersit, temp, atemp, hum, windspeed (season, month, year and the running index are excluded because they encode time).
Order: file order for Tetouan, Steel and Bike; Metro sorted by date_time with a stable sort (the file has repeated timestamps).
## Recipe (identical to D4/T14)
Frozen incumbent: standardised logistic regression (C = 1) on rows [0, 1000); challenger, same recipe, rows [1000, 3000). Episodes of 2,000 events from row 3,000, at most 20 spread evenly. An episode is eligible if the challenger errs less on its first 1,000 events. A file whose pooled eligible disagreement is below 2 percent is invalid and reported as such.
## Analysis (fixed)
- Reversal prevalence with the T11 definitions (loose, main, strict) on events [1000, 2000) per family.
- Arms VE5b (frozen) and Stop-matched (same promotion, then no labels and no rollback), budget 200, label price 0.05, switch cost 5, delay 24, 50 seeds 700000 to 700049, paired per episode, as in T28.
- The matched break-even and prevalence are computed (a) for the four new families alone with a family bootstrap (four families: interval reported but labelled uninformative), (b) pooled with the existing 14 families, episode and equal-family weighting, leave-one-family-out.
- The T11, T28 and T39 numbers in the paper are not recomputed or replaced; the new families are reported next to them.
## Expectations recorded in advance
None directional. Each family is reported whatever its prevalence and break-even.
