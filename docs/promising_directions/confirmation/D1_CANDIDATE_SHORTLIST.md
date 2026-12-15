# D1: candidate datasets for independent confirmation (shortlist for you to decide; nothing downloaded)

Needs your decision (U1): which families, and licence sign-off. I did not download anything. **Licences are not verified**: the UCI metadata endpoint I queried does not expose a licence field, so every licence cell below is "check the dataset page", not a claim. Instance counts and years are from that endpoint where marked (UCI).

## Selection criteria (fixed before choosing)
1. A new source family: not elec_MT_*, Beijing air quality, bike sharing, Metro Interstate Traffic, Rialto, spam, LDPA, nor anything the sibling repos already use (F4 will check overlap; two of my candidates below may overlap in domain).
2. Genuine time order or documented drift, so a chronological incumbent/challenger split is defensible without synthetic shift.
3. At least about 10,000 events and labels for every event (the replay needs both models' loss on each event).
4. A licence that permits publishing derived per-event losses and code; raw data stays out of the repository.
5. Frozen model recipe identical to the existing 20 streams (to be copied from the sibling pipeline in D2; I have not yet re-derived that recipe).

## Candidates
| # | Dataset | Domain | Size / years | Why it fits | Risk |
|---|---|---|---|---|---|
| 1 | **Gas Sensor Array Drift** (UCI id 270) | chemical sensors | 13,910 samples (UCI), 10 batches over 36 months, created 2012 | Documented real sensor drift in batches, a textbook drift stream | Only ~14k events, 6 classes (binary reduction needed), batches unequal in size; licence unverified |
| 2 | **Electricity NSW (elec2)** (OpenML) | energy market | about 45k half-hourly rows | The canonical concept-drift stream, binary label | Name overlaps our "elec" streams in domain though not in source; probably already in sibling repos, F4 must check; widely tuned-on in drift papers |
| 3 | **Airlines delay** (OpenML) | transport | about 539k flights | Large, time-ordered, binary label | Feature leakage and subsampling choices; licence unverified |
| 4 | **NYC TLC taxi trips** (tip vs no tip) | urban mobility | millions per month | Public, chronological, easy to cap at 100k events | Overlaps Metro/Bike in domain (urban transport); labelling rule is ours |
| 5 | **Insects (abrupt/gradual/incremental drift)** (Souza et al. 2020) | lab sensor streams | 52k to 905k events | Drift type is documented and labelled, which fits the reversal story | Synthetic induction of drift by temperature, licence and hosting unverified |
| 6 | **Wild-Time** (yearbook, arXiv, HuffPost) | images / text over years | tens of thousands per task | Benchmarked temporal shift with published splits | Needs feature extraction; some component datasets have restrictive terms (check each) |
| 7 | **NSL-KDD / CIC-IDS network intrusion** | cyber | 125k+ (NSL-KDD) | Strong real shift between train and test periods | Known quality issues in KDD-derived data; label balance |
| 8 | **Covertype** (UCI id 31) | forest cover | 581,012 (UCI), created 1998 | Large, public, standard | No time axis: the order is spatial, so a chronological split is not defensible. Probably exclude |
| 9 | **Individual household power** (UCI id 235) | energy | 2,075,259 (UCI), 2006 | Long real time series | Same domain as the elec_MT streams; adds little independence. Probably exclude |

## Recommendation (for your decision)
Take **1, 3, 5 and 7** as the primary new families (four domains, none from our current sources), with **2** as a clearly labelled "known benchmark, possibly overlapping" extra and 4 and 6 held as backups. 8 and 9 are excluded for the reasons above. This gives the plan's requirement of several new source families if three survive the licence check.

## Checklist for you before D2 can start
- [ ] Pick the families (suggested: 1, 3, 5, 7).
- [ ] For each pick, open the dataset page and confirm the licence permits redistribution of derived losses and code; record the licence text and URL in the manifest.
- [ ] Authorise downloads (file names, source URLs and sizes will be listed before I fetch anything).
- [ ] Say whether the sibling-repo recipe for frozen models should be reused as is for the new data.

## What D2 will do once you answer
Chronological splits fixed before any analysis, frozen models trained on the earlier window only, hashed per-event loss arrays, a frozen manifest (source URL, licence, SHA-256, split dates), and the locked comparison and reversal protocols applied once, unchanged.
