# Train control panel: print and build notes

Modular wall panel for the EX-CSB1 command station, the Keyestudio Mega 2560 (with sensor shield) and the Raspberry Pi 5 in its CanaKit Turbine case. Preview: `panel_preview.png`.

Each module is 150 x 150 mm (6 x 6 in) and 56 mm deep: a back plate on the wall, a tray for the device, and a cover. Three modules in a row with the cable channel below take 450 x 180 mm of wall.

## Device sizes used

| Device | Size (mm) | Source |
| --- | --- | --- |
| EX-CSB1 board | 69.9 x 57.2 x 12.7 | Measured (2.75 x 2.25 x 0.5 in) |
| Pi 5 in CanaKit Turbine case | 95.3 x 63.5 x 31.8 | Measured (3.75 x 2.5 x 1.25 in) |
| Mega 2560 R3 | 101.6 x 53.3, shield assumed 25 mm tall in total | Standard Mega outline |

Mega tray standoffs use the standard Arduino Mega 2560 R3 hole pattern. Lay the board on the printed tray and check that the six holes line up before fitting it. The EX-CSB1 has no published hole pattern, so its tray holds the board by the corners on ledges, with two clamp tabs on top.

## Bambu Lab X1 Carbon files (AMS: slot 1 white PLA, slot 2 blue PLA)

Folder `bambu\`. Sliced with 0.20 mm Standard, 3 walls, 20 % infill, no supports, Bambu PLA Basic.

| File | Parts | Filament | Time (slicer estimate) |
| --- | --- | --- | --- |
| `PANEL_1_module_command_station.3mf` | Back plate, EX-CSB1 tray, 2 clamp tabs, 2 joiner keys | White 80 g | about 2 h |
| `PANEL_2_module_controller.3mf` | Back plate, Mega tray, 2 joiner keys | White 86 g | about 2 h |
| `PANEL_3_module_raspberry_pi.3mf` | Back plate, Pi tray, 2 joiner keys | White 86 g | about 2 h |
| `PANEL_4_cover_command_station.3mf` | Cover with 40 mm fan grille, "COMMAND STATION" label | White 144 g, blue 0.5 g | about 3 h 5 min |
| `PANEL_5_cover_controller.3mf` | Cover, "CONTROLLER" label | White 146 g, blue 0.5 g | about 3 h |
| `PANEL_6_cover_raspberry_pi.3mf` | Cover with front vents, "RASPBERRY PI" label | White 143 g, blue 0.5 g | about 3 h 10 min |
| `PANEL_7_cable_channels.3mf` | 3 channels, 3 lids | White 112 g | about 2 h 20 min |

Total about 19 h and 890 g of white PLA. Covers print face down on the smooth plate; wash it first. Map filament 1 to white and filament 2 to blue at print time.

STL files for every part are in `stl\`. To change a size, edit the settings at the top of `make_panel.py`, run it, then run `make_panel_bambu.py` to rebuild and re-slice the plates.

## Hardware

| Item | Qty | Use |
| --- | --- | --- |
| Neodymium disc magnet, 8 x 3 mm | 24 | 4 in each back plate, 4 in each cover. Glue in with CA glue |
| M3 x 8 pan head self-tapping screw | 18 | 4 per tray into the grid bosses, 2 per cover through the underside into the lock tabs |
| M3 x 6 screw | 8 | 6 for the Mega on its standoffs, 2 for the EX-CSB1 clamp tabs |
| Hook-and-loop strap, 20 mm wide, about 300 mm | 1 | Holds the Pi case in its tray (two slots each side) |
| 40 x 40 x 10 mm fan, 5 V | 1 | Optional, inside the command station cover; 4 x M3 x 16 screws and nuts. Power from 5 V, not the 12 to 25 V track supply |
| #8 wall screws and anchors | 12 | 2 per back plate, 2 per channel (keyholes) |

## Assembly

1. Glue the magnets: all 12 back plate magnets same face up first. Stack each cover magnet on its back plate magnet, put glue on top, press the cover on, and let it set so the polarity is right.
2. Hang the back plates level on the wall (keyholes at the top), 150 mm apart. Push the joiner keys into the dovetail sockets between neighbouring plates (2 per joint).
3. Hang the cable channels directly under the plates.
4. Screw each tray to the grid (M3 x 8 into the four bosses at +/-25 mm), then fit the devices: Mega on its standoffs, EX-CSB1 on its corner ledges with the two clamp tabs, Pi case in its corners with the strap.
5. Snap out the cover knock-outs you need: left and right for cables between modules, bottom for the channel. They are 0.6 mm thick and break out along the edges.
6. Put the covers on (magnets hold them) and fit the two lock screws on the underside of each.

## Airflow

- Every cover has slots in the top and bottom walls: cool air in low, warm air out high.
- The EX-CSB1 runs hot at high track current. Its board sits 8 mm above the tray on corner ledges, with an open tray centre underneath. The cover takes a 40 mm fan.
- The Pi case exhausts through its base. The tray lifts it 6 mm on corner pads over an open centre, and the cover has front vents over the case fan.

## Adding modules later

The back plate grid (25 mm pitch, M3) takes a new tray for any board. Print another back plate and cover (change the label in `make_panel.py`), join it with two keys, and add a channel section. Power supplies can go in a fourth module when you decide where they live.
