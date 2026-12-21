# W-drive-safety-fixes: supervised drive and lap checklist fixes (batch 2: S24, S62, S23, D11, S42)

| Field | Value |
|---|---|
| Task id | `W-drive-safety-fixes` |
| Title | Supervised drive and lap: S24, S62, S23, then D11 and S42 (Phase 2 batch 2 fix PRs) |
| State | assigned to `joe-braun-FLOW` by the owner, 2026-12-21 19:41 UTC (Ron XII) |
| Kind | SAFETY code, tests and docs; five small PRs, one finding group each (D-235); nothing flashed or powered |
| Model (D-359) | Opus, effort high |
| Estimate | about 150k tokens for all five (about 30k each); stop and report at 80 % of your own reserve |
| Branches | `member/joe-braun-FLOW/<id>-<topic>` from `origin/main`, one per PR |
| Area | motion and dispatch (no open PRs today). Keep at most 5 open PRs in this area at once (D-236), counting `W-dispatch-code-fixes` |
| Last checkpoint | 2026-12-21 (Ron XII) |

## 1. What each PR does

The full specification of each, with file and line numbers as of 2026-12-20, is in
`review/phase2-batch2-fix-prs.md` on the `coordination` branch (sections S24, S62, S23, D11, S42). **Check each
finding against current `main` first**: the UTC fix rounds (2026-12-21) touched `supervised_lap.py` and
`supervised_drive.py`, so line numbers have moved. If a finding is already fixed on `main`, say so on the card and
skip it.

| Order | Id | Change in one line | Files |
|---|---|---|---|
| 1 | S24 | Both checklists add the typed item "Only roster locos are on the track" (D-307); close the safe-start design's open questions with their decisions (D-306, D-307, D-258, M-15) | `supervised_lap.py`, `supervised_drive.py`, `docs/safe-start-design.md`, their tests |
| 2 | S62 | The drive checklist names T1 to T4 (not turnouts 1 and 2) and states D-323: no drive through the south straight (B5, B6, T3, T4) until the shorts are fixed and recorded | `supervised_drive.py`, `docs/supervised-drive.md`, test |
| 3 | S23 | An `<l>` report with speed above 0 for any loco other than the driven one is unexplained motion: the drive runs its stop sequence and names the loco (`CLAUDE.md`, D-001). Test with FakeCSB1 | `supervised_drive.py`, `tests/unit/test_supervised_drive.py` |
| 4 | D11 | Supervised drive docs bundle: D-215 ban (as amended by D-451), the per-power-on yes, D-323, D-206 for 645; mute answer saved only when the listener opened; the "at the layout" docstring | `docs/supervised-drive.md`, `supervised_drive.py` docstring |
| 5 | S42 | The drive cites the D-317 named test-oval exception in its docstring and guide, and `supervised_drives.log` records each use (who, when) | `supervised_drive.py`, `docs/supervised-drive.md`, test |

S24 and S62 edit the same checklist lines: merge S24 first. D11 goes before S42 and S62's guide lines rebase on it.

## 2. Rules

Follow `FAMILY.md` and `CLAUDE.md` on `main`. These are SAFETY changes: never widen what the drive or lap may do;
a refusal stays a refusal. Nothing opens a serial port, powers track or moves a train (D-215). Tests run with the
fakes. Report on the task card (start report first) and ask Ron in a for-ron comment when a finding and `main`
disagree. Each PR needs Ron's review and the owner's approval at its head.
