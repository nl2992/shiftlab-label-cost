# T66 protocol: two more natural-drift families (V2 item 4.3), written before any loss was computed

Downloads under the owner's standing approval; only file listings, headers and first rows were read. Raw files stay outside the repository.
| family | source | bytes | sha256 |
|---|---|---|---|
| Gas sensor array drift (chemical sensors, 36 months, 10 batches in time order) | UCI 270, .../270/gas+sensor+array+drift+dataset+at+different+concentrations.zip | 10118308 | 98fe3a30981a222dd4518fbcc3dddd45d5c0ce9b03ef6dc6fe5cf7a04cfbff5e |
| Dodgers loop sensor (freeway vehicle counts every 5 minutes, 2005) | UCI 157, .../157/dodgers+loop+sensor.zip | 190708 | 5fe4c4feabf9e66b03736c746871040d38b3d07865271e85d463ed38113a46b4 |
Air quality (9,357 rows) and Seoul bike sharing (8,760 rows) were also downloaded and are not used: they fall below the 12,000-row eligibility rule. Electricity load diagrams (261 MB) are not used.
Gas: batches concatenated in order batch1 to batch10 (13,910 rows); each line is "class;concentration idx:value ..."; target y = 1 when the gas class is above 3 (classes 1-6 are fixed by the dataset); features are the 128 sensor values. Dodgers: rows with count -1 (missing) dropped, file order; target y = count above its median over the first 1000 retained rows; features hour, minute of day and weekday from the timestamp only.
Recipe, eligibility, arms, analysis: identical to T51_PROTOCOL.md; seeds 730000 to 730049; the pooled analysis then covers 19 families. A family whose pooled eligible disagreement is below 2 percent is reported invalid. No directional expectation.
