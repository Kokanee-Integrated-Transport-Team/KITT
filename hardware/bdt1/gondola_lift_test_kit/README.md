# Gondola wall lift test kit

Date: 2026-12-22. Hardware list, procedure and wiring sheet changed 2026-12-23 for lift v2 (see the next section). Bench and commissioning test kit for the gondola wall lift (C-beam 40 x 80 x 1500 on the wall, 8 mm lead screw, NEMA 17): test script, wiring sheet, hardware list for the lift electrics and test procedure. It follows the structure, keys, STOP handling, hardware options and pins of `../bdt1_bench_test_kit/`.

Nothing here has been run on hardware. No file outside this folder was changed. The elevator firmware is not touched.

## Lift v2, 2026-12-23

The lift is now `../wall_lift_v2/`; the bench stand is `../wall_lift_bench_stand/`. The script was not changed. Every value in it that moves the lift matches lift v2: lead 8, 400 steps per mm, 30 / 10 / 8 / 2 mm/s, ramp 40, limit 34, travel 1350, switch and pad positions, time limits, currents, motor at the bottom. The tables below that name `wall_lift/README.md` are the original sources from v1; where they differ, lift v2 applies.

What no longer matches in the script (comments and one rule):

| Line | Script | Lift v2 |
|---|---|---|
| Whip speed in the comments of `RUN_MM_S` and `SPEED_LIMIT_MM_S` | 320 rpm, 42.7 mm/s; 30 mm/s is 70 percent and 34 is 80 percent | 327 rpm, 43.6 mm/s (est.); 69 and 78 percent |
| `DRIVER_ON_AT_REST` comment | May be set to False after the drop test | Stays True. Driver off only with an empty gondola at the top, on the magnet catch. The script has no such rule |
| Key z (drop test) | Refused at the top position | The magnet catch is tested with key x instead (T5 part B) |
| `MOTOR_END` and mechanics comments | `wall_lift` | `wall_lift_v2` |

Back-drive torque in this README (7.1 mN.m, margin 2.8) is the v1 figure; lift v2 gives 4.9 to 6.3 mN.m and a margin of 3.2 to 4.0 (est.). The lead 2 fallback is withdrawn; use lead 4.

## Files

| File | What |
|---|---|
| `gondola_lift_test.py` | MicroPython test script, one file, single key menu. Run from Thonny. Not saved on a board as `main.py` |
| `wiring_lift.png` | Wiring for both hardware options, letter paper, portrait |
| `hardware_list.md` | Everything for the lift test: lift parts, magnet catch, bench stand, switches, beams, lamps, STOP, controller. On hand or to buy per the project files |
| `lift_test_procedure.md` | First power-up, direction check, homing, travel calibration, speed finding, drop test, 20 cycles, can-taken logic, fault tests, results table |
| `sim_lift_test.py`, `sim_result.txt` | Desktop mock (fake pins, fake PWM, fake clock, simple plant) and its output: 26 cases |
| `draw_wiring_lift.py` | Draws the wiring sheet. `py -B draw_wiring_lift.py` |

## What was read from the project, and what was assumed

| Item | Value | Source |
|---|---|---|
| Screw | T8, 4 start, 2 mm pitch, 8 mm lead: 8 mm of travel per turn | `wall_lift/README.md`, `lift_design.py` (`LEAD = 8.0`), buy list |
| Travel | 1350 from the top position to the pick-up. Rail used 1491 of 1500 | `wall_lift/README.md` |
| Pick-up height | Gondola floor 1060, can centre 1094 above the floor | `wall_lift/README.md` (owner's range 0.9 to 1.2 m) |
| Switches | Top switch = home, back off 3. Bottom switch = over-travel, trips about 3 below the pick-up. Pads 6 past each position | `wall_lift/README.md` |
| Speed | 225 rpm = 30 mm/s, about 46 s each way. 70 percent of the estimated whip speed (320 rpm) | `wall_lift/README.md` (est.) |
| Currents | Run 0.5 A RMS, homing 0.3 A RMS, hold about 30 percent | `wall_lift/README.md` (est.) |
| Power off | Lead 8 is NOT self-locking: lead angle 20.0 degrees, friction angle 8.8 degrees. Hold depends on an assumed motor detent torque of 15 mN.m | `wall_lift/README.md`, `wall_lift_motor_top/README.md` (est., not verified) |
| Motor end | Bottom in the current design (`wall_lift`). Top is a study (`wall_lift_motor_top`) | Assumed bottom. `MOTOR_END` and `DOWN_DIR` are config values |
| Beams | One IR pair at the top stop and one at the pick-up stop, beam along the can axis, clear with an empty gondola, blocked by the can. Nothing on the gondola | `sensor_on_cbeam_print/README.md` |
| Lamps | White lamp on each pick-up bracket, 3 addressable LEDs each, cut from the elevator strip. The two can share one data line. No lamps at the top | `sensor_on_cbeam_print/README.md`, BOM. WS2812 type is taken from the elevator scripts, which drive that strip with `neopixel` |
| Lamp states | Dim blue idle, white moving down, green when the can is ready (pulsing at 0.8 s), dim blue again on the way back up | `full_animation_v2/README.md` ("as asked" for blue on the return). `WHITE_ON_RETURN = True` gives white both ways |
| Can taken | Pick-up beam clear for 5 s, then return | `full_animation/README.md` ("5 s clear count"), owner's brief |
| Cart | Not used by the script. The cart mount is being reworked | |

## Why it homes to the top

The top stop has to line up with the unloader ramp and is fixed by the track, so the accurate end is the top. The pick-up height is not critical. The wall lift README makes the same choice (top switch on IN1 = home). The gondola is re-referenced on the top switch at the end of every cycle, and the distance to the switch is compared with the count: that comparison is how lost steps are found.

## Hardware options and pin tables

Set `BOARD` at the top of the script.

### Option A: `BOARD = "REVH"`

| Function | GPIO | Rev H connector | Note |
|---|---|---|---|
| STEP, DIR, EN | 6, 5, 4 | driver socket | EN active low, 10 k pull-up on the board. STEP is a PWM output |
| TMC2209 UART | 43 | through 1 k | Write only. No read back |
| Top limit switch (home) | 13 | J21 IN1 | Normally open to GND |
| Bottom limit switch (over-travel) | 12 | J22 IN2 | Normally open to GND |
| Light beam, top stop (optional) | 10 | J24 IN4 | Sensor power from pin 1 after JP2 is bridged to 5V |
| Light beam, pick-up stop (optional) | 8 | J26 IN6 | 5 V and GND for the pair from J9 pins 1 and 3 |
| Pick-up lamps (optional) | 7 | J8 LED1 | 5 V, data, GND. Data through the board buffer and 330 ohm |
| STOP button | 44 | J6 | Closed to run. Open reads STOP |
| Motor | | J3 | Pads B1 B2 A1 A2 |
| Motor supply link | | J2 | Link or switch needed |
| Supply | | J1 | 24 V, 3 A or more |

### Option B: `BOARD = "BREADBOARD"`

| Function | GPIO | Wiring |
|---|---|---|
| STEP, DIR, ENABLE | 23, 22, 21 | To the A4988. 10 k from ENABLE to 3V3 |
| Top limit switch (home) | 19 | Normally open to GND |
| Bottom limit switch (over-travel) | 18 | Normally open to GND |
| Light beam, top stop (optional) | 4 | Receiver white. Reds to VIN (5 V), blacks to GND |
| Light beam, pick-up stop (optional) | 15 | Same |
| Pick-up lamps (optional) | 17 | Data through 330 ohm. 5 V from VIN, GND |
| STOP button | 5 | Normally closed contact between GPIO5 and 3V3 |
| A4988 | | VDD, MS1, MS2, MS3 to 3V3; RESET joined to SLEEP; VMOT 12 V through a 2 A fuse; 470 uF across VMOT and GND; all grounds joined |

### Differences from the unloader kit pins

| Pin (Rev H / breadboard) | Unloader kit | Lift kit |
|---|---|---|
| GP6, 5, 4 / 23, 22, 21 | STEP, DIR, EN | Same. STEP is driven by PWM here, by pin toggling there |
| GP13 / 19 | HOME switch, room plate | Top limit switch (home) |
| GP12 / 18 | HOME switch, wall plate | Bottom limit switch (over-travel) |
| GP10 / 4 | Light beam 1, over the car | Light beam, top stop |
| GP8 / 15 | Light beam 2, ramp end. 5 V from J8 pin 1 | Light beam, pick-up stop. 5 V from J9 pin 1, because J8 has the lamps |
| GP44 / 5 | STOP | Same |
| GP43 | TMC2209 UART | Same |
| GP11, GP9 / 17, 16 | IN switches (optional) | Not used on Rev H. GPIO17 is the lamp data on the breadboard; GPIO16 is not used |
| GP3 / 2 | OK output (J9 LED2, DevKit blue LED) | Not used. J9 is only a 5 V and GND tap |
| GP7 / 17 | Not used | New: pick-up lamps (J8 LED1 on Rev H) |

## Key numbers in the script

| Item | Value | Note |
|---|---|---|
| Steps per mm | 400.0 at 1/16 step (200 x 16 / 8) | Computed. The wall lift README quotes 200 at 1/8 step; Rev H is wired for 1/16 |
| Step rate | 12 000 steps per second at 30 mm/s | From the PWM output. The elevator script runs the same rate the same way |
| Travel | Top 0, pick-up 1350. Soft limits 0 and 1351. Top switch trips at -3, bottom switch at about 1353, pads at -6 and 1356 | Model, not measured |
| Speeds | Run 30 mm/s; homing 10; slow 8 (last 20 mm to the top switch, back-off, jog); start and end of every move 2 | (est.) Set by test T4 |
| Ramp | 40 mm/s2 up and down: 0 to 30 mm/s in about 0.7 s over about 11 mm | (est.) |
| Speed limit | 34 mm/s. Nothing is commanded faster | 80 percent of the estimated whip speed |
| Currents (TMC2209) | Run 31/31 of the trimmer setting; homing 18 (about 0.3 A if the trimmer is at 0.5 A); standstill 9 | (est.) |
| Time limits | Down 62 s; up 64 s; homing 160.7 s (whole travel at 10 mm/s). Jog, typed moves and the speed test: 1.5 times the nominal time plus 4 s | (est.) The first three follow `RUN_MM_S` and `HOME_MM_S` |
| Can seen | Beam blocked for 400 ms. At the pick-up within 2 s of arriving | (est.) |
| Hold time | Pick-up beam clear for 5000 ms without a break, then the gondola returns. A can put back restarts the count | Owner: about 5 s |
| Can not taken | 120 s, then: stay down, lamps green, fault logged | (est.) Owner's number wanted |
| Top clear | Top beam clear for 1000 ms before a new can is accepted | (est.) |
| Steps-lost note | Top switch found more than 2.0 from the count. More than 40 past the count: fault | (est.) |
| STOP and limit check | Every 2 ms in a move (0.06 mm at 30 mm/s), every 5 ms in a wait | Script |

## What the script does

1. Home (key 0): up at 10 mm/s and the homing current until the top switch trips, then 3 down. Position 0. If the bottom switch shows up while homing, the direction is wrong and it stops at once. If the top switch is made at the start it first backs down off it.
2. Down to the pick-up (key d): 1350 by count at the run speed with a ramp at both ends. A limit switch on the way is a fault.
3. Wait for can taken (key e, and inside a cycle): lamps green; the pick-up beam must first show the can (400 ms), then be clear for 5 s without a break.
4. Return (key u): run speed to 20 below the top, then 8 mm/s up to the top switch, back off 3. The distance to the switch is compared with the count.
5. Top beam check: after the return the top beam must be clear for 1 s. If it is blocked (the can was put back), the fault is logged and no cycle starts until the beam has been seen clear. A cycle then waits for the beam to be blocked for 400 ms (can in) before it moves.
6. One cycle (key 1), N cycles (keys n and m) with counts and a fault log of the last 40 (key f).
7. Faults: move time limit; limit switch made where it should not be; both switches made; top switch not found; pick-up beam blocked with the gondola at the top; can not seen at the pick-up; can not taken within the timeout (gondola stays down, lamps stay green, key g is refused until the can is gone); top not clear after the return; steps lost. Every fault stops the motion and latches until key g, except the can checks that refuse to start, which move nothing.
8. Tests: direction check (q), jog 1 and 20 mm (j, k, J, K), typed position (t), speed test (v), drop test (z), lamp test (p), input watch (w).
9. STOP: any key during a move or a wait, the STOP button, or Ctrl-C. Pulses off and driver off at once. The position is then not trusted and key g homes again.
10. Driver at rest: `DRIVER_ON_AT_REST = True` keeps the driver on between moves so the motor holds the gondola. Set it to False only after the drop test passes.

## Power off and the lead screw

The brief for this kit says a lead screw holds position with the driver off. The project's own calculation says the lead 8 screw does not self-lock: lead angle 20.0 degrees against a friction angle of 8.8 degrees (est.). The gondola is expected to stay put on the motor detent torque (back-drive 7.1 mN.m against an assumed 15 mN.m detent plus 5 mN.m friction, margin 2.8). The detent torque is not on the motor drawing. So:

1. The hold with the driver off is an estimate, not a property of the screw. Test T5 (key z) measures it with a full can, with taps on the rail and with the supply pulled.
2. STOP turns the driver off, as in the unloader kit and as the brief asks. With a can in the gondola this is the case T5 has to clear. The wall lift README states the other choice ("STOP cuts motion, the basket holds on the hold current"). See open question 1.
3. If T5 fails, the fallback in the wall lift README is a lead 4 or lead 2 screw and nut (15 or 7.5 mm/s at the same rpm). `LEAD_MM` is one line in the config.

## What is verified

1. Syntax: `py -m py_compile gondola_lift_test.py` passes (CPython 3.14).
2. Logic on a desktop mock, `py -B sim_lift_test.py`: 26 of 26 cases pass (`sim_result.txt`). Cases: home from 600 and a dry cycle (reaches 1350.0, returns to the top within 0.01, top speed 30.0 mm/s); STOP key on the way down and recovery; STOP button while homing and g refused while it is open; move time limit; normal delivery with beams and lamps (gondola leaves 5.00 s after the beam clears, lamp order white, blue, white, green, blue); can put back during the hold (count restarts); can not taken (stays down, green, g refused until taken); can put back as the gondola leaves (top not clear, next cycle refused, accepted after the beam clears); wrong direction; bottom switch hit on the way down; stall going up found as lost steps, and the speed test telling 30 from 20 mm/s on that plant; top switch lead broken; top switch stuck; pick-up beam blocked at the start; no can; can gone on the way down; option B through the menu, 3 cycles; soft limits; jog before homing stops on the switch; drop test on a plant that holds and one that creeps; both switches made; STOP loop open at the start; coupling loose; a move with no ramp stalls the mock motor and the ramped one does not.
3. The wiring sheet was looked at after drawing. One overlapping label (GPIO17 on GPIO15) and a footer that ran off the page were fixed.

## What is not verified

1. MicroPython on a board is untested. The script has not run on an ESP32, with a driver, a motor or the lift.
2. Step pulses from `PWM` with the rate changed every 10 ms, and the distance counted from the rate over time. The elevator script does this on the DevKit; it is not tried on the ESP32-S3-Zero, and the count has no feedback. T3 measures the error. The mock gives 0.01 mm over 1350, which says nothing about a real board.
3. Whether the motor starts at 2 mm/s and ramps at 40 mm/s2 without a stall, and every speed and current: estimates until T4.
4. Hold with the driver off: see above. Not tested.
5. A broken top switch lead reads "not made". Homing then runs the cart onto the top pad and the motor stalls there until 1370 of travel has been commanded: up to about 137 s at the homing current (65 N est. on Rev H; the full trimmer current on the A4988). The mock shows 127 s from 100 below the top. Rev H has no stall signal (no DIAG net). Options are in open question 4.
6. TMC2209 current writes cannot be read back on Rev H. If they do not arrive, homing and standstill run at the trimmer current.
7. Break-beam polarity (`BLOCKED = 0`), range across 156 and stray light from the lamps into the receiver. Key w shows the first.
8. The lamps: strip type and colour order (taken as WS2812 from the elevator scripts), and 3.3 V data straight from the DevKit pin on option B.
9. The beams are read only with the gondola standing at a stop. What a beam reads while the gondola end wall passes it is not used and not tested.
10. Rev H pin facts are from its netlist; the board is not built. Not checked: UART1 transmit on GP43, PWM on GP6, the `neopixel` module on GP7.
11. Option B: GPIO5 and GPIO15 are boot strapping pins (as in the unloader kit). Script size is 48 kB (the unloader script is 41 kB); the largest script known to run on the DevKit is about 28 kB. A MemoryError in Thonny on option B is likely enough to plan for: a copy without the comments and the optional tests can be made.
12. The hardware watchdog option is off and not tried.
13. The mock plant is simple: switches at their model positions, pads, an optional stall, creep and a pull-in limit. It has no forces, no whip and no real timing.

## Assumptions

1. Motor at the bottom, shaft up (current design). `DOWN_DIR = 1` is a guess either way; key q settles it.
2. One board for the lift alone (Rev H "board B" in the electronics README, or the breadboard).
3. The two limit switches are fitted. The script does not run without them. Beams and lamps are optional and off in the config.
4. The top beam is read as "can in the gondola at the top". On the bench the can is put in by hand; in the real system the unloader rolls it in. The link to the unloader is not in this script.
5. With the can checks off, or with no pick-up beam, a cycle waits 3 s at the pick-up and returns.
6. Fault lamp colour is red. The owner has set blue, white and green only.
7. A hand in the gondola is taken to block the beam like a can. Not checked on the geometry.

## Open questions

1. STOP with a can in the gondola: driver off (as written, same as the unloader kit), or motion off with the driver left on to hold? The answer depends on T5. A config flag can be added.
2. Lamps on the way back up: dim blue (as recorded in the animation README) or white (as in the brief for this kit)? `WHITE_ON_RETURN` is set to blue.
3. How long may a can wait before "not taken" is reported? 120 s is a first guess. And is 5 s the hold time to keep?
4. Broken top switch lead (item 5 above). Choices: wire the limit switches normally closed so that an open lead reads as made and stops the move; or shorten the homing travel limit when the last position was known; or accept it for the bench with a hand on STOP. Which one?
5. Motor end: bottom or top? Only `DOWN_DIR` and the lead lengths change.
6. Where is the lift board: in the Glacier Station bay (top) or near the pick-up? This sets every lead length in `hardware_list.md`.
7. Does the Rev H rule "no motor until the missed-heartbeat stop is merged" cover this script on a Rev H board? The same question is open in the unloader kit.
8. Should a can that is not seen at the pick-up leave the gondola down (as written) or send it back up?
9. Motor label, 24 V supply, USB isolator and a normally closed STOP button: on hand or not (same as the unloader kit).
10. One breadboard setup: the unloader test and the lift test cannot share it at the same time. Which is first?
