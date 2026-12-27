# Fact sheet D: train detection, identification and stopping at the lifts

Written 2026-12-27 for the revised report (D-824). Read only: nothing was bought, built, wired, flashed or powered (power ban, D-215 as amended by D-451). Every row names its source. A row that only a lead file gives is marked "lead, not re-read". Where two sources disagree, both are in section 7, with which one is newer.

**Status words.** BUILT-TESTED: a source says it was tested on the bench or the track. BOUGHT: ordered or in hand by a decision row or the finances record. DESIGNED: written or drawn in a merged design file or decided by a D-row, not built (code merged on `main` but never run on hardware is DESIGNED). PROPOSED: a file that calls itself a proposal or a draft ("do not build"), or a decision row that says "proposal, not decided". NOT KNOWN: no source says.

**Fact ids.** Every sourced fact has an id: H (hardware), P (power path), L (logic), S (sequence), F (failure), C (conflict). Section 8 items (N) are gaps, not facts.

**Citation form.** `M:path:line` = origin/main at `e60094dd`. `C:path:line` = coordination branch at `f900aa4e` (this worktree). `PRnnn:path:line` = that open PR's head (heads listed in 1.2). `D-nnn` = a row of `C:decisions.md` (its line number in that file is given once in 1.2 for each row used). Line numbers are of the file at that commit.

---

## 1. Scope

### 1.1 Subsystems on this sheet

1. **Block occupancy detection:** the NCE BD20 current detector, its sense wire, its logic lead, the controller input that reads it, the loop-back self-test, the presence proof, the resistive wheelsets on cars, and the Pi occupancy engine that decides what a reading means.
2. **Train identification (RFID):** the Seeed Grove 125 kHz reader now in the merged firmware and wiring (to be removed), the PN532 V3 13.56 MHz readers that replace it (test oval and full size), the tags, the reader leads, the controller ports, the messages to the Pi, and direction pairs.
3. **Sensor pins:** `M:docs/sensor-pins.md` (pin table, reserved pins, reassignment rules) and the test-track sensor proposal `M:docs/test-track-sensors/README.md`.
4. **Stopping a train at a precise spot:** on the test oval (siding-end IR beams, creep, `ATTIMEOUT`, the arrival check) and at the full-size lifts A and B (zone node, spot beams, spot reader, "can car at spot", dead rail section and its relays, run-on, overrun beam, can position beams, guard beams, barrier arms).

Not on this sheet (other sheets): track power and districts, turnout points and the turnout IR foul beams (only their part type is noted here because the siding beams use it), signals, the inside of the lift and unloader machines behind their terminal blocks, the wall hatches, the emergency stop circuit.

### 1.2 Sources read

`main` was at `e60094dd` (2026-12-27 00:43 UTC); `coordination` at `f900aa4e`.

**On main (merged):**

| Key | Path | What it is |
|---|---|---|
| SP | M:docs/sensor-pins.md | pin table rules, reserved Mega pins (design only, line 3) |
| TTS | M:docs/test-track-sensors/README.md (and sensor-layout.svg) | riley316's sensor proposal, updated 2026-12-21; "Nothing here is wired, bought or tested" (line 4) |
| FSL | M:docs/full-size-layout.md | full-size plan: sections 2 (detection), 3 (RFID), 6 (bus rules) |
| BDR | M:docs/beer-delivery-runs.md | delivery run design: stop spot, arrival check, overrun |
| SAF | M:docs/SAFETY.md | occupied-block and IR rules |
| COMM | M:docs/commissioning.md | detector and reader commissioning |
| OMC | M:docs/om/commissioning.md | BD20 bench test, first power-on checks |
| INS | M:docs/om/installation.md | BD20 wiring on the oval |
| BL | M:docs/block-lights.md | block light 1 on the BD20 |
| HWR | M:docs/hardware-reference.md | part sources |
| MQ | M:docs/MQTT_TOPICS.md | topic list |
| KM | M:firmware/arduino/kitt_mega/README.md and kitt_mega.ino | hut 0 Mega sketch v2: BD20 B1, Grove reader, lamp, temperature bar |
| RRM | M:firmware/arduino/rfid_reader_mega/README.md and .ino | bench sketch for the Grove reader alone |
| BBT | M:firmware/arduino/bd20_bench_test/README.md | BD20 bench test (PR 148, D-275) |
| RRP | M:firmware/rfid_reader/rfid_reader.ino | MicroPython pseudocode, MQTT topic |
| GRV | M:hardware/parts/grove-rfid-125khz.toml | Grove reader part file |
| BDP | M:hardware/parts/nce-bd20.toml | BD20 part file (NCE manual 07/01/02) |
| IRS | M:hardware/parts/ir-foul-sensor.toml | TSSP4038 placeholder part |
| SYS | M:hardware/wiring/kitt-system.toml | system drawing data |
| TT | M:hardware/wiring/test-track.toml | test track wires W001 to W017 |
| INV | M:hardware/wiring/inventory.toml | device inventory |
| OCT | M:kitt/layouts/oval-4x8/occupancy.toml | detectors, readers, direction pairs, IR placeholders |
| OCC | M:services/pi_services/occupancy.py | occupancy engine rules (docstring) |
| LL | M:services/pi_services/link_layout.py, link_decode.py | tag line parsing |

**Open PR heads (not merged):**

| PR | Head | Path read | What it is |
|---|---|---|---|
| 160 | a6d956ce | hardware/beer_elevator/control_board/revH/README.md | Rev H elevator control board |
| 189 | c06d8f42 | firmware/bos1/README.md, hardware/bos1/README.md, firmware/beer_elevator/main.py, PI_PROTOCOL.md, firmware/rfid_125khz_test/README.md | BOS-1 order station (PN532 reference), elevator firmware (sensor 4 "beer on train") |
| 193 | f9849002 | docs/turnout-clearance-sensors.md | IR foul beam part and per-beam test (the siding beams use the same part, its line 68 to 70) |
| 263 | c3d06925 | docs/cror-signals.md | 3.9 what KITT can sense; 3.10 zone arms; need 11 |
| 282 | 16cd15d0 | hardware/bdt1/SEQUENCE.md, README.md, bdt1_bench/README.md | BDT-1 unloader and wall lift: car-in-position and can sensors |
| 143 | b029ec3c | PR body, firmware/arduino/kitt_mega/kitt_mega.ino | AVR watchdog for kitt_mega |

PR 105, 121, 122, 135, 267, 280, 289, 290 were listed for this task; none of them defines detection, reader or stop-spot hardware beyond what the files above give, so no fact on this sheet cites them.

**Coordination branch design files (not on main):**

| Key | Path | What it is |
|---|---|---|
| TOS | C:review/drafts/test-oval-2026-12-24/test-oval-system.md | test oval system definition, revision 4, header: "DRAFT ... Do not build, buy or quote from it" (line 1) |
| FS1 | C:review/drafts/full-size-phase1-2026-12-24/full-size-phase1-system.md | full-size phase 1, draft 2, "Do not build" (line 1) |
| LHD | C:review/stakeholder-report-print/study/lift-design/lift-and-hatch-design.md | lifts and hatches, "Everything here is proposed" (line 3). Newer copy (commit 369eda1a, 2026-12-26 01:32 UTC) of C:review/lift-and-hatch-design-2026-12-25.md (commit 36288410) |
| BAD | C:review/stakeholder-report-print/study/arms-design/barrier-arms-design.md | barrier arms, third version, proposed (line 3). Newer copy of C:review/barrier-arms-design-2026-12-25.md |
| BKD | C:review/stakeholder-report-print/study/backing-design/backing-design.md | trains at A and B from either side: beams, stopping, overrun, proposed (line 3). Newer copy of C:review/backing-design-2026-12-25/backing-design.md |
| FAB | C:review/full-size-connections-fable-2026-12-25.md | Fable check of 122 full-size connections (D-746) |
| PN | C:review/part-sheets-item-j/elechouse-pn532-v3.toml | PN532 V3 part sheet from the Elechouse guide and NXP data sheet |
| FIN | C:finances.md | spending record |
| RFIDF | C:review/stakeholder-report-print/facts/RFID.md | earlier fact file, lead only |
| MECH | C:review/stakeholder-report-print/study/mechanisms/DONE.md | mechanism page notes, lead only |

**Decision rows used (line in C:decisions.md):** D-001 (23), D-213 (83), D-214 (84), D-215 (85), D-222 (92), D-257 (112), D-265 and D-294 (cited through BDR), D-301 (653), D-341 (138), D-378 (175), D-385 (182), D-386 (183), D-395 (192), D-409 (206), D-410 (207), D-412 (209), D-421 (218), D-440 (237), D-445 (242), D-446 (243), D-451 (248), D-456 (253), D-484 (281), D-485 (282), D-506 (303), D-511 (308), D-517 (314), D-539 (336), D-547 (344), D-553 (350), D-583 (380), D-584 (381), D-585 (382), D-587 (384), D-639 (436), D-641 (438), D-646 (443), D-647 (444), D-648 (445), D-649 (446), D-650 (447), D-651 (448), D-652 (449), D-653 (450), D-654 (451), D-655 (452), D-656 (453), D-657 (454), D-662 (459), D-687 (484), D-693 (490), D-696 (493), D-697 (494), D-701 (498), D-702 (499), D-724 (521), D-737 (534), D-738 (535), D-741 (538), D-744 (541), D-746 (543), D-758 (555), D-764 (561), D-792 (589), D-794 (591), D-804 (601), D-811 (608), D-822 (619), D-824 (621).

---

## 2. Hardware

### 2.1 Block occupancy detection

| Id | Part | Model or part number | Qty | Where it sits | Status | Source |
|---|---|---|---|---|---|---|
| H01 | Block detector | NCE BD20 current-sensing block detector, NCE 524-205; current transformer: one rail's feeder passes through the hole, no electrical contact with the track | 4 in hand (newest record); see C02 | test oval: one per block B1 to B6 | BOUGHT | BDP:1-14; FIN:70 (D-737: "4 BD20 detectors"); LHD:98 ("4 in hand") |
| H02 | Three more BD20 for B4, B5, B6 | NCE BD20 | 3 | B4 to B6 | decision "bought now" (D-697); no purchase line in FIN; see C02 | D-697 |
| H03 | 18 more BD20 (full count earlier planned) | NCE BD20 | 18, about $431.82 CAD | full layout and oval | condition: only after the loop-back bench check passes | D-378; FIN:32 |
| H04 | BD20 on block B1 (west curve) | NCE BD20 | 1 | test oval west curve, read by hut 0 Mega pin 24 | BUILT-TESTED: accepted by the owner on the track 2026-12-11; bench test passed 2026-12-16 (PR 148). Unwired since 2026-12-11/12, uncommissioned 2026-12-12 | OCT:45-60; INV:361-377 |
| H05 | Same BD20, earlier behaviour | | | | while wired 2026-12-09/10, kitt_mega reported `OCC B1 OCCUPIED` with no loco on B1, "even with fewer wraps" | INV:375 |
| H06 | BD20 ratings | terminal 2 LOGIC open collector, no pull-up, 10 mA at 12 V, specified with 10 kohm to 5 V and 0.47 uF; terminal 3 RELAY driver 150 mA; terminal 4 V+ 5 to 12 V DC; terminal 1 GND | | | maker's manual | BDP:42-69 |
| H07 | BD20 sensitivity | 1 turn 8 mA, 2 turns 4 mA, 3 turns 2.5 mA, 4 turns 1.9 mA, 5 turns 1.5 mA; at most 4 turns on a 5 A booster | | | maker's manual | BDP:12-13 |
| H08 | Desensitising resistor for long blocks | 500 ohm to 10 kohm, or 5 to 10 kohm pot, 1/4 W or more | as needed | across the BD20 per the manual | maker's advice; need on KITT NOT KNOWN | BDP:14; FAB:179 ("UNVERIFIED, bench only") |
| H09 | BD20 sense wire | the block's red (inner rail) feeder, passed once through the hole (trips at 8 mA); black feeder straight to the bus | 1 per block | near the bus | DESIGNED (D-213 red feeder) | INS:73-74; D-213 |
| H10 | Feeder through the BD20 on B1 | 20 AWG red, about 0.3 m bus to rail (estimate), under 1.5 A | 1 | B1 | DESIGNED (planned) | TT:150-174 (W003, W004) |
| H11 | Loop-back self-test wire | 30 AWG, four turns through the BD20 hole, from node pin D11 or D12 through 330 ohm, returned to BD20 terminal 1 | 1 per BD20 | in each BD20 hole beside the feeder | D-378 decides a loop-back self-test; the four-turn form is PROPOSED | D-378; TOS:402, 468, 715 |
| H12 | Presence wire in each detector plug | not chosen; no pin assigned | 1 per detector | detector plug | DESIGNED as a requirement, not built | FSL:290; INS:84-88; INV:373 |
| H13 | Block light 1 | LED on BD20 terminals 3 and 4, driven by the BD20's own lamp driver, no software | 1 per BD20 | at the BD20 | DESIGNED | BL:44, 82-87; TOS:402 |
| H14 | Resistive wheelsets | Yageo RC1206FR-073K3L 3.3 kohm 1206 chips, 200 pieces, plus 9 mL Wire Glue, about $26.30 CAD; four per car, 36 cars | 200 | on car wheelsets, so a car draws current the BD20 sees | approved, "order not recorded" | D-385; D-386; FIN:18; D-822 (host: 3.3 kohm, four per car, "correct") |
| H15 | Current detector host today | Arduino Mega 2560 (Keystudio clone) "hut 0", sketch `kitt_mega` v2 | 1 | test table, USB to the Pi | v2 merged, not flashed (D-429); v1 ran on the bench 2026-12-11 | SYS:167; RRM:3 (".ino" header); OCT:60 |
| H16 | Current detector host planned (test oval) | Keyestudio KS0002 Mega 2560 R3 plus KS0006 shield, one per turnout (MEGA-NODE-TC-01 to -04), two BD20 inputs each | 4 plus 1 bench | box beside each turnout (D-456) | APPROVED, order not recorded; Mega or Nano reopened for the report (D-539) | TOS:183-184; FIN:15 (F-3); D-408 in FSL:182-187; D-587; D-539 |
| H17 | Node input conditioning for BD20 | 10 kohm pull-up, 0.47 uF | per BD20 input | on the node board | PROPOSED | TOS:402, 477 |
| H18 | BD20 lead | 4-core 24 AWG, up to 1.1 m: 0 V, LOGIC, V+, loop-back out; 8 m to buy for the oval | 1 per BD20 | BD20 to node | PROPOSED | TOS:240, 402 |
| H19 | BD20 plug at the node | JST PH class, 2.0 mm, crimp, latched, 4 pins; two alike, labelled | 2 per node | node box | PROPOSED; part numbers not chosen | TOS:555 |
| H20 | Full-size detectors | one BD20 per block on the red feeder; "full layout gets detectors on every block" | 19 (FS1 draft) | each detected section | DESIGNED (rule); count PROPOSED | FSL:103-110; FS1:136 |
| H21 | Lift spot detectors | BD20 at A and at B, with its self-test (node pins D32, D11) | 2 | lift sections A and B | PROPOSED | LHD:98, 132 |

### 2.2 Train identification (RFID)

| Id | Part | Model or part number | Qty | Where it sits | Status | Source |
|---|---|---|---|---|---|---|
| H30 | 125 kHz reader (present firmware and wiring) | Seeed Grove 125KHz RFID Reader V1.0, SKU 113020002 (RoHS report model SEN11425P) | 1 | hut 0 Mega, Serial2 pin 17 | BOUGHT (acquired 2026-12-09); "Not connected yet" (owner 2026-12-11); to be removed | INV:1318-1333; GRV:2-9; D-341; D-446; SYS:251 |
| H31 | Grove reader data | 4.75 to 5.25 V; UART TTL 9600 8N1 or Wiegand 26 bit by jumper; reads "uem4100" 125 kHz tags; range up to 70 mm, 2.5 to 4 cm for continuous reads; separate wound coil antenna on a 2-wire lead into a 2-pin socket; current draw, output level not published | | | maker data | GRV:13-19, 23 |
| H32 | 125 kHz tags | type not recorded; a host expense line lists "tags" with servos and microswitches | not recorded | | BOUGHT (line in host list); type NOT KNOWN | FIN:67; INV rfid_tags ("Tag type not chosen") |
| H33 | 13.56 MHz reader | PN532 V3 (NXP PN532), generic "PN532 NFC RFID Module V3" kits | 15 ordered: two 5-packs $88.12 due 2027-01-05, a third 5-pack $44.06 (date not recorded); $132.18 CAD in all | test oval 12, two per block, on the four turnout Megas; 3 spare | BOUGHT (ordered; delivery not recorded) | D-409; D-410; D-687; FIN:26 |
| H34 | PN532 V3 board data (Elechouse guide) | VCC 3.3 to 5 V; HSU (UART) default mode; mode switch HSU = channel 1 OFF, channel 2 OFF; 5 V TTL on UART and I2C, 3.3 V TTL on SPI; 42.7 x 40.4 x 4 mm; read range 5 to 7 cm (free air); antenna leads cross the antenna at 90 degrees; HSU 115200 host range 113,096 to 117,712 baud | | | maker data; whether the ordered boards are the Elechouse design is NOT KNOWN | PN:9-13, 22-24, 107-146 |
| H35 | Reference reader at BOS-1 | generic red PN532 V3, about 43 x 40 mm, set to SPI (SCK GP1, MISO GP2, MOSI GP4, SS GP5 on an ESP32-S3-Zero), 5 V | 1 | BOS-1 order station | BUILT-TESTED on the perfboard: "Reader and 24-LED ring work on the perfboard. Not yet tested with the Pi" | PR189:hardware/bos1/README.md:3, 8, 19, 28; PR189:firmware/bos1/README.md:16-27 |
| H36 | Tags | 25 mm stickers, 13.56 MHz ISO 14443A, S50 1K (MIFARE Classic 1K class), pack of 50, $28.22 | 50 | under locos (plain stickers insulated by the owner's team) and every car | BOUGHT (ordered 2026-12-23, due 2026-12-29) | D-687; FIN:25; D-409; D-702 |
| H37 | Anti-metal tags | one pack, for the bench test only | 1 pack | bench | approved in principle; price not stated, no order | D-584 (JQ-11 a); FIN:17 |
| H38 | Reader names | `RFID-B<n>-01` and `RFID-B<n>-02`; the number has no direction or order meaning | 12 on the oval | | DESIGNED | D-485 (replaces D-484); D-445 |
| H39 | Oval reader placement | TC-01: RFID-B1-01 (curve, T1 end) Serial1, RFID-B3-01 (west end) Serial2, RFID-B4-01 (west end) Serial3; TC-02: B2-01, B3-02, B4-02; TC-03: B2-02, B5-02, B6-02; TC-04: B1-02, B5-01, B6-01 | 12 | three per turnout box (D-456) | PROPOSED | TOS:116-121; D-456 |
| H40 | Oval reader positions | main readers 25 mm and 475 mm from the west gap, bypass readers 175 mm and 325 mm, curve readers 150 mm or more beyond the turnout toe; no two closer than 150 mm; assumes a 500 mm isolated straight (estimate) | | | PROPOSED; lengths not measured | TOS:123 |
| H41 | Reader lead | 4-core shielded, 0.3 to 0.8 m on the oval, 12 m to buy; screen to node 0 V at the node end only; wire size (AWG) not recorded | 12 | reader to node | PROPOSED; length rule DESIGNED: 1 m, 2 m only after a bench test, beyond that a small controller beside the reader | TOS:239, 401; D-724 |
| H42 | Reader plug at the node | JST XH class, 2.5 mm, crimp, latched, 4 pins; three alike, labelled | 3 per node | node box | PROPOSED | TOS:556 |
| H43 | RX pull-up | 4.7 kohm from each Mega receive pin (D19, D17, D15) to logic +5 V | 3 per node | node board | PROPOSED | TOS:231, 401, 470 |
| H44 | Reader regulator | Murata OKI-78SR-5/1.5-W36-C (regulator no. 3 of three per node), 1.5 A | 1 per node | node board | PROPOSED (5 APPROVED, 8 more for the oval) | TOS:190, 317 |
| H45 | Reader fuse | radial polymer resettable fuse, 0.75 A hold, one for all three readers of a node | 1 per node | node board | PROPOSED; part TO SELECT (U-42) | TOS:207, 326 |
| H46 | Full-size readers | PN532 V3, same as BOS-1 | 24 in the FS1 draft (22 at 11 stands plus 2 spot readers); 16 in Ron's D-741 proposal (one per block, near a turnout; 5, 10, 16 by phase) | | PROPOSED both; D-741 waits for the host's yes; PQ-112 (reader controllers or nearest node) waits for the report (D-547) | D-446; FS1:136; D-741; D-547 |
| H47 | Spot reader at each lift | PN532 tag reader at A and at B, "2 of those ordered", under the can car's place; must read the tag over less than about 30 mm along the track | 2 | under the track at the lift centre | PROPOSED; 30 mm UNVERIFIED (bench test T11) | LHD:97, 128; FS1:178; BKD:125, 130, 443 |
| H48 | Entry reader at A (arms design) | second reader on zone node A pins D16, D17 | 1 | A entry | PROPOSED | BAD:250, 334 |

### 2.3 Stop-spot and position sensors

| Id | Part | Model or part number | Qty | Where it sits | Status | Source |
|---|---|---|---|---|---|---|
| H60 | Oval siding-end IR (stop spots) | ids IR-NB-W, IR-NB-E, IR-SB-W, IR-SB-E; "one near each end of each bypass" | 4 | north and south bypass ends | DESIGNED as placeholders; model not chosen in the file | OCT:125-149 |
| H61 | IR beam part (turnout beams; siding beams "can use the same part and the same per-beam test") | Vishay TSSP4038 38 kHz receiver (active low, 33 kohm internal pull-up, 2.0 to 5.5 V, delay about 0.18 to 0.34 ms) with Vishay TSAL6200 940 nm emitter (100 mA DC max) | 3 per turnout node on the oval (12) | | D-416 decides the pair; emitters APPROVED, receivers TO BUY; the part file has no datasheet read | IRS:2-8; PR193:docs/turnout-clearance-sensors.md:25-26, 68-70, 91-92; TOS:196 |
| H62 | IR beam sensors in hand | "Infrared beam sensors", $55.17 CAD; model not recorded | not recorded | | BOUGHT | FIN:68 |
| H63 | Count proposed for the oval | 8 IR: 4 at turnouts, 4 at siding ends, which "double as the stop spots"; model an open question | 8 | | PROPOSED (riley316) | TTS:15, 46-48 |
| H64 | Elevator "beer on train" sensor | sensor 4 on the elevator board input IN4 (ESP32 GPIO10), normally open switch assumed, must stay on 300 ms, fault after 10 s | 1 | elevator top, over the train | firmware written on PR 189; hardware test NOT KNOWN | PR189:firmware/beer_elevator/main.py:41, 59, 115-116 |
| H65 | Zone node (one per beer siding) | Arduino Mega 2560 with hut electronics, no servo and no frog relays; A = node id 19, B = id 20 | 2 | beside lift A and lift B | D-652 decides a zone node per beer siding; parts PROPOSED, none ordered | D-652; LHD:9, 65, 114 |
| H66 | Spot beams (lift design) | 38 kHz light beams, hut type: A 3 (one is "opening empty"), B 3 (third is "car empty") | 6 | at A and B | PROPOSED | LHD:94, 131, 136 |
| H67 | Spot beams (backing design, four per place) | b1, b2 at -120.5 and -104.5 mm, b3, b4 at +104.5 and +120.5 mm from the lift centre for a 225 mm car (-108, -92, +92, +108 for a 200 mm car), 10 mm above the rail, on slides, set at half the sensed car length minus and plus 8 mm | 4 per place | A and B | PROPOSED | BKD:117, 120-121 |
| H68 | Arm beams | at -450 and +450 mm (A), -480 and +480 mm (B), 10 mm above the rail: entry, slow down, whole train in | 2 per place | A and B | PROPOSED | BKD:122 |
| H69 | Can beam, B | at 0 mm, 65 mm above the rail: can there, can gone | 1 | B | PROPOSED | BKD:123 |
| H70 | "Can on train" beam, A | at 0 mm, 30 to 50 mm above the rail, wired to the track lift's board | 1 | A | PROPOSED | BKD:124, 362 |
| H71 | Beam decoder | 74HC238, one per place, sheet not opened | 1 per place | zone node | PROPOSED, UNVERIFIED | BKD:386 |
| H72 | Guard beams at B | 24 V beams, 0.90 m from the lift centre on each side; a train that blocks one while B is not released kills all track by wire | 2 | either side of B | PROPOSED | BKD:12-13, 409-412 |
| H73 | BDT-1 can and car sensors | S1 car in position: "Not designed"; S2 can on car: break-beam 1 (bench) or time of flight (sheet), "Sensor type and housing not defined yet"; TOP, TRAY, CART-EMPTY beams | | unloader at B | PROPOSED (riley316, WIP); bench uses "IR break-beam pair, 3 mm, 5 V, open collector output" x 2 | PR282:hardware/bdt1/SEQUENCE.md:3, 25-33; PR282:hardware/bdt1/bdt1_bench/README.md:80 |
| H74 | Beam Adafruit 2167 | can on train; can between plates; tray | 3 | B machines | riley316's list; tray: concept | LHD:96 |

### 2.4 Dead rail sections and barrier arms at the lifts

| Id | Part | Model or part number | Qty | Where it sits | Status | Source |
|---|---|---|---|---|---|---|
| H80 | Dead rail section at each lift | both rails cut, opposite each other, fed through two relays in series | 1 at A, 1 at B | lift sections | PROPOSED | LHD:10, 221, 459-467 |
| H81 | Rail relays K-R1, K-R2 | Omron G7SA-2A2B 12 V (30 mA) in the lift design; G7SA-3A3B 12 V (41.7 mA), socket P7SA-14, in the arms design | 2 per place | A and B | PROPOSED | LHD:68; BAD:228 |
| H82 | Hold relay K-H and keep-alive K-KA | Omron G2R-2 5 V | 2 per zone node | zone node | PROPOSED | LHD:74 |
| H83 | "Can car at spot" output CS | Toshiba TLP241A photorelay (40 V, 2 A, 5000 V isolation, 3 mA on) in the machine's permission chain | 1 per place (plus T1, T2) | zone node | PROPOSED | LHD:29, 75, 133 |
| H84 | Zone node 12 V supply | MEAN WELL GST40A12 (one each for node A and node B) | 2 | | type decided (D-633); purchase not recorded | LHD:105 |
| H85 | Barrier arms | four: A-1, A-2, B-1, B-2, one at each end of the dead rails; look and move like a Canadian crossing gate (6 s up, 10 s down) | 4 | 0.45 m (A) and 0.48 m (B) from the can's place | D-758 puts arms in Phase 1; design PROPOSED | D-651; D-758; BAD:7-16, 55-56 |
| H86 | Arm servo | Adeept AD002 (turnout servo), powered only during a move, own 5 V converter | 1 per arm | in a 34 x 30 x 36 mm "bungalow" | 8 servos in hand (D-687); arm design PROPOSED | D-639; D-662; D-687; BAD:236 |
| H87 | Arm switches, beam, lamps, signal | UP closed from 75 degrees (12 V, 42 mA), DOWN closed below 3 degrees; beam across the track under the blade; 3 red and 1 blue LED per arm, amber at the machine; two-head mast red over red / red over yellow | per arm | | PROPOSED | BAD:237-240 |
| H88 | Arm timer K-TMR and servo power relay K-ARM | Omron G7SA-2A2B 12 V; K-TMR at A only | 1 (A) and 2 | zone nodes | PROPOSED | BAD:214-222, 229-230 |
| H89 | Catch trays | raised edge or catch tray on both sides of the siding at each arm | per arm | | DESIGNED (D-641); dimensions UNVERIFIED | D-641 |

### 2.5 Sensor pin rules and the test-track sensor proposal

| Id | Item | Fact | Status | Source |
|---|---|---|---|---|
| H90 | Pin map authority | the firmware is the source of the pin map; a Pi pin table that disagrees with the flashed firmware is wrong | DESIGNED (design only, nothing built, SP:3) | SP:13-16 |
| H91 | Runtime definitions | DCC-EX `<S>`, `<T>`, `<Z>` definitions over serial live in CSB1 RAM and are lost on restart; `<E>` (EEPROM save) is blocked in KITT; pins are never set this way | DESIGNED | SP:17-22 |
| H92 | One KITT pin table | proposed file `hardware/wiring/pins.toml`, one row per pin: board, pin, sensor id (`occ:B1`, `turnout:T1`, `device:ir`), kind, pullup, firmware constant, commissioned date | PROPOSED | SP:24-37 |
| H93 | Reserved Mega pins | 0 and 1 (USB serial), 17 (Serial2 RX, the RFID reader), 20 and 21 (I2C), and any pin the sketch claims | DESIGNED | SP:47-48 |
| H94 | After a pin change | the sensor counts as unknown until commissioned again; occupancy logic treats its block as UNKNOWN; manual driving gets a warning, anything automatic refuses the block | DESIGNED | SP:69-74 |
| H95 | Moving outputs | pins for outputs that move things need their own safety review (IR foul checks for turnouts, limit switches for the lift and elevator) before they are wired | DESIGNED | SP:80-82 |
| H96 | Test-track boxes | four boxes, one beside each turnout, each with that turnout's Mega, so servo, IR and point-contact wiring stays short | DESIGNED (D-450, D-456) | TTS:14 |
| H97 | Machine sensors (proposal) | elevator: bottom limit, top limit, can on cart, can on train; unloader (first guess): home limit, end limit, can still on train, can in tray; fridge (first guess): can ready, can count | PROPOSED | TTS:68-74 |
| H98 | Loading and unloading checks (proposal) | loading: siding IR, BD20 and RFID agree and the train is stopped, then `GO`; the train leaves only after `LOADED`. Unloading: the same train checks; "can still on train" clears, "can in tray" turns on, arm home | PROPOSED; the `LOADED` release is replaced by `STATE BOTTOM` (C26) | TTS:76-80 |
| H99 | Rules for the program (proposal) | unknown counts as occupied or fouled (unplugged sensor, silent box, restart); with track power off a BD20 cannot see a train; everything pauses on a jam, a dropped can or a sensor disagreement; a train late to the next sensor pauses everything; a short IR "clear" can be a coupler gap | PROPOSED; D-001 makes the first rule binding | TTS:97-106; D-001 |

---

## 3. Power

Each row is one load, from the wall supply to the load. "Not recorded" means the source names no value. No source gives a mains breaker or outlet circuit for any load on this sheet (see N01).

| Id | Load | Supply (model, voltage, rating) | Fuse or breaker | Wire (mm2 and AWG) | Connector | Switching device | What removes power on a stop | Source |
|---|---|---|---|---|---|---|---|---|
| P01 | Track current through each BD20 (sensed load, not a BD20 supply) | test oval: two EX-CSB1 kit supplies, 15 V 5 A each; CS-MAIN on the command station, A1 and A2 on the booster | firmware trip, KITT build MAX_CURRENT 3000 mA (command station) and 2000 mA (booster); shipped at 5000 mA; D-822: trip 3.0 or 2.0 A "not settled" | bus 16 AWG (1.31 mm2) stranded; block feeder through the BD20 20 AWG (0.52 mm2), about 0.3 m | board output plug (green, 3.5 mm pitch); terminal strips | CSB1 output driver; at a lift, K-R1 and K-R2 in series (below) | TRACK POWER STOP on the mains side of the two 15 V supplies (oval); the CSB1 itself | TOS:30, 300-301, 307, 396; TT:136-174; D-822 |
| P02 | BD20 V+ (terminal 4), present bench and B1 wiring | hut 0 Mega 5 V pin (shield V). The Mega was powered from the Pi's USB until the 2026-12-15 fault; it is to get its own supply (D-242): 9 V 1 A regulated into the barrel jack, Mega regulator | none named | not recorded | Mega sensor shield 3-pin header | none | not stated by any source | INS:77-81; SYS:170; TOS:305 |
| P03 | BD20 V+ (terminal 4), test oval node | PSU-A or PSU-B: MEAN WELL GST40A12-P1J, 12 V 3.34 A, hiccup above 105 %, then node regulator OKI no. 1 (logic rail, 5 V, 1.5 A) | 2 A fast-blow 5 x 20 mm at the supply end per node, then a 0.5 A hold resettable fuse for the two BD20 V+ feeds | 12 V: 18 AWG (0.82 mm2) pair up to 3 m; BD20: 24 AWG (0.20 mm2) core of the 4-core lead, up to 1.1 m | 5.08 mm 2-pin plug for 12 V, Schottky reverse diode; JST PH 4-pin at the node for the BD20 | none (always on) | the 12 V is not on any stop path in the sources; BD20 draw "under 0.05 A (not published; measured at step 19a)" | TOS:205-208, 217, 302, 315, 329; TOS:240, 242 |
| P04 | Block light 1 LED (on BD20 terminals 3 and 4) | the BD20's V+ | as P02 or P03 | short leads at the BD20 | at the BD20 | BD20 relay driver (terminal 3, 150 mA max) | goes dark only when the BD20 loses V+ | BL:44, 84-87; BDP:59 |
| P05 | BD20 loop-back drive (test current) | node pin D11 or D12 (Timer1), from the logic rail | 330 ohm in series limits it to about 15 mA one way (7.5 mA peak alternating part) | 30 AWG (0.05 mm2), four turns through the hole | returned to BD20 terminal 1 | Mega output pin | node stops: no drive | TOS:402, 468 |
| P06 | BD20 bench test drive | Mega D22 and D23, switched in opposite directions at about 6 kHz | 330 ohm recommended (about 15 mA), 220 ohm minimum (18 to 20 mA), 1 kohm for the sensitivity check (5 mA) | hook-up wire | breadboard | Mega pins | USB unplugged | BBT:15-41; OMC:48 |
| P07 | Grove reader (present wiring) | hut 0 Mega 5 V pin | none named | Grove 4-pin cable (red VCC, black GND); gauge not recorded | Grove connector, or Grove-to-jumper on the shield | none | not stated | SYS:497-506; RRM:27-36 |
| P08 | Three PN532 readers per test oval node | PSU-A or PSU-B 12 V (as P03), then regulator OKI no. 3, 5 V 1.5 A | 2 A per node at the supply; 0.75 A hold resettable fuse shared by the three readers | 4-core shielded lead, 0.3 to 0.8 m; wire size not recorded (RFIDF:55, lead) | JST XH 4-pin per reader at the node | none | not on any stop path; draw 0.181 A per reader, 0.543 A for three at once, 0.25 A typical when they take turns (estimates) | TOS:207, 317, 319, 326, 401, 556 |
| P09 | Spot reader and spot beams at a lift (zone node) | GST40A12 12 V for node A and node B; node logic as the hut | node fuse 2 A (arms design: 0.75 A at 12 V, 1.7 A with both servos stalled, estimate) | not recorded per wire; beams 8 x 24 AWG (0.20 mm2) to 1 m (backing design) | boxed 2 x 4 header for the four deck beams | none | zone node frozen or its 12 V lost: rails dead and CS off within 250 ms | LHD:105, 601; BAD:254; BKD:403-405 |
| P10 | IR emitters and receivers, test oval node | logic rail (OKI no. 1) | 0.25 A hold resettable fuse | 6-core 24 AWG (0.20 mm2), about 0.3 m | 2 x 3 boxed IDC header (FAB: 6 pins for 8 wires, change needed) | D25 to D27 enables, D10 38 kHz carrier | not stated | TOS:243, 330, 405; FAB:145 |
| P11 | Guard beams at B | 24 V loop supply, 0.15 A (W102) | not recorded | W102 2 x 22 AWG (0.33 mm2), 4 to 8 m; W104 4 x 24 AWG (0.20 mm2) 1 m per beam, 24 V 60 mA; W105 to D16 2 x 24 AWG, 5 V 0.5 mA | not recorded | rest contacts of K-GB to node D16 | a blocked guard beam while B is not released kills all track by wire (through SR-T) | BKD:12, 407-412 |
| P12 | Dead rail section at A and at B (the train's own traction power) | the district's track output through K4a, K4b (hatch relays), the loop bus, then K-R1, K-R2 in series, then tap 2, then the BD20, then the dead section, both rails | the district's firmware trip | not recorded | not recorded | K-R1 and K-R2, coils fed from node 12 V through a 0.25 A fuse, T1/T2 photorelays, SR-3/SR-4 contacts, the clear switches S-CLR1/S-CLR2 and the two poles of K-H | K-H opens within 20 ms on HOLD, a clear line opening, a dark tap for 250 ms, FAULT or a start; relay release with diode and 15 V zener "under 50 ms" (bench test B29); D-822 records "overrun cut up to 70 ms" | LHD:221-226, 263-266, 803; D-822 |
| P13 | Arm servos | 12 V through K-ARM, K-R1 rest, K-R2 rest, two 5 V converters, gates | node fuse 2 A | servo 22 AWG (0.33 mm2), 3-pin servo plug, up to 1 m | 3-pin servo plug | K-ARM and the K-R rest contacts: servo power only while the rails are dead | stop button or frozen program removes servo power (K-ARM); the arm then stays where it is (D-662) | BAD:207-222, 236, 254, 258 |
| P14 | Elevator loading spot on the oval (track cut-out) | the spot's track feed | not recorded | not recorded | not recorded | a relay driven by the cart-at-bottom switch, fail-safe (broken wire or failed relay leaves the section unpowered) | the cut-out itself | D-506 |

---

## 4. Logic connections

### 4.1 Block detection

| Id | From (device, pin) | To (device, pin) | By (wire, bus, protocol, address) | Meaning of each state | Broken wire or stopped controller (only where a source says) | Source |
|---|---|---|---|---|---|---|
| L01 | BD20 terminal 2 LOGIC (open collector) | hut 0 Mega D24, INPUT_PULLUP | wire, 24 AWG core of the BD20 lead; GND terminal 1 to Mega G | LOW = occupied; floating = clear | an unplugged or broken LOGIC or GND lead reads a steady CLEAR on the pull-up | KM:24, 56; kitt_mega.ino:15-16, 495; TT:202-220; SYS:633-640; INS:84 |
| L02 | hut 0 Mega USB serial | Pi, `mega_feed` (sole port owner), then KITT LINK and the occupancy engine | USB, 115200 baud, text lines | `OCC B1 OCCUPIED` / `OCC B1 CLEAR`, sent after a change held 50 ms and every block once a second | `mega_feed` holds lamp letters after 2 s of silence and resets the Mega by DTR after 3 s, at most 3 resets in 60 s; the Pi counts a Mega detector UNKNOWN 5 s after its last report | KM:76, 136-146; kitt_mega.ino:82-83, 174-190; OCT:33 |
| L03 | Pi occupancy engine input | Pi occupancy engine output (KITT LINK, Throttle, right of way) | software (`occupancy.py`), dry run, sends nothing | a CLEAR counts only while track power and the detector's district are proven live and only after that proof began; a CLEAR after OCCUPIED counts after 1.0 s (`clear_holdoff_s`); an uncommissioned detector's OCCUPIED is used, its CLEAR never | no `mega:` detector's CLEAR is trusted at all until a presence proof is built (MEGA_LEAD_DOUBT); a CLEAR under a train reported stopped is a HALT | OCC:28-58, 112-123; OCT:33-36 |
| L04 | BD20 terminal 2 LOGIC | test oval node D32 or D33 | wire, 24 AWG, 10 kohm pull-up and 0.47 uF at the Mega | LOW = occupied | open lead or dead BD20: the loop-back test fails, the node reports the detector unproven and the block counts occupied | TOS:402, 477, 864 |
| L05 | Node D11 or D12 (Timer1) | BD20 hole, four turns, back to terminal 1 | loop-back wire through 330 ohm | the test drives 20 ms once a second while the block reads clear; the BD20 must then read occupied, or "unproven". During the window W (20 ms drive + 4.7 ms filter + BD20 release time) the node reports the occupied bit as before the test | condition: W must be 100 ms or less; otherwise the test runs only on a Pi command with track power off, once per session, and goes to the owner as a card | TOS:715 |
| L06 | Test oval node | Pi (CAN adapter DSD TECH SH-C30G, listen-only, behind a USB isolator) | CAN 125 kbit/s, isolated (ISO1042), Cat5e daisy chain; state frame M9, ids 0x041 to 0x044 | M9 byte 3: BD20 1 and 2 occupied (held during the self-test window); byte 4: BD20 1 and 2 loop-back proven | a frame older than 250 ms counts as occupied (for the node-to-node use); CAN adapter or first cable lost: every stamp ages past 250 ms, the Pi clears every latch, all off, STOPPED | TOS:400, 710, 786, 851; D-400 |
| L07 | Pi | CSB1 EX-RAIL | an expiring "block clear" latch per block, set by the Pi | latch set = block clear for EX-RAIL | with the Pi offline every block counts occupied and nothing runs; no CSB1 inputs are used for occupancy | D-587 (PQ-115 a) |
| L08 | Node TC-01 (B1) and TC-02 (B2) state frames | TC-04 and TC-03 | CAN, ids 0x041 and 0x042 | B1 or B2 occupied bit for the throw hold | a frame older than 250 ms counts as occupied | TOS:710, 716 |
| L09 | BD20 terminals 3 and 4 | block light 1 LED | wire at the BD20 | lit while the BD20 senses current | keeps working with the Mega and the Pi lost; blinks once a second during the loop-back test on the oval design | BL:44, 84-87; TOS:715 |

### 4.2 Train identification

| Id | From | To | By | Meaning | Broken wire or stopped controller | Source |
|---|---|---|---|---|---|---|
| L20 | Grove reader TX (yellow, Grove pin 1) | hut 0 Mega D17 (RX2, Serial2, INPUT_PULLUP) | wire; UART 9600 8N1; reader RX (white) and Mega D16 (TX2) not connected | frame assumed STX 0x02, 10 ASCII hex ID, 2 ASCII hex checksum (XOR of the five ID bytes), ETX 0x03; "verify on the bench" | the pull-up keeps the line idle with no reader plugged in, so no `TAG` or `ERR` lines | KM:22-23, 178-180; kitt_mega.ino:12-14, 86-96, 505; SYS:573-580; GRV:46-58 |
| L21 | hut 0 Mega | Pi (`mega_feed`, KITT LINK RFID pane) | USB 115200 | `TAG <10 hex>`; the same tag within 1.5 s is one read; `ERR frame_length`, `ERR checksum`, `ERR frame_overflow` | as L02 | KM:77-78; kitt_mega.ino:92, 222-233 |
| L22 | Pi parsers | KITT LINK, layout `[rfid.tags]` | regex | a tag line is accepted only as exactly 10 hex digits | a 4-byte or 7-byte PN532 UID would be refused (see C29) | LL: link_layout.py:59, 244-245; link_decode.py:55 |
| L23 | Bench sketch `rfid_reader_mega` | Pi | USB 115200 | same `TAG`/`ERR` lines; reader on pin 19 (Serial1), not 17 | | RRM:22-23, 31, 49-56 |
| L24 | PN532 TX (printed SDA or TXD) | node D19, D17 or D15 (RX1 to RX3), 4.7 kohm to 5 V | 4-core shielded lead; PN532 HSU at 115200 (the Mega runs 2.1 % fast), 5 V | PN532 HSU frames, read non-blocking in one bounded slice per loop | reader rail lost or a reader hangs: identity unknown for that pass; no effect on turnout, frog, lamps or lined (D-409 condition 3); reader FAULT on CAN; recovers at the next node power cycle | TOS:401, 470, 707, 859; D-585 (PQ-110 a); D-409 |
| L25 | Node D18, D16 or D14 (TX1 to TX3) | PN532 RX (printed SCL or RXD) | same lead | commands to the reader | | TOS:470; PN:31-38, 60-79 |
| L26 | Node | Pi | CAN frame M10 "RFID read", ids 0x081 to 0x084, 8 bytes: byte 0 reader index (bits 7, 6), 7-byte-UID flag (bit 5), read counter (bits 4 to 0); bytes 1 to 7 UID, zero padded for 4 bytes; sent 3 times, the Pi drops repeats | a read at that reader | no age field | TOS:400, 770 |
| L27 | Two readers of one block (direction pair) | Pi occupancy engine | software; `pair_window_s` = 10 s; `cw_first` = the reader read first when the train runs CW | which reader reads first gives the direction; KITT learns the loco's facing, then follows the DCC direction bit | a pass against the expected direction HALTS everything; on curve blocks a longer pairing window, and a curve result never overrides a straight one (D-584 JQ-12 b) | OCT:35, 82-95; OCC:68-71; D-584 |
| L28 | Pi rule while a route is live (test oval) | CSB1 | serial `</ START 967>` (full stop) | sent when any tag but the session cab's is read, or the session cab's tag at a reader not on the path | | TOS:752 |
| L29 | BOS-1 PN532 (reference) | ESP32-S3-Zero GP1, GP2, GP4, GP5 | SPI, switches 1 OFF 2 ON | tap read, UID only | `READER FAULT not responding`, retried every 5 s | PR189:firmware/bos1/README.md:18-27; PR189:firmware/bos1/BOS1_PROTOCOL.md:20 |
| L30 | Old pseudocode reader | MQTT gateway | topic `rfid/{reader_id}/tag/{tag_id}` | | pseudocode only; the generic topic list has `kitt/sensor/{sensor_id}/state` and no RFID topic; the merged path uses USB serial lines; no MQTT broker may be reachable off the Pi (D-553) | RRP:1-8; MQ:15-17; D-553 |

### 4.3 Stopping at a spot

| Id | From | To | By | Meaning | Broken wire or stopped controller | Source |
|---|---|---|---|---|---|---|
| L40 | Oval far siding-end IR (stop beam) | CSB1 input (option a: through a siding node that runs the per-beam test) | wire to a CSB1 sensor input; EX-RAIL `AT` / `ATTIMEOUT` | beam broken = train nose at the stop | option (a): broken wire, unpowered node or failed test reads "train at the stop", so a fault stops the train short; option (b) receiver straight to the CSB1 is not tested before a run. D-517 chose (a), "failing to stop" | BDR:30-34, 185-209; D-517 (DR3 a) |
| L41 | TSSP4038 OUT | node input with pull-up | wire, emitter on and off samples | emitter on LOW + emitter off HIGH = CLEAR; HIGH + HIGH = FOULED (object or broken wire); LOW with emitter off = UNKNOWN (foreign light, crosstalk, stuck receiver, OUT shorted) | every single-wire fault reads HIGH = no beam | PR193:docs/turnout-clearance-sensors.md:103-110, 125-136 |
| L42 | Zone node D18, D19 | spot tag reader | serial | tag read now | no tag | LHD:128 |
| L43 | Zone node D10; D25, D26 | beam senders 1 and 2 | 38 kHz carrier; enables | light on | no light | LHD:129 |
| L44 | Beam receivers 1 and 2 | zone node D34, D35 | wire | light seen | broken wire = blocked | LHD:130 |
| L45 | Beam 3 ("car empty", B only) | zone node D27 out, D36 in | wire | car empty | not empty | LHD:131 |
| L46 | "Opening empty" beam receiver (A only) | zone node A6, 22 kohm to 5 V, light = low | wire; sender on D46 with the arm beams | shaft opening empty | blocked: no RELEASE; blocked 50 ms while live opens K-H | LHD:136, 263-266 |
| L47 | Zone node D32; D11 | BD20 at the spot; its self-test | wire | occupied | occupied | LHD:132 |
| L48 | Zone node D23 | CS photorelay in the machine permission chain | photorelay, light fed from the K-KA switched 5 V | "can car at spot" | frozen program: K-KA drops, so permission is gone | LHD:133, 143 |
| L49 | Machine card P1, P2 (P3 at B) | zone node A4 (RDS), A5 (CSS), A6 (RELS, B) | opto, 10 kohm pull-up, 10 kohm in series, low = on | what the machine really receives | RDS on while the rails are LIVE = FAULT; CSS on while CS is off = FAULT | LHD:134-135, 253-257 |
| L50 | Command station | zone node, address 119 (A) or 120 (B) | DCC accessory packets over the rails, sent three times; address = 100 + node id | HOLD and RELEASE | the Pi (RONALD) acts on the reported state, never on having sent; LIVE ends by itself, never begins by itself | LHD:37, 504-506 |
| L51 | Zone node | Pi | CAN frame | spot state LIVE, HELD, MACHINE, DISTRICT DEAD, LOOP DEAD, FAULT / UNKNOWN; every state except LIVE counts as occupied | a frame older than 250 ms is UNKNOWN; CAN cut: nodes beyond the cut unknown, full stop in 250 ms | LHD:504, 603 |
| L52 | Four deck beams b1 to b4 (backing design) | zone node D34 (b1 and b4), D35 (b2 and b3) | through a 74HC238 decoder on D25, D26 with D10 to its enable; one beam lit at a time, 2 ms each, a dark slot ends each scan (about 10 ms, 12 ms at B); 22 kohm to 5 V on each line | pictures with the car's own tag: 0111 at the mark, loco on side 2; 1110 at the mark, loco on side 1; 0110 car alone; 0011 or 1111 not at the mark | cut wire, dead sender, dirt, no 5 V or node in reset reads blocked (never "outer clear"); a stuck receiver or stray light is found in the dark slot | BKD:146-151, 368-371, 384-399 |
| L53 | Guard beams at B | SR-T channels and node D16 (K-GB rest contacts) | 24 V wires W103a/b, W105 | train in the approach while B not released | blocked: all track dead by wire | BKD:12, 392, 409-412 |
| L54 | Arm UP switches U1, U2 | in the clear lines to K-H, K-R1, K-R2; read on D41, D42 | 12 V lines | arm proven up | rails live only with both arms up and the machine clear | BAD:207-213, 245 |
| L55 | Arm DOWN switches; arm beams | D39, D40; sender D46, receivers D47, D48 | wire | arm down; beam under the blade covered by a lowered blade | "down" with the beam clear = blade missing, FAULT | BAD:239, 245-247, 304 |
| L56 | Elevator sensor 4 (IN4, GPIO10) | elevator ESP32, then Pi as `LOADED` | input with pull-up; Pi link on Rev H J5 through the ISO7742 isolator | beer is on the train | 10 s without it: `FAULT beer not on train` | PR189:firmware/beer_elevator/main.py:41, 115-116, 701-705; PR160:hardware/beer_elevator/control_board/revH/README.md:16, 36 |
| L57 | BDT-1 board | Pi | not defined ("The messages between the station boards and the Pi, and the link they use": not covered) | step 1 needs block detection through the Pi and the local car-in-position sensor, both | | PR282:hardware/bdt1/SEQUENCE.md:49, 76 |
| L58 | CROR need 11 (zone arm) | signal aspect at a beer zone | zone frame age 2.5 s (assumed 1 s period) | arm proven up and authorised for this route and loco, dead section fed for this train | stale = not met | PR263:docs/cror-signals.md:300, 339 |

---

## 5. Sequences

### 5.1 Hut 0 Mega, `kitt_mega` v2 (merged, not flashed)

| Id | Step | What moves | What is checked | Device | Source |
|---|---|---|---|---|---|
| S01 | Power-up | nothing | lamp set to red flashing (unknown); each detector pin set INPUT_PULLUP and its level read as the first state; reader port opened at 9600 and pin 17 pulled up; `READY` line printed, then one `OCC` line per block | hut 0 Mega | kitt_mega.ino:483-507 |
| S02 | Every loop pass | nothing | in order: lamp watchdog, temperature bar, LED board, detectors, reader, Pi letters | hut 0 Mega | kitt_mega.ino:514-522 |
| S03 | Detector change | nothing | a new level must hold 50 ms before it is reported; every block is reported once a second whether changed or not | hut 0 Mega | kitt_mega.ino:82-83, 174-190 |
| S04 | Tag frame | nothing | STX starts a frame; 12 characters then ETX; checksum checked; the same tag within 1.5 s is not reported again, and each repeat read extends the window | hut 0 Mega | kitt_mega.ino:222-265 |
| S05 | Silence on the USB link | Mega reset by DTR | `mega_feed` holds letters after 2 s of silence, resets after 3 s, waits for `READY` before writing | Pi `mega_feed` | KM:127-146 |

### 5.2 Test oval node (PROPOSED, TOS draft)

| Id | Step | What moves | What is checked | Device | Source |
|---|---|---|---|---|---|
| S10 | Every loop pass, under 5 ms | servo only in a throw | in order: DCC-A decode, DCC-B validity, keep-alive pulse, point contacts, frog-enable, IR, one bounded slice of reader work, CAN | node Mega | TOS:707 |
| S11 | Once a second while a block reads clear | nothing | loop-back drive 20 ms on D11 or D12; the BD20 must read occupied; occupied bit frozen during the window | node Mega | TOS:715 |
| S12 | Throw request | servo | refused while a beam reads blocked or unknown, while foul memory stands, after a restart until beams and the turnout's own block read clear together and fresh; the block reading is the node's own BD20 (TC-01 B1, TC-02 B2) or the partner node's frame | node Mega | TOS:710 |
| S13 | Throw-allowed latch on the Pi | none | set only while the block's raw detector is fresh, has passed its loop-back and has read clear without a break for 3 s (PROPOSED), and the node reports beams clear | Pi | TOS:735 |
| S14 | Position proof for a route | loco at crawl | gained only by watching one change of block (X alone, X and Y, Y alone, each fresh from a loop-back-proven detector) with the session cab's tag, and no other tag, read on the right side | Pi | TOS:747 |

### 5.3 Oval delivery leg and arrival check (DESIGNED on main; beam path chosen by D-517)

| Id | Step | What moves | What is checked | Device | Source |
|---|---|---|---|---|---|
| S20 | Leg sequence | beer train | `MOMENTUM(ACCEL_MS, 0)`, `FWD(RUN_SPEED)`, `AT(near IR)`, `FWD(CREEP_SPEED)`, `ATTIMEOUT(far IR, T_creep)`, `STOP` in both branches, `IFTIMEOUT` marks the missed stop, `FREE` the blocks behind | CSB1 EX-RAIL | BDR:146 |
| S21 | Creep | train at creep | slows at the near siding-end IR, stops when its nose breaks the far one | CSB1 | BDR:30-34 |
| S22 | Backstop 1 | train | `ATTIMEOUT` on the far IR stops the loco when the creep lasts longer than `T_creep` = 2 x siding length / creep speed + 2 s (estimate); the leg ends as a missed stop | CSB1 | BDR:213-214 |
| S23 | Backstop 2 | train | if the near IR is never seen, the outer `ATTIMEOUT` on the near IR stops it | CSB1 | BDR:215-216 |
| S24 | Arrival check, after the EX-RAIL task ends | nothing | (1) far IR FOULED and near IR FOULED or the train is long enough to be past it; (2) the siding BD20 OCCUPIED, fresh, commissioned; (3) the siding reader read the beer train's own tag; (4) CSB1 reports speed 0; (5) no block outside the siding reads OCCUPIED. Any one missing: HOLD and alert; the IR alone never confirms position (a gap between cars can sit in a beam) | Pi run service | BDR:101-116 |
| S25 | Hand-over | elevator | `GO` only after the arrival check; the next leg only after `STATE BOTTOM` follows `LOADED` | Pi | BDR:243-247 |
| S26 | Stopping distance | | overrun = v_creep x (receiver + input + EX-RAIL + DCC + decoder delays) + coast; example (estimate) 30 mm/s x 0.06 s = 1.8 mm plus coast; the bench sets the beam position so the can car lines up | | BDR:218-236 |

### 5.4 Loading at A (full size, PROPOSED, detection and stop steps only)

| Id | Step | What moves | What is checked | Device | Source |
|---|---|---|---|---|---|
| S30 | 3: spot ready | nothing | S1 and S2 closed; lift asleep at the bottom or at S-WAIT; RELEASE; relays in; tap 2 live; RDS off | zone node A, wired | LHD:515 |
| S31 | 4: train comes | BEER-01 at Slow, route locked | turnout contacts | hut, wired | LHD:516 |
| S32 | 5: right car, right place | train stops | own tag read now; inner beam blocked, outer clear, 0.5 s; each beam seen both ways since the last visit | zone node A | LHD:517 |
| S33 | 6: speed 0, HOLD | rails go dead | K-R1 and K-R2 at rest, tap 2 dark, within 250 ms | wired | LHD:518 |
| S34 | 8: train still in place 0.5 s after the rails died | nothing | beams, tag | zone node A | LHD:520 |
| S35 | 9: "can car at spot" | CS on | CSS on, all of the above all the time | zone node A | LHD:521 |
| S36 | 12: can on the car | cart at top | beam "can on train" | program, one sensor | LHD:524 |
| S37 | 15 and 16: release and leave | rails live, train leaves | relays in, RDS off, tap 2 live, LIVE; block and next route free | wired, node, Pi | LHD:528-529 |
| S38 | 17: HOLD again | rails dead | detector (self-test good) and both beams clear for 3 s; then K-R1, K-R2 at rest | wired, node | LHD:530 |
| S39 | Time at A | | 20 s (estimate), plan with 23 s; 34 s if the cart had to go back to the bottom | | LHD:537; D-811 |

Unloading at B uses the same arrival steps ("as loading 4 to 9", LHD:545). At B the can's arrival is checked by lever and beam at the wall lift and beam 3 "car empty" at the node (LHD:549).

### 5.5 Stopping at the mark (full size, PROPOSED, backing design)

| Id | Step | Pulled | Pushed | Speed | Source |
|---|---|---|---|---|---|
| S60 | Entry | rail cut, signal at proceed, arms proven up | the same | Slow, 103 mm/s | BKD:175 |
| S61 | Slow down | near arm beam | near arm beam | 50 mm/s | BKD:176 |
| S62 | Measure | nose timed from b1 to b3, one car length: true speed v | from b3 (217 mm to go) | pushed 30 mm/s | BKD:177 |
| S63 | Creep | when 16 mm + 0.33 s x v + v squared / 60 is left to the mark (74 mm at 50 mm/s) | when the near arm beam clears (97 mm to go at A, 127 at B), at the latest 4 s after b3 | 15 mm/s | BKD:178 |
| S64 | Stop | first beam of the pair changes; the node waits 0.1 s; always speed 0, whatever the tag says | the same | 0 | BKD:179 |
| S65 | Prove the stop beam | not needed | back until b2 clears, forward until it blocks again, about 4 s | 15 mm/s | BKD:180 |
| S66 | Simulated result | at creep 15 mm/s: middle -2 mm, 99 % of stops -6 to +4 mm, 100 % within plus or minus 8 mm, no overrun beam change in 40,000; at 30 mm/s only 64 % within 8 mm | | | BKD:187-194 |
| S67 | Overrun | any further beam change at the mark means overrun (+8 mm); the node cuts the rails in 20 to 40 ms (estimate), without network or computer | | | BKD:200 |
| S68 | Tries | a correction is the other case: speed 0, RELEASE, creep back, about 5 s; at B two tries then FAULT; at A one try, only within 31 s of the raise | | | BKD:202-206 |
| S69 | Required accuracy | plus or minus 8 mm at B, from an older unloader; none written for the plates or the cart at A | | | BKD:171 |

### 5.6 Before "can car at spot" (CS), backing design (PROPOSED)

| Id | Condition | Source |
|---|---|---|
| S80 | "Stop expected" set, machine clear, arms proven up at arrival | BKD:357 |
| S81 | All beams seen clear with the section empty, then changed in the right order (near arm beam clear after the first deck beam blocked; first tag as recorded), or the proving move | BKD:358 |
| S82 | The ordered car's own tag read now, and its recorded length equals the length the posts are set for | BKD:359 |
| S83 | Picture 0111 or 1110, as recorded for this train | BKD:360 |
| S84 | Near and far arm beams clear: whole train inside | BKD:361 |
| S85 | B: can beam blocked. A: the lift's "can on train" beam sees nothing | BKD:362 |
| S86 | Speed 0 sent; pushed: stop beam proven by the short move; picture unchanged 0.5 s | BKD:363 |
| S87 | Rails dead (relays at rest, tap 2 dark), picture unchanged 0.5 s more | BKD:364 |

### 5.7 Barrier arms at A, new timing (PROPOSED, 45 s lift stop, train pulled)

| Id | Time | Arms, lamps, signal | Train is stopped by | Source |
|---|---|---|---|---|
| S70 | 0 s | arm lamps flash, both arms rise (20 s before the train needs the signal) | rails at A dead, signal red | BAD:104 |
| S71 | 6 to 7 s | both proven up | same | BAD:105 |
| S72 | 16 s | RELEASE, relay test | | BAD:106 |
| S73 | 52.2 s | car in place | speed 0 | BAD:111 |
| S74 | 52.5 s | HOLD, red over red, blue on, amber flashes, arms start down | dead rails | BAD:112 |
| S75 | 88.2 s | arms rise (S1 and S2 seen open after HOLD) | dead rails | BAD:114 |
| S76 | 97.2 s | RELEASE, train leaves | | BAD:118 |
| S77 | 117.8 s | HOLD, arms down in 10 s | | BAD:120 |
| S78 | 20 s lift stop (decided, D-811) | arms fully down for less than 2 s; shortest possible stop about 19.6 s | | BAD:125 |

### 5.8 Commissioning of detectors and readers

| Id | Step | Check | Source |
|---|---|---|---|
| S90 | Every BD20 before fitting | bench test with the Mega only: drive loop through the hole, pass when drive light and BD20 LED switch together; sensitivity: 1 kohm, one turn reads CLEAR, two turns OCCUPIED | OMC:35-72; BBT:46-77 |
| S91 | Detector on the layout | loco or resistor wheelset on the block: OCCUPIED; lifted: CLEAR | KM:177; BBT:97-100 |
| S92 | Commissioned flag | a detector passes only when the unplugged-lead check of OMC step 7 passes too; that check is not built, so no detector is marked commissioned | COMM:149-152; OCT:45-53 |
| S93 | Reader | pass a tagged loco slowly over it: one `TAG` line, the loco placed in the reader's block; an untagged loco: no read | COMM:125-126 |
| S94 | Direction pair | CW: the `cw_first` reader reads first; CCW the other; if both read at once they are closer than one tag's read range | COMM:127-130 |
| S95 | Oval bench steps (PROPOSED) | step 13: one reader reads at 21.5 mm through cork, tie and rail with a chassis and a steel weight behind the tag, no cross-read at 150 mm, UID length recorded; step 19a: one BD20 with four loop-back turns, occupied with 1 kohm across the rails, loop-back tried at four, three and two turns, release time measured | TOS:933, 945 |
| S96 | First lap on the oval (PROPOSED) | not before four detectors (B1, B2, B3, B5) are commissioned | TOS:958 |

---

## 6. Failure cases stated by a source

| Id | Case | What happens | Source |
|---|---|---|---|
| F01 | BD20 LOGIC or GND lead unplugged or broken, read on a pull-up | reads a steady CLEAR; cannot be told from an empty block | INS:84; OCC:38-42; TT:67 |
| F02 | Same, on the test oval node design | loop-back fails, the detector is reported unproven, the block counts occupied | TOS:864 |
| F03 | Track power off or district dead | a current detector reads CLEAR with a train standing; every block is UNKNOWN | TTS:100; OCC:30-37; LHD:504 |
| F04 | Detector goes CLEAR under a train reported stopped | HALT, latched until an admin acknowledges it; not a halt if track power is proven off | OCC:43-46, 59-67 |
| F05 | Mega silent | Mega detector UNKNOWN after 5 s; `mega_feed` resets the Mega after 3 s silence | OCT:33; KM:136-146 |
| F06 | BD20 false occupied | seen 2026-12-09/10 with no loco on B1; long blocks can false-trigger from rail capacitance | INV:375; BDP:14 |
| F07 | A car with no current draw | seen by no detector; the oval system runs the loco alone; a car joins only when its first and last axles draw current | TOS:58; PR263:docs/cror-signals.md (3.9) |
| F08 | Short vehicle between the three turnout beams | breaks no beam; seen only by the block detector if its axles draw current | TOS:712 |
| F09 | Gap between cars in a beam | a short "clear" can be a coupler gap; wait before trusting it; the IR alone never confirms position | TTS:106; BDR:115-116 |
| F10 | Known blind spots (oval proposal) | a can or derailed car may not be detected; in a curve the BD20 shows that something is there but not where; RFID sees a train only as it passes | TTS:110-112 |
| F11 | Reader rail lost or reader hangs | runs on, identity unknown for that pass; no effect on turnout, frog, lamps or lined; recovers at the next node power cycle | TOS:859; D-409 (3) |
| F12 | Wrong tag during a live route | full stop (`</ START 967>`) | TOS:752 |
| F13 | Uncommissioned reader reads a train where KITT does not have it | halt, with a "reader not commissioned" note | OCC:53-58 |
| F14 | Direction pair reads a train going the other way | HALT everything | OCT:85-87; OCC:61-64 |
| F15 | Oval stop beam receiver stuck at "beam seen" | not caught before a run if wired straight to the CSB1 (option b); covered by the timeout and the per-beam test (option a, chosen) | BDR:190, 203-206; D-517 |
| F16 | Oval missed stop | EX-RAIL stops the loco; dispatcher `unconfirmed` and HALT; "needs attention" | BDR:273 |
| F17 | Oval overrun past the far IR | arrival check sees the next block OCCUPIED or the near IR clear: HOLD | BDR:274 |
| F18 | Hut 0 Mega offline (oval run) | stop unaffected (stop IR on the CSB1); arrival check and next leg fail as UNKNOWN | BDR:278 |
| F19 | Turnout Mega or CAN offline (oval run) | stop unaffected; arrival check fails; no leg through that turnout | BDR:279 |
| F20 | Zone node frozen or its 12 V lost | rails dead and CS off; machine stops; 250 ms | LHD:601 |
| F21 | CAN cut | nodes beyond the cut unknown: full stop, 250 ms | LHD:603 |
| F22 | Beam wire cut, sender dead, dirt, no 5 V, node in reset (lift spot) | reads blocked, never "outer clear": no CS | BKD:370 |
| F23 | Beam receiver stuck or stray light (lift spot) | found in the dark slot of every scan: FAULT | BKD:371 |
| F24 | Pushed arrival: stop beam goes blocked by a fault or a hand in the last 30 mm | train stops up to 30 mm short and looks right; found by the proving move | BKD:372 |
| F25 | Pulled arrival: inner beam dies after the nose passed and the car also overruns | overrun up to 30 mm not seen; "weak, needs two faults in the same arrival"; found at departure | BKD:373 |
| F26 | Beam post knocked a few mm | wrong place; "weak": monthly check | BKD:376 |
| F27 | A loco without its car, or a nose of a train standing the other way | same beam picture; caught by the tag (not the car's), the can beam, and the order of events | BKD:154-157 |
| F28 | Arm stuck up / stuck down / half way / blade missing | FAULT, rails dead for the visit / second try then pin / FAULT after 8 or 14 s / "down" with beam clear = FAULT | BAD:301-304 |
| F29 | Arm UP switch stuck closed | found by the program when that arm is down; "not covered by wire": if only the other arm rises, both lines close and a train would push the lowered blade aside | BAD:305 |
| F30 | Power cut, stop or restart while the arms at B are down | arms stay down across the main track; the loop stands until a person presses RESET B | BAD:314 |
| F31 | Train under a falling arm | the arm's beam stops it; if not, 0.16 N on the roof | BAD:309 |
| F32 | Dead rails cannot stop cars pushed ahead of a loco | nothing is pushed through B | BAD:325 |
| F33 | A loco with a 3 s keep-alive at A | would touch the arm but stop before the machine (estimate); such locos barred until measured | BAD:62 |
| F34 | Elevator sensor 4 does not see the can in 10 s | `FAULT beer not on train` | PR189:firmware/beer_elevator/main.py:701-704 |
| F35 | BDT-1: train moves during a cycle | plates to HOME, STOP to the Pi, alarm; "The train side of this interlock is not designed (D-481)" | PR282:hardware/bdt1/SEQUENCE.md:70 |

**What no source covers:** a detector whose LOGIC lead is shorted to 0 V on the present hut 0 wiring (reads OCCUPIED for ever; only the halt logic would notice); interference between two PN532 fields at less than 150 mm (alternating fields decided until measured, D-584 JQ-13 a, but no figure); a reader reading a tag on the neighbour track 50.8 mm away (RFIDF:34, lead, not re-read); the PN532 next to the metal elevator frame or under an aluminum can (FAB:248, "unverified (bench test only)"); how the zone node learns that a hand-driven train stands at the signal (BAD:336); how a station board reports to the Pi at B (PR282 SEQUENCE:76).

---

## 7. Conflicts between sources

| Id | Topic | Source A (older) | Source B (newer) | Which holds |
|---|---|---|---|---|
| C01 | Reader type | merged firmware and wiring read a Grove 125 kHz reader on hut 0 pin 17 (KM:7; SYS:237-252; INV:1318) | PN532 V3 13.56 MHz on the turnout Megas (D-409, 2026-12-21) and at full size (D-446) | D-409, D-446. SYS:251 itself says the Grove is to be removed; removal needs the owner's yes (D-488 per SYS:251) |
| C02 | BD20 count in hand | "3 owned" (D-341, 2026-12-20); "3 BD20 are in hand for 6 blocks" (TOS:51, draft to D-687) | "4 BD20 detectors" in the host's expense list (D-737, 2026-12-25; FIN:70); LHD:98 "4 in hand". D-697 (2026-12-24) decided three more "bought now" for B4 to B6; no purchase line for them in FIN | 4 is the newest recorded count; whether the D-697 three are bought is not recorded (N05) |
| C03 | Grove reader pin | bench sketch on pin 19, Serial1 (RRM:22-23) | wiring file and `kitt_mega` on pin 17, Serial2 (KM:59-63); inventory still asks "17 or 19" (INV:1331, 1334) | not settled on hardware; moot if the reader is removed (C01) |
| C04 | Readers on the oval | 4 needed plus 3 optional (TTS:50-51); "6-8 readers" of the Grove type (FSL:127-129; INV rfid_4_8) | 12, two per block (D-409; TTS:53-55) | D-409 |
| C05 | Readers at full size | 42 (RFID note, lead: RFIDF:152) | 24 (FS1:136, draft 2, 2026-12-24); 16, one per block (D-741 proposal, 2026-12-25, waiting the host's yes) | none decided; D-741 is the newest proposal |
| C06 | Reader host at the lifts | "on the lift's own small controller" (D-741) | zone node at A and B (D-746 proposal, LHD:9); the Rev H cannot take it: 5 usable inputs, no free serial port (FAB:37) | D-746 and D-652 (zone node per beer siding) |
| C07 | Reader interface | SPI, pins D22 to D24 and D50 to D52 (D-409 condition 5; RFIDF:147, lead) | HSU on Serial1 to Serial3, off the MCP2515 SPI bus (D-585, 2026-12-22) | D-585. BOS-1 still uses SPI on its own board (PR189) |
| C08 | Level shifting | "Can the red PN532 connect straight to a 5 V Mega, or does it need level shifting?" open (TTS:18) | the board gives 5 V TTL on UART (PN:10, 110; maker's guide), but the shifter part and pull-ups are UNVERIFIED (PN:10, 113) | open until a board is read |
| C09 | Reader lead length | "to 2 m" (FS1:875, row D9) | 1 m; 2 m only after a bench test; beyond that a small controller beside the reader (D-724, 2026-12-25) | D-724 |
| C10 | Where the BD20s connect | hut 0 Mega D24 to D29 (INS:39-46, 89); six-hut plan with a Mega per block (INV:485-504, Mom-era) | turnout node Megas, reported on CAN (D-421, D-587); TOS:755 lists INS as "TO CHANGE" | D-587 |
| C11 | BD20 input pull-up | the Mega's internal pull-up (INS:80); the ATmega internal is 20 to 50 kohm, not the 10 kohm of the BD20 table (TT:67, UNVERIFIED) | 10 kohm external pull-up and 0.47 uF (TOS:402, 477) | TOS (proposal); the maker specifies 10 kohm to 5 V (BDP:50) |
| C12 | BD20 lead | 4-core 24 AWG, 1.1 m: 0 V, LOGIC, V+, loop-back (TOS:240, 402) | "3 wires, to 2 m" (FS1:874, row D8) | not settled; FS1 and TOS are both drafts of 2026-12-24 |
| C13 | Loop-back turns | D-378 says "a pin pulses a wire through the BD20's hole" (no count); TOS first had two turns (margin 1.9, TOS:402) | four turns of 30 AWG (margin 3.75, TOS:402, revision 4); whether four turns plus the feeder pass the hole is not known (U-29) | TOS revision 4 (proposal) |
| C14 | Feeder turns | one turn of the red feeder, 8 mA trip (INS:73-74) | "At one turn the detector needs two axles: 9.1 mA against 8, a reserve of 14 %. At two turns, 4 mA, a single axle would do" (MECH:9, lead, not re-read; the sum is on the occupancy mechanism page, C:review/stakeholder-report-print/study/mechanisms/06-occupancy/page.py:42) | not decided |
| C15 | Wheel resistor value | 10 kohm per axle, "assumed ... (UNVERIFIED)" (FS1:334, draft 2) | 3.3 kohm, four per car (D-386; host "correct", D-822, 2026-12-27) | D-822 |
| C16 | Time to cut the dead section on overrun | node cuts the rails in 20 to 40 ms (BKD:200, estimate) | K-H opens within 20 ms plus relay release under 50 ms (LHD:266, 803); "overrun cut up to 70 ms" accepted by the host for the report (D-822) | D-822 value for the report; neither measured |
| C17 | Arm rest position at B | D-639: arms "down by default" | B rests up and comes down only for unloading (BAD:14, 60; question 1) | D-639 stands until the owners answer BAD question 1 |
| C18 | Arm time limit | D-656: hardware timer, at most 60 s up per raise | K-TMR counts live rails only, opens at 47 s (44.5 to 49.5 s) (BAD:214-217, proposal, question 8) | D-656 until changed |
| C19 | Arm state on loss of power or proof | D-639 down; D-654 and D-657 fail up | D-662 (latest, confirmed by the owner's row): servo only, stays where it is on a power cut or any loss of power or proof | D-662 |
| C20 | Arms and train waiting | first arms timing cost about 10 s at A and 8 s at B (BAD:16) | D-792: "the train shouldn't have to wait"; third version raises the arms 20 s ahead (BAD:86-95) | D-792; third version proposed |
| C21 | Dead rail length at A | 1.65 m with a 3 s keep-alive (LHD:461) | 2.00 m if the section grows (BAD:57); 1.00 m on each side of the lift, because a car may lead from either side (BKD:18) | not decided |
| C22 | Beams per lift spot | two beams, inner blocked and outer clear at the loco-nose edge (FS1:178; LHD:517) | four deck beams b1 to b4 plus two arm beams (BKD:14, 117-125) | BKD is newer; not decided (BKD question 7) |
| C23 | Stop reference | the train's nose at the far IR (TTS:57-58; BDR:30-31) | the stop is taken from the end of the car, not the locomotive (BKD:15) | BKD for the full-size lifts; BDR for the oval sidings |
| C24 | Stop authority | far siding IR read by the CSB1 itself, a CSB1 input (BDR:30, 195-197; DR3 a by D-517) | at the lifts the zone node cuts the rails itself and reports on CAN (LHD:9-13; BKD:16, 200); D-587: "No CSB1 inputs are used" for block occupancy | two different places (oval siding, full-size lift); no source reconciles them |
| C25 | Loading and delivery spots on the oval | north bypass loads, south bypass unloads (TTS:20 Q7; BDR:70-73) | both on the north bypass B4; south bypass B6 a plain passing siding (D-696, 2026-12-24) | D-696 |
| C26 | Elevator protocol on `LOADED` | "Restart the train" on `LOADED` (PR189:firmware/beer_elevator/PI_PROTOCOL.md:36; main.py:7) | the train waits for `STATE BOTTOM` after `LOADED` (D-265, D-294 per BDR:243-247) | D-265 and D-294; the PR 189 text must change |
| C27 | Elevator STOP wire | Pi GPIO17 to elevator GPIO44 (PR189:PI_PROTOCOL.md:10-21) | USB only, nothing on the Pi's GPIO header (D-267 per SAF:70; BDR:251-252) | D-267 |
| C28 | Tag form | blue card-style tags under every loco and car (D-341) | plain 25 mm stickers (D-409, D-687) | D-409, D-687 |
| C29 | Tag number length | Pi parsers accept exactly 10 hex digits (LL: link_layout.py:59, 244) | PN532 UIDs of 4 or 7 bytes, flag in M10 (TOS:770) | the Pi side must change; not written (RFIDF:10, lead) |
| C30 | Reader tag names | `RFID-B<n>-<A or B>-01` (D-484) and placeholders RFID-A, RFID-B in OCT:68-80; RFID-01 to RFID-08 in docs/equipment-tags.md (RFIDF:153, lead) | `RFID-B<n>-01` and `-02`, no direction (D-485) | D-485 |
| C31 | RFID as a block detector until the BD20s arrive | asked by the host (D-696), Ron's answer: interim only, failing toward occupied, needs the host's yes on a written design | D-222, D-395, D-409 say otherwise; TOS:40-46 uses BD20 only | not decided; do not show as decided |
| C32 | Tags per vehicle | one per unit and per car (multi-train draft, RFIDF:158, lead) | two per vehicle, about 40 more to buy (FS1:811) | D-702 says only "all cars get tags"; not settled |
| C33 | Grove reader tags | 125 kHz button tags recommended, "Tag type not chosen" (INV rfid_tags) | removed with the Grove (D-341) | D-341 |
| C34 | Line drift | INV and TT cite "docs/full-size-layout.md:243" for the presence wire | the text is now at FSL:290 | minor; FSL:290 is the current line |

---

## 8. Not known (and who finds out)

| Id | Item | Who finds out | Where the gap is stated |
|---|---|---|---|
| N01 | Mains outlet and breaker for every 12 V node supply, the hut 0 Mega supply and the zone node supplies | coordinator (with the host on site) | no source on this sheet names one |
| N02 | BD20 board size and hole size; whether four 30 AWG turns plus a 20 AWG (or 16 or 14 AWG at full size) feeder pass | detection designer (bench, measure a BD20 in hand) | BDP:15; TOS:402 (U-29); FAB:85, 155 |
| N03 | BD20 release time, and so whether the once-a-second loop-back window stays under 100 ms | detection designer (bench step 19a) | TOS:715, 945 |
| N04 | BD20 V+ current | detection designer (bench) | TOS:329 ("not published; measured at step 19a") |
| N05 | Whether the three BD20 of D-697 were bought, and the true count in hand | host | D-697; FIN:70 (C02) |
| N06 | Presence wire: circuit and pin | detection designer, approved by the owners | INS:84-88; OCC:112-119 |
| N07 | False occupied on long blocks; need for the desensitising resistor | detection designer (bench) | FAB:179; BDP:14; INV:375 |
| N08 | Number of feeder turns (one or two) | owners, after the bench | MECH:9 (lead); INS:73 |
| N09 | Whether the ordered PN532 boards are the Elechouse design (shifter, pull-ups, pin order) | detection designer, on arrival (read the printing) | PN:10, 22-38 |
| N10 | Read range through cork, tie and rail with metal behind the tag; read zone length along the track (30 mm needed at a lift) | detection designer (bench steps 13, T11) | TOS:933; BKD:443; FS1:178 |
| N11 | Cross-read of a tag on the neighbour track 50.8 mm away | detection designer (bench) | RFIDF:34, 101 (lead) |
| N12 | Reader wire size (AWG) and core colours | detection designer | RFIDF:55 (lead); TOS:239 gives no AWG |
| N13 | UID length of the ordered stickers (4 or 7 bytes) | detection designer, first read | TOS:933 (U-31) |
| N14 | Reader read time and the highest safe speed over a reader (30 scale mph until measured) | detection designer (bench) | TOS:809 |
| N15 | Direction pairing window on curves | detection designer (bench lot) | D-584 JQ-12 b |
| N16 | 115200 baud over the reader lead at 1 m | detection designer (bench step 14) | TOS:401; RFIDF:105 (lead) |
| N17 | Reader pocket depth, cover and hole under the track | detection designer; track-support designer for the table top | RFIDF:28, 96 (lead) |
| N18 | Whether the beams see coupler heads at 10 mm (the four-beam scheme stands on this) | lift designer (bench T2) | BKD:127-128, 434 |
| N19 | Allowed stop error of the present lift and unloader | lift designer (riley316) | BKD:171; MECH:6 |
| N20 | Real creep speed at 15 mm/s and each loco's speed table | coordinator (bench, per loco) | BKD:185 |
| N21 | Run-on of each loco with no keep-alive and with a 3 s keep-alive (dead rail length) | coordinator (bench T9, T10) | LHD:457; BAD:59-62 |
| N22 | Car lengths actually in service (225 mm or 200 mm flat car) and the tag record of each car length | host | BKD:116-118, 131 |
| N23 | Which BDT-1 sensor is "car in position" at B, and its type | lift designer (riley316) | PR282:hardware/bdt1/SEQUENCE.md:25-26 |
| N24 | Messages and link between station boards and the Pi | coordinator, after the stakeholder meeting | PR282 SEQUENCE:76; D-756 (5) |
| N25 | 74HC238 decoder behaviour for the beams | lift designer | BKD:386 |
| N26 | Model of the IR beam sensors already bought ($55.17) | host | FIN:68 |
| N27 | Arm servo holding torque unpowered (gear train holds?) | lift designer (bench T1) | D-662; BAD:346 |
| N28 | How a hand-driven beer train asks for the zone route and how the node knows it stands at the signal | coordinator | BAD:336; D-648 |
| N29 | Which CSB1 inputs are free for oval stop-spot sensors | coordinator | BDR:208-209, 355 |
| N30 | Whether the main track 61 mm beside A needs the same rail cut | lift designer (B15) | LHD:469 |
| N31 | Rev H inputs for "can car at spot" at the elevator (5 usable, all used) | lift designer (riley316) | FAB:39, 274 |
| N32 | Spot reader near the metal elevator frame with a loaded can car above | lift designer (bench) | FAB:92, 248 |

---

## 9. Proposed connection diagrams (plain text, one page each)

Legend: `==P==` power, `--L--` logic, `##T##` track (rails, feeders), `[ ]` device. Status in each box.

### 9.1 Block detection on the test oval, one turnout node (PROPOSED, TOS)

```
 WALL 120 V                                                    
   |                                                           
 [PSU-A  MEAN WELL GST40A12-P1J  12 V 3.34 A]                  
   ==P== 2 A fast fuse (at supply) ==P== 18 AWG pair, <=3 m ==P==+
                                                                 |
 [MEGA-NODE-TC-01  KS0002 Mega + KS0006]  <--- 5.08 mm plug, reverse diode
   |  OKI no.1 logic 5 V                                          
   |    +== 0.5 A fuse ==P== BD20 V+ (term 4), 24 AWG, <=1.1 m ===+
   |    D32 <--L-- LOGIC (term 2), 10 k pull-up, 0.47 uF --------+|
   |    D11 --L--> 330 ohm -> 4 turns 30 AWG through hole -> term 1|
   |    GND ------------------------------------- term 1 (0 V) ---+|
   |                                                     [BD20, block B1]
   |                                                     terms 3,4 -> block light 1
   |    D33 <--L-- second BD20 (B3) as above, loop-back D12        
   |                                                             
   |  CAN (MCP2515 + ISO1042) --L-- Cat5e --L-- TC-02 ... TC-04 --L-- terminator
   |        state frame M9: occupied bits, loop-back proven bits    
   +--L-- [CAN adapter SH-C30G, listen-only] --L-- [USB isolator] --L-- [Pi]
                                                     Pi --L--> CSB1: expiring "block clear" latch
 TRACK                                                          
 [CSB1 output, 15 V 5 A supply, trip 3000 mA] ##T## 16 AWG bus ##T## red feeder 20 AWG
        ##T## through BD20 hole (1 turn) ##T## B1 inner rail;   black feeder ##T## direct
        block ends: both rails gapped (D-214)
```

### 9.2 Detection on hut 0 today (merged firmware, BD20 unwired, Grove not connected)

```
 [Pi] --L-- USB 115200 (via isolator, planned) --L-- [hut 0 Mega 2560, kitt_mega v2, not flashed]
                                                      5 V ==P== Grove VCC (red)     [Grove 125 kHz, BOUGHT, not connected]
                                                      D17 <--L-- Grove TX (yellow), 9600
                                                      5 V ==P== BD20 term 4          [BD20 B1, unwired since 2026-12-11]
                                                      D24 <--L-- BD20 term 2, internal pull-up, LOW = occupied
                                                      G   ----- BD20 term 1, Grove GND
 Mega supply: own 9 V 1 A (planned, D-242); was the Pi's USB until 2026-12-15
 Lines to the Pi: OCC B1 OCCUPIED|CLEAR (change + every 1 s), TAG <10 hex>, ERR ...
```

### 9.3 Train identification on the test oval, one node (PROPOSED)

```
 [PSU-A 12 V] ==P== 2 A ==P== [node] -- OKI no.3 5 V -- 0.75 A fuse (shared) --+
                                                                              |
   Serial1 D18 --L--> RX   [PN532 V3, HSU, ch1 OFF ch2 OFF]  RFID-B1-01  curve, T1 end
           D19 <--L-- TX   (4.7 k to 5 V at D19)  VCC <==P==+  GND ---- node 0 V
   Serial2 D16/D17 ------  [PN532 V3]  RFID-B3-01  north main, west end
   Serial3 D14/D15 ------  [PN532 V3]  RFID-B4-01  north bypass, west end
   lead: 4-core shielded, 0.3 to 0.8 m (rule 1 m), screen to 0 V at node end only
   plug: JST XH 4-pin, labelled
   node --L-- CAN M10 (0x081..0x084), 3 copies --L-- Pi --> occupancy engine, direction pairs
 Tags: 25 mm S50 stickers under each loco (insulated) and each car (D-409, D-702)
```

### 9.4 Lift spot A, loading (PROPOSED, LHD + BKD + BAD)

```
 TRACK  district output ##T## K4a ##T## K4b ##T## loop bus ##T## K-R1 ##T## K-R2 ##T## tap 2 ##T## BD20 ##T## DEAD SECTION (both rails cut)
                                                     coils: 12 V -0.25 A- T1 - SR-3 - S-CLR1 - UP arm1 - K-TMR - K-H - K-R1
                                                            12 V -0.25 A- T2 - SR-4 - S-CLR2 - UP arm2 - K-TMR - HUT - K-H - K-R2
 [GST40A12 12 V] ==P== 2 A ==P== [ZONE NODE A, Mega, id 19]
   D3  <--L-- DCC tap 1 (ahead of K4a)        A12 <--L-- DCC tap 2 (behind K-R2)
   D18/D19 <--L-- [PN532 spot reader, under the can car's place]
   D16/D17 <--L-- [PN532 entry reader]
   D10, D25, D26 --L--> [74HC238] --> beam senders b1..b4 (10 mm above rail)
   D34 <--L-- receivers b1+b4     D35 <--L-- receivers b2+b3   (22 k pull-up: cut = blocked)
   A6  <--L-- "opening empty" beam (sender D46)
   D32 <--L-- BD20     D11 --L--> BD20 self-test loop
   D6  --L--> K-H coil     D7 --L--> keep-alive K-KA
   D23 --L--> CS photorelay TLP241A ==> machine permission chain ("can car at spot")
   A4, A5 <--L-- RDS, CSS optos from the machine card
   D5, D8 --L--> arm servos (power: 12 V - K-ARM - K-R1 rest - K-R2 rest - 5 V converters)
   D39..D42 <--L-- arm DOWN and UP switches     D47, D48 <--L-- arm beams
   CAN --L-- Pi (state LIVE/HELD/MACHINE/...; >250 ms old = UNKNOWN)
   CSB1 --L-- rails: HOLD/RELEASE to address 119, sent 3 times
 [track lift card] "can on train" beam (30 to 50 mm high) --L-- lift board
```

### 9.5 Lift spot B, unloading (PROPOSED)

```
 Same rail chain as A (K-R1, K-R2, tap 2, BD20, dead section 1.97 m with 3 s keep-alive, 2.20 m in the arms design).
 [ZONE NODE B, id 20]
   D18/D19 <--L-- [PN532 spot reader]
   D34, D35 <--L-- deck beams b1..b4 via decoder;  D27 --L--> / D36 <--L-- beam 3 "car empty"
   D36 (backing design: can beam at 65 mm, own plug)
   D16 <--L-- K-GB rest contacts: guard beam blocked
   A6  <--L-- RELS (REL path fed)
   D23 --L--> CS photorelay ==> unloader permission chain (with K-C1, K-C2, ready 1, ready 2)
 [Guard beam side 1] ==P== 24 V W102 ... SR-T channels W103a/b: blocked while B not released = all track dead
 [Guard beam side 2]  same, 0.90 m from the lift centre
 [Arms B-1, B-2] rest up; down only for unloading (proposal, question 1)
 [BDT-1 boards (Rev H x2)] S2 can-on-car beam, TOP, TRAY, CART-EMPTY beams; link to the Pi not defined
```

### 9.6 Oval stop spot on the north bypass (DESIGNED on main, beam path D-517)

```
 [CSB1 EX-RAIL leg]  FWD(RUN) -> AT(near IR) -> FWD(CREEP) -> ATTIMEOUT(far IR) -> STOP
        ^ CSB1 sensor input (pin not chosen)
        |--L-- [siding node: per-beam test, emitter on/off; broken wire = "train at stop"]
                 |--L-- TSSP4038 receiver   TSAL6200 emitter ==P== (part per D-416)
 Confirmation (Pi, after the leg): far IR FOULED + BD20 OCCUPIED + siding reader read the train's tag
                                   + CSB1 speed 0 + no other block OCCUPIED
 Spots: loading and delivery both on B4 (D-696); IR ids IR-NB-W, IR-NB-E (placeholders)
```
