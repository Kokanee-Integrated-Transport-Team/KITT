# Gondola sensor brackets on the C-beam: print files

Print version of the concept in `../sensor_on_cbeam/`. Nothing has been printed, fitted or tested. Dimensions in mm, heights above the floor. "(est.)" marks an estimate. Date: 2026-12-21.

Other folders were only read. The concept folder is unchanged.

## What changed from the concept

1. **Top stop pair: no lights.** The top pair is behind the mountain cover, so it has no pylon, light bar, crossarm, sheave wheels or LEDs. It is the clamp pad, the arm and the sensor cabin, with a closed flat roof. Highest point 7.5 above the can centre (concept: 56.6), 21.2 below the rail top end.
2. **Pick-up pair: light moved to the front.** In the concept the light bar hung under the crossarm with the LEDs shining down. For a person standing 1000 in front with the eye at 1600, and the pick-up at 1094, the top of that bar is under the crossarm and only its 12 x 10 end faces the room: about 300 to 510 mm2 of lit face toward the eye for both brackets together. The light is now a white lamp, 14 wide x 57.8 high, on the front face of each cabin, facing the room: about 1390 to 1440 mm2 toward the eye (2.7 to 4.8 times the concept), with all sight lines clear of the gondola, the can and the bracket. The pylon, crossarm and sheave wheels stay as grey decoration with no wires in them.
3. **Colours.** Bodies grey ASA. Lamps white PLA with a 0.8 front wall over the LEDs (4 layers of 0.2).
4. **Small changes to the bracket body.** Top face lowered from 9 to 7.5 above the beam. Wire groove in the pad widened and deepened to 4.5 x 3.4 (was 4 x 2.8), because the pick-up bracket on the receiver side can have 6 wires.

## Files

| File | What it is |
|---|---|
| `SENSOR_BRACKETS_PRINT_THIS.3mf` | Bambu Studio project, 2 named plates. Saved unsliced; it slices when opened. |
| `stl/` | 10 STL files, each in its print position. |
| `brackets_3d.png` | A: pick-up pair with can, lamps lit. B: top pair, no lights. C: the view from 1 m in front at eye height 1.6 m. D: whole lift. |
| `brackets_parts.png` | Pick-up bracket and top bracket pulled apart, plate list, bought parts. |
| `check_sensor_bracket.json` | 22 checks, all pass, and the numbers. |
| `slice_result.json` | Weight and time per plate from the Bambu Studio command line. |
| `cb_model.py` | The parts as solids. Sizes at the top. Copy of the concept model, changed. |
| `cb_check.py` | `py cb_check.py`: the concept's clearance checks rerun on the new parts, plus the new checks. |
| `cb_build.py` | `py cb_build.py`: STL, 3MF, slice. Run after `cb_check.py`. |
| `cb_draw.py` | `py cb_draw.py`: the two pictures. |
| `bambu_out.py` | 3MF writer and slicer call. The writer is the project's `write_3mf` (copied from `../sensor_housings_signals/sig_build.py` and `order_station/bambu/make_bambu_3mf.py`) with a filament slot per part and plate names added. |
| `_fil_grey_asa.json` | Bambu ASA filament profile, flattened, for the command line slicer. |

## Plates

| Plate | Filament | Parts | Sliced |
|---|---|---|---|
| 1 | grey ASA (slot 1) | 2 top brackets (right, left), 2 pick-up brackets (right, left), 4 lids, 2 pylons, 2 crossarms, 4 sheave wheels, 2 lamp backers | 85 g, 3 h 23 min |
| 2 | white PLA (slot 2) | 2 lamps | 6 g, 13 min |

Total 91 g, 3 h 36 min. Sliced for an X1C, 0.4 nozzle, 0.20 layers, 3 walls, 15 % infill, no supports, brim on. The slicer shows a bed temperature warning on plate 1 because PLA is loaded in slot 2 of the same project; no PLA is printed on that plate.

"Right" is the +y side: on the right when you face the wall. The right and left brackets are mirror parts and both are in the file.

## Print settings and orientation

| Part | Qty | Lies on the bed | Notes |
|---|---|---|---|
| Top bracket, right and left | 1 + 1 | flat top face down, pad standing | 111 x 52 x 53.5. Bore and pocket roofs are bridges of 9 and 10.6 |
| Pick-up bracket, right and left | 1 + 1 | same | has the pylon socket in the roof and three small holes in the cabin front |
| Cabin lid | 4 | flat | |
| Pylon | 2 | upside down, collar on the bed | solid |
| Crossarm | 2 | flat, bearings up | |
| Sheave wheel | 4 | flat | |
| Lamp backer | 2 | back face down, wire channel up | |
| Lamp, white PLA | 2 | front face down | the 0.8 front wall is the first 4 layers |

ASA: closed chamber. No supports on any part.

## Bought parts, both stops

| Item | Qty |
|---|---|
| M5 x 10 button head screw | 8 (2 per bracket) |
| M5 T-nut for the 20 series slot | 8 |
| Infrared break-beam pair, 3 mm LED type | 2 |
| 10 mm addressable LED strip, piece of 3 LEDs, 50 long | 2 (pick-up lamps only; the concept had 4) |
| 1.75 filament offcuts | 4 axles about 9 long, 2 pins about 8 long (pylon to crossarm), 4 pins about 4 long (lamp backer to cabin) |
| Wire, glue, foam behind each sensor | |

The slot covers and wire saddles of the concept are still needed for the wire run. They are not in this print file.

## Assembly

1. Push a sensor half into each cabin with the LED in the 3.4 hole, foam behind it, wires into the arm. Fit the lid.
2. Pick-up brackets only: stick the 3 LED strip on the lamp backer with its top end at the top of the backer. Solder three wires at the lower end, lay them in the channel and pass them through the centre hole. Pin the backer to the cabin front with two filament pins and glue, wires through the 4.4 hole into the cabin. Press the white lamp over the backer.
3. Pick-up brackets only: glue the pylon into the roof socket. Pin and glue the crossarm on the pylon; its front end rests on the lamp. Fit the two wheels on filament axles.
4. Pass the wires through the arm and out through the pad into the groove. Fix the bracket with two M5 x 10 into T-nuts in the rear side slot. Slide it up or down until the beam is on the can centre line, then tighten.

## Wiring note

- Emitter half: 2 wires. Receiver half: 3 wires. Each lamp: 5 V, GND and data in.
- The two lamps can share one data line, so both show the same colour and no data wire has to cross from one side to the other.
- Worst side is the pick-up receiver: 6 wires if nothing is shared, 4 if the sensor and the lamp share 5 V and GND. The pad groove is 52 % full with 6 wires of 1.3 (est.).
- The top pair has sensor wires only.
- Which controller pins the sensors and the lamp data go to is not set here. It must be confirmed on the board.

## Checks

All 22 pass. The clearance checks of the concept were rerun against the gondola sweep (plan outline of gondola, can and cart from 984 to 2521, with 6 over-travel each end).

| Check | Result |
|---|---|
| Top bracket to everything that travels | 3.5 (rule 3), pass |
| Pick-up bracket to everything that travels | 3.5 (rule 3), pass. Lamp 8.5, crossarm 8.0, pylon 7.0 |
| Gondola to arm and cabin, in plan | 7.0 each side |
| Slot covers and saddles to the cart | 6.9, pass |
| Overlap with rail, wall brackets, shelf, ramp | none at either stop. Pick-up pad is 12.7 under wall bracket 1; top pad is 4.3 above the shelf |
| Beam clear with an empty gondola, blocked by the can | pass at both stops |
| Hex key reaches the M5 screws | pass at both stops |
| Top pair has no light parts | pass |
| Pick-up light seen from 1 m in front at 1.6 m | pass |
| White wall over the LEDs 0.6 to 0.8 | 0.8, pass. LED to wall 6.6 |
| STL files watertight, bed fit, slices without supports | pass |

## Not verified

1. Slot position and size on the bought C-beam; T-nut type.
2. Sensor body size, LED position and beam range across 156.
3. All fits: lid, pylon spigot, filament pins, lamp on its backer, backer on the cabin.
4. How even the lamp looks. The LEDs are 6.6 behind a 0.8 wall, so three bright spots are likely.
5. Stray light from the lamp into the receiver. The lamp is on the front of the cabin and the receiver looks along the track, so it should be less than in the concept. Not tested.
6. ASA shrink on the 111 long bracket and the M5 slot sizes.
7. Ceiling height, shelf and mountain cover positions (estimates in the other models).

## Open questions

1. Keep the pylon, crossarm and wheels at the pick-up as decoration, or leave them off there too? Without them the pick-up bracket is the top bracket plus the lamp.
2. Lamp colours: green for can ready and white for moving, as in the concept?
3. Where is the controller: at the top or near the pick-up? This sets the long wire run.
