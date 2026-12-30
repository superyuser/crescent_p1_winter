# Crescent P1 • 20C • NFC lid and service loops

**Prototype mechanical revision of 20B, 28 December 2026.** The main board and flex copper are unchanged. The new front seat, ferrite cuts, guide and lead routing require a physical assembly trial. This package has no fabrication, charging or firmware release.

## Start here

- Open **Crescent_20C_motion.html** offline. Slide from closed to 6 mm and switch between the two leads. **Crescent_NFC_20.html** shows placement, tuning and the phone workflow.
- For the entire assembly open **NFC/CAD/Crescent_20C_fit.step** or **NFC/CAD/Crescent_20C_open_6mm.step**. The open model removes both screws. For parts use **Mechanical/CAD** and **Mechanical/Print_mm**. The old 07B front is a historical input only.
- Open **Crescent_P1_A6.kicad_pro** in KiCad 10. Look at schematic panel 18, search TP10 on the PCB and show User.5 (NFC.20C) for the closed assembly projection. Open **NFC/Flex/F1.kicad_pcb** separately for the spiral, User.1 ferrite cut and A1 relative STEP reference. Keep the extracted folders together.
- Read **NFC/Flex/Build.md** before cutting or bonding parts. Record trials in **NFC/Checks/Service_trial.csv** and **NFC/Checks/Bench_record.csv**. See Checklist.md for release holds.

The intended interaction is a tap against the key side of the powered pendant, followed by user confirmation on a phone. The nRF52840 emulates a Type 2 tag and opens a temporary connectable BLE advertising window. NFC carries a link. BLE carries the connection. Power is required for this workflow. No separate NFC controller, harvested-power function or shell penetration is planned.

## 1. Review the hardware

| U1 on Raytac MDBT50Q-1MV2 | KiCad net | Shunt to GND | PCB landing | Flex |
| --- | --- | --- | --- | --- |
| 52, P0.09 | NFC1 | C17 | TP10 | A1, outer |
| 54, P0.10 | NFC2 | C18 | TP11 | A2, inner |

Both caps are DNP in the assembly data pending measurement. Populate an equal C0G pair before assessing radio performance. The hand pads have no paste apertures. Relative to 10B, only the SWDCLK dogleg at pad 53 changed among existing routed signals. The 78 earlier footprints, outline, USB traces and main-board rules are retained. Check SWD attach, program and verify again with F1 fitted.

The flex has a continuous winding with low DC resistance. A1 and A2 share one net on the loose flex, while TP10 and TP11 are independent on the unpopulated main board. Never short them with a jumper. Avoid copper fills, shields or a second copper layer on the flex. KiCad shows the usual two outer layer names, with all traces and pads on F.Cu and no B.Cu geometry. Select the JLCPCB one-sided 0.07 mm polyimide option with 18 µm copper, yellow coverlay and ENIG. Confirm the one-sided artwork and panelization with the shop. The layer sum used for CAD is 0.0705 mm. Inspect turn separation optically, as a same-net copper bridge can bypass turns and still pass a continuity check.

## 2. Fit and service limits

| Feature | 20C nominal geometry in mm |
| --- | --- |
| Body | Ø42.00 × 15.85, 16.34 including keys, Ø14.40 opening |
| Front crown | +0.45 locally, 1.00 roof and 18.50 × 10.50 seat |
| F1 and installed backing | 0.2105 stack including both adhesives, 1.1293 from U1 |
| Wire routes | TP10 to A1 17.495, TP11 to A2 27.308 centerline lengths |
| Service | 0–6 straight +Z lift, screws removed, upper and lower legs roll at R1.3999 |
| Sampled rolling bend to board | 0.270 minimum, Ø0.160 leads |
| Lead pair | 0.990 minimum surface separation |
| Fixed guide | 0.120 wire to floor in bonded channel, 0.210 guide to U1 |
| Guide adhesive footprint | 0.200 to nearest via copper, 0.610 to nearest front pad box |
| Other checks | 0.340 to C8 at the five solid checks, 0.410 crown to moving key, 1.593 keeper to NFC |

See **Crescent_20C_motion.html** for the two rolling bends. Sensitivity.txt records a separate study with each free length varied by ±0.20 mm. Shortening lead 1 by 0.20 brings its rolling bend to 0.205 from its lid stake at the tightest sample. The lead paths follow a defined shape in both directions. Actual wire may spring out, buckle or load a pad. Limit the first trial to level travel in a fixture with the board unpowered and an inert pack. Stop on tension, rubbing or unexpected resistance. Do not use the screws to pull a lid down. Check the guide floor and adhesive buildup before ordering other parts.

The closed STEP has nine intentional wire intersections with solder and strain relief and zero unexpected NFC intersections above 10⁻⁶ mm³. Mechanical.txt records the STEP readback. Motion.csv and Motion.txt report samples every 0.05 mm each way. The smallest sampled distance outside bonded zones is 0.081 mm at the edge of the soft A1 stake. Closure_20C.txt covers five solid wire positions and rigid swept bounds. Unchanged interfaces use the 07B checks. See Key_sweep_NFC.csv for the 81 moving-part samples. None of these results include as-built tolerances.

## 3. Tune before evaluating range

Measure the isolated loop and intended leads at the main board connection plane with an impedance analyzer or de-embedded fixture near 13.56 MHz in the assembled geometry. Keep the IC disconnected from that measurement. Record L, series resistance, Q and stack details. Start with the same capacitor on both sides using Nordic’s matched network equation.

    C_each = 2 / ((2π × 13.56 MHz)² × L_loop) − C_pin − C_stray

Use SI units or enter μH and pF in the HTML calculator. Subtract the parasitic capacitance of one side only. The loose geometry estimate of 1.3804 μH assumes a simplified return and excludes ferrite, nearby metal and the actual lead pair. With an illustrative 6 pF combined parasitic per pin, this yields about 194 pF each. This is a calculation example, not a purchasing value. See NFC/Checks/tuning_sweep.csv for alternatives. Check the assembled resonant response with a weakly coupled probe. Increase equal caps if resonance is too high, reduce if too low. Confirm NFC voltage limits and range on the target hardware. Keep the same lid, ferrite, leads, insulation and pack for final tuning.

## 4. Test the phone interaction

Read **NFC/Firmware/README.md**. Start on a Nordic DK with its supplied antenna. Separate message reading, discovery and encrypted BLE read tests. Then repeat on the custom hardware after reviewing the board port, power limits, SWD and tuned coil. Record tap success from both phone platforms, with normal phone cases, at multiple orientations. Retest BLE signal and packet delivery with and without the coil. Check SWD and radio coexistence, audio noise and the current budget during recording and tap setup. An NFC field alone is never proof of ownership.

## File status

The main ERC, DRC including schematic parity, and separate flex DRC ran in KiCad 10.0.8 under the recorded exclusions. See NFC/Checks/Against_20B.txt for artwork and geometry comparisons, and Coil_estimate.txt for the same-net winding check. NFC/Flex/Build.md gives the regeneration sequence.

Assembly/Design_BOM.csv and NFC/BOM_delta.csv describe the trial. The 20B placement export remains applicable. The existing vendor lists, 07B mechanical archive, parent simulations, firmware test NDEF.txt, Against_10B.txt and earlier review files retain their original scope. No thermal, RF, wire fatigue or adhesive strength qualification is included. Confirm the current materials, wire and part tolerances with suppliers.

## Reference documents

- [JLCPCB single-sided FPC, 25 µm base and 0.5 oz copper](https://jlcpcb.com/capabilities/flex-pcb-capabilities/)
- [Laird MHLL6060-300, installed thickness D](https://www.laird.com/sites/default/files/2025-01/MHLL6060-300.pdf)

- [Raytac MDBT50Q-1MV2 version L, pin table and NFC application circuit](https://www.mouser.com/datasheet/3/1361/1/nRF52840_MDBT50Q_1MV2_MDBT50Q_P1MV2_Ver.L_spec.pdf)
- [Nordic nRF52840 specification v1.8, section 6.14, p. 217](https://docs-be.nordicsemi.com/bundle/nRF52840_PS_v1.8/raw/resource/enus/nRF52840_PS_v1.8.pdf#page=217)
- [Nordic Type 2 tag emulation](https://github.com/nrfconnect/sdk-nrfxlib/blob/main/nfc/doc/type_2_tag.rst)
- [Apple background NFC reading](https://developer.apple.com/documentation/corenfc/adding-support-for-background-tag-reading)
- [Android NFC dispatch](https://developer.android.com/develop/connectivity/nfc/nfc)
