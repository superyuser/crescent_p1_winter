# Crescent P1

A pendant for recording conversations, bookmarking a moment and syncing audio to a phone later. I started Crescent after a quarter of ME 310 interviews and impromptu feedback sessions at Stanford.

![Crescent worn on a chain, in profile and up close](renders/Worn/Overview.png)

[Render gallery](renders) · [Project walkthrough](docs/Crescent-portfolio.md) · [Schematic](hardware/Review/Schematic.pdf) · [Download the winter checkpoint](https://github.com/superyuser/crescent_p1_winter/releases/tag/winter-21f)

## Winter checkpoint

**Design and simulation stage.** This snapshot pairs the 21F board and F1 antenna with enclosure studies. The eight-hour runtime target assumes 80 mAh usable capacity and a 10 mA average load. At 64 kbit/s the flash holds about 140 minutes before overhead. [Estimates and assumptions](docs/Estimates.md)

| Hardware | P1 design |
| --- | --- |
| Body | 42 mm diameter, 17.7 mm deep in Profile B |
| Electronics | Four-layer PCB, 29 front and 37 rear placements |
| Audio | Digital microphone, 16 kHz mono target, 64 MiB flash |
| Power | 100 mAh LiPo, USB-C charging |
| Interaction | Record, bookmark and battery check, with status LEDs and vibration |
| Connectivity | Bluetooth LE for sync, NFC for setup |

![Exploded view of Crescent with controls, front cover, antenna, board, motor, cell and tray](renders/Vertical/Crescent-P1-Exploded-White.png)

## Project files

| Area | Start here |
| --- | --- |
| KiCad 10 | [Rigid project](hardware/crescent_p1_winter_21F.kicad_pro) · [Board](hardware/crescent_p1_winter_21F.kicad_pcb) · [Schematic source](hardware/crescent_p1_winter_21F.kicad_sch) · [F1 flex](hardware/NFC/Flex/crescent_p1_winter_F1.kicad_pro) |
| Parts | [Design BOM](hardware/Assembly/Design_BOM.csv) · [Supplier links and part numbers](hardware/Assembly/Sourcing_47.csv) · [Three-board quantities](hardware/Review/21F/Sourcing.csv) · [Mechanical BOM](hardware/Mechanical/Accessories/Mechanical_BOM.csv) |
| Fabrication | [Rigid Gerbers, drills, BOM and CPL](hardware/Fabrication/Rigid) · [Flex Gerbers](hardware/Fabrication/Flex) · [CAM notes](hardware/Fabrication/START_HERE.md) |
| Enclosure | [Profile B](mechanical/Profile-B) · [Twin eyelets](mechanical/Twin-Eyelets) · [Earlier 20C assembly and fit checks](hardware/Mechanical) |
| Electronics | [Placement map](docs/Crescent-figures/PCB-placement.png) · [Copper layers](electronics/Crescent-P1-21F-Copper.png) · [NFC winding and fit](hardware/NFC) · [NFC demo firmware](hardware/NFC/Firmware) |
| Analysis | [ngspice decks and sweeps](hardware/Simulation) · [USB impedance study](hardware/Review/Step10B) · [NFC calculations](hardware/NFC/Checks) · [Mechanical checks](hardware/Mechanical/Checks) |
| Models and renders | [Blender gallery](renders) · [Scene files, STEP, GLB and STL downloads](https://github.com/superyuser/crescent_p1_winter/releases/tag/winter-21f) |

Open the KiCad projects with their folders intact so the local footprints and symbols resolve. The separate visual board under mechanical uses representative packages for rendering. The NFC firmware is a tap demo for the nRF52840 DK. Recorder firmware and a phone app are outside this checkpoint.

## What the simulation caught

The calculated USB cutoff fell within the target window. A near-cutoff ngspice stress case still reached 5.540 V at U1, above the design’s 5.50 V reference. [Model assumptions and open questions](hardware/Review/21F/USB.md)

![USB transient analysis comparing peak voltage at U1 with the design reference](docs/Crescent-figures/USB-transients.png)

**Prototype review only.** USB protection, charging, NFC tuning and physical fit still need validation. The fabrication package preserves the original 21F shop data, including the J2 placement correction and C17/C18 paste exclusions. See the [checklist](hardware/Checklist.md) and [checkpoint verification](docs/Verification.md).

## Credits

Blender renders show the proposed finish. The wearer is adapted from [HSRD-100](https://huggingface.co/datasets/digitalrealitylab/HSRD-100), HSR0028-Body-058, by [Digital Reality Lab](https://www.digitalrealitylab.com/) via [HumanScanRepository](https://humanscanrepository.com/), 2025, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The scan was cropped, smoothed, restyled and relit with the necklace added. [Component model sources](mechanical/Profile-B/Readme.md)
