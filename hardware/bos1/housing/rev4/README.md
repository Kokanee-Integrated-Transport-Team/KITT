# BOS-1 case, revision 4 (2026-12-19)

Full reprint. Print `bambu/BOS-1_rev4_PRINT_THIS.3mf`. The STL files named below are not in the repository; the scripts write them. Not printed or test fitted yet.

| Sheet | Parts | Filament | Slicer estimate |
| --- | --- | --- | --- |
| 1 | Front plate, light shield and diffuser as one piece | White and blue, both used on every layer up to 9 mm | 206 min, 51 g white, 43 g blue (includes colour-change waste) |
| 2 | Reader carrier (solid infill) | Blue or black | 24 min, 19 g |
| 3 | Back box | White | 94 min, 83 g |

The one-piece front is built by `make_one_piece.py`. The separate shield and diffuser models (`1_light_shield.stl`, `2_diffuser.stl`) remain in this folder if a single-colour print is wanted.

The file is saved unsliced. Check the filament on each sheet in Bambu Studio before printing. No supports.

## Changes from revisions 2 and 3

1. Front plate wording corrected to "TAP CARD FOR HAPPINESS".
2. Back box magnet pockets are 3.5 mm deep (were 3.0 mm) for 8 x 3 mm magnets, so extra glue does not hold the plate off. The front plate pockets are unchanged at 3.0 mm.
3. Two USB-C cable openings in the bottom wall, each 15 mm wide:
   - right, seen from the front (x +4 mm): the ESP32-S3-Zero port, 15 mm tall. Used for power now and for the Pi data cable later.
   - left (x -20.8 mm): the 5 V power port J6 on station board v1.1, 9.6 mm tall.
4. Guides and two M3 screw posts on the floor for station board v1.1 (54 x 46 mm), at the bottom of the box, board underside 4 mm above the floor. Two M3 x 6 or M3 x 8 self-tapping screws with washers clamp the board edges.
5. The dark light shield and dark reader carrier from revision 3 replace the inserts and liners. The light trace gives no light outside the window with these two parts. The reader is held in its frame with two dabs of hot glue.
6. The surface raceway knock-out is removed; the right-hand USB opening replaces it. The back cable entry, keyholes and bracket screw holes are unchanged.

## Using the prototype board for now

Stick the prototype board to the floor at the bottom of the box with foam tape, turned so the Zero's USB-C port faces the right-hand opening. Plug the cable in first to line it up. The opening is tall enough for the Zero at that height (assumed 2 mm tape, 8.5 mm sockets).

## Not verified

- Height of the Zero's USB-C port above station board v1.1 (13.6 mm assumed: 8.5 mm socket, 2.5 mm header spacer, 1 mm board, 1.6 mm to the port centre). The opening allows 9 mm below and 6 mm above this.
- LED ring inside diameter 58 mm, LEDs no more than 1.6 mm tall (as revision 3).
- The lower wall screw and the bottom keyhole sit under the station board. Screw the box to the wall before fitting the board.
- LED ring wires leave connector J4 close to the bottom of the reader frame: bend them sideways.

Scripts: `make_case.py`, `make_light_parts.py` (fit check, light trace, `rev4_section.png`), `make_pictures.py`, `make_print_file.py`.
