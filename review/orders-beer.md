# Phase 2 review: Orders and beer

Reviewed at main `ae197b9` on 2026-12-20, Ron's Phase 2 batch 1 workflow, every finding checked by an adversarial checker; read-only.

## Scope

Three review units, 25 files.

- Orders service: `services/orders/__init__.py`, `services/orders/api.py`, `services/orders/models.py`, `services/orders/storage.py`, `webapp/backend/api.py`, `webapp/backend/data/leaderboard_all_time.json`, `webapp/backend/data/leaderboard_weekly.json`, `webapp/backend/data/staff_roster.json`, `webapp/README.md`, `webapp/auth/rfid_integration.md`, `webapp/frontend/dashboard_stub.html`, `tests/unit/test_orders_service.py`, `tests/unit/test_webapp_orders_api.py`, `tests/unit/test_webapp_api.py`.
- Beer queue: `services/pi_services/beer_orders.py`, `tests/unit/test_beer_orders.py`.
- Beer signal and EPICAC: `services/pi_services/beer_signal.py`, `services/pi_services/epicac.py`, `kitt/epicac.toml`, `services/pi_services/loadcell_monitor.py`, `services/pi_services/display_dashboard.py`, `docs/epicac.md`, `tests/unit/test_beer_signal.py`, `tests/unit/test_epicac.py`, plus a grep of `services/` for fridge, lift and elevator code paths.

Partly read: `webapp/frontend/dashboard_stub.html` was read for the order and beer paths only; the rest of the page is static placeholder markup. Read only for connections, and reviewed under the KITT LINK area: `kitt_users.py`, `link_monitor_gui.py`, `throttle_gui.py`, `link_locos.py`, `link_stats.py`. No file in scope was skipped.

## Per file

### services/orders/__init__.py (10 lines)

Purpose: re-exports `OrderService` and `OrderRecord`. Connects: imported whenever `services.orders.api` or `.storage` is imported (`webapp/backend/api.py:43`, `kitt_users.py:707`, `beer_orders.py:508`, `:637`). Safety: none. Bugs, dead code, drift: none. Tests: indirect only.

### services/orders/api.py (103 lines)

Purpose: `OrderService` (create with status `requested`, update status with metadata replace, history newest first, rolling 7-day and all-time delivered counts). Connects: called by `webapp/backend/api.py` (GET /orders, /orders/stats, POST /order, /orders/status), `kitt_users.py:707-710` (KITT LINK order placement) and `beer_orders.py:637-639` (cancel on queue failure). Reads and writes `services/data/orders.db` through `OrderStorage`. No MQTT, no serial. Safety: none; `beer_orders` mirrors queue state into orders.db and never acts on its status. Dead code: none. Drift: `:8` claims to be the single source of truth for order state (finding 19). The `:67` comment about valid transitions was raised and refuted (orders-service-8). Tests: see `test_orders_service.py`.

### services/orders/models.py (90 lines)

Purpose: `ALLOWED_STATUSES`, frozen `OrderRecord` with `to_dict`, `OrderCreateRequest`, `OrderUpdateRequest`. Connects: imported by `api.py` and `storage.py`; `ALLOWED_STATUSES` is the target of `beer_orders.py:91-94` `DB_STATUS`. Safety: none. Dead code: `OrderUpdateRequest` (`:79-90`, finding 29). Tests: `to_dict` and the timestamp format are not tested directly.

### services/orders/storage.py (310 lines)

Purpose: SQLite schema and access: create, `update_order_status` (replaces status and, when given, the whole metadata at `:164-166`), get, list, `delivered_count`, `delivered_count_since`, `rolling_week_start`. Connects: default DB `services/data/orders.db` (`:28`, gitignored). Written by `beer_orders._mirror` (`beer_orders.py:508-517`), read by `kitt_users.read_orders` (`kitt_users.py:325-359`) and `link_stats`. Safety: none. Drift: "delivered since" filters on the creation timestamp (`:248`), finding 17. Tests: no test of metadata replacement, non-dict metadata, corrupt metadata JSON, or two writers on one file.

### webapp/backend/api.py (529 lines)

Purpose: stdlib HTTP server for the dashboard. GET /trains (fixed), /staff, /leaderboard/weekly, /leaderboard/all-time, /orders, /orders/stats; POST /order, /orders/status, /staff, /leaderboard/record. Default bind 127.0.0.1:8080 (`:487`). Connects: `OrderService` on `services/data/orders.db`; writes `webapp/backend/data/*.json`, which `kitt_users.py:68-71`, `:791-803` and `link_stats.py:57` read for KITT LINK totals. Returns `mqtt_topics.ORDER_NEW` as a string and publishes nothing. No deploy unit starts it. Safety: no serial, MQTT, GPIO or motion. GET /trains returns a fixed `idle` (`:102`) that nothing reads (finding 26). Bugs: unauthenticated full metadata and status replace on any order (finding 6), unchecked metadata on POST /order (finding 7), non-atomic JSON writes that lose data after a truncated file (finding 8), weekly board never reset (finding 9), malformed bodies drop the connection (finding 11). Dead code: the module-level `ORDER_SERVICE` fallback (`:300-307`) is unused when started through `main()`; not raised as a finding. Drift: `:174` describes an MQTT topic downstream services listen to; covered by finding 18. Tests: no HTTP route is tested (finding 31).

### webapp/backend/data/leaderboard_all_time.json, leaderboard_weekly.json, staff_roster.json (3 lines each)

Purpose: empty seeds, tracked in git. Connects: written by `api.py:249`, `:275`, `:277`; read by `api.py:110`, `:120`, `:132` and by `kitt_users.py:5-6`, `:69`, `:791-803`. Safety: none. Drift: tracked files that receive real names when the webapp runs (finding 15); "weekly" is never reset (finding 9); README calls them created on demand and the roster authoritative (finding 18). Tests: none directly.

### webapp/README.md (55 lines)

Purpose: webapp design overview. Safety: none. Drift: MQTT publishing and orchestrator reading that do not exist, a live train endpoint that is fixed, an incomplete endpoint list, and authority claims that conflict with `kitt_users.py:5` (finding 18).

### webapp/auth/rfid_integration.md (25 lines)

Purpose: design note for RFID login; not implemented, and the webapp has no authentication. Safety: none. Drift: treats tag IDs as stored credentials beside a password login, against D-005 (finding 16).

### webapp/frontend/dashboard_stub.html (557 lines, order and beer paths only)

Purpose: static dashboard with placeholder sensor, train and switch rows, plus a working order form and leaderboards. Connects: GET/POST /staff, POST /order, POST /leaderboard/record, GET /leaderboard/weekly and /all-time; never calls /orders, /orders/stats or /orders/status. Safety: fixed train, switch and sensor rows with no placeholder label (finding 26). Bugs: the order flow drops the quantity and never completes an order (finding 10). Dead code: Delivery Note input (`:319-321`), under finding 10. Drift: "Kokanee's Consumed: 248" (`:365`) is a fixed number. Tests: none.

### tests/unit/test_orders_service.py (107 lines)

Three tests: create and update, weekly and all-time stats, history order. On Windows `test_stats_weekly_and_all_time` errors in tearDown because the connection opened at `:77` is never closed (finding 30); CI is Linux and passes. Gaps under finding 31.

### tests/unit/test_webapp_orders_api.py (53 lines)

One test, `build_order_service` with a DB override. The docstring promises API helper tests; no route is tested (finding 31).

### tests/unit/test_webapp_api.py (79 lines)

Covers `_load_json` on a missing file and `_update_leaderboard` ordering. Missing: malformed JSON, case-insensitive name merge, `_write_json`, any route.

### services/pi_services/beer_orders.py (911 lines)

Purpose: KITT's beer order queue after placement: nine states, the owner's fridge stock rules (`check_order`), the big-order pause (`big_order_prompt`, `answer_big_order`), special-guest ordering (`service_order`), Orders tab rows, `assigned_trains`, `release_mid_order`, and a simulator (`step`, `run`) standing in for delivery hardware that does not exist.

Connects: uses `kitt_users` file helpers (atomic write, JSONL append, snapshot and put-back, `audit_failed`), `MAX_BEERS`, `DATA_DIR`. Reads and writes `services/data/beer_queue.json` (whole-file atomic write, `:491`), appends `beer_queue_log.jsonl` (`:493`), mirrors status and `delivered_beers` into orders.db (`:504-519`). Callers: `link_monitor_gui.py:2722` (Orders tab and Console, same process), `link_admin.py:380-400`, `throttle_gui.py:1023` (separate process, spawned at `link_monitor_gui.py:1978`; calls `order_for_train`, `release_mid_order` at `:297`, `assigned_trains` at `:405`), `beer_signal.py:81-93` (read only).

Safety-relevant logic: no serial port, no DCC, no MQTT. `assigned_trains` (`:228-234`) decides which beer trains get beer right-of-way priority in `throttle_gui`'s planner (`throttle_gui.py:399-413`, `:449`); an unreadable queue gives an empty set, so every beer train ranks as freight. `release_mid_order` (`:734-761`) acts only with `confirmed=True`, flags the order for attention (beer may be on the train or in the elevator) and drops it from the big-order plan; `throttle_gui` adds the DEBUG-mode and typed CONFIRM checks (`throttle_gui.py:288-295`). `step()` writes `order.train` (`:867`) and has no production caller. D-001, D-215 and D-267 are not touched.

Bugs: latent lost update between processes (finding 1), big-order plan ends early in the simulator model (finding 2), `load()` does not check field types or the plan (finding 3), the double-failure path in `place()` (finding 4), the cancel note loses the requester (finding 5). Dead code: `set_fridge`, `restock` and the simulator have no production caller; raised as dead code and refuted (beer-orders-8), because they are documented API waiting for sensors and hardware. Drift: the "on assignment" definition awaits the owner with no open question (finding 14). Tests: see below and finding 33.

### tests/unit/test_beer_orders.py (591 lines)

Covers the fridge rules, the 24-beer cap, FIFO, log lines, undo on log failure, atomic file and damaged JSON, special-guest ordering, user-driven trains, cancel and release paths, the big-order prompt, the Console order flow, name matching and `assigned_trains`. Does not import on Windows (`kitt_admin` imports `throttle_auth`, which imports `grp`); CI is Linux. `AssignmentTests` sits after `unittest.main()` (finding 32). Gaps under finding 33.

### services/pi_services/beer_signal.py (135 lines)

Purpose: one "beer being ordered" state (unknown, attention, delivering, queued, idle, plus a 3 s new-order overlay) from `beer_queue.json`, and the brightness curves for the blue rows. Connects: reads the queue through `BeerQueue.load()` only; imported by `epicac.py:40`. No writes, no MQTT, no serial. Safety: display only; fails dark on an unreadable or damaged queue (`:89-94`, `:135`). Drift: "three quick pulses" with no repeat rate while the code gives nine over 3 s (finding 20). Raised and refuted: missing file at first poll (beer-signal-epicac-4), unused `STATES` and `WATCHDOG_S` (beer-signal-epicac-11). Tests: see `test_beer_signal.py`.

### services/pi_services/epicac.py (553 lines)

Purpose: counts USB bytes per device group from `/dev/usbmon0` (read-only), turns them into levels 0 to 9, shows a terminal preview, encodes a proposed `E<digits>B<letter>` frame, and shows the blue beer row. Connects: `kitt/epicac.toml`, `/sys/bus/usb/devices`, `/dev/usbmon0` through `link_usbmon`'s restricted opener (`link_usbmon.py:233-237`), and `beer_queue.json` through `beer_signal.Watcher`. Writes to stdout only; the frame is never sent. Nothing imports it. Safety: `load_config` refuses `/dev` paths and non-regular files (`:152-156`); the panel's own board is excluded from counting (`:225-231`). Bugs: `decay_s = nan` passes validation and crashes the preview (finding 12). Drift: control-IN data is not counted although the text says it is (finding 23). Raised and refuted: no guard on `--data-dir` (beer-signal-epicac-3). Tests: see `test_epicac.py`.

### kitt/epicac.toml (81 lines)

Purpose: EPICAC tuning, the blue beer row (8 LEDs) and six groups (csb1, mega, huts, fridge, lift, elevator; the last three have no USB ids yet). Safety: none; the csb1 group matches any CH340, which affects display only and is noted at `:12-13`. Drift: six groups against the eight-row panel in `docs/epicac.md` (finding 21).

### services/pi_services/loadcell_monitor.py (126 lines)

Purpose: scaffold applying `(raw - offset) * scale` to one CLI value and logging it with a topic name. No hardware, no MQTT client, no files. Imported by nothing; `calibrate` (`:77-83`) is never called. Drift: the documented script run fails on the `services` import (finding 22). Raised and refuted: the `"loadcell"` order_id in the topic (beer-signal-epicac-8, already F139), the module as dead code (beer-signal-epicac-11). Tests: none.

### services/pi_services/display_dashboard.py (233 lines)

Purpose: scaffold printing random fridge temperature, humidity and lift state as JSON payloads. No MQTT client, no serial, no files. Imported by nothing. Safety: no actuation; nothing consumes the random lift and fridge values. Drift: the documented script run fails (finding 22). Raised and refuted: undocumented `kitt/lift/state` topic and missing simulated marker (beer-signal-epicac-9, already F060). Tests: none (F132).

### docs/epicac.md (301 lines)

Purpose: EPICAC design notes: usbmon source, level and blink rules, board options, costs, proposed frame, open owner decisions, the blue beer row and the enclosure panel. Safety: section 3.3 and decision 1 still offer Pi GPIO, which D-267 closed (finding 13). Section 3.2 item 1 follows D-002. Drift: pulse count (finding 20), 8 rows against 6 groups (finding 21), control-IN counting (finding 23), cost format (finding 24). Raised and refuted: 3 s against 5 s watchdog (beer-signal-epicac-6).

### tests/unit/test_beer_signal.py (123 lines)

Covers state precedence, damaged JSON and wrong-typed fields giving unknown, the new-order window, that `poll` never writes, the light curves and the frame letter, plus KITT LINK's static viewer rules. Does not run on Windows (`test_link_monitor` imports `fcntl` through `dccex_serial`). The `:93` comment describes the first second only. Gaps under finding 35.

### tests/unit/test_epicac.py (293 lines)

Covers config load and refusal, device mapping, `/sys` scan, byte counting, drain, the read-only opener, levels, panel, frame, the CLI opening no `/dev` path, and static import rules. The CLI test reads the real queue file (finding 34). Gaps under finding 35.

## Findings for later PRs

No finding of kind safety was confirmed. Findings 1, 13 and 14 touch right-of-way priority or a hardware rule and are listed first in their groups.

Bugs

1. bug, `services/pi_services/beer_orders.py:485-496`; `throttle_gui.py:297`. Latent today: `beer_queue.json` is changed by read-modify-write with no lock between processes, and the undo after a failed log write restores a snapshot taken before any other process's change (`:490`, `:495`). The only cross-process write that can succeed on main is `throttle_gui`'s `release_mid_order`, which needs an order with a train, and only the simulator's `step()` creates one (`:867`); the lost update becomes reachable once delivery is built or a demo runs on the live data folder. A lost release would restore the train's beer priority (`throttle_gui.py:449`).
2. bug, `services/pi_services/beer_orders.py:843-850`, `:377`. In the simulator model, a paused big order's plan ends and the big order resumes as soon as a serve-first order leaves QUEUED for WAITING_RESTOCK, before any restock. After the restock the big order is served ahead of the serve-first order that was part-way through, against `:37-39`.
3. bug, `services/pi_services/beer_orders.py:203-209`, `:462-476`. `load()` checks the stock type but not order field types or the plan. A damaged or hand-edited file loads and later raises AttributeError or TypeError outside `QueueError` (the Orders tab calls `bo.rows` unguarded, `link_monitor_gui.py:1139`), or a string train id silently drops out of `assigned_trains`. A TypeError in `add` also escapes `place()`'s `except (ku.UserError, OSError)` (`:635`) and leaves an orders.db record `requested` that is never queued.
4. bug, `services/pi_services/beer_orders.py:493-496`, `:633-643`. When the log append and the undo both fail, the order stays QUEUED in `beer_queue.json`, but `place()` cancels its orders.db record and reports it was not queued. Needs two disk failures.
5. bug, `services/pi_services/beer_orders.py:672`, `:681-686`, `:880`. A cancel finished by a dispense overwrites the "cancel asked by" note with the stepper's name. The release path keeps the requester (`:746-749`); the log keeps it too. Simulator path only.
6. bug, `webapp/backend/api.py:189-225`; `services/orders/storage.py:164-166`. POST /orders/status lets any client that can reach the web server (local processes with the default 127.0.0.1 bind at `api.py:487`; the LAN if started with another `--host`) replace the whole metadata and set any status on any order, including KITT LINK beer orders. That erases the `beers` count `kitt_users.py:351-358` reads, and orders.db then disagrees with `beer_queue.json`.
7. bug, `webapp/backend/api.py:167-173`. POST /order stores client metadata unchecked, so a hand-made request can claim `beers` and `source` and be counted as KITT LINK beers by `kitt_users.py:355-358`, with no cap and outside the beer queue. The dashboard itself never sends metadata.
8. bug (checker, missed), `webapp/backend/api.py:402-422`, `:426-454`. Leaderboard and roster writes truncate and write in place (`:422`) with no temp file and rename. After a crash or power loss mid-write, `_load_json` returns the empty default on JSONDecodeError (`:412-414`) and the next POST writes a file holding one entry, losing every earlier count or name without an error. `kitt_users.py` and `beer_orders.py` already use atomic writes.
9. bug, `webapp/backend/api.py:274-277`. The weekly leaderboard is never reset (no other writer), so it always equals the all-time board, and `kitt_users.py:791-799` adds it to every user's "this week" total. Also recorded earlier as F159.
10. bug, `webapp/frontend/dashboard_stub.html:501-548`. The dashboard order flow drops the quantity before it reaches orders.db (`:516` sends `quantity`, `api.py:167-173` reads only `user` and `metadata`) and never completes the order. Web orders stay `requested`, /orders/stats never counts them, and they never enter the beer queue. "Confirm Delivery" writes beers to the leaderboards on a button press with no link to the order. The Delivery Note input (`:321`) is never sent.
11. bug, `webapp/backend/api.py:367-383`, `:167`, `:195`, `:231`, `:259`. A non-object JSON body, a non-UTF-8 body or a non-numeric Content-Length raises inside the handler. The connection is dropped with no HTTP response; the server keeps running.
12. bug, `services/pi_services/epicac.py:129-133`, `:355`, `:372`, `:545`. `decay_s = nan` passes the check at `:132`; `Meter.rate` returns nan and `level_for_rate` raises ValueError on the first `--preview` tick with traffic, giving a traceback against `:167-169`. `quiet_after_s = nan` does not crash; it stops a group from ever going quiet (`:358`). Display only.

Doc drift

13. drift, `docs/epicac.md:145-153`, `:180`. The EPICAC design still offers driving lights from the Pi GPIO header (directly or by SPI to 74HC595 chips) and lists "or Pi GPIO" as an open owner choice. D-267 (`decisions.md:122`) closed that: nothing is wired to the Pi header.
14. drift, `services/pi_services/beer_orders.py:228-234`. The definition of a beer train "on assignment", which sets beer right-of-way priority (`throttle_gui.py:400-413`, `:449`), is marked as awaiting the owner's confirmation. It is recorded only as unproven M-11 (`decisions.md:186`), and `questions.md` has no question on it. Right-of-way ranking only, not D-001 occupancy.
15. drift, `webapp/backend/api.py:239-249`, `:426-452`. The webapp writes real names into git-tracked files (`webapp/backend/data/staff_roster.json`, `leaderboard_*.json`), so running it leaves names that a routine commit would publish. Against the intent of D-005 and `CLAUDE.md:71-76`, though the rule's text names only `services/data/`.
16. drift, `webapp/auth/rfid_integration.md:11`, `:14`, `:18`. The RFID design treats tag IDs as stored credentials beside a password login, which conflicts with "no credentials anywhere" and "KITT stores no password" (D-005, `CLAUDE.md:75-76`).
17. drift, `services/orders/storage.py:239-256`, `:303-310`. `weekly_delivered` counts orders created in the last 7 days that are now delivered; no delivery time is stored, so an older order delivered today is not counted. The service (rolling 7 days), KITT LINK (Monday 00:00 local, `kitt_users.py:38-39`) and the web board (never reset) use three week definitions.
18. drift, `webapp/README.md:11`, `:19-21`, `:26`, `:33`, `:42-43`. The README says the backend publishes an MQTT order topic the orchestrator reads (it only returns the topic string, `api.py:179`, while `train_orchestrator.py:88` subscribes), that train status is exposed (`/trains` is fixed, `api.py:102`), omits GET /orders, GET /orders/stats and POST /orders/status, calls the tracked data files created on demand, and calls `staff_roster.json` authoritative against `kitt_users.py:5`.
19. drift, `services/orders/api.py:8`. Claims to be the single source of truth for order state; `beer_orders.py:9-11` keeps queue and delivery state in `beer_queue.json` and maps nine queue states onto four DB statuses (`:91-94`).
20. drift, `services/pi_services/beer_signal.py:21`, `:44`, `:118-124`; `docs/epicac.md:208`, `:223`. On a whole-row beer row the new-order effect is a burst of three pulses repeated every second for 3 s (nine pulses). The text says "three quick pulses" with no repeat rate, so a board sketch written from the docs may differ from the Pi preview.
21. drift, `docs/epicac.md:168-170`, `:265-278`; `kitt/epicac.toml:35-81`. The panel layout has 8 activity rows "in kitt/epicac.toml's group order", the data file has 6 groups, and the proposed handshake refuses a group-count mismatch. Fix by adding two empty groups or stating the READY check per configured group. Nothing is built.
22. drift, `services/README.md:59-62`; `docs/DEPLOYMENT_READINESS.md:196-198`. Every "Running Locally" command (`train_orchestrator`, `sensor_gateway`, `loadcell_monitor`, `display_dashboard`) fails with `ModuleNotFoundError: No module named 'services'`. The working form is `python -m services.pi_services.<name>`.
23. drift, `services/pi_services/epicac.py:245-252`; `docs/epicac.md:32-34`. The text says a control request counts its setup packet plus any data; only OUT data on the submit record is counted, and control-IN data is never counted (`test_epicac.py:155`). The text should say OUT data.
24. drift, `docs/epicac.md:155-163`. The cost table writes "$30-45" with no currency on each amount (only the heading says CAD). D-247 asks for "$30 to $45 CAD". Format only.

Notes

25. note, `webapp/backend/api.py:263-269`; `webapp/frontend/dashboard_stub.html:317`. Web orders and /leaderboard/record have no upper limit on beers; KITT LINK enforces 1 to 24 per order (`kitt_users.py:77`, `:704`). M-11 is unproven (`decisions.md:186`). If the webapp stays, matching KITT LINK is a consistency fix.
26. note, `webapp/frontend/dashboard_stub.html:252-253`, `:286-287`, `:292-293`; `webapp/backend/api.py:102`. The dashboard and GET /trains show fixed train, switch and sensor states that look live and have no placeholder label. Nothing on main reads them for a decision, but they must never be used as state (D-001).
27. note, `services/pi_services/throttle_gui.py:1023`. The comment calls `throttle_gui`'s `BeerQueue` read only, but `:297` calls `release_mid_order`, which writes `beer_queue.json`, the log and orders.db. Outside this area; it is the second writer in finding 1.
28. note, `services/pi_services/.env.example:16-19`. No code in `services/` actuates a fridge, lift or elevator. The related settings are unused examples; `RFID_READER_PORT=/dev/ttyUSB0` names the EX-CSB1's port (already F029). Other `services/` matches (`link_admin.py:399`, `occupancy.py:1265`, `throttle_gui.py:285` and the queue and inventory modules) are text or queue logic only.

Dead code

29. dead-code, `services/orders/models.py:79-90`. `OrderUpdateRequest` is defined and used nowhere. The Delivery Note input (`dashboard_stub.html:321`) is likewise never read (finding 10).

Test gaps

30. test-gap, `tests/unit/test_orders_service.py:77-81`. The test leaves a SQLite connection open (the `sqlite3` context manager commits but does not close), so on Windows tearDown fails with WinError 32. CI runs on ubuntu-latest and passes.
31. test-gap, `tests/unit/test_webapp_orders_api.py:30-46`; `tests/unit/test_webapp_api.py`. No test exercises any HTTP route, `_read_json` or the static path guard (`api.py:310-364`), so findings 6, 7, 9 and 11 are untested. `test_orders_service.py` has no test for an invalid status, a missing order, or metadata replacement.
32. test-gap, `tests/unit/test_beer_orders.py:575-591`. `AssignmentTests` is defined after `unittest.main()`, so it does not run when the file is executed directly. CI discovery runs it.
33. test-gap, `tests/unit/test_beer_orders.py`. No test for wrong-typed order fields or plan (`beer_orders.py:204-209`, `:471`), `place()`'s recorded-but-not-queued path and the failed undo (`:633-643`, `:493-496`), `_mirror` problems (`:512-519`), `set_fridge` clearing declined answers (`:786-787`), cancel of WAITING_RESTOCK, PARTIAL or RELEASED orders (`:659-679`), a serve-first order running out during a plan (`:843-850`), or the requester kept on a cancel finished by a dispense (`:880-881`; `test_beer_orders.py:360` checks only the train).
34. test-gap, `tests/unit/test_epicac.py:247-253`. The CLI test runs `--preview` without `--data-dir`, so on the Pi it reads the private `services/data/beer_queue.json` (D-005), against the isolation practice at `test_beer_signal.py:3`. The result does not depend on that data. The read goes through `Path.read_text`, which the `builtins.open` guard at `:231-235` does not intercept.
35. test-gap, `tests/unit/test_epicac.py:71-256`; `tests/unit/test_beer_signal.py`. No test for nan or inf in `[activity]`, a non-EAGAIN read error (`epicac.py:304-309`), InterruptedError, `usb_port` matching, `beer_row` leds above 64, more than `MAX_GROUPS` groups, the `status_text` multi-match note, the CANCEL_PENDING, IN_PROGRESS, WAITING_RESTOCK and PARTIAL state mappings, new overriding attention, or `render_beer_row` with `whole_row=True`.

## Unsure

None. Every finding received a verdict.

## Refuted

- orders-service-8: the `services/orders/api.py:67` comment says "Reject unknown statuses", which `:68` does; no caller or document claims transition rules, and the queue mirror relies on free status writes.
- beer-orders-5: the docstring makes `beer_queue.json` KITT's queue record and orders.db a mirror (`beer_orders.py:9-12`, `:504-519`); no client calls POST /orders/status. The unauthenticated route is finding 6.
- beer-orders-7: the user-driven rule applies when a train is chosen (`:857`); taking a train off an order for a person is the `release_mid_order` path.
- beer-orders-8: `set_fridge`, `restock` and the simulator are documented API waiting for sensors and delivery hardware (`:28-29`, `:55-56`), not dead code.
- beer-signal-epicac-3: `--data-dir` names a directory and `BeerQueue` appends a fixed file name, so a mistaken argument cannot open a tty; only a deliberately planted symlink could, and that would affect every `BeerQueue` reader.
- beer-signal-epicac-4: a missing queue file is an empty queue by design (`test_beer_signal.py:31`), the file appears with the first order, and idle and unknown both show the row off.
- beer-signal-epicac-6: the 3 s blackout is EPICAC's own whole-board rule and the 5 s watchdog is for other receivers of the letter; on EPICAC the 3 s rule applies first. Redundant, not contradictory.
- beer-signal-epicac-8: `loadcell_monitor.py:71-72` is a labelled placeholder that is only logged; already F139.
- beer-signal-epicac-9: the module labels itself a scaffold that simulates (`display_dashboard.py:4`, `:8`); already F060.
- beer-signal-epicac-11: the two scaffolds are documented CLI entry points, and `STATES` and `WATCHDOG_S` are public protocol constants; their state is already in the CIRKITT audit.

Owner questions dropped by the checker: RFID tag storage (D-005 already answers it), the web 24-beer limit (depends on the webapp question; M-11 is already recorded), orders.db against the beer queue as authority (a design fix a PR can propose), and EPICAC 6 or 8 panel rows (already open as `docs/epicac.md` section 6 item 3; finding 21 can be fixed without the owner).

## Questions for the owner

- Is the standalone webapp (`webapp/backend/api.py` and `dashboard_stub.html`) still part of KITT now that KITT LINK places orders and keeps the user registry? If yes, which is authoritative for users and leaderboards (`staff_roster.json` and the web boards, or `kitt_users.json`), and should the web endpoints that write orders.db (/order, /orders/status) be limited to their own orders and fields? If no, removing it needs the core-user vote (D-209). Why: findings 6, 7, 8, 9, 10, 15, 16 and 18 all come from two order and user systems sharing orders.db and the web JSON files; the answer settles them together.
- Which beer trains count as "on a delivery assignment" and get beer right-of-way priority: only a train working on an open order (in progress, dispensing, cancel pending), as the code does now, so that a train parked at the siding waiting for a restock or released mid-order ranks as freight? Or should a train waiting for a restock keep beer priority? Why: `beer_orders.py:230-232` asks for the owner's confirmation, only unproven M-11 records it, and it sets right-of-way ranking in `throttle_gui` (finding 14). Not a D-001 occupancy rule, so not marked SAFETY.
