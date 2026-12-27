# BDT-1 catcher E, screw pegs: bench test piece

DRAFT. Nothing here was printed, sliced or tested. Sizes in mm. EST marks an estimate, UNVERIFIED marks a value that was not measured.

Purpose: find out by hand, with a real full can, whether a can lowered onto two M5 screw pegs 66 apart tips over the lip and rolls out straight, before the full tray and the gondola are printed. Design it tests: `../README.md` (slim tray with M5 screw pegs).

Picture: `peg_test_piece.png` (the two parts, how they go together, the test in three steps).

## 1. The two parts

Part A, peg base. A piece of the real strap, 81 long: the same 25 x 10 section with the 45 deg chamfer, the same two nut pockets (8.2 across flats, 4.2 deep) and 5.3 holes, 66 apart. A thin strut at each end joins it to a side wall. The two side walls stand on the table and hold the strap 14 above it, which leaves room for the screw heads. The top of each wall is the stop: when part B sits on the walls, the floor is at the height it has with the cart on its bottom stop (seat 34.0 above the strap top). Each wall has a guide tongue at its back end.

Part B, floor strip. The floor of the draft gondola tub, cut out of the tub model itself from x 24.9 to the front edge at 77: seat, two 14 holes, finger slot, lip 3.8 at x 58, ledge falling 2 deg, front edge. Added to it for the test:
- a back rib that seats the can where the hanger wall seats it in the gondola (can centre 40.1 from the hanger face);
- 6 of the tray entry ramp, 3 in front of the cart front edge and 2.5 below it, joined to the floor by a thin link under the gap;
- a knife-edge end stop fin at each end of the ledge;
- a notch in each back corner that slides on a tongue of part A (0.3 play each side).

Differences from the real thing, all on purpose:
- The strip is 135 wide, the gondola is 143 inside. End play of the can is 4.1 to a tongue and 3.0 to a fin (10 in the gondola).
- The can is seated by a low rib and not by a tall wall. The rib is not touched once the screws lift the can.
- The ramp piece is fixed to part B, so it goes down with the floor. In the machine the tray stands still. At the stop the heights are the same.
- The ramp is 6 long. After it the can drops 59 to the table.
- The strap is 81 long between struts, not 158 between arms. Its sag under load is not tested here.

## 2. Print

| | Part A | Part B | Both |
|---|---|---|---|
| Size as it prints | 78 x 135 x 64 high | 67 x 20 x 135 high | one plate |
| Solid volume | 24.0 cm3 | 16.3 cm3 | 40.3 cm3 |
| Mass EST | about 19 g | about 20 g | about 39 g |
| Time EST | about 27 min | about 27 min | about 54 min |

Mass and time are estimates from the mesh, scaled on the one sliced tub (103.7 g, 142 min); plus or minus 30 %. Part A is taken in two regions (strap with 15 % infill, thin walls solid). The formula of `../es_build.py` on the whole mesh gives 45 g and 61 min, because it takes the strap as nearly solid. Slicing NOT RUN, so the 40 g target is met on the first figure only.

- Part A prints with the x 22 face of the strap on the bed. The holes and nut pockets lie flat, as they do in the tray print.
- Part B prints on end, can axis up, as the gondola tub prints. It is 135 high on a 67 x 20 foot. A brim is advised. Whether it stays on the bed is UNVERIFIED.
- No supports (EST from the mesh). Down-facing faces: tops of the two 5.3 holes and nut pockets, tops of the two 14 holes, one 6.9 bridge over the notch at the bed end.
- File: `PEG_TEST_PIECE_DRAFT.3mf`. STL: `stl/peg_base_A_DRAFT.stl`, `stl/floor_strip_B_DRAFT.stl`.
- Without the ramp piece the print would be about 5 g lighter (EST). It was kept so the step into the tray is seen.

## 3. Hardware

The same as the real tray.

| Item | Count |
|---|---|
| M5 x 60 screw, fully threaded (or M5 threaded rod 60 long) | 2 |
| M5 dome nut | 2 |
| M5 hex nut (1 in each pocket under the strap, 1 jam nut on top of the strap, per screw) | 4 |
| Full 355 ml can | 1 |
| Folded towel, tape, ruler or caliper | |

## 4. The test in 5 steps

1. Build part A. Press an M5 nut into each pocket under the strap. Turn each screw up through its nut from below, head down. Put a jam nut on each screw above the strap and a dome nut on the screw end. Note how the nuts fit the pockets.
2. Set the height. Turn each screw until the dome nut top is 49.0 above the strap top, then tighten the jam nut on the strap. Both the same. This is 15.0 above the seat.
3. Set up. Stand part A on a flat table and tape its two feet down. Put a folded towel in front of it. Hold part B level with both hands, notches over the two tongues, about 16 above the walls. Lay the full can on it, against the back rib and centred.
4. Lower part B slowly and level until it sits on both wall tops. Watch from above. The dome nuts come up through the two 14 holes and lift the can; it should turn over the lip and roll down the ledge, over the 3 gap and off the ramp piece onto the towel.
5. Repeat 10 times. Then repeat with the can 4 off centre to each side, and with the dome nut tops at 48.2 and 51.2 above the strap top (14.2 and 17.2 above the seat, the ends of the design range). After the runs measure the dome nut heights again.

## 5. Pass or fail

| Question | Pass | Fail |
|---|---|---|
| Can tips straight | Both dome nuts touch together, both ends of the can rise and cross the lip together, the can does not touch a tongue or an end fin, 10 runs of 10 | One end leads, the can turns on one screw, touches a tongue or fin, or drops back behind the lip |
| Can rolls off the 2 deg ledge | It rolls on without stopping and without a push, over the gap and off the ramp piece | It stops on the ledge, in the finger slot or at the gap |
| Nut pocket fit | The nut goes in by hand or with light pressure and does not turn when the screw is turned | The nut will not go in, falls out, or turns in the pocket |
| Jam nut hold | Dome nut heights within 0.2 of the setting after the runs | A screw has turned or dropped |
| Dome nut height range | The can leaves at 14.2, 15.0 and 17.2 above the seat | It does not tip at 14.2, or is thrown or skewed at 17.2 |

The model says the can tips with part B 1.8 above the stop at the 15.0 setting (EST, 2D). If it tips much earlier or later, write down the height.

The test piece allows dome tops from 11.0 to 20.0 above the seat (a 5 high screw head meets the table at 11.0, the head meets the strap at 20.0), so the range can be explored past both ends.

## 6. Checks

`pt_result.json`: 9 pass, 0 FAIL, 5 not run.

Pass:
1. Part A is one watertight body (run on the mesh).
2. Part B is one watertight body (run on the mesh).
3. Both fit one 256 bed together: plate x 49 to 224, y 60 to 196.
4. No face steeper than 45 deg needs supports (EST from the mesh, not a slicer).
5. Profile and heights match the design, 25 values (list below).
6. Part B slides down over part A and the screws with no overlap at dome tops 14.2, 15.0 and 17.2; at least 2.4 between part B and the screws and nuts (run on the solids).
7. The seated can touches the floor and the back rib and nothing else (run on the solids).
8. The stack stands on the table with the can anywhere on part B: feet from x 22 to 86, centre of mass at x 40 with the can seated and 79 with the can at the ramp end (EST).
9. The 3MF was written by `print_file_load_fix/bambu_out_fixed.write_3mf`, opens as a zip, one named plate, two objects.

NOT RUN:
1. Slicing (Bambu Studio was not started).
2. Opening the file in Bambu Studio.
3. Whether part B on end stays on the bed.
4. Fit of the notches on the tongues and of the nuts in the pockets.
5. The bench test itself.

Not covered by the test piece: strap sag between the real arms, the firmware rule, a second can in a full tray, the motor.

Matched values (test piece solid, then design value from `../es_numbers.json` unless noted):

| Value | Test piece | Design |
|---|---|---|
| Seat height under the can centre line | 0.00 | 0.00 (model frame) |
| Lip position x | 57.98 | 58.0 |
| Lip top above the seat | 4.43 | 4.45 |
| Lip above the floor in front of it | 3.80 | 3.83 |
| Ledge slope to the room, deg | 2.00 | 2.0 |
| Ledge fall, lip to front edge | 0.66 | 0.66 |
| Cart front edge x | 77.0 | 77.0 (es_model) |
| Peg hole at y +33, diameter | 14.0 | 14.0 |
| Peg hole at y -33, diameter | 14.0 | 14.0 |
| Peg centres along the can | 66.0 | 66.0 |
| Peg x from the hanger face | 34.1 | 34.1 |
| Strap x range | 22.0 to 47.0 | 22.0 to 47.0 |
| Strap thickness | 10.0 | 10.0 |
| Strap top below the seat, part B on its stop | 34.0 | 34.0 |
| Strap underside below the seat | 44.0 | 44.0 |
| Strap piece against the tray solid (section, pockets, holes), volume difference | 0.0 mm3 | 0.0 |
| Floor strip against the draft tub solid under the whole can, volume difference | 0.0 mm3 | 0.0 |
| Dome nut top above the seat, nominal | 15.0 | 15.0 |
| Dome nut top above the floor beside the peg | 15.2 | 15.2 |
| Dome nut top above the strap top | 49.0 | 49.0 |
| Tray entry x | 80.0 | 80.0 |
| Gap from the cart front edge to the tray edge | 3.0 | 3.0 |
| Tray entry edge height | 1.29 | 1.29 |
| Tray entry below the cart front edge | 2.5 | 2.5 |
| Ramp slope to the room, deg | 2.05 | 2.05 (es_model) |

The lip top is 0.02 under the 4.45 figure because the tub model has a 0.7 round on the lip corner; the test piece has the same round. Hardware sizes (dome nut 8 across and 10 high, nut 8 across flats and 4 high, screw head) are the EST values of `../es_model.py`, not measured.

## 7. Hazards

- A full can drops 59 from the ramp piece. Use the towel and keep the test away from the table edge.
- Part A is light. Tape its feet down; a sideways push of the hand can tip it backward.
- Fingers under the ends of part B are between it and the wall tops when it lands. Hold part B by its front and back edges.

## 8. Files

- `PEG_TEST_PIECE_DRAFT.3mf`, `stl/peg_base_A_DRAFT.stl`, `stl/floor_strip_B_DRAFT.stl`
- `peg_test_piece.png`
- `pt_result.json`
- Scripts, run in this order with `py -B`: `pt_model.py`, `pt_build.py`, `pt_draw.py`. They read `../es_model.py` and the earlier folders and change nothing outside this folder.
