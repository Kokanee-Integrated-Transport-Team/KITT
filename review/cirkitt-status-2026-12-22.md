# Cirkitt Designer: status, track gap check and hardware-library plan

For the stakeholder summary report (D-525) and task R-cirkitt-track-gap (issue #216, taken back from flowylinds under D-529).

- Written 05:45 UTC 2026-12-22 (22:45 Vancouver 2026-12-21, UTC-7) by the Cirkitt status side session of Ron XV.
- Basis: `main` at `cea6630` (read-only worktree), coordination branch at `d505983`, GitHub state read 2026-12-22 (27 open PRs).
- Method: one read-only workflow (run `wf_69b67080-bcd`). Six readers covered main, the three PR groups, the gap check, the SAFETY findings and the hardware library. Each reader's output went to an adversarial checker, then a completeness critic reconciled the results. Merged trees were built with `git merge-tree` and tested on scratch copies (Windows, Python 3.12, POSIX stubs). Linux CI was not run on any merged tree.
- Nothing was built, bought, flashed, powered, pushed to a PR, commented or posted. The power ban stands (D-215, amended by D-451: power returns once the USB isolators are in hand).
- Citations: main files as `path:line` at `cea6630`; PR branches as `origin/<branch>:path:line`; coordination files as `coord:path:line`. Decisions are cited by row id, because `decisions.md` line numbers move with every new row.
- Anything not read is marked **UNVERIFIED**, with what must be checked.

## Summary

1. **Cirkitt on main today** is an advice-only wiring designer inside KITT LINK. It draws the wiring, checks it (gauge, drop, short margin, fuses, LED resistors, supply load and electrical rules), cross-checks it against the device inventory, edits drafts that leave only as a patch, and exports build lists. It sends nothing, opens no port and starts no process. Its Test and LIVE panels are placeholders. Its circuit solver is on main but nothing uses it. The tab is still gated by the `--cirkitt-preview` flag, not developer mode as D-217 requires.
2. **The ten open Cirkitt PRs (#89 to #98, #120) have not moved since 2026-12-12/13.** Two have textual conflicts with main (#89, #96). Both stacks also hide a silent defect when merged with main: a duplicated table in a part file that git merges without complaint, which breaks the solver (#89) or every parts load (#96). Stack A (#89 to #94) is sound work that needs small fixes, plus a larger rework of #94. Stack B (#96, #98, #120) records designs that later decisions replaced. It is best closed and its useful parts salvaged.
3. **Track gap (owner's Cirkitt items 1 to 6):** none of the track-laying, turnout, table or joiner features exist in Cirkitt or in any open PR. Rail sections, feeders and the BD20 exist in part, at wiring level only. Several owner decisions are needed before design work: radius or diameter for the 22 in limit, SL-E88 or SL-E89, solder at every joint against expansion gaps, the frog relay rating, which board reads each BD20, and two scope amendments that would let Cirkitt own track geometry.
4. **The four SAFETY findings are all still present on main, and none has a fix PR.** All four are latent today, because no wiring file records the gauges, lengths, mains wires or Pi pins that would trigger them. Fixes S58 to S60, and S61 for D-334, are written up but not opened, because the Cirkitt area is over the five-PR limit (D-236). D-334's adjustable thresholds are not built, and no recommended ranges have been put to the owner.
5. **The hardware library** already records pins, pin types and voltage limits for 19 parts, and connectors and cited sources for the 14 that are not generic. Most of those facts are not read by any check. A proposed extension (section 4) adds power inputs, rails, data ports, logic levels, variants, cables, isolation domains and per-fact provenance, so that the D-527 audit sheets can become machine-checked part files.
6. **Recommended order (section 5):** unblock stack A from #89 to #92; fix #93; close and salvage stack B; open the SAFETY fixes as the count drops; build the library schema after the stack lands; build track features after Phase 5, once the owner has answered the questions in section 2.4.

---

## 1. What Cirkitt is and does

### 1.1 In plain words

Cirkitt reads two kinds of file:
- KITT's wiring description: `hardware/wiring/kitt-system.toml` and the wiring files it includes, today only `test-track.toml`;
- the parts library, one TOML file per part in `hardware/parts/`.

From these it builds nets, runs checks and draws the result. Every result is advice: OK, WARN, FAIL, CANNOT CHECK (a fact is missing) or NOT CHECKED (out of scope, for example mains wiring). Cirkitt never guesses a missing value (`services/pi_services/cirkitt_checks.py:13-16`).

Today's wiring data covers the CSB1, two track sections, one gapped rail and one BD20 (`hardware/wiring/test-track.toml:18-45`). Its six wires W001 to W006 are all `status = "placeholder"`, with no gauge, colour, length or current (`:49-98`). So almost every check reads CANNOT CHECK. A run of the checks on main gives 0 FAIL, 0 WARN, 1 OK, 33 CANNOT CHECK and 3 NOT CHECKED (probe of main's own code).

### 1.2 What is built on main

No `cirkitt_*.py` file has changed since `6c363dc`, the Phase 2 review point, so the line numbers in `coord:review/cirkitt.md` still apply to Cirkitt code. Line numbers it gives for `link_monitor.py`, `link_monitor_gui.py`, `kitt_admin.py`, `kitt-system.toml` and `inventory.toml` have moved.

| Area | What it does | Where |
|---|---|---|
| Data model | Parts library with KiCad-style pin types, part bridges, terminal gauge ratings; wiring places and wires with every name validated; nets by union-find over wires and bridges | `cirkitt_model.py:179-228`, `:245-303`, `:335-367` |
| Wire facts | AWG diameter, ohms per metre, 60 and 75 degC ampacity (10 to 30 AWG), bundle derating (source marked unconfirmed) | `cirkitt_wire.py:12-13`, `:26-55` |
| Link checks | Wire current against gauge, voltage drop (DC percent, DCC volts at trip), predicted far-end short against trip, fuse, resistor and LED, supply load, supply against trip; mains links NOT CHECKED | `cirkitt_checks.py:199-413` |
| Electrical rules (ERC) | One name per net, fighting outputs, floating inputs, power input with no supply, open collector without pull-up, no-connect pins; wires that claim a system link must join its two devices | `cirkitt_erc.py:56-95`, `:123-142` |
| Per-wire checks | Current, terminal gauge, one-conductor drop, red/black colour note (INFO); worst verdict colours the drawing | `cirkitt_wirechecks.py:54-168` |
| Inventory cross-check | Item place and pins exist; item pin reaches its board pin; `occupancy.toml` commissioned flag against inventory stage; stage badges | `cirkitt_inventory.py:32-176` |
| Drawing | Schematic boxes and orthogonal traces; system devices take their System-page positions | `cirkitt_scene.py:101-169` |
| Draft editor | Place, edit and remove parts and wires on a draft; undo and redo; save on the Pi; export a patch that is refused inside any git working tree; atomic writes (PR #95) | `cirkitt_edit.py:105-401`, `cirkitt_toml.py:67-125` |
| Build | Wire list, cut list (15 % slack), BOM, KITT netlist, 30-up label sheet, DRAFT summary | `cirkitt_build.py:39-221` |
| Solver | Modified nodal analysis: R, V, I, C, L, diode and LED, switch; DC and transient. Imported by no production module | `cirkitt_mna.py:104-416` |
| Tab | Model, Canvas (PNG render, zoom, pan, pick), Design (Wiring view and "Devices & pins" view), Simulate (all checks, worst first), Build (tables and Export, disabled while a draft is shown) | `cirkitt_gui.py:38-670` |
| Safety tests | Static rules over 13 Cirkitt modules and `kitt_inventory.py`: no socket, serial, process start or signal | `tests/unit/test_cirkitt_checks.py:279-332` |

Command-line tools need no gate: `cirkitt_checks`, `cirkitt_erc [--nets]` and `cirkitt_build [--out DIR --slack]`.

### 1.3 Not built, or placeholder

- **Test panel and LIVE panel**: text labels only (`cirkitt_gui.py:39-40`, `:672-675`). Their code is in open PRs #94 and #93.
- **Animation and oscilloscope**: not built (`cirkitt_gui.py:576-578`). Their code is in open PRs #90, #91 and #92.
- **Circuit-level current on every wire**: open PR #89. The design's separate solver process (`docs/cirkitt-designer.md:704-705`) is barred by the launch-safety test (finding 19 in `coord:review/cirkitt.md`).
- **Thresholds as settings (D-334)**: not built. The thresholds are module constants (`cirkitt_checks.py:44-50`), and the docstrings still say the owner has not decided them (`:18-19`, `:431`; `cirkitt_wirechecks.py:22`; `cirkitt_gui.py:576-578`).
- **KiCad export**: design note only, in open PR #97.
- **Turnout, servo and IR foul-sensor parts**: none in `hardware/parts/`. Turnout servos exist only as inventory kinds (`kitt_inventory.py:55-56`, `:82`).
- **CI coverage**: CI installs neither PyGObject nor pycairo (`.github/workflows/ci.yml:15-20`), so every GTK and render test is skipped there. Fix C55 is planned.

### 1.4 How it is started and gated

- The tab appears only when KITT LINK starts with `--cirkitt-preview`, in any mode:
  - the option is defined at `link_monitor.py:1118-1119`;
  - it is read at `link_monitor_gui.py:1399-1402`;
  - the page is built only with it, at `:3626-3635`;
  - visibility depends on it alone (`link_admin.py:68-69`, `:115-116`).
- **D-217 (the tab requires developer mode) is decided but not built.** Tests pin the flag gate (`tests/unit/test_link_admin.py:44-53`), and the on-screen header still calls developer mode a future feature (`cirkitt_gui.py:46-49`). The fix is planned as C49.
- Any developer-mode gate must also keep D-497's rule that remote sessions are view only. Main enforces it through `may_output` (`kitt_admin.py:265-269`).
- Nothing runs today: the Pi is dead (`hardware/wiring/inventory.toml:62`) and power is banned. A replacement Pi is approved (D-401).

### 1.5 The contributor's status file is stale

`docs/cirkitt/CIRKITT_DEVELOPMENT_STATUS.md` (dated 2026-12-17) is the file a new Cirkitt session reads first. Several entries are out of date:
- it lists Q1 to Q9 as open, but all are answered (Q-031 to Q-039);
- it assumes "keep the flag", against D-217;
- it says the `.tmp` fix is only in an unmerged PR, but PR #95 merged it (D-293);
- it gives the old stack-update method.

Backlog state at `cea6630`:

| # | Backlog item | State |
|---|---|---|
| 1 | Open the audit PR | Done (#149) |
| 2 | Refresh the design doc and GUI docstring | Open (planned D15, C49) |
| 3 | Small code fixes | Open (planned B16). Removal needs only the owner's yes while the owner hosts Ron (D-488) |
| 4 | Land #95 | Done (D-293) |
| 5 | Land stack A | Open; method changed (section 1.7) |
| 6 | Rework stack B | Open; mostly overtaken (section 1.6) |
| 7 | Developer-mode gate | Decided (D-217), not built (C49) |
| 8 | Turnout driver abstraction | Open. The basis has moved: D-387, D-395, D-397, D-403 to D-405, and D-408 (a working assumption until the Phase 5 evaluation, Q-141) |
| 9 | ERC rule for the B5/B6 shorts | Open; depends on 8 |
| 10 | Audit line schema | Interim answer (Q-036), not built |
| 11 | KiCad export | Design only (#97) |

D15 updates this file. The contributor (flowylinds) should be told when it does.

### 1.6 The open PRs

All ten heads are unchanged since 2026-12-12/13. GitHub shows only #89 and #96 as CONFLICTING, because the others are compared with their stacked bases, not with main. Owner approval rows are recorded for #90 `0ad2166`, #91 `b1d6e47`, #92 `d9681d9` and #93 `d504aac` (2026-12-19; `coord:handoff/ron.md:533`). None is recorded for #89, #94, #96, #97, #98 or #120. The dashboard rows themselves were not re-read in this session (UNVERIFIED).

| PR | Head | Base | What it adds | State against main | Needs to merge |
|---|---|---|---|---|---|
| #89 | `ed6d2e7` | main | The wiring as a DC circuit: current on every wire and voltage on every pin (`cirkitt_circuit.py`, +256); resistor and LED values on places; 11 tests | Conflict in `hardware/parts/README.md`. A silent duplicate in `ex-csb1.toml` breaks the solver | New head: resolve README, delete the duplicate block, CI, owner approval |
| #90 | `0ad2166` | #89 | Animated current dots and voltage or current colours on the wiring drawing; 6 tests | Inherits #89's problems | Manual retarget to main after #89 merges; queue at the approved head |
| #91 | `b1d6e47` | #90 | Virtual oscilloscope: transient solve with switching DCC outputs; fixes #89's floating second circuit; 11 tests | Inherits | As #90 |
| #92 | `d9681d9` | #91 | DCC packets encoded to NMRA S-9.1/S-9.2 and decoded back from the simulated track; 13 tests | Inherits | As #90 |
| #93 | `d504aac` | #92 | LIVE panel, read only: colours parts and wires by what KITT LINK hears, and compares reported track current with the model; 8 tests | Inherits, plus a clock defect after the main merge | A small fix (monotonic clock), so a new head and a new approval |
| #94 | `becd0bb` | #93 | Test panel: guided commissioning steps; stage changes and the commissioned flag written to a draft and exported as a patch; 16 tests | Inherits, plus the clock defect | Rework as a new PR from main (sections 1.6.2, 5) |
| #96 | `2f7a853` | main | Mega placed with BD20 LOGIC to D24; an `of` field grouping parts under one system device; a non-overlapping drawing layout; a temperature bar on Mega D2 to D11 | Conflict in `kitt-logic.svg`. A silent duplicate `bridges` key makes the Mega part unreadable | Close and salvage (section 5) |
| #98 | `6b4967b` | #96 | Track-power lamp at pin level; Grove RFID on D17; 5 V supplies; turnout chain through a hut Mega | Inherits #96 | Close and salvage |
| #120 | `ee54e2a` | #98 | Regulator heat and USB back-feed check (`check_regulator`); 8 tests | Inherits #96 | Close and salvage as a standalone PR |
| #97 | `dfef7ad` | main | Design note for a KiCad netlist export (docs only) | Clean | Four stale points; leave open until after Phase 5, or edit |

#### 1.6.1 Stack A detail (#89 to #93)

- **#89, the base.**
  - Main gained the same `[[drives]]`/`[[loads]]` block in `hardware/parts/ex-csb1.toml:187-201` through PR #113 (commit `3a48b7b`, "PR 89's drives/loads kept").
  - Git keeps both copies when it merges. The solver then refuses: "element 'drive csb1 TRACK_A_1/TRACK_A_2' is defined twice". `test_real_test_track` fails on #89, and `test_real_test_track_runs` too from #91 on. With the duplicate removed, the Cirkitt and hardware-parts tests pass apart from a known environment failure (180 tests on the #91 tree in the first run; 141 in the checker's narrower run of `test_cirkitt*.py` on a fixed #89 tree).
  - The README conflict is wording only: keep main's text and add #89's two bullets.
  - On its own, #89 grounds only the first drive, so on the real test track the track B pins solve to +6 V and -6 V instead of 12 V and 0 V. #91 fixes this (`origin/feature/cirkitt-scope:services/pi_services/cirkitt_circuit.py:145-159`). #89 to #91 should land back to back.
  - Its `build()` has the chained-bridge defect of review finding 6: a probe with four chained pins gives 1.2e-11 A instead of 0.12 A. This is latent until a wire lands on a chained pin, for example Mega GND3 or later. Main's part files now have long bridge chains (Mega, Pi, Maestro, PCA9685). Fix C46 must also cover `cirkitt_circuit.build()` if #89 lands.
- **#90 to #92** are view and simulation only, with no hardware path. #90's current colours are fixed at 0.5 and 1.0 of the 60 degC rating (`origin/feature/cirkitt-animate:services/pi_services/cirkitt_anim.py:108-112`). Whether D-334's settings also cover view colours is an owner reading (UNVERIFIED). #92's demo builds "loco 6313, speed 28", above M-01's step 24. Nothing is sent, so M-01 is not engaged. A later small PR can lower it.
- **#93, LIVE.** Main now ages every report on the monotonic clock (`link_system.py:317-320`, the D-358 audit's US-series fixes), and main's own caller passes `mono_clock()`. #93's call still passes the wall clock (merged `link_monitor_gui.py:3630-3631`). Every reading would show STALE, and `test_occupancy_and_its_age` fails on the merged tree. That is the safe direction, but the panel would be useless and the queue's CI would reject it. Under D-440's two CSB1s, LIVE keys current only by track letter, so two CSB1 places would both be compared with one reading (`origin/feature/cirkitt-live:services/pi_services/cirkitt_live.py:106-115`).

#### 1.6.2 #94, the Test panel: what the rework must cover

The 2026-12-19 packet (`coord:family/W-cirkitt-stack-a.md:23-48`) asks for:
- every stage change and commissioned record refused unless the session is in developer mode (X12, `docs/permission-modes.md:308`);
- a strict audit line through `session.audit(..., strict=True)` in the `{ts, user, event}` shape (Q-036);
- the user taken from the session, not `getpass`;
- the separate audit file removed.

Since then, it must also:
1. **Change the clock together with #93.** If only #93 switches to the monotonic clock, `watch()` compares wall-clock stamps with monotonic times. An OCCUPIED, CLEAR or tag reading taken before Start would then pass a commissioning step at once. That is false commissioning evidence, and a commissioned detector is trusted to say CLEAR (D-001). Use the `mono`, `since_mono` and `tag.mono` fields on main (`link_sensors.py:44-45`; `link_decode.py:326`).
2. **Use UTC** for step times, audit times and stage dates, consistent with D-358. `change_stage` uses local `date.today()` (`origin/feature/cirkitt-test:services/pi_services/cirkitt_test.py:281`).
3. **Call `may_output` before any record** (D-497; `kitt_admin.py:265-269`).
4. **Commission RFID readers** through `[[rfid_readers]]` in `kitt/layouts/oval-4x8/occupancy.toml:61-73`, or refuse them. The D-409 readers are on SPI, and `is_reader` needs a serial pin, so they would get only a by-eye step.
5. **Name the power ban in the detector steps.** Detector steps need DCC on the rails (`docs/commissioning.md:52-57`).
6. **Model detectors on other boards.** `detector_channel()` knows only `mega:` channels, while D-213 and D-408 move detectors to other boards. Which board reads each BD20 is not decided (section 2.3, R5).

Effort is about 4 to 6 hours of code and tests. It uses the same session check as C49 (the developer-mode gate), so it fits after C49 or with it.

#### 1.6.3 Stack B and #97 detail

- **#96**
  - Its temperature bar (direct Mega pins D2 to D11 with 220 ohm resistors) contradicts Q-035, D-262 (U-03), D-429 (the merged firmware drives the bar on the PCA9685 at 0x43) and `docs/pi-temp-bar.md:79-112`, which says not to use 220 ohm.
  - Its added `bridges` line duplicates main's fuller table (from `3a48b7b`, PR #113), and `tomllib` refuses the merged file. On a Windows test run of six modules, at least 47 tests fail.
  - Worth keeping: the `of` field, the drawing layout (it fixes review finding 13), the relaxed test counts, and the Mega place with the D24 pull-up and the BD20 wires W007 and W008.
- **#98**
  - Its Grove 125 kHz reader on D17 contradicts D-341 (Grove removal), D-409 (PN532 readers on the turnout controllers, SPI) and D-446.
  - Its turnout chain ("hut Mega, PCA9685, the one Mega, no Maestro") contradicts D-387, D-403 to D-405, D-408 (working assumption), D-412 and D-218.
  - Its supply notes cite Mom-era owner attributions. The substance is now D-242. Q-132 (supply inputs) is still open, and D-327's open facts (supply earthing) are not settled.
  - Worth keeping: the lamp wiring (D31 to D33) and the supply devices, re-sourced. The lamp's "known" status rests on pre-fault evidence. The post-fault pin test covers the Mega pins, not the LEDs (`inventory.toml:117-119`).
  - Note: main itself still records the Grove reader as known (`kitt-system.toml:206-210`), and the merged firmware still reads it on pin 17 (`firmware/arduino/kitt_mega/README.md:6`, `:21`). The Grove removal is a main-wide data and firmware gap, not only a #98 problem.
- **#120**
  - It is the most reusable piece of stack B: the only check that models a board's own 5 V regulator, and a back-feed warning that applies to the D-327 isolator design.
  - Its fixed thresholds conflict with D-334. Ron's ruling R-08 (`coord:review/phase1-owner-questions.md:194`) is WARN only, while 0.77 W is a derived figure at an assumed 40 degC.
  - Main has no `into` field and no `psu_mega` device, so a standalone version must add its own `into` fact and rewrite `test_todays_mega`. It cannot be lifted off the stack unchanged. `link_system.py` changes also need a KITT LINK review.
- **#97**
  - Docs only, and clean against main.
  - Stale points:
    - it offers a Mega breakout with the temperature bar as the first board, but the bar is on its own PCA9685 board;
    - it cites "#89 ohms" as merged;
    - its pin-numbering gap is partly closed on main, which now records connector and position for every Mega pin;
    - it asks about KiCad on a Pi that is dead.
  - Useful after Phase 5, when PCB work is planned.

### 1.7 How the stack is merged now

- D-230 says Ron updates the Cirkitt branches by merging main into them, with no rebase.
- Since then, D-234 and D-284 moved merges to the GitHub merge queue. The queue tests each PR with the latest main. `coord:handoff/ron.md:392-394` says "never merge `main` into a PR to update it".
- D-488 still forbids rebasing a shared branch.

What follows from these:
- Only PRs with a textual conflict need a new head: #89 now, and #96 if it were kept.
- **#89 needs one ordinary commit**: it moves #89's two README bullets clear of the lines main edited, and removes #89's own `[[drives]]`/`[[loads]]` block from `ex-csb1.toml` (main already has the same block). No merge of main and no rebase is needed, so this keeps to ron.md and D-488. A checker tested it on a scratch clone: `git merge-tree` against main is then clean, the merged `ex-csb1.toml` has one block, and #92 and #93 also merge cleanly onto the result.
- #90 to #92 can be retargeted to main by hand after the PR below merges and then queued at their approved heads. This repository does not delete merged branches (`delete_branch_on_merge` is false), so GitHub will not retarget them on its own. Retargeting does not change the head. Whether they pass the queue's CI is UNVERIFIED until #89 lands.
- #93 and #94 need code that exists only on main (section 5, step 2).

---

## 2. Gap check: the owner's Cirkitt items

### 2.1 What was asked

- The owner's text is Cirkitt items 1 to 6 in `coord:handoff/owner-work-list-2026-12-20.md:26-33`, recorded as D-341. They are to be planned in Phases 3 and 4 and built after Phase 5. Ron's plan row E (`:69`) adds that Ron first checks what the open PRs already cover.
- Issue #216 splits the items into eight requirements. R1 to R8 below follow the issue.
- The owner's item 2, "refer to BD-FLOW strategy for modified frog", resolves to the D-395/D-397 design now on main. Main's O&M frog section says BD-FLOW's first timed-relay version "is not used" (`docs/om/installation.md:83-86`).

### 2.2 Summary

| # | Requirement (owner item) | Cirkitt today (main or an open PR) | What the gap needs | Size |
|---|---|---|---|---|
| R1 | Atlas code 100 flex track (1) | **Partly**: a generic two-rail `track-section` part with no code, metal, length or resistance (`hardware/parts/track-section.toml:1-17`; `:4` says rail resistance is measured later, not assumed) | Track part fields (rail code, height, metal, piece length, flex flag, ohms per metre with source); a flex part file; a cited or measured rail resistance | Small |
| R2 | Peco SL-E88 #5.5 code 100 ElectroFrog, RH and LH, unmodified or modified frog, no Insulfrog (1, 2) | **Not at all** in Cirkitt or any PR. The frog design is in docs only (`docs/om/installation.md:81-113`; `docs/om/products.md:13`, `:16`) | A turnout part with stock rails, closure rails, blades and frog; a modified-frog flag on the place; relay parts; bridges that change with point position; frog checks | Medium |
| R3 | Isolated rail sections (3) | **Partly**: a one-rail `rail-section` part; only block B1's detected rail is placed, and which rail is gapped is not recorded (`hardware/parts/rail-section.toml:1-12`; `hardware/wiring/test-track.toml:34-40`) | Insulated and metal joiner parts; a rail section per block per rail (D-214 gaps both rails); gap checks | Medium |
| R4 | Feeder routing to the track (3) | **Partly**: feeders exist as wires, all placeholder, with no attach point or route (`test-track.toml:49-98`). Link-level drop and short checks exist, and #89 adds a solver | Terminal strip and bus-bar parts; feeder attach points on rail sections; a spacing check; a physical route on the plan (needs R7) | Medium (wiring), Large (physical) |
| R5 | BD20 integrated with its wiring (3) | **Partly**: a BD20 part with sources, the sense loop as a bridge, and W003/W004 through it (`hardware/parts/nce-bd20.toml:17-83`; `test-track.toml:66-82`). #96/#98 add LOGIC to Mega D24 and GND. No supply wire, indicator or turns value anywhere | V_POS supply wires; the indicator output; the sense feeder from the red bus (D-213); one BD20 per block; a turns value; checks (turns against booster, all of a block's feeders through its BD20, frog feed on the track side, node DCC taps upstream, D-412) | Small to Medium |
| R6 | 8 x 4 ft test table with extra plywood pieces, visual only (4) | **Not at all** in Cirkitt. KITT LINK's track plan draws one fixed 96 x 48 in table (`kitt/layouts/oval-4x8/track-plan.svg:8`) | A baseboard list (position, size, angle) marked visual only, drawn under the track | Small once R7 exists; Medium alone |
| R7 | GUI track laying: straight lines, snap, warning under 22 in with a manual radius, 3 ft lengths, cutting (5) | **Not at all**. The approved design rules it out: "Track is referenced by block name, never redrawn" (`docs/cirkitt-designer.md:285`, also `:518-520`) | Owner decisions to amend the design and the scope; a geometry model; a Track view with straight, arc, snap and cut tools; radius warning as a D-334 setting; automatic 3 ft pieces; track BOM and cut list | Large |
| R8 | Metal joiners plus solder at every joint (6) | **Not at all** in Cirkitt. The short check says "rail and joiners not included" (`cirkitt_checks.py:262`, `:280`). The O&M docs say solder within a block, never across a boundary (`docs/om/maintenance.md:40-41`) | Joint records (metal, insulated or gap; soldered; expansion); rail continuity in the solver; checks | Small (data), Medium (solver) |

A grep over Cirkitt code, parts and wiring on main and all ten PR branches finds no flex, plywood, radius, snap, frog, Peco or Atlas logic. The only matches are "joiner" in a part note (`rail-section.toml:4`) and in the short check's docstring and report text (`cirkitt_checks.py:262`, `:280`).

### 2.3 Notes per requirement

- **R1.** No source in the repo gives Atlas code 100 nickel-silver rail resistance per metre (UNVERIFIED: needs a cited figure or a Test-panel measurement, `docs/cirkitt-designer.md:608`). The statement that code 100 means 0.100 in rail height was not sourced in this research (UNVERIFIED). The 3 ft Atlas piece length is the owner's figure. No Atlas page was read (UNVERIFIED).
- **R2.**
  - Main's frog design (D-395, D-397) uses a route relay (SPDT) switched by the point contacts and a frog-enable relay on the keep-alive. The frog feed is taken on the track side of the block's BD20 (`docs/om/installation.md:101-108`), and Peco's blade-to-frog link is cut (`:109-110`).
  - Whether SL-E88 and SL-E89 are the right-hand and left-hand versions of the same turnout is UNVERIFIED (Peco catalogue not read). `docs/om/products.md:13` reads "TO CONFIRM: SL-E88 or SL-E89", and `docs/om/installation.md:110` says the same.
  - The relay in the turnout design is known to be underrated: "the repo's G5V-1 is rated 1 A" against a 5 A district short (`coord:review/turnout-interlock-2026-12-21.md:563`). D-403 requires relays rated for a 5 A district short.
  - The oval plan assumes "#4 or #5 turnouts about 9 in long" (`kitt/layouts/oval-4x8/README.md:35-37`). A #5.5 may change section lengths and gap positions (UNVERIFIED: needs Peco's dimensions).
- **R3 and R4.**
  - D-440 gives the test oval three power districts and a programming track on two CSB1s. Cirkitt's wiring has one CSB1 feeding the whole main (`test-track.toml:18-21`, `:49-64`). No district, booster or second CSB1 is modelled on main or any branch. D-440 also names the programming track "B1", the same id Cirkitt uses for block B1 (`test-track.toml:34-40`). A district model needs ids that cannot be confused.
  - Feeder gauge figures in the docs disagree: 20 to 22 AWG (`docs/om/full-layout.md:67`) against 24 to 20 AWG (`docs/cirkitt-designer.md:263`). The cited "a feeder every 6 ft" is for code 83 rail; no code 100 figure is recorded.
- **R5.** Which board reads each BD20 is not decided. `docs/om/installation.md:66-79` wires every BD20 to the hut-0 Mega (D24 to D29), while `docs/om/full-layout.md:28`, `:67` has the turnout node read its neighbouring blocks. No decision row settles it. This affects #94, #96's D24 wire and every R5 check.
- **R6.** The owner assigned the table view to Lindsay (flowylinds, per Ron's plan row E) "once we merge the cirkitt PRs" (`owner-work-list-2026-12-20.md:31`). D-529 took the gap task back from flowylinds, but item 4 stays assigned to her.
- **R7.**
  - The owner wrote 22"Ø (diameter). The test oval is "22 in radius" (`kitt/layouts/oval-4x8/README.md:30`), the track plan draws a 22 in radius arc (`track-plan.svg:10`), and the layout study's L13 says "minimum radius 22 in". A 22 in diameter is an 11 in radius. The difference matters for the warning, so it is listed as an owner question in section 2.4. The usual HO convention (stating radius) was not sourced in this research (UNVERIFIED).
  - The Cirkitt scope accepted under D-229 does not own `kitt/layouts/*` and has no track geometry among its responsibilities (`docs/cirkitt/CIRKITT_SCOPE.md:14-27`, `:39-43`). The design doc rules out redrawing track. Both need the owner's amendment.
- **R8.** Soldering every joint removes the joiners' slip for expansion. The layout study lists expansion gaps at intervals on long runs (`coord:review/full-size-layout-study-2026-12-22.md:325`). On about 242 ft of main that needs a rule, for example unsoldered expansion joints with their own feeders or a jumper. This report does not choose one; it is an owner question.

### 2.4 Owner decisions the track work needs

Each would go on a card with the 'Wait for stakeholder report' option (D-526). None is raised here.

1. Is the curve limit 22 in **radius** (as the oval and the layout study use) or 22 in **diameter** (as written)?
2. May Cirkitt own or generate track geometry? This amends `docs/cirkitt-designer.md:285`, `:518-520` and the D-229 scope.
3. Where does the track geometry file live: `kitt/layouts/<layout>/` beside `map.toml` and `occupancy.toml`, or `hardware/`?
4. SL-E88 against SL-E89, or both as the right-hand and left-hand pair?
5. Solder at every joint against expansion joints on the full layout.
6. Which board reads each BD20: the hut-0 Mega, or the neighbouring turnout controller?
7. The frog relay rating: the G5V-1 is 1 A against a 5 A district short.

### 2.5 Scale and architecture

- **Scale.** The combined full-layout route (D-528) has about 242 ft of main and 12 turnouts. D-531 confirms only the over-desk straight and the L22 catch; the route as a whole and its turnout count wait for the stakeholder report. At 3 ft per flex piece that is about 81 pieces and about 160 rail joints on the main alone, before sidings, turnouts and gaps. Hand-placed wiring per rail section will not scale, so per-area wiring files should be generated from the geometry. The full layout is not final, so the track layer should be built and proven on the 4 x 8 oval first.
- **Architecture** (proposal, to be designed after Phase 5):
  1. **A geometry model per layout**, in real units: pieces, turnouts, joints, blocks, feeder attach points and baseboards. It is separate from the schematic drawing (`cirkitt_scene.py`).
  2. **A derived rail graph.** Soldered metal joints merge rail nodes. Insulated joints and gaps break them. Turnout blades and frogs are bridges that change with point position. Each segment is tagged with its block and rail colour.
  3. **A link to the wiring level.** Each rail segment matches a `rail-section` place. Feeders end on those places. The ERC's existing rule that system links match wiring extends to "every rail segment has a place, and every place has a segment".
  4. **A Track view** in the Design notebook, editing through the existing draft and undo mechanism. It never writes repository files.
  5. **Rail resistance in the solver** (#89), so the drop and the whole-path short test run from booster to rail.
- **Checks this would make possible** (advice only, thresholds as D-334 settings):
  - feeder spacing;
  - both rails gapped at every block boundary (D-214) and no soldered joint across one;
  - one BD20 per block on the red feeder (D-213), with every feeder of the block through it;
  - frog rails gapped, and the frog fed only through its relays on the track side of the BD20;
  - reversing sections found by two-colouring the rail graph (`occupancy.toml` `reversing_sections` is empty today; the combined route has none, and whether a wye remains is not stated in D-528);
  - node DCC taps upstream of every BD20 (D-412);
  - minimum radius;
  - turnouts on straight track.
- **Already planned elsewhere, not new track work:** the whole-path short test is fix S58, and thresholds as settings are S61.

---

## 3. SAFETY findings and D-334

### 3.1 Status

The four SAFETY findings are in `coord:review/cirkitt.md:101-106`. The planned fixes are in `coord:review/phase2-batch2-fix-prs.md`. No fix PR exists: a search of all 231 PRs for S58 to S61, C45 to C55, D15, B16, D-334 and `check_short` finds none.

| # | Finding | Still on main | Planned fix | Live today? |
|---|---|---|---|---|
| 1 | Short current and DCC drop at trip judged per link, not over the whole feeder path from the booster | Yes: `_loop_ohm` uses only the link's own wire (`cirkitt_checks.py:218-219`, `:239`, `:278`) | S58 | Latent. Every DCC link reads CANNOT CHECK because no gauge or length is recorded |
| 2 | No check of a DCC link's trip current against the wire's ampacity | Yes: `check_fuse` skips links with no fuse (`:290-292`); wire checks use the running current (`:199-215`; `cirkitt_wirechecks.py:85-100`) | S58 | Latent, for the same reason |
| 3 | Per-wire checks have no mains (AC) case | Yes: no `"ac"` branch in `check_wire` (`cirkitt_wirechecks.py:70`, `:84-102`), while the link level skips mains on purpose (`cirkitt_checks.py:411-413`) | S59, after S58 | Latent: no wire is tagged to a mains link |
| 4 | No guard against a wire to a Raspberry Pi header pin (D-267) | Yes: the model checks only that the pin exists (`cirkitt_model.py:286-290`); no Cirkitt rule names D-267. Merged S6 (#168) covers the inventory only (`kitt_inventory.py:494-500`) | S60 | Latent: no Pi is placed in any wiring file |

Two related findings:
- **Finding 5:** the pull-up rule counts any resistor, even one with a free end (`cirkitt_erc.py:87-91`; locked in by `tests/unit/test_cirkitt_erc.py:155-157`). Fix C45, after S60. On #96's wiring, the real BD20 net reads OK correctly through the Mega's INPUT_PULLUP (`firmware/arduino/kitt_mega/kitt_mega.ino:495`).
- **Finding 10:** an unreadable inventory silently drops the "commissioned but not confirmed" ERROR from the Simulate panel (`cirkitt_inventory.py:181-182`; `cirkitt_gui.py:67-68`). The ERC command line does add a CANNOT CHECK row (`cirkitt_erc.py:182-183`). Fix C48, after C46. Latent: main's inventory loads, and `mega:B1` is not commissioned.

### 3.2 What each finding means, in plain words

- **Finding 1.** Cirkitt predicts whether a short at the far end of a feeder draws enough current to trip the CSB1. It looks at each wire on its own, so a feeder hung off a bus can read OK even when the whole path from the booster is longer. If the real short current stays under the trip, a short heats wires and rail without the booster cutting power.
  - Consequence: high. Likelihood: low until gauges and lengths are entered.
  - On a 4 x 8 oval the wire-only loop is far below the 1.2 ohm that 2 x 5 A at 12 V allows (our arithmetic), so the check will mostly read OK even after S58. The in-person short test at the far end stays the real proof.
  - The 2026-12-15 fault was a 120 V fault from a vacuum wand on the rail, with the current path not established (D-206, Q-041). It is not an example of this finding.
- **Finding 2.** On a DCC link the booster trip is the only overcurrent protection. Cirkitt never checks that the trip current is safe for the thinnest wire behind it.
  - With S58's planned rule, using the ampacity table in `cirkitt_wire.py:28`:

    | Feeder behind a 5 A trip | Rating at 60 / 75 degC | S58 reads |
    |---|---|---|
    | 24 AWG | 2.1 / 3.5 A | FAIL |
    | 22 AWG | 3.0 / 7.0 A | WARN |
    | 20 AWG | 5.0 / 11.0 A | OK |

  - The design cites Gartner's practice of short feeders of 24 to 20 AWG (`docs/cirkitt-designer.md:263`), so S58 will flag common practice. The owner should see this before S58 merges, and decide whether short feeders get an allowance.
  - The newer `table_routing.py` (PR #212, merged after the fix plan) checks trip against gauge only when a run has no current recorded (`table_routing.py:313-317`); a run with a recorded current is checked against that current alone (`:318-322`), the same gap. S58's file list does not include it.
- **Finding 3.** A mains wire drawn with a current could be graded against the low-voltage table and shown green. Mains wiring follows the electrical code, and Cirkitt is not qualified to judge it. #98 adds a fourth mains link (to `psu_mega`).
- **Finding 4.** The owner ruled that nothing is wired to the Pi's header pins (D-267). Cirkitt's editor would still let a wire to one be drawn, passed by the ERC and exported as a patch. PR review and the inventory rule would still catch it. Severity: low.

### 3.3 The trip current Cirkitt assumes

- Main records `trip_a` 5.0 A on MAIN and 0.25 A on PROG (`hardware/wiring/kitt-system.toml:404`, `:415`, `:426`, `:437`). These are DCC-EX figures for the CSB1 that was destroyed.
- Two replacement CSB1s are approved (D-402). Their firmware, flash and trip settings are not recorded (UNVERIFIED).
- DCC-EX advises a supply of at least 2 A, with 4 A or more suggested (`hardware/parts/ex-csb1.toml:22`), and a trip at about 90 % of a supply under 5 A (`:20`). With a 4 A supply the trip would be about 3.6 A. At that trip, 24 AWG still reads FAIL and 22 AWG still reads WARN.
- D-440's command station, booster, three districts and D-441's latch-off are not in `kitt-system.toml`. No planned PR adds them. **A data PR after H3 and the flash should record each district's trip and the supply rating.** Until then, S58's chain sum works on the old single-CSB1 topology.
- Stale text on main: `hardware/wiring/inventory.toml:107` and `hardware/parts/ex-csb1.toml:17` still say the replacement CSB1 is "not chosen (Q-047)" (`inventory.toml:92` says the same of the replacement Pi).

### 3.4 D-334: adjustable thresholds

- **Decided:** D-334, confirmed by Q-138. Thresholds become adjustable settings with recommended ranges. The `docs/cirkitt-designer.md` 9.5 values are the defaults. Every report flags a value set outside its range. Cirkitt stays advice only. The short and trip fixes go ahead regardless. Ron proposes the ranges in the fix PR for the owner's approval.
- **Built:** nothing. The constants are fixed (`cirkitt_checks.py:44-50`; `cirkitt_wirechecks.py:37-39`), and the code says the owner has not decided.
- **Planned:** S61, after S58 and S59. Its file list must be widened to include `cirkitt_checks.py:431`, `cirkitt_gui.py:576-578` and `table_routing.py` (`:9-10`, `:305`, `:308`, `:309-310`, `:326`, `:334-335`). If #120's check is salvaged first, its two regulator constants are added too.
- **Ranges:** no values have ever been proposed. The suggestions below are for Ron to put in S61. They are not decided.

| Setting (default) | Suggested range | Basis |
|---|---|---|
| Wire heat WARN (above the 60 degC rating) | 50 to 100 % of the 60 degC rating | `cirkitt_wire.py:8-12`, `:26-29` (NEC table, plus a reference table for thin wire) |
| Wire heat FAIL (above the 75 degC rating) | Between the 60 and 75 degC columns; above 75 degC is out of range | Same table |
| DC drop 3 % WARN / 5 % FAIL | WARN 2 to 5 %, FAIL 3 to 10 %, FAIL above WARN | Building-wiring practice. The CEC and NEC texts were not read: UNVERIFIED. A board's minimum input voltage is the better basis for 5 V rails |
| DCC drop 0.5 V / 1.0 V at trip | No range until a source is found | No source in the repo beyond the 9.5 recommendation |
| Short margin 2.0 x trip | 2 to 5 | 2 is the design's floor (`docs/cirkitt-designer.md:537`); 5 is a practical cap only |
| Supply continuous share 0.8 | 0.6 to 0.9 | The design's 80 %; the code basis was not read (UNVERIFIED); the supply's own derating is better where recorded |
| Resistor derate 0.5 | 0.25 to 0.6 | The design's 50 %; no external source |
| Colour check | WARN on or off | D-334 "wire colours a warning" |

---

## 4. The hardware library and the physical connection audit (D-527)

### 4.1 How Cirkitt models hardware today

- **Part files** (`hardware/parts/*.toml`, 19 files; schema in `hardware/parts/README.md:6-23`):
  - pins with a KiCad-style type (input, output, bidirectional, passive, power_in, power_out, open_collector, no_connect and others);
  - optional `i_max_a`, `v_min` and `v_max` per pin;
  - bridges (pins that are one conductor);
  - terminal gauge ratings;
  - `sources` written as "KEY: url : title, date, pages", with notes citing the key and a `?` prefix marking an unconfirmed fact.
  - The newer files (PRs #113 and #123) add connectors, header position per pin, MCU functions (for example RXD1, SDA, MISO), mechanical outline and holes, `[ratings] v_in`, and `[[drives]]`/`[[loads]]`.
- **What reads those facts:**
  - The loader reads pins, bridges and the two terminal ratings (`cirkitt_model.py:179-218`). It ignores everything else.
  - The ERC reads pin types, bridges, place pull-ups and resistors (`cirkitt_erc.py:56-98`).
  - `i_max_a`, `v_min` and `v_max` are parsed (`cirkitt_model.py:192-193`) but no check uses them; `v_in`, `[[drives]]` and `[[loads]]` have no reader at all (Phase 2 hardware finding 21). #89 adds the reader for drives and loads.
  - Connectors, positions and functions are read only by `tests/unit/test_hardware_parts.py`. That test checks cited dated sources (accepting either a URL or "survey on KITT's Pi", `:80`), connectors agreeing with pins, the Mega against ArduinoCore, and inventory roles against Mega functions.
- **System level** (`kitt-system.toml`, parsed by `link_system.py`):
  - devices have `supply_v`, `supply_a` and `draw_a`;
  - links have net (dc, ac, dcc or logic), volts, awg, length, current, fuse, trip, resistor, LED and pin-limit facts (`link_system.py:77-105`);
  - a device reaches a part file only through a wiring-file place with the same id (`cirkitt_model.py:267-269`).
- **Inventory** (`inventory.toml`, parsed by `kitt_inventory.py`):
  - items have stage, evidence, pins with roles, `draw_ma`, I2C address and retired flag;
  - checks cover Mega pin roles, double use (only I2C counts as a shared bus, `:455`), I2C address clashes, PCA9685 channels and the D-267 rule;
  - the Mega's pin facts are hard-coded in the checker (`kitt_inventory.py:74-84`), not read from the part file.
- **The two worked parts:**
  - `ex-csb1.toml` has 13 pins, 6 connectors, source keys S1, S2, S4 to S8, TI and W2 (S3 is defined only in a note), and notes on supply range, CH340C, 3.3 V I2C and the shield headers.
  - `arduino-mega-2560.toml` has 101 pins with header positions and MCU functions, 11 connectors, the LD1117 regulator limits, port-group current sums and a derived regulator heat note.

### 4.2 Gaps against what the audit needs

The audit plan (`coord:handoff/phase5-physical-audit-plan.md`) asks:
- per part: power input (connector, voltage, current), every data port (connector or pins, protocol, logic level, count), mechanical notes, and a source for every fact;
- per link: mating, levels, pull-ups, termination, length against the bus limit, isolation domain and who powers each side;
- across the system: pin budgets with shields and shared buses, USB port counts and current, supply budgets, and ground and isolation domains.

| Gap | Today |
|---|---|
| G1 No data-port records | Protocols exist only as pin `functions` strings. USB is one passive pin with no role, chip, ID or count. The CSB1's I2C, UART and GPIO facts are prose |
| G2 Logic level and tolerance share one field | `v_max` is an absolute maximum on the Mega (5.5 V) and a logic level on the CSB1 (3.3 V). No VIH or VIL is recorded. The ATmega2560 VIH of 3.0 V is recorded in `coord:review/phase5-step2-communications-2026-12-22.md:627` as "datasheet not read" |
| G3 Connectors cannot be checked for mating | The connector `kind` is free text, with no type, gender, pitch or mate. CSB1 connectors J105, J106 and J107/J108/J112/J113 are missing |
| G4 Power inputs lack current, polarity, protection and switch-over | These are in notes only. `v_in` is unread |
| G5 Power outputs have no rail budget | The Mega 5 V 0.8 A is in a note. The USB 500 mA is hard-coded in the inventory checker. Board draw is kept in two unconnected places (`draw_a` on system devices, `draw_ma` on inventory items), and the driving pin's limit is typed by hand on links (`pin_limit_a`, `link_system.py:102`) |
| G6 No board variants | The file describes the genuine A000067, but the audit plan and BOM buy the Keyestudio KS0002 (`coord:review/node-tc-bom-4-turnouts-2026-12-21.md:100`). The hut-0 board reported USB 2341:0042 "Arduino (www.arduino.cc)" (`arduino-mega-2560.toml:29`), while the audit plan calls hut 0 a KS0002 clone (`coord:handoff/phase5-physical-audit-plan.md:23`); which it is stays UNVERIFIED (read its silkscreen). The CSB1 board revision is unrecorded |
| G7 No shields | The Sensor Shield is an inventory item with an unknown port count. The EX-MotorShield8874 has no part file. With the 8874 fitted, the CSB1 has no free GPIO |
| G8 Verification is free text | A `?` prefix is the only mark. Source key S3 is cited (`ex-csb1.toml:21`, `:24`, `:135`, `:151`) but defined only inside a note, not in `sources` |
| G9 No cables, plugs or isolators | A wire is one conductor. The D-267 USB test relies on a link being named "USB" (`kitt_inventory.py:498`) |
| G10 No isolation or ground domains | D-327's isolators cannot be drawn or checked |
| G11 No bus length limits | Nothing to compare cable lengths against |
| G12 to G16 Checks | Pin electrical facts are never checked. SPI is treated as a pin conflict, so the planned MCP2515 plus PN532 readers on D50 to D53 would raise false conflicts (`kitt_inventory.py:433-435`, `:455`). Mega rules are hard-coded. Only the CSB1 and BD20 are placed. Stale facts remain (CH340 "adapter", `kitt-system.toml:111`; Mega on Pi USB power, `:138`, `:385-394`, against D-242) |

### 4.3 Proposed format

The format extends the existing part files. Every new table is optional, so old files keep loading (the loader already ignores unknown keys).

**Provenance on every new record.** Every rated, measured or physical value (voltages, currents, sizes, pitches, positions, genders, polarities, levels, counts, pull-ups, chips) appears in exactly one of three inline tables. Identifiers and classifications (`id`, `kind`, `pins`, `connector`, `protocol`, `role`, `bus`) are structural and need an entry only where a source is worth citing. A `derived` entry may also describe behaviour that has no value field of its own (for example switch-over or back-feed). The tables are:
- `verified = { field = "KEY locator" }`: KEY is defined in `sources`, with a URL and read date, or is a dated survey of KITT's own unit (the form the current test accepts);
- `derived = { field = "how, from which KEYs" }`: our own arithmetic;
- `observed = { field = "OBS key, what was seen" }`: a dated survey of KITT's own unit (photo, label, lsusb).

A fact not known is left out and listed in `unverified = { field = "what must be checked, where" }`. `conflict = [...]` records sources that disagree, keeps the conservative value and says why. A test enforces that every cited key is defined, that every value field appears in exactly one table, and that an unverified field has no value.

**New part-file tables:**

| Table | Contents |
|---|---|
| `[audit]` | Sheet version, area, read date, status (complete or partial), which unit or published design it describes |
| `[[connectors]]` (extended) | Plus `type` and `gender` from fixed lists, `size` or `pitch_mm`, `positions`, `keyed`, `mates`, `mating_part`, `polarity`, `role`, and `forbidden` (a decision id, for example D-267 on the Pi's 40-pin header) |
| `[[power_inputs]]` | Connector and pins; recommended and absolute voltage; input current rating; maker's minimum and suggested supply current; polarity; protection; the rails it feeds; switch-over with other inputs; the board's own draw |
| `[[rails]]` | Rail pins, nominal voltage (or "from input X"), current rating, source (regulator or fuse), and what the board itself takes. A rail marked `drive = true` can later replace `[[drives]]` |
| `[[pin_groups]]` | Summed current limits, such as the ATmega port groups |
| `[logic]` | Board default `level_v`, `vih_min`, `vil_max`, `voh_min`, `vol_max`, `vin_abs_max`, `tolerant_5v` |
| `[[data_ports]]` | Protocol, role, pin map or connector, level, count, shared-bus flag, fitted pull-ups, pins reserved by another port, chip, USB id, isolation, maximum rate. Named `data_ports` so it does not clash with #89's `Port` class |
| `[[barriers]]` | Pin groups on each side of an isolation barrier inside the part (optocoupler, USB isolator, CAN isolator) |
| `[shield]` and `[shield_slots]` | What a stacked board mounts on, which host pins it takes and which it passes through |
| `[[variants]]` | Maker, SKU, how to identify the unit in hand, and per-field overrides with their own provenance. An unidentified variant makes its overridden facts CANNOT CHECK |

**Wiring and system additions:**
- `[[place]]` gains `variant`, `on` (the board a shield sits on) and `domain` (isolation domain).
- `[[cables]]` records multi-conductor cables: kind, both ends as `place:CONNECTOR`, plug at each end, conductor map, length, twisted or shielded, status and system link. A cable with a pinout expands into wires, so nets still come from one builder.
- System links gain `from_port` and `to_port`, so the D-267 check reads the port's protocol instead of the link's name.
- A new `hardware/buses.toml` records protocol limits (USB, I2C, CAN, RS-485), each cited or UNVERIFIED. It sits outside `hardware/parts/`, because the loader treats every TOML there as a part.
- Inventory items gain `variant`, and SPI pin rows gain a bus id so several chips can share MISO, MOSI and SCK with their own chip selects.

### 4.4 Example: EX-CSB1 (additions to `hardware/parts/ex-csb1.toml`)

- Facts marked S2 were read from the DCC-EX full manual (page dated 2026-12-11) on 2026-12-21 and re-checked by a second reader. S2 does not state the 5 A output rating, that track voltage equals the supply, or the Qwiic connector's type, pitch and positions; those are cited to other sources or marked derived. The part file credits two of them to S2 (`ex-csb1.toml:19`, `:23`), which should be corrected.
- S1 (product page) and the KiCad and schematic sources (S5, S6) are the part file's existing citations; they were not re-read.
- Gender and mating fields that no source states are marked derived or UNVERIFIED.

```toml
# sources gain: "S3: https://dcc-ex.com/ex-commandstation/rtr-manual.html : DCC-EX RTR manual, read 2026-12-12"
#               "OBS: survey on KITT's Pi, lsusb 2026-12-12, of the CSB1 lost in the 2026-12-15 fault (D-206)"

[audit]
sheet = 1
area = "command stations"
read = "2026-12-21"
status = "partial"
unit = "published EX-CSB1 design (S5, S6 RevB); two replacements approved (D-402)"
unverified = { revision = "Board revision (RevB or RevC-Proto) of each replacement: read the bottom of each board on arrival" }

[[connectors]]
id = "J201"
kind = "DC barrel jack, 2.1 mm pin x 5.5 mm sleeve (S2), reverse-polarity protected by P-MOSFET Q201 (S5)"
pins = ["PWR_IN_POS", "PWR_IN_NEG"]
type = "dc-barrel"
gender = "receptacle"
size = "5.5x2.1"
mates = ["dc-barrel:plug:5.5x2.1"]
role = "power-in"
verified = { type = "S2 Input Power Barrel Jack", size = "S2 (2.1 mm inner, 5.5 mm outer)", mates = "S2", role = "S2 Input Power Barrel Jack" }
derived = { gender = "a board-mounted jack is the receptacle; S2 does not say so" }
unverified = { polarity = "Centre positive is not stated by DCC-EX: check S5 J201 pin 1 net and the supply label", mating_part = "Record the replacement supply's plug" }

[[connectors]]
id = "J101"                                   # J103 (track B) is the same with TRACK_B_1/2
kind = "Track A: pluggable 2-pin 3.5 mm screw terminal, Phoenix MC 1,5/ 2-G-3,5 (S6)"
pins = ["TRACK_A_1", "TRACK_A_2"]
type = "pluggable-terminal"
pitch_mm = 3.5
positions = 2
role = "power-out"
verified = { type = "S6 footprint (ex-csb1.toml:52)", pitch_mm = "S6", positions = "S6", role = "S2 Track A and B Outputs" }
unverified = { gender = "PCB header half of a pluggable terminal: confirm from the Phoenix datasheet", mating_part = "Phoenix plug that mates MC 1,5/ 2-G-3,5: check the catalogue and the plug in the box" }

[[connectors]]
id = "J105"
kind = "Qwiic I2C connector (S2); JST SH 1 mm 4-pin by the Qwiic standard"
# pins not listed: pad order not read
type = "jst-sh"
pitch_mm = 1.0
positions = 4
role = "data"
verified = { role = "S2 QWiic: 'a standard for an I2C bus connection', 'ALWAYS 3.3V'" }
derived = { type = "Qwiic is a JST SH 1 mm 4-pin standard; S2 names Qwiic only", pitch_mm = "as type", positions = "as type" }
unverified = { pins = "Pad order and which pad is 3.3 V: check S5 J105", gender = "Not stated in S2" }

[[connectors]]
id = "J114"
kind = "USB-C receptacle (USB 2.0), to the on-board CH340C (S5, S6)"
pins = ["USB"]
type = "usb-c"
gender = "receptacle"
mates = ["usb-c:plug"]
role = "data"
verified = { type = "S2 USB-C Power/Data Connector; S5, S6 J114", mates = "S2", role = "S2" }
derived = { gender = "the part file's own 'receptacle' (ex-csb1.toml:67), from S5/S6; not re-read" }

[[power_inputs]]
id = "MAIN"
connector = "J201"
plus = "PWR_IN_POS"
minus = "PWR_IN_NEG"
v_range = [12.0, 25.0]
supply_a_min = 2.0
supply_a_suggested = 4.0
protection = "reverse polarity: P-MOSFET Q201"
feeds = ["TRACK_A", "TRACK_B", "LOGIC"]
verified = { v_range = "S2 Terminal Adapter 'between 12v and 25v'; S1", supply_a_min = "S2 Terminal Adapter 'at least 2A'", supply_a_suggested = "S2 Terminal Adapter '4A or more'", protection = "S2 'reverse-voltage protected'; S5 Q201", feeds = "S2: one supply powers tracks and electronics" }
unverified = { own_draw_a = "Logic draw not published in S2: measure after the power ban lifts, never guess", v_abs_max = "Not published; check S5 regulator and DRV8874 limits" }
conflict = ["v_range: the S2 jack section and the RevB silkscreen say 10-25 V (ex-csb1.toml:22, :30); S1, S8 and the S2 terminal-adapter section say 12-25 V. 12 V is kept as the conservative minimum."]

[[power_inputs]]
id = "USB"
connector = "J114"
feeds = ["LOGIC"]
verified = { feeds = "S2: USB powers the board but not the rails" }
unverified = { i_max_a = "Board draw over USB not published", switch_over = "How USB and J201 share the logic rail: check S5 p.2" }

[[rails]]
id = "TRACK_A"                                # TRACK_B the same; PROG idle trip 0.25 A is a link fact (kitt-system.toml:404)
kind = "dcc"
pins = ["TRACK_A_1", "TRACK_A_2"]
v_from = "MAIN"
i_max_a = 5.0
drive = true
verified = { kind = "S2", i_max_a = "S1, S8 'up to 5A' (S2 Power Pads gives 5 A for the board and track together)", drive = "S5 DRV8874 U102 (ex-csb1.toml:18)" }
derived = { v_from = "the DRV8874 H-bridge switches the supply onto the track (S5); not stated in S2" }
unverified = { trip_a = "Firmware setting of each replacement (motor-shield-max-current, S7): record on the link after the flash. With a supply under 5 A DCC-EX advise about 90 % of it (ex-csb1.toml:20)" }

[logic]
level_v = 3.3
verified = { level_v = "S2 Qwiic 'ALWAYS 3.3V'; ESP32 3.3 V I/O (S5)" }
unverified = { tolerant_5v = "ESP32 input absolute maximum not read (Espressif datasheet): treat as not 5 V tolerant", vih_min = "Espressif datasheet not read" }

[[data_ports]]
id = "USB"
protocol = "usb2-device"
role = "device"
connector = "J114"
count = 1
chip = "WCH CH340C (U106) to ESP32 UART0 through 470 ohm"
level_v = 3.3
verified = { protocol = "S5, S6", connector = "S2", count = "S2", chip = "S5, S6 (ex-csb1.toml:21)", level_v = "S5" }
observed = { usb_id = "OBS 1a86:7523 at /dev/ttyUSB0 on the lost unit" }

[[data_ports]]
id = "I2C0"
protocol = "i2c"
role = "controller"
bus = true
pins = { sda = "OLED_SDA", scl = "OLED_SCL" }
connectors = ["J111", "J105", "J106"]
level_v = 3.3
pullups = { ohm = 5100, to = "3.3 V", fitted = "solder jumpers JP101/JP102" }
verified = { pins = "S2 OLED header order GND, V+, SCL, SDA", connectors = "S2", level_v = "S2", pullups = "S5 (ex-csb1.toml:23)" }
unverified = { pullups_state = "Whether JP101/JP102 are closed as shipped: inspect each board" }

[[data_ports]]
id = "RAILSYNC"
protocol = "dcc-in"
connector = "J110"
pins = { c = "RAILSYNC_C", d = "RAILSYNC_D" }
v_range = [5.0, 26.0]
isolated_by = "TLP2361 optocoupler through 1 kohm to IO32"
verified = { connector = "S5, S6 'Booster in'", v_range = "S2 RailSync 'between 5V and 26V'", isolated_by = "S5 (ex-csb1.toml:135)" }

[[data_ports]]
id = "SHIELD_IO"
protocol = "gpio"
connectors = ["J107", "J108", "J112", "J113"]
verified = { connectors = "S2 GPIO Headers" }
unverified = { pins = "ESP32 IO to header pad map and free pins: read S5", uart = "Serial2 pins: S4 has a heading with no body", level_v = "Confirm no level shifter on S5" }

[shield_slots]
accepts = ["ex-motorshield-8874"]
takes_all_gpio = true
verified = { accepts = "S2 GPIO Headers", takes_all_gpio = "S2: with the 8874 fitted no GPIO is free" }
unverified = { part = "No ex-motorshield-8874.toml exists: its power input and pin use are not modelled" }
```

### 4.5 Example: Arduino Mega 2560 (additions to `hardware/parts/arduino-mega-2560.toml`)

- DS facts were read from the Arduino A000067 user manual (Rev 5) once, by the research agent on 2026-12-21. The checker did not re-read them.
- KS facts were read from the Keyestudio KS0002 page and re-checked by the checker.
- Facts cited by part-file line are the file's existing citations.

```toml
# sources gain: "KS: https://docs.keyestudio.com/projects/KS0002/en/latest/docs/KS0002.html : Keyestudio KS0002 wiki, no page date, read 2026-12-21"
#               "OBS: survey on KITT's Pi, lsusb 2026-12-12, of the hut-0 Mega"

[audit]
sheet = 1
area = "Arduino boards"
read = "2026-12-21"
status = "partial"
unit = "Arduino A000067 design (CAD Rev3e), with variants"

[[variants]]
id = "a000067"
title = "Arduino Mega 2560 Rev3, genuine (SKU A000067)"
default = true
identify = "Arduino silkscreen; USB 2341:0042"
verified = { identify = "CORE lists 0x2341/0x0042 (arduino-mega-2560.toml:29)" }

[[variants]]
id = "ks0002"
title = "Keyestudio Mega 2560 R3 (KS0002), the board in the turnout BOM (D-408 working assumption)"
maker = "Keyestudio"
sku = "KS0002"
verified = { maker = "KS", sku = "KS" }
unverified = { identify = "Silkscreen and USB VID:PID of a KS0002: photograph the board and read lsusb" }

[[variants.override]]
record = "power_inputs.JACK"
field = "v_range"
value = [7.0, 12.0]
verified = { value = "KS element table 'DC7-12V'" }
conflict = ["KS 'Design of Power Supply' says 6-12 V input with 6.5-12 V recommended; the element table says 7-12 V. 7-12 V is kept as the narrower range."]

[[variants.override]]
record = "rails.5V"
field = "source"
unverified = { value = "Regulator part not named on the KS page: read the marking" }

[[variants.override]]
record = "power_inputs.VIN"
field = "switch_over"
unverified = { value = "KS says the inputs switch automatically; the circuit and threshold are not stated: check a KS0002 board (coord:review/phase5-power-protection-draft-2026-12-21.md:358)" }

[[connectors]]
id = "JACK"
kind = "DC barrel jack (X1): 5.5 mm sleeve negative, 2.1 mm centre pin positive (PWR)"
pins = ["JACK_POS", "JACK_GND"]
type = "dc-barrel"
gender = "receptacle"
size = "5.5x2.1"
polarity = "centre-positive"
mates = ["dc-barrel:plug:5.5x2.1"]
role = "power-in"
verified = { type = "DS 3.2 'X1 Power Jack Connector'", size = "PWR (arduino-mega-2560.toml:1322)", polarity = "PWR (:1322)", mates = "PWR", role = "DS 2.1" }
derived = { gender = "a board-mounted jack is the receptacle; DS does not say so" }

[[connectors]]
id = "USB"
kind = "USB-B (X2)"
pins = ["USB"]
type = "usb-b"
gender = "receptacle"
mates = ["usb-b:plug"]
role = "data"
verified = { type = "DS 3.2 'USB B Connector'", mates = "DS 4.1 'Type-B USB cable'", role = "DS 4.1" }
derived = { gender = "receptacle, as above" }

[[power_inputs]]
id = "JACK"
connector = "JACK"
plus = "JACK_POS"
minus = "JACK_GND"
v_range = [7.0, 12.0]
i_max_a = 1.0
polarity = "centre-positive"
protection = "reverse: diode D1"
feeds = ["5V"]
verified = { v_range = "DS 2.1 p.5 VIN 7 to 12 V", i_max_a = "PWR (:1322)", polarity = "PWR", protection = "CAD D1 (:24)", feeds = "CAD IC1 LD1117S50 (:25)" }
derived = { switch_over = "SCH divider: runs from VIN above about 6.6 V and T1 cuts USB 5 V (:27); no published threshold" }
unverified = { v_abs_max = "Board figure not published (LD1117 input limit 15 V is the regulator's)", own_draw_a = "Board quiescent draw not published: measure later" }

[[power_inputs]]
id = "VIN"
connector = "POWER"
plus = "VIN"
minus = "GND1"
v_range = [7.0, 12.0]
protection = "none: VIN is after D1"
feeds = ["5V"]
verified = { v_range = "DS 2.1 p.5", protection = "PWR; CAD (:24, :1128)", feeds = "SCH" }

[[power_inputs]]
id = "USB"
connector = "USB"
v_range = [4.8, 5.5]
i_max_a = 0.5
protection = "resettable fuse F1 MF-MSMF050-2"
feeds = ["5V"]
verified = { v_range = "DS 2.1 p.5 VUSB", i_max_a = "CAD F1 (:28)", protection = "CAD F1 (:28)", feeds = "DS 4.1; SCH T1" }

[[power_inputs]]
id = "5V_PIN"
connector = "POWER"
plus = "5V"
minus = "GND1"
protection = "none: bypasses the regulator and the switch-over"
verified = { protection = "PWR, as cited in inventory.toml (psu_mega notes)" }
derived = { backfeed = "With nothing on VIN, T1 joins USB VBUS to +5V, so 5 V fed here runs in parallel with the host's USB 5 V (SCH; :27)" }
unverified = { v_range = "Allowed range into the 5V pin not published in DS 2.1" }

[[rails]]
id = "5V"
kind = "dc"
pins = ["5V", "5V_2", "5V_3", "IOREF", "ICSP_5V", "ICSP1_5V"]
v_nom = 5.0
i_max_a = 0.8
source = "LD1117S50 from JACK or VIN, or USB through F1 (0.5 A)"
verified = { pins = "bridges (:40-44)", v_nom = "DS", i_max_a = "PWR 5V pin 0.8 A (:25)", source = "CAD IC1, F1 (:25, :28)" }
derived = { thermal = "At 12 V in, 200 mA of 5 V load passes the LD1117 125 C junction limit on 110 C/W (:26)" }
unverified = { reserve_a = "Board's own 5 V draw not published" }

[[rails]]
id = "3V3"
kind = "dc"
pins = ["3V3"]
v_nom = 3.3
i_max_a = 0.05
verified = { v_nom = "SCH (:1118)", i_max_a = "PIN legend 50 mA (:1115-1118); KS for KS0002" }

[[pin_groups]]
id = "PE_PG5"                                 # the other four groups at :20 follow the same form
pins = ["D0", "D1", "D2", "D3", "D4", "D5"]
i_max_a = 0.1
verified = { pins = "MCHP 31.1 notes 3-4 p.356 (:20)", i_max_a = "MCHP 31.1 (:20)" }

[logic]
level_v = 5.0
voh_min = 4.2                                 # at -20 mA, VCC 5 V
vol_max = 0.9                                 # at 20 mA
vin_abs_max = 5.5                             # VCC + 0.5 V
pin_i_max_a = 0.02
pin_i_abs_a = 0.04
verified = { level_v = "DS", voh_min = "MCHP 31.1 p.355 (:21)", vol_max = "MCHP 31.1 (:21)", vin_abs_max = "MCHP 31 p.355 (:19)", pin_i_max_a = "DOC, PIN (:19)", pin_i_abs_a = "MCHP 31 (:19)" }
unverified = { vih_min = "Read MCHP Table 31 DC characteristics; 3.0 V is recorded unread in coord:review/phase5-step2-communications-2026-12-22.md:627. Needed to judge a 3.3 V output into a Mega input" }

[[data_ports]]
id = "USB"
protocol = "usb2-device"
role = "device"
connector = "USB"
chip = "ATmega16U2"
uses_pins = ["D0", "D1"]
count = 1
verified = { protocol = "DS 3.2", connector = "DS 3.2", chip = "DS 3.2 IC4; KS for KS0002", uses_pins = "part file notes, 1 kohm to D0/D1 (:136, :150)", count = "DS" }
observed = { usb_id = "OBS 2341:0042 on the hut-0 board" }

[[data_ports]]
id = "UART0"                                  # UART1 rx D19 tx D18; UART2 rx D17 tx D16; UART3 rx D15 tx D14
protocol = "uart"
pins = { rx = "D0", tx = "D1" }                 # level from [logic]
reserved_by = "USB"
verified = { pins = "MCHP; CORE (:133, :147)", reserved_by = "part file note (:136)" }

[[data_ports]]
id = "I2C0"
protocol = "i2c"
role = "controller"
bus = true
pins = { sda = "D20", scl = "D21" }
connectors = ["COMMUNICATION", "JP6"]
pullups = { ohm = 10000, to = "+5V", fitted = "RN1, always" }
verified = { pins = "MCHP (:413, :427)", connectors = "CAD; bridges (:45-46)", pullups = "SCH RN1 (:23)" }

[[data_ports]]
id = "SPI0"
protocol = "spi"
role = "controller"
bus = true
pins = { miso = "D50", mosi = "D51", sck = "D52", ss = "D53" }
connectors = ["XIO", "ICSP"]
verified = { pins = "MCHP (:808-850)", connectors = "CAD bridges (:47-49)" }
unverified = { ss_rule = "As master, D53 must be an output (coord:review/phase5-step2-communications-2026-12-22.md:259); ATmega2560 datasheet not read" }

[[data_ports]]
id = "EXT_INT"
protocol = "gpio"
pins = { int0 = "D21", int1 = "D20", int2 = "D19", int3 = "D18", int4 = "D2", int5 = "D3" }
count = 6
verified = { pins = "MCHP INTn numbering (:164, :178, :388, :402, :416, :430); attachInterrupt numbers differ (REF-INT)", count = "MCHP" }
```

What the two examples show for the audit:
- **CSB1 and Mega I2C.** The CSB1's I2C and GPIO headers are 3.3 V. The Mega's I2C is 5 V, with 10 kohm pull-ups to +5 V that are always fitted. Under the check proposed in 4.6, a direct I2C link between them reads CANNOT CHECK until the ESP32 input limit is recorded; with a limit near 3.6 V it would be an ERROR (ESP32 datasheet not read, UNVERIFIED).
- **Mega SPI.** The Mega's SPI is one shared bus. The planned MCP2515 and PN532 readers (`coord:review/phase5-step2-communications-2026-12-22.md:58`, `:248`) need the inventory checker's SPI fix first, or they raise false pin conflicts.

### 4.6 Checks the format enables, and where they would sit

| Check | Rule | Where |
|---|---|---|
| Connector mating | Each cable end's plug is in the connector's `mates`; header genders pair; conductor maps name real pins; a `forbidden` connector is an ERROR | New `cirkitt_connect.py`, run from `cirkitt_erc.main` like the inventory cross-check (`cirkitt_erc.py:180-185`) |
| Logic level | Per net, driver level at or below each receiver's `vin_abs_max`, and `voh_min` at or above `vih_min`; CANNOT CHECK if either is unknown (the planned check at `docs/cirkitt-designer.md:541`) | New rule in `cirkitt_erc.check_nets` |
| Pin double use, shields and shared buses | A pin used twice is a CONFLICT unless every use is on one `bus = true` port; each SPI device has its own chip select; shield `takes` and `reserved_by` count as used | `kitt_inventory._check_mega` and `claimed_pins` (`kitt_inventory.py:419-467`), reading the part file and variant instead of the constants at `:74-84` |
| Port count | Demand per board against `data_ports` counts: free UARTs, I2C addresses, SPI chip selects, Sensor Shield ports, Pi and hub USB ports | `kitt_inventory.capacity` (`:634`); USB in `cirkitt_connect.py` |
| Supply budget | Rail loads against `i_max_a` minus `reserve_a`; input draw against input rating; supply against the maker's minimum; pin-group sums | `cirkitt_checks.check_supply` and `link_current` (`cirkitt_checks.py:94-126`, `:359-381`); replaces `MEGA_USB_MA` |
| Cable length | Cable and summed I2C lengths against `hardware/buses.toml`; CANNOT CHECK while a limit is UNVERIFIED | `cirkitt_wirechecks.py` and `cirkitt_connect.py` |
| Isolation domains | Domains are net components cut at `[[barriers]]`; a net or cable joining two domains without a barrier is an ERROR (D-327) | New `check_domains` in `cirkitt_erc.py` |
| D-267 | `forbidden = "D-267"` on the Pi's 40-pin header; the link rule reads the `from_port` protocol, not the link name | Connector check, plus `kitt_inventory.py:494-500` |
| Provenance gate | Every cited key defined; each field in exactly one provenance table; UNVERIFIED fields empty; overrides name real records | `tests/unit/test_hardware_parts.py` |

Any check that reads an UNVERIFIED fact reports CANNOT CHECK and quotes the "what to check" text, as Cirkitt already does for missing facts.

### 4.7 How the audit sheets would flow in

- **Now (Phase 5, before code).** The physical connection audit writes its per-part sheets as tables in `system-review.md`, as its plan says. Using the field list in 4.3 as the sheet template (power inputs, rails, data ports, logic, connectors, variants, provenance) lets each sheet move into TOML later with no re-research. Nothing is measured on hardware under the power ban. Observations are limited to dated photos, labels and earlier lsusb surveys.
- **After the stack lands.** The schema and loader come first, in one PR with the provenance test. Then the CSB1 and Mega sheets, one part per commit. Then one check per PR, in this order: mating, D-267 port flag, pin double use (with the SPI fix), budgets, levels, domains, lengths.
  - Each area's sheets go in their own PR. The PR body lists every UNVERIFIED item, and an adversarial checker re-opens every `verified` locator.
- **One record.** The part file is the machine record. A small script should generate the per-part table in `system-review.md` from the TOML, so the same facts are not kept by hand in two places.
- **Owner questions** that come out of a sheet go on cards with the 'Wait for stakeholder report' option (D-526).
- **Timing conflict.** The schema touches `Part`, `Place` and `parse_part`, which seven open PRs also change (#89 to #94 through #89's `Port` and place fields, and #96 to #98 through `Place.of`). Land or close those first.

---

## 5. Recommended order of work

Each step lists how it works, its pros and cons, and its effect on the rest. Steps 1 to 4 are housekeeping on existing work and need no hardware. Steps 5 and 6 are new work, and step 6 waits for Phase 5 by the owner's order (D-341).

### Step 1. Unblock stack A, from #89 to #92

- **How it works:**
  - One ordinary commit on #89 resolves the README wording conflict and removes #89's duplicate `[[drives]]`/`[[loads]]` block (section 1.7).
  - CI runs, the owner approves the new head, and the queue merges it.
  - Ron then retargets #90, #91 and #92 to main one at a time and queues each at its already-approved head. #91 should follow #89 closely, because it fixes #89's floating second circuit.
- **Pros:**
  - Four PRs of tested, advice-only work reach main: circuit currents, animation, oscilloscope and DCC packets.
  - The open Cirkitt count drops from 10 towards the D-236 limit.
  - The solver gains its first user, which later rail and track work needs.
- **Cons:**
  - The queue's CI for #90 to #92 after #89 is UNVERIFIED.
  - #89 adds a second copy of the chained-bridge defect (C46 must cover it).
  - #90's colour bands are fixed values outside D-334.
- **Effect:** the Place and PLACE_FIELDS changes in #89 set the base for the stack B salvage, S61, the hardware-library schema and the track model.
- **Owner's part:** approve #89's new head; confirm or re-approve #90 to #92 at their heads.

### Step 2. Fix #93; replace #94 with a new PR after the developer-mode gate

- **How it works:**
  - #93 switches its clock to `time.monotonic()` directly, because main's `mono_clock` parameter is not on its branch, and fixes its test. That needs a new head and a new approval.
  - #94's rework (section 1.6.2) depends on code that exists only on main (`since_mono`, `tag.mono`, `may_output` and C49's gate). Without merging main into the branch, it becomes a new PR from main, opened after #93 lands and after C49 (both use the same session check). #94 is closed with the owner's yes, which also frees a slot under the five-PR limit. The new PR can wait until the BD20 reader board is decided.
- **Pros:**
  - LIVE becomes ready for the first powered tests after the ban lifts.
  - #94's commissioning records gain the developer gate, the strict audit line and the correct clock, which closes a false-evidence path.
- **Cons:**
  - Neither panel can be used until a Pi, the CSB1s and power return (D-215, D-451, D-401, D-402).
  - #94's detector and reader model is unsettled (R5; D-408 is not final).
- **Effect:** commissioning is what makes a detector trusted to say CLEAR (D-001), so #94's correctness matters to every safety interlock that relies on occupancy.

### Step 3. Close stack B and salvage it

- **How it works:** close #96, #98 and #120 with the owner's yes (D-488), and open replacements from main:
  - **Salvage 1, wiring data and code:**
    - the `of` field;
    - the non-overlapping drawing layout;
    - the Mega place with the D24 pull-up and the BD20 W007/W008 wires;
    - the lamp wiring;
    - `psu_acc` and `psu_mega` citing D-242, with Q-132 named as open and D-327's isolation stated.
    - Do not copy the temperature bar, the Grove reader or the turnout chain. For the bar's LED supply, cite psu_acc from `inventory.toml:1858`; `firmware/arduino/kitt_mega/README.md:35` does not name the supply.
  - **Salvage 2, the regulator check**, after S61, so its thresholds are settings from the start. It is WARN only (R-08), with its own `into` fact and a KITT LINK review of `link_system.py`.
- **Pros:**
  - Removes records that contradict D-341, D-409, D-446, D-387, D-408, D-412, Q-035, D-262 and D-429, which a person could otherwise build from.
  - Avoids the silent `bridges` breakage.
  - Reduces the open count by three.
- **Cons:**
  - Departs from Ron's 2026-12-19 rework-in-place plan (R-02). That plan predates the decisions above.
  - Salvage 1 will conflict with #89 on `Place` and `PLACE_FIELDS` if it lands second. Landing it after #89 avoids this.
- **Effect:** the test-track wiring finally places the Mega, which makes C46 (chained bridges) live. C46 should land with or before Salvage 1.

### Step 4. Open the SAFETY and code fixes as the count allows

- **Order and dependencies** (from `coord:review/phase2-batch2-fix-prs.md`):
  1. **S58** (findings 1 and 2) first. Add `table_routing.py:313-322` to its list. Show the owner the 24 and 22 AWG outcomes before it merges.
  2. **S60** (finding 4), in parallel; it is independent.
  3. **S59** (finding 3), after S58.
  4. **S61** (D-334 settings and ranges for the owner's approval), after S58 and S59, with the widened file list in 3.4.
  5. **C45**, after S60.
  6. **C46** (including `cirkitt_circuit.build()` if #89 has landed), then C48.
  7. **C49** (developer-mode gate), before the #94 rework. It must be ordered against #127, which edits the same gate files.
  8. **C47, C50 to C55, D15** (which also refreshes the stale status file) and **B16**.
- **Pros:** closes every SAFETY finding and the D-334 decision with no hardware and no power.
- **Cons:** each opening waits on the D-236 count unless the owner allows an exception for SAFETY fixes.
- **Effect:** S58 changes verdicts on common feeder gauges, which affects the feeder choices in the track and BOM work.
- **Also needed:** a data PR, not in any plan yet, after H3 and the replacement flash. It records D-440's command station, booster and three districts, each district's trip, D-441's latch-off and the CSB1 supply rating, and refreshes the stale Q-047 text. Until then, the short checks describe the old single-CSB1 topology.

### Step 5. The hardware-library schema (D-527), after step 1

- **How it works:** section 4.3. The audit uses the field list now as its sheet template. The code follows in the order in 4.7.
- **Pros:**
  - Turns the audit's findings into checks that re-run on every change: a wrong connector, a 3.3 V part on a 5 V bus, a pin used twice, a supply over budget, a missing isolator.
  - The existing part files already contain most of the raw facts.
- **Cons:**
  - Touches the same model classes as the stack, so it must wait for step 1 (or for the stack to be closed).
  - The provenance discipline adds work to every part file.
  - Variants and shields add complexity.
- **Effect:** the physical connection audit, the turnout-node design (D-408 is still a working assumption) and the full-layout design can all be checked in Cirkitt, not only on paper. Item H of the owner's work list (the power and wiring view on the dashboard) can draw from the same data.

### Step 6. Track features (owner's Cirkitt items 1 to 6), after Phase 5

- **How it works:**
  - The owner first answers the questions in section 2.4.
  - Then build, proving each step on the 4 x 8 oval:
    1. R1, R8 and R3 data: track and joiner parts, rail sections for both rails per block, joint records;
    2. R5, completing the BD20;
    3. R2, the turnout part with switchable bridges, using the #89 solver;
    4. R7, the geometry model and Track view, with R6 baseboards on it and R4 physical feeder routes.
  - Per the owner's text, the table view (R6) goes to flowylinds once the Cirkitt PRs merge.
- **Pros:**
  - One model, from track geometry to feeders, BD20s, frogs and districts, with checks on gaps, frog feed, feeder spacing and radius.
  - Scales to the full layout's roughly 160 joints by generating the wiring files.
- **Cons:**
  - Large. R7 alone is the biggest single item.
  - Needs Peco and Atlas geometry and rail resistance from cited sources, none of which are in the repo.
  - Needs two scope amendments.
- **Effect:** feeds the train operation simulator the owner asked for (owner work list item G, which "sits on top of cirkitt designer and the layout"), and the field-test route planning.

### Summary table

| Step | Work | Waits on | Owner action |
|---|---|---|---|
| 1 | #89 new head; #90 to #92 queued | Nothing | Approve #89's head |
| 2 | #93 clock fix; close #94 and reopen its rework from main | Step 1; C49 | Approve #93's new head; yes to closing #94; later the new PR |
| 3 | Close #96, #98, #120; two salvage PRs | Step 1 for Salvage 1; S61 for Salvage 2 | Yes to closing; approve the salvage heads |
| 4 | S58, S60, S59, S61, C45 to C55, D15, B16; district data PR | Open-PR count; H3 for the data PR | Ranges in S61; the feeder-gauge outcome of S58 |
| 5 | Library schema, sheets, checks | Step 1; the audit's sheets | None beyond approvals |
| 6 | Track features R1 to R8 | Phase 5; section 2.4 answers | The seven questions in 2.4 |

---

## 6. Stale facts on main worth a data fix

These are outside Cirkitt's code but in the files it reads:
- `hardware/wiring/kitt-system.toml:111`: the CSB1's CH340 is called an "adapter"; it is on the board (`ex-csb1.toml:21`).
- `kitt-system.toml:138`, `:385-394`: the Mega is powered from the Pi's USB, against D-242.
- `kitt-system.toml:136`: "Kept free: 18, 19 (Serial1), 20, 21 (I2C)", against D-429 (the bar's PCA9685 is on I2C).
- `kitt-system.toml:206-210`: the Grove 125 kHz reader with status known, against D-341 and D-446. The merged firmware also still reads it on pin 17.
- `kitt-system.toml:94`, `:105`: `pi` and `csb1` are status known, although both were lost in the fault.
- `hardware/wiring/inventory.toml:123`, `:276`, `:297`: "Mom-reported, unproven (M-08, U-02)", although D-242 confirms U-02.
- `inventory.toml:92`, `:107` and `hardware/parts/ex-csb1.toml:17`: "not chosen (Q-047)", although D-401 and D-402 answer it.
- `hardware/parts/ex-csb1.toml`: source key S3 is defined only inside a note (`:21`), not in `sources`; S2 is credited for facts it does not state (`:19`, `:23`).
- `docs/cirkitt/CIRKITT_DEVELOPMENT_STATUS.md` and `docs/cirkitt/CIRKITT_SCOPE.md:3-5`, `:63-71`: stale against D-217, D-229, D-293 and the turnout decisions.

## 7. Not verified

- Linux CI on any merged tree. All test runs were on Windows scratch copies with POSIX stubs. GTK tests did not run.
- Whether the merge queue's CI passes for #90 to #92 once #89 has landed.
- The owner approval rows for #90 to #93 on the dashboard (taken from `coord:handoff/ron.md:533`, not re-read).
- Peco SL-E88 and SL-E89 hand and dimensions; Atlas code 100 rail resistance and piece length; the meaning of the code number.
- The replacement CSB1s' revision, firmware and trip settings; the CSB1 supply rating.
- CSB1: barrel polarity, logic draw, header-to-ESP32 map and free pins, Serial2 pins, terminal mating plug, I2C jumper state.
- Mega: VIH, board quiescent draw, allowed voltage into the 5V pin, and whether the hut-0 board is genuine or a clone.
- KS0002: identification, regulator part, switch-over, XCK pins.
- Every bus length limit (USB, I2C, CAN, RS-485).
- The CEC and NEC bases for the suggested ranges in 3.4.
- The A000067 user manual facts (read once by the research agent, not re-checked).
- Rail facts the part file credits to S2 but S2 does not state: the 5 A output rating (S1 and S8 state it), track voltage equal to the supply, and the Qwiic connector's type and size.
- The full-layout route as a whole and its 12 turnouts, which wait for the stakeholder report (D-531).
