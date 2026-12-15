# Apple IIc drive door lever, v14: QC report

Date: 14 Dec 2026. Covers `print/apple_iic_door_lever.stl` and `.3mf`, `cad/apple_iic_door_lever.step` and `docs/drawing_A3.pdf`.

## Result

v14 is the first revision released for test printing. It has not been printed yet.

The built solid is valid, a single body and watertight. The STL, 3MF and STEP re-import at the same volume (5450 mm³). 39 dimensions of the built solid were compared with readings taken from the original. All fall inside the measured range except two, which are off by 0.14 mm and 0.30 mm. The table is on sheet 2 of the drawing.

## What the QC changed on the way to v14

Earlier revisions were not published. These are the errors the check found in the last one.

| # | Finding | Before | v14 |
|---|---|---|---|
| 1 | Tongue edge. Front and back photos both show a narrower face with a wider layer behind it, so the edge is one rail in the middle, not two flanges with a groove | 23.5 flanges top and bottom, 1.05 groove | body 21.7 wide on both faces, one rail 23.6 x 0.94 in the middle third |
| 2 | Pins, ears and lip sat too close to the face relative to the tongue. Photos put the keyhole 7.0 behind the lip end, not 8.7 | lip end 7.07, pins 4.5, ears 7.1 to 12.1 | lip end 8.7, pins 6.1, ears 8.7 to 14.0 |
| 3 | Cap floor ran back to 9.78 across the full width. On the original only the top flange is that deep | floor to 9.78 | lip and end walls stop at 8.7 |
| 4 | Keyhole | 2.15 hole, 3.2 counterbore | 3.3 through, 1.0 tooth on the cap side leaving 2.05 |
| 5 | Tip bar. Nothing shows on the back, so the slit is not a through cut | 0.6 through slit | 0.7 blind groove, 1.8 deep, beside a 1.0 deep spring recess |
| 6 | Cap profile | polyline arcs | true arcs |
| 7 | Tongue positions re-derived from the lip end | 15.8 / 19.3 / 35.2 / 47.8 | 15.7 / 19.2 / 35.1 / 47.4 |

## One open item

The photos fix the pattern (pins, ears, keyhole, slot, shoulder, tip) relative to the lip end to about 0.3 mm. They do not fix where that pattern sits relative to the outside of the face to better than about 1.6 mm, because the 7.07 caliper reading was taken across the pin-edge block, where the face is chamfered 15 degrees.

- Reading used: jaws on the chamfer, lip end at 8.7 (the traced profile drew 9.09). Tip is 47.4 from the face.
- Other reading: jaws on the true face plane, lip end at 7.07. Tip would be 45.8 from the face.

Standing an original on its face and measuring the tip height settles it. `LIP_END_Y` in the source is the one number to change.

## Fit against the drive frame

| Check | Value |
|---|---|
| Tongue body in the 22.04 opening | 0.17 clearance per side |
| Rail overlap on the plate | 0.78 per side |
| Ears clear of the 36.86 frame arms | 0.59 per side |
| Pin tip to tip | 50.25 |

## Printability

- Orientation: back side down, tongue parallel to the bed, so layers run along the tongue and across the pins.
- Supports from the build plate: 1.6 mm under the tongue and ears, under the lip, and under the rail ledge. The cap roof bridges about 41 mm between the end walls.
- Thinnest features: rail 0.94 x 0.95, keyhole tooth 1.0 x 1.25 x 0.94, spring tab 2.0 x 1.07, floor under the tip groove 1.03, pins 1.95 diameter.

## Estimates and things not modeled

- Depths of the tip recess and groove (1.0 and 1.8), pin height above the pin edge (2.3), boss around the pins.
- Tongue body width is 21.7 to leave room for print growth. The original measures 21.7 to 21.9.
- Not modeled: a small rebate on the outer corner of each ear, mold witness lines around the keyhole and across the tip, the part number on the back.
