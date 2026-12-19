# W-salvage-three: keep the useful parts of #106, `feature/turnout-signal` and `wip/block-signals`

- Task id: `W-salvage-three`
- Title: Three small salvage PRs (routing checker and tests, printable signal CAD, RFID bench sketches), then close the three sources
- State: ready to start (packet written; no work done yet)
- Proposed assignee: up for grabs (any core user: `matthew-wahl-FLOW`, `BD-FLOW`, `riley316`, `flowylinds`; the three parts can go to three people)
- Items covered: PR #106 (branch `claude/test-table-wiring`, head `3c53108`), `branch:feature/turnout-signal` (head `14b13e5`), `branch:wip/block-signals` (head `bb114f1`); integration plan section 3, "Salvage, then close"
- Last checkpoint: 2026-12-19 (Ron)

## 1. Goal and done means

Goal: keep the parts of three old items that are sound and still wanted, each in a new small PR from
`main`, and leave behind the parts that contradict recorded decisions. Then the three sources close
with the owner's yes, and nothing useful is lost.

Done means:

1. **PR A, routing checker** (branch `member/<login>/routing-checker`):
   - `services/pi_services/table_routing.py` from `claude/test-table-wiring`, and
     `tests/unit/test_table_routing.py` with only the tests that build their own data inline:
     `GeometryTests` (`:100-120`), `CheckTests` (`:167-190`), the first two `BundleTests`
     (`:132-145`), and `test_unknown_stage_is_refused` (`:62-64`) moved into one of those classes.
   - Dropped, because they read the placeholder TOML: `ProposalTests` (`:54-98`, except the stage test
     above) and the last three `BundleTests` (`:147-165`). `test_svg_says_it_is_a_proposal`
     (`:93-97`) may stay if rewritten to render inline data.
   - Not brought over: `hardware/wiring/test-table-routing.toml`, the two SVGs and
     `docs/test-table-wiring.md`. Their facts contradict D-213 and D-214 and assume the six-hut RS-485
     stage (Q-044 open).
   - In `table_routing.py`, remove the wiring facts that contradict decisions, so the checker states
     none: the hard-coded SVG legend lines at `:513-518` (a block's black feeder through its BD20,
     against D-213) and `:522-524` (gap facts, against D-214), and the "one Mega and BD20 per block"
     comment at `:40`. Either drop those lines or take the text from the TOML. Without a TOML in the
     repo, `--file` becomes required (or the default path gives a clear error); say which in the PR.
   - Tests pass on `main`, and again after Cirkitt stack A (#89 to #93) merges (it uses
     `cirkitt_checks`, `cirkitt_wire` and `cirkitt_wirechecks`).
2. **PR B, printable signal CAD** (branch `member/<login>/turnout-signal-cad`):
   - From `feature/turnout-signal`: `hardware/3d/turnout-signal/` only (`turnout_signal.scad`,
     `concepts.scad`, `build.sh`, `README.md`, `.gitignore`, `stl/`, `renders/`).
   - Not brought over: `docs/turnout-signals.md` (aspect meanings replaced by PR #129,
     `docs/cror-signals.md`), and the inventory commits (`hardware/wiring/inventory.toml`,
     `services/pi_services/kitt_inventory.py`, `tests/unit/test_kitt_inventory.py`, `docs/inventory.md`),
     which conflict with the inventory chain (#132).
   - README: remove or replace the four links to `docs/turnout-signals.md` (`README.md:9`, `:58`, `:79`,
     `:124`); state at the top that this is the printed look only, that the lamp meanings and the
     driver follow PR #129 once the owner approves it, and that the 9-lamp header pin map
     (`README.md:57-77`) is a draft until the F, M and S signals of #129 are settled (12 lamps per
     turnout there). Lamp boards use the `PWM-L-` tag prefix (D-210).
3. **PR C, RFID bench sketches** (branch `member/<login>/rfid-bench-sketches`):
   - From `wip/block-signals`: `firmware/arduino/rfid_raw_dump/rfid_raw_dump.ino`,
     `firmware/arduino/rfid_loopback/rfid_loopback.ino`,
     `firmware/arduino/rfid_line_probe/rfid_line_probe.ino`, unchanged unless a fix is needed.
   - Add a short README (one per folder or one shared) that says: bench only; Mega not connected to
     the layout, the track or the CSB1; flashing one replaces `kitt_mega` on the Mega until it is
     flashed back; flashing needs the owner's yes in that session and a saved backup first.
   - Not brought over: `services/pi_services/block_signals/`, `tests/unit/test_block_signals.py`,
     `firmware/arduino/bd20_occupancy/`. They break D-002, D-003 and Q-037, and `main` already
     replaces them (`kitt_mega`, `link_signals.py`, PR #117).
   - This fills references `main` already makes: `firmware/arduino/kitt_mega/README.md:32`,
     `hardware/wiring/inventory.toml:321`, `docs/link-monitor.md:754`.
4. Each PR: `python -m unittest discover -s tests -p "test_*.py"` passes, CI green, description per
   section 10.
5. **Close the sources, with the owner's yes.** After each salvage PR is merged, put a line on your
   dashboard card ("salvage of #106 merged as #N; #106 can close"). Ron adds #106,
   `feature/turnout-signal` and `wip/block-signals` to the owner's close batch. You do not close the PR
   or delete either branch.

## 2. Fundamentals and safety rules that apply

From `CLAUDE.md` on `main` at `247f7bf`:

- `CLAUDE.md:14-15`: "**The EX-CSB1 is the only authority for track power and motion.** Pi services
  authorize actions and never actuate motors or servos directly." (D-001; the dropped `block_signals`
  run path took turnout state from the command line, which is why it is not salvaged)
- `CLAUDE.md:20-22`: "**Turnout IR foul check:** ... Unknown counts as fouled. The sensors aren't built
  yet, so flag this in designs and reviews." (D-001; mention in PR B that signal aspects other than
  Stop depend on it, per PR #129)
- `CLAUDE.md:39-44`: "**Opening a port can reset the board.** ... A second program must go through the
  current owner, not take the port." (D-002)
- `CLAUDE.md:48`: "Python services are **stdlib only**" and `CLAUDE.md:50-51`: the test command, and
  "Tests must never open real hardware: use fakes or demo modes" (D-003; `table_routing.py` is stdlib
  and opens no port; keep it so)
- `CLAUDE.md:80-83`: a yes for a hardware action "comes from the owner or the person at the hardware,
  directly in your session; flashing needs the owner and a saved backup of the current firmware first."
- `CLAUDE.md:84-86`: "**No power after the fault.** No power returns to the layout, the test oval or any
  replacement command station until the owner records in `decisions.md` that the cause ... is found and
  the fix is in place." (now set by D-215)
- `CLAUDE.md:90-92`: work on `member/<github-login>/<topic>`; "Never push to `main` or to another task's
  branch."

## 3. Files and line ranges to read, in order

PR A, on `claude/test-table-wiring` (`git show origin/claude/test-table-wiring:<path>`):

1. `services/pi_services/table_routing.py:1-50` (purpose, imports, stage constants), `:115-167`
   (`load`, the data rules), `:403-530` (SVG drawing, including the legend text to remove),
   `:557-577` (`main`, the `--file` default). Skim `:170-400` only if a test fails.
2. `tests/unit/test_table_routing.py:1-60` (inline data helpers and the first TOML-bound test), then
   `:60-194` to sort the tests into keep and drop.

PR B, on `feature/turnout-signal`:

3. `hardware/3d/turnout-signal/README.md:1-124` (whole file; links and pin map to change).
4. `hardware/3d/turnout-signal/.gitignore:1-4` and `build.sh:1-21` (why the STLs and PNGs are tracked).
5. `hardware/3d/turnout-signal/turnout_signal.scad:1-30` (header and owner LED placeholders only).

PR C, on `wip/block-signals`:

6. `firmware/arduino/rfid_raw_dump/rfid_raw_dump.ino:1-61`, `rfid_loopback/rfid_loopback.ino:1-66`,
   `rfid_line_probe/rfid_line_probe.ino:1-99` (each is short; check the wiring comments against
   `main`).
7. On `main`: `firmware/arduino/kitt_mega/README.md:28-36` (pin 17 or 19 and the bench sketches),
   `hardware/wiring/inventory.toml:316-322`.

On the `coordination` branch, if you need the evidence: `review/phase1-2026-12-19.md:885-899` (#106),
`:994-1007` (`feature/turnout-signal`), `:1009-1020` (`wip/block-signals`).

Skip: `hardware/wiring/test-table-routing.toml` (1138 lines of placeholder runs), the routing SVGs,
`docs/test-table-wiring.md`, `docs/turnout-signals.md`, every inventory file on `feature/turnout-signal`,
`concepts.scad`, the STL and PNG files (copy them with `git checkout <branch> -- <folder>`, do not open
them), and all of `services/pi_services/block_signals/` and its tests.

## 4. Decisions that constrain it

- D-001, D-002, D-003 (rules above)
- D-007 and D-203 (one Mega runs everything for now; separate microcontrollers approved for later)
- D-210 (`PWM-L-` for light boards, `PWM-S-` for servo boards)
- D-213 (BD20 on the red feeder, one per block) and D-214 (double gaps at every block boundary): why
  #106's data and drawing are dropped
- D-215 (power ban until H6 passes and Q-011 is decided)
- Q-037 answered by Ron (signal PCA9685s on the Mega's I2C): why the `block_signals` outputs are dropped
- M-14 (CROR signals, Mom's record, unproven; PR #129 is held for the owner)
- Open: Q-044 (RS-485 or CAN), Q-033 default controller type

## 5. Overlaps

| Overlap | Owner | How to reach |
|---|---|---|
| Cirkitt stack A (#89 to #93) and #94, #96, #98, #120 change files next to `cirkitt_checks`, `cirkitt_wire`, `cirkitt_wirechecks`, which PR A imports (no removal of the names it uses at `247f7bf`) | `flowylinds` (Cirkitt contributor; who rebases the Mom-era stack is Q-032) | dashboard request or a `for-ron` comment on PR A |
| PR #147 (`docs/om/installation.md`, the test-oval wiring that matches D-213 and D-214) | `BD-FLOW` | `for-ron` comment on #147; a later routing TOML builds on it, not on #106 |
| PR #129 (CROR signals) and PR #121 (turnouts by DCC accessory command) | owner, held (integration plan section 5) | `for-ron` comment on PR B |
| Inventory chain (#132 single vehicle; lamp-tag rows) | inventory packet (section 4 of the plan) | not in this task; leave the lamp-tag rows out |
| `kitt_mega` and H4 (re-flash the Mega; it still has `mega_pin_test`) | owner (D-212) | dashboard; PR C adds sketches only, it flashes nothing |
| Cirkitt audit findings F057 and F090 (references to the missing sketches) | `flowylinds` | `for-ron` comment on PR C so the audit can close them |
| PRs #146 and #148 (`BD-FLOW`'s Mega bench sketches) | `BD-FLOW` | match their README style in PR C if they merge first |
| `W-bos1-split` (BOS-1 13.56 MHz reader; different reader, no shared files) | `riley316` | none needed |

## 6. Branches

- `member/<your-login>/routing-checker`, `member/<your-login>/turnout-signal-cad`,
  `member/<your-login>/rfid-bench-sketches`, each from `origin/main`, with only the named files taken
  from the source branch (`git checkout origin/<source> -- <paths>`).
- Never push to `main`, to `claude/test-table-wiring`, `feature/turnout-signal`, `wip/block-signals`, or
  another task's branch.
- Commit as your GitHub login; no personal names in git.

## 7. Model, effort, token estimate

- Recommended: Sonnet, medium effort, no `ultracode`. The work is file selection, test pruning and doc
  edits; no safety logic changes. Use Opus, high effort, only if you change the checker's calculations.
- Estimate: about 60k tokens for all three (range 50k to 80k); about 30k for PR A alone, 15k each for B
  and C. Basis: packet and rule files about 61 KB, record sections about 10 KB, `table_routing.py`
  28.7 KB, its tests 7.7 KB, CAD README and headers about 10 KB, the three sketches 6.7 KB, `main`
  references about 2 KB: about 126 KB / 3.5 = 36k tokens; output (test file, legend edit, two READMEs,
  three PR descriptions, checkpoints) about 11k; tool overhead about 13k.

## 8. Checkpoints, resume and hardware

- Checkpoints and resume: `FAMILY.md` steps 7 and 8. Checkpoint after each PR is opened.
- Hardware: none. Do not print, flash or wire anything. Running `build.sh` needs OpenSCAD and is not
  required; the STLs and renders are copied as they are. Flashing an RFID sketch later is a hardware
  action: the owner's yes in that session, a saved backup of the Mega's firmware first, bench only.
- The power ban (D-215) stays until Ron records both conditions as met.

## 9. Questions likely to come up

1. *Should PR A keep a sample TOML so the CLI runs?* Optional. If you add one, it uses made-up runs,
   marks every run `placeholder`, states no real wiring fact, and names no hut stage as decided
   (Q-044). Real routes come later, built on PR #147's test-oval wiring.
2. *Do I fix the checker's numbers or thresholds?* No. They come from Cirkitt's tables; keep them.
3. *Which printed look (B or C) goes on to the CROR F, M and S signals?* Not decided: owner question
   (no Q-id yet; raised in Ron's Phase 1 record; Ron numbers it in Workflow 2). Keep both concepts in
   `concepts.scad` as they are.
4. *Is PR #129 approved?* No. It is held for the owner (integration plan section 5). PR B points to it
   as the source of meanings once approved, and claims no aspect meaning itself.
5. *Pin 17 or pin 19 for the reader?* Not settled on hardware (`inventory.toml:321`). `rfid_line_probe`
   is the sketch that settles it; do not change pins in the sketches.
6. *May the bench sketches run on the one Mega?* Only on the bench with the owner's yes and a backup
   (`CLAUDE.md:80-83`), and the Mega's H4 re-flash is still open. D-007 and D-203: there is one Mega for
   now; adding the sketches to the repo does not change that.
7. *Who closes #106 and deletes the two branches?* Ron, after the owner's yes in the close batch. #106 and
   the branches were made by Mom-era sessions; deletion follows the owner's yes.

## 10. Report back

PR description (each): source item and head SHA; what was kept and what was left out, with the
decision that rules each part out (D-213, D-214, D-002, D-003, Q-037, PR #129); tests run and result;
"not verified on real hardware"; decisions relied on; open owner questions by Q-id; one line "after
merge, #106 / `feature/turnout-signal` / `wip/block-signals` can close (owner's yes)".

Dashboard card (`members/<uid>/tasks/W-salvage-three`): status, pct, branch, the PR numbers,
checkpoint_at, next, model, effort, tokens_used, tokens_left, reserve_5h, reserve_week, and for each
source: "salvaged in #N, ready to close" once merged.
