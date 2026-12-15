# Apple IIc Drive Door Lever

A printable replacement for the door lever on the Apple IIc's built-in 5.25 inch floppy drive. It is the flip-down cap in the drive slot together with everything molded onto it: the latch tongue that reaches into the drive, the two stop ears and the pivot pins. All of it prints as one piece.

![Render](images/render.png)

**Status:** revision v14, modeled 14 Dec 2026. Not yet printed or fit-tested. Reverse engineered from one original lever using caliper readings, ruler photos and a traced profile of the cap. One measurement is still open and decides where the tongue sits relative to the face: see [Check before printing](#check-before-printing).

**License:** [CC BY-NC-SA 4.0](LICENSE.txt). Free to print, share and remix. No commercial use: do not sell the files, prints or kits.

## What's in this folder

| Path | What it is |
|---|---|
| `print/apple_iic_door_lever.stl` | The lever. Print this. |
| `print/apple_iic_door_lever.3mf` | Same part as 3MF. |
| `cad/apple_iic_door_lever.step` | Editable solid for Fusion 360, Onshape or FreeCAD. |
| `docs/drawing_A3.pdf` | Engineering drawing, two A3 sheets: views and cap profile, then sections, details and a dimension audit. |
| `docs/views_1to1.dxf` | Plan, face, side and back views plus three section profiles, 1:1 in millimeters. No dimensions. Curves are short line segments, not true arcs. |
| `docs/qc_report.md` | What was checked before release and what changed on the way to v14. |
| `src/apple_iic_door_lever.py` | CadQuery source. Every dimension is a variable at the top, tagged with where it came from. |

![Drawing](images/drawing.png)

## Key dimensions

| Feature | Value |
|---|---|
| Overall | 50.25 × 47.4 × 21.5 mm |
| Pivot pins | Ø1.95, 50.25 tip to tip, printed as part of the lever |
| Cap | 43.6 wide, 21.5 high, top flange 9.78 deep, walls 2.19 |
| Across the stop ears | 49.54, each ear 5.75 wide and 2.63 thick |
| Tongue | 2.83 thick, body 21.7 wide, tip 16.0 wide |
| Side rails | 23.6 across, 0.94 thick, in the middle third of the tongue thickness |
| Slot | 8.0 wide, with a 2.0 × 4.2 spring tab at the cap end |
| Keyhole | Ø3.3 with a 1.0 tooth, 2.05 clear |
| Tongue tip | 47.4 from the outside of the face |

The frame it has to fit, measured on the same drive: the sheet-metal clamp plate has a 22.04 mm opening and is 0.85 mm thick. The tongue body drops into the opening with 0.17 mm clearance per side and the rails rest on the plate.

On the drawing, plain values are caliper readings or come from the traced profile. Values in square brackets were scaled from ruler photos and are good to about 0.5 mm.

## Check before printing

The photos fix the pattern of features (pins, ears, keyhole, slot, shoulder, tip) relative to each other to about 0.3 mm. They do not fix how far that whole pattern sits from the outside of the face to better than about 1.6 mm, because the caliper reading that ties the two together was taken across the chamfered bottom edge of the cap.

If you have an original lever, stand it on its face on a flat surface and measure the height of the tongue tip.

- **About 47.4 mm:** print the files as they are.
- **About 45.8 mm:** set `LIP_END_Y = 7.07` in the source and rebuild. The pins, ears and every tongue feature move together from that one number.

If you find out which it is, please open an issue so the default can be settled.

## Printing

PETG or ASA, back side down, with the tongue parallel to the bed so the layers run along the tongue and across the pins. Supports from the build plate: there is 1.6 mm under the tongue and ears, and the rail ledge and the lip need them too. 0.12 to 0.16 mm layers, 0.4 mm nozzle, 100% infill. About 7 g.

The roof of the cap bridges about 41 mm between the end walls. Add supports inside the cap if your printer sags on long bridges.

Thinnest features: the rails (0.94 × 0.95), the keyhole tooth, the spring tab (1.07 thick) and the pins.

## On the first print

1. The tongue should drop into the clamp plate opening with the rails resting on the plate. If it is tight, reduce `BODY_W` by 0.1 to 0.2.
2. The pins should turn freely in the frame cradles.
3. The printed pins are the weak point. Setting `PRINT_PINS = False` gives blind holes for 2 mm steel pins instead.

## Known differences from the original Apple part

- A small rebate on the outer corner of each ear is not modeled.
- Mold witness lines and the part number on the back are left off.
- The depths of the spring recess and the groove in the tip bar are estimates, as is the pin height above the bottom edge of the cap.
- The tongue body is 21.7 mm wide to leave room for print growth. The original measures 21.7 to 21.9.
- The original has steel pins.

## Customizing

```bash
cd src
pip install -r requirements.txt
mkdir -p out
python3 apple_iic_door_lever.py out    # STEP, STL and 3MF
```

The variables most likely to need changing are `LIP_END_Y`, `BODY_W` and `PRINT_PINS`.

## Related

The [Apple IIc Drive Face](../apple-iic-drive-face/) in this repository is the face piece for the same drive, designed by Javier Rivera. This lever is a separate part and was modeled independently.

## Credits

Designed by Jon Milano (postsup2077), December 2026, with CAD modeling help from Claude. Not affiliated with or endorsed by Apple. No Apple drawings or service manual pages are included here.

Use at your own risk. This revision has not been test fitted.

## License

Copyright © 2026 Jon Milano.

Everything in this folder (models, drawings, images and source) is licensed under the **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License** ([full text](LICENSE.txt), [summary](https://creativecommons.org/licenses/by-nc-sa/4.0/)).

In plain terms:

- **You can** download, print, share and modify it for personal, club, archive, school or community use.
- **You must** credit the original design and link back here.
- **You can't** use it commercially: no selling the files, printed parts, kits, or prints-to-order, and no putting it behind a paywall.
- **If you remix it**, your version has to use this same license, so it stays free for everyone.

Want to do something the license doesn't cover? Open an issue and ask.
