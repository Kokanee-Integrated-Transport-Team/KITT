# W-lap-throttle-safety: lap and Throttle safety fixes (batch 2: S25, S34, S35, S43)

| Field | Value |
|---|---|
| Task id | `W-lap-throttle-safety` |
| Title | Lap and Throttle: S25, S34, S35, S43 (Phase 2 batch 2 fix PRs) |
| State | assigned to `joe-braun-FLOW` by the owner, 2026-12-21 23:52 UTC (Ron XIII, D-479) |
| Kind | SAFETY code, tests and docs; four PRs, one finding group each (D-235); nothing flashed or powered |
| Model (D-359) | Opus, effort high |
| Estimate | about 140k tokens for all four (S35 is medium, the rest small); stop and report at 80 % of your own reserve |
| Branches | `member/joe-braun-FLOW/<id>-<topic>` from `origin/main`, one per PR |
| Area | motion and dispatch (no open PRs today). Keep at most 5 open PRs in this area at once (D-236), counting `W-dispatch-tests` |
| Order | before `W-dispatch-tests` |
| Last checkpoint | 2026-12-21 23:52 UTC (Ron XIII) |

## 1. What each PR does

The full specification of each, with file and line numbers as of 2026-12-20, is in
`review/phase2-batch2-fix-prs.md` on the `coordination` branch (sections S25, S34, S35, S43). **Check each finding
against current `main` first**: today's merges (S19 to S24, S29 to S33, S36, S42, S62, C15 to C18, S51 to S53 and the
UTC fixes) moved lines in `supervised_lap.py`, `throttle_gui.py` and `throttle_modes.py`. If a finding is already
fixed on `main`, say so on the card and skip it.

| Order | Id | Change in one line | Files |
|---|---|---|---|
| 1 | S25 | The safe-start design's table row and planned rule name the programming-track read: each `<R>` from prog_reader powers the programming output and holds the port for up to READ_TIMEOUT_S; it is the approved autostart borrower (`CLAUDE.md`) | `docs/safe-start-design.md` |
| 2 | S34 | Raw `<0>` latches the stop as EMERGENCY STOP does; raw `<1 ...>` after CONFIRM first sends speed 0 to every roster loco (M-09), or is refused while it cannot; CV122 joins PROTECTED_CVS so throttle debug cannot set 645's Remember Current Speed (M-15, D-373) | `throttle_modes.py`, `throttle_gui.py`, `test_throttle_raw.py`, `test_throttle.py` |
| 3 | S35 | When armed, the Throttle applies the M-01 and D-301 drive limits in every mode, raw `<t>` and extra locos included (D-309): 6313 forward only to step 24; 645 to step 60, reverse only as M-01 allows; 3176 and 688 forward only to step 24; any other loco refused. Take the limits from `supervised_drive.DRIVE_LIMITS`, or a table with a test that it matches. Slider ranges follow the cap. Also add S30's lost-train warning to set_speed's returned text (Ron VIII's follow-up) | `throttle_modes.py`, `throttle_gui.py`, their tests |
| 4 | S43 | The lap records the typed "main loop is clear" as the D-315 named exception (`CLAUDE.md` "Named test-oval exceptions"): who typed it, when and which loop, in the run log; it applies only after D-249 is built and D-302 is lifted, and the lap stays refused until then | `supervised_lap.py`, `test_supervised_lap.py` |

S34 and S35 edit the same `raw()` and set_speed lines: merge S34 first, then open S35 on it (stack it, or wait
for the merge). S43 touches the lap's run log, which `W-dispatch-tests` C14 also touches: S43 goes first.

## 2. Rules

Follow `FAMILY.md` and `CLAUDE.md` on `main`. These are SAFETY changes: never widen what the lap, the drive or the
Throttle may do; a refusal stays a refusal; any widening of a drive limit needs a new owner approval (D-255).
Nothing opens a serial port, powers track or moves a train (D-215 as amended by D-451); the CSB1's resume
behaviour in S34 is checked on the bench only after power may return, as a separate yes. Tests run with the fakes.
Read the clock before stamping any row. Report on the task card (start report first, D-359) and ask Ron in a
for-ron comment when a finding and `main` disagree. Each PR needs Ron's review and the owner's approval at its head.
