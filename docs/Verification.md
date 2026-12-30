# Winter 21F checkpoint

The KiCad source, shop package and renders serve different purposes. The four-layer 21F board and the separate F1 antenna are the electrical design. The 20C fit checks refer to the earlier enclosure. Profile B rounds the housing and increases its depth. The twin-eyelet rear tray is a later variant. Earlier fit results do not validate either revision.

## KiCad and fabrication

Open the [main project](../hardware/crescent_p1_winter_21F.kicad_pro) or [flex project](../hardware/NFC/Flex/crescent_p1_winter_F1.kicad_pro) using KiCad 10 with its standard libraries. Preserve the folder layout. The winter prefix applies to project files, custom symbols, custom footprints and the separate visual board. KiCad requires the library table filenames to remain fixed. Original report filenames and supplier package identifiers are preserved.

| Check | Result |
| --- | --- |
| [Schematic ERC](checks/ERC.txt) | 0 errors and 0 warnings |
| [Rigid DRC](checks/DRC.txt) | 0 violations, 0 unconnected pads, 0 schematic parity issues |
| [Flex DRC](checks/Flex-DRC.txt) | 0 violations and 0 unconnected pads |
| [Artwork readback](checks/Readback.txt) | 280 plotted pin identities, 94 vias, four plated USB slots and 83 flex winding segments checked |
| Shop files | All 13 rigid plots and drills and all three flex plots matched after normalizing line endings and export metadata. The BOM and CPL matched byte for byte. |

The original package used KiCad 10.0.8. These checks used 10.0.6 with the project rules and exclusions listed in the reports. [Reproduction scripts](../hardware/Fabrication/reproduce) translate renamed footprints to their original package IDs and handle Windows line endings for the paste exclusions. The [unmodified fabrication archive](https://github.com/superyuser/crescent_p1_winter/releases/download/winter-21f/crescent_p1_winter_21F_fab_3x.zip) preserves the original plots and vendor data.

Use the [processed placements](../hardware/Fabrication/Rigid/Crescent_P1_21F_CPL.csv) for the J2 body center. The raw placement export uses the footprint origin. C17 and C18 remain unpopulated until antenna tuning. Stock and lead times in the planning tables reflect the sourcing snapshot.

## Simulation

Run the scripts in a working copy because they regenerate their CSV files.

~~~sh
cd hardware/Simulation
python thresholds.py
python Step04/sweep.py
python Step06B/r30_screen.py
python verify_ramp.py
~~~

The ramp script uses Python 3 and the ngspice shared library. It looks for KiCad 10.0’s ngspice.dll on Windows, libngspice.so.0 on Linux or libngspice.dylib on macOS. Set the NGSPICE_LIBRARY environment variable to select a different path. Keep the [20C comparison deck](../hardware/Review/Parent_20C/Simulation) in place.

The three Python sweeps reproduced the 11 archived tables. All eight light-load ngspice cases were rerun. U1 peaks agreed with the [saved results](../hardware/Simulation/USB_ramp_check.csv) within 0.000005 V at the displayed precision. The unchanged 21D circuit carries through 21F. Decks 01 and 02 are additional model inputs. Decks 04–06 and the [earlier results](../hardware/Review/Parent_20C/Simulation/spice_summary.csv) document prior alternatives.

The [USB field calculation](../hardware/Review/Step10B) is a historical routing study. Its comparison scripts refer to the exact earlier revisions. [NFC tuning](Crescent-figures/NFC-tuning.png) is an estimate from the winding and inductance sweep. The [service-loop model](../hardware/Crescent_20C_motion.html) uses a prescribed motion path. Bench validation remains open.

## Archive layout

The GitHub release separates full-size images, scene files, meshes and electronics models from the source checkout. The KiCad archive includes local libraries and supporting design studies. The fabrication ZIP retains its original internal filenames. The Blender copies use portable paths and retain the packed wearer texture. All three scenes were reopened in Blender 4.5 via its Python module. [Image credits](../renders/README.md#credits)
