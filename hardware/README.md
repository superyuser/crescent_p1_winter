# Crescent P1 · KiCad 21F

**Three double-sided assembled prototypes · 28 December 2026**

Open **crescent_p1_winter_21F.kicad_pro** in KiCad 10.0.8 or a compatible version. The repository uses the winter project name. Local libraries are relative to this directory. **Review/Schematic.pdf** is the current schematic. **Assembly/JLCPCB_21F.md** describes the companion fabrication archive and **Assembly/Placement.html** is the interactive placement reference.

| Ref | 21F part | JLCPCB | Assembly |
| --- | --- | --- | --- |
| R14 | Yageo RT0603BRD0739K2L, 39.2 kΩ | C861369 | 0603, 0.1%, 25 ppm/K |
| R15 | Yageo RT0603BRD0711K3L, 11.3 kΩ | C861088 | 0603, 0.1%, 25 ppm/K |
| U1 | Raytac MDBT50Q-1MV2 | C5118826 | JLCPCB, chip antenna, top |
| U8 | TI TLV7042DDFR | C2867856 | JLCPCB, DDF, bottom |

The only board change from 21E is the **✦ P1 ✦** and **DEC ’26** stamp above SW1. The **Bubble** signature remains above MK1. The two marks are separate groups on F.SilkS. See **Review/21F/Signature.md** for clearances and **Review/21F/Crescent_21F_Silkscreen.png** for the Gerber preview. R14 and R15, all placement and copper, the 20C shell and the F1 antenna are unchanged. Confirm the manufacturer's legend proof, parts match, panelization and orientation before release.

## Priorities

1. Read **Review/21F/USB.md** before production. The DC trip range is 5.2625–5.4908 V. Near the upper cutoff, the existing fault model gives a 5.540 V U1 peak. Protection and charging remain under review. See **Checklist.md**.
2. Use the companion 21F fabrication archive for the shop. **Assembly/Crescent_P1_21F_BOM.csv** and **Assembly/Crescent_P1_21F_CPL.csv** duplicate the two current upload CSVs. **Assembly/Placement_mm.csv** is a raw design export. The shop CPL includes the J2 body-center correction. Repeat the C17 and C18 paste exclusions on any new Gerber export.
3. **Review/21F** records ERC, DRC, pin readback, comparison and three-board quantities. **Simulation/thresholds.py** reproduces the static results and **Simulation/verify_ramp.py** reruns the light-load ramp using libngspice.so.0. The 01 and 02 input decks also reflect the revised cutoff and total divider resistance. Only the 03 sensitivity comparison and the static thresholds were rerun for 21D. 21F retains these electrical results.
4. The enclosure and flex remain revision 20C. Open **Crescent_20C_motion.html** for service-loop placement and **NFC/Flex/crescent_p1_winter_F1.kicad_pcb** for the separate one-sided coil. See **NFC/Flex/Build.md** for assembly. The fitting history is in **Review/Parent_20C/README.md**, with paths there relative to the project root. Parent and prior files are historical records. Use the 21F tables for three-board planning and confirm current stock before payment.

The original design and fabrication archives have been preserved separately. No quote, order, reservation or shipping request has been submitted.
