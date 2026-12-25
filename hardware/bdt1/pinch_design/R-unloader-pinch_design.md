# Train unloader, layout P3: pinch hazard, recommended design and tests

NOT VERIFIED: nothing is printed, built, powered or measured. Every force, time and margin below is a model result or an estimate. Values marked (est.) rest on a number assumed in this study or in the P3 model. This is a hobby safety study, not a certified assessment.

Date: 2026-12-21. Scope: the pinch hazard of `../pusher_test_p3` only. No P3 file was changed. The calculations are in `calc_pinch.py` and `check_pinch.json` (18 checks, all pass); the pictures are `pinch_options.png` and `pinch_recommended.png`.

## 1. Requirement

From the project coordinator, taken as the specification:

1. Recognise a hand or object between the plates and have the plates release or stop.
2. A stop that only cuts power is not enough. With power cut the plates must open, or be easy to open by hand.
3. Limits and sensors are wired so that a broken wire reads as stopped or not home.
4. A local stop button is wired closed to run.
5. Behaviour on a missed Pi heartbeat or a USB disconnect is defined.
6. The second HOME contact does not cut track power. It reports "not home".

## 2. Recommendation in short

1. Keep the direct rack and pinion. With the driver off it can be turned back by hand: about 3.7 N at one plate (2.1 to 5.5, est.).
2. Add a magnetic release link between each rack and its carriage. The closing force reaches the plate only through a magnet set to let go at 12 N (est., set by scale). The plate is then free on its ball bushings, about 1 N to move (est.), whether the motor is off, driving or holding. The opening stroke stays a solid drive.
3. Put a lever switch on each link, in series with the IN switch of the same plate. No new input and no Rev H board change. A link that lets go, a broken wire and a stall all read as "IN not made", which the P3 script already treats as a jam.
4. Firmware: on that signal stop within 16 steps, open to HOME at 10 mm/s and a 6 N current setting, turn the driver off and lock out. Add a 2 s watchdog, a Pi heartbeat with a 1 s limit and a reset that needs a person at the unit.
5. Stop button with two contacts and two cover switches: one chain in the STOP loop on J6, one chain in the motor supply link on J2. Cover off or button pressed means driver off and no motor supply.
6. Mountain cover closed on the top and the room face, and a printed cover over the pinion and racks. The two train portals and the wall side cannot be made finger-safe; the link is what limits the force there.
7. Leave the lifting edges as they are (radius 1.5, no sprung nose). The roll-over and tolerance checks of P3 rest on them.

Forces before and after (all est.):

| Case | P3 as built | Recommended |
|---|---|---|
| Closing force on a hand, approach (travel 0 to 8.5) | 12 N for up to 0.5 s, then the plates open | 12 N, then the plates open |
| Closing force on a hand, lift (travel 8.5 to 29.5) | 48 N on one plate for 1.1 s (56 N if the trimmer is at full current), then held for up to 1.5 s | 12 N (8.4 to 15.6 before it is set by scale) for about 68 ms, then about 1 N; plates open to HOME |
| Average pressure on a 12 mm probe at the plate edge | 160 N per cm2 (187 at full current) | 40 N per cm2 |
| Power cut or driver off: force left on the hand | 3.3 N (2.0 to 4.7) | same |
| Hand force to open, motor off | 3.7 N (2.1 to 5.5) | same |
| Hand force to open, motor on and holding | 12 to 48 N, and it does not let go | 12 N to release the link, then about 1 N |
| Can lift margin | motor 2.1 to 4.3 | motor unchanged; link 2.0 to 3.1 over the per-plate load |

## 3. The hazard as built

Source: P3 README, FMEA rows 4, 9, 16, 24 and 26, `lifter_test_p3.py`, `check_result_p3.json`, and the Rev H netlist `Beer Elevator PCB/revH/pcb/board.py`.

1. One motor turns a 14 tooth pinion (pitch radius 10.5) between two racks. Travel is 66 mm per turn, so the drive is direct. Full current stall is 56.2 N at the pinion (0.59 N.m, est.).
2. The force is in two stages: a 12 N stall setting to travel 8.5, then 48 N for the lift. The 48 N is set by the Vref trimmer. The 12 N is a UART write that cannot be read back; if it does not arrive the approach also runs at 48 N.
3. The pinion force is shared when both plates are loaded and is all on one plate when the other is free. A finger between the two plate tips sees about half the setting on each side (24 N in the lift). A finger between one plate and the car, the can, a stand or a collar sees the whole setting (48 N).
4. In the lift there is no position signal between travel 8.5 and 29.5. A stall is found at the end of the move: the motor is driven for 1.05 s at the 48 N setting, then the plates are held closed for up to 1.5 s before they open.
5. Light beam 1 crosses the gap between the plates. It reads a can and a hand as the same thing, so a hand on the track can start a cycle.
6. STOP is a firmware input (J6, GP44). If the firmware stops with the driver on, nothing turns the motor off. The script has no watchdog.
7. Moving energy is negligible: 0.59 kg at 20 mm/s is 0.13 mJ. The hazard is the steady squeeze on a 1.5 radius edge.

Places a hand can be caught (numbers as in `pinch_recommended.png`, panel A):

| No. | Place | Direction | Force as built (est.) |
|---|---|---|---|
| 1 | Plate edge against the can, the car or the other edge. Tip gap 65.5 at HOME, 6.5 at CLOSED | closing | 12 N, then 48 N |
| 2 | Carriage against the steel collar on the rod | closing | 12 N, then 48 N |
| 3 | Pinion and racks, and the tunnel in the room carriage | both | 48 N at the teeth |
| 4 | Carriage against its HOME block | opening | 12 N |
| 5 | Wall plate rear against the gondola (2.5 gap) or the bridge legs (3.3 gap) | opening | 12 N |

## 4. Options compared

Picture: `pinch_options.png`. Numbers: `check_pinch.json`.

### (a) Is the rack and pinion back-drivable with the motor unpowered

Yes. Values assumed: detent torque 20 mN.m (range 15 to 25, typical for a NEMA 17, no data sheet; 20 is the P3 value), friction 0.3 on the stands, 0.01 in the ball bushings, 0.3 N seal drag for each of the four bushings (est., no data sheet), 90 % for each mesh.

| Part of the resistance at the plate | Low | Nominal | High |
|---|---|---|---|
| Detent torque at the 10.5 pitch radius | 1.43 N | 1.90 N | 2.38 N |
| Plates sliding on the stands | 0.11 N | 0.17 N | 0.28 N |
| Ball bushings, rolling | 0.05 N | 0.05 N | 0.05 N |
| Bushing seals, four | 0.4 N | 1.2 N | 2.0 N |
| Holding force (what is left on a trapped hand) | 2.0 N | 3.3 N | 4.7 N |
| Hand force at one plate to open both | 2.1 N | 3.7 N | 5.5 N |

A lifted can changes the hand force by between 2.4 N less and 1.0 N more (P3 power-loss case, friction 0.1 to 0.5). Not computed: the damping when the plates are pushed fast with the driver unpowered (the motor then feeds the 470 uF capacitor through the driver). Test 1 measures it.

Result: with the driver off the requirement "easy to open by hand" is met as built. It is not met while the driver is on, and (a) does nothing to recognise a hand.

### (b) Spring opening, or a sprung nose strip

Return springs on the carriages. To open the plates the springs must beat detent and friction at their highest (4.7 N) with 1.5 in hand: 7.1 N at HOME and 8.2 N at the lift peak. The motor then has to push the can and the springs. The lift margin falls from 2.06 to 1.21 at the 48 N setting and is 1.42 even at full current. The squeeze on a hand only falls from 48 N to 40 N. Not chosen.

Sprung nose strip on each lifting edge. The can pushes sideways on one edge with up to 4.7 N, so the nose needs about 9.4 N of preload to stay put, and reaches 13.4 N at 8 of travel. That limits the force for 0.4 s and a switch on the nose could report it. It is about the same force limit as (c). It needs wires on the plates, and it makes the lifting edge a moving part. The roll-over point, the 81 case tolerance check and the 0.75 clearance over the car all rest on that edge. Not chosen.

### (c) Breakaway or magnetic coupling

Between the plate and its pins. The two pin clamps also hold the plate tip up: the tip is 21 ahead of the pins and overhangs the stand. A joint that slides there lets the tip droop onto the car. Not chosen.

Between each rack and its carriage. The rack bar becomes a separate part that slides in a channel in the carriage. A shoulder on the rack bears on the carriage beam. A magnet in the beam face holds a steel screw in the shoulder.

1. Closing: the pinion moves the rack toward the track. The carriage follows only because the magnet holds it. Above the set force the magnet lets go and the rack goes on without the plate.
2. Opening: the shoulder pushes the beam. This is a solid drive with no limit except the motor current.
3. After a release the plate and carriage stay on the rods, held by the bushings and the pins as before, and move by hand with about 1 N (0.9 to 1.6, est.). The motor can be off, driving or holding.
4. Lost motion is the rest of the stroke (31). If the firmware does not stop, the rack finishes its stroke and the plate stays behind.
5. When the rack next opens, the shoulder picks the carriage up, pushes it to HOME, and the magnet seats again.
6. A lever switch on the beam is held closed by the shoulder. It opens after about 1 of separation (est.).

Release force 12 N. The per-plate load in the lift is 3.81 N at friction 0.3 and 5.98 N at friction 0.5 at the can and the stands: margin 3.15 and 2.01. A magnet joint 30 % low (8.4 N) still has 1.40. Picking the can up at 20 mm/s adds up to 4.2 N for a few ms (upper bound, rigid can): 10.2 N against 12 N, and the energy of the can at that speed (0.08 mJ) is 9 times less than what it takes to pull the lowest link open. Starting a carriage at 20 mm/s needs 3.7 N. Stopping at HOME from 40 mm/s leaves the carriage 0.25 mJ against 8.4 mJ to open the link. Chosen.

### (d) Force limiting by current, and StallGuard

Current only. The worst peak at the pinion is 11.6 N. P3 takes the usable force as half the stall setting and asks for a margin of 2, which gives 46.5 N: the 48 N setting is already the lowest by that rule. A looser rule (usable 0.7 of the setting, margin 1.5) gives 24.9 N. The bench may allow 25 to 35 N. It cannot allow 12 N. Do it on the bench as a second limit behind the link (test 14).

StallGuard. As built it cannot be used: Rev H has no DIAG net and the UART is write only. What it would need:

1. A board change. The BTT TMC2209 V1.3 module has its DIAG pin outside the 16 pin socket pattern (to be confirmed on the module in hand), so a jumper wire is needed from that pin to an ESP32 pin.
2. No connector input is spare. P3 uses all six (IN1 to IN6), and IN5 already took the fan pin through JP3. The two places a wire could land are at the module socket: GP7 (J11 pin 9; it has a 10 k pull-down, R31, and LED1 on J8 is then given up) or GP1 (J10 pin 4; the J5 backup serial link is then given up). Both are wires soldered to a socket pin, not a plug.
3. The threshold registers can be written without reading the driver, but the stall reading cannot be seen, so tuning is by trial.
4. The motor turns at 0.30 rev per s (18 rpm) while closing. StallGuard works on back EMF and is weak at low speed; whether it works at all here is not known.

Later, as a bench trial. Not relied on.

### (e) Sensing

| Sensor | Finding |
|---|---|
| Break-beam across the gap | P3 has it (light beam 1). It cannot tell a hand from a can, and the carriage pins cross it between travel 13 and 24 |
| Break-beam or light curtain across each portal | Cars of the stopped train stand in the portals during a cycle. One beam leaves gaps larger than a finger. Needs two inputs that Rev H does not have. Not chosen |
| Capacitive edge strip | Senses the aluminium can as well as a hand. Not chosen |
| Contact edge strip | This is the sprung nose of (b). The link switch does the same job without touching the edge |
| Step loss by the present switches | P3 has it. In the approach the IN switches must close by 10.0, so a stall is seen within 0.5 s at the 12 N setting. In the lift it is blind for 1.05 s. Kept; the link switch fills the gap |

### (f) Guarding

The mountain cover folder held no design when this was written, so the cover is taken from the P3 stand-in shell: inside 288 x 238 x 127, no opening in the top or the room face, two train portals, wall side open to the gondola. Figures below for probes and reach are approximate, from memory of the jointed test finger (about 12 diameter, 80 long), the smaller child probes (about 8.6 and 5.6) and the method of ISO 13857 (the larger the opening, the farther away the hazard must be). They are not table values.

1. Top and room face. These can be closed. Keep every joint or slot at 6 or less.
2. Train portals. About 51 x 84 for the 45 x 80 outline. An adult hand passes to the wrist and a child's arm passes. The plate ends are 27.5 inside the portal face. Keeping a hand away by distance would need a tunnel about 230 long (adult) or 550 long (child) on each side. Not possible by size or distance.
3. Wall side. Open to the gondola by design. Reach from above between the cover and the wall depends on the cover design.
4. Interlock. Two lever switches held closed by the cover, at opposite corners, so that a lift of 3 at either corner opens one of them.

The cover and its switches are chosen. The portals and the wall side stay open and are a residual risk.

### Practice elsewhere

Approximate figures from memory, for adults. Check the source before relying on any of them. None is a target here.

1. Lift car doors: closing force limited to about 135 N, low closing energy, and a reopening edge or light curtain. The principle used here is the same: limit the force, sense contact, reopen.
2. Garage doors: must reverse within about 2 s of meeting an obstruction, and have a photo eye as a second measure.
3. Powered car windows: must reverse before about 100 N.
4. Collaborative robots: guidance for steady contact on fingers is about 140 N and of the order of 200 to 300 N per cm2.

The recommended design is at about a tenth of those forces. That is deliberate: a child may reach into a model railway, and the figures above are for adults.

## 5. Recommended design

Picture: `pinch_recommended.png`.

### Layer 1: always applies

1. Direct rack and pinion, kept. No screw, no worm, no gearbox.
2. Release link on each plate, 12 N. It is a mechanical limit: it does not depend on the firmware, on the UART write or on the trimmer.
3. Opening current lowered to a 6 N stall setting (IRUN 3 of 31). The opening stroke is a solid drive, so its force is set by this current only. Friction to overcome is 1.42 N (est.): margin 2.1.
4. Lift current as low as the bench allows (test 14), 48 N until then.
5. Driver off whenever the plates are not moving or dwelling. EN has a pull-up on the board (R3), so a reset turns the driver off.

### Layer 2: detects

1. Link switch on each plate, in series with that plate's IN switch. Seen within about 68 ms in the lift (switch travel 50 ms, input poll 16 ms, filter 1 ms; est.), rack overrun 1.4.
2. P3 checks, kept: IN switches by travel 10.0, HOME switches, the two-plate comparison, the time limit on every move.
3. Cover switches and stop button.
4. Pi heartbeat.

Each cycle proves that both link switches can close (both IN inputs must make between travel 6.0 and 10.0). It does not prove that they can open. Test 15 does that by hand.

### Layer 3: firmware

States are in panel E of the picture. P3 states are kept. Added:

| Event | Action |
|---|---|
| An IN input opens during LIFT or DWELL (link let go, switch fault, wire off) | RELEASE: stop stepping within 16 steps (0.33 mm). Open to HOME at 10 mm/s and the 6 N setting. Driver off. LOCKOUT, "PINCH OR LINK" |
| IN not made by 10.0 in APPROACH (stall at 12 N) | as P3 (LIFTER JAM), then LOCKOUT |
| STOP loop open in any state | Stop stepping, driver off at once, no opening move. LOCKOUT, "STOP" |
| No heartbeat for 1000 ms | If closing or dwelling: RELEASE path. If idle: TRAIN OK low. LOCKOUT, "LINK LOST" |
| Firmware stops | Watchdog resets the board after 2 s. EN goes high (R3), TRAIN OK goes low (R32). The next start goes through RECOVER, which only opens |
| HOME not made at the end of an opening move | Driver off. LOCKOUT, "PLATES NOT HOME" |

LOCKOUT is latched. TRAIN OK is low, the driver is off and the plates are free by hand. It is left only when the STOP button has been pressed and released at the unit after the event, and then RESET arrives from the Pi with the heartbeat running. RESET alone is refused. On the bench without a Pi the same is done from Thonny (`ack()` then `recover()`).

USB disconnect: the board is fed from 24 V, so pulling the USB plug does not turn it off. It ends the heartbeat and is handled as "LINK LOST". No separate cable detection is proposed. If the 24 V is lost and USB stays, the ESP32 runs with a dead motor; the next move ends in "PLATE NOT FOLLOWING" or "PLATES NOT HOME".

### Layer 4: guard

1. Mountain cover, closed top and room face, joints 6 or less.
2. Cover switch 1 in the STOP loop (J6). Cover switch 2 in the motor supply link (J2).
3. Stop button on the shelf, not on the cover, with two normally closed contacts: one in each chain.
4. Printed cover over the pinion and both racks.

### Does a power cut leave a hand trapped

No, by the numbers. With the 24 V off the motor makes no force. What is left on the hand is what detent and friction can hold, 3.3 N (2.0 to 4.7, est.). The plates open with 3.7 N at one plate (2.1 to 5.5, est.). This is the same before and after the change.

| State | Squeeze on the hand | Hand force to open | After the change |
|---|---|---|---|
| A. Motor driving, approach | 12 N | opens itself within 0.5 s | same |
| B. Motor driving, lift | 48 N for 1.05 s | opens itself after up to 2.5 s | 12 N for about 68 ms, then about 1 N, then the plates open |
| C. Motor on and holding (dwell, or firmware stopped) | 12 to 48 N | 12 to 48 N, does not let go | 12 N to release, then about 1 N; watchdog turns the driver off within 2 s |
| D. Driver off, STOP, cover off or power cut | 3.3 N | 3.7 N | same |

### The can lift after the changes

1. Motor margin is unchanged: 4.34 / 3.21 / 2.23 at friction 0.1 / 0.3 / 0.5, 2.06 worst. A seated link adds no load.
2. Link margin over the per-plate lift load: 3.15 at friction 0.3, 2.01 worst, 1.40 with a link 30 % low.
3. If a link lets go with a can lifted, that plate is pushed back by the can and the can goes down between the two edges onto the car. P3 already shows that the can centre is between the edges at every travel up to the roll-over (power-loss check 44).
4. If false releases show on the bench: run the first 4 mm of the lift at 10 mm/s (0.2 s longer, margin 1.48 worst), or set the links to 15 N.

## 6. Changes needed

Nothing below is made. The P3 files are not edited.

### Printed parts

| Part | Change |
|---|---|
| Wall carriage | Reprint. The long rack is taken out of the print. The cross beam gets a channel for the rack tail, a pocket for a 10 x 3 magnet in its track-side face and a seat for a lever switch |
| Room carriage | Reprint. Same, mirrored, on the rack arm |
| Wall rack bar, room rack bar | New. Rack teeth as P3, a shoulder with an M4 insert, and a tail about 41 long (31 lost motion and 10 left in the channel). The wall tail stands about 13 behind the beam at HOME |
| Pinion and rack cover | New. Closes the mesh and the tunnel from above and from the track side |
| Cover switch brackets, 2 | New. On the board at opposite corners of the cover |
| Stop button box | New, or bought with the button |
| Test finger | New. 12 diameter, 80 long, with a flat for the scale |
| Plates, stands, tower, bay, pinion | No change |

The link geometry is a concept. It is not in the P3 solid model. The rack length, the tunnel in the room carriage, the 13 of tail behind the wall carriage (against the wall posts, the shell and the gondola) and the 0.5 stall lag check must be rerun in `make_train_lifter_p3.py` as a new layout before anything is printed.

### Bought parts

| Part | Qty | Note |
|---|---|---|
| Neodymium disc magnet 10 x 3 | 2, and 2 spare | Pull against a screw head is not known; set by scale. If 12 N cannot be reached use 12 x 3 |
| M4 x 10 pan head screw, zinc plated steel (not stainless), with M4 brass heat-set insert | 2 + 2 | The gap under the screw head sets the release force. Thread lock after setting |
| Lever microswitch, KW11 or SS-5GL size, with M2 x 10 self tapping screws | 4 + 8 | 2 links, 2 cover |
| Emergency stop button, 22 mm, latching, two normally closed contacts | 1 | Contact 1 to J6, contact 2 to J2 |
| Two-core flexible lead, silicone, about 26 AWG | about 2 m | One loop to each carriage (30 of travel), cover switches, button |
| JST-XH 2 pin leads | 3 | J6, J2 and spare |
| Spring scale or luggage scale, 0 to 5 kg, and a kitchen scale | 1 each | Tests |
| Closed-cell foam, 10 thick | a strip | Foam test finger |

### Wiring

No Rev H board change. No new input.

| Signal | Rev H connector and pin | Wiring | Broken wire reads |
|---|---|---|---|
| Link switch, room plate | J23 (IN3, GP11) | J23 SIG, IN room switch (normally open, P3), link switch R (closed while seated), J23 GND | IN not made: jam in the approach, RELEASE in the lift |
| Link switch, wall plate | J25 (IN5, GP9, JP3 as P3) | same with IN wall and link switch W | same |
| STOP button contact 1 and cover switch 1 | J6 (STOP, GP44), pins 1 and 2 | in series, closed to run. The board pulls the input low through R6 when the loop is open | STOP: driver off |
| STOP button contact 2 and cover switch 2 | J2 (MOTOR SW), pins 1 and 2 | in series between VIN and VM | no motor supply |
| HOME room, HOME wall, light beams | J21, J22, J24, J26 | as P3 | HOME: not home. Beam 1: no can, nothing moves. Beam 2: reads clear (P3 FMEA row 31, unchanged) |
| Plates home loop (the two P3 loop switches in series) | not on this board | dry contact to a Pi input as a status. Closed: both plates home. It is not in the track power circuit | NOT HOME |
| TRAIN OK | J9 (LED2, GP3) | as P3 | low: train held |
| Heartbeat | USB, or J5 | message `HB` from the Pi every 250 ms | LINK LOST after 1000 ms |

Use the switch contact that is closed only while the lever is pressed, for the link switches and the cover switches, so that a switch that has come off its seat reads open.

To be checked before J2 is used this way: the DC rating of the button and switch contacts at 24 V, the inrush into C1 (470 uF) each time the chain closes, and that the TMC2209 module accepts loss of motor supply with its logic supply on. If any of these fails, leave a link in J2 and rely on J6 and the watchdog.

### MicroPython logic

Patch-style description against `lifter_test_p3.py`. Not written as code and not run.

```
constants
  IRUN_OPEN = 3                      # 6 N at stall (est.); P3 used IRUN_APPROACH for opening
  HB_TIMEOUT_MS = 1000; WDT_MS = 2000
  LINK_STOP_MODE = "bench" | "pi" | "off"     # same meaning as in firmware/proposals/fan_and_link_stop_proposal.md

start-up
  wdt = machine.WDT(timeout=WDT_MS)  # fed in move() every 16 steps and in every wait loop
  state = LOCKOUT if the last reset was a watchdog reset, with reason "WATCHDOG"

move()                               # unchanged, plus inside the 16 step poll:
  wdt.feed()
  if heartbeat_lost(): why = "link"; break

open_slow()                          # same logic, IRUN_OPEN in place of IRUN_APPROACH
  if STOP is active: do not step; off(); return fault
  if HOME is not made at the end: off(); lockout("PLATES NOT HOME")

deliver()
  CHECK    : also refuse if heartbeat_lost() (mode "pi")
  APPROACH : unchanged. "IN not made by 10.0" now ends in lockout("LIFTER JAM")
  LIFT     : unchanged watch (both IN made on every poll). On "in lost":
               release("PINCH OR LINK: room" or "wall", from which input opened)
  DWELL    : add to the loop: if not both_in(): release(...)
             add: if heartbeat_lost(): release("LINK LOST")
  OPEN     : IRUN_OPEN

release(reason)
  stop stepping (leave move() at once)
  train_ok = 0
  if STOP is not active: open_slow(reason)     # 10 mm/s, IRUN_OPEN, never closes
  off()
  lockout(reason)

lockout(reason)
  state = LOCKOUT; last_fault = reason; train_ok = 0; off(); acked = False

service()                            # called from every loop
  if STOP is active: off(); if state is a moving state: lockout("STOP")
  if state == LOCKOUT and STOP has gone active and then inactive since the event: acked = True
  on "RESET" from the Pi: if acked and heartbeat is fresh: recover()  else: reply NAK
  on "HB": note the time

recover()                            # P3 logic, IRUN_OPEN. Unchanged rule: never closes
```

The Pi side sends `HB` every 250 ms and `RESET` only after a person has acknowledged at the unit. The Pi reads the plates home loop as a status and does not switch track power with it.

## 7. Test plan

Bench jig as in the P3 README, with the bench ramp. Tools: kitchen scale, spring scale, 12 x 80 wooden test finger, the same with 10 of foam round it, a rule. No hand or finger is used in any test. Do them in order and stop at the first surprise. Pass and fail figures are for the scale reading.

| No. | Test | How | Pass | Fail | Repeats |
|---|---|---|---|---|---|
| 1 | Back-drive, motor off | Motor plugged in, board unpowered. Pull one plate open with the spring scale from travel 5, 15 and 25, slowly and then quickly. Repeat with a full can lifted at 20 | 6 N or less | over 10 N | 5 at each travel |
| 2 | Link release force | `close_to(15)`, motor holding. Pull each plate open with the spring scale. Turn the M4 screw until it lets go at 12 N | every release between 10 and 15 N | any outside 8 to 16 N | 10 each link |
| 3 | Free plate | After a release, move the plate with the scale | 2 N or less | over 3 N | 5 each plate |
| 4 | Link seats again | After each release run `open_slow("test")` | magnet seated and the IN path reads again at the next close | any miss | all of test 2 |
| 5 | Test finger, approach | Wooden finger between a plate edge and a block on the car at travel 4, scale behind the block. `deliver()` | peak 14 N or less; plates HOME within 5 s; LIFTER JAM | over 16 N, or no fault | 10 each plate |
| 6 | Test finger, lift | Wooden, then foam finger between the wall edge and the can at travel 12; between the room edge and the can; between the two tips at travel 26 with a card in beam 1 and no can. At the middle and both ends of the edge | peak 16 N or less; rack overrun 2 or less (pencil mark); plates HOME; LOCKOUT "PINCH OR LINK" naming the plate | any reading over 20 N; any case with no release or no lockout | 10 at each place (90) |
| 7 | Carriage and collar | Foam finger between a carriage housing and its collar during the lift | as test 6 | as test 6 | 10 each carriage |
| 8 | Opening stroke | Foam finger between a carriage and its HOME block, and between the wall plate rear and a block where the gondola stands, during OPEN | 8 N or less; PLATES NOT HOME; driver off | over 10 N | 10 each |
| 9 | Power cut | Foam finger held as in test 6 with the scale. Pull the 24 V at travel 12, 18, 24 and 27. Then pull USB only. Then both | within 1 s the reading is 5 N or less; the finger pulls out with 3 N or less; the plate pushes open with 6 N or less | reading stays over 8 N; plate cannot be opened with 10 N | 5 at each travel |
| 10 | Firmware stopped | `close_to(20, IRUN_LIFT)`, then run an endless loop that does not feed the watchdog. Pull a plate open before the reset | link lets go at 16 N or less; reset within 2.5 s; EN high and TRAIN OK low on a meter | driver still on after 3 s | 5 |
| 11 | Broken wire | Unplug in turn J21, J22, J23, J25, J24, J26, J6, the J2 chain and each link switch lead: at rest, and again at travel 15 of a lift | as the "Broken wire reads" column in section 6; plates end HOME or free; TRAIN OK low | any case in which the plates keep closing | 3 each |
| 12 | Cover off | Lift the cover 3 at one corner, then the other, in IDLE, APPROACH, LIFT, DWELL and OPEN | plates move 2 or less after the switch opens; driver off; no motion when the cover goes back until acknowledged and reset | any motion with the cover off | 5 in each state (50) |
| 13 | Stop button | Press in the same five states | as test 12 | as test 12 | 5 in each state |
| 14 | Heartbeat | Stop `HB` in IDLE, APPROACH, LIFT and DWELL. Pull the USB plug in the same states. Send RESET with no heartbeat, and with no acknowledgement | plates HOME within 5 s of the loss; LINK LOST; both RESETs refused | plates stay closed; RESET accepted | 5 in each state |
| 15 | Link switch proof | `close_to(15)`; pull each plate back by hand until the link lets go; watch `switches()` | that plate's IN input goes to not made | stays made | once each, at every service |
| 16 | No false release | Full, wet, dented and empty cans | no release | any release | 50 each (200) |
| 17 | Lowest lift current | Turn the trimmer down until a wet full can fails to lift in 20 cycles. Set 1.5 times that, measured by scale as in P3 test 5 | record the setting; expected 25 to 35 N | lift needs more than 48 N | once |
| 18 | Home status | Move each plate 1.5 in by hand with a meter on the loop; watch the Pi input | NOT HOME; track power unchanged | home reported with a plate in | 3 each plate |

P3 tests 19 (hand, by rolled towel) and 23 (STOP) are replaced by tests 5 to 13. The other P3 tests stand.

## 8. Residual risks

1. The train portals and the wall side are open. A hand can reach the plates there with the cover on. The force is limited by the link, not prevented.
2. 12 N on a 1.5 radius edge is about 40 N per cm2 on a 12 mm probe (est., average). That is uncomfortable. No figure for a child's finger is claimed.
3. The link release force depends on a magnet and a screw gap. It can drift with dirt, a loose screw or a chipped magnet. A link that has become stronger is not detected except by test 2.
4. A link switch stuck closed is not detected by the firmware. The link still lets go, and the cycle then ends in CAN STUCK after the dwell.
5. The opening stroke is a solid drive at a 6 N setting. That setting is a UART write that cannot be read back; if it does not arrive the opening runs at the trimmer current. The trimmer bounds it.
6. Light beam 1 still reads a hand as a can, so a hand on the track can start a cycle if the Pi asks for one.
7. STOP on J6 is read by the firmware. The J2 chain is the only stop that does not need the firmware, and its contact rating and inrush are not checked.
8. A cover switch can be taped down. Nothing detects that.
9. The pinion and rack cover and the mountain cover are not designed. The cover requirement here (closed top and room face, joints 6 or less, two switch seats) is an input to that design.
10. The bench jig has no cover. Until the cover switches are fitted the only guard on the bench is the link and the stop button.
11. Seal drag, detent torque, magnet pull, switch travel and every force in newtons are estimates. Tests 1 to 3 replace them.
12. The link geometry is not in the solid model. It may not fit as described.
13. Everything in the P3 README under "Residual risks" and "What is still not verified" still applies.

## 9. Open questions

1. Is a reprint of both carriages acceptable, with the link added to the solid model as a new layout and the 64 checks rerun?
2. Is 12 N the right release force, or should it be 10 or 15?
3. Is J2 linked on the Rev H board in use, and can the stop button and cover switch 2 go in it?
4. Is the Pi link USB or J5? That decides whether GP1 is free for a later StallGuard trial.
5. Is a reset that needs the stop button pressed and released at the unit acceptable?
6. Mountain cover: can it give two switch seats at opposite corners, joints of 6 or less, and a roof that reaches the wall over the gondola?
7. Who can reach the layout: adults only, or children?
8. Motor data sheet: detent torque and holding torque.

## 10. Files

| File | What it is |
|---|---|
| `R-unloader-pinch_design.md` | This document |
| `pinch_options.png` | Options compared: two force charts and the table |
| `pinch_recommended.png` | Recommended design: section, plan, 3D view, link detail, firmware states, forces and wiring |
| `check_pinch.json` | 18 numeric checks and the numbers behind this document |
| `calc_pinch.py` | Calculations. `py -B calc_pinch.py` |
| `draw_pinch.py`, `draw_pinch_options.py` | Pictures. `py -B draw_pinch.py`. They read the P3 solids and drawing code and change nothing there |
