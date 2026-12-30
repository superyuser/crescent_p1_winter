# Crescent P1 · 21F front silkscreen

## Left shoulder · ✦ P1 ✦ above DEC ’26

The date stamp sits below H1 and above SW1. The two rounded four-point stars measure 0.90 × 1.02 mm each with 0.09 mm tip radii. The lettering geometry matches option A. The 5.64 × 2.64 mm stamp uses ten filled polygons grouped as **P1 - DEC 26 - twin stars** on F.SilkS. The archive includes a separate P1_Star_Stamp.svg for reuse. Do not upload the SVG separately.

### 21F Gerber readback

The ten new regions match the intended outlines, including the three openings in the P, D and 6. The existing Bubble signature is unchanged. Distances are nominal, edge to edge in the artwork.

| Nearest feature to date stamp | Clearance |
| --- | ---: |
| Routed board profile | 0.394 mm |
| Front solder mask opening | 1.123 mm |
| Previous front ink | 0.989 mm |
| Front part body envelope | 1.199 mm |
| Tented via land | 0.380 mm |
| Mechanical support envelope | 0.323 mm |
| BLE antenna exclusion rectangle | 21.696 mm |
| Space between elements of the stamp | 0.187 mm |

An inward and outward offset of 0.075 mm leaves each region connected and retains all three openings. Verify both stars, the apostrophe and all openings in the shop proof. Actual ink coverage depends on printing and registration.

## Right shoulder · Bubble

The Bubble signature is between the right mounting hole H2 and microphone MK1. Its 8.00 × 3.44 mm artwork slopes 10° clockwise. The resulting board-aligned bounds are X 109.793–117.693 mm and Y 90.369–93.815 mm in KiCad board coordinates.

The connected script follows the left word in the user reference. Thin strokes and the small lowercase openings were adjusted for printing. The partner graphic is omitted. In KiCad the single filled F.SilkS polygon is grouped as **Bubble - 8 mm signature**. The standalone black vector master is ink-positive and unrotated.

### 21E Gerber readback

The original Bubble region in the 21E .gto has five enclosed spaces and an ink area of 7.2145 mm². The total area difference relative to the placed vector master is 0.0000074 mm². The sign of Gerber Y was reversed for board coordinates. Distances below are nominal edge-to-edge results in the design, rounded to 0.001 mm.

| Nearest feature | Clearance |
| --- | ---: |
| Routed board profile | 0.440 mm |
| Top solder mask opening (MK1) | 0.743 mm |
| Existing top legend | 2.375 mm |
| Fitted top component body envelope (MK1) | 0.325 mm |
| Tented via land (Ø0.60 mm) | 0.476 mm |
| H2 support envelope (1.80 mm radius) | 0.317 mm |
| All-layer BLE antenna exclusion rectangle | 21.358 mm |

The outline, mask, ink and hole positions were reconstructed from the plots and drills. Top body bounds come from oriented fabrication outlines. The H2 support radius comes from the mechanical support check. The entire logo remains within the board. An inward and an outward offset of 0.075, 0.080 and 0.085 mm each left one connected ink region with all five enclosed spaces. These geometric checks test narrow connections and openings. They do not guarantee the printed tip shape, actual process tolerance or final legibility.

JLCPCB's [legend capabilities](https://jlcpcb.com/capabilities/pcb-capabilities) list a 0.15 mm minimum standard stroke, 1.0 mm minimum text height and 0.15 mm pad clearance. Review the manufacturer's production file before approval. Ask for white ink on green, preserve the five openings in B, b, b and e, and keep the order identifier clear. The closed pendant covers this board mark.
