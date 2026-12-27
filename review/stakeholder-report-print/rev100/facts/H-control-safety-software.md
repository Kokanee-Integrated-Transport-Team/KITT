# H. Central control, safety and software: facts sheet (rev100)

Written 2026-12-27 for the 100-page report. Read only: nothing was built, powered, flashed, bought or posted. Every line cites its source. Where a source gives no fact, the item is under section 8 (Not known). Status words: **BUILT-TESTED** (a source says it was tested on the bench or the track), **BUILT** (code merged on `main`, not tested on hardware since the fault), **BOUGHT** (ordered or in hand), **DESIGNED** (drawn or written, not built), **PROPOSED** (an open idea or a draft not decided), **NOT KNOWN**.

RONALD (written R.O.N.A.L.D. on first use in the report, D-767) is the name of the central control system: the Pi, hut 0 and the control network they run (D-690). KITT is the whole railway (D-690).

## 1. Scope

### 1.1 Subsystems covered

1. Main computer: Raspberry Pi 5 (tag PI-01, D-225), its supply, storage, screen, keyboard, network.
2. Arduino Megas on the Pi side: hut 0 (the one existing Mega, tag MEGA-01 per U-04/D-251), its firmware `kitt_mega` (and the superseded `mega_io`), its port owner `mega_feed`, and the AVR watchdog of PR #143.
3. Central control enclosure (ENC-01, "Columbia Brewery" on the test table; the "control cupboard" at full size).
4. Communications: USB links and isolators, serial links, CAN gateway (listen side only), station bus (proposed), Unix sockets on the Pi, MQTT topics, the office network.
5. Emergency stops and stop buttons: what each removes, the latching TRACK POWER STOP, the master loop, how stops are reported to RONALD.
6. LIVE TEST light (PR #135).
7. Software: what runs where; dispatcher, traffic planner, right of way, occupancy engine, Throttle window, supervised lap and drive with the drive guardian, KITT LINK (operator screen), permission modes (normal, admin, developer, remote view only), safe start.

Not covered here (other sheets): turnout nodes and huts, track power districts and boosters beyond what a stop cuts, lifts, hatches, fridge, BOS-1 internals, signals, block lights.

### 1.2 Sources read and their keys

`main` = `origin/main` at `e60094dd` (Merge PR #291), fetched 2026-12-27. Line numbers are at that commit.

| Key | Source |
|---|---|
| CL | main `CLAUDE.md` (safety rules lines 17 to 86, serial ports 88 to 100) |
| SAF | main `docs/SAFETY.md` |
| ARC | main `docs/ARCHITECTURE.md` |
| MQ | main `docs/MQTT_TOPICS.md`; MQP = main `services/utils/mqtt_topics.py` |
| SVR | main `services/README.md` |
| KMR | main `firmware/arduino/kitt_mega/README.md` |
| KMI | main `firmware/arduino/kitt_mega/kitt_mega.ino` |
| MIO | main `firmware/arduino/mega_io/mega_io.ino` |
| HWR | main `docs/hardware-reference.md` |
| SYS | main `hardware/wiring/kitt-system.toml` (the KITT LINK System tab; "DRAFT", line 4) |
| INV | main `hardware/wiring/inventory.toml` |
| INS | main `docs/om/installation.md`; PRD = main `docs/om/products.md` |
| LM | main `docs/link-monitor.md` (KITT LINK) |
| PM | main `docs/permission-modes.md` |
| SSD | main `docs/safe-start-design.md` |
| SD | main `docs/supervised-drive.md` |
| DD | main `docs/dispatch-design.md` |
| TP | main `docs/traffic-planner.md` |
| TD | main `docs/throttle-design.md` |
| DR | main `docs/DEPLOYMENT_READINESS.md` |
| FSL | main `docs/full-size-layout.md` |
| EP | main `docs/epicac.md`; PTB = main `docs/pi-temp-bar.md` |
| DEP | main `deploy/` (mosquitto, udev, systemd files, named in each row) |
| RUN | main `services/pi_services/link_run_mode.py`; ACC = main `kitt/acceptance.toml` |
| CFG | main `kitt/ex-csb1/myConfig.h`; EXR = main `kitt/ex-csb1/myAutomation.ino` |
| LS | main `services/pi_services/lap_scheduler.py` |
| P135 | PR #135 head `c488fb7`, `docs/live-test-lights.md` (open, design only) |
| P143 | PR #143 head `b029ec3`, `firmware/arduino/kitt_mega/kitt_mega.ino`, `firmware/arduino/wdt_bench/wdt_bench.ino`, PR body (open) |
| P160 | PR #160 head `a6d956c`, `hardware/beer_elevator/control_board/revH/README.md` (open) |
| P189 | PR #189 head `c06d8f4`, `firmware/bos1/BOS1_PROTOCOL.md` (open) |
| P130 | PR #130 head `01e7b8f`, title "Design: throttle panels inside KITT LINK (design only; major change, new era)" (open; diff not read) |
| D-nnn | `decisions.md` on branch `coordination` (C:/Users/matt/Ron/KITT-coordination). The latest decision on a topic wins |
| Q-nnn | `questions.md` on `coordination` |
| FIN | `finances.md` on `coordination` |
| ESD | `review/emergency-stop-design-2026-12-25.md` on `coordination`, second version, "Paper only: nothing here is approved, built or tested" (line 3). PROPOSED. D-761: its drawing goes in the report; "The design behind it ... stays a proposal" |
| LHD | `review/stakeholder-report-print/study/lift-design/lift-and-hatch-design.md`, "Everything here is proposed" (line 3). PROPOSED |
| TOS | `review/drafts/test-oval-2026-12-24/test-oval-system.md`, revision 4 draft, line 1: "Do not build, buy or quote from it." PROPOSED |
| TOC | `review/drafts/test-oval-2026-12-24/test-oval-check-results.md`: the definition "has **not passed**" (line 5) |
| FS1 | `review/drafts/full-size-phase1-2026-12-24/full-size-phase1-system.md`, draft 2, line 1: "Do not build, buy or quote from it." PROPOSED |
| COM | `review/phase5-step2-communications-2026-12-22.md` (Phase 5 step 2 paper; record copy in `system-review.md`). Lead, used for findings P5-xxx only |
| HWC | `review/hardware-check-2026-12-25/control.md` (lead only; facts re-checked against the primary source named beside them) |
| ENC | branch `feature/control-enclosure` head `e4b7fd5`, `hardware/3d/control-enclosure/README.md`; ENCP = same branch `POWER.md` (concept, 2026-12-12, not on main) |

## 2. Hardware

### 2.1 Main computer and its peripherals

| Part | Model or part number | Qty | Where it sits | Status | Source |
|---|---|---|---|---|---|
| Main computer (lost) | Raspberry Pi 5 Model B Rev 1.1, 16 GB (revision e04171); "5 A supply detected" | 1 | test table | Lost in the 120 V fault of 2026-12-15; "judged dead, red LED only" | HWR:15-17, 36; D-206; CL:12 |
| Main computer (replacement) | Raspberry Pi 5 16GB, CanaKit PI5-16GB, $385.00 USD | 1 | central control enclosure | Approved as a direct replacement; "order not recorded" | D-401; FIN F-2 (line 14); INV:82-96 |
| M.2 adapter | Official Raspberry Pi M.2 HAT+, HAT only, RSP-M2HAT, $14.95 USD | 1 | on the Pi's 40-pin header (the one thing fitted there) | Approved; order not recorded | D-401; TOS:380 |
| Storage | BIWIN CE430T5D100-512G NVMe, 512 GB (reports as KingSpec NX series) | 1 | on the M.2 adapter | In hand; reused only after it passes H6 | HWR:33; D-401 |
| Cooler and case | old Active Cooler and Turbine case | 1 each | on the Pi | Reused only after each passes H6 | D-401 |
| Pi supply | Raspberry Pi 27 W USB-C, 5.1 V 5.0 A ($12.95 USD), "unless the old supply passes H6" | 1 | always-on power bar | Approved conditionally; Q-131 (replace regardless of H6) is open | D-401; Q-131; TOS:165 |
| Screen | display with EDID "AVC VTF-6510" (2017), on HDMI-A-1 | 1 | KITT LINK screen position (not decided, D-543) | In hand; H6 applies; model and cord (2 or 3 prong) not recorded | HWR:34, 56; TOS:175 |
| Keyboard and mouse (pre-fault) | Logitech Unifying receiver 046d:c52b, paired keyboard "K540/K545" and "Logitech Wireless Mouse" | 1 set | Pi USB through the hub | In hand; H6 applies | HWR:32 |
| Keyboard (proposed) | wired USB keyboard with built-in touchpad | 1 | in sight of the pickup (D-574 PQ-306 (a)) | PROPOSED; wired or not (PQ-118) waits for the report | D-544 (4); TOS:174 |
| USB hub (pre-fault) | Genesys Logic USB 2.0 hub 05e3:0610, 4 ports, brand unknown | 1 | on Pi usb3 port 2 | In hand; H6 applies; brand, model and supply unknown | HWR:31, 52 |

### 2.2 Hut 0 Mega and its loads

| Part | Model or part number | Qty | Where it sits | Status | Source |
|---|---|---|---|---|---|
| Hut 0 controller | Arduino Mega 2560 Rev3 (USB id 2341:0042) | 1 | central control enclosure | BUILT-TESTED: PR #146 pin test 2026-12-16, 67 of 68 pins pass, D13 fails only the pull-up check; runs `mega_pin_test`, not `kitt_mega`, until H4 | INV:113-124; PRD:10 |
| Sensor shield | "MEGA Sensor Shield V1.3" (Keyestudio KS0006 is a candidate only) | 1 | on hut 0 | Maker not identified | HWR:47 |
| Hut 0 role (decided) | stays on USB to the Pi behind its isolator and powers EPICAC; not one of the four turnout Megas | | | DESIGNED | D-408; D-203 (2) |
| Track-power lamp | green D33, red D32, yellow D31, each 220 ohm to an LED to GND | 3 LEDs | enclosure status panel | DESIGNED (sketch merged; LEDs from owner's kit, values unknown) | KMR:25-27; HWR:54 |
| Pi temperature bar | PCA9685 LED board at I2C 0x43, OE on D5, 10 LEDs (2 blue, 2 green, 3 yellow, 3 red), sourced, 470 ohm to 1 kohm | 1 board, 10 LEDs | enclosure status panel | DESIGNED; `kitt_mega 2` merged (PR #200, `8ba3993`) "but not flashed" | KMR:9, 28-29, 33-37; D-429; SYS:167 |
| EPICAC light board | driver, count and colours not decided; the board is hut 0 for now | | enclosure status panel | Pi side built; board PROPOSED | EP:8-9; D-408 |
| BD20 input (old) | BD20 OUT on D24 (block B1) | 1 | | Superseded: BD20s go on the turnout Megas (D-587 PQ-115); `kitt_mega` still reads D24 | KMR:24; KMI:78-80; D-587 |
| Grove 125 kHz RFID reader (old) | Seeed 113020002 on Serial2 RX D17 | 1 | | To be removed (D-341, D-446); `kitt_mega` still reads D17 | KMR:22; KMI:89-91; D-446 |
| Call card inputs (proposed) | D30 out (pulse to K-CALL timer via opto), A6 in (K-CALL pulled in, via opto), A7 in (IN USE key switch pole 2) | 3 pins | call card in the cupboard | PROPOSED | LHD:204-214 |
| Stop status inputs (proposed) | two inputs, pins not chosen: opto across K-S1a/K-S1b coils (master), opto across K-T1 coil (track) | 2 | hut 0 | PROPOSED | ESD:140; LHD:211-212 |
| Hut 0 supply | own supply, USB data only; input and voltage not decided (Ron's audit PA-43 proposes barrel jack 7.5 to 9 V; TOS proposes 9 V 1 A regulated, 5.5 x 2.1 mm centre positive) | 1 | always-on bar | NOT KNOWN (Q-132 open) | D-242; INS:136-142; TOS:177, 340-342; Q-132 |

### 2.3 Mega firmware and the watchdog (PR #143)

| Item | What | Status | Source |
|---|---|---|---|
| `kitt_mega` version 2 | one sketch: BD20 occupancy (`OCC`), RFID (`TAG`/`ERR`), track-power lamp, Pi temperature bar; USB serial 115200 | BUILT (merged as `8ba3993`), not flashed; the board in hand runs the pin-test sketch | KMR:1-10; D-429; INV:121; TOS:586 |
| `kitt_mega` READY line | `READY kitt_mega 2 occ B1:24 rfid serial2:17 lamp 33,32,31 bar 0,...,11 bar_board 0x43 bar_oe 5` | BUILT | KMI:63-64; KMR:74 |
| Lamp watchdog (in sketch) | lit lamp with no letter for 3 s goes to red flashing, prints `WATCHDOG flash` | BUILT | KMR:79, 100-103; KMI:110 |
| Bar watchdog (in sketch) | no bar letter for 5 s: unknown (LED 1 slow blink), prints `WATCHDOG bar` | BUILT | KMR:81, 100-103; KMI:153 |
| I2C bus timeout | 3 ms (`Wire.setWireTimeout`) so a stuck bus cannot stall the `OCC` lines | BUILT | KMR:47-48; KMI:128 |
| `mega_io` | older lamp plus BD20 sketch; "SUPERSEDED by firmware/arduino/kitt_mega ... Kept for bench tests only" | BUILT (superseded) | MIO:2 |
| Pre-`kitt_mega` backup | `~/firmware-backups/mega-2026-12-12-before-kitt_mega.hex`, on the NVMe | BOUGHT (file exists only on the NVMe under recovery) | M-17 |
| AVR watchdog | `WDTO_2S` enabled at the end of `setup()`, `wdt_reset()` at the top of every `loop()`; `.init3` keeps the reset cause, clears `MCUSR`, runs `wdt_disable()`; prints `BOOT <power|external|brownout|watchdog|unknown>` after READY | DESIGNED (PR #143 open, not merged) | P143 kitt_mega.ino:44, 74, 84-85, 401-409, 635, 639; P143 body |
| Watchdog bench test | `wdt_bench` sketch stalls three times; prints `PASS: the Mega came back after 3 watchdog resets` only if the bootloader comes back | DESIGNED | P143 wdt_bench.ino:16, 60, 68 |
| Owner decision | turn on the watchdog after `wdt_bench` passes on this board, bench only, firmware backup first, owner's yes in the session | decided, not done | D-216; D-248 |
| Merge chain | PR #143 was stacked on #139; #139 is superseded (D-421); the firmware chain is "#109, then #143" | PR #143 base is `main`, mergeable state UNKNOWN; its file list still includes #139's block-light files | D-421; P143 body; `gh pr view 143` 2026-12-27 |

### 2.4 USB isolation and link adapters

| Part | Model | Qty | Where | Status | Source |
|---|---|---|---|---|---|
| USB isolator | Adafruit 2107 (ADuM4160 data, ADuM5000 isoPower), $34.95 USD each; low and full speed; 5 V 100 mA on the isolated side; Micro USB in, USB-A out; no enclosure; isolation rating not on the shop page | 4 | CSB1 to Pi, Pi to hut 0, BOS-1, spare or CAN gateway | BOUGHT (ordered 2026-12-23 from adafruit.com) | D-686; D-687; FIN F-12 (line 24); INV:91 |
| Micro USB cables | Adafruit 592 | 4 | Pi to isolators | BOUGHT | FIN F-12 |
| Lead to command station with VBUS open | USB-A to USB-C, 5 V conductor absent, 0.5 m or less | 2 (proposed) | isolator 1 to CSB1 J114 | PROPOSED; "The lead from the isolator to the CSB1 is not chosen yet (the audit asks for one with VBUS open)" | D-686; TOS:169; ESD:58, W88 |
| CAN gateway | DSD TECH SH-C30G isolated USB-to-CAN, listen-only, behind a USB isolator; fallback Innomaker USB2CAN | 1 | Pi | Decided design, not ordered | D-400 (3); TOS:172 |
| USB-to-serial adapters for Rev H J5 and BOS-1 | FTDI or CP2102N class with a serial number | 1 per link | Pi | Decided requirement; model not chosen | D-545 (1) |
| USB to RS-485 adapter (station bus) | not chosen | 1 | Pi, behind its own isolator | PROPOSED | FS1:534; HWC H19 |
| Fixed device names | `/dev/kitt/...` keyed on serial number or labelled port; identity checked before the first write | | Pi udev | Decided; udev rules not written ("Not written or tried on the replacement Pi yet") | D-545 (1); DEP `deploy/udev/99-kitt-devices.rules`:10-18 |

### 2.5 Central control enclosure

| Item | What a source says | Status | Source |
|---|---|---|---|
| Test-table enclosure | 3D-printed "Columbia Brewery" building inside the west curve: Pi 5, Mega and shield, PCA9685 servo board, DCC input board, EX-CSB1, two USB hubs, supplies, power bar | PROPOSED ("concept 1, waiting for the owner's approval (2026-12-12)"; not on main) | ENC:1-8 |
| Storeys | power storey floor to 100 mm deck; electronics storey 100 to 230 mm; two gravity lids; cooling tower | PROPOSED | ENC:30-46 |
| Status panel | one 114 x 114 mm square panel: temp bar, LIVE TEST cell, track power G R Y top right, EPICAC 8 x 8, blue beer-order row; keyed 2 x 5 ribbon: 1 5 V, 2 SDA, 3 GND, 4 SCL, 5 GND, 6 OE (D5), 7 lamp G (D33), 8 lamp R (D32), 9 lamp Y (D31), 10 LIVE TEST or spare | PROPOSED (U-05 unproven) | ENC:47-54, 92-95; PTB:105-110; U-05 |
| Fans | three fans on Mega A14 through one MOSFET, gate pull-up so fans run at power-up and reset; power-storey fan proposed on A15 | PROPOSED, not wired | ENC:55-70 |
| Mains approach | option 4: certified power bar, certified plug-in supplies, fused low-voltage distribution, no home-built mains wiring | PROPOSED (Q-130 deferred) | ENCP:21-36; Q-130 |
| Full-size contents | "the Pi, the CSB1, the bus adapter(s), probably the boosters, the e-stop relay or contactor, the supplies and the UPS" | PROPOSED | FSL:385-395 |
| Full-size position | waits for the report; two more locations each for screen and enclosure to be proposed, with what each choice affects | open | D-543 |
| Phase 1 position (proposal) | "the control cupboard in or at the wellness room for Phase 1; the 12 V supplies in the cupboard, one fused pair for each hut (18 AWG to 17 m, 16 AWG to 27 m); two or three GFCI groups" | PROPOSED | D-746 |
| Enclosure Mega (Mom era) | "small Mega on USB in the enclosure"; superseded by D-203 (the original Mega becomes EPICAC central command) | superseded | INV:999-1012; M-07; D-203 |
| Pi UPS | "a small UPS for the Pi, so a power cut doesn't corrupt its SD card or storage" (OWNER item) | PROPOSED, not decided | FSL:353-354 |

### 2.6 Emergency stop hardware

Decided requirement: an e-stop at every station (elevator, unloader, lift, fridge, hatches, BOS) and a master e-stop for layout power; none runs through the Pi; each station's e-stop removes that station's motor power directly; the master drops track and station power (D-509). An e-stop inside the wellness room (D-518). Test track: a latching TRACK POWER STOP fitted and proven on the bench before the first live run (D-441; CL:59-60; SAF:85-86). None is built (SAF:83-86; CL:58-60).

| Part | Model | Qty | Where | Status | Source |
|---|---|---|---|---|---|
| Stop buttons | red latching mushroom, contacts forced open (NC); ES1, ES2a, ES2b with 4 NC blocks; ES3, ES4, EST, MS1, ES5, MS2, ES6 with 2 NC | 10 (3 + 7) | ES1 at A; ES2a/ES2b at B; ES3/ES4 at the hatches; EST and MS1 in the cupboard; ES5 inside the wellness room by the door; MS2 outside the room, lounge side; ES6 at the order station | PROPOSED; buttons not chosen | ESD:20-35, 347 |
| More master buttons | one within 6 m (20 ft, E) of each work place, on the same loop | | along the track | PROPOSED | ESD:37 |
| Safety relay modules SR | compare two channels, find a short between them, accept RESET only when pressed and released; one type; 8 in all | 8 | SR-M, SR-T in cupboard; station SRs | PROPOSED; "not chosen (first; all else waits for it)" | ESD:90, 347 |
| Force-guided relays K-S, K-T | Omron G7SA-3A1B, 24 V | 6 | cupboard, at the 15 V and 24 V supply outputs | PROPOSED | ESD:91 |
| Hatch relays K4a, K4b | Omron G7SA-3A3B, 6 poles, coil 20.8 mA at 24 V, 2,500 V AC between poles, socket P7SA-14F or -14P | 2 | hatch circuit | PROPOSED | ESD:92 |
| "15 V is there" relays K-V1, K-V2 | small two-pole relay, 12 V coil with 100 ohm 3 W flameproof resistor in series | 2 | at each 15 V supply terminal | PROPOSED; "Not chosen (question 9)" | ESD:93 |
| Damping at each machine | 100 uF 50 V aluminium plus a clamp below 38 V at each machine terminal block | 1 set per machine | machine terminal blocks | PROPOSED; ST6 proves them | ESD:87, 94 |
| Status optos | opto per stop circuit (dark or cut wire = stop) | see 4.x | | PROPOSED; not chosen | ESD:134-142, 347 |
| Loop supply | 24 V, 1 A, Class 2, floating, always on, 1 A fuse; load 0.34 A | 1 | cupboard | PROPOSED; not chosen | ESD:65, 297 |
| Test-oval TRACK POWER STOP candidate | POWERTEC 71755 magnetic paddle switch, 120 V 9 A, corded plug and one socket, 14 AWG SJT, $35.99 USD; "page claims UL approval and shows no Canadian mark" | 1 | mains side of the two 15 V supplies | PROPOSED, TO BUY | TOS:141 |
| Concept e-stop (2026-12-12) | latching mushroom switch rated 12 to 15 V DC 5 A in the CSB1's DC input lead | 1 | enclosure | PROPOSED, superseded by later designs (section 7, C9) | ENCP:58-62 |

### 2.7 LIVE TEST light (PR #135)

| Part | What | Status | Source |
|---|---|---|---|
| Unknown LED | self-flashing LED (about 1 Hz) switched by a transistor that is on through a pull-up unless held off | DESIGNED (paper; parts not chosen) | P135:58-59, 74-75 |
| Dynamic hold | Mega toggles a hold pin (for example 100 Hz) into a retriggerable one-shot or small charge pump; a hung, reset or unpowered Mega stops toggling and Unknown lights | DESIGNED | P135:60-66 |
| Opto isolation | the hold drives the LED switch through an optocoupler | DESIGNED | P135:67-68 |
| Live LED | second LED in the same window, driven by the Mega for a fast double flash | DESIGNED | P135:69 |
| Supply | from the enclosure's 5 V or 12 V rail, not the Mega's 5 V | DESIGNED | P135:70-73 |
| Place | dedicated window lettered LIVE TEST on the enclosure status face (recommended, question 2) | open | P135:117 |
| Colour | magenta proposed (question 4) | open | P135:120-122 |
| Hut 0 pin | not chosen; ribbon pin 10 reserved "if the owner confirms PR 135" | open | P135:74-75; PTB:110 |

### 2.8 Command station and booster, as far as central control and stops touch them

| Part | Model | Qty | Status | Source |
|---|---|---|---|---|
| EX-CSB1 (command station and booster) | DCC-EX item csb1-cp, $194.00 CAD each, each with a 15 V 5 A supply; $407.38 CAD total; delivery estimated 2027-01-04 to 2027-01-12 | 2 | BOUGHT (ordered, D-687) | FIN F-1 (line 13); D-384; D-402; D-687 |
| Roles | command station: main district plus programming track; booster on RailSync: districts A1 and A2 | | decided | D-440 |
| USB | on-board CH340C (1a86:7523), `/dev/ttyUSB0`, 115200 | | pre-fault fact | HWR:29, 48; SYS:131-133 |
| Booster USB | "The booster has no USB link to the Pi or to any other computer" | | decided in O&M | INS:162-163 |
| KITT configuration | `ENABLE_WIFI false`, `ENABLE_ETHERNET false` | | written on main; flashed later, not before first power-on | CFG:21-22; D-553 (2) |
| Radios | off on every layout board (CSB1, Rev H, BOS-1), checked at commissioning | | decided | D-553 (1) |

### 2.9 Network

| Item | What | Status | Source |
|---|---|---|---|
| Pi network link | office network by Wi-Fi; Ethernet allowed | decided | D-544 (1) |
| Wi-Fi mode | client only, never an access point or hot spot; confirmed at commissioning | decided | D-544 (3) |
| Remote access | no SSH server; firewall blocks every incoming connection; maintenance at the Pi's own screen and keyboard | decided | D-544 (2) |
| Screen sharing | no screen-sharing server on the Pi; no remote viewing | decided | D-553 (3) |
| Listeners | "DONT LET THE PI BECOME A SERVER": Ron's reading, to confirm: no service accepts network connections; internal services on localhost only | reading to confirm | D-553 (4) |
| Outbound use | git fetch, NTP, the Claude sessions | decided | D-544 (2) |
| Web ordering | none for now; ordering from KITT LINK in person or BOS-1 only | decided | D-501 (1) |

## 3. Power

Rule set for every load (decided): every Arduino has its own supply, USB data only (D-242); USB isolators CSB1 to Pi and Pi to Mega with the CSB1 and Mega supplies floating (D-327 (2)); GFCI required for the full layout, not before the test track's first power-on (D-451); no power returns until the conditions of D-215 as amended by D-451 are met and recorded (SAF:50-69). Today none is met: isolators not fitted, no GFCI fitted or confirmed (SAF:62-63; D-319). "There is no common ground point": no wire joins the 0 V of the track and command stations, the Pi, or hut 0 with its supply; the only links are the two isolated USB links (INS:160-165).

### 3.1 Load by load

| Load | Supply (model, V, rating) | Fuse or breaker | Wire (mm2 / AWG) | Connector | Switching device | What removes power on a stop | Status | Source |
|---|---|---|---|---|---|---|---|---|
| Pi 5 | Raspberry Pi 27 W, 5.1 V 5.0 A (conditional, D-401) | Pi's own limits | fixed lead, 1.2 m; gauge NOT KNOWN in primary sources (lead HWC CP03: 1.04 mm2, 17 AWG) | USB-C | none | Nothing: RONALD stays energized after a master stop | Approved; supply choice open (Q-131) | D-401; TOS:304; ESD:28, 158 |
| Pi (proposed GFCI group) | as above, on group G1 electronics (Pi, hut 0, stop loop, 4 x 12 V, alarm charger) | GFCI group G1 | | plug | | G1 trip: SR-M and SR-T drop, all stop, hatches open | PROPOSED | LHD:738 |
| Pi USB budget | isolators each draw about 0.30 A from the Pi at full isolated load (derived); 3 x 0.30 + 0.10 keyboard = 1.00 A of the 1.6 A limit; a 3 A supply gives 0.60 A, so the 27 W supply is required | | | | | | PROPOSED (derived, U-18) | TOS:336-338 |
| Screen | 120 V AC; label not read | | cord type (2 or 3 prong) not recorded | HDMI | | not cut by any stop (on the always-on bar in TOS) | In hand | TOS:175, 277; HWC H07 |
| Hut 0 Mega | own floating supply; input and voltage not decided; proposals 9 V 1 A regulated barrel (TOS), 7.5 to 9 V barrel (audit PA-43); never the 5V pin until decided | Mega's own regulator; 9 V at 0.09 A gives 0.29 W against 0.77 W allowed (TOS) | supply's lead | 5.5 x 2.1 mm barrel, centre positive (proposed) | none | Nothing: huts and RONALD stay energized on a master stop | NOT KNOWN (Q-132) | D-242; INS:136-142; TOS:177, 305, 340-342; HWR:122-132 |
| Hut 0 Mega (pre-fault) | 5 V over the Pi's USB cable | F1 on the Mega | USB | USB-B | none | | Retired arrangement; "never powered from the Pi" from now on | SYS:441-452; INV:2383; KMR:57 |
| Track-power lamp LEDs | Mega 5 V pins D31 to D33 | none | not recorded | via shield | Mega pin | Lamp follows Mega; dark if hut 0 dead | DESIGNED | KMR:25-27 |
| Temp bar PCA9685 | board's own VDD; GND tied to the Mega through the cable; ribbon pin 1 = 5 V; supply of that 5 V not named on main (HWC CH12 points at psu_acc, not chosen) | none named | ribbon | keyed 2 x 5 IDC | OE on D5 (HIGH = dark) | Bar dark when Mega is reset or dead (pull-up at the board) | DESIGNED | KMR:35-45; ENC:94-95 |
| EPICAC lights | a supply in the enclosure's power storey, about 0.5 A, never from Mega pins | | | | | | PROPOSED | EP:285 |
| LIVE TEST Unknown LED | enclosure 5 V or 12 V rail, not the Mega's 5 V | | | | transistor held off by the Mega's toggling hold through an opto | Window dark if the whole enclosure is unpowered (question 5 open) | DESIGNED | P135:70-73, 123-124 |
| USB isolators (x4) | 5 V from the Pi USB port; isolated side 5 V 100 mA | | Micro USB lead | Micro-B in, USB-A out | | | BOUGHT | D-686 |
| CAN adapter SH-C30G | 5 V from isolator 2 | | adapter's own USB lead | USB-B | | not cut by stops | Decided, not ordered | D-400; TOS:391 |
| Command station EX-CSB1 | 15 V 5 A supply from the kit; maker, model, mark and earthing unknown | supply's own limit; no fuse in the 15 V line proposed unless the supply can hold more than 5 A in a short | ESD: W82 1.3 mm2 (16 AWG), 1 m, terminal then 2.1 mm barrel 5 A; TOS: supply's own lead, uncut (see C23) | barrel into J201 (5 A, 24 V jack) | ESD: K-T1 and K-T2 (G7SA) contacts in series in the 15 V plus line, opened by SR-T; TOS: TRACK POWER STOP on the mains side | EST, any master button (MS1, ES5, MS2, ES6), ES3 or ES4, a shut hatch, a lost 15 V supply (K-V1) | BOUGHT (supply in kit); switching PROPOSED | FIN F-1; TOS:140, 300; ESD:26-29, 52-54, 79-82, 95, 311 |
| Booster EX-CSB1 | 15 V 5 A supply from the kit | as above | ESD: W83 1.3 mm2 (16 AWG) | barrel into J201 | ESD: K-T1, K-T2 in the 15 V line | as command station | as above | FIN F-1; TOS:301; ESD:81-82, 311 |
| Command station load budget | 3.00 A main + 0.25 A programming + 0.15 A board = 3.40 A (68 %); booster 2.00 + 2.00 + 0.15 = 4.15 A (83 %); needs KITT builds with `MAX_CURRENT 3000` and `2000` | | | | | | PROPOSED | TOS:300-307; ESD:301 |
| Stop loop (SR-M, SR-T, K coils, lamps, optos) | 24 V, 1 A, Class 2, floating, always on; load 0.34 A | 1 A fuse | W80 4 x 0.33 mm2 (22 AWG), 35 m loop; W81 0.82 mm2 (18 AWG) 0.5 m | screw terminal with ferrule | | stays on; loop supply lost acts as a master stop | PROPOSED | ESD:65, 283, 297, 309-310 |
| Each machine 24 V (fridge, track lift, hatch 1; unloader, wall lift, hatch 2) | one 24 V supply per machine, floating, Class 2 | 4 A fuse per supply | W84 1.3 mm2 (16 AWG) 0.5 m to K-S, then W17 to the machine terminal block | screw terminal | K-S1 and K-S2 in series (a: fridge, track lift, hatch 1; b: unloader, wall lift, hatch 2); station SR contact 1 opens the Rev H J2 motor feed | any master button (all machines), the machine's own station stop (its motors, brake feed) | PROPOSED | ESD:84-85, 105-106, 312; D-509 |
| Hatches 1 and 2 | hatch 24 V | | | | ES3/ES4 contacts in the magnet circuit; K-S on master | ES3, ES4, master: magnet off, panel springs open | PROPOSED | ESD:26, 28, 111-114 |
| Fridge compressor | 120 V, own circuit and GFCI | | | | | not cut by any stop ("the fridge's 120 V stays on") | PROPOSED | ESD:16, 28; FS1:414 |
| Turnout nodes and zone nodes | 12 V node supplies | | | | | not in the master stop (decision 4: "they report dead rails. A faulty turnout could still move") | PROPOSED | ESD:28, 339 |
| Test oval mains tree (draft) | wall duplex: first half always-on bar (Pi 27 W, display, hut 0 9 V, PSU-A, PSU-B, bench PC); second half TRACK POWER STOP to a two-outlet tap feeding both 15 V supplies; load on the stop 1.25 A of 9 A | bar's own 15 A breaker | | plugs | TRACK POWER STOP (mains side) | stop cuts track power only; Pi, hut 0 and nodes stay up | PROPOSED (draft, not passed) | TOS:271-294; TOC:5 |

### 3.2 What each stop removes (proposed, ESD section 2)

| Stop | Place | Removes | Stays energized | Reset | Source |
|---|---|---|---|---|---|
| ES1 | A: fridge and track lift | both motors; brakes grip; rails at A | other track, B, hatches, huts | RESET A, in sight of both | ESD:24 |
| ES2a, ES2b | B: wall lift; unloader | unloader (spring opens it), wall lift, rails at B | other track, A, hatches, huts | RESET B | ESD:25 |
| ES3, ES4 | hatch 1; hatch 2 | hatch magnet (panel springs open); all track (the hatch output first, then command station and booster) | A and B machines, huts | RESET 1 or 2 at the hatch, then RESET T | ESD:26 |
| EST | cupboard | command station and booster: all track | machines, hatches, huts, RONALD | RESET T | ESD:27 |
| MS1, ES5, MS2, ES6 | cupboard; wellness room by the door; lounge side outside the room; order station | all track, all machines, both hatches (they open) | RONALD, huts, zone nodes, stop circuit, 15 V and 24 V supplies up to K-T and K-S, fridge 120 V | RESET M, then 1, 2 and T | ESD:28-31 |
| On-screen stop | KITT LINK | trains, by command | everything else | "clear stop", "power on" | ESD:32-34 ("not an emergency stop") |

Today's built stops: the supervised lap's and drive's stop sequence (`</ KILL ALL>`, `<!>`, pause, `<0>`, `</ FREE 1>`, `<m LOCO 0 0>`, then bell, lights and horn off), power-off confirmed only by `<p0` (SD:161-163); the Throttle window's STOP and EMERGENCY STOP, which always work (TD:20-22) but send nothing while it is a dry run (TD:3-4). A service stop is not an e-stop (DD:154-155).

## 4. Logic connections

Format: from (device, pin) to (device, pin); medium (wire, bus, protocol, socket); state meanings; on a broken wire or stopped controller (only where a source says).

### 4.1 Pi links (USB only, D-267)

| Id | From | To | Medium | States, protocol | Broken wire or controller stop | Status | Source |
|---|---|---|---|---|---|---|---|
| L1 | Pi USB socket (to be labelled) | command station J114 USB-C, CH340C | USB through isolator 1, VBUS-open lead (proposed); `/dev/ttyUSB0` today, `/dev/kitt/...` name keyed on socket path required | DCC-EX text, 115200; one owner at a time (lap, drive, dispatcher, JMRI or WebThrottle; `prog_reader` borrows for one read) with `flock` and `TIOCEXCL` | Drive: link error (EOF, EIO) runs the stop sequence (SD:174); USB pulled: the loco keeps its last speed until track power is cut (accepted gap, test track supervised drive only, CL:69-73; SD:221-239). Dispatcher: HALT `link_lost`, row stays `sent` (DD:94-99). CSB1-side Pi-alive expiry (stop every loco when the Pi stops refreshing) required before any Pi-commanded run except the supervised drive; not built | Link BUILT pre-fault; isolator BOUGHT not fitted; expiry DESIGNED as a requirement | CL:90-99; SAF:51-55; HWR:29; D-327; D-441; D-545; D-670; DEP udev:10-18 |
| L1a | Pi broker (proposed P7) | command station EX-RAIL latch 200 "Pi alive" | `</ LATCH 200>` every 100 ms on L1 | guard loop checks every 500 ms; on expiry with power commanded starts sequence 964: all off, STOPPED, every stored speed overwritten | e-stop within 0.5 to 1.0 s, at most 0.32 m at 60 scale mph | PROPOSED (draft) | TOS:609, 663, 768, 835 |
| L2 | Pi USB socket | hut 0 Mega USB-B (16U2, 2341:0042) | USB through isolator (D-327); opened only by its `/dev/serial/by-id/...` name in `KITT_MEGA_PORT` | 115200; Mega to Pi: `READY`, `OCC`, `TAG`, `ERR`, `OK ...`, `WATCHDOG flash`, `WATCHDOG bar`, `FAULT bar i2c 0x43`, `BAD 0xNN`; Pi to Mega: one character each, lamp `G B R F Y O`, `?`, bar `a` to `z` | Lamp to red flashing within 3 s of no letter; bar to unknown after 5 s; `mega_feed` holds letters after 2 s silence and resets the Mega by a DTR pulse after 3 s (at most 3 in 60 s); with no `READY` it sends nothing | Link BUILT pre-fault (Mega ran `kitt_mega 1` 2026-12-11 to 15); isolator BOUGHT not fitted | KMR:3-4, 68-103, 105-146; INV:124; D-327; D-623 |
| L3 | Pi USB socket | SH-C30G CAN adapter | USB through isolator 2; SocketCAN interface (proposed name `kittcan0`) | listen-only, 125 kbit/s; no gateway heartbeat; nodes do not depend on hearing it | can0 disappears on USB loss; no Pi code reads it yet; listen-only not restored after a replug (P5-115) | Decided design, not ordered | D-400 (2), (3); TOS:391; COM:58 |
| L4 | Pi USB socket | USB-to-serial adapter, then Rev H J5 (ISO7742DWR isolated UART) | one board per machine; adapter powers the isolated side | Rev H firmware task: heartbeat from the Pi, a stop that latches until RESET, no motion at power-up until RESET | Elevator must stop by itself when the Pi's heartbeat is missed or USB disconnects (D-267); unloader safe state on link loss: plates open, can lowered (D-511 (2)) | Rev H DESIGNED (10 boards ordered, D-530); Pi service not written | P160 README:17, 34-37; D-266; D-287; D-333; D-664 (1) |
| L5 | Pi USB socket | BOS-1 order station | USB isolator (D-503); 3-wire cable from the station to a 3.3 V USB-to-serial adapter, `/dev/ttyUSB*`, udev rule on serial number | text lines, 9600 8N1; Pi sends `HB` once a second | With no line from the Pi for 3.5 s the station shows offline and ignores taps | BOS-1 built on perfboard, never tested with the Pi (HWC H51, lead); link DESIGNED | P189 BOS1_PROTOCOL.md:3, 11, 13, 23; D-503; D-520 |
| L6 | Pi USB socket | USB to RS-485 adapter, station bus | RS-485 half duplex, 19,200 baud, Cat5e, three-pole pluggable screw terminal (not RJ45); addresses 1 elevator, 2 fridge, 3 unloader, 4 wall lift, 5 hatch 1, 6 hatch 2, 7 BOS-1 | each station asked every 0.5 s; 3 s of silence = that station unknown | "Not a safety path: every interlock is hard-wired" | PROPOSED; D-702 (2) reading "a separate station bus on Cat5e, as the node bus", to be confirmed by the design | FS1:525-544; D-702 |
| L7 | Pi USB socket | keyboard | USB HID, never behind an isolator | operator's ON, GO, CHECKED, TAKEN answers are typed on it | | PROPOSED (wired set, PQ-118 open) | TOS:393; D-544 (4); D-574 PQ-306 |
| L8 | Pi micro-HDMI | screen | HDMI | KITT LINK display | No data link | in hand | TOS:394; COM:68 |
| L9 | Pi Wi-Fi | office network | radio, client only | outbound only | | decided | D-544; D-553; TOS:395 |

### 4.2 Hut 0 pins

| Id | From | To | Medium | States | Broken wire or controller stop | Status | Source |
|---|---|---|---|---|---|---|---|
| H1 | Mega D33 | 220 ohm, green LED, GND | wire | HIGH = lit | Reset or dead Mega: lamp does not show green | DESIGNED | KMR:27; KMI:106 |
| H2 | Mega D32 | 220 ohm, red LED, GND | wire | steady red = track power off (`R`); flashing = unknown (`F`, also at power-up) | | DESIGNED | KMR:26, 89-92 |
| H3 | Mega D31 | 220 ohm, yellow LED, GND | wire | yellow = short ("nothing on the Pi sends it yet") | | DESIGNED | KMR:25, 93 |
| H4 | Mega D20 (SDA), D21 (SCL) | PCA9685 0x43 SDA, SCL | I2C, ribbon pins 2 and 4 | bar level | Board stops answering: OE high (dark), `FAULT bar i2c 0x43 <reason>` once, retry each second | DESIGNED | KMR:28, 44-46; ENC:94 |
| H5 | Mega D5 | PCA9685 OE | wire, ribbon pin 6; pull-up about 1 kohm to the board's VDD at the board | LOW = lit, HIGH = dark | Reset, bootloader wait or dead Mega: pin released, pull-up takes OE high, bar dark. Known gap: a board that acknowledges writes with a stuck output is not detected | DESIGNED | KMR:29, 39-54 |
| H6 | Mega D30 | call card opto, K-CALL timer (74HC123) | 4-core 24 AWG (W67), main loop pulses only | pulses = computer up and no call open | Broken wire or reset: lamps on | PROPOSED | LHD:208, 429, 1072-1077 |
| H7 | call card K-CALL pole 2 through opto | Mega A6 | W67 | pulled in | "dropped": a stop | PROPOSED | LHD:209, 1078 |
| H8 | IN USE key switch pole 2 | Mega A7 | own 2-core 24 AWG (W68) | key on | "off": no run starts | PROPOSED | LHD:210, 430, 1075 |
| H9 | opto across K-S1a/K-S1b coils (master) | hut 0 input, pin not chosen | W87, 3 x 0.20 mm2 (24 AWG), 1 m, 3-pole plug | light = run | dark or cut wire = "stop" | PROPOSED | ESD:140-142, 315; LHD:211 |
| H10 | opto across K-T1 coil (track) | hut 0 input, pin not chosen | W87 | light = run | dark or cut wire = "stop" | PROPOSED | ESD:140-142; LHD:212 |
| H11 | hut 0 LIVE TEST hold pin (not chosen) | opto, retriggerable one-shot, LED switch | wire, ribbon pin 10 | toggling = hold dark; Live LED double flash | Mega hung, reset, stuck or unpowered: toggling stops, Unknown lights within a fraction of a second | DESIGNED | P135:60-69; PTB:110 |
| H12 | Mega D24 (input, pull-up) | BD20 OUT, block B1 | wire | LOW = occupied | | Superseded by D-587 | KMR:24; D-587 |
| H13 | Mega D17 RX2 (pull-up) | Grove reader TX (yellow) | Serial2, 9600 | `TAG` lines | no reader: no lines | To be removed (D-446) | KMR:22; D-446 |
| H14 | Mega A14 (proposed A15) | fan MOSFET gates | wire | fans on at power-up and reset (gate pull-up) | | PROPOSED | ENC:59-70 |
| Pins reserved on hut 0 | 0 and 1 USB serial; 17 RFID; 20 and 21 I2C; 18 and 19 kept free (Serial1); a bus transceiver never on Serial0 | | | | | DESIGNED | KMR:21, 30; sensor-pins on main (docs/sensor-pins.md:47-49); M-05 |

### 4.3 Stop circuits (proposed, ESD)

| Id | From | To | Medium | States | Broken wire or supply loss | Source |
|---|---|---|---|---|---|---|
| S1 | SR-M channel 1: S11 - MS1.1 - ES5.1 - MS2.1 - ES6.1 - S12 | SR-M | W80, 22 AWG | closed = run | open = master stop | ESD:67, 309 |
| S2 | SR-M channel 2: S21 - MS1.2 - ES5.2 - MS2.2 - ES6.2 - S22 | SR-M | W80 | closed = run | open or shorted to channel 1 = stop; RESET refused after a single-contact fault | ESD:68, 279 |
| S3 | RESET M through rest contacts of K-S1a, K-S1b, K-S2a, K-S2b | SR-M start | wire | press and release | welded K-S: RESET refused | ESD:69, 91, 274 |
| S4 | SR-M contacts 1 and 2 | coils K-S1a/K-S1b; K-S2a/K-S2b | wire | energized = machines fed | | ESD:70-71 |
| S5 | SR-T channel 1: S11 - SR-M contact 3 - K4a.3 - K-V1.1 - K-V2.1 - EST.1 - S12; channel 2 the same with SR-M contact 4, K4b.3, K-V1.2, K-V2.2, EST.2 | SR-T | W85, W89 22 AWG | closed = track may be fed | any open: all track dead; a failed 15 V supply drops SR-T | ESD:73-74, 93, 284 |
| S6 | RESET T through rest contacts of K-T1, K-T2 | SR-T start | W86b | press and release; refused while a hatch is not open | | ESD:75, 150 |
| S7 | Station loops: A SR track lift ES1.1/ES1.2, SR fridge ES1.3/ES1.4; B SR unloader ES2a.1-ES2b.1 / ES2a.2-ES2b.2, SR wall lift ES2a.3-ES2b.3 / ES2a.4-ES2b.4 | station SRs | wire | closed = run | open = station stop | ESD:101-103 |
| S8 | Station SR contact 1, 2, 3, 4 | Rev H J2 motor feed; brake feed; "clear" line 1 K-R1; "clear" line 2 K-R2 | wire | | contacts 3 and 4 open: both rail relays drop, rails at A or B dead (wired); that they stay dead after RESET depends on the zone node program (weak; wired latch recommended) | ESD:105-109, 117 |
| S9 | Hatch: 24 V plus - ES3.1 - magnet, SR1 - ES3.2 - 24 V minus; SR1 and SR2 in series - coils K4a, K4b | K4a.1/.2 and K4b.1/.2 on both rails of the output feeding the hatches; K4a.3, K4b.3 in SR-T | wire | | shut hatch or hatch stop: all track off until hatch open, RESET 1 or 2 and RESET T | ESD:111-114, 38 |
| S10 | station stop SR contact 2 through opto | Rev H J6, J5, station bus | wire then link | J6 open or low = STOP; read every ms, three low readings = STOP (bench firmware rules 1, 2) | J6 does not stop the motor; J2 does. No message clears a STOP | ESD:138, 202, 219-229 |
| S11 | hatch stop SR contact 3 | hatch node, CAN | wire then CAN | | | ESD:139 |
| S12 | KITT LINK Run mode | `services/data/estop_status.json` (written by "a later program"; nothing writes it today) | file, counts for 5 s | circuits A, B, H1, H2, T, M: "closed" ready, "open" pressed or broken wire, else "not known" | indication only: "The buttons work by wire, without KITT LINK" | LM:505-525; RUN:62-68 |

Rule (decided): no stop runs through the Pi (D-509); KITT LINK shows e-stop states as indication only, from each Rev H's J6 over J5 plus a status contact on the master stop and the track power stop (D-574 PQ-501 (a)). "No message can reset" (ESD:142). An opto passes light, not current, so RONALD cannot hold a stop closed (ESD:142).

### 4.4 Inside the Pi: programs and sockets

| Id | From | To | Medium | What passes | Broken or stopped | Status | Source |
|---|---|---|---|---|---|---|---|
| P1 | serial transports (lap, drive) | KITT LINK | Unix datagram socket `$XDG_RUNTIME_DIR/kitt-link.sock` (`link_tap.py`), one non-blocking JSON datagram per line | copy of each sent line after its bytes are written, refusals, port open and close | no listener: datagram dropped; errors swallowed | BUILT | LM:969-992; `services/pi_services/link_tap.py`:20-21, 38 |
| P2 | supervised lap (`power_lamp.FeedLamp`) | `mega_feed` | Unix stream socket `$XDG_RUNTIME_DIR/kitt-mega-lamp.sock`, mode 0600, one client | lamp letters; `mega_feed` forwards only `G B R F Y O` | client disconnects: `mega_feed` sends `F` at once; second client refused | BUILT | KMR:112-124 |
| P3 | KITT LINK MUTE | running lap or drive | Unix datagram socket `kitt-lap-control.sock` (`kitt_mute.py`) | sound-only mute on/off (D-318) | | BUILT | `services/pi_services/kitt_mute.py`:16-18, 38; CL:30-31 |
| P4 | supervised drive | drive guardian | the drive's own open port fd and a control socket | guardian waits; sends the stop sequence if the drive ends without a confirmed stop | guardian found gone or stopped: drive runs its own stop sequence | BUILT | SD:187-219; `drive_guardian.py`:98, 298 |
| P5 | KITT LINK viewer | drive process | one-word intents `up`, `down`, `stop`, `finish`, `estop`, plus `hello`/`heartbeat` | when heartbeats stop the drive runs its stop sequence (D-295) | | DESIGNED (allowed by D-223/D-279; PR #130 design open; starts era v6.0; not on main) | CL:23-33; D-223; D-295; P130 |
| P6 | kernel USB monitor `/dev/usbmonN` | KITT LINK, EPICAC | read-only capture of CH340 bulk transfers | lines marked `usbmon` | monitor falls behind: only its own copy dropped | BUILT (one-time setup by a person) | LM:1374-1398; EP:22-24 |
| P7 | MQTT topic names | (no client) | `kitt/order/new`, `kitt/order/{id}/status`, `kitt/order/{id}/event`, `kitt/train/{id}/location`, `kitt/train/{id}/status`, `kitt/sensor/{id}/state`, `/health`, `/reading`; QoS 0 or 1 telemetry, QoS 1 commands, status retained | topic helpers only; scaffolds log or simulate; no MQTT client import in `services/` (stdlib only, CL:104) | | DESIGNED (names only) | MQ:10-23; MQP:25-65; SVR:5-18; `.env.example`:1-6 |
| P8 | KITT LINK | `services/data/last_known.json` | file, atomic write | last-known snapshot; never fed into any decision | | DESIGNED (D-258; merged as PR #107 per SSD:283) | SSD:212-243 |
| P9 | stop writer (later program) | KITT LINK Alarms | `services/data/stop_status.json`, counts 10 s | stops and calls | "Nothing writes it today" | BUILT (reader only) | LM:483-490 |

## 5. Sequences

### 5.1 Built today: the supervised drive's stop sequence (test track)

| Step | What moves | What is checked | Device | Source |
|---|---|---|---|---|
| 1 | `</ KILL ALL>` | | Pi to CSB1 | SD:161 |
| 2 | `<!>` emergency stop | | Pi to CSB1 | SD:161 |
| 3 | short pause | | Pi | SD:161 |
| 4 | `<0>` track power off | `<p0` reply = power-off confirmed | Pi to CSB1 | SD:161-163 |
| 5 | `</ FREE 1>`, `<m LOCO 0 0>`, bell, lights, horn off | | Pi to CSB1 | SD:162 |
| Triggers | `q`, Ctrl-C, STOP LAP, SIGHUP, SIGTERM, SIGQUIT; any OVERLOAD, FAULT, ALERT; `<p0`, CSB1 restart, `<X>`; link error; speed not answered in 1 s or wrong; loco speeds up by itself; drive loop not ticking for 2 s | | drive | SD:165-175 |

### 5.2 Built today: clear step before power-on (safe start step 2)

| Step | Action | Check | Source |
|---|---|---|---|
| 1 | with power off, `<t LOCO 0 1>` for 6313, 3176, 645 and 688 | | SSD:145-160 (PR #124, `eb7c37e`) |
| 2 | `<!>` | each loco's last report must be forward e-stop `<l LOCO x 129 y>`, else the run stops before ON | SSD:158-159 |
| 3 | person types `CHECKED` before every lap and drive (D-306), then the checklist, `ON` and `GO` | nothing pre-typed | SSD:207-210; CL:61 |
| 4 | only a person typing `ON` in that run powers the main track; nothing started at login or by a timer powers it | | SSD:184-191 |

### 5.3 Order of control (traffic planner, dry run)

| Step | Program | Decides | Source |
|---|---|---|---|
| 1 | `traffic_planner.py` | the plan: order, times, speed, turnouts wanted | TP:17-19 |
| 2 | `right_of_way.py` | may this train go into this block now | TP:20 |
| 3 | `dispatcher.py` | checks and releases a command (dry run) | TP:21 |
| 4 | EX-CSB1 | track power and motion | TP:22 |
| Note | "The planner is not connected to step 3. That needs its own design and the owner's approval (D-255)" | | TP:30; D-814 |

### 5.4 Dispatcher request states (built, dry run)

States `requested`, `validated`, `sent`, `confirmed`, `failed`, `cancelled`; live mode starts HALTED(startup); HALT reasons `startup`, `link_down`, `heartbeat_stale`, `unknown_outcome`, `unconfirmed`, `link_lost`, `ex_rail_error_reply`, `sensor_uncertain`, `framing_errors`, `command_refused`, `unknown_after_restart`, `track_power_off`; HALT clears only through `resume()` after a reply on the current link and only while track power is known ON (DD:60-99). Validation P1 to P7 then T1 to T7 (DD:101-124). Only `</ START n>`, `<Q>`, `<S>` are used; `<t>`, `<T>`, `<1>`, `<0>`, `<!>` and others are refused (DD:26-36). Every live serve needs a yes typed at its console (D-324).

### 5.5 Return after a master stop (PROPOSED, ESD 3.6)

| Step | Action | Device | Source |
|---|---|---|---|
| 1 | remove the cause, release every button | person | ESD:146 |
| 2 | all throttles to 0, also hand throttles | person | ESD:147 |
| 3 | RESET M: machines powered, still | SR-M, K-S | ESD:148 |
| 4 | RESET 1 and 2 at the hatches: both proven open; track stays off | hatch SRs | ESD:149 |
| 5 | RESET T: command station starts STOPPED, outputs off; refused while a hatch is not open | SR-T, K-T | ESD:150 |
| 6 | RESET A and B | station SRs | ESD:151 |
| 7 | confirm trains and cans; "clear stop"; RONALD sends speed 0 to every loco; "power on"; start the run | person, RONALD | ESD:152 |

After a hatch stop: steps 1, 2, 4 (that hatch), 5, 7. After EST: 1, 2, 5, 7 (ESD:154). A run is always started by a person; no automatic start after a power cut, a restart or a stop (D-752).

### 5.6 What RONALD does at every stop (PROPOSED rule, ESD 3.7)

| When | RONALD | Source |
|---|---|---|
| any stop report, dead district, silent board or node, lost link to the command station | sets every speed to 0 in its memory, deletes every waiting train order, refuses new ones | ESD:162 |
| after that | keeps "stopped" until a person gives "clear stop"; a returning link or supply never ends it | ESD:163 |
| "clear stop" | sends speed 0 to every loco before "power on" is accepted | ESD:164 |
| a throttle not at 0 | ignored until seen at 0 once | ESD:165 |
| a hatch shut on purpose | same, shown as "hatch shut" | ESD:166 |

### 5.7 Test-oval start-up (PROPOSED, TOS 8.1)

| Step | What | By | Source |
|---|---|---|---|
| 1 | feeders plugged as the stage allows; stop plugged in, not ON | person | TOS:796 |
| 2 | always-on bar on: Pi boots, nodes boot, hut 0 boots; no KITT service starts by itself | | TOS:797 |
| 3 | ON at the TRACK POWER STOP: both boards boot STOPPED, outputs off | person | TOS:798 |
| 4 | person starts the broker; it resets the command station itself and waits for the start line | person, broker | TOS:799 |
| 5 | identity and stage checked; CAN listen-only checked; Pi alive (200) and loop challenge (204) start; speed 0 to the session cab; hut 0 lamp red flashing | broker | TOS:800 |
| 6 | "clear stop", then "power on"; districts proven; lamp green | person, EX-RAIL, nodes | TOS:801 |

### 5.8 LIVE TEST light states (DESIGNED, PR #135)

| State | Looks like | Shown when | Source |
|---|---|---|---|
| Live | two 0.15 s flashes, 0.7 s dark | the live program sent `T` within the last 3 s | P135:41 |
| Unknown | self-flasher about 1 Hz | latched at every Mega start and watchdog trip: `T` stops without `E`, no word from the Pi for 3 s, Mega lost, hung or unpowered | P135:42 |
| No KITT test known running | dark | only from a fresh `E`, sent once after `<p0` confirmed; stays dark only while `K` keep-alive arrives | P135:43 |
| Owner answer | with no light acknowledged, track ON is warned, not refused; the light is not a safety device; write path (letters T, E, K) approved as a design; reflash and merge need their own yes | | D-314 |

## 6. Failure cases a source states, and what is not covered

### 6.1 Stated

| Fault | What happens | Source |
|---|---|---|
| Pi stops during a supervised drive (power, kernel hang, USB pulled, drive and guardian both killed, drive frozen) | loco keeps its last speed (cap 24 for 6313, 60 for 645) until track power is cut; a person's hand on the power cut is the stop; accepted for the test track only | CL:69-73; SD:221-239 |
| Drive program killed or crashed | guardian sends the stop sequence, waits 1 s for `<p0`, logs `mode=guardian` | SD:204-209 |
| Hand power cut during a drive | CSB1 keeps the stored speed; restore power only after the stop sequence has run | SD:241-249 |
| CSB1 restart | every output starts OFF, EX-RAIL starts fresh, the loco table empties | SSD:36-42 |
| Mega silent | lamp red flashing in 3 s; DTR reset after 3 s; after 3 resets in 60 s letters stay held | KMR:136-146 |
| PCA9685 stops answering | bar dark, fault line, retry each second | KMR:44-46 |
| Welded contact K-S, K-T, K4, or inside an SR | the second relay or contact cuts; RESET refused | ESD:274-276 |
| Broken stop wire; channels shorted | stop | ESD:277-278 |
| Both contact blocks off or button jammed | that button is dead ("weak: test press only") | ESD:280 |
| Loop supply lost | as a master stop; RESET needed | ESD:283 |
| 15 V supply fails and returns | K-V drops SR-T: track stays dead until RESET T | ESD:284 |
| Very short 15 V dip with K-V welded | command station restarts STOPPED, outputs off ("weak: a program's work, ST4") | ESD:285 |
| Zone node program closes K-H by mistake after a station stop | RESET A or B can feed the rails and a stored speed starts the train ("weak") | ESD:287 |
| RONALD sends an old speed after a return | train starts after "power on" ("weak") | ESD:288 |
| RONALD dead | every stop works; the command station stops the trains "(planned)"; screen dark | ESD:289 |
| Status opto wrong | stop works, the screen may lie; second fact disagrees | ESD:291 |
| RESET held or taped | SR wants press and release; RESET refused | ESD:293 |
| Traffic planner faults (late train, missing train, report makes no sense, planner error, no order found) | the planner holds trains or plans again (full table) | TP:96-116 |
| Dispatcher send faults | link down before a byte: failed, HALT; partial write or timeout: failed `unknown_outcome`, never retried | DD:80-84 |
| KITT LINK starts | every block UNKNOWN until a live report; replayed readings dimmed | D-310 |
| Remote session (SSH, tmux, screen, mosh, screen-sharing server) | KITT LINK view only in every mode; every stop stays available | D-495; D-496; D-497; PM:333; `remote_session.py`:1-9 |

### 6.2 Not covered (a source says so)

- CSB1-side Pi-alive expiry: required by D-441 and D-670; not built; EX-RAIL on main has no overload or Pi-alive handler (EXR read 2026-12-27: routes 1, 2, 3, 101 and sequence 201 only).
- Lined latch that expires on its own: required before any automated run (D-400 (1)); not built (CL:83-84).
- Latching TRACK POWER STOP: not fitted (CL:59-60).
- No designed path takes block occupancy to EX-RAIL, so EX-RAIL has none with the Pi offline (COM:24, P5-107).
- A stop does not free a trapped hand; the fridge's 120 V stays on (ESD:16).
- "No safety rating is claimed" for the stop design; safety relay and every other stop part not chosen (ESD:347).
- The modes "are not a security boundary; the Pi login is" (PM:105-110).
- KITT LINK is not a safety device; never used to decide power is off (CL:86; LM:13-15).
- LIVE TEST window dark when the whole enclosure is unpowered (P135:70-73).
- Stops after RESET at A and B stay dead only through the zone node program until the wired latch is drawn (ESD:117).
- Program hang while a machine steps: the button still stops the motor, but RESET would start it again (ESD:233).
- `kitt_mega`: "a board that still acknowledges writes but has a stuck output isn't detected" (KMR:54).
- Hold-off: "no live lap testing with locomotives until the train side of the unloader's 'train clear' interlock is developed" (D-481).
- Test oval definition "has not passed" its review rounds (TOC:5).

## 7. Conflicts between sources

| # | Topic | Source A | Source B | Newer or governing |
|---|---|---|---|---|
| C1 | Mega power | KMR:57 "The Mega is powered from the Pi's USB port"; MIO:15 the same | D-242 (own supply, USB data only, 2026-12-19); INS:136-142; INV:2383 | D-242 and INS govern; KMR not updated |
| C2 | CSB1 supply voltage | SYS:59-66 "12 V DC (BOM)"; ENCP:11 "12 V, 4 A or more" | FIN F-1 / D-687: kit with a 15 V 5 A supply; TOS:29, 140; ESD:79-82 | D-687 (2026-12-24) |
| C3 | How debug or developer mode is entered | CL:50-51 and SAF:47-49 "entered only from admin mode"; TD:3 "throttle debug only from admin mode" (2026-12-11) | PM:57-68, 349 `dev` "from normal or admin mode" (owner, 2026-12-12) | Not resolved; SAF:11 says CLAUDE.md governs |
| C4 | People at live runs | CL:57-58, SAF:81 two-person rule at the full layout | D-580, D-628 one person for every supervised run (2026-12-22/23); D-749, D-750 normal deliveries unattended after acceptance (2026-12-25) | D-750 newest; CLAUDE.md wording PR not done; until acceptance no unattended run (D-750) |
| C5 | Live test track without a stop | DD:10-12 "The test track layout may be run live by one person without an e-stop" | D-441: latching TRACK POWER STOP before the first live run; CL:59-60 | D-441 |
| C6 | Dispatcher live sign-off | DD:49-50, 149 `live_signoff` "YYYY-MM-DD name + name" | D-324: no standing sign-off; a yes at the console for each live serve | D-324 |
| C7 | SSH on the Pi | DR:109 "Enable SSH"; DR:113 `ssh pi@<pi-ip>` | D-544 (2) no SSH, firewall blocks all incoming | D-544 |
| C8 | MQTT broker exposure | DEP `deploy/mosquitto/kitt.conf`:9 offers `listener 1883 0.0.0.0 # LAN-accessible` | D-553 (4) reading: no listener reachable off the Pi | D-553 (reading to confirm) |
| C9 | MQTT as the bus | SVR:5-6, 18, 41 "All services assume MQTT is the shared bus"; ARC:17 "MQTT broker: Message bus between all components" | code: no MQTT client in `services/` (stdlib only, CL:104); real IPC is Unix sockets and serial (P1 to P4) | code on main |
| C10 | Where the TRACK POWER STOP cuts | ENCP:59-60 (2026-12-12): in the CSB1's DC input lead | TOS:30, 283 (2026-12-24): mains side of both 15 V supplies; FS1:408-409 (2026-12-24): after master contactors K-M | ESD:44-54 (2026-12-25, v2): EST opens K-T at the 15 V supply outputs; the 120 V side "too slow" | ESD v2 newest; all PROPOSED; D-441 sets only "latching, wired so release cannot restore stored speeds" |
| C11 | Master stop hardware | FS1:483 (2026-12-24): latching buttons in a 24 V loop holding contactors K-M on the mains side; nine buttons, four master | ESD:44-48, 362-368 (2026-12-25): SR-M, SR-T and six G7SA at the supply outputs; ten buttons | ESD newest; both PROPOSED |
| C12 | Isolator data chip | COM:46 map "ADuM3160 (D-327)" | INV:91 "Adafruit 2107 (ADuM4160 for data, ADuM5000 isoPower for power)" | INV (primary) |
| C13 | `</ KILL ALL>` in the stop sequence | SD:161 (built): first command of the stop sequence | TOS:585 (draft): removed from every sequence because it deletes every EX-RAIL task including a guard loop | main is built; TOS proposed |
| C14 | Lamp letters | KMR:91 `R` red steady = track power off (built) | TOS:753: broker sends only `G` and `F`; `R`, `B`, `Y` never sent; "no lamp state means off or safe to touch" | proposal against built |
| C15 | Common ground in the enclosure | ENC:36 "grounds are common" (2026-12-12 concept) | INS:160-165 "There is no common ground point" (post-fault, D-327) | INS |
| C16 | BD20 inputs | INS:39-46 BD20 LOGIC on hut 0 D24 to D29; KMI:78-80 D24 | D-587 PQ-115 BD20 detectors on the turnout Megas, reported on CAN (2026-12-22); TOS:586 says hut 0 BD20 to be removed | D-587 |
| C17 | Who attends deliveries | D-518 DR2 every delivery a supervised live test; D-628 | D-749, D-750 | D-750 |
| C18 | Station bus medium | D-501 (3), D-503 "CAN or RS-485 on Cat5e"; M-04 huts on RS-485 | FS1:525-534 RS-485 for stations; D-702 (2) reading "a separate station bus on Cat5e, as the node bus", to be confirmed | open |
| C19 | Rev H link to the Pi | P160 README board table: "Its USB-C port is the link to the Pi (D-267)" | P160 README:34-37 and D-333: on the layout J5 only; USB-C bench only | D-333 |
| C20 | Enclosure position | FSL:389-391 near the electrical middle of the track; FS1:542 at E2 with unloading at D | D-746 proposal: cupboard in or at the wellness room for Phase 1 (after D-733 made the wellness room Phase 1) | open (D-543 waits for the report) |
| C21 | PR #143 base | PR body: stacked on #139 | D-421: #139 superseded; chain "#109, then #143"; #109 replaced by #200 (D-429) | PR needs rework before merge (NOT KNOWN who) |
| C22 | Block occupancy lights on hut 0 | (PR #139 design, PCA9685 0x46, OE D4) | D-421: no longer on hut 0 | D-421 |
| C23 | 15 V lead | TOS:140 "Leads are never cut"; TOS:300 "Supply's own lead, uncut" | ESD:79-82, 311: K-T1 and K-T2 in the 15 V plus line, 1.3 mm2 wire, terminal then 2.1 mm barrel | not resolved; ESD newer |
| C24 | Live test light and lamp on the oval | P135 and ENC: LIVE TEST cell on the panel | TOS:34-36: on the oval hut 0 shows the three track-power lamps only; LIVE TEST not listed | open |

## 8. Not known, and who finds out

| # | Item | Who finds out |
|---|---|---|
| N1 | Whether the replacement Pi, M.2 HAT+ and 27 W supply are ordered (FIN F-2 "order not recorded") | host |
| N2 | Pi supply: replace regardless of H6 or reuse (Q-131) | host |
| N3 | Hut 0 supply input and voltage (Q-132); which 5 V supply feeds the temp bar PCA9685 and EPICAC | coordinator (Phase 5 power proposal), host decides |
| N4 | Enclosure (cupboard) position at full size and in Phase 1; screen position (D-543, D-746) | coordinator for the report; host decides |
| N5 | Enclosure contents, heat and ventilation at full size; where the e-stop loop enters it (FSL:393-394) | coordinator (enclosure design) |
| N6 | Isolation rating of the Adafruit 2107 (not on the shop page, D-686; PA-14) | coordinator (datasheet read) |
| N7 | Lead from isolator 1 to the command station with VBUS open: part and make (D-686) | coordinator, host builds |
| N8 | Whether the command station runs from the 15 V supply with the USB 5 V wire removed (ESD ST7) and is "dead" with 15 V cut | bench test after delivery, host |
| N9 | Behaviour of the kit 15 V 5 A supply in a short; maker, model, Canadian mark, earthing (TOS U-2, U-3; ESD:95) | host reads the label on arrival |
| N10 | Safety relay type, buttons, loop supply, optos, K-SC, K-V, damping parts, clamps, serial adapter, hut 0 stop input pins (ESD:347) | coordinator (stop design), host decides |
| N11 | TRACK POWER STOP part and where it cuts (C10); whether the test-oval candidate has a Canadian mark and stays off after a mains cut (TOS U-9) | coordinator, host decides |
| N12 | Station bus medium and adapter (C18) | coordinator (design), host decides |
| N13 | CAN adapter listen-only support, terminator switch, current behind the isolator (TOS U-17) | bench check on arrival |
| N14 | Keyboard wired or wireless (PQ-118 waits for the report) | host |
| N15 | Which hut 0 pin drives the LIVE TEST hold; light colour; place; unpowered-panel gap acceptance (P135 questions 1, 2, 4, 5) | host |
| N16 | Whether the wdt_bench test passes on this Mega's bootloader (D-216) | host at the bench |
| N17 | Who reworks PR #143 onto main after #139 was superseded | coordinator |
| N18 | Office network details (Wi-Fi network, firewall product, NTP source) beyond D-544 | host |
| N19 | Who writes `stop_status.json` and `estop_status.json` (KITT LINK reads them; "a later program") | coordinator (stop design follow-up) |
| N20 | The Pi-side programs of the proposed central control: broker, CAN reader, station bus service (TOS lists P6, P7, P15, P16, P17 TO WRITE) | coordinator |
| N21 | UPS for the Pi: wanted or not (FSL:353) | host |
| N22 | Code-base size and split (asked for a report page, D-753) | coordinator (count on main) |
| N23 | Debug mode entry rule (C3) | host decides by a CLAUDE.md wording PR |
| N24 | Pi operating system version for the replacement; DR assumes Raspberry Pi OS Lite or Desktop (DR:107) | host at install |

## 9. Proposed connection diagrams (plain text, one page each)

Legend: `==P==` power, `--L--` logic, `~~T~~` track (DCC on rails), `[ ]` device, `(iso)` USB isolator, `{ }` not built or proposed. Each page is for the report's diagram sheets; the status of each block is in sections 2 to 4.

### 9.1 Page H1: RONALD, central control and its links

```
  WALL OUTLET 120 V --{GFCI, full layout only, D-451}--+
                                                       |
     ALWAYS-ON BAR =====P=====+==========+==========+==+=======================+
                              |          |          |                          |
                     [Pi 27 W supply] [screen] [hut 0 supply 9 V?]    [12 V node supplies]
                              |P 5.1 V                |P (Q-132)                |P
                              v                       v                        v
   +------------------- [RASPBERRY PI 5 (PI-01)] ---------------+          {turnout and zone nodes}
   | USB1 --L-- (iso 1) --L-- {VBUS-open lead} --L-- [CSB1 command station J114]   ~~T~~ main, PROG
   | USB2 --L-- (iso 2) --L-- {SH-C30G CAN, listen only} --L-- CAN Cat5e chain --- {nodes}
   | USB3 --L-- (iso 3) --L-- [HUT 0 MEGA USB-B]                                    (no USB to booster)
   | USB4 --L-- [keyboard]           HDMI --L-- [screen]          Wi-Fi --L-- office network (client, outbound)
   | {USB  --L-- (iso) --L-- USB/RS-485 --L-- station bus Cat5e, 19,200: elevator, fridge, unloader,
   |                                           wall lift, hatch 1, hatch 2, BOS-1}
   | {USB  --L-- (iso) --L-- 3.3 V serial adapter --L-- BOS-1 (until it joins the station bus)}
   | {USB  --L-- serial adapter --L-- Rev H J5 (ISO7742DWR on the board), one per machine}
   +-- header J8: nothing of the layout (D-267); M.2 HAT+ only ------------------------------+

   [CSB1 command station] --L-- RailSync --L-- [CSB1 booster] ~~T~~ A1, A2
   15 V kit supplies ==P==> {K-T1, K-T2 contacts} ==P==> each CSB1   (stop design, PROPOSED)
```

### 9.2 Page H2: emergency stop chain (PROPOSED, ESD)

```
  LOOP SUPPLY 24 V 1 A, floating, 1 A fuse ==P==+
                                                |
  SR-M ch1  S11--MS1.1--ES5.1--MS2.1--ES6.1--S12      (W80, 4 x 22 AWG, 35 m)
  SR-M ch2  S21--MS1.2--ES5.2--MS2.2--ES6.2--S22
  RESET M --L-- rest contacts K-S1a, K-S1b, K-S2a, K-S2b
     SR-M c1 --> coils K-S1a, K-S1b      SR-M c2 --> coils K-S2a, K-S2b
     SR-M c3, c4 --> into SR-T channels

  SR-T ch1  S11--SR-M c3--K4a.3--K-V1.1--K-V2.1--EST.1--S12
  SR-T ch2  S21--SR-M c4--K4b.3--K-V1.2--K-V2.2--EST.2--S22
  RESET T --L-- rest contacts K-T1, K-T2
     SR-T c1 --> coil K-T1    SR-T c2 --> coil K-T2

  15 V supply 1 ==P==+--100 ohm--coil K-V1
                     +==K-T1==K-T2==> command station
  15 V supply 2 ==P==+--100 ohm--coil K-V2
                     +==K-T1==K-T2==> booster
  each 24 V machine supply ==P== 4 A fuse ==K-S1==K-S2==W17==> machine terminal block (100 uF + clamp <38 V)

  Station loops: ES1 -> SR track lift, SR fridge;  ES2a+ES2b -> SR unloader, SR wall lift
     station SR c1 ==> Rev H J2 motor feed   c2 ==> brake feed, opto --L--> Rev H J6 --L--> J5 --L--> station bus
     station SR c3, c4 --> rail relays K-R1, K-R2 (rails at A or B dead)
  Hatch: 24 V -- ES3.1 -- magnet, SR1 -- ES3.2 -- 0 V;  SR1, SR2 --> K4a, K4b ==> rails of hatch output; K4a.3/K4b.3 in SR-T

  Status to RONALD (light only, cannot hold a stop):
     opto across K-S1 coils --L--> hut 0 input (pin not chosen) --L--> USB (iso 3) --> Pi
     opto across K-T1 coil  --L--> hut 0 input (pin not chosen)
     hatch SR c3 --L--> hatch node --L--> CAN (listen only) --> Pi
     Pi --> services/data/estop_status.json --> KITT LINK Run mode (indication only)
  NO STOP PATH THROUGH THE PI (D-509).  Fridge 120 V not cut.  Pi, hut 0, nodes stay energized.
```

### 9.3 Page H3: hut 0 (enclosure Mega) pins

```
  [HUT 0 MEGA 2560] <==P== own floating supply (barrel, voltage Q-132)      USB-B --L-- (iso 3) --L-- Pi
     D33 --220 ohm-- green LED --| GND     (track power on)
     D32 --220 ohm-- red LED ----| GND     (off steady / unknown flashing)
     D31 --220 ohm-- yellow LED -| GND     (short; not sent yet)
     D20 SDA, D21 SCL --L-- ribbon 2, 4 --L-- [PCA9685 0x43 temp bar] -- 10 LEDs (470 ohm to 1 kohm, sourced)
     D5  --L-- ribbon 6 --L-- PCA9685 OE (pull-up ~1 kohm at the board: dark on reset)
     {D30 --L-- opto --L-- call card K-CALL timer}      {A6 <--L-- opto <-- K-CALL pole 2}
     {A7 <--L-- IN USE key switch pole 2}
     {pin ? <--L-- opto across K-S1 coils (master stop)}   {pin ? <--L-- opto across K-T1 coil (track stop)}
     {pin ? --L-- opto --L-- LIVE TEST one-shot hold; ribbon 10}
     {A14 --L-- fan MOSFET gate (pull-up: fans on at reset)}
     D24 (old BD20 B1, superseded D-587)    D17 RX2 (old Grove reader, to be removed D-446)
     D0, D1 USB serial   D18, D19 kept free   never a bus transceiver on Serial0 (M-05)
  {EPICAC board, driver not chosen} <==P== enclosure 5 V supply about 0.5 A, never Mega pins
```

### 9.4 Page H4: software, what runs where

```
  ON THE PI (RONALD), Python stdlib only:
    KITT LINK (link_monitor, GTK)  -- view only; reads taps, usbmon, files; writes services/data files only
        tabs: Monitor, Alarms, Sensors, System, Schedule, Statistics, Orders, Run mode, Console;
        admin: Users & totals, Roster;  developer: Test & routes, cirKITT Designer
    mega_feed (user systemd service)  -- sole owner of hut 0 port; lamp socket; bar letters
    supervised lap (lap_scheduler supervised)  -- live sender; refused live today (D-302, D-323)
    supervised drive + drive_guardian  -- live sender; refused live today (D-323; 645 also D-373)
    prog_reader  -- programming track read only, person at terminal types YES per read
    Throttle window  -- DRY RUN (DRY_RUN = True); STOP and EMERGENCY STOP always active
    dispatcher.py  -- dry run gate; live needs armed transport, store, yes at console (D-324)
    right_of_way.py  -- advisory
    traffic_planner.py  -- dry run, plans and prints (D-814)
    occupancy engine  -- HALT latch; unknown = occupied
    orders service  -- SQLite services/data/orders.db
    scaffolds: train_orchestrator, sensor_gateway, loadcell_monitor, display_dashboard (MQTT names only)
    {broker P7, CAN reader P6, station bus service, Pi-alive sender}  -- TO WRITE (TOS)
  ON THE COMMAND STATION (EX-CSB1): CommandStation-EX, EX-RAIL (myAutomation.ino: routes 1, 2, 3, 101;
    sequence 201); ENABLE_WIFI false; {Pi-alive expiry, lined latch expiry, trip latch}  -- not built
  ON HUT 0: kitt_mega 2 (merged, not flashed); {AVR watchdog, PR #143}
  ON EACH MACHINE: Rev H firmware {heartbeat, latched STOP, no motion at power-up}
  NETWORK: Wi-Fi client, outbound only; no SSH, no screen sharing, no listener off the Pi
  LINKS INSIDE THE PI: kitt-link.sock (taps) --> KITT LINK;  kitt-mega-lamp.sock --> mega_feed;
    kitt-lap-control.sock (MUTE) --> lap;  {viewer intents up/down/stop/finish/estop --> drive, PR #130}
```

### 9.5 Page H5: permission modes

```
  NORMAL (everyone at the Pi) ---- `admin` + Pi password (PAM sudo, sudo group) ----> ADMIN
       |                                                                              |
       +------------------------ `dev` + Pi password ---------------------------> DEVELOPER (admin + switches)
  ADMIN: runs KITT, bypasses nothing; 15 min idle.  DEVELOPER: 10 min idle, 60 min limit, every switch ON at start,
         each flip logged first, all back ON at exit.  X13 occupied block by hand, X14 throw without IR check:
         not built, refused in every mode (CL:40-41).
  NEVER BYPASSED (N1 to N14): hardware e-stop, stop sequence, power-off on a fault, deadman 2 s, audit,
         raw-command lists, nothing automatic on UNKNOWN, one CSB1 port owner, remote = view only.
  REMOTE (SSH, tmux, screen, mosh, screen-sharing server running): view only in every mode; every stop stays.
  STATION DEBUG MODES (D-504): one per station, several at once; never bypass hand and pinch protections (D-510 (3)).
```
