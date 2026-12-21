# Safety

Overview: Safety expectations for hardware and software operations.
Details: Defines hardware interlocks, procedures, and safety defaults.

## Overview
Safety in KITT relies on hardware interlocks and conservative software defaults. Hardware must
always be able to override software, and loss of communication must result in a safe state.

## Safety rules from CLAUDE.md
This list gives the safety rules in `CLAUDE.md` ("Safety rules"), with the USB-only rule of D-267 and D-333. If this file and `CLAUDE.md` differ, `CLAUDE.md` governs and this file is out of date. Owner decisions are recorded in
`decisions.md` on the `coordination` branch.
- **CSB1 sole authority.** The EX-CSB1 is the only authority for track power and motion. Pi services
  authorize actions and never actuate motors or servos directly. EX-RAIL stays safe with the Pi offline.
- **Dry run by default.** The dispatcher, the Throttle window and the right-of-way planner send
  nothing unless deliberately armed. KITT LINK's viewer sends no command, except the one-word intents
  to the drive process that `CLAUDE.md` names (D-223).
- **Occupied block.** Never enter an occupied block, in any mode. The only exception is developer
  switch X13 (D-241), with the limits in `CLAUDE.md`. X13 and X14 are not built yet, and the Throttle
  window refuses both in every mode until they are. Unknown counts as occupied. Nothing automatic
  ever enters an occupied or unknown block.
- **Turnout IR foul check.** Any code that throws a turnout, or routes a train through one, refuses
  unless that turnout's IR check reports clear. Unknown counts as fouled. Besides the named test-oval
  exception for the supervised drive (below), the one exception is developer switch X14 (D-241): a
  throw by hand from the Throttle window, with the same limits as X13 (developer mode, the Pi
  password, no other component in the test, a warning, and a typed reason logged before the throw).
  Nothing automatic throws unchecked points. `CLAUDE.md` holds the full wording.
- **Named test-oval exceptions (owner-approved).** Exactly two, each on the test oval only, each use
  logged (who, when, what was typed):
  - The supervised drive (D-317): the operator's typed by-eye turnout checklist stands in for the IR
    foul check and lined confirmation, within M-01's limits.
  - The supervised lap's main loop with no occupancy sensor (D-315): only after lined confirmation
    (D-249) is built and D-302 is lifted, on the operator's typed "main loop is clear".

  Everywhere else D-001 holds and unknown counts as occupied. Nothing runs before D-215 is met. The
  lap's `--layout full` stays refused (D-316). Both exceptions are bound by D-323: no drive or lap
  goes through the oval's south straight (B5, B6, T3, T4) while the B5/B6 shorts are unfixed, so
  neither runs round the oval until they are fixed.
- **Debug mode.** It may bypass software interlocks. It never bypasses the e-stop, the stop sequence
  or power-off on a fault, and it is always logged. It is entered only from admin mode. No mode
  widens an approval (D-255).
- **Power ban (D-215).** No power returns to the layout, the test oval or any replacement command
  station until D-215 is met. The cause of the 2026-12-15 120 V fault is recorded in D-206. D-215
  requires the H6 checks of everything connected during the fault to have passed and to be recorded,
  on top of D-208 (the vacuum is gone; unplug to vacuum). Q-011 is decided (D-327, with D-331 adding
  GFCI protection for the full layout). Ron records in `decisions.md` that the condition is met.
  Until then the ban stays. A yes in a session does not cover this, and each power-on also needs the
  yes of the owner or the person at the hardware in the session doing it (see `CLAUDE.md`, "No power
  after the fault").
- **USB only (D-267).** Nothing is wired to the Raspberry Pi's GPIO header pins. The Pi connects to
  other boards only through its USB ports. On the layout the elevator control board (Rev H) connects
  to the Pi only through J5 (ISO7742DWR, then a USB-to-serial adapter; D-266, D-287, D-333).
- **KITT LINK is not a safety device.** Never use it to decide that power is off.

## Hardware Safety Checklist
- Emergency stop wiring is present and tested before live runs on the full-size layout.
- Track power and lift power circuits are independently isolatable.
- Limit switches and sensor confirmations are verified for every actuator.

## Operational Procedures
- Full-size layout: two-person rule for live tests with the train or lift energized.
- Full-size layout: verify emergency stop access and announce live test start/end.
- Test track layout: one person may run live tests, and an emergency stop is not required.
- Use a dry-run (no beverage) before any user-facing demo.

## Cleaning and power-off procedure (P5-41)
- Before the track is cleaned, and before any mains-powered tool touches the track (soldering iron,
  rotary tool, heat gun, vacuum), unplug the track feeders at the EX-CSB1 (D-208, D-327 item 3,
  D-436).
- A GFCI requirement for these tools is to be added later, when a GFCI is fitted (D-331). No GFCI is
  fitted or confirmed yet (D-319, D-436).

## Software Safety Expectations
- Commands require explicit confirmation from sensors where possible.
- Services must log all safety-related events.
- Any ambiguous sensor state defaults to STOP and alert.

## Missing Info for Further Development
- **Inputs**: Physical wiring diagrams and emergency stop circuit specs.
- **Outputs**: Required safety event logs and audit artifacts.
- **Actions**: Incident response flow, escalation, and reset procedure.
- **Methods**: Formal verification or validation approach for safety logic.
