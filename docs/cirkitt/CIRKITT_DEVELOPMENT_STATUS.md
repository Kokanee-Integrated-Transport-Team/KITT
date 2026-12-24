# CIRKITT development status

Updated 2026-12-17 (UTC) by the CIRKITT contributor session. Read this first when resuming.

## 1. Where things stand

| Item | Value |
|---|---|
| Development branch | `feature/cirkitt-audit` (from `origin/main` `e35e4b9`) |
| Last completed audit | full, `e35e4b9929c48ff66a96ee32c7ad3d9667f877ae`, 2026-12-17T18:32Z ([checkpoint](CIRKITT_AUDIT_STATE.json)) |
| Last CIRKITT development commit | `61ab7c0a2c5ecbc75c1bb5f17c332abd8eef1ccc` (audit docs and launch-safety test) |
| Push state | pushed to `origin/feature/cirkitt-audit` at `6cdddf5`; CI run 50135738641 passed (ubuntu, Python 3.11) |
| Open PR for this branch | none yet |
| Usage at checkpoint | 5-hour window 80 % used (resets 2026-12-17T21:30Z); weekly 21 % used (resets 2026-12-20T20:00Z) |

Claude configuration actually in use: model Claude Opus 5.5 (verified in session metadata); effort
`medium` (the session setting; there is no level called "Hard", the nearest is `high`, not changed
without the user's say-so); UltraCode active for the first session's turn (a multi-agent workflow ran
the audit), not a standing session setting.

## 2. Completed

1. Full file-by-file audit of main and the 11 open CIRKITT PRs: [CIRKITT_REPOSITORY_AUDIT.md](CIRKITT_REPOSITORY_AUDIT.md),
   [appendix](CIRKITT_AUDIT_APPENDIX.md), [checkpoint](CIRKITT_AUDIT_STATE.json).
2. Scope, ownership, contracts and dependency map: [CIRKITT_SCOPE.md](CIRKITT_SCOPE.md) (proposed, awaiting owner).
3. First task: `CirkittLaunchSafetyTests` in `tests/unit/test_cirkitt_checks.py`. It applies the KITT
   LINK launch rules (no process start, no signal, no `subprocess`/`multiprocessing`/`pty` import) to
   every Cirkitt module, and fails if a `cirkitt_*.py` file is missing from the safety list.
   - Result: **simulated only.** Passed on Windows, Python 3.12, with stub `fcntl`/`grp`/`pwd`/`termios`
     modules and `PYTHONUTF8=1` (30 tests in `test_cirkitt_checks`, OK). A planted `subprocess.Popen`
     and `os.kill` in a Cirkitt module made 3 of the 4 new tests fail, as intended. Linux CI (run
     50135738641, Python 3.11) passed the full suite on `6cdddf5`.

## 3. In progress

Nothing half done. The branch has the audit documents and the one test change.

## 4. Backlog (CIRKITT only, prioritized)

| # | Task | Files | Blocked by | Size |
|---|---|---|---|---|
| 1 | Confirm CI passes for this branch, open a PR to main | this branch | owner review | S |
| 2 | Bring `docs/cirkitt-designer.md` up to date: status line 3, lines 289-292 (lamp pins, `mega_io`), line 767 (`kitt_modes.py` → `kitt_admin.py`), and the stale "developer mode not built" text in `cirkitt_gui.py:14-15` | owned | none | S |
| 3 | Small code fixes: unused import `cirkitt_build.py:34`; dead branch `cirkitt_inventory.py:101`; cache `_numbers()` in `cirkitt_checks.describe()` (`:173-186`); per-conductor current for parallel wires in `cirkitt_wirechecks.py:54-63` | owned | none for the first three; #4 needs a rule for splitting current | S |
| 4 | Land PR 95 (symlink-safe writes) | owned module, PR by an earlier session | Q2 | S |
| 5 | Land stack A (PRs 89 to 94): circuit, animate, scope, DCC, LIVE, Test | owned | Q2 | L (review) |
| 6 | Rebase stack B (96, 98, 120) after the temperature bar is reconciled with `docs/pi-temp-bar.md` (PCA9685 0x43) and turnout notes are marked planned | owned + shared wiring files | Q2, Q5, Q3 | M |
| 7 | Gate the tab on developer mode instead of `--cirkitt-preview` (done, C49) | `link_admin.py`, `link_monitor_gui.py`, `test_link_admin.py` (shared) | Q4 | S |
| 8 | Turnout driver abstraction in the wiring model (scope section 6); servo and IR foul sensor parts | owned parts and wiring | Q3 for the part choice; abstraction can start | M |
| 9 | ERC rule for the B5/B6 short with T3/T4 (`supervised_drive.py:126-128`) | owned checks | turnout wiring in the model (#8) | M |
| 10 | Define the CIRKITT audit-line schema for `admin_audit.jsonl` | shared with `kitt_admin.py` | Q6 | S |
| 11 | KiCad netlist export (PR 97 design) | owned | stack A (`ohms` field) | M |

Item 9 is in review as PR #269.

Testing plan: unit tests for every pure module (text only, temp copies of real files); GUI start
tests skipped without GTK; simulated integration through KITT LINK `--demo` feeds and recorded tap
lines for LIVE and Test; hardware acceptance on the Pi with the owner (LIVE and Test read only, no
commanded steps). No hardware test has been run by this contributor.

## 5. Open questions

| Q | Question | Owner | Options | Impact | Needed by | Provisional assumption |
|---|---|---|---|---|---|---|
| Q1 | Confirm CIRKITT scope as written in CIRKITT_SCOPE.md | project owner | accept / amend | sets what this contributor may edit | before task 7 | scope as written; edit owned files only |
| Q2 | Open PRs 89 to 98 and 120 were made by earlier sessions. May this contributor review, rebase and merge them, and in what order? | project owner (Mom relays decisions on the Pi) | keep as is / hand over / close | most remaining CIRKITT features are in them | before tasks 4 to 6 | do not modify them; suggested order 95, 89-94, 96/98/120, 97 |
| Q3 | Turnout servo controller | project owner | Arduino (hut Mega + PCA9685), Pololu Maestro, DCC accessory decoder, other | turnout parts, wiring, checks | before part files for task 8 | abstraction only, nothing recorded as decided |
| Q4 | Cirkitt tab gate: keep `--cirkitt-preview` or require developer mode now? | project owner | keep flag until Test/LIVE land / developer mode now | who can see draft tools | before task 7 | answered D-217: developer mode now (C49) |
| Q5 | Temperature bar wiring: direct on Mega D2 to D11 (PR 96) or PCA9685 at 0x43 (main doc) | project owner | | stack B rebase | before task 6 | main doc (PCA9685) is current |
| Q6 | Audit-line schema for `admin_audit.jsonl` (three shapes today) | KITT LINK / admin owner | | Test panel stage changes | before stack A Test panel goes live | use `kitt_admin` shape `{ts, user, event}` plus fields |
| Q7 | Signal PCA9685s on Pi I2C (kitt-system, block_signals) or Mega I2C (inventory)? | project owner | | wiring model | before signal wiring is modelled | none recorded |
| Q8 | How does this contributor get owner decisions kept in the Pi's shared memory and from Mom? | project owner | copy to repo / share folder / relay | avoids building on stale decisions | soon | repo files only |
| Q9 | JMRI: the handoff says eliminated; repo `CLAUDE.md` keeps DecoderPro for decoder programming. Which stands? | project owner | | none for CIRKITT | none | CIRKITT uses no JMRI either way |

## 6. Known defects and risks

1. Main still writes through a fixed `<path>.tmp` (`cirkitt_edit.py:313`, `cirkitt_build.py:197`); fixed only in unmerged PR 95.
2. Fixed by C49: the tab is shown only in developer mode (D-217); `--cirkitt-preview` is ignored.
3. Stack A and stack B conflict with each other in `cirkitt_model.py` and `cirkitt_edit.py`.
4. The local Windows workstation cannot run the full suite; results here are simulated until CI runs.

## 7. Next three actions

1. Open the PR from `feature/cirkitt-audit` to main (CI passed) and ask the owner Q1, Q2 and Q3.
2. Backlog task 2 (design doc and docstring refresh) on a new `docs/cirkitt-*` branch.
3. Backlog task 3 (first three small code fixes) on a `fix/cirkitt-*` branch, with tests.

## 8. How to resume (new session)

```
cd C:\Users\lindsay\Documents\GitHub\KITT
git status --short
git fetch origin --prune
git log --oneline --decorate -n 30 --all
python -c "import json;print(json.load(open('docs/cirkitt/CIRKITT_AUDIT_STATE.json'))['completed_audit']['commit_sha'])"
git diff --name-status -M <that SHA> origin/main
```

Then read every changed file in full (not only the diff), check open PRs through the GitHub API
(`https://api.github.com/repos/Kokanee-Integrated-Transport-Team/KITT/pulls?state=open`), update the audit documents,
and advance `completed_audit` in the checkpoint only after that review is complete. If the old SHA
is missing from history, run a fresh full audit. On Windows, run CIRKITT tests with the POSIX stubs:
create `fcntl.py`, `grp.py`, `pwd.py`, `termios.py` each containing `def __getattr__(n): return 0`
in a temp folder, then `PYTHONPATH=<that folder> PYTHONUTF8=1 python -m unittest tests.unit.test_cirkitt_checks`.
Before starting work, check usage: keep 20 % of the weekly and 7 % of the 5-hour allowance in reserve.
