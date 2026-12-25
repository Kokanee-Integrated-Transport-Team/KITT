# Glacier Station bench test kit

Date: 2026-12-22. Everything except the printed parts that is needed to bench test the Glacier Station train can unloader (layout P3): test script, wiring sheet, hardware list and test procedure.

Nothing here has been run on hardware. The printed set is `../bdt1_bench/`. No file outside this folder was changed. The elevator firmware, its speeds, limits and STOP logic are not touched.

Bench only: no train running, no track power (D-481). The pinch control tested here is the owner's choice of a software time limit only; Ron's yes or no on it is D-482.

## Files

| File | What |
|---|---|
| `unloader_bench_test.py` | MicroPython test script, one file, single key menu. Run from Thonny. Not saved on a board as `main.py` |
| `wiring_bench.png` | Wiring for both hardware options, letter paper, portrait |
| `hardware_list.md` | Every non-printed part, with "on hand" where the project says so, and project prices in $CAD |
| `bench_test_procedure.md` | Assembly with the gauges, first power-up checks, test runs T1 to T11 with pass and fail limits, results table, what to report to Ron for D-482 |
| `sim_bench_test.py`, `sim_result.txt` | Desktop mock (fake pins, fake clock, simple plant) and its output: 15 cases |
| `draw_wiring_bench.py` | Draws the wiring sheet. `py -B draw_wiring_bench.py` |

## Hardware options and pin tables

Set `BOARD` at the top of the script.

### Option A: `BOARD = "REVH"` (Rev H board, ordered, 25 to 30 days)

ESP32-S3-Zero, TMC2209 V1.3, 24 V. Pins from the Rev H netlist `board.py`; they are the pins `lifter_test_p3.py` uses.

| Function | GPIO | Rev H connector | Note |
|---|---|---|---|
| STEP, DIR, EN | 6, 5, 4 | driver socket | EN active low, 10 k pull-up on the board |
| TMC2209 UART | 43 | through 1 k | Write only. No read back |
| HOME switch, room plate | 13 | J21 IN1 | Normally open to GND |
| HOME switch, wall plate | 12 | J22 IN2 | Normally open to GND |
| IN switch, room (optional) | 11 | J23 IN3 | |
| IN switch, wall (optional) | 9 | J25 IN5 | Only after JP3 is cut 1-2 and bridged 2-3 |
| Light beam 1 (optional) | 10 | J24 IN4 | Sensor power from pin 1 after JP2 is bridged to 5V |
| Light beam 2 (optional) | 8 | J26 IN6 | 5 V for the pair from J8 pin 1 |
| STOP button | 44 | J6 | Closed to run. Open reads STOP |
| OK output | 3 | J9 LED2 | On with the plates HOME and idle. Indicator only |
| Motor | | J3 | Pads B1 B2 A1 A2 |
| Motor supply link | | J2 | Link or switch needed |
| Supply | | J1 | 24 V, 3 A or more |

### Option B: `BOARD = "BREADBOARD"` (on hand now)

30 pin ESP32-WROOM-32 DevKit and A4988 on the breadboard at 12 V: the setup of `firmware/beer_elevator_test_python/motor_test_breadboard.py`, with the same STEP, DIR, ENABLE and switch pins.

| Function | GPIO | Wiring |
|---|---|---|
| STEP, DIR, ENABLE | 23, 22, 21 | To the A4988. New: 10 k from ENABLE to 3V3 |
| HOME switch, room plate | 19 | Normally open to GND |
| HOME switch, wall plate | 18 | Normally open to GND |
| IN switch, room (optional) | 17 | Normally open to GND |
| IN switch, wall (optional) | 16 | Normally open to GND |
| Light beam 1 (optional) | 4 | Receiver white. Reds to VIN (5 V), blacks to GND |
| Light beam 2 (optional) | 15 | Same |
| STOP button | 5 | Normally closed contact between GPIO5 and 3V3 |
| OK light | 2 | The blue LED on most DevKits |
| A4988 | | VDD, MS1, MS2, MS3 to 3V3; RESET joined to SLEEP; VMOT 12 V through a 2 A fuse; 470 uF across VMOT and GND; all grounds joined |

Differences that matter on option B:

1. The A4988 has one current, set by its trimmer. The approach is as strong as the lift. The two-stage force (12 N, then 48 N) cannot be tested on it.
2. With a 2 A motor the A4988 will most likely not reach the 48 N estimate (est.). The lift needs about 5.5 to 10.8 N at the pinion (model), so the test can still run.
3. 12 V in place of 24 V. At these step rates (970 and 1940 steps per second) the force is taken as the same (est., not measured).

## Key numbers used

| Item | Value | Source |
|---|---|---|
| Pinion and rack | 14 teeth, module 1.5: 65.97 mm of travel per turn | P3 model |
| Steps per mm | 48.50 at 1/16 step (200 x 16 / 65.97) | Computed |
| Travel | HOME 0; HOME switches open at 1.0; approach ends at 8.5; can touched at 11.0; roll-over at 27.2; CLOSED 29.5; never past 30.5; hard stops at -2.0 and 31.0 | P3 model, not measured |
| Speeds | approach 20, lift 20, open 40, slow 10 mm/s | P3 script, not run |
| Currents (TMC2209) | lift 31/31 of the trimmer setting, about 48 N (est.); approach, hold and opening 7, about 12 N (est.) | P3 script |
| Time limits | home 6000 ms; approach 600; lift 1300; hold 1500; release 800; open 2500; reopen after a fault 6000 | (est.) First values from the pinch study: 0.5 s, 1.1 s and 1.5 s plus a margin |
| Hold in a cycle | 1000 ms with no can sensor; with beams, until the can is seen, 1400 ms at most | (est.) |
| Driver on at the menu | 5000 ms at most without a key, then the plates open by themselves | (est.) Bench value for single phase keys |
| STOP and limit check | every 16 steps (0.33 mm, about 17 ms at 20 mm/s) | Script |

## What the script does

1. Home open. The design homes to a switch: one HOME switch on each plate, made from 2.5 behind HOME to 1.0 past it. The script opens slowly at the low current until every fitted HOME switch is made, then 1.0 more. It never closes the plates to find HOME. With both HOME flags off it drives against the hard stop at the low current instead and steps 2.0 back in; on the A4988 there is no low current, so turn the trimmer down for that.
2. Close to approach (low current, to travel 8.5, counted from where the HOME switch opens), lift (lift current, to 29.5), hold, release (3.0 back, slowly), open (to HOME, driver off).
3. Watchdog. Each phase has a time limit. Past the limit in approach, lift, hold or release, stepping stops, the plates reopen slowly at the low current, the driver turns off and the fault latches until key g. Past the limit while opening, the driver turns off and the script reports PLATES NOT HOME.
4. Other faults that also reopen: a HOME switch still made after 4.5 of closing (pinion loose, motor not turning, wrong direction), HOME switches opening more than 1.0 apart, IN switch faults if those are fitted.
5. Can checks, only if the beam flags are on: can on the car and ramp clear before a cycle; can gone from the car and seen at the ramp end after it. Beam 1 is read only with the plates at HOME or closed, as in P3. Key b turns the checks off for a dry run.
6. Menu: jog, single phases, one cycle, N cycles with a count and a fault log (last 40 kept in memory, key f).
7. STOP: any key during a move, the STOP button, or Ctrl-C. The driver is turned off at once and the plates are not reopened. Waits are in 5 ms slices; the longest stretch without a STOP check is the current write to the TMC2209 (about 24 ms).

## What is verified

1. Syntax: `py -m py_compile unloader_bench_test.py` passes (CPython 3.14). No stub was needed for the syntax check.
2. Logic on a desktop mock, `py -B sim_bench_test.py`: 15 of 15 cases pass (`sim_result.txt`). Cases: home from mid travel and a dry cycle; STOP key in the lift; recover after STOP; STOP button in the approach; recover refused with STOP open; time limit tripped in the lift, plates reopened; plates stalled with beams fitted (CAN STUCK and a steps-lost note); normal can with beams, second cycle refused with the ramp occupied; pinion loose; wrong motor direction; option B with no switches through the menu, 3 cycles; single phase keys then no key (plates open by themselves); STOP loop open at the start; IN switches fitted; key t.
3. The wiring sheet was looked at after drawing and overlapping labels were fixed.

## What is not verified

1. MicroPython on a board is untested. The script has not run on an ESP32, with a driver, a motor or the mechanism.
2. Key reading uses `select.poll()` on `sys.stdin`. Not tried on either board or in Thonny. If no key is read, the STOP button and Ctrl-C still work. Thonny sends keys only on Enter.
3. Script size is 41 kB. The DevKit of option B has no extra RAM, and the largest script known to run on it is about 28 kB. If Thonny reports a MemoryError on option B, say so: a copy without the optional parts can be made.
4. Step timing: 5 us pulse, fixed schedule, no speed ramp (as the P3 script). Whether the motor starts at 40 mm/s without a ramp is not tested.
5. Every force in newtons, every travel and every time limit is an estimate. The time limits have not been tuned: one that is too short stops a good cycle (safe, but a nuisance); raise it only as far as needed and record it.
6. TMC2209 current writes cannot be read back on Rev H. If they do not arrive the approach runs at the lift current. Test T3 shows it.
7. Break-beam polarity (`BLOCKED = 0`) is taken from the P3 script and is not checked. Key w shows it.
8. Rev H pin facts are from its netlist and README; the board is not built. Not checked: UART1 transmit on GP43, and the OK pin level during reset.
9. Option B pins GPIO5 and GPIO15 are boot strapping pins, and GPIO2 is too. As wired here they are expected to be harmless (est., from general ESP32 knowledge): GPIO5 is high with the STOP loop closed, GPIO15 low at reset only silences the boot text, GPIO2 drives the LED and is not pulled high by anything. If the DevKit will not boot or program with the beams plugged in, unplug GPIO15 and GPIO2 first.
10. The A4988 enable pull-up (10 k to 3V3) is added so the driver is off during reset. Not tried.
11. The hardware watchdog option (`USE_HW_WDT`) is off by default and not tried.
12. The mock plant is simple: switches at their model travel, hard stops, an optional stall. It has no forces and no real timing.

## Assumptions

1. Board A in `../bdt1_electronics/` is the unloader board. The script does not depend on it.
2. The motor is the NEMA 17 on hand, taken as 2.0 A and 0.59 N.m (not confirmed from its label).
3. Lever switches and the Adafruit 3 mm break-beam pairs are on hand (owner's brief). The 2026-12-21 BOM still lists them to buy.
4. The elevator breadboard setup (DevKit, A4988, 12 V supply, fuse, capacitor) is free to borrow for the test.
5. Two HOME switches are fitted and nothing else. IN switches, the loop switches and both beams are optional and off in the config.
6. The opening current is the P3 value (12 N est.). The pinch study proposes 6 N; `IRUN_OPEN = 3` tries it.
7. A measured force on "one plate" means the scale between one plate and a fixed block. Between the two plate tips each side sees about half (pinch study, section 3). The P3 README test 5 puts the scale between the tips and expects the full figure; the procedure here uses the block.

## Open questions

1. Ron, D-482: yes or no on the software time limit only. The report list is at the end of `bench_test_procedure.md`.
2. The Rev H README says the board is not to be run with a motor until the firmware stop on a missed heartbeat or lost link is approved and merged. Does that rule cover this bench script on a Rev H board? If yes, option B is the only route until then.
3. Is an inline USB isolator on hand for option A? The Rev H README requires it with 24 V on.
4. Is a 24 V, 3 A supply on hand?
5. Motor label: rated current and part number. Needed before the A4988 or TMC2209 trimmer is set near full.
6. Is a normally closed STOP button on hand?
7. Should the time limits stay at 600, 1300 and 1500 ms, or be tightened to the nominal times once the cycle runs?
8. Should the bench test also fit the IN switches? Without them a stall on the way in is not seen at all; with them it is reported as a jam within 0.5 s (P3 logic, kept in the script behind `USE_IN_SWITCHES`).
9. Which flat car and which tallest stock will be used for T1?
10. ESP-NOW (BOS-1) is not in this script. Is a tap-to-unload bench link wanted later, as in the fridge test?
