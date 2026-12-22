# T14 independent natural families: eligibility rules and candidate list (no download made)

Status: DONE 2026-12-22 after the user approved all downloads. Protocol `T14_PROTOCOL.md`, builder `t14_build.py`, results `T14_RESULTS.md`, manifest `T14_MANIFEST.json`. Candidates used: Bank marketing (UCI 222), Online News Popularity (UCI 332), Intel Berkeley lab sensors. The USP set already contained Electricity (elec2), Airlines, KDD99, NOAA and Powersupply, so those were not eligible.

## Why more families
T11 and T12 put the evidence at 11 source families, of which Beijing stations (12 files), Insects (10) and electricity meters are single families; the natural-drift prevalence interval [2.1%, 17.0%] and every family-level break-even (T13) are limited by the number of independent families, not by episodes or seeds.

## Eligibility rules (fixed before looking at any candidate)
1. A real time-ordered stream with a binary or multiclass target and no synthetic drift injected; timestamps or a natural order the data source documents.
2. Different source and collection process from the 11 families already used (not another Beijing station, not another UCI air or electricity file, not another Insects variant).
3. At least 12,000 labelled rows after cleaning, so that at least 6 episodes of 2,000-event windows with a 1,000-event pre-window exist, as in D2 to D4.
4. A frozen incumbent trained on the first segment and a challenger trained by the same recipe on a later segment, both fitted with the D2 to D4 pipeline unchanged; no choice of model, feature set or window after seeing reversal counts.
5. Licence permits research use and redistribution of derived loss caches (not the raw file); raw data stays outside the repository, with sha256 recorded.
6. Eligible episodes and reversal definitions (loose, main, strict) are applied exactly as in T11; the dataset enters the analysis as one family unless its documentation shows independent sources.

## Candidates (names only; availability, licence and size are not verified)
- Intel Berkeley Research Lab sensor readings (indoor sensor network).
- A public ride or trip record stream from a source other than NYC TLC (NYC TLC is already `nyc_tlc.npz`).
- A time-stamped text or review classification stream (product or news reviews with a date field).
Each candidate must be located, its licence and size read, and the filename, source and size sent to the user for a yes before any fetch.
