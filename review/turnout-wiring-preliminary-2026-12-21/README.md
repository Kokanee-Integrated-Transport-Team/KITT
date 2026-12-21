# Turnout node wiring: preliminary diagram (REFERENCE ONLY)

> **PRELIMINARY, FOR REFERENCE ONLY.**
> **Do not build from this diagram. Do not use it for purchasing.**
> **To be evaluated by Ron in Phase 5** (owner's instruction, 2026-12-21).

## What this is

`turnout-wiring.html` is a preliminary power and wiring diagram for the test oval's four turnout controllers, T1 to T4. It shows one Arduino Mega 2560 with a KEYESTUDIO KS0006 sensor shield per turnout, on CAN to the Pi (D-387, D-408), with each Mega's RFID readers (D-409). Open it in a browser; it is one self-contained file.

The same page is on claude.ai: https://claude.ai/artifact/3ke3TT5beJuTdkyveW1WYS (version 9).

It contains:

- A four-node system drawing: the CAN daisy chain, the gateway to the Pi, hut 0 and the CSB1 on USB, the 12 V feeds, the DCC taps per district, and the six blocks.
- Two one-node drawings: power (solid lines) and logic and data (dashed lines).
- A cable schedule with wire types, gauges and connectors.
- The point contact circuit, proposed Mega pins, a rough power budget, and the open points.

## Rule added after the review

- D-439 (Q-133): installed turnout Megas are flashed on the bench only, with the 12 V, DCC tap, frog feed and CAN unplugged first. The Pi never connects straight to a turnout Mega's USB port. Also written into docs/commissioning.md by PR #209.

## Status

- Asked for by the owner on 2026-12-21. Drawn by Bassam from the research notes and decisions listed below.
- Ron X reviewed version 2. Ron's five review points are included (frog feed from the detected side, point contact circuit, LCC RJ45 pinout, 12 V supply size, SPI sharing).
- Not approved, not a design issued for construction. Pin numbers, gauges and connector choices are proposals.
- The open points listed in the page must be settled in the Phase 5 evaluation before any build or order. They include the 12 V supply size, a separate servo regulator, SPI reach to the readers, the BD20 output wiring, and small parts that are not in the BOM.

## Sources

- `review/node-tc-bom-4-turnouts-2026-12-21.md`
- `review/rfid-bom-test-oval-2026-12-21.md`
- `review/dcc-feed-to-nodes-2026-12-21.md`
- `review/nano-node-lamps-i2c-can-2026-12-21.md`
- `review/turnout-interlock-2026-12-21.md`
- Decisions D-327, D-344, D-387, D-395 to D-397, D-400, D-408, D-409, D-412, D-413.

Nothing was built, bought or powered (D-215).
