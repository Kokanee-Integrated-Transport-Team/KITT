# Phase 2 review: Docs

Reviewed at main `ae197b9` on 2026-12-20, Ron's Phase 2 batch 1 workflow; every finding was checked by an adversarial checker. Read-only: no file on main was changed.

## Scope

Two review units, 18 files.

- docs-general (11 files): `README.md`, `CONTRIBUTING.md`, `CLAUDE.md`, `docs/README.md`, `docs/ARCHITECTURE.md`, `docs/SAFETY.md`, `docs/TEST_PLAN.md`, `docs/commissioning.md`, `docs/routes.md`, `.github/README.md`, `.github/ISSUE_TEMPLATE.md`. Each claim was checked against the code it describes and against `decisions.md`.
- docs-hardware (7 files): `docs/hardware-reference.md`, `docs/equipment-tags.md`, `docs/inventory.md`, `docs/sensor-pins.md`, `docs/full-size-layout.md`, `docs/fridge-research.md`, `docs/pi-temp-bar.md`. Each claim was checked against `hardware/`, `kitt/`, the code it describes and `decisions.md`.

Not covered here: the other files in `docs/` (for example `permission-modes.md`, `lap-test.md`, `throttle-design.md`, `dispatch-design.md`, `link-monitor.md`, `block-lights.md`, `cirkitt-designer.md`, `docs/cirkitt/`). They were read only where a finding cites them; they belong to other areas or a later batch. No file was skipped for access reasons.

## Per file

**README.md** (205 lines)
- Purpose: top-level overview: architecture layers, repository layout, the EX-CSB1 EX-RAIL skeleton, compile and flash steps, safety model, KITT LINK Monitor pointer.
- Connects: describes `kitt/ex-csb1/myAutomation.ino` and `myConfig.h` (README.md:85-88, 124-126), `deploy/`, `services/`, `firmware/`, `docs/link-monitor.md`. No code reads it.
- Safety: CSB1 sole authority (README.md:29-31, 130-133); boot defaults with track power off (README.md:94); CSB1 flash procedure (README.md:119-126); safety model bullets (README.md:166-172).
- Bugs: none.
- Dead code: none.
- Doc drift: MQTT over LAN for microcontroller links (README.md:47-66) against the USB-serial design and D-267; scaffold list omits ROUTE(101) and SEQUENCE(201); flash steps omit the owner yes, firmware backup and D-215 gate; repository structure (README.md:74-81) omits `kitt/`. See findings 14, 15, 17.
- Tests: none read it. The sketch IDs it lists match `kitt/ex-csb1/myAutomation.ino:12-27, 32-48, 155-185` by inspection.

**CONTRIBUTING.md** (32 lines)
- Purpose: contributor guide: branches, reviews, style, live-test staffing, test command.
- Connects: cited by `docs/commissioning.md:28-30`; test command matches `.github/workflows/ci.yml`.
- Safety: live-test staffing (CONTRIBUTING.md:17-18), matching CLAUDE.md:43-45 (D-001).
- Bugs: none. Dead code: none.
- Doc drift: the review rule (CONTRIBUTING.md:9) omits the actual merge gate; no power ban in the safety rules. Branch names at :8 are still valid (CLAUDE.md:108-109). See finding 16.
- Tests: none.

**CLAUDE.md** (139 lines)
- Purpose: standing rules for every Claude session: safety, serial port ownership, code rules, private data, coordination with Ron, versions, the post-fault power ban.
- Connects: points to README.md, `docs/SAFETY.md`, `docs/permission-modes.md`, `decisions.md`, FAMILY.md. Describes `/dev/ttyUSB0` and `/dev/ttyACM0` owners, flock and TIOCEXCL locks (`dccex_serial.py`), the kitt_admin PAM check (`kitt_admin.py:14-16, 59-60`), `services/data/` ignored in `.gitignore:56-67`.
- Safety: the whole safety section (CLAUDE.md:12-46), port ownership (:48-60, D-002), hardware-action yes and flash backup (:98-101), power ban (:102-104).
- Bugs: none. Dead code: none.
- Doc drift: power-ban release condition differs from D-215; D-267 is not stated; CSB1 owners said to take TIOCEXCL, which the lap paths do not; "real hardware is attached to this Pi" against the Pi recorded as lost. See findings 4, 12, 14, 31.
- Tests: none. Checked by reading: debug only from admin mode matches `throttle_modes.py:68-77`; PAM sudo matches `kitt_admin.py:14-16, 59-60`; refusal of known-occupied blocks matches `throttle_gui.py:599-602`; X13 and X14 are not built.

**docs/README.md** (43 lines)
- Purpose: index of `docs/` and which docs are authoritative.
- Connects: names ARCHITECTURE, MQTT_TOPICS, SAFETY, TEST_PLAN as authoritative (docs/README.md:23-26).
- Safety: makes `SAFETY.md` the safety authority (docs/README.md:25).
- Bugs: none. Dead code: none.
- Doc drift: the authority it names has a weaker rule set than CLAUDE.md; core references omit `permission-modes.md`, `commissioning.md`, `routes.md`, `lap-test.md`, `safe-start-design.md`. See finding 6.
- Tests: none.

**docs/ARCHITECTURE.md** (35 lines)
- Purpose: short system overview, order data flow, deployment notes.
- Connects: Pi services, webapp API, MQTT topic `kitt/order/new` (`services/utils/mqtt_topics.py:28`).
- Safety: dispatcher dry run by default, train commands not built (docs/ARCHITECTURE.md:22-23), matching `train_orchestrator.py:91-96`.
- Bugs: none. Dead code: none.
- Doc drift: the web API does not publish `kitt/order/new`; no service has an MQTT client; the "gate" microcontroller has no firmware folder. See finding 20.
- Tests: none for the doc. `tests/integration/sim_train_run.py` is not run by CI.

**docs/SAFETY.md** (30 lines)
- Purpose: generic safety expectations: hardware checklist, live-test procedure, software expectations.
- Connects: linked from CLAUDE.md:6; declared authoritative by docs/README.md:25.
- Safety: e-stop before full-layout live runs (:11), independent isolation of track and lift power (:12), staffing (:16-18), ambiguous state = STOP and alert (:24).
- Bugs: none. Dead code: none.
- Doc drift: omits every D-001 rule except ambiguous state, the power ban, the bench-power allowance and the Pi USB-only rule. See finding 6.
- Tests: none.

**docs/TEST_PLAN.md** (31 lines)
- Purpose: test phases and acceptance criteria.
- Connects: `tests/unit/test_mqtt_topics.py`, `tests/integration/sim_train_run.py`.
- Safety: HIL e-stop verification (:20); acceptance "stop all motion within defined response time" (:25), with no response time defined.
- Bugs: none. Dead code: none.
- Doc drift: integration tests described (:14-16) do not run in CI and do not cover the web API; HIL step has no reference to the power ban. See finding 29.
- Tests: CI pattern `-p "test_*.py"` discovers 0 integration test ids.

**docs/commissioning.md** (106 lines)
- Purpose: procedure and sign-off table for commissioning occupancy sensors on the oval and full layout.
- Connects: edits `kitt/layouts/oval-4x8/occupancy.toml`; runs `python3 -m services.pi_services.occupancy --layout` (`occupancy.py:1456-1461`); KITT LINK Monitor and Sensors tabs; kitt_mega 50 ms debounce (`kitt_mega.ino:25`); `clear_holdoff_s = 1.0` (`occupancy.toml:34`).
- Safety: uncommissioned detector rules (:15-18, matching `occupancy.toml:43-53`); IR foul unknown = fouled (:20-21); runs refused until commissioned (:7-11); staffing (:27-30); track power on (:47-48).
- Bugs: the detector step cannot pass with track power off (finding 3).
- Dead code: none.
- Doc drift: UNKNOWN blocks by hand (finding 2); no power ban or per-power-on yes (finding 5); sign-off row 1 (:92) predates D-213.
- Tests: `tests/unit/test_occupancy.py:650` (clear_holdoff_s) and :710-728 (checklist covers every sensor). The procedure itself is not tested.

**docs/routes.md** (75 lines)
- Purpose: route names, how each route can be started from KITT LINK, the planned rename and create window.
- Connects: `kitt/ex-csb1/myAutomation.ino`, `kitt/routes/routes.toml`, `services/pi_services/link_routes.py` (SKETCH and NAMES at :28-29, run_rule at :187-208), `docs/lap-test.md`, `docs/throttle-design.md`.
- Safety: start table (:42-47); route 101 exempted from the foul check (:49-50); planned Pi routes that set turnouts and may drive a loco (:62-66, :74).
- Bugs: none. Dead code: none.
- Doc drift: route 101 foul-check exemption with no decision; "with every gate" (:44); Test & routes tab called admin mode (:29); Throttle debug called a Pi-password unlock (:47, :57); Pi routes against D-228. See findings 1, 13, 18, 19.
- Tests: `tests/unit/test_link_debug.py:114` (every sketch route named), :97-101 (run_rule classes); `tests/unit/test_throttle.py:405`. No test of the route 101 exemption.

**.github/README.md** (13 lines)
- Purpose: describes CI and the issue template.
- Connects: `.github/workflows/ci.yml`, `.github/ISSUE_TEMPLATE.md`.
- Safety: none. Bugs: none. Dead code: none.
- Doc drift: accurate as far as it goes; does not mention the merge_group trigger (D-282) or that the pattern excludes `tests/integration`. Not raised as a finding.
- Tests: not applicable.

**.github/ISSUE_TEMPLATE.md** (18 lines)
- Purpose: issue template including safety impact (:11).
- Safety, bugs, dead code, doc drift: none. Tests: not applicable.

**docs/hardware-reference.md** (195 lines)
- Purpose: reference for every device and candidate part: part file, sources, firmness of each fact; derived wiring facts; the D-206 note on pre-fault survey evidence.
- Connects: `hardware/parts/*.toml` (loaded by `cirkitt_erc.py`), `hardware/wiring/inventory.toml`; checks in `tests/unit/test_hardware_parts.py` (:41, :129-130, :229-246, :259, :266-274).
- Safety: advice only. PCA9685 OE fail-dark analysis (:102-120); Mega VIN has no reverse protection (:163); Pi GPIO 3.3 V limits (:159-160) with no D-267 note; candidate supplies held on Q-011 and Q-012 (:136). The derived figures check out.
- Bugs: none. Dead code: none.
- Doc drift: Maestro "planned until #132 merges" (:50), see finding 23.
- Tests: part-file facts covered by `test_hardware_parts.py`; derived electrical figures not covered.

**docs/equipment-tags.md** (196 lines)
- Purpose: equipment tag standard, class prefixes (D-210, D-225), light tag pattern, CW/CCW on the oval, the planned registry.
- Connects: describes a registry in `inventory.toml` and a reader `services/pi_services/kitt_tags.py`; neither exists. CW/CCW and block names match `occupancy.toml:15-23` and `map.toml:21-38`.
- Safety: none (naming only).
- Bugs: none. Dead code: none.
- Doc drift: registry, reader and checks in the present tense (finding 21); CROR signals called unapproved (finding 24).
- Tests: no test checks tags.

**docs/inventory.md** (195 lines)
- Purpose: user guide for the device inventory, stages, pin checks, proposed hut pin map, one-Mega capacity question, planned KITT LINK view.
- Connects: `services/pi_services/kitt_inventory.py`, `hardware/wiring/inventory.toml`, `tests/unit/test_kitt_inventory.py`; `cirkitt_inventory.py` and `cirkitt_gui.py` (Devices & pins) consume it. Reads files only.
- Safety: advice only. Moving or powered outputs held OFF by external pulls at reset (:168-171); D0/D1 kept free (:135, M-05). The checker does not refuse pin rows on board "pi" (finding 30).
- Bugs: none. Dead code: the 12-channel Maestro servo capacity check (finding 26).
- Doc drift: findings 9 (OE D5 under U-03), 22, 25, 26, 27.
- Tests: `test_kitt_inventory.py` covers the checker; `test_cirkitt_inventory.py` covers the commissioned-versus-stage check and is not mentioned in the doc.

**docs/sensor-pins.md** (82 lines)
- Purpose: design-only page for an admin-mode sensor pin change.
- Connects: cites VIEWER_MODULES (`test_link_monitor.py:437`), `dccex_serial.py` ALLOWED_PATTERNS (:35-40, no `<E>`), the Throttle's refusal of `<E>` (`throttle_modes.py:222`), `services/data/admin_audit.jsonl` (`kitt_admin.py:58`), the kitt_mega pin map. All check out; nothing implements the feature.
- Safety: KITT LINK never writes to a board; reflash only stopped and powered off; no EEPROM `<E>`; changed sensor reads UNKNOWN until recommissioned. :70-71 UNKNOWN by hand with a warning (finding 2).
- Bugs: none. Dead code: none.
- Doc drift: proposes a separate `hardware/wiring/pins.toml` (:26), while `docs/inventory.md:87-88` says `inventory.toml` is that table, with different fields. Not raised as a finding.
- Tests: none (design only).

**docs/full-size-layout.md** (421 lines)
- Purpose: scaling plan from the 4x8 test table to the full layout (D-224).
- Connects: `kitt/layouts/oval-4x8/*`, `occupancy.toml`, block_signals, Cirkitt checks, mega_feed, `permission-modes.md`, `commissioning.md`. No code reads it.
- Safety: planning text. Restates D-001, D-215 (:263-271), D-228, D-213/D-214, the IR foul check, silence = UNKNOWN, staffing and the e-stop loop. The unplugged BD20 reading CLEAR on pin 24 (:116-117) is guarded by `commissioned = false` (`occupancy.toml:42-53`).
- Bugs: none. Dead code: none.
- Doc drift: refused-throw handling still an owner choice (finding 10); boards opened by `/dev/serial/by-id` (finding 11); 5-bit DIP against 6-bit (finding 32); hand driving before commissioning (:371-372) depends on the UNKNOWN rule in finding 2.
- Tests: none (plan).

**docs/fridge-research.md** (145 lines)
- Purpose: research notes for the fridge COLD-01. Not a decision.
- Connects: `firmware/fridge_controller/fridge_controller.ino` (MicroPython placeholder, never built), `inventory.toml` fridge items (D47, D48, D42/D43 check out), `beer_orders.py` Fridge (:100-151), `beer_signal.py` (:42-46), proposed topic `kitt/order/signal`.
- Safety: research only. Notes the need for a hot-side over-temperature cut-off and condensate handling; stock rule reports "no reading" when sources disagree.
- Bugs: none.
- Dead code: the cited fridge firmware is a placeholder (MicroPython in a `.ino`), not built or flashed. Belongs to the firmware area.
- Doc drift: separate supply per Arduino "pending" (finding 8).
- Tests: none for the doc; `test_beer_orders.py`, `test_beer_signal.py` cover the code.

**docs/pi-temp-bar.md** (124 lines)
- Purpose: design and owner decisions for the 10-LED Pi temperature bar on a PCA9685 at 0x43.
- Connects: `kitt/pi_temp_bar.toml` (thresholds match :17-29); `services/pi_services/pi_temp_bar.py` (letter tables and BarSource match :46-49, :276-334; opens no port). mega_feed does not import it; `kitt_mega.ino:48` is version 1.
- Safety: lights only. Fail-dark design (OE pull-up, sourcing wiring, `z` on bad input); known gap of a stale reading from a hung Mega (:94-96).
- Bugs: none.
- Dead code: `pi_temp_bar.py` has no service caller on main until PR 109.
- Doc drift: findings 7, 9, 28.
- Tests: `tests/unit/test_pi_temp_bar.py` covers the logic (Windows-only failures from `os.mkfifo` and path separators are platform issues). The mega_feed hook and firmware are not on main.

## Findings for later PRs

Confirmed findings only, with the checker's corrected claim where one was given. Finding 2 merges two units' findings on the same rule.

1. **Safety**, `docs/routes.md:44, 49-50` (docs-general-1). routes.md records a route 101 exemption from the turnout IR foul check ("runs without the foul check, since the lap test was approved before that requirement") with no decision behind it; CLAUDE.md:30-35 allows only X14. The sketch closes turnouts 1 and 2 and sends 6313 round the loop (`kitt/ex-csb1/myAutomation.ino:104-108`). ":44 with every gate" is also wrong: `docs/permission-modes.md:206-208` says the live lap ignores the occupancy HALT. `link_routes.py:195` repeats the exemption. Route 101 is the lap scheduler's target (`lap_scheduler.py:1-7`), held back only because live dispatch is refused. Owner question below.
2. **Safety**, `docs/commissioning.md:10-11`, `docs/sensor-pins.md:69-71`, `services/pi_services/throttle_gui.py:20-22, 603-614`, `throttle_modes.py:20-23, 484-486` (docs-general-2, docs-hardware-1). Docs and code allow driving by hand into an UNKNOWN block with a warning, in every Throttle mode, per a 2026-12-11 Mom-era owner change (`docs/throttle-design.md:103-105`) that is not in `decisions.md`. CLAUDE.md:22-29 ("unknown counts as occupied", X13 the only way into an occupied block) forbids it, while CLAUDE.md:27-28 restricts only automatic entry. `docs/permission-modes.md:226` records the conflict against `docs/SAFETY.md:24`. The Throttle is dry run today; every test-oval block is UNKNOWN. Owner question below.
3. **Bug**, `docs/commissioning.md:47-48, 54-56` (docs-general-3). Step 1 says leave track power off and place locos or resistor wheelsets by hand, but the BD20 is a current transformer on a rail feeder (`hardware/parts/nce-bd20.toml:2`; `docs/cirkitt-designer.md:257`; `docs/block-lights.md:40`). With no DCC on the rails no current flows, so the detector step cannot show OCCUPIED.
4. **Drift (safety rule)**, `CLAUDE.md:102-104` (docs-general-5). The power-ban release condition ("cause found and fix in place") differs from D-215 (H6 checks passed and recorded, plus Q-011 decided, on top of D-208, recorded by Ron). D-206 already records the cause. A session reading only CLAUDE.md cannot tell what lifts the ban. Any rewording is a CLAUDE.md safety change and needs the owner's approval at the PR head.
5. **Drift (safety rule)**, `docs/commissioning.md:47-48` (docs-general-4). The procedure tells the operator to turn track power on with no reference to the D-215 ban or the per-power-on yes. With finding 3, every detector step needs track power.
6. **Drift (safety rule)**, `docs/SAFETY.md:6-24`, `docs/README.md:25` (docs-general-7). docs/README.md makes SAFETY.md authoritative and CLAUDE.md:6 points to it, but SAFETY.md has only the ambiguous-state line from D-001. It lacks CSB1 sole authority, dry run, the occupied-block rule, the IR foul check, debug limits, the power ban and the USB-only rule.
7. **Drift**, `docs/pi-temp-bar.md:94-97` (docs-hardware-4). Calls the Mega hardware watchdog an open owner question; D-216 decided it (turn on after the bench test, PR #143). Should say decided, not yet built.
8. **Drift**, `docs/fridge-research.md:102-106` (docs-hardware-3). Says a separate supply per Arduino is pending; D-242 confirmed U-02. :106 cites "psu_mega, PR 104"; PR 104 was closed (D-226) and psu_mega is on main (`inventory.toml:269-270`). Missed by D-268's PR #155. Powering on still waits for D-215.
9. **Drift**, `docs/pi-temp-bar.md:79, 89`; `docs/inventory.md:173` (docs-hardware-5). OE on D5 is presented as part of the owner-approved hut-0 map. D-262 confirms only U-03's five allocations, which do not include D5; `inventory.toml:1843` has it as "proposed".
10. **Drift**, `docs/full-size-layout.md:7-10, 166-172, 404` (docs-hardware-2). Refused-throw handling is still an open OWNER choice (A/B/C, decision row 13). D-249 decided it (positive "lined" confirmation via LATCH first, CSB1 LCC/CBUS adapter later). The update note at :7-10 stops at D-228.
11. **Drift**, `docs/full-size-layout.md:204-206` (docs-hardware-13). Says boards are opened by `/dev/serial/by-id`. `mega_feed.py:71` and `deploy/systemd/user/kitt-mega-feed.service:32` use `/dev/ttyACM0`; D-269 lists the by-id change as a pending step.
12. **Drift**, `CLAUDE.md:57` (docs-general-12). Says CSB1 owners take TIOCEXCL. `dccex_serial.py:353-359` defaults SupervisedSerialTransport to `exclusive=False`; `lap_scheduler.py:353-355` (dispatcher) and :701-703 (supervised lap) pass no `exclusive`, so both lap paths take only flock, which does not stop non-KITT openers (`dccex_serial.py:226-227`). Only `prog_reader.py:251` and `supervised_drive.py:1346-1347` set it. Either the code or the doc changes; a code change belongs in the motion-dispatch area.
13. **Drift**, `docs/routes.md:62-66` (docs-general-10). The planned Pi routes have the Pi dispatch service send stored turnout settings. D-228: turnout commands start in EX-RAIL on the CSB1 and no Pi service commands a turnout on its own. Marked for review only (:52-55), so nothing runs. Ron's ruling under D-228: the design must only start sketch routes, or be redesigned, before it is built; a route that drives a loco must also meet D-249.
14. **Drift**, `README.md:47-66` (docs-general-6). README describes ESP32 subsystems on MQTT over wired or wireless LAN. Every real link is USB serial (CLAUDE.md:48-53); no service opens an MQTT client (`sensor_gateway.py:87-90`); D-267 says the Pi reaches boards by USB only. No doc states D-267 (grep of CLAUDE.md, README.md, `docs/SAFETY.md`). Ron's ruling: correct the README to the actual design; a network link would need its own design and owner review when proposed.
15. **Drift**, `README.md:119-126` (docs-general-13). CSB1 copy, build and flash steps with no owner yes in the session, no firmware backup (CLAUDE.md:99-101) and no D-215 gate (D-249).
16. **Drift**, `CONTRIBUTING.md:9, 16-19` (docs-general-8, corrected). ":9 request at least one review" omits the actual merge gate (owner approval at the current head; only Ron adds PRs to the merge queue: CLAUDE.md:94-97, D-284, D-286; D-282 records 0 required reviews). The safety rules omit the post-fault power ban. Branch names at :8 are valid under CLAUDE.md:108-109.
17. **Drift**, `README.md:96-111, 74-81` (docs-general-17, corrected). The EX-RAIL description omits ROUTE(101) and SEQUENCE(201) (`myAutomation.ino:104-149`), the only route that sets turnouts and drives a loco (FWD at :137). The repository structure omits `kitt/`.
18. **Drift**, `docs/routes.md:29` (docs-general-9). Calls the Test & routes tab admin mode; it is developer mode (`link_admin.py:40-44`, D-244). Same stale text in `link_schedule.py:277`.
19. **Drift**, `docs/routes.md:47, 57` (docs-general-18, corrected). Says Throttle debug is a Pi-password unlock; the code opens debug with admin-mode proof and a typed CONFIRM, no password at entry (`throttle_modes.py:17-18, 68-77`). Same wording in `link_routes.py:206-207`. Already gap 11 at `docs/permission-modes.md:223-224`, still unfixed.
20. **Drift**, `docs/ARCHITECTURE.md:17, 21-25` (docs-general-15). "Web API publishes kitt/order/new" is false: `webapp/backend/api.py:174-185` returns the topic name in an HTTP 202 and publishes nothing (api.py:14 lists MQTT as missing); `train_orchestrator.py:80-96` only logs. No service has an MQTT client. Same claim in README.md:37-38, 58-66.
21. **Drift**, `docs/equipment-tags.md:147-150, 173-185` (docs-hardware-6). The tag registry, `services/pi_services/kitt_tags.py` and its checks are described in the present tense; none exists at ae197b9 and no `tag` field is in `inventory.toml`. `docs/fridge-research.md:53` says there is no tag field yet. #103 merged (D-251) without it.
22. **Drift**, `docs/inventory.md:100-101` (docs-hardware-8). Says `cirkitt_inventory.py` is unmerged PR 72 and nothing checks commissioned against stage; it is on main and does the check both ways (`cirkitt_inventory.py:12-13, 163-169`), tested in `test_cirkitt_inventory.py`.
23. **Drift**, `docs/hardware-reference.md:50` (docs-hardware-7). Says main lists the Maestro as planned until #132 merges; #132 merged (D-262) and `inventory.toml:145-150` has stage "acquired".
24. **Drift**, `docs/equipment-tags.md:130-131` (docs-hardware-14). Calls CROR signals unapproved with Q-055 open; D-244 confirmed M-14 and D-245 answered Q-055 (a). PR 129's head layout is still unapproved.
25. **Drift**, `docs/inventory.md:144-145` (docs-hardware-9). Says kitt_mega is in PR 64, not on main; `firmware/arduino/kitt_mega/kitt_mega.ino` is on main and named at `inventory.toml:48`.
26. **Drift**, `docs/inventory.md:114-115, 139`; `services/pi_services/kitt_inventory.py:530-533` (docs-hardware-11, corrected). The doc describes servos as Maestro channels with no "legacy" label, and the checker tests every `needs = {servo = n}` against the Mini Maestro 12's 12 channels. With the controller type open (D-204, D-218, Q-033), an unplaced servo need for a non-Maestro controller would draw a false Maestro CONFLICT past 12. PCA9685 channels are not counted; the count is 0 today.
27. **Drift**, `docs/inventory.md:189-195` (docs-hardware-10). Calls the Devices & pins view future work; it exists (`cirkitt_gui.py:536, 546`). The stage-editing path does not reflect D-261.
28. **Drift**, `docs/pi-temp-bar.md:47-56, 118-121` (docs-hardware-15). Describes mega_feed calling BarSource and kitt_mega version 2 as current; `kitt_mega.ino:48` is version 1 and mega_feed does not import pi_temp_bar. The doc's own :120 lists both under "Not done yet".
29. **Test gap**, `docs/TEST_PLAN.md:14-16` (docs-general-16). `.github/workflows/ci.yml:20` runs `-p "test_*.py"`, which cannot match `tests/integration/sim_train_run.py`. That test calls only TrainOrchestrator (:25-29), never the web API, and asserts only `order_id` (:31).
30. **Test gap**, `services/pi_services/kitt_inventory.py:204` (docs-hardware-12). The checker accepts pin rows on board "pi" with no further check, so nothing enforces D-267; `docs/hardware-reference.md:159-160` and `docs/inventory.md:130-142` do not mention it. No pin row uses board "pi" today: a missing guard, low severity.
31. **Note**, `CLAUDE.md:8-10` (docs-general-19). Says real hardware is attached to this Pi; CLAUDE.md:82-83 records the Pi lost in the 2026-12-15 fault, :111 speaks of the replacement, and Q-047 has it not chosen.
32. **Note**, `docs/full-size-layout.md:240` (docs-hardware-17, corrected). "a 5-bit DIP switch" disagrees with `docs/inventory.md:166` (6-bit, addresses 0 to 63). Both are proposals under open Q-044.

Totals: 33 confirmed checker findings in 32 items (3 safety ids, two of them merged in item 2; 1 bug; 25 drift; 2 test gaps; 2 notes).

## Unsure

None. Both units returned a verdict for every finding (no checker errors).

## Refuted

- docs-general-11 (CLAUDE.md:52 CSB1 owner row contradicts the viewer rule and D-004): CLAUDE.md:52 describes current ownership; the drive-process model starts with era v6.0 (D-279), D-004 says JMRI and the WebThrottle are being removed, and `docs/routes.md:64-65` is a design for review.
- docs-general-14 (README.md:94 boot power-off rests on an unstated firmware default): `docs/lap-test.md:237-243` records that CommandStation-EX 5.6.6 starts every track output OFF (`TrackManager.cpp:139`), also `docs/dispatch-design.md:212`; the commented-out POWEROFF is already documented (lap-test.md:258-260, CIRKITT_AUDIT_APPENDIX F122).
- docs-hardware-16 (pi-temp-bar thresholds tied to the Pi 5 while the replacement is open): already tracked in Q-047, which names `docs/pi-temp-bar.md`.
- docs-hardware-18 (U-03 and D2 still labelled unproven): `docs/inventory.md:149-151` already records the confirmation, and full-size-layout.md:179-180 is about full-size huts, which D-262 leaves as proposals. The real overreach (OE D5) is finding 9.
- docs-hardware-19 (H6 used for both the check task and hut 6): both come from decisions.md (D-212, M-06) and each use is clear in context.

## Questions for the owner

- **SAFETY.** Route 101 (the test lap) closes turnouts 1 and 2 and drives 6313 through them with no IR foul check (`kitt/ex-csb1/myAutomation.ino:104-108`). `docs/routes.md:49-50` calls this approved before the IR rule, but no decision records it, and CLAUDE.md:30-35 allows only X14. Either (A) record route 101 as a named exception in CLAUDE.md, or (B) keep the live lap refused, or have route 101 stop setting turnouts, until the IR foul check and D-249's lined confirmation exist. Finding 1.
- **SAFETY.** Confirm or withdraw the 2026-12-11 owner change (`docs/throttle-design.md:103-105`) that lets the Throttle drive by hand into a block whose occupancy is UNKNOWN, with a warning only, in any mode (`throttle_modes.py:20-23`, `throttle_gui.py:20-22`, `docs/commissioning.md:10-11`, `docs/sensor-pins.md:70-71`). It is not in decisions.md, and CLAUDE.md:22-29 ("unknown counts as occupied", X13 the only exception) forbids it. On the test oval B1 is uncommissioned and B2 to B6 have no detector, so withdrawing it means no block can be entered outside X13, which is not built. Finding 2.
