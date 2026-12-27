# Fact sheet B: turnouts (points, servo, spring, position switches, frog, IR beams, turnout hut, lined confirmation, DCC accessory decoding)

Written 2026-12-27 for the rev100 report (D-824). Read only: nothing was built, bought, flashed, powered, posted or edited in a repository. Every row has an id and a source. A row with no source is not a fact and is not here; gaps are in section 8.

**Status words.** BUILT-TESTED: a source says it was tested on the bench or the track. BOUGHT: in hand or ordered, by a decision or the finance record. DESIGNED: drawn or written, not built (a draft is marked "draft"). PROPOSED: an open idea, no decision. NOT KNOWN: no source.

**Overall status.** No turnout hut exists and no hut program is written. The test oval has its four Peco turnouts laid and four servos glued on top of the board with a steel wire to the tie bar; the servo wires are not connected (D-730, D-732; `review/stakeholder-report-print/chapters/50-turnout.html`). Everything else on this sheet is on paper. No power may return to the layout before D-215 as amended by D-451 is met (`main:docs/SAFETY.md:50-69`).

---

## 1. Scope

### 1.1 Subsystems covered

1. Turnout track hardware: Peco Electrofrog turnout, blades, tie bar, the Peco over-centre spring that holds the points, the servo and its steel wire link.
2. Point position switches (two microswitches per turnout) and the contact circuit.
3. Frog: frog isolation, the two frog relays (route relay K-RT, frog-enable relay K-FE) and the frog feed.
4. IR clearance beams (three per turnout, 38 kHz) at the ends of the turnout.
5. The turnout hut: its controller (Arduino Mega 2560 with sensor shield), node board, regulators, keep-alive, undervoltage monitor, servo relay, DCC inputs, CAN interface, lamp drivers, fuses, plugs, enclosure, 12 V feed.
6. DCC accessory command decoding at the hut (PR 121 and the later D-412 tap design).
7. Lined confirmation from the hut to EX-RAIL (D-249; PR 280; the test-oval draft's latch scheme).
8. One controller for two turnouts (D-387, D-539, D-802).
9. Turnout wiring from the turnout to the hut.

Signals and block lights, RFID readers, BD20 detectors, CAN network topology and track power are separate sheets; they appear here only where they connect to the hut.

### 1.2 Sources read (key used in this sheet)

| Key | Source | Kind and standing |
|---|---|---|
| DEC D-nnn Lx | `decisions.md` on branch `coordination`, line x | Host and owner decisions; latest on a topic wins |
| main:path:line | `origin/main` at fetch 2026-12-27 | Merged repo text |
| SAF | `main:docs/SAFETY.md` | Merged safety rules |
| HWR | `main:docs/hardware-reference.md` | Merged |
| INST | `main:docs/om/installation.md` (merged with PR 147) | Merged O&M text |
| PROD | `main:docs/om/products.md` | Merged O&M text |
| FLO | `main:docs/om/full-layout.md` | Merged O&M text, "proposed" |
| INV | `main:hardware/wiring/inventory.toml` | Merged, hut-0 era plan |
| SYS | `main:hardware/wiring/kitt-system.toml` | Merged |
| OVR | `main:kitt/layouts/oval-4x8/README.md`, `.../myAutomation.ino`, `.../occupancy.toml` | Merged |
| CSK | `main:kitt/ex-csb1/myAutomation.ino` | Merged, the old flashed sketch |
| CKT | `main:services/pi_services/cirkitt_turnout.py` (PR 268, merged D-688) | Merged checker |
| PRT | `main:hardware/parts/servo-hobby.toml`, `microswitch-spdt.toml`, `ir-foul-sensor.toml`, `ir-foul-emitter.toml` | Merged generic part files |
| PR280 | PR 280 head `eddaa0e`, `docs/turnout-confirmation.md` | Open PR, SAFETY, docs only |
| PR121 | PR 121 head `d41f9a7`, `docs/dcc-accessory-turnouts.md` | Open PR, 2026-12-13, largely superseded |
| PR193 | PR 193 head `f984900`, `docs/turnout-clearance-sensors.md` | Open PR |
| PR263 | PR 263 head `c3d0692`, `docs/cror-signals.md` | Open PR |
| PR122 | PR 122 head `1c1482b` (block hut CAD) | Open PR, 2026-12-13; file list only read |
| TIL | `coordination:review/turnout-interlock-2026-12-21.md`, Part A | Approved "as written" for D-330's gate by D-395 (DEC L192) |
| DCCF | `coordination:review/dcc-feed-to-nodes-2026-12-21.md` | Basis of D-412 |
| TOS | `coordination:review/drafts/test-oval-2026-12-24/test-oval-system.md` | DRAFT revision 4, 2026-12-24, line 1: "Do not build, buy or quote from it". The most detailed node design |
| OBN | `coordination:review/drafts/test-oval-2026-12-24/oval-B-node.md` | DRAFT backup, line 1 same warning |
| PS:name | `coordination:review/part-sheets-item-j/<name>.toml` | Team part sheets with cited maker pages (status "partial") |
| HUT | `coordination:review/drafts/host-questions-2026-12-25/signal-parts/` `build_hut.py`, `hut_part.html`, `hut2_part.html`, `servo_top.html`, `overview_part.html`, `wiring_part.html` | Sheets behind the 219-page sample's turnout pages; paper design |
| LHD | `coordination:review/lift-and-hatch-design-2026-12-25.md` | Paper design; hut changes only |
| FIN | `coordination:finances.md` | Purchase record |
| FHC | `coordination:review/hardware-check-2026-12-25/hut.md` | Fable pin-by-pin check (lead; findings quoted as its findings, not re-verified here) |
| FSC | `coordination:review/full-size-connections-fable-2026-12-25.md` | Fable full-size check (lead) |

Also listed for the task and checked for turnout content: PR 160, 189, 282, 290, 289, 267, 105, 135, 143 (no turnout hardware found in their titles or file lists; not read further). `main:docs/full-size-layout.md` and `main:docs/block-lights.md` were not read line by line for this sheet.

---

## 2. Hardware

### 2.1 Turnout, points, spring, servo, link

| Id | Part | Model or part number | Qty | Where it sits | Status | Source |
|---|---|---|---|---|---|---|
| TH-01 | Turnout | Peco code 100 Electrofrog, SL-E88 (right) and SL-E89 (left) as a pair | Oval 4 (T1 to T4); 6 large turnouts in hand by invoice | Laid on the test oval, T1 to T4 | BOUGHT, laid | DEC D-541 L338 (item 4, the pair); D-737 L534 (6 in hand); D-567 L364 ("laid Peco Electrofrogs") |
| TH-02 | Model at each oval position | T1, T3 = SL-E88; T2, T4 = SL-E89 | 4 | Oval | DESIGNED (plan); "to confirm under each turnout" | TOS:103-108 |
| TH-03 | Turnout modification | Frog isolated, closure rails bonded; factory blade-to-frog link cut; meter checks first with the track unpowered | 4 | Each laid turnout, lifted | DESIGNED (decided, not done) | DEC D-567 L364 (JQ-7); INST:122-123 |
| TH-04 | Spring holding the points | Peco over-centre spring, kept in the turnout | 1 per turnout | In the turnout | Decided (D-579); part of TH-01 | DEC D-579 L376 |
| TH-05 | Servo | Adeept AD002 | 8 in hand; 1 per turnout | Glued on top of the board beside the track, arm up | BOUGHT; fitted on the oval, 3 wires not connected; not tested | DEC D-687 L484; D-730 L527; D-732 L529 |
| TH-06 | Servo figures (seller, not a datasheet) | 2.0 kg/cm at 4.8 V; 0.11 s per 60 degrees at 4.8 V; 180 degrees; metal gears | | | Unverified seller listing | `review/drafts/test-oval-2026-12-24/oval-E-build.md:195-196` via `facts/servo-and-points.md:47` (lead) |
| TH-07 | One servo model for turnouts and zone arms | Datasheet read before any order | | | Decided | DEC D-645 L442 |
| TH-08 | Link, servo to tie bar | Bent steel wire with a small loop to the end of the tie bar | 1 per turnout | Servo arm to tie bar | BOUGHT (piano wire for the turnout servos); fitted per D-730 | DEC D-730 L527; FIN:69 ($15.88 CAD) |
| TH-09 | Link (earlier design) | Springy omega loop, 0.5 to 0.8 mm steel wire | | | DESIGNED (draft) | TOS:920 (step 5) |
| TH-10 | Servo bracket, switch bracket, link, box | Not designed | 1 set per turnout | | NOT KNOWN (TO DESIGN) | TOS:210 (item 48a) |
| TH-11 | Generic servo part file | `servo-hobby`: model not chosen, no rating recorded | | | Repo placeholder | PRT servo-hobby.toml:2-6 |

### 2.2 Point position switches

| Id | Part | Model or part number | Qty | Where | Status | Source |
|---|---|---|---|---|---|---|
| TH-12 | Point contacts | Microswitches, not reeds, on the tie-bar side of the linkage | 2 per turnout | At the tie bar | Decided (D-567 JQ-4) | DEC D-567 L364 |
| TH-13 | Microswitches in hand | "Micro Switch 5A / 250V", maker and model not recorded | 16 in hand; oval uses 8 | Not fitted | BOUGHT | DEC D-687 L484; D-737 L534; TOS:186 (item 28) |
| TH-14 | Switch form | Change-over (SPDT); SW-N pressed at normal end, SW-R at reverse end | 2 per turnout | Tie bar | DESIGNED (draft) | TOS:495 |
| TH-15 | Contact lead | 4-core 24 AWG, under 0.3 m; plug Molex KK 254 class, 2.54 mm, locking ramp, 4 pins | 1 per turnout | Switches to hut | DESIGNED (draft); plug part TO SELECT | TOS:241 (item 64), 403 (L14), 557 |
| TH-16 | Contact wetting resistor | 100 ohm 1 W, node X to 0 V | 1 per hut | Hut board | DESIGNED (draft) | TOS:230 (item 58), 502 |
| TH-17 | Generic part file | `microswitch-spdt`: model not chosen, contact rating UNVERIFIED | | | Repo placeholder | PRT microswitch-spdt.toml:2-6 |
| TH-18 | Two end-of-travel contacts required | "points proven by two end-of-travel contacts, lined only when sensed and fresh" | 2 per turnout | | Decided | DEC D-395 L192; D-204 L74 (point-position sensor per turnout) |

### 2.3 Frog relays and frog feed

| Id | Part | Model or part number | Qty | Where | Status | Source |
|---|---|---|---|---|---|---|
| TH-19 | Route relay K-RT (picks frog rail) and frog-enable relay K-FE (makes or breaks frog feed) | Omron G2R-1-E DC5, SPDT, 16 A | 2 per turnout; 8 for the oval (10 on the order list) | Hut board edge | DESIGNED ("APPROVED, 10 on the order list"; no order in FIN) | TOS:187 (item 29); PS:omron-g2r-1-e-dc5:2 |
| TH-20 | G2R-1-E contact rating (older Omron catalogue copy) | 16 A at 30 VDC resistive; 8 A at 30 VDC inductive; min load 100 mA at 5 VDC; UL/CSA 16 A 30 VDC NO contact only | | | Read by team from RS copy K13-E1-11A; NC rating not verified | PS:omron-g2r-1-e-dc5:136-148 |
| TH-21 | G2R coil | 5 VDC, 106 mA, 47 ohm; must-operate 70 % | | | Team sheet (derived from table order) | PS:omron-g2r-1-e-dc5:14, 34; PS:omron-g2r-2-dc5:112 |
| TH-22 | Coil driver for K-FE and K-RT | Logic-level N-MOSFET, 0.5 ohm or less at 4.5 V gate, 30 V or more | 2 per hut | Hut board | NOT KNOWN (TO SELECT, U-41) | TOS:194 (item 34a) |
| TH-23 | Flyback diodes | 1N4148, one per relay coil | 4 per hut | Hut board | DESIGNED (draft) | TOS:229 (item 57) |
| TH-24 | Relay sockets | Omron P2RF screw-terminal sockets | 4 per hut | Hut board | Draft lists them; D-735 found the relays do not fit them (see TC-12) | TOS:189 (item 31); DEC D-735 L532 |
| TH-25 | Frog feed wire | 18 AWG, under 0.3 m, from the turnout's own stock rails; frog plug 3.81 mm pluggable screw terminal, 3 pins | 1 per turnout | Rails to hut | DESIGNED (draft) | TOS:505, 532, 553 |
| TH-26 | Frog relay rating | Must take a 5 A district short until the command station trips; the rating question waits for the stakeholder report | | | Requirement decided; rating open | DEC D-395 L192; D-541 L338 (item 7) |

### 2.4 IR clearance beams

| Id | Part | Model or part number | Qty | Where | Status | Source |
|---|---|---|---|---|---|---|
| TH-27 | Beam receiver | Vishay TSSP4038, 38 kHz | 3 per turnout; 12 for the oval | Each side of the track, posts fixed to the baseboard | DESIGNED (decided part; receivers TO BUY) | DEC D-416 L213; D-403 L200 (3 IR beam pairs per node); TOS:196 (item 36) |
| TH-28 | Beam emitter | Vishay TSAL6200, 940 nm, with 180 ohm | 3 per turnout | Opposite each receiver | DESIGNED ("emitters APPROVED") | DEC D-416 L213; TOS:196 |
| TH-29 | TSSP4038 facts (Vishay 82458 rev 2.4) | Supply 2.0 to 5.5 V; active-low output on a 38 kHz burst at 940 nm; 33 kohm internal pull-up OUT to VS; IO abs max 5 mA; directivity +/-45 degrees | | | Team part sheet from the datasheet | PS:vishay-tssp4038:5-46, 93 |
| TH-30 | Beam positions | One beam across each of the three tracks leaving the turnout, each at least 55 mm along the track outside the part that moves or fouls (estimate, set on the bench) | 3 per turnout | Toe, and each leg beyond its clearance point | DESIGNED (draft, estimate) | TOS:712 |
| TH-31 | Beam positions (PR 193 form) | Beam P across the moving points; beams S and D across each route at its clearance point; height about 5 mm above railhead (est.); short black shrouds | 3 per turnout | As named | DESIGNED (open PR) | PR193:21-24, 46-67 |
| TH-32 | IR lead | 6-core 24 AWG, under 0.3 m; 2 x 3 boxed IDC header (6 pins) | 1 per turnout | Beams to hut | DESIGNED (draft); see TC-16 (8 wires needed) | TOS:243 (item 66), 558 |
| TH-33 | Generic part files | `ir-foul-sensor` (TSSP4038) and `ir-foul-emitter` (TSAL6200): pins and ratings UNVERIFIED | | | Repo placeholders | PRT ir-foul-sensor.toml:2-24; ir-foul-emitter.toml:2-18 |

### 2.5 Turnout hut (controller, board, enclosure)

| Id | Part | Model or part number | Qty per hut | Where | Status | Source |
|---|---|---|---|---|---|---|
| TH-34 | One controller per turnout, in its own trackside hut | | 1 | Beside its turnout | Decided | DEC D-250 L105; D-387 L184; D-456 L253 |
| TH-35 | Controller | Arduino Mega 2560 (Keyestudio KS0002 Mega 2560 R3), tag `MEGA-NODE-TC-01` to `-04` | 1 (oval 4 + 1 bench) | Hut | Working assumption until the Phase 5 evaluation (D-408 note, D-539); purchase approved (F-3), order not recorded | DEC D-408 L205; D-444 L241; D-539 L336; TOS:183 (item 25); FIN:15 |
| TH-36 | Sensor shield | Keyestudio KS0006; power jumper removed, blue terminal empty | 1 | On the Mega | DESIGNED (APPROVED, not ordered) | TOS:184 (item 26) |
| TH-37 | 5 V regulators | Murata OKI-78SR-5/1.5-W36-C, 5 V 1.5 A switching, input 7 to 36 V, current limit 2.5 / 3.5 / 5.0 A (min/typ/max) | 3 (logic, accessory, readers) | Hut board | DESIGNED (5 APPROVED, 8 more needed for the oval) | TOS:190 (item 32), 313-317; PS:oki-78sr-5-1-5:2, 27, 96 |
| TH-38 | Keep-alive relay K-KA, servo relay K-SV | Omron G2R-2 DC5, DPDT, 5 A at 30 VDC; min load 10 mA at 5 VDC | 2 | Hut board | DESIGNED (TO BUY) | TOS:188 (item 30); PS:omron-g2r-2-dc5:2, 136-141 |
| TH-39 | Keep-alive timer | TI CD74HC123E, retriggerable monostable, about 100 ms | 1 | Hut board | DESIGNED (TO BUY; R, C open, U-27) | TOS:191 (item 33) |
| TH-40 | Undervoltage cut-off | TI TL7705ACP, threshold 4.55 V typ, 4.46 to 4.64 V; active-low output to the timer's reset pin with 10 kohm pull-up | 1 | Hut board | DESIGNED (TO BUY) | TOS:192 (item 33a) |
| TH-41 | Small MOSFETs | 2N7000 (K-KA and K-SV coils, IR enables, 38 kHz common) | 6 | Hut board | DESIGNED (on the order list, 30) | TOS:193 (item 34), 528 |
| TH-42 | DCC taps (two) | Each: 6N137, 2 x 510 ohm 0.5 W flameproof metal film, 1N4148, 1 kohm pull-up, 0.1 uF; tap fuse item 6d | 2 | Hut board (tap resistors at the bus end on a 6-way strip) | DESIGNED (TO BUY; fuse TO SELECT, U-46) | TOS:195 (item 35), 398-399 |
| TH-43 | CAN controller | MCP2515-I/P, 8 MHz crystal ABL-8.000MHZ-B2, 2 x 22 pF | 1 | Hut board | DESIGNED (APPROVED) | TOS:199 (item 39) |
| TH-44 | CAN transceiver | TI ISO1042BDWR on a wide SOIC-16 adapter | 1 | Hut board | DESIGNED (chip APPROVED; adapter TO BUY) | TOS:200 (item 40); DEC D-397 L194 (ISO1042 class) |
| TH-45 | Isolated DC-DC for CAN side | RECOM R1SX-0505-R, 270 ohm 0.25 W preload | 1 | Hut board | DESIGNED | TOS:201 (item 41) |
| TH-46 | RJ45 | Breakout with 2.54 mm pins, shell unconnected | 2 (in, out) | Hut | DESIGNED (TO BUY) | TOS:202 (item 42) |
| TH-47 | Lamp drivers | Toshiba TBD62083APG, 8-channel sink; inputs have a resistor to GND (floating input = off) | 2 | Hut board | DESIGNED (APPROVED, 10) | TOS:203 (item 43); PS:toshiba-tbd62083apg:2, 12 |
| TH-48 | Fuse, 12 V input | 2 A fast blow 5 x 20 mm, at the supply end in a 2-way fuse block | 1 per hut | At the 12 V supply | DESIGNED (TO BUY) | TOS:205-206 (items 45, 45a), 302 |
| TH-49 | 5 V resettable fuses | Polymer, 16 V or more: 1.1 A (servo), 0.75 A (readers), 0.5 A x 3 (contact feed, lamps, BD20 V+), 0.25 A (IR) | 6 | Hut board | NOT KNOWN (TO SELECT, U-42) | TOS:207 (item 46) |
| TH-50 | Reverse-polarity diode | Schottky 3 A 40 V axial | 1 | 12 V input | NOT KNOWN (TO SELECT) | TOS:208 (item 47) |
| TH-51 | Node board | Perfboard 2.54 mm, about 100 x 160 mm | 1 | Hut | DESIGNED (draft); see TC-13 | TOS:227 (item 55) |
| TH-52 | IC sockets | DIP-8 x 3, DIP-16 x 1, DIP-18 x 3 | | Hut board | DESIGNED (draft) | TOS:228 (item 56) |
| TH-53 | Small parts | 10 kohm x 12, 4.7 kohm x 3, 1 kohm x 3, 330 ohm x 2, 180 ohm x 3, 270 ohm x 1; 0.47 uF x 2, 0.1 uF x 8, 22 pF x 2, timer C x 1; "5V LINK" 2-pin header and jumper | | Hut board | DESIGNED (draft) | TOS:231-233 |
| TH-54 | Node id straps | A8 to A11, internal pull-ups, checked against EEPROM at boot | 4 inputs | Hut board | DESIGNED (draft) | TOS:482 |
| TH-55 | Clock (street lamps) | Adafruit DS3231 (product 3013), one ordered; TC-01 only on the oval | 1 (TC-01) | Hut board, I2C D20/D21 | BOUGHT (1) | FIN:24 (F-12); TOS:211 (item 49), 406; DEC D-555 L352 |
| TH-56 | Hut enclosure | Two-storey signal tower, 48 x 236 x 97 mm, beside the single track where the second track of a turnout would be (61 mm to the next track centre, 32 mm kept clear); cables down through a slot in the shelf | 1 | Beside the single track | PROPOSED (sizes a proposal; fit not verified) | DEC D-736 L533; HUT hut_part.html ("Proposed; fit not verified") |
| TH-57 | Hut plugs | 16 plugs needed, 15 drawn; 10 mm slot too narrow to grip them | | Under the hut floor | PROPOSED, revision required | HUT hut_part.html |
| TH-58 | Hut parts and their safety role | Items 1 to 10 (controller; keep-alive relay and timer; undervoltage monitor; servo relay; three 5 V supplies; 2 lamp drivers; 2 DCC inputs; CAN interface; 6 resettable fuses; clock and lamp driver) | | | PROPOSED (report sheet) | HUT build_hut.py:8-17 |
| TH-59 | Earlier block hut CAD (one hut per block) | `hardware/3d/block-hut/*.scad`, STL | | | Open PR 122 (2026-12-13); superseded by one hut per turnout (D-250) | PR122 file list; DEC D-250 L105 |

### 2.6 12 V supply and cabling to the huts

| Id | Part | Model | Qty | Where | Status | Source |
|---|---|---|---|---|---|---|
| TH-60 | 12 V supply, oval | MEAN WELL GST40A12-P1J, 12 V 3.34 A 40 W, C14 inlet, P1J 5.5/2.1 mm centre +; -V not connected to FG; hiccup at 105 to 150 % | 2 (PSU-A: T1, T4; PSU-B: T2, T3) | Always-on power bar | 1 APPROVED; second decided (D-633), purchase not recorded (F-11) | DEC D-633 L430; TOS:217, 302-303; PS:meanwell-gst40a12-p1j:2, 12, 98; FIN:23 |
| TH-61 | Barrel-to-screw adapter | 5.5 x 2.1 mm, rated 3.34 A or more | 2 | At each supply | NOT KNOWN (TO BUY; rating to read) | TOS:219 (item 52) |
| TH-62 | 12 V feed | 18 AWG pair, up to 3 m; 2-pin 5.08 mm pluggable screw terminal at the hut | 1 per hut | Supply to hut | DESIGNED (draft) | TOS:242 (item 65), 302, 552 |
| TH-63 | Full-size 12 V (proposal) | Supplies in the control cupboard, one fused pair per hut: 18 AWG to 17 m, 16 AWG to 27 m | | Cupboard | PROPOSED (not decided) | DEC D-746 L543 |
| TH-64 | CAN cable | Unshielded Cat5e (UTP) straight-through patch leads; 120 ohm terminator plug at the far end | Oval: 2 m x 2, 3 m x 2, 1 spare | Hut to hut | DESIGNED (draft) | TOS:220-221 (items 53, 54); DEC D-397 L194 |

### 2.7 Turnout counts

| Id | Fact | Source |
|---|---|---|
| TH-65 | Test oval: 4 turnouts T1 to T4, one hut each | DEC D-405 L202; D-456 L253 |
| TH-66 | Full size, latest counts: turnouts laid 6, 12, 16 and in use 2, 8, 16 in Phases 1, 2, 3 (estimates) | DEC D-739 L536 (changes D-734 L531) |
| TH-67 | Roughed-in turnouts of a later phase get a signal that stays red until that phase is built | DEC D-712 L509; D-727 L524 |
| TH-68 | The lounge triangle (three turnouts) and the wye each turn a train, so that track needs a section that can swap polarity (not designed) | DEC D-734 L531; D-703 L500 |

---

## 3. Power

Every load of the turnout and its hut, from the wall to the load. "Stop" columns say what removes power on a stop or fault.

### 3.1 Mains and supplies (oval)

| Id | Path | Source |
|---|---|---|
| TP-01 | Wall duplex outlet (15 A), first half: always-on bar (8 outlets, 15 A breaker) feeding PSU-A and PSU-B (and Pi, hut 0, display). Second half: TRACK POWER STOP, then the two 15 V track supplies only | TOS:273-286 |
| TP-02 | The TRACK POWER STOP cuts track power only. The Pi, hut 0 and the nodes stay up, so the nodes keep reporting dead districts | TOS:294 |
| TP-03 | Stop part not confirmed (item 3, U-9) | TOS:288 |
| TP-04 | Full layout: GFCI required (D-451); master e-stop and node supplies (PQ-404) wait for the stakeholder report | DEC D-451 L248; D-577 L374 |
| TP-05 | PSU-A and PSU-B are never joined; each pair of nodes is its own 0 V island (N-A, N-B), must float; metered at step 15 | TOS:303, 366 |
| TP-06 | Node 0 V is never joined to the rails; no hut ground touches a rail | TOS:380; PR121:98-99, 441 |

### 3.2 Inside one hut: three 5 V rails

| Id | Rail | Regulator | Switch | Loads | Budget | Source |
|---|---|---|---|---|---|---|
| TP-07 | Logic | OKI no. 1 | None, always on; to the Mega 5V pin through the removable "5V LINK" | Mega, shield LEDs, MCP2515, ISO1042 side 1, R1SX, two 6N137, 3 x TSSP4038, IR emitters, K-KA and K-SV coils, timer, BD20 V+, clock, pull-ups | 0.39 A typ, 0.61 A peak (41 %) | TOS:315 |
| TP-08 | Accessory | OKI no. 2 | K-KA contact (keep-alive); servo also behind K-SV contact (D6) and 1.1 A resettable fuse | Servo, 16 lamps, K-FE and K-RT coils, wetting resistor | 0.34 A typ; 1.396 A worst during a move (93 % of 1.5 A); 1.502 A with both coils (sum only) | TOS:316 |
| TP-09 | Readers | OKI no. 3 | 0.75 A resettable fuse | Three PN532 | 0.25 A typ, 0.543 A peak | TOS:317 |
| TP-10 | Hut total at 12 V | | | | Typical 5.8 W; worst 16.1 W = 1.34 A at 12 V (67 % of the 2 A fuse) | TOS:319 |
| TP-11 | Servo stall gate | If the measured AD002 stall is above 1.00 A, the accessory regulator must be a 2 A part (U-22) | | | | TOS:319 |

### 3.3 Load-by-load paths

| Id | Load | Supply | Fuse or breaker | Wire (mm2 / AWG) | Connector | Switching device | What removes power on a stop or fault | Source |
|---|---|---|---|---|---|---|---|---|
| TP-12 | Hut 12 V input | GST40A12 12 V 3.34 A (PSU-A or B) | 2 A fast 5 x 20 mm at the supply end (protects the feed and regulators, not the second node) | 0.82 mm2 / 18 AWG pair, up to 3 m | Barrel adapter, fuse block; 5.08 mm 2-pin plug at hut | None | Supply hiccup above 105 %; one hut's fault may drop both huts of the pair (F12) | TOS:302, 855; PS:meanwell-gst40a12-p1j:98 |
| TP-13 | Servo (V+) | Accessory rail (OKI no. 2) | 1.1 A resettable | Servo's own lead, 0.26 m (size not confirmed) | Own 3-pin plug on a 2.54 mm header, never a shield V pin | K-KA contact, then K-SV contact (D6); order of K-SV and fuse not recorded | Keep-alive opens (Mega hang, about 100 ms); D6 off within 2 s of any move; servo unpowered between moves (D-579) | TOS:316, 325, 404, 560, 711; DEC D-579 L376 |
| TP-14 | Servo 0 V | Node 0 V | None (not switched) | Servo lead | Servo plug | None | n/a | TOS:560 (plug); `facts/servo-and-points.md:64` (lead) |
| TP-15 | Frog | Track power: the turnout's own stock rails (CS-MAIN district on the oval), 15 V track supply | Command station trip (MAX_CURRENT 3000 on CS-MAIN) | 0.82 mm2 / 18 AWG, under 0.3 m | 3.81 mm 3-pin frog plug | K-RT (picks red or black rail) then K-FE NO (on/off) | TRACK POWER STOP (cuts the 15 V supplies); district trip; K-FE drops when position not proven, D8 low, or accessory rail lost (keep-alive) | TOS:300, 307, 505, 513, 532, 553 |
| TP-16 | K-FE coil | Node X (contact feed, accessory rail through both switches) | 0.5 A contact-feed fuse | Board wire | n/a | Coil MOSFET (item 34a), gate D8 with 10 kohm pull-down | X low (not proven), D8 low, keep-alive open | TOS:502-503, 513 |
| TP-17 | K-RT coil | Node X | 0.5 A contact-feed fuse | Board wire | n/a | Coil MOSFET, gate on wire B (hardware, no program) | X low | TOS:501-504 |
| TP-18 | Contact feed (+5 V to SW-N common) | Accessory rail | 0.5 A resettable, 1.2 ohm or less after a trip | 0.20 mm2 / 24 AWG, 4-core, under 0.3 m | Molex KK 254 class 4-pin | K-KA contact (rail behind keep-alive) | Keep-alive open: A, B, X all 0, frog dead | TOS:327, 499, 513 |
| TP-19 | Contact current | | | | | | 0.05 A always; 0.156 A frog enabled at normal; 0.262 A at reverse | TOS:515 |
| TP-20 | Coil voltage, worst case at reverse | | | | | | 4.28 V at the coil (86 % of 5 V; must-operate 3.5 V); step 12 requires 4.0 V or more | TOS:519-528 |
| TP-21 | K-KA coil | Logic rail | none named | Board wire | n/a | 2N7000 from the timer output | Timer times out about 100 ms after D7 edges stop; TL7705A holds timer reset below 4.46 to 4.64 V | TOS:192, 315, 528; OBN:256-257 |
| TP-22 | K-SV coil | Logic rail | none named | Board wire | n/a | 2N7000, gate D6, 10 kohm pull-down | D6 low (Mega in reset: pin floats, pull-down holds off) | TOS:463, 528; OBN:253 |
| TP-23 | IR emitters (3) and receivers (3) | Logic rail | 0.25 A resettable | 0.20 mm2 / 24 AWG, 6-core | 2 x 3 boxed IDC | Per beam 2N7000 (D25 to D27) and common 2N7000 (D10, 38 kHz) | Logic rail loss; carrier stop gives every beam FOULED | TOS:330, 405, 467, 473; PR193:184-188 |
| TP-24 | IR load | | | | | | 0.02 A + 3 x 0.005 A = 0.035 A; emitter 20 mA, one beam at a time | TOS:330, 405 |
| TP-25 | Mega | Logic rail through "5V LINK" to 5V pin; VIN, barrel jack and shield terminal not used | (logic OKI, 2 A input fuse) | Board | 2-pin "5V LINK" | Jumper | Logic rail lost: supervisor opens keep-alive, Mega brown-out 4.3 V (fuse 0xFC by ISP, D-633) | TOS:315, 334, 486-487; DEC D-633 L430 |
| TP-26 | Lamps (16: 12 signal + 4 block lights) | Accessory rail | 0.5 A resettable | 20-way ribbon with IDC | 2 x 10 boxed IDC | TBD62083APG sinks; rail behind K-KA | Keep-alive open: dark (dark = Stop) | TOS:328, 559; DEC D-397 L194 (addition 2); D-585 L382 (PQ-121) |
| TP-27 | BD20 V+ (two) | Logic rail | 0.5 A resettable | 24 AWG 4-core up to 1.1 m | JST PH 4-pin | None | n/a | TOS:329, 555 |
| TP-28 | CAN side | R1SX-0505 from logic rail, isolated | none named | | RJ45 | None | n/a | TOS:201, 376 |
| TP-29 | DCC tap input (each) | Track bus (15 V DCC), 2 x 510 ohm at the bus end, tap fuse in the red leg | Tap fuse: 250 V AC, hot resistance 674 ohm or less, at least 2 x service current, opens in 2 s or less (part not read, U-46) | 22 AWG twisted pair, under 0.5 m | 3.81 mm 2-pin keyed (DCC-A, DCC-B keyed differently) | 6N137 (isolation) | Track power off: no DCC (tap reads "no DCC seen") | TOS:349-350, 398-399, 554 |
| TP-30 | Tap current | 13.3 mA forward, 14.0 mA reverse; 0.10 W per resistor; standing load CS-MAIN 4 x 14 mA + RailSync 5 mA | | | | | All taps upstream of every BD20 | TOS:349, 352; DEC D-412 L209 |

### 3.4 Power-removal rules (decided)

| Id | Rule | Source |
|---|---|---|
| TP-31 | Servo powered only during a move; the Peco spring holds the blades between moves and with power off; no standing servo stall | DEC D-579 L376 |
| TP-32 | A keep-alive circuit cuts servo power and lamp outputs when the controller stops (dark signal = stop) | DEC D-329 L625; D-395 L192 (keep-alive frog-enable relay) |
| TP-33 | Frog route relay follows the point contacts directly in hardware, not through an I2C expander; lamps wired so the off state is dark, or the lamp rail switched by the keep-alive; PCA9685 OE cut by keep-alive (where a PCA9685 is used) | DEC D-397 L194 |
| TP-34 | Keep-alive-switched lamp rail with TBD62083 inputs pulled down meets D-397 addition 2 | DEC D-585 L382 (PQ-121 (a)) |
| TP-35 | Brown-out at 4.3 V by fuse on each turnout Mega; keep-alive timer gets its own undervoltage cut-off | DEC D-633 L430 |
| TP-36 | Two GST40A12, two nodes each | DEC D-633 L430 |
| TP-37 | Every Arduino has its own supply; USB is data only | DEC D-242 L688 |
| TP-38 | Installed turnout Megas are flashed on the bench only, with 12 V, DCC tap, frog feed and CAN unplugged first; the Pi never connects to a turnout Mega's USB | DEC D-439 L236 |
| TP-39 | USB rule for a node: pull the 5V LINK before any USB lead goes in | TOS:491 |
| TP-40 | Track power stop: points stay where they are; frog relays keep their state; nodes stay powered | TOS:825, 833 |

---

## 4. Logic connections

### 4.1 Mega pin table (one hut, same on all four oval huts; draft)

| Id | From (device, pin) | To (device, pin) | Medium | States and meaning | Break or controller stop | Source |
|---|---|---|---|---|---|---|
| TL-01 | 6N137 no. 1 output (DCC-A tap, own district) | Mega D3 (INT5) | Board wire; 1 kohm pull-up | NMRA accessory and signal packets; "DCC seen" (valid packet in last 250 ms), "steady" (low longer than 250 ms), "no DCC seen" | No packets: no throw; district treated dead | TOS:398, 461, 709; DEC D-412 L209 |
| TL-02 | 6N137 no. 2 output (DCC-B tap, far district) | Mega A12 (PCINT20) | Board wire; 1 kohm pull-up | Valid-packet proof and "steady" report only; no command taken from it | Far-district signal stays at Stop | TOS:399, 483, 708; F23 TOS:866 |
| TL-03 | MCP2515 INT | Mega D2 (INT4) | Board wire | CAN interrupt | | TOS:460 |
| TL-04 | Mega D50 to D53 | MCP2515 SPI and CS | Board wire | SPI, MCP2515 only | | TOS:485 |
| TL-05 | Mega D6 | 2N7000 gate, K-SV coil | Board wire, 10 kohm pull-down | High = servo power on | Pin floats in reset; pull-down holds servo off | TOS:463; OBN:253 |
| TL-06 | Mega D7 | CD74HC123E trigger (keep-alive) | Board wire | Edge every loop pass keeps K-KA closed | Edges stop: K-KA opens after about 100 ms; servo, lamps, frog-enable and route relay lose power together | TOS:464, 856; M15 TOS:775 |
| TL-07 | Mega D8 | K-FE coil MOSFET gate | Board wire, 10 kohm pull-down | High = frog may be live | Pull-down: frog dead | TOS:465, 503 |
| TL-08 | Mega D9 | Servo signal | Through 1 kohm, servo lead | 50 Hz pulse (Servo library, Timer5); held low whenever D6 is off | | TOS:466, 489 |
| TL-09 | Mega D10 (OC2A, Timer2) | Common 2N7000, 38 kHz IR drive | Board wire | 38 kHz carrier | Carrier stops: all beams FOULED | TOS:467; PR193:188 |
| TL-10 | Mega D25 to D27 | Per-beam 2N7000 enables | Board wire | One beam lit at a time | | TOS:473; DEC D-585 L382 (PQ-108 (a)) |
| TL-11 | TSSP4038 outputs 1 to 3 | Mega D34 to D36 | IR lead | LOW = beam seen; emitter on/off test per beam: CLEAR, FOULED, UNKNOWN | Broken OUT, VS or GND wire reads HIGH = FOULED (receiver pull-up) | TOS:478; PR193:105-107, 132-138 |
| TL-12 | Contact wire X (SW-R common) | Mega D28 | 10 kohm in series; 100 ohm 1 W to 0 V | X high = exactly one switch pressed = position proven | Open wire, stuck switch or link unhooked: X low, UNKNOWN, frog dead in hardware | TOS:474, 502, 860 |
| TL-13 | Accessory rail | Mega D29 | 10 kohm in series | Accessory rail present (keep-alive readback) | | TOS:475 |
| TL-14 | Contact wire A (SW-N NO + SW-R NC) | Mega D30 | 10 kohm series; 10 kohm to 0 V | 1 = points at normal | | TOS:476, 500 |
| TL-15 | Contact wire B (SW-N NC + SW-R NO) | Mega D31 and K-RT MOSFET gate | 10 kohm series to D31; 10 kohm to 0 V | 1 at reverse (and in travel, where X is 0) | | TOS:476, 501 |
| TL-16 | Contact truth table | | | Normal: A1 B0 X1, K-RT off (frog to red), live if D8 high. Reverse: A0 B1 X1, K-RT on (frog to black). In travel: A0 B1 X0, dead. Both pressed: A1 B0 X0, dead. Keep-alive open: 0 0 0, dead | | TOS:507-513 |
| TL-17 | BD20 LOGIC 1, 2 | Mega D32, D33 | 4-core 24 AWG up to 1.1 m; 10 kohm pull-up, 0.47 uF | LOW = occupied | Open lead reads CLEAR without the loop-back test | TOS:402, 477, 864 |
| TL-18 | Mega D11 (OC1A), D12 (OC1B) | BD20 loop-back wire, 4 turns of 30 AWG | 330 ohm | 20 ms drive each second while clear; detector must read occupied | Fails: detector reported unproven | TOS:402, 468, 715; DEC D-378 L175 |
| TL-19 | Mega D37 to D48 | Signal lamps 1 to 12 via TBD62083APG | Ribbon | Entry head 6, main 3, siding 3 | Keep-alive open: dark | TOS:479; DEC D-725 L522 |
| TL-20 | Mega D49, A0, A1, A2 | Block lights 2 to 5 | Ribbon | | | TOS:480; DEC D-320 L634 |
| TL-21 | Mega D14/15, D16/17, D18/19 | PN532 readers (Serial3, 2, 1) | 4-core shielded, 4.7 kohm pull-up on each RX | HSU 115200 | Reader fault never changes turnout, frog, lamp or lined state | TOS:401, 470; DEC D-409 L206 (3); D-585 L382 (PQ-110) |
| TL-22 | Mega D20, D21 | Clock (TC-01 only) | Board, I2C 0x68 assumed | | No lamp on these pins | TOS:406, 471 |
| TL-23 | Mega A8 to A11 | Node id straps | Board | 4-bit id checked against EEPROM at boot | | TOS:482 |
| TL-24 | Pin count | 54 of 68 used, 14 spare; timers: T0 time, T1 loop-back, T2 38 kHz, T5 servo; T3, T4 free | | | | TOS:489 |
| TL-25 | Mega D0, D1 | USB bridge, bench flashing only | Never wired in the box | | | TOS:459; DEC D-439 L236 |

### 4.2 Field wiring, turnout to hut (report sheet form)

| Id | Wire | Pin or device | Source |
|---|---|---|---|
| TL-26 | Servo: red = +5 V energized only during a move (by D6); orange = position command (D9); brown = 0 V | Servo integral 3-wire lead | HUT hut_wires.js:6, 10 |
| TL-27 | Position switches: supply +5 V; A points set for main (D30); B points set for siding (D31); X position proven (D28); 4 x 0.20 mm2 (24 AWG) | | HUT hut_wires.js:7, 10 |
| TL-28 | Track and frog: feed from red rail, feed from black rail, feed to the frog (relays, by D8); 3 x 0.82 mm2 (18 AWG) | | HUT hut_wires.js:8, 10 |
| TL-29 | IR: emitters D10, D25 to D27; receivers D34 to D36; 0.20 mm2 (24 AWG) | | HUT hut_wires.js:9, 10 |

### 4.3 Commands and messages

| Id | From | To | Medium and address | Meaning | Loss or stop | Source |
|---|---|---|---|---|---|---|
| TL-30 | EX-RAIL on the command station | Hut, via its own district's rails | DCC basic accessory packet, ON then OFF 100 ms later, 3 copies; turnouts 101 to 104 (`TURNOUT(10n, 26, n - 1)`: board 26 ports 0 to 3) | Throw or close, once per command, never re-sent | None on DCC; EX-RAIL waits 5 s for lined, then event 20 | TOS:105-108, 667, 764 (M4) |
| TL-31 | Turnout commands start only in EX-RAIL on the command station; no node and no Pi service commands a turnout on its own; CAN is for feedback | | | | | DEC D-228 L96; D-207 L77 |
| TL-32 | Each controller takes its DCC commands from its own district's track bus, tapped upstream of every BD20, at the far end of the bus; Cat5e pins 4 and 5 open | | | No DCC edges for a short window = dead district: signals red, lined lost | | DEC D-412 L209; DCCF:20-21, 31-37 |
| TL-33 | EX-RAIL | Hut | DCC extended accessory, 5-bit code, 0 = Stop; addresses 11 to 43 | Signal aspect | Node shows Stop after 1250 ms without a fresh aspect | TOS:765 (M5) |
| TL-34 | Hut | Pi (listen-only gateway) | CAN 125 kbit/s, 11-bit ids; state frame M9 0x041 to 0x044 every 100 ms and on change | Position contacts A, B, X; DCC-A/B seen and steady; IR beams 2 bits each; BD20; refused-throw code; move aborted; throw hold; shown aspects | Receiver timeout 250 ms | TOS:400, 769, 786 |
| TL-35 | Hut | Pi | CAN M12 fault 0x001 to 0x004 (codes include "throw refused", "move aborted"); M11 diagnostics 0x0C1 to 0x0C4, 1 per second | | | TOS:771-772 |
| TL-36 | Gateway | | DSD TECH SH-C30G isolated USB-to-CAN, listen-only, behind the USB isolator; no gateway heartbeat; nodes do not depend on it | | | DEC D-400 L197 |
| TL-37 | TC-03 and TC-04 receive one state frame each (0x042, 0x041) for the curve block's occupied bit; frame older than 250 ms counts as occupied | | CAN | | | TOS:710, 716 |
| TL-38 | Pi | Command station | `</ START 91n>` close, `</ START 92n>` throw (person's turnout request, M19); `<T>` not on the allowlist | Only EX-RAIL throws | Lined latch within 5 s else event 20; refusal event 25 | TOS:780 |
| TL-39 | Hand throw from the Throttle at the Pi's screen stays allowed; the node's IR and route-in-use checks apply to it | | | | | DEC D-548 L345 |

### 4.4 DCC accessory decoding (PR 121, older design)

| Id | Fact | Source |
|---|---|---|
| TL-40 | NmraDcc as an accessory decoder in output-addressing mode, on an external-interrupt pin; acts once per change; bad checksums dropped | PR121:115-119 |
| TL-41 | Polarity with the flashed sketch (`DCC_TURNOUTS_RCN_213` off): CLOSE = gate 0 = NORMAL (main), THROW = gate 1 = REVERSE (siding/bypass); flips if rebuilt with RCN-213 | PR121:120-123 |
| TL-42 | Address plan (proposal): board address 200 + hut number, subs 0 to 3; hut 0 = 200 (linear 797 to 800); H1 = 201 (T1, T4); H2 = 202 (T2, T3) | PR121:129-140; DEC M-02 L717 |
| TL-43 | No hut acts on 100/x or 101/x: the flashed sketch has `TURNOUT(1, 100, 0)` and `TURNOUT(2, 101, 0)` and ROUTE(101) runs CLOSE(1), CLOSE(2) | PR121:17-24; CSK:29-30, 108-111 |
| TL-44 | NmraDcc 2.0.17 does not list the Mega 2560 as tested; its examples use pin 2 | PR121:96-97; HWR:94-99 |
| TL-45 | DCC input circuit candidates: Kuffer/OpenDCC (6N136/6N137, 1.5 kohm, 1N4148, 10 kohm pull-up) and ISE ARD-DCCSHIELD (6N137, 1 kohm, amber LED, 10 kohm) | HWR:94-99 |
| TL-46 | Report lines (hut 0 era): `TO <name> <NORMAL|REVERSE|MOVING|UNKNOWN> IR <CLEAR|FOULED|UNKNOWN>` and `TOREFUSED <name> <reason> <gate>` | PR121:379-382 |
| TL-47 | Bench check: NmraDcc and DCC-EX must agree on address arithmetic; some decoders are off by 4 | PR121:124-125 |
| TL-48 | Address check in the draft: board 26 port 0 gives (26 - 1) x 4 + 0 + 1 = 101 at both ends; which direction bit the node reads as thrown is U-16 | TOS:788, 1093 |

### 4.5 Lined confirmation (D-249)

| Id | Fact | Source |
|---|---|---|
| TL-49 | EX-RAIL moves a train through a turnout only after a positive "lined" confirmation; refused, lost, Pi or gateway down, unknown = the train waits. First build: the Pi's CSB1 port owner sets it with `</ LATCH id>` and clears it with `</ UNLATCH id>` | DEC D-249 L680 |
| TL-50 | No route c for now: the Pi sets "lined" with the D-400 expiry; runs through turnouts stay supervised until a Pi-independent source exists | DEC D-587 L384 (PQ-103 (A)) |
| TL-51 | The CSB1 lined latch must expire on its own (EX-RAIL timeout) before any automated run | DEC D-400 L197; SAF:43 |
| TL-52 | Test laps stay blocked until lined confirmation is built; ROUTE(101) has no exception to the IR check | DEC D-302 L652 |
| TL-53 | PR 280 latch ids: base 200 + 5 x (turnout - 1); +0 LINED_N, +1 LINED_R, +2 PASS, +3 FRESH (Pi), +4 THROWN (CSB1 only); T1 200 to 204 ... T4 215 to 219; ALIVE 199, ALIVE_PROOF 196, ALIVE_FRESH 255 | PR280:63-86 |
| TL-54 | PR 280: Pi sets LINED only when position matches (never the commanded one), IR CLEAR, district live, record fresh and from the expected controller, no gateway error, CSB1 answering, and settle time after any throw | PR280:124-132 |
| TL-55 | PR 280: each refresh states the full state in a set order; refresh every 0.3 s from the checking loop; per-turnout EX-RAIL expiry task clears LINED and PASS if FRESH is not repeated within 1.0 s; Pi-alive task ESTOPALLs if ALIVE_FRESH stops | PR280:154-213, 393-400 |
| TL-56 | PR 280: ONACTIVATE / ONDEACTIVATE handlers on each turnout's DCC address latch THROWN and clear LINED and PASS; they miss raw `<M>`, `<P>`, `<A>` and "off only" packets | PR280:227-246 |
| TL-57 | PR 280: refresh serial load 237 characters every 0.3 s for four turnouts, about 7 % of 115,200 baud | PR280:434-435 |
| TL-58 | Test-oval draft latch ids (proposed, Q12): 211 to 214 lined closed T1 to T4; 221 to 224 lined thrown; 215 to 218 throw allowed; 200 Pi alive (guard loop clears every 500 ms and unlatches every Pi-set id on expiry) | TOS:605-627, 663 |
| TL-59 | Draft throw-allowed latch: set only while the turnout's own block detector has read clear without a break for 3 s (proposed), is fresh and has passed its loop-back; node fresh, three beams clear, no move, no throw hold; 30 s since any head of that node showed other than Stop | TOS:619, 735 |
| TL-60 | Draft timing: throw on the rails within 29.5 ms; servo travel about 1 s (U-23); throw to lined about 1.16 s; EX-RAIL waits 5 s | TOS:807 |

### 4.6 One controller for two turnouts

| Id | Fact | Source |
|---|---|---|
| TL-61 | One controller per turnout, close pairs included; each turnout keeps its own controller and D-329 layer 5's two confirmations | DEC D-387 L184 |
| TL-62 | Work for the report: reconsider in full one controller (Mega or Nano) per turnout against one per pair; D-408 stays the working assumption | DEC D-539 L336 |
| TL-63 | Study one Mega for both turnouts of a siding, with design, failure analysis and price; D-387 stays in force until the owners decide | DEC D-802 L599 |
| TL-64 | Earlier analysis: a Mega can run 4 turnouts with direct I/O (pin count before readers); a shared pair loses layer 5 independence | TIL:370-376, 396 |
| TL-65 | Report sheet: one per two turnouts needs over 80 pins and too few reader ports on one Mega | HUT hut2_part.html ("Number of huts" row) |
| TL-66 | Fable full-size check H33: one hut for two turnouts NOT POSSIBLE on one Mega (about 83 pins needed of 68, and 3 serial ports) | FSC:138 (lead) |

---

## 5. Sequence

### 5.1 One move inside the hut (draft)

| Step | What moves | What is checked | Device | Source |
|---|---|---|---|---|
| TS-01 | (before) | Node hold: refuses if any of its heads shows other than Stop; less than 30 s (proposed) since a head did; a beam blocked or unknown; foul memory; after restart until beams and block read clear together; move under way or accessory rail low | Hut | TOS:710 |
| TS-02 | Nothing | All three beams clear (unknown = fouled) | Hut | TOS:711 |
| TS-03 | Frog de-energized | D8 low | Hut, K-FE | TOS:711 |
| TS-04 | Nothing | Wait (duration not recorded) | Hut | TOS:711; `facts/servo-and-points.md:36` (lead: "two short waits not recorded") |
| TS-05 | Servo held at present end | D9 pulse at the present end before power | Hut | TOS:711 |
| TS-06 | Servo powered | D6 on (K-SV) | Hut | TOS:711 |
| TS-07 | Blades move | Slow ramp; every beam read at least once every 50 ms; a beam that breaks or fails aborts | Hut | TOS:711 |
| TS-08 | Blades at far end | Contacts prove the far end (X high, A/B match) | Switches, hut | TOS:711 |
| TS-09 | Servo unpowered | D6 off within 2 s whatever happens; spring holds | Hut | TOS:711; DEC D-579 L376 |
| TS-10 | Nothing | Wait (not recorded) | Hut | TOS:711 |
| TS-11 | Frog re-energized | D8 high (K-RT already follows contacts) | Hut | TOS:711 |
| TS-12 | Report | State frame on CAN; Pi sets lined latch; only then a train may move over the turnout | Hut, Pi, CSB1 | TOS:802; DEC D-249 L680; D-587 L384 |

The report sheet gives the same order: main computer confirms block clear; command station issues the command once; hut checks beams clear and signals at stop; frog de-energized; servo energized, moves in about 1 s (assumed); a position switch proves the new position; servo de-energized, spring holds; frog re-energized; only then may a train proceed (HUT hut_part.html).

### 5.2 Throw request in EX-RAIL (draft, sequences 911 to 914, 921 to 924)

| Step | Check | Device | Source |
|---|---|---|---|
| TS-13 | Take move lock `IFRESERVE(7)`; refuse (event 25) if taken | CSB1 | TOS:667 (1) |
| TS-14 | Refuse if STOPPED (202), power not proven (201 clear) or throw-allowed latch clear | CSB1 | TOS:667 (2) |
| TS-15 | If wanted lined latch already set: free lock, done | CSB1 | TOS:667 (3) |
| TS-16 | Send THROW or CLOSE once | CSB1 to rails | TOS:667 (4) |
| TS-17 | `ATTIMEOUT(lined latch, 5000)`; no re-send; timeout gives event 20 | CSB1 | TOS:667 (5) |
| TS-18 | Free lock | CSB1 | TOS:667 (6) |
| TS-19 | A route throws only before its own train has any speed; no exception for its own train standing in the turnout's block | CSB1 | TOS:675 |

### 5.3 PR 280 gate before a train starts (alternative design)

| Step | Check | Source |
|---|---|---|
| TS-20 | 1 Pi alive (clear ALIVE_PROOF, wait for it); 2 reserve with IFRESERVE; 3 look for a real pin on the latch ids; 4 throw only if needed and only with a proven clear beam (THROWN must return within 1 s); 5 clear THROWN, wait 2.0 s settle; 6 confirm the wanted position twice, 1.5 s apart; 7 expiry task must be running (FRESH used up within 0.2 s); 8 last look, then speed and the watch | PR280:248-277 |
| TS-21 | Watch while moving: ALIVE set; for each turnout ahead or under the train the wanted LINED or PASS set, the other LINED clear, THROWN clear; loss gives ESTOP, keep reservations, throw nothing, alert, end; a person clears | PR280:285-308 |

---

## 6. Failure cases a source states

| Id | Failure | Result | Source |
|---|---|---|---|
| TF-01 | Beam fouled while points move | Points stop where they are; position UNKNOWN; frog-enable drops; signals stay at Stop; no automatic resume; moves again only on a fresh CSB1 command after beams read CLEAR | DEC D-413 L210 |
| TF-02 | Rule for a train crossing a turnout | Beam clear before a throw, during it, and before a signal clears over the turnout; a train holding the route does not lose permission by breaking the beam itself; if the contacts stop showing the turnout set, the train stops; no separate PASS state | DEC D-709 L506 |
| TF-03 | Node Mega hangs or resets | Keep-alive times out about 100 ms: servo, lamps, frog-enable and route relay drop together; dead frog stalls a loco (safe direction); live route or hold ends in full stop within about 0.45 s; node restarts with throw hold on | TOS:856 |
| TF-04 | Node logic rail low | Supervisor opens keep-alive before or at the 4.3 V brown-out | TOS:857 |
| TF-05 | Accessory rail lost | X low: position UNKNOWN, frog dead, lamps dark; node still reports on CAN | TOS:858 |
| TF-06 | Contact wire open, switch stuck, link unhooked | Route refused; moving train gets a full stop (967); frog dead in hardware | TOS:860 |
| TF-07 | Contact wires A and B shorted together | X high both ways; K-RT could take the wrong polarity; only firmware protects (drop D8 on A and B both high); bench test U-28 | TOS:861 |
| TF-08 | Servo stalls or move times out | D6 off within 2 s; UNKNOWN; event 20 after 5 s; no re-send; a person commands again | TOS:862 |
| TF-09 | IR beam blocked or failed | No throw; refused throw discarded, never stored; EX-RAIL never re-sends it | TOS:713, 863 |
| TF-10 | PSU-A or PSU-B fails, or a 12 V fault in one hut | Two huts dark; servos, lamps, frogs lose power; blocks occupied; one hut's fault may drop both (2 A fuse is 1.75 to 2.5 times below hiccup start) | TOS:855 |
| TF-11 | DCC tap A open at a node | That node reports CS-MAIN dead; Pi clears district latch after 500 ms; all off, STOPPED | TOS:865 |
| TF-12 | DCC tap B open | That node's facing head stays at Stop; Pi clears 242 or 243 | TOS:866 |
| TF-13 | K-KA contact welds | A hung node keeps lamps and frog-enable as they were; residual risk; D29 readback shows it at start-up | TOS:876 |
| TF-14 | K-FE stuck closed or D8 stuck high | Both relays could change over together, breaking current on K-RT; bench step 22b | TOS:877 |
| TF-15 | Wrong plug in a node socket | Cannot seat (different families); tested at step 7 | TOS:883, 563 |
| TF-16 | Person asks for a turnout while a route or hold is live, or with a train in its block | No throw (lock or throw-allowed latch); event 25; node hold would refuse too | TOS:886 |
| TF-17 | Mains outage and return | Nodes reboot: nothing moves, lamps dark then Stop | TOS:848 |
| TF-18 | Track power stop pressed | Points stay; frog relays keep their state; nodes report both districts dead | TOS:833 |
| TF-19 | Pi lost (PR 280 design) | All locos e-stopped in about 1.1 s; all lined latches clear; no route can start | PR280:459 |
| TF-20 | Controller dies or cable cut (PR 280) | Turnout expires; whole block counts occupied (D-567 JQ-5); on the oval a curve block holds two turnouts | PR280:462; DEC D-567 L364 |
| TF-21 | Points stop half way (PR 280) | UNKNOWN, not lined; EX-RAIL will not throw again without a person | PR280:466 |
| TF-22 | Block rule | A block counts occupied while any turnout in it is not lined, its frog is dead or its node is silent | DEC D-567 L364 (JQ-5) |
| TF-23 | TSSP4038 single-wire faults | Broken OUT, GND or VS reads FOULED; OUT shorted to ground caught by the emitter-off test (UNKNOWN) | PR193:105-110 |
| TF-24 | Entering from the leg the turnout is not set for | Shorts the track | INST:124 |
| TF-25 | Track power off | No packets, so no throws | PR121:108-109 |

### 6.1 What is not covered (stated by a source)

| Id | Gap | Source |
|---|---|---|
| TF-26 | Blind spot: three beams about 55 mm + turnout length + 55 mm apart; a short vehicle can stand wholly between them; a vehicle drawing no current there is seen by nothing | TOS:712; `chapters/50-turnout.html` ("Known limits") |
| TF-27 | Where the blades rest after an aborted move is not known (U-45) | TOS:711, 1122 |
| TF-28 | A train driven past a head at Stop is not stopped from reaching a turnout being thrown; only made hard | TOS:61, 683 |
| TF-29 | Latch does not protect hand driving, a console with the Pi disconnected, a person typing LATCH or KILL ALL, a hand throw under a moving train close to the points, a controller that lies consistently, a CSB1 that hangs | PR280:369-386 |
| TF-30 | Expiry task killed and Pi stopped while a train moves: not covered | PR280:470 |
| TF-31 | `</ KILL ALL>` deletes every EX-RAIL task, including expiry tasks, and does not clear latches; today's lap sends it in its clear step | PR280:36-38, 345-351 |
| TF-32 | Stop distance in 2.7 s: 208 mm at 15 scale mph, 416 mm at 30, 831 mm at 60; loco stopping distance on top, not measured | PR280:421-432 |
| TF-33 | Until a PASS recognition rule exists, PASS is never sent and no automated run can pass a turnout (PR 280 as written; D-709 has since said there is no PASS state) | PR280:340-341; DEC D-709 L506 |
| TF-34 | Fable hut check findings (lead, not re-verified): D7 floats into the keep-alive timer in reset (fix 10 kohm pull-down); the K-SV second-pole check on D22 proves nothing; D34 to D36 have no pull-up so a cut receiver wire may float low (= clear) | FHC:681-683 |
| TF-35 | Fable: no proof that K-RT pulled in; if its coil circuit fails at reverse, the frog is fed main polarity and a wheel shorts the district (trip, not derailment) | FHC:690 |

---

## 7. Conflicts between sources

| Id | Topic | Source A (older) | Source B (newer) | Which stands |
|---|---|---|---|---|
| TC-01 | PASS state for the train's own passage | PR 280 latch +2 PASS and section 6 (head eddaa0e, updated 2026-12-24 20:21:30Z) | D-709 (20:21 UTC 2026-12-24): "There is no separate PASS state" | D-709 (decision). PR 280 text not yet changed |
| TC-02 | Latch ids | PR 280: 200 to 219 per turnout (5 each), 196, 199, 255 | TOS 7.2 (draft 2026-12-24): 200 Pi alive, 211 to 224 lined, 215 to 218 throw allowed, 244 to 255 heads | Neither decided (TOS Q12; PR 280 "(R)") |
| TC-03 | Lined expiry | PR 280: per-turnout EX-RAIL task, 1.0 s, plus Pi-alive ESTOPALL | TOS: one guard loop, Pi alive checked every 500 ms, unlatches all Pi-set ids | Neither decided; D-400 only requires an expiry |
| TC-04 | What stops when one turnout's proof is lost | PR 280 OQ-2: only that train, power left on | TOS F17: full stop, all off (967) | D-709 says only "the train still stops"; owner question open |
| TC-05 | Accessory addresses | M-02 / PR 121: board 200 + hut, hut 0 = 200 subs 0 to 3 | TOS: linear 101 to 104 (board 26 ports 0 to 3) | Neither decided (TOS Q12) |
| TC-06 | Controller and servo drive | PR 121, INV: hut 0 Mega, PCA9685 at 0x42, OE D46, DCC on D2; INV `ir_t1` to `ir_t4` on D34 to D37 | D-408: one Mega per turnout; TOS: servo direct from D9, DCC-A on D3, MCP2515 INT on D2, IR receivers D34 to D36 | D-408 (2026-12-21) and later design; INV on main is stale |
| TC-07 | Servo after a move | PR 121 section 4: keep holding unless the bench shows the spring holds | D-579: keep the spring, power only during a move | D-579 |
| TC-08 | Beams per turnout | PR 121, INV, PROD:15: one IR pair per turnout | D-403 (3 IR beam pairs per node), PR 193, TOS: three | D-403 (kept in the D-408 design) |
| TC-09 | IR emitter drive | INV `ir_t1_emitter`: all emitters pulsed together from D23 | D-585 PQ-108 (a): per-beam drive, three enables; D-416: carrier from a spare hardware timer | D-585, D-416 |
| TC-10 | Frog relay drive | D-328: frog relays driven by an MCP23017; original PR 147 text: one SPDT relay set by ONTHROW/ONCLOSE after 100 ms | D-395 (two relays, keep-alive frog-enable); D-397 add 1 (route relay follows contacts in hardware) | D-395, D-397 |
| TC-11 | K-FE gate device | TOS:465 "Frog-enable gate, 2N7000" | TOS:503 (same file, 6.4): coil MOSFET item 34a, with the voltage sum at 528 | Coil MOSFET (the sum shows a 2N7000 gives 3.35 V, below must-operate) |
| TC-12 | Relay mounting | TOS item 31 and 6.4 line 530: screw sockets (P2RF) at the board edge | D-735: relays do not fit the sockets on the list; HUT hut2: soldered to the board | D-735 (newer); board-edge rule needs a new layout |
| TC-13 | Board size | TOS item 55: one 100 x 160 mm perfboard | D-736 hut 48 x 236 x 97 mm; FHC: NOT POSSIBLE in that hut | Hut size is a proposal; board split not designed |
| TC-14 | Servo position | TOS / oval-E: servo under the table on a bracket | D-730: servo on top of the board, glued, steel wire to tie bar | D-730 |
| TC-15 | Node location | FLO:28 "beside it under the table" | D-736: hut on the shelf beside the single track; D-456 box beside each turnout | D-736 (proposal) and D-456 |
| TC-16 | IR plug | TOS 6.6: 2 x 3 header (6 pins), 6-core lead | HUT hut2: three beams need 8 conductors, 8-pin proposed; LHD uses 8-pin; FHC NOT POSSIBLE as written | 8 wires (count); drawing not revised |
| TC-17 | Accessory supply | INST:133 and PROD:17: one 5 V 5 A plug-in supply for servos and coils | D-633: two 12 V GST40A12, two nodes each, three 5 V regulators per hut | D-633 |
| TC-18 | Mega pins used | TOS: 54 of 68 | OBN: 53 (56 with street lamps on A3 to A5); LHD: 58 with D22 for K-SV second pole; HUT hut2: 58 at most | Not settled |
| TC-19 | DCC tap parts | D-440 and DCCF: 1 kohm 1 W series resistor | TOS: 2 x 510 ohm 0.5 W flameproof at bus end plus fuse; LHD: tap 1 parts in the cupboard at full size | TOS for the oval (draft); full size open |
| TC-20 | Controller board | D-403: Nano node | D-408: Mega per turnout, "not final" until the Phase 5 evaluation; D-539: Mega or Nano reconsidered for the report | D-408 working assumption |
| TC-21 | Hut 0 runs the oval first | D-330: oval on hut 0 first | D-404 (build order by lead time); D-408: hut 0 is not one of the four, stays on USB for EPICAC | D-408 |
| TC-22 | Shared pair controller | TIL 4.4: owner allowed one controller per short siding pair | D-387: one controller per turnout; D-802: study one Mega per siding | D-387 in force; study open |
| TC-23 | Frog relay contact rating basis | TIL 4.1: Omron G5V-1 rated 1 A, too small | TOS: G2R-1-E 16 A; D-541 item 7: rating waits for the report | Open |
| TC-24 | Contact sensing circuit | TIL 1.3: each contact pulls an input low, with a presence path | TOS 6.4: +5 V high-side change-over circuit A, B, X; X also feeds the frog coils | TOS (newer draft); not decided |
| TC-25 | Lamp driver | D-320 / TIL: one PCA9685 per controller | D-408: lamps on plain pins through TBD62083APG, no PCA9685; lamp driver choice (KQ-1) waits for the report (D-585) | D-408 working; KQ-1 open |
| TC-26 | 12 V feed to huts at full size | TOS: 18 AWG to 3 m; HUT hut2: 16 AWG to 27 m, supplies in the enclosure | D-746 proposal: 18 AWG to 17 m, 16 AWG to 27 m; FHC gap 9: five versions | Not decided |
| TC-27 | Aspect window | PR 121: Pi feed older than 2.5 periods drops the permit | TOS M5: node Stop after 1250 ms | Different designs; PR 263 4.4 governs aspects (signals sheet) |

---

## 8. Not known (and who finds out)

| Id | Missing fact | Who finds out |
|---|---|---|
| TN-01 | AD002 datasheet: voltage range, stall, running and idle current, signal level, twitch at power-on (U-22); FHC: the maker's page shows another product | Hut designer (bench step 10) |
| TN-02 | Servo travel time and the two waits around D8 (U-23) | Hut designer (bench) |
| TN-03 | Microswitch maker, operating force, release gap, contact material; Peco spring force and tie-bar throw (U-24, step 3 gate) | Hut designer (bench step 3) |
| TN-04 | Whether the Peco spring holds the blade against the switch at both ends (Q7 if not) | Hut designer (bench step 3); host decides Q7 |
| TN-05 | Where the blades rest after an aborted move (U-45) | Hut designer (bench step 5) |
| TN-06 | Turnout length (258 or 259 mm from Peco pages, 0.22 m guessed); beam positions and blind-spot size | Coordinator (read Peco); hut designer (measure at step 24) |
| TN-07 | Servo bracket, switch bracket, link and box drawings | Hut designer |
| TN-08 | Which Peco model lies under each oval turnout | Host (inspect) |
| TN-09 | Frog polarity on each turnout (meter before connecting) | Host or hut designer (meter, unpowered) |
| TN-10 | Frog relay rating acceptance (D-541 item 7); G2R-1-E normally-closed contact rating; current Omron sheet (team read an older RS copy) | Coordinator (stakeholder report); hut designer |
| TN-11 | How the relays are mounted now that no socket fits (D-735); board layout that keeps track-side nets 5 mm from node nets | Hut designer |
| TN-12 | Coil MOSFET part (U-41), resettable fuse parts (U-42), reverse diode, plug part numbers, tap fuse (U-46) | Hut designer |
| TN-13 | CD74HC123E R and C values (FHC: 0.45 x Rx x Cx, e.g. 220 kohm and 1 uF), TL7705A capacitors and RESIN use | Hut designer |
| TN-14 | Pull-downs on D7, D10, D25 to D27 and pull-ups on D34 to D36 (FHC findings) | Hut designer |
| TN-15 | Whether the hut fits: Mega plus shield plus plugs in 44 mm; plug grip in the 10 mm slot; place of two BD20 boards | Hut designer (bench mock-up) |
| TN-16 | Where each hut stands relative to the tie bar; how the 0.26 m servo lead reaches the hut plugs (D-732 says box place is Ron's sketch, not decided) | Hut designer; host |
| TN-17 | Which direction bit the node reads as thrown; copies per packet (U-16) | Hut designer (bench step 21a) |
| TN-18 | Whether NmraDcc runs on the Mega with two DCC edge streams and three serial ports within a 5 ms loop (U-26) | Hut designer (bench steps 14, 21a) |
| TN-19 | Final latch ids, addresses, sequence numbers (Q12) | Coordinator, then host |
| TN-20 | Whether PR 280 is revised for D-709 (no PASS) and which expiry design is chosen | Coordinator (PR author is joe-braun-FLOW) |
| TN-21 | Replacement CSB1 firmware version (PR 280 step 1) | Host (on arrival) |
| TN-22 | Hut count at full size: does every laid but unused (roughed-in) turnout get a hut | Coordinator, then host |
| TN-23 | Node id range: four straps give 15 usable ids; full size needs about 20 nodes (FSC item 4) | Hut designer; coordinator |
| TN-24 | Full-size 12 V: number and place of supplies, wire size per hut, cupboard place (D-746 decision for the owners) | Coordinator; host |
| TN-25 | Master e-stop and node supplies at full size (PQ-404) | Coordinator (stakeholder report) |
| TN-26 | Triangle and wye polarity-swap section design and how their turnouts' frogs are fed | Coordinator (track design) |
| TN-27 | One Mega per siding study result (D-802) | Coordinator |
| TN-28 | Street lamp type, supply, fuse, pins and plug at the hut | Hut designer; host |
| TN-29 | The "servo controller" in the host's expense list (model not named) | Host |
| TN-30 | Whether the KS0002 bootloader restarts after a watchdog reset (U-44) | Hut designer (bench step 14) |
| TN-31 | Node program: not written | Hut designer |

---

## 9. Proposed connection diagrams (plain text, one page each)

Line types: `===` power, `---` logic, `###` track (DCC rails, frog). Boxes are devices. Values are from sections 2 to 4; a value marked (draft) comes from TOS.

### 9.1 Page 1: power, one turnout hut (oval, draft)

```
 WALL DUPLEX 120 V
   |                                   |
 [ALWAYS-ON BAR 15 A]            [TRACK POWER STOP]
   |                                   |
 [GST40A12 PSU-A 12 V 3.34 A]    [15 V 5 A kit supplies] => [CSB1 CS-MAIN 3000 mA trip]
   ||  2 A fast fuse (fuse block)                              ###  CS-MAIN bus, 16 AWG
   ||  18 AWG pair, up to 3 m                                  ###
   ||  5.08 mm 2-pin plug                                      ### stock rails red / black
 +=||==========================================  HUT  ==========###========================+
 |  [Schottky 3 A]                                              ###                        |
 |   ||========||==========||                                   ###  3.81 mm 3-pin plug    |
 | [OKI 1 LOGIC] [OKI 2 ACC] [OKI 3 READERS]                    ###  18 AWG                |
 |   ||            ||           || 0.75 A PTC => 3 x PN532      [K-RT] red NC / black NO   |
 |   ||            ||                                             ###                      |
 |   ||          [K-KA contact]  <-- coil: logic 5 V, 2N7000 <-- timer HC123 <-- D7        |
 |   ||            ||                                           [K-FE NO] ### => FROG      |
 |   ||            ||== 1.1 A PTC == [K-SV contact] => SERVO V+ (only during a move)       |
 |   ||            ||== 0.5 A PTC => SW-N common (contact feed) => node X                  |
 |   ||            ||                 X => K-FE coil -> MOSFET (gate D8) -> 0 V            |
 |   ||            ||                 X => K-RT coil -> MOSFET (gate wire B) -> 0 V        |
 |   ||            ||== 0.5 A PTC => lamp common (16 lamps via 2 x TBD62083APG)            |
 |   ||== 5V LINK => Mega 5V pin                                                            |
 |   ||== 0.25 A PTC => 3 TSAL6200 (180 ohm) + 3 TSSP4038                                  |
 |   ||== 0.5 A PTC => BD20 V+ (two)                                                        |
 |   ||== R1SX-0505 => ISO1042 bus side (isolated)                                          |
 |   ||== HC123 timer, TL7705A supervisor (opens K-KA below 4.46 to 4.64 V)                 |
 |  0 V island N-A (TC-01 with TC-04 and PSU-A); never joined to rails or to PSU-B         |
 +-----------------------------------------------------------------------------------------+
 Stop: TRACK POWER STOP kills rails and frog only; hut 12 V stays on.
 Mega hang: keep-alive opens in about 100 ms: servo, frog-enable, route relay, lamps dead.
```

### 9.2 Page 2: logic, one turnout hut (oval, draft)

```
 [CSB1 EX-RAIL] ### DCC accessory 101..104 + aspects 11..43 ### own district rails
        ### tap 1: fuse, 2 x 510 ohm at bus end, 22 AWG pair      ### tap 2: far district
        v                                                         v
   [6N137 no.1] --1k pull-up--> D3 (INT5)        [6N137 no.2] --> A12 (PCINT20)
                                  |                                   |
 +--------------------------- [ARDUINO MEGA 2560 + KS0006] ----------------------------+
 | D6  ---> 2N7000 ---> K-SV coil        (servo power)                                 |
 | D9  ---1k---> servo signal            (50 Hz, low when D6 off)                      |
 | D7  ---> HC123 ---> 2N7000 ---> K-KA  (keep-alive, about 100 ms)                    |
 | D8  ---> MOSFET ---> K-FE coil        (frog enable)                                 |
 | D28 <---10k--- X   (proven)     D30 <---10k--- A (normal)   D31 <---10k--- B         |
 |                    B also ---> K-RT MOSFET gate (hardware, no program)               |
 | D29 <---10k--- accessory rail readback                                              |
 | D10 (38 kHz) + D25..D27 (enables) ---> 2N7000s ---> 3 x TSAL6200                     |
 | D34..D36 <--- 3 x TSSP4038 (LOW = beam seen)                                        |
 | D32, D33 <--- BD20 LOGIC (LOW = occupied); D11, D12 ---> loop-back turns            |
 | D37..D48 ---> TBD62083 ---> 12 signal lamps; D49, A0..A2 ---> block lights 2..5     |
 | D14..D19 <--> 3 x PN532 (HSU)   D20/D21 <--> clock (TC-01)   A8..A11 <--- id straps  |
 | D2 <--- MCP2515 INT;  D50..D53 <--> MCP2515 SPI                                     |
 +-------------------------------------------------------------------------------------+
        |
   [MCP2515] ---> [ISO1042] ---> RJ45 in/out ---> Cat5e UTP, 125 kbit/s ---> next hut
                                                   ---> SH-C30G listen-only ---> isolator ---> Pi
 Pi ---> USB isolator ---> CSB1:  </ LATCH> / </ UNLATCH> lined latches (expiring), </ START 91n/92n>
```

### 9.3 Page 3: track and mechanism at one turnout

```
                      beam S (or "main leg")
                       |  >=55 mm past clearance point
  toe  beam P          v
  ===###======[blades]==[FROG]=====###==== main leg
      ^ >=55 mm           \
      |                    \=====###==== siding leg
   [tie bar]                       ^ beam D (siding leg)
      |  steel wire loop (D-730)
   [SERVO AD002, glued on top of board, arm up]
   [SW-N]  [SW-R]  microswitches at the tie bar (D-567 JQ-4), 4-core 24 AWG to hut
   Peco over-centre spring holds the blades between moves (D-579)
   Frog isolated, closure rails bonded, factory link cut (D-567 JQ-7)
   Frog fed from the turnout's own stock rails via K-RT then K-FE (18 AWG)
   Gaps just past each frog on the straight side (oval); turnout inside one block and one district
   [HUT 48 x 236 x 97 mm, proposed, beside the single track; cables down through the shelf slot]
```

---

Sourced facts in this sheet: 257 (rows TH-01 to TH-68, TP-01 to TP-40, TL-01 to TL-66, TS-01 to TS-21, TF-01 to TF-35, TC-01 to TC-27). Section 8 rows (TN-01 to TN-31) are gaps and are not counted.
