# Crescent P1 A6.3B-T / 10B USB review • 10B PCB + 07B enclosure

**42 mm round case · Option B · 25 December 2026 · Hold fabrication**

The R23/R24 trial passed ERC, DRC and netlist parity. J2 is rerouted and M1, R31 and C13 are integrated. The board gauge includes the longer J1 slots. Physical fit remains open. Only the YDL 601020 is considered in Step 04. See README.md for the current design, Review/Prior for historical material and Mechanical/README.md for fit limits.

## Step 06B procurement

- [x] Adopt the selected MK1 and R30 candidates. Retain U1, U8 and the exact Susumu pair. Assign all assembly part codes.
- [ ] Confirm remaining non-L MK1 stock, lot condition, attrition and U7 quantity. Obtain firm dates for U1, U8, R14 and R15.
- [ ] Verify microphone clock, acoustic alignment and data integrity. Do not auto-substitute the L suffix.
- [ ] Obtain R30 pulse data or validate the measured waveform with the manufacturer. See Simulation/Step06B.

## Step 06C footprint corrections

- [x] Update the local libraries, placed footprints, schematic assignments and assembly references for U3 and J1.
- [x] Refill and save zones, reload, check ERC, DRC and schematic parity, compare 06B nets and inspect the exported pad, mask, stencil and slot geometry.
- [x] Regenerate the PCB STEP gauge, populated PCB solid and FDM blank. Recheck the digital assembly.
- [ ] Confirm U3 mask and stencil CAM details, J1 supplied drawing, finished slot tolerances and tab soldering. Use Assembly/JLCPCB_review_unsent.txt.

## Design review

- [ ] **01. Review USB-C protection at U6**  
  R30 is 3.3 Ω. Full-range operation is unresolved. Test U6 trip (5.253–5.457 V estimated), falling threshold (4.778–4.980 V), low line, R30 plus cable, high-line restarts, C8 bias and live faults on a protected fixture. Review the input architecture before release.
- [ ] **02. Check the U6 output capacitor and inrush**  
  C16 and C12 are routed. Verify the 98 mA demand case, actual U3 timing, USB inrush and suspend current with different battery states and firmware sequencing.
- [ ] **03. Confirm the battery and J2 harness**  
  Use Assembly/YDL_sample_request.txt for the 601020. Confirm 23 / 21 / 19 mm free lengths, side exit, 50 mA rating and growth. Check the keyed mating view against J2 pins 1 = P+, 2 = P−, 3 = NTC.
- [ ] **04. Verify the NTC and charging limits**  
  See Review/Crescent_Step04.pdf. Require written approval of the full charge profile and keyed harness. Replace the beta and lag assumptions with supplier data and measurement. Validate all four U8 transitions, open and short sensor, CE timing, R6 at 25 mA nominal, R7 voltage limits, termination and both timers using a battery simulator.
- [ ] **05. Confirm the four-layer stackup**  
  The published JLC04161H-7628 stack and USB reference paths were reviewed in 10B. Confirm the exact finished profile with JLCPCB before fabrication.
- [ ] **06. Audit footprints and parts**  
  Check U6/U7 lands, pin 1 and paste, J1/J2 anchors and MK1 port. Verify part numbers and stock.
- [x] **07B. Integrate the 42 mm enclosure geometry**  
  Review/Crescent_Step07B.pdf and Mechanical/Checks cover the nominal fit, cover motion, keys, harness and plug gauges.
- [ ] **07. Test the enclosure with inert stacks and an unpowered sample**  
  Record actual keeper travel, each switch closure and release, gasket contact, LED isolation, motor and harness retention, screw load, PCB deflection and USB seating in Mechanical/Accessories/Bench_record.csv. Verify sound, vibration and BLE performance in a separate approved bench test.

## Pre-fab simulations   /   Student workflow

- [x] **08. Map BAT and SYS_PWR drop and compare U3 ground layouts in KiPI**  
  Keep the B.Cu fill. See Review/Crescent_Step08.pdf. Full maps and data remain in the separate Step 08 archive. Split50 loses 3.09 mV to the U4 input including its return. The U7 path loses 3.33 mV in PCB copper plus 246 mV at R31. These are assigned DC loads.
- [ ] **08 supplemental. Compare DC resistance in Q3D**  
  See Local_models in the separate Step 08 archive for two prepared copper solids, terminal locations and boundary conditions. The current local results are from KiPI only.
- [x] **09. Check power integrity with KiPI and ngspice**  
  Review/Crescent_Step09.pdf covers +3V0 impedance, droop, R31 and whole-board current. LTspice decks were prepared separately. Keep R31 at 8.2 Ω and C13 at 1 µF pending characterization.
- [ ] **09 bench. Verify the 50 mA whole-board limit and load sequencing**  
  Block overlap between haptic startup and flash programming. Check single and combined demand at the connector, including startup and depleted-cell operation, with a battery simulator. Review VZ3 and motor limits before using a real cell.
- [x] **10B. Sweep the USB pair with independent 2D FEM and integrate the J1 D− change**  
  Review/Crescent_Step10B.pdf and Review/Step10B show both thicknesses, grid and centerline tests. Three B.Cu segments changed. DRC, ERC, connectivity and schematic parity passed. Ansys was not run.
- [ ] **10B fabrication and bench. Confirm actual copper geometry and USB performance**  
  Agree on 90 Ω ±10% for the uniform L1 pair over L2. Check CAM adjustments to both gaps. Request a coupon or TDR where available and verify USB function in both orientations on hardware.
- [ ] **11. Estimate heating and review the BLE antenna**  
  Model charger heat in the 42 mm shell. Verify the antenna keepout. Use HFSS only with a suitable RF model.

## Release to fabrication

- [x] **12. Apply A6.3B-T changes and rerun affected design checks**  
  Refill zones. Run ERC, DRC and schematic parity. Review exclusions and confirm zero open connections.
- [ ] **13. Inspect the fabrication files**  
  Export Gerbers and drill files. Reopen them and check outline, layers, mask, paste, slots and unplated holes.
- [ ] **14. Review the assembly preview**  
  Match BOM and placement files to both sides. Check rotations, polarity, substitutions and exclusion of M1.
- [ ] **15. Archive and release one revision**  
  Save the matching KiCad project, plots, BOM, placement files and review notes. Resolve open issues before ordering.

## After assembly

- [ ] **16. Inspect and power up without the cell**  
  Check shorts and orientation. Use a current-limited source and battery simulator. Measure SYS_PWR and +3V0.
- [ ] **17. Test charger faults with the simulator**  
  Use Crescent_Step04.pdf page 3. Check hot, cold, open and shorted sensor inputs, reset and replug at TP6–TP8. Verify current.
- [ ] **18. Verify the pack before the first charge**  
  Check polarity and NTC on a breakout. Resolve the voltage and thermal limits in Step 04 and pass the simulator tests before live testing. Monitor voltage, current and temperature off-body.
- [ ] **19. Validate the complete pendant**  
  Test SWD, recording, flash, BLE, USB, buttons, LEDs and haptics. Measure sleep current, runtime and final fit.

## How to run steps 8–11

- **08 · DC resistance.** Open a copy of the filled board in [KiPI](https://github.com/drewsum/KiPI). Define the BAT path from J2 to U3 and the SYS_PWR path from U3 to U7, with their ground returns. Account for U3’s internal voltage loss separately. Use the same load in both layout revisions. In Q3D, redraw just the local copper, vias and ground return. Keep the source and sink locations consistent between models.
- **09 · Rail impedance and time response.** Probe +3V0 at U1 and the flash in KiPI. Include the real capacitor values, ESR and ESL. In LTspice, compare a flash write alone with a simultaneous haptic pulse. Record the lowest rail voltage and recovery time. Label any estimated model parameters.
- **10 · Optional Ansys cross-check.** Recreate the straight trace cross-section over In1.Cu in 2D Extractor using confirmed material and copper dimensions. Sweep width and gap one at a time. The cross-section result excludes J1, U5, vias and bends. Review those separately.
- **11 · Thermal and RF.** Use estimated component losses, enclosure materials and stated ambient conditions for a simplified thermal model. Check antenna clearance in CAD. Treat RF modeling as optional until antenna geometry, feed and material data are available.

[Ansys Student](https://www.ansys.com/academic/students/ansys-electronics-desktop-student) is for educational use. [Student extractor limits](https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v261/en/Subsystems/Q3DExtractor/Content/GettingStarted/Q3DStudentLimitations.htm) favor small models. These are planned learning exercises. Confirm findings on hardware.

## References in the project ZIP

- `Review/Prior/Crescent_J2_NTC_Review.pdf` covers J2 wiring, cutoff calculations and the battery simulator test on page 3.
- `Review/Prior/U3_ground_comparison.pdf` shows the two ground paths to compare.
- `Review/Prior/Original_mounting_review.pdf` contains the 1:1 fit check on page 3. The charger trial supersedes the earlier U3 ground layout.
- `Mechanical/Prior_06C/Crescent_FDM_fit_blank_mm.stl` gives the bare PCB outline. Use the current populated STEP and inert gauges under Mechanical.
