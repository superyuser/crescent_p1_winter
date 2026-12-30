# Crescent P1   /   Pendant V1   /   Profile B

Open **Crescent_P1.blend** in Blender 4.5. All geometry, lighting, camera positions and materials are embedded. Use the Scene selector to choose one of 14 Cycles views. The opening scene is the full assembly. The render paths point to a separate renders folder, so rerendering leaves the delivered PNGs intact. Scenes default to CPU for portability. Coordinates and dimensions use millimetres.

## Housing revision

| Feature | Profile B |
| --- | --- |
| Outer diameter | 42.00 mm |
| Face to face | 17.70 mm, up from 15.85 mm |
| Overall with unpressed keys | 18.19 mm |
| Opening | Ø14.40 mm minimum, centered at (0, +8.40) |
| Edge treatment | Nominal R5.25 mm on both lips of the opening and both outer edges. The curves blend across the narrow upper bridge. |
| Body coordinates | Z −3.45 to +14.25. +Z faces the keys. The assembly joint is at Z 5.22. |
| Front | Flush cover with longer key stems. The acoustic passage runs from the microphone gasket to the side. |
| Rear | Internal cell seat, two flush light guides, motor cradle, tapered screw bosses, filleted ribs and supports. |
| USB-C | The 10.58 × 4.72 mm cut goes directly through the curved shells. Its R2.11 mm corners and 0.36 mm chamfer follow the seam. There is no insert or flat ledge. |
| Fasteners | Two concealed silver-finish screw envelopes secure the board to the tray. The shanks are shortened and the heads sit below the cover. |

The 21F layout, switch positions, battery location and NFC flex position stay fixed. The additional 1.05 mm at the front and 0.80 mm at the back preserve space beneath the rounded transitions. The earlier 17.3 mm estimate measured along Z. The revised thickness also accounts for the sloping walls. At the closest edge of the NFC adhesive and the battery seat, nominal cover measured to the curved surface is about 1.03 mm and 0.78 mm respectively.

## Geometry files

The **Geometry** folder contains the field-based Python sources for the front and rear tray. The same geometry is embedded as meshes in Blender. To rebuild the two shell STL meshes, run `python export_mm.py` in that folder with Python 3.12, NumPy, Numba and scikit-image installed. The script creates intermediate NPZ files and a Meshes_mm folder. On systems with fewer than seven available threads, lower the thread count in form.py. Coordinates are shared with the assembly. The separate mesh archive includes the modified controls, lenses and screw envelopes.

The board in **Board** is the visualization copy of the Crescent P1 21F layout. Keep the Crescent.3dshapes folder beside the board. Standard models use the KiCad 10 library. The original project and fabrication files have not been altered. Existing mechanical parts and routing originated in the 20C fitted assembly. The new enclosures replace its shell geometry in the Blender model.

## Inserted board models

Each link identifies the source used to locate the model. The EasyEDA catalog entries are indexed by the assembly BOM’s LCSC code. Package models represent the visible mechanical form. Part selection for manufacturing remains with the original BOM.

| Ref | Target | Model source and placement |
| --- | --- | --- |
| J1 | HRO TYPE-C-31-M-12 | [C165948](https://easyeda.com/api/products/C165948/components). Rotated 180 degrees about local Z with a −1.05 mm model offset in Y to match the locating holes. The two centers are 5.78 mm apart. |
| MK1 | Same Sky CMM-4030DT-261075-TR | [C22392403](https://easyeda.com/api/products/C22392403/components). The catalog uses a 26154-series body. The 4 × 3 × 1 mm body and top port at X 13.912, Y 4.360 mm match the casing drawing. |
| U2 | Winbond W25Q512JVEIQ | [C7389628](https://easyeda.com/api/products/C7389628/components). WSON-8, 8 × 6 mm, 1.27 mm pitch. |
| U6 | TI TPS259474LRPWR | [C2864845](https://easyeda.com/api/products/C2864845/components). 2 × 2 mm VQFN-10 with 0.45 mm pitch. |
| U7 | TI DRV2603RUNR | [C75424](https://easyeda.com/api/products/C75424/components). 2 × 2 mm QFN-10 with 0.50 mm pitch. |
| U8 | TI TLV7042DDFR | [KiCad TSOT-23-8](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Package_TO_SOT_SMD.3dshapes/TSOT-23-8.step). A similar 0.95 mm tall package with 0.65 mm pitch. The generic SOT-23-8 listed under C2867856 was too tall for the fit envelope. |

## USB-C fit

The approved Concept B opening is centered at Z 5.22 mm and oriented 20° clockwise from +X. The socket stays in its original position. The cut follows the curved sidewall on both halves. The 0.36 mm chamfer is measured at the outer skin. Scene 11 isolates the connector for the detail shot. The assembled views include the populated board.

In the model, the socket mouth is approximately 0.925 mm behind the outermost point on the connector axis. The socket clears the housing. A centered 8.48 × 2.56 mm rounded metal neck clears the cut in a sampled test. Rectangular 10 × 5.5 mm and 12.35 × 6.50 mm molded cable shoulders both intersect the shell when their front faces reach 20.10 mm along the port axis. Moving the shoulder faces out to 21.10 mm clears the shell in the same test. Verify a cable with enough exposed metal neck for full mating before building. The gauges are illustrative and require validation against a physical plug.

## Review limits

- Both shells pass closed-mesh and winding checks. Sampled shell checks covered the placed board models, cell and seat, flex and adhesive, motor envelope, harness, key endpoints, light guides and the fitted J1 connector. These are geometric checks at nominal placement. They do not establish a manufacturing tolerance stack, cable compatibility at all offsets or physical assembly clearance.
- The cover retention method, actual screws, key travel, microphone response and battery allowances still need hardware validation. The two hidden screws support the board. They do not secure the lid. The initial prototype specifies insulating polymer. The rose-gold plating is a finish visualization, with no RF or electrical approval.
- The battery and VZ3 motor are simplified visual models. Markings and the finish are illustrative. The exploded view omits small interconnecting leads. The translucent rear view hides the battery seat film. The opaque and translucent views share camera positions on each side.
- The imported copper geometry retains two KiCad GLB wire self-intersection warnings on the board underside near X 106–110 and Y 113–115 mm. Check the original fabrication data for copper and solder mask detail. The PCB layout and electrical connections remain unchanged.
