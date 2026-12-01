# Eiki SSL Front Elevator Foot (3D-printed replacement)

A printable replacement for the cast front elevator foot on Eiki SSL 16 mm projectors (Eiki part **322-20401**). The original is a die-cast bar that carries both front rubber feet and the elevator stud, and it tends to break on the arm past the guide bar. This version copies the original's mounting points and leaves that arm solid.

![Render](images/render.png)

**Status:** the hole pattern and outline were checked with the 3 mm fit-test plate against an original casting from an Eiki SSL-O (serial 3580). Measurements came from that one unit. If yours differs, print the fit plate first and open an issue with what you find.

**License:** [CC BY-NC-SA 4.0](LICENSE.txt). Free to print, share and remix for yourself and the community. **No commercial use: do not sell the files, prints or kits.** See [License](#license) below.

---

## What's in this folder

| Path | What it is |
|---|---|
| `print/elevator_foot.stl` | The foot. Print this. |
| `print/rubber_feet_TPU_x2.stl` | Two rubber feet, laid out to print together in TPU. |
| `print/rubber_foot_TPU_x1.stl` | One rubber foot, if you only need one. |
| `print/test/fit_test_plate_3mm.stl` | 3 mm plate with the full outline and hole pattern. Print this first. |
| `print/test/hole_gauge.stl` | Test holes for the stud (11.4 to 13.6 mm) and guide bar (5.5, 7.0 mm). |
| `print/backup_stud/` | Printable Tr12×3 elevator stud and a 20 mm thread tester. Emergency spare only. |
| `cad/*.step` | Editable solids for Fusion 360, Onshape, FreeCAD, or a machine shop. |
| `docs/drawing_11x17.pdf` | Engineering drawing (ANSI B, 1:1), with sections and hole table. |
| `docs/paper_template_1to1.pdf` | Paper template. Print at actual size; the scale bar must measure 100 mm. |
| `src/` | CadQuery source. Every dimension is a variable at the top of the files. |

![Drawing](images/drawing.png)

## Key dimensions

Measured from the center of the foot screw on the end away from the guide bar (H1 on the drawing).

| Feature | Position (X, Y) | Size |
|---|---|---|
| Rubber foot screws (H1, H2) | 0, 0 and 176.0, 0 | Ø3.0 pilot for M3.5 × 10 |
| Elevator stud socket (H3) | 82.6, -13.5 | Ø11.8 blind, 9.0 deep, 6 key slots, Ø1.6 vent |
| Guide bar (H4) | 115.4, -5.0 | Ø7.0 through, Ø17.0 counterbore 8.8 deep on the floor side |
| Screw head clearance (H5, H6) | 71.7, 12.7 and 101.2, 11.2 | Ø10.0 through |

Overall 197 × 46.6 mm. Body 14.3 mm thick, end tabs 5.5 mm.

## Before you print the full part

1. Print `fit_test_plate_3mm.stl` (about 20 minutes).
2. Lay your broken foot flat, bracket face up. Set the plate on it **text side up, same way round**. Flipping it mirrors the pattern.
3. Check that the stud passes through the big hole, a 3 mm drill bit drops into each foot-screw hole, an M5 screw drops into the guide hole, and both 10 mm holes sit over the casting's holes.

If everything lines up, print the real part.

## Printing

**Foot:** PETG, floor side (rubber-foot side) down, no supports. 6 walls, 40% gyroid, 0.2 mm layers. Take care with first-layer squish: the engraving is on the bed face.

**Rubber feet:** TPU 95A, flat top on the bed, no supports, 4 walls, 40% infill. On Bambu printers with an AMS, feed TPU from the external spool.

**Backup stud (optional):** PETG, standing upright with a brim, 100% infill, slow. Print the 20 mm thread tester first and screw it into your knob. A steel Tr12×3 lead screw makes a better permanent spare.

## Hardware

- 2× M5 fender washers (15 mm OD), plus the original M5 lock washer and nut for the guide bar
- The original M3.5 × 10 rubber-foot screws and washers
- Slow-set two-part epoxy (JB Weld or similar)
- The original elevator stud (or a Tr12×3 rod, see below)

## Assembly

The stud is bonded into a keyed blind socket. The projector's weight pushes the stud down onto the socket floor, so the epoxy only has to stop it spinning or pulling out.

1. **Free the stud.** On the original, its lower end is peened into the casting. Saw it off flush with the casting's floor side (or file the peened lip flush and drive it out toward the bracket face).
2. **Prep.** File the stud end flat and square. Roughen the bottom 10 mm and the socket walls. Wipe both with alcohol.
3. **Protect the moving parts.** Grease the elevator knob threads and the guide bar with petroleum jelly so squeeze-out can't glue them.
4. **Start the stud.** Screw it up into the knob until 10 to 15 mm hangs below the bracket.
5. **Fit the foot.** Mount the guide bar with a fender washer on each side, nut finger-tight. Set the foot on plastic wrap under the projector.
6. **Bond.** Fill the socket about two-thirds with epoxy. Hold the knob still and turn the stud down until it bottoms. Tighten the guide nut, wipe off squeeze-out.
7. **Cure** 24 hours before using the elevator.
8. **Feet.** Screw the rubber feet on with the original screws. The 3 mm pilot holes take M3.5 screws directly in PETG.

**Lost reach:** a reused stud loses whatever was sawn off plus the 9 mm that sits in the socket. On the reference unit, maximum lift dropped by about 16 mm. Check full extension still leaves plenty of thread in the knob. If not, use a new Tr12×3 rod cut to about 116 mm (check it threads into your knob first).

## Customizing

```bash
cd src
pip install -r requirements.txt
mkdir -p out
python3 elevator_foot_v5.py out         # foot, fit plate, hole gauge (STL + STEP)
python3 template_v5.py                  # 1:1 paper template PDF
python3 eiki_ssl_feet_and_stud.py out   # rubber feet, backup stud, thread tester
```

- Engraving: change `ID_TEXT` in `elevator_foot_v5.py` to your model and serial (default `"EIKI SSL"`).
- Hole positions and outline: `geom.py`.
- Thickness, socket depth, hole sizes: the variables at the top of `elevator_foot_v5.py`.

## Credits

Designed by Jon Milano (postsup2077), November 2026, with CAD modeling help from Claude. Not affiliated with or endorsed by Eiki. Part numbers are given for reference only. No service manual pages are included here.

Use at your own risk. Check the part for cracks before trusting a projector to it, and don't leave a projector unattended on a new print until you're happy with it.

## License

Copyright © 2026 Jon Milano.

Everything in this folder (models, drawings, images and source) is licensed under the **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License** ([full text](LICENSE.txt), [summary](https://creativecommons.org/licenses/by-nc-sa/4.0/)).

In plain terms:

- **You can** download, print, share and modify it for personal, club, archive, school or community use.
- **You must** credit the original design and link back here.
- **You can't** use it commercially: no selling the files, printed parts, kits, or prints-to-order, and no putting it behind a paywall.
- **If you remix it**, your version has to use this same license, so it stays free for everyone.

Want to do something the license doesn't cover? Open an issue and ask.
