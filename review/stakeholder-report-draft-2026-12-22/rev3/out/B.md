## B. The software: KITT LINK, Cirkitt and the KITT codebase (D-564)

**Basis.** `main` at `2c4fc6d`, the merge of PR #247 at 01:14:07 UTC 2026-12-23 (18:14 Vancouver 2026-12-22, UTC-7; D-610). The code was read for draft 2 at `01e24ed`, the merge of PR #92 at 20:46:39 UTC 2026-12-22 (13:46 Vancouver, UTC-7; D-570), from a read-only copy of the tree. For draft 3 the eleven merges since then (#245 and #93, D-575; #243 and #242, D-591; #248, D-595; #251 and #244, D-597; #250, D-603; #252, D-604; #246, D-607; #247, D-610) were read as the diff `01e24ed..2c4fc6d` with `git show` and `git diff`, read only. They change the Cirkitt modules, their tests and documents, `link_admin.py`, `link_monitor_gui.py`, `link_system.py`, `table_routing.py`, the help text of one `link_monitor.py` flag, `docs/link-monitor.md`, the wiring README, and the wiring, inventory and CSB1 part data files (#245); no other file this section cites. File references are `path:line` at `01e24ed` unless marked "at `2c4fc6d`"; B.10 item 17 lists the cited lines that have moved. Phase 5 step 5 ran its checks on the earlier `main`, `8f52c19` (08:29 UTC (01:29 Vancouver, UTC-7); D-562); #92 added `cirkitt_dcc.py` and its tests and changed only Cirkitt's scope view, its tab and two documents, so step 5's results still describe the checks on `01e24ed` (`system-review.md:3807`). PR states are from the decision rows (each checked on GitHub by Ron at the time) and the review records under `review/` on the coordination branch. Decisions read to D-612 (coordination branch at `5611ae6`), and D-613 to D-624 for draft 3.1 (at `7759a92`). The seven merges after `2c4fc6d` (#257, D-618; #266, D-619; #260, D-620; #255, D-621; #262, D-622; #258, D-623; #259, D-624; `main` at `86dc1b7` after the last, 02:44:47 UTC 2026-12-23 (19:44 Vancouver 2026-12-22, UTC-7)) are listed in B.5.4 from their decision rows and were not re-read; `main` at `2c4fc6d` stays the basis of every code statement in this section. Phase 5 step 5, "KITT LINK as the tool" (`system-review.md:3618-4075`), is the main source for KITT LINK and Cirkitt; its findings are P5-501 to P5-514. Nothing was run on a Pi and nothing was powered: the power ban stands (D-215 as amended by D-451). Code was read, not run, except where a run is cited.

**Who this is for.** Mechanical and electrical engineers who can read code but have not worked on industry software (D-564). Each software term is defined where the text needs it and once in the glossary at the end of this report.

**Future expansion (D-569).** The owner asked that every proposal and every piece of Ron's advice be checked for how easily the full-size layout can grow beyond the 14-turnout build-out of D-554 (more track, turnouts, districts, stations and BOS units, D-501 (2)); safety rules and D-527 come first (D-569). Each option table and piece of advice in this section has an "Expansion (D-569)" line; where growth changes nothing, the line is a short phrase. For the software, growth means the number of blocks, turnouts, districts, nodes and Pi links the code assumes, the id ranges it accepts, and whether the layout is described by data or by code; the limits found on `main` are in one table at the end of B.8. This reading of D-569 is Ron's (see "Owner to confirm" in Section E).

**Use in the O&M manual.** D-564 asks for parts of this section to be reusable in the train's operation and maintenance (O&M) manual, one manual for the test oval and the full-size layout (Ron's reading; see "Owner to confirm" in Section E). Each chapter below is marked:
- **O&M: shared** for text that applies to both layouts as written;
- **O&M: shared, update at full size** for text that is true today for the test oval and needs a full-size section later;
- **Report only** for status, PRs and open questions, which go out of date.

The repository already has a test oval O&M folder, `docs/om/` (products, installation, commissioning, maintenance, full layout, the 2026-12-15 incident; `docs/om/README.md:1-21`). The software chapters here would sit beside those pages. Its full-layout notes describe "a loop of about 100 ft" (`docs/om/README.md:4-5`), which predates D-523 (about 237 ft of main); they need updating when the shared O&M is written.

### B.1 The software in brief

**O&M: shared.**

1. KITT's software is one Git repository, `Kokanee-Integrated-Transport-Team/KITT`. Its branch `main` is the version to be installed on the replacement Pi (approved, D-401, not yet in service); the Pi used before the fault was lost (`CLAUDE.md:110-112`). Most of it is Python that runs on a Raspberry Pi 5; two sketches run on boards: the EX-RAIL sketch on the EX-CSB1 command station and the `kitt_mega` sketch on the hut 0 Arduino Mega (B.2).
2. The EX-CSB1 is the only authority for track power and train motion (D-001; `CLAUDE.md:18-21`). Pi programs decide whether an action is allowed and send commands through one program per serial port. Nothing on the Pi is a stop for people: every stop that protects people must work with the Pi off (D-509; `CLAUDE.md:75`). None of those stops is built yet (B.3.4).
3. KITT LINK is the program the operator looks at. On `main` it is a window that shows what the boards say, places beer orders, keeps users and totals, and starts and stops the supervised lap. It never opens a serial port, and it is labelled "NOT A SAFETY DEVICE" (`services/pi_services/link_monitor.py:70`). Every remote session is view only (D-497) (B.4).
4. Cirkitt is the wiring design and check tool inside KITT LINK (developer mode only, D-217, since #252 merged, D-604) and on the command line. Its results are advice only (D-229). Its wiring data still describe the pre-fault single-CSB1 test track, so it cannot check the decided test oval (P5-511) or the physical connection checks of D-527 (P5-512) (B.5).
5. Every change to `main` goes through a PR, automatic tests, Ron's review, an approval of the exact commit (the owner's, or Ron's for a PR that is not SAFETY or MAJOR and touches no `CLAUDE.md`, power, hardware actions or GitHub settings, D-605), and a merge queue that tests the change against the newest `main` (B.6). The latest change, PR #247, merged this way at 01:14:07 UTC 2026-12-23 (18:14 Vancouver 2026-12-22, UTC-7) (D-610).
6. Several programs that operation depends on are not built: the nine Phase 2 KITT LINK safety fixes (P5-503), the link registry (P5-506), the latch display (P5-507) and the core Alarms tab (P5-133), which must be on `main` before the test oval's first live run (D-574 PQ-503 (a)); the e-stop indication (D-574 PQ-501 (a)); turnout-aware occupancy (D-567 JQ-5 (a)); the operator's written day and the last-known snapshot (P5-505); the CAN reader, the machine link owners and the standing CSB1 writer (B.8).

### B.2 Map of the repository

**O&M: shared** (the folder roles); **Report only** (the counts).

Figure B1 shows the repository's top folders.

![Figure B1. The KITT repository on main at 01e24ed: top folders, what each contains, and where it runs](fig/B1-repository-map.svg)

*Figure B1. The KITT repository on main at 01e24ed: top folders, what each contains, and where it runs. File: fig/B1-repository-map.svg.* The top folders are the same at `2c4fc6d`.

A repository is a folder tree under version control: every change is recorded as a commit with an author, a time and a message, and can be traced and reversed. A branch is a named line of commits. `main` is the branch that is to be installed on the replacement Pi. Ron's records live on a separate branch, `coordination`, which shares no history with `main` and is never merged into it (`CLAUDE.md`, "Working alongside other sessions").

| Folder on `main` | What it contains | Where it runs | O&M use |
|---|---|---|---|
| `services/pi_services/` | Every Pi program: KITT LINK (22 `link_*.py` modules, including `link_monitor.py` and `link_monitor_gui.py`; `kitt_admin.py`, `remote_session.py`); the serial port owners and runs (`dccex_serial.py`, `mega_feed.py`, `supervised_lap.py`, `supervised_drive.py`, `drive_guardian.py`, `lap_scheduler.py`, `prog_reader.py`); occupancy and planning, all dry run (`occupancy.py`, `link_occupancy.py`, `right_of_way.py`, `dispatcher.py`, `dispatch_map.py`, `table_routing.py`); the Throttle window, dry run (`throttle_gui.py`, `throttle_modes.py`, `throttle_auth.py`, `admin_token.py`); orders and records (`beer_orders.py`, `kitt_users.py`, `kitt_backup.py`, `kitt_mute.py`, `kitt_inventory.py`); light logic (`block_lights.py`, `beer_signal.py`, `power_lamp.py`, `pi_temp_bar.py`, `epicac.py`); Cirkitt (18 `cirkitt_*.py` modules at `2c4fc6d`; 17 at `01e24ed`, before #93 added `cirkitt_live.py`); scaffolds (`train_orchestrator.py`, `sensor_gateway.py`, `loadcell_monitor.py`, `display_dashboard.py`) | Raspberry Pi, Python 3.11, standard library only (`CLAUDE.md`, "Code rules") | Program list and start-up |
| `services/orders/`, `services/utils/`, `services/dispatch/` | An order service scaffold (SQLite); `kitt_time.py` (every recorded time in UTC, D-358); MQTT topic names; an example dispatch map | Pi | Time convention |
| `kitt/` | `ex-csb1/myAutomation.ino` and `myConfig.h`, the EX-RAIL sketch for the command station; `layouts/oval-4x8/` (test oval plan, `map.toml`, `diagram.toml`, `occupancy.toml`, signals, and a candidate sketch that is not flashed, `kitt/layouts/oval-4x8/myAutomation.ino:1-5`); loco roster; routes | The sketch runs on the EX-CSB1; the rest is configuration read on the Pi | Layout data, flashing record |
| `firmware/` | `arduino/kitt_mega/kitt_mega.ino`, the hut 0 Mega sketch (BD20 `OCC` lines, RFID `TAG` lines, track power lamp, Pi temperature bar; `firmware/arduino/kitt_mega/README.md:1-12`); bench sketches; older one-job sketches; `elevator_controller`, `fridge_controller`, `lift_controller`, `rfid_reader`, which are MicroPython placeholders in `.ino` files (`firmware/elevator_controller/elevator_controller.ino:1-5`) | Microcontroller boards | Firmware register |
| `hardware/` | `wiring/kitt-system.toml` (the one system model: devices, power and logic links), `wiring/test-track.toml` (wiring level), `wiring/inventory.toml` (every device and its stage); `parts/` (19 part files with pins, pin types and voltage limits); `bom/parts.csv` | Data, read by KITT LINK's System tab and by Cirkitt | Wiring record, parts list |
| `tests/` | 63 `test_*.py` files with 2,192 `def test_` lines at `2c4fc6d` (62 files and 1,954 lines at `01e24ed`; 61 and 1,941 at `8f52c19`); `integration/sim_train_run.py` | Any PC and GitHub CI; never real hardware (`CLAUDE.md`, "Code rules") | How to check an installation |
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

A more detailed view of KITT LINK's parts is on the coordination branch: `review/phase5-steps-3-5/step5-kitt-link-roles.svg` (OUT OF DATE in part, see List of figures).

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
- The kernel names `ttyUSB0` and `ttyACM0` can swap on a replug, and both CSB1 boards share one USB id. D-545 requires a fixed name under `/dev/kitt` for every KITT USB device and an identity check before the first write. The udev rules on `main` are examples only (`deploy/udev/99-kitt-devices.rules:8`). Not built. After `2c4fc6d`, #258 (R-12, D-623) takes the Mega's port from one `/dev/serial/by-id` setting with no `ttyACM0` fallback; the by-id name is UNVERIFIED until read on the new Pi (B.5.4).
- Between runs no program has the CSB1 port, so a CSB1 restart, a power change or a short is not seen (`docs/link-monitor.md:1146-1147`). The standing CSB1 writer that D-441 and D-400 need would change this (P5-103).

**Expansion (D-569):** no effect; the advice stands (one owner per port and fixed names apply per device and set no count). Each added Rev H station or BOS-1 on USB needs its own adapter with a serial number (D-545 (1)), its own owner program (P5-102) and a hub port. PA-15 counts 9 to 12 USB devices for the Pi's four ports, which needs a self-powered hub of 7 or more ports (`system-review.md:1656`); the USB reach at full size is in B.5.6. The owner's open question whether BOS-1 can link by CAN or a Cat cable instead of USB (D-501 (3)) bears on this headroom and is not answered.

#### B.3.4 Where the safety logic lives, and where it must not

**O&M: shared.**

The design puts each protection as close to the hazard as possible. The Pi may refuse an action; it never acts as the stop.

| Protection | Must live in | Must not live in | State on `main` | Basis |
|---|---|---|---|---|
| Master e-stop: drops track and station power | Hardwired circuit | The Pi or KITT LINK | Drafted only as one stop in a CSB1 12 V lead, which does not latch as drawn | D-509; PA-1; Q-181 open |
| Station e-stops (elevator, unloader, lift, fridge, hatches, BOS, wellness room) | Hardwired, each removing its station's motor power; contact also read on Rev H J6 | The Pi | Not designed | D-509, D-518; PA-30 |
| Latching track power stop | Hardware, proven on the bench before the first live run | The Pi | Not built | D-441; PA-1 |
| District latch-off after a trip; power back only on a person's command, given at the booster's own reset button with the booster script holding its outputs off until then (a bench check must show the booster does so, otherwise PQ-104 (a)); a dead district e-stops every loco and powers off that output, until EX-RAIL knows which loco is in which district | CSB1 and boosters | The Pi | Not built; booster districts cannot latch or report | D-441; D-589 (PQ-104 (b), PQ-117 (b)); P5-3, P5-110 |
| Pi-alive expiry and lined latch expiry (the Pi sets "lined" with the D-400 expiry, D-587 PQ-103 (A)); an expiring "block clear" latch per block, set by the Pi from BD20 reports on CAN, so that with the Pi offline every block counts occupied (D-587 PQ-115 (a)) | EX-RAIL on the CSB1 | The Pi alone | Not built; needs one standing CSB1 writer | D-441, D-400, D-587; P5-103 |
| Turnout node keep-alive (node goes passive, points on the spring); the Peco over-centre spring is kept and the servo is powered only during a move | Each turnout node | The Pi | Not built; switch part not buildable as drawn; the servo supply switching part and its pin are UNVERIFIED (D-579) | D-397, D-408, D-579; J-1, J-5, PA-3 |
| Elevator track cut-out on cart at bottom | Hardware, fail-safe | The Pi | Not built | D-506; P5-13, PA-8 |
| Machine passive safe states | Each machine, proven with power removed | The Pi | Not built | D-540; PA-4, PA-5 |
| Never enter an occupied or unknown block | Occupancy logic, with unknown counted as occupied | Guesswork: "Occupancy is never guessed" | Built in `occupancy.py` and `link_occupancy.py`, inside the KITT LINK viewer process (P5-509) | D-001, D-310 |
| Turnout-aware occupancy: a block counts as occupied while a turnout in it is not lined, its frog is dead or its node is silent | Occupancy logic, fed by node reports | Guesswork | Not built; needs node reports (CAN reader, P5-115) and turnouts in the layout model (P5-507) | D-567 JQ-5 (a) |
| Remote sessions cannot move anything | `kitt_admin.may_output` before every output path | | Built (#236, D-512); the Cirkitt tab's Save and Export ask it too (#252, D-604) | D-497, D-495 |
| Live laps and drives refused until their conditions are met | `lap_scheduler.live_run_refusal`, before any port opens | | Built | D-302, D-323 |
| Test oval today | A hand on the track power cut, under the owner's acceptance of 2026-12-11 | | The only stop independent of the Pi | `CLAUDE.md:66-70`; `docs/supervised-drive.md:232`; P5-4 |

The rules that follow for KITT LINK (Phase 5 step 5, from D-509 and `CLAUDE.md:75`):
1. No e-stop, stop or power cut is wired to the Pi or decided by KITT LINK.
2. Any stop state KITT LINK shows comes from a contact read by a board that already has a Pi link, and is an indication only (PQ-501 (a), D-574).
3. KITT LINK's software stops (STOP LAP, the Throttle window's STOP and EMERGENCY STOP) are labelled as software stops and never presented as the e-stop (P5-514).
4. The occupancy engine moves out of the viewer into its own service (P5-107, P5-509).

**Expansion (D-569):** no effect; the four rules stand (each applies per stop or per station and sets no count). Each added station brings its own hardwired e-stop removing its motor power (D-509, D-518) and, on a Rev H, a contact read on J6 that rule 2 can show. The occupancy engine reads its detectors and readers from `occupancy.toml` in the layout folder, checked against that folder's blocks and turnouts (`occupancy.py:88`, `:317-318`; `link_occupancy.py:251`; default folder `kitt/layouts/oval-4x8`, `occupancy.py:1527-1528`), so more blocks are a data change once it moves to its own service.

`CLAUDE.md:56-57`, `docs/SAFETY.md:63` and `CONTRIBUTING.md:18` still say the test track needs no e-stop. Ron's reading is that D-441 and D-509 apply on the test oval and supersede that wording; the owner confirms it by approving the wording PR at its head (P5-502; `system-review.md:3831`). The `CONTRIBUTING.md` line ("an emergency stop is not required") was found in this section's work and is not in P5-502's list. For the full layout `CLAUDE.md:56` still asks for "two people and e-stop access" (F3); D-580 changes the rule to one person for any testing, by a wording PR that can join P5-502's (B.9, Q-196).

**Expansion (D-569):** no effect; the reading stands (the wording decides whether a stop independent of the Pi is required, not what can be added).

### B.4 KITT LINK

**O&M: shared, update at full size** (B.4.1 to B.4.3); **Report only** (B.4.4).

KITT LINK is the program the operator uses at the Pi's screen and keyboard. Its version scheme is `vERA.MAJOR`; a new era starts whenever KITT LINK or its tools newly send commands, and Ron sets every number (`CLAUDE.md`, "Versions and desktop icons"). It starts from the desktop icon, which runs the `run-main` worktree (a second checkout of `main` kept for KITT LINK), not the Pi's main checkout.

#### B.4.1 Tabs: what each does and what it can cause

Twelve tabs are defined (`services/pi_services/link_admin.py:35-39`, the same at `2c4fc6d`). The table is Phase 5 step 5's, shortened and brought to `2c4fc6d`.

| Tab or function | What it shows or does | What it can cause | Gate | State on `main` |
|---|---|---|---|---|
| Monitor | Track plan, blocks, turnouts, sensors, the CSB1 and Mega link panes | Nothing | None | Built |
| Sensors, System, Wiring (draft) | Sensor readings; the system drawing from `kitt-system.toml` | Nothing | None | Built. System draws the pre-fault single-CSB1 model, with the e-stop as a placeholder ("what it cuts: ?") (`kitt-system.toml:73-85`, unchanged at `2c4fc6d`) |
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
| Cirkitt Designer | Wiring design and checks (B.5) | Draft edits saved on the Pi and exported as a patch; build lists exported | Developer mode (D-217); Save draft, Export patch and Build Export refused outside developer mode and in a remote session (D-497) | Built: #252 (C49), merged as `c9b945f` (D-604). The page is built the first time developer mode is on (`link_admin.py:45`, `:56-83` at `2c4fc6d`); `--cirkitt-preview` is accepted and ignored |
| Alarms | Planned: every link, trip, latch and e-stop source | Nothing | Planned | Design only (`docs/kitt-link-alarms.md`); six owner questions on no card. The core tab is required before the first live run (D-574 PQ-503 (a)); e-stop states are to be shown as an indication only (D-574 PQ-501 (a), P5-504) |
| Last-known snapshot (D-258) | Planned | Nothing | Planned | Not built (P5-505) |
| Station debug modes (D-504) | Planned | Relax one station's interlocks | Planned | Not built |
| Throttle panels (D-223, D-295) | Planned: one-word intents (up, down, stop, finish, estop) to the drive | The drive moves a train within its caps | Planned | Design only, PR #130 open; predates D-295, D-358, D-441, D-497, D-504, D-509 and D-545 (P5-514) |

#### B.4.2 Modes

| Mode | How it is entered | What it adds | Ends |
|---|---|---|---|
| Normal | KITT LINK starts | The view tabs, Orders, Console, MUTE, Throttle window | |
| Admin | `admin` on the Console tab, then the Pi password, checked by the Pi's own `sudo` through PAM; KITT stores no password (`CLAUDE.md`, "Private data") | Users & totals, Roster, HALT acknowledge, checked by eye | After 15 min with no activity (`kitt_admin.py:62`) |
| Developer | `dev`, then the Pi password (`docs/permission-modes.md`, owner answer 5) | Test & routes and the Cirkitt Designer tab (D-217; #252, D-604) | After 10 min idle or 60 min in all (`kitt_admin.py:63-64`), or with admin mode; the Cirkitt tab is hidden again when developer mode ends |
| Debug (`CLAUDE.md:49-50`) | Only from admin mode. On `main` this is "throttle debug" in the dry-run Throttle window, opened from KITT LINK in admin mode with a typed CONFIRM (`throttle_modes.py:14-18`, `:110-112`). Station debug modes (D-504) are planned, not built | May relax software interlocks; never the e-stop, the stop sequence or power-off on a fault, and never entry into a block known to be occupied (`throttle_modes.py:110-111`); always logged (`CLAUDE.md:49-50`; whether every throttle debug action is logged on `main` is UNVERIFIED) | With admin mode (`kitt_admin.py:230`), or after 15 min idle (`throttle_modes.py:49`) |
| Remote (any of the above) | Detected: SSH, mosh, tmux, screen, or a running screen-sharing server (`remote_session.py:1-10`) | Nothing: view only in every mode, the Cirkitt tab's Save and Export included. Every stop still works | When the session is no longer remote |

No mode widens an approval: the transport allowlists and the approved drive limits change only through their own design and PR (D-255; `CLAUDE.md`, "No mode widens an approval"). Developer switches X13 (drive into an occupied block by hand) and X14 (throw points without the IR foul check by hand) are allowed in narrow form (D-241) but are not built; until they are, the Throttle window refuses both in every mode (`CLAUDE.md`, "Never enter an occupied block").

The remote check fails closed: if the program cannot read its own process entry, the session counts as remote (`remote_session.py:8-10`). With no SSH (D-544 (2)) and no screen-sharing server (D-553 (3)), every KITT LINK screen is wired to the Pi by HDMI and its keyboard by USB (step 5, HW-7).

#### B.4.3 What KITT LINK can and cannot cause

It can:
- place a beer order (Orders tab, Console), locally only;
- start the supervised lap in developer mode, locally only; the live lap is refused in code (`lap_scheduler.py:677-678`);
- stop every running supervised lap (STOP LAP), in every mode, remote included (D-495);
- send MUTE, change loco priorities, acknowledge the HALT, mark a block clear by eye, restore a backup, all locally and with the mode's gate;
- save Cirkitt drafts and export patches and build lists, in developer mode and locally only (D-217, D-497);
- write the occupancy report that the Throttle window uses for block protection.

It cannot:
- open a serial port, send a DCC command, or move a train, a turnout or a servo (`CLAUDE.md:22-24`; `link_monitor.py:70`);
- act on anything from a remote session (D-497);
- show whether any e-stop, the track power stop, a district latch or an expiry has acted (P5-504); PQ-501 (a) decides that it will show the e-stop states as an indication only (D-574), and the latch display is required before the first live run (D-574 PQ-503 (a));
- show the CAN gateway, the Rev H links or BOS-1: it knows two links, `csb1` and `rfid` (`link_monitor.py:63`; P5-506); the link registry is required before the first live run (D-574 PQ-503 (a)).

Where the operator relies on KITT LINK alone today (none of these is a stop): seeing a link failure (P5-133); seeing occupancy and the HALT; starting and answering the supervised lap; placing orders in person (D-501). If KITT LINK hangs while a lap runs in its terminal, the lap ends by itself on the CSB1 after 45 s only on a CSB1 flashed with the KITT sketch, which is UNVERIFIED on the replacement boards (D-553 (2); step 5 unverified item 11). Whether the lap keeps running its stop logic when KITT LINK stops reading its terminal is also UNVERIFIED; the lap has no watchdog thread (`supervised_lap.py:630`, `:804`; `system-review.md:3690`; step 5 unverified item 12). The hand on the track power cut remains the stop.

KITT LINK adds no board and no USB device. Its own hardware is the Pi, the screen, and the keyboard and mouse; their physical checks are step 5's HW-1 to HW-7. The keyboard must be within one USB 2.0 segment (5 m) of the Pi or a hub, or behind an active repeater (HW-3). At full size the keyboard is also where unloading is confirmed (TAKEN), so it is placed within sight of the pickup and is a train-release trigger (D-574 PQ-306 (a); B.9). The screen model, its mains cord, the HDMI cable length to each candidate position and the keyboard's cable run are UNVERIFIED (HW-2; positions open on Q-170); they wait on joe-braun-FLOW's site measurements (D-600).

#### B.4.4 What KITT LINK must do before live running

Phase 5 step 5 lists twelve items for the test oval (T1 to T12) and six more for the full layout (F1 to F6). The owner decided on PQ-503 (a) which must be on `main` before the test oval's first live run: the nine Phase 2 safety fixes, the link registry, the latch display and the core Alarms tab (D-574):

| # | KITT LINK must | Why | State |
|---|---|---|---|
| T1 | Show every Pi link by its fixed name: command station CSB1, hut 0 Mega, CAN gateway, each Rev H J5, BOS-1 | D-001, D-440, D-545; P5-506; D-501 (2) and D-569 for added stations and BOS units | Two links |
| T3 | Show the lined latch, the latch expiry and the Pi-alive expiry as the CSB1 reports them | D-249, D-400, D-441, D-587; P5-507 | Text meaning only (`link_decode.py:53`) |
| T4 | Show turnout positions only from node point contacts; ASSUMED is unknown | D-249, D-204; S46; point contacts decided as microswitches on the tie-bar side (D-567 JQ-4 (a)) | All ASSUMED_CLOSED (`link_layout.py:438`). Waits on S46 and the node design |
| T5 | Alarms tab with link-silent, trip, latch and e-stop sources | P5-133, D-271 | Design only |
| (P5-503) | The nine Phase 2 safety fixes S39, S46 to S50, S54 to S56 | D-310, D-321, D-326, D-001 | Not on `main` |

The others (snapshot T6, commissioning register T7, station debug modes T8, Cirkitt gate T10, now built by #252, D-604, stop indication T11, decided as indication only by D-574 PQ-501 (a), throttle panels T12) and the full-layout items (a full-layout folder for about 237 ft of main, F1; station machines and the wellness room route, F2; two people, F3, which D-580 changes to one person for any testing, B.9) are in `system-review.md:3715-3743`.

**Expansion (D-569).** T1 sets a ceiling: the two links fixed in the code make each added Rev H station or BOS unit a code change until the registry reads data (B.9, PQ-503). The layout is read from a folder (`link_layout.py:50`; `--layout DIR`, `link_monitor.py:1109`), so F1's full-layout folder and later growth past D-554 are data changes for the viewer; the exceptions are in the table at the end of B.8.

### B.5 Cirkitt

**O&M: shared** (B.5.1, B.5.2); **Report only** (B.5.3 to B.5.6).

#### B.5.1 What it is

Cirkitt (Cirkitt Designer) is KITT's wiring design and check tool. It reads two kinds of file: the wiring description (`hardware/wiring/kitt-system.toml` and the wiring files it includes, today only `test-track.toml`) and the parts library (one TOML file per part in `hardware/parts/`); since #250 it also reads an optional settings file (B.5.5). From these it builds nets, runs checks, draws the wiring and produces build lists (`review/cirkitt-status-2026-12-22.md` section 1.1).

Its scope was accepted by the owner (D-229; `docs/cirkitt/CIRKITT_SCOPE.md`). From that scope:
- **Advice only.** No Cirkitt result arms, allows or switches anything, and no check gates train movement (`cirkitt_checks.py:18-19`; scope section 2).
- **A viewer.** Cirkitt sends no command to any board, opens no serial port and starts no program. Edits go to a draft on the Pi and leave as a patch for a person to commit; Cirkitt never writes repository files (scope section 1 and section 2, item 4). A static test enforces the first part (B.7 and Appendix 3, excerpt 7).

Every result is one of five verdicts: OK, WARN, FAIL, CANNOT CHECK (a fact is missing, and the missing facts are named) or NOT CHECKED (outside the checks, such as mains wiring). A missing value is never filled in with a guess (`cirkitt_checks.py:13-16`).

#### B.5.2 Entry points and how to run it

On the Pi, from the repository folder (CLI forms from each module's `main()` and `docs/cirkitt-designer.md:681`):

```
python3 -m services.pi_services.cirkitt_checks            # link-level checks on kitt-system.toml
python3 -m services.pi_services.cirkitt_checks --json     # the same, as JSON
python3 -m services.pi_services.cirkitt_checks --settings FILE   # with a [settings] table (B.5.5)
python3 -m services.pi_services.cirkitt_erc --nets        # electrical rules check, with every net listed
python3 -m services.pi_services.cirkitt_build --out DIR   # wire list, cut list, labels, BOM, netlist
python3 -m services.pi_services.cirkitt_circuit           # DC current and voltage on every wire (solver)
python3 -m services.pi_services.link_monitor --gui        # KITT LINK; the Cirkitt tab appears in developer mode
```

Each tool takes `--system FILE` to check another system file. `cirkitt_checks` exits 0 with no FAIL, 1 with at least one FAIL, and 2 when the file cannot be read (`cirkitt_checks.py:25`). The command-line tools need no gate. The tab appears only in developer mode (D-217): #252 (C49) built the gate, as the owner chose on PQ-504 (a) (D-574), and merged as `c9b945f` at 00:53:50 UTC 2026-12-23 (17:53 Vancouver 2026-12-22, UTC-7) (D-604). `--cirkitt-preview` stays as an accepted flag that does nothing, so old command lines still work (`link_monitor.py:1118-1119` at `2c4fc6d`). Save draft, Export patch and Build Export are refused outside developer mode and in a remote session (D-497), and Export patch and Build Export check again after their file dialog closes (`link_admin.py:77-83` at `2c4fc6d`; `review/pr250-252-review-2026-12-23.md:66`). In a remote session Build Export is not greyed out; it refuses on click (`:74`).

The modules (`services/pi_services/`): `cirkitt_model.py` (parts, pins, wires, nets), `cirkitt_wire.py` (copper facts: diameter, resistance, ampacity), `cirkitt_checks.py` (link checks and the settings), `cirkitt_wirechecks.py` (per-wire checks), `cirkitt_erc.py` (electrical rules), `cirkitt_inventory.py` (inventory cross-checks), `cirkitt_build.py` (build lists), `cirkitt_mna.py` (circuit solver by modified nodal analysis, written from the textbook method), `cirkitt_circuit.py` (the wiring as a circuit for the solver), `cirkitt_anim.py` and `cirkitt_scope.py` (animated current view and simulated oscilloscope, merged in #90 and #91), `cirkitt_dcc.py` (DCC packets as a track waveform for the scope, and a decoder that reads them back, from the NMRA standards S-9.1 and S-9.2; simulation only, merged in #92, `cirkitt_dcc.py:1-13`), `cirkitt_live.py` (the LIVE panel, read only: colours parts and wires by what KITT LINK hears, merged in #93), `cirkitt_scene.py`, `cirkitt_edit.py`, `cirkitt_toml.py`, `cirkitt_gui.py`, `cirkitt_editor_gui.py` (drawing, draft editor, tab).

#### B.5.3 What it checks today

| Check | What it compares | Default threshold (`cirkitt_checks.py:44-50`; `docs/cirkitt-designer.md` 9.5; the same defaults at `2c4fc6d`, `cirkitt_checks.py:125-148`) |
|---|---|---|
| Wire current | Current against the gauge's 60 degC and 75 degC ratings, derated for bundles; per wire, mains wires are NOT CHECKED (#244, S59) | WARN above the 60 degC rating, FAIL above 75 degC |
| Voltage drop | DC: percent of the supply, out and back. DCC: volts at the booster's trip current | DC 3 % / 5 %; DCC 0.5 V / 1.0 V |
| Short at the far end | Predicted short current at the far end of a DCC wire against the trip current, over the whole feeder path from the booster output; the DCC wire's gauge against the trip current (#242, S58) | At least 2 x the trip current |
| Fuse | Fuse against the wire it protects and its load | |
| Resistor and LED | LED current against the driving pin's limit; resistor power | Resistor at no more than half its rating; LED Vf assumed 1.8 to 3.2 V only when not recorded |
| Supply load | Each supply's load against its rating; trip current against its supply | WARN above 80 % continuous |
| Electrical rules (ERC) | One name per net, outputs fighting, floating inputs, power input with no supply, open collector without pull-up, no-connect pins; a wire that claims a system link must join its two devices. Added since draft 2: a wire to a Pi pin other than USB is an error and the editor refuses it (#243, S60, D-267); a pull-up must return to a supply (#248, C45); a device on a Pi USB path shares the Pi ground unless isolated (#251, D-267); chained bridges make one net and one reachable path, so the D-267 checks find more, never fewer (#246, C46, D-606) | |
| Inventory | Each item's place and pins exist; `occupancy.toml` commissioned flag against inventory stage | |
| Solver | DC currents and voltages; `transient()` checks its start argument (#247, C52) | |

Since #250 (S61) merged as `d1eee08` (D-603), the thresholds are adjustable settings with recommended ranges and hard limits (B.5.5).

Result on `main` `8f52c19`, as run by step 5 (`system-review.md:3771-3779`). #92 changes no check result (`system-review.md:3807`):

| Tool | Result |
|---|---|
| `cirkitt_checks` | FAIL 0, WARN 0, OK 1, CANNOT CHECK 33, NOT CHECKED 3 (the mains links P1 to P3). 37 facts to record. The one OK (track power lamps on Mega D31 to D33 through 220 ohm) depends on an assumed LED forward voltage |
| `cirkitt_erc` | 5 parts, 6 wires (all placeholders), 4 nets; ERROR 0, OK 4, CANNOT CHECK 1, INFO 1 ("24 of 27 links have no wires yet") |
| `cirkitt_build` | Lists written, headed "DRAFT: 6 of 6 wires are placeholders. Do not wire from these lists"; 19 system devices in no wiring file |
| `cirkitt_circuit` | Every wire 0 A: no load recorded |
| Tests | 159 run, OK, 4 skipped (GTK) |

Step 5's runs of the stack PR heads changed no FAIL, WARN or OK verdict; #242, #244 and #250 added five CANNOT CHECK rows (33 to 38) that name missing facts (`system-review.md:3643`, `:3809`). The tools were not re-run on `main` at `2c4fc6d` for this draft (B.10). The wiring data still describe the pre-fault single-CSB1 test track (#245 added notes only), every wire is a placeholder, and so Cirkitt can check nothing electrical about the layout as decided (P5-511).

#### B.5.4 The Cirkitt PR stack: merged, and the work that follows

Every PR of the Cirkitt stack that D-537 and D-560 ordered has merged, except C48 (#249), which is being rebuilt from `main` (D-607) and in draft 3.1 has merged as #255 (D-621); the other D-537 items follow the table. The PRs close false OKs that would appear once gauges, lengths, mains wires, a Pi or supplies are recorded. A *stacked* PR is built on another open PR and merges after it (D-560); as each base merged, Bassam II retargeted the next PR to `main` with its head unchanged, so Ron's review at that head stood (D-591). Step 5 ran the stack heads of 20:06 UTC (13:06 Vancouver, UTC-7) on the real files (`system-review.md:3803-3818`); later heads were checked in Ron's review rounds, which ran the Cirkitt tests at those heads, not the step 5 checks on the real files (for example #250 at `0425bd6`: 253 run, OK, 3 skipped, `review/pr244-250-review-2026-12-22.md:134`; #93 at `0a186a8`: 202 OK, 5 skipped, `review/pr93-245-review-2026-12-22.md:57`).

| PR | What it changes | Approved at head | Merged |
|---|---|---|---|
| #245 | Data: stale facts in the wiring and CSB1 files (outside the Cirkitt code) | Owner at `945fc4f` (D-572) | `2fb7d2f`, 22:09:18 UTC 2026-12-22 (15:09 Vancouver, UTC-7) (D-575) |
| #93 | LIVE panel, read only: colours parts and wires by what KITT LINK hears. Earlier rounds found a stale reading shown as OK (L1) and, as a SAFETY blocker, track wires that could read green with a stale current (N1); at `0a186a8` a stale or pre-power-on current reads STALE, and N2 (the view froze when the wiring did not load) is fixed in code, GUI side UNVERIFIED at runtime (`review/pr93-245-review-2026-12-22.md:55-74`) | Owner at `0a186a8` (D-573) | `c5683a6`, 22:09:18 UTC 2026-12-22 (15:09 Vancouver, UTC-7) (D-575) |
| #243 | S60: a wire to a Pi pin other than USB is an ERC error; the editor refuses it (D-267) | Owner at `5253c24` (D-576) | `15ae192`, 23:33:02 UTC 2026-12-22 (16:33 Vancouver, UTC-7) (D-591) |
| #242 | S58: DCC checks over the whole feeder path; trip current against the wire. Q-191 (D-566): 20 AWG accepted where the check shows WARN, against Ron's advice (a) 18 AWG; the check still reads WARN; the 20 AWG rating is UNVERIFIED and must be confirmed from the maker's datasheet for the cable bought before it is installed (D-527) | Owner at `388ef24` (D-588) | `d8878c8`, 23:33:58 UTC 2026-12-22 (16:33 Vancouver, UTC-7) (D-591) |
| #248 | C45: a pull-up must return to a supply | Owner at `ce5f6d7` (D-592) | `67f646f`, 23:41:41 UTC 2026-12-22 (16:41 Vancouver, UTC-7) (D-595) |
| #251 | A device on a Pi USB path shares the Pi ground unless isolated (D-267); shares `cirkitt_erc.py` with #248, which merged first | Owner at `4115f84` (D-593) | `e0513c0`, 23:43:46 UTC 2026-12-22 (16:43 Vancouver, UTC-7) (D-597) |
| #244 | S59: mains wires NOT CHECKED per wire. Ready after round 3 (tests only; `review/pr244-250-review-2026-12-22.md:107-117`) | Owner at `08a9ec9` (D-594) | `7ee8490`, 23:43:46 UTC 2026-12-22 (16:43 Vancouver, UTC-7) (D-597) |
| #250 | S61: thresholds as settings with recommended ranges and hard limits (D-334), with D-578's loose-side hard limits (B.5.5). Ready at `0425bd6` in round 4, then a round for D-578 and the minors F1 to F6 and NF1 to NF3; a merge of `main` into the PR at `733112d`, against start-here rule 2, was left in place and the whole diff reviewed; ready at `11539b3` in round 6 (`review/pr250-252-review-2026-12-23.md:7`, `:51-60`) | Owner at `11539b3` (D-601) | `d1eee08`, 00:52:19 UTC 2026-12-23 (17:52 Vancouver 2026-12-22, UTC-7) (D-603) |
| #252 | C49: the Cirkitt tab only in developer mode (D-217, D-574 PQ-504 (a)); remote sessions refused Save, Export patch and Build Export (D-497). Round 1 found the remote write path (C49-1, blocking) and no running test of the gate (C49-2); both fixed at `14f26bd` (`review/pr250-252-review-2026-12-23.md:38-44`, `:62-77`) | Owner at `14f26bd` (D-602) | `c9b945f`, 00:53:50 UTC 2026-12-23 (17:53 Vancouver 2026-12-22, UTC-7) (D-604) |
| #246 | C46: chained bridges make one net and one reachable path. Its head moved from `52da1c5` to `2cc21b8` by one commit that resolved a test-file conflict with `main` (`handoff/ron.md:6`) | Ron at `2cc21b8` under D-605 (D-606), its first use | `c9923e6`, 00:59:56 UTC 2026-12-23 (17:59 Vancouver 2026-12-22, UTC-7) (D-607) |
| #247 | C52: the solver's `transient()` checks its start argument; re-checked against `main`, 58 tests OK, 1 skipped | Owner at `91d4124` (D-609) | `2c4fc6d`, 01:14:07 UTC 2026-12-23 (18:14 Vancouver 2026-12-22, UTC-7) (D-610) |
| #249 | C48: inventory cross-checks (was stacked on #246; head `9b52df0` at draft 2) | None; no review record was found for it (UNVERIFIED) | Not merged. After #246 merged it conflicted with `main`'s S61 and C49 code in `cirkitt_gui.py`, so Ron chose to rebuild it as a new PR from `main` (D-607; as D-537 and D-559 did). Rebuilt as #255, merged (D-621, below) |
| #257 | SAFETY: Cirkitt checks of a board's 5 V regulator heat and USB back-feed (the regulator check salvaged from #120). The approval also covers three settings, all UNVERIFIED: `rail_v_tolerance_pct` 5 % (range 2 to 10 %), `regulator_warn_share` 0.5 (0.25 to 0.75), `regulator_example_v` 9 V (7 to 12 V) | Owner at `23880a7` (D-618) | `d8a6d86`, 02:41:25 UTC 2026-12-23 (19:41 Vancouver 2026-12-22, UTC-7) (D-618) |
| #266 | Docs: the Cirkitt designer and status file brought up to date (backlog 2) | Owner at `3759d4c` (D-619) | `e226f8e`, 02:41:25 UTC 2026-12-23 (19:41 Vancouver 2026-12-22, UTC-7) (D-619) |
| #260 | Cirkitt wiring data salvaged from #96 and #98 | Owner at `104761c` (D-620) | `64e52b0`, 02:42:20 UTC 2026-12-23 (19:42 Vancouver 2026-12-22, UTC-7) (D-620) |
| #255 | C48: Cirkitt inventory cross-checks, rebuilt from `main`, replaces #249 | Owner at `d2164e3` (D-621) | `7aec720`, 02:43:01 UTC 2026-12-23 (19:43 Vancouver 2026-12-22, UTC-7) (D-621) |
| #262 | Cirkitt: three small code fixes (backlog 3) | Owner at `40ab53b` (D-622) | `878ed8f`, 02:43:01 UTC 2026-12-23 (19:43 Vancouver 2026-12-22, UTC-7) (D-622) |
| #258 | SAFETY, R-12: the Mega's port from one `/dev/serial/by-id` setting. The Mega's by-id name stays UNVERIFIED until read on the new Pi; a clone with a CH340 makes the service refuse to start (fails safe) | Owner at `19d3cf2` (D-623) | `bd22de0`, 02:43:59 UTC 2026-12-23 (19:43 Vancouver 2026-12-22, UTC-7) (D-623) |
| #259 | Tests: read the GUI source as UTF-8 in `test_link_admin` (the Windows encoding fix) | Owner at `be43759` (D-624) | `86dc1b7`, 02:44:47 UTC 2026-12-23 (19:44 Vancouver 2026-12-22, UTC-7) (D-624) |

The seven rows from #257 were added in draft 3.1 from decisions D-618 to D-624: each was queued by Bassam II under D-599 and its merge checked on GitHub by Ron XXI; none was re-read for this section. #118 (block occupancy light fixture, OpenSCAD; docs and a picture) was approved by Ron at `8451b4e` under D-605 and not queued, because Claude Code's auto mode blocked the queue message as a merge on Ron's own approval; it waits for the owner's approval row at that head or the owner's word on how D-605 queue calls are sent (D-613).

Also from D-537: #94 (Test panel) is to be closed and redone from `main` after C49 (D-537 (2)); C49 has merged, so the rework can start. #96, #98 and #120 are to be closed and salvaged into two PRs from `main`, wiring data and the regulator check after S61 (D-537 (3)); S61 has merged. #97 stays open until after Phase 5 (D-537 (5)). #127 (KITT LINK System tab) follows C49 (D-574 PQ-504 (a)). Since then #96 and #98 have been closed with the closing notes the owner had seen, their source branches kept (02:34 UTC 2026-12-23 (19:34 Vancouver 2026-12-22, UTC-7), D-617); their wiring data merged in #260 (D-620). The regulator check, salvaged from #120, merged in #257 (D-618). #120's closure is not part of D-617.

**Work that follows (D-612).** The owner asked at 01:22 UTC 2026-12-23 (18:22 Vancouver 2026-12-22, UTC-7) for as much work as possible to advance on Cirkitt (D-612). Ron's reading: the follow-up PRs that waited for the owner's go open now, and the open Cirkitt work runs in parallel:
1. mains identification and an ERC voltage-domain check, from the #244 record (F1, N2, N5, N6, F6, F7, N3, N4, M2);
2. the C48 rebuild, replacing #249;
3. the #94 Test panel rework from `main`;
4. the #96, #98 and #120 salvage into two PRs (wiring data; the regulator check);
5. the Windows encoding fix for two `link_admin` tests (B.6.1).

Bassam II runs workers for them from 01:40 UTC 2026-12-23 (18:40 Vancouver 2026-12-22, UTC-7) (`handoff/ron.md:6`); no PR numbers are recorded yet (decisions to D-612). Each PR goes through Ron's review, an approval at its head (D-605) and Bassam II's queue (D-599). By D-624 items 2, 4 and 5 have merged: the C48 rebuild as #255 (D-621), the salvage as #260 and #257 (D-620, D-618) and the encoding fix as #259 (D-624); #262 (backlog 3) and #266 (docs) merged with them (D-622, D-619). No merge is recorded for items 1 and 3. The main-side KITT LINK follow-up from #93 (System page `track:main` text with a stale current; `link_system.py:350` and `:397` read a negative age as OK, `:356` and `:403` at `2c4fc6d`; with #93's minors F1 to F8) is still to be written (`handoff/ron.md:128`, item 9 (b)).

**Expansion (D-569):** no effect for the merges; they change how wiring is checked and shown, not what the layout can hold. One limit is recorded: #93's LIVE compare is keyed by track letter only (M3, left open by D-440; `review/pr93-245-review-2026-12-22.md:45`, `:61`), and it reads track A for `track:main` (`:59`), so each district (three plus PROG on the test oval across two CSB1 boards, D-440, and more at full size) needs its own key in that compare once districts are in the wiring data (P5-511); how M3 is closed is not designed. The merged code was not read for other count limits (UNVERIFIED).

#### B.5.5 The settings work: #250, D-334 and Q-192 (answered, D-578)

D-334 (owner, confirmed on Q-138): Cirkitt's thresholds become adjustable settings, each with a recommended range; a value outside the range is flagged on every report. #250 (S61) builds this and merged as `d1eee08` (D-603). The defaults are today's values. Settings are read from `hardware/wiring/cirkitt-settings.toml` when that file exists, or from a file named with `--settings`; otherwise the defaults apply. No settings file is on `main` (`cirkitt_checks.py:159`, `:234-243` at `2c4fc6d`). A value outside its hard limits, an unknown name or a fixed code limit (such as the NEC 240.4(D) ceilings) is refused; nothing is clamped (`cirkitt_checks.py:93-104` at `2c4fc6d`).

The round 1 review of #250 found that on the loose (less safe) side several hard limits sat far past the range, so a much less safe value would be accepted and only flagged (`review/pr244-250-review-2026-12-22.md`, "Loose-side hard limits"). Q-192 put this to the owner. The last column is the code on `main` at `2c4fc6d` (`cirkitt_checks.py:125-148`):

| Setting | Recommended range | Loose-side hard limit in #250 before Q-192 | Effect of the loosest value then accepted | Loose-side hard limit on `main` (D-578) |
|---|---|---|---|---|
| `short_margin` | 2.0 to 4.0 | 1.0 | The WARN band disappears; a 5.6 A predicted short against a 5 A trip reads OK | 2.0 |
| `wire_heat_warn_share`, `wire_heat_fail_share` | 0.5 to 1.0 | 1.0 | Already at the range end; no change under any option (`review/pr244-250-review-2026-12-22.md:60`) | 1.0 |
| `led_vf_min_v` | 1.5 to 2.0 V | 5.0 V | 3.2 V hides a 32 mA pin current against a 20 mA limit | 2.0 V |
| `psu_warn_share` | 0.5 to 0.9 | 1.0 | WARN band gone; only the FAIL above 100 % remains | 0.9 |
| `resistor_derate` | 0.25 to 0.5 | 1.0 | Resistor overload is WARN only, even above 100 % | 0.5 |
| DC drop warn / fail | up to 5 / 8 % | 20 % | A 20 % drop accepted | 5.0 / 8.0 % |
| DCC drop warn / fail | up to 1.0 / 2.0 V | 5 V | A 5 V drop at trip accepted | 1.0 / 2.0 V |

**Q-192 (SAFETY), answered (a) at 22:25 UTC 2026-12-22 (15:25 Vancouver, UTC-7), as Ron advised (D-578).** A value looser than the recommended range is refused; a stricter value outside the range is still accepted and flagged on every report. This amends D-334's words: a loose out-of-range value is refused, not flagged. `short_margin`, `resistor_derate` and both wire heat shares can only be tightened from today's values. The answer also approves the recommended ranges and defaults in #250's PR body table (D-557). #250 then had its D-578 round and merged (B.5.4). The options as put on the card:

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Loose-side hard limits at the range ends (chosen, D-578) | `short_margin` 2.0, `psu_warn_share` 0.9, `resistor_derate` 0.5, DC drop 5.0 / 8.0 %, DCC drop 1.0 / 2.0 V, `led_vf_min_v` 2.0. A looser value is refused; a stricter value outside the range is accepted and flagged | A less safe value is never one setting away | Narrows D-334's words: `short_margin`, `resistor_derate` and the two wire heat shares (table above) can only be tightened from today's values | A new #250 round to move the limits; one test moves to a value still accepted |
| (b) A bounded loose band | `short_margin` 1.5, `psu_warn_share` 0.95, `resistor_derate` 0.75, DC drop 10 %, DCC drop 2.5 V, flagged on every report; `led_vf_min_v` capped at 2.0 | Some loosening allowed, never switching a check off | A loose value still weakens a WARN band | A new #250 round |
| (c) As the PR is | Any value inside the hard limits accepted; loose values flagged only (D-334 as written) | No further change | A loose `short_margin` or `psu_warn_share` removes the WARN band; a high `led_vf_min_v` hides a pin overcurrent FAIL | Minor items go to a small follow-up PR |
| (d) Change the ranges themselves | The owner states new ranges (say which in the note) | The owner sets the bands directly | Needs the new ranges stated and a new #250 round; the hard limit question remains for the new ranges | A new #250 round |
| Wait for stakeholder report | Deferred to this report (D-526) | Stakeholder discussion first | #250 stays unmerged and the thresholds stay fixed constants | #250 waits |

Ron's advice was (a): these are safety checks; a stricter value outside the range stays possible and is flagged, so D-334's flexibility remains on the safe side (card Q-192).

**Expansion (D-569):** no effect; the advice stands (the settings judge wiring, they set no count). One settings file serves the whole system; a longer full-size feeder whose drop exceeds the range reads WARN or FAIL, and under (a) cannot be hidden by loosening the setting, so the answer is heavier wire or another feeder.

#### B.5.6 What Cirkitt cannot check yet

| Check needed | Why (ids) | State |
|---|---|---|
| The decided test oval at all | P5-511: no booster or RailSync, no districts A1, A2, B2, no district detectors, no turnout nodes, CAN bus, 12 V node supply or isolators, no Rev H or BOS-1, no station e-stops; link P14 has no net | Needs a test-oval wiring data PR built from D-440 and the item J part sheets (`review/part-sheets-item-j/`); the #96, #98, #120 salvage includes a wiring data PR (D-537 (3), D-612); it merged as #260 (`64e52b0`, D-620), not re-read here, so what it adds of the decided oval is UNVERIFIED |
| Connector mating: family, pin count, keying | PA-6 (Rev H J5 lead fits J3), PA-29 | Some connector facts recorded; no check reads them |
| Logic levels between driver and receiver | J-14, J-32, PA-17, PA-46 | Not built |
| Isolation domains and barrier ratings | P5-24, PA-14, PA-42 | #251 (merged, D-597) adds the first rule (Pi USB ground); an ERC voltage-domain check is in the D-612 work; no ratings. #257 (merged, D-618) adds checks of a board's 5 V regulator heat and USB back-feed, not re-read here |
| USB port count and the shared 1.6 A budget | PA-15, P5-43, P5-152 | Not modelled |
| Bus length per link type (USB segments and hub tiers, CAN length and stubs) | PA-16, PA-39, J-16, P5-139 | Not modelled |
| E-stop contacts, relay ratings and latching | PA-1, PA-30, D-441, D-509 | Not modelled |
| Districts, boosters, trip settings, latches | D-440, D-441 | Not in the wiring data |
| Turnouts, frogs, track geometry | D-541 (allowed, advice only) | Not built |
| Mains wiring | Q-012 | NOT CHECKED by design; #244 (merged, D-597) makes it so per wire; mains identification is in the D-612 work |
| Commissioning steps (Test panel) | X12, D-537 (2) | #94 to be redone from `main`; unblocked since C49 merged (D-604, D-612) |

P5-512 recommends adding ERC rules in this order, after the hardware-library schema: (1) connector collision, (2) logic level, (3) isolation domain and rating, (4) USB port count and budget, (5) bus length with each isolator counted as a hub tier. Each stays advice only (D-229) and reports CANNOT CHECK when a fact is missing. Until then the physical connection audit (D-527) stays a manual job.

**Expansion (D-569).** The order is unchanged: rules (1) to (3) catch faults that can damage parts or people (a J5 lead in J3, PA-6) and come first under D-569's rule that safety and D-527 lead. Rules (4) and (5) would show growth headroom as it is used up: PA-15 counts 9 to 12 USB devices on the Pi's four ports (`system-review.md:1656`); PA-16 finds the full-size station links longer than one USB segment, and one of its fixes (adapters at the boards with a station hub fed through an active repeater) comes to about four hub tiers (`system-review.md:1658`); the CAN chain at full build-out is about 64 to 71 m installed with 17 to 22 nodes against 168 to 198 m allowed (`system-review.md:3206`). The full-size lengths wait on joe-braun-FLOW's site measurements (D-600). The wiring data grows by file: `kitt-system.toml` lists the wiring files it includes (`hardware/wiring/kitt-system.toml:27`, today `test-track.toml` only), each in the same folder (`cirkitt_model.py:345-355`), so full-size and later wiring can be added as more files without a code change.

### B.6 How the code is tested and changed

**O&M: shared** (B.6.1, B.6.2); **Report only** (B.6.3).

Figure B3 shows how a change reaches `main`.

![Figure B3. How a code change reaches main: branch, tests, review, the owner's approval at the PR head, and the merge queue](fig/B3-change-process.svg)

*Figure B3. How a code change reaches main: branch, tests, review, the owner's approval at the PR head, and the merge queue. File: fig/B3-change-process.svg.* The figure is OUT OF DATE in part: since D-605 Ron approves PRs that are not SAFETY or MAJOR and touch no `CLAUDE.md`, power, hardware actions or GitHub settings, and since D-599 Bassam II adds approved PRs to the queue (B.6.2).

#### B.6.1 Tests

A *unit test* is a small program that runs one piece of code with known inputs and checks the output. KITT's tests are in `tests/unit/` and run with:

```
python -m unittest discover -s tests -p "test_*.py"
```

Rules from `CLAUDE.md` ("Code rules"): tests are run before every PR; CI runs the same command on Python 3.11; tests never open real hardware and use fakes or demo modes (`--demo`, `--no-*`). Some tests read the source code itself to enforce a safety rule: no viewer or Cirkitt module may import a serial, pty or fcntl module, use a transport or lamp write-path name, open a device, start a program or send a signal. The viewer's rules are in `tests/unit/test_link_monitor.py:446-505` (class `StaticSafetyTests` at `:455`) and `tests/unit/test_link_debug.py:572` (class `LaunchSafetyTests`); Cirkitt's modules are held to the same rules in `tests/unit/test_cirkitt_checks.py:279-332` (`:1536-1589` at `2c4fc6d`) (B.7 and Appendix 3, excerpt 7). Sockets are not forbidden: KITT LINK listens for tap datagrams on a local socket by design. Tests of the GTK windows are skipped on CI because GTK is not installed there (`review/cirkitt-status-2026-12-22.md` section 1.3; planned fix C55); #252 added a test of the Cirkitt tab gate that needs no display (`review/pr250-252-review-2026-12-23.md:67`). On the Windows workstation two `link_admin` tests fail because they read a GUI source file without an encoding; they pass on CI (Linux), and a one-line fix is in the D-612 work (D-604; `review/pr250-252-review-2026-12-23.md:69`, `:79`).

#### B.6.2 From a branch to `main`

1. **Branch.** Work is done on a branch named `member/<github-login>/<topic>`, in the author's own clone or worktree. Nobody pushes to `main` (`CLAUDE.md`, "Branches").
2. **Pull request.** A PR asks for the branch to be merged into `main`. Each push to it makes a new *head* (the newest commit).
3. **CI.** GitHub runs the `tests` job on the head (`.github/workflows/ci.yml`). It is a required check: a failure blocks the merge (D-281).
4. **Review.** Ron reviews the head, usually in adversarial rounds recorded under `review/` on the coordination branch, and gives a verdict: ready, or changes needed with numbered findings. A change to the safety rules or the project fundamentals needs the owner (`CLAUDE.md`, "What needs someone else").
5. **Approval at the head.** A merge needs an approval of the PR at its current head; a new push needs a new approval. The owner approves from the owner's own login (a PR review, or a PR or issue comment) or by a dashboard row in the owner's own `members/<uid>/` area; a relayed message is not an approval (`CLAUDE.md`, "What counts as an approval"). Since D-605, at 00:55 UTC 2026-12-23 (17:55 Vancouver 2026-12-22, UTC-7), Ron approves a PR for the owner when Ron's review finds it ready at its current head and CI has passed there; Ron records the approval in `decisions.md` (PR, head, review record) and tells the owner, and writes no row under the owner's uid. The owner's own approval is still required for every PR marked SAFETY or MAJOR and for any PR that touches `CLAUDE.md`, power, hardware actions or GitHub settings (D-605).
6. **Merge queue.** Once Ron's review is ready at the current head and the approval exists at that same head, Ron tells Bassam II, and Bassam II adds the PR to the merge queue on `main` with that head as the expected head; never a direct merge and never an admin bypass (D-599). No separate go from the owner is needed: D-599 dropped the "Go: queue" step of D-590. The queue builds the PR merged with the newest `main`, runs `tests` again, and merges it with a merge commit (D-234, D-281). A PR therefore does not need `main` merged into it first. Ron records each merge in `decisions.md`.
7. **After the merge.** On the Pi, the `run-main` worktree is moved to the new `main` and KITT LINK is restarted there; Ron sets any version tag (`CLAUDE.md`, "Versions and desktop icons").

`CLAUDE.md:123-126` on `main` still says that a merge needs the owner's approval and that only Ron adds PRs to the queue. D-605 and D-599 change both; no wording PR for them is recorded in the decisions read (to D-624).

Who does what. Ron reviews every PR, approves under D-605, records decisions and merges in `decisions.md`, and keeps `questions.md` and the other Ron-only files. Bassam II keeps the dashboard (page publishes, heartbeat, decision log `dlog`, question cards and answers, `meta/phases`, `meta/prs`, `meta/prmap` and the approval order; D-490, D-598) and queues approved PRs (D-599). Anything posted under the owner's login (task notices, PR notes and closing notes, issue and PR comments) is shown to the owner in full first and posted only after the owner's yes, by Ron, Bassam II and every session Ron runs (D-608).

Stacked Cirkitt PRs merge strictly in order, each at an approval at its head; a stacked PR whose base changes gets a new head, Ron's re-review and a fresh approval (D-560). Votes of core users are no longer needed for removals or refactors: the owner's yes is enough (D-516). `CLAUDE.md:126` still says "Refactoring or removing code needs a majority vote of core users"; D-516 replaces it, and the wording PR it calls for is pending, so a reader of `CLAUDE.md` will find the two in conflict until it merges.

Hardware actions are outside this process. Flashing a board, opening a port, powering the track, moving a train or changing wiring needs the yes of the owner or the person at the hardware, directly in the session doing it; flashing also needs the owner and a saved backup of the current firmware (`CLAUDE.md`, "What needs someone else"). Merged code changes none of this.

#### B.6.3 Delegation, for the record

D-561 let Ron approve and queue Cirkitt PRs for two Ron sessions under stated conditions; it has ended. D-565 (#92 at `d9681d9`) was the first Cirkitt approval by the owner after it; #92 was queued at 20:44:45 UTC (13:44 Vancouver, UTC-7) on the owner's go in Ron's session and merged as `01e24ed` at 20:46:39 UTC 2026-12-22 (13:46 Vancouver, UTC-7) (D-565, D-570). D-590, at 23:29 UTC 2026-12-22 (16:29 Vancouver, UTC-7), added a "Queue now" button whose row was the owner's go; D-598 moved the board to Bassam II and D-599 dropped the go step within the hour. The owner still clicked "Go: queue" for #250 and #252, which D-599 no longer requires (D-601, D-602). D-605 is the standing delegation now (B.6.2). Its first use was #246 at `2cc21b8` (D-606), merged as `c9923e6` (D-607); #247 was approved by the owner (D-609).

### B.7 Code excerpts: the safety ideas in the code

**O&M: shared** (the ideas). The eight excerpts are reproduced in full, each with what it shows, in Appendix 3; the line numbers are for `main` at `01e24ed` (the same as at `8f52c19` for every file quoted). At `2c4fc6d` excerpts 1 to 5 and 8 are unchanged; the files of excerpts 6 and 7 were changed by the merges (B.10 item 17). In short:

| Excerpt | The safety idea | Where on `main` |
|---|---|---|
| 1 | A stale or doubtful occupancy report makes every block UNKNOWN, and UNKNOWN counts as occupied (D-001) | `services/pi_services/link_occupancy.py:137-145` |
| 2 | A block with no proof is UNKNOWN, never CLEAR | `services/pi_services/occupancy.py:1156-1166` |
| 3 | One owner per serial port | `services/pi_services/dccex_serial.py:222-228` |
| 4 | A remote session is view only; stops never call the check | `services/pi_services/kitt_admin.py:265-276` |
| 5 | Live runs are refused in code until their conditions are recorded | `services/pi_services/lap_scheduler.py:677-678` and `:684-693` |
| 6 | Cirkitt names what it is missing (CANNOT CHECK), the value Q-192 is about | `services/pi_services/cirkitt_checks.py:275-286`; at `2c4fc6d` the same idea in `check_short`, now over the whole feeder path with the `short_margin` setting (`cirkitt_checks.py:1086-1112`) |
| 7 | A test that reads the code to keep Cirkitt a viewer | `tests/unit/test_cirkitt_checks.py:307-316` (`:1564-1573` at `2c4fc6d`, unchanged text) |
| 8 | The tap never blocks the program that stops the train | `services/pi_services/link_tap.py:8-12` |

Two open gaps are named with the excerpts: a missing or damaged occupancy file returns no report at all, and the Throttle then still falls back to last-seen FREE until S47 lands (excerpt 1; P5-503, P5-509); and the exclusive serial mode is used by the supervised drive and `prog_reader` but not by the supervised lap and the dispatcher (excerpt 3; B.3.3).

### B.8 What is not built yet that operation depends on

**Report only** (this list shrinks as work lands).

| Item | What it is for | Finding or decision | Waits on |
|---|---|---|---|
| Nine Phase 2 KITT LINK safety fixes: S39 (damaged halt file drops the latch), S46 (assumed turnouts used as set), S47 (no usable report falls back to last-seen FREE), S48 (assumed placement only in throttle debug), S49 (checked by eye in developer mode only, expiring, no preselection), S50 (lap gate counts a port free when holders could not be read), S54 (`--log` and `--replay` refuse device paths), S55 (reloaded history reaches the plan and loco book), S56 (viewer pins) | Correct block protection and history handling before the Throttle is armed or any live run | P5-503; D-310, D-321, D-326, D-001; required before the first live run (D-574 PQ-503 (a)) | PRs |
| Written operator's day: start, power-up order, trip recovery, e-stop reset, shutdown | A procedure for every day of running | P5-505; `docs/SAFETY.md:78-81` lists the reset procedure as missing | Q-181 for the e-stop reset; Q-164 answered (D-589; trip recovery in B.3.4) |
| Last-known snapshot written by KITT LINK, and the CHECKED gate | Safe start | D-258, D-306; P5-505, P5-52 | PR |
| Link registry with fixed names, one pane and staleness per link; usbmon bound to a port path | See every Pi link | P5-506; D-545; required before the first live run (D-574 PQ-503 (a)) | Link owners (P5-102, P5-115) |
| Districts, latch state, expiries and node point contacts in the layout model; the latch display | See what the CSB1 and nodes report | P5-507; D-249, D-400, D-440, D-441, D-587; district names such as CS-MAIN and CS-PROG (D-589 PQ-123 (a), D-567 JQ-8 (a)); the latch display is required before the first live run (D-574 PQ-503 (a)) | Node, CAN and district detector designs (item J, PA-26) |
| E-stop indication: station states from each Rev H's J6 input over J5, and a status contact on the master stop and on the track power stop; indication only, never a stop path through the Pi | The operator sees which stop has acted | D-574 PQ-501 (a); D-509; P5-504 | Rev H firmware and link specs; two hut 0 Mega inputs (UNVERIFIED, HW-6); status contact parts |
| Commissioning register by device class | Record every device's commissioning | P5-508; D-534 | Power (D-451) for the tests themselves; the #94 Test panel rework (`system-review.md:3727`) |
| Occupancy engine in its own service | Block protection that does not depend on the viewer | P5-107, P5-509 | S47 first |
| Turnout-aware occupancy: a block counts as occupied while a turnout in it is not lined, its frog is dead or its node is silent | Block protection through turnouts | D-567 JQ-5 (a) | Node reports (CAN reader, P5-115); turnouts in the layout model (P5-507) |
| Exclusive open of the CSB1 port by the supervised lap, or `CLAUDE.md:86` corrected to say only the drive and `prog_reader` set `TIOCEXCL` | During a lap, a program that does not use `flock` can open the CSB1 port (B.3.3) | Found in the check of this section; no finding id yet | A PR (code or wording) for the owner's approval |
| Test-oval wiring data for Cirkitt | Cirkitt can check the decided oval | P5-511 | D-440 data PR (the D-612 salvage includes a wiring data PR, merged as #260, D-620, not re-read); Q-181 for the e-stop |
| D-527 checks in Cirkitt | Connectors, logic levels, isolation, port budgets, bus lengths | P5-512 | Hardware-library schema; the ERC voltage-domain check is in the D-612 work |
| Pi health on the System tab | The Pi box shows OK whenever KITT LINK runs, with no undervoltage, temperature or disk input | P5-513 | PR |
| Software stops labelled as software stops; throttle panel designs refreshed | Nothing on screen mistaken for the e-stop | P5-514; D-295, D-358, D-441, D-497, D-509, D-545 | Design refresh of #130, #134, #135 |
| CAN reader on `can0`, listen-only, with checks after a replug | Turnout node reports on the Pi, including the BD20 block reports of D-587 PQ-115 (a) | P5-115; D-400, D-587 | Design |
| Machine and BOS-1 link owners, each with a written link spec (identity, heartbeat each way, safe state on silence, message classes, allowlist) | Station control from the Pi | P5-102; D-545 (2) | Station designs; Rev H firmware |
| Standing CSB1 writer for the Pi-alive expiry, the lined latches and the per-block "block clear" latches | D-441, D-400, D-587 | P5-103 | Design |
| Lined confirmation | Test laps and runs through turnouts | D-249; refused by D-302; runs through turnouts stay supervised until a Pi-independent source exists (D-587 PQ-103 (A)) | Node and EX-RAIL work |
| Alarms tab with sources for every link and stop | D-001 "ambiguous sensor state: STOP and alert" | P5-133; six owner questions in `docs/kitt-link-alarms.md:123-134`, on no card; core tab required before the first live run (D-574 PQ-503 (a)) | Link owners |
| CROR signal aspect logic: the CROR 400-series summary, one light configuration per signal location, aspects (stale or unknown = Stop; route locking), sent as DCC signal packets from the CSB1 to the turnout controller | Signals on the layout | D-611 (T-cror-signals); D-245, D-614 (the CROR, version of January 28, 2025), D-228, D-320 | A dedicated session, not yet started at the last checkpoint (`handoff/ron.md:6`); since then #263 (MAJOR, docs), #264 (SAFETY, aspect model) and #265 (layout) are open and in review, with Ron XXI's findings on Q1 and Q9 and the owner questions Q1 to Q12 of #263 section 5.5 in E.3 item 17; no power or hardware (D-215); the lamp driver (KQ-1) waits for this report, so pins and drivers stay open |
| Delivery run service | The beer chain from order to TAKEN | `docs/beer-delivery-runs.md` (design only) | Everything above |
| Rev H station firmware for J5 with a link-loss stop | Station machines | P5-13 (PR #189 is Rev G and wires J5 to the Pi header) | Rewrite for Rev H J5 through a USB-serial adapter |
| Fixed USB device names | D-545 (1) | udev rules are examples only | PR; serial numbers UNVERIFIED on the replacement CSB1; for the Mega, #258 (R-12) merged as `bd22de0` (D-623): one `/dev/serial/by-id` setting, the by-id name UNVERIFIED until read on the new Pi |
| Stops independent of the Pi (B.3.4) | D-441, D-509, D-506, D-540, D-397, D-408 | PA-1, PA-30, P5-2, P5-40 | Designs; Q-181 |

Built since draft 2: the Cirkitt tab in developer mode (D-217, P5-510, T10; #252, D-604).

**Expansion (D-569).** The list does not change. Several items set how easily the full layout can grow, so the expansion-friendly form of each is stated here; none is a decision, and the cost of each is not estimated:
- the link registry (P5-506) and the machine and BOS-1 link owners (P5-102) read their links from data, one entry per named device, so an added station or BOS unit is a data change (B.9, PQ-503);
- the CAN reader (P5-115) takes node ids and their blocks and turnouts from the layout data, sized for the full build-out of 17 to 22 nodes (`system-review.md:3206`) with room above it; the node id field is six straps, 64 ids (D.2.5), and the six Mega pins per node this needs stay UNVERIFIED against each node's pin budget (D-527) until the node pin map is drawn;
- districts, latches and node contacts (P5-507) go into the layout model as lists, not as the test oval's three districts plus PROG (D-440) written into the code;
- the block light logic reads its file from the layout folder like the other tools, and its 16-block limit is either justified by the board it drives or lifted (table below).

Limits in the code on `main` that bear on growth, read at `01e24ed`; the merges to `2c4fc6d` change none of them (only the line of the table routing path moves):

| Subject | What the code assumes | Where | Effect on growth |
|---|---|---|---|
| Layout data (blocks, turnouts, detectors, signals, plan) | Read from a layout folder; default `kitt/layouts/oval-4x8` | `link_layout.py:1-6`, `:50`; `--layout DIR` on KITT LINK (`link_monitor.py:1109`), the Throttle window (`throttle_gui.py:2045`), `prog_reader` (`prog_reader.py:224`) and the occupancy commissioning checklist (`occupancy.py:1527-1528`); the occupancy engine reads `occupancy.toml` from the same folder (`occupancy.py:88`, `:317-318`; `link_occupancy.py:251`) | A full-layout folder (F1) and later growth are data changes for these tools; no full-layout folder exists |
| Block light logic | Fixed path to the oval's file; at most 16 blocks with lights | `block_lights.py:66`, `:77`, `:166-167` | Needs a code change for another layout or more than 16 lit blocks; the reason for 16 is not stated in the code (UNVERIFIED) |
| Table routing | Fixed path to the oval's plan | `table_routing.py:44` (`:50` at `2c4fc6d`) | Needs a code change for another layout |
| Supervised lap and drive | Test track only; `--layout full` refused | `lap_scheduler.py:877`; `supervised_lap.py:546-552` (D-316); `supervised_drive.py:286` | A decision, not a code ceiling: lifted only by a PR the owner approves at its head |
| Pi links KITT LINK shows | Two, `csb1` and `rfid`, fixed in the code | `link_monitor.py:63`, `:66-68` | Each added link is a code change until the registry reads data (PQ-503) |
| Block, EX-RAIL and sensor ids in `map.toml` | Integers from 1 with no upper bound; route ids 1 to 3 reserved for routes that only throw or close turnouts | `dispatch_map.py:191-196`, `:255-274`; `:25` | No ceiling in the Pi code; EX-RAIL's own id limits UNVERIFIED |
| Turnout ids and loco addresses in CSB1 replies | Up to five digits | `link_layout.py:53`; `link_decode.py:50-52` | No practical ceiling in parsing |
| CSB1 track outputs | Letters A to H in the track manager replies | `link_layout.py:60-61` | Districts are not modelled yet (T2, P5-507); how many outputs a CSB1 has is a hardware fact, not checked here (UNVERIFIED) |
| Wiring for Cirkitt | Any number of included wiring files in the same folder | `hardware/wiring/kitt-system.toml:27`; `cirkitt_model.py:345-355` | Data change; full-size wiring not written |
| CAN nodes, machine and BOS-1 link owners | Not on `main` | P5-115, P5-102 | Set when designed; see the list above |

### B.9 Questions in this section

Shown per D-533 and D-550. Since draft 2 the owner has answered Q-197 (D-574), Q-192 (D-578, in B.5.5) and Q-196 (D-580); whether D-580 also covers supervised delivery runs stays open. Each card also offered "Wait for stakeholder report" (D-526) and "Not yet".

**Card Q-197 (MAJOR): KITT LINK and operation, answered at 22:11 UTC 2026-12-22 (15:11 Vancouver, UTC-7) (D-574).** It groups PQ-501, PQ-503, PQ-504 and PQ-306. The owner chose PQ-501 (a), PQ-503 (a) and PQ-504 (a), as Ron advised, and PQ-306 (a), against Ron's advice (c).

**PQ-306, where unloading is confirmed at full size: answered (a).** Unloading (TAKEN, which releases the next leg) is confirmed on the Pi keyboard placed within sight of the pickup. The keyboard becomes a train-release trigger; its placement must give the operator a clear view of the pickup; its USB cable run from the Pi to that place must be within USB limits or use a powered extension, and no wireless keyboard is used under the no-wireless rule (D-574, D-527). The cable run waits on joe-braun-FLOW's site measurements (D-600). The option table, Ron's advice (c) and its expansion note are in E.1.4.

**Expansion (D-569), PQ-306 (a).** (a) uses no board input, so the pickup-corner inputs stay free (the wall-lift board's one spare, IN6, or IN5 with JP3 re-bridged, is also wanted for hand clear, an unloader input and a local reset; `system-review.md:2837`, `:2983`; P5-303, P5-309). (b), not chosen, would have made the order station a train-release trigger that any card, a copied UID included, could fire while a hand is at the car or gondola (`system-review.md:2982`, `:2986`; P5-138). It ties each pickup to a keyboard within sight, which does not extend to pickups far from the Pi; each further pickup needs its own confirm path and D-545 message class (this report's reading, not costed). If the answer is revisited, (c)'s expansion-friendly form is the CONFIRM input on a board with inputs to spare, such as the second Glacier Station board, whose hub port, J5 adapter and 24 V feed are not checked (`system-review.md:2652`; UNVERIFIED until the input allocation is made, P5-303; not costed).

PQ-501: should KITT LINK show the state of the e-stops and the track power stop, as an indication only?

Options, with how each works, pros, cons, effect on the rest of the design and the D-527 status of each: D.2.10. In short: (a) stations plus master and track power stop; (b) stations only; (c) master and track power stop only; (d) none.

Answer: (a), as Ron advised (D-574): station states from each Rev H's existing J6 input over J5, plus a status contact on the master stop and the track power stop; never a stop path through the Pi (D-509). Not built (B.8).

**Expansion (D-569).** Each added Rev H station reports its e-stop over its own J5 link spec, at no cost in Mega inputs; the master and track power stop contacts use two fixed hut 0 Mega inputs, whose availability is UNVERIFIED (HW-6, D.2.10). Stations not on a Rev H (BOS units, hatches, the wellness room) have no reporting path, and more BOS units (D-501 (2)) add to that gap. The expansion-friendly form is to give every new station type a Rev H or a written link spec with an e-stop message class (not estimated).

PQ-503: which KITT LINK work must be on `main` before the test oval's first live run?

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Safety fixes plus the views the first run depends on (chosen, D-574) | The nine fixes (P5-503), the link registry (P5-506), latch and expiry display (P5-507), core Alarms with link-silent alarms (P5-133) | The operator sees every link and latch the first run uses | Several PRs first | The first live run waits for them |
| (b) As (a), plus snapshot and commissioning register | Also D-258 and P5-508 | The whole operator day is supported from the first run | More work first | First run later |
| (c) Only the nine fixes | The rest after the first run | Soonest | No view of the CAN gateway, booster state or latches; a lost link shows only as a quiet pane | More reliance on the written procedure |

Answer: (a), as Ron advised (D-574): the nine Phase 2 KITT LINK safety fixes (S39, S46 to S50, S54 to S56) plus the link registry, the latch display and the core Alarms tab, before the test oval's first live run. None is on `main` yet (B.8).

**Expansion (D-569).** The link registry (T1, P5-506) should read any number of named links from data, so that added Rev H stations and BOS units (D-501 (2)) are a data change; today two links are fixed in the code (`link_monitor.py:63`, `:66-68`). (c) would have kept the fixed list longer; (b)'s commissioning register (P5-508) grows by device class. The cost difference is not estimated.

PQ-504: may the developer-mode gate for the Cirkitt tab (C49, D-217) be built now from `main`, ahead of PR #127 (amending D-560's order)? #127 targets `feature/bms-model`, not `main`, and retargeted to `main` it conflicts in three files (P5-510).

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Amend D-560: C49 now, #127 later (chosen, D-574) | C49 from `main`; #127 gets a new head on top later | D-217 met now; the Test panel rework can start | #127 needs one more conflict fix | Cirkitt tab shown only in developer mode; flag tests change |
| (b) Keep D-560 | Retarget #127 to `main`, fix conflicts, review, approval at its head, then C49 | One order of work | #127 is large (+573 -176) and removes the Wiring tab; D-217 waits | C49 and #94 rework wait |
| (c) Amend D-560: close #127, C49 now | Keep the System and Wiring tabs as they are | Simplest | Drops the owner-approved BMS System view (Q-058, V-001) | Reverses the Q-058 outcome |

Answer: (a), as Ron advised (D-574). C49 was built as #252 and merged as `c9b945f` (D-604; B.5.2, B.5.4); #127 follows.

**Expansion (D-569):** no effect; the choice set the order of software work and the tab's gate, not what the layout can grow to. (a) lets the Test panel rework (#94 after C49, D-537 (2)) start sooner; the commissioning register for every device class (T7, P5-508) waits on that rework (`system-review.md:3727`), and added devices are recorded there.

**Card Q-196 (SAFETY), answered, scope to confirm: PQ-502, who watches the train during a supervised delivery run on the full layout, and where do they stand relative to KITT LINK's keyboard?** The route passes through several rooms, so the person typing ON and GO is not expected to see the train (P5-501).

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Operator and escort | Operator at KITT LINK types the prompts; an escort walks with the train within reach of the route e-stops | Meets the two-person rule with clear roles; any screen position; the escort's stop is hardwired | Two people for every run; the escort cannot answer prompts | Route e-stop spacing must suit a walking escort (L5) |
| (b) One person who walks with the train | Prompts answered at the start, then the person follows | One person | Against `CLAUDE.md:56`; prompts during the run cannot be answered | Needs the owner to change the live-test rule |
| (c) Operator with wired route cameras, plus the second person | Wired USB cameras on the Pi shown in a KITT LINK tab | Operator sees more of the route | USB 2.0 reaches at most about 30 m from the Pi (PA-16; the 30 m figure is UNVERIFIED, PA-16 does not state it) against a route of about 72 m (237 ft, D-523; system-review.md:3996), or about 78 m of main on combined route revision 2 (about 255 ft, layout study 6.3b), so cameras can cover only part of the route; video uses the shared USB bandwidth; extends the Pi ground domain; a camera is not a stop | Adds USB devices and hub tiers (PA-15, PA-16); camera link unaudited |

Ron's advice was (a).

Answer (D-580, 22:15 UTC 2026-12-22 (15:15 Vancouver, UTC-7)): one person for any testing, against Ron's advice (a); the nearest option is (b). That person must be within reach of a hardwired e-stop for the whole run (D-509). **Open:** whether it also covers supervised delivery runs that are not tests. The owner's words, Ron's reading (to confirm with the owner), Ron's notes, the scope options and the `CLAUDE.md` wording PR (the owner's own approval, D-605; not yet written) are stated once, in E.1.6, entry Q-196.

**Expansion (D-569).** USB cameras cannot reach past about 30 m from the Pi (UNVERIFIED, above), already short of the route (about 72 m at D-523, about 78 m of main on revision 2), and each takes Pi USB capacity that added stations also need (PA-15). Under (a) a longer route asks only for more route e-stops within an escort's reach (L5). Under the one-person answer, a longer route asks for hardwired e-stops within reach of the person walking with the train along the whole route (this report's reading of D-580 and D-509).

**Also relevant to KITT LINK, in Section E:** Q-170 (KITT LINK screen and control enclosure positions; answered "wait for the stakeholder report" with two more locations each to be proposed, D-543; E.1.5); PQ-118 (wired keyboard and mouse, Pi Bluetooth off; deferred to this report by D-544 (4); a wired set costs about $20 to $30 CAD, D-544; E.1.6); Q-181 (how the track power stop latches; needed before the e-stop goes into Cirkitt's data; E.1.1). Under PQ-306 (a) the keyboard's position is also tied to the pickup (D-574).

**Expansion (D-569), Q-170 and PQ-118.** Each operator position, now or on a grown layout, is tied to the Pi's position by HDMI and USB cable reach (B.4.2, B.4.3; HW-2, HW-3), which waits on joe-braun-FLOW's site measurements (D-600). The advice on PQ-118 (the wired set, E.1.6) does not change: a wired set serves one position and adds no radio path to the motion prompts (D.2.11); a later position adds one more wired set. Q-181's expansion result is with its option table (C.3.1).

### B.10 Not verified in this section

1. Nothing was run on a Pi; KITT LINK's GTK behaviour (tabs, lap terminal, Ctrl-C mapping, SIGHUP on close) was read from code only (step 5 unverified item 10).
2. The Cirkitt results in B.5.3 are step 5's runs on Windows with stub modules, not Linux CI, made on `main` at `8f52c19` and on the PR heads as of 20:06 UTC 2026-12-22 (13:06 Vancouver, UTC-7). The heads that later merged were not re-run there (step 5 unverified item 14); they were checked only in Ron's review rounds (Cirkitt tests and probes on Windows, and CI on Linux), and the Cirkitt tools were not re-run on `main` at `2c4fc6d` for this draft. #93's GUI side of N2 and #252's tab gate in GTK are UNVERIFIED at runtime (no GTK in the reviews; `review/pr250-252-review-2026-12-23.md:49`, `:75`).
3. The test count (2,192 at `2c4fc6d`) is a count of `def test_` lines in `tests/`, not a test run; CI on #252's head ran 2,152 tests, 11 skipped.
4. The lap's 45 s self-stop on the CSB1 depends on the KITT sketch, which is not yet flashed on the replacement boards (D-553 (2)).
5. Whether the replacement command station CSB1's USB bridge has a serial number, for D-545's fixed names (step 5 unverified item 3).
6. usbmon capture through the Adafruit 2107 isolator (HW-5).
7. #249 had no review record in `review/`; it is replaced by a rebuild from `main` (D-607), which gets its own review.
8. Whether `LayoutState` ignores reloaded history (S55's plan-side half; step 5 unverified item 1).
9. Whether the supervised lap keeps running its stop logic when KITT LINK stops reading its terminal (KITT LINK hung, lap alive); the lap has no watchdog thread (step 5 unverified item 12).
10. Ron's reading that D-441 and D-509 apply on the test oval and supersede the "no e-stop on the test track" wording (P5-502; step 5 unverified item 13). The owner confirms it by approving the wording PR.
11. Whether JMRI DecoderPro uses `flock` when it opens the CSB1 port (B.3.3).
12. Whether every throttle debug action is logged on `main`, as `CLAUDE.md:49-50` requires (B.4.2).
13. Why the block light logic allows at most 16 blocks (`block_lights.py:77`); the code does not say whether it is set by the board that drives the lights (B.8).
14. EX-RAIL's own limits on route, sensor and turnout ids, and how many track outputs a CSB1 has; the Pi code accepts ids from 1 with no upper bound and track letters A to H (B.8).
15. The merged Cirkitt code was not read for count limits (B.5.4); the 30 m USB camera reach in Q-196 (c) is not stated in PA-16 (B.9).
16. D-580's scope (whether one person also covers supervised delivery runs that are not tests) is open; where the D-587 per-block "block clear" latch is held is placed in B.3.4 with the EX-RAIL expiries, as D-587 settles how occupancy reaches EX-RAIL; its design is not made. Whether a `CLAUDE.md` wording PR for D-599 and D-605 is open was not checked on GitHub.
17. Cited lines that have moved at `2c4fc6d` (text unchanged unless noted): `cirkitt_checks.py:13-16` is `:53-58`, `:18-19` is `:62-63`, `:25` is `:70`, the thresholds at `:44-50` are the settings at `:125-148`, and excerpt 6 at `:275-286` is replaced by `check_short` at `:1086-1112` (changed by #242 and #250); `tests/unit/test_cirkitt_checks.py:279-332` is `:1536-1589` (its module list adds `cirkitt_live.py`, #93) and `:307-316` is `:1564-1573`; `link_admin.py:56-72` is the developer gate at `:45`, `:56-83` (changed by #252); `table_routing.py:44` is `:50`; `link_system.py:350`, `:397` are `:356`, `:403`; `link_monitor_gui.py:4414` is `:4430`; `docs/cirkitt-designer.md:681` is `:686`; `docs/link-monitor.md:1146-1147` is `:1159-1160`; `cirkitt_model.py:345-355` is `:346-356`. Appendix 3 excerpts 6 and 7 are as at `01e24ed`.

Ron's readings of D-564 (one O&M manual for both layouts) and D-569 are listed once under "Owner to confirm" in Section E.
