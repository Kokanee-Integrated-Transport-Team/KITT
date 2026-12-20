# Phase 2 review: Hardware data

Reviewed at main `ae197b9` on 2026-12-20, Ron's Phase 2 batch 1 workflow, every finding checked by an adversarial checker; read-only.

## Scope

Covered, unit hardware-parts: `hardware/parts/README.md`, all 20 part files in `hardware/parts/*.toml`, `hardware/bom/parts.csv`, and `tests/unit/test_hardware_parts.py`.

Covered, unit hardware-wiring: `hardware/wiring/inventory.toml`, `hardware/wiring/kitt-system.toml`, `hardware/wiring/test-track.toml`, `hardware/wiring/README.md`, `hardware/schematics/README.md`, and `tests/unit/test_kitt_inventory.py` (for what it asserts about the data). The three SVGs (`kitt-power.svg`, `kitt-logic.svg`, `kitt-system.svg`) were read only for agreement with `kitt-system.toml`.

Not reviewed here: `services/pi_services/kitt_inventory.py` and `cirkitt_model.py` (batch 2; read only to understand the schema), `kitt/layouts/oval-4x8/*.toml` (layouts area; one missed finding below points at `block_signals.toml`). Tests run: `test_hardware_parts.py` 25 tests OK, 1 skipped; `test_kitt_inventory.py` 92 tests OK under `python -m unittest`.

Decision references (D-nnn, Q-nnn, U-nn) are to `decisions.md` and `questions.md` on the coordination branch. D-267 is cited nowhere on main at this SHA.

## Per file

**hardware/parts/README.md** (28 lines). Schema of the Cirkitt parts library: pins, bridges, sources and licence, candidate and generic flags, optional test-only fields, footprint placeholder. Read by `cirkitt_model.load_parts` (`cirkitt_model.py:221`, `parse_part` at :181) and the parts tests. Safety: none. Dead code: none. Drift: :6-23 omit `[ratings]` (v_in; wire_awg and terminal_pins, which `cirkitt_model.py:203-215` reads), `[[drives]]`/`[[loads]]`, `[mechanical]` thickness_mm and height_mm; :12 says each source has a URL, but the Pi survey sources have none (the test allows it, `test_hardware_parts.py:80`); :28 says every part is in `docs/hardware-reference.md`, but rail-section and track-section are not. Tests: some rules enforced indirectly; note citation keys (:14) are not checked.

**hardware/bom/parts.csv** (3 lines). BOM stub, every row prefixed `//`. Read by nothing. Already recorded as F086 (`docs/cirkitt/CIRKITT_AUDIT_APPENDIX.md:358`) with its planned replacement by a generated BOM (`docs/cirkitt-designer.md:284`, :586); not raised again here (see Refuted). Tests: none.

**hardware/parts/adafruit-pca9685-815.toml** (687 lines). CANDIDATE Adafruit 815 PCA9685 board, rev C: outline, holes, 64 pins with pad positions, bridges, fail-dark analysis of OE. Used by no wiring file. Safety: R7 pull-down means a broken OE wire leaves outputs enabled; fail-dark needs the pull-up at the board (:19-20); arithmetic at :19 checks out. This is the reference for finding 18. Dead code: ratings v_in (:69), thickness_mm (:73). Drift: none. Tests: PWM pin count and xy inside the outline (`test_hardware_parts.py:289-299`); bridges and OE facts untested.

**hardware/parts/arduino-mega-2560.toml** (1333 lines). Mega 2560 Rev3: 70 I/O pins with port, TQFP pin, functions, headers, power pins, bridges, regulator and USB/VIN facts. Safety: backfeed note for 5 V on a 5V pin with USB plugged (:27), no reverse protection on VIN (:24, :1128), regulator thermal limit at 12 V (:26); bears on D-242 and Q-011. Dead code: ratings v_in (:54). Drift: ICSP1 notes at :1272 and :1304 (finding 6). Tests: strong; the installed-core comparison (`test_hardware_parts.py:141`) never runs in CI.

**hardware/parts/diode-1n4148.toml** (39), **led.toml** (19), **logitech-unifying-receiver.toml** (32), **psu-dc.toml** (17), **resistor.toml** (26), **usb-hub-genesys-0610.toml** (59). Generic or survey parts, loaded by `cirkitt_model.load_parts` only. No safety logic, dead code or drift. Generic every-part tests only.

**hardware/parts/ex-csb1.toml** (204 lines). DCC-EX EX-CSB1 command station: power jack, track A/B outputs, RailSync, USB, OLED pins, post-fault note. Used by the wiring files; ratings.wire_awg and terminal_pins read by `cirkitt_model.py:207-216`. Safety: track outputs are power_out at 5 A; USB powers logic only (:21, :151); post-fault note (:17) agrees with D-206 and Q-047. Nothing actuates. Dead code: `[[drives]]`, `[[loads]]` (:188-201) and ratings v_in (:30) (finding 21). Drift: undefined source key S3 (finding 8). The 10 V v_min choice is recorded with its reason (see Refuted). Tests: generic only.

**hardware/parts/grove-rfid-125khz.toml** (95 lines). Seeed Grove 125 kHz RFID reader. Named by inventory item rfid_1, the only inventory item with a part. Dead code: ratings v_in (:23), height_mm (:27). Tests: generic plus item_pin existence (`test_hardware_parts.py:211-221`).

**hardware/parts/max485.toml** (91), **optocoupler-6n137.toml** (99), **optocoupler-h11l1.toml** (80). CANDIDATE hut parts (RS-485 transceiver, DCC input optocouplers). Loaded only. Dead code: ratings v_in (:17, :21, :19). Drift: none. Tests: DIP order and VO type for the optocouplers (`test_hardware_parts.py:281-287`); no MAX485 pinout test.

**hardware/parts/nce-bd20.toml** (86 lines). NCE BD20 current-transformer detector: terminals, sense-hole bridge, sensitivity and turns table. LOGIC output feeds Mega D24 (`kitt_mega.ino:14-15`). Safety: LOGIC is open collector with no pull-up, conducting to GND while occupied (:43-48); the part file states this correctly, and the open-wire consequence belongs to the inventory rows (finding 2). Turns limit against the 5 A CSB1 (:13). Dead code, drift: none. Tests: generic plus bridge type; the bridge is also covered by `test_cirkitt_erc.py:71`.

**hardware/parts/nxp-pca9685.toml** (294 lines). NXP PCA9685 chip: TSSOP28 pinout, power-on state, OE, prescale, address. Safety: power-on all outputs LOW with SLEEP set (:11); OE/OUTNE behaviour (:12, :245); prescale arithmetic (:13) checks out. Dead code: ratings v_in (:18). Tests: pin count and four positions.

**hardware/parts/pololu-mini-maestro-12.toml** (516 lines). Pololu Mini Maestro 12: logic header, 12x3 servo header, VSRV input, VSRV=VIN jumper, pads, USB. Allowed again by D-218. Safety: servo power is unregulated pass-through (:18); the VSRV=VIN jumper joins servo power to logic VIN (:19, :106), but its VSRV pin is not bridged to the VSRV net (finding 5). Dead code: ratings v_in (:59), thickness_mm (:63). Tests: J_LOGIC order, 36 servo pins, VIN range (`test_hardware_parts.py:251-259`); no bridge test.

**hardware/parts/rail-section.toml** (12), **track-section.toml** (17). Generic track parts used by the wiring files. Drift: not named in `docs/hardware-reference.md` (finding 7). Tests: generic.

**hardware/parts/raspberry-pi-5.toml** (821 lines). Raspberry Pi 5, the lost unit: 40-pin header with RP1 functions, USB, fan, debug UART, PCIe FFC, post-fault note. Used by no wiring file. Safety: GPIO not 5 V tolerant (:17); all 40 header pins are modelled as wireable with no note of D-267 (finding 27). Dead code: ratings v_in (:48). Drift: notes cite "RP1 Table 21 p.33" (:18-19), not in the RP1 source entry (:6) (finding 8). Tests: header order, power and GND positions, BCM numbers, functions (`test_hardware_parts.py:224-248`); Pi bridges untested.

**tests/unit/test_hardware_parts.py** (303 lines). Holds part files to their sources: loader agreement, dated sources, connector and pin agreement, holes, Mega tables against ArduinoCore, Pi header, Maestro, optocouplers, PCA9685, inventory roles, candidates. Opens no port. Drift: docstring :4-5 says every fact is cited; :71-82 do not check note keys. Gaps: finding 22. The checker found the hut and lift Mega roles are covered elsewhere (see Refuted).

**hardware/wiring/inventory.toml** (1993 lines). Device inventory and pin assignment table: every controller, board, supply, sensor, light and actuator with stage, evidence, pins per board, I2C addresses, procurement questions and retired records (pi, csb1 after the 2026-12-15 fault). Read by `kitt_inventory.py` (report, --pins, --shopping), `cirkitt_inventory.py`, `cirkitt_erc.py` and `cirkitt_gui.py`. No MQTT, serial or writes. Safety-relevant content: lamp D31-D33, BD20 B1 on D24 with pull-up (:368-370), detectors B2-B6 with pull-up (:387, 404, 421, 438, 455), turnout IR foul sensors, servo OE pins with pull-up (:614, 654, 1444, 1448-1451), lift track-power relays (:786-805), lift stepper and locks, elevator limits and e-stop (:1698-1736). Safety: findings 2 and 3; note 28. Drift: findings 9, 10, 11, 12, 14, 15, 16. Dead code: none; two section-header comments sit inside item tables (:1626, :1733), valid TOML. Tests: below.

**hardware/wiring/kitt-system.toml** (582 lines). System drawing model: devices and power/logic links with status known or placeholder, plus electrical facts for Cirkitt checks; includes `test-track.toml`. Read by `link_system.py`, `cirkitt_checks.py`, `cirkitt_model.py`, `cirkitt_erc.py`, `kitt_inventory.py`. Names /dev/ttyUSB0 and /dev/ttyACM0 as labels only. Marked DRAFT, do not wire (:4-6). Safety: placeholder Pi I2C link to the PCA9685s (:489-496) against D-267 (finding 1). Drift: findings 13, 14, 17. Tests: SVG freshness (`test_link_system.py:71`); no check for a Pi GPIO or I2C link.

**hardware/wiring/test-track.toml** (98 lines). Pin-level Cirkitt wiring of the 4x8 test track: csb1 (U2), main and prog sections, B1 gapped rail, BD20 (U5), six placeholder wires. Included by `kitt-system.toml:27`. All wires placeholder; header says do not wire (:5-6). Drift: places the retired csb1 unit; BD20 rail "not recorded" (:40, :73) against D-213 (finding 17); header says Mega pins go in the inventory "once that settles" (:8-10), and they are there now. Tests: indirect, through Cirkitt tests and inventory place ids.

**hardware/wiring/README.md** (136 lines). Folder guide; generic boilerplate (:1-39, :122-136) around the real description (:41-120). Drift: finding 18. :20 ties sensor IDs to MQTT topics "from wiring docs"; no wiring file defines a topic. The stale-SVG test claim at :56 is true.

**hardware/schematics/README.md** (54 lines). Index of schematics in a folder that holds only this README. Drift: finding 19.

**hardware/wiring/kitt-power.svg**, **kitt-logic.svg**, **kitt-system.svg** (194, 190, 196 lines). Generated by `link_system.py --write`, checked by `test_link_system.py:71`. All agree with `kitt-system.toml` and inherit its drift: P7 shows the Mega powered over the Pi's USB; L3 shows the Pi I2C link to the signal drivers.

**tests/unit/test_kitt_inventory.py** (610 lines). Unit tests for the loader and the real inventory. Uses a fake sketch string; no hardware. Asserts hut-0 servo OE on D46, DCC in on D2, RS-485 reserved, retired pi and csb1, nothing bought unconfirmed. Dead code: the `__main__` guard at :564-566 sits before `class RetiredTests` (:569) (finding 26). Drift: comment at :81 "D19 is the DCC input" (finding 12). Gaps: findings 23, 24, 25.

## Findings for later PRs

Safety

1. **safety** (drift against a safety decision), `hardware/wiring/kitt-system.toml:141-152, 489-496`. The model and the generated `kitt-logic.svg` L3 draw a placeholder Pi I2C bus 1 link to the PCA9685 signal drivers, which D-267 forbids; it contradicts `inventory.toml:179-183` and :199-200, which put the same boards on Mega D20/D21. The file is marked draft and do-not-wire, so this is not a live wiring hazard, but the System and Wiring tabs show a forbidden planned connection.
2. **safety**, `hardware/wiring/inventory.toml:368, 387, 404, 421, 438, 455`. The detector rows read the BD20 open-collector output with only a pull-up and no presence or loop-check pin, so after commissioning a broken or unplugged detector lead reads a steady CLEAR, which the stale check (`kitt/layouts/oval-4x8/occupancy.toml:31`) does not catch, against D-001 and CLAUDE.md:28-29 (unknown counts as occupied). The hut design's remedy, a presence wire per detector plug (`docs/full-size-layout.md:243`), is not in the inventory; Ron sets it as a design requirement at review.
3. **safety**, `hardware/wiring/inventory.toml:1698-1736` (pins at :1705, :1718, :1731). The elevator top and bottom limits and e-stop are planned with an internal pull-up and "Switch contact (normally open or closed) not chosen". With a normally open contact a broken or unplugged wire reads not pressed; D-265 requires STOP to fail safe (an open or unpowered line reads STOP), and the rows neither record that nor require a normally closed contact.
4. **safety**, `services/pi_services/kitt_inventory.py:56, 202-204`. The loader accepts pin uses on board "pi" (BOARDS at :56, the board check at :204) with no rejection under D-267, and D-267 is cited nowhere on main, so a future inventory row on a Pi header pin passes every check. No such row exists today. Outside this area (inventory loader, batch 2) but it is the enforcement point for finding 27.

Bugs

5. **bug**, `hardware/parts/pololu-mini-maestro-12.toml:26, 42-55, 468-481`. Bridges join VSRV_POS to CH0..CH11_VSRV and JP_VIN to VIN, but nothing joins JP_VSRV to the VSRV net, so a wire JP_VSRV-JP_VIN (as :474 says to record the shorting block) joins VIN to an isolated pad. Cirkitt nets and ERC for a single-supply Maestro (:19, :106) are wrong. Fix: add `["JP_VSRV", "VSRV_POS"]` to bridges.

Drift

6. **drift**, `hardware/parts/arduino-mega-2560.toml:38, 44, 1272, 1304`. ICSP1 notes for pads 2 (+5V) and 6 (GND) say "Not connected to the ATmega2560", while bridges put them on the board's +5V and GND nets; the sentence holds only for pads 1, 3, 4 and 5.
7. **drift**, `hardware/parts/README.md:6-23, 28`. The schema omits `[ratings]` (v_in, wire_awg, terminal_pins; the last two read and validated at `cirkitt_model.py:203-215`), `[[drives]]`/`[[loads]]`, and `[mechanical]` thickness_mm and height_mm; :28 says every part is in `docs/hardware-reference.md`, which does not name rail-section or track-section.
8. **drift**, `hardware/parts/ex-csb1.toml:4-14, 21, 24, 135, 151` and `raspberry-pi-5.toml:6, 18-19`. CSB1 notes cite source S3, which is not in the sources list (defined only inline at :21 without a date), against README.md:12-14; the dated-source test does not see it. The Pi notes cite "RP1 Table 21 p.33", which the RP1 source entry does not list.
9. **drift**, `hardware/wiring/inventory.toml:676, 691, 713, 736, 758, 777, 798-799, 818, 835, 853, 871, 891, 909, 926, 945, 963, 980, 1475`. Every lift row says "Planned, not decided: Q-054" and lift_relays (:799) says the relay conflicts with D-001 and D-228; D-257 answered Q-054 (allowed as an in-series interlock) and D-262 says the lift relay rows follow D-257. D-228 concerns turnout commands, so its citation is wrong; dip_h0 (:1475) still says PR #105 is held on Q-054; no row records D-257's conditions.
10. **drift**, `hardware/wiring/inventory.toml:123, 276, 297, 692, 1144`. Supply rows still call U-02 "Mom-reported, unproven"; D-242 confirmed it. PR #155 fixed the same label only in the docs.
11. **drift**, `hardware/wiring/inventory.toml:333`. The lamp note says `kitt-system.toml` still has "green 22, red 23"; it shows 33/32/31 (`kitt-system.toml:221`, :529).
12. **drift**, `hardware/wiring/inventory.toml:1336, 1349`; `tests/unit/test_kitt_inventory.py:81`. RFID notes say D19/Serial1 is the DCC input; the DCC input is D2 (:1404) and D18/D19 are reserved for rs485_h0 (:1488-1491). The test comment repeats the error.
13. **drift**, `hardware/wiring/kitt-system.toml:138, 384-393`. The model and `kitt-power.svg` P7 show the Mega powered from the Pi's USB as a known connection, against D-242 (own supply, USB for data only) and `inventory.toml:123-125`. The model has no record of the 2026-12-15 fault (D-206) or the D-215 power ban, while the inventory retires the Pi and CSB1 (`inventory.toml:61-62`, :74-75).
14. **drift**, `hardware/wiring/inventory.toml:1698-1736, 1798-1810`; `kitt-system.toml:257, 270`. The elevator rows and the model put the elevator and lift I/O on the hut-0 Mega. D-265, D-266 and D-267 approved a separate Pi-commanded elevator controller (Rev H, issue #153) linked by USB only, and lift_board (`inventory.toml:670-682`) gives the lift its own board. The ESP32 note at :227 agrees with D-203(1); only its open question at :230 is overtaken.
15. **drift**, `hardware/wiring/inventory.toml:63, 77, 188, 211, 622, 662, 1452, 1850`. Notes say the tag field "comes with PR #103"; #103 merged (D-251) and `docs/equipment-tags.md:147` requires a `tag` on every item, but no item has one and `services/pi_services/kitt_tags.py` does not exist. Low severity.
16. **drift**, `hardware/wiring/inventory.toml:483, 495, 715, 760, 763`. Rows cite `docs/track-lift.md` (26 times, including the confirm question at :763 that --shopping shows), `docs/full-layout-block-control.md` and `hut0-pin-map-proposal.md`; none exists on main.
17. **drift**, `hardware/wiring/kitt-system.toml:189, 310-312, 422`; `test-track.toml:40, 73`. The BD20 rail is listed as not recorded, although D-213 put it on the red feeder. The turnout control is "not chosen", although D-228 decided the command path (EX-RAIL on the CSB1 by DCC accessory or a CSB1-side bridge); only the actuator or controller type is open (Q-033).
18. **drift**, `hardware/wiring/README.md:14, 24, 28-30, 48`. :24 and :28-30 say installers wire from the diagrams and that the diagrams are authoritative, while :48 says not to wire from them; :14 says the guides cover "Pi IO", against D-267.
19. **drift**, `hardware/schematics/README.md:9, 28-29, 37, 41-44`. Declares schematics in the folder authoritative for electrical design and pin mappings and lists three; the folder holds only the README, and pin assignments live in `inventory.toml` (`hardware/wiring/README.md:105-107`).
20. **drift**, `kitt/layouts/oval-4x8/block_signals.toml:4-6, 55, 62`. The source `kitt-system.toml:150` cites puts both PCA9685 boards on `bus = 1`, the Pi's I2C bus, against D-267, and names a Pi driver `services.pi_services.block_signals` that does not exist on main. Outside this area (layouts) but the origin of finding 1.

Dead code

21. **dead code**, `hardware/parts/ex-csb1.toml:188-201, 30`. `[[drives]]`, `[[loads]]` and `[ratings] v_in` in 10 part files have no reader on main; the reader is planned in open PR 89 (`docs/cirkitt/CIRKITT_AUDIT_APPENDIX.md:255`) and the design shows v_in (`docs/cirkitt-designer.md:418`). Pin i_max_a, v_min and v_max are parsed (`cirkitt_model.py:192-193`) and asserted by tests, but no `cirkitt_*.py` check uses them.

Test gaps

22. **test gap**, `tests/unit/test_hardware_parts.py:3-7, 71-82, 141-146, 274-279`. Cited source keys are not checked against the sources list, so S3 passes despite the docstring; the installed-core comparison always skips in CI; the candidate check is vacuous today (only rfid_1 names a part); no test covers the Maestro or Pi bridges, which is how finding 5 got through.
23. **test gap**, `tests/unit/test_kitt_inventory.py:110-129`. :124 and :128 require every lift row to start "Planned, not decided: Q-054" and :129 requires Q-054 in lift_relays, so correcting the data to D-257 (finding 9) fails CI. Fix both in one PR.
24. **test gap**, `tests/unit/test_kitt_inventory.py:11-20, 41-58`. No test checks the inventory's firmware pins against the real `kitt_mega.ino`: :45 uses FAKE_SKETCH, :54-58 a literal dict, and test_cli_exit_codes runs only --pins, which returns before the sketch is read (`kitt_inventory.py:926-931`). `test_kitt_mega_sketch.py:128-143` checks the sketch against `kitt-system.toml` only, so the inventory can drift from the sketch unnoticed.
25. **test gap**, `tests/unit/test_kitt_inventory.py:41-134`. No test enforces D-267 on the data: nothing rejects a `board = "pi"` pin row or a non-USB `from = "pi"` link in `kitt-system.toml`, so finding 1 passes CI.
26. **test gap** (nit), `tests/unit/test_kitt_inventory.py:564-569`. The `__main__` guard precedes `class RetiredTests`, so running the file as a script runs 87 tests, not 92. CI (discover) is unaffected.

Notes

27. **note**, `hardware/parts/raspberry-pi-5.toml:17, 65-110, 257-285`. The Pi part models all 40 header pins as wireable with UART0, I2C and SPI functions and has no note of D-267; part files already cite decisions (:16 cites D-206 and Q-047), so a one-line D-267 note follows practice. Enforcement belongs in the loader (finding 4).
28. **note**, `hardware/wiring/inventory.toml:614, 619, 1444, 1448-1449`. The servo OE rows promise no pulses at reset through a pull-up but do not say where it sits; `adafruit-pca9685-815.toml:20` says a Mega-end pull-up with R7 fitted leaves outputs enabled on a broken OE wire, and pi_temp_board (:1847) states board-end placement. Low risk: on a broken OE wire the servos hold their last position.


## Unsure

None. Every finding has a verdict; no checker errors.

## Refuted

- hardware-parts-2 (BD20 open wire reads clear, raised on the part file): the part file describes the BD20 correctly; the limitation is recorded where occupancy is decided (`occupancy.toml:41-45`, `test_occupancy.py:97`, `docs/full-size-layout.md:115-117`, :242-243). The inventory-side version stands as finding 2.
- hardware-parts-5 (BOM stub): duplicate of F086 (`CIRKITT_AUDIT_APPENDIX.md:358`) and already planned for replacement; nothing reads the file.
- hardware-parts-8 (hut and lift Mega roles untested): `kitt_inventory.check` runs `_check_mega` on every Mega board (`kitt_inventory.py:491-492`, :380-384) and `_role_problem` (:387-405) rejects wrong pins as CONFLICT, asserted by `test_kitt_inventory.py:41-45`; the missing part-file cross-check is redundant coverage.
- hardware-parts-11 (CSB1 v_min 10 V is permissive): a deliberate choice recorded with its reason (`ex-csb1.toml:22`, :30, :83) and listed as open in `docs/hardware-reference.md:48`; nothing reads it and the replacement is undecided (Q-047).

## Questions for the owner

None kept. The reviewer's question on block detector open-wire detection was dropped by the checker: D-001 already settles the rule, and the presence wire per detector plug (`docs/full-size-layout.md:243`, allowed under D-203(3)) is a design requirement Ron sets at review (finding 2). Only an exception to D-001 would need the owner.
