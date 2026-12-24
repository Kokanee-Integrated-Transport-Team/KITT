# Commissioning: test oval

Do the steps in order. A step that fails stops the sequence until it is fixed and repeated. Record
the date and result of each step.

On the test track one person may commission, as for any live test. On the full layout, two people,
with the emergency stop in reach of one of them (see [`docs/SAFETY.md`](../SAFETY.md)).

Steps 1, 2 and 5 replace `kitt_mega` on the Mega or need the bench. Step 8 puts it back.

**Power ban (D-215 as amended by D-451).** No power returns to the layout, the test oval or any
replacement EX-CSB1 (command station or booster) until all of these are true: (1) the USB isolators
are bought and fitted in line, so that every USB link between an EX-CSB1 and the Pi, and the link
between the Pi and the Mega, goes through a fitted isolator, with no bare USB link from either
EX-CSB1 to the Pi, and each supply's 0 V is confirmed floating (D-451, D-327 item 2); (2) the H6
check of each thing that was connected during the 2026-12-15 fault and is powered again has passed
and is recorded (D-215, D-451); (3) `main` has passed the audit of D-660; (4) Ron has recorded in
`decisions.md` that 1 to 3 are met. Before power returns to the full layout, GFCI protection also
covers the layout's mains supply and the outlet that mains tools use (D-327 item 1, D-331, D-451),
and Ron records in `decisions.md` that it is fitted and tested. The owner confirmed this reading of
D-451 (row Q-141, 2026-12-22). None of this is met today: the isolators are not fitted. After Ron's
record, each power-on still needs a yes from the owner or the person at the hardware in that
session. Steps 1, 2, 5 and 8 power the Mega or a turnout controller. Whether a board may be powered
alone on the bench before the ban is lifted, with nothing connected to the track, an EX-CSB1 or the
Pi, and from which supply, is needed and not decided. Until it is, nothing that was connected during
the fault is powered (D-215, D-242). Steps 6 and 7 need track power and wait for all of this, and
for the [checks before track power](#before-track-power-first-power-on-checks).

## 1. Mega pin test

- Sketch: `firmware/arduino/mega_pin_test` on `main` (merged in #146); follow that sketch's README.
- Pass: every pin used by KITT passes. On 2026-12-16 the Mega passed 67 of 68 pins; D13 failed only
  the pull-up check, probably because of the onboard LED on that pin.

## 2. BD20 bench test

Every BD20 passes this test before it is fitted. No command station, no track power and no rails are
needed.

- Sketch: `firmware/arduino/bd20_bench_test` on `main` (merged in #148).
- Wiring diagram: [img/bd20-bench-test.svg](img/bd20-bench-test.svg). Printable version:
  [BD20 bench test sheet](https://claude.ai/artifact/7TPckzwax1QCgLHbqoFZgu).

![BD20 bench test wiring: sensor shield, drive loop through the BD20 hole, BD20 terminals, indicator LED and drive LED](img/bd20-bench-test.svg)

| From | Through | To |
|---|---|---|
| D22 (S) | 330 Ω recommended, 220 Ω minimum, then a wire passed **once** through the BD20 hole | D23 (S) |
| BD20 1 (GND) | | G |
| BD20 2 (LOGIC) | | D24 (S) |
| BD20 4 (V+) | | V, and the BD20 LED long leg |
| BD20 LED short leg | 330 Ω to 1 kΩ | BD20 3 |
| D30 (S) | drive LED (long leg first), then 220 Ω | G |

Nothing else connects to the drive loop. The resistor in the loop is required: without it, D22 and D23
short into each other.

Procedure:

1. Flash `bd20_bench_test.ino` (board: Arduino Mega or Mega 2560).
2. Power the Mega. The sketch cycles by itself: current on for 3 s, off for 3 s.
3. Watch both lights for at least five cycles.

| What you see | Result |
|---|---|
| Drive light and BD20 LED come on and go off together every cycle | Pass |
| Drive light cycles, BD20 LED stays dark | Fail: not detecting. Check the wire is through the hole and both ends are on D22 and D23, then try 3 turns |
| BD20 LED lit while the drive light is off | Fail: output stuck on |

Sensitivity check: change the loop resistor to 1 kΩ (about 5 mA). With 1 turn through the hole the
BD20 LED stays dark (under the 8 mA trip point). With 2 turns it lights (4 mA trip point). The trip
points are given for DCC, not this test waveform, so a result close to the line is confirmed on the
layout later.

The Serial Monitor at 115200 baud gives a timed test as well; see the sketch README.

## 3. Block isolation

Power off, feeders disconnected from the bus. Meter on continuity.

- Each block's red rail beeps only to itself, and each black rail only to itself.
- Repeat with every turnout thrown the other way.

## 4. No short, polarity matches

Power off. Unplug the feeders at the EX-CSB1 outputs; leave each block's feeders connected to its
bus. Test each district's bus and the programming track's bus, one at a time (D-440).

- Meter on resistance across that bus's red and black: open circuit with no loco on the track.
- Repeat with every turnout thrown the other way, and with every combination of T3 and T4: both
  closed, both thrown, and one of each. The known shorts on the south straight show only in some
  turnout positions (B5 with T3 and T4 closed, B6 with both thrown; D-323). They are not fixed. A
  short in any position fails this step. An unpowered meter cannot see a short that runs through a
  frog relay, because the relay is open with no power, so a pass here does not prove the south
  straight.
- At every gap, both sides match: red on the inner rail, black on the outer rail.

## 5. One turnout proved end to end on the bench

Before the frog relays are fitted to all four turnouts, prove one turnout and its turnout controller on
the bench (design D-395, D-397; a Mega version first, D-447):

- With the foul beam broken, or its sensor unplugged, the controller refuses to move the points (unknown
  counts as fouled, D-001, D-204).
- With the beam clear, the servo moves to both end positions, and each end-of-travel contact closes only
  at its own end. The turnout reports lined only when one contact is made and fresh.
- Breaking the beam while the points move stops them where they are; the position reads UNKNOWN and
  the frog-enable relay drops; nothing moves again until a fresh command (D-413).
- The route relay follows the point contacts, and the frog polarity changes with them: meter the frog
  against the red and black feeders in both positions.
- Stopping the controller's keep-alive leaves the frog dead.
- Nothing moves at power-up.

## Before track power: first power-on checks

Steps 1 to 5 are done without track power. Steps 6 and 7 are the first steps that put power on the
rails. Before them, each item below is checked and recorded: the date, the person, and the reading
or what was seen. This list is not a first power-on procedure. A written procedure (the order in
which the Pi, each command station and the track are powered) is needed and not decided. An item
whose method is not decided cannot be recorded as passed, so steps 6 and 7 wait for the owner's
decision on it.

- **Ron's record.** Ron has recorded in `decisions.md` that the power ban's conditions are met (see
  the power ban above).
- **Isolators in line.** A USB isolator is in the cable between the command station and the Pi, and
  another in the cable between the Pi and the hut 0 Mega (D-327 item 2, D-451). Check by eye that
  neither is bypassed: the booster has no USB cable to the Pi or to any other computer, and no USB,
  serial or other cable runs from either EX-CSB1 or from the track to the Pi, the Mega or anything
  earthed, except through these two isolators. How an EX-CSB1 or the Mega is flashed without
  breaking this is needed and not decided. The isolator model, its speed setting and the cable to
  the command station are TO CONFIRM.
- **Supplies floating.** The DC 0 V of the command station supplies and of the Mega supply is
  confirmed floating (not earthed) (D-327 item 2, D-451). How this is measured, and what reading
  passes, is needed and not decided.
- **Mega on its own supply.** The hut 0 Mega is powered by its own supply, not from the Pi's USB
  (D-242; see [installation.md](installation.md#power)).
- **H6.** The H6 check of each thing that was connected during the 2026-12-15 fault and is powered
  again has passed and is recorded (D-215, D-451). Some H6 checks need power (the BD20 DCC test,
  the loco decoder test); how those count as passed is needed and not decided.
- **Feeder connectors.** A plug-in feeder connector is fitted at every EX-CSB1 output that feeds
  the track, so the feeders can be unplugged (D-327 item 3, D-436). Not fitted yet.
- **Radios off.** The radios are off on both EX-CSB1 (D-553 (1), checked at commissioning). The
  KITT configuration is not flashed before the first power-on (D-553 (2)), so a command station's
  own Wi-Fi access point may come up. Ron's note in D-553: that power-on is done with no rail
  connected, or with the access point confirmed off by a scan.
- **No loco on the rails** until the coin test has passed in every district.
- **South straight.** The B5/B6 shorts are not fixed (D-323). No power reaches those blocks until
  their cause is found and fixed and the fix is recorded in `decisions.md`. Step 4 passing is a
  further check, not a replacement for that record.
- **Stops and booster.** Before the first live run, a latching TRACK POWER STOP is fitted and proven
  on the bench (D-441), and the booster bench checks and the handler that powers the booster's
  districts off when RailSync is lost are done (D-440). None of these is fitted or built. Steps 6
  and 7 put DCC on the rails. Whether they count as a live run is not decided, so they wait for
  these.
- **How track power is switched on.** No way of switching track power on for steps 6 and 7 is
  approved. It is needed and not decided. Do not improvise one, for example by typing commands at
  the command station's serial port.

## 6. Coin test

Track power on, under the power ban and the checks above. Lay a coin across both rails at the
farthest point from the command station, in each power district (D-440): the command station's main
district and the booster's districts A1 and A2, one at a time.

- Pass: the short protection trips, and the district stays off until a person restores it (D-441).
- A district that powers up again by itself is a fail, not a pass. A CSB1 without the KITT
  configuration keeps re-powering a short by itself ([`docs/lap-test.md`](../lap-test.md),
  "Shorts"), and D-553 (2) leaves that configuration unflashed at the first power-on. The latching
  behaviour of D-441 is not built, so this step cannot pass until it is built and flashed.
- On A1 and A2 the booster trips, not the command station; the command station sees trips on its
  own district only (D-440). Each district is tested on the unit that feeds it.
- If a district does not trip, or does not stay off, lift the coin and switch track power off
  straight away: a coin across a district that keeps re-powering gets hot. Do not run trains until
  the cause is found and fixed.

## 7. Detector check per block

Track power on, under the power ban and the checks above. Follow
[`docs/commissioning.md`](../commissioning.md) for each BD20:

- A loco or resistor wheelset on the block: that block, and no other, reads OCCUPIED.
- Lifted off: CLEAR.
- Lead unplugged at the detector: the block must read UNKNOWN, never CLEAR (D-001). Today it reads
  CLEAR, because the only thing on the input is the Mega's pull-up. The remedy is a presence wire in
  each detector plug (Ron's design requirement, `docs/full-size-layout.md`). It is not built and its
  pin is not assigned.
- Only when all three pass, mark the detector commissioned in the layout's `occupancy.toml`. No
  detector is marked commissioned until the unplugged-lead check is built and passes. The software
  does not rely on that alone: until a presence proof exists, KITT does not believe the CLEAR of any
  Mega detector, marked commissioned or not, and it believes any detector's CLEAR only while track
  power and that detector's district are proven live ([`docs/commissioning.md`](../commissioning.md),
  "Commissioned is needed, and it is not enough").
- Detectors on the booster's districts A1 and A2 are not commissioned until the Pi has proof of
  those districts (D-630).

## Full layout

The full layout (proposed) adds a CAN bus check: with power off, a meter across CAN-H and
CAN-L reads about 60 Ω. See [full-layout.md](full-layout.md#commissioning-and-maintenance-can-bus-check).

## 8. Re-flash `kitt_mega`

Re-flash `firmware/arduino/kitt_mega` after any bench sketch (steps 1 and 2), with the owner's yes in
that session and a saved .hex backup first (D-248). Confirm the READY line appears in KITT LINK before
running anything.
