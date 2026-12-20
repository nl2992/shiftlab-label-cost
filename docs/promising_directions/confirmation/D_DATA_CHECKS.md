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

## Source checks for the two remaining families (2026-12-15, pages only, nothing downloaded)

**CIC-IDS2017** (replaces NSL-KDD). Capture period 9 a.m. Mon 3 July to 5 p.m. Fri 7 July 2017, five days; Monday is benign only, attacks (brute force FTP/SSH, DoS, Heartbleed, web attack, infiltration, botnet, DDoS) run Tuesday to Friday, so there is a real, dated order and a day-by-day change in traffic mix. Terms on the UNB page: labelled flows and `MachineLearningCSV.zip` are "publicly available for researchers" and the authors ask for citation (Sharafaldin, Habibi Lashkari, Ghorbani, ICISSP 2018). **No open licence is stated**, so publishing derived per-event losses is not covered by a stated licence; the raw data must stay out of the repository either way. **Blocker:** the download point (`cicresearch.ca/CICDataset/CIC-IDS-2017/`) is a form asking for name, email, organisation, job title and country. I will not fill in personal details for you; you would need to submit that form yourself (or give me a file you have already downloaded).

**Insects** (Souza et al., Data Mining and Knowledge Discovery 34, 2020, doi 10.1007/s10618-020-00698-5). The host site states CC BY 4.0. The Google Drive folder it links to showed a single item, `USP DS Repository.zip`, which bundles the repository's datasets; its size is not shown and the Drive page does not allow me to list the contents without downloading. Needs your authorisation to download that one archive (size unknown, possibly large) or for you to place it locally.

State: Gas Sensor is ready for D2. Insects waits on a download authorisation; CIC-IDS2017 waits on you submitting the form. Without both, only one new family is available, so the plan's minimum of three new families cannot be met yet. Backups with no personal-data form: NYC TLC taxi trip records and Wild-Time.
