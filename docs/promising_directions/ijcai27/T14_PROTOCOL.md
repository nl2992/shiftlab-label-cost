# T14 protocol: three independent natural-drift families (written before any loss was computed)

Approval: the user approved all downloads in chat on 2026-12-22 (standing approval). Eligibility rules are those in `T14_INDEPENDENT_FAMILIES.md`. Raw files sit outside the repository (`data_confirmation_raw/t14_*`), sha256 recorded in `T14_MANIFEST.json`.

Only the file headers and first rows were looked at (to write the parsing rules below); no loss, error rate or reversal count existed when this was written.

## Families (each a separate source, none among the 11 used so far)
1. **Bank marketing, UCI 222** (`https://archive.ics.uci.edu/static/public/222/data.csv`, 3,542,816 bytes, 45,211 rows). Rows are in the documented chronological order of the campaign (2008-05 to 2010-11); file order is the time axis. Class: `y == "yes"`. Features: age, balance, day_of_week, duration, campaign, pdays, previous, plus one-hot of job, marital, education, default, housing, loan, contact, poutcome, month (missing category is its own level).
2. **Online News Popularity, UCI 332** (`https://archive.ics.uci.edu/static/public/332/data.csv`, 24,311,769 bytes, 39,644 rows). Time axis: `timedelta` (days from publication to data acquisition) sorted descending, stable on file order, so the oldest article comes first. Class: `shares >= 1400` (the dataset's customary cut, fixed here). Features: all numeric columns except `url`, `timedelta`, `shares`.
3. **Intel Berkeley Research Lab sensors** (`https://db.csail.mit.edu/labdata/data.txt.gz`, 34,422,518 bytes, 2,313,682 raw rows). Columns: date, time, epoch, moteid, temperature, humidity, light, voltage. Cleaning (physical ranges, fixed now): drop rows with any missing field, keep temperature in [0, 50] and humidity in [0, 100]; sort by (date, time). Class: temperature > median of the first 3,000 cleaned rows. Features: humidity, light, voltage, moteid, hour of day (temperature is excluded).

## Recipe (identical to D4, `confirmation/D4_UCI_PROTOCOL.md`, nothing chosen after seeing results)
Frozen incumbent: standardised logistic regression (C = 1) fitted on rows [0, 1000); challenger, same recipe, rows [1000, 3000). Episodes of 2,000 events from row 3,000, at most 20 spread evenly over the stream. An episode is eligible if the challenger errs less on its first 1,000 events. A file whose pooled eligible disagreement is below 2% is invalid and enters nowhere. Delay 24. Each file is one source family.

## Analysis (fixed)
- Policy-independent reversal prevalence with the T11 definitions (loose, main, strict) on events [1000, 2000), reported per family and pooled, with a family bootstrap only if at least 3 valid families exist (otherwise the raw counts only).
- Arms VE5b (frozen), VE3, P3b_ungated and P7s_stop, budget 200, label price 0.05, switch cost 5, 50 seeds 11000 to 11049 (the D4 block), paired per episode.
- This is an out-of-sample extension: the T11, T12 and T13 numbers in the paper are not recomputed or replaced; the new families are reported next to them as a check.

## Expectations recorded in advance
Natural reversals stay below the break-even prevalence of 0.20 (T13) in each new family, and VE5b costs more than P7s_stop on natural drift. A family where either fails is reported as it is.
