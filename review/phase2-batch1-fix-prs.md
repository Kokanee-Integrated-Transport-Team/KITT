# Phase 2 batch 1: proposed fix PRs

From the five batch 1 notes (`orders-beer.md`, `deploy.md`, `docs.md`, `hardware-toml.md`, `layouts-exrail.md`) at main `ae197b9`, proposed by Ron on 2026-12-20; nothing opened yet.

## How the grouping follows D-235 and D-236

Documentation and record changes in one area are grouped into one bundle PR (project docs, hardware reference docs, hardware parts, inventory, wiring model, oval layout data, EPICAC docs, deploy docs). Each SAFETY item, each code or firmware change, anything that touches a serial port, the drive or dispatch paths, an autostart unit or desktop entry, and `CLAUDE.md` has its own small PR, so a bundle never waits on a safety review and a safety change is reviewed alone. Where a fix needs a test change to pass CI (for example the lift rows and `test_kitt_inventory.py`), the test change is in the same PR. A comment-only edit in a code file goes with the PR that owns the matching behaviour. Several areas would pass 5 open PRs if everything opened at once (inventory already has #108, #114 and #133 open; layouts and EX-RAIL, and orders and beer, would have 6 each), so PRs open in waves in the order below, and the next PR in an area opens only when the area is under 5. Sections S1 to S16 are SAFETY (unblocked first, then those waiting on owner questions), C1 to C11 and D1 to D8 are code and bundle PRs blocked on no owner question, and B1 to B4 wait on an owner question or the D-209 vote. None of the proposed PRs needs hardware or power; firmware PRs change the source only, and flashing stays a separate yes after D-215 is met.

Findings are cited as note file and finding number from each note's section "Findings for later PRs".

## SAFETY, blocked on no owner question

### S1. Deployment guide: power ban, foul check and stop sequence

- Kind: safety docs fix.
- Area: deploy.
- Files: `docs/DEPLOYMENT_READINESS.md` (:3-5, :213-217, :231-233).
- Findings: `deploy.md` 1, 2.
- Change: the smoke tests state the D-215 ban and the per-power-on yes, the turnout test includes the IR foul check and the dispatch test the D-249 lined confirmation; "Safe stop" is replaced by the e-stop and stop sequence from `CLAUDE.md`, with cutting power required, and states that KITT LINK is not used to decide power is off.
- Blocks on: nothing.
- Hardware or power: no.
- Who: Joe, Ron reviews the head.
- Size: small.

### S2. CLAUDE.md: what lifts the power ban

- Kind: safety docs fix (`CLAUDE.md`).
- Area: safety rules.
- Files: `CLAUDE.md` (:8-10, :102-104).
- Findings: `docs.md` 4, 31.
- Change: the release condition at :102-104 is restated as D-215 (H6 checks passed and recorded, Q-011 decided, on top of D-208, recorded by Ron), citing D-206 for the cause. The note at :8-10 says the Pi named there was lost in the 2026-12-15 fault and the replacement is not chosen (Q-047). Finding 31 is in this PR because any `CLAUDE.md` edit is its own PR and two PRs on the file would conflict.
- Blocks on: nothing; the owner approves at the head. Opens after any other open `CLAUDE.md` PR has merged.
- Hardware or power: no.
- Who: Joe drafts; the owner approves.
- Size: small.

### S3. SAFETY.md: bring the safety summary up to CLAUDE.md

- Kind: safety docs fix.
- Area: safety rules.
- Files: `docs/SAFETY.md` (:6-24), `docs/README.md` (:25).
- Findings: `docs.md` 6.
- Change: SAFETY.md states, or points line by line to, CSB1 sole authority, dry run, the occupied-block rule with X13, the IR foul check with X14, debug limits, the D-215 power ban and the USB-only rule (D-267); `docs/README.md` says which file governs where they differ.
- Blocks on: S2, so the power ban text matches.
- Hardware or power: no.
- Who: Joe.
- Size: small.

### S4. Commissioning: detector steps need DCC on the rails under D-215

- Kind: safety docs fix.
- Area: track docs.
- Files: `docs/commissioning.md` (:47-48, :54-56).
- Findings: `docs.md` 3, 5.
- Change: step 1 states that a BD20 detects current, so the detector steps need DCC on the rails, and that track power comes on only after D-215 is met and with the owner's yes at the time. The UNKNOWN-block lines at :10-11 are left to S15. PR #147 (O&M commissioning) should receive the same wording at its next head.
- Blocks on: nothing.
- Hardware or power: no.
- Who: Joe.
- Size: small.

### S5. D-267: remove the planned Pi I2C link from the wiring model and block_signals.toml

- Kind: safety data fix.
- Area: hardware reference (wiring model) and layouts.
- Files: `hardware/wiring/kitt-system.toml` (:141-152, :489-496), the regenerated `kitt-logic.svg`, `kitt/layouts/oval-4x8/block_signals.toml` (:4-6, :22-25, :52-64, :69, :96-176), `tests/unit/test_link_system.py` (:82-83).
- Findings: `hardware-toml.md` 1, 20; `layouts-exrail.md` 9, 13, 24.
- Change: the PCA9685 signal drivers sit on Mega D20/D21 as in `inventory.toml`, with no Pi bus 1 link; block_signals.toml loses the unread `[[drivers]]`, `[[turnouts]]`, `[[heads]]`, `[power]` tables and occupancy `port` key that configure the unmerged Pi-side controller (bb114f1), keeps the `[[blocks]]` ids and Mega channel names that code reads, and records B1 as unwired. The test that asserts "on pin 24" changes in the same PR.
- Blocks on: nothing.
- Hardware or power: no.
- Who: Joe.
- Size: small.

### S6. Inventory loader: refuse Pi header pins (D-267)

- Kind: safety code fix.
- Area: inventory.
- Files: `services/pi_services/kitt_inventory.py` (:56, :202-204), `tests/unit/test_kitt_inventory.py`, one line each in `docs/hardware-reference.md` (:159-160) and `docs/inventory.md` (:130-142).
- Findings: `hardware-toml.md` 4 and `docs.md` 30 (the same finding from two notes); `hardware-toml.md` 25.
- Change: a pin row on board "pi" is a CONFLICT citing D-267; a test rejects a non-USB `from = "pi"` link in `kitt-system.toml`.
- Blocks on: S5 (the new test fails on main until the Pi I2C link is removed).
- Hardware or power: no.
- Who: Joe.
- Size: small.

### S7. Inventory: fail-safe detector and elevator STOP inputs

- Kind: safety data fix.
- Area: inventory.
- Files: `hardware/wiring/inventory.toml` (:368, :387, :404, :421, :438, :455; :1698-1736).
- Findings: `hardware-toml.md` 2, 3.
- Change: each detector row gets the presence wire per detector plug (`docs/full-size-layout.md:243`) as a design requirement Ron sets at review, so an unplugged lead reads UNKNOWN; the elevator top and bottom limits and e-stop rows require a normally closed contact so an open or unpowered line reads STOP (D-265).
- Blocks on: nothing. It meets #108, #114 and #133 in the same file; Ron says which merges first.
- Hardware or power: no.
- Who: Joe; Ron sets the requirement at review.
- Size: small.

### S8. KITT LINK: an uncommissioned B1 reads UNKNOWN

- Kind: safety code fix.
- Area: KITT LINK.
- Files: `services/pi_services/link_layout.py` (:461-466, :549-553), `link_locos.py` (:710-712) if the mapping needs it, new tests.
- Findings: `layouts-exrail.md` 6.
- Change: the layout state reads the commissioned flag from `occupancy.toml` and reports an uncommissioned block as UNKNOWN, never FREE, so the Throttle window and the right-of-way plan do not treat west_curve as known clear. This is correct under either answer to Q-074, so it does not wait for it.
- Blocks on: nothing.
- Hardware or power: no.
- Who: Joe.
- Size: small.

### S9. Oval layout: turnout steps name the gates

- Kind: safety docs fix with tests.
- Area: layouts and EX-RAIL.
- Files: `kitt/layouts/oval-4x8/README.md` (:73-75), `kitt/layouts/oval-4x8/myAutomation.ino` (:7-9, comments of the candidate sketch, not flashed), `tests/unit/test_oval_layout.py` (:55-61).
- Findings: `layouts-exrail.md` 7, 25.
- Change: the steps for making the oval's turnouts real add the IR foul check, the D-249 lined confirmation and the D-204 point-position sensor, and say the controller type is open (D-204, Q-033). The test's "moves nothing" deny-list becomes an allow-list (ALIAS, VIRTUAL_TURNOUT, ROUTE, CLOSE, THROW, DONE) and accepts the new comment text. Same text as audit F123.
- Blocks on: nothing.
- Hardware or power: no.
- Who: Joe.
- Size: small.

### S10. ROW yield test plan: mark it retired

- Kind: safety docs fix.
- Area: layouts and EX-RAIL.
- Files: `kitt/ex-csb1/ROW_Yield_Test_Plan.md`.
- Findings: `layouts-exrail.md` 8, 22.
- Change: a retired notice at the top citing audit F055, and the automatic-alignment steps (:55-62, :104-107, :166-174) and the gate claim at :180 struck, so no one runs it as written. Deleting the file is a removal under D-209 and goes to the core-user vote if Ron proposes it.
- Blocks on: nothing.
- Hardware or power: no.
- Who: Claude task (Up for grabs).
- Size: small.

### S11. CSB1 sketch: power off at boot and the stuck reservations

- Kind: safety code fix (firmware source only).
- Area: layouts and EX-RAIL.
- Files: `kitt/ex-csb1/myAutomation.ino` (:10-11, :18-20, :155-192), `kitt/ex-csb1/myConfig.h` (:11-13), `tests/unit/test_lap_scheduler.py` (:245-267).
- Findings: `layouts-exrail.md` 10, 11, 26.
- Change: POWEROFF is uncommented in the boot block (M-09, `docs/lap-test.md:258-260`) and the comments match. AUTOMATIONs 10, 20 and 30 stop reserving BLOCK_MAIN_LOOP while they wait on unconfigured VPINs 40 to 42 (released on a timeout, or commented out until the VPINs exist). Tests check that SEQUENCE 201 has no REV(, SPEED( or POWERON, read AUTOSTART and check `ENABLE_WIFI false` in myConfig.h; the check that routes 1 to 3 reserve a block lands with S14.
- Blocks on: nothing.
- Hardware or power: no; flashing is a separate yes after D-215.
- Who: Joe.
- Size: small.

## SAFETY, blocked on an owner question

### S12. Route 101 text: remove the unrecorded IR exemption

- Kind: safety docs fix (with one KITT LINK string).
- Area: track docs.
- Files: `docs/routes.md` (:44, :49-50), `services/pi_services/link_routes.py` (:195).
- Findings: `docs.md` 1.
- Change: the claim that route 101 runs without the foul check by an earlier approval is removed; the text states what Q-073 decides, and :44 stops saying the live lap has every gate (`docs/permission-modes.md:206-208`).
- Blocks on: Q-073.
- Hardware or power: no.
- Who: Joe.
- Size: small.

### S13. Supervised lap: the turnout check names T1 to T4

- Kind: safety code fix.
- Area: motion and dispatch.
- Files: `services/pi_services/supervised_lap.py` (:378-388, :486-488), `services/pi_services/link_monitor_gui.py` (:3039-3042, the Loco selector tooltip), `services/pi_services/lap_scheduler.py` (:799-802, help text), tests (including the `test_supervised_lap.py:998` comment).
- Findings: `layouts-exrail.md` 2; batch 2 adds `kitt-link.md` 38 (`phase2-batch2-fix-prs.md`, Coverage).
- Change: the by-eye lap checklist asks for all four oval turnouts T1 to T4 for every loco, 6313 included, and states D-323: no lap through the south straight (B5, B6, T3, T4) until the B5/B6 shorts are fixed and the fix is recorded. The Loco selector tooltip names T1 to T4 and drops "as before". The drive checklist, which D-323 also named in this PR, is batch 2 S62, which does not wait on D-249.
- Blocks on: D-302 (Q-073 answered): done with the D-249 work. Rebases on batch 2 S20 and S24 (same function).
- Hardware or power: no.
- Who: Joe.
- Size: small.

### S14. CSB1 sketch: route 101 and routes 1 to 3 under D-249

- Kind: safety code fix (firmware source only).
- Area: layouts and EX-RAIL.
- Files: `kitt/ex-csb1/myAutomation.ino` (:4, :26-27, :32-48, :62, :104-108, :158-159, :169-170, :180-181), `tests/unit/test_lap_scheduler.py`.
- Findings: `layouts-exrail.md` 1, 3, 4, 18.
- Change: this is the D-249 sketch PR. Turnout commands wait for a positive lined confirmation; ROUTE(101) stops sending CLOSE(1)/CLOSE(2) for the scaffold addresses or is reworked for T1 to T4, per Q-073; routes 1 to 3 reserve the blocks they affect so they cannot throw under a running lap; the comment at :62 matches how the supervised lap starts sequence 201. The address plan follows M-02 and, if it merges first, PR #121.
- Blocks on: Q-073; after S11 (same file).
- Hardware or power: no; flashing is a separate yes after D-215.
- Who: Joe.
- Size: medium.

### S15. Throttle: driving by hand into UNKNOWN blocks

- Kind: safety code fix.
- Area: motion and dispatch.
- Files: `services/pi_services/throttle_gui.py` (:20-22, :32-34, :337, :466, :603-614), `throttle_modes.py` (:20-23, :454-459, :484-486, :499), `services/pi_services/right_of_way.py` (:20-24, :138-139, :418-423, :797-800), `services/pi_services/link_occupancy.py` (:125), `services/pi_services/occupancy.py` (:1126-1129), `docs/commissioning.md` (:10-11), `docs/sensor-pins.md` (:69-71), `docs/throttle-design.md` (:38-45, :57-58, :103-105, :162, :204-207, :236-238), `docs/permission-modes.md` (:226), `tests/unit/test_throttle.py` (:106-118, :524-544), `tests/unit/test_right_of_way.py` (:435-450).
- Findings: `docs.md` 2; batch 2 adds `kitt-link.md` 37 and `motion-dispatch.md` 41, 42, 58 (`phase2-batch2-fix-prs.md`, Coverage).
- Change: per D-296 (Q-074), driving by hand into a block whose occupancy is UNKNOWN is allowed only in throttle debug mode, with a clear warning. Semi-auto and full control treat UNKNOWN as occupied, and the right-of-way planner gives no PROCEED into an UNKNOWN block for them. The KITT LINK and occupancy-report texts (`link_occupancy.py:125`, `throttle_gui.py:337`, `occupancy.py:1126-1129`) say "throttle debug only, with a warning". The tests that pin the withdrawn behaviour change, and the docs say so. The `CLAUDE.md` wording (a named exception beside X13 and X14) goes in a separate `CLAUDE.md` PR that the owner approves at its head (D-296).
- Blocks on: nothing (D-296 answered Q-074). D-298 put this PR in round 5 only if time allowed, and it was not opened; batch 2 S47, S48, C19, D12 and B11 wait on it, so batch 2 opens it early in the motion wave.
- Hardware or power: no; the Throttle is dry run.
- Who: Joe.
- Size: medium.

### S16. Supervised lap: drivable locos limited to the D-297 allowlist

- Kind: safety code fix.
- Area: motion and dispatch.
- Files: `services/pi_services/supervised_lap.py` (:1-2, :316-321), `docs/lap-test.md` (:141-144), `services/pi_services/link_debug.py` (:10-11, :88-95), `services/pi_services/link_monitor_gui.py` (:3031-3038), `tests/unit/test_link_debug.py` (:252-254), `tests/unit/test_link_monitor.py` (:320-328), tests. The allowlist is kept separate from `kitt/locos/roster.toml` (D-297).
- Findings: `layouts-exrail.md` 5; batch 2 adds `kitt-link.md` 44 (`phase2-batch2-fix-prs.md`, Coverage).
- Change: an explicit allowlist in `supervised_lap` of 6313, 645, 3176 and 688 (D-297), with a cap and direction per loco: 6313 forward only to step 24, and 645 to step 60 in the direction M-01 allows; 3176 and 688 forward only to step 24 until each passes a recorded first test (D-301). Widening needs a new owner approval. The Loco selector reads the allowlist, not the roster, and the test asserts the four locos with their caps and that any other roster loco is refused. PR #134 (throttle test lap design) names all four locos and follows the same answer.
- Blocks on: nothing (D-297 and D-301 answered Q-075 and Q-079). It no longer waits on S13: they edit different lines of `supervised_lap.py`, and D-302 defers S13 to the D-249 work. D-298 put this PR in round 5 only if time allowed, and it was not opened; batch 2 S22, C33 and D10 wait on it, so batch 2 opens it early in the motion wave.
- Hardware or power: no.
- Who: Joe.
- Size: small.

## Code and bundle PRs, blocked on nothing

### C1. CSB1 port: exclusive open on both lap paths

- Kind: code fix (serial port, dispatch path).
- Area: motion and dispatch.
- Files: `services/pi_services/lap_scheduler.py` (:353-355, :701-703), `dccex_serial.py` (:353-359) if the default changes, tests.
- Findings: `docs.md` 12.
- Change: the dispatcher and the supervised lap pass `exclusive=True`, so every CSB1 owner takes TIOCEXCL as `CLAUDE.md:57` states. The other route, changing `CLAUDE.md`, needs the owner and is not proposed.
- Blocks on: nothing.
- Hardware or power: no; tests use fakes.
- Who: Joe.
- Size: small.

### C2. KITT LINK: mode names in the route help text

- Kind: code fix (text strings) with its doc lines.
- Area: KITT LINK.
- Files: `services/pi_services/link_schedule.py` (:277), `link_routes.py` (:206-207), `docs/routes.md` (:29, :47, :57), `docs/permission-modes.md` (:223-224, gap 11).
- Findings: `docs.md` 18, 19.
- Change: the Test and routes tab is named developer mode (D-244); Throttle debug is opened by admin-mode proof and a typed CONFIRM, with no password at entry.
- Blocks on: nothing. Touches lines near S12 in the same files; whichever merges second merges `main` in.
- Hardware or power: no.
- Who: Claude task (Up for grabs).
- Size: small.

### C3. Beer queue: lock between processes

- Kind: code fix.
- Area: orders and beer.
- Files: `services/pi_services/beer_orders.py` (:485-496), `throttle_gui.py` (:1023, comment), `tests/unit/test_beer_orders.py`.
- Findings: `orders-beer.md` 1, 27.
- Change: read-modify-write of `beer_queue.json` takes a file lock shared by every writer, and the undo restores only this process's change; the throttle_gui comment stops calling its BeerQueue read only. Own PR because it touches `throttle_gui.py`.
- Blocks on: nothing.
- Hardware or power: no.
- Who: Joe.
- Size: small.

### C4. Beer queue: load checks, failure paths and simulator order

- Kind: code fix with tests.
- Area: orders and beer.
- Files: `services/pi_services/beer_orders.py` (:203-209, :377, :462-476, :493-496, :633-643, :672, :681-686, :843-850, :880), `tests/unit/test_beer_orders.py`.
- Findings: `orders-beer.md` 2, 3, 4, 5, 32, 33.
- Change: `load()` checks order field types and the plan and raises QueueError; `place()` reports the real state when the log append and the undo both fail; a paused big order resumes only after the restock; a cancel finished by a dispense keeps the requester's note. Tests cover each, and `AssignmentTests` moves above `unittest.main()`.
- Blocks on: C3 (same file).
- Hardware or power: no.
- Who: Claude task (Up for grabs).
- Size: medium.

### C5. Orders service: delivery time and one week definition

- Kind: code fix with tests.
- Area: orders and beer.
- Files: `services/orders/storage.py` (:239-256, :303-310), `services/orders/api.py` (:8), `tests/unit/test_orders_service.py` (:77-81).
- Findings: `orders-beer.md` 17, 19, 30.
- Change: the service stores a delivery time and counts the week from Monday 00:00 local as KITT LINK does (`kitt_users.py:38-39`); the api.py docstring names `beer_queue.json` as the queue record and orders.db as its mirror; the test closes its SQLite connection. The web board's own week waits for Q-076 (B1).
- Blocks on: nothing.
- Hardware or power: no.
- Who: Claude task (Up for grabs).
- Size: medium.

### C6. EPICAC: nan settings, text that matches the code, and tests

- Kind: code fix with tests.
- Area: EPICAC.
- Files: `services/pi_services/epicac.py` (:129-133, :245-252), `beer_signal.py` (:21, :44), `docs/epicac.md` (:32-34, :208, :223), `tests/unit/test_epicac.py`, `tests/unit/test_beer_signal.py`.
- Findings: `orders-beer.md` 12, 20, 23, 34, 35.
- Change: `[activity]` rejects nan and inf; the text says only OUT data is counted and gives the whole-row new-order pulse pattern and repeat; the CLI test passes `--data-dir`; tests cover the gaps listed in finding 35.
- Blocks on: nothing.
- Hardware or power: no.
- Who: Claude task (Up for grabs).
- Size: medium.

### C7. Deploy: unit-file and desktop-entry checks in CI

- Kind: tests (with two autostart unit edits).
- Area: deploy.
- Files: `deploy/systemd/system/kitt-camera.service` (:32), `kitt-orchestrator.service` (:43), new tests under `tests/unit/`, `tests/unit/test_mega_feed_service.py`.
- Findings: `deploy.md` 7, 18.
- Change: the stray backtick lines are removed; tests parse every unit file and desktop entry, check `run-link-monitor.sh`, `setup-usbmon.sh` and `install-kitt-link-icon.sh` for syntax, and cover the install path refusal and the Documentation= target.
- Blocks on: nothing.
- Hardware or power: no.
- Who: Claude task (Up for grabs).
- Size: medium.

### C8. prog_reader desktop entry: create the log folder

- Kind: code fix (autostart, CSB1 writer).
- Area: deploy.
- Files: `deploy/link-monitor/kitt-prog-reader.desktop` (:8-10), `docs/link-monitor.md` (:1014).
- Findings: `deploy.md` 5.
- Change: the entry creates `services/data/` before the redirect, or the install step does, so Python starts on a fresh clone. Installing the entry stays a hardware action that needs a yes at the time.
- Blocks on: nothing.
- Hardware or power: no.
- Who: Joe.
- Size: small.

### C9. KITT LINK desktop entry: run-main path and description

- Kind: code fix (autostart).
- Area: deploy.
- Files: `deploy/link-monitor/kitt-link-monitor.desktop` (:4, :14), `deploy/link-monitor/run-link-monitor.sh` (:5, :10-12) if needed.
- Findings: `deploy.md` 10, 11.
- Change: the entry runs `.claude/worktrees/run-main` as `CLAUDE.md:115-118` and `docs/link-monitor.md:1289-1293` state, and the Comment says the window can open the Throttle window and a supervised lap.
- Blocks on: nothing.
- Hardware or power: no.
- Who: Joe.
- Size: small.

### C10. Inventory checker: servo count and sketch pins

- Kind: code fix with tests.
- Area: inventory.
- Files: `services/pi_services/kitt_inventory.py` (:530-533), `docs/inventory.md` (:114-115, :139), `tests/unit/test_kitt_inventory.py` (:11-58, :564-569).
- Findings: `docs.md` 26; `hardware-toml.md` 24, 26.
- Change: only servo needs placed on a Maestro count against its 12 channels, and the doc labels the Maestro text as one controller option while Q-033 is open; a test compares the inventory's firmware pins with the real `kitt_mega.ino`; `RetiredTests` moves above the `__main__` guard.
- Blocks on: S6 (same files).
- Hardware or power: no.
- Who: Claude task (Up for grabs).
- Size: small.

### C11. Dispatch map example: comments that match its use

- Kind: docs fix in a dispatch configuration file.
- Area: motion and dispatch.
- Files: `services/dispatch/map.example.toml` (:1-2, :9-10, :45, :50, :53, :59, :62, :68, :71).
- Findings: `layouts-exrail.md` 14, 15, 17.
- Change: the header says the file is the default map for the supervised lap and supervised drive, that the baud is unverified and that :9 depends on a commented-out udev rule; :45 says which Pi programs build loco commands; the line citations point to :155-185. Own PR because the file sets the CSB1 port. No value changes.
- Blocks on: nothing.
- Hardware or power: no.
- Who: Claude task (Up for grabs).
- Size: small.

### D1. Deploy docs bundle

- Kind: docs bundle.
- Area: deploy.
- Files: `docs/DEPLOYMENT_READINESS.md`, `services/README.md`, `services/mqtt_broker_setup.md`, `deploy/README-deploy.md`.
- Findings: `deploy.md` 3, 4, 6 (also `orders-beer.md` 22, the same finding), 8, 9, 12, 13, 14, 15, 16.
- Change: the guide says the system units are placeholders that cannot start and drops the kitt.target health check; the "Running Locally" commands use `python -m services.pi_services.<name>`; GPIO, I2C and SPI setup is removed under D-267; `KITT_ENV=dev` is removed; mega_feed's `?` query and DTR resets are stated; MQTT is described as planned with no client; the guide installs the GTK and VTE packages, the mega_feed user unit, both desktop entries and `setup-usbmon.sh`, at `/home/flowtrain/KITT`; the broker doc says one broker only; README-deploy says `install.sh` and `uninstall.sh` are placeholders, drops `deploy/env` and adds `deploy/link-monitor/`.
- Blocks on: S1 (same guide).
- Hardware or power: no.
- Who: Claude task (Up for grabs).
- Size: large.

### D2. Project docs bundle

- Kind: docs bundle.
- Area: track docs.
- Files: `README.md` (:37-38, :47-66, :74-81, :96-111, :119-126), `docs/ARCHITECTURE.md` (:17, :21-25), `CONTRIBUTING.md` (:9, :16-19), `docs/TEST_PLAN.md` (:14-16), `docs/routes.md` (:62-66).
- Findings: `docs.md` 13, 14, 15, 16, 17, 20, 29.
- Change: README and ARCHITECTURE describe USB serial links and state D-267, with MQTT as planned only; the CSB1 flash steps add the owner's yes, the firmware backup and the D-215 gate; the EX-RAIL section adds ROUTE(101) and SEQUENCE(201) and the structure adds `kitt/`; CONTRIBUTING states the merge gate (owner approval at the head, Ron adds to the merge queue) and the power ban; TEST_PLAN says what CI runs and what `sim_train_run.py` checks; the planned Pi routes only start sketch routes (D-228, D-249).
- Blocks on: nothing.
- Hardware or power: no.
- Who: Claude task (Up for grabs).
- Size: medium.

### D3. Hardware reference docs bundle

- Kind: docs bundle.
- Area: hardware reference.
- Files: `docs/pi-temp-bar.md`, `docs/fridge-research.md`, `docs/inventory.md`, `docs/full-size-layout.md`, `docs/hardware-reference.md`, `docs/equipment-tags.md`.
- Findings: `docs.md` 7, 8, 9, 10, 11, 21, 22, 23, 24, 25, 27, 28.
- Change: each statement is brought to the record: D-216 watchdog decided, not built; D-242 confirms U-02 and psu_mega is on main; OE on D5 is proposed; D-249 decided refused throws; boards open `/dev/ttyACM0` until the by-id change; the tag registry and `kitt_tags.py` are planned; `cirkitt_inventory.py`, the Maestro stage, `kitt_mega.ino` and the Devices and pins view are on main; CROR signals under D-244 and D-245 with PR #129 still unapproved; mega_feed and kitt_mega version 1 as on main. Overlaps #109, #129 and #143 in subject; the text describes main at the time of the PR.
- Blocks on: nothing.
- Hardware or power: no.
- Who: Claude task (Up for grabs).
- Size: medium.

### D4. EPICAC docs bundle

- Kind: docs bundle.
- Area: EPICAC.
- Files: `docs/epicac.md` (:145-170, :180, :265-278), `kitt/epicac.toml` (:35-81).
- Findings: `orders-beer.md` 13, 21, 24.
- Change: the Pi GPIO lighting options and the "or Pi GPIO" owner choice are removed under D-267; the panel rows and the READY handshake agree with the 6 configured groups (or two empty groups are added); amounts read "$30 to $45 CAD" (D-247).
- Blocks on: nothing; after C6 if both touch the same lines.
- Hardware or power: no.
- Who: Claude task (Up for grabs).
- Size: small.

### D5. Hardware parts bundle

- Kind: data bundle with tests.
- Area: hardware reference.
- Files: `hardware/parts/pololu-mini-maestro-12.toml`, `arduino-mega-2560.toml`, `ex-csb1.toml`, `raspberry-pi-5.toml`, `hardware/parts/README.md`, `tests/unit/test_hardware_parts.py`.
- Findings: `hardware-toml.md` 5, 6, 7, 8, 22, 27.
- Change: the Maestro bridges add `["JP_VSRV", "VSRV_POS"]`; the Mega ICSP notes apply to pads 1, 3, 4 and 5 only; the parts README lists `[ratings]`, `[[drives]]`, `[[loads]]` and the mechanical fields and the parts that `hardware-reference.md` names; S3 joins the CSB1 sources list and the RP1 citation matches its source; the Pi part gets a one-line D-267 note; tests check cited source keys and the Maestro and Pi bridges.
- Blocks on: nothing. Shares part files with the Cirkitt stack (#89 to #98, #120); Ron checks merge order.
- Hardware or power: no.
- Who: Claude task (Up for grabs).
- Size: medium.

### D6. Inventory data bundle

- Kind: data bundle with tests.
- Area: inventory.
- Files: `hardware/wiring/inventory.toml`, `tests/unit/test_kitt_inventory.py` (:81, :110-129).
- Findings: `hardware-toml.md` 9, 10, 11, 12, 14, 15, 16, 23, 28.
- Change: lift rows cite D-257 and its conditions in place of Q-054 and drop the D-228 citation, with the tests that require Q-054 changed in the same PR; U-02 is confirmed (D-242); the lamp note gives 33/32/31; RFID notes put the DCC input on D2; the elevator rows move to the separate elevator controller (D-265, D-266, D-267); tag-field notes say no tag exists yet; citations of `docs/track-lift.md` and `full-layout-block-control.md` name PR #105 and #122 where those files are proposed; the servo OE rows state the pull-up at the board end.
- Blocks on: S7 (same rows for the elevator); meets #108, #114 and #133, so it opens when the inventory area is under 5.
- Hardware or power: no.
- Who: Claude task (Up for grabs).
- Size: medium.

### D7. Wiring model and wiring docs bundle

- Kind: data bundle.
- Area: hardware reference.
- Files: `hardware/wiring/kitt-system.toml` (:138, :189, :310-312, :384-393, :422), `test-track.toml` (:40, :73), the regenerated SVGs, `hardware/wiring/README.md`, `hardware/schematics/README.md`.
- Findings: `hardware-toml.md` 13, 17, 18, 19.
- Change: the Mega has its own supply with USB for data (D-242), and the model records D-206 and D-215; the BD20 is on the red feeder (D-213) and the turnout command path follows D-228 with only the actuator open (Q-033); the wiring README says not to wire from the diagrams and drops "Pi IO"; the schematics README says pin assignments live in `inventory.toml`.
- Blocks on: S5 (same file and generated SVGs).
- Hardware or power: no.
- Who: Claude task (Up for grabs).
- Size: medium.

### D8. Oval layout data bundle

- Kind: data bundle with tests.
- Area: layouts and EX-RAIL.
- Files: `kitt/layouts/oval-4x8/track-plan.svg`, `README.md` (:9-10, :14-20), `automation.toml` (:9-19), `diagram.toml` (:7-8, :20-22), `myAutomation.ino` (:2, comment), `kitt/routes/routes.toml` (:24), `kitt/pi_temp_bar.toml` (:3-6), `services/pi_services/pi_temp_bar.py` (:46, comment), `tests/unit/test_oval_layout.py` and related tests.
- Findings: `layouts-exrail.md` 12, 16, 19, 20, 21, 23, 27.
- Change: the oval is drawn centred; route 101's text drops the end horn; automation.toml describes the flashed ROUTE(101) as it is (the step-24 cap question stays with the batch 2 throttle review); the README says the CSB1 is damaged (D-206) and the replacement's firmware is unchecked, lists all files and names the real colour source; the bar LEDs are on PCA9685 0x43 channels 0 to 11; tests compare the candidate turnout ids with diagram.toml, check where the oval sits, and check routes.toml text and the map citations.
- Blocks on: S9 (same README and test file) and C11 (the citation test).
- Hardware or power: no.
- Who: Claude task (Up for grabs).
- Size: medium.

## Blocked on an owner question or the D-209 vote

### B1. Webapp: own orders and fields, safe writes, request checks

- Kind: code fix with tests.
- Area: orders and beer.
- Files: `webapp/backend/api.py`, `webapp/frontend/dashboard_stub.html`, `services/orders/models.py` (:79-90), `webapp/backend/data/` and `.gitignore`, `tests/unit/test_webapp_orders_api.py`, `tests/unit/test_webapp_api.py`.
- Findings: `orders-beer.md` 6, 7, 8, 9, 10, 11, 15, 25, 26, 29, 31.
- Change: if the webapp stays, POST /orders/status and POST /order change only the web's own orders and fields; leaderboard and roster writes are atomic; the weekly board resets; the order flow sends quantity, completes the order and sends the delivery note (or `OrderUpdateRequest` is removed); bad bodies get an HTTP error; beers per order are capped as in KITT LINK; fixed states are labelled as placeholders; the data files leave git tracking; tests call the routes. If the webapp is removed, a removal PR under the D-209 vote replaces this one.
- Blocks on: Q-076.
- Hardware or power: no.
- Who: Claude task (Up for grabs) after the answer.
- Size: large.

### B2. Webapp docs: README and RFID design

- Kind: docs bundle.
- Area: orders and beer.
- Files: `webapp/README.md`, `webapp/auth/rfid_integration.md`.
- Findings: `orders-beer.md` 16, 18.
- Change: the README matches the routes and the authority Q-076 sets; the RFID design stores no credentials and no password (D-005).
- Blocks on: Q-076.
- Hardware or power: no.
- Who: Claude task (Up for grabs).
- Size: small.

### B3. Beer right-of-way: record what counts as on assignment

- Kind: code fix (right-of-way ranking).
- Area: orders and beer.
- Files: `services/pi_services/beer_orders.py` (:228-234); `throttle_gui.py` (:400-413, :449) only if the answer changes the rule.
- Findings: `orders-beer.md` 14.
- Change: the docstring cites the decision in place of "awaiting confirmation"; if a train waiting for a restock keeps beer priority, the ranking and its tests change.
- Blocks on: Q-077.
- Hardware or power: no.
- Who: Joe.
- Size: small.

### B4. MQTT topic helpers: remove the unused ones, check ids

- Kind: code fix with tests.
- Area: services.
- Files: `services/utils/mqtt_topics.py`, `tests/unit/test_mqtt_topics.py`.
- Findings: `deploy.md` 17, 19.
- Change: the unused helpers are removed and the remaining topic builders reject ids with `/`, `+` or `#`, with tests for each kept helper. Removal needs 3 of 4 core users (D-209); Ron raises it as a core-user vote, not an owner question. The id check alone can land first if Ron splits it out.
- Blocks on: the D-209 core-user vote.
- Hardware or power: no.
- Who: Claude task (Up for grabs).
- Size: small.

## Summary table

| PR | Title | Area | Kind | Blocks on | Size |
|----|-------|------|------|-----------|------|
| S1 | Deployment guide: power ban, foul check and stop sequence | deploy | safety docs fix | nothing | small |
| S2 | CLAUDE.md: what lifts the power ban | safety rules | safety docs fix | nothing (owner approves at head) | small |
| S3 | SAFETY.md: bring the safety summary up to CLAUDE.md | safety rules | safety docs fix | S2 | small |
| S4 | Commissioning: detector steps need DCC on the rails under D-215 | track docs | safety docs fix | nothing | small |
| S5 | D-267: remove the planned Pi I2C link | hardware reference, layouts | safety data fix | nothing | small |
| S6 | Inventory loader: refuse Pi header pins | inventory | safety code fix | S5 | small |
| S7 | Inventory: fail-safe detector and elevator STOP inputs | inventory | safety data fix | nothing | small |
| S8 | KITT LINK: an uncommissioned B1 reads UNKNOWN | KITT LINK | safety code fix | nothing | small |
| S9 | Oval layout: turnout steps name the gates | layouts and EX-RAIL | safety docs fix, tests | nothing | small |
| S10 | ROW yield test plan: mark it retired | layouts and EX-RAIL | safety docs fix | nothing | small |
| S11 | CSB1 sketch: power off at boot and the stuck reservations | layouts and EX-RAIL | safety code fix (firmware) | nothing | small |
| S12 | Route 101 text: remove the unrecorded IR exemption | track docs | safety docs fix | Q-073 | small |
| S13 | Supervised lap: the turnout check names T1 to T4 | motion and dispatch | safety code fix | D-249 work (D-302; Q-073 answered) | small |
| S14 | CSB1 sketch: route 101 and routes 1 to 3 under D-249 | layouts and EX-RAIL | safety code fix (firmware) | Q-073, S11 | medium |
| S15 | Throttle: driving by hand into UNKNOWN blocks | motion and dispatch | safety code fix | nothing (D-296 answered Q-074) | medium |
| S16 | Supervised lap: drivable locos limited to the D-297 allowlist | motion and dispatch | safety code fix | nothing (D-297, D-301) | small |
| C1 | CSB1 port: exclusive open on both lap paths | motion and dispatch | code fix | nothing | small |
| C2 | KITT LINK: mode names in the route help text | KITT LINK | code fix | nothing | small |
| C3 | Beer queue: lock between processes | orders and beer | code fix | nothing | small |
| C4 | Beer queue: load checks, failure paths and simulator order | orders and beer | code fix, tests | C3 | medium |
| C5 | Orders service: delivery time and one week definition | orders and beer | code fix, tests | nothing | medium |
| C6 | EPICAC: nan settings, matching text and tests | EPICAC | code fix, tests | nothing | medium |
| C7 | Deploy: unit-file and desktop-entry checks in CI | deploy | tests | nothing | medium |
| C8 | prog_reader desktop entry: create the log folder | deploy | code fix (autostart) | nothing | small |
| C9 | KITT LINK desktop entry: run-main path and description | deploy | code fix (autostart) | nothing | small |
| C10 | Inventory checker: servo count and sketch pins | inventory | code fix, tests | S6 | small |
| C11 | Dispatch map example: comments that match its use | motion and dispatch | docs fix (dispatch config) | nothing | small |
| D1 | Deploy docs bundle | deploy | docs bundle | S1 | large |
| D2 | Project docs bundle | track docs | docs bundle | nothing | medium |
| D3 | Hardware reference docs bundle | hardware reference | docs bundle | nothing | medium |
| D4 | EPICAC docs bundle | EPICAC | docs bundle | nothing | small |
| D5 | Hardware parts bundle | hardware reference | data bundle, tests | nothing | medium |
| D6 | Inventory data bundle | inventory | data bundle, tests | S7 | medium |
| D7 | Wiring model and wiring docs bundle | hardware reference | data bundle | S5 | medium |
| D8 | Oval layout data bundle | layouts and EX-RAIL | data bundle, tests | S9, C11 | medium |
| B1 | Webapp: own orders and fields, safe writes, request checks | orders and beer | code fix, tests | Q-076 | large |
| B2 | Webapp docs: README and RFID design | orders and beer | docs bundle | Q-076 | small |
| B3 | Beer right-of-way: record what counts as on assignment | orders and beer | code fix | Q-077 | small |
| B4 | MQTT topic helpers: remove the unused ones, check ids | services | code fix, tests | D-209 core-user vote | small |

## Coverage

The five notes list 141 confirmed findings (`orders-beer.md` 35, `deploy.md` 19, `docs.md` 32, `hardware-toml.md` 28, `layouts-exrail.md` 27). The PRs above cover 138. Two pairs are the same finding reported in two notes and are cited together in one PR: `orders-beer.md` 22 with `deploy.md` 6 (D1), and `docs.md` 30 with `hardware-toml.md` 4 (S6). The notes record 0 Unsure and 25 Refuted findings (`orders-beer.md` 10, `deploy.md` 2, `docs.md` 5, `hardware-toml.md` 4, `layouts-exrail.md` 4); none is in a PR.

Left out:

- `orders-beer.md` 28: a note only. It records that no code in `services/` actuates a fridge, lift or elevator; the misleading `RFID_READER_PORT` example is already audit F029.
- `docs.md` 32: a note only. The 5-bit and 6-bit DIP switch texts are both proposals under open Q-044; the docs are aligned when Q-044 is answered.
- `hardware-toml.md` 21: dead code that waits on open Cirkitt PR #89, which adds the reader for `[[drives]]`, `[[loads]]` and `v_in`. Nothing on main changes until #89 merges or closes.
