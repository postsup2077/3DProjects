# Eiki Long Play Unit: Spindle Locking Caps (smooth face)

Printed replacements for the knurled locking caps that screw onto the reel spindles of the Eiki 6000' Long Play Unit and hold the reels in place. The manual calls them spindle locking caps. This project has two sizes, each copied from an original cap: a small one for the front spindle and a big one for the rear spindle. Both use the same thread.

![Sections](images/section.png)

**Status:** updated 10 Dec 2026. Sized from caliper readings of original caps. Not yet fit-tested on a spindle, so print the thread test ring first and check each cap against your unit before running film.

**License:** [CC BY-NC-SA 4.0](LICENSE.txt). Free to print, share and remix. No commercial use: do not sell the files, prints or kits.

## Files

| Path | What it is |
|---|---|
| `print/lpu_locking_cap_SMALL_front_M8.stl` | Small cap, front spindle |
| `print/lpu_locking_cap_BIG_rear_M8.stl` | Big cap, rear spindle |
| `print/M8_thread_test_ring.stl` | Small hex ring with the same thread. Print this first. |
| `cad/` | Editable STEP solids of all three parts |
| `src/lpu_locking_cap.py` | CadQuery source. Builds both caps; every dimension is a variable at the top |

## Key dimensions

| Feature | Small (front) | Big (rear) |
|---|---|---|
| Grip diameter, across 12 ribs | 38.70 mm | 43.0 mm (ruler reading) |
| Grip height | 12.42 mm | 10.05 mm |
| Collar diameter | 33.19 mm | 36.04 mm |
| Collar height | 14.5 mm (ruler reading) | 13.0 mm (ruler reading) |
| Overall height | 26.9 mm | 23.1 mm |
| Collar end | Flat | 27.93 mm recess, 1.5 mm deep (depth estimated) |
| Face | Flat and smooth | Flat and smooth |
| Thread | M8 x 1.25, printed | M8 x 1.25, printed |

The spindle stud they fit is about 38 mm long with M8 x 1.25 thread on the last 15 mm. Because the thread is the same, either cap screws onto either spindle.

## Printing

PETG, smooth face on the bed, threaded bore opening upward, no supports. 4 walls, 25 to 40% infill, 0.16 mm layers or finer for the thread.

## Fitting

1. Print the test ring and spin it onto the spindle stud. It should turn by hand with no binding and no wobble.
2. If the ring is tight or loose, adjust `T_MAJOR` and `T_MINOR` in the source by 0.1 mm and re-export.
3. Print the caps, mount a reel, and screw each cap down until the collar seats flush against the reel.

## Notes

- The thread is printed plastic, so tighten by hand only.
- The original caps have a brass threaded insert and a metal badge on the face. These versions leave the face smooth, which suits a round sticker or badge of your own: about 34 mm on the small cap and up to 38 mm on the big one.
- Other collar-end details of the originals are cosmetic and are not reproduced.
