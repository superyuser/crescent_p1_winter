# Crescent P1 specification notes

These calculations support the [overview table](Overview.md). They use the 21F board, the Profile B cover and the rear tray with twin eyelets. The estimates have not been verified on an assembled pendant.

## Dimensions and weight

The [twin-eyelet model](../mechanical/Twin-Eyelets/Notes.md) adds 4.4 mm above the circular body. The [Profile B model](../mechanical/Profile-B/Readme.md) gives a total depth of 18.19 mm with the buttons at rest. The body alone is 42 mm in diameter and 17.70 mm thick.

| Part | Estimated mass | Basis |
| --- | ---: | --- |
| Polymer housing | 7.96 g | 3.119 cm³ front cover and 3.802 cm³ rear tray at 1.15 g/cm³ |
| Bare board | 2.53 g | 1.333 cm³ of laminate at an effective 1.90 g/cm³ |
| Battery | 2.60 g | Approximate packaged mass from the [YDL 601020 product page](https://ydlbattery.com/products/ydl-601020-100mah-3-7v-lithium-polymer-battery-6x10x22mm-with-ph2-0-connector). The proposed harness differs from the stock version. |
| Radio module | 0.68 g | [Raytac MDBT50Q-1MV2 specification, p. 18](https://www.raytac.com/tw/download/index.php?index_id=24#page=18) |
| Other parts | 2–3 g | Allowance for connectors, motor, switches, smaller components, solder, NFC assembly, wiring and fasteners |

The total is about 15.8–16.8 g. The overview rounds this to about 16 g. The densities are design assumptions. The estimate excludes the chain and decorative plating.

## Battery life and charging

The proposed [YDL 601020 cell](https://ydlbattery.com/cdn/shop/files/YDL-601020-100mAh-specification-20261209.pdf?v=4483852039520649076#page=5) has a rated capacity of 100 mAh. The 8-hour example assumes 80% is usable and the entire pendant draws 10 mA on average. This is an illustrative battery load. Neither the usable fraction nor the average recording current has been measured. At 5 mA, the same 80 mAh would last 16 hours. A mixed-use estimate requires time and current measurements for recording, standby and syncing.

The [21F design](../hardware/Assembly/Design_BOM.csv) targets 25 mA. Dividing 100 mAh by 25 mA gives 4 hours at constant current. The overview allows roughly another hour for the current to taper and for other charging delays. This is a planning allowance for an indicated 0% under normal conditions. The [TI BQ25185 charging profile](https://www.ti.com/lit/ds/symlink/bq25185.pdf#page=13) explains the taper. The cell supplier's standard profile uses 20 mA. The proposed 25 mA configuration still requires qualification.

## Recording time

The [21F schematic](../hardware/crescent_p1_winter_21F.kicad_sch) specifies a 64 kbit/s mono storage budget and 64 MiB of flash. The proposed microphone clock of 1.28 MHz divided by 80 gives 16 kHz.

- At 64,000 bits/s, audio uses 8,000 bytes/s or 480,000 bytes/min.
- 67,108,864 bytes ÷ 480,000 bytes/min gives 139.81 minutes before overhead.
- Three 40-minute sessions use 57,600,000 bytes, or 54.93 MiB. That leaves 9.07 MiB before overhead.

The usable limit depends on the firmware's reserved space, metadata and actual encoded rate. To record beyond one full flash, recordings must be transferred and space freed, even if the battery has charge remaining.
