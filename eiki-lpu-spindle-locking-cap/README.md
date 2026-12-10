# Eiki Long Play Unit: Spindle Locking Cap (smooth face)

A printed replacement for the knurled locking cap that screws onto each reel spindle of the Eiki 6000' Long Play Unit and holds the reel in place. The manual calls it the spindle locking cap. The unit uses two, one per spindle, and both are the same part, so print this twice for a full set.

![Section](images/section.png)

**Status:** first release, 10 Dec 2026. Sized from caliper readings of an original cap. Not yet fit-tested on a spindle, so print the thread test ring first and check the cap against your unit before running film.

**License:** [CC BY-NC-SA 4.0](LICENSE.txt). Free to print, share and remix. No commercial use: do not sell the files, prints or kits.

## Files

| Path | What it is |
|---|---|
| `print/lpu_locking_cap_M8.stl` | The cap. Print two. |
| `print/M8_thread_test_ring.stl` | Small hex ring with the same thread. Print this first. |
| `cad/lpu_locking_cap_M8.step` | Editable solid of the cap |
| `cad/M8_thread_test_ring.step` | Editable solid of the test ring |
| `src/lpu_locking_cap.py` | CadQuery source. Every dimension is a variable at the top |

## Key dimensions

| Feature | Value |
|---|---|
| Thread | M8 x 1.25, printed, 20 mm deep from the collar end |
| Grip diameter | 38.70 mm across 12 ribs |
| Grip height | 12.42 mm |
| Collar diameter | 33.19 mm |
| Collar height | 14.5 mm (ruler reading) |
| Overall height | 26.9 mm |
| Face | Flat and smooth, 34.7 mm across inside the ribs |

The spindle stud it fits is about 38 mm long with M8 x 1.25 thread on the last 15 mm.

## Printing

PETG, smooth face on the bed, threaded bore opening upward, no supports. 4 walls, 25 to 40% infill, 0.16 mm layers or finer for the thread.

## Fitting

1. Print the test ring and spin it onto the spindle stud. It should turn by hand with no binding and no wobble.
2. If the ring is tight or loose, adjust `T_MAJOR` and `T_MINOR` in the source by 0.1 mm and re-export.
3. Print the cap, mount a reel, and screw the cap down until the collar seats flush against the reel.

## Notes

- The thread is printed plastic, so tighten by hand only.
- The original cap has a brass threaded insert and a metal badge on the face. This version leaves the face smooth, which suits a 34 mm round sticker or badge of your own.
- The collar end is flat. The original's stepped ring is cosmetic and is not reproduced.
