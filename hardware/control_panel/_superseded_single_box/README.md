# Train control enclosure: print and build notes

One wall enclosure for the EX-CSB1 command station, the Keyestudio Mega 2560 with sensor shield and the Raspberry Pi 5 in its CanaKit Turbine case, with a spare area for a future board or power supply. Preview: `enclosure_preview.png`.

Outside size 222 x 206 x 57 mm (8.7 x 8.1 x 2.2 in). It is laid out like an electrical enclosure: a back box fixed to the wall takes all the wiring, and a flat lid lifts off without disturbing any cable.

## Layout (looking at the open box)

| Area | Contents |
| --- | --- |
| Top left | Mega + sensor shield on standoffs |
| Top right | EX-CSB1 on corner ledges, 40 mm fan in the lid above it |
| Bottom left | Pi 5 case, raised 6 mm, held with a strap; vents in the lid above it |
| Bottom right | Spare, about 95 x 65 mm on the screw grid, for a future board or power supply |
| Bottom strip | Wiring gutter, 38 mm tall, the full width, above the gland plate |

The floor has a 25 mm grid of M3 screw bosses, so a new tray for any board can be added anywhere on it.

## Wire entries

| Where | What | Use |
| --- | --- | --- |
| Bottom | Screw-on gland plate (4 x M3), 174 x 44 mm | Knock-outs: 2 x 20.5 mm (M20 gland or 1/2 in grommet), 2 x 16.5 mm (M16 gland), 1 x 60 x 10 mm slot for a bundle of sensor wires. Print a new plate if the cables change |
| Left and right sides | Knock-outs, each side: 1 x 20.5 mm round, 1 x 42 x 12 mm slot | Cables to the side, or into a neighbouring enclosure |
| Back | Knock-out 120 x 20 mm in the gutter | Cables through a hole in the wall behind |

Knock-outs are 0.6 mm thick. Snap out only the ones you use, and clean the edge with a knife. Suggested use: track outputs through M16 glands, the sensor bundle through the slot, Ethernet and USB through a 20.5 mm hole with a split grommet (an RJ45 plug fits through 20.5 mm).

## Bambu Lab X1 Carbon files (AMS: slot 1 white PLA, slot 2 blue PLA)

Folder `bambu\`. Sliced with 0.20 mm Standard, 3 walls, 20 % infill, no supports, Bambu PLA Basic.

| File | Parts | Filament | Time (slicer estimate) |
| --- | --- | --- | --- |
| `ENCLOSURE_1_back_box.3mf` | Back box | White 253 g | about 5 h 24 min |
| `ENCLOSURE_2_lid.3mf` | Lid with blue labels, fan grille, Pi vents | White 116 g, blue 0.6 g | about 2 h 30 min |
| `ENCLOSURE_3_trays_and_gland_plate.3mf` | Mega, EX-CSB1 and Pi trays, gland plate, 2 clamp tabs | White 67 g | about 1 h 47 min |

Total about 9 h 40 min and 437 g of white PLA. The lid fills the bed, so it has no prime tower; its few colour changes purge into the X1C waste chute. The lid prints face down: wash the smooth plate first.

STL files are in `stl\`. To change a size, edit the settings at the top of `make_enclosure.py` (the trays come from `make_panel.py`), run it, then run `make_enclosure_bambu.py` to rebuild and re-slice. The earlier separate-module design is kept in `_superseded_modular\`.

## Hardware

| Item | Qty | Use |
| --- | --- | --- |
| Neodymium disc magnet, 8 x 3 mm | 8 | 4 in the box corner columns, 4 in the lid. CA glue |
| M3 x 12 countersunk self-tapping screw | 2 | Lid lock screws, bottom corners |
| M3 x 8 pan head self-tapping screw | 16 | 4 per tray into the grid bosses (12), gland plate (4) |
| M3 x 6 screw | 8 | Mega on its standoffs (6), EX-CSB1 clamp tabs (2) |
| Hook-and-loop strap, 20 mm wide, about 300 mm | 1 | Pi case to its tray |
| 40 x 40 x 10 mm fan, 5 V, with 4 x M3 x 16 screws and nuts | 1 | Optional, in the lid over the EX-CSB1. Run it from 5 V, not the 12 to 25 V track supply |
| Cable glands M16 and M20, or rubber grommets | as needed | Gland plate holes |
| #8 wall screws and anchors | 4 | 2 keyholes at the top, 2 countersunk holes in the gutter |

## Assembly

1. Glue the 4 box magnets in, all the same face up. Stack each lid magnet on its box magnet, put glue on top, press the lid on, and let it set so the polarity is right. The lid magnets stand 1 mm proud; the box pockets are 1 mm deeper to suit.
2. Snap out the knock-outs you need. Hang the box on the two top keyholes, level it, and fix the two gutter screws.
3. Screw the three trays to the grid (M3 x 8), then fit the devices: Mega on its standoffs, EX-CSB1 on its corner ledges with the two clamp tabs, Pi case in its corners with the strap.
4. Fit glands or grommets to the gland plate, pass the cables through, and screw the plate on. Run wires along the gutter to each device.
5. Fit the lid (magnets hold it) and the two countersunk lock screws at the bottom corners.

## Checks done in software

- No part touches another, and no device touches a tray, the box or the lid.
- Clearance from each device to the inside of the lid: Pi case 6.2 mm, Mega with shield 11.0 mm (25 mm total height assumed), EX-CSB1 23.3 mm.
- Lid magnets, lock screws and gland plate screws line up with their holes in the box.

## Before printing

- Mega tray: it uses the standard Arduino Mega 2560 R3 hole pattern. Check the six holes against your Keyestudio board.
- Pi case: the 6.2 mm clearance relies on your 1.25 in height measurement. If the case is taller, raise `INNER_H` in `make_enclosure.py`.
