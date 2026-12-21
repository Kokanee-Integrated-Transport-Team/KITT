# KITT time audit against D-358 (UTC scheduling)

Written 01:05 UTC 2026-12-21 (18:05 Vancouver 2026-12-20, UTC-7) by Bassam's research worker. Read-only audit of `origin/main` at `2dc41ff`. No code changed, no PR opened, nothing run against hardware.

Rules applied: D-358 (all scheduling in UTC, Vancouver UTC-7 shown for reference only, 24-hour clock, stored values ISO UTC), D-357 (never assume a host's zone; Vancouver is UTC-7 fixed all year), D-222 (timing is never relied on to separate trains), D-321 (the "checked by eye" clear expires at session end or after a short fixed time), D-235 (each SAFETY item in its own PR).

**Ids (Ron, 01:06 UTC 2026-12-21 (18:06 Vancouver 2026-12-20, UTC-7)):** the proposed PR ids below clash with the batch 1 and 2 fix plans, so Ron records them as UT0, US1 to US7, UL1 to UL6 and UD1 (T0 is UT0, S1 is US1, L1 is UL1, D1 is UD1). Owner questions from the open points: Q-106 (lap times, point 1), Q-107 (weeks and buckets, point 3), Q-108 (dense displays, point 4), Q-109 (old records, point 5). Point 2: the Pi was destroyed in the 2026-12-15 fault (D-215), so there is no Pi to read; UD1 makes the install script set the zone to UTC and check NTP, and the replacement Pi is checked with timedatectl at commissioning.

## Answer

71 findings (rows) in the table below, each counted once under its main category.

| Category | Rows | Wrong under D-358 or on the wrong clock | Already right |
|---|---|---|---|
| Scheduling (time of day, day and week boundaries): rows 1, 2, 4, 5, 42, 45, 71 | 7 | 7 | 0 |
| Intervals, timeouts, watchdogs, expiries | 30 | 11 | 19 |
| Stored timestamps | 12 | 8 | 4 |
| Log and audit lines | 6 | 6 | 0 |
| Displays | 10 | 10 | 0 |
| Config and docs with times | 6 | 3 | 2 (1 not applicable) |
| **Total** | **71** | **45** | **25** |

**SAFETY: 7 items need a fix** (S1 to S7, 13 rows). A further 8 SAFETY-relevant places already use the right clock (monotonic on the Pi, `millis()` on the boards) and need no D-358 change.

1. **S1, lap scheduler.** The only automation that starts a train by time of day schedules on the Pi's naive local wall clock (`dt.datetime.now()`), stores its state as naive local time, and rejects a UTC offset. The Pi's zone is not set anywhere in the repo, so the lap time in UTC depends on whatever zone and tzdata the Pi has.
2. **S2, occupancy engine timing.** Detector hold-off, coasting, stale detectors and RFID direction pairs are measured on `time.time()` (wall clock) via KITT LINK's clock and the tap event stamps. A wall-clock step can clear a block early or keep a stale reading alive.
3. **S3, shared occupancy report freshness.** The Throttle window (and the block lights) judge the report's age on the wall clock. A backward step makes a stale report look fresh.
4. **S4, Throttle idle timeout** (full control 10 min, debug 15 min) runs on the wall clock.
5. **S5, "automation running" and "loco active" windows** run on the wall clock. A forward step ends the EX-RAIL lap window early, and the Throttle then offers full control while the lap may still run.
6. **S6, admin and developer proof expiry** is a wall-clock epoch. It is a backstop behind KITT LINK's monotonic idle lock.
7. **S7, D-321 expiry is not implemented** on `main`: a "checked by eye" CLEAR has no time limit.

The rest of the dispatcher, the supervised drive and lap, the drive guardian, the send window, admin idle and lockout, the Mega and CSB1 boards, and systemd restart timers already use monotonic or board clocks. There are no systemd timers, no cron entries and no `OnCalendar` lines in the repo. The orders service and `display_dashboard.py` already store aware UTC.

## Findings

Clock key: **UTC** = timezone-aware UTC; **epoch** = `time.time()` seconds (zone-free, but a wall clock that steps); **local** = naive or offset local wall clock from the host zone; **mono** = `time.monotonic()` / GLib / `threading.Timer`; **millis** = board `millis()`, `DELAY`, `ticks_ms`.

| # | File:line | What it does with time | Clock | Right under D-358? | Fix | SAFETY |
|---|---|---|---|---|---|---|
| 1 | `services/pi_services/lap_scheduler.py:65` | `DEFAULT_TIMES = ("08:00","12:00","17:00")`, the lap run times | local | No | Times become UTC. Owner to choose the UTC values (see open points); same wall moment as today is `15:00,19:00,00:00` UTC | S1 |
| 2 | `lap_scheduler.py:118-152` | `_slots_around`, `next_slot`, `due_slot`, `missed_slots` build slots with `dt.datetime.combine(day, t)` | local naive | No | Build slots as aware UTC (`tzinfo=timezone.utc`) from a UTC `now` | S1 |
| 3 | `lap_scheduler.py:158-180` | State file `last_fired`: written naive local, read back, a value with an offset is refused | local naive | No | Store ISO UTC with `Z`; refuse a naive value with a message to check and reset (no silent conversion, since the old zone is not known) | S1 |
| 4 | `lap_scheduler.py:394-402` | `make_trigger`: send window end `min(SEND_WINDOW_S, slot + grace - wall())`, `wall = dt.datetime.now` | local naive, then mono | No (wall part) | `wall` returns aware UTC; the monotonic window stays | S1 |
| 5 | `lap_scheduler.py:436, 528, 542-551, 581` | `next`, `status`, `serve` call `dt.datetime.now()` for the tick and the "clock earlier than last lap" check | local naive | No | Aware UTC `now` throughout | S1 |
| 6 | `lap_scheduler.py:71, 230-245, 540-563` | Live laps wait for `/run/systemd/timesync/synchronized`; refuses start if the state file is ahead of the clock | flag file | Yes | Keep. Note it guards sync, not zone | SAFETY, correct |
| 7 | `lap_scheduler.py:272-302, 377-391` | `SendWindow` and `pump_until_settled`: a lap not sent within 10 s is cancelled | mono | Yes | None | SAFETY, correct |
| 8 | `lap_scheduler.py:426-428, 551, 574` | Console text `lap at HH:MM`, `Lap times: ...` | local | No | D-358 format: `15:00 UTC (08:00 Vancouver, UTC-7)` | No |
| 9 | `services/pi_services/link_schedule.py:33, 116-131, 193-198, 227-236` | KITT LINK Schedule tab: own copy of `DEFAULT_TIMES`, next slot, reads the state file, shows `today HH:MM` | local naive | No | Read the UTC state; show D-358 format; take `DEFAULT_TIMES` from `lap_scheduler`. Must ship with S1 (an aware state value breaks today's naive comparisons) | No (coupled to S1) |
| 10 | `kitt/ex-csb1/myAutomation.ino:56`, `docs/lap-test.md:9, 390, 457` | Comment and docs: "08:00, 12:00 and 17:00 (Pi local time)" | text | No | Rewrite in UTC with Vancouver reference | No |
| 11 | `kitt/ex-csb1/myAutomation.ino:76, 84-85, 103-105, 122-144` | `DELAY(LAP_TIME_MS)` 45 s timed lap, horn `DELAY`s, `MOMENTUM` ramps | millis | Yes (interval) | No D-358 change. The timed lap is a placeholder that relies on timing for where the train stops; the sketch already plans `ATTIMEOUT` on sensors (D-222) | SAFETY, correct clock |
| 12 | `kitt/ex-csb1/myConfig.h:13-14` | `STARTUP_DELAY 3000` | millis | Yes | None | No |
| 13 | `services/pi_services/dispatcher.py:232, 300, 356, 400, 632-684` | Request TTL, heartbeat stale, confirm timeout, link-pause accounting | mono | Yes | None | SAFETY, correct |
| 14 | `dispatcher.py:301, 465` | `DispatchEvent` time stamp | epoch | Yes as stored (epoch is UTC-based) | When shown, use the D-358 format | No |
| 15 | `services/dispatch/map.example.toml:11-15`, `dispatch_map.py:53-57, 233-245` | `command_timeout_s`, `heartbeat_*_s`, `confirm_timeout_s`, `request_ttl_s` | config seconds | Yes | None (three values still marked TODO with no source, outside this audit) | No |
| 16 | `services/pi_services/occupancy.py:160-163, 494, 625, 645, 952, 996-1012`; `link_monitor_gui.py:1361, 4290-4293` | Detector `stale_s`, `coast_s` (`moving_ts`), `clear_holdoff_s` (`pending_clear`), RFID `pair_window_s`; KITT LINK feeds `occ.feed(state, now)` with `now = clock()`, `clock = time.time` | epoch | No (interval on a wall clock) | Feed a monotonic `now` and monotonic event stamps to the engine; keep epoch only for display and audit | S2 |
| 17 | `services/pi_services/link_monitor.py:505, 521`; `link_tap.py:55, 83, 100` | Every tap event (`Event.ts`) is stamped with `time.time()`, in KITT LINK or in the sending process | epoch | No for intervals | Add a `mono` field (CLOCK_MONOTONIC is system-wide on Linux, so one Pi shares it across processes); occupancy uses `mono` | S2 |
| 18 | `services/pi_services/link_occupancy.py:47, 81-101` | `read_report`: `age = now - report.ts`; older than 10 s means every block UNKNOWN. A negative age passes as fresh | epoch | No | Add `mono` and the boot id to the report; same boot: judge age on `mono`; otherwise, or any negative age beyond 1 s: stale | S3 |
| 19 | `services/pi_services/throttle_gui.py:1024, 1547` | Throttle reads the shared report with `time.time()` | epoch | No | As row 18 | S3 |
| 20 | `services/pi_services/block_lights.py:195-198, 246-259` | Block lights read the same report on `time.time()` | epoch | No | As row 18 (same PR). Indication only: no train or block decision | No |
| 21 | `throttle_gui.py:166, 182, 253, 672-690`; `throttle_modes.py:49` | `ThrottleSession.clock = time.time`; idle timeout `clock() - last_action >= IDLE_TIMEOUT_S` ends full control or debug. No guard for a backward step (the admin and order checks at `:227, :275` have one) | epoch | No | Monotonic clock for idle, admin and order checks; separate `wall` for audit stamps | S4 |
| 22 | `services/pi_services/link_locos.py:67-68, 640-669`; `throttle_gui.py:264, 351-357, 620, 671`; `link_occupancy.py:245-253`; `link_monitor_gui.py:432` | `automation(seen, now)`: EX-RAIL lap "running" until `start + lap + 20 s`; `active(now)`: loco reported within 30 min. Decides whether the Throttle offers full control, and which locos occupancy tracks | epoch | No | Stamp `LocoSeen` times with `mono`; compare with monotonic `now` | S5 |
| 23 | `services/pi_services/admin_token.py:155-165`; `kitt_admin.py:109, 296-312` | Admin or developer proof file holds `expires` (epoch); the Throttle window checks `now >= expires` with `time.time()` | epoch | No (interval on a wall clock) | Also write the boot id and a monotonic expiry; require both to pass. Backstop only: KITT LINK deletes the proof on its monotonic idle lock (`kitt_admin.py:160-169`) | S6 |
| 24 | `services/pi_services/occupancy.py:1214-1231, 1060-1065, 1106-1107` | `confirm_clear`: "checked by eye" puts a block in `baseline` with no time; it leaves only on a lost moving train or an OCCUPIED reading. D-321 expiry absent | none | No (D-321) | In the D-321 occupancy fix PR: expiry on the monotonic clock and at session end; record who, which block and when (ISO UTC) | S7 |
| 25 | `occupancy.py:1157-1158`; `link_monitor_gui.py:3655` | Occupancy audit record `"ts": now` (epoch float), passed as an extra key into `AdminSession.audit`, which overwrites the record's own ISO `ts` | epoch | Partly (zone-free, but two shapes of `ts` in one log) | Rename the occupancy key (`at`), let the audit write ISO UTC `ts` | No |
| 26 | `services/pi_services/kitt_admin.py:61-63, 108, 158-170` | Admin idle 15 min, developer idle 10 min, developer max 60 min | mono | Yes | None | SAFETY, correct |
| 27 | `services/pi_services/throttle_auth.py:26, 124` | Password lockout 60 s | mono | Yes | None | No |
| 28 | `services/pi_services/supervised_drive.py:136-151, 536-539, 582, 766, 1454, 1492` | Attention warn and stop, idle and session limits, reply deadlines, stall watchdog | mono | Yes | None | SAFETY, correct |
| 29 | `services/pi_services/supervised_lap.py:180-196, 546` | Prelude, stop settle, reply waits, fault grace | mono | Yes | None | SAFETY, correct |
| 30 | `services/pi_services/drive_guardian.py:64-68, 98` | Stop write timeout, power-off confirm, e-stop pause | mono | Yes | None | SAFETY, correct |
| 31 | `supervised_drive.py:1103-1112` | Drive log line starts with `dt.datetime.now().isoformat()` | local naive | No | ISO UTC `Z` | No |
| 32 | `supervised_lap.py:888-898` | Lap log line (read by the Schedule and Statistics tabs) | local naive | No | ISO UTC `Z`; readers accept both | No |
| 33 | `drive_guardian.py:263-272` | Guardian log line | local naive | No | ISO UTC `Z` | No |
| 34 | `kitt_admin.py:326-335` | Admin audit `ts` from `dt.datetime.fromtimestamp(...)` | local naive | No | ISO UTC `Z` | No |
| 35 | `throttle_gui.py:947-950` | Throttle audit `ts` | local naive | No | ISO UTC `Z` | No |
| 36 | `services/pi_services/link_locos.py:405-410` | Loco settings edit stamp | local naive | No | ISO UTC `Z` | No |
| 37 | `services/pi_services/cirkitt_edit.py:310-311` | CIRKITT edit record `_now()` | local naive | No | ISO UTC `Z` | No |
| 38 | `lap_scheduler.py:821`, `display_dashboard.py:212`, `loadcell_monitor.py:111`, `sensor_gateway.py:124`, `train_orchestrator.py:155`, `webapp/backend/api.py:503` | `logging.basicConfig(format="%(asctime)s ...")` | local, no zone | No | Shared formatter: `converter = time.gmtime`, `%Y-%m-%dT%H:%M:%SZ` | No |
| 39 | `services/pi_services/kitt_users.py:100-110, 219, 468, 495, 604, 631, 645, 727` | `now_local()` and `iso()` write user records and the users audit with the local offset (`-07:00`) | local aware | No (stored values must be UTC) | `now_utc()`; `iso()` writes UTC `Z`; reading old offset values stays correct | No |
| 40 | `services/pi_services/beer_orders.py:442-450, 522, 589, 687, 709, 887` | Beer queue `ts`, order created and finished, big-order plan, via `ku.now_local` | local aware | No | As row 39 | No |
| 41 | `kitt_users.py:104-116` | `aware()` treats a naive time as local, `parse_time()` treats a naive time as UTC | mixed | No (two rules) | One rule: naive is refused or is UTC, never local | No |
| 42 | `kitt_users.py:119-123, 743-772` | Weekly totals start Monday 00:00 local | local | No | Owner policy: Monday 00:00 UTC (17:00 Sunday Vancouver) or keep a Vancouver week shown as reference (open point) | No |
| 43 | `services/pi_services/link_stats.py:114, 185, 208-219, 287-300, 332-360`; `docs/link-monitor.md:481` | Statistics buckets (hour, day, month, year) and peaks on the Pi's local calendar | local | No | Buckets in UTC, labels in D-358 format; same policy as row 42 | No |
| 44 | `services/pi_services/kitt_backup.py:131, 160-198, 206, 252` | Backup folder names (`2026-12-20`, `manual-...T153000`), manifest `made`, retention prune by local date | local aware | No | UTC date and `...Z` stamp; prune by UTC date | No |
| 45 | `link_monitor_gui.py:4312-4334` | Daily backup trigger: once per `dt.date.today()`; note `HH:MM` | local, then mono retry | No (day boundary) | UTC date; note in D-358 format; retry stays mono | No |
| 46 | `services/pi_services/link_admin.py:469, 488-495` | Backup list and audit view: shows stored times, epoch converted with `fromtimestamp` | local | No | D-358 format for both old and new records | No |
| 47 | `link_monitor.py:607-609, 638` | Monitor panes `HH:MM:SS.mmm` | local | No | UTC `HH:MM:SS.mmm`; Vancouver in the header or tooltip (open point on dense columns) | No |
| 48 | `throttle_gui.py:1393` | Sent-commands list `HH:MM:SS` | local | No | As row 47 | No |
| 49 | `services/pi_services/prog_reader.py:235` | Programming-track reader console `HH:MM:SS` | local | No | As row 47 | No |
| 50 | `prog_reader.py:48-54, 114, 142, 174-195` | Read timeout 10 s, busy retry 30 s, `clock = time.time` | epoch | No (interval on a wall clock) | Monotonic | No (programming track, no train moves on the main) |
| 51 | `services/pi_services/link_routes.py:32, 266-286, 300-307` | Pairs a lap log line with the newest START within 15 min; shows `today HH:MM` | local naive | No | Compare aware UTC; must change with rows 31 to 33 (mixing aware and naive raises `TypeError`) | No |
| 52 | `link_monitor_gui.py:4052, 4108` | Routes tab and Schedule tab `wall = fromtimestamp(now)`, `jobs(dt.datetime.now())` | local naive | No | Aware UTC, D-358 format | No |
| 53 | `services/pi_services/link_sensors.py:24-25, 152, 221-259`; `link_lights.py:31, 115-121`; `link_firmware.py:43-44`; `link_system.py:317, 395`; `link_monitor.py:227` | Sensor "silent N s" and STALE labels, lamp "heard recently", Mega silent, board view "live/waiting", all on the GUI's epoch `now` | epoch | No (interval on a wall clock) | Use the `mono` stamp from row 17 | No (display only) |
| 54 | `link_monitor_gui.py:940, 1123, 3732-3843, 3926, 3971-4089, 4294-4334, 4424-4476` | GUI refresh, lap start debounce, close wait 30 s, backup retry | mono | Yes | None | No |
| 55 | `services/orders/storage.py:107, 240-251, 284, 305-310`; `models.py:46-54`; `api.py:82-92` | Orders created in aware UTC, rolling 7-day window in UTC, API returns `...Z` | UTC | Yes | Small: refuse a naive `now` in `rolling_week_start`; stored text has `+00:00` not `Z` (string compare stays consistent) | No |
| 56 | `services/pi_services/display_dashboard.py:100, 129, 146` | Dashboard payload stamps | UTC | Yes | None (`+00:00` form; `Z` preferred for one style) | No |
| 57 | `services/pi_services/kitt_mute.py:67-73, 103` | Mute state `ts` | epoch | Yes as stored | Show in D-358 format if displayed | No |
| 58 | `services/pi_services/mega_feed.py:72-91, 135, 158-178, 581` | Hello wait, silent, reset retry and window, stable, DTR pulse | mono, Timer | Yes | None | No |
| 59 | `services/pi_services/power_lamp.py:100-101, 195` | Lamp letter heartbeat 1 s, send timeout | mono | Yes | None | No |
| 60 | `services/pi_services/dccex_serial.py:172, 358` | Serial read and write deadlines | mono | Yes | None | No |
| 61 | `services/pi_services/epicac.py:50-51, 516-529`; `beer_signal.py:44-46, 86-101, 117-130` | Device rescan, blink, new-order sweep and watchdog | mono | Yes | None | No |
| 62 | `firmware/arduino/kitt_mega/kitt_mega.ino:218-251, 267-290`; `firmware/arduino/mega_io/mega_io.ino:79-138` | Lamp flash, detector debounce and repeat, 3 s lamp watchdog | millis (`now - last`, wrap-safe) | Yes | None | No |
| 63 | `firmware/arduino/rfid_reader_mega/rfid_reader_mega.ino:81-84`; `bd20_bench_test.ino:69-208`; `mega_pin_test.ino:92-502` | Tag repeat hold, bench timings | millis, micros | Yes | None | No |
| 64 | `firmware/elevator_controller/elevator_controller.ino:26-30, 96, 204-258, 316`; `lift_controller.ino:84, 130-160, 231`; `fridge_controller.ino:34, 59-67, 185, 225` | Travel, command timeout, stall, dispense (MicroPython `ticks_diff`, `sleep_ms`) | millis | Yes | None | No |
| 65 | `deploy/systemd/system/*.service`, `deploy/systemd/user/kitt-mega-feed.service:25-36` | `RestartSec`, `StartLimitIntervalSec`, `TimeoutStopSec`. No `.timer` units, no `OnCalendar`, no cron, no `TZ=` | mono (systemd) | Yes | None | No |
| 66 | `kitt/layouts/oval-4x8/occupancy.toml` `[timing]` (read at `occupancy.py:300-305`) | `stale_s`, `coast_s`, `clear_holdoff_s` values | config seconds | Yes (values) | None; the clock they run on is row 16 | No |
| 67 | `services/pi_services/.env.example:12, 25-27` | `TIMEZONE=UTC` (read by nothing), `SENSOR_HEARTBEAT_INTERVAL`, `COMMAND_TIMEOUT` | config | Misleading | Remove `TIMEZONE` or document that KITT code does not read it | No |
| 68 | `webapp/frontend/dashboard_stub.html:266-276` | Static sample terminal times `23:24:36` | text | No zone | Sample text in D-358 format | No |
| 69 | `deploy/install.sh`, `deploy/README-deploy.md` | No step sets or checks the Pi's zone or NTP | none | Gap | Install step prints `timedatectl` zone and sync state (D-357) | No |
| 70 | `docs/cirkitt/CIRKITT_AUDIT_APPENDIX.md:464` (F192) | Earlier audit already flagged `TIMEZONE=UTC` against local use in beer orders and backups | text | n/a | Close F192 by rows 39, 40, 44, 67 | No |
| 71 | `webapp/backend/api.py:263-279` | "Weekly" leaderboard file updated per order with no week boundary at all | none | Gap | Owner policy with row 42 | No |

## Proposed fix PRs

D-235: each SAFETY item has its own small PR; non-SAFETY code is grouped by area; docs are bundled. Sizes are changed lines, code plus tests, estimated.

### Foundation (not SAFETY)

**T0. `services/utils/kitt_time.py`, a shared time helper.** `utc_now()`, `iso_utc()` (writes `...Z`), `parse_iso_utc()` (refuses naive unless the caller says how to read it), `fmt_ref()` for `00:52 UTC (17:52 Vancouver, UTC-7)` with the date rule from D-358, a fixed `VANCOUVER = timezone(timedelta(hours=-7))` (no tz database, per D-357), a UTC logging formatter, `boot_id()` from `/proc/sys/kernel/random/boot_id`. New file and tests, about 150 lines. Small. Every PR below uses it.

### SAFETY PRs, one each

**S1. Lap scheduler in UTC.** Files: `lap_scheduler.py` (rows 1 to 5, 8, 38 for this file), `link_schedule.py` (row 9), `tests/unit/test_lap_scheduler.py`, `tests/unit/test_link_schedule_stats.py`, `docs/lap-test.md` and the comment at `myAutomation.ino:56` (row 10). The state file becomes ISO UTC `Z`; an existing naive state file is refused with a message (fail closed, no guessed conversion). Needs the owner's UTC run times first. About 200 lines. Medium.

**S2. Occupancy engine on the monotonic clock.** Files: `link_tap.py` and `link_monitor.py` (a `mono` stamp on each event, row 17), `link_monitor_gui.py` (monotonic `now` into `occ.feed`, row 16), `link_occupancy.py` (feed), `occupancy.py` unchanged in logic but its inputs documented as monotonic, tests for a wall-clock step during a hold-off. Replay and demo sources get synthetic monotonic stamps. About 150 lines. Medium. Lands before S3 and S5.

**S3. Shared occupancy report freshness.** Files: `link_occupancy.py` (write `mono` and boot id; `read_report` judges age on `mono` on the same boot, treats another boot or a negative age beyond 1 s as stale), `throttle_gui.py:1024, 1547`, `block_lights.py`, tests. About 60 lines. Small.

**S4. Throttle idle timeout on the monotonic clock.** Files: `throttle_gui.py` (split `ThrottleSession.clock` into monotonic `clock` for idle, admin and order checks, and `wall` for audit stamps), `tests/unit/test_throttle.py`. Until S5 lands, the loco-activity calls keep the epoch clock. About 40 lines. Small.

**S5. Automation and loco activity windows on the monotonic clock.** Files: `link_locos.py` (`LocoSeen` and `Automation` times from the event `mono`), `throttle_gui.py` callers, `link_occupancy.py:245-253`, `link_monitor_gui.py:432`, `tests/unit/test_link_locos.py`. Depends on S2. About 80 lines. Small to medium.

**S6. Admin and developer proof expiry.** Files: `admin_token.py` (record boot id and monotonic expiry; `check` requires both the wall and the monotonic expiry), `kitt_admin.py:296-312`, `tests/unit/test_admin_token.py`. About 50 lines. Small.

**S7. D-321 expiry.** No new PR: add these requirements to the existing occupancy fix PR (`review/kitt-link.md` findings 5 and 6): the "checked by eye" entry ends at session end or after the fixed time, whichever is first; the fixed time runs on the monotonic clock; the record of who, which block and when is ISO UTC. If that PR has already been cut, a separate small PR on `occupancy.py:1214-1231` and its tests, about 60 lines.

### Non-SAFETY PRs, grouped

**L1. Drive-path log lines in UTC** (own PR because it touches drive paths, D-235). Files: `supervised_drive.py:1111`, `supervised_lap.py:898`, `drive_guardian.py:272` (rows 31 to 33), and their readers `link_schedule.py` (`_SUPERVISED_RE`, read both forms), `link_routes.py:266-307` (row 51), `link_stats.py` lap lines. About 70 lines. Small.

**L2. Service logging in UTC.** Six `basicConfig` calls (row 38) switch to the T0 formatter. About 20 lines. Small.

**L3. Audit and stored stamps in UTC.** `kitt_admin.py:329`, `throttle_gui.py:949`, `link_locos.py:410`, `cirkitt_edit.py:311`, the occupancy audit key (row 25), `kitt_users.py` `now_local`, `iso`, `aware`, `parse_time` (rows 39, 41), `beer_orders.py` clock (row 40), readers in `link_admin.py:469-495` (row 46). Old records with an offset or naive local stay readable and are shown with a "(local, old record)" note. About 120 lines. Medium. Touches the beer queue but not the dispatch path.

**L4. Calendar boundaries in UTC** (after the owner's answer on weeks). `kitt_users.week_start` (row 42), `link_stats.py` buckets (row 43), `kitt_backup.py` names and prune (row 44), `link_monitor_gui.py:4312-4334` daily trigger (row 45), webapp weekly leaderboard (row 71). About 90 lines. Medium.

**L5. Displays in the D-358 format.** `link_monitor.py:607-609`, `throttle_gui.py:1393`, `prog_reader.py:235`, `link_monitor_gui.py:4052, 4108`, `link_schedule._when`, `link_routes._when`, `link_stats` labels (rows 46 to 49, 52). About 80 lines. Small to medium.

**L6. Remaining wall-clock intervals.** `prog_reader.py` clock to monotonic (row 50); sensor, lamp, firmware and board-view staleness labels to the event `mono` (row 53, after S2). About 50 lines. Small.

**D1. Docs and config bundle.** `.env.example` `TIMEZONE` (row 67), `dashboard_stub.html` sample times (row 68), `deploy/install.sh` and `README-deploy.md` zone and NTP check (row 69), `docs/link-monitor.md:481` (row 43), close CIRKITT F192 (row 70). About 40 lines. Small.

Suggested order: T0, S2, S3, S5, S4, S6, S1 (once the owner gives UTC run times), L1 with or right after S1, then L2 to L6 and D1. S7 follows the occupancy fix PR.

## Open points

1. **Lap run times in UTC (owner).** Keep the same wall moments (`15:00, 19:00, 00:00` UTC, which are 08:00, 12:00, 17:00 Vancouver, UTC-7), or set new UTC values. `00:00` UTC sits on the UTC date line; the slot code already looks at yesterday, today and tomorrow, so it works, but the test set should cover it.
2. **The Pi's zone is not known to this audit.** The repo never sets it. If the Pi uses `America/Vancouver` from a tzdata older than BC's change, the lap time moves by an hour twice a year until S1 lands. Someone with the Pi should read `timedatectl` (D-357) and record the result; this audit ran on the Windows host, which reads US Mountain Standard Time (UTC-7).
3. **Weeks and statistics buckets (owner).** Under D-358, does the beer week start Monday 00:00 UTC (Sunday 17:00 Vancouver), and do the hour and day buckets use UTC? Rows 42, 43, 44, 71 wait for this.
4. **Dense displays.** The monitor panes and the sent-commands list show `HH:MM:SS.mmm` per line. The full D-358 format on every line would crowd them. Proposal: UTC on each line, the Vancouver reference in the pane header and the tooltip. Owner or Ron to confirm.
5. **Old records.** Lap, drive and guardian logs, audits, user and beer records written before L1 and L3 have naive or offset local times. The proposal reads them as local with a note and does not rewrite them. Confirm that no migration is wanted.
6. **D-321 fix PR status.** This audit did not find the occupancy fix PR on `main`. Ron or Joe to confirm where it stands so S7's requirements reach it.
7. **Timed lap (row 11).** The clock is right, but the lap stops on time, not on a sensor. That is a D-222 matter outside D-358 and stays as the sketch's own planned `ATTIMEOUT` change.

## Adversarial check

Done by this worker after the first pass, with new greps (`[0-9]+\s*\*\s*60`, `timedelta(`, `hours`, `minutes`, `.ts` comparisons, `timeout_add`, `threading.Timer`, `st_mtime`, `signal.alarm`) and by reading the code behind each SAFETY row.

What changed:

1. **Added** `occupancy.py:952` (RFID direction `pair_window_s` on event `ts`) to S2, row 16. A step mostly makes a pair fail (fail safe), but a small forward step can accept a pair outside its window.
2. **Added** `link_monitor.py:227` (board view "live" or "waiting" by `fact.ts < since`) and `link_system.py:395` to row 53. Display only.
3. **Added** row 25: the occupancy audit `ts` (epoch) overwrites the admin audit's ISO `ts`, so one log has two shapes.
4. **S6 kept but downgraded to a backstop.** `kitt_admin.check_idle` (`:158-170`) deletes the proof on its monotonic idle lock, so the wall-clock expiry matters only if KITT LINK is still running but stuck. It stays SAFETY because it can extend developer authority in the Throttle window.
5. **S5 confirmed.** `throttle_modes.mode_options` (`:80-97`) refuses full control only while `automation()` is true; that window is wall-clock based, so a forward step can offer full control during a running EX-RAIL lap.
6. **S1, S2, S3, S4 tried and not refuted.** Likelihood: the Pi has no battery clock, so a forward step at NTP sync after boot is common; backward steps are rare (`date -s`, a bad `fake-hwclock` save). S1 does not depend on a step at all: it depends on the Pi's zone (open point 2). The lap scheduler's own guards (NTP flag, state ahead of clock, send window on monotonic) limit late or repeated laps but do not fix the zone.
7. **Checked and found right:** `GLib.timeout_add` and `threading.Timer` (monotonic), `st_mtime` uses (change detection only), MicroPython controllers (`ticks_diff`, wrap-safe), Mega sketches (`now - last`, wrap-safe), systemd units (no timers, no `TZ=`).
8. **Counts corrected** after these additions: 71 rows, 7 SAFETY items to fix (13 rows), 8 SAFETY-relevant places already right. The first draft of the answer table double-counted rows across categories; it now counts each row once.
