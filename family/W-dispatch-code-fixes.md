# W-dispatch-code-fixes: power lamp, prog_reader and Throttle fixes (batch 2: C15, C16, C17, C18)

| Field | Value |
|---|---|
| Task id | `W-dispatch-code-fixes` |
| Title | Motion and dispatch code fixes C15, C16, C17, C18 (Phase 2 batch 2 fix PRs) |
| State | assigned to `joe-braun-FLOW` by the owner, 2026-12-21 19:41 UTC (Ron XII) |
| Kind | code and tests; four small PRs (D-235); nothing flashed or powered |
| Model (D-359) | Sonnet, effort medium (C17 touches an admin check: keep it a refusal) |
| Estimate | about 100k tokens for all four |
| Branches | `member/joe-braun-FLOW/<id>-<topic>` from `origin/main`, one per PR |
| Area | motion and dispatch, shared with `W-drive-safety-fixes`: at most 5 open PRs in this area at once (D-236) |
| Last checkpoint | 2026-12-21 (Ron XII) |

## 1. What each PR does

Full specification: `review/phase2-batch2-fix-prs.md` on `coordination`, sections C15 to C18. Check each finding
against current `main` first (the UTC rounds touched `throttle_gui.py`) and skip any already fixed.

| Id | Change in one line | Files |
|---|---|---|
| C15 | The power lamp reads per-output and JOIN power-off lines and lower-case names as `supervised_lap.main_power_lost` does, so it never shows G or B after main power off; tests for those lines, the "open" reset and the socket fallbacks | `power_lamp.py`, `tests/unit/test_power_lamp.py` |
| C16 | `_KITT_DRIVERS_RE` includes `supervised_drive`, so `prog_reader` leaves the port alone while a drive starts; tests for the deadline loop, TransportError, `<r -1>`, PROG change, single instance, `--arm-live`, `--once` | `prog_reader.py`, `tests/unit/test_prog_reader.py` |
| C17 | A turnout throw in throttle debug calls `check_admin(force=True)` first, like every other debug-only action; the IR check still applies | `throttle_gui.py`, `tests/unit/test_throttle.py` |
| C18 | LogTail reads the old file to its end before switching on rotation; switching the interlock off runs the PAM check in a thread so STOP stays live; rotation and reload tests | `throttle_gui.py`, `tests/unit/test_throttle.py` |

C17 and C18 edit different lines of `throttle_gui.py`; open them one after the other.

## 2. Rules

`FAMILY.md` and `CLAUDE.md` on `main`. Nothing opens a serial port, powers track or moves a train (D-215); tests use
the fakes. Report on the task card (start report first); ask Ron in a for-ron comment when a finding and `main`
disagree. Ron reviews; the owner approves each PR at its head.
