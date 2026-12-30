# Crescent P1 · 21F electronics

The STEP AP214 assembly uses millimetres. The GLB uses metres and was tessellated from the same STEP. The electronics PNG shows both sides. The copper reference sheet (SVG and PNG) projects all four layers from the component side, so each via stays in the same place across views.

## Inspect the assembly

- In the PCB group, hide **Dielectrics** and isolate **Copper**. Select L1, L2, L3 or L4 to see a single layer. **94 plated through vias** shows the hollow barrels. The rings around them belong to each copper layer. Top and bottom component pads and the plated USB slots have their own entries.
- Under **F1**, hide **translucent PI substrate** if your CAD importer shows the film as opaque. The 18 × 10 mm flex has a ten-turn spiral, coverlay and ferrite backing. Two insulated wires run through the guide from TP10 to A1 and TP11 to A2.
- Hide the battery and the F1 group for an unobstructed view of the populated board. The M1 group includes the motor, its two wires and the hand-soldered connections.

## Geometry and scope

- The 21F KiCad layout has 679 routed segments across F.Cu, In2.Cu and B.Cu. In1.Cu carries the main ground plane. Tracks, via rings and fills are consolidated by layer in the model. They remain CAD solids and do not carry KiCad net information.
- The four copper layers are 35, 15.2, 15.2 and 35 µm thick from front to back. Three dielectric sections separate them. The view exposes the copper by omitting the 12 µm solder mask on each face. The bare copper stack spans 1.5862 mm. The design stack with mask is 1.6102 mm. The gold land heights include a simplified finish and solder allowance to meet the fitted components. No plating thickness should be inferred from that display geometry.
- All 66 placement references from the 21F assembly list are present. C17 and C18 stay empty pending NFC tuning. MK1 and U8 have representative packages. The 601020 pack, plug, solder joints and strain relief are simplified. The 20C fit supplied with 21F provides the flex, mating positions and wire routes.
- M1 is a nominal exterior model based on the [Vybronics VZ3TL2B3120034P outline drawing, page 8](https://www.vybronics.com/wp-content/uploads/datasheet-files/Vybronics-VZ3TL2B3120034P-datasheet.pdf#page=8). The shaft and weight details are illustrative. The enclosure, mounting hardware, seat adhesives and adhesive stakes are omitted.
- The original KiCad export reported two wire self-interference warnings in the underside legend. Fine lettering there may vary from the artwork. Use the board files and supplier drawings for production.

## Checks


FreeCAD 1.0.2 imported the STEP as a valid shape with 1,068 solids and 15,245 faces. Its bounding box measures 39.785 × 33.250 × 13.800 mm. Open CASCADE found positive volume for every solid after reimport. All 14 tested interfaces along the NFC and motor leads had a measured gap of zero within 0.0001 mm. These are geometry checks only. Electrical continuity, RF tuning and mechanical clearance require separate verification.

