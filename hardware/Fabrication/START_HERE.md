# Crescent P1 21F · Three assembled prototypes

28 December 2026 · Main board plus separate F1 antenna artwork

**Target exactly 3 finished assemblies. Use the 21F rigid Gerber ZIP to include the star stamp and Bubble signature.** Extract this package once. Use the three files under **Rigid** for the main order. Keep the Gerber ZIP intact. The BOM and CPL each describe a single board. JLCPCB applies the assembly quantity. Confirm the final count in finished boards if panelization is proposed.

| Main order | File | Check |
| --- | --- | --- |
| PCB | Crescent_P1_21F_Rigid_Gerbers.zip | 4 copper layers, mask, paste, legend, single outline and two drill files |
| PCBA | Crescent_P1_21F_BOM.csv | 46 unique order codes, U1 and U8 included |
| PCBA | Crescent_P1_21F_CPL.csv | 29 top + 37 bottom per board, 198 placements across three |

## Check both markings

Look for **✦ P1 ✦** above **DEC ’26** below the left hole, opposite **Bubble** above MK1. Both marks are in the front silkscreen Gerber. The 21E BOM and CPL contents are unchanged and the supplied copies have 21F filenames. The separate F1 antenna geometry is unchanged. The design and measured clearances are in **review/Signature.md**. The reference drawing shows the nominal Gerbers.

## Order settings

- Single design, 38.80 × 33.25 mm, FR-4, four layers, nominal 1.6 mm, JLC04161H-7628. Confirm this stack with CAM, 1 oz outer and 0.5 oz inner copper. Green mask, white legend and ENIG.
- Standard PCB assembly on both sides. Start with PCB Qty 5, one design, Single PCB. Use PCBA Qty → Custom Qty 3 for a one-up panel. Confirm that the quote counts finished boards. Confirm the cost and handling of any spare blanks. Have the vendor propose rails, fiducials and panelization for the small routed profile.
- Preserve the central opening, narrow tips, antenna edge and USB overhang. Confirm 90 Ω differential ±10% on uniform L1 sections over L2, both gap settings. See DFM_request.txt for the draft CAM questions.

## Walkthrough
1. Sign in to JLCPCB. Check MK1, U1, U8 and U7 in Parts Manager before committing to the order. For a shortage, use Order Parts and the Parts Calculator for three assemblies, allowing for attrition and minimum buys. Use Add to My Part Lib for any parts you need to secure. Recheck cost and lead time before paying for components. Wait for purchased parts to be available in My Parts Lib before submitting the assembly order.
2. Choose Standard PCB/PCBA and upload only the rigid Gerber ZIP. Confirm dimensions before rail additions. Choose the settings above, Specify Stackup → Yes, JLC04161H-7628 with no suffix, and Confirm Production File → Yes. Choose the 0.30 mm minimum via drill class. All 94 vias have 0.60 mm pads. The layout requests tenting on both sides. Ask CAM for review if tenting is unavailable. Include the USB impedance targets from DFM_request.txt with the controlled impedance request.
3. Switch on PCB Assembly in this same quote. Choose Standard, Both Sides, Custom Qty 3, Edge Rails/Fiducials added by JLCPCB. The minimum Standard handling size is 70 × 70 mm. Ask for one board per carrier and depaneling. If the number counts panels, verify the finished-unit total with JLCPCB before ordering. Do not scale the outline. Choose Parts Selection by Customer with all fitted items supplied and assembled by JLCPCB. Choose Confirm Parts Placement → Yes and Do not confirm automatically where available. Keep the separate stencil order off.
4. Check the top and bottom artwork, proceed to the BOM and CPL upload and click Process BOM & CPL. Resolve every unmatched or short item. The quantity check is 87 top and 111 bottom for three assemblies. Never upload review/Sourcing.csv as the BOM. Use Placement.html for orientation. Review special instructions in DFM_request.txt and send the relevant main board notes to CAM. Review Quote & Order and the cart for quantity, fees and lead times. Check the engineer’s files in Order History before authorizing production.
5. Check the production preview of the top legend. Check both four-point stars, the apostrophe, and the openings in the letters and digits. Keep order codes away from both marks. Quote the bare NFC flex separately.

## Match these parts exactly

| Ref | Part | JLC code | Per board | Three boards | Check |
| --- | --- | --- | ---: | ---: | --- |
| R14 | RT0603BRD0739K2L | C861369 | 1 | 3 | 39.2 kΩ, 0603, 0.1%, 25 ppm/K |
| R15 | RT0603BRD0711K3L | C861088 | 1 | 3 | 11.3 kΩ, 0603, 0.1%, 25 ppm/K |
| U1 | MDBT50Q-1MV2 | C5118826 | 1 | 3 | JLCPCB to source and fit the chip antenna variant |
| U8 | TLV7042DDFR | C2867856 | 1 | 3 | JLCPCB to source and fit the DDF package |
| MK1 | CMM-4030DT-261075-TR | C22392403 | 1 | 3 | End-of-life stock, exact non-L version |
| U7 | DRV2603RUNR | C75424 | 1 | 3 | Confirm available count after placement loss |

The sourcing snapshot showed about nine days for U1 and four for U8, with a minimum purchase of 11 for U8. Ask for simultaneous sourcing. Confirm actual lead times, minimums, attrition and MK1 lot condition before payment. Procurement starts only when arranged with the supplier. These are component estimates and exclude manufacturing and transit. No inventory has been reserved.

## Review before release

1. Compare all references with **review/Sourcing.csv**, a planning table for three boards before attrition. Upload the BOM from **Rigid** only. Confirm no silent substitutions, skipped parts or duplicate reference rows.
2. Use the interactive **Placement.html** beside the vendor preview. Inspect U1 antenna end, MK1 top port, IC pin 1, Q devices, D1–D3 cathodes, J1 and J2. The placement uses normalized KiCad angles. Confirm the vendor's actual pad mapping and bottom-side rotation.
3. The J2 center correction of 0.45 mm is already applied. Check three leads and both anchors, then verify the keyed harness pinout. J1 requires four soldered shell slots. Check U3 mask dams, U6 and U7 corner lands and paste. Leave C17 and C18 empty for NFC tuning. Their four paste flashes have been removed from the upload stencil.
4. Read **review/USB.md**. The near-cutoff 9 V fault model reaches 5.540 V at U1. If staying within 5.50 V in this case is required, resolve the input protection before release. For initial bench work use controlled 5 V power and keep the cell disconnected. Pack, interlock and charge-path testing are outstanding.

JLCPCB fits every scheduled main-board placement, including U1 and U8. The wire-ended M1 motor, pack harness, NFC leads on TP10/TP11 and ferrite remain mechanical or hand assembly work. Keep the commissioning checklist with the prototypes.

## Separate bare flex

Use **Flex/Crescent_F1_21F_Gerbers.zip** as its own 18 × 10 mm one-sided FPC order. Select 25 µm PI core, 0.07 mm finished, 18 µm copper (0.5 oz), yellow coverlay and ENIG 1 µin. F.Mask defines coverlay openings. No second copper, drilling, shield, stiffener, backing adhesive or assembly. The Laird MHLL6060-300 backing is separate. Keep its A1 notch and A2 window off the flex artwork. Plan one coil per pendant plus supplier minimums. Verify coverlay registration and inspect for shorted turns.

[PCB quote](https://cart.jlcpcb.com/quote) · [BOM format](https://jlcpcb.com/help/article/bill-of-materials-for-pcb-assembly) · [CPL format](https://jlcpcb.com/help/article/pick-place-file-for-pcb-assembly)
