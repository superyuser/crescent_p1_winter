# Crescent P1 A6.3B-T • 10B working project

Extract the complete archive into a new folder. Open **Crescent_P1_A6.kicad_pro** in KiCad 10. The project basename, schematic and User.4 board note retain their 06C labels. The enclosing folder and root manifest identify 10B.

## USB routing and analysis

The board includes the approved J1 D− routing change and keeps the Step 08 U3 ground fill. It moves two vertices on B.Cu, leaving the top pair at 0.300 mm. The schematic, placement, vias, footprints, drill pattern, settings and mechanical assembly are unchanged.

- **Review/Crescent_Step10B.pdf** gives both copper profiles, the margin near CC1 and the routing checks.
- **Review/Step10B/Crescent_USB_Sweep.html** opens offline. The adjacent Data, Code, Checks and Inputs folders contain the field results, reproducible calculations and before/after tests.
- **Review/Crescent_Step09.pdf** covers the KiPI and ngspice results. Keep haptic startup and flash programming separate. Respect the 50 mA whole-board limit and retain all cell, power and procurement holds.
- **Review/Crescent_Step08.pdf** documents the retained ground fill. The KiPI sidecar still defaults to Split50. Step 08 and 09 are prior results on the parent PCB.
- **Checklist.md** tracks the remaining checks. Step 11 is next. This project has no fabrication release or live-cell authorization.

**History.** Review/Prior/Crescent_Step10.pdf predates the routing change. The older Review/Checks layer and geometry reports, STEP gauge and Review/Prior/Step08_baseline.sha256 record their respective baselines. For this revision use the root Manifest.sha256, Review/DRC.json, Review/ERC.json and Review/Step10B/Checks.

## 07B enclosure with 06C electronics

**25 December 2026 • Inert fit prototype • PCB fabrication and live-cell charging on hold**

Start with **Review/Crescent_Step07B.pdf** and **Mechanical/CAD/Crescent_07B.step**. The mic seat, cable relief, three keys, rear light guides, motor routing and board supports are integrated. See Mechanical/README.md for the build sequence, fit limits and regeneration instructions. Mechanical/Accessories contains the mechanical BOM, gasket profiles, placement reference and blank bench record. Only use the current Mechanical/Print_mm parts and Mechanical/Inert_gauges for 07B trials.

The 10B edit leaves the board outline, 06C schematic, project settings and procurement choices unchanged. The earlier enclosure and scripts under Mechanical/Prior_06C are historical inputs. Review/Checks/Fit.txt describes that baseline. The latest mechanical checks are in Mechanical/Checks. Use a separate project folder for this revision because the electrical file names stay the same.

## Electrical baseline from 06C

Extract the full folder. Open **Crescent_P1_A6.kicad_pro** in KiCad 10 with the bundled project libraries and standard KiCad libraries. The schematic title and the board note on User.4 identify 06C. Keep the folder separate from 06B because both use the same project basename.

## Geometry applied to the 06B project

- **U3 · BQ25185DLHR** uses CrescentPower.pretty. The ten lands changed from 0.20 × 0.75 mm on 2.20 mm row centers to 0.25 × 0.50 mm on 2.10 mm centers. Pitch remains 0.40 mm. Independent paste features are 0.20 × 0.50 mm. Pad 11 retains its 0.90 × 1.50 mm grounded copper. Its single aperture is 0.85 × 1.38 mm. Mask follows copper. All eight routed perimeter pins have a track endpoint at the new pad center. STAT1 and STAT2 remain intentionally open. The last 1.26 mm of USB_5V to pin 10 is 0.20 mm wide. A centered 0.30 mm track would leave 0.125 mm to pad 9 against a 0.15 mm rule. The new trace gives 0.175 mm, with 0.150 mm between lands.
- **J1 · HRO TYPE-C-31-M-12** uses CrescentIO.pretty. The front pair nearest the board edge now have 0.60 × 1.40 mm plated slots and 1.00 × 1.80 mm pads. Rear slots are 0.60 × 1.70 mm in 1.00 × 2.10 mm pads. All four grounded tabs have 0.20 mm nominal copper rings and no paste. The tab centers, signal pads and Ø0.65 mm locating holes stay in place. TEMP_SAFE moves from (113.70, 109.60) to (113.70, 109.30) in board mm, with the top bend at (114.40, 108.60). The adjacent shield-to-via copper gap is 0.255 mm.
- **Release review** remains open. The [TI DLH0010A example](https://www.ti.com/lit/ds/symlink/bq25185.pdf#page=30) uses 0.20 mm land width. This revision widens it by 0.05 mm for [JLCPCB’s published SMD limits](https://jlcpcb.com/capabilities/pcb-capabilities). The clearance equals the listed minimum. Verify the mask web, registration, foil and actual stencil with CAM. The [HRO drawing dated 2020-12-08](https://www.hestore.hu/prod_getfile.php?id=21618#page=2) supports the slot lengths. The existing 8.64 mm tab span differs by 0.01 mm from the recommended layout. The two locating holes are Ø0.65 mm versus Ø0.60 mm in that drawing. Retain the original contacts and check outer power and ground placement, finished hole tolerances and fit with the C165948 lot. Confirm soldering of all four tabs.
- **Verification** in Review/Crescent_Step06C.pdf and Review/Checks covers the actual KiCad exports. The ZIP contains review evidence only. No manufacturing plots, order or supplier approval are included. The 07B enclosure supersedes the earlier enclosure. Physical fit remains open.

## Procurement retained from 06B

| Ref | Exact part | JLCPCB | Decision |
|---|---|---|---|
| U1 | MDBT50Q-1MV2 | C5118826 | Keep the chip antenna. Preorder estimate 9 days. |
| MK1 | CMM-4030DT-261075-TR | C22392403 | Prototype stock only. Discontinued. Confirm the non-L suffix. |
| U8 | TLV7042DDFR | C2867856 | Keep the low-power comparator. Minimum 11, estimate 4 days. |
| R14 | RG1608N-393-W-T1 | C2093726 | Keep 39.0 kΩ, 0.05%, 10 ppm/K. Minimum 35. |
| R15 | RG1608N-1132-W-T1 | C1721078 | Keep 11.3 kΩ, 0.05%, 10 ppm/K. Minimum 35. |
| R30 | 0402WGF330KTCE | C270612 | 3.3 Ω, 1%, 0402. Pulse verification remains open. |

All manufacturer part numbers and JLCPCB codes are unchanged from 06B. The six-line buy list is byte-identical. Procurement counts below are the previous snapshot. The power, charging, enclosure and battery holds remain open.

## Before placing an order

1. Check the supplier quote and required feeder quantities. The 25 December snapshot showed 11 MK1 and 10 U7 available to order. Five boards leave more margin than ten. No inventory was reserved. Both Susumu lead times are unknown.
2. For the six lines alone, the earlier price tiers and minimums give $125.61 for five boards or $220.24 for ten. These estimates exclude excess assembly quantities, all other parts, assembly, shipping and taxes. No quantity has been committed.
3. Review Assembly/JLCPCB_review_unsent.txt for supplier questions, including U3 copper and stencil, J1 shell slots and assembly. The template is unsent.
4. Check all items in Checklist.md before release. Use a simulator for charge-path checks. The prior USB sensitivity case still reached 5.506 V on U1 VBUS against a 5.50 V operating ceiling. A resistor change preserving the nominal value does not address that issue.

## Microphone lifecycle and bring-up

[Same Sky](https://www.sameskydevices.com/product/audio/microphones/mems-microphones/cmm-4030dt-261075-tr) lists this microphone as discontinued. The selected [non-L drawing](https://www.mouser.com/datasheet/2/1628/cmm_4030dt_261075_tr-3508813.pdf) shows a 4 × 3 × 1 mm body, eight lands, and a 0.25 mm top port 1.22 mm from the short edge. Check actual orientation and gasket alignment. Pad 1 is 3 V, pad 2 is grounded, pad 3 is clock, pad 4 is data and pads 5–8 are ground.

Check rising-edge capture with 1.280 MHz and 80× decimation for 16 kHz audio. Verify input high ≥ 0.75 VDD and low ≤ 0.25 VDD, clock duty cycle 40–60%, wake-up, noise, clipping and motor coupling. The current budget should account for up to 0.75 mA at the stated datasheet test conditions.

The [manufacturer’s proposed successor](https://www.sameskydevices.com/product/resource/cmm-4030dt-261075l-tr.pdf), CMM-4030DT-261075L-TR, specifies 1.3–4.8 MHz in normal mode and 150–900 kHz in low-power mode. The present 1.280 MHz clock is in neither range. Keep the L suffix out of this BOM. Review timing, supply filtering, sample rate, response and sourcing for a future revision.

## Where to look

- Assembly/Crescent_06B_Buy_List.csv contains just the six selected lines for estimating. Assembly/Design_BOM.csv has 67 references. Assembly/Sourcing_47.csv lists all 47 MPNs, including hand-wired M1. A blank quantity or lead time means unknown or inapplicable. The dated stock table is the purchasing reference. Unchanged KiCad fields may contain older snapshots.
- Assembly/Placement_mm.csv is the raw KiCad export for 66 placements. Check rotation, side, assembly preview and required through-hole work before preparing any production upload.
- Review/Schematic.pdf and Review/Checks/Connectivity.xml were exported from the 06C electrical baseline. Review/Checks/Net_changes.txt summarizes checks. Layer_comparison.csv records plot comparisons. The bare PCB STEP, fit blank STL and PCB solid in the populated STEP now include the longer slots. Refer to Mechanical/Prior_06C for that revision. The model is a simplified gauge.
- Simulation/Step06B contains the R30 screen. Review/Prior, Review/Crescent_Step04.pdf and the earlier simulation cases are retained for design history. Their part selections and procurement requests are superseded where they differ.
