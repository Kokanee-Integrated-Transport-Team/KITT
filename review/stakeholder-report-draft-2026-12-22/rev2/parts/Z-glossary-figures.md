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

Existing figures cited and not redrawn (on the repository's `coordination` branch unless marked main):

| File | Cited in |
|---|---|
| main kitt/layouts/oval-4x8/track-plan.svg | A.1.2 |
| review/full-size-layout-study/fig8-combined.svg | A.1.2, A.4.3, A.5.1, E.1.5 |
| review/full-size-layout-study/fig9-phase1.svg | A.1.2, A.5.3, E.1.5 |
| review/phase5-steps-3-5/step3-beer-chain-sequence.svg | A.2.1, E.1.4 |
| review/phase5-steps-3-5/step3-beer-chain-safety.svg | A.2.1, C.4.1, C.4.2, E.1.4 |
| review/physical-audit/isolation-domains.svg | A.3.2, A.4.1, C.2, C.2.3, D.1.2, E.1.4 |
| review/physical-audit/power-tree.svg | A.4.1, C.2, D.3.3, E.1.1 |
| review/physical-audit/data-links.svg | A.4.1, D.1.2, E.1.4 |
| review/physical-audit/mega-node-pinmap.svg | A.4.1, D.3.3, E.1.3 |
| review/physical-audit/csb1-pins.svg | A.4.1, D.3.3, E.1.1 |
| review/phase5-steps-3-5/step4-phase1-wiring.svg | A.5.3 |
| review/phase5-steps-3-5/step4-districts-and-buses.svg | A.5.4, D.2.3, D.3.3, E.1.1 |
| review/phase5-steps-3-5/step5-kitt-link-roles.svg | B.3, E.1.6 |
| review/phase5-steps-3-5/step5-operator-day.svg | E.1.6 |
