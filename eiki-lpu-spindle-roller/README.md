# Eiki Long Play Unit: Spindle Guide Roller (one piece, keyed)

A printed replacement for the nylon guide roller that the Eiki 6000' Long Play Unit manual calls for on the projector's supply (front) reel-arm spindle. It slides onto the spindle in place of a reel, and the film from the long play unit runs over it into the projector.

![Section](images/section.png)

**Status:** locked 2 Dec 2026. The 8.1 mm square bore was chosen with a printed bore gauge on the owner's projector spindle. This one-piece geometry was rebuilt from the earlier two-piece roller's dimensions, so compare your first print against the spindle and a strip of film before running a show.

**License:** [CC BY-NC-SA 4.0](LICENSE.txt). Free to print, share and remix. No commercial use: do not sell the files, prints or kits.

## Files

| Path | What it is |
|---|---|
| `print/lp_roller_KEYED_onepiece.stl` | The roller. Print this. |
| `cad/lp_roller_KEYED_onepiece.step` | Editable solid |
| `src/lp_roller_onepiece.py` | CadQuery source. Every dimension is a variable at the top |

## Key dimensions

| Feature | Value |
|---|---|
| Bore | 8.10 mm square, through, with lead-in chamfers |
| Drum (film contact) diameter | 40.0 mm |
| Channel between lips | 16.30 mm (16 mm film plus 0.35 mm side play) |
| Film contact | Outer 1.8 mm each side only; center relieved 0.35 mm |
| Flat lip (arm side) | 48.0 mm diameter, 1.4 mm thick |
| Flared lip (outer side) | 45.8 mm diameter, 45 degree flare above a 0.3 mm square step |
| Overall width | 20.5 mm |
| Film center from arm-side face | 9.55 mm |

## Printing

PETG, wide flat lip on the bed, no supports. 4 walls, 25 to 40% infill, 0.12 mm layers for a smoother flare.

## Fitting

1. Trim any squashed first layer from the flat lip.
2. Wet-sand the two narrow film lands and the inside faces of both lips (400, then 1000 grit).
3. Slide it onto the front spindle, flat lip toward the arm, and close the spindle latch. If the bore binds, ease it with a needle file.
4. Run scrap film first. The picture area should not touch the roller and the film edges should not climb the lips.

## Notes

- The roller is keyed, so it turns with the spindle and any drag in the front arm becomes light back tension. Do not run rewind with film threaded over it.
- It is 1.4 mm wider than a version with two flat lips. Check that your spindle latch closes over it.
- If your spindle is a different size, change `BORE_SQ` in the source and re-export.
