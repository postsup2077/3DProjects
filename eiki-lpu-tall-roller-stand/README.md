# Eiki Long Play Unit: Tall Film Guide Roller Stand (all printed)

A free-standing guide roller for 16 mm film, for use beside an Eiki 6000' Long Play Unit. The roller center sits 450 mm above the tabletop. Everything is printed: no screws, nuts or bearings.

![Preview](images/preview.png)

**Status:** locked 2 Dec 2026. The foot and socket fit was confirmed with the fit-test socket on a Bambu P1S in PETG. The stability and stiffness figures below are calculated, not measured.

**License:** [CC BY-NC-SA 4.0](LICENSE.txt). Free to print, share and remix. No commercial use: do not sell the files, prints or kits.

## Files

| Path | What it is | Qty |
|---|---|---|
| `print/tall_1_base_tray.stl` | 240 x 130 mm weighted base tray with the upright socket | 1 |
| `print/tall_2_upright_lower.stl` | Lower half of the upright, 229 mm | 1 |
| `print/tall_3_upright_upper_with_axle.stl` | Upper half with the roller axle built in, 228.6 mm | 1 |
| `print/tall_4_joint_sleeve.stl` | Sleeve that joins the two halves | 1 |
| `print/tall_5_roller_round_bore.stl` | Flanged roller, 12.4 mm round bore, spins on the axle | 1 |
| `print/tall_6_wedge_key.stl` | Tapered key that holds the roller on | 2 (one spare) |
| `print/test/socket_fit_test.stl` | Just the socket. Print first to check the fit | 1 |
| `cad/*.step` | Editable solids for every part | |
| `src/` | CadQuery source. `tall_arm.py` imports `simple_arm.py`; both are needed | |

## Printing (PETG, no supports)

- **Base:** as exported, 15% infill, brim off (it nearly fills a 256 mm bed).
- **Upright halves:** lying flat as exported, 4 walls, 25 to 30% infill. Flat is what makes the axle strong.
- **Sleeve:** standing up as exported, 4 walls.
- **Roller:** wide flat lip on the bed, 0.12 mm layers, 4 walls, 25 to 40% infill.
- **Key:** flat.

## Assembly

1. Push the lower half into the base socket, plain foot down, until it bottoms out.
2. Push the sleeve onto the top of the lower half until it seats on the step.
3. Push the upper half into the sleeve, axle pointing over the tray.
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
| Base | 240 x 130 mm, tray about 330 cm3 |

## Stability (calculated)

- With 1.5 kg total, the stand tips at about 3.9 N of sideways pull at the roller. With 1.0 kg, about 2.6 N.
- On a smooth table it slides at roughly the same load. A rubber mat or tape helps.
- The tray holds about 1.3 kg of coins. A brick or weight plate on top also works.
- At a 3 N pull the upright flexes about 1 mm.

Run scrap film first.

## Changing the height

Edit `ROLLER_H` in `src/tall_arm.py` and run `python3 tall_arm.py OUTDIR` (needs CadQuery). Each upright half must stay under your bed length.
