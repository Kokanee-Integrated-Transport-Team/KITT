# W-mega-firmware-chain: rebase the kitt_mega 2 stack (#109, #139) and fix #118

- Task id: `W-mega-firmware-chain`
- Title: Rebase PR #109 after #74 (keep the READY gate), rebuild PR #139 after #109 and #117, fix PR #118
- State: open; see 'Status 2026-12-23' (#109 done as #200, #139 superseded; #118 and R-12 remain)
- Proposed assignee: up for grabs
- Items covered: PR #109, PR #139, PR #118. PR #143 is not in this task: Q-014 is answered (D-216, watchdog on after the `wdt_bench` bench test passes on this board), and the bench test is a hardware action for the owner's session. H4 flashes nothing until the owner says.
- Last checkpoint: 2026-12-19 (Ron)

## Status 2026-12-23 (Ron XX, 00:44 UTC (17:44 Vancouver 2026-12-22, UTC-7)): read this first

The owner reminded Ron that this task belongs to Ron's side (00:44 UTC). Sections 1 to 10 below are the 2026-12-19 packet. Later decisions overtook most of it:

- **#109: done.** It was replaced by #200 ('kitt_mega 2: Pi temperature bar on the hut 0 Mega'), merged 2026-12-21 06:26 UTC (D-429). #109 is closed.
- **#139: superseded.** Block occupancy lights are no longer on the hut 0 Mega (D-421, D-320): lights 2 to 5 near a turnout go on that turnout's controller, and light 1 stays on its BD20. #139 was closed on 2026-12-21. Its branch is kept.
- **#143: unchanged, out of scope.** It waits for the D-216 watchdog bench test, which needs power (D-215 power ban).
- **Still to do (the task now):**
  1. **#118 (block light fixture CAD, `feature/block-lights-cad`, head 97b0ac6, CLEAN).**
     - The README rows for lights 2 to 4 (`README.md:13-15`) and fitting step 2 (`:42-44`) were to name PCA9685 0x46 channels on the hut 0 Mega. That is now wrong. Instead, say that lights 2 to 5 are driven by the turnout controller next to the block (D-320, D-421), with the driver and pins set by the turnout node design (item J in `system-review.md`; D-408 TBD62083APG drivers on plain pins, no PCA9685; D-585 PQ-121). Name no board, channel or pin.
     - Light 1 stays on BD20 terminals 4 and 3 (D-213, D-320).
     - `preview.png`: OpenSCAD 2021.01 installed on this host on the owner's 'install' (00:47 UTC 2026-12-23), at `C:/Program Files/OpenSCAD/openscad.com`. Render from `block_lights.scad` (`part="body"`, `label="B1"`), commit it, and keep the image line.
     - CI green on the new head; the owner approves at that head; Bassam II queues it (D-599).
  2. **Mega port by id (R-12, step 4 of section 1; the owner said 'don't forget', 2026-12-20).** It is still not on main: `mega_feed.py:75` has `DEFAULT_PORT = "/dev/ttyACM0"` and `deploy/systemd/user/kitt-mega-feed.service:32` passes `--port /dev/ttyACM0`. Make one PR from main on `member/<login>/mega-by-id`:
     - the unit and the feed take the Mega's `/dev/serial/by-id/...` path from one setting;
     - both refuse to start when the setting is missing, and never fall back to `ttyACM0`;
     - update `deploy/README-deploy.md`, the install script and the kitt_mega README;
     - add tests.

     The hut 0 Mega stays on USB to the Pi (D-408) behind its isolator (D-327). This must be on main before `kitt-mega-feed` is enabled on the new Pi. Enabling it stays a hardware action with the owner's yes in that Pi's session (R-12).
- **Who:** Bassam II briefs the PR workers (D-490), Ron reviews each head, the owner approves, Bassam II queues (D-599). Model Opus, effort high. Nothing is flashed, no port is opened, nothing is powered (D-215).

Sources: `review/phase1-integration-plan.md` sections 2, 4 and 5; `review/phase1-2026-12-19.md`,
records PR#74, PR#109, PR#117, PR#118, PR#139, PR#143 (lines 191 to 300). All SHAs below were checked
on `main` at `247f7bf` on 2026-12-19.

## 1. Goal and done means

Goal: get the `kitt_mega 2` firmware and its Pi-side feeds into a state the owner can approve, one PR
at a time, without changing what reaches the Mega. Nothing is flashed, no port is opened and no
service is installed.

Order of work:

1. PR #118 (independent, can start now): fix the missing `preview.png` and the light wiring text.
2. PR #109 (only after PR #74 is on `main`): rebase `feature/kitt-mega-temp-bar` onto `origin/main`,
   resolve the conflict with #74 in `services/pi_services/mega_feed.py` and
   `firmware/arduino/kitt_mega/README.md`, keep the READY gate.
3. PR #139 (only after #109 and #117 are both on `main`): rebuild `feature/kitt-mega-block-lights`
   as `origin/main` plus its own commit `91ff06a`, so its diff is only that commit and the conflict
   resolution.
4. **Mega port by id (R-12; owner 2026-12-20: "don't forget"), only after PR #74 is on `main`:** one
   small PR that stops `kitt-mega-feed` and `mega_feed` naming `/dev/ttyACM0`. The unit and the feed
   take the Mega's `/dev/serial/by-id/...` path from one setting (the exact name is read on the new
   Pi, since it includes the board's serial number), refuse to start when the setting is missing, and
   never fall back to `ttyACM0`. Update `deploy/README-deploy.md`, the install script and the
   kitt_mega README, with tests. Must be on `main` before the service is enabled on the new Pi;
   enabling itself stays a hardware action with the owner's yes in that Pi's session (R-12).

Check the preconditions with:
`git merge-base --is-ancestor 25c37aa origin/main` (#74 merged),
`git merge-base --is-ancestor 65f6782 origin/main` (#117 merged), and for #109 the merge commit of
PR #109 on `main` (`gh pr view 109 --json mergeCommit`).

Done means, per PR:

- **#118** (branch `feature/block-lights-cad`, head `97b0ac6`): `hardware/3d/block-lights/preview.png`
  committed (rendered with OpenSCAD from `block_lights.scad`, `part="body"`, `label="B1"`), or, if
  OpenSCAD cannot be used, the image line (`README.md:8`) removed and the PR body's "plus a preview
  render" corrected. The README rows for LEDs 2, 3 and 4 (`README.md:13-15`) and fitting step 2
  (`README.md:42-44`) name the PCA9685 at 0x46 and the channel per block, as in
  `docs/block-lights.md` (from #117): B1 ch 0 and 1, B2 ch 2 and 3, B3 ch 4 and 5, B4 ch 6 and 7,
  B5 ch 8 and 9, B6 ch 10 and 11; light 4 on ch 12 (B1 to B3) or ch 13 (B4 to B6), sourced. No
  "Mega pin" fallback remains (it was dropped in #117 commit `65f6782`). Light 1 (BD20 terminals
  4 and 3) and light 5 (sunk on ch 14 or 15) stay as written. CI green on the new head.
- **#109** (branch `feature/kitt-mega-temp-bar`, head `96d61c5`, 52 behind): rebased onto
  `origin/main` with #74 in it. In `mega_feed.main()` both changes survive: #74's
  `except FeedAlreadyRunning` branch returning `EXIT_ALREADY_RUNNING` before the generic
  `except OSError`, and #109's `LampRelay(tap, feeds=...)` with `BarFeed`. In the kitt_mega README
  both survive: #74's `systemctl --user stop kitt-mega-feed` before any upload, and #109's bar
  section. The READY gate is unchanged (section 2). One new test: a Mega that prints bench-sketch
  lines and never a `READY` line gets no bar letter (only the `?` hello). Full test suite passes; CI
  green on the new head.
- **#139** (branch `feature/kitt-mega-block-lights`, head `df11b7b`): rebuilt on `origin/main` with
  #109 and #117 in it, by cherry-picking `91ff06a`. `git diff origin/main...HEAD` shows only the 7
  files `91ff06a` touches. `LightsFeed` keeps the same gate (lights only to firmware whose READY lists
  `lights` channels). The #74 `FeedAlreadyRunning` branch survives in `main()`. Full suite passes; CI
  green on the new head.
- Each PR description updated as in section 10. The owner approves each at its new head; Ron merges.

Out of scope: any change to #143 or its branch `feature/kitt-mega-watchdog`; any change to #74 or
#117 before they merge (step 4 follows #74 in its own PR); the `kitt_mega` version number (owner question, section 9); flashing (H4).

## 2. Fundamentals and safety rules that apply

From `CLAUDE.md` on `main` (`247f7bf`):

- `CLAUDE.md:14-15` (D-001): "**The EX-CSB1 is the only authority for track power and motion.** Pi
  services authorize actions and never actuate motors or servos directly. EX-RAIL must stay safe
  with the Pi offline."
- `CLAUDE.md:16-17` (D-001): "**Dry run by default.** The dispatcher, the Throttle window and the
  right-of-way planner send nothing unless deliberately armed. Never add a command path to KITT
  LINK's viewer process."
- `CLAUDE.md:30` (D-001): "KITT LINK (`link_monitor`) is **not a safety device**. Never use it to
  decide power is off."
- `CLAUDE.md:39-40` (D-002): "**Opening a port can reset the board.** Never open either one
  casually: not for a quick test, and not in a helper that runs on every button press."
- `CLAUDE.md:41-43` (D-002): "Owners hold an exclusive lock (`flock`, plus `TIOCEXCL` on the CSB1). A
  second program must go through the current owner, not take the port."
- `CLAUDE.md:44` (D-002): "A new feature that needs a port it doesn't own must be **off by default**
  (opt-in flag)."
- `CLAUDE.md:48` (D-003): "Python services are **stdlib only**".
- `CLAUDE.md:49-50` (D-003): "Run the tests before every PR. CI runs the same command on Python 3.11:
  `python -m unittest discover -s tests -p "test_*.py"`"
- `CLAUDE.md:51` (D-003): "Tests must never open real hardware: use fakes or demo modes".
- `CLAUDE.md:80-83`: "A yes for a hardware action (flashing a board, opening a port, powering the
  track, moving a train, changing wiring) or a permission prompt comes from the owner or the person at
  the hardware, directly in your session; flashing needs the owner and a saved backup of the current
  firmware first."
- `CLAUDE.md:84-86` (D-202): "**No power after the fault.** No power returns to the layout, the test
  oval or any replacement command station until the owner records in `decisions.md` that the cause of
  the 2026-12-15 120 V fault is found and the fix is in place. A yes in a session does not cover
  this." The conditions are D-215 (H6 passed and recorded, and Q-011 decided); neither is met.
- `CLAUDE.md:90-92`: "Work in your own clone or worktree on `member/<github-login>/<topic>` ... and
  open a PR against `main`. Never push to `main` or to another task's branch."

The READY gate is a safety property of this task. Bar letters are lowercase `a` to `z`, and the
bench sketches on the Mega read lowercase letters as commands: in `mega_pin_test`, `a` runs the
automatic test that drives every pin (`firmware/arduino/mega_pin_test/mega_pin_test.ino:515` at
`cbc6471`, PR #146); `bd20_bench_test` reads `a`, `t`, `1`, `0` (`bd20_bench_test.ino:222-225` at
`e23cec3`, PR #148). The Mega runs `mega_pin_test` today (H4). So `mega_feed` must send a feed
nothing until the firmware's `READY` line lists that feed's pins. The gate is:

- `services/pi_services/mega_feed.py:288-293` at `96d61c5`, `_feed_allowed()`: port open in this
  generation, `self.firmware is not None` (a READY seen), not quiet, and `self._caps.get(kind)` set
  from the READY line.
- `mega_feed.py:251-268` at `96d61c5`: `_caps` is filled only when a READY line is parsed.
- `mega_feed.py:419-432` at `96d61c5`: lamp letters are held until READY (`NO_READY`).
- Tests at `96d61c5`: `test_nothing_before_ready` (`tests/unit/test_mega_feed.py:646-649`) and
  `test_no_bar_letters_to_firmware_without_a_bar` (`:662-669`).

Do not loosen any of these in conflict resolution. M-05 (`decisions.md`) is the related known risk:
bytes during the bootloader's wait can stop the sketch from starting.

## 3. Files and line ranges to read, in order

Read with `git show <sha>:<path>` or `git diff`; line ranges were checked on 2026-12-19.

1. `CLAUDE.md` on `origin/main`, lines 12 to 60 and 78 to 92: the rules quoted in section 2.
2. `coordination` branch: `FAMILY.md`; this packet; `decisions.md` rows D-001 to D-007, D-202,
   D-203, D-212, D-215, M-05, M-17, D-216; `questions.md` rows Q-011, Q-012, Q-035. Skip the rest.
3. `git diff f00509c 25c37aa -- services/pi_services/mega_feed.py firmware/arduino/kitt_mega/README.md`
   (about 6 KB): #74's side of the conflict (`FeedAlreadyRunning`, `EXIT_ALREADY_RUNNING`, systemctl
   text).
4. `96d61c5:services/pi_services/mega_feed.py`, lines 1 to 35 (docstring), 75 to 92 (constants),
   130 to 162 (`BarFeed`), 244 to 330 (`mega_line`, `_note_line`, `_feed_allowed`, `_run_feeds`,
   `_write_feed`), 419 to 458 (`_write`), 639 to 689 (`main`): #109's side and the gate.
5. `96d61c5:tests/unit/test_mega_feed.py`, lines 600 to 730 (`HELLO_2`, `StubBarSource`,
   `BarFeedTests`): where the new test goes.
6. `96d61c5:firmware/arduino/kitt_mega/kitt_mega.ino`, lines 1 to 70: pin map and READY line (the
   identity the gate parses).
7. `cbc6471:firmware/arduino/mega_pin_test/mega_pin_test.ino`, lines 510 to 526, and
   `e23cec3:firmware/arduino/bd20_bench_test/bd20_bench_test.ino`, lines 170 to 226: bench-sketch
   commands and start-up lines, for the new test's fake lines.
8. For #139: `git show 91ff06a` (about 37 KB, 7 files): the commit you cherry-pick. Then
   `df11b7b:services/pi_services/mega_feed.py` lines 168 to 200 (`LightsFeed`) and 675 to 712
   (`main` with both feeds), and `df11b7b:tests/unit/test_mega_feed.py` lines 735 to 800
   (`LightsFeedTests`).
9. For #118: `97b0ac6:hardware/3d/block-lights/README.md` (45 lines, all);
   `97b0ac6:hardware/3d/block-lights/block_lights.scad` lines 1 to 27 (parameters `part`, `label`,
   `led_d`); `65f6782:docs/block-lights.md` lines 181 to 240 (the 0x46 channel tables and wiring).
10. Review records in `coordination:review/phase1-2026-12-19.md` lines 193 to 300 (PR #74, #109,
    #117, #118, #139, #143) if a question comes up that this packet does not answer.

Skip: `kitt_mega.ino` beyond line 70 unless a conflict lands there; `block_lights.py`,
`link_decode.py`, `link_firmware.py`, `link_monitor.py` (reviewed clean; take them as they are);
`docs/link-monitor.md` (no textual conflict reported); everything in #143 and
`firmware/arduino/wdt_bench/`; branch `feature/kitt-mega-pca-bar` (superseded by #109, never merge
or flash it); `deploy/systemd/` (#74's files, not changed here).

## 4. Decisions that constrain it

- D-001, D-002, D-003 (`CLAUDE.md`, section 2).
- D-007 and D-203: one Mega runs everything for now; the lights and the bar stay on it.
- Q-035 (answered): temperature bar on PCA9685 0x43, OE D5, on the Mega's I2C (`docs/pi-temp-bar.md:79-89`
  on `main`, PR #131).
- D-210: tag prefixes `PWM-L-` and `PWM-S-`. No tag appears in these diffs; the inventory side is
  W-inventory-132.
- D-212: the owner supervises 3D printing. #118 changes files only; nothing is printed.
- D-213, D-214: do not change light 1's wiring (BD20 terminals 4 and 3).
- D-215 and D-202: the power ban. Nothing in this task powers anything.
- Superseded approvals: the Mom-era rows `mega-combined-merge-111-86-109` and
  `block-occupancy-lights-merge-block-lights` no longer apply; the owner approves each PR again at its
  new head (`decisions.md`, "Merge approvals given to Mom").
- U-03 (unproven): the hut-0 map (0x46 with OE D4, reserved pins). Keep the pins as they are; the
  proof comes when the owner approves #132 at its head (W-inventory-132).

## 5. Overlaps

| Item | Relation | Owner | How to reach |
|---|---|---|---|
| PR #74 (`feature/mega-feed-autostart`, `25c37aa`) | must be on `main` before #109's rebase; its side of the conflict | Ron's merge queue (plan section 1); owner approves | dashboard request or a `for-ron` comment on #109 |
| PR #117 (`feature/block-occupancy-lights`, `65f6782`) | must be on `main` before #139; #139 lacks its last commit | Ron's merge queue | as above, on #139 |
| PR #143 (`feature/kitt-mega-watchdog`, `b029ec3`) | contains #109 and #139; becomes stale after this task; waits for the `wdt_bench` bench test (D-216: bench only, firmware backup first, owner's yes in that session) | owner (D-216) | do not touch; mention in the #139 PR description |
| Branch `feature/kitt-mega-pca-bar` | contained in #109; in Ron's close batch | Ron | none needed |
| PR #146, PR #148 (`BD-FLOW`) | the bench sketches the READY gate protects; no file overlap | `BD-FLOW` | dashboard |
| H4 (re-flash `kitt_mega`) | decides which build goes on the Mega; flashes nothing until the owner says | owner (D-212) | dashboard request |
| `W-inventory-132` (#132, #133) | inventory rows for the same boards: 0x43 OE D5, 0x46 OE D4 | up for grabs | dashboard card of that task |
| `W-cirkitt-stack-a` (#90 to #94), `W-cirkitt-stack-b` (#96 bar on 0x43) | share `docs/link-monitor.md`; #96 shows the same bar board | `flowylinds`, pending Q-032 | dashboard, or a `for-ron` comment on #109 |
| `W-kitt-link-bms` (#127, #144) and PRs #136, #140 | share `link_monitor.py`, `docs/link-monitor.md`; no textual conflict reported | up for grabs | dashboard card of that task |
| `G-pca9685-research` | the breakout's OE pull-up and defaults behind "dark at power-up" | up for grabs | dashboard card of that task |
| `W-track-docs-refresh` | lists #118 as yours (its overlap table) | `BD-FLOW` and up for grabs | dashboard |
| Follow-up to #117 (`docs/block-lights.md`) | its text records U-03 and M-03 as owner-approved and predates D-213 | not assigned | optional step 6 below, or tell Ron |

## 6. Branch

This packet rebases existing PRs, so it works on their branches:

- #118: `feature/block-lights-cad`. Add commits; no rebase needed (it merges cleanly). Normal push.
- #109: `feature/kitt-mega-temp-bar`. Rebase, then
  `git push --force-with-lease=feature/kitt-mega-temp-bar:96d61c5 origin HEAD:feature/kitt-mega-temp-bar`.
- #139: `feature/kitt-mega-block-lights`. Rebuild, then
  `git push --force-with-lease=feature/kitt-mega-block-lights:df11b7b origin HEAD:feature/kitt-mega-block-lights`.

The lease pins the head recorded here. If it fails, someone else pushed: stop and ask Ron. These
are the only force pushes this packet allows. If your user does not want a force push on a PR
branch, push to `member/<your-github-login>/kitt-mega-temp-bar` (or `.../kitt-mega-block-lights`),
open a new PR against `main` that says "Replaces #109" (or #139), and post a `for-ron` comment on the
old PR. Never push to `main`, `coordination` (except your own family file, FAMILY.md step 7),
`feature/kitt-mega-watchdog`, or any other branch.

Optional step 6: after #117 is on `main`, a separate small PR on
`member/<your-github-login>/block-lights-doc-labels` that rewords `docs/block-lights.md:3-6` and
`:183-187` (U-03 as Mom-reported; M-03 superseded by D-218, the Maestro is allowed again) and `:176-179` (B2 to B6 detectors decided by
D-213, one BD20 per block on the red feeder). Ask Ron first; it is not required for done.

## 7. Model, effort, ultracode and token estimate

- Model: Opus. Effort: high. ultracode: no.
- Basis: the work is conflict resolution in the Mega's port owner, where a wrong merge can send bytes
  to a sketch that treats them as commands; it is small but needs care, not breadth.
- Tokens, reading (bytes / 3.5): `CLAUDE.md` 8 KB; coordination files 40 KB; this packet 16 KB; #74
  diff 6 KB; `mega_feed.py` ranges 18 KB; tests 5 KB; sketch header 5 KB; kitt_mega README 13 KB;
  `91ff06a` 37 KB; #118 files 4 KB; `block-lights.md` range 5 KB; bench sketch ranges 2 KB; conflict
  views and test output about 20 KB. About 180 KB, so about 51,000 tokens.
- Output: commits, one test, conflict resolution, three PR descriptions and checkpoints: about
  15,000 tokens.
- Estimate: about 66,000 tokens. Plan for up to 110,000 with conflict iterations. A natural split is
  one session for #118 and #109, and one for #139 after #109 merges.

## 8. Checkpoint, resume and hardware rules

- Checkpoints and resume: `FAMILY.md` steps 7 and 8. Checkpoint at least after the #118 push, after
  the #109 rebase is pushed, while waiting for #109 or #117 to merge, and after the #139 push. Write
  the branch, last commit SHA and the exact next step.
- While waiting on a merge, stop and checkpoint; do not start #139 early.
- Hardware: nothing in this task touches hardware. No flashing (H4 waits for the owner; flashing needs
  the owner's yes and a backup first, and the pre-`kitt_mega` backup in M-17 was on the dead Pi's
  NVMe, H1). No `arduino-cli upload` or `monitor`. `arduino-cli compile` is allowed if installed; it
  opens no port. No running `mega_feed` against a real device. No installing or enabling
  `kitt-mega-feed.service`. No power: D-215.
- Tests: `test_mega_feed.py` and others import `termios` or `fcntl`, which Windows lacks. Run the
  suite on Linux, macOS or WSL; if you can only run part of it, say which part in the PR and rely on
  CI (Python 3.11 on Linux) for the rest.
- Installing OpenSCAD for the #118 render is a software install on your user's computer: ask them
  first.

## 9. Questions likely to come up

| Question | Answer and basis |
|---|---|
| #109 and #139 both say `kitt_mega 2`. Bump #139 to 3? | Not decided. **Owner question, no Q-id yet** (Ron assigns one in the plan section 6 consolidation). Meanwhile change no version number. Nothing is flashed until the owner says (H4), and #109 and #139 merge back to back. Put the question in both PR descriptions. |
| #74 is not merged yet. What now? | Do #118, then checkpoint and wait. The rebase needs #74 on `main` (plan section 2). |
| Fix the coupling where `BarFeed` is lost if the lamp socket fails (`mega_feed.py:659-668` at `96d61c5`)? | No. The code says it on purpose: "keep reading the Mega, write nothing to it". The bar then shows unknown, which is safe. Note it in the PR description. |
| Replace `/dev/ttyACM0` with the Mega's by-id path? | Yes, as step 4 of the order of work, after #74 merges and before the service is enabled on the new Pi (R-12). |
| May I flash or bench test on the Mega? | No. H4, owner's yes and a backup first (`CLAUDE.md:80-83`). The watchdog bench test (`wdt_bench`, #143) is the owner's hardware step under D-216: bench only, firmware backup first, the owner's yes in the session doing it. Not this task. |
| Turn on the watchdog, or rebase #143 too? | No. Q-014 is answered (D-216: yes, after the bench test passes on this board), but the bench test has not run and #143 is outside this task. Leave `feature/kitt-mega-watchdog` alone. |
| Is the 0x46 / OE D4 / 0x43 / OE D5 map approved? | 0x43 and D5 are on `main` (Q-035, PR #131). The rest is U-03, Mom-reported and unproven. Keep the pins; do not relabel them in these PRs; the proof is the owner's approval of #132 (W-inventory-132). |
| Which PCA9685 breakout, resistor values, self-flashing LED model, LED diameter (kit B073QMYKDM)? | Not decided. **Owner questions, no Q-id yet.** Not needed for this task; leave the README's "check before printing" text as it is. |
| Should the Mega and light 1 supply wording change? | Not now. It waits for the protection study (Q-011, on hold) and Q-012 (needs-owner). |
| Pi temperature thresholds for the replacement Pi? | Unknown until H3 names the model. Not this task; note it in the #109 PR as not verified. |
| The rebase of #109 repeats the same conflict across the WIP commits. | You may squash #109's own commits (`cb5e92c`, `94d06f7`, `9d53ec2`, `ebee6c1`, `96d61c5`) into one commit on `origin/main`, listing the originals in the message. Say so in the PR. |
| Who approves and merges? | The owner approves each PR at its new head; Ron reviews and merges one at a time with `--match-head-commit`. |

Any other decision: write `members/<uid>/requests/<question-id>` on the dashboard
(https://claude.ai/artifact/UpYV72SUsLq6YWkzTTS73A) and post the same text as a `for-ron` comment on
the PR (`FAMILY.md` step 6).

## 10. Report back

PR description (each of #118, #109, #139):

- What changed, and for a rebase: the base SHA, the old head (`96d61c5` or `df11b7b`), and how each
  conflict was resolved (file and function).
- That the READY gate is unchanged, with the test names that show it, including the new one.
- Tests: the command, where it ran (OS, Python version), the count, and CI on the new head.
- Not verified on hardware: nothing was flashed, compiled to a board, or run against a port; the
  Mega still runs `mega_pin_test` (H4).
- Decisions relied on: D-001, D-002, D-003, D-007, D-203, D-212, D-215, D-216, Q-035.
- Open questions: the `kitt_mega` version (no Q-id yet), #143 waiting for its D-216 bench test, the breakout and LED questions
  for #118.
- On #139: that #143 now contains stale copies of #109 and #139 and needs its own rebase after its D-216 bench test.

Dashboard card `members/<uid>/tasks/W-mega-firmware-chain`: status, pct, branch (the PR branch in
work), pr (118, 109 or 139), checkpoint_at, next (one line), model, effort, tokens_used, tokens_left,
reserve_5h, reserve_week.
