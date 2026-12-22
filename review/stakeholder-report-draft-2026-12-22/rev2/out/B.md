## B. The software: KITT LINK, Cirkitt and the KITT codebase (D-564)

**Basis.** `main` at `01e24ed`, the merge of PR #92, merged at 20:46:39 UTC (13:46 Vancouver, UTC-7; D-570), read from a read-only copy of the tree. The previous `main`, `8f52c19` (08:29 UTC, 01:29 Vancouver; D-562), is the commit Phase 5 step 5 ran its checks on; #92 added `cirkitt_dcc.py` and its tests and changed only Cirkitt's scope view, its tab and two documents, so step 5's results on `8f52c19` still describe the checks on `01e24ed` (step 5's #92 row: "Same as main", `system-review.md:3807`). Decisions read to D-571; the check of draft 2 also read D-572 (#245 approved). Coordination branch at `acac136` for the first draft; draft 2 re-read the review records and `handoff/ron.md` at coordination `a380ef0`. GitHub pull request (PR) states read at 21:05 UTC (14:05 Vancouver, UTC-7); #93's state is from Ron XVIII's round 2 record at 21:30 UTC (14:30 Vancouver, UTC-7) (`review/pr93-245-review-2026-12-22.md:55-63`), and the ready order is Bassam II's list in `handoff/ron.md:127`. Phase 5 step 5, "KITT LINK as the tool" (`system-review.md:3618-4075`), is the main source for KITT LINK and Cirkitt; its findings are P5-501 to P5-514. Nothing was run on a Pi and nothing was powered: the power ban stands (D-215 as amended by D-451). Code was read, not run, except where a run is cited (the Cirkitt runs in B.5 were made by step 5 on Windows with stub modules).

**Who this is for.** Mechanical and electrical engineers who can read code but have not worked on industry software (D-564). Each software term is defined where the text needs it and once in the glossary at the end of this report. File references are given as `path:line` on `main` at `01e24ed` unless another place is named.

**Future expansion (D-569).** The owner asked that every proposal and every piece of Ron's advice in the report be checked for how easily the full-size layout can grow beyond the 14-turnout build-out of D-554 (more track, turnouts, districts, stations and BOS units, D-501 (2)). Safety rules and D-527 still come first (D-569). Every option table, proposal, recommendation and piece of Ron's advice in this section has an "Expansion (D-569)." line that gives the result and its reason, and says whether the advice changes. For the software, growth means the number of blocks, turnouts, districts, nodes and Pi links the code assumes, the id ranges it accepts, and whether the layout is described by data or by code; the limits found on `main` are listed in one table at the end of B.8.

**Use in the O&M manual.** D-564 asks for parts of this section to be reusable in the train's operation and maintenance (O&M) manual, one manual for the test oval and the full-size layout (Ron's reading, to confirm with the owner). Each chapter below is marked:
- **O&M: shared** for text that applies to both layouts as written;
- **O&M: shared, update at full size** for text that is true today for the test oval and needs a full-size section later;
- **Report only** for status, open PRs and open questions, which go out of date.

The repository already has a test oval O&M folder, `docs/om/` (products, installation, commissioning, maintenance, full layout, the 2026-12-15 incident; `docs/om/README.md:1-21`). The software chapters here would sit beside those pages. Its full-layout notes describe "a loop of about 100 ft" (`docs/om/README.md:4-5`), which predates D-523 (about 237 ft of main); they need updating when the shared O&M is written.

### B.1 The software in brief

**O&M: shared.**

1. KITT's software is one Git repository, `Kokanee-Integrated-Transport-Team/KITT`. Its branch `main` is the version to be installed on the replacement Pi (approved, D-401, not yet in service); the Pi used before the fault was lost (`CLAUDE.md:110-112`). Most of it is Python that runs on a Raspberry Pi 5; two sketches run on boards: the EX-RAIL sketch on the EX-CSB1 command station and the `kitt_mega` sketch on the hut 0 Arduino Mega (B.2).
2. The EX-CSB1 is the only authority for track power and train motion (D-001; `CLAUDE.md:18-21`). Pi programs decide whether an action is allowed and send commands through one program per serial port. Nothing on the Pi is a stop for people: every stop that protects people must work with the Pi off (D-509; `CLAUDE.md:75`). None of those stops is built yet (B.3.4).
3. KITT LINK is the program the operator looks at. On `main` it is a window that shows what the boards say, places beer orders, keeps users and totals, and starts and stops the supervised lap. It never opens a serial port, and it is labelled "NOT A SAFETY DEVICE" (`services/pi_services/link_monitor.py:70`). Every remote session is view only (D-497) (B.4).
4. Cirkitt is the wiring design and check tool inside KITT LINK and on the command line. Its results are advice only (D-229). Today it reads the pre-fault single-CSB1 test track, so it cannot check the decided test oval (P5-511) or the physical connection checks of D-527 (P5-512) (B.5).
5. Every change to `main` goes through a PR, automatic tests, Ron's review, the owner's approval of the exact commit, and a merge queue that tests the change against the newest `main` (B.6). The latest change, PR #92, merged this way at 20:46:39 UTC (D-565, D-570).
6. Several programs that operation depends on are not built: the nine Phase 2 KITT LINK safety fixes (P5-503), turnout-aware occupancy (D-567 JQ-5 (a)), the operator's written day and the last-known snapshot (P5-505), the views of the new links (P5-506, P5-507), the CAN reader, the machine link owners and the standing CSB1 writer (B.8).

### B.2 Map of the repository

**O&M: shared** (the folder roles); **Report only** (the counts).

Figure B1 shows the repository's top folders.

![Figure B1. The KITT repository on main at 01e24ed: top folders, what each contains, and where it runs](fig/B1-repository-map.svg)

*Figure B1. The KITT repository on main at 01e24ed: top folders, what each contains, and where it runs. File: fig/B1-repository-map.svg.*

A repository is a folder tree under version control: every change is recorded as a commit with an author, a time and a message, and can be traced and reversed. A branch is a named line of commits. `main` is the branch that is to be installed on the replacement Pi. Ron's records live on a separate branch, `coordination`, which shares no history with `main` and is never merged into it (`CLAUDE.md`, "Working alongside other sessions").

| Folder on `main` | What it contains | Where it runs | O&M use |
|---|---|---|---|
| `services/pi_services/` | Every Pi program: KITT LINK (22 `link_*.py` modules, including `link_monitor.py` and `link_monitor_gui.py`; `kitt_admin.py`, `remote_session.py`); the serial port owners and runs (`dccex_serial.py`, `mega_feed.py`, `supervised_lap.py`, `supervised_drive.py`, `drive_guardian.py`, `lap_scheduler.py`, `prog_reader.py`); occupancy and planning, all dry run (`occupancy.py`, `link_occupancy.py`, `right_of_way.py`, `dispatcher.py`, `dispatch_map.py`, `table_routing.py`); the Throttle window, dry run (`throttle_gui.py`, `throttle_modes.py`, `throttle_auth.py`, `admin_token.py`); orders and records (`beer_orders.py`, `kitt_users.py`, `kitt_backup.py`, `kitt_mute.py`, `kitt_inventory.py`); light logic (`block_lights.py`, `beer_signal.py`, `power_lamp.py`, `pi_temp_bar.py`, `epicac.py`); Cirkitt (17 `cirkitt_*.py` modules); scaffolds (`train_orchestrator.py`, `sensor_gateway.py`, `loadcell_monitor.py`, `display_dashboard.py`) | Raspberry Pi, Python 3.11, standard library only (`CLAUDE.md`, "Code rules") | Program list and start-up |
| `services/orders/`, `services/utils/`, `services/dispatch/` | An order service scaffold (SQLite); `kitt_time.py` (every recorded time in UTC, D-358); MQTT topic names; an example dispatch map | Pi | Time convention |
| `kitt/` | `ex-csb1/myAutomation.ino` and `myConfig.h`, the EX-RAIL sketch for the command station; `layouts/oval-4x8/` (test oval plan, `map.toml`, `diagram.toml`, `occupancy.toml`, signals, and a candidate sketch that is not flashed, `kitt/layouts/oval-4x8/myAutomation.ino:1-5`); loco roster; routes | The sketch runs on the EX-CSB1; the rest is configuration read on the Pi | Layout data, flashing record |
| `firmware/` | `arduino/kitt_mega/kitt_mega.ino`, the hut 0 Mega sketch (BD20 `OCC` lines, RFID `TAG` lines, track power lamp, Pi temperature bar; `firmware/arduino/kitt_mega/README.md:1-12`); bench sketches; older one-job sketches; `elevator_controller`, `fridge_controller`, `lift_controller`, `rfid_reader`, which are MicroPython placeholders in `.ino` files (`firmware/elevator_controller/elevator_controller.ino:1-5`) | Microcontroller boards | Firmware register |
| `hardware/` | `wiring/kitt-system.toml` (the one system model: devices, power and logic links), `wiring/test-track.toml` (wiring level), `wiring/inventory.toml` (every device and its stage); `parts/` (19 part files with pins, pin types and voltage limits); `bom/parts.csv` | Data, read by KITT LINK's System tab and by Cirkitt | Wiring record, parts list |
| `tests/` | 62 `test_*.py` files with about 1,950 test functions (1,954 `def test_` lines at `01e24ed`; 61 files and 1,941 lines at `8f52c19` before #92); `integration/sim_train_run.py` | Any PC and GitHub CI; never real hardware (`CLAUDE.md`, "Code rules") | How to check an installation |
| `.github/workflows/ci.yml` | One job, `tests`, on every push, PR and merge queue group | GitHub's servers | Not needed |
| `deploy/` | `install.sh`; `link-monitor/run-link-monitor.sh` (starts KITT LINK) and desktop icons; `systemd/user/kitt-mega-feed.service` (starts `mega_feed`); four system units that are placeholders (their `ExecStart` lines are comments, for example `deploy/systemd/system/kitt-orchestrator.service`); `udev/99-kitt-devices.rules`, examples only | Install files for the Pi | Installation chapter |
| `docs/` | Design and operating documents (28 pages at the top level), including `SAFETY.md`, `permission-modes.md`, `link-monitor.md`, `supervised-drive.md`, `cirkitt-designer.md`; `docs/om/` (test oval O&M pages); `docs/cirkitt/` (Cirkitt scope, accepted by D-229) | Read by people | Source text |
| `webapp/backend/data/` | Leaderboard and staff roster JSON; no server code | Read by KITT LINK's Statistics and Users & totals tabs | None |
| Root | `CLAUDE.md` (the rules every session follows), `README.md`, `CONTRIBUTING.md`, `LICENSE`, `requirements.txt` (optional extras only), `.gitignore`; `_codeql_detected_source_root`, a link left by GitHub's code scanning (CodeQL), not used by KITT | | Rules chapter |
| `services/data/` (not in git) | Users, orders, admin audit log, backups, lap logs, KITT LINK's log, `occupancy_report.json`, `occupancy_halt.json`, `roster_overrides.json` | On the Pi only; listed in `.gitignore` (`CLAUDE.md`, "Private data") | Backup and restore |

Easy to misread in the tree:
- `docs/ARCHITECTURE.md` and `firmware/README.md` describe an MQTT message bus and MicroPython station controllers. No MQTT service runs on `main`, and the files they describe are scaffolds: `services/pi_services/train_orchestrator.py`, `sensor_gateway.py`, `loadcell_monitor.py` and `display_dashboard.py` (127 to 234 lines each) are placeholder classes that log or print what they would do; none imports a serial or network module, so they send nothing (for example `train_orchestrator.py:1-12`, "Placeholder CLI service"). The system units are placeholders. The decided design links the stations by USB serial through Rev H J5 (D-333, D-545), not MQTT. The Rev H station firmware is not on `main`; the elevator firmware in PR #189 targets Rev G and has open SAFETY findings (P5-13).
- The EX-RAIL sketch on the CSB1 is `kitt/ex-csb1/myAutomation.ino`. The file of the same name under `kitt/layouts/oval-4x8/` is a candidate and is not flashed.
- The replacement CSB1 boards are not yet flashed with the KITT configuration (D-553 (2)).

### B.3 The runtime picture

**O&M: shared, update at full size.**

Figure B2 shows the runtime picture.

![Figure B2. Runtime picture: the programs on the Pi, the boards, how they talk, and the stops that must not depend on the Pi](fig/B2-runtime.svg)

*Figure B2. Runtime picture: the programs on the Pi, the boards, how they talk, and the stops that must not depend on the Pi. File: fig/B2-runtime.svg.*

A more detailed view of KITT LINK's parts is on the coordination branch: `review/phase5-steps-3-5/step5-kitt-link-roles.svg`.

#### B.3.1 What runs where

A *process* is one running program. A *service* is a process the operating system starts and restarts by itself (here through systemd, the Pi's service manager). The table lists every process on `main` that touches the layout or its data.

| Process | Runs on | Started by | Owns | Reads | Writes or sends |
|---|---|---|---|---|---|
| KITT LINK viewer (`link_monitor --gui`) | Pi | The desktop icon (`deploy/link-monitor/run-link-monitor.sh`) | No serial port | Tap datagrams, usbmon copy of the CSB1's USB traffic, wiring and layout files, `services/data` | `occupancy_report.json`, `occupancy_halt.json`, `roster_overrides.json`, orders, its log; start, stop and MUTE requests to the lap |
| Supervised lap or drive (`lap_scheduler supervised`, with `--drive` for the drive) | Pi | A person, from a terminal or KITT LINK's Test & routes tab (developer mode) | The CSB1 port, `/dev/ttyUSB0`, while it runs (B.3.3) | Routes, the sketch, the person's typed answers | Allowlisted DCC-EX commands to the CSB1; tap datagrams; lamp letters |
| `drive_guardian.py` | Pi | The drive | The drive's port lock, passed to it | The drive's state | The stop sequence if the drive dies (`drive_guardian.py:1-10`) |
| `mega_feed` | Pi | systemd user service (`deploy/systemd/user/kitt-mega-feed.service`) | The Mega port, `/dev/ttyACM0` | The Mega's `OCC`, `TAG` and `READY` lines | Tap datagrams; only lamp letters, `?` and temperature bar letters to the Mega (`mega_feed.py:1-15`) |
| `prog_reader.py` | Pi | Its own desktop icon (`deploy/link-monitor/kitt-prog-reader.desktop`) or a person | Borrows the CSB1 port for about 1 s, only when it is free (`CLAUDE.md`, "Serial ports") | The loco address on the programming track | Nothing else |
| Throttle window (`throttle_gui.py`) | Pi | KITT LINK | Nothing | `occupancy_report.json`, the HALT and `roster_overrides.json` (D-325; `throttle_gui.py:494`) | Nothing: DRY RUN, opens no port (`throttle_gui.py:3`) |
| Block light logic (`block_lights.py`) | Pi | A person, from the command line; no service unit on `main` starts it | Nothing | `occupancy_report.json` through `link_occupancy.read_report` (`block_lights.py:24-27`, `:199`) | Prints what the block lights would show and the line it would give the Mega; "Opens no port" (`block_lights.py:298`, `:312-313`) |
| EX-RAIL sketch | EX-CSB1 command station | Power-on | Track power, DCC signal, turnouts | Commands from its port owner | DCC to the rails; status lines to the Pi |
| `kitt_mega` sketch | Hut 0 Arduino Mega 2560 | Power-on | BD20 input, RFID reader, lamps | BD20 output, RFID serial | `OCC`, `TAG`, `READY` lines to the Pi |

Planned processes, not on `main`: a CAN reader on `can0` in listen-only mode (D-400; P5-115); link owners for each Rev H machine and BOS-1, each with a written link spec (D-545; P5-102); a standing CSB1 writer that refreshes the Pi-alive expiry and the lined latches (D-441, D-400; P5-103); the delivery run service (`docs/beer-delivery-runs.md`); an armed dispatcher (safe-start step 6, P5-505).

#### B.3.2 How the programs talk

| Path | What it is | Direction and rules | Where |
|---|---|---|---|
| USB serial port | A byte stream over USB to one board (`/dev/ttyUSB0` for the CSB1, `/dev/ttyACM0` for the Mega; 115200 baud) | One owner at a time. Opening a port can reset the board, so nothing opens one casually (`CLAUDE.md`, "Serial ports") | `dccex_serial.py:218-240`; `mega_feed.py:112` |
| Tap datagram | One small JSON message per serial line, sent by the port owner to the socket `kitt-link.sock` | Port owner to KITT LINK only. The sender never waits and never fails because of it; if nobody listens the message is dropped (`link_tap.py:8-12`) | `link_tap.py` |
| usbmon | The Linux kernel's passive copy of USB traffic | Read only; lets KITT LINK see the CSB1 traffic of any program that has the port, JMRI's DecoderPro included | `link_usbmon.py` |
| Lap control socket | `kitt-lap-control.sock`: MUTE on or off, from KITT LINK to a running lap | Nothing else is read from it; the lap sends the mute function through its own allowlist (D-318; `kitt_mute.py:10-18`) | `kitt_mute.py` |
| Lamp socket | Lamp letters from the lap to `mega_feed` | One client at a time; anything else is dropped (`mega_feed.py:11-15`) | `power_lamp.py:133` |
| Signals | STOP LAP sends SIGINT, the same signal as Ctrl-C, to each running supervised lap; closing KITT LINK sends a lap in its terminal SIGHUP, which runs the stop sequence | Allowed in every mode, remote included (D-495) | `link_debug.py:138-150`; `link_monitor_gui.py:4414`; `supervised_lap.py:616` |
| Shared files | `occupancy_report.json` (rewritten at least every 2 s), `occupancy_halt.json`, `roster_overrides.json`, orders | Written by KITT LINK. `occupancy_report.json` and `occupancy_halt.json` are read by the Throttle window, and the report also by the block light logic (`block_lights.py`); `roster_overrides.json` is read by the Throttle window (D-325, which names it a configuration file of the drive side). No lap or drive module reads these files. A report older than 10 s, from another boot, or without its time stamps makes every block UNKNOWN | `link_occupancy.py:58-66`, `:122-145` |

#### B.3.3 Serial ports: one owner each

**O&M: shared.**

Only one program may have a board's serial port open. The rule exists because two writers on one port can interleave commands, and because opening a port can reset the board (`CLAUDE.md`, "Serial ports: one owner each").

| Board | Port | Normal owner | How the lock works |
|---|---|---|---|
| EX-CSB1 command station | `/dev/ttyUSB0` | The program running: a KITT lap or drive, the dispatcher (dry run on `main`), or JMRI for programming only. `prog_reader` borrows it for about 1 s only when it is free | `flock`, an advisory lock other KITT programs respect. The supervised drive and `prog_reader` also set `TIOCEXCL`, an exclusive mode that makes any other program's open fail (`dccex_serial.py:224-228`; `supervised_drive.py:1440`; `prog_reader.py:254`). The supervised lap and the dispatcher take `flock` only (`lap_scheduler.py:384-386`, `:788-791`; `dccex_serial.py:175`, `:353-354`: exclusive mode is off by default) |
| Hut 0 Arduino Mega | `/dev/ttyACM0` | `mega_feed` | `flock` (`mega_feed.py:112`) |

KITT LINK reads both links only through the owners' taps and usbmon. A new feature that needs a port it does not own must be off by default (`CLAUDE.md`, "Serial ports").

Limits of the port model (open; the first was found in the check of this section and has no finding id yet):
- During a supervised lap, a program that does not use `flock` (a browser's Web Serial, which the comment at `dccex_serial.py:226-227` names; whether JMRI DecoderPro uses `flock` is UNVERIFIED) can still open the CSB1 port, and two writers can then interleave commands. Only the supervised drive and `prog_reader` set the exclusive mode. `CLAUDE.md:86` says owners hold "`flock`, plus `TIOCEXCL` on the CSB1", which overstates the lap and dispatcher; the wording needs correcting, or the lap needs to open the port in exclusive mode (B.8).
- The kernel names `ttyUSB0` and `ttyACM0` can swap on a replug, and both CSB1 boards share one USB id. D-545 requires a fixed name under `/dev/kitt` for every KITT USB device and an identity check before the first write. The udev rules on `main` are examples only (`deploy/udev/99-kitt-devices.rules:8`). Not built.
- Between runs no program has the CSB1 port, so a CSB1 restart, a power change or a short is not seen (`docs/link-monitor.md:1146-1147`). The standing CSB1 writer that D-441 and D-400 need would change this (P5-103).

**Expansion (D-569).** No effect on growth beyond D-554; the advice (exclusive open for the lap, or the `CLAUDE.md:86` wording corrected; fixed names and an identity check before the first write, D-545) is unchanged, because one-owner-per-port and fixed names apply per device and set no count. Growth adds USB devices: each added Rev H station or BOS-1 on USB needs its own adapter with a serial number (D-545 (1)), its own owner program (P5-102) and a hub port. PA-15 already counts 9 to 12 USB devices for the Pi's four ports, which needs a self-powered hub of 7 or more ports (`system-review.md:1656`), and at full size the station links are longer than one USB segment (PA-16, `system-review.md:1658`). The owner's open question whether BOS-1 can link by CAN or a Cat cable instead of USB (D-501 (3)) bears on this headroom and is not answered.

#### B.3.4 Where the safety logic lives, and where it must not

**O&M: shared.**

The design puts each protection as close to the hazard as possible. The Pi may refuse an action; it never acts as the stop.

| Protection | Must live in | Must not live in | State on `main` | Basis |
|---|---|---|---|---|
| Master e-stop: drops track and station power | Hardwired circuit | The Pi or KITT LINK | Drafted only as one stop in a CSB1 12 V lead, which does not latch as drawn | D-509; PA-1; Q-181 open |
| Station e-stops (elevator, unloader, lift, fridge, hatches, BOS, wellness room) | Hardwired, each removing its station's motor power; contact also read on Rev H J6 | The Pi | Not designed | D-509, D-518; PA-30 |
| Latching track power stop | Hardware, proven on the bench before the first live run | The Pi | Not built | D-441; PA-1 |
| District latch-off after a trip; power back only on a person's command | CSB1 and boosters | The Pi | Not built; booster districts cannot latch or report | D-441; P5-3, P5-110 |
| Pi-alive expiry and lined latch expiry | EX-RAIL on the CSB1 | The Pi alone | Not built; needs one standing CSB1 writer | D-441, D-400; P5-103 |
| Turnout node keep-alive (node goes passive, points on the spring) | Each turnout node | The Pi | Not built; switch part not buildable as drawn | D-397, D-408; J-1, J-5, PA-3 |
| Elevator track cut-out on cart at bottom | Hardware, fail-safe | The Pi | Not built | D-506; P5-13, PA-8 |
| Machine passive safe states | Each machine, proven with power removed | The Pi | Not built | D-540; PA-4, PA-5 |
| Never enter an occupied or unknown block | Occupancy logic, with unknown counted as occupied | Guesswork: "Occupancy is never guessed" | Built in `occupancy.py` and `link_occupancy.py`, inside the KITT LINK viewer process (P5-509) | D-001, D-310 |
| Turnout-aware occupancy: a block counts as occupied while a turnout in it is not lined, its frog is dead or its node is silent | Occupancy logic, fed by node reports | Guesswork | Not built; needs node reports (CAN reader, P5-115) and turnouts in the layout model (P5-507) | D-567 JQ-5 (a) |
| Remote sessions cannot move anything | `kitt_admin.may_output` before every output path | | Built (#236, D-512) | D-497, D-495 |
| Live laps and drives refused until their conditions are met | `lap_scheduler.live_run_refusal`, before any port opens | | Built | D-302, D-323 |
| Test oval today | A hand on the track power cut, under the owner's acceptance of 2026-12-11 | | The only stop independent of the Pi | `CLAUDE.md:66-70`; `docs/supervised-drive.md:232`; P5-4 |

The rules that follow for KITT LINK (Phase 5 step 5, from D-509 and `CLAUDE.md:75`):
1. No e-stop, stop or power cut is wired to the Pi or decided by KITT LINK.
2. Any stop state KITT LINK shows comes from a contact read by a board that already has a Pi link, and is an indication only (PQ-501, open on card Q-197).
3. KITT LINK's software stops (STOP LAP, the Throttle window's STOP and EMERGENCY STOP) are labelled as software stops and never presented as the e-stop (P5-514).
4. The occupancy engine moves out of the viewer into its own service (P5-107, P5-509).

**Expansion (D-569).** No effect on growth beyond D-554; the four rules are unchanged, because each applies per stop or per station and sets no count. Each added station brings its own hardwired e-stop removing its motor power (D-509, D-518) and, on a Rev H, a contact read on J6 that rule 2 can show. The occupancy engine reads its detectors and readers from `occupancy.toml` in the layout folder, checked against that folder's blocks and turnouts (`occupancy.py:88`, `:317-318`; `link_occupancy.py:251`; default folder `kitt/layouts/oval-4x8`, `occupancy.py:1527-1528`), so more blocks are a data change when it moves to its own service.

`CLAUDE.md:56-57`, `docs/SAFETY.md:63` and `CONTRIBUTING.md:18` still say the test track needs no e-stop. Ron's reading is that D-441 and D-509 apply on the test oval and supersede that wording; the owner confirms it by approving the wording PR at its head (P5-502; `system-review.md:3831`). The `CONTRIBUTING.md` line ("an emergency stop is not required") was found in this section's work and is not in P5-502's list.

**Expansion (D-569).** No effect on growth beyond D-554; the reading is unchanged, because the wording decides whether a stop independent of the Pi is required, not what can be added. For the full layout `CLAUDE.md:56` already asks for "two people and e-stop access" (F3).

### B.4 KITT LINK

**O&M: shared, update at full size** (B.4.1 to B.4.3); **Report only** (B.4.4).

KITT LINK is the program the operator uses at the Pi's screen and keyboard. Its version scheme is `vERA.MAJOR`; a new era starts whenever KITT LINK or its tools newly send commands, and Ron sets every number (`CLAUDE.md`, "Versions and desktop icons"). It starts from the desktop icon, which runs the `run-main` worktree (a second checkout of `main` kept for KITT LINK), not the Pi's main checkout.

#### B.4.1 Tabs: what each does and what it can cause

Twelve tabs are defined (`services/pi_services/link_admin.py:35-39`). The table is Phase 5 step 5's, shortened.

| Tab or function | What it shows or does | What it can cause | Gate | State on `main` |
|---|---|---|---|---|
| Monitor | Track plan, blocks, turnouts, sensors, the CSB1 and Mega link panes | Nothing | None | Built |
| Sensors, System, Wiring (draft) | Sensor readings; the system drawing from `kitt-system.toml` | Nothing | None | Built. System draws the pre-fault single-CSB1 model, with the e-stop as a placeholder ("what it cuts: ?") (`kitt-system.toml:73-85`) |
| Schedule, Statistics | Timed and automatic jobs; totals and leaderboards | Nothing | None | Built, read only |
| Occupancy engine and HALT latch (inside the viewer) | Block states from tapped `OCC` lines | Writes `occupancy_report.json` and `occupancy_halt.json`, which the Throttle window and the block light logic read | HALT acknowledge: admin, local | Built. A damaged halt file still drops the latch (S39 not on `main`, P5-503) |
| Checked by eye | An admin marks a block with no detector as clear | Makes that block CLEAR by logic | Admin, local | Built; D-321's developer-only, expiring form (S49) not on `main` |
| Orders | Places a beer order | An order in the queue | Local only | Built (orders from KITT LINK in person or BOS-1, D-501) |
| Console | Admin and developer modes; typed commands, including a second ordering path | Gates other tabs | Remote sessions view only (D-497) | Built |
| Test & routes | Starts the supervised lap in a terminal inside the tab; STOP LAP | Starts a lap; STOP LAP sends SIGINT | Start: developer mode, local. Stop: every mode (D-495) | Built. The live lap is refused in code (D-302, D-323) |
| MUTE | Asks a running lap or drive to send the loco's mute function | Sound only (D-318) | Local | Built |
| Throttle window | Opens `throttle_gui` | Nothing: DRY RUN | Local | Built |
| Roster | Loco priorities | Writes `roster_overrides.json` (D-325) | Admin, local | Built |
| Users & totals, backups | Records and restores | Changes records | Admin, local | Built |
| Cirkitt Designer | Wiring design and checks (B.5) | Draft edits exported as a patch | `--cirkitt-preview` flag, any mode | Built. D-217's developer-mode gate not built (P5-510) |
| Alarms | Planned: every link, trip, latch and e-stop source | Nothing | Planned | Design only (`docs/kitt-link-alarms.md`); six owner questions on no card |
| Last-known snapshot (D-258) | Planned | Nothing | Planned | Not built (P5-505) |
| Station debug modes (D-504) | Planned | Relax one station's interlocks | Planned | Not built |
| Throttle panels (D-223, D-295) | Planned: one-word intents (up, down, stop, finish, estop) to the drive | The drive moves a train within its caps | Planned | Design only, PR #130 open; predates D-295, D-358, D-441, D-497, D-504, D-509 and D-545 (P5-514) |

#### B.4.2 Modes

| Mode | How it is entered | What it adds | Ends |
|---|---|---|---|
| Normal | KITT LINK starts | The view tabs, Orders, Console, MUTE, Throttle window | |
| Admin | `admin` on the Console tab, then the Pi password, checked by the Pi's own `sudo` through PAM; KITT stores no password (`CLAUDE.md`, "Private data") | Users & totals, Roster, HALT acknowledge, checked by eye | After 15 min with no activity (`kitt_admin.py:62`) |
| Developer | `dev`, then the Pi password (`docs/permission-modes.md`, owner answer 5) | Test & routes, and the Cirkitt tab once D-217 is built | After 10 min idle or 60 min in all (`kitt_admin.py:63-64`), or with admin mode |
| Debug (`CLAUDE.md:49-50`) | Only from admin mode. On `main` this is "throttle debug" in the dry-run Throttle window, opened from KITT LINK in admin mode with a typed CONFIRM (`throttle_modes.py:14-18`, `:110-112`). Station debug modes (D-504) are planned, not built | May relax software interlocks; never the e-stop, the stop sequence or power-off on a fault, and never entry into a block known to be occupied (`throttle_modes.py:110-111`); always logged (`CLAUDE.md:49-50`; whether every throttle debug action is logged on `main` is UNVERIFIED) | With admin mode (`kitt_admin.py:230`), or after 15 min idle (`throttle_modes.py:49`) |
| Remote (any of the above) | Detected: SSH, mosh, tmux, screen, or a running screen-sharing server (`remote_session.py:1-10`) | Nothing: view only in every mode. Every stop still works | When the session is no longer remote |

No mode widens an approval: the transport allowlists and the approved drive limits change only through their own design and PR (D-255; `CLAUDE.md`, "No mode widens an approval"). Developer switches X13 (drive into an occupied block by hand) and X14 (throw points without the IR foul check by hand) are allowed in narrow form (D-241) but are not built; until they are, the Throttle window refuses both in every mode (`CLAUDE.md`, "Never enter an occupied block").

The remote check fails closed: if the program cannot read its own process entry, the session counts as remote (`remote_session.py:8-10`). With no SSH (D-544 (2)) and no screen-sharing server (D-553 (3)), every KITT LINK screen is wired to the Pi by HDMI and its keyboard by USB (step 5, HW-7).

#### B.4.3 What KITT LINK can and cannot cause

It can:
- place a beer order (Orders tab, Console), locally only;
- start the supervised lap in developer mode, locally only; the live lap is refused in code (`lap_scheduler.py:677-678`);
- stop every running supervised lap (STOP LAP), in every mode, remote included (D-495);
- send MUTE, change loco priorities, acknowledge the HALT, mark a block clear by eye, restore a backup, all locally and with the mode's gate;
- write the occupancy report that the Throttle window uses for block protection.

It cannot:
- open a serial port, send a DCC command, or move a train, a turnout or a servo (`CLAUDE.md:22-24`; `link_monitor.py:70`);
- act on anything from a remote session (D-497);
- show whether any e-stop, the track power stop, a district latch or an expiry has acted (P5-504);
- show the CAN gateway, the Rev H links or BOS-1: it knows two links, `csb1` and `rfid` (`link_monitor.py:63`; P5-506).

Where the operator relies on KITT LINK alone today (none of these is a stop): seeing a link failure (P5-133); seeing occupancy and the HALT; starting and answering the supervised lap; placing orders in person (D-501). If KITT LINK hangs while a lap runs in its terminal, the lap ends by itself on the CSB1 after 45 s only on a CSB1 flashed with the KITT sketch, which is UNVERIFIED on the replacement boards (D-553 (2); step 5 unverified item 11). Whether the lap keeps running its stop logic when KITT LINK stops reading its terminal is also UNVERIFIED; the lap has no watchdog thread (`supervised_lap.py:630`, `:804`; `system-review.md:3690`; step 5 unverified item 12). The hand on the track power cut remains the stop.

KITT LINK adds no board and no USB device. Its own hardware is the Pi, the screen, and the keyboard and mouse; their physical checks are step 5's HW-1 to HW-7. The keyboard must be within one USB 2.0 segment (5 m) of the Pi or a hub, or behind an active repeater (HW-3). The screen model, its mains cord and the HDMI cable length to each candidate position are UNVERIFIED (HW-2; positions open on Q-170).

#### B.4.4 What KITT LINK must do before live running

Phase 5 step 5 lists twelve items for the test oval (T1 to T12) and six more for the full layout (F1 to F6). The ones the first live run depends on, by Ron's advice on PQ-503 (a):

| # | KITT LINK must | Why | State |
|---|---|---|---|
| T1 | Show every Pi link by its fixed name: command station CSB1, hut 0 Mega, CAN gateway, each Rev H J5, BOS-1 | D-001, D-440, D-545; P5-506; D-501 (2) and D-569 for added stations and BOS units | Two links |
| T3 | Show the lined latch, the latch expiry and the Pi-alive expiry as the CSB1 reports them | D-249, D-400, D-441; P5-507 | Text meaning only (`link_decode.py:53`) |
| T4 | Show turnout positions only from node point contacts; ASSUMED is unknown | D-249, D-204; S46; point contacts decided as microswitches on the tie-bar side (D-567 JQ-4 (a)) | All ASSUMED_CLOSED (`link_layout.py:438`). Waits on S46 and the node design |
| T5 | Alarms tab with link-silent, trip, latch and e-stop sources | P5-133, D-271 | Design only |
| (P5-503) | The nine Phase 2 safety fixes S39, S46 to S50, S54 to S56 | D-310, D-321, D-326, D-001 | Not on `main` |

The others (snapshot T6, commissioning register T7, station debug modes T8, Cirkitt gate T10, stop indication T11, throttle panels T12) and the full-layout items (a full-layout folder for about 237 ft of main, F1; station machines and the wellness room route, F2; two people, F3) are in `system-review.md:3715-3743`.

**Expansion (D-569).** Ron's advice on PQ-503 (a) is unchanged (B.9). T1 is the item that sets a ceiling: KITT LINK's two links are fixed in the code today (`link_monitor.py:63`, `:66-68`), so each added Rev H station or BOS unit would need a code change unless the link registry reads its links from data (B.9, PQ-503). The layout itself is read from a folder (`link_layout.py:50`; `--layout DIR` on KITT LINK, `link_monitor.py:1109`), so F1's full-layout folder, and later growth past D-554, is a data change for the viewer; the exceptions are listed in the table at the end of B.8.

### B.5 Cirkitt

**O&M: shared** (B.5.1, B.5.2); **Report only** (B.5.3 to B.5.6).

#### B.5.1 What it is

Cirkitt (Cirkitt Designer) is KITT's wiring design and check tool. It reads two kinds of file: the wiring description (`hardware/wiring/kitt-system.toml` and the wiring files it includes, today only `test-track.toml`) and the parts library (one TOML file per part in `hardware/parts/`). From these it builds nets, runs checks, draws the wiring and produces build lists (`review/cirkitt-status-2026-12-22.md` section 1.1).

Its scope was accepted by the owner (D-229; `docs/cirkitt/CIRKITT_SCOPE.md`). From that scope:
- **Advice only.** No Cirkitt result arms, allows or switches anything, and no check gates train movement (`cirkitt_checks.py:18-19`; scope section 2).
- **A viewer.** Cirkitt sends no command to any board, opens no serial port and starts no program. Edits go to a draft on the Pi and leave as a patch for a person to commit; Cirkitt never writes repository files (scope section 1 and section 2, item 4). A static test enforces the first part (B.7, excerpt 7).

Every result is one of five verdicts: OK, WARN, FAIL, CANNOT CHECK (a fact is missing, and the missing facts are named) or NOT CHECKED (outside the checks, such as mains wiring). A missing value is never filled in with a guess (`cirkitt_checks.py:13-16`).

#### B.5.2 Entry points and how to run it

On the Pi, from the repository folder (CLI forms from each module's `main()` and `docs/cirkitt-designer.md:681`):

```
python3 -m services.pi_services.cirkitt_checks            # link-level checks on kitt-system.toml
python3 -m services.pi_services.cirkitt_checks --json     # the same, as JSON
python3 -m services.pi_services.cirkitt_erc --nets        # electrical rules check, with every net listed
python3 -m services.pi_services.cirkitt_build --out DIR   # wire list, cut list, labels, BOM, netlist
python3 -m services.pi_services.cirkitt_circuit           # DC current and voltage on every wire (solver)
python3 -m services.pi_services.link_monitor --gui --cirkitt-preview   # KITT LINK with the Cirkitt tab
```

Each tool takes `--system FILE` to check another system file. `cirkitt_checks` exits 0 with no FAIL, 1 with at least one FAIL, and 2 when the file cannot be read (`cirkitt_checks.py:25`). The command-line tools need no gate. The tab appears only with `--cirkitt-preview`, in any mode (`link_admin.py:56-72`); D-217 (the tab only in developer mode) is decided and not built (P5-510, PQ-504).

The modules (`services/pi_services/`): `cirkitt_model.py` (parts, pins, wires, nets), `cirkitt_wire.py` (copper facts: diameter, resistance, ampacity), `cirkitt_checks.py` (link checks), `cirkitt_wirechecks.py` (per-wire checks), `cirkitt_erc.py` (electrical rules), `cirkitt_inventory.py` (inventory cross-checks), `cirkitt_build.py` (build lists), `cirkitt_mna.py` (circuit solver by modified nodal analysis, written from the textbook method), `cirkitt_circuit.py` (the wiring as a circuit for the solver), `cirkitt_anim.py` and `cirkitt_scope.py` (animated current view and simulated oscilloscope, merged in #90 and #91), `cirkitt_dcc.py` (DCC packets as a track waveform for the scope, and a decoder that reads them back, from the NMRA standards S-9.1 and S-9.2; simulation only, merged in #92, `cirkitt_dcc.py:1-13`), `cirkitt_scene.py`, `cirkitt_edit.py`, `cirkitt_toml.py`, `cirkitt_gui.py`, `cirkitt_editor_gui.py` (drawing, draft editor, tab).

#### B.5.3 What it checks today

| Check | What it compares | Default threshold (`cirkitt_checks.py:44-50`; `docs/cirkitt-designer.md` 9.5) |
|---|---|---|
| Wire current | Current against the gauge's 60 degC and 75 degC ratings, derated for bundles | WARN above the 60 degC rating, FAIL above 75 degC |
| Voltage drop | DC: percent of the supply, out and back. DCC: volts at the booster's trip current | DC 3 % / 5 %; DCC 0.5 V / 1.0 V |
| Short at the far end | Predicted short current at the far end of a DCC wire against the trip current | At least 2 x the trip current |
| Fuse | Fuse against the wire it protects and its load | |
| Resistor and LED | LED current against the driving pin's limit; resistor power | Resistor at no more than half its rating; LED Vf assumed 1.8 to 3.2 V only when not recorded |
| Supply load | Each supply's load against its rating; trip current against its supply | WARN above 80 % continuous |
| Electrical rules (ERC) | One name per net, outputs fighting, floating inputs, power input with no supply, open collector without pull-up, no-connect pins; a wire that claims a system link must join its two devices | |
| Inventory | Each item's place and pins exist; `occupancy.toml` commissioned flag against inventory stage | |

The thresholds are module constants on `main`; D-334 makes them adjustable settings with recommended ranges (PR #250, B.5.5).

Result on `main` `8f52c19`, as run by step 5 (`system-review.md:3771-3779`). #92, merged since, changes no check result (`system-review.md:3807`):

| Tool | Result |
|---|---|
| `cirkitt_checks` | FAIL 0, WARN 0, OK 1, CANNOT CHECK 33, NOT CHECKED 3 (the mains links P1 to P3). 37 facts to record. The one OK (track power lamps on Mega D31 to D33 through 220 ohm) depends on an assumed LED forward voltage |
| `cirkitt_erc` | 5 parts, 6 wires (all placeholders), 4 nets; ERROR 0, OK 4, CANNOT CHECK 1, INFO 1 ("24 of 27 links have no wires yet") |
| `cirkitt_build` | Lists written, headed "DRAFT: 6 of 6 wires are placeholders. Do not wire from these lists"; 19 system devices in no wiring file |
| `cirkitt_circuit` | Every wire 0 A: no load recorded |
| Tests | 159 run, OK, 4 skipped (GTK) |

The wiring data describes the pre-fault single-CSB1 test track, every wire is a placeholder, and so Cirkitt can check nothing electrical about the layout as decided (P5-511).

#### B.5.4 The open PR stack

Step 5 ran each stack PR head on the real files as of 20:06 UTC (13:06 Vancouver, UTC-7) (`system-review.md:3803-3818`). #250 was run at `161f79a`; its ready head `0425bd6` and #93's later heads (`04cee58`, and `0a186a8` from round 2) were not re-run there; Ron's own review rounds ran the Cirkitt tests at those heads (at `0425bd6`: 253 run, OK, 3 skipped, `review/pr244-250-review-2026-12-22.md:134`; at `0a186a8`: 202 OK, 5 skipped, `review/pr93-245-review-2026-12-22.md:57`), not the step 5 checks on the real files. None of the step 5 runs changes a FAIL, WARN or OK verdict; #242, #244 and #250 add five CANNOT CHECK rows (the count goes from 33 to 38) that name missing facts (`system-review.md:3643`, `:3809`). The PRs close false OKs that would appear once gauges, lengths, mains wires, a Pi or supplies are recorded. A *stacked* PR is built on another open PR and merges after it (D-560).

PR #92 (DCC packets on the simulated scope) is no longer open: the owner approved it at `d9681d9` (D-565) and it merged as `01e24ed` at 20:46:39 UTC (13:46 Vancouver, UTC-7) (D-570). Eleven Cirkitt PRs remain open.

Since D-561 ended, every PR below needs the owner's approval at its current head before Ron queues it, and each queue call needs the owner's go in that turn (`handoff/ron.md:124`, `:127`). "Ready" means Ron's review found nothing blocking. Ready for the owner, in Bassam II's order: #245 `945fc4f`, #93 `0a186a8`, #243 `5253c24`, #242 `388ef24`, #244 `08a9ec9`, #250 `0425bd6`, #248 `ce5f6d7`, #251 `4115f84`; #246 `52da1c5` and #247 `91d4124` are listed as ready later (`handoff/ron.md:127`). #249 is not on that list. The first in that order, #245, was approved by the owner at `945fc4f` at 21:59 UTC (14:59 Vancouver, UTC-7) and is not yet queued (D-572).

| PR | Head (read 21:05 UTC, 14:05 Vancouver) | What it changes | Review state |
|---|---|---|---|
| #93 | `0a186a8` (base `main`, retargeted after #92 merged, D-570; GitHub read 21:29 UTC, 14:29 Vancouver, UTC-7) | LIVE panel, read only: colours parts and wires by what KITT LINK hears | Ready at `0a186a8` (round 2, Ron XVIII, 21:30 UTC, 14:30 Vancouver, UTC-7; record commit `8471f6d`, Bassam II's `bb059d9` "#93 ready"; `review/pr93-245-review-2026-12-22.md:55-63`). History: round at `81b9e35`: changes needed (L1 a stale reading shows OK; L2 the branch ages by wall clock). Ron XVIII's re-check at `04cee58`, 21:08 UTC (14:08 Vancouver, UTC-7): L2 and L3 fixed, L1 partly fixed, changes needed (N1, SAFETY blocker: the LIVE panel's track wires and `track_main` box can read green with a stale current; N2: the LIVE view freezes on its last frame when the wiring does not load). Round 2 at `0a186a8` (Bassam II, CI passing, 21:13 UTC, 14:13 Vancouver, UTC-7; bassam/log.md): N1 fixed (every `track:main` mark goes through `current_status`; a stale or pre-power-on current reads STALE), N2 fixed in code (GUI side UNVERIFIED at runtime, no GTK in the review), N4 to N6, V1, V2, M1, M2 fixed, N3 partly. Minors F1 to F8 go to a follow-up item with the main-side fixes (System page `track:main` text; `link_system.py:350`, `:397` read a negative age as OK) (`review/pr93-245-review-2026-12-22.md:65-74`). Waits for the owner's approval row at `0a186a8` |
| #242 | `388ef24` | S58: DCC checks over the whole feeder path; trip current against the wire | Ready (Q-191 answered, D-566: (b) 20 AWG accepted where the check shows WARN, against Ron's advice (a) 18 AWG; the check still reads WARN and #242's code does not change; the 20 AWG rating is UNVERIFIED and must be confirmed from the maker's datasheet for the cable bought before it is installed, D-527) |
| #243 | `5253c24` | S60: a wire to a Pi pin other than USB is an ERC error; the editor refuses it (D-267) | Ready |
| #244 | `08a9ec9` | S59: mains wires NOT CHECKED per wire (stacked on #242) | Ready at `08a9ec9` after round 3 (tests-only round, CI pass; `review/pr244-250-review-2026-12-22.md:107-117`); merges after #242 |
| #245 | `945fc4f` | Data: stale facts in the wiring and CSB1 files (outside the Cirkitt code) | Ready; approved by the owner at `945fc4f`, 21:59 UTC (14:59 Vancouver, UTC-7); not queued, the queue call waits for the owner's go in Ron's session (D-572) |
| #246 | `52da1c5` | C46: chained bridges make one net | Ready |
| #247 | `91d4124` | C52: the solver's `transient()` checks its start argument | Ready |
| #248 | `ce5f6d7` | C45: a pull-up must return to a supply (stacked on #243) | Ready |
| #249 | `9b52df0` | C48: inventory cross-checks (stacked on #246) | No review record found (UNVERIFIED) |
| #250 | `0425bd6` | S61: thresholds as settings with recommended ranges and hard limits (stacked on #244) | Ready at `0425bd6` after round 4 (`review/pr244-250-review-2026-12-22.md:132-138`, 20:39 UTC, 13:39 Vancouver, UTC-7); the owner's approval at this head also approves the recommended ranges (D-557) and comes with the answer to Q-192; merges after #244 |
| #251 | `4115f84` | A device on a Pi USB path shares the Pi ground unless isolated (stacked on #243) | Ready |

Also open: #94 (Test panel) to be closed and redone after C49, and #96, #98, #120 to be closed and salvaged (D-537 (2), (3)); #97 kept open until after Phase 5 (D-537 (5)).

**Expansion (D-569).** No effect on growth beyond D-554 for approving these PRs in the order above; the advice to approve the ready heads is unchanged, because they change how wiring is checked and shown, not what the layout can hold. One limit is recorded: #93's LIVE compare is keyed by track letter only (M3, left open by D-440; `review/pr93-245-review-2026-12-22.md:45`, `:61`), and it reads track A for `track:main` (`:59`), so each district (three plus PROG on the test oval across two CSB1 boards, D-440, and more at full size) needs its own key in that compare once districts are in the wiring data (P5-511); how M3 is closed is not designed. The PR heads were not read for other count limits in this revision (UNVERIFIED).

#### B.5.5 The settings work: #250, D-334 and open card Q-192

D-334 (owner, confirmed on Q-138): Cirkitt's thresholds become adjustable settings, each with a recommended range; a value outside the range is flagged on every report. #250 builds this: the defaults are today's values, settings are read from `hardware/wiring/cirkitt-settings.toml`, and each setting also has hard limits beyond which a value is refused. The round 1 review found that on the loose (less safe) side several hard limits sit far past the range, so a much less safe value is accepted and only flagged (`review/pr244-250-review-2026-12-22.md`, "Loose-side hard limits"):

| Setting | Recommended range | Loose-side hard limit in #250 | Effect of the loosest accepted value |
|---|---|---|---|
| `short_margin` | 2.0 to 4.0 | 1.0 | The WARN band disappears; a 5.6 A predicted short against a 5 A trip reads OK |
| `wire_heat_warn_share`, `wire_heat_fail_share` | 0.5 to 1.0 | 1.0 | Already at the range end; no change under any option (`review/pr244-250-review-2026-12-22.md:60`) |
| `led_vf_min_v` | 1.5 to 2.0 V | 5.0 V | 3.2 V hides a 32 mA pin current against a 20 mA limit |
| `psu_warn_share` | 0.5 to 0.9 | 1.0 | WARN band gone; only the FAIL above 100 % remains |
| `resistor_derate` | 0.25 to 0.5 | 1.0 | Resistor overload is WARN only, even above 100 % |
| DC drop warn / fail | up to 5 / 8 % | 20 % | A 20 % drop accepted |
| DCC drop warn / fail | up to 1.0 / 2.0 V | 5 V | A 5 V drop at trip accepted |

**Open question Q-192 (SAFETY), status open.** Should a value looser than the recommended range be refused, or accepted and flagged? Every option keeps the recommended ranges and defaults in #250's table; the owner's answer also approves those ranges (D-557), unless (d) is picked. #250 is ready at `0425bd6` (round 4, 20:39 UTC, 13:39 Vancouver, UTC-7) and waits for this answer and the owner's approval row at that head; its minor items, none SAFETY (F1 to F6 and NF1 to NF3 in the record; `handoff/ron.md:128` counts ten), go into the round that follows Q-192, or under Q-192 (c) into a small follow-up PR (`review/pr244-250-review-2026-12-22.md:138`, `:140-147`).

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Loose-side hard limits at the range ends | `short_margin` 2.0, `psu_warn_share` 0.9, `resistor_derate` 0.5, DC drop 5.0 / 8.0 %, DCC drop 1.0 / 2.0 V, `led_vf_min_v` 2.0. A looser value is refused; a stricter value outside the range is accepted and flagged | A less safe value is never one setting away | Narrows D-334's words: `short_margin`, `resistor_derate` and the two wire heat shares (table above) can only be tightened from today's values | A new #250 round to move the limits; one test moves to a value still accepted |
| (b) A bounded loose band | `short_margin` 1.5, `psu_warn_share` 0.95, `resistor_derate` 0.75, DC drop 10 %, DCC drop 2.5 V, flagged on every report; `led_vf_min_v` capped at 2.0 | Some loosening allowed, never switching a check off | A loose value still weakens a WARN band | A new #250 round |
| (c) As the PR is | Any value inside the hard limits accepted; loose values flagged only (D-334 as written) | No further change | A loose `short_margin` or `psu_warn_share` removes the WARN band; a high `led_vf_min_v` hides a pin overcurrent FAIL | Minor items go to a small follow-up PR |
| (d) Change the ranges themselves | The owner states new ranges (say which in the note) | The owner sets the bands directly | Needs the new ranges stated and a new #250 round; the hard limit question remains for the new ranges | A new #250 round |
| Wait for stakeholder report | Deferred to this report (D-526) | Stakeholder discussion first | #250 stays unmerged and the thresholds stay fixed constants | #250 waits |

Ron's advice: (a). These are safety checks; a stricter value outside the range stays possible and is flagged, so D-334's flexibility remains on the safe side (card Q-192).

**Expansion (D-569).** None on how the layout can grow; the settings change how wiring is judged, not what can be added. The settings are one file for the whole system (`hardware/wiring/cirkitt-settings.toml`), so added wiring is judged on the same values. A longer full-size feeder whose drop exceeds the range reads WARN or FAIL under every option; under (a) the result cannot be hidden by loosening the setting, so the answer is heavier wire or another feeder. The advice does not change; safety comes first (D-569).

#### B.5.6 What Cirkitt cannot check yet

| Check needed | Why (ids) | State |
|---|---|---|
| The decided test oval at all | P5-511: no booster or RailSync, no districts A1, A2, B2, no district detectors, no turnout nodes, CAN bus, 12 V node supply or isolators, no Rev H or BOS-1, no station e-stops; link P14 has no net | Needs a test-oval wiring data PR built from D-440 and the item J part sheets (`review/part-sheets-item-j/`) |
| Connector mating: family, pin count, keying | PA-6 (Rev H J5 lead fits J3), PA-29 | Some connector facts recorded; no check reads them |
| Logic levels between driver and receiver | J-14, J-32, PA-17, PA-46 | Not built |
| Isolation domains and barrier ratings | P5-24, PA-14, PA-42 | #251 adds the first rule (Pi USB ground); no ratings |
| USB port count and the shared 1.6 A budget | PA-15, P5-43, P5-152 | Not modelled |
| Bus length per link type (USB segments and hub tiers, CAN length and stubs) | PA-16, PA-39, J-16, P5-139 | Not modelled |
| E-stop contacts, relay ratings and latching | PA-1, PA-30, D-441, D-509 | Not modelled |
| Districts, boosters, trip settings, latches | D-440, D-441 | Not in the wiring data |
| Turnouts, frogs, track geometry | D-541 (allowed, advice only) | Not built |
| Mains wiring | Q-012 | NOT CHECKED by design; #244 makes it so per wire |
| Commissioning steps (Test panel) | X12, D-537 (2) | #94 to be redone after C49 |

P5-512 recommends adding ERC rules in this order, after the hardware-library schema: (1) connector collision, (2) logic level, (3) isolation domain and rating, (4) USB port count and budget, (5) bus length with each isolator counted as a hub tier. Each stays advice only (D-229) and reports CANNOT CHECK when a fact is missing. Until then the physical connection audit (D-527) stays a manual job.

**Expansion (D-569).** The order is unchanged: rules (1) to (3) catch faults that can damage parts or people (a J5 lead in J3, PA-6) and come first under D-569's rule that safety and D-527 lead. Rules (4) and (5) are the ones that would show growth headroom as it is used up: PA-15 counts 9 to 12 USB devices on the Pi's four ports (`system-review.md:1656`), PA-16 finds the full-size station links longer than one USB segment, and one of its fixes (adapters at the boards with a station hub fed through an active repeater) comes to about four hub tiers (`system-review.md:1658`), and the CAN chain at full build-out is about 64 to 71 m installed with 17 to 22 nodes against 168 to 198 m allowed (`system-review.md:3206`). The wiring data itself can grow by file: `kitt-system.toml` lists the wiring files it includes (`hardware/wiring/kitt-system.toml:27`, today `test-track.toml` only), each in the same folder (`cirkitt_model.py:345-355`), so full-size and later wiring can be added as more files without a code change.

### B.6 How the code is tested and changed

**O&M: shared** (B.6.1, B.6.2); **Report only** (B.6.3).

Figure B3 shows how a change reaches `main`.

![Figure B3. How a code change reaches main: branch, tests, review, the owner's approval at the PR head, and the merge queue](fig/B3-change-process.svg)

*Figure B3. How a code change reaches main: branch, tests, review, the owner's approval at the PR head, and the merge queue. File: fig/B3-change-process.svg.*

#### B.6.1 Tests

A *unit test* is a small program that runs one piece of code with known inputs and checks the output. KITT's tests are in `tests/unit/` and run with:

```
python -m unittest discover -s tests -p "test_*.py"
```

Rules from `CLAUDE.md` ("Code rules"): tests are run before every PR; CI runs the same command on Python 3.11; tests never open real hardware and use fakes or demo modes (`--demo`, `--no-*`). Some tests read the source code itself to enforce a safety rule: no viewer or Cirkitt module may import a serial, pty or fcntl module, use a transport or lamp write-path name, open a device, start a program or send a signal. The viewer's rules are in `tests/unit/test_link_monitor.py:446-505` (class `StaticSafetyTests` at `:455`) and `tests/unit/test_link_debug.py:572` (class `LaunchSafetyTests`); Cirkitt's modules are held to the same rules in `tests/unit/test_cirkitt_checks.py:279-332` (B.7, excerpt 7). Sockets are not forbidden: KITT LINK listens for tap datagrams on a local socket by design. Tests of the GTK windows are skipped on CI because GTK is not installed there (`review/cirkitt-status-2026-12-22.md` section 1.3; planned fix C55).

#### B.6.2 From a branch to `main`

1. **Branch.** Work is done on a branch named `member/<github-login>/<topic>`, in the author's own clone or worktree. Nobody pushes to `main` (`CLAUDE.md`, "Branches").
2. **Pull request.** A PR asks for the branch to be merged into `main`. Each push to it makes a new *head* (the newest commit).
3. **CI.** GitHub runs the `tests` job on the head (`.github/workflows/ci.yml`). It is a required check: a failure blocks the merge (D-281).
4. **Review.** Ron reviews the head, usually in adversarial rounds recorded under `review/` on the coordination branch, and gives a verdict: ready, or changes needed with numbered findings. A change to the safety rules or the project fundamentals needs the owner (`CLAUDE.md`, "What needs someone else").
5. **Approval at the head.** A merge needs the owner's approval of the PR at its current head, given from the owner's own login (a PR review, or a PR or issue comment) or a dashboard row in the owner's own `members/<uid>/` area. A relayed message is not an approval. A new push needs a new approval (`CLAUDE.md`, "What counts as an approval").
6. **Merge queue.** Ron adds the approved PR to the merge queue on `main`; only Ron adds PRs and nobody bypasses it. The queue builds the PR merged with the newest `main`, runs `tests` again, and merges it with a merge commit (D-234, D-281). A PR therefore does not need `main` merged into it first.
7. **After the merge.** On the Pi, the `run-main` worktree is moved to the new `main` and KITT LINK is restarted there; Ron sets any version tag (`CLAUDE.md`, "Versions and desktop icons").

Stacked Cirkitt PRs merge strictly in order, each at the owner's approval at its head; a stacked PR whose base changes gets a new head, Ron's re-review and a fresh approval (D-560). Votes of core users are no longer needed for removals or refactors: the owner's yes is enough (D-516). `CLAUDE.md:126` still says "Refactoring or removing code needs a majority vote of core users"; D-516 replaces it, and the wording PR it calls for is pending, so a reader of `CLAUDE.md` will find the two in conflict until it merges.

Hardware actions are outside this process. Flashing a board, opening a port, powering the track, moving a train or changing wiring needs the yes of the owner or the person at the hardware, directly in the session doing it; flashing also needs the owner and a saved backup of the current firmware (`CLAUDE.md`, "What needs someone else"). Merged code changes none of this.

#### B.6.3 Delegation, for the record

D-561 let Ron approve and queue Cirkitt PRs for two Ron sessions under stated conditions; it has ended. D-565 (#92 at `d9681d9`) is the first Cirkitt approval by the owner after it; #92 was queued at 20:44:45 UTC on the owner's go in Ron's session and merged at 20:46:39 UTC as `01e24ed` (D-565, D-570).

### B.7 Code excerpts: the safety ideas in the code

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

### B.8 What is not built yet that operation depends on

**Report only** (this list shrinks as work lands).

| Item | What it is for | Finding or decision | Waits on |
|---|---|---|---|
| Nine Phase 2 KITT LINK safety fixes: S39 (damaged halt file drops the latch), S46 (assumed turnouts used as set), S47 (no usable report falls back to last-seen FREE), S48 (assumed placement only in throttle debug), S49 (checked by eye in developer mode only, expiring, no preselection), S50 (lap gate counts a port free when holders could not be read), S54 (`--log` and `--replay` refuse device paths), S55 (reloaded history reaches the plan and loco book), S56 (viewer pins) | Correct block protection and history handling before the Throttle is armed or any live run | P5-503; D-310, D-321, D-326, D-001 | PRs; Ron's advice PQ-503 (a) |
| Written operator's day: start, power-up order, trip recovery, e-stop reset, shutdown | A procedure for every day of running | P5-505; `docs/SAFETY.md:78-81` lists the reset procedure as missing | Q-181, Q-164 for the reset and recovery steps |
| Last-known snapshot written by KITT LINK, and the CHECKED gate | Safe start | D-258, D-306; P5-505, P5-52 | PR |
| Link registry with fixed names, one pane and staleness per link; usbmon bound to a port path | See every Pi link | P5-506; D-545 | Link owners (P5-102, P5-115) |
| Districts, latch state, expiries and node point contacts in the layout model | See what the CSB1 and nodes report | P5-507; D-249, D-400, D-440, D-441 | Node, CAN and district detector designs (item J, PA-26) |
| Commissioning register by device class | Record every device's commissioning | P5-508; D-534 | Power (D-451) for the tests themselves |
| Occupancy engine in its own service | Block protection that does not depend on the viewer | P5-107, P5-509 | S47 first |
| Turnout-aware occupancy: a block counts as occupied while a turnout in it is not lined, its frog is dead or its node is silent | Block protection through turnouts | D-567 JQ-5 (a) | Node reports (CAN reader, P5-115); turnouts in the layout model (P5-507) |
| Exclusive open of the CSB1 port by the supervised lap, or `CLAUDE.md:86` corrected to say only the drive and `prog_reader` set `TIOCEXCL` | During a lap, a program that does not use `flock` can open the CSB1 port (B.3.3) | Found in the check of this section; no finding id yet | A PR (code or wording) for the owner's approval |
| Cirkitt tab in developer mode | D-217 | P5-510 | PQ-504 |
| Test-oval wiring data for Cirkitt | Cirkitt can check the decided oval | P5-511 | D-440 data PR; Q-181 for the e-stop |
| D-527 checks in Cirkitt | Connectors, logic levels, isolation, port budgets, bus lengths | P5-512 | Hardware-library schema |
| Pi health on the System tab | The Pi box shows OK whenever KITT LINK runs, with no undervoltage, temperature or disk input | P5-513 | PR |
| Software stops labelled as software stops; throttle panel designs refreshed | Nothing on screen mistaken for the e-stop | P5-514; D-295, D-358, D-441, D-497, D-509, D-545 | Design refresh of #130, #134, #135 |
| CAN reader on `can0`, listen-only, with checks after a replug | Turnout node reports on the Pi | P5-115; D-400 | Design |
| Machine and BOS-1 link owners, each with a written link spec (identity, heartbeat each way, safe state on silence, message classes, allowlist) | Station control from the Pi | P5-102; D-545 (2) | Station designs; Rev H firmware |
| Standing CSB1 writer for the Pi-alive expiry and the lined latches | D-441, D-400 | P5-103 | Design |
| Lined confirmation | Test laps and runs through turnouts | D-249; refused by D-302 | Node and EX-RAIL work |
| Alarms tab with sources for every link and stop | D-001 "ambiguous sensor state: STOP and alert" | P5-133; six owner questions in `docs/kitt-link-alarms.md:123-134`, on no card | Link owners |
| Delivery run service | The beer chain from order to TAKEN | `docs/beer-delivery-runs.md` (design only) | Everything above |
| Rev H station firmware for J5 with a link-loss stop | Station machines | P5-13 (PR #189 is Rev G and wires J5 to the Pi header) | Rewrite for Rev H J5 through a USB-serial adapter |
| Fixed USB device names | D-545 (1) | udev rules are examples only | PR; serial numbers UNVERIFIED on the replacement CSB1 |
| Stops independent of the Pi (B.3.4) | D-441, D-509, D-506, D-540, D-397, D-408 | PA-1, PA-30, P5-2, P5-40 | Designs; Q-181 |

**Expansion (D-569).** The list does not change. Several items set how easily the full layout can grow, so the expansion-friendly form of each is stated here; none is a decision, and the cost of each is not estimated:
- the link registry (P5-506) and the machine and BOS-1 link owners (P5-102) read their links from data, one entry per named device, so an added station or BOS unit is a data change (B.9, PQ-503);
- the CAN reader (P5-115) takes node ids and their blocks and turnouts from the layout data, sized for the full build-out of 17 to 22 nodes (`system-review.md:3206`) with room above it;
- districts, latches and node contacts (P5-507) go into the layout model as lists, not as the test oval's three districts plus PROG (D-440) written into the code;
- the block light logic reads its file from the layout folder like the other tools, and its 16-block limit is either justified by the board it drives or lifted (table below).

Limits in the code on `main` at `01e24ed` that bear on growth (read for this revision):

| Subject | What the code assumes | Where | Effect on growth |
|---|---|---|---|
| Layout data (blocks, turnouts, detectors, signals, plan) | Read from a layout folder; default `kitt/layouts/oval-4x8` | `link_layout.py:1-6`, `:50`; `--layout DIR` on KITT LINK (`link_monitor.py:1109`), the Throttle window (`throttle_gui.py:2045`), `prog_reader` (`prog_reader.py:224`) and the occupancy commissioning checklist (`occupancy.py:1527-1528`); the occupancy engine reads `occupancy.toml` from the same folder (`occupancy.py:88`, `:317-318`; `link_occupancy.py:251`) | A full-layout folder (F1) and later growth are data changes for these tools; no full-layout folder exists |
| Block light logic | Fixed path to the oval's file; at most 16 blocks with lights | `block_lights.py:66`, `:77`, `:166-167` | Needs a code change for another layout or more than 16 lit blocks; the reason for 16 is not stated in the code (UNVERIFIED) |
| Table routing | Fixed path to the oval's plan | `table_routing.py:44` | Needs a code change for another layout |
| Supervised lap and drive | Test track only; `--layout full` refused | `lap_scheduler.py:877`; `supervised_lap.py:546-552` (D-316); `supervised_drive.py:286` | A decision, not a code ceiling: lifted only by a PR the owner approves at its head |
| Pi links KITT LINK shows | Two, `csb1` and `rfid`, fixed in the code | `link_monitor.py:63`, `:66-68` | Each added link is a code change until the registry reads data (PQ-503) |
| Block, EX-RAIL and sensor ids in `map.toml` | Integers from 1 with no upper bound; route ids 1 to 3 reserved for routes that only throw or close turnouts | `dispatch_map.py:191-196`, `:255-274`; `:25` | No ceiling in the Pi code; EX-RAIL's own id limits UNVERIFIED |
| Turnout ids and loco addresses in CSB1 replies | Up to five digits | `link_layout.py:53`; `link_decode.py:50-52` | No practical ceiling in parsing |
| CSB1 track outputs | Letters A to H in the track manager replies | `link_layout.py:60-61` | Districts are not modelled yet (T2, P5-507); how many outputs a CSB1 has is a hardware fact, not checked here (UNVERIFIED) |
| Wiring for Cirkitt | Any number of included wiring files in the same folder | `hardware/wiring/kitt-system.toml:27`; `cirkitt_model.py:345-355` | Data change; full-size wiring not written |
| CAN nodes, machine and BOS-1 link owners | Not on `main` | P5-115, P5-102 | Set when designed; see the list above |

### B.9 Open questions in this section

Shown as open per D-533 and D-550. Each card also offers "Wait for stakeholder report" (D-526) and "Not yet". Q-192 is in B.5.5.

**Card Q-197 (MAJOR), status open: KITT LINK and operation.** It groups PQ-501, PQ-503, PQ-504 and PQ-306. PQ-306 (where unloading is confirmed at full size; Ron advises (c), a wired CONFIRM button, if an input is free, otherwise Wait with Q-170) is set out in Section E, E.1.4 (station machines and the beer chain).

**Expansion (D-569), PQ-306.** Option (c) takes one input on a pickup-corner board: the wall-lift board's one spare (IN6), IN5 with JP3 re-bridged, or the second Glacier Station board (`system-review.md:2983`; P5-303, P5-309). The wall-lift spare is also wanted for hand clear, an unloader input and a local reset, and only one fits (`system-review.md:2837`), so (c) on that spare leaves the board none for growth. Each further pickup point would need its own confirm input and its D-545 message class (Ron's reading, not costed). (a) and (b) use no board input. The advice is unchanged: (c) if the input allocation leaves an input free, otherwise Wait with Q-170; safety comes first under D-569, because (b) makes the order station a train-release trigger that any card at the reader, a copied UID included, could fire while a hand is at the car or gondola (`system-review.md:2982`, `:2986`; P5-138). The expansion-friendly form of (c) is the CONFIRM input on a board with inputs to spare, for example the second Glacier Station board, whose hub port, J5 adapter and 24 V feed are not yet checked (`system-review.md:2652`); UNVERIFIED until the input allocation is made (P5-303); its cost is not estimated (E.1.4).

PQ-501: should KITT LINK show the state of the e-stops and the track power stop, as an indication only?

Options, with how each works, pros, cons, effect on the rest of the design and the D-527 status of each: D.2.10. In short: (a) stations plus master and track power stop; (b) stations only; (c) master and track power stop only; (d) none.

Ron's advice: (a). Never a stop path through the Pi (D-509).

**Expansion (D-569).** Each added Rev H station reports its e-stop over its own J5 link spec, at no cost in Mega inputs; the master and track power stop contacts use two fixed hut 0 Mega inputs, whose availability is UNVERIFIED (HW-6, D.2.10). Stations not on a Rev H (BOS units, hatches, the wellness room) have no reporting path under any option, and more BOS units (D-501 (2)) add to that gap. The advice does not change; the expansion-friendly form is to give every new station type a Rev H or a written link spec with an e-stop message class.

PQ-503: which KITT LINK work must be on `main` before the test oval's first live run?

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Safety fixes plus the views the first run depends on | The nine fixes (P5-503), the link registry (P5-506), latch and expiry display (P5-507), core Alarms with link-silent alarms (P5-133) | The operator sees every link and latch the first run uses | Several PRs first | The first live run waits for them |
| (b) As (a), plus snapshot and commissioning register | Also D-258 and P5-508 | The whole operator day is supported from the first run | More work first | First run later |
| (c) Only the nine fixes | The rest after the first run | Soonest | No view of the CAN gateway, booster state or latches; a lost link shows only as a quiet pane | More reliance on the written procedure |

Ron's advice: (a).

**Expansion (D-569).** The advice does not change. The link registry (T1, P5-506) should be built for any number of named links read from data, not a fixed list in the code, so that added Rev H stations and BOS units (D-501 (2)) need a data change, not a code change. Today the two links are fixed in the code (`link_monitor.py:63`, `:66-68`). (c) leaves the registry until after the first run, so the fixed list stays longer; (b) adds the commissioning register (P5-508), which is built by device class and so grows with added devices. The cost difference is not estimated.

PQ-504: may the developer-mode gate for the Cirkitt tab (C49, D-217) be built now from `main`, ahead of PR #127? (A proposal to amend D-560's order.) New fact: #127 targets `feature/bms-model`, not `main`, and retargeted to `main` it conflicts in three files (P5-510).

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Amend D-560: C49 now, #127 later | C49 from `main`; #127 gets a new head on top later | D-217 met now; the Test panel rework can start | #127 needs one more conflict fix | Cirkitt tab shown only in developer mode; flag tests change |
| (b) Keep D-560 | Retarget #127 to `main`, fix conflicts, review, approval at its head, then C49 | One order of work | #127 is large (+573 -176) and removes the Wiring tab; D-217 waits | C49 and #94 rework wait |
| (c) Amend D-560: close #127, C49 now | Keep the System and Wiring tabs as they are | Simplest | Drops the owner-approved BMS System view (Q-058, V-001) | Reverses the Q-058 outcome |

Ron's advice: (a).

**Expansion (D-569).** None; the choice sets the order of software work and the tab's gate, not what the layout can grow to. The advice does not change. (a) also lets the Test panel rework (#94 after C49, D-537 (2)) start sooner; the commissioning register for every device class (T7, P5-508) waits on C49 and that rework (`system-review.md:3727`), and added devices are recorded there.

**Card Q-196 (SAFETY), status open: PQ-502, who watches the train during a supervised delivery run on the full layout, and where do they stand relative to KITT LINK's keyboard?** The route passes through several rooms, so the person typing ON and GO is not expected to see the train (P5-501).

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Operator and escort | Operator at KITT LINK types the prompts; an escort walks with the train within reach of the route e-stops | Meets the two-person rule with clear roles; any screen position; the escort's stop is hardwired | Two people for every run; the escort cannot answer prompts | Route e-stop spacing must suit a walking escort (L5) |
| (b) One person who walks with the train | Prompts answered at the start, then the person follows | One person | Against `CLAUDE.md:56`; prompts during the run cannot be answered | Needs the owner to change the live-test rule |
| (c) Operator with wired route cameras, plus the second person | Wired USB cameras on the Pi shown in a KITT LINK tab | Operator sees more of the route | USB 2.0 reaches at most about 30 m from the Pi (PA-16) against a route of about 72 m (237 ft, D-523; system-review.md:3996), or about 78 m of main on combined route revision 2 (about 255 ft, layout study 6.3b), so cameras can cover only part of the route; video uses the shared USB bandwidth; extends the Pi ground domain; a camera is not a stop | Adds USB devices and hub tiers (PA-15, PA-16); camera link unaudited |

Ron's advice: (a).

**Expansion (D-569).** USB cameras cannot reach past about 30 m from the Pi, already short of the route (about 72 m at D-523, about 78 m of main on revision 2), and each one takes Pi USB capacity that added stations also need (PA-15). Under (a) a longer route asks only for more route e-stops within an escort's reach (L5). (a) remains the expansion-friendly option; the advice does not change.

**Also open and relevant to KITT LINK, covered in other sections of this report:** Q-170 (KITT LINK screen and control enclosure positions; answered "wait for the stakeholder report" with two more locations each to be proposed, D-543); PQ-118 (wired keyboard and mouse, Pi Bluetooth off; deferred to this report by D-544 (4), Ron advises the wired set, about $20 to $30 CAD); Q-181 (how the track power stop latches; needed before the e-stop goes into Cirkitt's data).

**Expansion (D-569), Q-170 and PQ-118.** Every KITT LINK screen is wired to the Pi by HDMI and its keyboard by USB (B.4.2; D-544 (2), D-553 (3)), and the keyboard must be within one USB 2.0 segment (5 m) of the Pi or a hub, or behind an active repeater (HW-3). So each operator position, now or on a grown layout, is tied to the Pi's position by cable reach; the screen model and HDMI length to each candidate position are UNVERIFIED (HW-2). Ron's advice on PQ-118 (the wired set) is unchanged, because a wired set serves one position and adds no radio path to the motion prompts (D.2.11); a later position adds one more wired set. Q-181's expansion result is with its option table (C.3.1).

### B.10 Not verified in this section

1. Nothing was run on a Pi; KITT LINK's GTK behaviour (tabs, lap terminal, Ctrl-C mapping, SIGHUP on close) was read from code only (step 5 unverified item 10).
2. The Cirkitt results in B.5.3 and B.5.4 are step 5's runs on Windows with stub modules, not Linux CI, made on `main` at `8f52c19` and on the PR heads as of 20:06 UTC. #250's ready head `0425bd6` and #93's later heads `04cee58` and `0a186a8` were not re-run there (step 5 unverified item 14). Ron re-checked #93 at `04cee58` (changes needed, B.5.4) and at `0a186a8` (ready, 21:30 UTC, 14:30 Vancouver, UTC-7; `review/pr93-245-review-2026-12-22.md:55-63`), with Cirkitt tests and probes on Windows; #93's GUI side of N2 is UNVERIFIED at runtime (no GTK in the review).
3. The test count (about 1,950 at `01e24ed`) is a count of `def test_` lines in `tests/`, not a test run.
4. The lap's 45 s self-stop on the CSB1 depends on the KITT sketch, which is not yet flashed on the replacement boards (D-553 (2)).
5. Whether the replacement command station CSB1's USB bridge has a serial number, for D-545's fixed names (step 5 unverified item 3).
6. usbmon capture through the Adafruit 2107 isolator (HW-5).
7. #249's review record: none found in `review/`.
8. Whether `LayoutState` ignores reloaded history (S55's plan-side half; step 5 unverified item 1).
9. The O&M reading of D-564 (one manual for both layouts) is Ron's reading, to confirm with the owner.
10. Whether the supervised lap keeps running its stop logic when KITT LINK stops reading its terminal (KITT LINK hung, lap alive); the lap has no watchdog thread (step 5 unverified item 12).
11. Ron's reading that D-441 and D-509 apply on the test oval and supersede the "no e-stop on the test track" wording (P5-502; step 5 unverified item 13). The owner confirms it by approving the wording PR.
12. Whether JMRI DecoderPro uses `flock` when it opens the CSB1 port (B.3.3).
13. Whether every throttle debug action is logged on `main`, as `CLAUDE.md:49-50` requires (B.4.2).
14. Ron's reading of D-569 (every proposal and piece of advice checked for expansion) is to be confirmed with a dashboard row (D-569, proof column).
15. Why the block light logic allows at most 16 blocks (`block_lights.py:77`); the code does not say whether it is set by the board that drives the lights (B.8).
16. EX-RAIL's own limits on route, sensor and turnout ids, and how many track outputs a CSB1 has; the Pi code accepts ids from 1 with no upper bound and track letters A to H (B.8).
17. The open PR heads were not read for count limits in this revision (B.5.4).

