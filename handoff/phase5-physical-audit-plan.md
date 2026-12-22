# Phase 5: physical connection audit (D-527)

Plan written by Ron XV, 03:42 UTC 2026-12-22 (20:42 Vancouver 2026-12-21, UTC-7). Owner's rule D-527 (start-here rule 4a):
a proposed solution is no good if it is not physically possible across the whole system. This audit comes before the
D-525 stakeholder report, and its results and diagrams are a section of that report.

## Question

Can the proposed KITT system be connected, powered and wired as drawn, with the hardware as it is actually designed?
For every part: what power input and what data ports does it really have? For every link and power path: do both ends
really mate, and does the whole system add up (pins, ports, current, levels, lengths, isolation domains)?

## Scope: every part in the proposed system

From decisions.md, system-review.md (steps 1 and 2, item K), the delivery basis of design, the layout study, the BOMs in
review/ (node-tc-bom-4-turnouts, rfid-bom-test-oval, test-track-order-list), main's hardware/parts/*.toml,
hardware/wiring/inventory.toml and kitt-system.toml, and the open PRs (#160 Rev H, #189 BOS-1, #193 IR sensors, #173
unloader and wall lift, #172 fridge). At least:

- Raspberry Pi 5 (replacement), its supply, USB ports (count, type, current), header (unused under D-267), Ethernet.
- EX-CSB1 x2 (command station, booster): power input, track outputs, RailSync, USB (CH340C), free GPIO and UART pins,
  I2C, the EX-MotorShield8874 option and what it takes; Wi-Fi state.
- Arduino Mega 2560 (KS0002 clone) as hut 0 and as four turnout nodes: power inputs (barrel, VIN, USB, 5 V pin),
  pin budget with every peripheral at once (MCP2515 SPI, PN532 readers, IR emitters and receivers, BD20 inputs,
  6N137 DCC tap, servo, frog relay, TBD62083 lamp lines, keep-alive), UARTs, XCK pins.
- CAN: MCP2515 module and ISO1042 (or the module actually sold), crystal, connectors, Cat5e pinout, termination,
  12 V separate cable (D-397); the SH-C30G USB-CAN gateway (connector, listen-only, driver).
- PN532 V3 readers: interface jumpers (SPI, I2C, HSU), logic level (3.3 V or 5 V), connector, lead length.
- NCE BD20: sense loop, output type and level, supply; IR emitters and receivers (part, supply, carrier); 6N137 tap.
- Servos, frog relays, TBD62083APG, lamp rail and keep-alive high-side switch (P5-10), signal heads and block lights.
- USB isolators (ADuM3160 boards): connector types each side, power each side, speed; the USB hub (Genesys 0610):
  ports, power, isolation domains (D-327).
- Rev H elevator board (#160): J5, J6, J2, ISO7742DWR, ESP32-S3-Zero, 24 V input; BOS-1 (#189): ESP32-S3-Zero, its
  USB, power; the USB-serial adapters for J5 and BOS-1 (not chosen).
- Supplies: every DC supply (voltage, current, connector, certification), the GFCIs, switched power bar, fuses (D-327,
  D-331, D-451); the e-stop loops (D-509, D-518): contacts into each Rev H J6 and J2, the boosters, the master.
- The #173 unloader and wall lift, the #172 fridge: motors, drivers, limit switches, link to the Pi or a node.
- Options still open: Nano node (D-395), PCA9685, MAX485 (RS-485 station bus), LCC or CBUS adapter (route c,
  R-route-c-check), 8874 shield.

## Method (a workflow, with adversarial checks)

1. **Part sheets.** One agent per area reads each part's datasheet or maker page (web) and the repo, and fills one
   row set per part: power input (connector, voltage range, current), every data port (connector or pins, protocol,
   logic level, count), mechanical notes (mounting, connector gender, cable). Every fact cites a source; anything not
   read is UNVERIFIED.
2. **Link check.** For every link in system-review.md's Map of links (step 2) and every power path in step 1, and every
   link the open cards propose: both ends, the cable, connector mating, logic levels, pull-ups, termination, length
   against the bus limit, isolation domain, and who powers each side.
3. **Whole-system sums.** Pin budget per Mega and per CSB1 with everything fitted at once (shields, shared buses);
   Pi and hub USB port count and current; each supply's current budget with margin; ground and isolation domains drawn
   as one diagram; connector and cable count for the test oval and the full layout.
4. **Adversarial check.** Separate agents try to break each "possible" verdict (wrong connector, a pin used twice, a
   3.3 V part on 5 V, a supply too small, a missing cable), and check every UNVERIFIED mark.
5. **Output.** A section "Physical connections audit (Phase 5, D-527)" in system-review.md: a per-part table, a
   per-link verdict (possible / possible with a stated change / not possible / UNVERIFIED with the check), the
   whole-system sums, and SVG diagrams (power tree, data links, isolation domains, per-node pin maps) for the D-525
   report. Findings that make a recorded decision or an open card physically impossible go to the owner as cards,
   each with 'Wait for stakeholder report' (D-526).

## Timing

Starts after the 05:30 UTC 2026-12-22 usage reset (one-shot cron in Ron XV's session), Opus, high effort, with the
5-hour stop line of D-521. joe-braun-FLOW's site information (due tomorrow, 2026-12-22 Vancouver) feeds the full-layout part.
