# Train lifter, layout P3

NOT VERIFIED: nothing printed, built or tested. Every force, stiffness, stress, speed, weight and time below is a model or slicer estimate. Numbers marked (est.) rest on a value that was assumed, not measured.

Date: 2026-12-21. Layout P3 is layout P2 (`../pusher_test_p2`) with the whole drive moved above the plywood. Nothing outside this folder was changed.

This design is not fail proof and this file does not claim it. The FMEA says for each failure whether it is designed out, detected and made safe, or only reduced, and what remains.

Model checks: 64 of 64 pass. Checks that do not pass:

None.

## Decision

Chosen: (b2), a gantry. Two 8 mm steel rods cross the track 96 above the rail, between a room tower and two wall posts. Two carriages run on those rods in ball bushings, one for each plate. Each carriage holds its plate on two 8 mm steel pins that hang down beyond the ends of the can. One motor hangs under the deck of the room tower with its shaft up; one pinion sits between two racks, one on each carriage, with a ball bearing behind each rack. It is the layout P2 drive turned upside down and lifted over the train. Nothing is under the plywood, nothing passes through it, and nothing is between the rails.

Wall plate give is in mm per N at the plate edge. Lag is the wall plate against the commanded position. "Out of step" is the difference between the two plates. Height is above the rail. Slip points are set screw or clamp joints between the motor and the plates whose slip would move one plate against the other. All (est.).

| Arrangement | Wall plate give | Lag at the working load 3.8 N | Lag at a full current stall | Out of step, normal | Out of step after one fault | Height | Slip points | Fits 193 from the wall | Notes |
|---|---|---|---|---|---|---|---|---|---|
| Layout P: printed arch arms over the track | 0.1064 | 0.40 | 5.98 | 0.09 | 0.0 | 96 | 1 | yes | the wall plate is driven through the arch and a yoke and its position is not read; the room plate is driven directly |
| Layout P2: drive under the board through four slots | 0.0088 | 0.03 | 0.49 | 0.18 | 0.0 | 62 | 1 | no, under the board | not allowed now: the owner wants nothing under the board |
| (a) Steel portal from a low rack; each plate on its own low rods | 0.0070 | 0.03 | 0.39 | 0.18 | 0.0 | 101 | 5 | no | the wall plate needs 67 along its travel for low guides (travel, one bushing, two supports) and the wall side has 55.3 between the train outline and the signal bridge legs: it does not fit with the track 193 from the wall. The two plates have different load paths. Four clamped steel joints |
| (b) Motor and pinion on a bridge over the track centre | 0.0149 | 0.06 | 0.84 | 0.18 | 0.0 | 155 | 1 | yes | same carriages as the chosen layout, but the motor stands over the track: 155 above the rail, and the wall cross beam can be only 15 wide |
| (b2) CHOSEN: gantry on two steel rods, pinion on the room side, motor under the deck | 0.0087 | 0.03 | 0.49 | 0.25 | 0.0 | 118 | 1 | yes | both plates have the same path (pins, carriage on the rods, cross beam, rack) and one pinion; play of the ball bushings adds 0.07 at the plate edge (est.), the same way for both plates |
| (c) Cross shaft along the track, a pinion at each end, four racks | 0.0080 | 0.03 | 0.45 | 0.18 | 4.7 | 142 | 3 | yes | no cross beam in the load path, but two pinions and a coupling on one shaft: three set screw joints, and a slip of one skews a plate by a tooth pitch or more. Four racks. About 20 taller |
| (d) Toothed belt loop over two towers | 0.0293 | 0.11 | 1.64 | 0.30 | 2.0 | 117 | 3 | yes | the belt stretches and creeps, needs a tensioner, and can jump a 2 mm tooth at a stall: the plates are then out of step until the next HOME |
| (e) Two motors, one rack and pinion for each plate | 0.0045 | 0.02 | 0.25 | 0.33 | 29.5 | 45 | 2 | no | in step by step count only: within one full step (0.33) while neither motor stalls. A stall of one motor is not seen until its switch: up to the whole stroke out of step. Rev H has one driver socket, so a second board and a link between the boards are needed. The wall side motor and guides do not fit between the train outline and the signal bridge legs |

Reasons for (b2):

1. It meets the stiffness target: 0.0087 mm per N at the wall plate against a target of 0.02, and 0.49 at a full current stall against 0.5 (the margin on the second figure is small and rests on estimates). Layout P was 0.106 mm per N.
2. The plates are in step by geometry: both racks are on one pinion, and a bearing behind each rack keeps the rack on the pinion.
3. Both plates have the same kind of load path, so they lag alike.
4. It is the lowest of the arrangements that fit and meet the stiffness target ((d) is about the same height but too soft): 118 above the rail. (b) is the same mechanism with the motor over the track and is about 155 high.
5. (a) and (e) need low guides or a motor on the wall side. The wall side has 55.3 between the train outline and the signal bridge legs and a low guide needs 67 along the travel; the track would have to be about 205 from the wall. They do not fit at 193.
6. (c) puts three set screw joints between the two ends of a plate. (d) is soft and can jump a tooth. (e) can be a whole stroke out of step after one stall and needs a second driver board.

A lead screw was also looked at and set aside: a screw multiplies the motor force several times and its friction is uncertain, so the force at the plate is not known from the current. That defeats the two-stage force limit. No number was computed for it.

### How the permission for frames and tracks on both sides was used

The owner allowed a fixed frame and guide tracks on both sides of the track. P3 uses that: there is a frame on both sides (the room tower, and two posts on the wall stand), and each plate has its own carriage on the wall side or the room side. The guide tracks are the two steel rods, shared by both carriages, which run from one frame to the other over the track; each plate also rests on its own stand on its own side. Separate low guides for the wall plate on the wall side were checked and do not fit with the track 193 from the wall (item 5 above). If the track can move to about 205 from the wall, low guides on each side become possible and the rods over the track could go; that was not designed.

## Is the earlier test jig still usable

No. The layout P and P2 jigs are different mechanisms and must be replaced by P3. Part by part:

| Earlier part | Usable in P3 | Note |
|---|---|---|
| Setting gauge (layout A) | Yes | Unchanged |
| Train outline gauge (layout GK) | Yes | Unchanged |
| Pinion (layout P2) | Yes | Same part, now fitted hub down |
| Room stand (P2) | No, reprint | IN switch pedestal and two screw ears moved |
| Room plate, wall plate (P2) | No, reprint | 8 mm pin bores; wall plate shorter to clear the gondola |
| Chassis, two carriages, ramp stand (P2) | No | Replaced by the tower, two new carriages, the wall stand and the bench ramp |
| All layout P printed parts (base, bracket, keeper, pinion, ramp stand, plates, arch arms, yoke, rack sled, board tray) | No | Different stroke and drive |
| P2 bought parts: 2 rods, 4 bushings, 2 bearings, 5 mm collar, 6 switches, 2 beam pairs, inserts, screws, motor | Yes | See the bought parts table |
| P2 bought parts: four 6 x 80 pins | No | P3 uses 8 x 90 |
| P2 bench board with four slots | Yes | The slots are not needed |
| `lifter_test_p2.py` | Logic yes | Use `lifter_test_p3.py`; pins and logic are the same |

The P3 bench jig is the final unit. Every printed and bought part of the unit is fixed with wood screws from above and moves from the bench board to the train shelf with no reprint. The only bench-only part is the bench ramp (35 cm3), which stands where the gondola is, with light beam 2 on its fences. On the shelf, beam 2 goes on the gondola.

## Files

| File | What it is |
|---|---|
| `TRAIN_LIFTER_P3_PRINT_THIS.3mf` | Print file, 8 plates (plate 7 is the bench ramp, plate 8 the two gauges), open in Bambu Studio |
| `train_lifter_p3_concept.png` | Section at four travels, plan installed, electronics bay with the air path, changes from P2 in purple, numbers |
| `train_lifter_p3_3d.png` | Six shaded 3D views on the board with track, car and can, with and without a scenery shell |
| `train_lifter_p3_parts.png` | Plates, weight and time, parts list, bought parts |
| `train_lifter_p3_compare.png` | Table: layouts P, P2 and P3 |
| `lifter_p3_animation.gif` | One cycle, section and plan |
| `fmea.csv` | The FMEA table, ranked, with a column for the difference from P2 |
| `lifter_test_p3.py` | MicroPython state machine for the Rev H board. Syntax checked, and its logic run against a desktop mock. Not run on hardware |
| `sim_lifter_test_p3.py`, `sim_result_p3.txt` | The desktop mock (fake pins and a simple plant, 12 cases) and its output |
| `make_train_lifter_p3.py` | Generator: geometry, numbers, checks, STL, 3MF and slice. `py make_train_lifter_p3.py` |
| `lifter_model_p3.py` | Can, car and plate model: the P2 model with the wall plate shortened |
| `draw_train_lifter_p3.py`, `build_docs_p3.py` | Sheets, 3D views and animation; this file and `fmea.csv` |
| `check_result_p3.json`, `slice_result_p3.json`, `cycle_frames_p3.json` | Check results and numbers, slice figures, cycle frames |
| `stl/` | One STL per part, in print position |

## What is kept from layout P2

1. The plate geometry and kinematics: edge radius, room edge 3 higher, first touch at 11.0, roll-over at 27.20, stroke 29.5, hard stops at -2.0 and 31.0.
2. HOME, IN and loop switch on each plate (six), worked by cams on the plate lugs.
3. A hold-down screw at each end of each plate, set 0.5 over the car side rail.
4. Two light beams: beam 1 over the car, beam 2 at the ramp end.
5. The hard-wired TRAIN CLEAR loop and the TRAIN OK output.
6. Two-stage force: 12 N until both IN switches close at travel 8.5, then 48 N.
7. Hard stops and every printed part good for a full current stall (56.2 N) with a margin of 3 or more.
8. Fences, with one loss (see below).
9. Power-loss recovery and the script logic, unchanged.
10. Steel where plastic was the weak link: rods, ball bushings, pins, pinion collar. P3 adds steel collars as the CLOSED stops.

What is different from P2:

| Item | Layout P2 | Layout P3 | Why |
|---|---|---|---|
| Drive position | Under the plywood, four slots | On two rods over the track, motor in the room tower | Owner: keep it above board |
| Pins | 6 x 80 up through the plywood | 8 x 90 down from the carriages, beyond the can ends | Longer free length (22), so thicker |
| Hard stop at CLOSED | Printed pillars | Steel collar on each rod | The rods are bare over the track |
| Wall plate | Rear 59.1 from the track centre | Shortened; land end -64.2 from the track centre | The P2 plate would meet the gondola with the track 193 from the wall |
| Wall plate tails | Reached the ramp fences | Shortened to 10.5 | To clear the signal bridge legs. Cost: an open length of 30 (bench) or 25 (installed) in the fence line |
| IN switches | Body ahead of the lever tip | Body behind the lever tip | The body stays outside a can riding past |
| Light beam 1 | Free at every travel | The carriage pins cross it between travel 13 and 24 | Read only at HOME and at CLOSED, as the script already did |
| Control board | No mount | Electronics bay for two boards, fan, terminal strip | Owner: room for boards and fans, vents out of sight |
| Ramp | Part of the ramp stand | Separate bench ramp | On the shelf the gondola stands there |
| Height above the rail | 45 plates, 62 beam posts | 118 | Drive over the train outline |

## How it works

1. Each plate rests on its stand (room stand ribs, wall stand land) at a height set from the rails. Two steel pins come down from the plate's carriage into the plate's end lugs. Set screws clamp the pins in the carriage bosses and in the lugs.
2. The two carriages run on two 8 mm rods in four LM8LUU ball bushings. Each has a printed rack in its top half. The motor hangs under the tower deck, shaft up; one 14 tooth pinion sits between the two racks. A 625 bearing behind each rack takes the tooth separating force. The wall rack is long: it reaches over the track to the pinion and passes through a tunnel in the room carriage.
3. Closing: both plates move in by the same travel. Both edges meet a centred can at 11.0, lift it 7.6 at most (top of the can 87.8 above the rail, 4.5 under the racks), and at 27.20 the centre passes the lower wall edge and the can rolls down the wall plate and the land, into the gondola (or down the bench ramp to its stop).
4. A finger at each end of each plate holds an M3 steel set screw, tip set 0.5 above the car side rail. If one edge touches first, the car can tip only until the side rail meets that screw.

## Numbers

| Item | Value | Basis |
|---|---|---|
| Edges above the rail | wall 21.57, room 24.57 | Room edge 3 higher |
| Roll-over | travel 27.20, half gap 7.05 | Geometry; same for friction 0.1 to 0.5 |
| Peak force at the pinion | 5.53 / 7.49 / 10.75 N at friction 0.1 / 0.3 / 0.5 (est.) | Can on both edges, plates sliding on the lands, ball bushings |
| Lift current setting | 48 N at stall, about 85 % of rated current (est.) | Usable force taken as half the stall force; margin 4.3 / 3.2 / 2.2 |
| Approach current setting | 12 N at stall, about 21 % (est.) | One edge first needs 2.49 N at most: margin 2.4 |
| Full current stall | 56.2 N (est.) | 0.59 N.m holding torque (est.) at 10.5 pitch radius |
| Wall plate give | 0.0087 mm per N at HOME: pins 0.0005, rods under the carriage couple 0.0024, bushings 0.0024, cross beam 0.0011, rack 0.0004, teeth 0.0020 (est.) | Beam theory; printed parts at 85 % of solid stiffness. P: 0.106. P2: 0.0088 |
| Lag at a full current stall | 0.47; 0.49 with the tower bending | Past the IN switches, 0.0083 mm per N. P2: 0.49 |
| Bushing play at the plate edge | 0.07 (est.) | 0.01 radial play, ball sets 22 apart, 76 lever |
| Weakest printed part at a full current stall | rack or pinion tooth, 13.4 MPa, margin 3.4 | PLA 45 MPa in the layer plane (est.), face 10 |
| Steel at a full current stall | pin 42 MPa (margin 10.6), rod 42 MPa (10.6), bushing moment 2.14 of 8.8 N.m (4.1) | 450 MPa yield and bushing moment rating are (est.) |
| Wall rack as a strut | buckling load 1084 N, margin 19 | Pinned ends, no help from the bearing |
| Tower at a one-plate stall | top moves 0.022; pull on each front wood screw 90 N | Pull-out about 500 N (est.) |
| Wheel lift, car 1.5 / 3.0 off | 0.31 / 0.31; without the screws 0.54 / 1.08 | Flange 0.64 (est.) |
| Travel per turn, steps per mm | 65.97 mm, 48.50 at 1/16 step | 14 teeth, module 1.5 |
| Times | close 1.48 s, open 0.74 s | 20 and 40 mm/s |
| Smallest gap to the train outline / to a can riding past | 2.00 / 2.50 (3 off centre), 2.41 (turned 3 degrees) | Outline 45 x 80 (est.) |
| Height above the rail | room carriage and bay 118, wall carriage, posts and tower blocks 113, rod centres 96, tower deck 82 | Layout P 96; P2 62 |
| Overall size above the board | 285 wall to room x 224 along the track x 122 high | Bench ramp not counted |
| Scenery shell, inside | 288 x 238 x 127 | 4 clear of every part; layout P was 250 x 210 x 120 |

## Fit on the train shelf

Track centre 193 from the wall, gondola at its top stop with 6 of over-travel, top signal bridge with its legs, heads and sensor housings, all from `../sensor_housings/housings.py`.

| Gap to | Smallest over the whole travel |
|---|---|
| Gondola | 2.50 |
| Signal bridge legs | 3.30 |
| Sensor housings and other bridge parts | 8.68 |
| Signal heads | 19.0 |
| Bridge girder | 22.5 |
| Land end to the gondola platform | 3.3 across, land 3.0 above the platform edge |

The wall edge of the shell is 4.8 from the bridge legs before its own wall thickness. The shelf is taken as notched at the gondola (est.).

## Electronics bay and ventilation

The bay is one print that stands behind the room tower, under the shell, open toward the room. Inside it is 56 deep, 208 along the track and 120 high.

1. Boards: two Rev H boards (100 x 40, parts taken as 22 tall, est.; size from the layout P README), each flat on its own shelf on four posts. One is used; the second place is spare.
2. Other boards: 255 M3 pilot holes on a 10 grid in the two shelves and the floor.
3. Fan: 40 x 40 x 10, 5 V, low in the panel between the tower and the bay. A second fan place beside it is closed by a 0.8 skin; cut it out to use it. Plug the fan into J7: with JP3 changed for IN5 that output runs all the time.
4. Terminal strip: 80 x 30 on the floor. Slack wire lies on the floor and in the two rising spaces at the ends.
5. Access: lift the shell (or take a panel off its room face). Each board comes out toward the room after four screws; the USB plug space is at the free end of each board. The mechanism is not touched. Board 2 has to be out to reach the two inner screws of board 1.
6. Wires: the motor lead comes through the window in the tower back wall. The switch and beam leads from the wall side run along the two tie bars, over the rod blocks and through the two notches in the top of the panel.

Air path. No opening is added in the room face or the top of the shell. The wall side of the shell is open to the gondola and the track runs through it; the air uses those openings.

| Section of the path, in order | Free area mm2 | Times the fan free area (907) |
|---|---|---|
| tower front | 9597 | 10.6 |
| tower side windows | 1680 | 1.9 |
| tower back window | 4704 | 5.2 |
| fan hole | 1134 | 1.3 |
| under shelf 1 | 2610 | 2.9 |
| rise past shelf 1 | 3024 | 3.3 |
| over board 1 | 1076 | 1.2 |
| rise past shelf 2 | 3024 | 3.3 |
| outlet in panel | 1196 | 1.3 |
| past the room carriage under and over its beam | 2784 | 3.1 |

Air goes in low on the wall side and at the two track openings, into the open front and the side windows of the tower, past the motor, through the fan into the bay, under shelf 1, up at one end, along board 1, up at the other end, along board 2, out through the panel above the tower deck, and back over the carriages to the open wall side, high. The two shelves and a lip under shelf 1 stand between the fan opening and both boards: no straight line from the fan opening reaches a board (check), so board lights do not show in the tunnel. Not verified: the temperature rise, and how much air goes round inside the shell instead of leaving.

## FMEA

Severity and likelihood are 1 to 5 and are estimates; likelihood is before any measure. Ranked by the product. 37 rows: the 30 of layout P2 and 7 that are new because the drive is now over the track and inside a shell. Classes in P3: Reduced: 12, Detected, made safe: 8, Designed out: 5, Reduced; detected: 4, Detected: 3, Made safe: 2, Reduced and bounded: 1, Bounded, not detected: 1, Designed out in the script: 1. `fmea.csv` also has the cause, the effect and the layout P and P2 columns.

| Rank | Failure mode | S x L | Layout P3 | Difference from P2 | Class | What remains |
|---|---|---|---|---|---|---|
| 1 | Wall plate lags, twists or is out of position | 4 x 4 = 16 | Each plate hangs on two 8 mm steel pins from its own carriage; both carriages run on the same two steel rods over the track and are geared at one pinion. 0.0087 mm per N at HOME, 0.49 at a full current stall with the tower. Each plate has its own switches | Drive moved from under the board to over the track. The carriage is now 76 above the plate edge, so the rods and bushings see a couple: about the same give as P2 (0.0088) | Designed out | Stiffness is computed. Ball bushing stiffness, bushing play (0.07 at the plate edge) and tooth give are estimates; the stall lag is only just under 0.5 |
| 2 | Car off centre across the track | 4 x 4 = 16 | Same hold-down screws: tip stopped at 0.31 (0.41 at the worst screw setting) for any offset to 3.0 | Same as P2: same plates, switches, beams and script logic | Reduced and bounded | Flange height and car side rail sizes are estimates. The four screws must be set with a 0.5 feeler. An offset over 3.0 is not covered |
| 3 | Plate inside the train outline when a train comes | 5 x 3 = 15 | HOME switch on each plate, worked by the plate itself; a wire that comes off reads not HOME. HOME reads made only to travel 1.0, where the plates are still 2.0 outside the outline (check). Two more switches, one per plate, in series as a hard-wired TRAIN CLEAR loop that does not pass through the script. TRAIN OK output is dropped before any step and raised only after both HOME made, both IN open, no fault | Same as P2: same plates, switches, beams and script logic | Detected, made safe | The train controller must use the loop and TRAIN OK; that side is not designed here. A HOME switch and the loop switch of the same plate both failed closed. Level of the TRAIN OK pin during reset is not verified |
| 4 | Jam at full force on a car, an object or a hand | 4 x 3 = 12 | 12 N stall setting until both IN switches prove travel 8.5; a stall before that is reported as a jam and the plates open. From there to the end the 48 N setting acts on the can between the two edges or on a hard stop, not on the car. Every printed part has a margin of 3 or more at the full 56 N | Same as P2: same plates, switches, beams and script logic | Reduced; detected | A finger between a plate edge and the can during the lift sees up to 48 N (est.). There is no guard. The low current depends on a UART write that cannot be read back |
| 5 | Motor cannot lift the can | 3 x 4 = 12 | Lift setting 48 N: margin 4.3 / 3.2 / 2.2 at friction 0.1 / 0.3 / 0.5. A stall in the lift leaves light beam 1 blocked: CAN STUCK, plates opened, train held | Same as P2: same plates, switches, beams and script logic | Reduced; detected | Motor torque is an estimate (0.59 N.m). Margin is 2.06 with friction 0.5 at the can and at the lands together |
| 6 | HOME switch stuck closed or wire shorted to ground | 5 x 2 = 10 | A HOME switch still made after 3.0 of travel stops the cycle (PLATE NOT FOLLOWING). HOME and IN made together is a fault. The hard-wired loop uses different switches | Same as P2: same plates, switches, beams and script logic | Detected, made safe | Detected on the next cycle, not at rest. See the first row for the double failure |
| 7 | Train or load taller than the assumed outline meets the rods or the wall rack | 5 x 2 = 10 | Lowest parts over the train outline with the plates at HOME: wall carriage housings 86 above the rail, 6 over the outline at its wall edge; rods 92, wall rack 93, tie bars 100.5 | New in P3 | Reduced | The real stock is not measured. Run the outline gauge and the tallest car through by hand before power |
| 8 | Pinion slips on the motor shaft | 3 x 3 = 9 | Steel set screw collar inside the pinion hub, its screw on the shaft flat, reached from the back of the tower above the deck. PLATE NOT FOLLOWING if HOME stays made; missing IN switches or CAN STUCK if it slips under load | Pinion is hub down; the collar screw is reached without taking anything off | Reduced; detected | A small slip shows only as the steps-lost note on the way back |
| 9 | Motor stalls and loses steps | 3 x 3 = 9 | Rev H cannot read the driver (UART is write only, no DIAG net), so StallGuard is NOT used. Way in: IN switches must close by 10.0. Lift: light beam 1 must clear. Way back: HOME must be found, and the distance is compared with the count | Same as P2: same plates, switches, beams and script logic | Detected | A stall is found at the end of the move, not at once: up to about 1.2 s at the lift current |
| 10 | Ramp not clear | 3 x 3 = 9 | Light beam 2 along the can at the stop, any weight. Blocked: nothing moves | Same as P2: same plates, switches, beams and script logic | Detected, made safe | A can part way down the ramp, short of beam 2, is not seen |
| 11 | Can skewed on the car, 3 degrees | 3 x 3 = 9 | Computed: each edge meets one end first; the pair of forces turns the can straight with 17 % of the force that would tip the car; no net side load. Ends clear the cheeks by 0.85 with the car 6 out along the track | Same as P2: same plates, switches, beams and script logic | Reduced | More than 3 degrees, or a car more than 6 out along the track, is not covered |
| 12 | Wear and creep of printed parts | 3 x 3 = 9 | Steel rods, ball bushings and steel pins take the guiding. Pin clamps are steel set screws in brass inserts, eight in the lugs and eight in the carriage bosses. The motor is off at HOME | Pins 8 mm in place of 6 mm; the carriages hang on the rods, so the bushings see a steady small moment | Reduced | Set screws can loosen; bushing press fits in PLA can relax. Paint-mark the screws and check them |
| 13 | Printed sizes off by 0.3 | 3 x 3 = 9 | 81 cases: both edge heights and both HOME positions off by 0.3 each way. All roll over 1.28 or more before CLOSED | Same as P2: same plates, switches, beams and script logic | Reduced | Only four sizes are varied |
| 14 | Plywood thickness or track height not as assumed | 3 x 3 = 9 | Nothing goes through the plywood. The plates sit on stands set from the rails and are clamped on the pins in that position | No slots; plywood thickness no longer matters | Reduced | 0.75 over the strips is still thin: 0.33 left with the plate 0.3 low and the tip drooped (est.) |
| 15 | Plates out of step with each other | 4 x 2 = 8 | One pinion between two racks with a ball bearing behind each rack, so a rack cannot leave the pinion. The script compares the two HOME switches opening and the two IN switches closing on every cycle; more than 1.0 apart is a fault | Same as P2: same plates, switches, beams and script logic | Detected, made safe | A slip under 1.0 is not seen; the tolerance check shows 1.27 between the edges still rolls the can over |
| 16 | Power lost with a can lifted | 4 x 2 = 8 | Computed for friction 0.1, 0.3 and 0.5: the plates hold, or they open and the can goes back down between the two edges onto the car. The loop is open while a plate is not HOME. On power-up recover() opens slowly at the low current to both HOME switches and never closes | Same as P2: same plates, switches, beams and script logic | Made safe | At friction 0.1 the model says the plates open by themselves (2.4 N against a detent of about 1.9 N, est.). Not tested |
| 17 | Car derailed or leaning at the station | 4 x 2 = 8 | The plates stall on it at the 12 N setting before the IN switches; jam reported; plates open | Same as P2: same plates, switches, beams and script logic | Detected, made safe | A car that is off the rails but below the plate path is not seen |
| 18 | Can leaves other than by the ramp | 4 x 2 = 8 | Cheeks on both plates, the wall plate tails, then the bench ramp fences or the gondola end walls. Behind the wall plate cheeks there is an open length of 30 (bench) or 25 (installed), less than the can radius. Room edge 3 higher and a back wall | P2 had no open length: its wall plate tails reached the fences. P3 shortened the tails to clear the signal bridge legs | Reduced | Not tested with a real can. A can end can enter the open length by about 3.5 before the next fence lead-in |
| 19 | Wire sags from the overhead route into the train or the can path | 4 x 2 = 8 | Wall side leads run along the two tie bars, 100.5 above the rail, tied in notches every 25, then over the rod blocks into the bay | New in P3 | Reduced | Depends on every tie being fitted. A loose lead is not detected |
| 20 | Tall can (157 long, est.) | 3 x 2 = 6 | The fingers and cheeks meet it at travel 5.75, at the low current; the IN switches do not close; plates open; jam reported. It rides past at HOME with 4.7 clear | Same as P2: same plates, switches, beams and script logic | Detected, made safe | A slim can (smaller diameter) is not covered at all |
| 21 | Two cars, can on the next car | 3 x 2 = 6 | Next can end is 26 clear of the moving parts (car 187 long, 12 between cars, est.) | Same as P2: same plates, switches, beams and script logic | Designed out | Depends on the train stopping within about 6 of the mark |
| 22 | Wrong motor direction | 3 x 2 = 6 | first_run() moves 3.0 at the low current with no can and looks at the HOME switches. recover() reports WRONG DIRECTION if an IN switch closes while opening. Hard stops take a full current stall | Same as P2: same plates, switches, beams and script logic | Detected | Only found when run; follow the first-run step |
| 23 | Heat from the motor | 3 x 2 = 6 | Motor off at HOME. The motor hangs under the tower deck in the air stream of the bay fan | Motor is now inside the scenery shell instead of under the board; a fan and an air path are added | Reduced | Not computed. Print the tower in PETG if the motor pad gets warm in the bench test. With JP3 changed the fan output runs all the time; the fan is not monitored |
| 24 | Current setting not written | 3 x 2 = 6 | The Vref trimmer sets the lift current, which is the most the motor can get; the script scales it down for the approach. A failed write cannot raise the force above the trimmer setting | Same as P2: same plates, switches, beams and script logic | Bounded, not detected | The board cannot read the driver, so the script cannot tell. Check with a scale on the bench |
| 25 | Carriage binds on a rod, or a rack tooth breaks | 3 x 2 = 6 | Tooth margin 3.4 at a full current stall. A bind on the way in stalls at the low current and is reported; in the lift it is CAN STUCK | The drive is above the board: it can be seen and cleared from the track side with the shell off | Detected | Dust from the layout settles on the rods; wipe them. The shell must lift off |
| 26 | Script stops in mid move | 3 x 2 = 6 | TRAIN OK is already low during any move. recover() at the next start | Same as P2: same plates, switches, beams and script logic | Made safe | No watchdog in this test script; the motor may stay powered. The final firmware needs one |
| 27 | Rising can touches the racks or cross beams over it | 3 x 2 = 6 | Can top reaches 87.8; underside of the racks and beams 93: 4.50 at the nearest, 3.00 with 1.5 of tolerance. A can that does jam leaves beam 1 blocked: CAN STUCK, plates open | New in P3 | Reduced; detected | A can more than about 3.5 larger in diameter, or a bottle, is not covered |
| 28 | Tower, post or rod knocked | 3 x 2 = 6 | 20 N knock and a one-plate stall computed: wood screw pull 90 N of about 500 (est.), post 1.7 MPa across the layers (margin 13), tower walls margin over 100. Two tie bars join the posts to the tower | New in P3 | Reduced | A wall post without its rod is weak (13.8 MPa at 20 N): do not lean on a post before the rods are in. Wood screw pull-out is an estimate |
| 29 | Switch stuck open or wire off | 2 x 3 = 6 | All switches are wired normally open to ground, so a wire off reads not made. HOME: train held and cycle refused. IN: reported as a jam or out of step at the low current | Same as P2: same plates, switches, beams and script logic | Detected, made safe | None beyond the stop itself |
| 30 | Dented or wet can | 2 x 3 = 6 | Roll-over point does not depend on friction (0.1 to 0.5 computed). A dent moves one contact: the tolerance check allows the two edges to meet 1.27 apart | Same as P2: same plates, switches, beams and script logic | Reduced | A dent deep enough to sit on an edge is not modelled |
| 31 | Light beam fails | 2 x 3 = 6 | Emitter dead reads blocked: beam 1 gives CAN STUCK after the cycle, beam 2 gives RAMP NOT CLEAR. Receiver wire off reads clear: NO CAN or CAN LOST. All of these stop with the plates HOME | Same as P2: same plates, switches, beams and script logic | Detected, made safe | Sensor polarity and supply on IN6 are not verified. Both beams wrong in opposite ways at once is not covered |
| 32 | Empty can | 2 x 2 = 4 | Lift and roll-over are the same geometry; peak force 0.50 N. Sensed by light, not by weight | Same as P2: same plates, switches, beams and script logic | Designed out | An empty can may bounce at the stop more than a full one; beam 2 must stay blocked 0.4 s |
| 33 | Overrun past the end of the stroke | 2 x 2 = 4 | End blocks stop the housings 2 behind HOME. A steel collar on each rod stops them 1.5 past CLOSED; the two geared carriages meet the collar from both sides, so it works as a spacer even if its set screw is loose. Plate tips 3.49 apart at the stop. The script never steps past 30.5 | Hard stops are steel collars on the rods in place of printed pillars | Designed out | A collar left off at assembly: the plate tips would meet at about travel 32.7. Check both collars are on the rods |
| 34 | Light beam 1 read while a carriage pin crosses it | 2 x 2 = 4 | The script reads beam 1 only with the plates at HOME or held closed; the nearest moving part is then clear of it. A note in the script header says so | New in P3 | Designed out in the script | A later change to the script that reads the beam inside a move would misread |
| 35 | Fan stops or the bay gets hot | 2 x 2 = 4 | Every opening on the air path is 1.2 x the fan free area or more. Air goes in low and out high on the wall side, out of sight. The motor is off at HOME | New in P3 | Reduced | Temperature is not computed and not sensed. Some air may go round inside the shell. Measure on the bench under a cardboard shell |
| 36 | Screw or collar works loose over the track and falls | 3 x 1 = 3 | Over the track there are only the two rods, the racks, the cross beams and the tie bars. The collars cannot leave the rods. Rod lock screws and tie bar screws are at the towers, outside the train outline | New in P3 | Reduced | The boss set screws face the track; use thread lock |
| 37 | No can on the car | 1 x 3 = 3 | Light beam 1 is clear: nothing moves, NO CAN reported | Same as P2: same plates, switches, beams and script logic | Designed out | Beam 1 also sees a tall car or a locomotive; it is read only with the train stopped |

## Control logic

`lifter_test_p3.py` is the layout P2 script with a new header. Pins: HOME room IN1 (GP13), HOME wall IN2 (GP12), IN room IN3 (GP11), IN wall IN5 (GP9), light beam 1 IN4 (GP10), light beam 2 IN6 (GP8), STOP (GP44, low stops), TRAIN OK on LED2 (GP3). All switches normally open to ground. The state diagram is in the layout P2 README and is unchanged: BOOT, RECOVER (opens slowly, never closes), IDLE, CHECK, APPROACH at the low current to both IN switches, LIFT by step count, DWELL, OPEN, VERIFY, FAULT.

Rev H facts used (from the Rev H README and `board.py`, not from a built board): the TMC2209 UART is write only and there is no DIAG net, so StallGuard is not used. IN5 shares GP9 with the fan output: JP3 must be cut 1-2 and bridged 2-3, and the fan output then runs all the time.

Light beam 1 is read in RECOVER, CHECK and VERIFY (plates at HOME) and in DWELL (plates held closed). The carriage pins cross the beam only between those positions.

Desktop simulation, 12 cases (`sim_result_p3.txt`): normal and boot in mid travel deliver; no can, jam, tall can, loose pinion, slipped wall plate, stuck HOME switch, IN wire off, dead beam 2, stuck can and lost can each end in the named fault or refusal with the plates HOME and the motor off.

## Bought parts

| Part | Qty | Already in the P2 list | Price |
|---|---|---|---|
| Steel rod 8 dia x 200, hardened and ground (linear shaft) | 2 | yes | unknown |
| Linear ball bushing LM8LUU, 8 x 15 x 45 | 4 | yes | unknown |
| Steel dowel pin 8 dia x 90, hardened (or 90 cut from 8 mm linear shaft, ends chamfered) | 4 | no: P2 used 6 x 80 | unknown |
| Steel set screw collar, 8 bore, 8 wide, about 16 outside: CLOSED hard stops on the rods | 2 | no | unknown |
| Ball bearing 625ZZ, 5 x 16 x 5 | 2 | yes | unknown |
| M5 x 25 screw and M5 washer for the two bearings (the screw cuts its own thread in the post) | 2 + 2 | yes | unknown |
| Steel set screw collar, 5 bore, 10 outside, 6 wide, with an M3 x 8 screw in place of its own: pinion hub | 1 | yes | unknown |
| M3 brass heat-set insert and M3 x 6 cup point set screw: pins in the plate lugs (8) and in the carriage bosses (8) | 16 + 16 | 12 + 12 of them | unknown |
| M3 x 10 set screw, flat point: hold-down fingers | 4 | yes | unknown |
| M3 x 8 self tapping pan head: rod locks (4), tie bars (4), control boards (8) | 16 | 4 of them | unknown |
| M3 x 12 self tapping pan head: bay to tower (2), fan (4) | 6 | no | unknown |
| M3 x 8 machine screw: motor to the tower deck | 4 | yes | unknown |
| NEMA 17 motor, 5 mm D shaft (on hand) | 1 | yes | unknown |
| Lever microswitch, KW11 or SS-5GL size, and M2 x 10 self tapping screws | 6 + 12 | yes | unknown |
| IR break-beam pair, 3 mm, 5 V, open collector output | 2 | yes | unknown |
| Fan 40 x 40 x 10, 5 V, on J7 (a second one is optional) | 1 | no | unknown |
| Screw terminal strip up to 80 x 30 (optional) | 1 | no | unknown |
| Wood screw 3.5 x 16: tower 4, room stand 4, wall stand 4, bay 3, bench ramp 4 | 19 | 12 of them | unknown |
| Plywood about 480 x 300, any thickness, no cut, with a length of track, for the bench | 1 | the P2 board can be used; its slots are not needed | unknown |
| Rev H control board with ESP32-S3-Zero and TMC2209 (the bay holds two) | 1 | yes | unknown |

## Print

PLA, 0.4 nozzle, 0.24 layer, 4 walls, 30 % infill, 4 top and bottom layers, no supports. Sliced with the Bambu Studio command line for the X1C preset; the 3MF is saved unsliced so that Bambu Studio slices it for the printer in use.

| Plate | Parts | Weight | Time |
|---|---|---|---|
| 1 | Room tower | 205 g | 4 h 04 min |
| 2 | Electronics bay | 229 g | 4 h 42 min |
| 3 | Wall carriage | 116 g | 2 h 17 min |
| 4 | Room carriage, pinion | 135 g | 2 h 45 min |
| 5 | Wall stand, room stand | 105 g | 2 h 53 min |
| 6 | Room plate, wall plate, two tie bars | 81 g | 2 h 00 min |
| 7 | Bench ramp (bench only) | 41 g | 1 h 04 min |
| 8 | Gauges (skip if already printed) | 36 g | 0 h 40 min |

The unit (plates 1 to 6): 870 g, 18 h 41 min. Layout P2 was 447 g, 10 h 12 min; layout P 192 g, 5 h 25 min at 2 walls and 10 % infill.

| Part | Printed | Size | Solid cm3 |
|---|---|---|---|
| Room tower with deck, motor seat and rod blocks | On its back: deck and rod bores upright | 117 x 217 x 84 | 275.5 |
| Wall stand: land, two rod posts, switch pedestals, beam post | As used | 55 x 224 x 117 | 74.1 |
| Wall carriage with the long rack | Top face down, pin bosses up | 144 x 216 x 53 | 165.6 |
| Room carriage with the short rack | Top face down, pin bosses up | 84 x 216 x 58 | 189.8 |
| Room plate | As used, edge up | 48 x 183 x 27 | 50.6 |
| Wall plate | As used, edge up | 48 x 183 x 27 | 23.9 |
| Room stand with switch pedestals and beam post | As used | 42 x 224 x 66 | 37.1 |
| Bench ramp with fences, stop and beam 2 posts (bench only) | As used | 97 x 187 x 50 | 35.3 |
| Tie bar and wire route (print 2) | On its side | 196 x 12 x 3 | 8.0 |
| Electronics bay: panel, two shelves, fan seats, M3 grid | Panel down, shelves upright | 122 x 216 x 72 | 217.7 |
| Pinion, 14 teeth, collar pocket (layout P2 part) | Gear down, hub up | 24 x 24 x 18 | 4.5 |
| Setting gauge (layout A) | Lugs up | 62 x 76 x 4 | 5.6 |
| Train outline gauge 45 x 80 (layout GK) | On its end | 45 x 82 x 40 | 23.6 |

Orientation: the carriages print top face down, so the rack tooth outline, the cross beam and the bushing housings are in the layer plane and the pin bosses stand up from them. The tower prints on its back, so the deck and the rod bores are upright and the side walls are in the layer plane for the stall load. The bay prints panel down with its shelves upright. The wall stand prints as used; its posts are loaded across the layers by a knock, which is why the rods and tie bars share that load. If the motor pad gets warm in the bench test, print the tower in PETG.

## Assembly

1. Press two LM8LUU bushings into each carriage. Melt the M3 inserts into the carriage bosses (8) and the plate lugs (8).
2. Screw the room stand and the wall stand to the board with the layout A setting gauge on the rails. On the bench, screw the bench ramp behind the wall stand. Fit the six switches and the break-beam pairs.
3. Put both plates on their stands (they go in under the level of the rod blocks).
4. Fit the two 625 bearings on their posts and the motor under the tower deck. Lower the tower over the room plate and screw it down through the holes in the deck.
5. Hold the room carriage and the wall carriage in place, the wall rack through the tunnel of the room carriage. Push each rod in from the back of the tower: through the tower block, the room carriage, a collar, the wall carriage and into the wall post. Lock each rod with an M3 screw from above at both ends. Fit the two tie bars. Both carriages must slide freely end to end by hand.
6. Push both carriages back to their end blocks (HOME). Put the steel collar in the pinion hub, lower the pinion hub down onto the shaft between the two racks, and tighten the collar screw on the shaft flat from the back of the tower. Check with a rule that both carriages are the same distance from the track centre within 0.3.
7. Drop the four pins through the carriage bosses into the plate lugs. With the carriages at HOME and each plate at its HOME position (room plate tip 34.4 and wall plate tip 31.1 from the track centre: outline gauge and a 3.0 spacer at the fingers), tighten the eight boss set screws and the eight lug set screws.
8. Push the plates closed by hand to 31.0: slide each collar against the housings and tighten it. The plate tips must be 3.5 apart.
9. With a car at the station, set each of the four hold-down screws 0.5 above the car side rail with a feeler.
10. Screw the bay behind the tower (two M3 into the tower, three wood screws). Fit the fan, the board and the terminal strip. Tie the wall side leads along the tie bars at every notch.
11. Wire as the table in the script header. Run `switches()` and work every switch and beam by hand before the motor is plugged in.

Moving to the train shelf: unplug, push the plates closed by hand to reach the wall stand screws, take out the 15 wood screws of the unit, and lift it in two pieces if needed (the rods pull out from the back of the tower after the bay is off). Set it on the shelf with the setting gauge again.

## Bench test plan: try to make it fail

The bench jig is this unit on a flat board with a length of track and the bench ramp. Do these in order. Each names the failure it tries to cause and what must happen. Stop at the first surprise.

1. Outline. Outline gauge and the tallest and widest stock through the station by hand, plates at HOME: nothing may touch the rods, racks, tie bars, pins or switches.
2. Switch map. Motor unplugged. Move the plates by hand through the stroke. HOME must open by about 1.0 and IN must close by about 8.5 on the same plate only. Pull each connector in turn: the input must read not made.
3. Free running. Carriages by hand end to end with the pinion off: no tight spot. A tight spot means the rods are not parallel: loosen the wall stand, let it settle, tighten.
4. Direction. `first_run()` with no can and no car. Then swap `FORWARD` on purpose and run `recover()` from mid travel: it must report WRONG DIRECTION or PLATES NOT HOME, not close.
5. Current, by scale. `close_to(6, IRUN_APPROACH)` with a kitchen scale edge-on between the plate tips at travel 5: expect about 12 N (1.2 kgf). Repeat with `IRUN_LIFT` after travel 9: set the Vref trimmer until it reads about 48 N. If both readings are the same the UART write is not arriving.
6. Stall at full current on both hard stops, 10 s each, trimmer at maximum: no cracked part, no slipped pin or collar, pinion still tight, tower screws still tight. Then set the trimmer back.
7. Loose collar. Loosen one rod collar and run to the hard stop: the plates must still stop 3.5 apart. Retighten.
8. Loose pinion. Back the pinion collar screw off. `deliver()` must report PLATE NOT FOLLOWING. Retighten.
9. Out of step. Refit the pinion with one rack a tooth off (4.7) on purpose: `recover()` or `deliver()` must report PLATES OUT OF STEP or PLATES NOT HOME. Put it back and check with a rule.
10. Stuck switch. Tape each HOME switch closed in turn: PLATE NOT FOLLOWING. Tape each IN switch closed: SWITCH FAULT at rest. Unplug each IN switch: PLATES OUT OF STEP at the low current.
11. Knock. Push the top of the tower and of each wall post along the track and across it with a 2 kg spring scale: no movement at the screws, and the carriages still run free.
12. Give. Block one plate with a wood block at travel 20, dial gauge or feeler on the plate edge, stall at the lift current: the edge should move less than about 0.38; at full current less than 0.5. This is the figure the model is least sure of.
13. Overhead clearance. Lift a full can slowly (`close_to(27)`) and look under the racks: about 4 should be clear. Repeat with the largest can to be used.
14. Car off centre. Move both stands together 1.0, 2.0 and 3.0 off the track centre each way and reset the plates. Watch the wheels: none may leave the rail.
15. Skewed can: 3 degrees and then 5. Car 6 and then 10 out along the track. Watch the can ends at the open length behind the wall plate cheeks.
16. Cans: full, empty, half full, wet, dented on the side, one with a ring pull standing up. 20 cycles each.
17. Tall can and no can. Tall: LIFTER JAM at the low current, can undamaged. No can: nothing moves.
18. Objects: a pencil across the rails between the plates, a derailed car leaning on a plate, a rag. Each must end with the plates HOME and a fault, with nothing broken.
19. Hand: a rolled towel in place of a finger between a plate edge and the can during the lift, and between a carriage and a collar. Judge the squeeze at 48 N before trusting it near hands.
20. Power loss: pull the 24 V at travel 12, 18, 24 and 27 with a full can, then with a wet can. The can must stay up or settle back on the car. Power up: `recover()` must open and report.
21. Reset in mid lift. Measure the TRAIN OK pin during reset. Interlock: with a meter on the hard-wired loop, move each plate 1.5 in by hand: the loop must be open.
22. Beams: leave a can at the stop and call `deliver()`: nothing moves. Block and unblock each beam with a card during a cycle. Confirm beam 1 reads clear with the plates at HOME and at CLOSED and no can.
23. STOP during the approach, the lift and the opening.
24. Heat: put a cardboard box the size of the shell over the unit, open on the wall side only. 50 cycles back to back with the fan on, a thermometer at board 1 and at the motor pad. Repeat with the fan unplugged.
25. Endurance: 500 cycles, then check every set screw mark, both collars, and the play of each plate.
26. Light: in a dark room with the board powered, look into both track openings and at the room face of the box: no board light should show.

## Checks

64 of 64 pass. Layout P2: 50 of 50. Layout P: 39 of 41. The P2 checks are reused; the checks on slots and on depth under the board are replaced, and the checks on the frame, the fit on the shelf, the shell and the electronics bay are new.

| # | Check | Result | Detail |
|---|---|---|---|
| 1 | fixed parts do not overlap each other | Pass | overlaps: none; gaps: boards_to_shelves 0.50, pinion_to_tower 2.51, switch_to_switch 4.10, rollers_to_pinion 7.98, motor_to_fans 40.85. The motor, the rods, the roller bolts and the board posts sit in their own holes |
| 2 | nothing is under the plywood and nothing passes through it | Pass | lowest point of any part is the top face of the plywood (4.0 under the rail top). No slot, no hole except the wood screws, which go in from above. Depth used under the board: 0 |
| 3 | room set (plate, two pins, carriage) clears every fixed part, 2 behind HOME to the hard stop (67 positions) | Pass | largest overlap 0.00 mm3; smallest gaps: room_stand 0.00, tower 0.00, collars 0.00, rollers 0.10, ties 0.60, sw HOME R 0.70, sw IN R 0.70, sw LOOP R 0.70, motor 6.50, bay 16.00, board 22.00, boards 24.00, ramp_stand 25.50, fans 30.00, sw HOME W 30.00, sw IN W 30.00, sw LOOP W 30.00. 0.00 at the room stand: the plate rests on the ribs. 0.00 at the tower and at the collars: the hard stops |
| 4 | wall set (plate, two pins, carriage) clears every fixed part, 2 behind HOME to the hard stop | Pass | largest overlap 0.00 mm3; smallest gaps: ramp_stand 0.00, collars 0.00, rollers 0.10, ties 0.60, sw HOME W 0.70, sw IN W 0.70, sw LOOP W 0.70, tower 2.10, motor 6.50, bay 19.00, board 22.00, boards 29.28, room_stand 30.00, fans 30.00, sw HOME R 30.00, sw IN R 30.00, sw LOOP R 30.00. 0.00 at the ramp stand (wall stand and bench ramp): the plate rests on the land, and the wall posts are the HOME stop |
| 5 | room set and wall set clear each other through the stroke | Pass | largest overlap 0.00 mm3, smallest gap 1.00; plate tips 6.49 apart at CLOSED and 3.49 at the hard stop; the fingers pass each other, 1.5 apart along the track; the wall rack runs through the tunnel in the room cross beam |
| 6 | rods run inside the bushing bores of both carriages | Pass | rod 8, bore 15.2 for the 15 mm bushing: 3.60 all round in the model; both carriages run on the same two rods, 196 apart, span 164 between the wall posts and the tower blocks |
| 7 | both racks and the pinion turn together without overlap (67 positions) | Pass | largest overlap 0.000 mm3, smallest gap 0.00 (backlash). The two racks are on opposite sides of one pinion, so the plates are geared together |
| 8 | rack teeth cover the pinion over the whole travel | Pass | teeth from -7.0 to 38.0 on each rack, needed -7.0 to 36.0 (one pitch each side of the contact) |
| 9 | a ball bearing backs each rack at the pinion over the whole travel | Pass | gap rack back to bearing 0.10 and 0.10 at every position. The separating force (20.5 N at a full current stall) goes into the bearing, not into bending the rack; the two racks load the motor shaft with a couple only |
| 10 | each plate hangs on two 8 mm steel pins from its carriage | Pass | pin 8 x 90: 19.5 in the plate lug (two M3 set screws), 48.5 in the carriage boss (two M3 set screws), 22.0 free between them; pin top 108.5 above the rail, below the carriage top face |
| 11 | rails and ties are not cut; nothing is between the rails | Pass | closest fixed part to the track centre at board level: wall stand land 24.5, room stand 38. Over the track at HOME: rods 92 above the rail and tie bars 100.5, both above the 80 outline |
| 12 | plates, fingers and pins clear the car, side rails, strips and track through the stroke, car centred, 3 off centre and 6 out along the track | Pass | largest overlap 0.00 mm3; smallest gap 0.75 (plate underside over the strip tops; 1.50 over the side rails; the hold-down screw tips are set 0.5 over the side rails by feeler). At the hard stop with the car 3 off: 0.75 (pins beside the car) |
| 13 | every part above the board is outside the train outline 45 x 80 (est.), plates at HOME | Pass | smallest gap 2.00 (ramp_stand); all: ramp_stand 2.00, room_plate 3.00, wall_plate 3.00, wall_carriage 6.00, rods 12.00, room_stand 15.50, room_carriage 16.10, sw IN R 16.50, sw IN W 16.50, tie_bars 20.50, tower 27.50, sw HOME R 36.00, sw LOOP R 36.00, sw HOME W 36.00, sw LOOP W 36.00, bay 80.00 |
| 14 | plates are still outside the train outline at the last travel at which a HOME switch reads made | Pass | HOME reads made from 2.5 behind HOME to 1.0 past it; at 1.0 the gaps are room_plate 2.00, wall_plate 2.00. The interlock cannot read clear with a plate inside the outline |
| 15 | every part clears a can riding past on a car: centred, 3 off centre each way, and turned 3 degrees | Pass | smallest gap 2.50 straight (centred 4.66, 3 toward the room 2.50, 3 toward the wall 2.50); turned 3 degrees 2.41 (wall_plate) |
| 16 | train outline gauge (layout GK part) passes through the station on the rails | Pass | slid from y = -160 to 160 in the model: overlap 0.00 mm3, smallest gap 2.00 |
| 17 | two cars: a can on the next car is clear of every part at can height | Pass | next can end at least 138 from the station centre (car 187 long, 12 between cars, est.); the parts at can height (lugs, pins, pin bosses) reach 91.5: clear by 46. The rods, housings and tie bars are 86 or more above the rail, over the top of a can on a car (80.2) |
| 18 | both edges reach a seated, centred can at the same travel | Pass | travel 11.0: wall plate 0.02 and room plate 0.02 from the can on the solids; 1 earlier: 0.65 and 0.76 |
| 19 | can path (seated, lifted, over the wall edge, down the plate, land and ramp to the stop) does not pass through any part (94 positions, car in place and 6 out each way) | Pass | largest overlaps mm3: none 0.00 (contact, numerical). Can top reaches 87.8 above the rail |
| 20 | fences: cheeks on both plates, the wall plate tails, and the ramp fences (bench) or the gondola end walls (installed) keep the can ends in | Pass | smallest gap can end to a cheek, lug or fence: cheeks and fences, car +6 2.45, cheeks and fences, car -6 2.45, cheeks and fences, car +0 8.45. Cheeks 140 apart, 45 above the rail. Between the rear end of the wall plate cheeks and the next fence there is an open length of 30.2 on the bench and 25.1 installed: less than the can radius (33.1). A can end can enter such a gap by 3.6 at most, and the bench fences have a lead-in of 5. Layout P2 had no open length here: its wall plate tails reached the fences. P3 gave that up to stay clear of the signal bridge legs |
| 21 | the rising can passes under the carriages, the racks and the rods with tolerance | Pass | smallest gap from the can to an overhead part through the whole cycle: 4.50 (can top at most 87.7 above the rail; underside of the racks and cross beams 93). With 1.5 of tolerance: 3.00. The pins and pin bosses are beyond the can ends (76 and 72 from the station centre against 62) |
| 22 | can rolls over the wall edge before CLOSED, edge height difference 2, 3, 4 and 5 | Pass | 2: half gap 5.80, travel 27.94 (1.56 before CLOSED); 3: half gap 7.05, travel 27.20 (2.30 before CLOSED); 4: half gap 8.07, travel 26.63 (2.87 before CLOSED); 5: half gap 8.96, travel 26.18 (3.32 before CLOSED). Least difference that still rolls before CLOSED: 1.33 |
| 23 | roll-over point does not depend on friction 0.1 to 0.5 | Pass | room edge load reaches zero at travel 27.20, 27.20, 27.20 |
| 24 | direction: the can cannot stay balanced or go to the room side | Pass | room edge 3 higher; at CLOSED the room edge has driven the centre 5.58 past the wall edge. Back wall 7.4 above the room edge, cheeks at both ends |
| 25 | tolerance stack: both edge heights and both HOME positions off by 0.3 each way (81 cases) | Pass | roll-over 1.29 to 3.24 before CLOSED in every case; edge height difference 2.4 to 3.6; centre at least 2.87 past the wall edge at CLOSED; first touch between travel 10.33 and 11.68, the two edges up to 1.27 apart, which acts like a car 0.63 off centre: wheel lift 0.23 |
| 26 | plate over the strips with the plate printed 0.3 low and the tip drooped | Pass | 0.75 nominal, less 0.3, less droop 0.12 (pins, bushing play and set screw seating with the whole can on the tip 21 ahead of the pins, est.): 0.33 left. The plates are clamped on the pins while resting on the lands, so nothing but the stands sets the height |
| 27 | car up to 3 off the plate centre line: wheel lift stays under the 0.64 flange (est.) | Pass | -3.0: 0.31 (free 1.01); -1.5: 0.31 (free 0.51); -0.5: 0.17 (free 0.17); +0.5: 0.18 (free 0.18); +1.5: 0.31 (free 0.54); +3.0: 0.31 (free 1.08). The hold-down screw of the plate that touches first is 1.3 inside the outer face of the car side rail at first contact, at any offset. It stops the tip at 0.31 (screws set 0.5 over the rail) or 0.41 (set 0.65); the flange would need 1.02. Load on the screw up to 1.5 N; the can then climbs the far strip up to 3.7 on the car until the second edge takes it. Layout P: 0.36 per 1 of offset, no limit |
| 28 | car position across the track: estimated stack is inside the checked 3 | Pass | wheel to rail 0.55, axle end play 0.30, body on trucks 0.10, strips on the car 0.20, stands set by gauge 0.30, plates to stands 0.20: 1.65 worst case, 0.76 root sum square (all EST; the rails centre the wheels, nothing is added between the rails) |
| 29 | can turned 3 degrees on the strips (computed) | Pass | ends 3.22 off opposite ways; each edge meets its near end at travel 7.78; the two forces are a couple of 28.7 N.mm that turns the can straight against strip friction: 0.23 N at each end, 17 % of the 1.40 N that would tip the car. Net side force on the car 0, net tipping moment 0; 0.22 N side force at each truck, 0.09 of the wheel load (limit 0.8). Square after 3.22 more travel. Can corner to the cheeks 6.85, 0.85 with the car 6 out |
| 30 | force margin at the lift current, friction 0.1, 0.3 and 0.5 (usable force at least 2 x the peak) | Pass | stall setting 48 N, about 85 % of rated current (est.), usable 24 N. Peak at the pinion 5.53 / 7.49 / 10.75 N: margin 4.34 / 3.21 / 2.23; friction 0.5 at the lands as well: 11.63 N, 2.06. At 0.3: 6.12 N from the can, 1.37 N slides. Layout P setting of 30 N would give 2.00 here |
| 31 | force margin at the approach current, no can | Pass | stall setting 12 N, about 21 % of rated current (est.); sliding takes 0.22 N: margin 27.2. Up to the IN switches at travel 8.5 the plates cannot push harder than this on a hand, a derailed car or an object |
| 32 | the lift current comes on only when both IN switches prove the plates are at travel 8.5, before both edges are under the can | Pass | IN switches at 8.5; both edges are under the can at 10.33 at the earliest (tolerance stack; 11.00 centred). Before that one edge may touch first (can turned 3 degrees 7.78, car 3 off 8.00) and needs 2.49 N at most, sliding included: margin 2.4 at the approach setting. A stall before 8.5 is at the 12 N setting and is seen as a missing IN switch |
| 33 | empty can | Pass | 15 g (est.): peak 0.50 N at the pinion; lift and roll-over are the same geometry. geometry of the lift and the roll-over does not depend on the weight; a lever switch needs about 0.3 N (est.) and an empty can weighs 0.15 N, so the ramp end is read by a light beam |
| 34 | tall can (157 long, est.) on the car: the plates meet it while the current is still low | Pass | it does not fit between the cheeks (140 apart). The fingers and cheeks reach it at travel 5.75, 2.75 before the IN switches would close (at 8.5; the cam ramp has only risen 0.75 of 3.5 there): the plates stall at the 12 N setting, the IN switches do not close and the script opens and reports a jam. Clear of it by 4.66 at HOME |
| 35 | stall at full current on one plate: every printed part has a margin of 3 or more | Pass | 56.2 N at the pinion. Stress MPa and margin: tooth 13.4 (3.4), pin bore in the carriage with all of it on one pin 1.3 (35.7), lug bore 1.8 (25), wall cross beam 0.9 (52), room beam over the tunnel 0.21 (216), hard stop face 0.15 (291), pinion hub on the collar screw 7.0 (6.4), finger at 1.5 N 1.4 (32), rack bar 0.39 (114), wall rack buckling load 1084 N (19), roller post 1.14 (40), tower walls 0.34 (131); steel pin 42 (10.6), rod from the carriage couple 42 (10.6), bushing moment 2.14 N.m of 8.8 (4.1). PLA 45 MPa in the layer plane, 22 across layers, pin and rod steel 450 MPa yield, Lewis form factor 0.28 (all est.). The printed D bore alone would see 53 MPa (0.8): that is why the steel collar is there |
| 36 | hard stops: bushing housings meet the end blocks 2 behind HOME and the steel collars on the rods 1.5 past CLOSED | Pass | gap 0.00 and 0.00 at the stops, on both rods and for both carriages, in line with the rods. At the CLOSED stop the plate tips are 3.49 apart. Face stress 0.15 MPa at a full current stall. The collars are steel, held by set screws: set them with the 8 mm setting block and check them at each service |
| 37 | drive stiffness: wall plate give no worse than 0.02 mm per N | Pass | 0.0087 mm per N at the wall plate at HOME, the softest place (pins 0.0005, rods under the carriage couple 0.0024, ball bushings 0.0024, cross beam 0.0011, rack 0.0004, teeth 0.0020; est.), 0.0087 at the room plate, 0.0079 in the lift: 0.033 at the working load of 3.8 N. Layout P wall plate 0.106 mm per N; layout P2 0.0088. P3 is 12 times stiffer than P and about the same as P2 |
| 38 | plate lag at a full current stall is under 0.5 | Pass | the full current is on only past the IN switches (travel 8.5): 0.0083 mm per N there, 0.47 at 56.2 N; with the whole force on one plate the tower also bends 0.022: 0.49 in all. The margin to 0.5 is small and rests on estimated bushing and tooth stiffness: measure it on the bench (test 12). Layout P: 3.2 at a 30 N stall |
| 39 | the two plates stay in step by geometry | Pass | difference between the plates: 0.25 from the backlash of two meshes and the play of the bushings, 0.000 from load. Both racks are on one pinion: a plate cannot get a tooth out of step without the pinion leaving the rack, and a ball bearing behind each rack prevents that |
| 40 | arrangement comparison is computed | Pass | Layout P: printed arch arms over the track: wall plate 0.1064 mm per N, 5.98 at a full current stall, out of step by up to 0.09 in normal running and 0.0 after a single fault, 96 above the rail, fits at 193 from the wall: yes; Layout P2: drive under the board through four slots: wall plate 0.0088 mm per N, 0.49 at a full current stall, out of step by up to 0.18 in normal running and 0.0 after a single fault, 62 above the rail, fits at 193 from the wall: no; (a) Steel portal from a low rack; each plate on its own low rods: wall plate 0.0070 mm per N, 0.39 at a full current stall, out of step by up to 0.18 in normal running and 0.0 after a single fault, 101 above the rail, fits at 193 from the wall: no; (b) Motor and pinion on a bridge over the track centre: wall plate 0.0149 mm per N, 0.84 at a full current stall, out of step by up to 0.18 in normal running and 0.0 after a single fault, 155 above the rail, fits at 193 from the wall: yes; (b2) CHOSEN: gantry on two steel rods, pinion on the room side, motor under the deck: wall plate 0.0087 mm per N, 0.49 at a full current stall, out of step by up to 0.25 in normal running and 0.0 after a single fault, 118 above the rail, fits at 193 from the wall: yes; (c) Cross shaft along the track, a pinion at each end, four racks: wall plate 0.0080 mm per N, 0.45 at a full current stall, out of step by up to 0.18 in normal running and 4.7 after a single fault, 142 above the rail, fits at 193 from the wall: yes; (d) Toothed belt loop over two towers: wall plate 0.0293 mm per N, 1.64 at a full current stall, out of step by up to 0.30 in normal running and 2.0 after a single fault, 117 above the rail, fits at 193 from the wall: yes; (e) Two motors, one rack and pinion for each plate: wall plate 0.0045 mm per N, 0.25 at a full current stall, out of step by up to 0.33 in normal running and 29.5 after a single fault, 45 above the rail, fits at 193 from the wall: no |
| 41 | each plate has its own HOME switch, IN switch and interlock loop switch, read on the plate itself | Pass | HOME and LOOP cams hold the lever from travel -2.5 to 1.0; IN cams from 8.5 to 31.5 (hard stops at -2.0 and 31.0). Six switches; bodies 0.70 from the cam faces at the nearest. The HOME cams meet the lever at its tip; the IN cams run onto the lever from its hinge end, so the IN switch bodies stay outside a can riding past. HOME and IN of a plate are at different heights on the same lug, so neither cam can work the other switch; the loop switch is at the other end of the plate, so a plate that is askew opens the loop. The end of the stroke is by step count from the IN switch, and is proved by the light beams |
| 42 | light beam 1 sees a can on the car or on the plates and is clear when it has gone | Pass | beam 55 above the rail, on the diagonal between posts at (44, -109) and (-44, 109), outside the train outline. Blocked: seated, seated 6 out, off 3, turned, lifted. Not blocked by any part, by the bare car, or by the can at the stop; it clears when the can centre is 64 from the track centre on the way down. A tall car or a locomotive also blocks it: it is read only with the train stopped. The pins of the carriages cross the beam between travel 13.0 and 23.5: the script reads it only at HOME and at CLOSED, where the nearest moving part is 4.0 away |
| 43 | light beam 2 sees a can at the ramp end, full or empty | Pass | beam along the can 25.1 above the ramp at the stop, through windows in the two fences. Blocked by the can at rest; clear with the ramp empty, with the can on the car and with the can lifted. It does not depend on the weight of the can |
| 44 | power loss with a can lifted: the can stays up or goes back down onto the strips, friction 0.1, 0.3 and 0.5 | Pass | force opening the plates after slide friction: 0.1: 2.36 N (opens); 0.3: 0.56 N (holds); 0.5: -1.02 N (holds) against a motor detent of about 1.9 N (est.). Where it is larger the plates open and the can goes down the way it came up: its centre is between the two edges at every travel from first touch to the roll-over. Past the roll-over the can has gone. The plates are then not at HOME, the interlock loop is open and the train must not move |
| 45 | recovery: from any travel the plates can open to HOME without closing first | Pass | the opening path is the closing path in reverse, which checks 2, 3 and the can path cover for every travel from 2 behind HOME to the hard stop, with the can seated, lifted or gone. The script never closes at start-up |
| 46 | can speed at the stop is inside the bench test limit of 0.30 to 0.40 m/s | Pass | 0.35 m/s (EST upper bound, no losses); centre drops 7.15 from the top of the lift to rest; no free fall |
| 47 | setting gauge (layout A part) sits on the rails and touches both stands | Pass | overlap 0.00 mm3, gap to the stands 0.00 |
| 48 | assembly from above: plates onto the stands, tower down over the room plate, carriages held over them, rods pushed in from the back of the tower, then the four pins dropped through the carriages into the lugs | Pass | largest overlap on the way: plates going down the last 36 (they come in under the rod blocks) 0.00, tower going down 0.00, pins going down 0.00, rods going in 0.00 mm3. The rod bores in the tower are open at the back; the electronics bay goes on last and closes them |
| 49 | hand access to the set screws with the unit on the board | Pass | eight lug set screws: 3 wide path 16 long behind each lug with the plates at HOME (more with the plates pushed closed), smallest gap 1.10 (installed, the signal bridge legs are 17.8 behind the wall lugs: use the short arm of the key). Eight boss set screws: reached from the track side, gap 7.00. Four hold-down screws: straight down from above past the carriages, gap 2.80. Rod lock screws, collar screws and tie bar screws are on top or outside |
| 50 | every wood screw goes in from above with a straight screwdriver, mechanism assembled | Pass | 19 screws (bench ramp included); a 7 mm path straight up from each screw head is free of every part with the plates at HOME or pushed closed by hand (the tower screws and two room stand screws through holes in the deck). Blocked: none |
| 51 | depth under the plywood and height above the rail | Pass | under the plywood: nothing. Above the rail: plates 45.00, beam_posts 62.00, tower_deck 82.00, rods 96.00, wall_carriage 113.00, tower_blocks_and_wall_posts 113.00, room_carriage 118.00, electronics_bay 118.00. Layout P: arch 96; layout P2: 62 above and 76 under the board |
| 52 | step rate | Pass | 970 steps per second closing and 1940 opening at 1/16 step; close 1.48 s, open 0.74 s. Not run on hardware |
| 53 | layout A and GK gauges used unchanged | Pass | setting gauge 5.6 cm3 (layout A); outline gauge 23.6 cm3 (layout GK) |
| 54 | towers under a stall and a 20 N knock: no tip-over, no racking | Pass | one-plate stall of 56.2 N at the rack height: tower walls 0.34 MPa (margin 131), pull on each front wood screw 89.6 N of 500 (est.) (6), tower top moves 0.022. Knock of 20 N along the track on the top of the tower: screw pull 7.9 N (64), walls 0.39 MPa (114). Knock on a wall post: the steel rod takes 87 % of it, post 1.73 MPa across the layers (13), rod 57 MPa (8); a post alone, rods out, 13.8 MPa (1.6). The tie bars join each post to the tower |
| 55 | installed 193 from the wall: clear of the gondola at its top stop, the signal bridge, its legs, heads and sensor housings | Pass | overlap 0.00 mm3 over the whole travel, bench ramp left off. Gaps: gondola 2.50, bridge_legs 3.30, bridge_other 8.68, signal_heads 18.97, bridge_girder 22.52. Land end to the gondola platform 3.3 across and 3.0 above it. Geometry of the gondola and bridge from ../sensor_housings/housings.py; gondola with its 6 over-travel |
| 56 | a scenery shell with 4 of clearance exists and clears the signal bridge | Pass | unit 285 x 224 x 122 high above the board (wall side to room side, along the track, height). Shell inside 288 x 238 x 127: clear by room_side 4.50, top 5.00, ends 7.00. The wall side of the shell is open (the wall stand ears reach 1.5 past its line at board level); its wall edge is 4.8 from the bridge legs. Layout P shell was 250 x 210 x 120 |
| 57 | electronics bay holds two Rev H boards with their parts | Pass | bay inside 56 deep x 208 along the track x 120 high, behind the tower and under the shell. Two boards 100 x 40 with parts 22 tall (est.), flat on two shelves, on four posts each: overlap with the bay 0.00 mm3; 3.9 over the parts of board 1 to shelf 2 and 6.9 over board 2 to the top of the bay. 255 M3 holes on a 10 grid in the shelves and the floor for other boards. Terminal strip space 80 x 30 x 16 on the floor |
| 58 | a 40 mm fan fits, with a place for a second | Pass | fan 40 x 40 x 10 on the bay side of the panel, 26 above the board, blowing from the tower into the bay; four M3 holes on 32 centres. Second place 50 along the track, closed by a 0.8 skin until it is used. Overlap 0.00 mm3; nearest board or terminal 7.5 away; motor to fan 40.8 |
| 59 | air path: every opening is larger than the free area of the fan | Pass | fan free area 907 mm2 (est. hub). In: under the shell on the wall side and at the two track openings, low. Then tower front 9597; tower side windows 1680; tower back window 4704; fan hole 1134; under shelf 1 2610; rise past shelf 1 3024; over board 1 1076; rise past shelf 2 3024; outlet in panel 1196; past the room carriage under and over its beam 2784. Out: over the carriages to the open wall side of the shell, high. Smallest: over board 1, 1.2 x the fan. There is no opening in the room face or the top of the shell |
| 60 | vents cannot be seen from the room and no board shows through them | Pass | the air goes in and out through openings the unit has anyway, all facing the wall or the track tunnel; none is added in the room face or the top. Inside, 1632 straight lines from the two fan openings to the two board spaces were tried: 0 reach a board (shelf 1, its lip and shelf 2 are in the way). The air snakes under shelf 1, along board 1, along board 2 and out through the panel above the tower deck |
| 61 | hand and tool access to the bay with the mechanism in place | Pass | the bay is open to the room side under the shell: each board comes out toward the room after four screws, nothing of the mechanism is touched. USB plug space 35 x 12 x 10 at the free end of each board: overlap 0.00 mm3. Screwdriver straight down to all eight board screws (two through holes in shelf 2): overlap 0.00 mm3; board 2 must be out to reach the two inner screws of board 1. The shell has to lift off, or have a loose panel on the room face (owner question) |
| 62 | electronics bay is clear of the train outline, the can, the moving parts and the gondola | Pass | gaps: moving_parts 16.00, can_path 100.90, train_outline 111.50, gondola 194.90 |
| 63 | bench jig and final unit are the same parts | Pass | every printed and bought part of the unit is fixed by wood screws from above and is used unchanged on the bench board and on the train shelf. Only the bench ramp (35.3 cm3) is bench only: it stands where the gondola is |
| 64 | every printed part is one watertight solid and fits a 250 mm plate | Pass | 13 parts: tower ok/1, wall_stand ok/1, carriage_w ok/1, carriage_r ok/1, room_plate ok/1, wall_plate ok/1, room_stand ok/1, bench_ramp ok/1, tie_bar ok/1, electronics_bay ok/1, pinion_p2 ok/1, setting_gauge ok/1, outline_gauge ok/1 |

## Residual risks

1. A train taller than the assumed 45 x 80 outline would meet the wall carriage housings (86 above the rail at the wall edge of the outline) or the rods (92). The outline is an estimate.
2. The stall lag (0.49) is only just inside 0.5 and depends on estimated bushing and tooth stiffness.
3. The can passes 4.5 under the racks (3.0 with tolerance). A larger can is not covered.
4. There is an open length of 30 (bench) or 25 (installed) in the fence line behind the wall plate cheeks. P2 did not have it.
5. A hand between the plates is limited to 12 N up to travel 8.5 and 48 N in the lift. P3 adds pinch points over the track: between each carriage and its collar, and at the pinion. The shell covers them in use; on the bench they are open.
6. The gap to the gondola is 2.5 and to the signal bridge legs 3.3: small, and they depend on the track being 193 from the wall.
7. The lug set screws of the wall plate are 18 from the bridge legs when installed: short key only.
8. The fan is not monitored and the bay temperature is not sensed.
9. Everything listed in the FMEA column "What remains".

## What is still not verified

1. Nothing is printed, built or run. A pass above is a model result.
2. Estimates the result depends on: flange height 0.64, wheel and axle play, car and side rail sizes, strip height, train outline 45 x 80, motor holding torque 0.59 N.m and detent torque, friction 0.3, PLA strength 45 and 22 MPa, steel 450 MPa, ball bushing stiffness 5000 N per mm for each ball set, bushing play 0.01, bushing moment rating, tooth give 0.002 mm per N, wood screw pull-out 500 N, motor length 40, tall can 157, empty can 15 g, board part height 22, USB plug space 35, fan hub.
3. The gondola and signal bridge geometry is read from `../sensor_housings/housings.py` as it is today; the shelf notch at the gondola is assumed.
4. Switch geometry: cam height 3.5 and 0.7 between cam and switch body come from the layout A switch model. The IN switches are now worked from the hinge end of the lever; the travel at which a real switch makes will differ and the pedestal holes may need slotting.
5. Rev H board: not built. Pin facts are from its README and `board.py`. Not checked: UART1 on GP43 while the console may also use that pin; TRAIN OK level during reset; 5 V supply for the second break-beam pair; break-beam output polarity; the JP3 change; where the USB socket and the tall parts are on the board.
6. The current settings in newtons are estimates from the holding torque.
7. Bushing press fit in PLA, heat-set inserts and set screws holding on hardened pins: sizes are nominal. A ground flat on each pin under the set screws would hold better.
8. Rod alignment: the two rods are held by two separate prints (tower and wall stand) on plywood. Parallelism depends on the setting and on a flat board; the model takes it as exact.
9. Stresses are static. No fatigue or creep calculation was made. No heat calculation was made.
10. The scenery shell is not designed: only its inside size and the rule for its openings. The shell in the 3D views is a stand-in shape.
11. Beam 2 on the gondola, and the train controller side of the interlock, are not designed here.
12. Slim cans, bottles and cans more than 3 degrees or 3.0 out of position are outside what was checked.

## Questions for the owner

1. Is 118 above the rail acceptable under the mountain, and a shell about 294 x 244 x 130 outside (layout P was 250 x 210 x 120)?
2. What is the tallest and widest stock on the layout? The lowest part over the outline is 86 above the rail and the rods are 92.
3. Can the shell lift off, or should it have a loose panel on the room face for the bay?
4. Can the track move to about 205 from the wall? That would allow low guides on each side and nothing over the track.
5. Rev H board: where are the USB socket and the tallest parts, and how tall are they with the modules in their sockets?
6. What will hold the train: can the train controller take a dry contact loop and a 5 V TRAIN OK signal, and require both?
7. Is the fan output running all the time (JP3 change for IN5) acceptable for the bay fan?
8. Motor data sheet: rated current, holding and detent torque, length.
9. Measured flange height and side rail size of the real car.
10. Which cans must it take: 355 mL only, or tall and slim cans as well?
