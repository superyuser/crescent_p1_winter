# A6.3B-T / 06C populated fit model

The PCB in both STEP files and the FDM board blank now carry the 06C slots. The finished gauge uses the KiCad board-only outline and holes extruded to 1.6102 mm. Small via bores are omitted. This gauge cannot verify metal tab insertion, plating tolerance or solder quality. The case and all other solids retain their previous geometry. See Review/Checks/Board_STEP.txt and Fit.txt in the project.

Open `Crescent_A6_3B_Populated.step` in a mechanical CAD viewer and hide the front and back solids to inspect the leads. All units are mm. The shell center is (0,0), +X toward USB and +Y toward the opening. KiCad plan coordinates equal (100 + X, 100 − Y). The PCB rear surface sits at Z 6.85 and the front surface at Z 8.4602. The bare board envelope uses its own Z origin at zero.

## Model limits

The STEP contains 84 valid solids with nominal 601020 geometry. It includes the two shell halves, PCB, 66 positions, two M1 solder envelopes, mated plug, motor body, rotor sweep, lead exit, two motor wire paths, four battery stack layers and three battery leads. Most electronic parts use rectangular installed-height envelopes. Component_envelopes_mm.csv identifies these assumptions. Connector envelopes and the round case are based on the preceding mechanical trial. This is a clearance study. Actual lead frames, solder fillets, restraint, screws, actuation travel, acoustic paths, optics, seal and moving assembly paths still need inspection.

The shell outer diameter is 42, the central opening is 14.4 and local depth is 15.4. The round trial trims obsolete supports, clears D3, adds pilot bores at H1/H2 and uses a 0.75 rear wall under the pack. The old 14.3 shell does not clear this stack.

## Battery and harness

Pocket center (−1.55, −6.55), size 22.6 × 11.6. Trial finished pack limits are 22 × 10 × 6 for the YDL 601020 and 22 × 11 × 6 for the alternative. A pack centered in this pocket has 0.30 clearance per end, with 0.80 or 0.30 per side. Verify the finished protected pack and swollen dimensions in all axes.

Above the floor at Z −1.90 the 0.25 seat, 6.00 pack, 0.60 growth reserve and 0.15 dielectric film reach Z 5.10. U8 starts at Z 5.65. This leaves 0.55 or 0.35 with a further 0.20 Z budget. The latter budget applies to the pack calculation only. A 15% thickness increase would leave 0.05 after that budget. The assumed 10% is provisional.

| Board contact | Function | Insulated free length | Exit X |
|---|---|---|---|
| 1 | P+ | 23.0 ± 0.5 | 7.10 |
| 2 | P− | 21.0 ± 0.5 | 8.10 |
| 3 | NTC to P− | 19.0 ± 0.5 | 9.10 |

Measure from the pack wrap exit to the housing rear along the lead. The right-hand protection board must support an exit on the long edge at Y −1.55 for 601020 or −1.05 for 601120. The lower centers sit at Z 1.80. The mated lead centers sit at Z 5.30. The swept trial assumes Ø0.55 and a one-time R1.75 centerline U-turn. The 0.275 gap to the floor becomes −0.225 if that bend grows to R2.00 without other changes. Confirm allowable bends, crimp straight length, assembly slack, case tolerances and wire forces.

## Motor

The 4 × 4 × 8.7 sleeve/body and 3.6 × 3.6 × 5.0 swept clearance use a common axis at 88.862° in the mechanical frame. The rotor points toward +Y. The modeled pair exits toward −Y, stacked vertically with positive below negative. The leads return beside the sleeve between the motor and pocket. The negative lead approaches its pad from the D1 side. Body clearance is 0.20 to the rear and to the 1.20 solder allowance. The swept rotor is 0.40 from the shell. A holder that consumes these gaps needs a new fit check.

The two Ø0.55 wire gauges have nominal centerlines of 16.88 and 15.95 to the solder envelopes, including 1.8 of exit allowance. Minimum modeled centerline radius is 0.91. These distances describe a possible route only. Establish usable cut and strip lengths, strain relief, actual wire OD and bend limits on a sample. Confirm the sleeve can be clocked as drawn. D1 clears by height while the motor crosses its optical projection. Confirm visibility and microphone isolation before release.

## Validation and bench sequence

- Fit.txt in Review/Checks contains the STEP round-trip and collision results. Positive-volume intersections use five decimal places in cubic mm, with a pairwise flag above 0.00001 after bounding-box filtering. Mating surfaces and endpoints can touch.
- The model was also checked with 22 × 10 × 7 and 22 × 11 × 7 stacks and each pack's own lead sweep, all short, nominal and all long. Independent mixed wire lengths were checked by sampled centerline spacing for 27 combinations per pack. Other dimensions stayed fixed. This does not establish worst-case production tolerances.
- The optional scripts in Verification use Python with CadQuery, NumPy and SciPy. Run check_fit.py to inspect the saved STEP and lead_sweep.py to regenerate both tolerance CSVs. The fit script expects the original STEP solid order. Mesh and PCB shape results are in Review/Checks/Board_STEP.txt.
- Print both shell halves in Print and the appropriate 7.00 high inert gauge. The gauge already includes the growth, seat and insulation budget. Measure the print and smooth burrs. Mate the unpowered plug to the exposed board along its axis first. Check for wire pinching, connector side load, LED blockage and rotor access. Close without clamping the dummy pack. Verify deflection under button and USB loads. Use an approved harness and verify pinout and NTC response before connecting any live cell.
