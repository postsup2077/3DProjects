# Eiki Long Play Unit: Tall Film Guide Roller Stand (all printed)

A free-standing guide roller for 16 mm film, for use beside an Eiki 6000' Long Play Unit. The roller center sits 450 mm above the tabletop. Everything is printed: no screws, nuts or bearings.

![Preview](images/preview.png)

![Reinforced base](images/reinforced_base.png)

The first picture shows the stand with the original base. The second shows the reinforced base that replaces it.

**Status:** upright, sleeve, roller and key locked 2 Dec 2026 and printed. The foot and socket fit was confirmed with the fit-test socket on a Bambu P1S in PETG. The reinforced base was added 6 Dec 2026 after the original base proved wobbly under load; it has not been printed yet, so print the collar fit test first. The stability and stiffness figures below are calculated, not measured.

**License:** [CC BY-NC-SA 4.0](LICENSE.txt). Free to print, share and remix. No commercial use: do not sell the files, prints or kits.

## Files

| Path | What it is | Qty |
|---|---|---|
| `print/tall_1_base_tray_REINFORCED.stl` | 240 x 160 mm weighted base tray with a 90 mm braced tower that grips the upright for 88 mm | 1 |
| `print/tall_2_upright_lower.stl` | Lower half of the upright, 229 mm | 1 |
| `print/tall_3_upright_upper_with_axle.stl` | Upper half with the roller axle built in, 228.6 mm | 1 |
| `print/tall_4_joint_sleeve.stl` | Sleeve that joins the two halves | 1 |
| `print/tall_5_roller_round_bore.stl` | Flanged roller, 12.4 mm round bore, spins on the axle | 1 |
| `print/tall_6_wedge_key.stl` | Tapered key that holds the roller on | 2 (one spare) |
| `print/test/collar_fit_test.stl` | Top 16 mm of the tower. Print first and slide it over the thick body of the lower upright | 1 |
| `print/test/socket_fit_test.stl` | Just the foot socket. Checks the fit of the upright's foot and tenons | 1 |
| `print/original_base/tall_1_base_tray_ORIGINAL.stl` | The first base, 240 x 130 mm with a 28 mm socket. Works, but wobbles under load | alternate |
| `cad/*.step` | Editable solids for every part | |
| `src/` | CadQuery source. `tall_arm.py` and `strong_base.py` import `simple_arm.py`; keep all three together | |

## Printing (PETG, no supports)

- **Base:** as exported, 4 walls, 15 to 20% infill, brim off (it nearly fills a 256 mm bed and is 90 mm tall).
- **Upright halves:** lying flat as exported, 4 walls, 25 to 30% infill. Flat is what makes the axle strong.
- **Sleeve:** standing up as exported, 4 walls.
- **Roller:** wide flat lip on the bed, 0.12 mm layers, 4 walls, 25 to 40% infill.
- **Key:** flat.

## Assembly

1. Push the lower half into the base tower, plain foot down, until it bottoms out. It only fits one way round: the axle ends up pointing toward the wider side of the tray.
2. Push the sleeve onto the top of the lower half until it seats on the step.
3. Push the upper half into the sleeve, axle on the same side as the wider part of the tray.
4. Slide the roller onto the axle, flat lip toward the upright.
5. Push the key through the slot in the axle tip until it wedges.
6. Add weight to the tray (see below).

Wet-sand the two film lands and the inside of both roller lips (400, then 1000 grit). If the roller drags, sand the axle lightly.

## Key dimensions

| Feature | Value |
|---|---|
| Roller center above tabletop | 450 mm |
| Roller | 40 mm drum, 16.3 mm channel, 48 mm flat lip, 45.8 mm flared lip, 20.5 mm wide |
| Film contact | Outer 1.8 mm each side only; center relieved 0.35 mm |
| Axle | 12.0 mm round with one flat, roller bore 12.4 mm |
| Upright foot and tenons | 24 x 14 mm, socket clearance 0.2 mm per side with 0.35 mm crush ribs |
| Upright body | 24 x 26 mm |
| Base | 240 x 160 mm, tray about 410 cm3, tower 90 mm tall |

## Stability (calculated)

- With 1.5 kg total, the stand tips at about 3.9 N of pull along the film direction and about 2.2 N across it. With 2.0 kg, about 5.2 N and 3.0 N.
- On a smooth table it slides at roughly the same load. A rubber mat or tape helps.
- The tray holds about 1.7 kg of coins. A brick or weight plate on top also works.
- At a 3 N pull the upright flexes about 1 mm.

Run scrap film first.

## Changing the height

Edit `ROLLER_H` in `src/tall_arm.py` and run `python3 tall_arm.py OUTDIR` (needs CadQuery). Each upright half must stay under your bed length.
