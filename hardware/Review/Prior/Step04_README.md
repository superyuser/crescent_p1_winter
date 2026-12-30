# Crescent P1 A6.3B-T • Step 04 temperature trial

**Bench candidate only • 25 December 2026 • Hold fabrication and live-cell charging.** The baseline remains A6.3B. Extract into an independent directory and open Crescent_P1_A6.kicad_pro in KiCad 10 with standard libraries. The basename is intentionally unchanged.

## Decision

The YDL 601020 Rev A0 battery performance table specifies 10–45 °C for charging. The previous cold threshold was evaluated for a different pack and allows charging at 8 °C in the nominal model. For the YDL 601020, use this candidate for simulator validation. The YDL 601120 was a mechanical backup only and would need separate electrical qualification.

| Reference | A6.3B | Trial | Candidate |
|---|---|---|---|
| R23 | 2 MΩ | 2.2 MΩ, 0603, 1% | UNI-ROYAL 0603WAF2204T5E, C22938 |
| R24 | 510 kΩ | 200 kΩ, 0603, 1% | UNI-ROYAL 0603WAF2003T5E, C25811 |

No footprint, copper geometry or electrical connections change. The ladder taps are nominally 500 mV at V_COLD and 273 mV at V_HOT. The 1.14 µA ladder current rises by about 45 nA from A6.3B. Parts are candidates, with sourcing and final specifications to verify. U3 references and USB settings stay as in A6.3B.

## Documents and checks

- Start with [Crescent_Step04.pdf](../Crescent_Step04.pdf). The assembly request in Assembly/YDL_sample_request.txt is an unsent draft.
- See Review/Schematic.pdf, Review/ERC.json, Review/DRC.json and Review/Checks/Net_changes.txt. KiCad 10.0.8 checks include zone refill, all track errors and schematic parity using the inherited rules. Review/Checks/Connectivity.xml is the exported trial netlist. The footprint, placement and electrical pin comparisons use the original A6.3B exports.
- Mechanical assets are deliberately retained under their A6.3B names. The same placement and 0603 body gauges apply. Prior fit and mesh logs are retained, with the envelope CSV updated for the resistor values. The electrical revision did not repeat the geometric checks. Do not order from Review/Prior or use earlier cold thresholds.
- Simulation/Step04 contains a Python 3 script and reproducible screening tables. Other simulation files are prior USB studies. No battery characterization, actual comparator measurements, new USB validation or live tests are claimed.
- Checklist.md retains Step 04 as open. Do not rely on the temperature interlock alone for overvoltage safety. The MCU and U8 share an enable path. U8 and U3 share one sensor, and neither can detect every plausible sensor error.

## Release questions

1. Obtain the signed custom pack specification, keyed drawing, sensor resistance bounds and installed thermal response. Check direction-dependent errors during heating and cooling, sensor placement, maximum allowed temperature and hot spots. A nominal 10 kΩ marking does not define the curve.
2. Confirm the allowable charging-voltage tolerance in writing. The 4.20 V setting has an upper endpoint of 4.221 V under TI conditions. If 4.200 V is a hard maximum, revise the charger design. The BQ25185 lower 4.10 V setting uses a different input current limit. Requalify the USB current budget if changing it. R6 only adjusts current. Do not use the protection board as a charge regulator.
3. Confirm charge rate over temperature, deep-discharge recovery and termination. The R6 12 kΩ trial is 25 mA nominal with approximately 2.5 mA termination. The documented standard pack profile is 20 mA down to 1 mA. The 25 mA setting leaves more fast-timer headroom than 20 mA. It still requires testing. An earlier taper endpoint can reduce available capacity.
4. Verify Q1 and Q5 release on faults and resets. Scope charge current at a sinking simulator during USB attachment, unplug and replug, including CE disabled. Check TS bias when charge is disabled and charging restarts correctly. Confirm fault-free termination with the actual load and timing. A charger timer fault must not trigger automatic retries. Both status outputs remain unconnected.
