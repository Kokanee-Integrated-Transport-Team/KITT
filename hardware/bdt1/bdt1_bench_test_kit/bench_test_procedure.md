# Glacier Station unloader: bench test procedure

Date: 2026-12-22. For the printed bench set in `../bdt1_bench/` and the script `unloader_bench_test.py` in this folder.

Nothing here has been built or run. Every force, time and travel is a model estimate until the results table is filled in. (est.) marks an estimate.

## Rules for the bench

1. No train running and no track power (D-481: no live lap testing with a train until an interlock exists). The car is placed and pushed by hand.
2. No hand or finger between the plates, at the carriages, the collars or the pinion while the driver is on. Every squeeze test uses a towel, foam, a dowel or a wood block.
3. The pinch control under test is a software time limit only. It does not sense a hand. The STOP button must be within reach before the motor is powered.
4. STOP turns the driver off and does not reopen the plates. They then push open by hand (about 3.7 N, est.).
5. Stop at the first surprise and write it down.
6. The script is run from Thonny with Run. It is not saved on a board as `main.py`. The elevator firmware is not changed.
7. Option A (Rev H): the PC is connected through an inline USB isolator whenever 24 V is on (Rev H README).

Sizes are in mm. Forces: 1 kg on a scale is 9.8 N. 12 N reads 1.2 kg, 48 N reads 4.9 kg, 3.3 N reads 0.34 kg.

## Script keys

In Thonny type the key, then Enter. Any key stops a move.

| Key | Does |
|---|---|
| x or space | STOP: driver off |
| g | Recover after STOP or a fault: opens slowly to HOME |
| s, w | Status; watch the inputs with the driver off |
| q | Direction check, 3 mm at the low current |
| 0 | Home open |
| j, k | Jog 1 mm in, 1 mm out |
| a, l, d, r, o | Close to approach, lift, hold, release, open |
| 1 | One cycle |
| n, m | N cycles with a 3 s pause; N cycles with Enter before each |
| t | Close to a typed travel and hold 5 s, then reopen (scale and power-cut tests) |
| b, f, c | Can checks on or off; fault log; clear counts and log |

## Part 1. Assembly, with the gauges

Order from `../pusher_test_p3/README.md` (Assembly) and `../bdt1_bench/README.md`. The electronics bay step is skipped.

1. Press two LM8LUU bushings into each carriage. Melt the 16 M3 inserts into the carriage bosses (8) and the plate lugs (8).
2. Fix the track to the board. Put the **setting gauge** on the rails. Push the room stand and the wall stand against the gauge and screw them down (4 wood screws each). Screw the bench ramp behind the wall stand (4). Do not lean on a wall post before the rods are in.
3. Fit the HOME switch on each stand (2 x M2 x 10 each). Fit the other switches and the beam pairs now if they will be used. Lead the wall side wires toward the tie bar positions.
4. Put both plates on their stands.
5. Fit the two 625 bearings on their posts (M5 x 25 and washer). Fit the motor under the tower deck, shaft up (4 x M3 x 8). Lower the tower over the room plate and screw it down (4 wood screws).
6. Hold both carriages in place, the wall rack through the tunnel of the room carriage. Push each rod in from the back of the tower: tower block, room carriage, collar, wall carriage, wall post. Lock each rod with an M3 x 8 self tapping screw from above at both ends. Fit the two tie bars. Tie the wall side leads along the tie bars at every notch.
7. Free running check, pinion off: both carriages must slide end to end by hand with no tight spot. A tight spot means the rods are not parallel: loosen the wall stand, let it settle, tighten.
8. Push both carriages back to their end blocks. Put the 5 mm collar in the pinion hub, lower the pinion onto the shaft between the racks, tighten the collar screw on the shaft flat. With a rule, both carriages must be the same distance from the track centre within 0.3.
9. Drop the four pins through the carriage bosses into the plate lugs. Set each plate at HOME with the **train outline gauge** on the rails and a 3.0 spacer at the fingers (room plate tip 34.4 and wall plate tip 31.1 from the track centre). Tighten the 16 set screws. Mark each with the paint marker.
10. Push the plates closed by hand to travel 31.0. Slide each rod collar against the housings and tighten it. The plate tips must be 3.5 apart.
11. Put the car at the station. Set each of the four hold-down screws 0.5 above the car side rail with the feeler.
12. Lay the board or the breadboard on a surface that does not conduct, beside the tower. Wire it as `wiring_bench.png`. Leave the motor unplugged.

## Part 2. First power-up checks

Motor unplugged for steps 1 to 4.

| Step | Do | Pass | Fail |
|---|---|---|---|
| P1 | Set `BOARD` and the `USE_` flags at the top of the script to what is fitted. Run it | The key list prints. No error | Any error: note the text. A MemoryError on the DevKit is covered in the README |
| P2 | Key w. Push each plate through its stroke by hand | HOME room and HOME wall read True at HOME and change to False within about 1 to 2 of travel in, on the right plate | A switch that does not change, or changes on the wrong plate |
| P3 | Key w. Pull each switch plug in turn | The input reads False (not made) | Reads True with the wire off |
| P4 | Key w. Press the STOP button; pull its plug | STOP reads True in both cases. Key 0 is refused while it is open | STOP reads False with the loop open |
| P5 | Beams, if fitted: key w, block each beam with a card | That beam changes to True when blocked | Reads the other way round: change `BLOCKED` to 1 |
| P6 | Driver current. Option A: turn the TMC2209 Vref trimmer to a low setting. Option B: turn the A4988 trimmer to a low setting. Supply off, plug in the motor, supply on | Motor is free to turn by hand with the script at the menu (driver off) | Motor stiff at the menu: the enable line is wrong. Option B: check the 10 k resistor |
| P7 | Push both plates fully open by hand. Key q, no can, no car | "direction is right" | If not: set `FORWARD = 0`, run again. Never press 0 before q passes: with the direction wrong, home open closes the plates to the hard stop |
| P8 | Key j five times, then key k five times, watching the plates | 1 mm in each time, both plates together, then back | Plates not moving together, noise, or a stall |
| P9 | Key 0 from mid travel (push the plates to about travel 10 by hand first, driver off) | Opens slowly, "HOME found", driver off | "HOME not found" |
| P10 | Key j, then wait | After 5 s: "driver off" by itself | Driver still on after 6 s |
| P11 | STOP during a move: key 0 from mid travel and press the STOP button; repeat with key x | Motion stops at once, driver off, state STOPPED, plates not reopened. Key g recovers | Motion goes on |

## Part 3. Test runs, in order

Fill in the results table as each run is done.

### T1. Train clearance, by hand, plates open

No power. Plates at HOME. Slide the train outline gauge through the station on the rails, then push the tallest and the widest car or locomotive through by hand, and a car with a can on it.

- Pass: nothing touches the plates, fingers, pins, rods, racks, tie bars, switches or leads. Model gaps: 2.0 to the outline gauge, 2.5 to a can riding past.
- Fail: any contact, or a lead hanging below the tie bars.
- Record: the smallest gap seen and where.

### T2. Dry run, no can, no car

Key 0, then key 1 three times. Then keys a, l, d, r, o one at a time once.

- Pass: 3 of 3 "cycle clean"; both plates move together; no "steps lost" note; plates end at HOME with the driver off; cycle time about 3.5 to 4.0 s (est.); plates stop short of the collars (travel 29.5, collars at 31.0).
- Fail: any fault line, a knock on the collars or the end blocks, plates not HOME at the end.
- Record: cycle time from the screen, tip gap at CLOSED (model 6.5), and travel where the HOME switches open (key w, by hand: model 1.0).

### T3. Force by scale: approach and lift

No can. Screw or clamp a wood block to the board on the track so that the room plate meets the scale at about travel 4 (scale edge-on between the plate edge and the block). The wall plate closes on air, so the whole force is on the one plate. Use peak hold if the scale has it.

1. Approach: key t, travel 5, current 1. Read the scale during the 5 s hold.
2. Move the block so the plate meets the scale at about travel 12. Lift: key t, travel 15, current 2. Read the scale.
3. Option A: adjust the Vref trimmer and repeat step 2 until the lift reading is about 48 N (4.9 kg). Then repeat step 1.
4. Option B: there is one current. Set the trimmer so the lift reading is no higher than needed for T5 to pass, and record it. The approach reading will be the same as the lift reading.
5. Repeat step 2 with the scale between the two plate tips and no block (expected about half: 24 N, est.).

- Pass, option A: approach 8 to 16 N (est. 12 N); lift settable to 43 to 53 N (est. 48 N); the two readings differ by a factor of 3 or more.
- Fail, option A: approach and lift readings the same (the UART write is not arriving); lift cannot reach 25 N; any reading over 56 N.
- Pass, option B: reading recorded; plates reopen after the hold. The A4988 will most likely not reach 48 N with a 2 A motor (est.); record what it gives.
- Record: both readings, the trimmer position or Vref voltage, supply voltage.

### T4. Empty can

Car at the station with an empty can. Key 1. Three times.

- Pass: 3 of 3 the can is lifted clear of the car, rolls over the wall plate and down the ramp to the stop, and stays there; the car does not lift a wheel off the rail; plates HOME.
- Fail: can falls back, stops on the wall plate, leaves by an end, or bounces off the ramp; car tips.

### T5. Full can

Same with a full can. Three times. Watch under the racks as the can rises (model: 4.5 clear).

- Pass: as T4, 3 of 3; no stall sound in the lift; no "steps lost" note; can does not touch the racks or cross beams.
- Fail: as T4; a stall; the can touches anything overhead.
- Record: cycle time; whether the lift sounds strained. If it stalls on option B, raise the trimmer a little, repeat T3 step 4, and record the new reading.

### T6. Twenty cycles

Full can. Key m, 20. Put the can back on the car and press Enter each time. (With both beams fitted the script also checks that the can left the car and reached the ramp.) Then key f.

- Pass: 20 of 20 clean; fault log empty; no "steps lost" note; set screw marks unmoved; collars and pinion screw tight; motor pad on the tower warm to the hand at most, 50 C or less (est. limit for PLA).
- Fail: any failed cycle; a moved mark; a loose collar; tower hot near the motor.
- Record: clean count, fault log lines, motor pad temperature, total time.

### T7. Pinch check with a soft object

No can, no hands. Use the rolled towel or the foam on the dowel, with the kitchen scale or the luggage scale behind it.

1. Approach: object between the room plate edge and the block at about travel 4. Key 1.
2. Lift: object between a plate edge and a full can on the car (first contact after travel 11). Key 1.
3. Carriage and collar: foam between a carriage housing and its rod collar. Key 1.

For each, record the peak reading and time the squeeze with a stopwatch or a phone video.

- Compare with the estimates: approach about 12 N for up to 0.5 s; lift about 48 N on one plate for about 1.1 s, then held for up to 1.5 s (at the hold current, about 12 N est. on option A) before the plates open.
- Pass: readings within the T3 values; the object is free within 3.5 s of the first motion; plates HOME and driver off within 5 s; nothing cracked or slipped.
- Fail: squeeze goes on past 3.5 s; plates do not open; reading above the T3 lift value.
- Judge by hand feel afterwards with the towel only, driver off: is this squeeze acceptable near hands? Write the answer down. This is the question for D-482.

### T8. Time limit trips and reopens

1. Set `T_LIFT_MS = 500` at the top of the script and run it. Key 0, key 1, no can.
2. Put it back to 1300. Set `T_APPROACH_MS = 200`. Key 0, key 1.
3. Put it back to 600. Run the script again for the next test.

- Pass: each time the log shows "TIME LIMIT", the plates stop closing, reopen slowly to HOME, and the driver turns off; further keys are refused until key g.
- Fail: the plates finish the stroke, stay closed, or stay powered.
- Record: travel at which the motion was cut (on the screen).

### T9. STOP in each phase

Full can on the car. Press the STOP button during the approach, during the lift, during the hold and during the opening (four cycles). Repeat once with key x or Ctrl-C.

- Pass: motion stops within about 0.5 (16 steps); driver off; the can stays up or settles back onto the car; the plates push open by hand; key g opens to HOME.
- Fail: any motion after STOP; the can is thrown.

### T10. Power cut

Full can on the car. Key t, travel 12, current 2. During the 5 s hold pull the motor supply (24 V or 12 V). Repeat at travel 18, 24 and 27. Then once more with the towel between a plate edge and the can and the scale behind it.

- Compare with the estimates: about 3.3 N left on the object (range 2.0 to 4.7); about 3.7 N at one plate to push the plates open (range 2.1 to 5.5).
- Pass: within 1 s the reading is 5 N or less; the plate pushes open with 6 N or less on the spring scale; the can stays up or settles back between the edges onto the car.
- Fail: reading stays over 8 N; the plate cannot be opened with 10 N; the can falls off the car.
- Then: supply on, run the script, key 0. It must open slowly and report HOME.
- Record: reading after the cut and the push-open force at each travel; what the can did.

### T11. Motor not following (option)

Back the pinion collar screw off. Key 0, key 1.

- Pass: "HOME still made" fault, slow reopen, driver off. Retighten the screw and check with a rule.

## Results table

| Test | Date | Option (A or B) | Result (pass or fail) | Numbers | Notes |
|---|---|---|---|---|---|
| P1 to P11 first power-up | | | | FORWARD = ; BLOCKED = | |
| T1 clearance by hand | | | | smallest gap: mm at: | |
| T2 dry run | | | | cycle time: s; tip gap at CLOSED: mm; HOME opens at: mm | |
| T3 approach force | | | | N (est. 12) | |
| T3 lift force | | | | N (est. 48); between tips: N (est. 24) | |
| T3 trimmer and supply | | | | Vref: V; supply: V | |
| T4 empty can, 3 cycles | | | | of 3 | |
| T5 full can, 3 cycles | | | | of 3; cycle time: s | |
| T6 twenty cycles | | | | of 20; faults: ; motor pad: C | |
| T7 pinch, approach | | | | peak: N; squeeze time: s | |
| T7 pinch, lift | | | | peak: N; squeeze time: s; free after: s | |
| T7 pinch, carriage and collar | | | | peak: N | |
| T7 acceptable near hands? | | | yes or no | | |
| T8 time limit, lift | | | | cut at: mm | |
| T8 time limit, approach | | | | cut at: mm | |
| T9 STOP, four phases | | | | of 4 | |
| T10 power cut, travel 12 / 18 / 24 / 27 | | | | left on object: N; push open: N | |
| T10 restart | | | | | |
| T11 motor not following | | | | | |

Time limits in use when the tests were run (fill in if changed): approach ms, lift ms, hold ms.

## What to report back to Ron for D-482

D-482 is Ron's open yes or no on pinch protection by a software time limit only (no magnet links). Send the filled-in results table and these points:

1. Hardware option used (A or B), supply voltage, trimmer setting. On option B say that the approach ran at the lift current.
2. Measured approach force and lift force on one plate against the 12 N and 48 N estimates, and the reading between the two tips.
3. Measured squeeze times against the limits (0.6 s approach, 1.3 s lift, 1.5 s hold) and the time from first motion to the object being free.
4. T8: whether a tripped time limit stopped the motion and reopened the plates, both times.
5. T9: whether STOP worked in all four phases.
6. T10: force left after a power cut and the hand force to open, against 3.3 N and 3.7 N, and what the can did.
7. T6: clean cycles out of 20 and every fault log line.
8. The owner's answer to "acceptable near hands?" from T7.
9. What the test does not show, stated plainly: the time limit does not detect a hand or a stall; a stalled motor pushes for the whole phase; there is no guard on the bench; no train ran (D-481); the forces are scale readings on one unit.
10. Any limit that had to be changed to make the cycle work, and why.
