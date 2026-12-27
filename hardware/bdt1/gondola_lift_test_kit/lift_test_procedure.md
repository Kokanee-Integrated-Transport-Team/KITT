# Gondola wall lift: test procedure

Date: 2026-12-22, changed 2026-12-23 for lift v2. For the wall lift of `../wall_lift_v2/` (8 mm lead screw, motor at the bottom, owner's cart with its wheels inside the channel) and the script `gondola_lift_test.py` in this folder.

Nothing here has been built or run. Every speed, force, current and time is a model estimate until the results table is filled in. (est.) marks an estimate.

Do the tests on the bench stand (`../wall_lift_bench_stand/README.md`): rail upright on a 2x6 and a plywood foot, about 5 kg of ballast each side, STOP button in its holder. Parts P, D and T1 to T3 can be done with the stand lying on its back on a table. T4 with a can and everything from T5 on need it upright: gravity is the load.

After the lift is moved to the wall, repeat D1 to D4, T1, T2, T3 and one cycle.

## Rules

1. No hand in the C-beam, on the screw or the coupling, or under the gondola while the driver is on. The stall force on an end pad is about 108 N at 0.5 A and about 306 N at the full 2.0 A (est.).
2. The STOP button must be within reach before the motor is powered. On the stand, the ballast is on the foot before the lift is run upright.
3. STOP turns the step pulses and the driver off. The lead 8 screw is not self-locking by the project calculation (est.), so the gondola may then creep down. Until the drop test (T5) passes, keep clear of the space under the gondola after a STOP.
   With a can in the gondola the driver stays on at the hold current. The driver is turned off on purpose in one case only: empty gondola at the top position, on the magnet catch. Test T5 is the exception.
4. Keep the driver current low. Set it before the first move (P6).
5. Stop at the first surprise and write it down.
6. The script is run from Thonny with Run. It is not saved on a board as `main.py`. The elevator firmware is not changed.
7. Option A (Rev H): the PC is connected through an inline USB isolator whenever 24 V is on (Rev H README).

Positions are in mm below the top position. 0 is the top, 1350 is the pick-up. On the bench stand the gondola foot is about 134 above the foot board at the pick-up.

## Script keys

In Thonny type the key, then Enter. Any key stops a move.

| Key | Does |
|---|---|
| x or space | STOP: pulses off, driver off |
| g | Recover after STOP or a fault: homes to the top |
| s, w | Status; watch the inputs |
| q | Direction check, 5 mm down and back |
| 0 | Home to the top switch |
| j, k | Jog 1 mm down, 1 mm up |
| J, K | Jog 20 mm down, 20 mm up |
| d, u | Down to the pick-up; up to the top |
| e | At the pick-up: wait for the can to be taken (beam clear for the hold time) |
| 1 | One delivery cycle |
| n, m | N cycles with a 3 s pause; N cycles with Enter before each |
| t | Go to a typed position (travel test) |
| v | Speed test at a typed speed |
| z | Drop test: driver off for 60 s, then measure how far the gondola moved |
| p | Lamp test |
| b, f, c | Can checks on or off; fault log; clear counts and log |

## Part 1. First power-up checks

Motor unplugged for P1 to P5.

| Step | Do | Pass | Fail |
|---|---|---|---|
| P1 | Set `BOARD`, `MOTOR_END` and the `USE_` flags at the top of the script to what is fitted. Run it | The key list prints. No error | Any error: note the text |
| P2 | Key w. Press the top switch lever by hand, then the bottom one | "top switch" changes to True for the top switch only, "bottom switch" for the bottom one only | No change, or the wrong one changes (leads swapped) |
| P3 | Key w. Pull each switch plug in turn | The input reads False (not made) | Reads True with the wire off |
| P4 | Key w. Press the STOP button; pull its plug | STOP reads True in both cases. Key 0 is refused while it is open | STOP reads False with the loop open |
| P5 | Beams, if fitted: key w, block each beam with a card. Then put a can in the gondola at each stop | That beam changes to True when blocked, and with the can in. False with the gondola empty | Reads the other way round: change `BLOCKED` to 1. Blocked by the empty gondola: move the bracket |
| P6 | Driver current, supply off. Option A: set the TMC2209 Vref trimmer for about 0.5 A RMS (est. design value) by the driver's own data sheet. Option B: turn the A4988 trimmer to a low setting. Plug in the motor, supply on | With the script at the menu and no key pressed yet, the screw turns by hand at the coupling (driver off) | Screw stiff at the start: the enable line is wrong. Option B: check the 10 k resistor |
| P6a | Mechanical, driver off: 2 rubber pads at each end; collar and coupler screws tight; screw can be lifted about 0.5 and no more; magnet catch screw hangs free in the nose; push each switch lever through the plate path by hand | All in place. Turning the coupling by hand moves the cart with no tight spot | Tight spot: wheel preload, or a bracket pulling the rail out of straight |
| P7 | Lamps, if fitted: key p | Dim blue, white, green, red, off, on both lamps | Wrong colours (strip colour order) or one lamp dark |

## Part 2. Direction check first

Do this before key 0. With the direction wrong, homing drives the gondola down.

| Step | Do | Pass | Fail |
|---|---|---|---|
| D1 | Driver off. Turn the coupling by hand (motor cover off, coupler reached through the open front of the bottom mount) until the cart is in mid travel, at least 50 from either end | Both switches read False (key s) | |
| D2 | Key q, watching the cart | The cart moves 5 down, then 5 back up | Moves up first: set `DOWN_DIR = 0`, run the script again, repeat D2. No motion: coupling screws, motor plug, current too low |
| D3 | Key j five times, key k five times | 1 mm down each time, then back. Smooth, no knock | Noise, a stall, or uneven steps |
| D4 | Mark the cart position on the rail. Key J, then measure | 20 mm, within 0.5 | About 10 or 40: the microstep setting is not 1/16. Check MS1 to MS3 (option B) and `MICROSTEPS` |

Write down `DOWN_DIR` and `MOTOR_END`.

## Part 3. Test runs, in order

### T1. Homing

1. Cart in mid travel. Key 0.
2. Jog down about 100 (key J five times). Key 0 again.
3. Key 0 with the cart already at the top.

- Pass: each time the cart runs up at 10 mm/s, stops on the top switch, backs off 3 and the screen shows "home: top switch found". A click from the magnet catch near the top is normal. The cart does not touch the top pad. The three top positions agree within 0.5 (mark on the rail).
- Fail: the cart reaches the pad; "top switch not found"; "bottom switch made" (direction wrong); the positions differ.
- Record: distance from the cart plate top edge to the top pad at the top position (model 6: 3 of back-off and 3 of over-travel after the switch trips).
- Then set the top position: the gondola floor must line up with the unloader ramp. Move the top switch in its slot (3 each way), home again, repeat. On the bench there is no ramp: leave the switch in mid slot and do this step on the wall. The top position is set by the track, which is why the design homes to the top.
- Then set the magnet catch: with the gondola at the top position, turn the M4 nyloc nut until the magnet has lifted the screw about 0.5 off its washer. Run key J, then key 0: the magnet lets go on the way down and catches again.

### T2. Soft limits and the bottom switch

1. Key 0. Key K at the top.
2. Key t, 1340. Then key j until the screen says the soft limit is reached (1351).
3. Look at the bottom switch.

- Pass: the jog up at the top is refused. At 1351 the bottom switch is not made and the cart is clear of the bottom pad. Model: the switch trips at about 1353, the pad is at 1356.
- Fail: bottom switch fault on the way down (the switch is set too high, or the travel is longer than the rail allows).
- Record: gap from the plate bottom edge to the bottom pad at 1350, and the count at which the bottom switch trips (push the lever by hand with a rule beside it; do not drive into it).

### T3. Travel calibration

1. Key 0. Mark the rail at the cart plate top edge.
2. Key t, 1000. Mark the rail again. Measure between the marks with the tape.
3. Key t, 1350. Measure from the first mark.
4. Key u. The screen shows the top switch offset.

- Pass: 1000 measures 998 to 1002 and 1350 measures 1348 to 1352. Top switch offset within 2.0. The lead of the screw is 8 mm per turn, so a large error means a wrong `MICROSTEPS` or `LEAD_MM`, not a small correction.
- Fail: more than 2 out. If the error is the same proportion at both points, set `MM_CAL` = measured mm divided by commanded mm and repeat. If the offset on the way back is large, steps were lost: lower the speed (T4) and repeat.
- Record: both measurements, `MM_CAL`, the pick-up height of the gondola floor above the floor. On the wall: model 1061, the owner's range is 0.9 to 1.2 m. On the bench stand it is about 204 and only the travel matters.

### T4. Speed finding

Empty gondola first, then with a full can. Key v runs 200 down slowly and back up at the typed speed, then 200 down at the typed speed and back slowly. After each leg it compares the distance to the top switch with the count. Lost steps show as "STEPS LOST". Listen as well: a stall is a buzz or a knock, and whip of the long screw is a rattle in the channel.

1. Key v at 10, 15, 20, 25, 30 and 34 mm/s. Stop at the first speed that is not clean or that sounds wrong.
2. Repeat the highest clean speed and the one below it with a full can in the gondola.
3. Set `RUN_MM_S` to 70 percent of the highest clean speed with the full can. Do not set it above 30: that is 225 rpm, 69 percent of the estimated whip speed of the screw (327 rpm, 43.6 mm/s, est.), and the script refuses anything above 34.
4. Key 0, then key 1 with the can checks off (key b) for one full travel at the new speed.

- Pass: a clean speed of 20 mm/s or more with a full can, and a full travel with a top switch offset within 2.0.
- Fail: stalls at 15 mm/s or less. Check the current (P6), the two nut block screws, the wheel preload and the screw for a bend before raising the current.
- Record: highest clean speed empty and full, the speed set, the time top to pick-up (46 s at 30 mm/s with the ramps, 68 s at 20 mm/s).
- After the lift has run clean at 30, the wall lift README allows `RUN_MM_S` 34 (about 40 s) if the screw shows no whip.
- If the ramp is the problem (stall at the start of a move only): lower `ACCEL_MM_S2` from 40 to 20 and repeat.
- The time limits follow `RUN_MM_S` by themselves (`T_DOWN_MS`, `T_UP_MS`).

### T5. Drop test and magnet catch, driver off

This test decides whether a full can may stay on the lift when the power fails. Rail upright, ballast on the foot, cord tied. Nothing and nobody under the gondola, hands off the screw and coupling.

Put a cushion about 180 high (a box with folded towels) on the foot board under the gondola, in front of the rail, clear of the screw. It catches the gondola about 45 above the pick-up position, before the stop pads. On the wall, stand it on a stool. **Take it away before any run to the pick-up (keys d, 1, n, m).**

Part A, full can:

1. Full can in the gondola. Key 0, then key t, 1000. This is the short fall, so it comes first.
2. Key z. The driver goes off for 60 s. Tap the rail with a knuckle a few times, at the cart and above it.
3. The script then returns to the top switch and reports how far the gondola moved.
4. Only if step 3 held: repeat at 300 (key t, 300, key z).
5. Repeat step 4, and pull the motor supply plug in place of key z. Watch for 60 s. Supply on, key g. Do this once more with the plug pulled while the gondola is moving down at about 300 to 500.

Part B, empty gondola on the magnet catch:

6. Can out. Key 0. The magnet is on the screw head. Mark the rail at the plate top edge. Key x: the driver goes off (the script refuses key z at the top position). Wait 60 s with taps, look at the mark, then key g.
7. Key t, 300, key z: empty gondola without the magnet.
8. Pull test, supply off, gondola at the top: hook the scale under the gondola and pull straight down until the magnet lets go. Hold the coupling so that the screw does not turn. If the nut stops the cart first, test the magnet and the screw head by themselves on the scale before they are glued.

- Estimate for the full can: back-drive torque 4.9 to 6.3 mN.m against about 20 mN.m (15 detent plus 5 friction, both assumed): margin 3.2 to 4.0, so it should hold. On friction alone the margin is 0.8 to 1.0. With no detent at all the gondola could reach about 0.58 m/s over the full travel; that is not acceptable for the nut and the stop posts.
- Estimate for the empty gondola: margin 6.9 to 8.7 without the magnet. The magnet holds 6 to 9 N against 3.33 N of weight.
- Pass, part A: moved 2.0 or less in 60 s every time, taps included ("HELD"). With the plug pulled during a move, it stops within a few mm and stays (est.).
- Pass, part B: moved 2.0 or less, and a magnet pull of 5 N (0.5 kg) or more.
- Fail, part A: any creep over 2.0, or a run to the cushion. Stop testing with a can. Fallbacks in the lift v2 README: the 4 mm lead screw and nut block (90 s each way), or a relay that shorts the motor windings when the supply drops.
- Fail, part B: an 8 x 5 magnet without the printed spacer. The nut setting stays the same.
- `DRIVER_ON_AT_REST` stays True after a pass as well. The script has one setting for all positions and does not know if a can is aboard. Lift v2 allows the driver off only with an empty gondola at the top position; that rule belongs in the final firmware.
- Record: mm moved at each position, with and without the can, what the taps did, and the magnet pull.

### T6. Hold current and motor heat

`DRIVER_ON_AT_REST = True`. Full can in the gondola, cushion in place. Key 0, key t, 700, mark the rail at the plate edge, then leave it for 15 min.

Design values (est.): run 0.5 A RMS, homing 0.3 A, hold about 0.15 A (`IHOLD = 9`, trimmer at 0.5 A). The hold current gives about 63 mN.m against 4.9 to 6.3 of back-drive. Option B has one current for everything, set by the trimmer.

- Pass: the plate has not left the mark (0.5 or less), also after a few taps; motor case 60 C or less (est. limit for the printed ASA mount and cover, with the motor cover on); the driver is not in thermal cut-out.
- Fail, it moves: option A, raise `IHOLD` in steps of 3 and repeat. Option B, raise the trimmer a little.
- Fail, too hot: option A, lower `IHOLD`, not below 6, and repeat the mark check. Option B, lower the trimmer and repeat T4 at the run speed. Do not turn the driver off with a can aboard.
- Record: movement, motor temperature, room temperature, option, `IHOLD`.

### T7. Twenty cycles

Cushion of T5 taken away. Full can in the gondola, can checks off (key b), so the can rides down and up each time. Key n, 20. Then key f.

- Pass: 20 of 20 clean; fault log empty; no "steps lost" note; every top switch offset within 2.0; coupling screws, the lock collar and the nut block screws tight afterwards; magnet still tight in the hanger; motor 60 C or less.
- Fail: any failed cycle, a growing offset (slipping coupling), a loose collar.
- Record: clean count, largest top switch offset, cycle time, motor temperature, fault log lines.
- Time: about 100 s a cycle at 30 mm/s, about 35 min for 20.

### T8. Can taken logic and the hold time

Both beams fitted, `USE_BEAM_TOP` and `USE_BEAM_PICK` True, can checks on. Stopwatch ready.

1. Key 0. The screen must not say the top beam is blocked. Key 1, then put a full can in the gondola at the top within 30 s. The gondola goes down, lamps white, then green at the pick-up.
2. Take the can and start the stopwatch. Do not put anything in the beam.
3. Repeat. This time take the can, put it back after 3 s, take it again 3 s later.
4. Repeat. Take the can and hold a hand in the gondola for 8 s.

- Pass: in 2, the gondola starts back 5.0 s after the can leaves (4.5 to 5.5 by stopwatch) and the lamps go dim blue. In 3, the screen says "the count starts again" and the gondola leaves 5 s after the second take. In 4, the gondola waits until 5 s after the hand is out. The gondola never moves with a hand in the beam.
- Fail: gondola leaves early, or never leaves with the beam clear (beam flicker: look with key w).
- Record: the three times. Whether 5 s feels right: `CLEAR_HOLD_MS` is the owner's number.

### T9. Top beam check

1. Run a cycle as in T8. As soon as the lamps go blue and the gondola starts up, put the can back in the gondola.
2. When the gondola is at the top with the can in it, press 1.
3. Take the can out at the top. Wait 2 s. Press 1 and put a can in.

- Pass: 1 ends with "TOP NOT CLEAR" in the log. 2 is refused, nothing moves. 3: the screen says "top beam clear", and the cycle runs.
- Fail: the gondola takes the same can down again without the top having been clear.

### T10. Fault tests

Do each once. After each, key f to see the log line, then key g.

| Test | Do | Pass |
|---|---|---|
| F1 Move time limit | Set `T_DOWN_MS = 5000` at the top of the script, run it, key 0, key 1 (can checks off) | "TIME LIMIT" after 5 s, motion stops at about 140, lamps red, keys refused until g. Put the line back afterwards |
| F2 Bottom switch hit unexpectedly | Key 0, key d. On the way down press the bottom switch lever by hand with a stick | Motion stops at once, "BOTTOM SWITCH made", position unknown, g homes |
| F3 Top switch on the way down | Key 0, key d. After 100 of travel press the top switch lever with a stick | Motion stops, "top switch made ... while moving down" |
| F4 Can present when it should not be | Gondola at the top, beams on. Hold a card in the pick-up beam, key 1 | "PICK-UP BEAM BLOCKED", nothing moves |
| F5 No can | Beams on, gondola empty, key 1, wait 30 s | "NO CAN", nothing moves |
| F6 Can not taken | Set `T_TAKE_MS = 20000`, run, key 0, key 1, put a can in, leave it at the pick-up | After 20 s: "CAN NOT TAKEN", the gondola stays down, lamps stay green. Key g is refused while the can is in. Take the can, key g: the gondola returns. Put the line back afterwards |
| F7 Can gone on the way | Key 1 with a can, and take the can out by hand as the gondola passes (driver on: use a stick or cut the top beam only, do not reach in). Or skip and note it | "CAN NOT SEEN at the pick-up", gondola stays down, lamps red |
| F8 STOP while moving | Key d, press the STOP button mid travel. Repeat with key x, and once on the way up | Motion stops at once, driver off, state STOPPED. Watch for creep. Key g is refused while the button is open, then homes |
| F9 Top switch lead off | Pull the top switch plug with the cart 50 below the top. Key 0. Hand on the STOP button | The cart reaches the two top pads and the motor stalls there (about 65 N at the homing current, est.; more on option B). Press STOP: do not wait. The script would stop only after 1370 of commanded travel (about 2 min). This is a known gap: see the README |
| F10 Lost steps | Key 0, key t, 500. Key x (STOP). Turn the coupling one turn by hand. Key g | Homing finds the top again. Then key 1: clean |

## Results table

| Test | Date | Option (A or B) | Result (pass or fail) | Numbers | Notes |
|---|---|---|---|---|---|
| P1 to P7 first power-up | | | | BLOCKED = ; Vref: V; supply: V | |
| D1 to D4 direction | | | | DOWN_DIR = ; MOTOR_END = ; 20 mm jog measured: mm | |
| T1 homing | | | | three top positions within: mm; plate to top pad: mm | |
| T2 soft limits, bottom switch | | | | gap to bottom pad at 1350: mm; bottom switch trips at: mm | |
| T3 travel | | | | 1000 measured: mm; 1350 measured: mm; MM_CAL = | |
| T3 pick-up height (on the wall) | | | | gondola floor above the floor: mm | |
| T4 speed, empty | | | | highest clean: mm/s | |
| T4 speed, full can | | | | highest clean: mm/s; RUN_MM_S set to: ; ACCEL_MM_S2: | |
| T4 full travel time | | | | down: s; up: s | |
| T5 drop test at 1000, full can | | | | moved: mm in 60 s | |
| T5 drop test at 300, full can | | | | moved: mm in 60 s | |
| T5 supply pulled, standing and moving | | | | moved: mm; mm | |
| T5 empty at the top on the magnet; empty at 300 | | | | moved: mm; mm | |
| T5 magnet pull | | | | N | |
| T6 hold and heat | | | | moved: mm in 15 min; motor: C; room: C; IHOLD = | |
| T7 twenty cycles | | | | of 20; largest offset: mm; motor: C | |
| T8 hold time | | | | leave after take: s; after put back: s; with hand: s | |
| T9 top beam check | | | | | |
| T10 F1 to F10 | | | | of 10; which failed: | |

Values in use when the tests were run (fill in if changed): RUN_MM_S, ACCEL_MM_S2, CLEAR_HOLD_MS, T_TAKE_MS, IRUN and trimmer setting.
