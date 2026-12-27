# BOS-1 revision 3: light-tight parts (2026-12-17)

**Chosen version: inserts only.** Keep the printed front plate, 40 mm back box (no standoffs) and reader carrier. Print `order_station/BOS-1_PRINT_THIS.3mf`. Not printed or test fitted yet.

| Sheet | Parts | Filament |
| --- | --- | --- |
| 1 | Light insert, front liner (behind the front plate), back liner (tray inside the back box) | Blue or black PLA |
| 2 | Diffuser, 2 mm face | White PLA |

No tape is needed in the model: 0.05 % of the traced light reaches the sides or front of the case. Order: front liner on the back of the plate, light insert, diffuser, LED ring, carrier. Back liner into the box after the box is on the wall, then the board on it with foam tape no thicker than 2 mm, top edge about 1.5 mm below the top wall. `make_insert.py`, `make_liners.py`, then `make_one_file.py` make the file.

The rest of this file describes the fuller version with a new dark carrier, kept as a fallback if the insert is not enough.

Replaces the diffuser and the reader carrier, for the 72 mm LED ring. The front plate and the 40 mm deep back box from `rev2/` stay. Not printed or test fitted yet.

**Why:** light went through the thin white diffuser wall, the white reader carrier and its open slots into the box, then out through the white front plate and back box.

| Part | Change |
| --- | --- |
| Light shield (new, dark) | 3 mm wall round the light. Shows as a thin ring from the front, in the colour it is printed in |
| Diffuser (white) | Face 2.0 mm, was 0.8 mm |
| Reader carrier (dark) | 3 mm, was 2 mm. Locks into the shield. No open slots; the LED wire hole is behind the LED ring board |

Print files for the fuller version are in `rev3/bambu` (back box in `rev2/bambu`). One filament each, no colour changes, no supports:

| Print file | Filament |
| --- | --- |
| `1_BLACK_light_shield_and_carrier.3mf` | Black PLA (blue gives a blue ring at the front but may let a little light through) |
| `2_WHITE_diffuser.3mf` | White PLA |
| `BOS-1_rev2_back_box.3mf` | White PLA. Skip if the 40 mm deep box without standoffs is already printed |

Do not use metal-filled or carbon fibre filament: the card reader reads through the carrier and diffuser.

Assembly: diffuser into the shield from behind, shield into the front plate, LED ring into the shield with the LEDs facing the front, wires through the hole in the carrier, then the carrier with three M3 x 8 screws. Turn the LED ring so its wires line up with the hole. The reader is held in its frame with two dabs of hot glue at the corners, because the zip-tie slots let light out.

Assumed: LED ring inside diameter 58 mm (not measured), board 1.6 mm thick, LEDs no more than 1.6 mm tall and at least 1 mm in from the outer edge.

`make_light_parts.py` makes the parts, checks for clashes and traces light paths. `bambu/make_rev3_3mf.py` builds and slices the print files.
