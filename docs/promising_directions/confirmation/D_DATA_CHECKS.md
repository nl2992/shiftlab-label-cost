# Checks on the downloaded confirmation data (2026-12-15; read-only, before any model or loss exists)

## Gas Sensor Array Drift (UCI 270): usable as a chronological drift stream
- 13,910 rows, 130 columns (`class` plus 128 sensor features). `class` is `gas;concentration` (six gases); the gas is the label.
- The file concatenates the ten documented batches in order. Batch sizes 445, 1244, 1586, 161, 197, 2300, 3613, 294, 470, 3600 sum to 13,910, and the label and concentration mix changes at each boundary as expected (for example batch 10 contains integer-formatted concentrations that earlier batches lack). Batch boundaries are therefore a documented, verifiable order, though the file carries no batch column and the sizes come from the UCI documentation as I recall it; D2 must confirm them against the source page before using them.
- Caveats: only 13,910 events (the existing streams use T = 2000-event episodes, so this gives few independent episodes), six classes (the binary task must be fixed before any loss is computed), and batches 4, 5, 8, 9 are small.

## Airlines (OpenML 1169): **fails selection criterion 2 (genuine time order)**
- 539,383 rows; columns Airline, Flight, AirportFrom, AirportTo, DayOfWeek, Time, Length, Delay. No date column.
- The file is 31 runs of constant DayOfWeek, each sorted by departure time; the order of the runs is not the order of the days of the week (3, then 5, 1, 4, 7, 3, 6, 2, 4, 1, 3 at 50k-row steps), so there is no verifiable chronology across runs. The stream has a daily cycle but no demonstrable long-run drift.
- Recommendation: do not present it as a drift confirmation stream. If kept, report it as a cyclic non-drift stream or leave it out. This rule was fixed in D1 before looking; it is applied as written.

## Still to do
Insects file list (Google Drive folder), CIC-IDS2017 licence/file check (user approved replacing NSL-KDD), then D2: splits, frozen models (recipe to be taken from the sibling pipeline), hashed loss streams.
