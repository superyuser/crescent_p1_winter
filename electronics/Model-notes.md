# Crescent P1 / PCB assembly with battery

Revision 21F · STEP AP214 in millimetres · GLB in metres

The STEP assembly contains the populated 21F rigid PCB and a separate battery and harness group. The GLB is a tessellated copy for 3D viewers. The PNG shows the front and rear of the same assembly.

## Configuration

- The 66 component placements match the 21F CPL, with 29 on the top and 37 underneath. C17 and C18 remain unpopulated. MK1 and U8 use representative packages from the existing project.
- The board is 1.6102 mm thick in the fitted model. The laminate and mask form a single solid. Pads and markings are represented as separate solids. The internal copper stack and routed traces are omitted.
- The YDL 601020 pack is a nominal 22 × 10 × 6 mm envelope. Packaging details and the mating plug are simplified. The three leads use the fitted harness paths. The plug envelope was relieved by 0.09 mm on the board side for pad and legend clearance. The KiCad layout and the pack position are unchanged.
- The housing, loose mechanical hardware, off-board haptic motor and separate NFC flex are outside this PCB and battery model.

## Checks and limits

FreeCAD 1.0.2 read 588 solids and reported a valid shape. The overall bounding box is 39.785 × 33.250 × 12.208 mm in the fitted orientation. Open CASCADE found no positive-volume interference between the battery group and the board assembly in this model.

KiCad reported two wire self-interference warnings at Z −0.075 mm during its export, in the underside artwork near design X 106–110 mm and Y 113–115 mm. The imported solids passed geometry checks. Small artwork in that area may differ from the fabrication files. Use the original KiCad files and vendor drawings for fabrication and hardware clearance decisions.
