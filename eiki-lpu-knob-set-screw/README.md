# Eiki Long Play Unit: Function Knob Set Screw

A printable replacement for the small locking screw in the STOP / AUTOMATIC / REWIND knob of the Eiki 6000' Long Play Unit. The screw threads through the side of the knob and bears on the flat of the switch shaft. It is a headless M4 x 0.7 slotted grub screw, in four lengths so you can pick the one that sits flush.

![Sections](images/section.png)

**Status:** modeled 11 Dec 2026 from caliper readings of one knob. Not yet printed or fit-tested, so the thread fit is unproven. Print the plate and try each length before relying on it.

**License:** [CC BY-NC-SA 4.0](LICENSE.txt). Free to print, share and remix. No commercial use: do not sell the files, prints or kits.

## Files

| Path | What it is |
|---|---|
| `print/LPU_knob_setscrew_M4_plate.stl` | All four lengths on one plate, left to right: 6.5, 7.0, 7.5 and 8.0 mm. Print this first |
| `print/LPU_knob_setscrew_M4x6.5.stl` to `M4x8.0.stl` | Each length on its own |
| `src/lpu_knob_set_screw.py` | Python source (numpy, trimesh, manifold3d). Lengths, clearance and slot size are variables at the top |

There is no STEP file. The screw is generated directly as a mesh by the script.

## Key dimensions

| Feature | Value |
|---|---|
| Thread | M4 x 0.7, cut 0.15 mm under nominal on diameter for print clearance |
| Lengths | 6.5, 7.0, 7.5 and 8.0 mm |
| Driver slot | 1.0 mm wide, 1.5 mm deep, for a small flat-blade driver |
| Ends | 45 degree chamfer on both |

The knob these were sized for:

| Feature | Reading |
|---|---|
| Knob outside diameter | 19.38 mm |
| Knob height | 13.05 mm |
| Shaft bore | 5.94 mm (a 6 mm shaft with a flat) |
| Wall at the screw hole | 6.74 mm |
| Threaded hole, inside | 3.31 mm (M4 tap size) |

The screw is headless because the knob's hole has no countersink, so a flat-head screw cannot sit flush.

## Printing

PETG, standing upright with the slot on top, no supports. 0.08 to 0.12 mm layers, 3 or more walls (it comes out solid), a slow outer wall and a small brim, since the footprint is under 4 mm across.

## Fitting

1. Line the knob's screw hole up with the flat on the shaft.
2. Start with the 7.5 mm screw. The right one is the longest that ends flush with, or just below, the knob surface when snug. The depth of the shaft's flat was not measured, so this has to be found by trying.
3. Stop at snug. A printed M4 thread only takes light torque, which is enough for a selector knob.

## Notes

- If the printed thread strips or will not start, a steel M4 x 8 slotted set screw does the same job.
- If the fit is tight or loose, change `CLR` in the source by 0.025 mm and re-export.
