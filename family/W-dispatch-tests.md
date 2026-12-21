# W-dispatch-tests: dispatch, lap and right-of-way code fixes and tests (batch 2: C12, C13, C14, C21, C22, C23)

| Field | Value |
|---|---|
| Task id | `W-dispatch-tests` |
| Title | Dispatch, lap, right of way and drive: C12, C13, C14, C21, C22, C23 (Phase 2 batch 2 fix PRs) |
| State | assigned to `joe-braun-FLOW` by the owner, 2026-12-21 23:52 UTC (Ron XIII, D-479) |
| Kind | code fixes and tests; six PRs, one finding group each (D-235); nothing flashed or powered |
| Model (D-359) | Sonnet, effort medium |
| Estimate | about 180k tokens for all six (C12, C13, C14, C21, C22 medium; C23 small); stop and report at 80 % of your own reserve |
| Branches | `member/joe-braun-FLOW/<id>-<topic>` from `origin/main`, one per PR |
| Area | motion and dispatch. **Start after `W-lap-throttle-safety`**, and keep at most 5 open PRs in this area at once, counting that task's (D-236): open the next PR as earlier ones merge |
| Last checkpoint | 2026-12-21 23:52 UTC (Ron XIII) |

## 1. What each PR does

The full specification of each, with file and line numbers as of 2026-12-20, is in
`review/phase2-batch2-fix-prs.md` on the `coordination` branch (sections C12, C13, C14, C21, C22, C23). **Check each
finding against current `main` first**: today's merges moved lines in these files. If a finding is already fixed on
`main`, say so on the card and skip it.

| Order | Id | Change in one line | Files |
|---|---|---|---|
| 1 | C23 | parse_bar_pins is tested with the PCA9685 READY form of `docs/pi-temp-bar.md` | `tests/unit/test_pi_temp_bar.py` |
| 2 | C13 | The dispatch map parser keeps numeric RESERVE(n), strips `/* */` comments and no longer lets an indented ROUTE end an AUTOMATION body; RESERVE of a non-ALIAS name is a MapError (CLI exits 2); an ex_id above 99999 is refused at load; a format_start error before any write is a refusal | `dispatch_map.py`, `dispatcher.py`, `test_dispatch.py` |
| 3 | C12 | The dispatcher reads power from the CSB1's real replies with the same rules as supervised_lap.main_power_lost; ordinary status lines are not framing errors; the declared-sensor set is rebuilt after a link loss or CSB1 restart; DryRunTransport answers as the recorded CSB1 does; tests per the spec | `dispatcher.py`, `dccex_serial.py`, `docs/dispatch-design.md`, `test_dispatch.py` |
| 4 | C14 | The lap's stop() drains input before `<0>` and accepts only a real main power-off line, so the drive's guardian is released only on a real confirmation; a SIGHUP-ended lap still writes its log and closes the lamp; a fault still open at the end is logged with a non-zero exit; tests per the spec | `supervised_lap.py`, `lap_scheduler.py`, their tests |
| 5 | C21 | Right of way: speed_allowed is False while a needed throw is only authorised (D-249); simulate() throws and moves in separate steps; the tail docstring counts the block behind a stopped train; new tests per the spec | `right_of_way.py`, `test_right_of_way.py` |
| 6 | C22 | Drive and guardian tests only: fault and `<p0` aborts in _set_momentum and _go, the stall result, MUTE failures, a map port without `--port`; the guardian's stale-reply flush on a pty, write deadline, failed write, signal handling | `test_supervised_drive.py`, `test_drive_guardian.py` |

C12 and C14 read the same power lines as C15 (merged as #224): keep one rule set, `main_power_lost`'s. C14 goes after
`W-lap-throttle-safety` S43 (same run log).

## 2. Rules

Follow `FAMILY.md` and `CLAUDE.md` on `main`. Where a change touches a stop, a refusal or a power reading, it may
only make KITT stop sooner or refuse more (D-001). Nothing opens a serial port, powers track or moves a train
(D-215 as amended by D-451). Tests run with the fakes. Read the clock before stamping any row. Report on the task
card (start report first, D-359) and ask Ron in a for-ron comment when a finding and `main` disagree. Each PR needs
Ron's review and the owner's approval at its head.
