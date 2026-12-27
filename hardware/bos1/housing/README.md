# BOS-1 Beer Order Station: print and build notes

Wall-mounted RFID order station, 90 x 140 mm, 30 mm off the wall. Preview: `order_station_preview.png`. The front plate text is corrected to "TAP CARD FOR HAPPINESS" in the scripts and in `rev4/`, which is the current case. The print files in `bambu/` and `BOS-1_PRINT_THIS.3mf` were made before the correction; print the front plate from `rev4/bambu/BOS-1_rev4_PRINT_THIS.3mf`.

## Before printing

Measure your parts and update the settings at the top of `make_order_station.py` if they differ, then run it again:

| Setting | Default | Measure |
| --- | --- | --- |
| `LED_RING_OD` | 68.0 | Outside diameter of the 16-LED ring |
| `PN532_W`, `PN532_H` | 42.7 x 40.4 | PN532 board outline |
| `BOARD_POSTS`, `BOARD_OUTLINE` | 4 posts, board x -10 to 30, y 27.6 to 66.5 | Prototype board (40 x 38.9 mm) and its screw holes |

To run the script: `python -m pip install manifold3d trimesh numpy matplotlib`, then `python make_order_station.py`. `render_preview.py` redraws the preview.

## Parts

| File | Material, colour | Orientation | Notes |
| --- | --- | --- | --- |
| `1_front_plate.stl` | PLA or PETG, white | Face down (as saved) | Textured or smooth PEI sheet gives the front finish. The logo, top rule and "TAP CARD FOR HAPPINESS" (4.2 mm caps, strokes about 0.65 mm) are engraved 0.6 mm |
| `1b_front_plate_logo.stl` | Blue | Same position as the plate | For multi-colour printers: load both files as one object, assign blue to this one. Single-colour printers: skip it and fill the engraving with blue paint or a paint pen |
| `2_diffuser.stl` | PETG, white or clear | Face down | 0.8 mm face (4 layers at 0.2 mm). Seats in the 45 degree window in the plate, no supports |
| `2b_diffuser_ring.stl` | Blue | Same position as the diffuser | 2.5 mm blue ring on the outer edge of the diffuser face, inlaid 0.6 mm, so the tap area stands out from the white plate. Multi-colour printers: load with the diffuser as one object. Setting `DIFF_RING_W` (0 = no ring) |
| `3_reader_carrier.stl` | Any | Flat side down | Clamps the LED ring and holds the PN532 |
| `4_back_box.stl` | PETG, grey | Open side up | Four posts for the prototype board, cable entry, screw and keyhole mounting |
| `5_nameplate.stl` | Blue | Face down | "BOS-1" only, 8 mm tall (strokes about 1.2 mm wide). Sits in the 1 mm recess; double-sided tape. Or use an engraved lamacoid label, 60 x 14 mm |
| `5b_nameplate_text.stl` | White | Same position as the nameplate | Multi-colour printers only |

Suggested settings: 0.2 mm layers, 3 walls, 20 % infill, no supports for any part.

## Bambu Lab X1 Carbon files (AMS)

Folder `bambu\`. All files are Bambu Studio projects, sliced for an X1 Carbon with a 0.4 mm nozzle, 0.20 mm Standard, 3 walls, 20 % infill, no supports, Bambu PLA Basic.

| File | Parts | Filament | Time (slicer estimate) |
| --- | --- | --- | --- |
| `BOS-1_plate1_front_2colour.3mf` | Front plate with logo, nameplate, diffuser with blue ring | Slot 1 white PLA 45 g, slot 2 blue PLA 3.6 g | about 1 h 26 min |
| `BOS-1_plate2_box_and_carrier.3mf` | Back box, reader carrier | White PLA 74 g | about 1 h 31 min |
| `BOS-1_plate3_diffuser_ring_2colour.3mf` | Diffuser with blue ring only (for a front plate already printed) | Slot 1 white PLA 13.4 g, slot 2 blue PLA 0.7 g | about 24 min |
| `BOS-1_plate4_back_box.3mf` | Back box only (reprint for the shortened prototype board, 2026-11-26) | White PLA 62 g | about 1 h 14 min |

1. Open the file in Bambu Studio (File, Open project). It opens already sliced.
2. Smooth PEI plate: wash it with dish soap and water first. The front plate prints face down, so any fingerprint shows on the front.
3. Print, and in the AMS mapping step set filament 1 to your white PLA tray and filament 2 to your blue PLA tray.
4. The colour change only happens in the first 8 layers (logo, nameplate), so the prime tower is small.

If you change the model, run `make_order_station.py`, then `bambu\make_bambu_3mf.py`, then re-slice in Bambu Studio.

## Hardware

| Item | Qty | Use |
| --- | --- | --- |
| Neodymium disc magnet, 8 x 3 mm | 8 | Front plate to back box: 4 in the plate, 4 in the box posts. Glue in with CA glue or epoxy |
| M3 x 12 countersunk (flat head) screw | 4 | Only with `MAGNETS = False` (screw version); self-taps into the 2.5 mm holes |
| M3 x 8 pan head screw | 3 | Reader carrier to front plate bosses |
| #6-32 x 1/2 in flat head screw | 2 | Back box to a single-gang low-voltage bracket |
| #6 screws and drywall anchors | 2 | Only if not using a bracket; use the two keyholes |
| M2 x 6 mm pan head self-tapping screw | 4 | Prototype board to the four box posts (1.6 mm pilot holes) |
| Zip ties, 2.5 mm wide | 3 | PN532 (1), cable strain relief beside the cable entry (2) |
| Single-gang old-work low-voltage bracket | 1 | Behind the drywall; the cable comes through it |
| Double-sided tape | 1 | Nameplate |

## Electronics placement

- **LED ring:** sits on the diffuser skirt, LEDs facing the front, centred by the lip on the skirt. Wires go back through the notch in the carrier.
- **PN532:** in the frame on the back of the carrier, antenna side toward the front, held with two zip ties. Set its switches to SPI. Keep metal (screws, foil tape) away from the antenna area.
- **Prototype board (40 x 38.9 mm, cut from a 4 x 6 cm board through hole row 13):** carries the ESP32-S3-Zero on sockets, centred on the width, with two diodes and a resistor, all leads soldered. PN532 and 5 V in leads on the left, Pi serial and LED leads on the right. Top screws use the board's own corner holes; for the bottom screws, drill out the two end holes of row 12 to 2 mm. Screws to the four posts in the top half of the back box (M2 x 6 mm), 5 mm off the floor. Board outline in box coordinates: x -10 to 30, y 27.6 to 66.5. The back box from before 2026-11-26 has its lower posts in the wrong place for this board; reprint it (`BOS-1_plate4_back_box.3mf`).
- **Order of fitting:** screw the back box to the wall first. The top keyhole and the upper bracket screw sit under the board, so they cannot be reached once it is fitted.
- **Height:** the board top is 9.6 mm above the box floor. Over the board, the reader carrier comes down to 15.6 mm and the front plate's top boss (at x 0, y 40) to 17.6 mm, so parts on the lower half of the board must stay under 6 mm tall. Bend the PN532 leads flat under the top boss.

## Power and hidden wiring

The station runs on 5 V from a USB-C power outlet. There is no buck module.

1. Fit a single-gang old-work low-voltage bracket in the drywall where the station goes. The back box covers it, and its cable opening lines up with the bracket.
2. Bring the USB-C cable to the station through the bracket (hidden) or through the knock-out at the bottom edge (surface).
3. Use a 5 V USB-C supply rated 2 A or more. Load is about 0.5 A with the LED ring at moderate brightness (approximate).

The 12 V in-wall cable from the beer unloader and its 1 A fuse are not needed while the station runs from a USB-C supply.

## Link to the Raspberry Pi

Wired, not Wi-Fi: a 3-wire serial cable from the three PI lead holes at the right edge of the prototype board to a 3.3 V USB-to-serial adapter plugged into the Pi. The station keeps its own 5 V outlet for power.

| PI lead (top to bottom) | Zero pin | Adapter |
| --- | --- | --- |
| RX | GP8 | TXD |
| TX | GP7 | RXD |
| GND | GND | GND |

- 9600 baud, cable run 5 m or less. Twisted pair cable (for example one Cat6 pair for TX and GND, one for RX and GND) is best.
- Use an adapter with 3.3 V logic. Do not connect its 5 V or 3.3 V pin.
- The Zero's USB-C port faces the box's top wall with about 4 to 5 mm clearance, so a USB cable cannot be plugged in while the board is installed. To program the Zero, lift it out of its sockets.
- Firmware and message list: `firmware\main.py` and `firmware\BOS1_PROTOCOL.md`.

If the wall is fire-rated, or the run passes through one, check the requirements for penetrations before cutting.

## Assembly

1. Front plate face down. Drop in the diffuser (45 degree seat).
2. Place the LED ring on the diffuser skirt, LEDs down, inside the lip.
3. Fit the carrier and screw it to the three bosses (M3 x 8). It clamps the ring.
4. Zip-tie the PN532 into the carrier frame. Wire the PN532 and LED ring to the ESP32.
5. Screw the back box to the bracket and pull the USB-C cable through. Then screw the prototype board to the four posts (M2 x 6 mm) and plug in the power.
6. Fit the front plate (the lip locates it). The magnets hold it.
7. Stick on the nameplate.

## Magnets

The front plate is held by 8 magnets: 4 in hidden pockets in the back of the plate (1 mm of plastic covers them, nothing shows on the front) and 4 flush in the tops of the box corner posts. Plate magnet and post magnet meet face to face.

- **Polarity:** glue all 4 box magnets in first, same face up. Stack each plate magnet onto its box magnet so it orients itself, put a dab of glue on its top face, then press the plate on. The plate picks up the magnets in the right orientation. Let the glue set before pulling the plate off.
- **Removal:** a notch at the bottom edge of the box takes a coin or fingernail to lift the plate.
- **Reader:** the magnets are about 45 mm from the PN532 antenna. A steady magnetic field does not stop 13.56 MHz cards being read; keep magnets out of the area directly behind the tap window.
- **Screws instead:** set `MAGNETS = False` and run the script again. The plate gets 4 countersunk screw holes and the posts get pilot holes.
- **Tamper:** anyone can pull the plate off. If that matters, use the screw version.
