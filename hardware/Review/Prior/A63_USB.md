# Crescent P1  /  A6.3  /  R30 = 3.3 Ω

**24 December 2026 · Review only · Fabrication on hold**

Extract the entire archive into a fresh directory. Open **Crescent_P1_A6.kicad_pro** from the main folder in KiCad 10 with its standard libraries installed. The original project basename keeps the schematic and library paths intact. Use **Review/USB_cutoff.pdf** to locate the changes and **Review/Schematic.pdf** for the whole circuit. The 42 mm dimension refers to the shell guide. The PCB outline, screw tabs, H1/H2 holes and antenna exclusion area are carried over.

**Working copy.** The A6.3 schematic and board both use R30 = 3.3 Ω. The 39.0 kΩ / 11.3 kΩ divider remains in place. U6 still disconnects valid high USB inputs and may stay off when they return to 5 V. The proposed clamp is a separate design study. This copy includes no added VBUS LDO and no protection redesign.

KiCad 10.0.8 with the standard libraries returned zero ERC and DRC findings under project rules, zero unrouted connections and zero parity issues. The exported netlists match at all 94 nets and 75 references. Only R30 changed component value. PCB copper and placement are unchanged. Review includes the JSON reports and schematic. Historical mechanical and battery documents are in Review/Prior. Earlier comparison projects, 6.8 Ω simulation results and fabrication plots are excluded.

## Component decisions

| Ref | A6.3 selection | Purpose and remaining checks |
|---|---|---|
| R14 | 39.0 kΩ, Susumu RG1608N-393-W-T1 | Upper OVLO resistor. Both arms require 0603, 0.05% and 10 ppm/K. |
| R15 | 11.3 kΩ, Susumu RG1608N-1132-W-T1 | Lower OVLO resistor. Verify exact grades, procurement, ratio after reflow and drift. |
| C16 | 4.7 µF, 25 V X5R, 0805, C1779 | Added on F.Cu next to U6 OUT on pin 6. Check greater than 1 µF effective at bias. Pad centers are 2.87 mm apart, with about 0.95 mm between facing copper edges. Short ground return to pin 8 and a nearby via. |
| C12 | 4.7 nF, 50 V C0G, 0603, C338071 | Replaces 1 nF. Slows the normal startup ramp. Located on B.Cu. |
| R30 | 3.3 Ω, 1%, 0402, C3037799 | New series resistor on the U1 VBUS branch only. Check pulse rating, low-line drop and USB attach/detach. |
| C8 | 10 µF, 25 V X5R, 0805, C15850 | Replaces 4.7 µF. Check effective capacitance with DC bias, temperature, tolerance and aging. Nominal R30 × C8 is 33 µs. |
| R29 | 47 kΩ, 1%, 0402, C25792 | New CE lower arm. Existing R8 is 47 kΩ. At a 5 V rail with the enable path open, nominal CE is 2.50 V and the divider draws 53 µA. Check the 1.3 V HIGH and 0.4 V LOW logic limits with leakage, reset and thermal veto. |

D3 moved to B.Cu behind C16, with cathode on USB_5V and anode on GND. It handles negative excursions. Verify its orientation and rear clearance. TP5 (SYS_PWR) moved to X 92.85, Y 98.15 mm in KiCad front coordinates. Check probe access. C5 remains 2.2 µF at the charger. C11 remains 1 µF at the input. USB_5V still feeds the charger and U5 directly. Only R30 pad 2, C8 pad 1 and U1 pin 32 are on VBUS_U1. R30 transfers a steady high input to an unloaded U1 after the capacitor settles, so it cannot provide a DC clamp.

The JLCPCB codes are candidates. Confirm stock, ratings and the exact manufacturer's part numbers at order time. The Susumu resistor pair uses US sourcing leads. Do not substitute the original 0.1% grade in the revised ratio.

## Reading the results

The project target for a low-power USB data connection is 4.40–5.50 V at the receptacle after cable loss. At U1 pin 32 the recommended operating range is 4.35–5.50 V. At 4.40 V the entire board has only 50 mV to spend. Verify the separate Nordic source resistance limit of 6 Ω including the cable. The 3.3 Ω part is a candidate. Check surge energy and biased capacitor values.

U6 trips on the rising OVLO threshold. Its OVLO comparator must see the lower falling threshold before it re-enables the controlled ramp. An overcurrent or thermal latch can independently prevent restart. Divider accuracy cannot resolve the lack of headroom at the high end. Keep the original divider for controlled-source tests only. Never populate the study values as a fix.

## Reproduce the study

Under Simulation, run `python thresholds.py` using Python 3 to regenerate the threshold table, nominal resistor boundaries and comparator-state examples. The extrema use independent resistor errors, 60 K offset from nominal, and the TI pin leakage and threshold limits. Min/min and max/max pairs illustrate the state machine. The sheet does not specify the joint distribution. The 6.5 V state is for calculation only.

Open the .cir decks in a SPICE tool. 01 and 02 are LTspice sweep templates for live faults and startup. The fixed 03–06 decks were run with ngspice. See spice_summary.csv. For 01/02, a simulator without .step requires substituting individual parameter values. Voltages are relative to local board ground.

- 03 reproduces the supplied fault study's late trip with 3.3 Ω. It assumes 5.457074 V initially, 0.055 V/µs toward 9 V and 2.4 µs to switch decay. The 5.506 V model peak is a sensitivity result. No current trip, ideal-diode control loop, restart or true surge behavior is included.
- 04 imposes 5.00 → 5.25 → 4.40 → 5.00 V at J1, with 100 µs edges and U6 already on. The simple 45 mΩ model omits the forward regulation loop. It gives 4.385 V minimum at U1. Check the real forward drop under load.
- 05 evaluates an idealized ceiling of 4.906 V and an assumed ±8% error at 5.50 V high line. Forward resistance is set to 100 mΩ plus traces. These are budget assumptions. The decks do not simulate the MP5016 loop, startup, current limiter, reverse response or thermal protection.
- 04 and 05 force 2.4 mA at U1 and 25 → 98 → 25 mA at U3. This is a voltage-drop stress case. Separate the total J1 current and attach charge from the U3 limit when checking USB compliance.
- 06 illustrates the rejected 42 kΩ divider with a slow 5.5 → 6 V ramp, late trip and 1.2 µs delay. Its peak U1 voltage is 5.763 V despite only 17 mA peak pass current. No such divider is fitted.

Before any hardware release, validate low-line voltage, plug-in charge, startup, detach, reverse current, slow ramps, high-input fault recovery, hot plugging, short protection and temperature. Use isolated current-limited fault fixtures and representative dummy loads with the cell, MCU module and computer disconnected. Use a battery simulator for charge-path evaluation. Run system-level USB data and charge tests only after the input path is verified. See Checklist.md.

## References

- [TI TPS25947 electrical limits, timing, slew and layout](https://www.ti.com/lit/ds/symlink/tps25947.pdf)
- [TI BQ25185 logic levels and input limits](https://www.ti.com/lit/ds/symlink/bq25185.pdf)
- [Nordic recommended operating conditions](https://docs.nordicsemi.com/r/bundle/ps_nrf52840/page/recommended_op_conditions.html)
- [USB-IF electrical compliance updates](https://compliance.usb.org/index.asp?UpdateFile=Electrical)
- [R14 candidate](https://www.mouser.com/ProductDetail/Susumu/RG1608N-393-W-T1) and [R15 candidate](https://www.digikey.com/en/products/detail/susumu/RG1608N-1132-W-T1/602080)
- [TDK C12 at JLCPCB](https://jlcpcb.com/partdetail/TDK-CGA3E2C0G1H472JT0Y0N/C338071)
- [Nordic source resistance](https://docs.nordicsemi.com/r/bundle/ps_nrf52840/page/power.html)
- [Nordic absolute maximum ratings](https://docs.nordicsemi.com/r/bundle/ps_nrf52840/page/abs_max_ratings.html)
- [USB Type-C release 2.0, section 4.4.2](https://www.usb.org/sites/default/files/USB%20Type-C%20Spec%20R2.0%20-%20August%202019.pdf#page=141)
- [R30 component candidate](https://jlcpcb.com/partdetail/LIZElec-CR0402FF3R30G/C3037799)
- [MPS MP5016, equation 3 and electrical characteristics](https://www.monolithicpower.com/en/documentview/productdocument/index/version/2/document_type/Datasheet/lang/en/sku/MP5016GQH-Z/document_id/1701/)
- [TI TPS25200 fixed clamp](https://www.ti.com/lit/ds/symlink/tps25200.pdf)
