# Eiki Long Play Unit: Repair Documents

The repair record for one Eiki 16mm 6000' Long Play Unit, serial LP 2216. It was bought as a parts-only unit with electrical issues and rewired on the bench in December 2026. The documents are posted for anyone repairing one of these, and for this unit's next owner.

![Wiring diagram, sheet 1](images/wiring_diagram_sheet1.png)

**Status:** both documents describe this one unit as rebuilt and metered. The repair log is the final edition of 10 Dec 2026. The wiring diagram was drawn on 12 Dec 2026 from that log. Other units may differ, and this board already differs from the factory drawing in the motor section.

**License:** [CC BY-NC-SA 4.0](LICENSE.txt). Free to share and adapt. No commercial use.

## Files

| File | What it is |
|---|---|
| `Eiki_LPU_LP2216_Wiring_Diagram.pdf` | Two sheets, US Letter. Sheet 1 shows the function switch's four sections, the ten lettered leads in their real colors, and what STOP, AUTOMATIC and REWIND each connect. Sheet 2 shows the six chassis harness wires on the board edge, the notes and the full wire list |
| `Eiki_LPU_LP2216_Repair_Log_Final.pdf` | 15 pages. How the control board works, what was found, the chronology, the wiring as built, mistakes caught and corrected, the meter verification record, the harness and first power-up, condition and notes for the next owner, advice for other repairers, and a parts reference |
| `images/wiring_diagram_sheet1.png` | Preview of sheet 1 of the wiring diagram |

## Safety

Mains is on the control board whenever the unit is plugged in, at every knob position. Neither knob disconnects it. Unplug the unit before opening it.

## Before you rely on these

- Every wired switch position was proven by meter on this unit. The unused switch positions are inferred from the pattern.
- The motor section of the function switch could not be wired from factory drawing 917-60123. The diagram shows the board as measured.
- The harness pad order is from the as-found photo. The red pad was metered to the motor triac's tab. The other pad notes are read from the board layout and the drawing, not metered.
- No electronic component was replaced. The original fault was never pinned to a single part. Dirty switch contacts and broken or missing switch leads are the most likely causes.
- Part values in the log were read from a low-resolution scan of the drawing. Confirm them on the board before ordering.

## Related printed parts

- [Spindle roller](../eiki-lpu-spindle-roller/)
- [Tall roller stand](../eiki-lpu-tall-roller-stand/)
- [Spindle locking caps](../eiki-lpu-spindle-locking-cap/)
- [Function knob set screw](../eiki-lpu-knob-set-screw/)

## Credits

Repair and documents by Jon Milano (postsup2077), December 2026, with help from Claude. Not affiliated with or endorsed by Eiki. No service manual pages are included here.
