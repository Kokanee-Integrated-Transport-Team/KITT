# BDT-1 Beer Delivery Terminal

Work in progress. Design files only. Nothing in this folder is printed, built, wired, powered or tested on hardware.

## What it is

BDT-1 is the unloading end of the KITT beer delivery. It takes one can off an HO flat car and brings it down the wall to hand height. It has five parts:

1. Two-plate lifter. Two plates close under the can from both sides of the track, lift it off the car and roll it over the wall plate into the cart. One NEMA 17 motor, one pinion, two printed racks.
2. Wall lift. A cart on a 1500 mm C-beam (40 x 80) with a T8 lead screw, 8 mm lead, motor at the bottom. Travel 1350 mm, about 46 s each way at 30 mm/s (EST).
3. Bottom peg catcher. Two pegs fixed near the bottom of the rail come up through the cart floor over the last 15 mm of travel and roll the can out of the cart. Concept.
4. Pick-up tray with a light bar. A fixed tray clamped to the C-beam receives the can. A light bar on the front shows idle, cart moving and can ready. Concept.
5. Electronics. Two Rev H boards in the room tower of the lifter, a STOP button pod, and break-beam sensors on brackets on the C-beam.

Until 2026-12-24 this station was named "Glacier Station" or "the unloader". Those names remain in file names, scripts and older README files in this folder. "Gondola" in those files is the cart on the wall lift. "Layout P3" is the two-plate lifter.

The delivery sequence (steps 0 to 11) and the eight fault cases are in [SEQUENCE.md](SEQUENCE.md).

## Folders

Folder names are the working names, kept so that the scripts find each other through `../`.

| Folder | Part | Contents |
|---|---|---|
| `pusher_test_p3` | Two-plate lifter, layout P3 | Model and generator, print file, print-pose STL files, FMEA, bench plan |
| `bdt1_bench` | Lifter bench set | One print file with every printed part for the bench test |
| `bdt1_assembly_guide` | Lifter assembly | 12 steps, rod positions |
| `bdt1_bench_test_kit` | Lifter bench kit | MicroPython test script, wiring diagram, hardware list, procedure, desktop mock |
| `pinch_design` | Pinch study | Hazard, options, recommended design, test plan |
| `bdt1_electronics_v3` | Electronics | Tower with both boards, rack, STOP pod, wiring routes |
| `wall_lift_v2` | Wall lift | End mounts, stops, buy list |
| `wall_lift_bench_stand` | Wall lift bench stand | Wood stand and printed feet for a test before the rail goes on the wall |
| `gondola_lift_test_kit` | Wall lift bench kit | MicroPython test script, wiring diagram, hardware list, procedure, desktop mock |
| `sensor_on_cbeam_print` | Sensor brackets | Break-beam brackets that clamp to the C-beam |
| `handoff_check` | Hand-off, lifter to cart | Set-out dimensions and fit check |
| `gondola_cart_mount` | Cart, gondola version (ON HOLD) | Cart shell, hanger, hole template |
| `container_cart_concept` | Cart, container version, and peg catcher (concept) | Fit calculation and pictures |
| `lit_sensor_holders_concept` | Pick-up tray and light bar (concept) | Pictures |
| `full_animation_port` | Concept animations | Port and mountain versions of the whole delivery |
| `pusher_test`, `pusher_test_g`, `pusher_test_gk`, `sensor_housings`, `basket_gondola_print`, `wall_lift`, `print_file_load_fix` | Superseded designs | Python files only. Kept because the current scripts import sizes and drawing code from them. Do not build from these |

## Status

"Checked in model" means the folder's check script ran on the solid model. It is not a test.

| Part | Drawn | Checked in model | Printed | Tested on hardware |
|---|---|---|---|---|
| Two-plate lifter | Yes, print file | 64 of 64 checks pass. Desktop mock of the test script: 12 cases | No | No |
| Lifter bench set | Yes, print file | 11 of 11 layout checks pass | No | No |
| Lifter bench test script | Written | Desktop mock: 15 of 15 cases pass | n/a | No. Not run on an ESP32 |
| Pinch study | Yes | 18 of 18 calculation checks pass. Every input is EST | n/a | No |
| Electronics v3 | Yes, print file | 26 pass, 11 information only | No | No. Rev H boards are not built |
| Wall lift v2 | Yes, print file | 19 pass, 5 information only | No | No |
| Wall lift bench stand | Yes, print file | 8 of 8 pass | No | No |
| Wall lift test script | Written | Desktop mock: 26 of 26 cases pass | n/a | No. Not run on an ESP32 |
| Sensor brackets | Yes, print file | 22 of 22 pass. Against wall lift v2: 10 of 10 pass | No | No |
| Hand-off, lifter to cart | Yes | 10 pass, 5 FAIL as drawn on 2026-12-23 (see below) | n/a | No |
| Cart, gondola version | Yes, print files. ON HOLD | 23 pass, 2 FAIL (see below) | No | No |
| Cart, container version | Pictures only | Fit calculation only | No | No |
| Peg catcher | Pictures only | Fit calculation only | No | No |
| Pick-up tray and light bar | Pictures only | No | No | No |
| Station firmware | Not written | n/a | n/a | No |

Checks recorded as FAIL in the files:

1. `handoff_check`: a can 6 mm off along the track did not enter the cart as drawn. The gondola was made 10 mm longer on 2026-12-24 (143 mm inside); the check was not re-run in this folder.
2. `handoff_check`: the top ski towers clash with the sensor brackets. The towers were dropped.
3. `handoff_check`: the shelf notch as drawn in the room models does not hold up the wall stand. The notch is now 156 mm wide by 135 mm from the wall; the picture still shows the old notch.
4. `handoff_check`: height under a 2740 mm ceiling with the rail at 2642 mm. Both figures are rough and not measured.
5. `handoff_check`: cart moment while the can rolls in, against the seller's figure of 5.338 N.m.
6. `gondola_cart_mount`: the end blocks of the first wall lift do not suit the cart. Wall lift v2 replaces them.
7. `gondola_cart_mount`: a 50 N hand load on the front edge of the cart puts 5.11 N.m on the C-beam cart, 96 % of the seller's figure of 5.338 N.m. The printed parts and screws pass.

## Bottom catcher (2026-12-26)

The owner chose option E: a fixed tray clamped to the C-beam, with two M5 x 60 mm fully threaded screws as the pegs. The screws go through a strap that is part of the tray.

1. `bdt1_catcher_E_screws_slim` is the current design (slim tray, M5 screw pegs).
2. `bdt1_catcher_E_pegs_in_tray` is superseded. It has printed pegs in the tray. The slim folder's scripts import from it.
3. `bdt1_catcher_simplified` is the comparison of six options. The tongue option C was not selected. The other two folders import from it.
4. `bdt1_catcher_E_screws_slim/test_piece` has a bench test piece for the pegs.

Firmware rule: the lift board starts no descent while the tray beam sees a can.

Status: DRAFT, not sliced, not printed. Of the checks, 47 pass, 7 fail and 8 were not run. See `bdt1_catcher_E_screws_slim/README.md` and `check_table.json` in that folder.

No script on this branch uses ESP-NOW wireless. Any bench script that does is for bench tests only and is not for a board on the layout (no wireless on layout boards).

## Measured and estimated

Measured on hardware: nothing. No part has been printed, no dimension of a bought part has been taken with calipers, no force, current, speed or time has been measured.

Taken from the model (computed, not measured): every clearance, travel and overlap in the check files; the lifter travel points (HOME 0, approach end 8.5 mm, can touched 11.0 mm, roll-over 27.2 mm, CLOSED 29.5 mm); steps per mm (48.50 on the lifter, 400 on the lift); print weights and times from the slicer.

EST, to be replaced by a measurement:

1. Every force: lifter 12 N approach and 48 N lift at stall, 56.2 N at full current; lift 108 N at stall at 0.5 A.
2. Every time limit in the scripts and in SEQUENCE.md.
3. Hold of the cart with the driver off. The 8 mm lead screw does not self-lock (lead angle 20.0 degrees against a friction angle of 8.8 degrees). The hold rests on an assumed motor detent torque of 15 mN.m that is not on the motor drawing.
4. Magnet catch force at the top position, 6 to 9 N.
5. Motor data: 2.0 A and 0.59 N.m, not confirmed from the label.
6. Sizes of bought parts from seller pages: C-beam, cart plate (77 mm), nut block, bearings, collars, switches.
7. Room heights: rail top 2400 mm in the models, about 2642 mm in the room, 2740 mm ceiling. None measured.
8. Train outline (45 x 80 mm) and wheel flange height (0.64 mm).
9. Where the neck of the can starts (about 46 mm from the middle).

Lists of what to measure first are in `wall_lift_v2/README.md` ("Measure before printing"), `gondola_cart_mount/README.md` and `pusher_test_p3/README.md`.

## Do not build or order yet

1. Cart shell (gondola or container) and the station cover. On hold. Working theme as of 2026-12-24: mountain cover and gondola cart. The port and container version is kept for a possible second location. The gondola print files in `gondola_cart_mount` also lack the two floor holes and the re-sloped front ledge that the peg catcher needs.
2. Peg catcher and pick-up tray. Concept pictures only. There are no print files.
3. Anything that leaves a can on the wall lift with the power off. The hold of the lift on power loss (rule D-540) is unresolved. A waiver was requested on issue 173 on 2026-12-24 and is not answered. Drop test T5 in `gondola_lift_test_kit/lift_test_procedure.md` has not been run.
4. The room tower from the bench set file. Print the tower from plate 3 of the electronics file in its place.
5. Station firmware does not exist. The two MicroPython scripts are bench scripts for one mechanism each. They are not to be saved on a board as `main.py` and are not the station firmware.
6. No train running and no track power at the station (D-481). The bench kits are for a bench with no train.
7. Bought parts. The buy lists in this folder are drafts. Prices and stock were read from seller pages and are not confirmed. Nothing is ordered on the strength of this folder.

## Open questions

1. Lift hold on power loss, D-540: waiver or a design change (4 mm lead screw, or a relay that shorts the motor windings when the supply drops).
2. Pinch protection on the lifter: the owner chose a software time limit only (D-482 is the coordinator's yes or no). The pinch study recommends a magnetic release link in addition.
3. STOP with a can in the cart: driver off, or stop and hold on the hold current.
4. Theme: mountain and gondola is the working choice (2026-12-24); port and container is kept in reserve.
5. With the catcher: does the Pi hold a second order while a can is in the tray, or does the lift board hold the can in the cart and report "waiting".
6. What the station boards report to the Pi, and on which link.
7. May the lifter and the lift be bench tested on a Rev H board before the stop interlock firmware exists.
8. The can-on-car sensor over the track: type and housing.
9. Broken top limit switch lead on the lift: normally closed wiring or a shorter homing limit.

## Notes on the files

1. Print files are 3MF projects for Bambu Studio. Where a script wrote two files, only the one with the load fix is here, under the name ending `_FIXED.3mf`; some README files name the file without `_FIXED`.
2. The build scripts call the Bambu Studio command line at a fixed Windows path and read slicer presets from a folder that is not in this repository. The model, check and drawing scripts do not need it. The drawing scripts use Arial from the Windows font folder.
3. Some scripts import from design folders that are not in this repository (among them `pusher_test_p`, `pusher_test_p2`, `glacier_mountain_C`, `sensor_housings_signals` and the slicer presets under `order_station`). Tried from this folder on 2026-12-24: six of eight model files import (`handoff_check/hc_scene.py` and `bdt1_electronics_v3/g3_model.py` do not, each needs a module that is not here), and the lifter desktop mock gives 15 of 15. No build, check or drawing script was run from this folder.
4. Left out for size: the assembly animation (10.4 MB), render frames, caches and the source copies the scripts keep in `_src`.
5. The 3MF files embed Bambu Studio preset settings, as every Bambu Studio project file does.
6. Sizes are in mm unless a unit is given.
