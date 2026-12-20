# Safety

Overview: Safety expectations for hardware and software operations.
Details: Defines hardware interlocks, procedures, and safety defaults.

## Overview
Safety in KITT relies on hardware interlocks and conservative software defaults. Hardware must
always be able to override software, and loss of communication must result in a safe state.

## Safety rules from CLAUDE.md
This list gives the safety rules in `CLAUDE.md` ("Safety rules") and the USB-only rule of D-267, which
`CLAUDE.md` does not yet name. If this file and `CLAUDE.md` differ, `CLAUDE.md` governs and this file is out of date. Owner decisions are recorded in
`decisions.md` on the `coordination` branch.
- **CSB1 sole authority.** The EX-CSB1 is the only authority for track power and motion. Pi services
  authorize actions and never actuate motors or servos directly. EX-RAIL stays safe with the Pi offline.
- **Dry run by default.** The dispatcher, the Throttle window and the right-of-way planner send
  nothing unless deliberately armed. KITT LINK's viewer sends no command, except the one-word intents
  to the drive process that `CLAUDE.md` names (D-223).
- **Occupied block.** Never enter an occupied block, in any mode. The only exception is developer
  switch X13 (D-241), with the limits in `CLAUDE.md`. Unknown counts as occupied. Nothing automatic
  ever enters an occupied or unknown block.
- **Turnout IR foul check.** Any code that throws a turnout, or routes a train through one, refuses
  unless that turnout's IR check reports clear. Unknown counts as fouled. The only exception is
  developer switch X14 (D-241), with the limits in `CLAUDE.md`. Nothing automatic throws unchecked
  points.
- **Debug mode.** It may bypass software interlocks. It never bypasses the e-stop, the stop sequence
  or power-off on a fault, and it is always logged. It is entered only from admin mode. No mode
  widens an approval (D-255).
- **Power ban (D-215).** No power returns to the layout, the test oval or any replacement command
  station until the H6 checks of everything connected during the 2026-12-15 fault have passed and are
  recorded and the owner has decided Q-011, on top of D-208 (see `CLAUDE.md`, "No power after the
  fault"). Each power-on also needs the yes of the owner or the person at the hardware in that
  session.
- **USB only (D-267).** Nothing is wired to the Raspberry Pi's GPIO header pins. The Pi connects to
  other boards only through its USB ports.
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

## Software Safety Expectations
- Commands require explicit confirmation from sensors where possible.
- Services must log all safety-related events.
- Any ambiguous sensor state defaults to STOP and alert.

## Missing Info for Further Development
- **Inputs**: Physical wiring diagrams and emergency stop circuit specs.
- **Outputs**: Required safety event logs and audit artifacts.
- **Actions**: Incident response flow, escalation, and reset procedure.
- **Methods**: Formal verification or validation approach for safety logic.
