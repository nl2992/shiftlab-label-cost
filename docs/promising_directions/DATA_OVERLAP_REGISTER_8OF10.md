# F4: data-overlap register across the sibling repositories (2026-12-15; read-only inspection)

Siblings inspected: `shiftlab-failure-atlas`, `shiftlab-harm-budget`, `shiftlab-harm-monitoring`, `shiftlab-rbdp`, `shiftlab-rbdp-v2`.

## 1. The 20 evidence streams are shared with the sibling paper
All 20 loss files used here are **byte-identical** (SHA-256 against `configs/promising_directions/real_datasets.json`) to the copies in `shiftlab-harm-budget/data/{atlas_v2_losses, screen100_losses, sprint_fresh_losses}`. That repository's paper also evaluates on these streams (it is named in its dataset-discovery registry and its claim ledger). Consequences for this paper: the datasets are not novel to the programme; the two papers must cite each other and state the shared evidence base; reviewers may ask about overlap. The count of independent source families here is 7 (electricity, air quality, rialto, metro, spam, bike, LDPA), not 20.
`rialto`, `spam`, `openml_ldpa` appear in `shiftlab-failure-atlas` as well (7, 7, 6 files); `rbdp` and `rbdp-v2` mention all retained sources.

## 2. Candidate confirmation data already exists in `shiftlab-harm-budget`
That repository already downloaded, built and frozen incumbent/challenger loss streams (pairs A/B, delay 100) for its own confirmation waves. They are local, so **no new download and no registration form is needed**:

| Stream (harm-budget) | Rows | Episodes K | Notes |
|---|---|---|---|
| `cic_ids2017` A/B (wave 4) | 369,919 | 20 | the registration-form dataset: the user obtained `GeneratedLabelledFlows.zip` (1.4 GB) for that repo; challenger error 0.0076 vs incumbent 0.0342 (A) |
| `unsw_nb15` A/B (wave 3) | 362,864 | 20 | network intrusion |
| `gas_sensor_drift` A/B (wave 3) | 13,910 | **3** | A: challenger worse (0.449 vs 0.543); B: challenger slightly better (0.579 vs 0.543) |
| `metropt3`, `steel`, `ctu13_s9/s10`, `tlc_2024_01..03`, `amazon_*` (wave 1), hotels, Chicago crimes, NYC 311 (wave 2) | various | | built earlier |

Sibling screening of **Insects** (`dataset_registry.json`): all seven variants are `USELESS_NO_HEADROOM` or `USELESS_DUPLICATE` (the challenger never gets a worthwhile edge, or the variant duplicates another). A confirmation stream where P0 is never worth switching from cannot test switching economics, so the Insects download is not worth doing.

## 3. What reuse does and does not mean
- **Independent of this method:** none of these streams was used to design, tune or select P3b/P7s or the reversal protocol in this repository.
- **Not fresh for the programme:** they were the confirmation data of the harm-budget paper, so a "never seen by the author" claim is false; the accurate claim is "not used to design this method; used in a sibling paper with a different method; disclosed". Selection pressure also exists upstream: the sibling kept only pairs meeting its eligibility rule (challenger better, headroom), which this paper must either adopt as a pre-stated rule or not apply (applying it post hoc would be selecting on outcome).
- **Gas Sensor** has K = 3 episodes, so it can support no more than a family-level data point.
- Delay is a fixed 100 in the sibling's tapes; it is a design choice that the reversal and comparison analyses already treat as a parameter.

## 4. Recommendation (needs the user's decision)
Replace the plan "Gas Sensor + Insects + CIC-IDS2017" with: **CIC-IDS2017, UNSW-NB15, Gas Sensor (K = 3, low weight) and NYC TLC / MetroPT-3 as extras, using the sibling's frozen loss files as inputs and its recipe for any new pair**, with the eligibility rule and primary cell fixed in a registration written before any run. Drop Insects (no headroom, and it would have required an unlisted 3rd-party archive download). This yields at least three new families (network intrusion, chemical-sensor drift, urban mobility or industrial sensing) with no new download, no registration form, and no personal data entry.
