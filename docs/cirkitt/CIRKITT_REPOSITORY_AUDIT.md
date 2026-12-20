# CIRKITT repository audit

First full audit for the CIRKITT (Cirkitt Designer) assignment. File-by-file coverage, every finding
and its verification verdict are in [CIRKITT_AUDIT_APPENDIX.md](CIRKITT_AUDIT_APPENDIX.md). The
machine-readable checkpoint is [CIRKITT_AUDIT_STATE.json](CIRKITT_AUDIT_STATE.json). Scope and
interfaces: [CIRKITT_SCOPE.md](CIRKITT_SCOPE.md). Backlog and next steps:
[CIRKITT_DEVELOPMENT_STATUS.md](CIRKITT_DEVELOPMENT_STATUS.md).

## 1. Audit record

| Item | Value |
|---|---|
| Repository | https://github.com/Kokanee-Integrated-Transport-Team/KITT |
| Remote / ref | `origin` / `origin/main` |
| Audited commit | `e35e4b9929c48ff66a96ee32c7ad3d9667f877ae` (Merge PR 87, feature/epicac, 2026-12-15) |
| Audit type | full |
| Started / completed (UTC) | 2026-12-17T16:37Z / 2026-12-17T18:32Z (origin/main re-fetched at completion, unchanged) |
| Files on the ref | 239 tracked: 236 text files read in full, 3 PNG icons inspected by metadata only, 0 unread |
| Open CIRKITT PRs read in full | 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 120 (full diffs against their merge bases) |
| Other branches | 136 remote refs listed; 63 have commits not on main. Non-CIRKITT branches and their 41 open PRs were listed, not read line by line |
| Issues | none open (GitHub API) |
| CI | GitHub Actions `ci` (ubuntu, Python 3.11) passed on `e35e4b9` and on the tip of every open CIRKITT PR branch |
| Contribution guidance read | `CLAUDE.md`, `CONTRIBUTING.md`, `.github/*`. No `AGENTS.md` exists |

Method: the tracked files were split into 10 reader groups by area, plus one reader for the open
CIRKITT PRs. Each reader read every assigned file completely and returned one record per file
(purpose, area, maturity, interfaces, tests, CIRKITT relevance) and line-cited findings. Coverage
was checked in code against `git ls-files`; no file was missing. 156 material findings (CIRKITT
relevant, high severity, safety, JMRI, turnout-control or MQTT) were then reopened at the cited
lines by a separate verification pass that tried to refute each one: 127 confirmed, 27 partly
correct (corrected text is recorded), 2 refuted. The other 51 findings are low or info items from a
single pass and are marked "not-checked" in the appendix.

Limitations:

1. Owner decisions in the shared memory folder on the Pi (`~/.claude/projects/-home-flowtrain-KITT/memory/`,
   `CLAUDE.md:98-100`) are not reachable from this workstation. Decisions recorded only there are
   not reflected here.
2. The full test suite cannot run on this Windows workstation: 41 test modules import POSIX-only
   modules (`fcntl`, `grp`, `pwd`, `termios`). CI on Linux is the reference result.
3. Nothing was run on the Pi or on layout hardware.

## 2. What CIRKITT is in this repository

CIRKITT is **Cirkitt Designer**, a developer tab in KITT LINK for mapping, checking and building
KITT's wiring (owner request 2026-12-11, `docs/cirkitt-designer.md:56-70`). It is not a train
routing, dispatch, sensor firmware or turnout actuation component. The design has five panels:
Design, Simulate, Build, Test and LIVE (`docs/cirkitt-designer.md:16-24`).

State on main at `e35e4b9`:

| Part | State |
|---|---|
| Data model | `hardware/wiring/kitt-system.toml` (system level, parsed by `link_system.py`), included wiring files with `[[place]]`/`[[wires]]` (`test-track.toml`), parts library `hardware/parts/*.toml`, pin and stage table `hardware/wiring/inventory.toml` |
| Code | 13 `cirkitt_*.py` modules in `services/pi_services/` (wire tables, model, checks, ERC, wire checks, inventory cross-check, scene, build outputs, draft editor and its GUI, TOML writer, MNA solver, tab GUI) |
| Design panel | operational (drawing, wire schedule, draft editor, Devices and pins) |
| Simulate panel | operational for rule checks (gauge, load, ERC, wire checks, inventory cross-checks); `cirkitt_mna.py` is built and tested but not wired into the GUI |
| Build panel | operational (wire list, cut list, labels, BOM, netlist text) |
| Test and LIVE panels | placeholders on main; implemented in open PRs 93 and 94 |
| Tests | 9 `test_cirkitt_*.py` files plus `CirkittStaticSafetyTests` (no serial, no command path, no device open) |
| Gate | tab shown only with `link_monitor --cirkitt-preview` (`link_admin.py:41-44,55-70`) |

Eleven open PRs continue this work. They form two stacks and two single PRs (detail in section 5).

## 3. Reconciliation with the project-owner architecture (2026-12-17 handoff)

### 3.1 JMRI

No runtime JMRI dependency exists in any CIRKITT module or open CIRKITT PR.
`docs/cirkitt-designer.md` keeps DecoderPro as a programming tool only. Repo `CLAUDE.md:65-66,90-91`
already says JMRI stays only for DecoderPro programming and is being removed. The serial-port table
at `CLAUDE.md:35` still lists JMRI and the WebThrottle as possible CSB1 port owners; that is KITT-wide
text outside CIRKITT and is recorded for the owner, not changed. Branch `chore/remove-jmri-webthrottle`
exists and is merged.

**Conflict to note for the owner:** the handoff says JMRI is eliminated; repo `CLAUDE.md` keeps
DecoderPro on the Pi for decoder programming. CIRKITT does not depend on either, so this does not
block CIRKITT work.

### 3.2 Turnout control

The handoff says turnout servos are planned on Arduinos and not finalized. The repository holds
several incompatible statements. CIRKITT-owned or CIRKITT-read data:

1. `hardware/wiring/kitt-system.toml:506-513`: the only turnout link is `csb1 -> turnouts`, marked
   `placeholder` with label `DCC accessory / servo / pin: ?`. Cirkitt drawings and
   `hardware/wiring/kitt-logic.svg:14,189` show it as a dashed placeholder.
2. `hardware/wiring/inventory.toml:578-583`: turnout board `?`, turnout type not chosen.
3. `services/pi_services/kitt_inventory.py:273-274,571`: the pin role vocabulary treats `servo` as a
   Maestro or CSB1 role; a Mega-driven servo would have to be recorded as `pwm` or `digital-out`.
4. `docs/pi-temp-bar.md:88` names Mega I2C 0x42 as "the turnout servo board"; `docs/inventory.md:73-74`
   says Mini Maestro channels; `docs/epicac.md:19` leaves Maestro over Pi USB or Mega TX1 open.
5. Open PR 98 (`kitt-system.toml:210,585` on its branch) records a chain "CSB1 DCC accessory -> hut
   Mega (NmraDcc) -> PCA9685 servo" as an owner decision of 2026-12-12. That decision is not on main and
   could not be checked against the shared memory.

KITT-wide code outside CIRKITT that assumes CSB1 turnout control (recorded, not changed):
`throttle_modes.py:11,193-194`, `throttle_gui.py:764`, `link_layout.py:12-14,446-452`,
`link_xref.py:450-451,456-465`, `link_sensors.py:263-268`, `link_routes.py:195-199`,
`link_locos.py:776-779`, `docs/throttle-design.md:145-146`, `docs/link-monitor.md:996-1005,1028-1029`,
`docs/DEPLOYMENT_READINESS.md:45,214`, `README.md:90-111`. `docs/lap-test.md:13,291-294` is an as-built
record of the flashed sketch, not a design claim.

CIRKITT position: keep turnout control behind one abstract "turnout driver" in the wiring model
until the owner decides; do not record any of the options as decided. See CIRKITT_SCOPE.md section 6.

### 3.3 Sensors on Arduinos

Consistent with the handoff on main: BD20 and RFID go to the Arduino Mega, read by `mega_feed` over
`/dev/ttyACM0` (`firmware/arduino/kitt_mega/kitt_mega.ino`, `services/pi_services/mega_feed.py`).
Exceptions: spot sensors `SENSOR_LOOP/STAGING/DELIVERY_EXIT` are inventory items on CSB1 VPIN 40-42
(`hardware/wiring/inventory.toml:445-470`), and `docs/link-monitor.md:1020-1024` tells the reader to
wire BD20s to CSB1 sensor inputs. `occupancy.py:241-242` accepts only `mega:<channel>` or
`csb1:<number>` sensor ids, so a second Arduino cannot be named; `cirkitt_inventory.py:29` depends on
that format.

### 3.4 MQTT

MQTT is not implemented on any live path. Pi to Arduino is USB serial. Documents that present MQTT
as built: `README.md:58-68`, `firmware/README.md:5-6,12,17,21,33`, `hardware/wiring/README.md:20`,
`hardware/schematics/README.md:20`, `docs/TEST_PLAN.md:10-16`. `services/pi_services/sensor_gateway.py:7-9`
only logs topic strings. `deploy/systemd/system/kitt-mqtt.service` and `deploy/mosquitto/kitt.conf`
exist as deployment scaffolding. CIRKITT uses no MQTT and does not need it.

### 3.5 Safety posture relevant to CIRKITT

1. Cirkitt modules import no serial, command or device path; enforced by `CirkittStaticSafetyTests`
   (`tests/unit/test_cirkitt_checks.py:277-291` on main).
2. Gap found: `LaunchSafetyTests` (`tests/unit/test_link_debug.py:478-532`) checks process starts and
   signals only in `VIEWER_MODULES`, which excludes every `cirkitt_*.py` module, although
   `link_monitor_gui.py:94` imports `cirkitt_gui`. Closed on branch `feature/cirkitt-audit` by
   `CirkittLaunchSafetyTests` (see the status document).
3. Atomic writes on main (`cirkitt_edit.py:313`, `cirkitt_build.py:197`) use a fixed `<path>.tmp` and
   would follow a planted symlink. Open PR 95 fixes this; it is unmerged.
4. Tab gate: `--cirkitt-preview` shows the tab in any mode (`link_admin.py:55-70`,
   `link_monitor_gui.py:1362-1364,3527-3528`, asserted by `tests/unit/test_link_admin.py:47-53`).
   `docs/cirkitt-designer.md:790,844` says developer mode only. Developer mode now exists in
   `kitt_admin.py` (Console `dev`, PAM sudo). The writes reachable through the tab go only to
   `services/data/cirkitt/draft` and to export folders outside any git tree.

## 4. Material findings for CIRKITT

Severity as verified. Full list with corrections in the appendix, section C.

### 4.1 CIRKITT-owned files

1. `docs/cirkitt-designer.md:3` says "design only, nothing built"; 13 modules are on main. Stale.
2. `docs/cirkitt-designer.md:289-292` says lamp pins 22/23 and `mega_io` not on main; both are out of date.
3. `docs/cirkitt-designer.md:767` routes permission checks through `kitt_modes.py`, which does not
   exist. Developer mode lives in `kitt_admin.py`.
4. `services/pi_services/cirkitt_gui.py:14-15` says developer mode is not built; it is.
5. `services/pi_services/cirkitt_build.py:34` imports `cirkitt_wire` and does not use it.
6. `services/pi_services/cirkitt_inventory.py:101`: the empty `item_pin` branch is unreachable because
   `kitt_inventory._pin` (line 152) requires a value.
7. `services/pi_services/cirkitt_checks.py:173-186`: `describe()` rebuilds `_numbers(system)` on every
   call; quadratic in link count.
8. `services/pi_services/cirkitt_wirechecks.py:54-63`: a wire with no `current_a` is checked at the full
   current of its system link, which overstates the load on parallel conductors.
9. `services/pi_services/cirkitt_mna.py`: complete and tested, not imported anywhere on main (PR 89 wires it in).
10. Safety-list drift: `VIEWER_MODULES` (`tests/unit/test_link_monitor.py:437-442`) and
    `CirkittStaticSafetyTests.MODULES` must be kept in step by hand. The new test fails if a
    `cirkitt_*.py` file is missing from `MODULES`.

### 4.2 Shared data and interfaces CIRKITT depends on

1. `hardware/wiring/inventory.toml:106-136` puts the PCA9685 signal drivers on Mega D20/D21;
   `kitt-system.toml:489-496` and `kitt/layouts/oval-4x8/block_signals.toml` put them on Pi I2C bus 1.
2. `kitt/pi_temp_bar.toml:3-6` places bar LEDs on Mega pins; `docs/pi-temp-bar.md:80-112` moved the bar
   to a PCA9685 at 0x43 (OE D5) because D2 takes the hut DCC input; `kitt_mega.ino` has no bar code.
3. `kitt-system.toml:141-152` has no device for the Maestro or the temperature bar.
4. `hardware/wiring/inventory.toml:205` note on lamp pins 22/23 is stale (file now says 31/32/33).
5. RFID wire pin 17 vs 19 unresolved (`firmware/arduino/kitt_mega/README.md:31-35`).
6. `supervised_drive.py:126-128,313-315` records a wiring short (B5 with T3/T4 closed, B6 with T3/T4
   thrown). A Cirkitt ERC rule could detect this once the turnout wiring is modelled.
7. Format contracts that a Cirkitt writer must not break: `tests/unit/test_kitt_mega_sketch.py:128-143`
   (devices with `spec`, link labels naming pins 24/17 and lamp pins), `tests/unit/test_link_xref.py:84-93`
   (references land on `id = ` or `label = ` lines), `tests/unit/test_link_system.py:70-79` (committed
   SVGs current under `link_system --check`).
8. `link_system.py:30,200-202` imports `cirkitt_wire`: the System and Wiring tabs depend on a Cirkitt
   module. PR 120 adds more Cirkitt fields to this shared parser.
9. `hardware/schematics/README.md:8-44` claims to be the authoritative electrical design with no files
   in the folder; the CIRKITT model is `hardware/wiring` plus `hardware/parts`.
10. `hardware/bom/parts.csv:1-3` is a commented stub that Build output is meant to replace.

## 5. Open CIRKITT pull requests

All are proposed work by earlier sessions on the owner's account. This contributor has not modified,
rebased or merged any of them.

| Stack | PRs (in order) | Base | Behind main | Notes |
|---|---|---|---|---|
| A | 89 circuit, 90 animate, 91 scope, 92 dcc, 93 live, 94 test | `a9af7b3` | 66 commits | Each contains the previous. No textual conflict with main |
| B | 96 temp-bar, 98 lamp-rfid, 120 regulator-check | `83f27a8` | 73 commits | Temp bar wired direct on D2 to D11, which main's `docs/pi-temp-bar.md` superseded (verified high) |
| single | 95 safe-write | | 88 commits | Security fix for the `.tmp` symlink case; merges cleanly |
| single | 97 KiCad netlist (doc) | | 118 commits | Doc only; cites the `ohms` field from PR 89 |

Stack A and stack B conflict in `cirkitt_model.py` (Place fields and positional constructor) and
`cirkitt_edit.py` `PLACE_FIELDS`. Stack A real-file tests depend on `test-track.toml`, which stack B
rewrites. Suggested order (owner decision): 95, then 89 to 94, then stack B rebased after the
temperature-bar and turnout notes are reconciled, then 97 at any time.

## 6. Verified, proposed, open

- **Verified observations:** sections 1 to 5 above and appendix rows marked confirmed or partly-correct.
- **Proposed changes:** CIRKITT_DEVELOPMENT_STATUS.md backlog. Only the launch-safety test is
  implemented on `feature/cirkitt-audit`.
- **Open questions:** CIRKITT_DEVELOPMENT_STATUS.md section 5.
