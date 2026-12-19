# System review (Phase 5)

Not started (2026-12-18). Order of work:

1. **Power and protection**, first, after the 120 V fault: supplies, grounding, GFCI, isolation between CSB1, Pi and Mega, fusing, the track power stop, what is certified. Inputs: H2, Q-010 to Q-012, PR #147.
2. **Communications**: USB, I2C, RS-485, the CAN proposals (Q-024), DCC.
3. **The beer chain**: order (RFID, KITT LINK), fridge, elevator, train, lift, delivery.
4. **The full-size layout** (about 170 ft): wiring, inventory, ordering, power districts, detection, huts.
5. **KITT LINK** as the tool for development, testing, operation and design, with Cirkitt.

Method: run Cirkitt's build, checks and ERC entry points (`cirkitt_build`, `cirkitt_checks`,
`cirkitt_erc`) headless against the wiring model, raise findings with the Cirkitt contributor, and
write each consideration here with its reason, cost and the decision needed.

## Early note: who commands a CAN turnout node (Q-042, 2026-12-19)

Written for the owner's request "elaborate on risk and mitigation and reliability concerns".
Engineering reasoning, not verified on hardware; nothing here checks what the flashed CSB1 firmware
supports.

**Option A: the CSB1 stays the only authority.** Turnout commands start in EX-RAIL on the CSB1 and
reach the node either as DCC accessory packets on the track bus (the PR #121 approach, decoded in the
hut) or through a CSB1-side bridge onto CAN. CAN then carries feedback: point position, IR foul
state, node health.
- Risks: the CSB1 needs the foul and point-position state before it throws, so a feedback path to it
  is required; whether EX-RAIL can take that feedback over CAN directly is not verified (through the
  Mega, as today, it can). If the CSB1 is down, no turnout moves; trains also stop, so the layout
  stays consistent.
- Mitigation: each node also refuses locally (IR not clear, point position unknown, power-up) as a
  second layer; the DCC accessory path is established technology.

**Option B: a node or the Pi may command a turnout.**
- Risks: more than one authority. A node or a Pi service could throw a turnout under a moving train
  or into a route the CSB1 has locked, because the CSB1 does not know. The Pi has no real-time
  guarantees and can crash mid-route. CAN frames carry no sender authentication, so one faulty node
  can command another. Harder to answer "who moved it". It reverses D-001 and the dry-run default for
  Pi services.
- Mitigation, if chosen: a node moves only with a route lock issued by the CSB1, holds position when
  the CSB1 heartbeat stops, enforces IR and occupancy locally (so each node needs occupancy data),
  logs every move. With those in place, B behaves like A with more parts.

**CAN reliability, either option.**
- Strengths: differential pair, CRC and error counters, automatic retransmission, and a node that
  keeps failing takes itself off the bus (bus-off).
- Weak points: one shared bus, so a transceiver stuck dominant stops all nodes; termination (120 ohm
  at both ends), stub length and bit rate must suit the run (about 52 m for 170 ft is within normal
  limits at 125 to 250 kbit/s); twisted pair kept apart from DCC track feeders.
- After the 120 V fault: a bus that reaches every hut also connects the grounds of every hut. A stray
  voltage on one node can travel the bus. Use isolated CAN transceivers and per-node supplies.
- Behaviour on loss of communication: a node holds position and never moves on its own; signals show
  Stop; nothing moves at power-up.
- Many nodes means firmware versions to track and update; record the version each node reports.

**Ron's recommendation:** Option A, with commands over DCC accessory packets from the CSB1, CAN for
feedback and health, local refusal in every node, and isolated transceivers. Owner decides (Q-042).
