# T62 protocol: two more natural-drift families (V2 item 4.3), written before any loss was computed

Downloads under the owner's standing approval; only headers and first rows were read. Raw files stay outside the repository.
| family | source | bytes | sha256 |
|---|---|---|---|
| Individual household electric power consumption (minute readings, 2006-2010) | UCI 235, https://archive.ics.uci.edu/static/public/235/individual+household+electric+power+consumption.zip | 20640916 | 9f84b46ade8a2d8e1286ec4b2b6c2987a45a755c59f263be3b3b3d10dfbda3ff |
| Occupancy detection (room sensors, February 2015) | UCI 357, .../357/occupancy+detection.zip | 335713 | 4ae3f46aa98eedff564a9f6924d1635173e2fd2c816004342a9be93076d3a81a |
A third candidate (UCI 270, gas sensor array drift) could not be downloaded under the guessed file name and is dropped without being examined.
Household: rows with a missing field ("?") are dropped; target y = Global_active_power above its median over the first 1000 rows; features Global_reactive_power, Voltage, Sub_metering_1, Sub_metering_2, Sub_metering_3, hour, weekday (Global_intensity is excluded as a near-copy of the target). Occupancy: the three files are concatenated and sorted by timestamp; target y = Occupancy as recorded; features Temperature, Humidity, Light, CO2, HumidityRatio.
Recipe, eligibility, arms, seeds (720000 to 720049), analysis and the 15-family pooled break-even: identical to T51_PROTOCOL.md, with the two new families added to give 17. The family-level and leave-one-family-out statistics are reported for 17 families. No directional expectation; each family is reported whatever it shows, including invalidity (pooled eligible disagreement below 2 percent).
