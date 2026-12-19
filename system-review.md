# System review (Phase 5)

Started 2026-12-19 with the protection study (item 1, pulled forward for Q-011). Order of work:

1. **Power and protection**, first, after the 120 V fault: supplies, grounding, GFCI, isolation between CSB1, Pi and Mega, fusing, the track power stop, what is certified. Inputs: H2, Q-010 to Q-012, PR #147.
2. **Communications**: USB, I2C, RS-485, the CAN proposals (Q-024), DCC.
3. **The beer chain**: order (RFID, KITT LINK), fridge, elevator, train, lift, delivery.
4. **The full-size layout** (about 170 ft): wiring, inventory, ordering, power districts, detection, huts.
5. **KITT LINK** as the tool for development, testing, operation and design, with Cirkitt.

Method: run Cirkitt's build, checks and ERC entry points (`cirkitt_build`, `cirkitt_checks`,
`cirkitt_erc`) headless against the wiring model, raise findings with the Cirkitt contributor, and
write each consideration here with its reason, cost and the decision needed.

## Protection study for Q-011 (2026-12-19)

Packet: `family/R-protection-study.md`. Engineering reasoning from the recorded facts (D-206, Q-041,
H2, H6) and product listings read 2026-12-19. Nothing here is verified on hardware. No code or
standard is cited for an installation requirement: the province and the code edition are not
recorded (owner question 1 in `POWER.md` on `feature/control-enclosure`).

### What the fault shows

- Source: 120 V on probably one rail, from the power contact of the vacuum's wand or brush head (D-206).
- Damage needs a return path. The CSB1's barrel jack was unplugged, so its only connections were the
  rails and the USB cable to the Pi. Ron's reading (H2, not verified): rail, CSB1 track output, CSB1
  circuitry, USB 0 V, Pi, HDMI shield, display's earthed cord (if 3-prong), building earth, back to
  the source. The CSB1 burned where the current entered; the Pi was in the path.
- So two separate things went wrong: a mains source reached the rail, and the low-voltage system
  gave that source a path to earth. Each option below acts on one of these.
- People: a rail at 120 V is a shock hazard to anyone touching it and something earthed, whatever the
  layout's wiring. Only a device on the source's own outlet limits that (a Class A GFCI trips at 4 to
  6 mA to earth, `POWER.md` [G1, G2]).

### Options compared

| # | Option | In the D-206 fault | In normal operation | Parts and price ($CAD, listings read 2026-12-19) | Limits |
|---|---|---|---|---|---|
| 1 | GFCI on the outlet any mains tool used near the layout plugs into (cleaning tools first) | Probably trips, because the current returned through earth, not the neutral. If that outlet was already GFCI and did not trip, the return path was not earth and this reading is wrong (Q-046 b) | Protects people from any plugged-in tool that leaks to earth | Plug-in GFCI adapter: Southwire Shock Shield single outlet, Home Depot Canada 1001012526, 26.99, listed "UL/CSA"; Leviton 20 A GFCI plug, 1001898916, 45.98. Certification mark to confirm on the package | Covers only tools plugged through it. Damage can start before it trips. A battery tool needs none |
| 2 | GFCI on the layout's own outlet (the power bar) | No effect: the source was not on this outlet (H2) | Protects against a leak in the bar, a supply or a cord on the layout side | Same adapters, 26.99 to 45.98; a GFCI receptacle instead is mains work for an electrician | Several switch-mode supplies on one GFCI add leakage and may cause nuisance trips (not quantified) |
| 3 | USB isolators on CSB1 to Pi and Pi to Mega, with floating (not earthed) supplies on the CSB1 and the Mega | Removes the path through the Pi and the display. With the CSB1 floating, the current would have been limited to leakage; the Pi and display would have been outside the path. Whether the CSB1 itself survives is not established | Stops a track-side fault or ground difference from reaching the Pi and the Mega; breaks ground loops | Adafruit 2107 (ADuM3160, low and full speed USB, 100 mA on the isolated side): $34.95 USD at adafruit.com; DigiKey Canada $50.92 CAD (0 in stock on the listing read). Two needed: about $102 CAD. ADuM3160 rating 2,500 V rms for 1 minute (UL 1577); ADuM4160 is the 5,000 V rms part. Working voltage 560 or 645 V peak by datasheet revision; 120 V rms is 170 V peak | Equipment isolation, not a certified barrier for people. Full speed only: the CSB1's CH340 and the Mega's 16U2 are full speed devices (to confirm on the replacement boards). The CSB1's USB current draw when barrel-powered is not known; the isolated side gives 100 mA. Works only if nothing else ties the track side to the Pi or to earth (see open facts) |
| 4a | Fuse or DCC circuit breaker in each track feeder | The fault current went through the feeder. A fast fuse sized for track current might have blown; whether before the CSB1 was damaged is not calculated | Protects feeder wiring if the CSB1's own current limit fails | Inline blade fuse holder and fuse; price not searched (small). Sizing goes with `G-certified-psu` | Does not stop a source with a high-resistance path; does nothing for people |
| 4b | TVS diode across the CSB1 track output | A TVS clamps short spikes. Against sustained 120 V AC it conducts every half cycle and fails, usually short; with a fuse ahead of it, it acts as a crowbar that blows the fuse. Not designed, not verified | Absorbs switching spikes | Not priced | DCC-EX documentation found says nothing about TVS on track outputs. Not proposed without a design and a bench test |
| 4c | Disconnect the track feeders from the CSB1 before cleaning (a plug-in feeder connector at the CSB1 terminal) | Takes the CSB1 and everything behind it out of the path: the rails float alone | Also lets the track be isolated for inspection (`docs/SAFETY.md:12`, independently isolatable circuits) | Two-pole pluggable terminal or connector; small | Procedure-based. The TRACK POWER STOP in `POWER.md` (in the CSB1's DC input lead) does not do this: it cuts the supply but leaves the rails on the CSB1 outputs |
| 5 | Procedure alone (D-208: vacuum gone, unplug everything when vacuuming) | Removes the known source | Relies on people every time; covers only cleaning | None | Does not cover another source (a different tool, a lamp cord, a spill) |

### Ron's reading

The fault had two causes, so one device does not cover it. The lowest-cost set that acts on both:
option 1 for people (or battery-only cleaning tools), option 3 with floating supplies for the
equipment, and option 4c added to the D-208 cleaning rule. Option 4a is cheap and goes with the
supply shortlist. Option 2 is useful for the bar itself but did not apply to D-206. Rough parts cost
for 1, 3 and 4c: about 130 to 160 $CAD before tax, plus the supplies already planned under
`G-certified-psu`. Not verified on hardware; prices are listings, not quotes.

### Open facts that change the answer

1. Q-046 (a) and (b): whether the vacuum was on mains, and whether a GFCI outlet has been added.
2. H6: is the HDMI display's cord 3-prong? If not, the return path in H2 is wrong and needs another look.
3. Replacement CSB1 and Mega supplies (`G-certified-psu`, Q-012): Class I or Class II, and is DC 0 V tied to earth? Option 3 needs both floating.
4. The replacement CSB1's USB current draw when powered from its barrel jack (100 mA limit on the isolated side). H3, Q-047.
5. Anything else that ties the track side to the Pi bypasses option 3: the beer elevator on Pi GPIO (Q-053, `feature/bos-1`), the BOS-1 station powered from Pi USB, a servo board on the CSB1's I2C (PR #147) if anything on it also reaches the Pi. The NCE BD20 senses the feeder through a coil, so it adds no connection (to confirm).
6. Province and building: who may install a GFCI receptacle, and whether the office outlets are already GFCI.

### Decision asked (Q-011)

(A) Options 1, 3 and 4c, with floating supplies. (B) A plus option 2 on the layout bar. (C)
Procedure only (D-208). (D) Something else. Under D-215, power returns only after this is decided
and the H6 checks pass; the chosen hardware would be fitted before the first power-on.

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

**Does option A work at full-layout scale (about 170 ft)? (owner, 2026-12-19)**
- Commands: yes. DCC accessory addressing covers about 2,000 addresses, far beyond the turnout
  count; turnout commands are rare, so they use little DCC bandwidth; a longer layout gets power
  districts with boosters, which repeat the CSB1's DCC signal, so the authority stays with the CSB1.
  This is how large DCC layouts are normally run.
- Feedback needs design: the CSB1 must know each turnout's IR and position state before it throws.
  On the test table that comes through the Mega; at scale every hut needs a path (CAN or RS-485,
  Q-044) into a gateway the CSB1 reads. That gateway is the main open design item.
- EX-RAIL size: one CSB1 holds all routes and locking logic. How large a script it holds is not
  verified. Hut-local refusals (IR fouled, route locked, power-up) keep the safety checks working
  even with simple central logic.
- Single point of failure: if the CSB1 stops, everything stops. That is the safe direction, and the
  layout already depends on the CSB1 for track power.
- To check in Phase 5: the feedback gateway design, EX-RAIL memory on the CSB1, booster and district
  count.
