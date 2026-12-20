# Phase 2 review: Layouts and EX-RAIL

Reviewed at main `ae197b9` on 2026-12-20, Ron's Phase 2 batch 1 workflow, every finding checked by an adversarial checker; read-only.

## Scope

Oval layout unit: every file in `kitt/layouts/oval-4x8/` (README.md, automation.toml, block_lights.toml, block_signals.toml, diagram.toml, map.toml, myAutomation.ino, occupancy.toml, track-plan.svg), `kitt/routes/routes.toml`, `services/dispatch/map.example.toml` and `tests/unit/test_oval_layout.py`.

EX-RAIL and locos unit: `kitt/ex-csb1/myAutomation.ino`, `kitt/ex-csb1/myConfig.h`, `kitt/ex-csb1/ROW_Yield_Test_Plan.md`, `kitt/locos/roster.toml`, `kitt/locos/writeups.toml`, the four `kitt/locos/*.svg` drawings (presence and labels only) and `kitt/pi_temp_bar.toml`. There is no direct test file for this unit; the tests that load these files were read for their assertions.

22 files in all. Nothing in scope was skipped. Code outside the area (supervised_lap.py, throttle_gui.py, link_layout.py, link_locos.py, dispatcher.py, lap_scheduler.py) was read only where a finding depends on it; its own review is in other notes.

## Per file

### kitt/layouts/oval-4x8/README.md (112 lines)

- Purpose: describes the candidate 4' x 8' oval: blocks B1 to B6, turnouts T1 to T4, alignment routes 11 to 14, 16 insulated gaps, assumptions and open items.
- Connects: documentation only. Links track-plan.svg (:7) and docs/link-monitor.md (:19); gives the dispatch_map cross-check command (:25).
- Safety: states the dispatcher refuses live moves through blocks with no occupancy_sensor (:100-101, matches dispatcher.py:226-229 P6), that the gaps are for detection, not for stopping trains (:95-96), and the live-test staffing (:111-112, matches CLAUDE.md:43-45). :73-75 tells the reader how to make the turnouts real without the IR foul check, lined confirmation or point-position sensor (finding 7).
- Bugs: none.
- Dead code: none.
- Doc drift: the file table (:14-20) omits automation.toml, block_lights.toml and occupancy.toml (finding 21). :9-10 describes the pre-fault CSB1 sketch as current (finding 20). :30-31 gives about 2 in from track centre to table edge; the SVG does not draw that (finding 12).
- Tests: test_oval_layout.py checks the block aliases and routes the README tables list. Nothing checks README text, gap count or dimensions.

### kitt/layouts/oval-4x8/automation.toml (34 lines)

- Purpose: semi-auto speed zones per EX-RAIL route ('free' lets a person change speed, 'locked' keeps the run's speed). Defines route 101 with all six oval blocks free.
- Connects: read by throttle_modes.py:138-166 (load_zones) through throttle_gui.py:80,1015; indexed by link_xref.py:53.
- Safety: unlisted blocks default to LOCKED (throttle_modes.py:178-179), which fails closed. throttle_modes clamps speed only at 126 (throttle_modes.py:51,184-185); the step-24 cap (D-256, M-01) has to come from elsewhere and belongs to the batch 2 throttle review.
- Bugs: none.
- Dead code: commented beer-delivery example (:21-34), documentation only.
- Doc drift: :9-19 ties route 101 'as in the flashed sketch' to the oval's six blocks, while the flashed ROUTE(101) reserves BLOCK_MAIN_LOOP and the oval candidate has no route 101 (finding 19).
- Tests: loaded by test_throttle.py:168,241 and test_throttle_raw.py:143; indexed in test_link_xref.py:76. Nothing checks block names against map.toml or route 101 against the layout's sketch.

### kitt/layouts/oval-4x8/block_lights.toml (39 lines)

- Purpose: maps the six blocks to occupancy light fixtures (lights 2 and 3 per block on kitt_mega's PCA9685 0x46), in READY-line order.
- Connects: read by block_lights.py:65,182; result sent by mega_feed to kitt_mega. Opens no port.
- Safety: status lights only. Light 1 is wired to the BD20 lamp driver and not driven by KITT (:4).
- Bugs, dead code, doc drift: none found; 0x46 matches kitt_mega.ino:5,96.
- Tests: test_block_lights.py:23 loads the folder.

### kitt/layouts/oval-4x8/block_signals.toml (176 lines)

- Purpose: draft layout for a block signal controller: track connections, PCA9685 drivers, per-block occupancy source, turnouts, 12 signal heads, power lamp.
- Connects: on main only `connections`, the [[blocks]] ids and the Mega channel names are read (link_layout.py:327-355), used by link_signals, right_of_way, link_locos, link_occupancy and link_xref. The controller it names exists only on origin/wip/block-signals (bb114f1).
- Safety: connections drive right-of-way planning and the occupancy engine's CW/CCW ends. :52-64 puts both PCA9685s on Pi bus 1 and :69 has the controller open /dev/ttyACM0 (finding 9). :69 also makes west_curve a live Mega channel with no commissioned flag, which KITT LINK reads as FREE on the unwired pull-up's CLEAR (finding 6).
- Bugs: none on main beyond finding 6.
- Dead code: [[drivers]], [[turnouts]], [[heads]], [power] and the occupancy `port` key (finding 23).
- Doc drift: :4-6 names a controller not on main; :23 names firmware/arduino/bd20_occupancy, which kitt_mega replaced; :22-25 says B1 reads its BD20 while occupancy.toml records it unwired (finding 13).
- Tests: connections are read by test_link_signals, test_right_of_way, test_link_layout and test_link_xref. test_link_system.py:82-83 asserts 'on pin 24' appears in this file, so a fix needs a test change. Nothing tests the driver, head or power tables.

### kitt/layouts/oval-4x8/diagram.toml (138 lines)

- Purpose: text drawing of the oval for the KITT Link Monitor, mask, turnout ids, RFID placement, programming-track settings, turnouts_reported flag.
- Connects: read by link_layout.py:358-374, link_monitor.py, link_plan.py, prog_reader.py:223-231, link_xref.py. Names track-plan.svg (:17).
- Safety: turnouts_reported = false (:23) shows every turnout as closed (assumed); link_occupancy.py:259 and link_locos.py:777-778 turn an assumed position into unknown, so the assumption is display-only.
- Bugs, dead code: none. Art and mask align in both views.
- Doc drift: :7-8 names map.toml occupancy_sensor as the colour source; map.toml sets none and B1 comes from the Mega channel (finding 21). :20-22 'The sketch flashed now' predates D-206 (finding 20).
- Tests: loaded by test_link_layout, test_link_plan and others. Turnout ids :77-84 are not compared with the sketch's aliases (finding 27).

### kitt/layouts/oval-4x8/map.toml (38 lines)

- Purpose: dispatch map for the oval: dry-run site settings, six blocks with EX-RAIL ids, no sensors, no targets.
- Connects: dispatch_map.load_map through link_layout.py:362 and the dispatch_map CLI. csb1_port (:11) is not opened by anything reading this file.
- Safety: live_signoff = '' (:18), no occupancy_sensor (P6 refuses live moves), no targets.
- Bugs, doc drift: none. The CLI cross-check against the candidate sketch prints 'dispatch map OK: 0 targets'.
- Dead code: [site] values are unused while there are no targets.
- Tests: test_oval_layout.py:27-33.

### kitt/layouts/oval-4x8/myAutomation.ino (59 lines)

- Purpose: candidate (not flashed) EX-RAIL sketch: six block aliases, four VIRTUAL_TURNOUTs (:28-35), alignment routes 11 to 14 (:41-59).
- Connects: parsed by dispatch_map.load_sketch_manifest (test_oval_layout.py:28); indexed by link_xref.
- Safety: moves nothing as written (VIRTUAL_TURNOUT only, no AUTOSTART, no loco or power macros). Routes 11 to 14 are bare CLOSE/THROW with no foul check, harmless only while the turnouts are virtual. :7-9 repeats the README recipe (finding 7).
- Bugs, dead code: none.
- Doc drift: :2 describes kitt/ex-csb1/myAutomation.ino as the flashed sketch, which predates D-206 (finding 20).
- Tests: test_oval_layout.py:35-61. Deny-list gaps (finding 25) and turnout id agreement (finding 27).

### kitt/layouts/oval-4x8/occupancy.toml (148 lines)

- Purpose: occupancy engine configuration: CW reference, timing, the B1 detector (uncommissioned), placeholder RFID readers, direction pair, foul and siding IR, parking, bypass speed limit.
- Connects: occupancy.py:82,309, link_occupancy.py, link_xref.py:488, link_sensors.py, cirkitt_inventory.py. 'mega:B1' arrives as 'OCC B1 ...' through mega_feed.
- Safety: central to D-001. Uncommissioned B1's CLEAR is never trusted, its OCCUPIED is (:42-53); stale_s 5.0, clear_holdoff_s 1.0, coast_s 10.0; a direction-pair mismatch halts everything (:74-75); every throw needs its foul IR (:93). Only the occupancy engine honours commissioned = false; KITT LINK's own layout state does not (finding 6). Bypass speed_limit 40 (:147) is a placeholder upper bound (oval-layout-10 refuted).
- Bugs: none in the file.
- Dead code: placeholder readers, pair, IR sensors and parking are inert until filled.
- Doc drift: none; the CW end table (:20-23) matches block_signals.toml:37-50.
- Tests: test_occupancy.py:20 (turnout names checked against diagram.toml at :89), test_cirkitt_inventory.py:75, test_link_xref.py:159.

### kitt/layouts/oval-4x8/track-plan.svg (72 lines)

- Purpose: to-scale (6 px = 1 in) plan of the oval with data attributes for blocks, turnout legs, gaps, 12 signal lamps, loco anchors and the programming track.
- Connects: named by diagram.toml:17; read by link_plan.py and link_monitor_gui.py:1399.
- Safety: display only.
- Bugs: drawing error, oval drawn 1.67 in north of the table centre (finding 12).
- Dead code, doc drift: none beyond finding 12.
- Tests: test_oval_layout.py:63-65 only parses the XML; test_link_plan.py:377-392 checks the crop.

### kitt/routes/routes.toml (62 lines)

- Purpose: names, details text and pins for the flashed sketch's routes 101, 1, 2, 3 and automations 10, 20, 30 in KITT LINK.
- Connects: link_routes.py:29, link_xref.py:38,316, link_schedule.py:266, link_monitor_gui.py:416,2962, link_debug.py:169. Pi only.
- Safety: text only, but it is what an operator reads before starting a route.
- Bugs, dead code: none.
- Doc drift: :24 still lists the end-of-lap horn (finding 16).
- Tests: test_link_debug.py:79-114 checks every sketch route has a name. 'about' text is not checked.

### services/dispatch/map.example.toml (72 lines)

- Purpose: dispatch map for the flashed sketch (main_loop, staging_siding, delivery_spur; sensors 40 to 42; targets lap_test, loop_run, staging_run, delivery_run).
- Connects: default --map of lap_scheduler.py:69,757,785; its csb1_port and csb1_baud become the port and baud of the supervised live lap (lap_scheduler.py:648-649) and the supervised drive (supervised_drive.py:1126-1128) unless overridden.
- Safety: live_signoff = '' (:16); lap_test enabled but refused live by P6 until main_loop has a sensor; automation targets disabled and refused by P4 (:17,54,63,72).
- Bugs: none.
- Dead code: targets loop_run, staging_run, delivery_run (disabled, also refused by P4).
- Doc drift: 'template only' (:1-2) while it is the live default (finding 14); 'the Pi never sends loco commands' (:45, finding 15); stale line citations (:50-71, finding 17).
- Tests: loaded by test_dispatch.py:24, test_lap_scheduler.py:26, test_supervised_drive.py:32, test_supervised_lap.py:28. Citations, port and baud values are not tested.

### tests/unit/test_oval_layout.py (69 lines)

- Purpose: static checks of the oval: map against the candidate sketch, block aliases, route shape, a macro deny-list with exactly four VIRTUAL_TURNOUTs, SVG parses. 5 tests pass.
- Connects: imports dispatch_map; reads the candidate sketch, map.toml and track-plan.svg. No hardware.
- Safety: test_candidate_sketch_moves_nothing (:55-61) bans TURNOUT, SERVO_TURNOUT and PIN_TURNOUT, so following README:73-75 fails CI.
- Bugs, dead code, doc drift: none.
- Tests: deny-list gaps (finding 25); turnout ids and SVG geometry not checked (finding 27).

### kitt/ex-csb1/myAutomation.ino (192 lines)

- Purpose: the EX-RAIL sketch flashed on the (pre-fault) EX-CSB1. Logical blocks 1 to 3 (:12-14), VPIN aliases 40 to 42 (:18-20), DCC accessory turnouts 1 and 2 at addresses 100 and 101 (:26-27), routes 1 to 3 (:32-48), lap ROUTE(101) and SEQUENCE(201) (:104-149), interlock AUTOMATIONs 10, 20, 30 (:155-185), empty AUTOSTART (:190-192).
- Connects: parsed by dispatch_map.py:27,175, lap_scheduler.py:313-323 (LAP_TIME_MS, LAP_SPEED), link_routes.py:187-207, link_schedule.py, link_xref.py. Started over the CSB1 serial port with </ START 101>, or </ RESERVE 1> then </ START <loco> 201> for locos other than 6313 (supervised_lap.py:142).
- Safety: SEQUENCE(201) runs FWD(LAP_SPEED) for LAP_TIME_MS then STOP. LAP_SPEED 25 is step 24, matching M-01 for 6313 (pinned at test_lap_scheduler.py:225); FWD only. Motion is guarded only by IFRESERVE on logical block 1 (:105), with no sensor input; the lap is timed. Every CLOSE and THROW is unchecked (finding 1). The turnouts belong to the scaffold, not the oval (finding 3). Routes 1 to 3 reserve nothing (finding 4). AUTOSTART does not enforce power off (finding 10).
- Bugs: AUTOMATIONs 10, 20, 30 wait on unconfigured VPINs and leave BLOCK_MAIN_LOOP reserved (finding 11).
- Dead code: empty AUTOSTART (:190-192); AUTOMATIONs 10, 20, 30 unusable as written and disabled by the dispatcher and KITT LINK.
- Doc drift: :62 'never sequence 201 directly' contradicts the supervised lap (finding 18). :4 ties the IDs to the scaffold, not the oval (finding 3). :188 says power stays off (finding 10). The comment at :52-53 is accurate.
- Tests: test_lap_scheduler.py SketchTests (224-304) and test_dispatch.py:148-237. Gaps in finding 26.

### kitt/ex-csb1/myConfig.h (33 lines)

- Purpose: CommandStation-EX build configuration: MOTOR_SHIELD_TYPE EXCSB1, STARTUP_DELAY 3000, EXRAIL_STACK 900, WiFi and Ethernet off.
- Connects: copied as config.h into the CommandStation-EX build (docs/lap-test.md:284-285). No Python code or test reads it.
- Safety: ENABLE_WIFI false (:20) keeps phone throttles off the CSB1, which myAutomation.ino:54-55 relies on. MAX_CURRENT not set (:27), so the firmware default applies. :11-13 heads STARTUP_DELAY with a power-off claim it does not implement (finding 10).
- Bugs: none.
- Dead code: EXRAIL_STACK (:17) has no effect on 5.6.6, as :16 itself says; commented options at :24, :27, :30 are deliberate (exrail-locos-10 refuted).
- Doc drift: :11-12 (finding 10).
- Tests: none (finding 26).

### kitt/ex-csb1/ROW_Yield_Test_Plan.md (188 lines)

- Purpose: manual test plan (v1.0) for right-of-way yield said to be enforced by EXRAIL on the CSB1.
- Connects: referenced by docs/dispatch-design.md:176 and the Cirkitt audit (F055, already marked obsolete). Read by no code.
- Safety: expects turnouts to align automatically in front of a running train with no foul check, e-stop or staffing in the preconditions (finding 8). :180 presents the plan as a gate before Pi automation.
- Bugs: none.
- Dead code: the whole document describes logic absent from the sketch.
- Doc drift: finding 22.
- Tests: none; manual plan.

### kitt/locos/roster.toml (114 lines)

- Purpose: the four roster locos (6313, 3176, 645, 688) with type, name, model, road, picture, colour, mute function (6313 only) and history.
- Connects: link_locos.py:48 (KITT LINK roster and right-of-way priorities), link_roster.py, and supervised_lap.roster_locos and plan_for (supervised_lap.py:304-321) as the set of locos the supervised lap may drive. supervised_lap.py:104 keeps its own copy of the four addresses (SPEED_ZERO_LOCOS).
- Safety: plan_for admits any loco in this file, including 3176 and 688 (finding 5). mute = 8 for 6313 is the only mute KITT LINK sends.
- Bugs, dead code: none.
- Doc drift: none confirmed. The 'now Canadian National' owner field is intentional (exrail-locos-13 refuted).
- Tests: test_link_locos.py:126-160, test_link_roster.py:47-62,80-96, test_supervised_lap.py:895-900. Nothing checks the drivable set against M-01.

### kitt/locos/writeups.toml (144 lines)

- Purpose: eight draft prototype write-ups shown from roster fields, each with a check list for the owner.
- Connects: link_roster.py (load_writeups, writeups_for, linked_fields).
- Safety, bugs, dead code, doc drift: none.
- Tests: test_link_roster.py WriteupTests (64-110).

### kitt/locos/*.svg (4 files, 311 lines)

- Purpose: side-view drawings for KITT LINK's roster (viewBox 0 0 240 64). Labels: 688, 645, 3176, EMDX 6313; the 6313 header marks the livery NOT CONFIRMED.
- Connects: picture fields in roster.toml (:38, 62, 82, 102); loaded by link_locos.
- Safety, bugs, dead code, doc drift: none.
- Tests: test_link_locos.py:154-160 and test_link_roster.py:47-57 parse all four; only the 6313 labels are checked.

### kitt/pi_temp_bar.toml (35 lines)

- Purpose: Pi temperature LED bar thresholds: blink at 85 C, 1 C hysteresis, colour bands (owner decisions 2026-12-11).
- Connects: pi_temp_bar.py:43,158,242,399. Not used by mega_feed on main; main's kitt_mega is version 1 with no bar (kitt_mega.ino:48).
- Safety: none (indicator LEDs).
- Bugs: none.
- Dead code: not wired to any running service on main; the bar is in an open PR (docs/pi-temp-bar.md:120-121).
- Doc drift: finding 24.
- Tests: test_pi_temp_bar.py:29-36 pins the file's values.

## Findings for later PRs

Safety

1. Safety, `kitt/ex-csb1/myAutomation.ino:34-35, 40-41, 46-47, 106-108, 158-159, 169-170, 180-181` (exrail-locos-1). Every turnout command in the flashed sketch is sent with no IR foul check and no lined confirmation, and ROUTE(101) sends 6313 out immediately after CLOSE(1)/CLOSE(2) (:106-108). This conflicts with CLAUDE.md:30-35 and D-249; docs/lap-test.md:291-294 records that nothing confirms the points moved. D-249 schedules the sketch change; nothing runs before D-215.
2. Safety, `services/pi_services/supervised_lap.py:378-388, 486-488` (exrail-locos-m1). The supervised lap's turnout check does not match the test oval. For 6313 there is no turnout question, on the assumption that ROUTE(101)'s CLOSE(1)/CLOSE(2) lines the main loop, but addresses 100 and 101 do not drive the oval's T1 to T4. For other locos the by-eye item asks only about 'Turnouts 1 and 2', while a lap passes all four, including T3 and T4 whose wrong positions short B5 or B6 (M-15, open). No step confirms T3 and T4, and for 6313 none of the four is checked.
3. Safety, `kitt/ex-csb1/myAutomation.ino:4, 26-27, 104-108` (exrail-locos-2). The sketch's turnouts belong to the scaffold (main loop, staging siding, delivery spur), not to the test oval (docs/commissioning.md:27). ROUTE(101) never sets or checks T1 to T4, which have no servos (docs/link-monitor.md:820), so the lap's path through them is not controlled by the CSB1. M-02 also puts hut accessory addresses from 200, not 100/101.
4. Safety, `kitt/ex-csb1/myAutomation.ino:32-48` (exrail-locos-3). ROUTEs 1 to 3 throw or close turnouts without reserving any block, so EX-RAIL does not interlock them against a running lap; </ START 2> during a lap throws turnout 1 under sequence 201. The only guards are Pi-side (dispatch_map.py:25 P7, link_routes.py:197-199), against CLAUDE.md:14-15. Fits the D-249 sketch PR.
5. Safety, `kitt/locos/roster.toml:1, 56-74, 96-114` with `services/pi_services/supervised_lap.py:316-321` (exrail-locos-6, corrected). roster.toml is the supervised lap's list of drivable locos and admits 3176 and 688. docs/lap-test.md:141-142 records this as added on 2026-12-11 at the owner's request, with no owner-written proof; M-01 (in force) allows only 6313 and 645 and forbids more locos without a new approval, and D-256 left 3176 and 688 unsettled. Until the owner settles it, the supervised lap's loco set conflicts with M-01.
6. Safety, `kitt/layouts/oval-4x8/block_signals.toml:69` with `services/pi_services/link_layout.py:549-553`, `link_locos.py:710-712`, `throttle_gui.py:318-322, 476-478, 601-615` (oval-layout-m1). B1 is uncommissioned and its CLEAR must never be trusted (occupancy.toml:42-46,51), but only the occupancy engine honours that. KITT LINK's layout state turns the unwired pin-24 pull-up's 'OCC B1 CLEAR' into FREE (link_layout.py:461-466, 549-553), link_locos maps FREE to CLEAR, and with no engine report the Throttle window treats west_curve as known clear for a hand-driven move and for the right-of-way plan, skipping the 'occupancy UNKNOWN: by hand, with a warning' path. No commissioned check exists in link_layout.py, link_occupancy.py or right_of_way.py. Conflicts with CLAUDE.md:28-29.
7. Safety, `kitt/layouts/oval-4x8/README.md:73-75` and `kitt/layouts/oval-4x8/myAutomation.ino:7-9` (oval-layout-4, corrected). Documentation with safety relevance: the steps for making the oval's turnouts real on the CSB1 omit the IR foul check (CLAUDE.md:30-35), D-249's positive lined confirmation and D-204's point-position sensor, and assume CSB1-driven turnouts while D-204 leaves the controller type open. test_oval_layout.py:57-60 makes a direct edit fail CI. Same text as audit F123, not fixed.
8. Safety, `kitt/ex-csb1/ROW_Yield_Test_Plan.md:55-62, 104-107, 166-174` (exrail-locos-9). The plan expects turnouts to align automatically in front of a running freight train; its preconditions have no IR foul check, no e-stop and no two-person staffing (CLAUDE.md:30-35, 43-45; D-249; D-222). :180 presents it as a gate before Pi automation. Fix with finding 22.
9. Safety, `kitt/layouts/oval-4x8/block_signals.toml:4-6, 52-64, 69` (oval-layout-1, corrected). Latent configuration conflict, no code on main: the file is the stated configuration for the unmerged Pi-side controller (bb114f1), which would drive the signal PCA9685s on the Pi's header I2C (/dev/i2c-1) and open the Mega's /dev/ttyACM0 itself. This contradicts D-267, D-007, Q-037, D-262's inventory (Mega D20/D21) and the one-owner port rule (CLAUDE.md:53,57-59).
10. Safety (low, hardening), `kitt/ex-csb1/myAutomation.ino:187-192` and `kitt/ex-csb1/myConfig.h:11-13` (exrail-locos-5, corrected). Track power off after a restart is not enforced by the sketch: POWEROFF is commented out (:191) while :188 and myConfig.h:11-13 describe it as enforced. Off-at-boot rests on the CommandStation-EX 5.6.6 default (docs/lap-test.md:233-238); the replacement CSB1's firmware version (H3) and the boot bench check (docs/lap-test.md:250-256) are not recorded. docs/lap-test.md:258-260 recommends uncommenting POWEROFF (M-09).

Bugs

11. Bug, `kitt/ex-csb1/myAutomation.ino:10-11, 18-20, 155-185` (exrail-locos-4, corrected). AUTOMATIONs 10, 20 and 30 RESERVE blocks then wait in AFTER() on VPINs 40 to 42, which nothing configures. A started one keeps BLOCK_MAIN_LOOP reserved indefinitely and every later ROUTE(101) is dropped by IFRESERVE without retry (:57-61). The CSB1 lists them as startable (docs/lap-test.md:271, 277). The supervised lap's clear step (docs/lap-test.md:162-163) covers supervised runs only; scheduled laps are still affected. Fails in the safe direction.
12. Bug (drawing error), `kitt/layouts/oval-4x8/track-plan.svg:8, 10-11, 20, 23, 32-33, 41` (oval-layout-9, corrected). The 'to-scale' oval is drawn 10 px (1.67 in) north of the table centre line: north main 0.33 in from the edge, south main 3.67 in, north lamps off the table. Centred, both straights would be 2 in from the edge as README:30-31 states.

Drift

13. Drift, `kitt/layouts/oval-4x8/block_signals.toml:4-6, 22-25` (oval-layout-2). Documents a controller (services/pi_services/block_signals) and firmware (firmware/arduino/bd20_occupancy) that do not exist on main, and says B1 reads its BD20 while occupancy.toml:42-46 records it unwired. test_link_system.py:82-83 asserts 'on pin 24' in this file, so the fix needs a test change.
14. Drift, `services/dispatch/map.example.toml:1-2, 9-10` (oval-layout-5). Says 'template only', but it is the default map for the live supervised lap and supervised drive, which take the CSB1 port and an unverified baud (:10) from it (lap_scheduler.py:69,648-649; supervised_drive.py:1126-1128). :9 depends on a commented-out udev rule (99-kitt-devices.rules:11).
15. Drift, `services/dispatch/map.example.toml:45` (oval-layout-6). 'the Pi never sends loco commands' is false: supervised_drive.py:167-169 and supervised_lap.py:105 build <t LOCO STEP 1> strings.
16. Drift, `kitt/routes/routes.toml:24` (oval-layout-8). Route 101's details text says the lap ends with three horn blasts; the owner removed the end horn (kitt/ex-csb1/myAutomation.ino:143). Audit F126, not fixed.
17. Drift, `services/dispatch/map.example.toml:50, 53, 59, 62, 68, 71` (oval-layout-7). Line citations into kitt/ex-csb1/myAutomation.ino are stale; the automations are now at 155-163, 165-174, 176-185 with AFTER at 161, 171, 182. Audit F128, not fixed.
18. Drift, `kitt/ex-csb1/myAutomation.ino:62` (exrail-locos-7, corrected). 'Start only route 101, never sequence 201 directly' contradicts the supervised lap, which starts </ START <loco> 201> after </ RESERVE 1> for every roster loco except 6313 (supervised_lap.py:142; docs/lap-test.md:155-160).
19. Drift, `kitt/layouts/oval-4x8/automation.toml:9-19` (oval-layout-11). Ties route 101 'as in the flashed sketch' to the oval's six blocks; the flashed ROUTE(101) reserves only BLOCK_MAIN_LOOP and the oval candidate has no route 101. The step-24 cap question goes to the batch 2 throttle review.
20. Drift, `kitt/layouts/oval-4x8/README.md:9-10` (also `myAutomation.ino:2`, `diagram.toml:20-22`) (oval-layout-12, corrected). States kitt/ex-csb1/myAutomation.ino is the sketch on the CSB1 now; that CSB1 is damaged (D-206) and the replacement's firmware is unchecked (D-249, H3).
21. Drift, `kitt/layouts/oval-4x8/README.md:14-20` and `diagram.toml:7-8` (oval-layout-13). The file table leaves out automation.toml, block_lights.toml and occupancy.toml; diagram.toml names map.toml occupancy_sensor as the colour source, but map.toml sets none and B1 comes from the Mega channel in block_signals.toml:69.
22. Drift, `kitt/ex-csb1/ROW_Yield_Test_Plan.md:5-7, 22, 30-33, 39-51, 104-112` (exrail-locos-8, corrected). Describes EXRAIL yield logic, sidings and a consist that do not exist; contradicts itself on manual versus automatic operation; plan :50 'M420-A' against roster.toml:80 'MLW M420W'. Already marked obsolete (audit F055). Retire or rewrite through a docs PR, together with finding 8.
23. Drift, `kitt/pi_temp_bar.toml:3-6` (exrail-locos-12). Places the bar LEDs on Mega pins reported by kitt_mega 2; main's firmware is kitt_mega 1 with no bar (kitt_mega.ino:48) and the hut-0 map puts them on PCA9685 0x43 channels 0 to 11 (docs/pi-temp-bar.md:78-88, D-262). pi_temp_bar.py:46 has the same drift.

Dead code

24. Dead code, `kitt/layouts/oval-4x8/block_signals.toml:52-64, 69, 96-176` (oval-layout-3, corrected). The [[drivers]], [[turnouts]], [[heads]] and [power] tables and the occupancy `port` key are read by no code on main; their only consumer is bb114f1. The [[blocks]] ids and Mega channel names are read. Overlaps findings 9 and 13.

Test gaps

25. Test gap, `tests/unit/test_oval_layout.py:55-61` (oval-layout-14). The 'moves nothing' guard is a deny-list and misses SET, RESET, SERVO, ACTIVATE, XFWD, JOIN and similar commands. An allow-list (ALIAS, VIRTUAL_TURNOUT, ROUTE, CLOSE, THROW, DONE) closes it.
26. Test gap, `tests/unit/test_lap_scheduler.py:245-267` (exrail-locos-11, corrected). test_sequence_order does not check SEQUENCE 201 for the absence of REV(, SPEED( or POWERON (M-01, M-09); no test reads AUTOSTART; routes 1 to 3 are not checked for block reservation; no test reads myConfig.h (ENABLE_WIFI false). LAP_SPEED step 24 (the M-01 cap for 6313) is pinned at :225.
27. Test gap, `tests/unit/test_oval_layout.py:40-53, 63-65` (oval-layout-15, corrected). No test compares the candidate sketch's numeric turnout ids (myAutomation.ino:28-31) with diagram.toml:77-84, which decide how <H id> replies are shown once turnouts_reported is true. The SVG tests (test_oval_layout.py:63-65, test_link_plan.py:377-392) do not check where the oval sits. routes.toml 'about' text and map.example.toml's line citations are not tested. occupancy.toml turnout names are already checked (test_occupancy.py:89).

## Unsure

None. Every finding received a verdict.

## Refuted

- oval-layout-10: bypass speed_limit 40 (occupancy.toml:147) is a placeholder upper bound that grants no speed, and approved caps apply on top; M-01 caps 645 at 60, so the 'above the caps' premise is partly wrong.
- exrail-locos-10: EXRAIL_STACK's lack of effect is already stated at myConfig.h:16, the commented options are deliberate, and the empty AUTOSTART is finding 10.
- exrail-locos-13: 'BCOL (now Canadian National)' names the railway and its successor; writeups.toml:137-144 explains it and flags the unit-level question.
- exrail-locos-14: 6313's untested state after the fault is already covered by D-215's H6 condition (D-206).

## Questions for the owner

- SAFETY. Until turnout feedback exists (D-249), how should a lap on the test oval treat turnouts? The oval's T1 to T4 are hand-set today, with no servos and no IR sensors, and the supervised lap's by-eye item names turnouts 1 and 2 of the scaffold, not T1 to T4. Options: (a) remove CLOSE(1)/CLOSE(2) for addresses 100 and 101 from ROUTE(101) at the next reflash, set T1 to T4 by hand for laps and check all four by eye in the lap checklist; (b) keep laps blocked until lined confirmation is built, as D-249 reads literally; (c) something else. (Findings 1, 2, 3.)
- SAFETY. Should the supervised lap be allowed to drive 3176 and 688 now, or should the drivable set be limited to 6313 and 645 under M-01 until each of the others passes a first test? roster.toml admits all four (supervised_lap.py:316-321), and docs/lap-test.md:141 records a 2026-12-11 owner request that has no owner-written record and conflicts with M-01. (Finding 5.)
