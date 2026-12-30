# Crescent P1 • USB verification, Step 10B

The live KiCad project is two levels above this directory. The integrated board is the only PCB in the project. Open the Step 10B PDF one level up for the decision and the illustrated routing comparison. Open **Crescent_USB_Sweep.html** locally to inspect both sets of solved points. No network connection is needed.

## KiCad changes

The 06C board with Step 08 ground fill is the parent. The updated board is byte-identical to the accepted Step 10 routing trial. The two changed B.Cu vertices on /D_N in KiCad millimeters are (112.900, 103.900) → (112.750, 103.860) and (113.000, 104.100) → (112.850, 104.060). All three segments are 0.200 mm wide. The diff preserves nets, segment IDs, pads, vias, zone definitions and stored fills. See Checks/Board.diff and Checks/Verification.txt for the two board hashes, CLI results and plot comparison. This review covers the geometry change and numerical study. Prior fabrication, supplier and bench holds remain.

Data/Route_delta.csv compares the old and new D− copper union against the In2.Cu ground plane. Data/Baseline and Data/Integrated contain point and path measurements. The projection includes copper width, pads, fills, plated vias and drill openings. The two data vias share a plane opening. The “other” columns exclude it, and the “launch” columns measure it separately. The 0.10510 mm figure describes projected artwork margin to the CC1 void. Layer registration and etch can change it. Signals still cross the shared opening into the layer transition. L4 D− path lengths refer to the A7 route for this topology. The B7 leg branches at its pad. Refer to Paths.csv for both orientations. Length differences exclude the internal paths of U5, J1 and U1 and are not measured skew.

The L1 traces, signal vias, ESD lands and ends at U1 have the same geometry as in Step 10. The main run and U5 diagonal are the long uniform overlaps. The short 0.50 mm gap underneath U1 lands in Inputs/Paired_sections.csv is a breakout. The L1 D+ margin at the FLASH_CS_N void is 0.0495 mm. All four J1 shield pads intersect ground on both internal layers. Check the orientation-dependent branches, package capacitance and both USB-C plug orientations on hardware. The soldered channel, common mode and radiation were outside this uniform-section model.

## Field calculation

- Inputs/Grid.csv is the Step 10 plan. P001 is on the grid. P002 is the diagonal at a pitch of 0.78/√2 mm. P003 and P004 use the JLCPCB target widths and displayed gaps recorded in Inputs/Fabricator.csv. Step 05 rectangular cases are retained in Inputs/Step05_historical.csv. No Ansys result is claimed.
- Data/Sweep.csv holds 190 cases per profile. The Cartesian part uses 11 widths from 0.250 to 0.350 mm and 17 gaps from 0.140 to 0.300 mm, each in 0.010 mm steps. Filter on “grid” inside the study column. Data/Pitch.csv contains additional fixed-center and fixed-edge-gap comparisons at both routed gaps. Data/Sensitivity.csv uses central differences about the main run. A sweep count is a count of designs, with no probability weights.
- The nominal PCB stack profile uses 35 µm outer copper. The calculator profile uses 40.64 µm. Both assume the calculator's 17.78 µm total taper, split equally between sides. L1 is above 210.4 µm of 7628 with Dk 4.4, with L2 at 0 V. Mask Dk is 3.8. The mask fills the gap and outer flats to 30.48 µm above laminate. A 15.24 µm cap follows the top width. The short upper sidewall above the base mask faces air. This idealization matches the Step 10 drawing. The core below L2 is shielded by the reference. No coplanar guard is assumed.
- Code/fem.py solves div(ε grad V) = 0 on a half-domain. Potential is 0 on the midplane and L2 and 1 on the right conductor. Reflection supplies the opposing conductor at −1 V. The far side and top have zero normal flux. The box is 6 mm wide and 6 mm high on the solved side. Graded, geometry-conforming, bilinear quadrilaterals use 2 × 2 Gauss integration. All interior copper nodes are fixed. The standard mesh has 49,235 elements including copper and 45,752 free nodes. All coordinates use mm, which cancel in the 2D stiffness integral.
- Integrate reactions over each conductor and multiply by vacuum permittivity for Codd. Repeat with all relative permittivities equal to one for Cair. For this 1 V half problem, effective Dk = Codd/Cair and Zdiff = 2/(c √(Codd Cair)), with capacitances in F/m. The CSV records pF/m. The four NPZ files contain X, Y, V and metal arrays for each half-domain. Delay is in ps/mm.
- Data/Convergence.csv has 76 solves of the material/vacuum pairs including the rectangular control, domain expansion and mesh refinement. Each row of the three FEM tables uses two solves. The maximum change at the four routed points was 0.01003 Ω between the production and finest mesh. The extent test changes far-field node spacing while holding count fixed. Charge balance, element energy and free-node residuals are normalized to conductor charge. See Checks/Sweep_validation.txt. Numerical convergence does not bound systematic stackup error.

## Reproduction

Use an unpacked copy. Run these commands from this directory. Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8 and Shapely 2.2.0 were used. Board checks also require KiCad CLI 10.0.8 with standard project libraries configured and its Python bindings. Set PCBNEW_PYTHON if the bindings use an interpreter other than /usr/bin/python3.

```sh
python Code/fem.py --jobs 4
python Code/plots.py
python Code/verify.py
```

The first two commands regenerate solver tables, fields and charts. The last one checks the exact delivered PCB hash, recreates the earlier geometry in a temporary directory and runs ERC, DRC with zone refill and schematic parity, a geometry audit, and eleven Gerber plus drill comparisons. It uses the project's existing rule severities. It writes findings into this review folder and does not overwrite the board. Re-saving the PCB in KiCad can change the file hash. Run the verifier before making further changes. The PDF and HTML are snapshots of the delivered results.

## Fabrication follow-up

Request 90 Ω differential ±10% on the L1 pair over continuous L2 for JLC04161H-7628, nominal 1.6 mm and 1 oz outer / 0.5 oz inner copper. Specify both 0.300 mm base traces and gaps of 0.200 and 0.25154 mm. Ask for the assumed pressed dielectric, etched base and top widths, actual copper and mask, any proposed CAM edits, and available coupon or TDR evidence. Avoid an unreviewed global width adjustment. No order, upload or supplier message was sent.

[Stack and Dk](https://jlcpcb.com/impedance) · [JLCPCB calculator guide](https://jlcpcb.com/help/article/user-guide-to-the-jlcpcb-impedance-calculator) · [Impedance calculator](https://jlcpcb.com/pcb-impedance-calculator)
