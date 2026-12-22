# Test track sensors: proposal and open questions

From `riley316`, 2026-12-16; updated 2026-12-21 for the owner's decisions (the decision ids are in
brackets). **Proposal for review. Nothing here is wired, bought or tested.** No power returns to the test
track until D-215, as amended by D-451, is met.
It builds on open PRs 121 (turnouts), 122 (block huts), 128 (six huts) and 132 (pin map).

![Proposed sensors and wiring](sensor-layout.svg)

## Open questions

| # | Question | Who |
|---|---|---|
| 1 | Four track boxes, as drawn, or six (one per block, PR 128)? **Answered (D-450, D-456):** four track boxes, one beside each turnout (T1 to T4), each holding that turnout's `MEGA-NODE-TC-` Mega (D-408, D-444), so the servo, IR and point-contact wiring stays short. The drawing shows them (redrawn 2026-12-21; it first had north, east, south and west boxes with T1 + T4 and T2 + T3 sharing a box) | answered |
| 2 | Are 8 IR sensors right (4 at turnouts, 4 at siding ends, which double as the stop spots)? Which model? | `matthew-wahl-FLOW` |
| 3 | RFID: `riley316` wanted the red PN532 (13.56 MHz), the same as BOS-1; KITT listed 125 kHz. **Answered:** the PN532 13.56 MHz reader, 12 readers (2 per block) on the 4 turnout Megas, with plain stickers on the locos (D-409). The approach and its purchase are tentatively approved; Ron evaluates it in Phase 5 (D-410). | answered |
| 4 | Does a PN532 read a tag under a moving train, at what speed, and through which track? | Bench test |
| 5 | Can the red PN532 connect straight to a 5 V Mega, or does it need level shifting? | Check the module, then bench test |
| 6 | Which switch proves each turnout has moved? **Answered in design:** two end-of-travel contacts per turnout, lined only when sensed and fresh (D-395). | answered |
| 7 | Which siding loads and which unloads? The drawing assumes north loads and south unloads. | `matthew-wahl-FLOW`, `riley316` |
| 8 | How does the unloader work? Its four sensors are a first guess until it is designed. | `riley316` |
| 9 | What supplies power to each box, and what fuses are used? (Q-012 is partly open: certified products, one supply per job, a fuse per branch.) | `matthew-wahl-FLOW` |
| 10 | How are the metal turnout frogs powered, and is the rail code 100 or 83? Frogs: a position relay plus a keep-alive frog-enable relay (D-395), nothing bought before the bench checks. Rail code still open. | `matthew-wahl-FLOW` |
| 11 | How is the stop button wired so it works without the Pi? | Design needed |
| 12 | What was damaged on 2026-12-15, and has the BD20 been tested since? Partly answered: the cause and the destroyed units are in D-206; PR 146 found the Mega at 67 of 68 pins; PR 148 is the BD20 bench pass. The rest is open. | `matthew-wahl-FLOW` |

## The 2026-12-15 track fault

On 2026-12-15 a 120 V fault destroyed the command station and the Pi. The owner's account (D-206): while
vacuuming the track with the handheld wand and powered brush head of a vacuum, a metal piece that powers
the wand or brush head touched the rail, with a spark at the feeder connection to the command station and burn
damage on the board. The command station's barrel jack was unplugged; the connections were rails to command
station, command station to Pi (USB), Pi to power bar to wall outlet, and Pi to Mega (USB). Loco 6313 was on
the track and is untested. The vacuum was plugged into a wall outlet, on mains (D-319), so the earlier
"battery-powered" note in this file was wrong and is removed. Whether the outlet was GFCI protected is not
known. How the current reached the electronics is not established (Q-041).

Cleaning rule: unplug everything when vacuuming (D-208), and unplug the track feeders from the command
station before any cleaning (D-327). USB isolators are decided (D-327), and power returns when they are procured (D-451); GFCI is required
for the full layout (D-331, D-451). Neither is fitted yet.

## What each sensor is for

| Sensor | Count | Job |
|---|---|---|
| BD20 | 6 | Shows a section is in use. One per block, on the red feeder (D-213), mounted inside the boxes, each in the box nearest its block's feeder (D-456); the split follows the feeder positions, which are not drawn yet (block names as in `docs/equipment-tags.md`) |
| IR at each turnout | 4 | Blocks a throw while anything is over the moving rails. Aim the beam across them |
| IR at each siding end | 4 | Stops the train: its nose reaches the far IR. One at each end covers both directions, and shows whether the train is fully inside the siding |
| Position switch | 8 | Two per turnout, one at each end of the points' travel (D-395). One alone only proves one position |
| RFID, needed | 4 | Two in the west curve for direction, one in each siding to confirm the right train |
| RFID, optional | 3 | Both mains and the east curve. Tracking by block should cover these |

The owner's later decision plans 12 PN532 readers, 2 per block, on the four turnout Megas (D-409), which
replaces the counts in the two RFID rows above. The readers are numbered by block (D-445) and sit at the block ends, about three per box (D-456); the exact form is in the tag rules doc (#215). Reader polling must never delay the turnout checks (D-409,
Ron's conditions).

- **Stop position:** place the elevator and unloader so the can car lines up when the train's nose is at the
  far IR. This needs the can car in the same place in every train. Leave stopping room before the rail gap.
- **Resistive wheels:** `riley316` will fit them to the cars with no motors, so the BD20s can see them.
- **Rail gaps:** double (both-rail) gaps at every block boundary (D-214). Put them where a train on one track
  is fully clear of the other track. A train's tail past the gap then shows in the turnout's block.
- **Servo angle:** a standard hobby servo does not report its angle. The controller only knows what it
  asked for. Some servos have an extra feedback wire,
  but that shows the servo's position, not the rails'. A switch on the moving rails also catches a loose or
  broken linkage.
- **Servo current:** a useful extra for spotting a jam, but it does not show which way the points are set.

## Elevator and unloader

| Machine | Sensors |
|---|---|
| Elevator (existing design) | Bottom limit, top limit, can on cart, can on train |
| Unloader (first guess) | Home limit, end limit, can still on train, can in tray |
| Fridge (first guess) | Can ready, can count |

**Loading:** the siding IR, BD20 and RFID agree, and the train is stopped. The Pi sends `GO`, then
starts the fridge. The train leaves only after the elevator sends `LOADED`.

**Unloading:** the same train checks. The unloader moves, "can still on train" clears, "can in tray" turns
on, and the arm returns home. Only then may the train leave.

## Wiring

- **One data cable, box to box:** Pi, T2 box, T3 box, T4 box, T1 box, fridge, unloader. The proposal was RS-485.
  The four turnout Megas are on CAN (MCP2515 + ISO1042, Cat5e daisy chain, D-408), and the hut 0 Mega stays on
  USB to the Pi and powers EPICAC. Whether the rest of the link is RS-485 or CAN is open (Q-044, deferred by the owner on 2026-12-21: wait until after Phase 5, which confirms the test track and the full-size plan for this item).
- **Turnout DCC feed:** each turnout controller takes its DCC from its own district's track bus, upstream of
  every BD20 (D-412). The Cat5e carries CAN only.
- **Direct to the Pi for now:** BOS-1 and the elevator, because their current programs use their own
  serial links.
- **The elevator STOP wire is always direct.** Low means stop, so it also stops if the Pi is off.
- **The stop button must not cut power to the elevator motor.** The cart could fall. It should use the
  STOP wire.
- **Full-size layout:** the same boxes repeat along the track. Sensor wires stay short, and only data and
  power run between boxes. One plug-in carrier board per Mega could replace the loose modules.

## Rules for the program

1. Unknown counts as occupied or fouled. This includes an unplugged sensor, a silent box and a restart.
2. With track power off, a BD20 cannot see a train. Treat every block as unknown.
3. **Everything pauses** on a jam, a dropped can or a disagreement between sensors: trains, elevator,
   unloader and fridge.
4. A person must look at the track before overriding. The override never skips the turnout or
   occupied-block checks.
5. If a train does not reach the next sensor in time, everything pauses.
6. A short "clear" from an IR can be the gap between two cars. Wait before trusting it.

## Known blind spots

- A can or derailed car on the track may not be detected.
- In a curve, the BD20 shows that something is there but not where.
- RFID only sees a train as it passes the reader.
