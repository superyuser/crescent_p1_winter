# Crescent P1 A6.3B · Option B

**25 December 2026 · Working revision · Hold fabrication**

Extract the entire folder, then open `Crescent_P1_A6.kicad_pro` in KiCad 10 with the standard libraries installed. The project basename stays the same so its sheet paths and local tables resolve. Use `Review/Crescent_A6_3B_Review.pdf` for the two-page review and `Mechanical/Crescent_A6_3B_Populated.step` for the complete fit assembly. The KiCad 3D viewer alone omits the separate wire gauges and enclosure.

## Changes from A6.3 with R30 at 3.3 Ω

| Item | Change |
|---|---|
| J2 | Same back-side SM03B-SRSS-TB header, now at KiCad X 111.45, Y 94.45 mm and −113°. Moved 1.64 mm left and 1.20 mm up, rotated −23°. Pin 1 is protected positive, 2 is ground and 3 is the NTC signal. Confirm the keyed mating view with the pack supplier. |
| Battery routing | Rebuilt the local BAT, GND and BAT_TEMP connections. Three adjacent through ground vias and their front copper connections moved to clear J2. |
| U7 | Added R31, 8.2 Ω 1% 0402, from SYS_PWR to HAP_VDD. Replaced C13, 100 nF, with 1 µF X7R in the existing 0603 position. The new branch feeds only U7 pin 7 with C13 to ground. The ERC power flag marks the node powered through the resistor. |
| M1 | Vybronics VZ3TL2B3120034P. Pin 1 connects to U7 OUT+ and pin 2 to OUT−. Both are driven. Never ground either motor lead. U7 pin 3 remains low for ERM mode. Use the two existing hand-solder pads. |
| Mechanical | Updated User.1 and User.2 plan guides for the mounts, motor, plug, pocket and nominal battery. These are projections. Use the STEP for height and detailed routing. |
| Unchanged | PCB outline, mounting holes, existing footprint positions except J2, USB protection including R30, charger and project rule settings. |

## Reproduce the checks

KiCad 10.0.8 returned zero ERC, DRC, unconnected and schematic parity findings with the original project rules. The JSON files list four inherited ignored ERC categories and five inherited ignored DRC categories. This revision adds no rule exceptions. The filled project was checked again with all track errors enabled.

```sh
kicad-cli sch erc --severity-all --exit-code-violations --format json -o ERC-repeat.json Crescent_P1_A6.kicad_sch
kicad-cli pcb drc --refill-zones --all-track-errors --severity-all --schematic-parity --exit-code-violations --format json -o DRC-repeat.json Crescent_P1_A6.kicad_pcb
```

- `Review/ERC.json`, `Review/DRC.json` and `Review/Schematic.pdf` are current. See `Review/Checks` for the XML netlist and independent pin, board and fit comparisons.
- `Assembly/Design_BOM.csv` contains 67 populated references, including manual M1. `Assembly/Placement_mm.csv` contains 66 positions in KiCad export coordinates, with negative Y. Verify vendor part numbers, stocking, rotations, origin and polarity before creating an assembly order. R31 and C13 are sourcing candidates.
- `Mechanical/README.md` describes all allowances, input assumptions, trial prints and optional checks. The unpowered sample request is in `Assembly/YDL_sample_request.txt`.
- `Simulation` and `Review/Prior` preserve earlier USB studies and background. Their historical layouts and pack specifications are superseded here. No new electrical simulation, bench measurement or release package is implied.

## Before fabrication

1. Confirm YDL finished dimensions, service growth, protected pack rating, harness exit, NTC curve, keyed polarity and bend limits. Try both printed inert gauges with the real plug before using a cell.
2. Validate the VZ3 exit orientation, strain relief, retention and D1 visibility. Confirm the motor type, direction and permitted drive with the manufacturer. Measure startup at low cell voltage and total pack current through worst-case cues, including concurrent loads. The RC network alone cannot guarantee a 50 mA ceiling.
3. Check U7 ripple, R31 pulse stress, capacitor effective value and microphone noise with the actual parts. Recheck the USB cutoff, recovery, attach and suspend behavior with firmware. Keep the other open items in Checklist.md.

Component references are [Vybronics VZ3](https://www.vybronics.com/wp-content/uploads/datasheet-files/Vybronics-VZ3TL2B3120034P-datasheet.pdf) and [TI DRV2603](https://www.ti.com/lit/ds/symlink/drv2603.pdf).
