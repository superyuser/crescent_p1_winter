# Crescent P1 • 20C enclosure

Use **CAD/Front_20C.step**, **CAD/Rear_07B.step** and **CAD/Twin_guide_20C.step**. Their mesh copies are in Print_mm. The guide has its own centered origin on the bottom face. Its installed placement and the strain relief are shown in **../NFC/CAD/Crescent_20C_fit.step**. For service, view **../NFC/CAD/Crescent_20C_open_6mm.step**. The shell_and_board file omits the NFC additions. See **../NFC/Flex/Build.md** for the assembly sequence, measurements and 20C regeneration.

The round shell remains Ø42.00 with the Ø14.40 opening. The lid rises locally to Z 13.20 and has a 1.00 roof over the NFC seat. Body height is 15.85, up 0.45. The tallest keys remain at Z 13.69, giving 16.34 overall. Use the raised lid with the 20C harness. The old flat lid has different clearance.

**Scope of inherited records.** Baseline_07B preserves the earlier front and original STEP input. Source and the checks except Mesh_20C.csv below this folder describe 07B. The 20C calculations and reports are in ../NFC/Tools and ../NFC/Checks. Placement_reference_mm.dxf and the gauges omit the NFC assembly. Use the 20C DXF in ../NFC/CAD for the backing.

## Retained 07B hardware and trial procedure

- Make one front, one rear, one of each key, three keepers and one guide. Use an accurate insulating polymer process. Trial the bores and threads in the intended material. Small guides, shaft fits, thin webs and stopped holes may require machining or reaming after printing. Do not scale the whole case to correct a bore. The coupon holes from the notched end are Ø1.13, 1.25, 1.50, 1.84, 2.10 and 2.24.
- Accessories contains the mechanical BOM, a blank bench record and four 1:1 Cut files in mm. Their closed contours include part quantities and omit tool compensation. Placement_reference_mm.dxf gives plan references only. Its nominal circle, motor envelope, tape, pack, hardware and projected wires occupy different layers. Use the STEP for actual faces and heights.
- Inert_gauges contains two stack blocks and a simplified board gauge. The gauge has U8, U3 and U2 blocks and a mic sight hole. Flip the printed gauge about X so the blocks face the tray. It omits the real switches, mic body, connectors and other hardware. Never drill the PCB using the witness. Remove the keys, keeper rings and acoustic seal for a gauge-only trial. Test buttons and seal on a real unpowered populated sample.
- Prior_06C preserves the inputs for regeneration. Its original trial shells, motor routes and assembly are historical. Ignore those files when producing 07B. The prior component table describes the baseline. This revision models MK1 and the three switches separately as described below.
- Coordinates use the outer circle center as origin. +Y points to the opening, +Z toward the keys. KiCad XY = (100 + X, 100 − Y). The PCB spans Z 6.8500 to 8.4602. The exterior spans −2.65 to 13.20 with keys up to 13.69 in 20C. The Ø14.40 opening is centered at (0, 8.40).

## Prepare and fit the lid

1. MK1 is the exact non-L CMM-4030DT-261075-TR. Its 4 × 3 × 1 case, 0.05 solder stand-off and shallow top-port witness replace the older oversize clearance box. Center the Ø1.50 bore on (13.912, 4.360), toward pin 7. The Ø3.20 boss has a Ø2.24 recess 0.22 deep. The installed acoustic gasket spans Z 9.5102 to 10.7502. Center the Ø2.00 OD × Ø1.10 ID ring, 1.50 free with adhesive, on the seat. The nominal radial margin around the Ø0.25 port is 0.425 and the nearest package edge leaves 0.22 land. Both shrink with registration error. Keep the duct and port clean. Verify surface contact, foam load and recovery, and leakage before acoustic tests. The design has no ingress rating.
2. Match one, two and three dots to SW1 REC (−13.83, 4.41), SW2 MARK (−14.91, 0.81) and SW3 BAT (−11.55, −9.41). The modeled B3U-1000P uses a 3.10 × 2.60 body envelope up to 1.25 above the PCB and a Ø1.50 plunger up to 1.65 including assumed solder. Insert each cap from outside. Dry-fit the Ø2.95 OD × Ø1.94 ID × 0.40 keeper over the Ø1.80 shaft. Confirm free sliding in the Ø2.10 guide. Use a removable 0.36 spacer under the cap head and seat the keeper flush on the inside. Bond only the keeper to the shaft. Keep the lid and guide free of adhesive.
3. Measure before cycling. At the upper keeper stop the tip is at Z 10.2602 and the nominal plunger at 10.1102. A 0.15 gap plus 0.15 pretravel predicts a 0.30 click, with a cap stop at 0.36. This leaves 0.06 additional travel for the nominal sample. **Allowable overtravel is unverified.** A switch with 0.35 pretravel could miss by 0.14 at this gap. A shorter pretravel can impose excessive travel. Free play can cause rattle because the switch only returns the key while in contact.
4. For each switch, measure the unpressed plunger height from the board and the displacement to electrical closure. Keep a positive rest gap under the measured assembly tolerances. Target tip Z = actual board top + actual plunger height + desired gap. Target cap stroke = gap + actual pretravel + only a verified permissible extra travel. Edit the corresponding cap nose and stroke in Source/design.py and recheck the actual build. Use the revised stroke as the assembly spacer. If allowable travel and tolerances do not overlap, use a compliant actuator and revalidate before release. Verify unpressed continuity is open, full release, off-axis operation and freedom of movement in all orientations. Keep loose parts out of wearable use.

## Rear hardware and routing

1. Fit polished clear Ø1.00 rods in the Ø1.13 bores. D1 red is at (−14.40, −3.50). D2 green is at (−13.84, −7.20), 0.18 toward −X from its LED center. Each rod spans Z −2.65 to 5.50 with a 0.30 air gap. Retain at the outer rim with compatible adhesive. Avoid wicking onto optical faces. Verify separate illumination, side leakage and rear visibility before fixing the finish.
2. Place the VZ3TL2B3120034P body center at (−16.57, 0.15, 3.45). Rotate the axis to 79.90° counterclockwise from +X so the rotor points toward +Y. A 2.80 × 7.00 × 0.20 installed PSA strip sits under the stationary sleeve. The 4 × 4 × 8.70 box and 3.60 × 3.60 × 5 swept rotor box are envelopes. Verify actual sleeve shape, tape contact, runout, vibration retention and noise on a sample. Keep loose material away from the rotor.
3. Stack the positive lead below the negative one, at Z 2.55 and 4.35 on exit. Follow Checks/Motor_wire_1_mm.csv and Motor_wire_2_mm.csv from the end of the exit stub to the solder envelopes. Paths are 13.884 and 12.919 long, or 15.684 and 14.719 including 1.80 exit allowance. Trial Ø0.55 wire and minimum modeled R0.95 require supplier and assembly confirmation. These are routed lengths only. Establish strip length, service allowance, bend radius and restraint from the sample. Check for movement into either guide or the battery.
4. Fit the inert harness on the exposed PCB before lowering it. J2 contacts 1/2/3 are P+, P− and NTC. Trial lengths are 23/21/19 ±0.5 from the pack wrap to the plug housing. The proposed exit at Y −1.55 and Z 1.80 has X values 7.10/8.10/9.10. Confirm with the pack vendor. The Ø0.55 wires use a tight R1.75 U-turn, leaving only 0.275 to the tray. Increasing to R2.00 consumes 0.50 of height. Check the actual crimp straight length, strain, pinout and pinching.
5. Use the 22 × 10 × 7.00 and 7.20 inert stacks **one at a time**. The first includes the seat, 6.00 protected pack, provisional 0.60 growth allowance and 0.15 film. The second adds 0.20. Do not add any layers twice. Check U8 clearance without compressing the stack. Vendor confirmation of maximum dimensions and growth is still open.

## Clamping and connector access

- At H1 and H2 (±12.50, 11.60) use M1.6 × 0.35 screws, length 8 under the head. Each Ø1.84 lid bore has a Ø3.65 counterbore 1.40 deep. Finish the Ø1.25 pilots using a suitable bottoming tap before adding electronics. The 4.35 blind pilot leaves 0.85 beyond nominal 3.50 penetration. Confirm thread runout, usable engagement, screw tolerance and torque on a sample. The CAD shows thread core only. Test the boss before applying any clamping load.
- Install compliant rings on the lid columns, compressed to 0.20. Support the board on rear bosses plus Ø1.36 at (−11.45, 0.04) and Ø1.80 at (±9.20, −15.94). At the latter two use Ø1.60 compliant upper pads, installed at 0.30. All rear contacts share the board plane. Check coplanarity, movement, pad compression and bending at the switches, plug and mic. Use insulating material and inspect the solder mask. No clamping load should pass through the pack.
- J1 points at −20° from +X. At the connector the revised outer lip is at local X 19.78 and the inner surface at 19.35. The remaining flat wall is 0.43. Keep the thin lip supported during finishing. The 8.10 high relief, centered at Z 5.22, has R0.40 entry edges. Test full latch and seating with both cable orientations. Inspect for cracks and board displacement. The cable gauge models the external shoulder only.

## Historical 07B evidence and regeneration only

Checks contains measured pair gaps, volume intersections, closure positions, support seating, wire centerlines, cable cases, key travel and mesh results. The pad screen measures to bounding boxes on the relevant face and to via copper. It excludes each mounting hole at its own clamp ring. It omits mask expansion, fab error, material forces and warpage. The 0.05 USB comparison is a design reference. Zero measured distance can mean contact or interference. Review volumes separately. No force, lifetime, RF, acoustic or optical simulation is implied.

Run from Mechanical/Source in a separate working copy with Python, CadQuery 2.7.0, NumPy, SciPy and ezdxf. The generator reads Prior_06C. It writes into a new Crescent_07B_Enclosure directory under the working directory. Run the following in order.

    python -B design.py
    python -B verification.py
    python -B prints.py
    python -B travel.py
    python -B closure.py
    python -B seats.py
    python -B accessories.py

Optionally run supports.py with KiCad 10's Python and pcbnew. The checks encode 07B acceptance cases. Update the geometry, test displacements, part print origins, templates and support coordinates together when changing nominal dimensions. The included STEP and meshes are ready to inspect without these dependencies.
