# Full layout: distributed nodes (proposed)

**Status: proposal, 2026-12-16. Not built and not approved.** This page sets out how the full layout
(a loop of about 100 ft) could be controlled and wired with small microcontroller nodes spread around
the track, instead of running every servo, relay, LED, detector and reader wire back to one board.
The test oval ([installation.md](installation.md)) stays as it is.

## Overview

![Full layout, proposed: Pi, CSB1 and Mega in the control area; zone, elevator and fridge nodes around the loop on the track bus, CAN bus and 12 V accessory bus](img/full-layout-nodes.svg)

| Level | Equipment | Role |
|---|---|---|
| 1 | Raspberry Pi 5 | Governs the system. Authorizes moves; never drives motors, servos or relays directly |
| 2 | EX-CSB1 command station | Drives the trains, track power and turnouts. Sends turnout commands as DCC on the rails |
| 2 | Arduino Mega | Sensor hub and CAN gateway. Collects node reports over CAN and passes them to the Pi over USB |
| 3 | Zone nodes | One per turnout zone. Read turnout commands from their own rails; drive servos, frog relays and signal LEDs; read BD20s, IR foul sensors and RFID readers |
| 3 | Fridge and elevator nodes | Same bus and reporting as the zone nodes, with motor drivers and relays sized for their loads |

The Pi connects to the CSB1 and to the Mega over USB, each through a USB isolator.

## Turnout authority

The EX-CSB1 stays the only authority for track power and turnouts, as the safety rules in
`CLAUDE.md` require. Each zone node acts as a DCC accessory decoder: it reads the DCC signal from its
own rails through an optoisolator, and moves its turnouts when the CSB1 sends a command for them.
Turnout commands need no wire of their own, and EX-RAIL keeps working with the Pi or the Mega offline.

Each zone node also refuses to throw a turnout while that turnout's IR foul sensor reads fouled, so
the foul check is enforced at the turnout.

The alternative, where the Mega commands the turnout nodes over CAN, makes the Mega the turnout
authority and stops the turnouts when the Mega or the Pi is offline. It needs the owner's approval
and a change to the safety rules. **TO CONFIRM: which approach is used.**

## Buses

| Bus | Route | Notes |
|---|---|---|
| Track bus (red, black) | CSB1 to the block feeders, around the layout | 12 to 14 AWG; 20 to 22 AWG feeders. Each block keeps its own gaps, feeders and one BD20 on the red feeder, read by the local node |
| CAN bus | Mega to every node, as one line | Twisted pair, 120 Ω terminator at each end. Isolated CAN transceiver at each node. Bit rate TO CONFIRM |
| 12 V accessory bus and 0 V | 12 V supply to every node | Each node has its own 12 V to 5 V regulator for the node, servos, relays and LEDs. Wire size TO CONFIRM |

The buses are open lines, not closed rings. I2C (used on the test oval for the servo driver and the
MCP23017) only reaches a few feet, so on the full layout it stays inside a node.

## Zone node

![Zone node, proposed: DCC input, BD20s, IR foul sensors and RFID reader in; servos, frog relays and signal LEDs out; isolated CAN transceiver and 12 V to 5 V regulator](img/zone-node.svg)

- Board: Arduino Nano-class. TO CONFIRM: model.
- Frog relays follow the test oval rule: COM to the frog, NO and NC to the block feeders on the track
  side of that block's BD20.
- Each node sends a heartbeat on the CAN bus. If a node goes silent, the Mega marks every sensor on
  that node UNKNOWN, and KITT treats UNKNOWN as occupied.

## Role of the Mega

- It is the buffer between the layout wiring and the Pi: the CAN bus and every node connect to the
  Mega, which reaches the Pi through a USB isolator.
- It keeps the existing serial interface: the Mega turns CAN reports into the `OCC` and `TAG` lines
  that `mega_feed` and the occupancy engine already read on `/dev/ttyACM0`.
- It watches node heartbeats in real time.
- It can also be the node for anything wired near the Pi.

The Pi could join the CAN bus directly with an isolated CAN interface and drop the Mega. That puts
the Pi on the layout's field bus and needs `mega_feed` rewritten. Decide once the nodes are proven.

## Open items

- Turnout authority (above).
- Node count and placement, and which blocks and turnouts each node covers.
- Node board model, CAN transceiver, CAN bit rate and message format.
- 12 V supply size, bus wire size and the common ground point.
- Booster need for the full layout.
- Whether DCC-EX can talk to CAN nodes directly. This design does not rely on it.
