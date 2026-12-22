# Full layout: turnout nodes (proposed)

**Status: proposal, 2026-12-16, updated 2026-12-21 for the owner's decisions to D-456. Not built.** This page sets out how the full layout
(a loop of about 100 ft) could be controlled and wired with a small microcontroller node at each
turnout, instead of running every servo, relay, LED, detector and reader wire back to one board. The test oval ([installation.md](installation.md)) stays as it is.

Printable version: [KITT full layout wiring page](https://claude.ai/artifact/QH7g62MkLHLEqJwTYLxR38).

## Overview

**The drawings on this page show the first proposal** (a Mega as CAN gateway, Nano-class nodes, a
single frog relay). Where they differ from the text below, the text and the decisions it cites govern.
TO CONFIRM: redraw them.

![Full layout, proposed: example track plan with turnouts T1 to T4, each with a node, servo, frog relay, signal LEDs and the BD20s of the blocks next to it; B6 as the fridge and elevator service block; track bus, CAN bus and 12 V accessory bus](img/full-layout-nodes.svg)

The track plan is an example: the test oval layout (two bypasses, four turnouts, blocks B1 to B6)
stretched to full length, with B6 on the south bypass as the fridge and elevator service block. That
block is a black box until it is designed. **TO CONFIRM: the full layout track plan.** Each turnout
on the real plan gets its own node, and each block's BD20 is read by the node nearest it. Which node
reads which BD20 is an example.

| Level | Equipment | Role |
|---|---|---|
| 1 | Raspberry Pi 5 | Governs the system. Authorizes moves; never drives motors, servos or relays directly |
| 2 | EX-CSB1 command station | Drives the trains, track power and turnouts. Sends turnout commands as DCC on the rails |
| 2 | CAN gateway to the Pi | A DSD TECH SH-C30G isolated USB-to-CAN adapter in listen-only mode, behind a USB isolator (Innomaker USB2CAN as fallback); no gateway heartbeat, and the nodes do not depend on it (D-400). The original Mega goes to EPICAC (D-203, D-408) |
| 3 | Turnout controllers (NODE-TC, tag `NODE-TC-`, D-225, D-304) | One at each turnout, beside it under the table (D-387). Takes the turnout command and operates that turnout's servo, frog relays and signal lamps (D-395, D-397); reads the BD20s of the blocks next to it, its IR foul sensor, and any RFID reader there (PN532 V3, 13.56 MHz, D-409, D-446). A long block with no turnout near it gets a node of the same kind |
| 3 | Service block (B6) | Fridge and elevator, with their own nodes and BD20. A black box until it is designed. The repo already plans ESP32 controllers for the lift, fridge and elevator (`hardware/wiring/inventory.toml`, `firmware/README.md`) |

The Pi connects to the CSB1 over USB through a USB isolator, and listens to the CAN bus through the
isolated gateway (D-400).

## Turnout authority

Decided (D-228): the EX-CSB1 is the only authority for track power and turnouts, as the safety rules in
`CLAUDE.md` require. Turnout commands start in EX-RAIL and reach each controller as DCC accessory
packets on its own district's track bus, through an optocoupler tapped upstream of every BD20 sense
loop (D-412). No node and no Pi service commands a turnout. EX-RAIL keeps working with the Pi offline.

Each turnout controller refuses to throw while its IR foul sensor reads fouled **or unknown** (D-001,
D-204, `CLAUDE.md`), so the foul check is enforced at the turnout. A turnout fouled while moving stops
where it is and reads UNKNOWN, with no automatic resume (D-413).

## Why this approach

- **Turnout commands on the rails.** An Arduino Nano running the
  [NmraDcc](https://github.com/mrrwa/NmraDcc) library is a common, proven DCC accessory decoder for
  servos, relays and LEDs. It reads the DCC signal already on the track, so turnout commands need no
  extra wiring and the CSB1 stays the turnout authority.
- **Sensor reports on CAN.** DCC accessory commands are one-way, so BD20 readings need their own path
  back. CAN is what the NMRA LCC and [MERG CBUS](https://merg.org.uk/resources/cbus2) layout buses
  use: 125 kbit/s, good for about 300 m
  ([OpenLCB CAN physical layer](https://openlcb.sourceforge.net/trunk/srpdrafts/CanPhysicalTN_201107.pdf)),
  terminated at the two ends only, with short stubs to each node.
- **Not I2C.** DCC-EX connects remote sensors over I2C
  ([DCC-EX I/O and HAL](https://dcc-ex.com/reference/developers/hal-config.html)). At 100 ft that
  needs bus extenders, and the common extender chip is listed as discontinued by
  [NXP](https://www.nxp.com/products/P82B715PN). It also puts field wiring on the CSB1.
- **Not a central detector panel.** Running every block feeder back to one board near the CSB1 makes
  100 ft feeder runs, with voltage drop that can stop the short protection tripping.

## Buses

| Bus | Route | Notes |
|---|---|---|
| Track bus (red, black) | CSB1 to the block feeders, around the layout | 12 to 14 AWG; 20 to 22 AWG feeders. Each block keeps its own gaps, feeders and one BD20 on the red feeder, read by the local node |
| CAN bus | Gateway to every node, one chain | Cat5e, node to node, never a star or branches. 120 Ω terminator at the two ends only. Isolated CAN transceiver at each node. See [CAN bus cabling](#can-bus-cabling) |
| 12 V accessory bus and 0 V | 12 V supply to every node | Each node has its own 12 V to 5 V regulator for the node, servos, relays and LEDs. Wire size TO CONFIRM |

The buses are open lines, not closed rings. I2C only reaches a few feet, so on the full layout it stays
inside a node.

## CAN bus cabling

- **Cable:** Cat5e, one cable with four twisted pairs. Wires land in screw terminals at each node;
  RJ45 jacks are optional.
- **One chain:** the cable runs node to node, from the gateway end through every node to the last one.
  Never a star or branches.
- **Termination:** a 120 Ω resistor across CAN-H and CAN-L at the two far ends of the chain only.
- **Workmanship:** keep the blue pair twisted to within about 1 cm of the terminal. Label each cable
  end with the node it goes to.
- **No power on the Cat5e:** it is for CAN, ground and low-current signals only. The 12 V accessory
  power runs on its own heavier wire.
- **Isolated CAN transceiver at each node,** so a fault at one node does not travel along the bus to
  the others (the 2026-12-15 surge travelled over USB). Common MCP2515 boards are usually not
  isolated: check when buying. TO CONFIRM: transceiver model and bit rate.

Colour rule, the same at every node:

| Wire | Use |
|---|---|
| Blue | CAN-H |
| White/blue | CAN-L |
| Brown and white/brown | Ground (both together) |
| Orange and green pairs | Spare, left unconnected |

## Commissioning and maintenance: CAN bus check

With power off, a meter across CAN-H and CAN-L reads about 60 Ω (the two 120 Ω terminators in
parallel). Any other reading means a terminator is missing or extra.

- **Commissioning:** do the bus check before the first power-up of the chain, after the bench test of
  the gateway and two nodes on 100 ft of Cat5e.
- **Maintenance:** repeat the bus check after any change to the CAN wiring: a node added, moved or
  replaced, or a cable re-terminated.

## Turnout node

![Turnout node, proposed: DCC input, BD20s, IR foul sensors and RFID reader in; servo, frog relay and signal LEDs out; isolated CAN transceiver and 12 V to 5 V regulator](img/turnout-node.svg)

- Board: TO CONFIRM for the full layout. The test oval uses an Arduino Mega 2560 per turnout (D-408); the
  NODE-TC design (D-395) was drawn for a Nano and needs a Mega version first (D-447).
- Frog relays follow the test oval design: a route relay switched by the point contacts in hardware and a
  frog-enable relay on the keep-alive (D-395, D-397), fed from the track side of that block's BD20.
- Each node sends a heartbeat on the CAN bus. If a node goes silent, the Pi-side reader marks every
  sensor on that node UNKNOWN, and KITT treats UNKNOWN as occupied. TO CONFIRM: where that reader
  lives now that the Mega is not the gateway (D-400).

## Role of the Mega

Superseded (D-400, D-203, D-408): the Mega is not the CAN gateway. The Pi listens to the CAN bus
through the isolated SH-C30G adapter in listen-only mode, and the original Mega goes to EPICAC. The
`OCC` and `TAG` lines that `mega_feed` reads today need a CAN-side replacement: TO CONFIRM.

## Open items

- Q-044: the RS-485 or CAN link for huts and lifts, deferred until after Phase 5.
- The full layout's length: design for about 100 ft with room for about 170 ft (D-224).
- The full layout track plan, and so the number of turnout nodes and which blocks each node reads.
- The service block design: fridge, elevator and lift, and whether their nodes are the planned ESP32
  controllers.
- Sensor and light work on the controllers: decided for turnout signals and the block lights near a
  turnout (D-320) and for the RFID readers (D-409); the rest of the move off the Mega needs the owner's OK.
- Node board model, isolated CAN transceiver model, CAN bit rate and message format.
- 12 V supply size, bus wire size and the common ground point.
- Booster need for the full layout.
- Whether DCC-EX can talk to CAN nodes directly. This design does not rely on it.
