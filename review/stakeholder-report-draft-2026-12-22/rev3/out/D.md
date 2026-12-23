## D. Communications and physical possibility (D-527)

This is a paper review: nothing has been bought, built, wired, flashed or powered for it (D-215 as amended by D-451).

This section answers the following.

1. How does each part of KITT talk to each other part, and why is it arranged that way? (D.1)
2. Which communication choices are still open, which the owner has settled, and what the options are. (D.2)
3. Can the proposed hardware actually be connected as designed, considered as one whole system? (D.3, the owner's standing rule D-527)

Sources: the coordination branch system-review.md, Phase 5 step 2 "Communications" (system-review.md:471-1112), "Physical connections audit" (system-review.md:1277-1882), item J (system-review.md:1884 onward) and steps 3 to 5; the dashboard question cards; main at 01e24ed for the current code, with the D.1.8 lines re-read at 2c4fc6d (D-610). Card and PR states are as at D-612 (01:22 UTC 2026-12-23 (18:22 Vancouver 2026-12-22, UTC-7)); draft 3.1 adds D-613 to D-624 where they bear (D.1.1 item 2, D.1.8). Identifiers are listed under "How to read this report". Anything not verified is marked UNVERIFIED.

**Terms.** Every term is defined once, in the glossary at the end of this report. This section relies most on: CSB1; DCC; EX-RAIL; RailSync; District; Pi; USB isolator; CAN; Turnout node; Gateway; Listen-only; Latch, "lined"; Route c; BD20; Rev H, J5; BOS-1; Station bus; Port owner; Hut 0; EPICAC; Glacier Station; 8874 shield; PN532; SPI, I2C, UART; VBUS; Open collector; Physical possibility.

### D.1 Communications as designed

#### D.1.1 The rules that shape every link

The link design follows from these owner decisions.

1. **One authority for motion.** The command station CSB1 is the only device that moves trains or throws turnouts (D-001, D-228). No node and no Pi service commands a turnout on its own (D-228). A person may throw a turnout by hand from the Throttle at the Pi's own screen; that command goes through the CSB1 as DCC and the node applies its IR and route-in-use checks (D-548, P5-116).
2. **Commands out one way, feedback back another.** Commands leave the CSB1 as DCC on the rails (speeds, throws, signal aspects; D-228, D-320, D-412). The only proof that a command was acted on is the node's point contacts, reported on CAN (system-review.md:485). The CROR aspect logic is assigned to task T-cror-signals, a dedicated session that starts its work after the 01:30 UTC 2026-12-23 (18:30 Vancouver 2026-12-22, UTC-7) usage reset (D-611), with aspects sent as DCC signal packets from the CSB1 (D-320); lamp pins and drivers stay open while KQ-1 waits for this report (D-585). The work cites the CROR, version of January 28, 2025 (D-614); #263, #264 and #265 are open and in review (E.3 item 17).
3. **The Pi connects only through its USB ports** (D-267). Nothing is wired to the Pi's header pins. Ron's reading of D-267 is that no Pi-to-board link can be wireless; D-553 (1) turns the radios off on every layout board, with 13.56 MHz RFID sensing allowed.
4. **Every Pi link to a layout board crosses an isolation barrier.** USB isolators for the command station and the hut 0 Mega (D-327), for the CAN gateway (D-400 (3)) and for BOS-1 (D-503, D-520); the Rev H boards use their own ISO7742DWR on J5 (D-333).
5. **The CAN gateway only listens** and sends no heartbeat; the nodes do not depend on hearing it (D-400 (2)).
6. **No safety stop travels over a Pi link.** Every e-stop is hardwired and none runs through the Pi (D-509). Where the Pi takes part, its silence is what stops things: each machine stops by itself when the Pi falls silent (D-267, D-545 (2); D-540 for the passive hold when power is removed), and the CSB1 stops every loco and withdraws "lined" when the Pi stops refreshing it (D-441, D-400 (1)).
7. **Unknown counts as unsafe** (D-001). A link that is silent, stale or swapped counts as unknown; unknown blocks count as occupied.
8. **One owner per port, fixed names, identity first.** Every KITT USB device gets a fixed name and its identity is checked before the first write; J5 and BOS-1 adapters have a serial number (FTDI or CP2102N class); every machine and BOS-1 link has a written link spec before use (D-002, D-545).
9. **The Pi is not a server.** It joins the office network by Wi-Fi as a client only, with no SSH and a firewall that blocks every incoming connection (D-544); no screen-sharing server (D-553 (3)).

#### D.1.2 Diagram

Figure D1 (fig/D1-links-test-oval.svg) shows the links on the test oval with their medium, connector, logic level and isolation; the district presence detectors appear only as a note in the command station box, and D.1.3 gives their row. The physical audit's figures show the same system in more detail and are not redrawn here: review/physical-audit/data-links.svg (OUT OF DATE in part, see List of figures) (every data link with its connector) and review/physical-audit/isolation-domains.svg (every ground domain and the barrier between it and the Pi).

![Figure D1. Test oval communications as designed: every link with medium, connector, logic level and isolation](fig/D1-links-test-oval.svg)

*Figure D1. Test oval communications as designed: every link with medium, connector, logic level and isolation. File: fig/D1-links-test-oval.svg.*

#### D.1.3 Every link on the test oval

Who talks to whom, what each link is for, and what happens when it fails. "Today" means main (re-read at 2c4fc6d, D.1.8) and the parts in hand; nothing below is powered. The station bus, a full-size option, is listed after the table.

| Link | Ends: who talks to whom | What travels, and in which direction | Medium, connector, logic level | Isolation | If it fails | Today |
|---|---|---|---|---|---|---|
| Command station serial (L-2) | Pi and command station CSB1 | Pi to CSB1: allowlisted DCC-EX text commands (speed, power, status), and later the `</ LATCH id>` and Pi-alive refresh (D-249, D-441). CSB1 to Pi: replies, power state, turnout echoes | USB-A to USB-C at the CSB1 (CH340C), 115200 baud, CSB1 logic 3.3 V; lead with VBUS open required (L-2, PA-1) | Adafruit 2107 #1 (D-327); its chip ratings not read (PA-14, U-1) | End of file gives LinkDown; nothing reopens; a loco keeps its speed (accepted gap). The Pi-alive expiry that would stop it is not built (P5-103, P5-136) | Port by kernel name /dev/ttyUSB0, held by "whichever program has it open" (main CLAUDE.md:81); isolator not fitted |
| Booster serial (L-14, L-37) | None in operation | Flashing only | USB-C, from a PC through its own isolator | n/a | Opening its port resets the booster (P5-135) | No Pi link: not possible (no port left, and an unisolated lead joins the A1/A2 track to the Pi) |
| RailSync (L-25) | Command station output to booster J110 | The DCC waveform the booster amplifies; one-way | Twisted pair under 0.5 m; from B2's terminal as drawn (PQ-111 waits for this report, D-589) | TLP2361 optocoupler at the booster input, 3750 Vrms | Booster turns its outputs off after 100 ms unless a handler says otherwise; the DCC-EX documented script re-powers on RailSync return (P5-110). Decided (PQ-104 (b), D-589): the booster script holds its outputs off until a person presses the booster's own reset button, if a bench check shows it can; otherwise PQ-104 (a). A B2 short also drops A1 and A2 (P5-127) | Booster script not written; input resistor overdriven at 12 to 16 V (PA-24) |
| DCC on the rails | CSB1 outputs to every loco decoder | Speeds, functions, e-stop packets; one-way | Rails | Floats with each CSB1 supply (D-327) | A district with power and no DCC reaches no decoder with any stop (P5-109). Decided (PQ-117 (b), D-589): on a dead district EX-RAIL e-stops every loco and powers off that output, until it knows which loco is in which district | Not audited physically (L-100, UNVERIFIED) |
| DCC tap to each node (L-49) | District bus far end to each turnout node's 6N137, into Mega D3 | Accessory packets (throws) and signal aspects; one-way | 22 AWG twisted pair | 6N137 optocoupler, 5000 to 5300 Vrms | A dead district gives signals red and nothing lined (D-412); an edge count can read PWM or noise as live (P5-108); decided: live only on valid decoded packets (PQ-116 (a), D-589; D.2.12) | Tap parts on no order list (PA-21) |
| Turnout CAN chain (L-41 to L-44, L-114) | Four turnout nodes to the gateway | Point position, IR foul state (per-beam drive, PQ-108 (a), D-585), district live, node health, RFID tags and BD20 state (PQ-115 (a), D-587); nodes to Pi only | Cat5e, RJ45 to NMRA S-9.7.1.1 (pin 1 CAN_H, 2 CAN_L, 3 and 6 CAN_GND), 125 kbit/s proposed, 120 ohm at each end, about 5 to 7 m | ISO1042 at each node: 5000 Vrms for 1 minute, 1060 Vrms working (P-18, system-review.md:1349; step 2's map, system-review.md:522, quotes the working figure), with its R1SX supply in parallel (1 kVDC 1 s, PA-20); isolated island (D-397) | No message set, freshness rule or node id rule exists (P5-105, P5-106); on CAN loss the Pi unlatches at expiry (P5-117) | No node firmware; no CAN code on the Pi (main 2c4fc6d: no can0, AF_CAN, SocketCAN or gs_usb in services, deploy, kitt or firmware) |
| Gateway to Pi (L-3) | SH-C30G to the Pi, as network interface can0 | Every CAN frame, received only | USB-A to USB-B (1 m lead supplied) | 2107 #2 plus the gateway's own barrier, whose rating is not published (PA-44) | can0 disappears on USB loss; listen-only is not restored after a replug unless configured (P5-115) | Not bought; nothing sets listen-only |
| Hut 0 Mega (L-4) | Pi and hut 0 Mega 2560 | Mega to Pi: occupancy and tag lines every 1 s; Pi to Mega: lamp letters and '?' | USB-A to USB-B (16U2), 115200 | 2107 #3 (D-327) | Occupancy stale at 5 s and counted occupied; DTR reset after 3 s of silence (system-review.md:524) | Owned by mega_feed at /dev/ttyACM0 (main CLAUDE.md:82); isolator not fitted |
| BD20 outputs (L-50) | Each BD20 to the Mega that reads it | Block occupied or clear | Wire; open collector read with a pull-up | BD20 transformer, not rated | An open lead reads CLEAR; the D-378 loop-back test is not designed (L-51 UNVERIFIED) | Landing decided: the turnout Mega, reported on CAN (PQ-115 (a), D-587; as D-456); the merged O&M still shows hut 0. This report reads it as settling D-541 (6) in substance; Q-178 part 6 stays open until answered (D.2.1; E.1.2) |
| Rev H J5, four machines on at least five boards (L-10; the unloader needs a second board, L-68, BC-310) | Pi and the elevator, fridge, Glacier Station unloader (two or more boards) and wall lift boards | Pi to board: GO, STOP, RESET, STATUS, PING. Board to Pi: heartbeat every 1 s, state, and the unloader's train release and interlock data (D-425, D-481) | USB from hub H1 (7 to 10 devices with every Rev H board, U-318) to one USB-to-serial adapter per board, then an XH-4 lead to J5 (VISO, GND_ISO, TXO, RXI), 3.3 V TTL, 115200 | ISO7742DWR on each board, 5000 Vrms (D-333) | No Pi heartbeat in the protocol yet; RESET makes the cart home (P5-102). Each board must reach its own safe state on Pi silence (D-267, D-545 (2)) | No Pi service exists. J5 and the motor connector J3 are the same part (PA-6, Q-180 open); the only written J5 table is Rev G and would damage a Rev H isolator (PA-29) |
| BOS-1 (L-11) | Pi and the order station | Station to Pi: card taps (requests). Pi to station: OK, NO, DONE, CANCEL, TEST. Heartbeat both ways every 1 s | 2107 #4, then a 3.3 V USB-to-serial adapter, 3-wire TTL, 9600 8N1, adapter VCC not connected | 2107 #4 (D-503, D-520) | Station goes offline after 3.5 s; a late answer can put station and Pi out of step (P5-138); display and request only, no actuator | 2107 #4 not fitted; until it is, the perfboard link departs from D-267 (step 1 P5-45). Perfboard works on the bench; board v1 cannot be fitted or run behind the isolator (L-12, L-81, PA-33) |
| Keyboard and mouse (L-13) | Operator to Pi | Typed answers to the run's ON and GO prompts | USB HID on hub H1 | Pi domain | n/a | Wired keyboard advised; PQ-118 waits for this report (D-544 (4)). At full size the keyboard also confirms unloading (TAKEN, which releases the next leg, so the keyboard becomes a train-release trigger), placed within sight of the pickup (PQ-306 (a), D-574, against Ron's advice (c), a wired CONFIRM button); its USB run is UNVERIFIED (D-527) and waits on joe-braun-FLOW's site measurements (D-600) |
| Display (L-18) | Pi to the KITT LINK screen | Picture only | Micro-HDMI to HDMI | A 3-prong display cord earths the Pi through the HDMI shield (PA-56) | n/a | Screen position waits for this report (D-543) |
| Pi network (L-17) | Pi to the office network | Outgoing only: git fetch, NTP, Claude sessions | Wi-Fi client (D-544), Ethernet allowed | n/a | No layout input may arrive over a network (P5-132) | Interface decided: Wi-Fi client (D-544); coverage at the enclosure UNVERIFIED (L-17) |
| District presence detectors (L-33 to L-35) | One 6N137 detector per district (B2, A1, A2; D-440) to the command station CSB1 | District live or dead, for EX-RAIL; one-way | 6N137 output to a direct header pin (IO4, IO13, IO18 or IO26, without the 8874 shield, L-34) or to a 3.3 V I2C expander on Qwiic (with the shield, L-35) | 6N137 optocoupler | A polled expander cannot count edges and can keep a stale "live" (P5-108); see D.2.12 | Not designed and not on the BOM (P5-32); detector supply not possible as drawn (L-33: no 5 V at the CSB1); read path possible with a stated change (L-34, L-35); system-review.md:519 |
| Hut 0 I2C (L-97) | Hut 0 Mega to the PCA9685 temperature bar (0x43) and the planned EPICAC boards | Bar and lamp data, Mega to boards | I2C | None (one board group) | 3 ms timeout, outputs dark (OE), retry each second; no safety output after D-421 (P5-146) | UNVERIFIED: no area checked pins, pull-ups, supply or OE (L-97; system-review.md:527) |
| Grove 125 kHz reader (L-98) | Grove 125 kHz RFID reader to hut 0 Serial2 | Tag reads, reader to Mega | UART on hut 0 Serial2; VCC 4.75 to 5.25 V | None (hut 0 group) | Not analysed; listed by PA-48 as a link no audit area checked | UNVERIFIED: current and connector pitch not published (L-98; system-review.md:524) |
| Turnout Mega SPI (L-41, L-45) | Each turnout Mega to its MCP2515 (CS D53) and about 3 PN532 readers (CS D22 to D24), as drawn | CAN frames to and from the controller; tag reads from the readers | SPI on D50 to D52; 6-core shielded reader leads to the block ends | None between the readers and the MCP2515 | A reader or lead fault silences the node on CAN (P5-118) | As drawn not possible (level margin and clamp current, J-14); decided: readers move to Serial1 to Serial3 (HSU), leaving the MCP2515 alone on SPI (PQ-110 (a), D-585; D.2.6); system-review.md:528 |

**Full-size option, not a test oval link.** Station bus (L-82, L-113): the Pi and the order stations and machines at full size; requests and commands, with the Pi transmitting; RS-485 or a second CAN segment on Cat5e; an isolated adapter at the Pi (not chosen, L-110). Option only (D.2.7 (c)).

Links that are not designed at all: the wellness room hatch command path (Q-155, deferred by the owner to research task R-wall-hatch, D-502); a camera "from the beer train" named in a systemd unit, which implies a radio on a moving train (main deploy/systemd/system/kitt-camera.service:2; L-99 UNVERIFIED; against D-553). The track lift is no longer in the design (Q-168, D-524, 03:25 UTC 2026-12-22 (20:25 Vancouver 2026-12-21, UTC-7)).

#### D.1.4 Who talks to whom

- **Commands.** A person at KITT LINK or an EX-RAIL sequence asks the command station CSB1. The CSB1 sends DCC on its outputs. The booster repeats it from RailSync. Decoders and turnout nodes act on it. The Pi only sends allowlisted strings over its USB link; the allowlist is widened only through a PR the owner approves (D-255). A person may throw a turnout by hand from the Throttle at the Pi's own screen; the command goes through the CSB1 as DCC and the node applies its IR and route-in-use checks (D-548, P5-116).
- **Turnout feedback.** Each node reports its sensed position on CAN. The gateway passes every frame to the Pi without sending anything back. The Pi sets the CSB1 latch for a turnout only from a fresh report of that position (D-249, P5-104). EX-RAIL moves a train through the turnout only while that latch is set.
- **Occupancy.** BD20s report to whichever Mega reads them. Today that is hut 0 over USB, and no built path takes occupancy to EX-RAIL (P5-107). The owner chose the path (PQ-115 (a), D-587; D.2.1): BD20s on the turnout Megas, reported on CAN, with an expiring "block clear" latch per block set on the CSB1 by the Pi; with the Pi offline every block counts occupied and nothing runs. Under D-567 (JQ-5 (a)) a turnout block counts occupied while any turnout in it is not lined, its frog is dead or its node is silent; the rule goes into the Pi's occupancy.py and the EX-RAIL path (system-review.md:2054).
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

**Expansion (D-569).** No effect on the advice. Listen-only sets no node count limit: a node added at the far end needs, at the Pi, only its inventory row (id, tag and turnout must match, P5-106), and one gateway serves the full build-out (system-review.md:3281). The limit is the other direction: every Pi-to-node function added for growth travels as DCC (D.2.9 (a)) or is local to the node (street lamps by node clock, D-555), because D-400 (2) gives the Pi no path onto the chain.

#### D.1.6 No safety stop travels over a Pi link

| Stop or safe state | How it acts | Role of the Pi | Source | Status |
|---|---|---|---|---|
| Master e-stop | Drops track power (both CSB1 DC inputs) and station power, hardwired | None | D-509 | Not designed. A DC cut alone does not latch: the CSB1 runs on from USB, its driver resumes and the booster re-powers on RailSync (PA-1; Q-181 PAQ-1 waits for this report). Whether it also drops the 12 V node supplies waits for this report (Q-194 PQ-404, D-577): with the nodes powered, CAN reports continue after a stop; with the nodes off, every block reads unknown after every stop (system-review.md:3495-3504) |
| Station e-stops ES1 to ES7 | An NC contact in each Rev H J2 (motor power) and an isolated contact in J6 (the firmware stop input) | None; their state is shown on KITT LINK as an indication only (PQ-501 (a), D-574; D.2.10) | D-509, D-518, PA-30 | Not designed; needs one relay per station (PA-30) |
| Latching TRACK POWER STOP | Hardwired; release must not restore stored speeds | None | D-441 | Not designed (PA-1) |
| Machine safe state on Pi silence | Each board stops and latches by itself; passive safe state proven with power removed; unloader plates open, can lowered | Pi silence triggers it; no Pi command needed | D-267, D-511 (2), D-540, D-545 | Protocol has no Pi heartbeat yet (P5-102) |
| Pi-alive expiry on the CSB1 | EX-RAIL stops every loco when the Pi stops refreshing it | The refresh keeps trains running; its absence stops them | D-441 | Not built; needs one standing CSB1 writer (P5-103) |
| Lined latch expiry | EX-RAIL drops "lined" unless refreshed | As above | D-400 (1) | Not built |
| Node fail-safe | Dead district gives red and no "lined"; the keep-alive drops servo, lamps and frog on a hang | None | D-397, D-412 | The ordered 2N7000 cannot switch the servo or lamp rail (PA-3). Decided: the servo is powered only during a move, the Peco spring holding the blades otherwise (JQ-2 (a), D-579); the keep-alive-switched lamp rail with the TBD62083 inputs pulled down meets D-397 addition 2 once the datasheet confirms the pull-downs (PQ-121 (a), D-585). Switching parts and pins UNVERIFIED (D-527). Q-187 stays open for JQ-1 (12 V supply) and JQ-3 (brown-out) (D-579; E.1.3) |
| Station holds at the CSB1 | Stop beams and the unloader's not-home hold checked by EX-RAIL | Meant to work with the Pi offline | D-511 (4), D-517 | No physical path to the CSB1 yet (P5-301; D.2.8); PQ-305 waits for this report (D-583) |

Rule: the Pi may refuse a start, and may add a stop request (a stop moves nothing, D-495), but no stop depends on the Pi or on a Pi link working.

#### D.1.7 Loss of DCC against loss of CAN

From P5-117 (system-review.md:702-708):

| Case | What happens | What stops a train |
|---|---|---|
| DCC lost at a node, CAN working | No throws, stale aspects, signals red, "lined" lost; the node reports its district dead on CAN (D-412) | Nothing new moves through that turnout; locos already in a powered district with no DCC are reached only by removing power (P5-109) |
| CAN lost at a node, DCC working | The node keeps acting on DCC; its reports stop; the Pi unlatches at expiry and EX-RAIL withdraws the proceed | Needs a running Pi or the D-400 CSB1 expiry (not built) |
| Both lost, or CAN lost with the Pi down | No reports, no Pi | Only the D-441 Pi-alive expiry stops a moving train; the D-400 expiry withdraws "lined". Neither is built |

With the BD20s on the nodes (PQ-115 (a), D-587), a CAN loss is also an occupancy loss, and every affected block counts occupied. Under D-567 (JQ-5 (a)) a turnout block counts occupied whenever its node is silent, whichever board reads its BD20, so a CAN loss at a node makes that node's turnout blocks occupied under every D.2.1 option.

#### D.1.8 What exists on main today (2c4fc6d)

First checked at 01e24ed (PR #92 merged 20:46:39 UTC (13:46 Vancouver, UTC-7), D-570; #92 changes only Cirkitt files and their docs); the lines cited below were re-read at 2c4fc6d, the #247 merge of 01:14:07 UTC 2026-12-23 (18:14 Vancouver 2026-12-22, UTC-7) (D-610), with git show. Merged since 01e24ed (B.5): #245 (stale facts in the wiring and CSB1 data files) and #93 (LIVE panel, read only; approved at 0a186a8 after round 2 cleared N1, a SAFETY blocker (a stale track current shown green on the wires and track box), and N2, SAFETY (a frozen view), D-573; review/pr93-245-review-2026-12-22.md:35-63; handoff/ron.md:108-109) as 2fb7d2f and c5683a6 (D-575); #243 (S60) and #242 (S58) as 15ae192 and d8878c8 (D-591); #248 (C45) as 67f646f (D-595); #251 and #244 (S59) as e0513c0 and 7ee8490 (D-597); #250 (S61) as d1eee08 (D-603); #252 (C49) as c9b945f (D-604); #246 (C46) as c9923e6 (D-607); #247 (C52) as 2c4fc6d (D-610). None of them changes CLAUDE.md, deploy, kitt or firmware (git diff 01e24ed 2c4fc6d). Outside the Cirkitt files and the wiring and part data, #242 changes link_system.py (D-588), #242 and #250 change table_routing.py, #93 changes link_monitor_gui.py, and #252 changes link_monitor.py, link_monitor_gui.py and link_admin.py. #249 (C48) is being rebuilt as a new PR from main (D-607, D-612). Merged after 2c4fc6d and not re-read here (B.5.4): #257 as d8a6d86 (D-618), #266 as e226f8e (D-619), #260 as 64e52b0 (D-620), #255 (the C48 rebuild) as 7aec720 (D-621), #262 as 878ed8f (D-622), #258 (R-12) as bd22de0 (D-623) and #259 as 86dc1b7 (D-624). By the file lists, #257 also changes link_system.py (new regulator fields); the two checks of the last bullet below are at :373 and :420 at 86dc1b7, unchanged (read with git show). #258 changes deploy, the Mega feed service (services/pi_services/mega_feed.py) and its tests, the Mega firmware READMEs and five docs, docs/link-monitor.md among them; it does not change CLAUDE.md, whose port table (first bullet) still names /dev/ttyACM0. With #258, mega_feed takes the Mega's port from one /dev/serial/by-id setting with no ttyACM0 fallback, and the Mega's by-id name is UNVERIFIED until read on the new Pi (D-623).

- The port table lists two links: the CSB1 at /dev/ttyUSB0 and the hut 0 Mega at /dev/ttyACM0 (main CLAUDE.md:81-82).
- The udev rules file has only commented examples, so no fixed device names exist (main deploy/udev/99-kitt-devices.rules:8-17).
- No Pi code reads CAN (no can0, AF_CAN, SocketCAN or gs_usb under services, deploy, kitt or firmware).
- The Throttle refuses `</ LATCH>` and `</ UNLATCH>` (main services/pi_services/throttle_modes.py:278-279).
- The command station config sets ENABLE_WIFI false and leaves MAX_CURRENT commented out (main kitt/ex-csb1/myConfig.h:21, :28). It takes effect only once flashed, which D-553 (2) puts after the first power-on.
- Step 2 found that nothing on main could drive a train (live laps and drives refused in code, the Throttle window a dry run) at main 3aeddf1, apart from prog_reader's `<R>` read, which pulses the motor of a loco on the programming track (system-review.md:485). Not re-checked since: UNVERIFIED for the current head.
- The follow-up named in the #93 review record bears on rule 7 of D.1.1 (a stale link counts as unknown): main's link_system.py reads a negative age as OK (review/pr93-245-review-2026-12-22.md:53). At 2c4fc6d the two checks are at link_system.py:356 and :403 (they were :350 and :397 at 01e24ed; #242 added lines above them, not a fix).

### D.2 Open communication items

Each item gives the question, why it matters, the options (how each works, pros, cons, effect on the rest of the design), the D-527 physical status and the card status. Where the owner has answered, the item gives the decision. Where the item is still open, Ron's advice is stated once, in the item's E.1 entry, and the item names that entry; a reason or condition found only here is kept here. Where Ron's advice changed between reviews, both are given and the later one is marked current. Card states are as at D-612; answers given since draft 2 are worked into each item (D-550).

Each item also has an **Expansion (D-569)** line. D-569 (owner, about 20:43 UTC (13:43 Vancouver, UTC-7); Ron's reading of it is an "Owner to confirm" item in E) amends D-525: every proposal and piece of advice is checked for growth beyond the 14-turnout build-out of D-554 (more track, turnouts, districts, stations and BOS units, D-501 (2)). For communications the line reports, where they apply: bus length margin; node count and address headroom (CAN identifiers, node ids, I2C addresses, Mega serial ports); connector and port counts (CSB1 header pins, Pi and hub USB ports); and whether the link extends at its far end. Where growth changes the advice, the line says so and gives the expansion-friendly option with its cost where a cost is recorded (CAD); where it does not, the line says so in a phrase. Safety rules and D-527 still come first (D-569).

Reference figures used in these lines (full build-out of D-554, from Phase 5 step 4): 17 to 22 CAN nodes, of which 14 turnout nodes and 3 to 8 monitor and reader nodes (system-review.md:3065-3067); five power districts on three CSB1 boards (system-review.md:3059-3060); about 20 BD20s and 10 to 40 readers (system-review.md:3042); the CAN chain about 64 to 71 m installed against 168 to 198 m allowed, the allowance being 300 m less 6 m per node (system-review.md:3206). At the full build-out's average spacing of about 3.2 to 3.8 m of chain per node, that leaves room for about 10 to 13 more nodes on the one segment (computed: (168 - 71) / (6 + 3.2) and (198 - 64) / (6 + 3.8); an estimate, since the spacing of added track is not known). The full-size lengths rest on the preliminary floor plan (D-519) and the layout study; they wait on joe-braun-FLOW's site measurements (D-600). Costs recorded: a turnout node about $237.64 CAD, a monitor or reader node about $94.66 CAD (system-review.md:3267-3268), a CSB1 about $164.00 to $173.11 CAD (system-review.md:3548), a USB isolator about $51.00 CAD (repo figure, unverified, system-review.md:393).

| Item | Card and part | Severity | Card status (D-612) | Decision, or the E.1 entry with Ron's advice | D-527 status of the decided or advised option |
|---|---|---|---|---|---|
| D.2.1 How block occupancy reaches EX-RAIL | Q-163 PQ-115; D-541 (6) | SAFETY | Answered (D-587) | (a) BD20s on the turnout Megas, expiring "block clear" latch, as Ron advised | Possible with a stated change |
| D.2.2 Where "lined" comes from (route c) | Q-163 PQ-103 | SAFETY | Answered (D-587) | A: no route c; the Pi sets "lined" with the D-400 expiry; runs through turnouts supervised, as Ron advised | A possible; B possible only without the 8874 |
| D.2.3 RailSync source and CSB1 spare pins | Q-164 PQ-111; Q-183 PAQ-2 | MAJOR | Wait for this report (D-589, D-539) | E.1.1, Q-164 (PQ-111) = Q-183 (PAQ-2); full-size addition under D-569 in D.2.3 | Possible with a stated change |
| D.2.4 CAN cable pinout | Q-189 JQ-14 | MAJOR | Wait for this report (D-584) | E.1.3, Q-189 | Possible with a stated change |
| D.2.5 CAN link spec | Q-189 JQ-15 (and JQ-16) | MAJOR | Wait for this report (D-584) | E.1.3, Q-189; node id straps settled at six (64 ids) in D.2.5 | Possible with a stated change; the six strap pins UNVERIFIED against the node pin budget |
| D.2.6 Where turnout readers connect | Q-165 PQ-110; Q-183 PAQ-3; Q-167 PQ-112 | MAJOR | PQ-110 answered (D-585); Q-183 and PQ-112 wait for this report (D-539, D-547) | Oval: (a) HSU on Serial1 to Serial3, as Ron advised. Full size: E.1.3, Q-167 (PQ-112) | Possible with a stated change; Serial1 to Serial3 pins UNVERIFIED on the pin map |
| D.2.7 Full-size machine links and USB reach | Q-184 PAQ-6; PQ-114 (Q-044) | MAJOR | Q-184 waits for this report; PQ-114 deferred to after Phase 5 | E.1.4, Q-184 | Possible with a stated change; runs wait on joe-braun-FLOW's site measurements (D-600) |
| D.2.8 How station holds reach the CSB1 | Q-193 PQ-305 | SAFETY | Wait for this report (D-583) | E.1.4, Q-193 (PQ-305); expander form for growth in D.2.8 | (a) UNVERIFIED parts; expander read UNVERIFIED (U-302); as drawn not possible (BC-301) |
| D.2.9 Block light data at full size | Q-195 PQ-408 | MAJOR | Wait for this report (D-582) | E.1.2, Q-195 (PQ-408) | Possible with a stated change (EX-RAIL and node firmware); PCA9685 and its pins on the node UNVERIFIED (U-423) |
| D.2.10 E-stop indication on KITT LINK | Q-197 PQ-501 | MAJOR | Answered (D-574) | (a) station states over J5, status contacts on the master and track power stops, as Ron advised | Parts UNVERIFIED (HW-6) |
| D.2.12 What "district live" means | Q-164 PQ-116 | SAFETY | Answered (D-589) | (a) live only on valid decoded DCC packets, as Ron advised | Nodes: possible with a stated change; CSB1 side UNVERIFIED |

#### D.2.1 How block occupancy reaches EX-RAIL (Q-163 PQ-115, SAFETY)

**Question.** How does block occupancy reach EX-RAIL, and where do the test oval BD20 outputs land?

**Why it matters.** Route sequences on the CSB1 check that the blocks ahead are clear, and main CLAUDE.md:19 requires EX-RAIL to stay safe with the Pi offline. No designed path takes occupancy to EX-RAIL; today it reaches only the Pi, through hut 0, and only as a best-effort tap to KITT LINK (P5-107, system-review.md:632-646). The landing point differs between records: the merged O&M wires the BD20s to hut 0; D-456 puts each BD20 in the turnout box nearest its feeder. The owner also deferred "which board reads each BD20" to this report (D-541 (6)).

| Option | How it works | Pros | Cons | Effect on the rest of the design | D-527 |
|---|---|---|---|---|---|
| (a) BD20s on the turnout Megas, expiring latch | Each BD20 lands on the Mega in its own box (D32, D33) on a short lead and is reported on CAN in the turnout's state frame. The Pi sets a positive, expiring "block clear" latch per block on the CSB1 under the P5-104 rules | Pi offline: every block counts occupied and nothing runs (fails safe, D-001); no new CSB1 inputs; short BD20 leads | Occupancy then depends on the Pi and the CAN chain; EX-RAIL has no occupancy with the Pi offline, only "occupied". Against the J-5 action that no occupancy input depend on a turnout node's power (system-review.md:2060); under D-567 (JQ-5 (a)) a node power loss reads its blocks occupied, so the failure is toward stopping | Needs the CSB1 broker (P5-103) and latch writer rules (P5-104); a CAN loss is an occupancy loss (P5-117); occupancy depends on node power (D-541 (6), J-5). At full size, blocks with no turnout need a block or monitor node on CAN (P5-130; step 4 monitor nodes M-PD1 and M-PD2, system-review.md:3182-3183) | Possible with a stated change: external 10 kohm and 0.47 uF per BD20 (L-50); loop-back UNVERIFIED (L-51) |
| (b) Also wired to CSB1 inputs | As (a), and each BD20 output EX-RAIL needs is also wired to a CSB1 input through an optocoupler powered from the CSB1 side | EX-RAIL keeps occupancy with the Pi offline | Needs CSB1 inputs: about 5 free header pins without the 8874 shield, none with it (P5-301, PA-25); 3.3 V pins, not 5 V tolerant; leads across the table | Competes for the same pins as route c, district detectors and station holds (D.2.2, D.2.3, D.2.8); an isolated input board (PQ-305 (a)) could take them | Not possible as drawn; possible only with an isolated input board or expander (P5-301, BC-301) |
| (c) BD20s on hut 0, no EX-RAIL path | As the merged O&M (#147) | Already documented | EX-RAIL has no occupancy with the Pi offline; long BD20 leads from the turnout boxes to hut 0 beside the feeders; an open lead reads CLEAR | mega_feed needs a defined consumer interface, separate from the tap (P5-107) | Possible with a stated change (L-4, L-50); hut 0 budget not summed (PA-43) |

**Decision.** (a), as Ron advised (D-587, 23:06 UTC (16:06 Vancouver, UTC-7)): BD20 detectors on the turnout Megas, reported on CAN, with an expiring "block clear" latch per block set by the Pi; with the Pi offline every block counts occupied and nothing runs. No CSB1 inputs are used. Ron's reason (system-review.md:990): (a) fails to "occupied" with the Pi offline and needs no new CSB1 inputs; (c) leaves EX-RAIL blind. Still to build: the CSB1 broker (P5-103), the latch writer rules (P5-104), and per BD20 the external 10 kohm and 0.47 uF (L-50); the loop-back stays UNVERIFIED (L-51).

**D-567 and the J-5 action.** Item J asks that D-541 (6) be settled so that no occupancy input depends on a turnout node's power (J-5, system-review.md:2060), and (a) puts every BD20 on a turnout node. D-567 (JQ-5 (a), 20:17 UTC (13:17 Vancouver, UTC-7)) makes a turnout block count occupied while any turnout in it is not lined, its frog is dead or its node is silent, until the turnout is proven again and the BD20 reads clear (system-review.md:2054). Ron's reading: a node power loss under (a) therefore gives "occupied", the direction D-001 requires, so the J-5 action is met in its effect. This report's reading: D-587's (a), which places every test oval BD20 on a turnout Mega, settles D-541 (6) ("which board reads each BD20") in substance; Q-178 part 6 stays open until the owner answers it (E.1.2).

**Expansion (D-569).** Growth adds weight to the decided (a), which grows by node: each block's BD20 is read by the nearest node on CAN (system-review.md:636), blocks with no turnout node by monitor or reader nodes on the same chain (M-PD1, M-PD2), from 10 BD20s in phase 1 to about 20 at full build-out (system-review.md:3042). Checks for (a): length, 6 m of allowance per added node (P5-410), about 10 to 13 nodes of headroom (D.2 reference figures, computed); node ids, monitor nodes need ids outside the turnout range, because P5-106 sets node id equal to turnout id (D.2.5); pins, D32 and D33 are already in the audit's count (system-review.md:1565; D.2.5), so no new pin; far end, monitor nodes join there like any node (P5-410); cost, a monitor node about $94.66 CAD (system-review.md:3268) and 12 V load on its zone supply (PQ-406, C.3.3). Option (b) does not grow: each BD20 EX-RAIL reads takes a CSB1 input from the pool of about ten header pins shared with route c, the detectors and the station holds (U-301 UNVERIFIED), unless an isolated input board with an expander is added (U-302 UNVERIFIED). Option (c) has no full-size form: mega_feed's occupancy lines need a CAN replacement (system-review.md:636).

**Status.** Q-163 fully answered (D-587): PQ-115 (a). D-541 (6) settled in substance by it (this report's reading, above; Q-178 part 6 stays open, E.1.2).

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

**Decision.** A, as Ron advised (D-587, 23:06 UTC (16:06 Vancouver, UTC-7)): no route c; the Pi sets "lined" (D-249 first build) with the D-400 expiry, and runs through turnouts stay supervised until a Pi-independent source exists (PQ-103 (a), system-review.md:899). Route c (B) may be studied again once the CSB1 schematic of the board in hand and the RailSync choice (Q-183, D.2.3) settle whether GPIO 16/17 are free; taking RailSync from B2's terminal (PAQ-2 (b)) keeps B physically possible. C stays not advised (L-31). Ron's advice on the card was A (questions.md:54). Not built: the Pi's latch writer and the D-400 expiry (D.1.6). Who supervises: D-580 makes it one person for any test run (Ron's reading, to confirm with the owner), within reach of a hardwired e-stop for the whole run (D-509); whether it also covers supervised delivery runs that are not tests is open.

**Expansion (D-569).** No effect on the decision. A uses no CSB1 header pins and no hardware per added turnout; each added turnout needs one more latch from the Pi's writer (D-249), a software cost only. B adds one listen-only device to the CAN chain, counted as a node against the length allowance (L-32; system-review.md:3206), uses the CSB1's only spare UART (Serial2, IO16 and IO17), so no second serial device can be added to the command station, and two of its about ten free header pins (U-301 UNVERIFIED), and rules out the 8874 shield (D.2.3); it also needs every turnout's latch index, so each added turnout changes its firmware or tables (Ron's inference from `<L index>`; UNVERIFIED).

**Status.** Q-163 fully answered (D-587): PQ-103 (A). The card had come back with the route c desk check at 03:44 UTC 2026-12-22 (20:44 Vancouver 2026-12-21, UTC-7).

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

**Ron's advice.** Stated in E.1.1, Q-164 (PQ-111) = Q-183 (PAQ-2): PAQ-2 (b) for the test oval, the physical audit's advice and the current one (PA-40; system-review.md:1819); step 2's earlier advice was PQ-111 (a) with conditions, otherwise (c) (system-review.md:959). Since D-587 chose no route c for now, (b) keeps route c (B) possible for a later study (D.2.2). At full size, step 4 proposes the command station's output A as a RailSync feed only, with no track, and output B for the reversing section (review/phase5-steps-3-5/step4-districts-and-buses.svg; P5-401; Q-194 PQ-401 waits for this report, D-577).

**Expansion (D-569).** The 8874 shield uses every CSB1 header pin and leaves only I2C for later inputs (PA-25; system-review.md:1566); PAQ-2 (b) leaves about 5 pins after route c and three detectors (P5-301; U-301 UNVERIFIED). At full size output A is a RailSync feed only and B the reversing section (P5-401), so added districts come from boosters (Q-195 PQ-402 (a), which waits for this report: one CSB1 booster per two districts), and D-440 needs one more CSB1-side detector input per added district. Checks: outputs, two per CSB1 (P-10); phase 1 uses all four of two boards and the full build-out all six of three, so D-501 growth needs a fourth CSB1 or an 8874 shield (system-review.md:3102); under PQ-407 (b) (D-582) the oval's boards move to phase 1 after its tests pass and no new CSB1 boards are bought for phase 1, so fewer boards are spare for growth (C.3.4); RailSync, one output feeds every booster's J110 in parallel at about 4.8 mA each through the PA-24 resistor, so it does not limit the booster count (system-review.md:3106); header pins, five full-size detectors and route c take 7 of the about ten (computed; U-301 UNVERIFIED), leaving about 3 before any station input (D.2.8). Route c is not built under D-587; its two pins stay counted while B may be studied again (this report's reading). Expansion supports PAQ-2 (b) on the test oval; at full size the booster scheme (PQ-402) and the detector inputs set the command station pin plan.

Where expansion adds to the advice (full size). Step 4 keeps a dedicated RailSync output (P5-401). PAQ-2 (b) at full size would free one booster output by feeding PD-1 and RailSync from output A, but a PD-1 short would then drop every booster district after 100 ms (system-review.md:3106; PA-23, P5-127). Safety comes first (D-569): the expansion route at full size is an added CSB1 booster per two added districts (PQ-402 (a), C.3.4), about $164.00 to $173.11 CAD per board (system-review.md:3548; about $190 CAD at the D-384 store price), plus a floating supply (not chosen or priced), a master relay contact (C.3.1; system-review.md:3264) and the PA-24 resistor. The 8874 shield is not the route, because it uses every header pin (PA-25).

**Status.** PQ-111 waits for this report (D-589, 23:12 UTC (16:12 Vancouver, UTC-7); D-533); the rest of Q-164 is answered (D.2.11, D.2.12). Q-183 waits for this report (D-539).

#### D.2.4 CAN cable pinout (Q-189 JQ-14, MAJOR)

**Question.** Which pinout do the CAN leads use?

**Why it matters.** The pinout is written three ways (J-20, PA-52, P5-129). The turnout wiring diagram follows NMRA S-9.7.1.1 (pin 1 CAN_H, 2 CAN_L, 3 and 6 CAN_GND). Main's O&M page puts CAN on the blue pair (pins 4 and 5) and ground on the brown pair (7 and 8). Nodes wired to different rules do not communicate, and main's rule puts CAN on the pins D-412 keeps open.

| Option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) S-9.7.1.1 | Pins 1 and 2 CAN_H and CAN_L, 3 and 6 CAN_GND; pins 4, 5, 7, 8 passed between jacks and connected to nothing at the node; main's colour rule corrected by PR | Matches the standard and D-412 | A jack or breakout that fits perfboard needed (the Wurth part has a 1.27 mm footprint) | One PR to main docs/om/full-layout.md; every lead labelled "CAN, NOT ETHERNET"; 60 ohm check at commissioning | Possible with a stated change (L-44, J-20) |
| (b) Main's colour rule | Blue pair CAN, brown pair ground, screw terminals | Already on main | Conflicts with D-412 and S-9.7.1.1 section 6 | D-412 would need amending | Possible only with an amendment to D-412 |

**Ron's advice.** (a), stated in E.1.3, Q-189. A condition found only here: any RS-485 station bus must use a pin-numbered pinout on a connector that cannot mate with the CAN chain (PA-46).

**Expansion (D-569).** No effect; the advice stands, with the phase 1 jack below. One pin rule for every lead, pins 4, 5, 7 and 8 passed between jacks (D-412). The chain is extended only at its far end, the far terminator moved to the new last node at each stage (P5-410; system-review.md:3207); length headroom is in the D.2 reference figures; two RJ45 per node (system-review.md:3279), so neighbours need no change. P5-410's end of the phase 1 chain at T-S, with a jack for the extension and a 60 ohm check after each stage (system-review.md:3380), is the expansion-friendly form of (a) and is adopted here (no cost recorded). P5-410's lengths are from enclosure position E1; E2 or E3 changes them (system-review.md:3202). Full-size cable runs wait on joe-braun-FLOW's site measurements (D-600).

**Status.** JQ-14 waits for this report (D-584, 22:41 UTC (15:41 Vancouver, UTC-7); D-533). The rest of Q-189 is answered or waits as follows: JQ-11 (a), JQ-12 (b), JQ-13 (a) (D.2.6); JQ-15 and JQ-16 wait (D.2.5).

#### D.2.5 The CAN turnout link spec (Q-189 JQ-15, MAJOR)

**Question.** D-545 requires every machine and BOS-1 link to have a written link spec with an identity check and a heartbeat each way. How is that applied to the CAN turnout link, where the Pi may not transmit?

**Why it matters.** No CAN message set, frame format, freshness rule or node id rule exists (P5-105, P5-106, J-6). Two nodes on one id, or a box fitted at the wrong turnout, let one turnout's "lined" stand for another's. A repeated frame can look fresh.

| Option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) Written spec, heartbeat node to Pi only | Node id written to EEPROM at commissioning and checked against node id straps at every boot (six straps: A8 to A11 and two more free pins; see below) (mismatch: FAULT, no keep-alive); every frame states the id, the D-444 tag, the firmware build and the DCC address obeyed; sequence and boot counters and a maximum age; Pi to node direction covered by DCC presence (D-412) and the CSB1 expiries (D-400 (1), D-441); listen-only enforced and checked on the Pi; fixed name for the gateway | Meets D-545's intent with no Pi transmit path onto CAN | Reads D-545's "each way" as met by other paths | Firmware and Pi service work; spec goes to main as a docs PR before any node firmware (P5-105); relies on the meaning of "district live" (D.2.12) | Possible with a stated change (J-6); gateway USB serial number UNVERIFIED (item J); otherwise key its fixed name on a labelled port (D-545 (1)) |
| (b) Gateway heartbeat | A fixed, rate-limited heartbeat frame from the gateway | Literal "each way" | Reverses D-400 (2); the gateway is no longer listen-only | A Pi transmit path onto the safety bus | Possible physically; conflicts with D-400 |

Minimum content of the spec (P5-105, P5-123, P5-140): 125 kbit/s and 11-bit identifiers; identifier = message class, then node id; full-state frames only; a fixed report period plus an immediate frame on change; RFID tags repeated as "last tag, age"; a diagnostic frame; any gateway overflow or error frame drops every latch; a per-node transmit rate limit; timings set from the stopping distance, with freshness on the Pi's monotonic clock.

Related, same card: **JQ-16, the isolated CAN supply.** The R1SX-0505 is unregulated and specified only from 10 % load, so at the ISO1042's idle load it can exceed the transceiver's 5.5 V recommended maximum (PA-20, J-21). Options in the table below. Ron's advice (E.1.3, Q-189): (a) for the oval with VCC2 measured before the ISO1042 is fitted; price (c) for full size.

| JQ-16 option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) R1SX-0505 with preload or regulator | 250 ohm 0.25 W preload or a small regulator on VCC2; the 1 kVDC barrier recorded | Parts already ordered | About 20 mA wasted per node | The node logic budget includes it | Possible with a stated change; voltage at 2 % load UNVERIFIED (J-21, L-43) |
| (b) R1SX-0505/H | The 3 kVDC version, with the same preload | Higher barrier | Different part | Order change | Not audited separately |
| (c) Integrated isolated transceiver | For example TI ISOW1044 in place of the ISO1042 and R1SX | One part fewer per node | SMD on an adapter; not checked | BOM change | UNVERIFIED (price, stock, footprint) |

Source of the table: system-review.md:2527-2531 (JQ-16).

**Expansion (D-569), JQ-16.** No effect; the advice stands. Each option is per node, with no node count ceiling. Under (a) the 20 mA preload is about 0.1 W per node from its 5 V supply (R1SX input, P-19), about 1.7 to 2.2 W for 17 to 22 nodes before buck losses (computed; zone sizing in PQ-406, C.3.3); under (c) each node has one part fewer.

**Ron's advice.** JQ-15 (a), stated in E.1.3, Q-189. The Pi-to-node direction rests on DCC presence (D-412), so the meaning of "district live" is part of this spec's safety case; the owner settled it as valid decoded DCC packets (Q-164 PQ-116 (a), D-589; D.2.12), and the spec relies on that rule.

**Node id straps: settled at six.** J-6 draws four straps on A8 to A11 and does not state the encoding. Read as a binary id, four straps give 16 ids, fewer than the 17 to 22 nodes at full build-out (P5-410; computed). The spec under (a) therefore reserves **six straps, read as a binary node id: 64 ids** (computed: 2 to the 6th), with a node id field of the same 6 bits. This covers the 17 to 22 nodes now plus growth (D-569). A.5.7 and E.1.3 use the same six straps and point here. How the count was set:

1. Node count. The chain's length allowance stops growth at about 38 nodes if no cable were added (computed: (300 - 71) / 6), and at about 30 to 32 nodes at the build-out's average spacing (17 plus about 13, or 22 plus about 10, D.2 reference figures, computed). Six straps (64 ids) cover that length-limited count with ids to spare; five (32 ids) may not (computed).
2. Pins. Six Mega pins per node: A8 to A11 and two more. Item J's pin table counts 49 of 68 pins with the audit proposals (A8 to A11 included), 50 with the servo power gate on D6 that item J proposes for JQ-2 (a), the option D-579 chose, and 53 with three optional reader resets, leaving 15 free (system-review.md:1957, :1963-1966). The two added straps make 52, or 55 with the resets, leaving 16 or 13 (computed). The six strap pins, and the whole budget after D-579 (the servo switch part and its pin) and D-585 (three emitter enables on D25 to D27 for PQ-108 (a); Serial1 to Serial3 on D14 to D19 for PQ-110 (a)), stay UNVERIFIED against each node's pin budget (D-527) until the node pin map is drawn; review/physical-audit/mega-node-pinmap.svg is OUT OF DATE in part (see List of figures).
3. Node ids. P5-106 sets the node id equal to the turnout id, but the full build-out also has 3 to 8 monitor and reader nodes with no turnout (system-review.md:3066). The spec gives those nodes their own range within the 64 ids.
4. CAN identifiers. 11-bit identifiers give 2048 values (computed: 2 to the 11th). The identifier is message class, then node id (P5-105 (b)). A 6-bit node id field leaves 5 bits for 32 message classes (computed); the split is not yet written, and the spec under (a) fixes it.
5. Gateway. One SH-C30G serves the full build-out (system-review.md:3281); its fixed name keys on its USB serial number if it has one (UNVERIFIED, item J).

Cost: two more Mega pins per node and the strap parts (not priced). Expansion (D-569) does not change the choice of (a); it adds these requirements to the spec.

**Status.** JQ-15 and JQ-16 wait for this report (D-584, 22:41 UTC (15:41 Vancouver, UTC-7); D-533).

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
| (a) Reader nodes on CAN | One node per reader group with the turnout node's design (Mega, isolated CAN, HSU readers) | One board type, one firmware base, one spare pool | More CAN nodes and 12 V load (PA-40) | Node count into the full-size plan | Possible with a stated change (J-16); HSU reach about 1 m decides which readers need a node (P5-411) |
| (b) Readers on the nearest turnout node over long SPI | SPI line drivers | None recorded (PQ-112) | Long SPI leads beside the track feeders (system-review.md:965); not the short lead D-409 condition 5 requires (L-122) | None beyond the cons | Not possible (L-122) |
| JQ-10 (b): reader nodes on a Nano R4 | As (a) on a cheaper board, about $33 CAD less per node, after the J-32 prototype (system-review.md:2476) | Lower cost | Second firmware and spare pool; unproven libraries | Depends on the JQ-17 (b) bench results (the Mega or Nano evaluation for D-539 is in the system overview) | UNVERIFIED (J-32 prototype) |
| (c) Readers only at turnouts | No reader nodes | No reader nodes | Blocks without turnouts get no identity or direction | Tracking gaps | Possible; tracking gaps |

Pros and cons of the full-size options: JQ-10 (system-review.md:2475-2477) and PQ-112 (system-review.md:961-965).

**Decision, oval.** (a), as Ron advised (Q-165 PQ-110, D-585, 22:46 UTC (15:46 Vancouver, UTC-7)): PN532 readers on the Mega's Serial1 to Serial3 (HSU), off the MCP2515's SPI bus. The card first advised (c) if a bench check held the loop budget, else (a) (system-review.md:951); the physical audit and item J, which read the reader board's interfaces, advised (a) (PAQ-3 (a), JQ-9 (a)). Ron's notes (D-527): (a) uses all three spare hardware serial ports, so a node has at most three readers and no other serial device; the Serial1 to Serial3 pins (D14 to D19) must be free of the node's other uses on the pin map, UNVERIFIED until review/physical-audit/mega-node-pinmap.svg (OUT OF DATE in part, see List of figures) is redrawn (pin budget in D.2.5). Q-183 PAQ-3 and JQ-9 ask the same oval question; this report reads PQ-110 (a) as settling them in substance (not confirmed by the owner), while the Q-183 card waits for this report for its other parts (D-539).

**Reader rules decided (Q-189, D-584, 22:41 UTC (15:41 Vancouver, UTC-7)).**

1. JQ-11 (a), as Ron advised: widen the D-547 RFID bench lot with one pack of anti-metal tags and tests at real car height, with and without the car weight, and on a die-cast loco. The added pack's price is shown to the owner before any order (D-246, D-547).
2. JQ-12 (b), against Ron's advice (a) (direction from the straight-block pairs only): a longer pairing window for direction on the curve blocks (a code and configuration change by PR, occupancy.toml). Ron's notes: a longer window can pair reads from two different cars or a stopped and restarted train, so the window length and a rule for ambiguous pairs are set from the bench lot's measurements, and a curve-block direction never overrides the straight-block pairs.
3. JQ-13 (a), as Ron advised: keep D-409 (1); reader fields alternate until the bench lot measures interference.

**Ron's advice, full size.** Reader nodes on CAN (PQ-112 (a), JQ-10 (a)), stated in E.1.3, Q-167 (PQ-112) = JQ-10. A classic Nano cannot take the readers within D-409 (PA-45); the Mega or Nano question (D-539) is covered in the system overview.

**Expansion (D-569).** No effect on the oval decision or the full-size advice; growth supports reader nodes on CAN. HSU caps each Mega at three readers, so more readers mean more nodes; at full size 10 to 40 readers, depending on JQ-10 and the D-409 pattern (system-review.md:3042), and HSU reach of about 1 m (U-409) decides which need a node. Checks: UARTs, the KS0002 has four with Serial0 on the USB chip (P-15), so HSU leaves no spare UART and no RS-485 (L-111); pins, D.2.5; node count, reader nodes are among the 3 to 8 non-turnout nodes (system-review.md:3066) with their own ids (D.2.5); far end, each joins there, 6 m of allowance each (P5-410), about $94.66 CAD per Mega reader node (system-review.md:3268). Oval option (d) is that pattern on the oval, at four more nodes. The Mega keeps pins free (D.2.5); the Nano R4 uses 21 of 21 (system-review.md:2537) and the classic Nano node has no free UART or pin (L-112); the board choice is D-539's. JQ-11 to JQ-13 apply to each reader and set no ceiling.

**Status.** Q-165 answered in part (D-585): PQ-108 (a), PQ-110 (a), PQ-121 (a); KQ-1 (lamp driver) waits for this report (D-533; D.3.3). Q-189 JQ-11 to JQ-13 answered (D-584). Q-183 waits for this report (D-539). PQ-112 waits for this report (D-547).

#### D.2.7 Full-size machine links and the USB reach (Q-184 PAQ-6, with PQ-114, MAJOR)

**Question.** How do the full-size machines (elevator, fridge, Glacier Station, wall lift, hatches) and order stations link to the Pi?

**Why it matters.** From a control enclosure in the print area (position E1), the stations are 7.7 to 10.9 m away by route: loading 9.4 m, unloading 10.9 m, hatch 1 8.6 m, hatch 2 7.7 m (PA-16). These routes, and the positions E1 to E3 below, rest on the preliminary floor plan (D-519) and the layout study; they wait on joe-braun-FLOW's site measurements (D-600). One passive full-speed USB segment reaches about 5 m (U-18, the USB 2.0 specification not read), and each isolator counts as a hub tier toward the five-tier limit. A TTL serial lead of 8 to 11 m is outside any standard (L-20). The owner also requires room for more trains, lifts and order stations (D-501 (2)) and asks whether BOS-1 can link by CAN or a Cat cable (D-501 (3)).

| Option | How it works | Pros | Cons | Effect on the rest of the design | D-527 |
|---|---|---|---|---|---|
| (a) Enclosure in the print area, station hub H2 | J5 adapters and the BOS-1 isolator sit at the stations on a self-powered hub H2, fed from H1 through an active USB repeater; short J5 leads | Keeps the D-333 and D-503 links as decided | H2 brings the Pi's ground domain into the stations beside 24 V and DCC wiring; one hub loss stops every machine (P5-152); a spare hub port within reach of a Rev H invites the USB-C lead that bypasses its isolator (PA-7); hatches are not within 5 m of H2 | A station receptacle for H2; the hatches need their own plan | Possible with a stated change (L-20) |
| (b) Enclosure at E2 (pool table room, against the corridor wall east of the lockers) | Pi, CSB1 boards and boosters near the stations | Stations and BOS-1 within about 2 to 6 m: one USB segment and short J5 leads (PAQ-6 (b)); an operator at the stations also has the master e-stop | Hatch 1 about 12 m, beyond one 5 m segment; district runs to the oval's west end about 7 to 8 m longer than from E1, so the L-119 margin shrinks; no floor-level receptacle; screen and keyboard move with it (T3) | District and booster plan redone (PA-40): heavier bus or a second booster position; Q-170 positions | Possible with a stated change (layout study, enclosure table E2; D-543) |
| (c) Station bus on Cat5e | One isolated adapter at the Pi; a transceiver at each station (RS-485 polled by the Pi, or a second CAN segment with an active gateway) | Made for distance (RS-485 1200 m at 100 kbit/s); one barrier point; room for more stations (D-501 (2)) | New hardware and firmware at every station; Rev H has no transceiver header; BOS-1 needs a 3.3 V transceiver (L-82) | Answers PQ-114; pinout must not mate with the CAN chain (PA-46); never on the turnout CAN segment | Possible with a stated change (L-82, L-113); the Pi adapter UNVERIFIED (L-110) |
| (d) Enclosure at E3 (arrival area, against the boardroom's east face) | Pi, CSB1 boards and boosters near the oval's west half | Shortest district runs to the oval's west half; close to T4; general receptacle on that face | Stations about 13 to 16 m by route, so a station bus or H2 with repeaters (PA-16); under the arrival loop (catch, D-532); in a seating area beside the suite entry (L9) | Machine links become the longest of the three positions | Possible with a stated change (layout study, enclosure table E3; D-543) |

PQ-114 (the deferred Q-044, which bus the huts, machines and stations use) gives the long-term frame (P5-134, system-review.md:780-816): (a) CAN for every sensing and turnout node with the Pi listen-only, and the machines and order stations on their own isolated links (USB within reach; beyond it a separate RS-485 station bus or point-to-point RS-485), never the turnout CAN segment; (b) one RS-485 polled bus for huts, machines and stations beside the CAN bus; (c) everything on CAN with a transmitting gateway, which needs a change to D-400. Machines and BOS stations need answers from the Pi, so on the turnout CAN bus they would need a transmitting gateway, which D-400 (2) excludes.

Positions E1, E2 and E3 come from the layout study's control enclosure table (review/full-size-layout-study-2026-12-22.md, rows E1 to E3), prepared for D-543.

**Ron's advice.** Stated in E.1.4, Q-184 (PAQ-6): decide the enclosure position first (Q-170; E1, E2 and E3, D-543); with the print area, (a) for the first full-size runs and (c) as the long-term path under PQ-114 (system-review.md:1860). PQ-114 (deferred, E.3): (a), confirmed after the test-track CAN bench checks and once the station and service block locations are known (system-review.md:982).

**Expansion (D-569).** Growth strengthens (c) as the long-term path; no effect on the advice for the first full-size runs. Option (c) has room for more stations and BOS units (D-501 (2)) on one cable with one barrier point at the Pi. Option (a) is limited by hub ports (H1 already takes 7 to 10 devices, U-318), the five-tier limit with each isolator a tier (U-18 UNVERIFIED) and a hub port within reach of each added station; each added BOS unit on USB needs its own isolator (D-503). E2 shortens the machine links and lengthens the district runs; E3 does the reverse. Checks:

1. Ports. The Pi's four USB-A ports are all used (L-2 to L-5; P-1; L-14), so every added machine or BOS unit on USB takes a hub port. H1 needs 7 or more ports, 9 with hatch boards (L-5); the owned hub has 4 (P-5). Each added BOS unit on USB also takes a 2107 isolator (D-503), about $51.00 CAD (repo figure, unverified, system-review.md:393), and an adapter with a serial number (P-7).
2. Spare ports. A spare hub port within reach of a Rev H invites the USB-C lead that bypasses its isolator (PA-7, SAFETY), so spare capacity is kept as labelled spare ports on H1 in the enclosure (D.3.3), not on a station hub H2; safety comes first (D-569).
3. Boards. Rev H has no I2C, SPI, CAN or RS-485 header (P-32), so under (c) a Rev H station needs a transceiver board, and BOS-1 a 3.3 V transceiver and a spare GPIO for its enable line (L-82; U-38 UNVERIFIED). Of 10 Rev H boards ordered (D-530), six are named for machines (system-review.md:3290), a seventh if the unloader needs a second (L-68, U-318), so 3 to 4 are spare (computed).
4. Bus length. About 11 m plus the BOS stations at full build-out against RS-485's 1200 m at 100 kbit/s (system-review.md:3214); the Pi's isolated adapter is not chosen (L-110, UNVERIFIED).
5. Enclosure. At full build-out it holds three CSB1 boards with their supplies, the gateway, isolators #1 to #3, hub H1, the master relay and TB-1 to TB-5, with heat, ventilation and front access open (system-review.md:3236); D-501 growth needs a fourth CSB1 or an 8874 shield (system-review.md:3102).

Where expansion adds to the advice: whichever position is chosen, size the enclosure for a fourth CSB1 with its floating supply and a fourth DC contact on the master relay (system-review.md:3264; C.3.1); the CSB1 is about $164.00 to $173.11 CAD (system-review.md:3548), its supply not chosen or priced. Before phase 1 is wired, choose and read the Pi's isolated RS-485 adapter (L-110) and check the ESP32-S3-Zero's spare GPIO (U-38), so that (c) is physically checked before stations are added; until then D-527 keeps (a) for the first full-size runs. PQ-114 (a) keeps machines and order stations off the turnout CAN segment (P5-134), so added stations take no node count or length from it; PQ-114 (c) would need a transmitting gateway, a change to D-400. No effect on the PQ-114 advice.

**Status.** Q-184 waits for this report (D-533, 06:35 UTC 2026-12-22 (23:35 Vancouver 2026-12-21, UTC-7)). PQ-114 stays deferred to after Phase 5 (D-547). Q-170 (screen and enclosure positions) waits for this report. The station distances and enclosure positions wait on joe-braun-FLOW's site measurements (D-600).

#### D.2.8 How station holds reach the CSB1 (Q-193 PQ-305, SAFETY)

**Question.** How do the stop beams and the station holds (the unloader's not-home hold, and cart at bottom if a CSB1 input is the chosen method) reach EX-RAIL on the CSB1?

**Why it matters.** These holds are meant to work with the Pi offline (D-511 (4), D-517 DR3 (a), D-510 (1)), but they have no physical path to the CSB1 (P5-301, BC-301). The oval needs 4 stop-beam inputs, up to 2 more if the parking siding gets beams (UNVERIFIED), and up to 2 station holds: 6 to 8 inputs, up to 10 at full size with the hatches (system-review.md:2815), against about 5 free pins without the 8874 shield and none with it. The pins are 3.3 V; at full size the runs are 9 to 11 m; no isolation is designed. A "station node" hold does not reach EX-RAIL without the Pi, because the gateway only listens and no route c is built (PQ-103 (A), D-587).

| Option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) One isolated input board at the CSB1 | An optocoupler per input; field loops powered from the station side, wired so an open loop reads "stop" or "not home"; into direct pins or a 3.3 V I2C expander EX-RAIL reads | Pi-independent as decided; one barrier point; could also take BD20 outputs, which PQ-115 (a) does not need (D-587: no CSB1 inputs) | A new board and cable runs; expander support on the KITT build UNVERIFIED (U-302) | CSB1 pin plan; the 8874 choice (D.2.3) sets direct pins or expander | Parts not chosen; UNVERIFIED |
| (b) Relay cut-outs where possible | The D-506 pattern at each station siding (PQ-301); only the stop beams need CSB1 inputs | Fewer inputs (4 on the oval, up to 6); also stops a hand-driven train | Replacing the not-home hold with a cut-out amends D-511 (4) unless accepted as the station-node hold; the beams still need (a) | As (a), smaller | Relay parts UNVERIFIED (L-94, BC-306) |
| (c) Through the Pi until a CSB1 bridge exists | Holds read by station boards and enforced by the Pi | No new hardware | Not Pi-independent; against D-511 (4), D-517 DR3 (a) and the purpose of D-510 (1) | Those decisions amended | Possible (existing links) |

**Ron's advice.** (b) with (a) for the remaining inputs, stated in E.1.4, Q-193 (PQ-305). The reason, given here only: cut-outs need no pin and also stop a hand-driven train, and the 4 to 6 beam inputs still need isolation over 9 to 11 m (system-review.md:2960-2975).

**Expansion (D-569).** Each added station adds stop beams and holds. Cut-outs (b) need no CSB1 pin and are added per station, one D-506 relay per siding (relay not chosen or priced, L-94); the remaining inputs go through (a), where an I2C expander adds inputs without header pins (U-302 UNVERIFIED). Checks: station inputs reach up to 10 at full build-out with the hatches (system-review.md:2815); with route c (2) and five district detectors (D.2.3), about 17 inputs against about ten free header pins (computed; U-301 UNVERIFIED), so direct pins do not cover the D-554 build-out; cut-outs reduce the station inputs to the stop beams. How many expanders the KITT build can read, and at which addresses on the CSB1's IO21 and IO22 bus (system-review.md:1566), is not checked (UNVERIFIED; added to U-302).

Where expansion changes the advice: the inputs that remain after (b) go to (a) in its I2C expander form, not to direct header pins, subject to the U-302 bench read (including the stop-beam read rate). If U-302 fails, direct pins take at most about 5 inputs (route c and three detectors, P5-301), or about 3 with all five full-size detectors (D.2.3; computed, U-301 UNVERIFIED), and the station count cannot grow beyond what cut-outs cover. Expander part not chosen or priced. Safety is unchanged: an open loop reads "stop" or "not home" in either form.

**Related answers on the same card (D-583).** PQ-303 (a) adds a catch under every transfer point and a hardwired check that the car or cart is in place, not a Pi check alone; PQ-304 (a) gives the wall lift D-482's detect-and-release rule with a hold that cannot trap a hand. Where the in-place check is read (a station board, a cut-out or a CSB1 input) is not yet designed; if it takes CSB1 inputs, it adds to the count above (this report's reading). The catch, the in-place sensors and their hardwired path, and the lift's release path are UNVERIFIED under D-527 (BC-301 to BC-310) until checked from datasheets or the parts before any build or purchase.

**Status.** Q-193 answered in part (D-583, 22:39 UTC (15:39 Vancouver, UTC-7)): PQ-303 (a) and PQ-304 (a), as Ron advised; PQ-301 and PQ-305 wait for this report (D-533). No automated leg runs before these inputs exist (D-517, D-510).

#### D.2.9 Block occupancy light data at full size (Q-195 PQ-408, MAJOR)

**Question.** At full size, where do block lights 2 (sensor), 3 (logic) and 4 (Pi lost) get their data?

**Why it matters.** The owner approved five lights per block (2026-12-12). On the oval, lights 2 to 4 are driven from Pi data through hut 0's USB link. At full size the nodes are on CAN and the gateway only listens, so these three lights have no data path. Lights 1 (BD20) and 5 (node lost) work locally (P5-420).

| Option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) DCC accessory commands | EX-RAIL sends per-block accessory states from the Pi's occupancy data, and a "Pi lost" state when the Pi-alive expiry fires; each reading node decodes them from its own district tap and drives a PCA9685 | No new link; D-400 (2) unchanged | More DCC traffic for 20 blocks; a dead district leaves its lights showing unknown (the correct reading); for street lamps the owner chose node clocks over DCC commands (D-555) | An accessory address plan for the blocks; a PCA9685 per node | Possible with a stated change (EX-RAIL and node firmware); PCA9685 and its pins on the node UNVERIFIED (U-423) |
| (b) Light controllers on USB, as hut 0 | Megas with PCA9685 boards on hub H2, with leads to each fixture | The approved hut 0 design | I2C bus length across the layout UNVERIFIED; more USB devices beyond one segment (D.2.7) | More USB devices and a light bus | UNVERIFIED |
| (c) The Pi transmits on CAN for lights only | A transmit socket for one frame type | Direct | Amends D-400 (2) and the J-6 no-transmit rule on the safety bus | A Pi-sourced frame type on CAN | Possible physically; conflicts with D-400 |
| (d) Lights 1 and 5 only; lights 2 to 4 on KITT LINK | Fixtures with two LEDs fitted, or five with three unused | No new path | Changes the owner's 2026-12-12 approval for the full layout | Fixture changes | Possible |

**Ron's advice.** (a), stated in E.1.2, Q-195 (PQ-408): it needs no new link and keeps D-400 (2) (system-review.md:3556-3571).

**Expansion (D-569).** No effect on the advice, with two reservations. Option (a) grows with the accessory address plan; DCC traffic above 20 blocks is not computed (UNVERIFIED); no new link or node; a block added at the far end is lit by the node that reads its BD20. The address plan for 20 blocks is not written, and the I2C addresses on each node (PCA9685 for the lights, U-423; real-time clock for the street lamps, D-555, U-418) are not checked (UNVERIFIED). Reservations: accessory addresses for added blocks, and two free I2C addresses on each node (U-418, U-423). Option (b) adds USB devices and light buses beyond one segment (D.2.7); (c) adds a Pi transmit path on the safety bus; (d) needs nothing per block.

**Status.** Q-195 answered in part (D-582, 22:36 UTC (15:36 Vancouver, UTC-7)): PQ-407 (b), against Ron's advice (a); PQ-402, PQ-406 and PQ-408 wait for this report (D-533).

#### D.2.10 E-stop indication on KITT LINK (Q-197 PQ-501, MAJOR)

**Question.** Should KITT LINK show the state of the e-stops and the track power stop, as an indication only?

**Why it matters.** D-509 keeps every e-stop off the Pi. As a result nothing on the screen says which stop is pressed, and after a stop the CSB1 can keep showing its last power state while the rails are dead (P5-504, PA-1). Each Rev H station board already reads its own e-stop contact on J6, so the station states exist on boards with a Pi link; the master stop and the track power stop are read by no board.

| Option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) Station states plus master and track power stop | Each Rev H reports its J6 state as a message class over J5 (in its D-545 link spec), with no new contact or input. The master stop and the track power stop each get a second contact block, electrically apart from the stop contacts, as one NC contact into one hut 0 Mega input: pressed or a broken wire reads PRESSED; a stale hut 0 reads UNKNOWN. The Pi only refuses a start while any stop reads pressed or unknown | The operator sees which stop is pressed before resetting; the station part needs no hardware | Two contact blocks and two hut 0 inputs; low-level contacts needed; hut 0 must stay powered when the master is pressed (UNVERIFIED); BOS-1, the hatches and the wellness room stop have no reporting path until their boards are designed | Two hut 0 inputs; one message class per Rev H spec; new Alarms sources (P5-133); no change to any stop circuit | Contact blocks, contact current and free hut 0 inputs UNVERIFIED (HW-6) |
| (b) Station states only | As (a) for the stations | No new contact or input | The two stops that drop track power are not visible at the screen | hut 0 unchanged | Possible (existing J6 and J5) |
| (c) Master and track power stop only | As (a) for those two | Two inputs on one board; no Rev H firmware work | A pressed station e-stop is not visible at the screen | Rev H link specs unchanged | As (a), HW-6 UNVERIFIED |
| (d) No status to the Pi | Each e-stop has its own lamp or flag; the operator walks the layout before a reset | Nothing on screen can be mistaken for the stop | No help after a stop; relies on the written procedure (P5-505) | None | Possible |

**Decision.** (a), as Ron advised (D-574, 22:11 UTC 2026-12-22 (15:11 Vancouver, UTC-7)): station states from each Rev H's existing J6 input over J5, plus a status contact on the master stop and the track power stop; indication only, never a stop path through the Pi (D-509). Ron's reason: on the test oval for the stops that exist there, and on the full layout, where walking to every button over about 237 ft is slow (system-review.md:3977). (237 ft is the route length at D-523, system-review.md:3996; the combined route revision 2 has about 255 ft of main, system-review.md:3035.)

**Expansion (D-569).** No effect on the decision. Each added Rev H station reports over its own J5 with no new hardware; the master and track power stops stay two hut 0 inputs whatever the station count (free inputs UNVERIFIED, HW-6). E-stops grow from ES1 to ES5 and the master in phase 1 to ES1 to ES7 or more (system-review.md:3070), each with its station relay (PA-30), the ES2 relay with up to seven isolated contacts (U-317). A station not on a Rev H (a BOS unit, a hatch) needs its own reporting path when its board is designed. Option (c) scales the same way for the two stops; (b) and (d) add nothing per station.

**Status.** Q-197 fully answered (D-574). The status contact parts, their contact current and two free hut 0 inputs stay UNVERIFIED (HW-6), and each Rev H link spec needs the J6 message class (D-545). The other Q-197 parts (PQ-503 (a), PQ-504 (a), PQ-306 (a)) are in B.9; PQ-503 (a) puts the core Alarms tab, to which option (a) adds alarm sources (P5-133), before the test oval's first live run.

#### D.2.11 Related items covered elsewhere in this report

| Item | Card | Why it bears on communications | Status |
|---|---|---|---|
| Rev H J5 and the motor connector J3 are the same JST XH-4 part; a J5 lead in J3 puts motor output onto the Pi side (PA-6, PAQ-7) | Q-180 | Every Rev H link; the 10-board order (D-530) | Waits for this report (D-551) |
| Wired keyboard and Pi Bluetooth off for the run's ON and GO answers | PQ-118 | A wireless keyboard is a radio path to the motion prompts | Waits for this report (D-544 (4)). At full size the keyboard also confirms unloading within sight of the pickup (Q-197 PQ-306 (a), D-574, against Ron's advice (c)); its USB run waits on joe-braun-FLOW's site measurements (D-600) |
| How the track power stop latches (PA-1, PAQ-1) | Q-181 | The CSB1 stays up on USB after a DC cut unless the lead has VBUS open | Waits for this report (answered "Wait for stakeholder report" at 06:46 UTC 2026-12-22 (23:46 Vancouver 2026-12-21, UTC-7); the power ban of D-215 and D-451 holds meanwhile; questions.md, Q-181 row) |
| District restore after a booster trip, what "district live" means, the reaction to a dead district, district names (PQ-104, PQ-116, PQ-117, PQ-123) | Q-164 | DCC is the command path to the nodes; these decide how its loss is read | Answered (D-589, 23:12 UTC (16:12 Vancouver, UTC-7)), each as Ron advised: PQ-104 (b), restore at the booster's own reset button (D-441; bench check condition, else (a)) and PQ-117 (b), e-stop every loco and power off a dead district (both in D.1.3); PQ-116 (a) (D.2.12); PQ-123 (a), rename the districts, confirming D-567 (JQ-8 (a), for example CS-MAIN and CS-PROG). PQ-111 waits for this report (D.2.3) |
| Signal heads that lead into another district (PQ-120) | Q-166 | A node lowers its heads only for its own district | Answered (b), as Ron advised (D-581, 22:31 UTC (15:31 Vancouver, UTC-7)): district gaps placed so no signal head leads across a district boundary, no new parts; where a gap cannot be placed so, Ron's fallback (a), a second DCC-presence input on that node, comes back as a new card. Q-166 fully answered |
| Mega or Nano; one controller per turnout or per pair (PAQ-4, JQ-17, JQ-18) | Q-183 | Pins, UARTs and the reader options above depend on the board | Waits for this report (D-539). Its PAQ-3 (oval readers) is settled in substance by PQ-110 (a) (D-585; D.2.6, this report's reading, not confirmed by the owner) |
| Phase 1 turnouts, 6 or 8 | Q-190 | Sets the phase 1 CAN node count (8 to 11) and where the phase 1 chain ends (T-S, P5-410) | Answered "Wait for stakeholder report" (D-568, 20:42 UTC (13:42 Vancouver, UTC-7)); an open question (D-533) in E.1.5, with Ron's advice (questions.md:20) and the superseded lean for (b) 8 of 20:14:24 UTC (13:14 Vancouver, UTC-7). Step 4 keeps both cases (6 or 8; M-PD1 needed with 6) |
| Wellness room hatch command path | Q-155 | Through the Pi, from the CSB1 like a turnout, or both; Rev H cannot take a CAN command (PA-34) | Deferred to research task R-wall-hatch (D-502) |
| Reversing section output and proof that it is live (PQ-401, PQ-403); whether the master e-stop also drops the 12 V node supplies (PQ-404) | Q-194 | A monitor node on CAN is one option for PD-2; nodes powered or off after a master stop decides whether CAN reports continue | Waits for this report, all parts (D-577, 22:23 UTC (15:23 Vancouver, UTC-7)); no full-size wiring, reversing hardware or turnout placement is fixed until the report's answers |

**Expansion (D-569), per row.** The options and advice are where each row points; the communication side is checked here.

1. Q-180 (J5 and J3). No effect; the advice stands. The keyed-lead fix applies to every added Rev H board (10 ordered, 3 to 4 spare, D.2.7).
2. PQ-118 (wired keyboard). No effect; the advice stands. One keyboard at the Pi whatever the layout size; its reach (within 5 m of the Pi or a hub, HW-3) follows the enclosure position (D.2.7) and, under PQ-306 (a), the pickup position (D-574: USB limits or a powered extension, no wireless keyboard; UNVERIFIED).
3. Q-181 (track power stop latch). The advice stands. The master relay needs one DC contact per CSB1 lead: 2 in phase 1, 3 at full build-out (system-review.md:3264), a fourth if D-501 growth adds a fourth CSB1 (system-review.md:3102); a relay with a spare DC contact keeps that open (part not chosen or priced, C.3.1).
4. Q-164 (PQ-104, PQ-116, PQ-117, PQ-123). Each added booster district needs the same restore path (P5-110), under PQ-104 (b) a person pressing that booster's own reset button (D-441), and the same live or dead reading; none sets a count limit. PQ-116 is checked in D.2.12; PQ-104 in C.3.7.
5. Q-166 (PQ-120). D-581's own note: on the full layout each new district boundary is placed against its heads the same way (D-569). Added districts add boundaries, each handled by gap placement or, where that fails, a new card. No ceiling.
6. Q-183 (Mega or Nano; per turnout or per pair). The Mega has pins free (D.2.5) and no UART free once the readers are on HSU (PQ-110 (a); L-111); the Nano R4 uses 21 of 21 pins (system-review.md:2537); the classic Nano node has no free UART or pin (L-112). One controller per pair reverses D-387 (SAFETY), and at full size a dead pair node takes out both turnouts of an interlocked pair (system-review.md:2385). Growth favours one Mega per turnout; the decision is D-539's.
7. Q-190 (phase 1, 6 or 8 turnouts). T-W and T-S are where the later phases join the inner loop; laying them in phase 1 avoids lifting the loop later (review/full-size-layout-study-2026-12-22.md:519-522). Both stage orders extend the CAN chain from T-S, where P5-410 ends the phase 1 chain with a jack (system-review.md:3378-3380). With 6, M-PD1 reads three BD20s over LOGIC leads of up to about 6 m (U-426 UNVERIFIED), about $94.66 CAD (system-review.md:3268); with 8, the T-W and T-S nodes, about $237.64 CAD each (system-review.md:3267), are needed at full build-out in any case. Growth supports Ron's advice of 8; the card stays open (D-568).
8. Q-155 (hatch command path). Each added hatch needs its own Rev H board (L-77) and the command path R-wall-hatch chooses; Rev H cannot take a CAN command (PA-34). No other effect; deferred (D-502).
9. Q-194 (PQ-401, PQ-403, PQ-404). The advice stands. Each added reversing section takes one more CSB1 output (system-review.md:3038; D.2.3, C.3.4); under PQ-403's monitor node option, PD-2 proof is one more CAN node (about $94.66 CAD, system-review.md:3268). PQ-404 is checked in C.3.6.

#### D.2.12 What "district live" means (Q-164 PQ-116, SAFETY)

**Question.** Does "district live" mean valid decoded DCC packets, amending D-412's edge rule? (system-review.md:992-997)

**Why it matters.** D-412 treats no DCC edges for a short window as a dead district. Edges also come from a CSB1 output in DC mode (PWM), from CSB1 auto-retry pulses into a short and from a noisy tap, so an edge count can read a dead district live, and a stale "live" lets a dead district's blocks read clear on their BD20s (P5-108). The CAN link spec advised in D.2.5 (JQ-15 (a)) covers the Pi-to-node direction with DCC presence (D-412), so this definition is part of that spec's safety case. The CSB1-side district detectors (D-440) use the same definition.

| Option | How it works | Pros | Cons | Effect on the rest of the design | D-527 |
|---|---|---|---|---|---|
| (a) Live only on valid decoded packets | Node firmware counts good packets (preamble and checksum good) from NmraDcc's packet callback at a minimum rate within a set window. On the CSB1 side, a conditioning stage gives a steady level only for decoded DCC (for example a small decoder with its own watchdog) (P5-108 action) | Rejects PWM, retry pulses and noise; meets D-395's "fresh DCC-presence proof" | Amends D-412's edge rule; firmware at every node; a conditioning stage per CSB1-side detector, part not chosen | Node firmware and the CSB1-side detector design (D.1.3 detector row); JQ-15 (a) relies on it | Nodes: possible with a stated change (the tap already reaches D3, an interrupt pin, L-49; system-review.md:1565); firmware only. CSB1 side: UNVERIFIED (no conditioning part chosen; a polled expander cannot do it, P5-108, L-35) |
| (b) Edges with a monostable | A retriggerable monostable after the 6N137 gives a steady level while edges arrive | Meets D-412 rule 2 as written; few parts | Still accepts DC-mode PWM and retry pulses (P5-108) | No change to D-412 | UNVERIFIED (no part chosen) |

**Decision.** (a), as Ron advised (D-589, 23:12 UTC (16:12 Vancouver, UTC-7)): a district counts live only on valid decoded DCC packets; PWM, retry pulses and noise are rejected. Ron's reason: only packet decoding rejects PWM and retry pulses (system-review.md:997). This amends D-412's edge rule for the nodes and for the CSB1-side detectors. Still to build: the node firmware; the CSB1-side conditioning stage has no part chosen (UNVERIFIED).

**Expansion (D-569).** No effect on the decision. Option (a) runs in node firmware: the tap reaches D3, already in the pin map (L-49; system-review.md:1565), so no node pin is added. Each added district needs one more CSB1-side detector, conditioning stage and CSB1 input (D-440; D.3.6); five full-size detectors and route c take 7 of the about ten free header pins (D.2.3, computed; U-301 UNVERIFIED). With the 8874 shield the detectors go on an I2C expander, which a raw poll cannot use for edge counting (P5-108, L-35), so the conditioning stage is also what lets detectors move onto an expander as districts are added (Ron's reading). Option (b) has the same pin cost.

**Status.** Q-164 answered except PQ-111 (D-589); PQ-116 (a) as above.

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

Figure D3 (fig/D3-d527-verdicts.svg) shows the verdicts by group and lists every audit row (L-1 to L-123) that is not possible or UNVERIFIED; the rows later steps added are in D.3.4 (Appendix 2). Figure D2 (fig/D2-links-full-size.svg) shows the full-size buses and runs against their limits; the floor plan of those runs is review/phase5-steps-3-5/step4-districts-and-buses.svg. The power tree, the turnout node pin map and the CSB1 pin map are in review/physical-audit/power-tree.svg (OUT OF DATE in part, see List of figures), review/physical-audit/mega-node-pinmap.svg (OUT OF DATE in part, see List of figures) and review/physical-audit/csb1-pins.svg (OUT OF DATE in part, see List of figures).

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
| PA-3 | The keep-alive cannot cut the servo or lamp rail; the servo has no supply | Servo buck and a rated switch per node; the servo is powered only during a move (Q-187 JQ-2 (a), D-579), its switching part and pin UNVERIFIED (D-527); lamp rail per PQ-121 (a) (D-585) |
| PA-4 | Cutting motor power at a Rev H removes holding torque and does not reach the D-511 safe state | Q-182 answered (a): passive safe states (D-540) |
| PA-5 | The elevator moves by itself at every power-up | No motion after power-up until an explicit RESET |
| PA-6 | A Rev H J5 serial lead fits the motor connector J3 | Q-180 (PAQ-7), waits for this report |
| PA-7 | A USB-C lead from a Rev H controller to the Pi or a hub bypasses the ISO7742 | Labelled ports; no spare hub port within reach of a Rev H |
| PA-8 | The elevator bottom limit cannot also drive the D-506 cut-out relay | A second pole or switch wired to the relay |
| PA-9 | Break-beam sensors read "clear" on a broken wire or a dead receiver | Emitter-off test or an active-level sensor |
| PA-10 | The unloader-to-gondola handoff has no hardwired permissive | Second top-switch contact or a mechanical stop |
| PA-11 | Radios on safety controllers are off only by firmware | D-553 (1): radios off, checked at commissioning |
| PA-12 | The whole-fridge plan cuts air ports in a cabinet whose tubing and refrigerant are unknown | riley316 states model and refrigerant on #172 |
| PA-13 | A MAX7219 or MAX7221 is not dark when its controller fails (only if a matrix driver is picked) | Ron's advice: keep the TBD62083APG; KQ-1 waits for this report (D-585) |

**Expansion (D-569), the actions above.** Most actions repeat for each item added for growth, with no ceiling: PA-2 (MAX_CURRENT on every added booster output), PA-3 (servo buck and rated switch on every added node), PA-4, PA-5, PA-8, PA-9 and PA-10 (every added machine or station), PA-11 (radios off on every added board, D-553 (1)), PA-12 (one fridge). Three bear on growth:

1. PA-1 (Q-181). One DC contact per CSB1 lead on the master relay; a fourth CSB1 needs a fourth contact (system-review.md:3102, :3264; D.2.11 item 3).
2. PA-7. Spare USB ports for growth are kept on hub H1 in the enclosure, not on a station hub within reach of a Rev H; safety comes first (D-569; D.2.7, check 2).
3. PA-13. The TBD62083APG pair gives each node 16 lamp outputs on 16 pins (L-57); added lamps per node fit only within the Mega's free pins (budget in D.2.5) or on a PCA9685 (U-423 UNVERIFIED). A MAX7221 needs only 3 pins and fits (system-review.md:1565), but it is not dark when its controller fails (PA-13, SAFETY), so safety keeps the TBD62083APG; the advice stands. KQ-1 waits for this report (D-585); the CROR signals task (D-611) works the aspect logic with lamp pins and drivers left open until KQ-1 is answered.

#### D.3.4 Every link and power path, with its verdict

The full table is Appendix 2: all 123 audit rows (L-1 to L-123) by group, with the verdict after the adversarial checks, the change the audit names and, for rows that are not possible or UNVERIFIED, the audit's reason; then the 17 rows that later steps added under the same test (item J and steps 3 to 5). After each group a "Growth ceilings (D-569)" note names the verdicts in it that limit growth beyond the 14-turnout build-out of D-554; D.3.6 item 4 summarises them. The counts below are taken from the rows of Appendix 2.

| Group in Appendix 2 | Rows | Possible | Possible with a stated change | Not possible | UNVERIFIED |
|---|---|---|---|---|---|
| Pi and USB (L-1 to L-20) | 20 | 2 | 10 | 6 | 2 |
| Command station and booster (L-21 to L-37) | 17 | 4 | 10 | 3 | 0 |
| Turnout node (L-38 to L-59) | 22 | 3 | 16 | 1 | 2 |
| Rev H, BOS-1 and stations (L-60 to L-89) | 30 | 7 | 15 | 4 | 4 |
| Mains, supplies and e-stops (L-90 to L-100) | 11 | 2 | 4 | 0 | 5 |
| Open options (L-101 to L-113) | 13 | 1 | 10 | 1 | 1 |
| Cabling and distances (L-114 to L-123) | 10 | 3 | 6 | 1 | 0 |
| Total, audit rows | 123 | 22 | 71 | 16 | 14 |

The 16 audit rows that are not possible as designed: L-6 (a bus-powered hub on Pi port D), L-8 (the Pi's USB budget on a 3 A supply), L-12 (BOS-1 board v1 native USB behind its isolator), L-14 (booster CSB1 USB to the Pi), L-15 (Rev H Zero USB-C to the Pi or a hub), L-16 (turnout Mega USB-B to the Pi), L-30 (route c on Serial2 with the 8874 shield), L-31 (route c over Wi-Fi), L-33 (no supply for the CSB1-side detectors), L-53 (the servo power path), L-67 (the elevator bottom limit reused for D-506), L-68 (the unloader's sensors on one Rev H), L-69 (the unloader's I2C sensor), L-81 (BOS-1 board v1 controller sockets), L-112 (a MAX485 on the Nano node) and L-122 (full-size readers in blocks with no turnout). Of the 17 later rows, four are not possible as drawn or designed: J-14 (readers on the MCP2515's SPI bus as drawn; the owner chose HSU instead, PQ-110 (a), D-585), BC-301 (stop beams to CSB1 inputs; PQ-305 waits, D-583), the step 4 USB row to the stations and hatches as one segment (Q-184) and P5-420 (block light data for lights 2 to 4 at full size; PQ-408 waits, D-582). The change each needs is in its Appendix 2 row; the cards that settle them are in D.3.6.

#### D.3.5 What must be checked on parts before any purchase

D-527 (2): no option goes to the owner as workable unless its connections are verified or marked UNVERIFIED with the check it needs. The list below groups the unverified items of the audit and of the later steps (U-, L-, HW- and item J) and the part choices their findings require. Groups 1 to 4 are the audit's, by when the check can be done; group 5 holds the communication checks added by steps 3 to 5, item J and the owner's answers since draft 2 (D-574 to D-589), with the time of each check in its own column; group 6 holds the checks that the expansion lines of D.2 add (D-569). Items needing power wait for the D-451 conditions and a yes for each power-on.

**1. Before buying: read the maker data or choose the part.**

| Check | Why | Id |
|---|---|---|
| Read the ADuM4160 and ADuM5000 datasheets: isolation ratings, ADuM5000 input current at load, tolerance of back-drive | The isolator board is not the ADuM3160 the records name; no barrier rating is read for any 2107 | U-1, PA-14, PA-42 |
| Read the USB 2.0 passive segment and five-tier limits | Every full-size USB plan rests on about 5 m per segment | U-18, PA-16 |
| Choose the USB-to-serial adapters and read their chip and serial-number support | Fixed names need a serial number (D-545); J5 needs VCC connected, BOS-1 forbids it | U-19, P-7 |
| Choose a self-powered hub of 7 or more ports that does not back-feed VBUS | The owned hub has 4 ports; a bus-powered hub is not possible | U-17, PA-15, L-6 |
| Read the TMC2209 datasheet (register reset on VM loss, PDN_UART held high) | Bears on the machine safe state when the e-stop cuts motor power | U-10, PA-4, PA-50 |
| Read the TBD62083APG datasheet (pinout, input pull-down) | Lamps dark on a hung loop depend on the pull-downs; PQ-121 (a) holds once the datasheet confirms them (D-585; item J reads them from the equivalent circuit, J-44) | U-23, PQ-121 |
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
| Rail height, hatch 1 haunch depth, coffer heights. Waits on joe-braun-FLOW's site measurements (D-600) | U-33 |
| N17 breaker size; which receptacles are GFCI today | U-34 |
| HDMI route length to the chosen screen position. Waits on joe-braun-FLOW's site measurements (D-600) | U-40 |
| Keyboard USB run from the Pi to a place within sight of the pickup: within USB limits or a powered extension, no wireless keyboard (PQ-306 (a)). Waits on joe-braun-FLOW's site measurements (D-600) | D-574, P-8 |

**5. Added by steps 3 to 5, item J and the owner's answers since draft 2.**

| Check | Why | When | Id |
|---|---|---|---|
| Choose the D-506 cut-out relay: coil supply, DC contact rating at 6 to 10 A, coil-to-contact insulation, second and third poles on the bottom switch, welded-contact detection (force-guided relay with a monitored auxiliary contact, or read-back before GO) | Loading siding cut-out and the D.2.8 (b) cut-outs | Before buying | L-94, U-308, BC-306 |
| Choose the Pi's isolated USB-to-RS-485 adapter and read its datasheet | Station bus option (D.2.7 (c)) | Before buying | L-110 |
| Count the free CSB1 header pins without the 8874 shield against csb1-pins.svg (OUT OF DATE in part, see List of figures) and the EX-CSB1 pad nets (PAQ-2 gives about ten, PA-26 lists four usable for detectors) | D.2.1 (b), D.2.2 B, D.2.3, D.2.8 and D.2.12 draw on them | Desk, before buying | U-301 |
| EX-RAIL reading an I2C expander on the KITT CommandStation-EX 5.6.6 build, including the read rate for the stop beams | D.2.8 (a); D.2.3 with the shield | Bench | U-302 |
| BOS-1 Wi-Fi inactive in the flashed MicroPython build | Radios off on every layout board (D-553 (1)) | Commissioning (radio scan) | U-309 |
| ES2 relay with up to seven isolated contacts, or a second relay on the ES2 loop; J6 contacts at about 0.66 mA | Station e-stops (PA-30, BC-309) | Before buying | U-317 |
| Hub H1 port count with 7 Rev H boards (7 to 10 devices) and its supply | Rev H board count (BC-310) | Before buying | U-318 |
| TTL HSU reach at 115200 baud; station reader distance to the station turnout nodes | Readers on HSU (D.2.6); which readers need a reader node | Bench (scope at the longest lead) and a scale drawing | U-409 |
| Real-time clock module per node: module, address, current, setting method | Street lamps by node clock (D-555) | Before buying | U-418 |
| PCA9685 address and free pins on the D-408 node; light 5 wiring; LED current | Block lights (D.2.9 (a)) | Desk (item J pin map), before buying | U-423 |
| BD20 LOGIC input over about 6 m of lead with the 10 kohm pull-up and 0.47 uF, only if Q-190 is answered 6 | M-PD1 reads three BD20s (Q-190, D-568) | Bench | U-426 |
| Status contact blocks for the master and track power stops; contact current; low-level contacts; two free hut 0 inputs; hut 0 stays powered when the master is pressed | E-stop indication (D.2.10 (a), decided D-574) | Before buying | HW-6 |
| SH-C30G USB serial number, terminator switching, terminal order and USB current | Fixed name for the gateway (D-545 (1); D.2.5) | On receipt; meter before connecting | Item J |
| MCP2515 bit timing and sample point at 125 kbit/s with the 8 MHz crystal against S-9.7.1.1 section 5.1 | CAN link spec (D.2.5); L-117 | Desk: compute and record | Item J, L-117 |
| Shield identity: photograph both sides of the owned "Mega Sensor Shield v1.3"; confirm the D14 to D19, D50 to D53 and ICSP headers, the V-pin source, jumper and terminal ratings | HSU readers (D.2.6) and the MCP2515 SPI pins | Now (part owned) | Item J (G1), U-21 |
| Integrated isolated CAN transceiver (for example TI ISOW1044): price, stock and footprint | JQ-16 (c), D.2.5 | Before buying | Item J |
| Node pin map redrawn against the 68 pins: six node id straps (D.2.5), the D6 servo power gate and its switching part (JQ-2 (a), D-579), the emitter enables D25 to D27 (PQ-108 (a)), Serial1 to Serial3 on D14 to D19 for the readers (PQ-110 (a), D-585) | Pin budget per node (D-527) | Desk, before the node build | J-6, D-579, D-585 |
| RFID bench lot widened: anti-metal tag pack, car height with and without the car weight, die-cast loco; curve-block pairing window and the rule for ambiguous pairs; reader field interference | JQ-11 (a), JQ-12 (b), JQ-13 (a) (D.2.6) | Bench (D-547 lot), after the pack's price is shown to the owner | D-584 |
| The booster holds its outputs off until its own reset button is pressed | PQ-104 (b); otherwise (a) (D-589) | Bench, after the D-451 conditions; under PQ-407 (b) before the oval's boards move to phase 1, or on a bench board then (D-582) | D-589, D-582 |
| Car or cart in-place sensors and their hardwired path at each transfer point | PQ-303 (a) (D-583; D.2.8) | Before buying or building | BC-301 to BC-310, D-583 |

**6. Added for expansion (D-569) in this revision.** These checks come from the expansion lines in D.2; they are not in the audit or the later steps.

| Check | Why | When | Id |
|---|---|---|---|
| How many I2C expanders the KITT CommandStation-EX build can read, and their addresses on the CSB1's IO21 and IO22 bus | Station inputs and detectors beyond the direct header pins (D.2.8, D.2.12) | Bench, with U-302 | U-302 (extended) |
| Which turnout Mega pins beyond A8 to A11 are free for the two more node id straps (six in all, 64 ids) | Node ids for growth (D.2.5) | Desk, against review/physical-audit/mega-node-pinmap.svg (OUT OF DATE in part, see List of figures) | J-6 (extended) |
| Two free I2C addresses on each node's bus, one for the PCA9685 and one for the real-time clock module | Block lights and street lamps on the same node (D.2.9) | Desk, before buying | U-418, U-423 (together) |
| A master relay with a spare DC contact for a fourth CSB1 | D-501 growth beyond three CSB1 (D.2.3, D.2.11 item 3) | Before buying | PA-1, C.3.1 |
| Enclosure space, heat and access for a fourth CSB1 and its floating supply | D-501 growth (D.2.7) | With the enclosure position (Q-170) | system-review.md:3236 |

#### D.3.6 What this means for the decisions still open

1. No communication option in D.2 is offered as workable unless its D-527 column says possible or names the change or the check. Where an option is physically excluded by another choice (route c and the 8874 shield, D.2.2 and D.2.3; CSB1 inputs for occupancy and station holds, D.2.1 and D.2.8), the conflict is stated in both places.
2. The command station's free header pins (about ten, UNVERIFIED, U-301; IO12 and IO5 are strap pins, IO36 and IO39 are input only) limit the communications design. Route c (2 pins), three district detectors (3; five at full build-out if every district keeps one, D.2.3), stop beams and station holds (6 to 8 on the oval, up to 10 at full size with the hatches, system-review.md:2815) and any BD20 inputs (D.2.1 (b)) compete for them; about 5 are left after route c and three detectors (P5-301), and the 8874 shield takes all of them. Q-163 is answered without CSB1 inputs (D-587: occupancy over CAN, no route c for now, so BD20 inputs are not needed; route c (B) may be studied again once the CSB1 schematic and the RailSync choice settle whether GPIO 16/17 are free). The answers still to come on Q-164 PQ-111, Q-183 and Q-193 PQ-305 should be read together.
3. Every barrier between a layout domain and the Pi, except the four ISO7742 chips, is a part whose rating is not read or not published (PA-42). The track reaches the Pi through 2107 #1 alone, because wheels join the two track domains. Reading those ratings is a check before purchase (U-1, PA-42).
4. **Expansion (D-569).** The CSB1 header pins do not grow with the layout; inputs that grow with blocks and stations go to CAN nodes (D.2.1 (a)), relay cut-outs (D.2.8 (b)) or an expander on an isolated input board (D.2.8 (a), U-302 UNVERIFIED). The CAN chain has length headroom at full build-out if extended only at its far end (D.2 reference figures, P5-410). The counts to size for growth are the node id straps (six, 64 ids, D.2.5) and the hub H1 ports (U-318). The station bus (D.2.7 (c)) has room for more stations and BOS units.

   Growth ceilings set by audit verdicts (D.3.4 notes, Appendix 2): (a) the 8874 shield uses every CSB1 header pin and leaves only I2C (PA-25; system-review.md:1566); (b) route c uses Serial2, the CSB1's only spare UART (L-29); (c) the full build-out uses all six outputs of three CSB1 boards, so D-501 growth needs a fourth CSB1 or a shield (system-review.md:3102); (d) the Pi has no USB port left (L-14), so every added USB device takes a hub port, and the five-tier limit is UNVERIFIED (U-18); (e) a turnout Mega has no UART free once the readers are on HSU (PQ-110 (a), D-585; L-46, L-111) and a fixed pin budget (L-59; D.2.5); (f) a Rev H has 5 inputs and no bus header (P-32, L-68), with 3 to 4 of the 10 ordered boards spare (computed); (g) the master relay needs one DC contact per CSB1 (system-review.md:3264); (h) node ids: four straps as drawn in J-6 would give 16 binary ids (computed), so the spec reserves six straps, 64 ids (D.2.5), with the six pins per node UNVERIFIED against the pin budget until the node pin map is drawn. The CAN length (about 10 to 13 more nodes, computed), RailSync (one output for every booster, system-review.md:3106) and the station bus length (system-review.md:3214) are not ceilings at the counts in view.

   Expansion-friendly choices in this section (D-569), each after safety and D-527: a fourth CSB1 booster, not PAQ-2 (b), at full size (D.2.3); six node id straps and a 6-bit id field (64 ids), with an id range for non-turnout nodes (D.2.5); the phase 1 CAN chain ended at T-S with a jack (D.2.4, P5-410); spare USB ports on H1 in the enclosure, not within reach of a Rev H (D.2.7, PA-7); the enclosure sized for a fourth CSB1, and the station bus parts checked before stations are added (D.2.7); the expander form of the isolated input board (D.2.8, U-302); accessory and node I2C addresses reserved for added blocks (D.2.9). Items 1 to 3 set no ceiling of their own: isolator ratings are read once per part type, and each added Pi link crosses its own barrier (D.1.1 rule 4), a 2107 for a USB device such as a BOS unit (D-503), about $51.00 CAD each (repo figure, unverified, system-review.md:393), or the ISO7742 already on a Rev H board (D-333).

