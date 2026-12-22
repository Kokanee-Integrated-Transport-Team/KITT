## D. Communications and physical possibility (D-527)

This is a paper review: nothing has been bought, built, wired, flashed or powered for it (D-215 as amended by D-451).

This section answers the following.

1. How does each part of KITT talk to each other part, and why is it arranged that way? (D.1)
2. Which communication choices are still open, and what are the options? (D.2)
3. Can the proposed hardware actually be connected as designed, considered as one whole system? (D.3, the owner's standing rule D-527)

Sources: the coordination branch system-review.md, Phase 5 step 2 "Communications" (system-review.md:471-1112), "Physical connections audit" (system-review.md:1277-1882), item J (system-review.md:1884 onward) and steps 3 to 5; the dashboard question cards; main at 01e24ed for the current code. Identifiers are listed under "How to read this report". Anything not verified is marked UNVERIFIED.

**Terms.** Every term is defined once, in the glossary at the end of this report. This section relies most on: CSB1; DCC; EX-RAIL; RailSync; District; Pi; USB isolator; CAN; Turnout node; Gateway; Listen-only; Latch, "lined"; Route c; BD20; Rev H, J5; BOS-1; Station bus; Port owner; Hut 0; EPICAC; Glacier Station; 8874 shield; PN532; SPI, I2C, UART; VBUS; Open collector; Physical possibility.

### D.1 Communications as designed

#### D.1.1 The rules that shape every link

The link design follows from these owner decisions.

1. **One authority for motion.** The command station CSB1 is the only device that moves trains or throws turnouts (D-001, D-228). No node and no Pi service commands a turnout on its own (D-228). A person may throw a turnout by hand from the Throttle at the Pi's own screen; that command goes through the CSB1 as DCC and the node applies its IR and route-in-use checks (D-548, P5-116).
2. **Commands out one way, feedback back another.** Commands leave the CSB1 as DCC on the rails (speeds, throws, signal aspects; D-228, D-320, D-412). The only proof that a command was acted on is the node's point contacts, reported on CAN (system-review.md:485).
3. **The Pi connects only through its USB ports** (D-267). Nothing is wired to the Pi's header pins. Ron's reading of D-267 is that no Pi-to-board link can be wireless; D-553 (1) turns the radios off on every layout board, with 13.56 MHz RFID sensing allowed.
4. **Every Pi link to a layout board crosses an isolation barrier.** USB isolators for the command station and the hut 0 Mega (D-327), for the CAN gateway (D-400 (3)) and for BOS-1 (D-503, D-520); the Rev H boards use their own ISO7742DWR on J5 (D-333).
5. **The CAN gateway only listens** and sends no heartbeat; the nodes do not depend on hearing it (D-400 (2)).
6. **No safety stop travels over a Pi link.** Every e-stop is hardwired and none runs through the Pi (D-509). Where the Pi takes part, its silence is what stops things: each machine stops by itself when the Pi falls silent (D-267, D-545 (2); D-540 for the passive hold when power is removed), and the CSB1 stops every loco and withdraws "lined" when the Pi stops refreshing it (D-441, D-400 (1)).
7. **Unknown counts as unsafe** (D-001). A link that is silent, stale or swapped counts as unknown; unknown blocks count as occupied.
8. **One owner per port, fixed names, identity first.** Every KITT USB device gets a fixed name and its identity is checked before the first write; J5 and BOS-1 adapters have a serial number (FTDI or CP2102N class); every machine and BOS-1 link has a written link spec before use (D-002, D-545).
9. **The Pi is not a server.** It joins the office network by Wi-Fi as a client only, with no SSH and a firewall that blocks every incoming connection (D-544); no screen-sharing server (D-553 (3)).

#### D.1.2 Diagram

Figure D1 (fig/D1-links-test-oval.svg) shows the links on the test oval with their medium, connector, logic level and isolation; the district presence detectors appear only as a note in the command station box, and D.1.3 gives their row. The physical audit's figures show the same system in more detail and are not redrawn here: review/physical-audit/data-links.svg (every data link with its connector) and review/physical-audit/isolation-domains.svg (every ground domain and the barrier between it and the Pi).

![Figure D1. Test oval communications as designed: every link with medium, connector, logic level and isolation](fig/D1-links-test-oval.svg)

*Figure D1. Test oval communications as designed: every link with medium, connector, logic level and isolation. File: fig/D1-links-test-oval.svg.*

#### D.1.3 Every link on the test oval

Who talks to whom, what each link is for, and what happens when it fails. "Today" means main at 01e24ed and the parts in hand; nothing below is powered. The station bus, a full-size option, is listed after the table.

| Link | Ends: who talks to whom | What travels, and in which direction | Medium, connector, logic level | Isolation | If it fails | Today |
|---|---|---|---|---|---|---|
| Command station serial (L-2) | Pi and command station CSB1 | Pi to CSB1: allowlisted DCC-EX text commands (speed, power, status), and later the `</ LATCH id>` and Pi-alive refresh (D-249, D-441). CSB1 to Pi: replies, power state, turnout echoes | USB-A to USB-C at the CSB1 (CH340C), 115200 baud, CSB1 logic 3.3 V; lead with VBUS open required (L-2, PA-1) | Adafruit 2107 #1 (D-327); its chip ratings not read (PA-14, U-1) | End of file gives LinkDown; nothing reopens; a loco keeps its speed (accepted gap). The Pi-alive expiry that would stop it is not built (P5-103, P5-136) | Port by kernel name /dev/ttyUSB0, held by "whichever program has it open" (main CLAUDE.md:81); isolator not fitted |
| Booster serial (L-14, L-37) | None in operation | Flashing only | USB-C, from a PC through its own isolator | n/a | Opening its port resets the booster (P5-135) | No Pi link: not possible (no port left, and an unisolated lead joins the A1/A2 track to the Pi) |
| RailSync (L-25) | Command station output to booster J110 | The DCC waveform the booster amplifies; one-way | Twisted pair under 0.5 m; from B2's terminal as drawn (PQ-111 open) | TLP2361 optocoupler at the booster input, 3750 Vrms | Booster turns its outputs off after 100 ms unless a handler says otherwise; the DCC-EX documented script re-powers on RailSync return (P5-110); a B2 short also drops A1 and A2 (P5-127) | Booster script not written; input resistor overdriven at 12 to 16 V (PA-24) |
| DCC on the rails | CSB1 outputs to every loco decoder | Speeds, functions, e-stop packets; one-way | Rails | Floats with each CSB1 supply (D-327) | A district with power and no DCC reaches no decoder with any stop (P5-109) | Not audited physically (L-100, UNVERIFIED) |
| DCC tap to each node (L-49) | District bus far end to each turnout node's 6N137, into Mega D3 | Accessory packets (throws) and signal aspects; one-way | 22 AWG twisted pair | 6N137 optocoupler, 5000 to 5300 Vrms | A dead district gives signals red and nothing lined (D-412); an edge count can read PWM or noise as live (P5-108; PQ-116 open, D.2.12) | Tap parts on no order list (PA-21) |
| Turnout CAN chain (L-41 to L-44, L-114) | Four turnout nodes to the gateway | Point position, IR foul state, district live, node health, RFID tags, and BD20 state if PQ-115 (a) is chosen; nodes to Pi only | Cat5e, RJ45 to NMRA S-9.7.1.1 (pin 1 CAN_H, 2 CAN_L, 3 and 6 CAN_GND), 125 kbit/s proposed, 120 ohm at each end, about 5 to 7 m | ISO1042 at each node: 5000 Vrms for 1 minute, 1060 Vrms working (P-18, system-review.md:1349; step 2's map, system-review.md:522, quotes the working figure), with its R1SX supply in parallel (1 kVDC 1 s, PA-20); isolated island (D-397) | No message set, freshness rule or node id rule exists (P5-105, P5-106); on CAN loss the Pi unlatches at expiry (P5-117) | No node firmware; no CAN code on the Pi (main 01e24ed: no can0, AF_CAN, SocketCAN or gs_usb in services, deploy, kitt or firmware) |
| Gateway to Pi (L-3) | SH-C30G to the Pi, as network interface can0 | Every CAN frame, received only | USB-A to USB-B (1 m lead supplied) | 2107 #2 plus the gateway's own barrier, whose rating is not published (PA-44) | can0 disappears on USB loss; listen-only is not restored after a replug unless configured (P5-115) | Not bought; nothing sets listen-only |
| Hut 0 Mega (L-4) | Pi and hut 0 Mega 2560 | Mega to Pi: occupancy and tag lines every 1 s; Pi to Mega: lamp letters and '?' | USB-A to USB-B (16U2), 115200 | 2107 #3 (D-327) | Occupancy stale at 5 s and counted occupied; DTR reset after 3 s of silence (system-review.md:524) | Owned by mega_feed at /dev/ttyACM0 (main CLAUDE.md:82); isolator not fitted |
| BD20 outputs (L-50) | Each BD20 to the Mega that reads it | Block occupied or clear | Wire; open collector read with a pull-up | BD20 transformer, not rated | An open lead reads CLEAR; the D-378 loop-back test is not designed (L-51 UNVERIFIED) | Landing open: hut 0 (merged O&M) or the turnout Mega (D-456); PQ-115 and D-541 (6) wait for this report |
| Rev H J5, four machines on at least five boards (L-10; the unloader needs a second board, L-68, BC-310) | Pi and the elevator, fridge, Glacier Station unloader (two or more boards) and wall lift boards | Pi to board: GO, STOP, RESET, STATUS, PING. Board to Pi: heartbeat every 1 s, state, and the unloader's train release and interlock data (D-425, D-481) | USB from hub H1 (7 to 10 devices with every Rev H board, U-318) to one USB-to-serial adapter per board, then an XH-4 lead to J5 (VISO, GND_ISO, TXO, RXI), 3.3 V TTL, 115200 | ISO7742DWR on each board, 5000 Vrms (D-333) | No Pi heartbeat in the protocol yet; RESET makes the cart home (P5-102). Each board must reach its own safe state on Pi silence (D-267, D-545 (2)) | No Pi service exists. J5 and the motor connector J3 are the same part (PA-6, Q-180 open); the only written J5 table is Rev G and would damage a Rev H isolator (PA-29) |
| BOS-1 (L-11) | Pi and the order station | Station to Pi: card taps (requests). Pi to station: OK, NO, DONE, CANCEL, TEST. Heartbeat both ways every 1 s | 2107 #4, then a 3.3 V USB-to-serial adapter, 3-wire TTL, 9600 8N1, adapter VCC not connected | 2107 #4 (D-503, D-520) | Station goes offline after 3.5 s; a late answer can put station and Pi out of step (P5-138); display and request only, no actuator | 2107 #4 not fitted; until it is, the perfboard link departs from D-267 (step 1 P5-45). Perfboard works on the bench; board v1 cannot be fitted or run behind the isolator (L-12, L-81, PA-33) |
| Keyboard and mouse (L-13) | Operator to Pi | Typed answers to the run's ON and GO prompts | USB HID on hub H1 | Pi domain | n/a | Wired keyboard advised; PQ-118 waits for this report (D-544 (4)) |
| Display (L-18) | Pi to the KITT LINK screen | Picture only | Micro-HDMI to HDMI | A 3-prong display cord earths the Pi through the HDMI shield (PA-56) | n/a | Screen position waits for this report (D-543) |
| Pi network (L-17) | Pi to the office network | Outgoing only: git fetch, NTP, Claude sessions | Wi-Fi client (D-544), Ethernet allowed | n/a | No layout input may arrive over a network (P5-132) | Interface decided: Wi-Fi client (D-544); coverage at the enclosure UNVERIFIED (L-17) |
| District presence detectors (L-33 to L-35) | One 6N137 detector per district (B2, A1, A2; D-440) to the command station CSB1 | District live or dead, for EX-RAIL; one-way | 6N137 output to a direct header pin (IO4, IO13, IO18 or IO26, without the 8874 shield, L-34) or to a 3.3 V I2C expander on Qwiic (with the shield, L-35) | 6N137 optocoupler | A polled expander cannot count edges and can keep a stale "live" (P5-108); see D.2.12 | Not designed and not on the BOM (P5-32); detector supply not possible as drawn (L-33: no 5 V at the CSB1); read path possible with a stated change (L-34, L-35); system-review.md:519 |
| Hut 0 I2C (L-97) | Hut 0 Mega to the PCA9685 temperature bar (0x43) and the planned EPICAC boards | Bar and lamp data, Mega to boards | I2C | None (one board group) | 3 ms timeout, outputs dark (OE), retry each second; no safety output after D-421 (P5-146) | UNVERIFIED: no area checked pins, pull-ups, supply or OE (L-97; system-review.md:527) |
| Grove 125 kHz reader (L-98) | Grove 125 kHz RFID reader to hut 0 Serial2 | Tag reads, reader to Mega | UART on hut 0 Serial2; VCC 4.75 to 5.25 V | None (hut 0 group) | Not analysed; listed by PA-48 as a link no audit area checked | UNVERIFIED: current and connector pitch not published (L-98; system-review.md:524) |
| Turnout Mega SPI (L-41, L-45) | Each turnout Mega to its MCP2515 (CS D53) and about 3 PN532 readers (CS D22 to D24), as drawn | CAN frames to and from the controller; tag reads from the readers | SPI on D50 to D52; 6-core shielded reader leads to the block ends | None between the readers and the MCP2515 | A reader or lead fault silences the node on CAN (P5-118) | As drawn not possible (level margin and clamp current, J-14); readers on HSU proposed (D.2.6); system-review.md:528 |

**Full-size option, not a test oval link.** Station bus (L-82, L-113): the Pi and the order stations and machines at full size; requests and commands, with the Pi transmitting; RS-485 or a second CAN segment on Cat5e; an isolated adapter at the Pi (not chosen, L-110). Option only (D.2.7 (c)).

Links that are not designed at all: the wellness room hatch command path (Q-155, deferred by the owner to research task R-wall-hatch, D-502); a camera "from the beer train" named in a systemd unit, which implies a radio on a moving train (main deploy/systemd/system/kitt-camera.service:2; L-99 UNVERIFIED; against D-553). The track lift is no longer in the design (Q-168, D-524, 03:25 UTC 2026-12-22, 20:25 Vancouver 2026-12-21, UTC-7).

#### D.1.4 Who talks to whom

- **Commands.** A person at KITT LINK or an EX-RAIL sequence asks the command station CSB1. The CSB1 sends DCC on its outputs. The booster repeats it from RailSync. Decoders and turnout nodes act on it. The Pi only sends allowlisted strings over its USB link; the allowlist is widened only through a PR the owner approves (D-255). A person may throw a turnout by hand from the Throttle at the Pi's own screen; the command goes through the CSB1 as DCC and the node applies its IR and route-in-use checks (D-548, P5-116).
- **Turnout feedback.** Each node reports its sensed position on CAN. The gateway passes every frame to the Pi without sending anything back. The Pi sets the CSB1 latch for a turnout only from a fresh report of that position (D-249, P5-104). EX-RAIL moves a train through the turnout only while that latch is set.
- **Occupancy.** BD20s report to whichever Mega reads them. Today that is hut 0 over USB, and no designed path takes occupancy to EX-RAIL (P5-107; D.2.1). Under D-567 (JQ-5 (a)) a turnout block counts occupied while any turnout in it is not lined, its frog is dead or its node is silent; the rule goes into the Pi's occupancy.py and the EX-RAIL path (system-review.md:2054).
- **Machines and BOS-1.** The Pi and each board talk on their own isolated serial link, with a heartbeat each way and a written link spec (D-545). Each board decides its own safe state on silence.
- **What the Pi never does:** transmit on the turnout CAN chain (D-400 (2)), command a turnout on its own (D-228; a hand throw by a person from the Throttle is allowed, D-548), act as a stop (D-509), take a layout input over a network (P5-132), or accept incoming connections (D-544, D-553).

#### D.1.5 The listen-only gateway (D-400)

**How it works.** The SH-C30G receives every frame on the CAN chain and transmits nothing: no data, no acknowledgement, no error frame. The nodes broadcast their state on a fixed period whether or not anyone listens.

**Why.** D-228 makes the CSB1 the only authority; a gateway that cannot transmit cannot command a node. D-400 (2) removed the gateway heartbeat, so no node function depends on hearing the Pi.

**What it means for the rest of the design:**

1. The Pi cannot send anything to the nodes. Street lamps are switched by a clock on each node (D-555), not by the Pi. Block lights 2 to 4 at full size have no data path (D.2.9). D-545's "heartbeat each way" cannot be met literally on CAN (D.2.5).
2. Pi silence is covered at the CSB1, not at the nodes: the lined latch expires on its own (D-400 (1)) and the Pi-alive expiry stops every loco (D-441). Neither is built; DCC-EX latches have no expiry of their own (review/route-c-check-2026-12-22.md section 5).
3. A listen-only device does not acknowledge frames. With only one node powered, its frames get no acknowledgement and it retransmits without end; bring-up and commissioning need at least two active nodes (PA-52, P5-105).
4. Listen-only is a setting on the Pi, not a property of the adapter (P5-115). A replug can bring can0 back in normal mode. The design therefore needs a deploy file that brings can0 up only in listen-only mode at 125 kbit/s, a start-up check that refuses to run otherwise, no transmit socket in any Pi service, and node firmware whose receive filters reject every frame (P5-115, P5-116). Nothing on main does any of this yet.

**Expansion (D-569).** Listen-only sets no node count limit: the gateway sends nothing, so a node added at the far end of the chain needs, at the Pi, only its inventory row (the Pi accepts a node only when its id, tag and turnout match that row, P5-106). One gateway serves the full build-out (system-review.md:3281). The limit is the other direction: every Pi-to-node function added for growth must travel as DCC (D.2.9 (a)) or be local to the node (street lamps by node clock, D-555), because D-400 (2) gives the Pi no path onto the chain. No advice changes.

#### D.1.6 No safety stop travels over a Pi link

| Stop or safe state | How it acts | Role of the Pi | Source | Status |
|---|---|---|---|---|
| Master e-stop | Drops track power (both CSB1 DC inputs) and station power, hardwired | None | D-509 | Not designed. A DC cut alone does not latch: the CSB1 runs on from USB, its driver resumes and the booster re-powers on RailSync (PA-1; Q-181 open, PAQ-1). Whether it also drops the 12 V node supplies is open (Q-194 PQ-404): with the nodes powered, CAN reports continue after a stop; with the nodes off, every block reads unknown after every stop (system-review.md:3495-3504) |
| Station e-stops ES1 to ES7 | An NC contact in each Rev H J2 (motor power) and an isolated contact in J6 (the firmware stop input) | None; showing their state on KITT LINK is open (D.2.10) | D-509, D-518, PA-30 | Not designed; needs one relay per station (PA-30) |
| Latching TRACK POWER STOP | Hardwired; release must not restore stored speeds | None | D-441 | Not designed (PA-1) |
| Machine safe state on Pi silence | Each board stops and latches by itself; passive safe state proven with power removed; unloader plates open, can lowered | Pi silence triggers it; no Pi command needed | D-267, D-511 (2), D-540, D-545 | Protocol has no Pi heartbeat yet (P5-102) |
| Pi-alive expiry on the CSB1 | EX-RAIL stops every loco when the Pi stops refreshing it | The refresh keeps trains running; its absence stops them | D-441 | Not built; needs one standing CSB1 writer (P5-103) |
| Lined latch expiry | EX-RAIL drops "lined" unless refreshed | As above | D-400 (1) | Not built |
| Node fail-safe | Dead district gives red and no "lined"; the keep-alive drops servo, lamps and frog on a hang | None | D-397, D-412 | The ordered 2N7000 cannot switch the servo or lamp rail (PA-3) |
| Station holds at the CSB1 | Stop beams and the unloader's not-home hold checked by EX-RAIL | Meant to work with the Pi offline | D-511 (4), D-517 | No physical path to the CSB1 yet (P5-301; D.2.8) |

Rule: the Pi may refuse a start, and may add a stop request (a stop moves nothing, D-495), but no stop depends on the Pi or on a Pi link working.

#### D.1.7 Loss of DCC against loss of CAN

From P5-117 (system-review.md:702-708):

| Case | What happens | What stops a train |
|---|---|---|
| DCC lost at a node, CAN working | No throws, stale aspects, signals red, "lined" lost; the node reports its district dead on CAN (D-412) | Nothing new moves through that turnout; locos already in a powered district with no DCC are reached only by removing power (P5-109) |
| CAN lost at a node, DCC working | The node keeps acting on DCC; its reports stop; the Pi unlatches at expiry and EX-RAIL withdraws the proceed | Needs a running Pi or the D-400 CSB1 expiry (not built) |
| Both lost, or CAN lost with the Pi down | No reports, no Pi | Only the D-441 Pi-alive expiry stops a moving train; the D-400 expiry withdraws "lined". Neither is built |

If the BD20s land on the nodes (D.2.1 option (a)), a CAN loss is also an occupancy loss, and every affected block counts occupied. Under D-567 (JQ-5 (a)) a turnout block counts occupied whenever its node is silent, whichever board reads its BD20, so a CAN loss at a node makes that node's turnout blocks occupied under every D.2.1 option.

#### D.1.8 What exists on main today (01e24ed)

Checked at 01e24ed (PR #92 merged 20:46:39 UTC, 13:46 Vancouver, UTC-7, D-570). #92 changes only Cirkitt files (docs/cirkitt-designer.md, docs/link-monitor.md, services/pi_services/cirkitt_dcc.py, cirkitt_gui.py, cirkitt_scope.py and two tests); the lines cited below read the same as at 8f52c19.

- The port table lists two links: the CSB1 at /dev/ttyUSB0 and the hut 0 Mega at /dev/ttyACM0 (main CLAUDE.md:81-82).
- The udev rules file has only commented examples, so no fixed device names exist (main deploy/udev/99-kitt-devices.rules:8-17).
- No Pi code reads CAN (no can0, AF_CAN, SocketCAN or gs_usb under services, deploy, kitt or firmware).
- The Throttle refuses `</ LATCH>` and `</ UNLATCH>` (main services/pi_services/throttle_modes.py:278-279).
- The command station config sets ENABLE_WIFI false and leaves MAX_CURRENT commented out (main kitt/ex-csb1/myConfig.h:21, :28). It takes effect only once flashed, which D-553 (2) puts after the first power-on.
- Step 2 found that nothing on main could drive a train (live laps and drives refused in code, the Throttle window a dry run) at main 3aeddf1, apart from prog_reader's `<R>` read, which pulses the motor of a loco on the programming track (system-review.md:485). Not re-checked at 01e24ed: UNVERIFIED for the current head.
- PR #93 (Cirkitt Designer LIVE panel, read only) is not on main. It was retargeted to main after #92 merged (D-570). Ron's re-check at 04cee58 (21:08 UTC, 14:08 Vancouver, UTC-7) found changes needed (N1 SAFETY blocker: a stale track current shown green on the wires and track box; N2 SAFETY: a frozen view); round 2 is ready at 0a186a8 (21:30 UTC, 14:30 Vancouver, UTC-7) (review/pr93-245-review-2026-12-22.md:35-63; handoff/ron.md:108-109). The owner approved #93 at 0a186a8 at 22:05 UTC (15:05 Vancouver, UTC-7) (D-573); it is not queued, because the merge-queue call waits for the owner's go in Ron's session (D-573), so it is still not on main. The follow-up on main named in that record bears on rule 7 of D.1.1 (a stale link counts as unknown): main's link_system.py:350 and :397 read a negative age as OK (review/pr93-245-review-2026-12-22.md:53).

### D.2 Open communication items

Each item gives the question, why it matters, the options (how each works, pros, cons, effect on the rest of the design), Ron's advice, the D-527 physical status and the card status. Where Ron's advice changed between reviews, both are given and the later one is marked current.

Each item also has an **Expansion (D-569)** line. D-569 (owner, about 20:43 UTC, 13:43 Vancouver, UTC-7; to confirm with a dashboard row) amends D-525: every proposal and every piece of Ron's advice is checked against how easily the full-size layout can grow beyond the 14-turnout build-out of D-554 (more track, turnouts, districts, stations and BOS units, D-501 (2)): spare inputs and outputs, bus length and node count headroom, and routes that can be extended at the far end. For the communication items the line reports, where they apply: the bus length margin; node count and address headroom (CAN identifiers and node ids, I2C addresses, serial ports on the Mega); connector and port counts (CSB1 header pins, Pi and hub USB ports); and whether the link can be extended at its far end. Where growth changes the advice, the line says so and gives the expansion-friendly option with its cost where a cost is recorded (CAD). Safety rules and D-527 still come first (D-569).

Reference figures used in these lines (full build-out of D-554, from Phase 5 step 4): 17 to 22 CAN nodes, of which 14 turnout nodes and 3 to 8 monitor and reader nodes (system-review.md:3065-3067); five power districts on three CSB1 boards (system-review.md:3059-3060); about 20 BD20s and 10 to 40 readers (system-review.md:3042); the CAN chain about 64 to 71 m installed against 168 to 198 m allowed, the allowance being 300 m less 6 m per node (system-review.md:3206). At the full build-out's average spacing of about 3.2 to 3.8 m of chain per node, that leaves room for about 10 to 13 more nodes on the one segment (computed: (168 - 71) / (6 + 3.2) and (198 - 64) / (6 + 3.8); an estimate, since the spacing of added track is not known). Costs recorded: a turnout node about $237.64 CAD, a monitor or reader node about $94.66 CAD (system-review.md:3267-3268), a CSB1 about $164.00 to $173.11 CAD (system-review.md:3548), a USB isolator about $51.00 CAD (repo figure, unverified, system-review.md:393).

| Item | Card and part | Severity | Card status | Ron's advice (current) | D-527 status of the advised option |
|---|---|---|---|---|---|
| D.2.1 How block occupancy reaches EX-RAIL | Q-163 PQ-115; D-541 (6) | SAFETY | Open | (a) BD20s on the turnout Megas, expiring "block clear" latch | Possible with a stated change |
| D.2.2 Where "lined" comes from (route c) | Q-163 PQ-103 | SAFETY | Open (desk check returned 03:44 UTC, 20:44 Vancouver 2026-12-21, UTC-7) | A now, supervised runs; keep B physically possible | A possible; B possible only without the 8874 |
| D.2.3 RailSync source and CSB1 spare pins | Q-164 PQ-111; Q-183 PAQ-2 | MAJOR | Q-164 open; Q-183 waits for this report (D-539) | PAQ-2 (b): RailSync from B2's terminal on the test oval. Full size: a dedicated RailSync output, growth by an added CSB1 booster per two districts (PQ-402 (a)), not PAQ-2 (b) (D-569) | Possible with a stated change |
| D.2.4 CAN cable pinout | Q-189 JQ-14 | MAJOR | Open | (a) NMRA S-9.7.1.1 with pass-through | Possible with a stated change |
| D.2.5 CAN link spec | Q-189 JQ-15 (and JQ-16) | MAJOR | Open | (a) written spec, heartbeat node to Pi only; node id field and straps sized for growth (D-569) | Possible with a stated change |
| D.2.6 Where turnout readers connect | Q-165 PQ-110; Q-183 PAQ-3; Q-167 PQ-112 | MAJOR | Q-165 open; Q-183 and PQ-112 wait for this report | Oval: readers on Serial1 to Serial3 (HSU). Full size: reader nodes on CAN | Possible with a stated change |
| D.2.7 Full-size machine links and USB reach | Q-184 PAQ-6; PQ-114 (Q-044) | MAJOR | Q-184 waits for this report; PQ-114 deferred to after Phase 5 | Decide the enclosure position first; then station hub first, station bus long term | Possible with a stated change |
| D.2.8 How station holds reach the CSB1 | Q-193 PQ-305 | SAFETY | Open | (b) relay cut-outs where possible, plus (a) an isolated input board, in its I2C expander form for growth (D-569) | (a) UNVERIFIED parts; expander read UNVERIFIED (U-302); as drawn not possible (BC-301) |
| D.2.9 Block light data at full size | Q-195 PQ-408 | MAJOR | Open | (a) DCC accessory commands decoded by each node | Possible with a stated change (EX-RAIL and node firmware); PCA9685 and its pins on the node UNVERIFIED (U-423) |
| D.2.10 E-stop indication on KITT LINK | Q-197 PQ-501 | MAJOR | Open | (a) station states over J5, status contacts on the master and track power stops | Parts UNVERIFIED (HW-6) |
| D.2.12 What "district live" means | Q-164 PQ-116 | SAFETY | Open | (a) live only on valid decoded DCC packets | Nodes: possible with a stated change; CSB1 side UNVERIFIED |

#### D.2.1 How block occupancy reaches EX-RAIL (Q-163 PQ-115, SAFETY)

**Question.** How does block occupancy reach EX-RAIL, and where do the test oval BD20 outputs land?

**Why it matters.** Route sequences on the CSB1 check that the blocks ahead are clear, and main CLAUDE.md:19 requires EX-RAIL to stay safe with the Pi offline. No designed path takes occupancy to EX-RAIL; today it reaches only the Pi, through hut 0, and only as a best-effort tap to KITT LINK (P5-107, system-review.md:632-646). The landing point differs between records: the merged O&M wires the BD20s to hut 0; D-456 puts each BD20 in the turnout box nearest its feeder. The owner also deferred "which board reads each BD20" to this report (D-541 (6)).

| Option | How it works | Pros | Cons | Effect on the rest of the design | D-527 |
|---|---|---|---|---|---|
| (a) BD20s on the turnout Megas, expiring latch | Each BD20 lands on the Mega in its own box (D32, D33) on a short lead and is reported on CAN in the turnout's state frame. The Pi sets a positive, expiring "block clear" latch per block on the CSB1 under the P5-104 rules | Pi offline: every block counts occupied and nothing runs (fails safe, D-001); no new CSB1 inputs; short BD20 leads | Occupancy then depends on the Pi and the CAN chain; EX-RAIL has no occupancy with the Pi offline, only "occupied". Against the J-5 action that no occupancy input depend on a turnout node's power (system-review.md:2060); under D-567 (JQ-5 (a)) a node power loss reads its blocks occupied, so the failure is toward stopping | Needs the CSB1 broker (P5-103) and latch writer rules (P5-104); a CAN loss is an occupancy loss (P5-117); occupancy depends on node power (D-541 (6), J-5). At full size, blocks with no turnout need a block or monitor node on CAN (P5-130; step 4 monitor nodes M-PD1 and M-PD2, system-review.md:3182-3183) | Possible with a stated change: external 10 kohm and 0.47 uF per BD20 (L-50); loop-back UNVERIFIED (L-51) |
| (b) Also wired to CSB1 inputs | As (a), and each BD20 output EX-RAIL needs is also wired to a CSB1 input through an optocoupler powered from the CSB1 side | EX-RAIL keeps occupancy with the Pi offline | Needs CSB1 inputs: about 5 free header pins without the 8874 shield, none with it (P5-301, PA-25); 3.3 V pins, not 5 V tolerant; leads across the table | Competes for the same pins as route c, district detectors and station holds (D.2.2, D.2.3, D.2.8); an isolated input board (PQ-305 (a)) could take them | Not possible as drawn; possible only with an isolated input board or expander (P5-301, BC-301) |
| (c) BD20s on hut 0, no EX-RAIL path | As the merged O&M (#147) | Already documented | EX-RAIL has no occupancy with the Pi offline; long BD20 leads from the turnout boxes to hut 0 beside the feeders; an open lead reads CLEAR | mega_feed needs a defined consumer interface, separate from the tap (P5-107) | Possible with a stated change (L-4, L-50); hut 0 budget not summed (PA-43) |

**Ron's advice.** (a) for the test track (system-review.md:990). It fails to "occupied" with the Pi offline and needs no new CSB1 inputs; (c) leaves EX-RAIL blind.

**D-567 and the J-5 action.** Item J asks that D-541 (6) be settled so that no occupancy input depends on a turnout node's power (J-5, system-review.md:2060), and option (a) puts every BD20 on a turnout node. D-567 (JQ-5 (a), answered 20:17 UTC, 13:17 Vancouver, UTC-7) makes a turnout block count occupied while any turnout in it is not lined, its frog is dead or its node is silent, until the turnout is proven again and the BD20 reads clear (system-review.md:2054). A turnout block therefore counts occupied whenever its node is silent, whichever board reads its BD20. Ron's reading: with D-567, a node power loss under option (a) gives "occupied", which is the direction D-001 requires; the J-5 action is met in its effect, and the owner settles D-541 (6) with this card.

**Expansion (D-569).** Option (a) grows by node. At full size each block's BD20 is read by the nearest node and reported on CAN (system-review.md:636); blocks with no turnout node are read by monitor or reader nodes on the same chain (M-PD1, M-PD2). Detection grows from 10 BD20s in phase 1 to about 20 at full build-out (system-review.md:3042), and each added node uses 6 m of the CAN length allowance (P5-410). Option (b) does not grow: each BD20 that EX-RAIL reads takes a CSB1 input from the same pool of about ten header pins (UNVERIFIED, U-301) as route c, the detectors and the station holds, unless an isolated input board with an expander is added (U-302 UNVERIFIED). Option (c) has no full-size form: mega_feed's occupancy lines need a CAN replacement at full size (system-review.md:636). Check results for (a): bus length, about 10 to 13 nodes of headroom beyond the full build-out (D.2 reference figures, computed); node ids, each added monitor node needs an id outside the turnout range, because P5-106 sets node id equal to turnout id (D.2.5); ports, each turnout Mega reads its BD20s on D32 and D33 within the 49 of 68 pins used with every proposal (system-review.md:1565), so no new Mega pins are needed; far end, monitor nodes join at the chain's far end like any node (P5-410). Each block group with no turnout node adds a monitor node at about $94.66 CAD (system-review.md:3268) and 12 V load on its zone supply (PQ-406, C.3.3). Expansion does not change the advice; it adds weight to (a).

**Status.** Q-163 open (PQ-115). D-541 (6) waits for this report (D-533).

#### D.2.2 Where "lined" comes from: route c (Q-163 PQ-103, SAFETY)

**Question.** D-249's first build has the Pi set "lined" on the CSB1 from the node's CAN report; route c was to be the later upgrade so this works with the Pi offline. Which way for "lined"?

**What the route c desk check found** (review/route-c-check-2026-12-22.md, from the DCC-EX 5.6.6 source and the EX-CSB1 board files):

1. Route c is not a product. DCC-EX has the command station side only (a text protocol, `<L>`, on a command stream) and documents no adapter board, firmware or price. Route c therefore means a KITT-built listener on the CAN chain that writes "lined" events to the CSB1.
2. The CSB1's only spare serial port is Serial2 on IO16 and IO17, which reach the Uno-style header at D11 (J107 pin 7) and A5 (J112 pin 6). They are 3.3 V and not 5 V tolerant. With the EX-MotorShield8874 fitted, those pins drive track D, so the adapter cannot connect.
3. A DCC-EX latch never expires on its own, so a dead adapter fails unsafe exactly like a dead Pi. The D-400 latch expiry is needed whichever way "lined" comes.

| Option | How it works | Pros | Cons | Effect on the rest of the design | D-527 |
|---|---|---|---|---|---|
| A. No route c | The Pi's CSB1 port owner sets `</ LATCH>` from node reports (D-249 first build), with the D-400 expiry | No new hardware; already decided | Pi software is the only source of "lined" (P5-104); trains wait whenever the Pi is down | Runs through turnouts stay supervised (PQ-103 (a), step 2) | Possible (uses L-2) |
| B. KITT-built adapter on Serial2 | A Nano or Mega with an isolated CAN transceiver, listen-only, writes `<L index>` to IO16 and IO17 at 115200 through a level shifter | EX-RAIL hears "lined" with the Pi offline; nodes unchanged | New board and firmware; expiry still needed; adapter power from the CSB1 header UNVERIFIED | Excludes the 8874 shield, so RailSync cannot come from track C (D.2.3) | Possible with a stated change without the shield (L-29); not possible with it (L-30) |
| C. KITT-built adapter over the CSB1's Wi-Fi | Same adapter with an ESP32 on the CSB1's Wi-Fi command port | No CSB1 pins used | Wi-Fi in a safety path; Wi-Fi `<L>` use is an inference from code | Against D-553 (radios off on every layout board) | Not possible (L-31) |
| D. Nodes speak LCC or CBUS to a third-party adapter | The Megas send OpenLCB or CBUS events; an adapter passes them on | Standard buses | No DCC-EX-documented adapter found; large firmware change | Replaces KITT's own CAN message set (P5-105) | UNVERIFIED: no adapter identified |

**Ron's advice.** Drawn from the recorded advice: A for the first build with runs through turnouts supervised until a Pi-independent source exists (PQ-103 (a), system-review.md:899), and keep B physically possible by taking RailSync from B2's terminal (PAQ-2 (b), D.2.3). C is not advised (L-31). The dashboard card text, re-issued after the desk check, states no advice between A and D; the card's row in questions.md records "options A to D, Ron advises A now" (questions.md:54).

**Expansion (D-569).** A uses no CSB1 header pins and no hardware per added turnout; each added turnout needs one more latch from the Pi's writer (D-249), so its only growth cost is software on the Pi and on the CSB1's latch list. B adds one listen-only device to the CAN chain (L-32), which counts as a node against the length allowance (300 m less 6 m per node, system-review.md:3206); uses the CSB1's only spare UART (Serial2, IO16 and IO17) and two of its about ten free header pins (U-301 UNVERIFIED), so no second serial device can be added to the command station; and rules out the 8874 shield on the command station (D.2.3). B also has to know every turnout's latch index, so each added turnout changes its firmware or tables (Ron's inference from option B's `<L index>` writes; UNVERIFIED). Expansion does not change the advice.

**Status.** Q-163 open: "PQ-103 back with the route c desk check (03:44 UTC)", 03:44 UTC 2026-12-22 (20:44 Vancouver 2026-12-21, UTC-7).

#### D.2.3 RailSync source and the command station's spare pins (Q-164 PQ-111, Q-183 PAQ-2, MAJOR)

**Question.** Where does the booster's RailSync come from, given that the command station's spare pins are also wanted for route c, the district detectors and the station holds?

**Why it matters.** D-412 requires a dedicated command station output for RailSync. D-440 uses both command station outputs, for district B2 and the programming track. The physical audit found that the 8874 shield (which would add outputs C and D), route c and direct district detector inputs cannot all be fitted (PA-25).

| Need on the command station | With the 8874 shield | Without the shield |
|---|---|---|
| Dedicated RailSync output (D-412) | Yes: track C (L-28) | No: RailSync shares B2's terminal (L-25) |
| Route c on Serial2 (IO16, IO17) | Not possible (L-30) | Possible (L-29) |
| District detectors on direct inputs | Not possible; only an I2C expander, which cannot count edges as a raw poll (L-35, P5-108); with a floating 5 V detector supply added (L-33 not possible as drawn; PA-26) | Possible on IO4, IO13, IO18 or IO26, not the strap pins IO12 and IO5 (L-34), with a floating 5 V detector supply added (L-33 not possible as drawn; PA-26) |
| Station holds and stop beams | No pins left | About 5 pins after route c and three detectors (P5-301) |
| Extra supply | Yes: the shield needs its own floating supply at 26 V or less (L-27) | No |

| Option | How it works | Pros | Cons | Effect on the rest of the design | D-527 |
|---|---|---|---|---|---|
| PQ-111 (a) = PAQ-2 (a): 8874 shield | Shield stacked on the command station; track C feeds the booster's J110 (about $57.70 CAD, or $0.00 CAD if owned; ownership not recorded) | Meets D-412; a B2 short no longer drops A1 and A2 | Third supply; every free header pin used; covers the CSB1's J110, J111 and barrel jack positions | Route c has no physical path; detectors need an expander with an edge-counting read; station holds have no CSB1 pins | Possible with a stated change (L-26 to L-28) |
| PQ-111 (b) = PAQ-2 (b): RailSync from B2's terminal | B2's pigtail lands on a terminal block that feeds the bus, the RailSync pair and the B2 tap; B2's auto-retry disabled | No extra hardware; about ten free header pins remain (UNVERIFIED, U-301; IO12 and IO5 are strap pins, IO36 and IO39 are input only) | D-412's dedicated output not met (recorded as a departure); a B2 fault stops all three districts after 100 ms | Keeps route c, detectors and some station holds possible | Possible with a stated change: series resistor at J110, about 1.8 kohm 0.25 W at 15 V (PA-24, computed); terminal block (L-23) |
| PQ-111 (c): Q-128 option B | Command station output A as the dedicated feed, B as PROG; two running districts A1 and A2 on the booster | Meets D-412 without a shield | Removes district B2; replaces the owner's own D-440 arrangement | District plan changes | Not audited separately |

**Ron's advice.** Step 2 advised PQ-111 (a) if the shield passed its power bench check and the detectors got a read path other than a raw I2C poll, otherwise (c) (system-review.md:959). The physical audit, which found the pin conflict, advises PAQ-2 (b) for the test oval, because it keeps route c and the detectors physically possible and the coupling fails toward stopping; revisit with the full-size district plan (PA-40; system-review.md:1819). The audit advice is the current one. At full size, step 4 proposes the command station's output A as a RailSync feed only, with no track, and output B for the reversing section (review/phase5-steps-3-5/step4-districts-and-buses.svg; P5-401, Q-194 PQ-401 open).

**Expansion (D-569).** The 8874 shield uses every CSB1 header pin (PA-25; system-review.md:1566), so nothing is left on the command station for later inputs except I2C. PAQ-2 (b) leaves about 5 pins after route c and three detectors (P5-301; count UNVERIFIED, U-301). At full size step 4 makes command station output A a RailSync feed only and B the reversing section (P5-401), so added districts come from boosters (Q-194 PQ-402 (a): one CSB1 booster per two districts). D-440's rule of one presence detector per district, applied to added districts, needs one more CSB1-side input for each. Check results: outputs, each CSB1 has two (P-10); phase 1 uses all four outputs of two boards and the full build-out all six of three boards, so D-501 growth needs a fourth CSB1 or an 8874 shield (system-review.md:3102); RailSync, one command station output feeds every booster's J110 in parallel at about 4.8 mA each through the PA-24 resistor (system-review.md:3106), so RailSync does not limit the booster count; header pins, if every one of the five full-size districts keeps a CSB1-side detector under D-440, the detectors (5) and route c (2) take 7 of the about ten free pins (computed; U-301 UNVERIFIED), leaving about 3 before any station input (D.2.8). Expansion supports PAQ-2 (b) on the test oval; at full size the booster scheme (PQ-402) and the detector inputs decide the command station pin plan.

Where expansion adds to the advice (full size). Step 4 keeps a dedicated RailSync output on the command station (P5-401). PAQ-2 (b) applied at full size would free one booster output, because command station output A could feed PD-1 and RailSync together, but a PD-1 short would then drop every booster district after 100 ms (system-review.md:3106; PA-23, P5-127). Safety comes first (D-569), so the expansion-friendly route at full size is not PAQ-2 (b) but an added CSB1 booster for each two added districts (PQ-402 (a), C.3.4): about $164.00 to $173.11 CAD per board (system-review.md:3548; about $190 CAD each at the DCC-EX store price of D-384), plus one floating supply (not chosen, not priced), one master relay contact (C.3.1; system-review.md:3264) and the PA-24 series resistor. The 8874 shield is not the expansion route on the command station, because it uses every header pin (PA-25).

**Status.** Q-164 open. Q-183 waits for this report (D-539).

#### D.2.4 CAN cable pinout (Q-189 JQ-14, MAJOR)

**Question.** Which pinout do the CAN leads use?

**Why it matters.** The pinout is written three ways (J-20, PA-52, P5-129). The turnout wiring diagram follows NMRA S-9.7.1.1 (pin 1 CAN_H, 2 CAN_L, 3 and 6 CAN_GND). Main's O&M page puts CAN on the blue pair (pins 4 and 5) and ground on the brown pair (7 and 8). Nodes wired to different rules do not communicate, and main's rule puts CAN on the pins D-412 keeps open.

| Option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) S-9.7.1.1 | Pins 1 and 2 CAN_H and CAN_L, 3 and 6 CAN_GND; pins 4, 5, 7, 8 passed between jacks and connected to nothing at the node; main's colour rule corrected by PR | Matches the standard and D-412 | A jack or breakout that fits perfboard needed (the Wurth part has a 1.27 mm footprint) | One PR to main docs/om/full-layout.md; every lead labelled "CAN, NOT ETHERNET"; 60 ohm check at commissioning | Possible with a stated change (L-44, J-20) |
| (b) Main's colour rule | Blue pair CAN, brown pair ground, screw terminals | Already on main | Conflicts with D-412 and S-9.7.1.1 section 6 | D-412 would need amending | Possible only with an amendment to D-412 |

**Ron's advice.** (a). Any RS-485 station bus must use a pin-numbered pinout on a connector that cannot mate with the CAN chain (PA-46).

**Expansion (D-569).** The pinout does not limit growth: one pin rule for every lead, with pins 4, 5, 7 and 8 passed between jacks (D-412 keeps them open). The chain is extended only at its far end, with the far terminator moved to the new last node at each stage (P5-410; system-review.md:3207). At full build-out about 64 to 71 m is installed against 168 to 198 m allowed for 17 to 22 nodes (P5-410), room for about 10 to 13 more nodes (D.2 reference figures, computed). Connectors: two RJ45 per node (system-review.md:3279), so an added node needs no change to its neighbours beyond the terminator move. P5-410 recommends ending the phase 1 chain at T-S with a jack for the extension and a 60 ohm check after each stage (system-review.md:3380); that recommendation is the expansion-friendly form of (a) and is adopted here (no cost recorded). P5-410's lengths are from enclosure position E1; E2 or E3 changes them (system-review.md:3202). Expansion does not change the advice.

**Status.** Q-189 open.

#### D.2.5 The CAN turnout link spec (Q-189 JQ-15, MAJOR)

**Question.** D-545 requires every machine and BOS-1 link to have a written link spec with an identity check and a heartbeat each way. How is that applied to the CAN turnout link, where the Pi may not transmit?

**Why it matters.** No CAN message set, frame format, freshness rule or node id rule exists (P5-105, P5-106, J-6). Two nodes on one id, or a box fitted at the wrong turnout, let one turnout's "lined" stand for another's. A repeated frame can look fresh.

| Option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) Written spec, heartbeat node to Pi only | Node id written to EEPROM at commissioning and checked against straps on free pins A8 to A11 at every boot (mismatch: FAULT, no keep-alive); every frame states the id, the D-444 tag, the firmware build and the DCC address obeyed; sequence and boot counters and a maximum age; Pi to node direction covered by DCC presence (D-412) and the CSB1 expiries (D-400 (1), D-441); listen-only enforced and checked on the Pi; fixed name for the gateway | Meets D-545's intent with no Pi transmit path onto CAN | Reads D-545's "each way" as met by other paths | Firmware and Pi service work; spec goes to main as a docs PR before any node firmware (P5-105); relies on the meaning of "district live" (D.2.12) | Possible with a stated change (J-6); gateway USB serial number UNVERIFIED (item J); otherwise key its fixed name on a labelled port (D-545 (1)) |
| (b) Gateway heartbeat | A fixed, rate-limited heartbeat frame from the gateway | Literal "each way" | Reverses D-400 (2); the gateway is no longer listen-only | A Pi transmit path onto the safety bus | Possible physically; conflicts with D-400 |

Minimum content of the spec (P5-105, P5-123, P5-140): 125 kbit/s and 11-bit identifiers; identifier = message class, then node id; full-state frames only; a fixed report period plus an immediate frame on change; RFID tags repeated as "last tag, age"; a diagnostic frame; any gateway overflow or error frame drops every latch; a per-node transmit rate limit; timings set from the stopping distance, with freshness on the Pi's monotonic clock.

Related, same card: **JQ-16, the isolated CAN supply.** The R1SX-0505 is unregulated and specified only from 10 % load, so at the ISO1042's idle load it can exceed the transceiver's 5.5 V recommended maximum (PA-20, J-21). Options: (a) keep the R1SX with a 250 ohm 0.25 W preload or a small regulator; (b) the R1SX-0505/H (3 kVDC); (c) a transceiver with integrated isolated power (for example TI ISOW1044; price, stock and footprint UNVERIFIED). Ron's advice: (a) for the oval with VCC2 measured before the ISO1042 is fitted; price (c) for full size.

| JQ-16 option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) R1SX-0505 with preload or regulator | 250 ohm 0.25 W preload or a small regulator on VCC2; the 1 kVDC barrier recorded | Parts already ordered | About 20 mA wasted per node | The node logic budget includes it | Possible with a stated change; voltage at 2 % load UNVERIFIED (J-21, L-43) |
| (b) R1SX-0505/H | The 3 kVDC version, with the same preload | Higher barrier | Different part | Order change | Not audited separately |
| (c) Integrated isolated transceiver | For example TI ISOW1044 in place of the ISO1042 and R1SX | One part fewer per node | SMD on an adapter; not checked | BOM change | UNVERIFIED (price, stock, footprint) |

Source of the table: system-review.md:2527-2531 (JQ-16).

**Expansion (D-569), JQ-16.** Each option is per node, so none sets a ceiling on node count. Under (a) the 20 mA preload is drawn from each node's own 5 V supply (the R1SX input, P-19), about 0.1 W per node at 5 V (computed), so 17 to 22 nodes add about 1.7 to 2.2 W in all to the 12 V zone supplies before buck losses (computed; zone sizing in PQ-406, C.3.3). Under (c) every added node has one part fewer to fit. Ron's advice already prices (c) for full size; expansion does not change it.

**Ron's advice.** JQ-15 (a). The Pi-to-node direction rests on DCC presence (D-412), so the meaning of "district live" (Q-164 PQ-116, D.2.12) is part of this spec's safety case.

**Expansion (D-569).** The node id check uses four straps on A8 to A11 (J-6). If they are binary-coded (J-6 does not state the encoding), four straps give 16 combinations, fewer than the 17 to 22 nodes at full build-out (P5-410; computed). The spec should reserve enough strap pins for the full count plus growth; the item J pin map uses 49 of the 68 Mega pins (system-review.md:1565). Check results:

1. Node count. The chain's length allowance stops growth at about 38 nodes if no cable were added (computed: (300 - 71) / 6), and at about 30 to 32 nodes at the build-out's average spacing (17 plus about 13, or 22 plus about 10, D.2 reference figures, computed). Six binary straps give 64 combinations (computed) and cover that limit; five give 32 (computed), which may not. Two more strap pins fit within the 19 pins the Mega has free with every proposal (68 less 49, computed); which pins are free beyond A8 to A11 is UNVERIFIED against review/physical-audit/mega-node-pinmap.svg.
2. Node ids. P5-106 sets the node id equal to the turnout id, but the full build-out also has 3 to 8 monitor and reader nodes with no turnout (system-review.md:3066). The spec needs an id range for those nodes.
3. CAN identifiers. 11-bit identifiers give 2048 values (computed: 2 to the 11th). The identifier is message class, then node id (P5-105 (b)); the split is not set. A node id field of 6 bits, for example, leaves 5 bits for 32 message classes (computed); the spec should fix the split with the node id field wide enough for growth.
4. Gateway. One SH-C30G serves the full build-out (system-review.md:3281); its fixed name keys on its USB serial number if it has one (UNVERIFIED, item J).

Where expansion adds to the advice: the spec under (a) should size the node id field and the straps for at least the length-limited node count (six straps), and give non-turnout nodes their own id range. Cost: two more Mega pins per node and the strap parts (not priced). Expansion does not change the choice of (a); it adds these requirements to the spec.

**Status.** Q-189 open.

#### D.2.6 Where the turnout readers connect (Q-165 PQ-110, Q-183 PAQ-3, Q-167 PQ-112, MAJOR)

**Question.** Where do the PN532 RFID readers connect on each turnout Mega on the oval, and how are readers in blocks with no turnout reached at full size?

**Why it matters.** As drawn, about three readers per Mega share the SPI bus with the MCP2515 CAN controller, so a reader or lead fault silences the node on CAN (P5-118, PA-17), against D-409 condition 3 ("never changes turnout, frog, lamp or lined state"). Item J found the shared bus not possible as drawn because of the logic level margin and a continuous clamp current (J-14). At full size, many readers are metres from any turnout Mega (PA-39).

| Option (oval) | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) HSU on Serial1 to Serial3 | Each of three readers on its own Mega UART (the board's level-shifted 5 V TTL serial mode), 4-core leads, one 4.7 kohm pull-up per reader TX line, MCP2515 alone on SPI, non-blocking driver | CAN no longer depends on reader leads; no level margin issue; V3 boards ship set to HSU | Every spare UART used, so no RS-485 on a turnout Mega (L-111); an HSU driver to write; at most three readers per Mega | D22 to D24 freed; P5-118 and P5-120 closed by design | Possible with a stated change (L-46, J-15); KS0006 header for D14 to D19 UNVERIFIED (U-21) |
| (b) USART in master SPI mode | A separate SPI bus on a USART | Keeps hardware SPI timing | Needs the USART's XCK clock pin, which the Mega 2560 reference board does not bring out (Ron's reading, UNVERIFIED for the KS0002) | May not be possible | UNVERIFIED |
| (c) Software SPI on spare pins | Bit-banged SPI for the readers | No new parts | Costs loop time; must follow the P5-119 state-machine rules | Loop budget bench check | Not audited physically |
| (d) A reader controller per box on CAN | A separate node with the turnout node's isolated CAN interface | Readers fully off the turnout node | Four more nodes, each with isolated CAN and a supply; about $94.66 CAD more per node (JQ-9 (c)) | Matches the full-size plan | Possible (same parts as the turnout node) |
| (e) Shared SPI with a buffer per reader | A tri-state buffer on each reader's MISO enabled by its chip select, level shifting, CS pull-ups, 1 MHz or less | Existing SPI library | More parts; readers still share the CAN controller's clock and data lines | P5-118 reduced, not removed | Possible with a stated change (L-45, J-14) |

| Option (full size, PQ-112 and JQ-10) | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) Reader nodes on CAN | One node per reader group with the turnout node's design (Mega, isolated CAN, HSU readers) | One board type, one firmware base, one spare pool | More CAN nodes and 12 V load (PA-40) | More CAN nodes and 12 V load (PA-40); one board type; node count into the full-size plan | Possible with a stated change (J-16); HSU reach about 1 m decides which readers need a node (P5-411) |
| (b) Readers on the nearest turnout node over long SPI | SPI line drivers | None recorded (PQ-112) | Long SPI leads beside the track feeders (system-review.md:965); not the short lead D-409 condition 5 requires (L-122) | Long SPI leads beside the feeders | Not possible (L-122) |
| JQ-10 (b): reader nodes on a Nano R4 | As (a) on a cheaper board, about $33 CAD less per node, after the J-32 prototype (system-review.md:2476) | Lower cost | Second firmware and spare pool; unproven libraries | Second firmware and spare pool; unproven libraries; depends on the JQ-17 (b) bench results (the Mega or Nano evaluation for D-539 is in the system overview) | UNVERIFIED (J-32 prototype) |
| (c) Readers only at turnouts | No reader nodes | No reader nodes | Blocks without turnouts get no identity or direction | Blocks without turnouts get no identity or direction; tracking gaps | Possible; tracking gaps |

Pros and cons of the full-size options: JQ-10 (system-review.md:2475-2477) and PQ-112 (system-review.md:961-965).

**Ron's advice.** Oval: (a), readers on Serial1 to Serial3 (PAQ-3 (a), JQ-9 (a)). Step 2 had advised (c) if a bench check showed the loop budget held, otherwise (a) (system-review.md:951); the physical audit and item J, which read the reader board's interfaces, advise (a), and that is current. Full size: reader nodes on CAN (PQ-112 (a), JQ-10 (a)). A classic Nano cannot take the readers within D-409 (PA-45); the Mega or Nano question (D-539) is covered in the system overview.

**Expansion (D-569).** Oval option (a) caps each Mega at three readers (every spare UART used), so more readers mean more nodes. At full size the reader count ranges from 10 to 40 depending on JQ-10 and the D-409 pattern (system-review.md:3042). Reader nodes on CAN (PQ-112 (a)) grow by adding nodes at the chain's far end, each taking 6 m of the length allowance (P5-410). HSU reach of about 1 m (U-409) decides which readers need a node. Check results: serial ports, the KS0002 has four UARTs with Serial0 on the USB chip (P-15), so HSU readers on Serial1 to Serial3 leave a turnout Mega with no spare UART and no RS-485 (L-111); pins, 49 of 68 used with every proposal, 19 free (system-review.md:1565, computed); node count, reader nodes are among the 3 to 8 non-turnout nodes of the full build-out (system-review.md:3066) and need their own node ids (D.2.5); far end, each joins at the far end (P5-410), at about $94.66 CAD per reader node on the Mega design (system-review.md:3268). Oval option (d) is the full-size pattern applied to the oval, at four more nodes. On board choice for growth, the Mega has 19 pins free with every proposal, while the Nano R4 uses 21 of its 21 pins (system-review.md:2537) and the classic Nano node has no free UART or pin (L-112); the decision is D-539's, in the system overview. Expansion supports reader nodes on CAN; it does not change the advice.

**Status.** Q-165 open. Q-183 waits for this report (D-539). PQ-112 waits for this report (D-547).

#### D.2.7 Full-size machine links and the USB reach (Q-184 PAQ-6, with PQ-114, MAJOR)

**Question.** How do the full-size machines (elevator, fridge, Glacier Station, wall lift, hatches) and order stations link to the Pi?

**Why it matters.** From a control enclosure in the print area (position E1), the stations are 7.7 to 10.9 m away by route: loading 9.4 m, unloading 10.9 m, hatch 1 8.6 m, hatch 2 7.7 m (PA-16). One passive full-speed USB segment reaches about 5 m (U-18, the USB 2.0 specification not read), and each isolator counts as a hub tier toward the five-tier limit. A TTL serial lead of 8 to 11 m is outside any standard (L-20). The owner also requires room for more trains, lifts and order stations (D-501 (2)) and asks whether BOS-1 can link by CAN or a Cat cable (D-501 (3)).

| Option | How it works | Pros | Cons | Effect on the rest of the design | D-527 |
|---|---|---|---|---|---|
| (a) Enclosure in the print area, station hub H2 | J5 adapters and the BOS-1 isolator sit at the stations on a self-powered hub H2, fed from H1 through an active USB repeater; short J5 leads | Keeps the D-333 and D-503 links as decided | H2 brings the Pi's ground domain into the stations beside 24 V and DCC wiring; one hub loss stops every machine (P5-152); a spare hub port within reach of a Rev H invites the USB-C lead that bypasses its isolator (PA-7); hatches are not within 5 m of H2 | A station receptacle for H2; the hatches need their own plan | Possible with a stated change (L-20) |
| (b) Enclosure at E2 (pool table room, against the corridor wall east of the lockers) | Pi, CSB1 boards and boosters near the stations | Stations and BOS-1 within about 2 to 6 m: one USB segment and short J5 leads (PAQ-6 (b)); an operator at the stations also has the master e-stop | Hatch 1 about 12 m, beyond one 5 m segment; district runs to the oval's west end about 7 to 8 m longer than from E1, so the L-119 margin shrinks; no floor-level receptacle; screen and keyboard move with it (T3) | District and booster plan redone (PA-40): heavier bus or a second booster position; Q-170 positions | Possible with a stated change (layout study, enclosure table E2; D-543) |
| (c) Station bus on Cat5e | One isolated adapter at the Pi; a transceiver at each station (RS-485 polled by the Pi, or a second CAN segment with an active gateway) | Made for distance (RS-485 1200 m at 100 kbit/s); one barrier point; room for more stations (D-501 (2)) | New hardware and firmware at every station; Rev H has no transceiver header; BOS-1 needs a 3.3 V transceiver (L-82) | Answers PQ-114; pinout must not mate with the CAN chain (PA-46); never on the turnout CAN segment | Possible with a stated change (L-82, L-113); the Pi adapter UNVERIFIED (L-110) |
| (d) Enclosure at E3 (arrival area, against the boardroom's east face) | Pi, CSB1 boards and boosters near the oval's west half | Shortest district runs to the oval's west half; close to T4; general receptacle on that face | Stations about 13 to 16 m by route, so a station bus or H2 with repeaters (PA-16); under the arrival loop (catch, D-532); in a seating area beside the suite entry (L9) | Machine links become the longest of the three positions | Possible with a stated change (layout study, enclosure table E3; D-543) |

PQ-114 (the deferred Q-044, which bus the huts, machines and stations use) gives the long-term frame (P5-134, system-review.md:780-816): (a) CAN for every sensing and turnout node with the Pi listen-only, and the machines and order stations on their own isolated links (USB within reach; beyond it a separate RS-485 station bus or point-to-point RS-485), never the turnout CAN segment; (b) one RS-485 polled bus for huts, machines and stations beside the CAN bus; (c) everything on CAN with a transmitting gateway, which needs a change to D-400. Machines and BOS stations need answers from the Pi, so on the turnout CAN bus they would need a transmitting gateway, which D-400 (2) excludes.

Positions E1, E2 and E3 come from the layout study's control enclosure table (review/full-size-layout-study-2026-12-22.md, rows E1 to E3), prepared for D-543.

**Ron's advice.** Decide the enclosure position first (Q-170; E1, E2 and E3, D-543). With the print area: (a) for the first full-size runs and (c) as the long-term path under PQ-114 (system-review.md:1860). PQ-114: (a), confirmed after the test-track CAN bench checks and once the station and service block locations are known (system-review.md:982).

**Expansion (D-569).** Option (c), the station bus, has room for more stations and BOS units (D-501 (2)) on one cable with one barrier point at the Pi. Option (a) is limited by hub ports (H1 already takes 7 to 10 devices, U-318), by the five-tier limit with each isolator counting as a tier (U-18 UNVERIFIED), and by each added station needing a hub port within reach; each added BOS unit on USB needs its own isolator (D-503). E2 shortens the machine links but lengthens the district runs, and E3 does the reverse. Expansion strengthens (c) as the long-term path; it does not change the advice for the first full-size runs. Check results:

1. Ports. The Pi's four USB-A ports are all used (L-2 to L-5; P-1), and no Pi port is left (L-14), so every added machine or BOS unit on USB takes a hub port. H1 needs 7 or more ports, 9 with hatch boards (L-5); the owned hub has 4 (P-5). Each added BOS unit on USB also takes a 2107 isolator (D-503), about $51.00 CAD (repo figure, unverified, system-review.md:393), and an adapter with a serial number (P-7).
2. Safety limit on spare ports. A spare hub port within reach of a Rev H invites the USB-C lead that bypasses its isolator (PA-7, SAFETY). Spare capacity for growth is therefore kept as spare ports on H1 in the enclosure, labelled as the PA-7 action requires (D.3.3), not on a station hub H2 within reach of a Rev H; safety comes first (D-569).
3. Boards. Rev H has no I2C, SPI, CAN or RS-485 header (P-32), so under (c) a Rev H station needs a separate transceiver board, and BOS-1 needs a 3.3 V transceiver and a spare GPIO for its enable line (L-82; U-38 UNVERIFIED). 10 Rev H boards are ordered (D-530); six are named for machines (system-review.md:3290) and a seventh if the unloader needs a second board (L-68, U-318), so 3 to 4 are spare (computed).
4. Bus length. The station bus is about 11 m plus the BOS stations at full build-out against RS-485's 1200 m at 100 kbit/s (system-review.md:3214), so length is not its limit; the Pi's isolated adapter is not chosen (L-110, UNVERIFIED).
5. Enclosure space. At full build-out the enclosure holds three CSB1 boards with their supplies, the gateway, isolators #1 to #3, hub H1, the master relay and terminal blocks TB-1 to TB-5, with heat, ventilation and front access open (system-review.md:3236). D-501 growth needs a fourth CSB1 or an 8874 shield (system-review.md:3102).

Where expansion adds to the advice: whichever position is chosen, size the enclosure for a fourth CSB1 with its floating supply, and allow a fourth DC contact on the master relay for it (system-review.md:3264; C.3.1); the fourth CSB1 is about $164.00 to $173.11 CAD (system-review.md:3548), its supply not chosen or priced. Before phase 1 is wired, choose and read the Pi's isolated RS-485 adapter (L-110) and check the ESP32-S3-Zero's spare GPIO (U-38), so that (c) is physically checked before stations are added. D-527 keeps (a) for the first full-size runs, because (c)'s Pi adapter and station transceivers are not yet verified. PQ-114: Ron's advice (a) keeps machines and order stations off the turnout CAN segment (P5-134), so stations added for growth take no node count or length from that chain; PQ-114 (c) would put them on the CAN bus with a transmitting gateway, a change to D-400. Expansion does not change the PQ-114 advice.

**Status.** Q-184 waits for this report (D-533, 06:35 UTC 2026-12-22, 23:35 Vancouver 2026-12-21, UTC-7). PQ-114 stays deferred to after Phase 5 (D-547). Q-170 (screen and enclosure positions) waits for this report.

#### D.2.8 How station holds reach the CSB1 (Q-193 PQ-305, SAFETY)

**Question.** How do the stop beams and the station holds (the unloader's not-home hold, and cart at bottom if a CSB1 input is the chosen method) reach EX-RAIL on the CSB1?

**Why it matters.** These holds are meant to work with the Pi offline (D-511 (4), D-517 DR3 (a), D-510 (1)), but they have no physical path to the CSB1 (P5-301, BC-301). The oval needs 4 stop-beam inputs, up to 2 more if the parking siding gets beams (UNVERIFIED), and up to 2 station holds: 6 to 8 inputs, up to 10 at full size with the hatches (system-review.md:2815), against about 5 free pins without the 8874 shield and none with it. The pins are 3.3 V; at full size the runs are 9 to 11 m; no isolation is designed. A "station node" hold does not reach EX-RAIL without the Pi, because the gateway only listens and route c is not fitted.

| Option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) One isolated input board at the CSB1 | An optocoupler per input; field loops powered from the station side, wired so an open loop reads "stop" or "not home"; into direct pins or a 3.3 V I2C expander EX-RAIL reads | Pi-independent as decided; one barrier point; could also take BD20 outputs if PQ-115 picks the CSB1 | A new board and cable runs; expander support on the KITT build UNVERIFIED (U-302) | CSB1 pin plan; the 8874 choice (D.2.3) sets direct pins or expander | Parts not chosen; UNVERIFIED |
| (b) Relay cut-outs where possible | The D-506 pattern at each station siding (PQ-301); only the stop beams need CSB1 inputs | Fewer inputs (4 on the oval, up to 6); also stops a hand-driven train | Replacing the not-home hold with a cut-out amends D-511 (4) unless accepted as the station-node hold; the beams still need (a) | As (a), smaller | Relay parts UNVERIFIED (L-94, BC-306) |
| (c) Through the Pi until a CSB1 bridge exists | Holds read by station boards and enforced by the Pi | No new hardware | Not Pi-independent; against D-511 (4), D-517 DR3 (a) and the purpose of D-510 (1) | Those decisions amended | Possible (existing links) |

**Ron's advice.** (b) with (a) for the remaining inputs, because cut-outs need no pin and also stop a hand-driven train, and the 4 to 6 beam inputs still need isolation over 9 to 11 m (system-review.md:2960-2975).

**Expansion (D-569).** Each added station adds stop beams and holds. Relay cut-outs (b) need no CSB1 pin and are added per station; the inputs that remain go through (a), where an I2C expander on the input board adds inputs without more header pins (expander support on the KITT build UNVERIFIED, U-302). Direct header pins (about 5 left without the 8874 shield, U-301) do not cover growth. Check results: at full build-out the station inputs reach up to 10 with the hatches (system-review.md:2815); if every one of the five districts also keeps a CSB1-side detector (D.2.3), route c (2), detectors (5) and station inputs (up to 10) need about 17 inputs against about ten free header pins (computed; U-301 UNVERIFIED). Direct pins therefore do not cover the full build-out of D-554 once route c and the detectors are counted; cut-outs (b) reduce the station inputs to the stop beams only. How many expanders the KITT build can read, and at which I2C addresses on the CSB1's IO21 and IO22 bus (system-review.md:1566), is not checked (UNVERIFIED; to add to U-302). Each added cut-out is one D-506 relay per station siding (relay not chosen or priced, L-94).

Where expansion changes the advice: the inputs that remain after (b) go to (a) in its I2C expander form rather than to direct header pins, subject to the U-302 bench read (including the stop-beam read rate). If U-302 fails, direct pins take at most about 5 inputs on the oval basis of route c and three detectors (P5-301), or about 3 if all five full-size district detectors are also on direct pins (D.2.3; computed, U-301 UNVERIFIED), and the station count cannot grow beyond what cut-outs cover. Cost: the expander part is not chosen or priced. Safety is unchanged: an open loop still reads "stop" or "not home" in either form.

**Status.** Q-193 open. No automated leg runs before these inputs exist (D-517, D-510).

#### D.2.9 Block occupancy light data at full size (Q-195 PQ-408, MAJOR)

**Question.** At full size, where do block lights 2 (sensor), 3 (logic) and 4 (Pi lost) get their data?

**Why it matters.** The owner approved five lights per block (2026-12-12). On the oval, lights 2 to 4 are driven from Pi data through hut 0's USB link. At full size the nodes are on CAN and the gateway only listens, so these three lights have no data path. Lights 1 (BD20) and 5 (node lost) work locally (P5-420).

| Option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) DCC accessory commands | EX-RAIL sends per-block accessory states from the Pi's occupancy data, and a "Pi lost" state when the Pi-alive expiry fires; each reading node decodes them from its own district tap and drives a PCA9685 | No new link; D-400 (2) unchanged | More DCC traffic for 20 blocks; a dead district leaves its lights showing unknown (the correct reading); for street lamps the owner chose node clocks over DCC commands (D-555) | An accessory address plan for the blocks; a PCA9685 per node | Possible with a stated change (EX-RAIL and node firmware); PCA9685 and its pins on the node UNVERIFIED (U-423) |
| (b) Light controllers on USB, as hut 0 | Megas with PCA9685 boards on hub H2, with leads to each fixture | The approved hut 0 design | I2C bus length across the layout UNVERIFIED; more USB devices beyond one segment (D.2.7) | More USB devices and a light bus | UNVERIFIED |
| (c) The Pi transmits on CAN for lights only | A transmit socket for one frame type | Direct | Amends D-400 (2) and the J-6 no-transmit rule on the safety bus | A Pi-sourced frame type on CAN | Possible physically; conflicts with D-400 |
| (d) Lights 1 and 5 only; lights 2 to 4 on KITT LINK | Fixtures with two LEDs fitted, or five with three unused | No new path | Changes the owner's 2026-12-12 approval for the full layout | Fixture changes | Possible |

**Ron's advice.** (a), because it needs no new link and keeps D-400 (2) (system-review.md:3556-3571).

**Expansion (D-569).** Option (a) grows with the accessory address plan; DCC traffic rises with each block, and the traffic for more than 20 blocks is not computed (UNVERIFIED). Option (b) adds USB devices and light buses beyond one segment (D.2.7). Option (c) adds a Pi transmit path on the safety bus. Check results for (a): address headroom, the accessory address plan for 20 blocks is not written, and the I2C addresses on each node's bus (the PCA9685 for the lights, U-423, and the real-time clock module for the street lamps, D-555, U-418) are not checked (UNVERIFIED); bus length and node count, no new link and no new node; far end, a block added at the far end is lit by the node that reads its BD20. Option (d) needs nothing per added block. Expansion does not change the advice; the address plan should reserve accessory addresses for added blocks, and the U-418 and U-423 checks should confirm two free I2C addresses on each node.

**Status.** Q-195 open.

#### D.2.10 E-stop indication on KITT LINK (Q-197 PQ-501, MAJOR)

**Question.** Should KITT LINK show the state of the e-stops and the track power stop, as an indication only?

**Why it matters.** D-509 keeps every e-stop off the Pi. As a result nothing on the screen says which stop is pressed, and after a stop the CSB1 can keep showing its last power state while the rails are dead (P5-504, PA-1). Each Rev H station board already reads its own e-stop contact on J6, so the station states exist on boards with a Pi link; the master stop and the track power stop are read by no board.

| Option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) Station states plus master and track power stop | Each Rev H reports its J6 state as a message class over J5 (in its D-545 link spec), with no new contact or input. The master stop and the track power stop each get a second contact block, electrically apart from the stop contacts, as one NC contact into one hut 0 Mega input: pressed or a broken wire reads PRESSED; a stale hut 0 reads UNKNOWN. The Pi only refuses a start while any stop reads pressed or unknown | The operator sees which stop is pressed before resetting; the station part needs no hardware | Two contact blocks and two hut 0 inputs; low-level contacts needed; hut 0 must stay powered when the master is pressed (UNVERIFIED); BOS-1, the hatches and the wellness room stop have no reporting path until their boards are designed | Two hut 0 inputs; one message class per Rev H spec; new Alarms sources (P5-133); no change to any stop circuit | Contact blocks, contact current and free hut 0 inputs UNVERIFIED (HW-6) |
| (b) Station states only | As (a) for the stations | No new contact or input | The two stops that drop track power are not visible at the screen | hut 0 unchanged | Possible (existing J6 and J5) |
| (c) Master and track power stop only | As (a) for those two | Two inputs on one board; no Rev H firmware work | A pressed station e-stop is not visible at the screen | Rev H link specs unchanged | As (a), HW-6 UNVERIFIED |
| (d) No status to the Pi | Each e-stop has its own lamp or flag; the operator walks the layout before a reset | Nothing on screen can be mistaken for the stop | No help after a stop; relies on the written procedure (P5-505) | None | Possible |

**Ron's advice.** (a), on the test oval for the stops that exist there and on the full layout, where walking to every button over about 237 ft is slow. Never a stop path through the Pi (D-509) (system-review.md:3977). (237 ft is the route length at D-523, system-review.md:3996; the combined route revision 2 has about 255 ft of main, system-review.md:3035.)

**Expansion (D-569).** Under (a) each added Rev H station reports over its own J5 with no new hardware, and the master and track power stops stay two inputs. A station not on a Rev H (a BOS unit, a hatch) needs its own reporting path when its board is designed. Check results: the e-stops grow from ES1 to ES5 and the master in phase 1 to ES1 to ES7 or more at full build-out (system-review.md:3070), each station e-stop with its own station relay (PA-30) and the ES2 relay with up to seven isolated contacts (U-317); under (a) these add no Pi input and no port, because each station state travels on that station's existing J5 link; the two hut 0 inputs are fixed whatever the station count (free hut 0 inputs UNVERIFIED, HW-6). Option (c) scales the same way for the two stops; (b) and (d) add nothing per station. Expansion does not change the advice.

**Status.** Q-197 open.

#### D.2.11 Related open items covered elsewhere in this report

| Item | Card | Why it bears on communications | Status |
|---|---|---|---|
| Rev H J5 and the motor connector J3 are the same JST XH-4 part; a J5 lead in J3 puts motor output onto the Pi side (PA-6, PAQ-7) | Q-180 | Every Rev H link; the 10-board order (D-530) | Waits for this report (D-551) |
| Wired keyboard and Pi Bluetooth off for the run's ON and GO answers | PQ-118 | A wireless keyboard is a radio path to the motion prompts | Waits for this report (D-544 (4)) |
| How the track power stop latches (PA-1, PAQ-1) | Q-181 | The CSB1 stays up on USB after a DC cut unless the lead has VBUS open | Waits for this report (answered "Wait for stakeholder report" at 06:46 UTC 2026-12-22, 23:46 Vancouver 2026-12-21, UTC-7; the power ban of D-215 and D-451 holds meanwhile; questions.md, Q-181 row) |
| District restore after a booster trip, what "district live" means, the reaction to a dead district (PQ-104, PQ-116, PQ-117) | Q-164 | DCC is the command path to the nodes; these decide how its loss is read | Open; PQ-116 is set out in D.2.12. PQ-123 (district names) is settled in substance by D-567 (JQ-8 (a)): rename the command station districts and put the turnout blocks on the main district; the Q-164 card itself is still open |
| Signal heads that lead into another district (PQ-120) | Q-166 | A node lowers its heads only for its own district | Open |
| Mega or Nano; one controller per turnout or per pair (PAQ-4, JQ-17, JQ-18) | Q-183 | Pins, UARTs and the reader options above depend on the board | Waits for this report (D-539) |
| Phase 1 turnouts, 6 or 8 | Q-190 | Sets the phase 1 CAN node count (8 to 11) and where the phase 1 chain ends (T-S, P5-410) | Answered "Wait for stakeholder report" (D-568: confirmed by the owner in Ron XVIII's session at 20:42 UTC, 13:42 Vancouver, UTC-7); shown in this report as an open question (D-533). Partial answer, a lean only: the owner's dashboard row at 20:14:24 UTC (13:14 Vancouver, UTC-7) chose (b) 8 turnouts, with T-W and T-S fixed and dead until their nodes are fitted; D-568 supersedes that row. Ron's advice: 8, fixed and dead until their nodes exist (questions.md:20). Step 4 keeps both cases (6 or 8; M-PD1 needed with 6) |
| Wellness room hatch command path | Q-155 | Through the Pi, from the CSB1 like a turnout, or both; Rev H cannot take a CAN command (PA-34) | Deferred to research task R-wall-hatch (D-502) |
| Reversing section output and proof that it is live (PQ-401, PQ-403); whether the master e-stop also drops the 12 V node supplies (PQ-404) | Q-194 | A monitor node on CAN is one option for PD-2; nodes powered or off after a master stop decides whether CAN reports continue | Open |

**Expansion (D-569), per row.** Each row's options and advice are set out where the row points; the communication side of each is checked here.

1. Q-180 (J5 and J3). No effect on growth beyond D-554; the keyed-lead fix applies to every added Rev H board (10 ordered, 3 to 4 spare, D.2.7). Advice unchanged.
2. PQ-118 (wired keyboard). No effect on growth beyond D-554: one keyboard at the Pi whatever the layout size; its reach (within 5 m of the Pi or a hub, HW-3) follows the enclosure position (D.2.7). Advice unchanged.
3. Q-181 (track power stop latch). The master relay needs one DC contact per CSB1 lead: 2 in phase 1, 3 at full build-out (system-review.md:3264), and a fourth if D-501 growth adds a fourth CSB1 (system-review.md:3102). A relay with a spare DC contact keeps that open; the part is not chosen or priced (C.3.1). Advice unchanged.
4. Q-164 (PQ-104, PQ-116, PQ-117). Each added booster district needs the same restore path (P5-110) and the same live or dead reading; none of the three sets a count limit. PQ-116 is checked in D.2.12; PQ-104 in C.3.7. Advice unchanged.
5. Q-166 (PQ-120). Each district boundary where a head leads into another district is a case for PQ-120, so added districts add cases (Ron's reading); the rule chosen applies to each in the same way. No ceiling; advice in E.1 (Q-166).
6. Q-183 (Mega or Nano; per turnout or per pair). For growth the Mega has 19 of 68 pins and no UART free with every proposal (system-review.md:1565, computed; L-111); the Nano R4 uses 21 of its 21 pins (system-review.md:2537); the classic Nano node has no free UART or pin (L-112). One controller per pair reverses D-387 (SAFETY), and at full size a dead pair node takes out both turnouts of an interlocked pair (system-review.md:2385). Expansion favours one Mega per turnout; the decision is D-539's, in the system overview.
7. Q-190 (phase 1, 6 or 8 turnouts). T-W and T-S are where the later phases join the inner loop; laying them as turnouts in phase 1 avoids lifting the loop later (review/full-size-layout-study-2026-12-22.md:519-522). Both stage orders extend the CAN chain from T-S, and P5-410 ends the phase 1 chain there with a jack for the extension (system-review.md:3378-3380). With 6, M-PD1 is needed to read three BD20s over LOGIC leads of up to about 6 m (U-426 UNVERIFIED), at about $94.66 CAD (system-review.md:3268); with 8, the T-W and T-S nodes, about $237.64 CAD each (system-review.md:3267), are needed at full build-out in any case. Expansion supports Ron's advice of 8; the card stays open (D-568).
8. Q-155 (hatch command path). Each added hatch needs its own Rev H board (L-77) and the command path R-wall-hatch chooses; Rev H cannot take a CAN command (PA-34). No other effect; deferred (D-502).
9. Q-194 (PQ-401, PQ-403, PQ-404). A reversing section needs a CSB1 output of its own (system-review.md:3038), so each added reversing section takes one more output (D.2.3, C.3.4). Under PQ-403's monitor node option, PD-2 proof is one more CAN node (about $94.66 CAD, system-review.md:3268). PQ-404 is checked in C.3.6. Advice unchanged.

#### D.2.12 What "district live" means (Q-164 PQ-116, SAFETY)

**Question.** Does "district live" mean valid decoded DCC packets, amending D-412's edge rule? (system-review.md:992-997)

**Why it matters.** D-412 treats no DCC edges for a short window as a dead district. Edges also come from a CSB1 output in DC mode (PWM), from CSB1 auto-retry pulses into a short and from a noisy tap, so an edge count can read a dead district live, and a stale "live" lets a dead district's blocks read clear on their BD20s (P5-108). The CAN link spec advised in D.2.5 (JQ-15 (a)) covers the Pi-to-node direction with DCC presence (D-412), so this definition is part of that spec's safety case. The CSB1-side district detectors (D-440) use the same definition.

| Option | How it works | Pros | Cons | Effect on the rest of the design | D-527 |
|---|---|---|---|---|---|
| (a) Live only on valid decoded packets | Node firmware counts good packets (preamble and checksum good) from NmraDcc's packet callback at a minimum rate within a set window. On the CSB1 side, a conditioning stage gives a steady level only for decoded DCC (for example a small decoder with its own watchdog) (P5-108 action) | Rejects PWM, retry pulses and noise; meets D-395's "fresh DCC-presence proof" | Amends D-412's edge rule; firmware at every node; a conditioning stage per CSB1-side detector, part not chosen | Node firmware and the CSB1-side detector design (D.1.3 detector row); JQ-15 (a) relies on it | Nodes: possible with a stated change (the tap already reaches D3, an interrupt pin, L-49; system-review.md:1565); firmware only. CSB1 side: UNVERIFIED (no conditioning part chosen; a polled expander cannot do it, P5-108, L-35) |
| (b) Edges with a monostable | A retriggerable monostable after the 6N137 gives a steady level while edges arrive | Meets D-412 rule 2 as written; few parts | Still accepts DC-mode PWM and retry pulses (P5-108) | No change to D-412 | UNVERIFIED (no part chosen) |

**Ron's advice.** (a): only packet decoding rejects PWM and retry pulses (system-review.md:997).

**Expansion (D-569).** Option (a) runs in each node's firmware, so it adds nothing per added node. Each added district needs one more CSB1-side detector and conditioning stage under D-440's one-detector-per-district rule, and one more CSB1 input (D.3.6). Check results: node side, the tap reaches D3, an interrupt pin already in the pin map (L-49; system-review.md:1565), so no pin is added; CSB1 side, five full-size detectors and route c take 7 of the about ten free header pins (D.2.3, computed; U-301 UNVERIFIED), and with the 8874 shield the detectors go on an I2C expander, which a raw poll cannot use for edge counting (P5-108, L-35), so the conditioning stage of (a) is also what lets detectors move onto an expander as districts are added (Ron's reading). Option (b) scales the same way and has the same pin cost. Expansion does not change the advice.

**Status.** Q-164 open.

### D.3 Physical possibility (D-527)

#### D.3.1 Why it matters

The owner made this a standing rule at 03:42 UTC 2026-12-22 (20:42 Vancouver 2026-12-21, UTC-7). Owner's words (D-527):

> "It is absolutely critical: As part of your full system evaluation and prior to your report, You need to take a very very close look at the power and data connections available on all the hardware and evaluate how everything is physically connected. You need to verify that the proposed system is actually possible as the hardware proposed is designed. Look at everything. confirm the power and data connection type. A suggested solution is no good if it is not physically possible when considering the entire system as a whole. This is the most important thing. It doesn't matter how safe and functional the code is (we want it to be safe and functional) if the hardware does not actually work. Future Ron's must understand this. This must be included in your report."

What the rule requires (Ron's reading, D-527): before this report, a physical connection audit of every board, module, supply, isolator, hub, adapter and cable, giving each part's actual power input and every data port from its datasheet or the part itself; every proposed link and power path checked end to end as built, across the whole system at once; and no option, card or design put to the owner as workable unless its physical connections are verified or marked UNVERIFIED with the check it needs.

#### D.3.2 Method

The audit (system-review.md:1277-1882, from review/physical-audit-2026-12-22.md) was a desk audit on 2026-12-22. Nothing was bought, built, wired or powered.

1. **Sources.** Main at cea6630 (part files, wiring inventory, system model, BOM, docs, firmware); the coordination branch; open PRs by diff only (#160 at a6d956c, #189 at 681375a, #193, #122 at 1c1482b); and maker data named per row: the EX-CSB1 and EX-MotorShield8874 KiCad files, CommandStation-EX 5.6.6 source, and datasheets for the ESP32, ESP32-S3, ADuM3160 family, Raspberry Pi 5, SH-C30G, TLP2361, DRV8874, ISO1042, ISO7742, R1SX, MCP2515, ATmega2560, KS0002, KS0006, TSSP4038, 2N7000, G2R, OKI-78SR, GST40A, LMR51430, TMC2209, ESP32-S3-Zero, PN532, Wurth RJ45, S-9.7.1.1, MAX485, JST XH, Adafruit 2167 and TBD62083APG (system-review.md:1300).
2. **Eight area reviews**, each followed by an adversarial check that re-read the sources: Pi and USB; the two EX-CSB1 boards; the turnout Mega node; Rev H and BOS-1; power and protection; delivery machines; open options; cabling and distances. Where the check corrected or refuted a claim, the corrected value is used and the row is marked "corrected".
3. **Three whole-system sums**: pins and ports per board; USB ports, hubs and isolation domains; power budgets. Then a completeness critic.
4. **The test**: a link or power path counts only if the hardware as designed can make it, considered with the whole system. Each row gets one verdict:
   - **possible**: works as designed;
   - **possible with a stated change**: works once the change named in the row is made;
   - **not possible**: cannot be made as designed;
   - **UNVERIFIED**: maker data not read, or a measurement needed. Most measurements need power, which waits for the D-451 conditions and a yes for each power-on.
5. **Later steps applied the same test** to what they added: step 3 (BC-301 to BC-310), step 4 (the full-size bus table), step 5 (HW-1 to HW-7) and item J (a "Physical check" line on each J- finding).

#### D.3.3 Summary counts

| Measure | Count | Source |
|---|---|---|
| Parts audited (P-1 to P-64) | 64 | system-review.md:1314-1420 |
| Links and power paths (L-1 to L-123) | 123 | system-review.md:1422-1557 |
| Possible | 22 (18 %) | Links table |
| Possible with a stated change | 71 (58 %) | Links table |
| Not possible as designed | 16 (13 %) | Links table |
| UNVERIFIED | 14 (11 %) | Links table |
| Findings (PA-1 to PA-60) | 60: 13 SAFETY, 35 MAJOR, 12 MINOR | system-review.md:1624-1746 |
| Unverified items with the check each needs (U-1 to U-41) | 41 | system-review.md:1748-1794 |
| Owner questions (PAQ-1 to PAQ-8) | 8; all are on cards, and PAQ-1 to PAQ-4, PAQ-6 to PAQ-8 wait for this report | system-review.md:1796-1882 |
| Links on the step 2 map not audited by any area | 4: DCC to decoders, hut 0 I2C, Grove 125 kHz reader, camera stream | PA-48 |

Figure D3 (fig/D3-d527-verdicts.svg) shows the verdicts by group and lists every audit row (L-1 to L-123) that is not possible or UNVERIFIED; the rows later steps added are in D.3.4. Figure D2 (fig/D2-links-full-size.svg) shows the full-size buses and runs against their limits; the floor plan of those runs is review/phase5-steps-3-5/step4-districts-and-buses.svg. The power tree, the turnout node pin map and the CSB1 pin map are in review/physical-audit/power-tree.svg, review/physical-audit/mega-node-pinmap.svg and review/physical-audit/csb1-pins.svg.

![Figure D2. Full-size control buses and runs: length against limit (combined route revision 2, D-554)](fig/D2-links-full-size.svg)

*Figure D2. Full-size control buses and runs: length against limit (combined route revision 2, D-554). File: fig/D2-links-full-size.svg.*

![Figure D3. Physical connections audit (D-527): verdict of each of the 123 links and power paths, by group](fig/D3-d527-verdicts.svg)

*Figure D3. Physical connections audit (D-527): verdict of each of the 123 links and power paths, by group. File: fig/D3-d527-verdicts.svg.*

**What is possible as drawn** (system-review.md:1304). The Pi reaches the command station, the CAN gateway, the hut 0 Mega and BOS-1 only through USB, each through its own isolator, and every device behind an isolator is a full-speed device the isolator can pass. The turnout CAN chain on Cat5e works on the test oval (about 5 to 7 m) and on the combined full-size route (about 60 to 65 m installed for about 20 nodes, inside the 180 m the NMRA note allows). Step 4 refines this to about 64 to 71 m installed at full build-out against 168 to 198 m allowed for 17 to 22 nodes (P5-410, Figure D2). The turnout Mega has enough pins for every function, including the proposals, with no pin assigned twice (49 of 68). The Rev H J5 link through its on-board isolator matches the maker's pinout. The BOS-1 perfboard serial link behind its isolator works.

**What is not possible as drawn** (system-review.md:1306). The turnout servo has no supply part, and the ordered keep-alive switch (2N7000) cannot switch the servo or the lamp rail. The Glacier Station unloader needs 8 inputs on a board that has 5, and its I2C sensor cannot connect at all. The elevator's bottom limit cannot also drive the D-506 cut-out relay. BOS-1 board v1 cannot be fitted and cannot run behind its isolator. At full size, readers in blocks with no turnout are metres from any turnout Mega. Route c on the command station's spare UART is impossible once the 8874 is fitted. A Pi on a 3 A supply, a bus-powered hub, and any USB lead from a Rev H controller's own USB-C port to the Pi or a hub are not possible. The command station district detectors have no 5 V supply.

**What is unsafe as drawn and needs a change before power** (system-review.md:1308): the 13 SAFETY findings below.

| Finding | What | Card or action |
|---|---|---|
| PA-1 | A stop that cuts a CSB1's DC input does not latch; track power can return on release | Q-181 (PAQ-1), waits for this report |
| PA-2 | The booster can draw about 10 A through a barrel jack rated 5 A | Booster config with MAX_CURRENT 2250 mA or less |
| PA-3 | The keep-alive cannot cut the servo or lamp rail; the servo has no supply | Servo buck and a rated switch per node |
| PA-4 | Cutting motor power at a Rev H removes holding torque and does not reach the D-511 safe state | Q-182 answered (a): passive safe states (D-540) |
| PA-5 | The elevator moves by itself at every power-up | No motion after power-up until an explicit RESET |
| PA-6 | A Rev H J5 serial lead fits the motor connector J3 | Q-180 (PAQ-7), waits for this report |
| PA-7 | A USB-C lead from a Rev H controller to the Pi or a hub bypasses the ISO7742 | Labelled ports; no spare hub port within reach of a Rev H |
| PA-8 | The elevator bottom limit cannot also drive the D-506 cut-out relay | A second pole or switch wired to the relay |
| PA-9 | Break-beam sensors read "clear" on a broken wire or a dead receiver | Emitter-off test or an active-level sensor |
| PA-10 | The unloader-to-gondola handoff has no hardwired permissive | Second top-switch contact or a mechanical stop |
| PA-11 | Radios on safety controllers are off only by firmware | D-553 (1): radios off, checked at commissioning |
| PA-12 | The whole-fridge plan cuts air ports in a cabinet whose tubing and refrigerant are unknown | riley316 states model and refrigerant on #172 |
| PA-13 | A MAX7219 or MAX7221 is not dark when its controller fails (only if a matrix driver is picked) | Ron's advice: keep the TBD62083APG |

**Expansion (D-569), the actions above.** Most actions are per item and are repeated for each item added for growth, with no ceiling: PA-2 (MAX_CURRENT on every added booster output), PA-3 (a servo buck and rated switch on every added node), PA-4, PA-5, PA-8, PA-9 and PA-10 (on every added machine or station), PA-11 (radios off on every added board, D-553 (1)), PA-12 (one fridge). Three bear on growth:

1. PA-1 (Q-181). One DC contact per CSB1 lead on the master relay; a fourth CSB1 for growth needs a fourth contact (system-review.md:3102, :3264; D.2.11 item 3).
2. PA-7. "No spare hub port within reach of a Rev H" limits where spare USB capacity may be kept. Safety comes first (D-569): spare ports for growth are kept on hub H1 in the enclosure, not on a station hub within reach of a Rev H (D.2.7, check 2).
3. PA-13. The TBD62083APG pair gives each node 16 lamp outputs on 16 pins (L-57); added lamps per node fit only within the 19 pins the Mega has free with every proposal (system-review.md:1565, computed) or on a PCA9685 (U-423 UNVERIFIED). A MAX7221 needs only 3 pins and fits (system-review.md:1565), but it is not dark when its controller fails (PA-13, SAFETY), so safety keeps the TBD62083APG; advice unchanged.

#### D.3.4 Every link and power path, with its verdict

The table below lists all 123 audit rows by group, with the verdict after the adversarial checks and the change the audit names. For rows that are not possible or UNVERIFIED, the audit's reason is added. Each group header gives the source lines, where the full row (medium, reason and sources) can be checked. After each group, a "Growth ceilings (D-569)" note names the verdicts in it that limit growth beyond the 14-turnout build-out of D-554; D.3.6 item 4 summarises them.

**Pi and USB** (L-1 to L-20, 20 rows; system-review.md:1429-1448)

| Id | Link and its ends | Verdict | Change needed (from the audit row) |
|---|---|---|---|
| L-1 | Pi supply: 27 W supply to Pi USB-C | possible with a stated change | Treat the 27 W unit as required; the old unit only if the replacement Pi reads max_current 5000 with it after H6; Pi within 1.2 m of an outlet |
| L-2 | Pi port A to command station: Pi USB-A to 2107 #1 to CSB1 J114 USB-C (CH340C) | possible with a stated change | USB-A to USB-C lead with VBUS open (CH340C appears to be on +3V3, so it enumerates with DC on); SW1 at full speed; CSB1 never flashed or run on the isolator alone; Wi-Fi off; bench current check |
| L-3 | Pi port B to CAN gateway: Pi USB-A to 2107 #2 to SH-C30G USB-B | possible with a stated change | Measure draw in listen-only and normal mode; SW1 full speed; isolated +5V terminal unconnected; can0 listen-only |
| L-4 | Pi port C to hut 0 Mega: Pi USB-A to 2107 #3 to Mega USB-B (16U2) | possible with a stated change | psu_mega on the barrel at 7.5 to 9 V, never the 5V pin; SW1 full speed |
| L-5 | Pi port D to hub H1: Pi USB-A to self-powered hub | possible with a stated change | Self-powered hub with 7 or more ports (9 with hatch boards) that does not back-feed VBUS |
| L-6 | Bus-powered hub on port D: Pi to bus-powered hub | **not possible** | Self-powered hub (L-5). Reason: Isolator #4 alone can draw up to about 290 mA and the keyboard receiver 98 mA, inside the shared 1.6 A (RPI) |
| L-7 | Pi USB and FAN budget, 5 A supply: Pi 1.6 A limit to isolators #1 to #3, hub upstream, cooler | possible with a stated change | 5 A supply; bench measurement |
| L-8 | Same budget with a 3 A supply (600 mA): Pi to the same loads | **not possible** | 5 A supply. Reason: One unplanned load (CSB1 VBUS not cut, or psu_mega off) takes it to about 0.77 A; worst case 1.03 A (RPI) |
| L-9 | Pi 5 A input total: 27 W supply to board, USB, M.2 HAT+ and SSD | UNVERIFIED | Read the SSD rating; measure. Reason: 3 A is the HAT's capacity, not the SSD's draw; 0.8 A is typical, not maximum (RPI M.2 HAT+ page; DEC D-401) |
| L-10 | Hub to Rev H J5 (elevator, fridge, unloader pusher, wall lift; hatches if Rev H): Hub port to adapter to J5 XH-4 (VISO, GND_ISO, TXO, RXI) | possible with a stated change | Rev H J5 table in the protocol; leads that cannot fit J3; adapter VCC equal to its logic level; adapters with serial numbers |
| L-11 | Hub to BOS-1 perfboard: Hub port to 2107 #4 to 3.3 V adapter to GP7, GP8, GND | possible with a stated change | SW1 full speed; label the lead (opposite VCC rule to J5); measure adapter draw |
| L-12 | BOS-1 board v1 native USB behind 2107 #4: Isolator USB-A to Zero USB-C (VBUS = VZ) | **not possible** | Perfboard serial link; or v1 with a charger in the Zero's USB-C and data through J5 behind the isolator (pcb_v1 README:25); v1.2 with its own supply (D-311). Reason: v1 draws about 0.5 A through the Zero (JP1 USB) or the Zero alone from VBUS (EXT); isolated side gives 100 mA; an own supply on the 5V pin would back-feed VISO (PR189 pcb_v1/README.md:21-30; WZ) |
| L-13 | Keyboard and mouse: Hub port to HID devices | possible | none |
| L-14 | Booster CSB1 USB to Pi: Pi to booster J114 | **not possible** | Flash from a PC through its own isolator only (SR:393, :515). Reason: No Pi port is left, and a lead without an isolator would join the A1/A2 track domain to the Pi (KC J114 shell = GND = J201 negative) |
| L-15 | Rev H Zero USB-C to Pi or hub: Zero USB-C to host | **not possible** | Bench only, 24 V off or through an isolator. Reason: Zero 5V pin is VBUS with no diode, fed by the board's 24 V buck; USB ground is the 24 V return: bypasses ISO7742 (WZ; PR160 README:37-41; D-333) |
| L-16 | Turnout Mega USB-B to Pi: Mega USB-B to host | **not possible** | Bench PC only; also unplug the node 5 V link (OKI note 7). Reason: With 5 V on the 5V pin and no VIN, T1 joins host VBUS to the node rail (arduino-mega-2560.toml:27; D-439) |
| L-17 | Pi network: Pi Ethernet RJ45 or Wi-Fi to office network | UNVERIFIED | Owner answers PQ-113 (PQ-113 since answered by D-544: Wi-Fi client, Ethernet allowed); confirm a drop or coverage. Reason: Interface choice open (PQ-113); no data drop recorded at the enclosure (SR:539, :968) |
| L-18 | Pi to display: Pi micro-HDMI to display or W2 TV | possible with a stated change | Micro-HDMI cable; record cord type (H6) and TV position (Q-170) |
| L-19 | Pi 40-pin header: Pi J8 to nothing | possible | Record that D-267 does not cover a Raspberry Pi accessory, or read the HAT+ brief |
| L-20 | Full-size Pi to stations and hatches: Pi in the print area to loading (9.4 m), unloading (10.9 m), hatch 1 (8.6 m), hatch 2 (7.7 m) by track route | possible with a stated change | Adapters at the boards, station hub H2 fed through an active repeater; or move the enclosure; or a station bus (D-501, D-503): owner question PAQ-6 |

**Growth ceilings in this group (D-569).** The Pi's four USB-A ports are all used (L-2 to L-5; P-1) and no Pi port is left (L-14), so every added USB device (a J5 adapter, a BOS isolator, a light controller) takes a port on hub H1 or a station hub. H1 needs 7 or more ports, 9 with hatch boards (L-5); the five-tier limit, with each isolator counting as a tier, is UNVERIFIED (U-18). The Pi's own USB and FAN budget is 1.6 A on a 5 A supply (L-7), so added isolators go on the self-powered hub, whose supply must be sized for them (U-318). Beyond about 5 m (L-20) the station bus (D.2.7 (c)) is the path with room for more stations.

**Command station and booster** (L-21 to L-37, 17 rows; system-review.md:1450-1466)

| Id | Link and its ends | Verdict | Change needed (from the audit row) |
|---|---|---|---|
| L-21 | Command station supply via master e-stop: Floating supply to relay contact to J201 | possible with a stated change | MAX_CURRENT set; supply 24 V or less; latching relay with manual reset; VBUS-open lead (L-2); firmware change (PA-1) |
| L-22 | Booster supply, A1 and A2: Floating supply to relay contact to booster J201 | possible with a stated change | Booster config.h with MAX_CURRENT 2250 mA or less, BOOSTER_INPUT 32, Wi-Fi off |
| L-23 | CSB1 outputs to district buses: J101, J103 (16 to 28 AWG) to 14 AWG bus | possible with a stated change | 16 or 18 AWG pigtail to a terminal block in the enclosure |
| L-24 | PROG output: Command station J103 (or J101) to programming track | possible | none |
| L-25 | RailSync from B2 to booster: Command station B2 terminal to booster J110 (R115 1 k, TLP2361, D106) | possible with a stated change | External series resistor at J110, about 1.8 k 0.25 W at 15 V (about 4.8 mA, computed); record which wire goes to pin 1 and 2; D-412 phase check; PQ-111 |
| L-26 | 8874 stacked on command station (logic): CSB1 J107, J108, J112, J113 to 8874 | possible | Check plug clearance over J110, J111, J201 with stacking headers |
| L-27 | 8874 motor supply: Third supply to 8874 J201 | possible with a stated change | Floating supply, 26 V or less (J110 limit), dropped by the master; confirm board revision |
| L-28 | 8874 track C to booster J110: Shield J101 to booster J110 | possible with a stated change | As L-25 for the resistor; track C fixed as MAIN |
| L-29 | Route c on Serial2, no shield: Adapter UART to CSB1 IO16 (J107 pin 7) and IO17 (J112 pin 6) plus GND | possible with a stated change | Translation both ways for a 5 V adapter; CSB1 build with the Serial2 command port; retained connector |
| L-30 | Route c on Serial2 with the 8874: Adapter to CSB1 with shield | **not possible** | Owner picks: PAQ-2. Reason: IO16 is track D power pin, IO17 its fault pin; shield alternates land on D5 (no ESP32 net) or D1 (the Pi link) (CS MotorDrivers.h:114-118; MS JP103, JP106) |
| L-31 | Route c over Wi-Fi: ESP32 adapter to CSB1 | **not possible** | Not advised. Reason: KITT CSB1 config turns Wi-Fi off; wireless on a safety path (main myConfig.h:20-21; D-344) |
| L-32 | Route c adapter to the CAN chain: Adapter to Cat5e chain | possible | none |
| L-33 | CSB1-side detector supply: Nothing to 6N137 VCC | **not possible** | Floating 5 V supply for the detectors, BOM lines (P5-32). Reason: CSB1 offers only 3.3 V on its connectors; its +5V pin is live only on barrel power (KC; optocoupler-6n137.toml:21) |
| L-34 | Detector read path, no shield: 6N137 outputs to IO4, IO13, IO18, IO26 (or IO36/39 with external pull-ups) | possible with a stated change | 3.3 V pull-ups; avoid IO12 and IO5; edge counting (P5-108) |
| L-35 | Detector read path with the 8874: 6N137 outputs to an I2C expander on Qwiic | possible with a stated change | Expander at the CSB1 with an edge-counting read path |
| L-36 | Command station J113 pins 7 and 8: ESP32 GPIO3/GPIO1 (CH340C) to nothing | possible | Keep empty |
| L-37 | Booster USB for flashing: PC to booster J114 | possible with a stated change | Write the booster config.h; unplugged in operation |

**Growth ceilings in this group (D-569).** With the 8874 shield (L-26 to L-28) every CSB1 header pin is taken and only I2C is left (system-review.md:1566), and route c is excluded (L-30). Without it, route c (L-29) takes Serial2, the CSB1's only spare UART, and two of about ten free pins (U-301 UNVERIFIED). Each CSB1 has two outputs (P-10); the full build-out uses all six outputs of three boards, so D-501 growth needs a fourth CSB1 or an 8874 shield (system-review.md:3102). RailSync is not a limit: one output feeds every booster's J110 in parallel at about 4.8 mA each (L-25, L-28; system-review.md:3106). Each added district adds one detector on the floating 5 V supply and one read input (L-33 to L-35).

**Turnout node** (L-38 to L-59, 22 rows; system-review.md:1468-1489)

| Id | Link and its ends | Verdict | Change needed (from the audit row) |
|---|---|---|---|
| L-38 | 12 V supply to four nodes: GST40A12 to fused strip to node bucks | possible with a stated change | 60 W or larger supply, or one 40 W per two nodes; C13 cord; 2 A fast-blow per OKI input |
| L-39 | Logic 5 V into the Mega: OKI buck to Mega 5 V rail | possible with a stated change (corrected) | Land 5 V on a Mega 5V pin and draw it; check the stacked shield leaves the power header reachable |
| L-40 | 12 V into KS0002 jack or VIN: 12 V to jack or VIN | UNVERIFIED | Keep the 5V-pin feed unless the regulator is shown to cope. Reason: Keyestudio warns of overheating above 12 V; regulator not identified (KS2) |
| L-41 | Mega to MCP2515: D2, D50 to D53 to INT, SO, SI, SCK, CS | possible with a stated change | RESET RC; D53 OUTPUT first; CS pull-up |
| L-42 | MCP2515 to ISO1042: TXCAN, RXCAN to TXD, RXD | possible | none |
| L-43 | R1SX to ISO1042 VCC2: R1SX-0505 output to VCC2 | possible with a stated change | About 20 mA preload, clamp, LDO, or a regulated isolated supply; bench check |
| L-44 | Node to CAN chain: ISO1042 CANH, CANL, GND2 to two RJ45 | possible with a stated change | RJ45 breakout or screw terminals; pass 4, 5, 7, 8 through; one pinout |
| L-45 | Readers on the shared SPI bus (as drawn): D50 to D52 and CS D22 to D24 to 3 PN532 | possible with a stated change | Prefer L-46; otherwise a tri-state buffer per reader, CS pull-ups, 1 MHz or less |
| L-46 | Readers on HSU (PQ-110 (a)): Serial1 (D18/D19), Serial2 (D16/D17), Serial3 (D14/D15) to 3 PN532 | possible with a stated change | Confirm KS0006 header for D14 to D19; set each board from its HSU default; non-blocking driver |
| L-47 | IR emitters: D10 38 kHz drive plus D25 to D27 enables to 3 TSAL6200 | possible with a stated change | Per-beam gate part |
| L-48 | IR receivers: TSSP4038 to D34 to D36 | possible with a stated change (corrected) | VS from logic 5 V; wire map on the drawing; never a 6 V servo rail on those pins |
| L-49 | DCC tap: District bus far end to 6N137 to D3 | possible with a stated change | 1 to 4.7 k pull-up; resistor or fuse at the tap end; order list lines |
| L-50 | BD20 outputs to the Mega: BD20 LOGIC, GND to D32, D33 | possible with a stated change | Settle PQ-115; external 10 k and 0.47 uF |
| L-51 | D-378 loop-back: D4, D5 via 330 ohm through each BD20 hole to 0 V | UNVERIFIED | Bench test. Reason: Pin current fine (about 15 mA); BD20 response to a DC pulse unknown (P5-29) |
| L-52 | Servo signal: D9 to servo | possible | none |
| L-53 | Servo power path: 12 V to servo regulator to keep-alive switch to servo V+ | **not possible** | Servo buck per node; logic-level P-MOSFET or load switch rated well above stall, off by default. Reason: No servo regulator on any list; 2N7000 (200 mA, N-channel) cannot high-side switch about 1 A (N7K; SR:193, :249) |
| L-54 | Keep-alive to lamp rail and frog-enable coil: Keep-alive switches to 0.16 A lamp rail (high side) and 106 mA coil (low side) | possible with a stated change | High-side switch for the lamp rail; timer supply stated; readback on D28 |
| L-55 | Frog relays: Reverse contact node and D8 to two G2R-1-E; contacts to the frog | possible with a stated change | Separate D31 sense from the gate; both rail feeds drawn; BOM to G2R-1-E |
| L-56 | Point contacts: Reeds to D30, D31 | possible with a stated change | Add parts; isolate D31. Superseded by D-567 (JQ-4 (a)): microswitches on the tie-bar side of the linkage, not reeds |
| L-57 | Lamps: D37 to D49, A0 to A2 to 2 TBD62083APG to 16 LEDs on the lamp rail | possible with a stated change | Read the Toshiba datasheet before layout |
| L-58 | Reader 5 V: Per-node buck (TW) or one central 2 A regulator (RFID, OL) to readers | possible with a stated change | One reader buck per node, 0.6 A or more |
| L-59 | Turnout Mega pin budget: All node functions to 68 usable pins | possible | none |

**Growth ceilings in this group (D-569).** With every proposal a turnout Mega uses 49 of 68 pins, leaving 19 (L-59; system-review.md:1565, computed). HSU readers take all three spare UARTs (L-46), so each Mega takes at most three readers and no RS-485 (L-111). These are limits per node, not per layout: growth adds nodes. For the 12 V feed (L-38), at full size two worst-case nodes per GST60A12 on a 14 AWG zone run is the limit beyond about 15 m (system-review.md:3043; PQ-406, C.3.3).

**Rev H, BOS-1 and stations** (L-60 to L-89, 30 rows; system-review.md:1491-1520)

| Id | Link and its ends | Verdict | Change needed (from the audit row) |
|---|---|---|---|
| L-60 | Rev H supply: 24 V supply to J1 | possible with a stated change | Choose a floating supply per motor; switch it on the mains side or scope VIN at hot-plug |
| L-61 | Rev H stepper: GP4, GP5, GP6, GP43 to TMC2209 to J3 to NEMA 17 | possible with a stated change (corrected) | Set Vref at 1.2 A or less per module; check coil pairs; read TMC2209 PDN_UART behaviour |
| L-62 | Station e-stop to J2: NC contact to J2 VIN-VM | possible with a stated change | Two-contact heads (J2 and J6 together); DC and inrush ratings; proven passive hold (PA-4) |
| L-63 | Station e-stop to J6: Second NC contact to J6 (3V3 via 330 ohm) | possible with a stated change | Gold-clad or low-level contact per board |
| L-64 | Master e-stop to Rev H: Master to each board's J2 | possible with a stated change | Relay per station, de-energised = stop; firmware waits for a RESET after power-up |
| L-65 | Rev H inputs: IN1 to IN6 to limits, sensors, reset | possible with a stated change | Bridge JP2 to the sensor voltage; NC limits; no 5 V push-pull sensors |
| L-66 | Rev H LEDs: J8 (GP7), J9 (GP3) to WS2812 strips and the FLOW panel | possible with a stated change | One LED cap over every output, or a separate 5 V LED supply with common ground |
| L-67 | Elevator bottom limit reused for D-506: IN1 contact to loading cut-out relay | **not possible** | Second pole or second switch wired fail-safe to the relay. Reason: NC to ground reads 'at bottom' on a broken wire; D-506 needs open on a broken wire; no spare input (PR189 main.py:38, :57) |
| L-68 | Unloader sensors on one Rev H: 6 lever switches and 2 beam pairs to IN1 to IN6 | **not possible** | Input-by-input allocation across the unloader and wall-lift boards, series chains where safe, or another board. Reason: 8 inputs against 5 (6 with JP3 re-bridged) (#173 comment 7931187866; PR160 board.py:143-145) |
| L-69 | Unloader I2C sensor: I2C sensor to Rev H | **not possible** | Digital sensor instead. Reason: No I2C header, no free GPIO, inputs RC filtered (PR160 board.py:196-198) |
| L-70 | Break-beams to Rev H: Adafruit 2167 to IN4 (VSENS) or any input with 5 V from J7/J8/J9 pin 1 | possible with a stated change | No bare break-beam for a clear signal without a firmware emitter-off test; documented power harness |
| L-71 | Gondola-at-top permissive to the unloader: Wall-lift top switch to unloader board | possible with a stated change | Second contact of the top switch into a freed unloader input, or a mechanical stop |
| L-72 | Unloader 'not home' contact (D-511 (4)): Second plates-open contact to a CSB1 or node input | UNVERIFIED | Design it with the input allocation. Reason: Needs an independent contact and a free input; neither exists (DEC D-511) |
| L-73 | Fridge inputs: HOME, LOAD, door, can waiting, NTC to a Rev H | possible with a stated change | Drop the optional inputs or re-bridge JP3 (fan always on) |
| L-74 | Fridge relay box trigger: J8 or J9 pin 2 (74AHCT125 via 330 ohm) to relay box | possible with a stated change | Box off when its trigger is unpowered, rated for the compressor, triggered by 5 V via 330 ohm |
| L-75 | Fridge thermistor: 10 k NTC to IN4 (GP10) or IN6 (GP8) | possible | none |
| L-76 | Fridge fan: J7 to 5 V fan | possible | none |
| L-77 | Hatch stepper: Hatch NEMA 17 to its own Rev H J3 | possible with a stated change | One board per hatch; 10 boards (D-530) cover six machines |
| L-78 | Hatch OPEN and CLOSED proof to the train: Hatch switches to Pi or CSB1 | UNVERIFIED | Reason: Command path open (Q-155, D-502) |
| L-79 | BOS-1 perfboard supply: Outlet 5 V to the 5 V rail | possible | Record the supply model and mark |
| L-80 | BOS-1 to its PN532: GP1, GP2, GP4, GP5, 5 V, GND to the SPI header | possible | none |
| L-81 | BOS-1 board v1 controller sockets: Zero to J1, J2 | **not possible** | Swap J1 and J2 nets or positions before ordering. Reason: Rows mirrored: the Zero's VBUS lands on the GP43 net (PR189 pcb_v1/bos1_station_v1.kicad_pcb; WZ) |
| L-82 | BOS-1 on an RS-485 station bus: GP7, GP8, one spare GPIO to a transceiver | possible with a stated change | 3.3 V transceiver or RO level shift; pin-numbered pinout that cannot mate with the CAN chain |
| L-83 | BOS-1 e-stop: ES2 to BOS-1 | possible | State it in the e-stop design |
| L-84 | Pi and controller on top of the fridge (riley316): Pi on the fridge at the loading station | possible with a stated change | Owner decides the enclosure position (PAQ-6) |
| L-85 | Fridge mains: Fridge plug to a floor-level GFCI receptacle on its own circuit | UNVERIFIED | Reason: Receptacle not installed; Q-129, Q-172 open |
| L-86 | Glacier Station headroom (118 mm): Rail at about 2300 mm to soffits | possible | Site measurement |
| L-87 | Hatch 1 headroom (220 mm needed): Rail to the grid 8 beam | UNVERIFIED | Measure the haunch. Reason: Study gives about 216 mm here and about 316 mm generally, with no reason for the gap (FS:412-414, :609-611) |
| L-88 | Wall lift travel at 2.30 m: C-beam 1500 mm | possible | none |
| L-89 | Unloader and C-beam fixing: Unloader and lift to the demising wall | possible with a stated change | Floor-standing frame holding the 193 to 205 mm track offset |

**Growth ceilings in this group (D-569).** Each Rev H has 5 inputs (6 with JP3 re-bridged), one stepper output and no I2C, SPI, CAN or RS-485 header (P-32; L-68, L-69), so a station that needs more sensors or a bus connection needs another board. 10 boards are ordered (D-530): six are named for machines (L-77; system-review.md:3290) and a seventh if the unloader needs a second board (L-68, U-318), so 3 to 4 are spare (computed). BOS-1 on a station bus needs a 3.3 V transceiver and a spare GPIO for its enable line (L-82; U-38 UNVERIFIED).

**Mains, supplies and e-stops** (L-90 to L-100, 11 rows; system-review.md:1522-1532)

| Id | Link and its ends | Verdict | Change needed (from the audit row) |
|---|---|---|---|
| L-90 | Wall outlet to bar (test track): Outlet to switched bar | possible | Choose the bar |
| L-91 | N17 to GFCI to supplies (full layout): Four K receptacles to GFCI to supplies in several rooms | possible with a stated change | GFCI per receptacle group, 120 V leakage register, fridge on its own GFCI, N17 split per the electrician |
| L-92 | Master e-stop to both CSB1 DC inputs: Master to relay contacts in both J201 leads | possible with a stated change | Relay or contactor, DC rated, latching with manual reset; VBUS-open lead (PA-1) |
| L-93 | E-stop loop on D-528: Master through ES1 to ES7 | possible with a stated change | Penetration accepted under L19 (PAQ-8); ES2 re-placed for D-528 |
| L-94 | D-506 cut-out relay contacts: Relay contacts in the loading siding feeder | UNVERIFIED | Choose the relay. Reason: Coil domain, DC contact rating against 6 to 10 A, and coil-to-contact insulation not set (DEC D-506) |
| L-95 | Hut 0 supply: psu_mega to Mega X1 barrel | possible with a stated change | Floating 7.5 to 9 V supply into the barrel |
| L-96 | EPICAC supply: psu_acc to EPICAC LEDs | possible | Choose it |
| L-97 | Hut 0 I2C bus: Hut 0 Mega to PCA9685 bar 0x43 and EPICAC boards | UNVERIFIED | Check before power. Reason: No area checked pins, pull-ups, supply or OE (critic) |
| L-98 | Grove 125 kHz reader: Hut 0 Serial2 to the Grove reader | UNVERIFIED | Add to the hut 0 5 V budget; measure. Reason: VCC 4.75 to 5.25 V, current not published, connector pitch not published (grove-rfid-125khz.toml:23, :39, :64-68) |
| L-99 | Camera stream: Camera on the beer train to the Pi | UNVERIFIED | Identify the camera and its link. Reason: Implies a radio on a moving train against D-344; no part examined (main deploy/systemd/system/kitt-camera.service:2) |
| L-100 | DCC to decoders: CSB1 outputs through the rails to loco decoders | UNVERIFIED | Read decoder data; check lit-car gap bridging. Reason: No decoder datasheet read; decoder current against the proposed MAX_CURRENT not checked; speed memory (CV122) bears on PA-1 (P5-3, P5-143) |

**Growth ceilings in this group (D-569).** The master e-stop needs one DC-rated contact per CSB1 lead (L-21, L-92): 2 in phase 1, 3 at full build-out (system-review.md:3264), and a fourth for a fourth CSB1 (system-review.md:3102). The e-stop loop grows from ES1 to ES5 and the master in phase 1 to ES1 to ES7 or more (L-93; system-review.md:3070); the ES2 relay may need up to seven isolated contacts (U-317). Hut 0's I2C bus (L-97) is UNVERIFIED, so its address headroom is not known.

**Open options** (L-101 to L-113, 13 rows; system-review.md:1534-1546)

| Id | Link and its ends | Verdict | Change needed (from the audit row) |
|---|---|---|---|
| L-101 | Nano to MCP2515: D10 to D13, D3 to MCP2515 | possible with a stated change | CS pull-up |
| L-102 | Nano to MCP23017 and PCA9685: A4/A5 to 0x20 and 0x40 | possible with a stated change | Timeouts, bus clear, RESET on A3 |
| L-103 | Keep-alive to PCA9685 OE: D7 and keep-alive to OE | possible with a stated change | Pull-up 4.3 k or less per board at the board end |
| L-104 | PCA9685 to lamps: LED0 to LED15 source-wired | possible with a stated change | Series resistor per colour |
| L-105 | Nano node supply: 12 V to OKI to node 5 V | possible | none |
| L-106 | Three PN532 on a Nano node: Nano to 3 readers | possible with a stated change (corrected) | Not advised: keep the Mega (PAQ-4) |
| L-107 | MAX7219 on a Nano: D11, D13, D7 to DIN, CLK, LOAD | possible with a stated change | V+ through a rated keep-alive switch with bleed; LOAD pull-up; common-cathode heads |
| L-108 | MAX7219 on the Mega shared SPI: D50 to D52 to MAX7219 | possible with a stated change (corrected) | Not advised; MAX7221 on its own pins if wanted |
| L-109 | MAX7221 on the Mega, own pins: Three dedicated pins to MAX7221 | possible with a stated change | KQ-1 (b) conditions and a rated V+ switch |
| L-110 | Pi to isolated USB-RS-485 adapter: Pi USB to adapter | UNVERIFIED | Choose and read its datasheet. Reason: No model chosen (PR #122:249-251) |
| L-111 | MAX485 on a Mega: Serial1 and D22 to MAX485 | possible with a stated change | Pick one use for the spare UARTs |
| L-112 | MAX485 on the Nano node: Nano to MAX485 | **not possible** | Reason: Only UART is the USB one; no pin free (NN:32, :46) |
| L-113 | RS-485 station bus cable: Master to stations | possible with a stated change | Pin-numbered pinout on a connector that cannot mate with the CAN chain; bias at one point |

**Growth ceilings in this group (D-569).** The Nano node has no free UART or pin (L-112), so it has no growth path for RS-485 or added functions; L-106's "keep the Mega (PAQ-4)" is supported by expansion (L-59: 19 pins free). L-111: a MAX485 on a turnout Mega needs a spare UART, which HSU readers take (one use for the spare UARTs). L-113: the station bus has length margin (about 11 m plus the BOS stations against 1200 m at 100 kbit/s, system-review.md:3214).

**Cabling and distances** (L-114 to L-123, 10 rows; system-review.md:1548-1557)

| Id | Link and its ends | Verdict | Change needed (from the audit row) |
|---|---|---|---|
| L-114 | Test oval CAN chain: Gateway breakout to T1, T2, T3, T4 | possible | One terminator at each end; 60 ohm check |
| L-115 | Test oval feeders through BD20: Bus to box to rail | possible with a stated change | State the length; keep under 1 m or use 20 AWG; quarter test |
| L-116 | Test oval local leads: Node to lamps, servo, reeds, IR, frog | possible | none |
| L-117 | Full-size CAN chain: Gateway to about 20 nodes on the D-528 route | possible | Record MCP2515 bit timing (S971 5.1); bench test at the installed length |
| L-118 | Full-size 12 V to nodes: Supplies to 12 or more nodes | possible with a stated change | Zone supplies with fused branches |
| L-119 | Full-size district buses: Boosters at the enclosure to the oval far end (about 41 m) | possible with a stated change (corrected) | District and booster plan; quarter-test prediction with rail resistance at the chosen voltage and MAX_CURRENT |
| L-120 | Full-size DCC taps: Bus far end to node 6N137 | possible with a stated change | Resistor or fuse at the tap end |
| L-121 | Full-size block feeders and BD20s: Block sub-bus through one BD20 to 3 to 7 feeders | possible with a stated change | Design the sub-bus; measure the hole |
| L-122 | Full-size readers in blocks with no turnout: Turnout Mega SPI to readers metres away (P2 to J2 about 7.6 m) | **not possible** | Reader or block nodes on CAN (P5-130). Reason: SPI over metres is not the short lead D-409 condition 5 requires (FS:749-771) |
| L-123 | Full-size RailSync and detectors: Inside the enclosure | possible with a stated change | As those rows |

**Growth ceilings in this group (D-569).** L-117: one CAN segment at full build-out (about 64 to 71 m installed against 168 to 198 m allowed for 17 to 22 nodes), with room for about 10 to 13 more nodes at the build-out's average spacing (D.2 reference figures, computed), if the chain is extended only at its far end (P5-410). L-119: district buses about 41 m from E1 to the far end; E2 makes the runs to the oval's west end about 7 to 8 m longer (layout study, enclosure table E2). L-122: readers more than about 1 m from a node need reader nodes (P5-411), so reader growth is node growth.

**Communication links checked after the audit.** Later steps added these rows under the same test; the audit rows above are not changed by them unless stated.

| Id | Link | Verdict | Source |
|---|---|---|---|
| J-14 | Readers on the MCP2515's SPI bus as drawn | Not possible as drawn (level margin and continuous clamp current); possible with HSU or a buffer per reader. Tightens L-45 | Item J |
| J-15 | Readers on HSU, Serial1 to Serial3 | Possible with a stated change (one pull-up per reader TX, at most three per Mega); shield header, clone board, receive tolerance and KS0002 clock UNVERIFIED | Item J |
| J-16 | Full-size readers in blocks with no turnout | Possible only by reader nodes on CAN; not possible on turnout Mega SPI | Item J |
| J-6 | CAN link spec and node identity | Possible with a stated change (EEPROM id plus straps on A8 to A11) | Item J |
| J-20 | CAN cable pinout | Possible with a stated change (S-9.7.1.1 with pass-through; perfboard-fit jack) | Item J |
| J-21 | R1SX output at the ISO1042 idle load | Possible with a stated change; voltage at 2 % load UNVERIFIED | Item J |
| BC-301 | Stop beams to CSB1 inputs | Not possible as drawn (pins, level, isolation) | Step 3 |
| BC-302 | Cart at bottom to a CSB1 input | Possible only if a pin is left after BC-301 | Step 3 |
| BC-303 | Unloader not-home to a CSB1 input | UNVERIFIED, as L-72 | Step 3 |
| BC-308 | Unloading confirmation at the pickup | Keyboard and BOS-1 wiring possible; a wired button needs a free input | Step 3 |
| P5-410 | Full-size CAN chain, one segment, extended only at its far end | Possible (about 28 m phase 1, 64 to 71 m full build-out, against 168 m or more) | Step 4 |
| Step 4 bus table | USB to stations and hatches | Not possible as one segment (Q-184) | Step 4 |
| Step 4 bus table | Station bus, if chosen | Possible with a stated change (pinout that cannot mate with CAN) | Step 4 |
| P5-420 | Block light data, lights 2 to 4, at full size | Not possible as designed (PQ-408) | Step 4 |
| HW-3 | Keyboard reach | Within 5 m of the Pi or a hub, or behind an active repeater; wired or wireless open (PQ-118) | Step 5 |
| HW-6 | Status contacts for the master and track power stops | Parts UNVERIFIED | Step 5 |
| HW-7 | A second or remote KITT LINK screen | Only by HDMI and USB: no SSH, no screen sharing, the Pi is not a server (D-544, D-553) | Step 5 |

**Growth ceilings in these rows (D-569).** BC-301: station inputs reach up to 10 at full size with the hatches against about 5 free CSB1 pins (system-review.md:2815), so growth goes through relay cut-outs and an expander (D.2.8). The step 4 USB row: stations do not fit one USB segment, and growth in stations favours the station bus (D.2.7). P5-420: lights 2 to 4 have no data path at full size (D.2.9). J-6: the node id straps on A8 to A11 give 16 combinations if binary-coded, fewer than the full build-out's 17 to 22 nodes (D.2.5).

#### D.3.5 What must be checked on parts before any purchase

D-527 (2): no option goes to the owner as workable unless its connections are verified or marked UNVERIFIED with the check it needs. The list below groups the unverified items of the audit and of the later steps (U-, L-, HW- and item J) and the part choices their findings require. Groups 1 to 4 are the audit's, by when the check can be done; group 5 holds the communication checks added by steps 3 to 5 and item J, with the time of each check in its own column; group 6 holds the checks that the expansion lines of D.2 add (D-569). Items needing power wait for the D-451 conditions and a yes for each power-on.

**1. Before buying: read the maker data or choose the part.**

| Check | Why | Id |
|---|---|---|
| Read the ADuM4160 and ADuM5000 datasheets: isolation ratings, ADuM5000 input current at load, tolerance of back-drive | The isolator board is not the ADuM3160 the records name; no barrier rating is read for any 2107 | U-1, PA-14, PA-42 |
| Read the USB 2.0 passive segment and five-tier limits | Every full-size USB plan rests on about 5 m per segment | U-18, PA-16 |
| Choose the USB-to-serial adapters and read their chip and serial-number support | Fixed names need a serial number (D-545); J5 needs VCC connected, BOS-1 forbids it | U-19, P-7 |
| Choose a self-powered hub of 7 or more ports that does not back-feed VBUS | The owned hub has 4 ports; a bus-powered hub is not possible | U-17, PA-15, L-6 |
| Read the TMC2209 datasheet (register reset on VM loss, PDN_UART held high) | Bears on the machine safe state when the e-stop cuts motor power | U-10, PA-4, PA-50 |
| Read the TBD62083APG datasheet (pinout, input pull-down) | Lamps dark on a hung loop depend on the pull-downs | U-23, PQ-121 |
| Abracon crystal pull with 22 pF; whether the MCP2515 library blocks on a dead bus | CAN timing and node loop time | U-25 |
| Wurth RJ45 shield and pass-through rating; ISO1042 slew rate against the NMRA recommendation | CAN cable plant | U-26, U-27 |
| G2R-1-E inductive DC rating; 2N7000 drop at 106 mA | Frog relays and the keep-alive switch | U-31, PA-54 |
| Every plug-in supply: model, mark, class, floating output, leakage at 120 V | Floating supplies (D-327); GFCI leakage register (PA-41) | U-35, U-16 |
| E-stop contact blocks: low-level rating, DC rating, inrush | J6 runs at about 0.66 mA at 3.3 V (PA-30) | U-36 |
| Fridge model, refrigerant and cabinet tubing; relay box rating | PA-12, PA-37 | U-32 |
| Arduino Nano schematic (USB 5 V isolation) and ESP32-S3-Zero spare GPIO for an RS-485 enable | Open options (Nano node, station bus) | U-37, U-38 |
| Claims resting on repo derivations only (Mega switch-over, LD1117S50, BD20 terminal data, 6N137 limits, PN532 address and current, Cat5e current) | Replace derivations with maker data | U-41 |
| Rev H Gerbers against the PCB file; F1 land pattern | Before the boards are made | U-11 |
| The 20 AWG feeder cable's real rating from its datasheet | D-566 accepted 20 AWG with the rating UNVERIFIED | D-566 |
| Follow-up audit of the four unaudited links: DCC to decoders, hut 0 I2C, Grove 125 kHz reader, camera stream | Not checked by any area | U-39, PA-48 |

**2. On receipt, before fitting: inspect the part.**

| Check | Id |
|---|---|
| Adafruit 2107 SMT revision: chips, SW1, upstream connector | U-2 |
| SH-C30G: silkscreen pin order, terminator switch, listen-only support (`ip -details link show can0`); USB current needs a meter | U-4, PA-44 |
| CSB1: CH340C supply pin, board revision (RevB files read), J204 fitted or not, jack sleeve fit, R115 package | U-5, U-7, U-9 |
| CSB1 firmware version and Wi-Fi state (H3); radios confirmed off at commissioning (D-553) | U-8, PA-11 |
| KS0002 regulator, switch-over and USB chip; KS0006 headers for D14 to D19 and D50 to D53 | U-20, U-21 |
| PN532 clone boards against the Elechouse V3 (series resistors, shifter, switch); MISO level; polling current | U-22 |

**3. On the bench, after the D-451 conditions are met.**

| Check | Id |
|---|---|
| Whether a device unplugged behind an isolator shows as a disconnect | U-3, PA-49 |
| CSB1 behaviour on isolator power after a DC cut, with Wi-Fi on and off | U-6, PA-1 |
| Rev H VIN overshoot at hot-plug; Rev H 5 V draw | U-12, PA-31 |
| Power-off hold of the elevator, wall lift and fridge barrel with a full can; unloader residual force | U-13, U-14 |
| R1SX output at 2 to 4 mA load | U-24, PA-20 |
| BD20 sense hole, response to the loop-back pulse, hold time | U-28 |
| Servo stall current; reader current | U-29 |
| Pi: socket to controller mapping, behaviour above 1.6 A, cooler and SSD draw | U-15, PA-53 |

**4. On site or by an owner choice.**

| Check | Id |
|---|---|
| Track voltage, which sets the 6N137 and RailSync currents | U-30 |
| Rail height, hatch 1 haunch depth, coffer heights | U-33 |
| N17 breaker size; which receptacles are GFCI today | U-34 |
| HDMI route length to the chosen screen position | U-40 |

**5. Added by steps 3 to 5 and item J.**

| Check | Why | When | Id |
|---|---|---|---|
| Choose the D-506 cut-out relay: coil supply, DC contact rating at 6 to 10 A, coil-to-contact insulation, second and third poles on the bottom switch, welded-contact detection (force-guided relay with a monitored auxiliary contact, or read-back before GO) | Loading siding cut-out and the D.2.8 (b) cut-outs | Before buying | L-94, U-308, BC-306 |
| Choose the Pi's isolated USB-to-RS-485 adapter and read its datasheet | Station bus option (D.2.7 (c)) | Before buying | L-110 |
| Count the free CSB1 header pins without the 8874 shield against csb1-pins.svg and the EX-CSB1 pad nets (PAQ-2 gives about ten, PA-26 lists four usable for detectors) | D.2.1 (b), D.2.2 B, D.2.3, D.2.8 and D.2.12 draw on them | Desk, before buying | U-301 |
| EX-RAIL reading an I2C expander on the KITT CommandStation-EX 5.6.6 build, including the read rate for the stop beams | D.2.8 (a); D.2.3 with the shield | Bench | U-302 |
| BOS-1 Wi-Fi inactive in the flashed MicroPython build | Radios off on every layout board (D-553 (1)) | Commissioning (radio scan) | U-309 |
| ES2 relay with up to seven isolated contacts, or a second relay on the ES2 loop; J6 contacts at about 0.66 mA | Station e-stops (PA-30, BC-309) | Before buying | U-317 |
| Hub H1 port count with 7 Rev H boards (7 to 10 devices) and its supply | Rev H board count (BC-310) | Before buying | U-318 |
| TTL HSU reach at 115200 baud; station reader distance to the station turnout nodes | Readers on HSU (D.2.6); which readers need a reader node | Bench (scope at the longest lead) and a scale drawing | U-409 |
| Real-time clock module per node: module, address, current, setting method | Street lamps by node clock (D-555) | Before buying | U-418 |
| PCA9685 address and free pins on the D-408 node; light 5 wiring; LED current | Block lights (D.2.9 (a)) | Desk (item J pin map), before buying | U-423 |
| BD20 LOGIC input over about 6 m of lead with the 10 kohm pull-up and 0.47 uF, only if Q-190 is answered 6 | M-PD1 reads three BD20s (Q-190, D-568) | Bench | U-426 |
| Status contact blocks for the master and track power stops; contact current; low-level contacts; two free hut 0 inputs; hut 0 stays powered when the master is pressed | E-stop indication (D.2.10 (a) or (c)) | Before buying | HW-6 |
| SH-C30G USB serial number, terminator switching, terminal order and USB current | Fixed name for the gateway (D-545 (1); D.2.5) | On receipt; meter before connecting | Item J |
| MCP2515 bit timing and sample point at 125 kbit/s with the 8 MHz crystal against S-9.7.1.1 section 5.1 | CAN link spec (D.2.5); L-117 | Desk: compute and record | Item J, L-117 |
| Shield identity: photograph both sides of the owned "Mega Sensor Shield v1.3"; confirm the D14 to D19, D50 to D53 and ICSP headers, the V-pin source, jumper and terminal ratings | HSU readers (D.2.6) and the MCP2515 SPI pins | Now (part owned) | Item J (G1), U-21 |
| Integrated isolated CAN transceiver (for example TI ISOW1044): price, stock and footprint | JQ-16 (c), D.2.5 | Before buying | Item J |

**6. Added for expansion (D-569) in this revision.** These checks come from the expansion lines in D.2; they are not in the audit or the later steps.

| Check | Why | When | Id |
|---|---|---|---|
| How many I2C expanders the KITT CommandStation-EX build can read, and their addresses on the CSB1's IO21 and IO22 bus | Station inputs and detectors beyond the direct header pins (D.2.8, D.2.12) | Bench, with U-302 | U-302 (extended) |
| Which turnout Mega pins beyond A8 to A11 are free for two more node id straps | Node ids for growth (D.2.5) | Desk, against review/physical-audit/mega-node-pinmap.svg | J-6 (extended) |
| Two free I2C addresses on each node's bus, one for the PCA9685 and one for the real-time clock module | Block lights and street lamps on the same node (D.2.9) | Desk, before buying | U-418, U-423 (together) |
| A master relay with a spare DC contact for a fourth CSB1 | D-501 growth beyond three CSB1 (D.2.3, D.2.11 item 3) | Before buying | PA-1, C.3.1 |
| Enclosure space, heat and access for a fourth CSB1 and its floating supply | D-501 growth (D.2.7) | With the enclosure position (Q-170) | system-review.md:3236 |

#### D.3.6 What this means for the decisions still open

1. No communication option in D.2 is offered as workable unless its D-527 column says possible or names the change or the check. Where an option is physically excluded by another choice (route c and the 8874 shield, D.2.2 and D.2.3; CSB1 inputs for occupancy and station holds, D.2.1 and D.2.8), the conflict is stated in both places.
2. The command station's free header pins (about ten, UNVERIFIED, U-301; IO12 and IO5 are strap pins, IO36 and IO39 are input only) limit the communications design. Route c (2 pins), three district detectors (3; five at full build-out if every district keeps one, D.2.3), stop beams and station holds (6 to 8 on the oval, up to 10 at full size with the hatches, system-review.md:2815) and any BD20 inputs (D.2.1 (b)) compete for them; about 5 are left after route c and three detectors (P5-301), and the 8874 shield takes all of them. The answers to Q-163, Q-164, Q-183 and Q-193 should be read together.
3. Every barrier between a layout domain and the Pi, except the four ISO7742 chips, is a part whose rating is not read or not published (PA-42). The track reaches the Pi through 2107 #1 alone, because wheels join the two track domains. Reading those ratings is a check before purchase (U-1, PA-42).
4. **Expansion (D-569).** The CSB1 header pins do not grow with the layout. Inputs that grow with blocks and stations are taken more easily by CAN nodes (D.2.1 (a)), relay cut-outs (D.2.8 (b)) or an expander on an isolated input board (D.2.8 (a), U-302 UNVERIFIED) than by direct header pins. The CAN chain has length headroom at full build-out (about 64 to 71 m installed against 168 to 198 m allowed, P5-410) if it is extended only at its far end. The counts to size for growth are the node id straps (D.2.5) and the hub H1 ports (U-318). The station bus (D.2.7 (c)) is the option with room for more stations and BOS units.

   Growth ceilings set by audit verdicts (D.3.4 notes): (a) the 8874 shield uses every CSB1 header pin and leaves only I2C (PA-25; system-review.md:1566); (b) route c uses Serial2, the CSB1's only spare UART (L-29); (c) the full build-out uses all six outputs of three CSB1 boards, so D-501 growth needs a fourth CSB1 or a shield (system-review.md:3102); (d) the Pi has no USB port left (L-14), so every added USB device takes a hub port, and the five-tier limit is UNVERIFIED (U-18); (e) a turnout Mega has 19 of 68 pins and no UART free with every proposal (L-59, L-46, L-111); (f) a Rev H has 5 inputs and no bus header (P-32, L-68), with 3 to 4 of the 10 ordered boards spare (computed); (g) the master relay needs one DC contact per CSB1 (system-review.md:3264); (h) four binary node id straps give 16 ids (J-6, computed). The CAN length (about 10 to 13 more nodes, computed), RailSync (one output for every booster, system-review.md:3106) and the station bus length (system-review.md:3214) are not ceilings at the counts in view.

   Expansion-friendly choices this section adds (D-569), each subject to safety and D-527 first: a fourth CSB1 booster rather than PAQ-2 (b) at full size (D.2.3); node id field and straps sized for the length-limited node count, with ids for non-turnout nodes (D.2.5); the phase 1 CAN chain ended at T-S with a jack for the extension (D.2.4, P5-410); spare USB ports kept on H1 in the enclosure, not within reach of a Rev H (D.2.7, PA-7); the enclosure sized for a fourth CSB1, and the station bus parts checked before stations are added (D.2.7); the expander form of the isolated input board (D.2.8, U-302); accessory addresses and node I2C addresses reserved for added blocks (D.2.9). Items 1 to 3 above set no ceiling of their own: item 3's isolator ratings are read once per part type, and each added Pi link crosses its own barrier (D.1.1 rule 4): a 2107 USB isolator for a USB device such as a BOS unit (D-503), about $51.00 CAD each (repo figure, unverified, system-review.md:393), or the ISO7742 already on a Rev H board (D-333), which needs no added isolator.

