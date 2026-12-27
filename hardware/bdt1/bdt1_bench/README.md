# Glacier Station: bench set print file

Glacier Station is the train can unloader, layout P3 (two plates lift the can off the flat car). This folder holds one print file with every printed part needed for a bench test of lifting a can off a car and rolling it off. The design is the one in `../pusher_test_p3/`; nothing in that folder was changed and no part was redesigned. Nothing here has been printed or tested.

## Files

| File | What |
|---|---|
| `BDT1_BENCH_PRINT_THIS.3mf` | The print file: 3 named plates, Bambu X1 Carbon, 256 x 256 bed, PLA. Saved unsliced, so Bambu Studio slices it for the printer in use |
| `bench_plates.png` | Top view of each plate with part names and sizes |
| `bench_check.json` | Layout checks, part positions and the slicer result |
| `slice_result_bench.json` | Weight and time per plate from the Bambu Studio command line |
| `make_bench_set.py` | Builds all of the above from the P3 STL files. `py -B make_bench_set.py` |

## Plates

Weights and times are slicer estimates (Bambu Studio command line, X1C 0.4 preset, PLA).

| Plate | Parts | Qty | Weight | Time |
|---|---|---|---|---|
| 1 Wall carriage, bench ramp, two tie bars, pinion | Wall carriage with the long rack | 1 | 169 g | 3 h 53 min |
| | Bench ramp with fences, stop and beam 2 posts | 1 | | |
| | Tie bar and wire route | 2 | | |
| | Pinion, 14 teeth, collar pocket | 1 | | |
| 2 Room tower, wall stand, room stand | Room tower with deck, motor seat and rod blocks | 1 | 300 g | 6 h 45 min |
| | Wall stand: land, two rod posts, switch pedestals, beam post | 1 | | |
| | Room stand with switch pedestals and beam post | 1 | | |
| 3 Room carriage, room plate, wall plate, two gauges | Room carriage with the short rack | 1 | 212 g | 4 h 28 min |
| | Room plate | 1 | | |
| | Wall plate | 1 | | |
| | Train outline gauge 45 x 80 | 1 | | |
| | Setting gauge | 1 | | |

Total: 3 plates, 13 pieces, 681 g, 15 h 06 min. The P3 file had the same parts on 7 plates (8 with the electronics bay).

Three plates is the least for these parts in their P3 print orientation: the eight long parts are 183 to 224 long and together 636 wide, and a plate is 256 wide.

If the two gauges are already printed from an earlier layout, delete them from plate 3 in Bambu Studio (about 36 g and 40 min less, from the P3 slice).

## Print settings

PLA, 0.4 nozzle, 0.24 layer, 4 top and 4 bottom layers, no supports. The settings below are stored in the file for each part, so nothing has to be set by hand.

| Part | Walls | Infill | Printed |
|---|---|---|---|
| Room tower | 4 | 30% | On its back: deck and rod bores upright |
| Wall carriage | 4 | 30% | Top face down, pin bosses up |
| Room carriage | 4 | 30% | Top face down, pin bosses up |
| Wall stand | 4 | 30% | As used |
| Pinion | 4 | 100% | Gear down, hub up |
| Room plate, wall plate | 2 | 15% | As used, edge up |
| Room stand, bench ramp | 2 | 15% | As used |
| Tie bars | 2 | 15% | On its side |
| Setting gauge | 2 | 15% | Lugs up (turned 90 degrees flat on the bed to fit) |
| Outline gauge | 2 | 15% | On its end |

Any infill from 25 to 40% is acceptable on the tower, the carriages and the wall stand; 30% is what the file uses and what the P3 file used. The P3 file printed every part at 4 walls and 30%. To print the two plates and the room stand that way too, select them on the plate and change walls and infill in the object settings.

Layout rules used: at least 4 between parts (smallest 4.4), 3 to the bed edge, and clear of the front left corner the X1 keeps free.

## Bought parts for the bench test

From the P3 README, with the electronics bay items taken out.

| Part | Qty |
|---|---|
| Steel rod 8 dia x 200, hardened and ground (linear shaft) | 2 |
| Linear ball bushing LM8LUU, 8 x 15 x 45 | 4 |
| Steel dowel pin 8 dia x 90, hardened (or 90 cut from 8 mm linear shaft, ends chamfered) | 4 |
| Steel set screw collar, 8 bore, 8 wide, about 16 outside: CLOSED hard stops on the rods | 2 |
| Ball bearing 625ZZ, 5 x 16 x 5 | 2 |
| M5 x 25 screw and M5 washer for the two bearings | 2 + 2 |
| Steel set screw collar, 5 bore, 10 outside, 6 wide, with an M3 x 8 screw in place of its own: pinion hub | 1 |
| M3 brass heat-set insert and M3 x 6 cup point set screw: plate lugs (8) and carriage bosses (8) | 16 + 16 |
| M3 x 10 set screw, flat point: hold-down fingers | 4 |
| M3 x 8 self tapping pan head: rod locks (4), tie bars (4) | 8 |
| M3 x 8 machine screw: motor to the tower deck | 4 |
| NEMA 17 motor, 5 mm D shaft (on hand) | 1 |
| Lever microswitch, KW11 or SS-5GL size, and M2 x 10 self tapping screws | 6 + 12 |
| IR break-beam pair, 3 mm, 5 V, open collector output | 2 |
| Wood screw 3.5 x 16: tower 4, room stand 4, wall stand 4, bench ramp 4 | 16 |
| Plywood about 480 x 300, any thickness, no cut, with a length of track | 1 |
| Rev H control board with ESP32-S3-Zero and TMC2209 | 1 |
| Flat car and cans for the test | as needed |

Not needed without the bay: the 40 mm fan, the terminal strip, six M3 x 12 screws, eight M3 x 8 board screws and three wood screws.

## Assembly order in brief

Full steps, settings and the bench test plan are in `../pusher_test_p3/README.md` (Assembly, steps 1 to 11, and Bench test plan). Step 10 (the bay) is skipped.

1. Press two LM8LUU bushings into each carriage. Melt the M3 inserts into the carriage bosses (8) and the plate lugs (8).
2. Screw the room stand and the wall stand to the board with the setting gauge on the rails. Screw the bench ramp behind the wall stand. Fit the six switches and the two break-beam pairs.
3. Put both plates on their stands.
4. Fit the two 625 bearings on their posts and the motor under the tower deck. Lower the tower over the room plate and screw it down.
5. Hold both carriages in place, the wall rack through the tunnel of the room carriage. Push each rod in from the back of the tower: tower block, room carriage, collar, wall carriage, wall post. Lock each rod with an M3 screw from above at both ends. Fit the two tie bars. Both carriages must slide freely by hand.
6. Carriages at HOME. Fit the pinion with its collar on the motor shaft between the racks. Check both carriages are the same distance from the track centre within 0.3.
7. Drop the four pins through the carriage bosses into the plate lugs. Set the plates at HOME with the outline gauge and tighten the sixteen set screws.
8. Push the plates closed by hand to 31.0, slide each rod collar against the housings and tighten it. Plate tips 3.5 apart.
9. With a car at the station, set the four hold-down screws 0.5 above the car side rail.
10. Lay the control board on the bench beside the tower on a surface that does not conduct, and wire it as the table in the P3 script header. Run `switches()` and work every switch and beam by hand before the motor is plugged in.

## What is left out and why

1. Electronics bay. Owner decision: its position may move. No part needs it on the bench:
   - The tower stands on its own four screw ears.
   - The motor hangs under the tower deck on four M3 x 8 screws.
   - The rod bores are open at the back of the tower and the bay would close them. Each rod is held by its M3 lock screw at both ends, so the rods stay in place without the bay.
   - The control board has no mount in this set. It lies loose on the bench. No stand-in bracket was added.
2. Magnetic release links on the carriages. Owner decision: pinch protection is a software time limit only, so the carriages print as designed.
3. The scenery shell (rock cover). Not part of the bench test.

Bench test steps that depend on the bay or the shell and cannot be done in full with this set: step 24 (heat under a box with the fan) and step 26 (board light seen from the track openings). Step 24 can be run without the fan as a motor heat check only.

## Not verified

1. Nothing has been printed. The slice ran with no errors, warnings or supports, but first layer adhesion, warping of the long parts and the fit of bushings, pins and bearings are not tested.
2. Weights and times are slicer estimates.
3. The P3 strength and stiffness figures were worked with every part at 4 walls and 30% infill. The room plate, wall plate, room stand, bench ramp and tie bars at 2 walls and 15% are not checked for the stall load, the heat-set inserts in the plate lugs or the give at the plate edge (bench test step 12).
4. The layout check uses the bounding box of each part. The tallest part is the wall stand, 117 high, on plate 2 beside the tower; three large parts on one plate means a failed part costs the whole plate.
5. The software time limit for pinch protection is not written or tested here. Bench test step 19 (rolled towel) still applies before the unit is used near hands.
6. The control board lying loose on the bench is a bench arrangement only; lead lengths to reach it are not checked.
7. The file was written for the X1 Carbon preset. Another printer or filament profile will give different times.
