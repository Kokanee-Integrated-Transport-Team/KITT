# Sources for 712-fridge-release (Fridge: One Can per Order)

New page after the host's marks on sample page 59 ("SHOW STEP 0 NO BEER ORDERED YET.", "DIRECTION OF ROTATION MAKES NO SENSE", "WHAT SENSOR AND HOW"). Fact sheet = rev100/facts/E-load-lift-fridge.md; Corr = corrections; I172 = GitHub issue 172 body, opened 27 December (gh issue view 172); P189 = origin/feature/bos-1 firmware/beer_elevator/main.py, opened 27 December.

| Fact on the page | Source |
|---|---|
| Step 0: barrel at HOME, stepper off at rest, re-homed on HOME before each cycle | sheet 5.3 step 1 (I172 2026-12-20 22:49) |
| Cans wait on the round back of the barrel | I172 body: "The other cans wait on the round back of the barrel." |
| Step 1: 95 degrees back so the pocket faces up, one can drops in; LOAD switch | I172 body ("turns 95 degrees back so the pocket faces up and one can drops in"); sheet 5.3 step 2 |
| Can drops the last 17 mm into the pocket | I172 body, "Not verified" paragraph |
| Step 2: 95 degrees forward so the can rolls out; HOME switch; through the outlet door onto the cart | I172 body; sheet 5.3 step 3 |
| Direction drawn: back = pocket turned away from the outlet to face up; forward = turned to the outlet (outlet on the right: back is anticlockwise on the page, forward clockwise) | reading of I172 body wording "back ... pocket faces up", "forward so that can rolls out"; stated on the page as the reading |
| Outlet door pushed open by the can; ramp 5 degrees | sheet 2.4 Outlet door, Outlet ramp (I172 2026-12-20 22:49) |
| Cans from the can track | sheet 2.4 Can track (24 cans, 9 ramps) |
| Barrel 76 mm dia., 144 mm long, one pocket; can 66 mm | sheet 2.4 Release barrel; Can row |
| Pocket shape: schematic, not to scale | no source gives the pocket shape (design files on the lift designer's machine, I172 body last line) |
| Main computer: GO to the lift, ARMED back, then dispense to the fridge; fridge program not designed | sheet 4.7 Arm and Dispense rows (beer-delivery-runs.md:88-89, "Pi fridge service (not designed)") |
| Lift reports BEER 1 then UP | sheet 4.3 BEER row; 4.7 Dispense row |
| A cancelled order is still delivered | host marks, sample page 10 ("NO RETURN A CANCELLED BEER AFTER BEING ORDERED IS STILL DELIVERED"); task decision list of 27 December |
| Proven by, step 0: fridge chain, lift cart at bottom and guard shut (W22), door shut; barrel cannot leave HOME otherwise | sheet 4.5 L26; 9.3 fridge line; 5.2 step 1 (LH, PROPOSED) |
| LOAD switch, HOME switch: checks in the program | sheet 5.3 steps 2, 3 |
| Return stroke: cans drive the barrel; 1.06 N.m with 3 cans against 0.59 N.m holding (est.); steps lost, switches re-reference | Corr item 8; I172 body "Known problem" |
| Door sticks: could stop a can under it; stalled-can sensor not chosen, no next cycle | sheet 6.1 Outlet flap; 5.3 step 4; N20 |
| Beer-on-cart switch on the lift cart, normally open, the can lands on the cart and closes it | P189 main.py line 5 ("The can lands on the cart; the beer switch holds for 1 second"), :39, :58 (NO recommended), :111 |
| Wired from IN2 (GP12) to 0 V; closed reads low | P189 main.py:39 ("board IN2, beer on cart"), :54 ("each switch between its pin and GND"); Rev H 10 k pull-up: sheet 4.1 J21-J22 rows |
| 1 s steady within 30 s of GO; else NOBEER, back to BOTTOM; released before 1 s ignored | sheet 5.1 step 3; P189 main.py:111, :605-618 |
| Type fitted in the built lift, not recorded; lift designer | sheet 2.1 Beer-on-cart switch ("type NOT KNOWN"); N11 |
| HOME and LOAD: lever microswitches KW11 / SS-5GL size with a printed cam, motor tail shaft, warm side | sheet 2.4 Position switches; I172 body |
| Barrel hold without power required; brake, self-locking stage or counterweight not chosen | sheet 2.4 Barrel hold (D-540); N19 |
| DESIGNED: barrel, cam, switches; tester not printed or tested; fridge parked | sheet 2.4 Whole unit, 3-can tester (I172 body; I172 2026-12-27 04:20) |
| PROPOSED: fridge chain, coordinator's paper design | sheet 1.2 LH row |

## Corrections after the Fable check (27 December)

| Change on the page | Source |
|---|---|
| R.O.N.A.L.D. row marked "as coded today"; proposed order: see Sequence and Proofs (page 704 has CAN at T minus 80 s, CAN ON CART at T minus 70 s, GO at T plus 2 s) | P189 main.py lines 3-5 (GO, then the fridge), 114 (ARM_TIMEOUT_MS 30000 after GO), 684-687 (wait_for_beer after GO); origin/main docs/beer-delivery-runs.md steps 4, 5; waiting-with-can.md section 9 table |
| "1 s steady within 30 s of GO" marked as coded today, proposed sequence on Sequence and Proofs | same |
| Beer-on-cart switch: "normally open as set in the program" (BEER_PRESSED_VALUE = 0, "NO recommended"); type fitted not recorded (Type bullet) | P189 main.py lines 54-58 |
| Pull-up: internal on the Rev G bench board, 10 k on Rev H | P189 main.py lines 31-32 ("The switch inputs have no pull-ups on the board, so the code turns on the ESP32's internal pull-ups"); PR 160 hardware/beer_elevator/control_board/revH/pcb/board.py lines 196-198 (R 10k from 3V3 to each input) |
| Printed cam on the motor tail shaft gives the HOME and LOAD positions each stroke; cam action not known, lift designer | I172 body ("Two lever microswitches ... and a printed cam give LOAD and HOME positions each stroke"); I172 comment 2026-12-20 22:49 ("Cam and the HOME and LOAD switches are on the motor tail shaft, warm side"); no source says how the cam presses the levers |
| Step 1 return stroke figure labelled "3 cans, tester" | I172 body "Known problem" |
