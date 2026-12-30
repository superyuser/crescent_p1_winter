# F1   /   Crescent 20C

**Custom 18 × 10 mm NFC flex, ten turns.** The lid has a raised seat. Cut the A1 notch and A2 window in the Laird backing only. Keep the flex continuous. All dimensions below are in mm unless stated.

## JLCPCB prototype specification

Select **1-layer FPC, 25 µm polyimide, 0.5 oz copper, 0.07 mm finished, yellow coverlay, ENIG 1 µin**. Use no rear copper, stiffener, ground shield, EMI film, back adhesive from the fab, vias, paste or silk. Obtain a panelization proposal for this small part. Keep support tabs and panel rails outside the finished profile. Keep A1 and A2 accessible and check any supplier edits in CAM before fabrication.

KiCad 10 uses two logical outside layers. B.Cu and B.Mask have zero thickness and are empty. F.Mask describes coverlay openings. Use only **F.Cu, F.Mask and Edge.Cuts** for FPC artwork. KiCad's automatic Gerber job reports two layers, so omit that metadata and explicitly specify one layer. Review as a single-sided flex with the fabricator. No manufacturing package has been released.

| From the lid toward U1 | Thickness | Installed Z range | Representation |
| --- | ---: | --- | --- |
| Insulating transfer adhesive | 0.0500 | 12.1500–12.2000 | Installed design allowance |
| PI substrate | 0.0250 | 12.1250–12.1500 | F1 dielectric |
| Etched copper | 0.0180 | 12.1070–12.1250 | F.Cu spiral and lands |
| Yellow PI and adhesive | 0.0275 | 12.0795–12.1070 | F.Mask, 12.5 + 15 µm |
| Laird MHLL6060-300 | 0.0900 max | 11.9895–12.0795 | Cover tape and adhesive included, liner off |

The JLCPCB option is nominally 0.07. The modeled sum is 0.0705, giving 0.2105 for the installed stack. Count Laird's adhesive once. Check actual plating, adhesive squeeze, thickness and flatness. See NFC/BOM_delta.csv.

## Front lid and film orientation

1. Work with a dummy cell and no power. In the assembly, +Y points to the opening and +Z to the key side. Board KiCad XY = (100 + X, 100 − Y). The new lid crown is 20.20 × 12.20 with R1.50 corners and R0.32 top edges. The inner seat is 18.50 × 10.50 R0.65 with R0.11 at the ceiling. Center both at (+0.50, −6.30). Measure the 1.00 roof and the nominal 0.25 flex edge allowance per straight side.
2. Open NFC/Flex/crescent_p1_winter_F1.kicad_pcb with User.1 (Laird.Cut) and User.4 (F1.Notes). A1 owns the backing STEP reference. View the loose part with F.Cu facing you and A1 near upper left. From the KiCad corner (100,100), u goes right and v down. Flipping about X to face the board maps the flex to assembly (−8.50 + u, −11.30 + v).
3. Sample-cut **NFC/CAD/Laird_MHLL6060-300_20C.dxf** at 1:1. Ordinate is up from the lower left in this file. View the **cover tape side** with adhesive away. Mirror if working on the liner. Confirm with a paper overlay. The OUTER_CUT includes the open A1 corner notch, 2.20 from the left × 1.70 from the top with an R0.35 inside corner. The single INNER_CUT is 2.20 × 1.80 R0.35 at (5.15, 5.65) in DXF coordinates. The backing covers 172.19 mm². The two 1.14 × 0.80 FPC openings remain intact.
4. Trial the harness and solder the flex ends with the sheet off. Thread the **free board end of A2** through its window before laminating. A1 exits via the notch. Bond the backing adhesive to the coverlay with the cover tape toward the PCB. Support the joints while handling. Verify full insulation over turns, intact backing, and joint projections within 0.30 of the coverlay. Bond the plain PI side centrally to the lid seat with 0.05 film. No bare lead should cross any winding.

## Two fixed ends and a rolling bend per lead

Use flexible insulated wire, **0.160 maximum outside diameter**. Confirm the wire supplier's bend and cycle limits at the measured OD. The tightest fixed jog is R1.394 and moving bends are R1.400 on the wire centerline. Substituting a larger gauge, insulation or bend radius requires a new clearance check.

| Lead | PCB end XY | Lid end XY | Rolling plane X | Modeled path |
| --- | --- | --- | ---: | ---: |
| 1 | TP10 (−9.20, −12.36) | A1 (−7.50, −10.60) | −7.50 | 17.495 |
| 2 | TP11 (−9.20, −13.64) | A2 (−3.35, −6.95) | −6.35 | 27.308 |

These are centerline distances between CAD endpoints. Measure cut and strip lengths on a forming fixture with the actual solder overlap and anchors. Keep the extra length inside the shaped loops. An additional uncontrolled loop can hit C8 or the seam.

1. Fit the dielectric **Twin_guide_20C** on the PCB before routing the wires. Its local datum is the bottom face center. Place that point at (−6.925, −9.41, 8.5102) over 0.05 insulating transfer film. Align grooves along Y. The guide is 2.33 × 1.17 × 0.50 with two 0.62 wide × 0.40 deep open grooves on 1.15 pitch. Trial the 0.10 floor on a coupon. If it cannot be made consistently, laminate dielectric rails on film to the same dimensions and recheck. Maintain the 0.21 nominal side gap to U1. The guide film has 0.200 and 0.205 nominal clearance to the two nearest via rings. See Guide_land.txt.
2. Refer to **NFC/CAD/Leads_mm.csv** for closed centerlines and **Service_paths_mm.csv** at 0.5 increments. Indices start at the main board. Support both parts in a jig before soldering the board ends. Verify tool access on a dry build with the board out of the tray. Keep the modeled TP joint within 1.02 × 0.76 × 0.40. Support the board until the enclosure is secured.
3. Route toward +Y through the guide at Z 8.8102, roll upward, then return toward −Y at Z 11.6100 plus lift. Lead 1 goes directly to the A1 jog. Lead 2 turns 180° at R1.50 centered on (−4.85, −9.56) in the lid plane and heads toward +Y to reach A2. Keep both runs parallel in the rolling zone. The paired legs in a top view occupy different heights.
4. Fixture both wires. Restrain their **fixed tails only** using small compliant dielectric adhesive beads. Meter each bead and confirm compatibility on coupons. Do not bond the bend or let solder wick into the free span. Test retention on the actual Laird tape. Verify the pad and backing remain unloaded while the bends move. The shapes below are clearance envelopes.

| Stake | Center XY | X × Y | Installed Z closed |
| --- | --- | --- | --- |
| PCB 1 and 2 | (−7.50, −9.41) and (−6.35, −9.41) | 0.54 × 0.85 each | 8.6102–9.0202 |
| A1 | (−7.50, −9.12) | 0.64 × 0.52 | 11.4300–11.9895 |
| A2 | (−3.35, −8.50) | 0.64 × 0.60 | 11.4300–11.9895 |
| A2 return | (−6.35, −9.00) | 0.64 × 0.76 | 11.4300–11.9895 |

## Opening and closing trial

With both screws removed and the PCB held in place, lift the front **straight along +Z**, keeping it parallel. A 6 mm stop is the limit of the study. Full lid removal, tilt and side translation are outside this model. The nominal model keeps each wire's length constant. For lift h, both tangencies move by h/2 along −Y, from Y −5.50 on lead 1 and −4.95 on lead 2. Each leg gives up 3 mm at full lift. On closing the wire must return toward +Y without catching C8.

1. Start with the open fixture, verify the lead shapes and take a magnified photo of the fixed tails. Lower through 6, 4.5, 3, 1.5 and 0 mm. Pause at each height. Inspect the guide, C8, joint exits, key 3 and rim. Reverse slowly, recording the natural return path. Stop on tension, flattening, a loose guide, contact outside the bonded areas or visible lid resistance. Never draw the lid down with screws.
2. Repeat after curing the adhesive, without guiding the wires by hand. Inspect for witness marks, bulging, cracked insulation, lifted copper, movement of the stakes or ferrite, and kinks. Check continuity of the isolated winding and leads before and after. Check every key and verify the seam seats freely. Record measurements and photos against **NFC/Checks/Service_trial.csv**. Any interference or load on a termination calls for a revised route and another trial.
3. Tune the assembled antenna with its actual leads, guide, backing, lid and representative pack before selecting C17/C18. Retest NFC and BLE. A physical trial and the relevant supplier limits are needed before claiming service life.

## Scope and regeneration

Motion.txt and Motion.csv describe 121 heights in each direction, sampled along each centerline at ≤0.025. Per pose, allow up to 0.0125 per lead for nearest-point sampling. The closed and fully open STEP models were read back. Closure_20C.txt includes solid distances at five heights. The model enforces the same curve on return. It excludes material springback, uncontrolled slack, buckling, adhesive creep, wire fatigue, pad loads and manufacturing tolerances. The smallest sampled gap at the A1 stake boundary is sensitive to bead size. Guide-floor spacing lies in the fixed section of the lead. The assembly fit remains provisional.

**Free-length sensitivity.** The motion model was also tested at 25 heights with each free length varied by −0.20, 0 and +0.20 independently. All nine combinations had clear paths. With lead 1 shorter by 0.20, its rolling bend comes within 0.205 of the A1 stake at the closest sample. See Sensitivity.txt. These probes assume the same rolling radius and regular shape. They establish no wire-cut tolerance.

### Rebuild on a separate copy

From the project root, use KiCad CLI 10.0.8 and Python with NumPy, SciPy, CadQuery 2.7 and ezdxf. The first command exports copper only. Run the remaining commands in order. Use a copy since these replace generated geometry and check data.

    kicad-cli pcb export step -f --no-board-body --no-components --include-tracks --include-pads --no-extra-pad-thickness --fuse-shapes --user-origin 100x100mm -o NFC/CAD/F1_Cu_local.step NFC/Flex/crescent_p1_winter_F1.kicad_pcb
    python NFC/Tools/winding.py > NFC/Checks/Coil_estimate.txt
    python NFC/Tools/build.py
    python NFC/Tools/fit.py > NFC/Checks/Mechanical.txt
    python NFC/Tools/motion.py > NFC/Checks/Motion.txt
    python NFC/Tools/sensitivity.py > NFC/Checks/Sensitivity.txt
    python NFC/Tools/closure.py > NFC/Checks/Closure_20C.txt
    python NFC/Tools/meshcheck.py
    kicad-cli sch erc --exit-code-violations -o NFC/Checks/Main_ERC.txt crescent_p1_winter_21F.kicad_sch
    kicad-cli pcb drc --schematic-parity --exit-code-violations -o NFC/Checks/Main_DRC.txt crescent_p1_winter_21F.kicad_pcb
    kicad-cli pcb drc --exit-code-violations -o NFC/Checks/Flex_DRC.txt NFC/Flex/crescent_p1_winter_F1.kicad_pcb

Run **python NFC/Tools/guide_land.py > NFC/Checks/Guide_land.txt** after fit.py using a Python installation with KiCad 10 pcbnew bindings.

KiCad 10.0.8 puts the component datum 0.050 above the 0.043 copper face in STEP. A1 carries a −0.0225 Z offset so the backing starts at 0.0705. Verify that datum again after a tool change. The full fitted STEP includes both joints, both leads, projected tuning capacitor envelopes and the 20C front with 07B rear. Use it for mechanical review. The loose model in A1 sits in the pad coordinate system.

The build.py script invokes ferrite.py to replace the supplied F1 construction graphics. It expects the original KiCad file ordering and the parent in Mechanical/Baseline_07B. The main User.5 projection and the viewers must be synchronized manually after any routing change. The tool scripts assume the supplied winding, profile, contacts and assembly origin. Reconcile all four after a geometry edit. The loose coil estimate excludes magnetic loading. Generic KiCad dielectric defaults do not characterize RF losses. The fit check uses rigid solids, the 07B button travel points and projected BLE keepouts. It makes no assertion about radio range, fit tolerance, wire fatigue, available plunger overtravel or heat.

## Manufacturer references

- [JLCPCB flex capabilities, materials and artwork rules](https://jlcpcb.com/capabilities/flex-pcb-capabilities/)
- [Laird MHLL6060-300, dimension D and note 3](https://www.laird.com/sites/default/files/2025-01/MHLL6060-300.pdf)
