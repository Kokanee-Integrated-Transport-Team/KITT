# Test track sensors: proposal and open questions

From Riley, 2026-12-16. **Proposal for review. Nothing here is wired, bought or tested.**
It builds on open PRs 121 (turnouts), 122 (block huts), 128 (six huts) and 132 (pin map).

![Proposed sensors and wiring](sensor-layout.svg)

## Open questions

| # | Question | Who |
|---|---|---|
| 1 | Four track boxes, as drawn, or six (one per block, PR 128)? | Matthew |
| 2 | Are 8 IR sensors right (4 at turnouts, 4 at siding ends, which double as the stop spots)? Which model? | Matthew |
| 3 | RFID: Riley wants the red PN532 (13.56 MHz), the same as BOS-1. KITT lists 125 kHz. The two can't read each other's tags. | Matthew |
| 4 | Does a PN532 read a tag under a moving train, at what speed, and through which track? | Bench test |
| 5 | Can the red PN532 connect straight to a 5 V Mega, or does it need level shifting? | Check the module, then bench test |
| 6 | Which switch proves each turnout has moved? | Matthew |
| 7 | Which siding loads and which unloads? The drawing assumes north loads and south unloads. | Matthew, Riley |
| 8 | How does the unloader work? Its four sensors are a first guess until it is designed. | Riley |
| 9 | What supplies power to each box, and what fuses are used? | Matthew |
| 10 | How are the metal turnout frogs powered, and is the rail code 100 or 83? | Matthew |
| 11 | How is the stop button wired so it works without the Pi? | Design needed |
| 12 | What was damaged on 2026-12-15, and has the BD20 been tested since? | Matthew |

## The 2026-12-15 track fault

PR 146 says 120 V reached the rails. Riley reports that it was accidental and came from a
**battery-powered vacuum used on the track, so it was not 120 V mains**. The actual voltage, and how it
reached the electronics, are not known. Suggested rule: switch off and disconnect the track before
cleaning it.

## What each sensor is for

| Sensor | Count | Job |
|---|---|---|
| BD20 | 6 | Shows a section is in use. One per block, mounted inside the boxes |
| IR at each turnout | 4 | Blocks a throw while anything is over the moving rails. Aim the beam across them |
| IR at each siding end | 4 | Stops the train: its nose reaches the far IR. One at each end covers both directions, and shows whether the train is fully inside the siding |
| Position switch | 8 | Two per turnout, one at each end of the points' travel. One alone only proves one position |
| RFID, needed | 4 | Two in the west curve for direction, one in each siding to confirm the right train |
| RFID, optional | 3 | Both mains and the east curve. Tracking by block should cover these |

- **Stop position:** place the elevator and unloader so the can car lines up when the train's nose is at the
  far IR. This needs the can car in the same place in every train. Leave stopping room before the rail gap.
- **Resistive wheels:** Riley will fit them to the cars with no motors, so the BD20s can see them.
- **Rail gaps:** put them where a train on one track is fully clear of the other track. A train's tail past
  the gap then shows in the turnout's block.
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

- **One RS-485 cable, box to box:** Pi, north, east, south, west, fridge, unloader.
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
