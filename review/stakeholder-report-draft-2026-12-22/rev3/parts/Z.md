## Glossary

Each term is defined once, here. The sections define a term in passing only where the text needs it. "First used" names the section where the term matters first. Identifier prefixes (D-, Q-, PA- and the others) and the status words are listed under "How to read this report".

| Term | Meaning in this report | First used |
|---|---|---|
| 0 V, earth, floating | 0 V is the negative side of a low-voltage supply. Earth is the building's protective earth (the round pin of a plug). A floating supply has its 0 V not connected to earth (D-327) | C.1 |
| 8874 shield (EX-MotorShield8874) | An add-on board for a CSB1 that gives two more track outputs, C and D. It uses every free header pin of the CSB1 and needs its own supply (PA-25). It is not a booster | C.3, D.2 |
| Advisory lock | A lock that only programs which check for it respect; `flock` is one. A program that does not check can still open the file or port | B.3 |
| Allowlist | The fixed list of commands a program may send; anything else is refused | B.4 |
| AUTOSTART, POWEROFF | AUTOSTART is the EX-RAIL block that runs at every CSB1 start; KITT's contains only POWEROFF, which keeps track power off (main kitt/ex-csb1/myAutomation.ino:199-208) | C.3 |
| BD20 | NCE BD20 current-sensing block detector. A coil around a feeder senses the current drawn by a locomotive, a lit car or a resistor wheelset in the block, and the BD20 gives an open-collector output: block occupied (D-213: one per block, on the red feeder). That it adds no electrical connection to the rail is still to confirm, and its insulation rating is not published (P5-24) | A.2 |
| Block | A length of track with its own occupancy detector. "Unknown" counts as occupied (D-001) | A.1 |
| BOM (bill of materials) | The list of parts to buy, with quantities; Cirkitt's build lists include one | B.5 |
| BOS-1 | The beer order station: an ESP32-S3 board with a 13.56 MHz card reader (PN532) and an LED ring, where a person requests a delivery (PR #189) | A.2 |
| Branch | A named line of commits in the repository. `main` is the version to be installed on the Pi; `coordination` has Ron's records and is never merged into `main` | B.2 |
| CAN | Controller Area Network, a two-wire differential data bus with error checking built into the hardware, made for electrically noisy places. KITT's turnout nodes report to the Pi on one CAN chain over Cat5e cable (D-207, D-228, D-397) | A.4 |
| CI (continuous integration) | GitHub running the tests automatically on every push, PR and merge queue group | B.6 |
| Cirkitt | The wiring and track design and check tool, part of the KITT code; it runs inside KITT LINK and on the command line. Its results are advice only (D-229) | A.4, B.5 |
| Command line (CLI) | Running a program by typing its name and options in a terminal, for example `python3 -m services.pi_services.cirkitt_checks` | B.5 |
| Commit | One recorded change to the repository, with an id such as `01e24ed` | B.2 |
| CSB1 (EX-CSB1), command station, booster | The DCC-EX command station board: an ESP32 processor, two track outputs on DRV8874 driver chips and a USB-C link to the Pi. The command station CSB1 makes the DCC signal, runs EX-RAIL and is the only authority for track power and train motion (D-001, D-228). A booster is a second CSB1 that copies the command station's signal, received on its RailSync input through an optocoupler, onto its own two outputs (D-440). Track voltage equals the CSB1 supply voltage; 14 to 16 V is advised (P5-19) | A.1 |
| Cut-out | A relay in a track feed that makes a section of track dead unless a stated condition holds, for example the elevator cart at the bottom (D-506) | A.2 |
| Datagram | One self-contained message sent over a socket, with no reply expected | B.3 |
| DCC | Digital Command Control. The rails supply a square-wave voltage that powers the locomotives and also encodes the commands; each locomotive's decoder, and each accessory decoder, obeys only commands addressed to it. DCC is one-way: nothing on the rails answers, so a command sent is not a command confirmed | A.1 |
| District | A length of track fed by one CSB1 output, gapped in both rails at its ends, with its own current trip. On the test oval: B2 (command station), A1 and A2 (booster) and a separate programming track, PROG (D-440). D-567 (JQ-8 (a)) renames the command station districts (for example CS-MAIN, CS-PROG) and puts the turnout blocks on the main district; the sections keep the D-440 names until the new names are fixed. Where two districts share one booster supply, whether the other stays up after a short is UNVERIFIED (U-420) | A.1 |
| Dry run | A mode in which a program works out what it would send and sends nothing | B.1 |
| E-stop | Emergency stop: a hardwired push button that opens a power circuit directly, with no software in the path. No KITT e-stop runs through the Pi (D-509). The master e-stop drops track and station power; a station e-stop drops that station's motor power (D-509, D-518) | A.1 |
| E1, E2, E3 (enclosure positions) | Candidate positions of the full layout's control enclosure (Pi, CSB1 boards, isolators, CAN gateway); E1 is in the print area (layout study FS:640; D-543). Not to be confused with Figure E1 | A.5, C.3 |
| EPICAC | KITT's lamp display panel, driven by the hut 0 Mega (for example its blue "beer being ordered" row, D-254) | D.1 |
| ERC (electrical rules check) | Cirkitt's check of the wiring's connections: one name per net, no two outputs driving one net, no floating inputs, and similar rules | B.5 |
| ES1 to ES7 | The e-stop buttons named in the beer chain design: ES1 at the loading station, ES3 and ES4 at the hatches, ES5 inside the wellness room, ES6 and ES7 reach e-stops (A.2.2, A.2.6) | A.2 |
| EX-RAIL | The automation language built into the DCC-EX firmware, running on the CSB1. KITT's train moves are short EX-RAIL routines (legs), and the safety scripts that must work without the Pi (stop on overload, latch expiry) are written in it. KITT's sketch is `kitt/ex-csb1/myAutomation.ino` | A.1 |
| `flock` | A Linux advisory file lock; KITT's port owners take an exclusive one on their serial port | B.3 |
| Frog | The crossing piece of a turnout where two rails meet. On Peco Electrofrog turnouts it is metal and must be switched to the correct polarity | A.1 |
| Full layout (full-size layout) | The layout planned for the new office suite, around the kitchen, lounge, pool table room and wellness room, with the rail at about 2.30 m (D-522, D-523). Paper only | A.1 |
| Full-layout turnout names | T-W, T-S, T-L, T-E, T-A and similar are turnouts of the full layout (layout study section 6; SR:3088-3096). They are not the test oval's T1 to T4 | A.5 |
| Gateway | The DSD TECH SH-C30G USB-to-CAN adapter that lets the Pi hear the CAN bus, listen-only (D-400). On the Pi it appears as a network interface named can0 | D.1 |
| GFCI | Ground fault circuit interrupter. It opens a 120 V circuit when the current out and back differ, that is, when current leaks to earth. A Class A device trips at about 4 to 6 mA (SR:33; the standard was not read, UNVERIFIED, P5-415). Required for the full layout (D-451) | A.1, C.1 |
| Glacier Station | The unloading station and its unloader, which lifts the can off the car and rolls it into the wall lift's gondola (issue #173) | A.2 |
| GTK | The window toolkit KITT LINK and the Throttle window are drawn with | B.4 |
| H6 | The checks of the equipment connected during the 2026-12-15 fault, required before that equipment is powered again (D-215, D-451) | A.1 |
| Head | The newest commit on a PR's branch; an approval applies to that commit only | B.6 |
| Hiccup, OVP | A 12 V supply's overload and over-voltage behaviour: between 105 and 150 % of rated power it switches off and retries repeatedly (hiccup); its over-voltage protection (OVP) shuts it down until it is re-powered (J-10) | C.3 |
| HSU | The PN532 reader's serial (UART) mode | D.2 |
| Hut 0 | The Arduino Mega 2560 on USB to the Pi, through its own isolator, that reports test oval sensors (BD20 lines) and RFID tags to the Pi program `mega_feed` and drives EPICAC. It is not one of the turnout nodes (D-408; main CLAUDE.md:82) | A.4 |
| JSON | A plain-text format for structured data (names and values in braces); used for the tap datagrams and the shared files in `services/data` | B.3 |
| K receptacles, N17 | The four office receptacles marked K at 2400 mm above the floor, on the electrical drawings' circuit N17 "KITT train rec." (layout study FS:23, :145) | C.3 |
| Keep-alive | A hardware timer on each turnout node that needs a regular pulse from the node firmware. When the pulses stop, it switches off the servo, the lamps and the frog feed, so a hung node goes passive (D-397, J-1) | C.4 |
| KITT LINK | The program on the Pi that the operator looks at: it shows the layout's state, places orders, keeps users and totals, and starts and stops supervised tests. It never opens a serial port itself and is labelled "NOT A SAFETY DEVICE" (main CLAUDE.md:22-26, :75) | A.1, B.4 |
| L1 to L22 (layout rules) | The full-size layout rules of D-522: L1 to L12 confirmed, L13 to L22 proposals. For example L1 no trains over desks (as amended by D-531), L11 every turnout, station, hatch and fixing reachable from a stepladder on open floor, L22 a continuous catch wherever track is over occupied floor. A.3.3 lists all of them. Written without a hyphen; L-1 to L-123 with a hyphen are audit link rows | A.3 |
| Latch | A state that stays set until a person, or a stated condition, resets it. A district latch keeps a tripped district off until a person restores it (D-441) | C.2 |
| Latch, "lined" | A flag on the CSB1 that EX-RAIL reads before moving a train through a turnout. Under D-249 the Pi sets it from the node's sensed point position; no latch means the train waits. A DCC-EX latch never expires on its own, so KITT adds an expiry (D-400) | D.1 |
| Leg | One short move of the train from one stopping place to the next, run as an EX-RAIL routine on the command station | A.2 |
| Listen-only | A CAN mode in which a device receives every frame but never transmits anything, not even an acknowledgement | D.1 |
| MAIN_AUTO, BOOST_AUTO | DCC-EX output modes that invert an output's polarity by themselves on a short, for reversing sections | C.3 |
| MAX_CURRENT | The CSB1 firmware's software trip setting per output (default about 5 A; PA-2) | C.2 |
| Mega 2560 | Arduino Mega 2560 microcontroller board. The hut 0 Mega reads the BD20s and drives EPICAC; each test oval turnout has its own Mega turnout node (D-408, the working assumption until the evaluation this report presents on Q-183 PAQ-4) | A.1 |
| Merge commit | The commit that joins a PR's branch into `main`; `01e24ed` is the merge commit of #92 | B.6 |
| Merge queue | GitHub's queue that tests each approved PR against the newest `main` and merges it in order | B.6 |
| Module | One Python file, for example `occupancy.py` | B.2 |
| MQTT | A network message bus described in older documents (`docs/ARCHITECTURE.md`); not used on `main` | B.2 |
| Net and netlist | A net is a set of pins joined by wires, which are at one voltage; a netlist is the list of every net | B.5 |
| O&M manual | The operation and maintenance manual for the train. Ron's reading of D-564, to confirm: one manual for the test oval and the full layout, with layout-specific sections | B |
| Open collector | An output that can only pull its line to 0 V; a pull-up resistor at the reading board gives the high level, so a broken lead reads high | D.1 |
| PAM | The Pi's login check; admin and developer modes use it through `sudo`, so KITT stores no password | B.4 |
| Passive safe state | The position a machine reaches, and stays in, with all power removed, proven under rated load before any motor run (D-540) | A.2, C.4 |
| PD-1 to PD-5 | The five power districts of the full layout's first-pass plan (names proposed in system-review.md step 4, not in any decision): PD-1 inner loop, PD-2 wellness reversing section, PD-3 station district, PD-4 north straight and U-turn, PD-5 arrival leg and south straight. PD-2 is on the command station, PD-1 and PD-3 on booster 1, PD-4 and PD-5 on booster 2 (SR:3086-3098) | A.5 |
| Phase 1 | The first full-layout build: kitchen and wellness room (D-554) | A.5 |
| Physical possibility | The owner's test (D-527): a link or power path counts only if the hardware as designed can make it, with both ends mating, levels matching, pins free, port counts and current budgets holding and cable lengths suiting the bus, across the whole system at once | A.1, D.3 |
| Pi (Raspberry Pi 5) | The Linux computer that runs KITT's software: KITT LINK, the order queue, the dispatcher and the run service. It decides when the next delivery step may start. It has no authority to move trains and is not a safety device (D-001; main CLAUDE.md:75) | A.1 |
| PN532 | The 13.56 MHz RFID reader board that reads locomotive tags at block ends (D-409) and the cards at BOS-1 | A.2 |
| Port owner | The one Pi program allowed to have a given board's serial port open (D-002) | B.3 |
| Process | One running program | B.3 |
| PROG, MAIN, BOOST | CSB1 output modes: PROG is the programming track output, where decoders are read and written; MAIN is a normal track output; BOOST is a booster output | C.3 |
| Pull request (PR) | A request to merge a branch into `main`, with its review and checks | B.6 |
| RailSync | The wire pair that takes the command station's DCC signal to a booster's input, so the booster's districts get the same commands | A.1 |
| Repository | The version-controlled folder tree that contains all of KITT's code, data and documents: `Kokanee-Integrated-Transport-Team/KITT` | B.2 |
| Rev H, J5 | riley316's station machine control board, revision H (PR #160), one per machine: elevator, fridge, Glacier Station unloader (at least two boards, PA-28, L-68) and wall lift; possibly the hatches (PA-34; Q-155). It has a 24 V input, a J2 motor power switch input, the J6 STOP input, and J5, its serial link to the Pi behind an on-board ISO7742DWR digital isolator (D-333), reached through a USB-to-serial adapter | A.1 |
| Route c | A Pi-independent path that would let EX-RAIL hear "lined" from the CAN bus directly (D-249). The desk check found it is not a product; it would be a KITT-built listener board (D.2.2) | D.2 |
| Service | A process started and restarted by the Pi's service manager (systemd) | B.3 |
| Severity: SAFETY, MAJOR, MINOR | SAFETY: a wrong choice can move a train, a can or a machine where a person can be hurt. MAJOR: a design, purchase or wiring choice the rest of the system depends on. MINOR: low consequence | E |
| Siding | A side track off the main line, for example the loading and unloading sidings | A.2 |
| Signal (operating system) | An operating-system message to a process. SIGINT is what Ctrl-C sends; SIGHUP is sent when a terminal closes. Both run the supervised lap's stop sequence | B.4 |
| Signal head | A model signal beside the track, driven by the turnout node. Trains do not obey it; people do (Q-166 card) | A.4 |
| Sketch | A program for a microcontroller board (Arduino or CSB1) | B.1 |
| Socket | An operating-system channel between programs on the Pi; KITT uses local Unix sockets, never network ones (D-553 (4)) | B.3 |
| SPI, I2C, UART | Short-distance serial links between chips or boards on the same table. SPI and I2C are shared buses with one controller; a UART is a two-wire serial port between two devices | D.1 |
| SSH, mosh, tmux, screen | Tools for working on a computer from another computer (SSH, mosh) or for keeping a terminal session open (tmux, screen). KITT LINK treats any of them as remote and view only (D-497); the Pi runs no SSH server (D-544 (2)); a screen-sharing server also counts as remote (D-496) and is not installed (D-553 (3)) | B.4 |
| Stacked PR | A PR built on another open PR; it merges after it (D-560) | B.5 |
| Station bus | A proposed cable bus (RS-485 or a second CAN segment) for the machines and order stations at full size, on which the Pi transmits (D-501 (3), D-503, PQ-114). Not designed | D.1 |
| Stub module | A stand-in for a module that is not available on the computer running a test (here GTK on Windows), so the rest of the code can run | B.5 |
| systemd | The Pi's service manager: it starts services at boot and restarts them | B.2 |
| Tap | KITT's one-way copy of every serial line, sent by the port owner to KITT LINK | B.3 |
| Test oval | The 4 ft by 8 ft table layout that exists now, with four turnouts T1 to T4; not run since 2026-12-15 (D-215). Older records and documents call it the test track | A.1 |
| `TIOCEXCL` | A Linux setting that makes any further open of a serial port fail while it is set; on `main` only the supervised drive and `prog_reader` set it | B.3 |
| TOML | The plain-text settings format used for KITT's data files | B.2 |
| Track power stop | A latching switch that cuts the CSB1 power and stays off until a person resets it; release cannot restore stored speeds (D-441) | C.2 |
| Trip | The CSB1 switching an output off when its current passes a limit: a software limit (MAX_CURRENT, default about 5 A) and a hardware limit in the DRV8874 (6 A minimum, 10 A typical) (SR:154; PA-1) | C.2 |
| Turnout | A track switch | A.1 |
| Turnout node | The controller beside each turnout: on the test oval one Arduino Mega 2560 per turnout (D-387, D-408 working assumption) with an MCP2515 CAN controller and an ISO1042 isolated CAN transceiver. It throws its turnout on DCC commands, reads its position contacts and foul sensors, switches its frog and lamps, and reports on CAN | A.1 |
| udev | The Linux part that names devices under `/dev` when they are plugged in; D-545's fixed names under `/dev/kitt` need udev rules | B.3 |
| Unit test | A small program that runs one piece of code with known inputs and checks the result | B.6 |
| usbmon | The Linux kernel's passive copy of USB traffic, read by KITT LINK | B.4 |
| USB isolator | Adafruit 2107 board between a Pi USB port and a device. It passes full-speed USB data across an insulation barrier, so a fault on the layout side cannot reach the Pi (D-327). It protects equipment, not people (SR:41; PA-14) | A.1 |
| VBUS | The 5 V supply wire in a USB cable. A lead with VBUS open passes data but not this supply | C.3, D.2 |
| "Wait for stakeholder report" | The card answer defined by D-526: the item needs discussion first, it is not a decision, and Ron's work continues without it. Every such item is in this report as an open question (D-533) | A.1 |
| Worktree | An extra checkout of the repository in its own folder; the KITT LINK icon runs the `run-main` worktree | B.2 |

## List of figures

Figures drawn for this report (folder `fig/` beside this report). Each parses as XML; each has a title, labelled parts and a legend or key; the spatial ones include a "schematic, not to scale" note.

| Figure | File | Shown in |
|---|---|---|
| Figure A1. KITT system overview: every component and link type at one level (test oval and full size, paper only, 2026-12-22) | fig/A1-system-overview.svg | A.1.1 |
| Figure A2. The beer chain in plain steps: from order to pickup and return (paper only, 2026-12-22) | fig/A2-beer-chain.svg | A.2.1 |
| Figure A3. Status map: every KITT component by DECIDED, PROPOSED or NOT DEFINED (test oval and full size, paper only, 2026-12-22) | fig/A3-status-map.svg | A.4.2 |
| Figure B1. The KITT repository on main at 01e24ed: top folders, what each contains, and where it runs | fig/B1-repository-map.svg | B.2 |
| Figure B2. Runtime picture: the programs on the Pi, the boards, how they talk, and the stops that must not depend on the Pi | fig/B2-runtime.svg | B.3 |
| Figure B3. How a code change reaches main: branch, tests, review, the owner's approval at the PR head, and the merge queue | fig/B3-change-process.svg | B.6 |
| Figure C1. The 2026-12-15 fault path as recorded, and where mitigations M1 to M7 break it (M8 to M14 in C.1.5) | fig/C1-incident-path.svg | C.1.3 |
| Figure C2. Test oval power: supplies, ground domains, isolation barriers, the track power stop and the e-stop | fig/C2-power-domains.svg | C.2 |
| Figure C3. KITT fail-safe layers: what acts, whether it works with the Pi offline, and its status | fig/C3-failsafe-layers.svg | C.4.2 |
| Figure D1. Test oval communications as designed: every link with medium, connector, logic level and isolation | fig/D1-links-test-oval.svg | D.1.2 |
| Figure D2. Full-size control buses and runs: length against limit (combined route revision 2, D-554) | fig/D2-links-full-size.svg | D.3.3 |
| Figure D3. Physical connections audit (D-527): verdict of each of the 123 links and power paths, by group | fig/D3-d527-verdicts.svg | D.3.3 |
| Figure E1. Open decisions for the stakeholders, grouped by subsystem (D-525, D-533) | fig/E1-decisions-map.svg | Section E, opening |

Existing figures cited by repository path and not redrawn. Each is copied unchanged into `fig/cited/` beside this report (gap G8). The figure check read each figure's titles, labels and legends against decisions.md to D-575, questions.md and system-review.md (review/stakeholder-report-draft-2026-12-22/rev2/out/fig-cited-log.md): 8 are CURRENT and 6 are OUT OF DATE. CURRENT means no label contradicts a recorded decision or a later design step; OUT OF DATE means at least one label does, and the note says what. Three OUT OF DATE verdicts rest wholly or in part on D-574, which was recorded after the stamp of this draft; they are marked so. No figure was edited; whether to redraw the out-of-date figures or to add caption notes is for Ron to decide. In the text, every citation of an OUT OF DATE figure is followed by "(OUT OF DATE in part, see List of figures)", and every citation of fig9-phase1.svg says that it draws only case (a) of the open Q-190.

| Figure (source path) | Copy | Verdict | Note from the figure check | Cited in |
|---|---|---|---|---|
| main kitt/layouts/oval-4x8/track-plan.svg | fig/cited/main-track-plan.svg | CURRENT | Test oval only: 4 ft by 8 ft table, blocks B1 to B6, turnouts T1 to T4, PROG track, gaps, signals, 22 in radius. Last changed 392c5da (2026-12-10). Block and turnout names match main's occupancy.toml (T1 to T4, block names from map.toml). The "?" label is the PROG state placeholder that KITT LINK recolours live. D-567 JQ-8 (a) renames the command station's districts, not the blocks, so the block names B1 and B2 stay (system-review.md:2072). | A.1.2 |
| review/full-size-layout-study/fig8-combined.svg | fig/cited/fig8-combined.svg | CURRENT | Combined route revision 2 (study 6.3b), last changed 80e0af8 (08:00 UTC (01:00 Vancouver, UTC-7) 2026-12-22) for D-554: wellness route as a reversing section with an auto-reverser, about 34 ft between gaps; W2 opening; catch zones for D-531 and D-532. It shows the 14-turnout maximum build-out of D-554 (3): T-A, T-W, T-L, T-E, T-S, T-J named, plus two turnouts on each of the loading, unloading and two passing sidings, matching the 14 in step4-districts-and-buses.svg. The siding turnouts are not named here (step 4 proposes T-LD1 to T-PS2). It shows the north passing siding that PQ-405 (b) would delete (Q-194, open; Ron advises (b)); under D-569 the report must say that (b) removes a passing place. | A.1.2, A.5.1, E.1.5, Appendix 1 |
| review/full-size-layout-study/fig9-phase1.svg | fig/cited/fig9-phase1.svg | CURRENT | Phase 1 extent matches D-554 (3) and study 6.3c (review/full-size-layout-study-2026-12-22.md:511-532): inner loop, wellness route as a reversing section, loading and unloading sidings, both hatches. Caveat: its legend draws T-W and T-S as "(later)", "laid as a curve until later", which is only case (a), 6 turnouts, of Q-190. Q-190 is open (D-568, 20:42 UTC (13:42 Vancouver, UTC-7)); case (b), 8 turnouts with T-W and T-S fixed and dead, is Ron's advice and the owner's superseded partial lean, and is the case drawn in step4-phase1-wiring.svg. The report caption at A.1.2, A.5.3 and E.1.5 should say the figure shows case (a) only. | A.1.2, A.5.3, E.1.5 |
| review/phase5-steps-3-5/step3-beer-chain-sequence.svg | fig/cited/step3-beer-chain-sequence.svg | **OUT OF DATE** (on D-574, after the stamp) | One point. Step 24 and the footnote say what confirms the pickup after commissioning "not decided (PQ-306)". D-574 (22:11 UTC (15:11 Vancouver, UTC-7), decisions.md:371) settled PQ-306 (a): at full size, unloading (TAKEN) is confirmed on the Pi keyboard placed within sight of the pickup, against Ron's advice (c), a wired CONFIRM button; the keyboard's cable run at full size is UNVERIFIED (D-527, D-574). D-574 is later than the report's state list, which still shows Q-197 open. The rest holds: "not built" Pi links are still not built after #92, #245 and #93 (none adds a station link). Based on main 8f52c19. | A.2.1, E.1.4 |
| review/phase5-steps-3-5/step3-beer-chain-safety.svg | fig/cited/step3-beer-chain-safety.svg | CURRENT | Stage boxes and track-side holds agree with decisions.md: hatches in the reversing section (D-554); Q-181 latch method still open; PQ-301, PQ-303, PQ-304, PQ-305 still open (Q-193); D-506 loading cut-out, D-509 and D-518 e-stops, D-511, D-540. "No Pi program exists for any station link on main 8f52c19" is still true at c5683a6 (D-575; #92, #245, #93 add none). | A.2.1, C.4.1, C.4.2, E.1.4 |
| review/physical-audit/isolation-domains.svg | fig/cited/isolation-domains.svg | CURRENT | As designed for the test oval (audit a3055cc, 06:21 UTC 2026-12-22 (23:21 Vancouver 2026-12-21, UTC-7)). Step 4 reuses these domains for phase 1 (step4-phase1-wiring.svg text: "Isolation domains as the physical audit"). Not drawn: booster 2 at full build-out (a further track domain; by the same reasoning as [T2], joined to the others by wheels across district gaps: inference, not in the audit) and the M-PD2 monitor node (step4-districts-and-buses.svg). "[N] ... shared GST40A12 0 V joins every node" is the as-designed supply; JQ-1 (Q-187, open) and PQ-406 (Q-195, open) may change it to one supply per zone. District names B2, PROG, A1, A2 predate D-567 JQ-8 (a) (rename, for example CS-MAIN, CS-PROG; final names not set). | A.3.2, A.4.1, C.2, C.2.3, D.1.2, E.1.4, Appendix 4 |
| review/physical-audit/power-tree.svg | fig/cited/power-tree.svg | **OUT OF DATE** | Full-size count: "Turnout node box: 4 (oval), 12 (D-528)". D-554 (3) sets 14 turnouts at maximum build-out, and step 4 counts 17 to 22 nodes at full build-out (8 to 11 in phase 1) and 7 GST60A12 supplies (8 to 9 with hut fans) (system-review.md:3043). Booster 2 at full build-out is not drawn. Test-oval content holds: one GST40A12 for four nodes is the as-designed state, with JQ-1 open on Q-187 (40 W against a 58.7 W worst case, system-review.md:2087). E-stop loop "about 56 m (D-528)" is still the full-size figure in step 4 (system-review.md:3215, L-93). District names as in isolation-domains.svg (D-567 JQ-8 (a)). | A.4.1, C.2, D.3.3, E.1.1, Appendix 4 |
| review/physical-audit/data-links.svg | fig/cited/data-links.svg | **OUT OF DATE** | (1) Typical turnout node: "reeds D30, D31". D-567 JQ-4 (a) (20:17 UTC (13:17 Vancouver, UTC-7)) decided the point contacts are microswitches on the tie-bar side of the linkage, not reeds. (2) "D-528 about 60 to 65 m for about 20 nodes" of Cat5e: step 4 gives 64 to 71 m at full build-out on route revision 2, 28 m in phase 1 (step4-districts-and-buses.svg; system-review.md step 4, P5-410). (3) District names B2, PROG, A1, A2 (D-567 JQ-8 (a)). The rest (USB, isolators, CAN, UART, RailSync, proposals) agrees with the audit and later records. | A.4.1, D.1.2, E.1.4, Appendix 4 |
| review/physical-audit/mega-node-pinmap.svg | fig/cited/mega-node-pinmap.svg | **OUT OF DATE** | (1) D30 and D31 "reed to 0 V": D-567 JQ-4 (a) makes the point contacts microswitches (the pins stay normal and reverse contact, system-review.md:1949-1950). (2) D20 SDA and D21 SCL shown free: D-555 (Q-166 PQ-119 (c)) puts a real-time clock module on each node to switch its street lamps, on the Mega's I2C pins (system-review.md:1893); module, address and setting method UNVERIFIED. (3) Item J's later pin table (system-review.md:1926-1968) adds actions not on the figure: about 1 kohm series and a clamp on D30 (J-40), D31 separated from the route relay gate (J-22, PA-19). | A.4.1, D.2.5, D.3.3, D.3.5, E.1.3, Appendix 4 |
| review/physical-audit/csb1-pins.svg | fig/cited/csb1-pins.svg | CURRENT | Board and header facts from DCC-EX/EX-CSB1 KiCad 1551b3c and CommandStation-EX v5.6.6; radios off by config agrees with D-553 (1). It shows test-oval use (command station J101 B2 MAIN, J103 PROG; booster A1, A2; RailSync from B2). Step 4's full-size proposal differs: CS A RailSync feed only, CS B PD-2 in MAIN_AUTO for the reversing section (PQ-401, Q-194 open). District names as in isolation-domains.svg (D-567 JQ-8 (a)). | A.4.1, D.3.3, D.3.5, E.1.1, Appendix 4 |
| review/phase5-steps-3-5/step4-phase1-wiring.svg | fig/cited/step4-phase1-wiring.svg | CURRENT | Written 20:34 UTC (13:34 Vancouver, UTC-7), after D-566 and D-567, before D-568. Draws T-W and T-S as turnouts with the later route stopped and labels it "Q-190 open; Ron's advice", which agrees with D-568. Radios off (D-553), reversing section gaps G1 and G2 (D-554; G1 position UNVERIFIED, U-422). It puts the turnout nodes on booster outputs, which departs from D-567 JQ-8 (a); the report already states this departure (rev2/parts/A.md:634, A.md:712, C.md:367). | A.5.3 |
| review/phase5-steps-3-5/step4-districts-and-buses.svg | fig/cited/step4-districts-and-buses.svg | CURRENT | Route revision 2 at the 14-turnout build-out (D-554); feeders "20 AWG or heavier, D-566"; phase 1 "6 or 8 turnouts (Q-190)" (agrees with D-568); booster 2 and a spare booster for D-501 growth "not counted". "All 14 turnouts on booster outputs ... (J-7; Q-188)": Q-188 was answered (D-567) and JQ-8 (a) puts turnout blocks on the main district; the departure is stated in the report (A.md:634, A.md:712, C.md:367). PQ-401 to PQ-406 shown as proposals, open on Q-194 and Q-195. | A.5.4, D.2.3, D.3.3, E.1.1 |
| review/phase5-steps-3-5/step5-kitt-link-roles.svg | fig/cited/step5-kitt-link-roles.svg | **OUT OF DATE** (in part on D-574, after the stamp) | Drawn from main 8f52c19. Since then #92 merged as 01e24ed (D-570; DCC packets on the Cirkitt scope) and #93 as c5683a6 (D-575; the Cirkitt Designer LIVE panel, read only, which shows track current and health from KITT LINK's link data, review/pr93-245-review-2026-12-22.md:59). The Cirkitt Designer box shows neither. D-574 decided PQ-501 (a) (e-stop states shown on KITT LINK, indication only) and PQ-504 (a) (C49 developer gate built now); both not built, so "KITT LINK sees none of these states today" and "the D-217 developer gate is not built" still hold today, but the figure does not show them as decided. | B.3, E.1.6 |
| review/phase5-steps-3-5/step5-operator-day.svg | fig/cited/step5-operator-day.svg | **OUT OF DATE** (on D-574, after the stamp) | One point. Step 6b gives "KITT LINK: nothing about the e-stop itself (P5-504, PQ-501)" as open; D-574 decided PQ-501 (a) (indication only, station states from each Rev H J6 over J5, status contacts on the master stop and the track power stop, never a stop path through the Pi, D-509). Not built, so the state on main is unchanged; the figure's "decided, not built" category now applies. Step 5 "Person types TAKEN at the pickup (D-511)" agrees with D-574 PQ-306 (a). Step 4 "who watches the train (PQ-502)" is still open (Q-196). | E.1.6 |

## Appendix 1. Component register (from A.4.3)

This appendix holds the full component register summarised in A.4.3. Status words are defined in A.4.2; the items with status NOT DEFINED are listed in one place in A.4.5.

One row per component or design item shown in Figure A1, grouped as in Figure A1. The basis column gives the decision, finding or card the status rests on; the last column gives what is still open.

**Command and track power**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-01 | EX-CSB1 command station | DECIDED | D-384, D-402, D-440; P-10 | Arrival of the replacement boards not recorded in the sources read (UNVERIFIED); KITT build flashed later (D-553 (2)) |
| SA-02 | EX-CSB1 booster 1 | DECIDED | D-440; P-11 | No KITT booster script; trip not latched, reported or restored (P5-110). Expansion: two districts per board at MAX_CURRENT 2250 mA or less per output (PA-2); every booster district added for growth inherits P5-110 until it is fixed (C.3.4) |
| SA-03 | Booster scheme at full size | PROPOSED | P5-406, P5-407; PQ-402 on Q-195 | CSB1 boosters, 8874 shields or a commercial booster. Expansion: phase 1 uses all four outputs of two CSB1 and full build-out all six of three; D-501 growth needs a fourth CSB1 or an 8874 shield (system-review.md:3102); a booster above 5 A halves the BD20 turns (P5-407). A.5.7 |
| SA-04 | CSB1 DC supplies (floating) | NOT DEFINED | P-13; P5-19; PA-2 | Model, voltage (14 to 16 V advised) and rating not chosen |
| SA-05 | RailSync source output | PROPOSED | D-412; PQ-111 on Q-164; PAQ-2 on Q-183 | Dedicated output or shared with PD-1 |
| SA-06 | Reversing method, wellness route | PROPOSED | D-554; P5-401, P5-402; PQ-401 on Q-194 | MAIN_AUTO output, BOOST_AUTO, or a separate board; bench gate. Expansion: under PQ-401 (a) both command station outputs are in use (A RailSync, B PD-2), so the programming track needs a changeover (P5-413) and a second reversing section would need a booster output or a separate reverser board (E.1.1, Ron's reading, UNVERIFIED) |
| SA-07 | Booster trip latch and restore | NOT DEFINED | D-441; P5-110; PQ-104 on Q-164 | Nothing latches, reports or restores a booster trip |
| SA-08 | District presence detectors (CSB1 side) | NOT DEFINED | D-440; P-14; P5-32 | 6N137 per district required; no 5 V source; not on any BOM |
| SA-09 | PROG changeover switch | NOT DEFINED | P5-413; U-417 | Part, DC rating, break-before-make |
| SA-10 | District buses PD-1 to PD-5 | PROPOSED | Step 4 (system-review.md:3086) | 14 AWG unbranched runs; rail resistance UNVERIFIED. Expansion: runs of 12 to 31 m leave a wide coin-test margin, and a 41 m single run (0.68 ohm) still passes at 4.5 A (system-review.md:3104); each added district is one more unbranched run with its taps at the far end (P5-403) |
| SA-11 | Feeders 20 AWG or heavier | DECIDED | D-566 (20 AWG accepted where the check shows WARN, against Ron's advice of 18 AWG) | Real rating from the maker's datasheet (UNVERIFIED) |
| SA-12 | Track: code 100, 22 in radius, SL-E88/89 | DECIDED | D-541 (1), (4), (5); J-39 | Track brand not recorded; expansion gaps (U-424) |
| SA-95 | Track terminal blocks at each CSB1 output | PROPOSED | PA-23; step 4 (TB-1 to TB-3 in phase 1) | CSB1 terminals take 16 to 28 AWG; 14 AWG bus lands on a terminal block. Expansion: TB-1 to TB-5 at full build-out, one per district output (system-review.md:3236); each added district adds one, in the enclosure |
| SA-96 | Insulated gaps; G1 and G2 positions | PROPOSED | D-214 (double gaps at block boundaries); U-422 | G1 does not fit south of the north duct band on the layout study's Figure 8, review/full-size-layout-study/fig8-combined.svg (UNVERIFIED) |

**Turnout nodes and other node boards**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-13 | Mega 2560 + KS0006, test oval | DECIDED | D-408 (working assumption) | KS0002 regulator and switch-over UNVERIFIED |
| SA-14 | Full-size board: Mega or Nano, per turnout or pair | PROPOSED | D-539; Q-183 (PAQ-4); JQ-17, JQ-18 | Owner choice after this report. Expansion: the Mega leaves 15 to 19 pins spare per node; the Nano R4 leaves none; a per-turnout controller adds turnouts one box at a time (E.1.3) |
| SA-15 | CAN interface MCP2515, ISO1042, R1SX | DECIDED | D-397, D-408; P-17 to P-19 | RESET RC and isolated-side preload (J-21); isolated supply choice JQ-16 open on Q-189 (Ron: (a), R1SX with preload). Expansion: the chain allows 300 m less 6 m per node; about 64 to 71 m is installed for 17 to 22 nodes at full build-out against 168 to 198 m allowed (system-review.md:3206; P5-410). The node id straps may allow fewer ids than 17 to 22 nodes (D.2.5, encoding not stated) |
| SA-16 | CAN gateway SH-C30G, listen-only | DECIDED | D-400; P-6 | USB current and isolation rating not published |
| SA-17 | DCC tap 6N137 from own district | DECIDED | D-412; P-24 | Pull-up value not drawn (P-24) |
| SA-18 | Node 12 V supply | PROPOSED | J-10; Q-187 (JQ-1); PQ-406 on Q-195 | GST60A12 count and where the supplies sit. Expansion: two worst-case nodes per GST60A12 on a shared 14 AWG run beyond about 15 m; 7 supplies (8 to 9 with hut fans) at full build-out (P5-409); each added supply adds GFCI leakage (P5-415) |
| SA-19 | Servo supply and keep-alive switch | NOT DEFINED | PA-3; J-1, J-5; Q-187 (JQ-2) | 2N7000 cannot switch the servo; no servo regulator chosen |
| SA-20 | Brown-out protection | NOT DEFINED | J-2; JQ-3 on Q-187 | Method not chosen |
| SA-21 | Point contacts: microswitches | DECIDED | D-395; D-567 (JQ-4 (a)) | Part number and mounting detail |
| SA-22 | Frog relays G2R-1-E | PROPOSED | D-541 (7); J-38; Q-178 part 7 | Contact rating against a 6 to 10 A short |
| SA-23 | IR foul sensors TSSP4038, TSAL6200 | DECIDED | D-416; P-22, P-23 | Per-beam gating (P5-113) |
| SA-24 | Lamp drivers TBD62083APG | DECIDED | D-408; P-28 (MAX7219 evaluated, item K) | Pin data from search only (UNVERIFIED); KQ-1 open on Q-165 (Ron: (a), keep the TBD62083APG) |
| SA-25 | Real-time clock for street lamps | DECIDED | D-555 | Module, address and setting method UNVERIFIED |
| SA-26 | Huts, one per node | DECIDED | D-250, D-246 | Bought after all phases; fit of the item J node UNVERIFIED (P5-412) |
| SA-27 | Monitor nodes M-PD2, M-PD1 | PROPOSED | P5-403; PQ-403 on Q-194 | Prove the reversing district (and PD-1 with 6 turnouts) live. Expansion: every district added without a turnout node needs its own monitor node, one more CAN node and about 5.2 W (E.1.1, PQ-403) |
| SA-93 | Hut 0 Mega (test oval only) | DECIDED | D-408, D-248 | Stays on USB to the Pi behind its D-327 isolator; supply choice decides the isolator load (PA-43) |
| SA-94 | CAN terminators, 120 ohm, two ends only | DECIDED | D-397 (3) | Gateway terminator switching not described by the maker (PA-44). Expansion: the E1 end is fixed; the chain is extended only at its far end and the far terminator moves to the new last node at each stage (P5-410) |

**Detection and RFID**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-28 | NCE BD20, one per block | DECIDED | D-213; P-25 | 10 in phase 1, 20 at full build-out. Expansion: 4 turns only on outputs of 5 A or less; 2 turns above 5 A miss a single resistor-wheelset car (P5-407), so added districts stay on 5 A outputs |
| SA-29 | Which board reads each BD20 | PROPOSED | D-541 (6); PQ-115 on Q-163 | Hut 0 Mega or turnout Mega; monitor node at full size |
| SA-30 | PN532 V3 readers, 13.56 MHz | DECIDED | D-409, D-446; D-547 (bench lot first) | Clone boards against the Elechouse V3 (UNVERIFIED) |
| SA-31 | Reader wiring on the oval nodes | PROPOSED | PQ-110 on Q-165; Q-189 (JQ-9, JQ-13) | HSU, pull-ups, reach about 1 m (UNVERIFIED). Expansion: HSU caps each Mega at three readers (every spare UART used), so more readers mean more nodes (D.2.6) |
| SA-32 | Full-size readers and reader nodes | NOT DEFINED | PQ-112 on Q-167 (D-547); JQ-10 | Count 5 to 20 in phase 1; board and position. Expansion: 10 to 40 readers at full build-out (system-review.md:3042); reader nodes grow at the chain's far end, 6 m of CAN allowance each (D.2.6; P5-410) |
| SA-33 | Stop-spot beams via a siding node | DECIDED | D-517 DR3 (a); D-416 | Siding node not designed |
| SA-34 | Stop-beam path to a CSB1 input | NOT DEFINED | P5-301; BC-301; PQ-305 on Q-193 | 6 to 8 inputs against about 5 free pins; no isolation. Expansion: the CSB1 header pins do not grow with the layout; relay cut-outs or an expander on an isolated input board take added inputs (D.2.8; U-302 UNVERIFIED) |
| SA-35 | Block lights 2 to 4 data at full size | NOT DEFINED | P5-420; PQ-408 on Q-195 | Pi cannot send on the CAN chain (D-400 (2)). Expansion: under PQ-408 (a) DCC traffic for more than 20 blocks is not computed (UNVERIFIED); the address plan should reserve addresses for added blocks (D.2.9) |
| SA-36 | Car-present check at the elevator top | NOT DEFINED | P5-302; BC-304; PQ-303 on Q-193 | Input only with the JP3 change or another board |

**Stations and machines**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-37 | BOS-1 perfboard station | DECIDED | D-311; PR #189; P-41 | Not tested with the Pi; no Pi-side owner |
| SA-38 | BOS-1 board v1 (design approved, D-311) | NOT DEFINED | D-311 (v1.1 design approved, not ordered); PA-33 | Design approved but not physically possible as drawn: sockets mirrored, cannot run behind its isolator (PA-33, audited on the PR #189 pcb_v1 files; that these are the v1.1 revision is UNVERIFIED); a corrected board is NOT DEFINED |
| SA-39 | Fridge and can release (Rev H board 2) | DECIDED | D-437; D-377 | Detailed design approved; fridge unit, relay box, refrigerant open (P-44, PA-12, PA-37) |
| SA-40 | Beer elevator (Rev H board 1) | DECIDED | D-333, D-530; P-43 | Firmware stops on link loss not written (P5-13, P5-102) |
| SA-41 | Rev H J5 and J3 share one connector part | PROPOSED | PA-6; PAQ-7 on Q-180 (D-551) | Production state not confirmed by riley316 |
| SA-42 | Glacier Station unloader | DECIDED | D-426, D-480, D-511; P-45 | Passive opening mechanism (D-540) not designed |
| SA-43 | Glacier Station second board | NOT DEFINED | PA-28; BC-310; P5-309 | 8 inputs needed on a 5-input board; tower holds one. Expansion: with this board the chain uses 7 of the 10 Rev H boards approved (BC-310; D-530, order not confirmed by riley316), leaving 3 (computed) for added stations, lifts or hatches; each added board needs a hub port, a J5 adapter, its own 24 V and e-stop contacts (BC-310) |
| SA-44 | Wall lift and pickup (Rev H board 4) | DECIDED | D-426, D-427, D-524; P-46 | Not integrated until fully tested |
| SA-45 | Wall lift hold and hand-clear sensor | NOT DEFINED | P5-303; PQ-304 on Q-193; I-15 | Brake or self-locking stage; S6 fails clear |
| SA-46 | Wellness room hatches 1 and 2 | NOT DEFINED | D-502 (R-wall-hatch); P-47 | Command path, power-loss state, board |
| SA-47 | Loading cut-out relay and its drive (D-506) | NOT DEFINED | D-506; P-48, L-67, L-94, PA-8; BC-306 | Cut-out decided; relay, coil supply, second pole and welded-contact detection not chosen; drive from the elevator bottom switch not possible as drawn (L-67) and a common cause with IN1 (PA-8) |
| SA-48 | Unloading siding cut-out | PROPOSED | PQ-301 on Q-193; BC-307 | Plates contact, pickup key switch, ES2 contact in series |
| SA-49 | Can retention on the car | NOT DEFINED | P5-302 | Not designed |
| SA-50 | L22 derailment catch | NOT DEFINED | D-531, D-532; study rule L22 | Required over desks, kitchen island, lounge, pool table; design open |
| SA-51 | Beer train loco 6313 | DECIDED | D-517 (DR9: 3176 not yet) | Train length not recorded (P5-404) |
| SA-97 | Cable route into the wellness room | NOT DEFINED | PA-38; PAQ-8 on Q-184 | ES5, hatch devices, WR2 feeders and BD20 sense; no route other than the hatch frames (L19) |

**Pi and its links**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-52 | Raspberry Pi 5 16 GB, M.2 HAT+, 27 W | DECIDED | D-401; P-1 to P-3 | Total 5 A sum with the reused SSD UNVERIFIED |
| SA-53 | USB isolators, four | DECIDED | D-327, D-400 (3), D-503, D-520; P-4 | Not procured; records name the wrong chip (PA-14). Expansion: each BOS unit added on USB needs its own isolator (D-503; D.2.7) |
| SA-54 | Self-powered hub H1, 7 ports or more | PROPOSED | PA-15; L-5 | Model not chosen. Expansion: 9 to 12 USB devices for four Pi ports (PA-15); H1 takes 7 to 10 devices with 7 Rev H boards (U-318), so the port count chosen sets how many stations can be added on USB (D.2.7) |
| SA-55 | USB-to-serial adapters, FTDI or CP2102N | DECIDED | D-545; P-7 | Model not chosen; J5 and BOS-1 wired differently |
| SA-56 | Full-size machine links (H2 or station bus) | NOT DEFINED | PA-16; PAQ-6 on Q-184 | Stations 7.7 to 10.9 m from E1. Expansion: one passive USB segment is about 5 m (U-18); the station bus (PAQ-6 (c)) has room for more stations and BOS units on one cable (D.2.7) |
| SA-57 | BOS-1 by CAN or Cat cable | NOT DEFINED | D-501 (3); PQ-114 (after Phase 5) | Station bus not chosen. Expansion: the layout study asks for a raceway route along the track for the station bus and the e-stop loop (study section 8 item 7, study:761) |
| SA-58 | Network: Wi-Fi client, no SSH, firewall | DECIDED | D-544; D-553 (3), (4) | Firewall rules to be written; no remote viewing (D-553 (3)); no service on the Pi accepts network connections (D-553 (4), Ron's reading, to confirm) |
| SA-59 | Keyboard wired, Bluetooth off | PROPOSED | PQ-118 on Q-162 (D-544) | Owner choice after this report |
| SA-60 | Link spec per machine and BOS-1 | NOT DEFINED | D-545 (2) requires them | None written |
| SA-61 | Camera stream from the train | NOT DEFINED | P5-111 | Implies a radio link; no decision covers it |

**Enclosures**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-62 | Control enclosure contents | PROPOSED | Step 4 proposal (system-review.md:3236); FSL section 10 | Not put to the owner; layout inside the box not drawn. Expansion: at full build-out it holds three CSB1 with supplies, terminal blocks TB-1 to TB-5, possibly 7 to 9 node supplies and a UPS; heat, ventilation and front access are open (system-review.md:3236); spare space for added boosters, supplies and isolators is not sized (C.3.3; E.1.5, UNVERIFIED) |
| SA-63 | Enclosure position E1, E2 or E3 | PROPOSED | D-543 on Q-170; study 6.7 | Owner choice after this report. Expansion: E1 keeps track feeds short both ways; E2 shortens the machine links and lengthens the district runs by about 7 to 8 m; E3 the reverse (study 6.7) |
| SA-64 | KITT LINK screen position T1 to T4 | PROPOSED | D-543 on Q-170; study 6.7 | Owner choice after this report |
| SA-65 | Enclosure heat and ventilation | NOT DEFINED | FSL:393-394; FS:663-664 | Not designed |
| SA-66 | Test oval track boxes | DECIDED | D-456 | One box beside each turnout |

**Power supplies**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-67 | Rev H 24 V supplies, one per board | NOT DEFINED | P-37; D-426, D-427 | Rating follows the motor current, not chosen |
| SA-68 | BOS-1 5 V supply | NOT DEFINED | P-41 | Model not recorded |
| SA-69 | GFCI devices and arrangement | PROPOSED | D-451; L7; Q-129 | Count and type open (owner flexible on the count, D-522). Expansion: 7 to 9 GST supplies alone may leak about 2.6 to 3.4 mA against a Class A trip of about 4 to 6 mA (P5-415, UNVERIFIED); the leakage register sets when a further device is needed (C.3.5) |
| SA-70 | Switched power bar | NOT DEFINED | P-52 | Not chosen |
| SA-71 | Receptacles at enclosure and stations | NOT DEFINED | P5-415, P5-419; D-542 | From the panel schedule and the electrician. Expansion: the study advises a K receptacle near the west end of the open band for Phase II (study section 8 item 5, study:756); D-542 keeps receptacle changes out of the fit-out for now |
| SA-72 | UPS for the Pi (optional) | NOT DEFINED | FSL:353-354 | Not chosen |
| SA-98 | Fridge 120 V relay box | NOT DEFINED | P-44; PA-37; Q-129 | Not chosen; GFCI and outlet open |

**E-stops and stops**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-73 | Station e-stops ES1 to ES5 (ES6, ES7) | DECIDED | D-509, D-518; study 6.6 | Heads and contacts not chosen. Expansion: the loop is about 30 m in phase 1 and about 56 m at full build-out (system-review.md:3215; L-93); a longer route needs more route e-stops within reach (L5; B.9) |
| SA-74 | Master e-stop | DECIDED | D-509 | Drops track and station power |
| SA-75 | Master stop latch method | NOT DEFINED | PA-1; PAQ-1 on Q-181 | Does not latch as drawn. Expansion: one DC contact per CSB1 J201 lead, two in phase 1 and three at full build-out (P5-414); a relay with a spare DC pole leaves room for a fourth CSB1 (C.3.1) |
| SA-76 | E-stop loop and station relays | PROPOSED | PA-30; L-93 | One relay per station, contacts into J2 and J6. Expansion: the loop is about 30 m in phase 1 and about 56 m of cable (112 m of conductor) at full build-out (system-review.md:3215; L-93); each added station adds a relay and its loop contacts (PA-30) |
| SA-77 | Master stop and the 12 V node supplies | PROPOSED | PQ-404 on Q-194 | Nodes stay powered, or drop with the stop. Expansion: under (b) the master needs one more contact per added supply; under (a) growth adds nothing to the master (C.3.6) |
| SA-78 | Latching track power stop | NOT DEFINED | D-441; PA-1, P5-2 | Decided; design open |
| SA-79 | Pi-alive expiry in EX-RAIL | DECIDED | D-441 | Not built |
| SA-80 | Passive safe state rule | DECIDED | D-540 | Proven with power removed before any motor run |
| SA-81 | Brake, spring or counterweight per machine | NOT DEFINED | D-540; PA-4 | Only riley316's plate study exists |
| SA-82 | Welded-contact detection on relays | NOT DEFINED | BC-306, BC-307; U-308 | Force-guided relay or read-back; UNVERIFIED |

**Software (state on main 01e24ed)**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-83 | KITT LINK viewer and front desk | DECIDED | system-review.md:3646; U-12 | Nine Phase 2 safety fixes not on main (P5-503). On main the System page's track:main text shows a stale current as current, and link_system.py:350, :397 read a negative age as OK (review/pr93-245-review-2026-12-22.md:53; follow-up item, handoff/ron.md:128). Expansion: it knows two links today (system-review.md:3638); B.9 (PQ-503) asks for a link registry read from data, so added stations and BOS units need a data change, not a code change |
| SA-84 | Cirkitt design and check tool | DECIDED | D-537; system-review.md:3759 | Reads the pre-fault model; D-527 checks not built (P5-511); Cirkitt SAFETY PRs #242 (S58), #244 (S59), #250 (S61) open, each ready for the owner's approval at its head (388ef24, 08a9ec9, 0425bd6; handoff/ron.md:127; still open on GitHub at 22:13 UTC (15:13 Vancouver, UTC-7)); #93 (LIVE panel) approved at 0a186a8 (D-573) and merged at 22:09:18 UTC (15:09 Vancouver, UTC-7) (GitHub) (A.4.4) |
| SA-85 | EX-RAIL leg routes and booster script | NOT DEFINED | BDR:144-151; P5-110 | Not written |
| SA-86 | Dispatcher (dry run only) | DECIDED | docs/dispatch-design.md:3 | Not armed |
| SA-87 | Run service | PROPOSED | BDR:150 (#196, D-455) | Designed in BDR; not built |
| SA-88 | Pi owners for station and BOS-1 links | NOT DEFINED | P5-102; D-545 | None exist |
| SA-89 | Turnout node firmware | NOT DEFINED | item J; D-395, D-409 | None on main. Expansion: the node id check uses four straps on A8 to A11 (J-6); if binary-coded they give 16 ids, fewer than 17 to 22 nodes (computed; encoding not stated, UNVERIFIED), so the link spec should reserve strap pins for the full count plus growth (D.2.5) |
| SA-90 | Elevator (Rev G) and BOS-1 firmware (PR #189) | PROPOSED | PR #189 head 681375a | Open PR at 681375a; the elevator firmware is written for Rev G and no Rev H firmware exists; it homes at power-up (PA-5) and can be built with the local STOP ignored (P5-304) |
| SA-91 | Fridge, unloader, wall lift firmware | NOT DEFINED | P5-42 | None for Rev H; the old fridge draft on main names Wi-Fi and fails unsafe |
| SA-92 | Occupancy engine as its own service | PROPOSED | P5-107, P5-509 | Runs inside the viewer today |
| SA-99 | Web ordering app | NOT DEFINED | D-501 (1) (later) | Not designed; must meet D-553 (4): no service on the Pi accepts network connections |
| SA-100 | Supervised lap and drive (port owners) | DECIDED | D-317, D-323, D-302, D-481 | Code on main; no lap or drive until the B5 and B6 shorts are fixed and the lap gates are met |
| SA-101 | Hut 0 Mega firmware (kitt_mega) | DECIDED | D-248, D-429 | Code on main; flashing needs the owner's yes and a saved backup (D-248) |
| SA-102 | Programming track reader (prog_reader) | DECIDED | D-432, D-472 | Code on main; leaves the port alone while a supervised drive runs (D-472) |

## Appendix 2. Every link and power path, with its verdict (from D.3.4)

This appendix holds the full link and power path table summarised in D.3.4. The method and the counts are in D.3.2 and D.3.3; what must be checked on parts before any purchase is in D.3.5; the parts themselves are in Appendix 4.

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

## Appendix 3. Code excerpts: the safety ideas in the code (from B.7)

This appendix holds the code excerpts summarised in B.7.

**O&M: shared** (the ideas); the line numbers are for `main` at `01e24ed` (the same as at `8f52c19` for every file quoted).

Each excerpt is copied from `main`. Python reads top to bottom; `#` starts a comment; text in triple quotes at the top of a function is its description.

**Excerpt 1. A stale or doubtful occupancy report makes every block UNKNOWN.** `services/pi_services/link_occupancy.py:137-145`

```python
    report = oc.report_from_dict(raw)
    if report is None:
        return None, f"{REPORT_FILE} is damaged"
    age, why = report_age(raw, now)
    if age is not None and age > REPORT_STALE_S:
        why = f"KITT LINK's occupancy report is {age:.0f} s old"
    if why:
        return blind(report, why), f"{why}: every block counts as UNKNOWN"
    return report, ""
```

What it shows: a reader of the shared file (the Throttle window) checks the report's age against `REPORT_STALE_S` (10 s, `:62`), its boot id and its time stamps. If any check fails, `blind()` returns the report with every block UNKNOWN and every train's location unknown, keeping the HALT (`:148-152`). UNKNOWN counts as occupied (D-001), so a stopped or frozen KITT LINK can only make the Throttle refuse more. Open gap: a missing or damaged file returns no report at all (`:133-139`), and the Throttle then still falls back to last-seen FREE until S47 lands (P5-503, P5-509).

**Excerpt 2. A block with no proof is UNKNOWN, never CLEAR.** `services/pi_services/occupancy.py:1156-1166`

```python
            elif det is not None:
                why = (f"detector {det.sensor}: no reading yet" if reading is None
                       else f"detector {det.sensor}: no reading for {self.now - reading[1]:.0f} s (stale)")
                blocks[block] = BlockReport(block, UNKNOWN, UNKNOWN, why)
            elif block in self.s.baseline and not lost_moving:
                blocks[block] = BlockReport(block, CLEAR, LOGIC, self.s.baseline[block])
            else:
                why = "no detector, and not proven clear"
                if lost_moving:
                    why += f" ({', '.join(tr.key for tr in lost_moving)} may be moving and KITT does not know where)"
                blocks[block] = BlockReport(block, UNKNOWN, UNKNOWN, why)
```

What it shows: a block whose detector has not reported, or has gone stale, is UNKNOWN. A block with no detector is CLEAR only when it was proven clear earlier and no lost train may be moving; otherwise UNKNOWN, with the reason in words. The module's rules start with "Never guess" (`occupancy.py:4-8`).

**Excerpt 3. One owner per serial port.** `services/pi_services/dccex_serial.py:222-228`

```python
        fd = os.open(self._path, os.O_RDWR | os.O_NOCTTY | os.O_NONBLOCK)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            if self._exclusive:
                # flock only stops programs that also flock (KITT's). A browser's Web Serial does not;
                # exclusive mode makes its open fail with EBUSY instead of sharing the byte stream.
                fcntl.ioctl(fd, termios.TIOCEXCL)
```

What it shows: the CSB1 transport takes an exclusive, non-blocking lock as soon as it opens the port; if another KITT program has the lock, the open fails at once. The exclusive mode (`TIOCEXCL`) also refuses programs that do not use the lock, but only when the caller asks for it (`exclusive=True`; the default is off, `dccex_serial.py:175`). The supervised drive and `prog_reader` ask for it; the supervised lap and the dispatcher do not (B.3.3). The transport opens nothing unless it was armed on purpose (`dccex_serial.py:205-208`: "serial transport not armed").

**Excerpt 4. A remote session is view only.** `services/pi_services/kitt_admin.py:265-276`

```python
    def may_output(self, what: str, now: Optional[float] = None) -> str:
        """"" if ``what`` may go ahead, else the refusal text naming D-497. Asks ``remote()`` every time
        (forced), in every mode. Every path that sends to the layout or changes state (train control,
        turnouts, servos, orders, MUTE, HALT acknowledgements, blocks confirmed by eye, requeues, restores,
        and any new path) must call it first. Stops never call it (D-495)."""
        reason = self.check_remote(now, force=True)
        if not reason:
            return ""
        self.audit("output_refused", what=what, reason=reason)    # not strict: nothing changed
        return (f"Refused: {what}. This KITT LINK session is remote ({reason}), so it is view only in every "
                "mode (D-497): no train control, turnout or servo moves, orders, MUTE, HALT acknowledgements, "
                "blocks confirmed by eye, requeues or restores. Every stop still works (D-495).")
```

What it shows: every output path asks this function first; it re-checks whether the session is remote each time, logs each refusal, and returns the refusal text. Stops never call it, so a stop always works.

**Excerpt 5. Live runs are refused in code until their conditions are recorded.** `services/pi_services/lap_scheduler.py:677-678` and `:684-693`

```python
LIVE_LAP_REFUSED = True
LIVE_DRIVE_REFUSED = True

def live_run_refusal(args) -> Optional[str]:
    """Why this live supervised lap or drive is refused, or None. Checked before any port is opened.
    A run with --simulate opens nothing and is not refused here (--simulate without --drive is refused later)."""
    if getattr(args, "simulate", False):
        return None
    if getattr(args, "drive", False):
        if not LIVE_DRIVE_REFUSED:
            return None
        return (f"the live supervised drive is refused under {_SOUTH_STRAIGHT}. --drive --simulate still runs. "
                "Nothing was opened or sent")
```

What it shows: the flags change only by a PR the owner approves at its head, the lap once lined confirmation (D-249) is built and the B5/B6 shorts fix is recorded, the drive once the shorts fix is recorded and the drive checklist names T1 to T4 (S62) (`lap_scheduler.py:672-676`; D-302, D-323). The excerpt shows the drive branch; the lap refusal follows at `:694-697`. The check runs before any port is opened (`:704`).

**Excerpt 6. Cirkitt names what it is missing.** `services/pi_services/cirkitt_checks.py:275-286`

```python
    if missing:
        return Result(subject, "short at the far end", CANNOT, "Needs gauge, length, voltage and trip current.",
                      missing)
    amps = volts / _loop_ohm(link)
    text = (f"a short at the far end would draw about {_amps(amps)} through the wire alone, "
            f"against a {_amps(e.trip_a)} trip (wiring only: rail and joiners not included)")
    if amps >= SHORT_MARGIN * e.trip_a:
        return Result(subject, "short at the far end", OK, text)
    if amps >= e.trip_a:
        return Result(subject, "short at the far end", WARN,
                      text + f": under {SHORT_MARGIN:g} x the trip current. Do the quarter test there.")
    return Result(subject, "short at the far end", FAIL, text + ": a short there may never trip the booster.")
```

What it shows: the "quarter test" prediction. With any of gauge, length, voltage or trip current missing, the result is CANNOT CHECK with the missing facts listed. Otherwise the predicted short current through the wire alone is compared with the trip current: at least 2 x (`SHORT_MARGIN`, `:47`) is OK, between 1 x and 2 x is WARN, below the trip current is FAIL. The real short current is lower (rail, joiners, supply sag), which is why the margin is 2 x (`:261-263`). This is the value Q-192 is about.

**Excerpt 7. A test that reads the code to keep Cirkitt a viewer.** `tests/unit/test_cirkitt_checks.py:307-316`

```python
    def test_every_cirkitt_module_is_checked(self) -> None:
        # A new cirkitt_*.py must be added to MODULES, or it would skip the static and launch checks.
        on_disk = {p.name for p in tlm.PI.glob("cirkitt_*.py")}
        self.assertTrue(on_disk)
        self.assertLessEqual(on_disk, set(self.MODULES))

    def test_no_process_starts(self) -> None:
        starts = {(name, fn, func) for name in self.MODULES for fn, func, _ in self.calls(name)
                  if self.LST.last_name(func) in self.LST.STARTERS or func in self.LST.QUALIFIED}
        self.assertEqual(starts, set())
```

What it shows: the test parses each Cirkitt source file and fails if any of them starts a program; a sibling test fails on signals (`:318-321`), and the static tests (inherited from `tests/unit/test_link_monitor.py:446-505` by the class at `:279`) fail on serial, pty or fcntl imports, on transport and lamp write-path names, and on any open of a device. A new Cirkitt file that is not on the list fails the first test, so it cannot skip the checks; #92 added `cirkitt_dcc.py` to the list (`:284`).

**Excerpt 8. The tap never blocks the program that stops the train.** `services/pi_services/link_tap.py:8-12`

```
Rules this module keeps, because it sits beside the code that stops the train:
- ``emit`` never blocks: the socket is non-blocking and nothing waits for the monitor.
- ``emit`` never raises: every ``Exception`` is swallowed (``KeyboardInterrupt`` is not, so Ctrl-C
  still reaches the stop sequence).
- ``emit`` never changes what the transport does. If nobody listens, the datagram is dropped.
```

What it shows: KITT LINK's view of the links can never slow or stop the port owner; a closed or hung KITT LINK only loses its copy of the traffic.

## Appendix 4. Physical audit: every part, its power input and data ports (D-527)

This appendix reproduces the parts table of the physical connections audit, so that each part's power input and data ports can be read in the report itself (D-527 (3); gap G2). The rule is D-527, physical possibility first: no option is put as workable unless its power input and data ports are verified from datasheets or the part; anything not read from the maker or measured is marked UNVERIFIED with the check it needs. The audit covers 64 parts (P-1 to P-64) and 123 links and power paths (L-1 to L-123) (system-review.md:1279, D.3.3). The verdict for each link and power path is in Appendix 2 (the D.3.4 table); a part row has no verdict of its own, so the Verdict or status column gives the audit's notes, including its UNVERIFIED marks. The audit is a desk audit only: nothing was bought, built, wired or powered (system-review.md:1293).

Source: system-review.md:1314-1420 (section 'Parts' of the Phase 5 physical connections audit), moved there by Ron XVI at 07:25 UTC 2026-12-22 (00:25 Vancouver, UTC-7) from review/physical-audit-2026-12-22.md with the text unchanged (system-review.md:1279); the 64 rows in the two files are identical. No later P-row and no correction to a P-row was found in system-review.md, review/physical-audit-2026-12-22.md or review/phase5-steps-3-5/. Each row's values are reproduced as written; the audit's 'Logic level' column is shown inside the Data ports column, and its 'Notes' column as the Verdict or status column. Owner decisions recorded after the audit (which read decisions.md up to about D-530, system-review.md:1281) are added at the end of the row concerned, marked 'After the audit', with their D-number.

Source keys in the Source column are those of the audit (system-review.md:1297-1300): main = the KITT-cirkitt repository main at cea6630; DEC = decisions.md; QS = questions.md; SR = system-review.md; TW, BOM, OL, RFID, NN, CG, DF, DBOD, FS, RC, RH, IK and I159 are the review files listed at system-review.md:1299; PR160, PR189 and POWER are the PR and branch paths listed there; the maker keys (KC, MS, CS, ESP32, S3, ADA, ADU, RPI, SHC, LCSC, TLP, DRV, ISO1042, ISO7742, R1SX, MCP, AVR, KS2, KS6, TSSP, N7K, G2R, OKI, GST, LMR, BTT, WZ, PN3, PN1, WE, S971, TN971, M485, JST, A2167, TBD) are the datasheets and pages listed at system-review.md:1300. Diagrams: review/physical-audit/power-tree.svg (OUT OF DATE in part, see List of figures), data-links.svg (OUT OF DATE in part, see List of figures), isolation-domains.svg, mega-node-pinmap.svg (OUT OF DATE in part, see List of figures; also named in row P-15), csb1-pins.svg (system-review.md:1295). Expansion headroom for each group (D-569) is in the growth ceilings notes of the D.3.4 table, Appendix 2.

| Part | Power input (connector, voltage, current) | Data ports (connector or pins, protocol, logic level, count) | Verdict or status | Source (system-review.md:line) |
|---|---|---|---|---|
| **Pi, USB and isolation** | | | | |
| P-1 Raspberry Pi 5 16 GB (pi_2, D-401) | USB-C 5 V 5 A with PD; at least 3 A to boot; low-voltage warning below 4.63 V | 4 USB-A host (2 USB 3.0, 2 USB 2.0, on two RP1 controllers); USB-A and FAN share 1.6 A with a 5 A supply, 600 mA otherwise; Gigabit Ethernet; Wi-Fi 802.11ac and Bluetooth 5.0; 2 micro-HDMI; 40-pin J8 (unused, D-267); FAN and debug UART on JST-SH. Logic level: USB 2.0 on all ports; GPIO 3.3 V, not 5 V tolerant | Which socket is on which controller is UNVERIFIED. Over-current behaviour above 1.6 A is not published. Bare board about 800 mA typical. After the audit: the Pi joins the office network by Wi-Fi as a client only, never an access point or hot spot; Ethernet remains allowed; no SSH server; a firewall blocks every incoming connection (D-544 (1) to (3)) | system-review.md:1322; audit sources: RPI brief p.2 and documentation; main hardware/parts/raspberry-pi-5.toml:17-22, :151 |
| P-2 Raspberry Pi 27 W USB-C supply (D-401) or the old CanaKit unit | 100 to 240 V AC; US Type A plug | Output only: USB-C on a fixed 1.2 m 17 AWG lead, 5.1 V 5.0 A, PD 9 V 3 A, 12 V 2.25 A, 15 V 1.8 A. Logic level: n/a | The 5 A profile is what gives the USB ports 1.6 A. No certification mark named. Old CanaKit unit: model not recorded | system-review.md:1323; audit sources: RPI 27 W page; main hardware/wiring/inventory.toml:236-250 |
| P-3 M.2 HAT+ with reused NVMe SSD; Active Cooler (D-401) | HAT supplies 'up to 3A to connected M.2 devices'; Active Cooler on FAN (same 1.6 A limit) | PCIe 16-pin FFC; 16 mm stacking header. Logic level: n/a | Whether the HAT takes power from the header 5V pins, the SSD draw and the cooler draw are UNVERIFIED | system-review.md:1324; audit sources: RPI M.2 HAT+ page; DEC D-401 |
| P-4 Adafruit 2107 USB isolator, 4 boards (D-327 x2, D-400 (3), D-503/D-520) | Upstream VBUS from the Pi or hub; isolated 5 V from an ADuM5000 isoPower converter, 100 mA, of which about 3 mA goes to the board LED (1 k) | Upstream USB (mini-B on the 2014 schematic, Micro-B from 2018, SMT since 2023: most likely Micro-B, UNVERIFIED); downstream USB-A; data isolator ADuM4160; SW1 sets low or full speed for both sides. Logic level: USB low or full speed only, one speed set by SW1 | The records (SR:41, :157) name ADuM3160 at 2,500 V rms; the maker's schematic shows ADuM4160 plus ADuM5000, whose ratings were not read. ADuM5000 draw from the Pi up to about 290 mA at full isolated load (search summary, UNVERIFIED). PIN tied to VDD2, so a downstream unplug may not look like a disconnect | system-review.md:1325; audit sources: ADA (U1 ADuM4160, U2 ADuM5000, SW1, D1, R5, note 'Limited to 100mA supply'); ADU Table 10; SR:41, :157 |
| P-5 USB hub: owned Genesys 05e3:0610, or a new self-powered hub H1 (and H2 at full size) | Genesys: supply unknown, bMaxPower 100 mA | 1 upstream, 4 downstream (Genesys). Logic level: USB 2.0 high speed | Four ports cannot take the devices planned (7 or more). Back-feed of VBUS into the Pi not checked | system-review.md:1326; audit sources: main hardware/parts/usb-hub-genesys-0610.toml:5, :11, :12; I159:13-16; SR:167 |
| P-6 DSD TECH SH-C30G USB-to-CAN gateway (D-400) | USB only; own isolated DC-DC; current not published | USB Type B; 4-pin 5.0 mm terminal (maker page gives 'CAN_L, CAN_H, isolated GND, isolated +5V' and also 'CAN_H,CAN_L,GND'); built-in 120 ohm terminator (switching method not stated); STM32F072C8T6, candleLight gs_usb; 1 m cable supplied. Logic level: USB full speed; CAN differential on the isolated side | Isolated +5V output must stay unconnected (it draws from the isolator's 100 mA). No isolation rating published | system-review.md:1327; audit sources: SHC; CG:30-35, :43-47, :128-131 |
| P-7 USB-to-serial adapters: 4 for Rev H J5 (6 with Rev H hatch boards), 1 for BOS-1 (model not chosen) | USB VBUS | USB full speed; TTL TX, RX, GND, VCC pin. Logic level: J5: adapter VCC must equal its logic level (ISO7742 VIH 0.7 x VCC2); BOS-1: 3.3 V | Wired two opposite ways: J5 needs VCC connected, BOS-1 forbids it. Serial number support for fixed device names (PQ-101) UNVERIFIED. After the audit: every KITT USB device gets a fixed name under /dev/kitt keyed on serial number or labelled port, with an identity check before the first write; the J5 and BOS-1 links use FTDI or CP2102N class adapters that have a serial number (D-545 (1)) | system-review.md:1328; audit sources: PR160 pcb/board.py J5 block; PR189 firmware/bos1/BOS1_PROTOCOL.md:3, :11; SR:530, :550 |
| P-8 Keyboard and mouse (PQ-118 open; old Logitech Unifying receiver 98 mA) | USB bus power | USB HID. Logic level: Low or full speed | Must not go behind an isolator set to full speed. After the audit: PQ-118 (wired keyboard and mouse, Pi Bluetooth off) waits for the D-525 report (D-544 (4)); at full size, unloading is confirmed on the Pi keyboard placed within sight of the pickup, and its USB cable run from the Pi to that place is UNVERIFIED (D-574, PQ-306 (a)) | system-review.md:1329; audit sources: main hardware/parts/logitech-unifying-receiver.toml:5, :15; SR:537 |
| P-9 Display or KITT LINK TV | Own mains cord (type unknown, H6) | HDMI from Pi micro-HDMI. Logic level: n/a | A 3-prong cord earths the Pi 0 V through the HDMI shield. After the audit: the KITT LINK screen position waits for the D-525 report, with two more locations (D-543) | system-review.md:1330; audit sources: SR:26-27, :165-166; main hardware/parts/raspberry-pi-5.toml:52, :62 |
| **Command station and booster (EX-CSB1)** | | | | |
| P-10 EX-CSB1 command station (csb1_2; B2 MAIN and PROG, D-440) | J201 barrel jack XKB DC-005-5A-2.0: 5 A, 24 V max, 2.0 mm pin (mates a 5.5 x 2.1 mm plug); DCC-EX gives 10 to 25 V or 12 to 25 V; Q201 AO4407C reverse protection to VM; TPS54302 makes +5V (about 5.08 V, computed); +5V via D203 and USB VBUS via D204 (both SS14) feed the AMS1117-3.3 for the ESP32 and CH340C | J114 USB-C (CH340C 1a86:7523, 115200; DTR/RTS reset the ESP32); J101 track A, J103 track B (Phoenix MC 1,5/2-G-3,5, 3.5 mm, 16 to 28 AWG, 5000 mA firmware trip each, DRV8874 hardware trip 6 A min); J110 RailSync in (unused here); I2C on IO21/IO22 at J105 Qwiic, J106, J111, J107 pins 1-2; Uno-shaped headers J107, J108, J112, J113 (see csb1-pins.svg). Logic level: 3.3 V everywhere on the logic side; ESP32 VIH max VDD + 0.3 V, VOH min 0.8 x VDD | Ships in Wi-Fi AP mode; KITT config turns Wi-Fi off only once copied as config.h. MAX_CURRENT is commented out. J204 (VM to a shield) is DNP. Repo v_max 25 V disagrees with the jack's 24 V. After the audit: radios off on every layout board, checked at commissioning (D-553 (1)); the CSB1 KITT configuration is flashed later, not before the first power-on, against Ron's advice; until then the first power-on is done with no rail connected or with the access point confirmed off by a scan (D-553 (2)) | system-review.md:1336; audit sources: KC pad nets and power.kicad_sch; LCSC C381116, C2480, C469397; CS MotorDrivers.h:109-111; main hardware/parts/ex-csb1.toml:19-31; main kitt/ex-csb1/myConfig.h:20-28 |
| P-11 EX-CSB1 booster (second board; A1 and A2, D-440) | As P-10; both outputs draw through one 5 A jack | J110 RailSync: pin 2 Booster-D via R115 1 k 0402 (62.5 mW) to TLP2361 anode, pin 1 Booster-C to cathode, D106 SS14 antiparallel; TLP2361 output to IO32 (BOOSTER_INPUT); J114 for flashing only. Logic level: Opto-isolated input, 3750 Vrms; ESP32 side 3.3 V | In BOOST mode IO32 is routed in hardware to the output signal pin; RailSync lost after 100 ms switches BOOST tracks off unless a handler is defined. No KITT booster config exists. After the audit: radios off on every layout board, checked at commissioning (D-553 (1)) | system-review.md:1337; audit sources: KC (J110, R115, D106, U104); TLP p.1-4; LCSC C106235; CS TrackManager.cpp:84, :229-236, Sniffer.cpp, EXRAIL2.cpp:1572-1587 |
| P-12 DCC-EX EX-MotorShield8874 (option for PQ-111 (a); ownership not recorded) | Own J201 2.1 mm barrel, 9 to 30 V (10 to 24 V advised), through its own Q201 to VM; CSB1 cannot feed VM (J204 and J203 DNP, CSB1 VIN pin connects to nothing) | Stacks on J107, J108, J112, J113; tracks C (IO26, 5, 13, 36, 18) and D (IO16, 4, 12, 39, 17) per CS EXCSB1_WITH_EX8874; outputs J101 (C), J103 (D) 3.5 mm. Logic level: IOREF = 3.3 V on a CSB1 | Uses every free CSB1 header GPIO. Sense factor 1.24 (MS README) disagrees with 1.52 (CS). Covers the CSB1's J110, J111 and J201 positions | system-review.md:1338; audit sources: MS README and motor-shield.kicad_pcb (J201, J203, Q201, JP202, JP203); CS MotorDrivers.h:114-118; KC J108, J204 |
| P-13 CSB1 DC supplies, two (not chosen) | 120 V AC | None. Logic level: n/a | 14 to 16 V advised (P5-19), floating (D-327), 24 V max at the jack, rating above the summed trips. Repo records only '12 V DC, amps ?' | system-review.md:1339; audit sources: SR:224 (P5-19); main hardware/wiring/kitt-system.toml:53-61; LCSC C381116 |
| P-14 CSB1-side district detectors (6N137 per district B2, A1, A2; proposed MCP23017 expander) | 6N137 VCC 4.5 to 5.5 V; no 5 V source on the CSB1 except J108 pin 5 (buck output, live only on barrel power) | 6N137 open-collector out; Qwiic I2C 3.3 V. Logic level: Output may be pulled up to 3.3 V (VO max 7 V) | Not designed, not on any BOM (P5-32); polled I2C cannot count edges (P5-108) | system-review.md:1340; audit sources: main hardware/parts/optocoupler-6n137.toml:21, :74; KC J105, J108; SR:267, :648-650 |
| **Turnout node (Mega 2560, D-408 working assumption)** | | | | |
| P-15 Keyestudio KS0002 Mega 2560, one per turnout (4 on the oval, 12 on D-528) | Design: regulated 5 V into a 5V pin from the node buck. Jack and VIN 7 to 12 V per Keyestudio; USB-B with 500 mA polyfuse. Reference-board T1 joins USB VBUS to +5V when VIN is absent | 54 digital, 16 analog; 4 UARTs (Serial0 to the 16U2); SPI D50 to D53; I2C D20/D21; interrupts D2, D3, D18 to D21; 20 mA per pin. Logic level: 5 V; VIH 0.6 VCC (3.0 V at 5 V), VIL 0.3 VCC; pull-ups 20 to 50 kohm | KS0002 regulator, switch-over circuit and USB chip as delivered UNVERIFIED. Full pin map in mega-node-pinmap.svg. After the audit: Mega or Nano, and one controller per turnout or per pair of turnouts, wait for the D-525 report; D-408 stays the working assumption (D-539) | system-review.md:1346; audit sources: KS2; AVR p.355; main hardware/parts/arduino-mega-2560.toml:12, :19-28 |
| P-16 Keyestudio KS0006 Mega sensor shield | Blue screw terminal; jumper on ties it to the shield 5 V; jumper off: digital-side V pins take the terminal voltage, analog-side V pins stay 5 V; no limits published | G-V-S 3-pin headers for every pin; no I2C header named. Logic level: Pass-through | Which headers bring out D14 to D19, D50 to D53 and the Mega power pins is shown only in an image: UNVERIFIED | system-review.md:1347; audit sources: KS6; TW:138, :146 |
| P-17 Microchip MCP2515-I/P with ABL-8.000MHZ-B2 crystal and 22 pF caps | VDD 2.7 to 5.5 V, 10 mA max | PDIP-18: 1 TXCAN, 2 RXCAN, 12 INT, 13 SCK, 14 SI, 15 SO, 16 CS, 17 RESET, 18 VDD, 9 VSS; SPI to 10 MHz; SO high impedance while CS is high. Logic level: VIH 0.7 VDD (SCK, CS, SI); RESET VIH 0.85 VDD | RESET needs an RC (Figure 9-1, 1 to 10 k plus capacitor), on no list. 22 pF on an 18 pF crystal runs slightly fast | system-review.md:1348; audit sources: MCP p.1, DC table, section 9; BOM:50 |
| P-18 TI ISO1042BDWR isolated CAN transceiver | VCC1 1.71 to 5.5 V (node 5 V); VCC2 4.5 to 5.5 V, 6 V abs max; ICC2 2.8 typ, 4.1 max mA recessive, up to 73.4 mA dominant | DW-16: 3 TXD, 5 RXD, 13 CANH, 12 CANL, 11 and 16 VCC2, 9, 10, 15 GND2. Logic level: Side 1 at VCC1 | 5000 Vrms 1 min, 1060 Vrms working (basic). SOIC needs an adapter on perfboard | system-review.md:1349; audit sources: ISO1042 p.5, p.9 |
| P-19 RECOM R1SX-0505 isolated DC-DC, 5 V to 5 V, 200 mA | 5 V +/-10 % in; quiescent 40 mA (max column) | None. Logic level: n/a | Unregulated; output specified only from 10 % load (envelope +15 % at 10 %); the ISO1042 idles at about 2 % load, so VCC2 can reach about 5.75 V. Isolation 1 kVDC 1 s, 500 VAC 1 min: this sets the CAN barrier | system-review.md:1350; audit sources: R1SX p.1-3; ISO1042 p.5 |
| P-20 Wurth 615008144221 RJ45, 2 per node | None | 8P8C; drawn use 1 CAN_H, 2 CAN_L, 3 and 6 CAN_GND, 4, 5, 7, 8 open. Logic level: CAN differential | 1.27 mm staggered land pattern: does not fit 2.54 mm perfboard | system-review.md:1351; audit sources: WE; TW:209 |
| P-21 PN532 NFC module 'V3' (red generic), about 3 per box, 12 plus 1 spare on the oval | VCC 3.3 to 5 V; 120 mA max (Elechouse V4 guide); about 150 mA (repo estimate) | Switch: HSU (factory default on V3), I2C (address 0x24, fixed), SPI; SPI header SCK, MISO, MOSI, SS, VCC, GND. Logic level: V3 guide: SPI 3.3 V TTL with 100 ohm in series, 'could be connected directly to 5V' Arduino; I2C and UART level-shifted 5 V TTL | Whether the clone matches the Elechouse V3 (resistors, shifter, switch) is UNVERIFIED. After the audit: the RFID bench lot first ($45.40 CAD, D-410); the full order ($306.50 CAD) only after the bench checks pass and PQ-110 is answered; PQ-112 (where the full-layout readers connect) waits for the D-525 report (D-547) | system-review.md:1352; audit sources: PN3 p.2-5; PN1; RFID:19, :22, :28 |
| P-22 Vishay TSSP4038 38 kHz receiver, 3 per node | VS 2.0 to 5.5 V, 6.0 V abs max | Pin 1 OUT (33 k internal pull-up, 5.5 V max), 2 GND, 3 VS. Logic level: Output swings to VS | Not G-V-S order: the lead wire map must be stated. On a 6 V rail VS reaches its abs max | system-review.md:1353; audit sources: TSSP; TW:221-222 |
| P-23 Vishay TSAL6200 emitter, 3 per node, each through a 2N7000 | IF 100 mA DC max; about 20 mA planned | 2-wire. Logic level: 2N7000 gate from 5 V | Per-beam gating needed (P5-113; PR #193 600 us bursts) | system-review.md:1354; audit sources: PR #193 docs/turnout-clearance-sensors.md; N7K |
| P-24 6N137 DCC tap (1 k 1 W, 1N4148, 0.1 uF) | VCC 4.5 to 5.5 V; LED IF about 10.6 mA at 12 V, 13.3 mA at 15 V | DIP-8: 2 anode, 3 cathode, 6 VO (open collector), 7 VE, 8 VCC, 5 GND. Logic level: VO needs a 330 ohm to 4 kohm pull-up (Vishay); none drawn | 5000 to 5300 Vrms. Not on any order list or BOM | system-review.md:1355; audit sources: main hardware/parts/optocoupler-6n137.toml:14, :21, :77; TW:147, :227 |
| P-25 NCE BD20 current-sense detector | Terminal 4 V+ 5 to 12 V for LED and relay outputs only | 4-way screw: 1 GND, 2 LOGIC (open collector, 10 mA at 12 V, specified with 10 k to 5 V and 0.47 uF), 3 RELAY, 4 V+; sense hole, 1 to 4 turns on a 5 A booster. Logic level: Active-low open collector | Hole size not published. Transformer isolation not rated. After the audit: which board reads each BD20 waits for the D-525 report (D-541 (6)) | system-review.md:1356; audit sources: main hardware/parts/nce-bd20.toml:12-15, :38-67 |
| P-26 SG90-class servo | 5 V switched rail; stall about 1 A (estimate) | JR 3-pin: signal, V+, GND. Logic level: 5 V pulse | No servo regulator on any list | system-review.md:1357; audit sources: TW:216, :246, :257 |
| P-27 Omron G2R-1-E DC5 frog relays, 2 per node | Coil 5 V, 106 mA, 47 ohm; must operate 3.5 V | Coil 2 pins; SPDT contacts, 16 A at 30 VDC resistive. Logic level: n/a | 5,000 VAC coil to contact. BOM line 8 still lists G2R-2 DC5 (5 A): too low for a 6 to 10 A short. After the audit: the frog relay rating waits for the D-525 report (D-541 (7)) | system-review.md:1358; audit sources: G2R; BOM:27; OL:15 |
| P-28 Toshiba TBD62083APG sink driver, 2 per node, 16 lamps | No logic supply pin; 50 V, 500 mA per output | DIP-18 inputs 1 to 8, 9 GND, 10 COMMON, 11 to 18 outputs (search summary, UNVERIFIED). Logic level: Input on 2.5 V min, about 0.1 mA | Open inputs held off by internal pull-down (Toshiba note via search, UNVERIFIED) | system-review.md:1359; audit sources: TBD; jlcpcb C114143 |
| P-29 Keep-alive timer and switches | Timer supply not stated (P5-25) | D7 pulse in; three switched rails out. Logic level: 5 V | Ordered switch is 2N7000 (200 mA continuous; N-channel): cannot switch 1 A servo stall or the 5 V lamp rail on the high side | system-review.md:1360; audit sources: N7K; OL:16, :59; SR:193, :249, :743 |
| P-30 Murata OKI-78SR-5/1.5-W36-C logic buck, one per node | 7 to 36 V in; 1.5 A out (1.2 A derated in the BOM); no reverse-polarity protection; Murata recommends a 2 A fast-blow input fuse | None. Logic level: 5 V | Output 'not intended to sink appreciable reverse current' (matters during USB flashing) | system-review.md:1361; audit sources: OKI notes 7 to 9; BOM:25 |
| P-31 Servo buck and reader buck per node (not chosen) | 12 V | None. Logic level: 5 V | Reader supply exists in two designs (per-node buck in TW; one central 2 A regulator in RFID and OL) | system-review.md:1362; audit sources: TW:136, :224, :249; RFID:22; OL:54 |
| **Rev H and BOS-1 boards** | | | | |
| P-32 Rev H control board (riley316, PR #160; 10 ordered, D-530) | J1 Phoenix MKDS 1,5/2-5.08 screw terminal, 24 V; F1 0452003 3 A slow-blow; D1 SS54 series; VIN has only 2 x 4.7 uF plus 100 nF; J2 (JST-XH 2) switches VIN to VM; C1 470 uF on VM | J5 XH-4 1 VISO, 2 GND_ISO, 3 ISO_TXO, 4 ISO_RXI (ISO7742); J6 STOP (3V3 via 330 R, 4.7 k pull-down, to GP44); J3 motor XH-4 B1 B2 A1 A2 (same part as J5); inputs IN1 to IN6 (IN5 disconnected as made); J7 fan; J8, J9 WS2812; Zero USB-C bench only. Logic level: 3.3 V inputs, no clamp; WS2812 data 5 V via 74AHCT125 | All 18 controller socket positions used; no I2C, SPI, CAN or RS-485 header. Only J24 (IN4) has a sensor power pin, and its jumper JP2 is open as made. After the audit: 10 boards approved (D-530); the audit's 'the order is placed' is not confirmed by riley316 (system-review.md:1290); Q-180 (J5 and J3 are the same part, PA-6) waits for the D-525 report and the 10-board order proceeds as it stands (D-551); radios off (D-553 (1)); station e-stop states reach KITT LINK from the existing J6 input over J5, indication only (D-574, PQ-501 (a)) | system-review.md:1368; audit sources: PR160 pcb/board.py:64-285, README.md:11-41, BOM_RevH_full.csv:2-26; RH:9-21 |
| P-33 Waveshare ESP32-S3-Zero (Rev H and BOS-1 controller) | 5V pin = USB-C VBUS, no diode; 3.7 to 6 V; ME6217C33 LDO 800 mA | 18-pin header (IO43 via 499 R, IO44, IO13 to IO1, 3V3, GND, VBUS); USB-C native USB. Logic level: 3.3 V, not 5 V tolerant (VIH max VDD + 0.3 V) | Rows 15.24 mm apart, matching Rev H. GP43 is UART0 TX: boot text at every reset. After the audit: radios off on every Rev H and BOS-1 board, checked at commissioning (D-553 (1)) | system-review.md:1369; audit sources: WZ; S3 Table 5-4 |
| P-34 TI ISO7742DWR digital isolator (Rev H U4) | VCC1 3V3; VCC2 from the adapter on J5.1; 2.25 to 5.5 V each side; about 0.85 mA per channel | INA GP1 to OUTA J5.3; INC J5.4 to OUTC GP2; INB, IND tied low. Logic level: VIH 0.7 x VCCI | 5000 Vrms (DW), VIOWM 1500 Vrms; output defaults high on input loss | system-review.md:1370; audit sources: ISO7742 Table 4-1, 5.1, 5.3, insulation table |
| P-35 BTT TMC2209 V1.3 StepStick (Rev H U2) | VM 12 to 28 V (BTT); VIO 3.3 V | STEP GP6, DIR GP5, EN GP4 (pull-up off at boot), PDN_UART from GP43 via 1 k; MS1 = MS2 = VIO (1/16). Logic level: 3.3 V | 2 A peak; cooling needed above 1.2 A. The PR #189 firmware never writes the UART, so current is set by the Vref trimmer. Register behaviour on VM loss UNVERIFIED | system-review.md:1371; audit sources: BTT wiki and manual p.4, p.8; PR160 pcb/board.py:147-173 |
| P-36 TI LMR51430 5 V buck (Rev H U1) | VIN 4.5 to 36 V, 38 V abs max | None. Logic level: 5 V, 3 A | Shared by LEDs, Zero (via D2), fan, 74AHCT125. Firmware main.py:85 says 3.2 A: TI says 3 A | system-review.md:1372; audit sources: LMR 7.1, 7.3, Table 9-1; PR189 firmware/beer_elevator/main.py:62-89 |
| P-37 Rev H 24 V supplies, one per board (not chosen) | 120 V AC | None. Logic level: n/a | Floating (D-327); rating from motor current, which is not chosen | system-review.md:1373; audit sources: PR160 README.md:30; DEC D-426, D-427 |
| P-38 NEMA 17 motors on hand (elevator, fridge barrel, unloader, wall lift, hatches) | From J3 | 4 wires. Logic level: n/a | Model, rated current, coil pairing unknown | system-review.md:1374; audit sources: #173, #172 (issue comments) |
| P-39 Adafruit 2167 IR break-beam (3 mm), 2 pairs unloader, 2 pairs gondola towers | 3.3 to 5.5 V; emitter 10 mA at 3.3 V, 20 mA at 5 V | Receiver open collector, 100 mA sink. Logic level: LOW = beam broken | A cut signal wire or a dead receiver reads HIGH, the same as clear | system-review.md:1375; audit sources: A2167 |
| P-40 Lever microswitches (KW11 class): 6 unloader, 2 wall lift, 2 fridge | None (dry contact) | One contact to a Rev H input. Logic level: 3.3 V via 10 k | Allocation of the 6 unloader switches not stated | system-review.md:1376; audit sources: #173 comment 7931187866 |
| P-41 BOS-1 order station: perfboard (in use) and board v1 (designed, not ordered) | Perfboard: 5 V outlet supply, 1 A or more, to PN532, ring via D1, Zero 5V via D2. v1: Zero USB-C from the Pi (JP1 USB, about 0.5 A est.) or J6 charger with the Zero still on VBUS (JP1 EXT); F1 0.75 A PTC | Perfboard: UART1 GP7 TX, GP8 RX, 9600 8N1 to a 3.3 V adapter, adapter power pins not connected; PN532 SPI GP1, GP2, GP4, GP5; ring GP6. Logic level: 3.3 V | v1 controller sockets J1 and J2 are mirrored against Waveshare's top view: the Zero's VBUS lands on the GP43 net. After the audit: radios off (D-553 (1)); the BOS-1 adapter is FTDI or CP2102N class with a serial number (D-545 (1)) | system-review.md:1377; audit sources: PR189 hardware/bos1/README.md:8-46, pcb_v1/README.md:13-36, pcb_v1/bos1_station_v1.kicad_pcb J1, J2, firmware/bos1/BOS1_PROTOCOL.md:3-13; WZ |
| P-42 BOS-1 24-LED WS2812 ring | Station 5 V via D1 (about 4.2 V); firmware cap 300 mA | DIN from GP6 via 220 ohm (wiring sheet) or 330 ohm (main.py:8). Logic level: 3.3 V data | Works on the bench | system-review.md:1378; audit sources: PR189 firmware/bos1/main.py:8, :28-35; perfboard wiring sheet |
| **Delivery machines** | | | | |
| P-43 Beer elevator (Rev H board 1) | Own 24 V on J1 | J5 to Pi; IN1 bottom limit (NC), IN2 beer on cart, IN3 top limit (NC), IN4 beer on train, IN6 reset; LED1 GP7 (202 LEDs); LED2 GP3 free (FLOW panel proposed, about 1.1 A est.); STOP GP44. Logic level: 3.3 V; WS2812 5 V | GT2 20 T belt, holds only with the driver enabled; homes downward at every power-up. After the audit: a passive safe state proven with power removed: a brake, self-locking stage or counterweight holds the elevator, shown under rated load with 24 V removed before any motor run (D-540) | system-review.md:1384; audit sources: PR189 firmware/beer_elevator/main.py:36-49, :57, :93-94, :128, :662-670; #173 comment 7937913418 |
| P-44 Fridge (#172): whole small compressor fridge on the can box, barrel on a NEMA 17 (Rev H board 2) | 120 V AC fridge via a relay box (not chosen); board on 24 V | HOME, LOAD, door, can waiting, 10 k NTC on IN4 or IN6 (ADC1); relay trigger from LED1 or LED2; fan on J7. Logic level: 3.3 V; trigger 5 V via 330 ohm | Fridge model, refrigerant and wall tubing unknown. What the relay box switches under the whole-fridge plan is not stated. After the audit: a passive safe state proven with power removed: a brake, self-locking stage or counterweight holds the fridge barrel, shown under rated load with 24 V removed before any motor run (D-540) | system-review.md:1385; audit sources: #172; #173 comment 7936992884 item 8; #153 comment 7900534264; DEC D-377, D-437 |
| P-45 Glacier Station unloader (Rev H board 3) | Own 24 V | 6 lever switches, 2 break-beam pairs (8 inputs); earlier sheet also one I2C sensor. Logic level: 3.3 V | Plates close at up to 48 N; on power loss about 3.3 N stays on a hand, opened by hand at about 3.7 N (riley316 model estimates); no spring to open. After the audit: a spring or weight opens the unloader plates with no power (D-540); for testing the station may run without the magnetic release links; the design documents include the links and they are installed before the full-layout commissioning (D-535, D-534) | system-review.md:1386; audit sources: #173 comments 7898522714, 7931187866, 7937913418; QS Q-177 |
| P-46 Wall (gondola) lift: C-beam 1500 mm, T8 8 mm lead screw (Rev H board 4) | Own 24 V | Top and bottom switches; break-beams top and pickup; tower lights on J8/J9. Logic level: 3.3 V | Lead screw not self-locking; power-off hold untested. After the audit: a passive safe state proven with power removed: a brake, self-locking stage or counterweight holds the wall lift, shown under rated load with 24 V removed before any motor run (D-540) | system-review.md:1387; audit sources: #173 body risk 5; #159 comments |
| P-47 Wellness room hatches, two on D-528 | One NEMA 17 each; board not chosen | OPEN, CLOSED, opening beam. Logic level: n/a | Slab lifts 95 mm, needs 220 mm above the rail | system-review.md:1388; audit sources: #173 comment 7936992884 item 5; #190; DEC D-502 |
| P-48 D-506 loading cut-out relay | Coil supply not designed | Contacts in the loading siding feeder. Logic level: n/a | Contacts must be rated above the district short (6 to 10 A) | system-review.md:1389; audit sources: DEC D-506 |
| P-49 Station e-stops ES1 to ES7 and the master (D-509, D-518) | No loop supply designed | Per Rev H: one NC contact in J2 (motor current) and one isolated contact in J6 (3.3 V, about 0.66 mA). Logic level: n/a | Nothing chosen. After the audit: KITT LINK shows e-stop states, indication only: station states from each Rev H's J6 over J5, plus a status contact on the master stop and the track power stop, never a stop path through the Pi (D-574, PQ-501 (a); D-509) | system-review.md:1390; audit sources: FS:574-583; PR160 pcb/board.py:83-88, :200-208 |
| **Power and protection** | | | | |
| P-50 Mains: test-track outlet; circuit N17 with four K receptacles at 2400 mm (full layout) | 120 V AC | n/a. Logic level: n/a | N17 breaker size not read; split advised. After the audit: the receptacle changes (K receptacles, N17 split) are not in the fit-out scope for now, against Ron's and the study's advice (D-542) | system-review.md:1396; audit sources: FS:143-152, :614-636 |
| P-51 GFCI devices (none chosen) | 120 V AC | n/a. Logic level: n/a | Required for the full layout (D-451); Class A 4 to 6 mA; count open (Q-129, Q-172, Q-174). After the audit: the floor-level fridge GFCI receptacle is not in the fit-out scope for now (D-542) | system-review.md:1397; audit sources: DEC D-331, D-451; SR:152-153 |
| P-52 Switched power bar (not chosen) | 120 V AC | n/a. Logic level: n/a | Grounded, own breaker proposed | system-review.md:1398; audit sources: POWER:21-36 |
| P-53 MEAN WELL GST40A12-P1J 12 V node supply | IEC C14 inlet, 90 to 264 V AC, inrush 35 A at 115 V; leakage 0.75 mA at 240 V | Output 12 V 3.34 A 40 W on a 1 m 16 AWG lead, P1J 2.1 x 5.5 mm centre positive. Logic level: n/a | Overload 105 to 150 % hiccup; OVP latches until re-plugged; -V not tied to FG; UL and CSA 62368-1. No C13 cord on any list | system-review.md:1399; audit sources: GST p.1-3 |
| P-54 Hut 0 Mega 2560 with psu_mega (not chosen) and psu_acc 5 V (not chosen) | psu_mega into the barrel, 7 to 12 V; LD1117S50 passes 125 C at 12 V with 200 mA load (repo derivation) | USB-B via 2107 #3; I2C PCA9685 0x43; Grove 125 kHz reader on Serial2; BD20 inputs. Logic level: 5 V | If psu_mega fails or feeds the 5V pin, the board falls onto or parallels the isolator's 100 mA | system-review.md:1400; audit sources: main hardware/parts/arduino-mega-2560.toml:24-28; main hardware/wiring/inventory.toml:270-303; main hardware/parts/grove-rfid-125khz.toml:23, :64-68 |
| **Open options** | | | | |
| P-55 Arduino Nano A000005 (Nano node, D-395) | 7 to 15 V on VIN or 5 V regulated on the 5V pin | 18 usable digital pins (A6, A7 analog only); one UART shared with USB; SPI D10 to D13; I2C A4/A5. Logic level: 5 V | Node pin map uses 18 of 18. After the audit: whether a Nano can meet the turnout node requirements, and its cost against the Mega, is evaluated for the D-525 report (D-539) | system-review.md:1406; audit sources: Arduino A000005 manual; NN:30-48 |
| P-56 MCP23017-E/SP I/O expander | Node 5 V | I2C 0x20; GPA7 and GPB7 output only. Logic level: 5 V | RESET on A3 with pull-down | system-review.md:1407; audit sources: NN:28, :47, :118-121 |
| P-57 Adafruit 815 PCA9685 board | VCC 3 to 5 V; V+ servo only | SCL, SDA (10 k pull-ups), OE (R7 10 k pull-down), 16 outputs via 220 ohm. Logic level: 3 to 5 V | OE pull-up must be 4.3 k or less per board and sit at the board end | system-review.md:1408; audit sources: Adafruit 815 pinouts page; main hardware/parts/adafruit-pca9685-815.toml:15-20 |
| P-58 MAX7219 or MAX7221 (item K) | V+ 4.0 to 5.5 V; up to 330 mA | DIN, CLK, LOAD or CS, DOUT (never high impedance). Logic level: VIH 3.5 V | No reset pin: keeps the last aspect while V+ is above about 2 V | system-review.md:1409; audit sources: IK:19-21, :32-55; SR:1162-1166 |
| P-59 MAX485 RS-485 transceiver | VCC 4.75 to 5.25 V | RO, RE_N, DE, DI, A, B. Logic level: VIH 2.0 V; RO VOH 3.5 V min at -4 mA | Not isolated; open-input fail-safe only | system-review.md:1410; audit sources: M485 p.1-2; main hardware/parts/max485.toml:9-17 |
| P-60 Isolated USB-to-RS-485 adapter at the Pi (not chosen) | Pi USB | USB; A, B, signal ground. Logic level: n/a | Unique serial number required (PR #122) | system-review.md:1411; audit sources: PR #122 docs/full-layout-block-control.md:249-251 |
| P-61 Route c listener adapter (KITT-built, not designed) | Own floating supply needed | Isolated CAN, listen-only; UART 115200 to CSB1 IO16/IO17. Logic level: CSB1 side 3.3 V | A 5 V adapter needs translation both ways (ESP32 VOH 2.64 V min is below AVR VIH 3.0 V) | system-review.md:1412; audit sources: RC:17-24, :74-84; ESP32 Table 15 |
| **Cabling** | | | | |
| P-62 Cat5e plant with RJ45 to S-9.7.1.1 | None (12 V on its own cable, D-397) | Pin 1 CAN_H, 2 CAN_L, 3 CAN_GND, 6 CAN_SHIELD, 4/5 ALT, 7/8 power (unused); a two-jack node must pass 1 to 8 through. Logic level: CAN differential, 125 kbit/s | Segment up to 300 m less 6 m per node; at least 0.3 m between nodes; terminators 100 to 130 ohm, 220 mW or more | system-review.md:1418; audit sources: S971 sections 4, 5, 5.1, 7; TN971 2.2, 2.5, 3.1 |
| P-63 District track bus and feeders | CSB1 output (5000 mA firmware trip; DRV8874 6 A min, 10 A typ) | DCC on the rails. Logic level: Track voltage, bipolar | Drawn: 14 AWG bus, 22 AWG feeders under 300 mm ('common HO practice'). After the audit: 20 AWG accepted as the smallest DCC feeder where the Cirkitt check shows WARN (rating UNVERIFIED: confirm from the maker's datasheet for the cable bought), against Ron's advice of 18 AWG; 24 AWG stays a FAIL; 22 AWG was not picked (D-566) | system-review.md:1419; audit sources: TW:226-228, :263; main docs/cirkitt-designer.md:263-267, :537 |
| P-64 CAN terminators (120 ohm plugs) and the gateway RJ45 breakout | None | RJ45 or screw. Logic level: n/a | One terminator at each end only; SH-C30G internal plus breakout gives 40 ohm | system-review.md:1420; audit sources: TN971 3.1; CG:131; SR:299 |
