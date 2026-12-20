# Phase 2 review: Cirkitt

Reviewed at main `6c363dc` on 2026-12-20, Ron's Phase 2 batch 2c workflow, every finding checked by an adversarial checker; read-only.

## Scope

Three review units, 25 files.

- Model and editor: `services/pi_services/cirkitt_model.py`, `cirkitt_toml.py`, `cirkitt_wire.py`, `cirkitt_inventory.py`, `cirkitt_scene.py`, `cirkitt_edit.py`, `tests/unit/test_cirkitt_inventory.py`, `test_cirkitt_scene.py`, `test_cirkitt_edit.py`.
- Checks and build: `services/pi_services/cirkitt_checks.py`, `cirkitt_erc.py`, `cirkitt_mna.py`, `cirkitt_wirechecks.py`, `cirkitt_build.py`, `tests/unit/test_cirkitt_checks.py`, `test_cirkitt_erc.py`, `test_cirkitt_mna.py`, `test_cirkitt_wirechecks.py`, `test_cirkitt_build.py`.
- GUI and documents: `services/pi_services/cirkitt_gui.py`, `cirkitt_editor_gui.py`, `docs/cirkitt-designer.md`, `docs/cirkitt/CIRKITT_SCOPE.md`, `docs/cirkitt/CIRKITT_DEVELOPMENT_STATUS.md`, `tests/unit/test_cirkitt_gui_start.py`.

Skipped: `docs/cirkitt/CIRKITT_REPOSITORY_AUDIT.md` and the audit appendix, which are the Cirkitt contributor's input and were used only to avoid repeating earlier findings (F-numbers below). Read only for connections: `link_system.py`, `kitt_inventory.py`, `link_layout.py`, `occupancy.py`, `link_admin.py`, `link_monitor_gui.py`, `hardware/wiring/*.toml`, `hardware/parts/*.toml`; those are reviewed under KITT LINK and hardware TOML. The test files of the checks unit are described under the module they test.

Cirkitt is advice and drawing only. No file in this area opens a serial port, publishes MQTT, starts a process or drives a device. Every safety finding below is about advice that can read OK when it should not.

## Per file

### services/pi_services/cirkitt_model.py (377 lines)

Purpose: parses the parts library (`hardware/parts/*.toml`) and the wiring files that `kitt-system.toml` includes (`[[place]]`, `[[wires]]`), validates names, and builds nets from wires plus part bridges. Connects: imports `cirkitt_wire` and `link_system`; imported by every other Cirkitt module and its tests. Reads the system file (`:319-323`), its includes (only `test-track.toml`; same-folder check at `:311-315`) and the parts (`:221-228`). Writes nothing. Safety: none directly; its nets feed the ERC and the build netlist a person may wire from. Wire ends are checked only for existence (`:286-290`), so a wire to a Pi header pin passes (finding 4). Bugs: `build_nets` does not follow chained bridges (`:349-355`, finding 6). Dead code: `Pin.i_max_a`, `v_min`, `v_max` (`:192-193`) have no reader (hardware-toml.md finding 21); `Wiring.pin` relies on `assert` (`:127`). Drift: docstring `:20` (finding 6). Tests: none in this unit target it directly; `test_cirkitt_erc.py` covers parts loading and a single bridge only.

### services/pi_services/cirkitt_toml.py (125 lines)

Purpose: minimal ordered TOML writer for the wiring files, keeping the top comment block and the comments above each array's first entry. Connects: imported only by `cirkitt_edit` (`:208-210`, `:346`). Pure string building. Safety, bugs, dead code, drift: none. Tests: `test_cirkitt_edit.py:22-35` (byte-identical round trip of `test-track.toml`, escapes, NaN and top-level table refused). Not tested: control-character escapes (`:40-41`), datetime and None refusal, empty arrays.

### services/pi_services/cirkitt_wire.py (63 lines)

Purpose: copper wire facts: AWG diameter, ohms per metre, 60/75 degC ampacity, bundle derating (source marked unconfirmed at `:12-13`), length text. Connects: imported by `cirkitt_model`, `cirkitt_checks`, `cirkitt_wirechecks`, `cirkitt_editor_gui`, `link_system`, and unused by `cirkitt_build` (finding 31). No IO. Safety: advisory data only. Ampacity values were not checked against the cited source (no network). Tests: `test_cirkitt_checks.py` and `test_cirkitt_mna.py`.

### services/pi_services/cirkitt_inventory.py (184 lines)

Purpose: joins the wiring with the device inventory: item place and pins exist, the assigned board pin is reachable (wires, bridges, series resistor), and `occupancy.toml`'s commissioned flag agrees with the inventory stage; also stage badge colours. Connects: imports `cirkitt_erc`, `cirkitt_model`, `kitt_inventory`, `link_layout` (only for `DEFAULT_LAYOUT` at `:31`; that import reaches `dccex_serial` and `fcntl`, so the module does not import on Windows), `occupancy`. Called by `cirkitt_gui.py:67`, `:100`, `:103`, `:216`, `:459`, `:549` and the ERC CLI (`cirkitt_erc.py:180-185`). Reads `inventory.toml` and the oval's `occupancy.toml`; writes nothing. Safety: `check_detectors` (`:148-176`) compares commissioned (trusted to say CLEAR, D-001) with the stage; advice only, it changes nothing in occupancy. The missing-item case is milder than the below-confirmed case (finding 12). Bugs: chained bridges in `_graph` (`:66-74`, finding 7). Dead code: `use.item_pin and` at `:101` (finding 28). Drift: reads retired items (`:55`, `:91`, `:142`, finding 16). Tests: `test_cirkitt_inventory.py`.

### services/pi_services/cirkitt_scene.py (248 lines)

Purpose: pure geometry for the Design drawing: boxes, wiring-only items beside their first system device, pin sides, orthogonal traces, hit testing, place and wire detail text, wire schedule. Connects: imports `cirkitt_model`, `link_system`; used by `cirkitt_gui` and tests. No IO. Safety: none. Bugs: two wiring-only items on one device overlap (`:122-132`, finding 13). Dead code: `use.item_pin or '?'` at `:209` (finding 28). Drift: `place_details` shows a retired item's stage with no note (finding 16). Tests: `test_cirkitt_scene.py:16-73`; gaps under finding 35. `wire_details` with an unknown id raises StopIteration (`next()` with no default at `:228`); no caller passes one.

### services/pi_services/cirkitt_edit.py (401 lines)

Purpose: draft editor for the wiring files: place, update, remove parts and wires on an in-memory copy, re-validated by `parse_wiring` after each change; undo and redo; save under `services/data/cirkitt/draft/`; resume with a changed-repository warning; export a unified diff outside every git working tree; atomic writes; discard. Connects: imported by `cirkitt_gui.py:27`, `cirkitt_editor_gui.py:21`, `cirkitt_build.py:33` (`write_atomic`). Reads the included wiring files, the draft files and `draft.json`, and `.git`/`commondir` without a git subprocess. Writes only the gitignored draft folder (`.gitignore:68`) and the patch file. Safety: no hardware path. Guards: repository files are never written; `check_patch_path` (`:277-296`) refuses any git working tree; `write_atomic` (`:321-333`) uses mkstemp and `os.replace` (PR 95, D-293). No D-267 check (finding 4). Bugs: the changed-repository warning is lost after one save (finding 9); UTF-8 write against default-encoding read (finding 14). Dead code: `Draft.dirty` (finding 29). Tests: `test_cirkitt_edit.py`, 18 tests pass on Windows; gaps under finding 34.

### tests/unit/test_cirkitt_inventory.py (140 lines)

Covers OK, series resistor, wired elsewhere, not wired by stage, missing place, pin and board pin, unplaced board, the four detector cases, unreadable layout, stage badges, real files. `:136` asserts the retired CSB1 is `confirmed` (finding 33). Does not import on Windows (`fcntl` through `link_layout`).

### tests/unit/test_cirkitt_scene.py (132 lines)

Covers scene geometry and the non-GTK parts of `cirkitt_gui` (PNG render, fit, Simulate ordering, build-export gate). The PNG test skips without pycairo. Gaps under findings 35 and 38.

### tests/unit/test_cirkitt_edit.py (254 lines)

Covers the TOML writer, draft edits with undo and redo, 13 refused changes with no state change, one save and resume cycle, discard, minimal patch, export refusals, wrong-shaped `draft.json`, non-finite numbers, planted `.tmp` symlink, failed write cleanup, and the editor text parsers. Never writes the repository (`:98`, `:131-134`). Gaps under finding 34.

### services/pi_services/cirkitt_checks.py (490 lines)

Purpose: link-level advisory checks over `kitt-system.toml`: wire current against the AWG table, voltage drop (DC percent; DCC volts at trip current), predicted far-end short current against the booster trip (2x margin), fuses, resistor and LED current, supply load, supply rating against trip; OK, WARN, FAIL, CANNOT CHECK, NOT CHECKED; CLI exit 1 on any FAIL. Connects: imports `cirkitt_wire`, `link_system`; used by `cirkitt_gui.py:26`, `:58` and `cirkitt_wirechecks.py:31`. Reads only the system file. Safety: advice only (`:19`). `check_short` (`:260-286`), `check_trip_vs_supply` (`:384-405`) and `check_fuse` (`:289-309`) are the protection checks. `check_short` and the DCC drop check judge each link alone (finding 1); nothing compares a DCC trip with the wire's ampacity (finding 2). AC links are NOT CHECKED (`:411-413`). Drift: two unstated assumptions (finding 26); docs say loop from the booster to the farthest point (finding 1). Tests: `test_cirkitt_checks.py` (336 lines) covers wire tables, bench verdicts for most checks, missing facts, real file with no FAIL, CLI exits, and the static and launch safety rules over all Cirkitt modules (`:278-330`). Gaps under finding 36. Does not import on Windows.

### services/pi_services/cirkitt_erc.py (191 lines)

Purpose: electrical rules check over the nets: one name per net, fighting drivers, floating inputs, power_in with no supply, open collector without pull-up, no-connect pins, self-joined wires, and link detail. CLI also runs the inventory cross-checks. Connects: imports `cirkitt_model`, `link_system`; `main()` lazily imports `cirkitt_inventory` (`:180`). Used by `cirkitt_gui.py:29`, `:62`, `cirkitt_wirechecks.py:32`, `cirkitt_inventory.py:25`. Writes stdout only. Safety: the pull-up rule (`:85-94`) is what flags a BD20 occupancy output with nothing pulling it up; it accepts any resistor (finding 5). No D-267 rule (finding 4). Bugs: link detail is keyed only by (src, dst) (`:125-128`, `:137`, finding 8). Drift: docstring `:9` (finding 5); `docs/cirkitt-designer.md:540-541` logic-level checks do not exist (finding 18). Tests: `test_cirkitt_erc.py` (210 lines); `:155-157` asserts OK for a resistor with a free end (finding 37). `test_command_line` errors off Linux.

### services/pi_services/cirkitt_mna.py (416 lines)

Purpose: standalone modified nodal analysis solver (R, V, I, switch, C, L, diode and LED by Newton-Raphson; DC operating point and fixed-step transient; dense LU). Connects: standard library only; no production module imports it (finding 30); its consumers are on unmerged branches. Safety: none. Bugs: `start` not validated (finding 15). Tests: `test_cirkitt_mna.py` (172 lines) covers circuits, transients, refusals and LU. Not tested: `start` validation, backward Euler inductor, non-convergence.

### services/pi_services/cirkitt_wirechecks.py (168 lines)

Purpose: per-conductor checks: current against gauge, one-conductor drop with half the link allowances, terminal gauge range, INFO for a non-red/black DCC wire; `worst_by_wire` colours the drawing. Connects: imports `cirkitt_checks`, `cirkitt_erc`, `cirkitt_model`, `cirkitt_wire`, `link_system`; called by `cirkitt_gui.py:64`, `:108`, `:137`. No IO. Safety: no AC branch (`:66-147`, finding 3); link lookup by bare pair (`:48-51`, finding 8). Drift: "decision 9.5" (`:18-19`, finding 27). Tests: `test_cirkitt_wirechecks.py` (126 lines); no AC wire, no duplicate pair. Does not import on Windows.

### services/pi_services/cirkitt_build.py (225 lines)

Purpose: wire list CSV, cut list CSV with slack, 30-up label SVG, BOM CSV, KITT netlist, and a summary flagging placeholders (DRAFT, `:178`). Connects: imports `cirkitt_edit.write_atomic`, `cirkitt_model`, `link_system`, and unused `cirkitt_wire` (`:35`, finding 31). Called by `cirkitt_gui.py:630-668`. CLI writes five files into `--out` (default `build/cirkitt/`, gitignored at `.gitignore:11`). Safety: none. Its netlist uses `Wiring.nets()` (`:133`, `:176`) and inherits finding 6. Tests: `test_cirkitt_build.py` (101 lines). Not tested: unplaced-devices summary line, CSV quoting, `--slack` edges, label bounds.

### services/pi_services/cirkitt_gui.py (734 lines)

Purpose: KITT LINK's Cirkitt Designer tab (GTK 3): Model, PNG render shown in a `Gtk.Image`, Canvas, Design (wiring view, editor bar, schedule; devices and pins), Simulate (load checks, ERC, wire checks, inventory cross-checks, worst first), Build (tables and Export), Test and LIVE placeholders; `safe_page` (`:408-418`) keeps KITT LINK starting if the tab fails. Connects: imported only by `link_monitor_gui.py:95`; built at `:3558` when `--cirkitt-preview` is set. Writes only Build export files through `write_atomic` (`:653-664`). Safety: no actuation; `build_export_allowed` (`:253-260`) refuses export while a draft is shown, re-checked at `:649-652`. An unreadable inventory drops the detector stage check from Simulate in silence (finding 10). Dead code: returned helpers other than `open` (finding 32). Drift: header and docstring say developer mode does not exist (finding 17). Tests: finding 38.

### services/pi_services/cirkitt_editor_gui.py (421 lines)

Purpose: the Design view's editor bar and dialogs, plus `parse_length` and `parse_current`. Connects: built by `cirkitt_gui.build_page` (`:498-499`); calls `Draft` methods and `ed.discard`. Writes the draft and patch through `cirkitt_edit` only. Safety: edits a draft only; a refused change changes nothing (`_do`, `:137-145`). Bugs: `parse_length` ignores extra words and does not split the inch mark (finding 11). Drift: `:9-10` (finding 17). Tests: parsers in `test_cirkitt_edit.py:229` onward; handlers untested (finding 38).

### docs/cirkitt-designer.md (887 lines)

Purpose: design document: request, research, data model, five panels, architecture, safety boundaries (`:742-777`), phased plan, version rules, owner decisions (9.x). Safety: section 7 keeps every Test step a person's action. Drift: solver process start (finding 19), Test writes repository files (finding 20), Mom decides versions (finding 21), status line and build differences (finding 22), stale lamp-pin gap (finding 23), Pi GPIO checks without D-267 (finding 18). The Test power and lap steps without D-215, D-302, D-323 were raised and refuted (cgd-9).

### docs/cirkitt/CIRKITT_SCOPE.md (96 lines)

Purpose: scope, ownership, file classes, contracts, dependency map; accepted as written (D-229). Safety: no command, no port, no program started (`:11-12`, `:47`); checks gate no train movement (`:19`); Test results go to a draft (`:23-24`). Drift: findings 21 and 25. Tests: acceptance criteria point at the static and launch safety tests (`test_cirkitt_checks.py:278-330`).

### docs/cirkitt/CIRKITT_DEVELOPMENT_STATUS.md (103 lines)

Purpose: the contributor's resume file dated 2026-12-17. Drift: stale throughout (finding 24), including "keep the flag" against D-217 and the `.tmp` fix as unmerged.

### tests/unit/test_cirkitt_gui_start.py (89 lines)

Covers a broken wiring file in the Model, `unavailable_text`, and KITT LINK start (`--demo --no-usbmon`, no port) with and without `--cirkitt-preview` and with the editor over a saved draft. Pins the flag gate (`:2`, `:69`, `:84`, finding 17). Skipped in CI (finding 38).

## Findings for later PRs

Safety (all advice only and latent at this SHA; none can move a train or power track)

1. safety, `services/pi_services/cirkitt_checks.py:260-286`, `:233-245`. `check_short` divides by `_loop_ohm(link)` (`:278`, `:218-219`), and the DCC drop-at-trip check does the same, so each DCC link is judged on its own wire. A DCC link fed from another DCC link (csb1 -> track_main -> bd20 and detectors, `kitt-system.toml:406-437`) gets an optimistic predicted short current and can read OK when the short current from the booster to its far end is under 2x the trip (probe: 11.0 A per link alone, about 5.5 A through both, trip 5 A). `docs/cirkitt-designer.md:537` asks for the loop from the booster to the farthest point.
2. safety (checker, missed), `services/pi_services/cirkitt_checks.py:199-215`, `:289-309`; `cirkitt_wirechecks.py:84-100`. No check compares a DCC link's `trip_a` with the wire's ampacity. On a DCC link the booster trip is the only overcurrent protection, but `check_fuse` runs only when `fuse_a` is set and `check_wire_current` uses the running current. Probe: a 28 AWG, 0.2 m feeder behind a 5 A trip reads OK on every check, while an overload between 0.83 A and 5 A would heat it without tripping. `docs/cirkitt-designer.md:536` asks that each protective device be below what the smallest wire it protects is rated for.
3. safety, `services/pi_services/cirkitt_wirechecks.py:66-147`. Per-wire checks have no AC case. A wire on an AC (mains) link with `current_a` gets "wire current OK" from the low-voltage AWG table, while the link checks skip mains on purpose (`cirkitt_checks.py:411-413`). Once `volts` is recorded on the AC link the drop also reads OK and `worst_by_wire` colours the mains wire OK in the drawing. The system file has three AC links (`kitt-system.toml:330-355`); Q-012 is open on home-built mains wiring.
4. safety (low severity, missing guard; cirkitt-model-6 and cirkitt-checks-5), `services/pi_services/cirkitt_model.py:286-290`; `cirkitt_erc.py:56-95`; `cirkitt_edit.py:105-116`, `:212-240`; `hardware/parts/raspberry-pi-5.toml:209`, `:228`. Nothing in the Cirkitt wiring level or the ERC rejects or warns about a wire to a Raspberry Pi header pin, so the draft editor can export a D-267-forbidden wire as a patch and the ERC passes it. No Pi is placed in any wiring file at this SHA, and a patch still goes through PR review. Complements hardware-toml.md findings 4 and 27 (inventory loader and part file); the design side is finding 18.

Bugs

5. bug, `services/pi_services/cirkitt_erc.py:85-94`. The open-collector rule counts any resistor pin on the net as a pull-up and never checks where the other end goes. A resistor with a free end gets OK, so a BD20 LOGIC input with no real pull-up (floating) passes the ERC; a resistor returned to GND also passes (with the BD20 active low that reads a steady occupied, the safe side). `test_cirkitt_erc.py:155-157` locks this in.
6. bug, `services/pi_services/cirkitt_model.py:349-355`. `build_nets` snapshots the wired pins (`used = list(parent)`) and joins only bridges that touch one of them, so pins that are one conductor through two or more chained bridges end up in separate nets. The Mega grounds (`arduino-mega-2560.toml:32-39`) and the PCA9685 GND and V+ chains (`adafruit-pca9685-815.toml:27-50`) are chained; hub-style bridges are not affected. Every caller of `Wiring.nets()` (ERC `:65`, `:164`; build netlist `:133`, `:176`) sees one ground as two. Latent: no real wire touches a chained pin yet.
7. bug, `services/pi_services/cirkitt_inventory.py:66-74`. The inventory reachability graph has the same gap: an item pin joined to its board pin through a multi-pin bridged part is reported as not wired (WARN at `:124-127` or INFO at `:128-130`) instead of OK. Latent.
8. bug, `services/pi_services/cirkitt_wirechecks.py:48-51`; `cirkitt_model.py:238-242`, `:297-299`; `cirkitt_erc.py:125-128`, `:137`. A wire's link reference is only (src, dst), and `kitt-system.toml` has a power and a logic link between the same devices (pi -> mega `:384-393` and `:480-487`; mega -> rfid `:439-448` and `:515-522`). A logic wire is then checked against the power link's current, voltage and bundle, and `check_links` counts both links as detailed. Latent: no wiring file tags those pairs yet.
9. bug, `services/pi_services/cirkitt_edit.py:230-231`, `:369-376`. After resume, `save()` records the current repository text as the base (`:231`), so the "repository file changed since this draft was started" warning is lost on the next resume, and a later export silently reverts the other change (reproduced in a temp copy). Contradicts docstring `:9-11`.
10. bug, `services/pi_services/cirkitt_gui.py:67-68`, `:100-102`, `:543-545`, `:686-692`; `cirkitt_inventory.py:181-182`. When `inventory.toml` cannot be read, Simulate drops every inventory cross-check, including the ERROR for a detector commissioned in `occupancy.toml` (trusted to say CLEAR) but not confirmed (`cirkitt_inventory.py:163-168`). No CANNOT CHECK row and no status line; the only notice is in the Devices sub-view. `check_detectors` itself returns CANNOT for an unreadable `occupancy.toml` (`:153-154`), and `docs/cirkitt-designer.md:64-66` asks for "cannot check". Advice only.
11. bug, `services/pi_services/cirkitt_editor_gui.py:34-56`, `:58-72`. `parse_length` reads only the first two words, so compound lengths are silently shortened: `6' 2"` and `6 ft 2 in` give 1.8288 m, `1.8 m 20 cm` gives 1.8 m, which makes the drop checks optimistic. The inch mark is not split like the foot mark (`:36`), so `30"` is refused although `"` is a listed unit (`:47`). Extra words should be refused; `parse_current` ignores them the same way.
12. bug (consistency gap, not a safety defect), `services/pi_services/cirkitt_inventory.py:159-168`. A detector that `occupancy.toml` marks commissioned but that has no inventory item is only WARN, while a commissioned detector whose item is below confirmed is ERROR; under the module's own rule (`:12-13`) the missing-item case should be at least as severe. Advisory only; the only real detector, mega:B1, is uncommissioned and has an item.
13. bug, `services/pi_services/cirkitt_scene.py:122-132`. Two wiring-only items wired to the same system device get the same box (`:132`, no stacking), so one hides the other and `hit()` returns the first for a click on either (bench: blk and r1 both at 270, 316).
14. bug (latent, low severity), `services/pi_services/cirkitt_edit.py:325`, `:342`, `:362`, `:379`. Draft files are written as UTF-8 but read back with the platform default encoding, so non-ASCII text becomes mojibake on a host whose default is not UTF-8 (Windows cp1252). Not visible on the Pi's UTF-8 locale; the wiring files are ASCII only today.
15. bug, `services/pi_services/cirkitt_mna.py:303-332`. `transient()` validates `method` but not `start`; any value other than `"dc"` runs a zero start and leaves the t=0 point out of the trace. No effect on main (finding 30).

Doc drift

16. drift, `services/pi_services/cirkitt_inventory.py:55`, `:91`, `:142`. Cirkitt reads retired inventory items as in service: retired csb1 (`inventory.toml:65-75`, burned in the 2026-12-15 fault) gets the green "confirmed" badge (`cirkitt_gui.py:103`) and "Stage: confirmed" in `place_details` (`cirkitt_scene.py:203-205`). `check_items` and `_detector_item` also skip `inv.active()` (`kitt_inventory.py:166-172`), which matters only if a retired item keeps pins or its place leaves the wiring (neither at this SHA). Already a follow-up in `batch-review-2026-12-19.md:144`. View only.
17. drift, `services/pi_services/cirkitt_gui.py:13-15`, `:46-49`; `cirkitt_editor_gui.py:9-10`; `tests/unit/test_cirkitt_gui_start.py:2`, `:69`, `:84`. The on-screen header and both docstrings say developer mode does not exist and the flag is a placeholder for `kitt_modes.py`; developer mode exists (`kitt_admin.py:155`), `kitt_modes.py` does not, and D-217 requires developer mode. The gate code is kitt-link.md finding 36; this text and test must change in the same PR.
18. drift, `docs/cirkitt-designer.md:540-541`. The board-pin and logic-level checks treat a wire to a Pi GPIO pin as allowed subject to a 3.3 V check; D-267 forbids any wire to the Pi header. Code side is finding 4.
19. drift, `docs/cirkitt-designer.md:704-705`, `:176`. The Level 2 solver runs in a multiprocessing worker, which conflicts with the accepted scope (`CIRKITT_SCOPE.md:11-12`, D-229) and the launch safety tests (`test_cirkitt_checks.py:296-300`; `PROCESS_MODULES` at `test_link_debug.py:493`), so step 6 cannot be built as written. The design should run the solver in the GUI process (a thread or idle-time chunks). The ngspice line (`:176`) is already conditional on the owner (9.8) and needs only a note that it would be a new process start needing the owner's say-so.
20. drift, `docs/cirkitt-designer.md:612-616`, `:750`, `:773` against `:835-836`. Test writes stage into `inventory.toml` and `commissioned` into `occupancy.toml` directly, against the same document and the accepted scope (`CIRKITT_SCOPE.md:24`, `:42`, `:92`: results go to a draft, no Cirkitt code writes a repository file).
21. drift, `docs/cirkitt-designer.md:808-811`; `docs/cirkitt/CIRKITT_SCOPE.md:35`; `CIRKITT_DEVELOPMENT_STATUS.md:64`, `:70`. Versions, tags and icons are given to Mom, or rely on Mom; `CLAUDE.md:82-83` says her rules no longer apply and `CLAUDE.md:122` says Ron decides every version number (C-001, D-006).
22. drift, `docs/cirkitt-designer.md:3`, `:60`, `:508-513`, `:582`, `:711-712`, `:790`. The status line says nothing is built; the schedule is not editable or sortable and has no current or stage column (`cirkitt_gui.py:480-485`); wires are added by dialog, not dragging (`cirkitt_editor_gui.py:272-287`); the drawing is a PNG in a `Gtk.Image` (`cirkitt_gui.py:146-147`); pycairo may be missing (`:248`); no PDF wire list (`cirkitt_build.py:46`); the tab is behind the flag, not developer mode (`link_admin.py:67-68`). Backlog task 2 covers only line 3.
23. drift, `docs/cirkitt-designer.md:289-292`, `:543`. The "gap Cirkitt would have caught" (lamp on pins 22/23 against 31 to 33, `mega_io` not on main) is no longer true: `kitt-system.toml:529` has 33/32/31 and `firmware/arduino/mega_io` is on main. In backlog task 2, still stale.
24. drift, `docs/cirkitt/CIRKITT_DEVELOPMENT_STATUS.md:3`, `:9-13`, `:45`, `:63-71`, `:75`. The resume file a new Cirkitt session reads first lists Q1 to Q9 as open (all answered, `questions.md:104-112`), assumes "keep the flag" against D-217, says the `.tmp` fix is only in unmerged PR 95 (merged as this SHA, D-293), and lists a branch with no PR.
25. drift, `docs/cirkitt/CIRKITT_SCOPE.md:3-5`, `:58`, `:63-71`. The accepted scope still says it awaits confirmation (D-229); says the turnout controller is undecided, citing `inventory.toml:578-583`, now the hut6 item, while D-330 (reading to confirm) chose NODE-TC; cites `CLAUDE.md:19-21` for the IR foul check, now `CLAUDE.md:30-35`; its developer-mode contract does not match the flag gate.
26. drift, `services/pi_services/cirkitt_checks.py:13-16`, `:124-126`, `:136-149`. The docstring says the LED Vf range is the only assumption, but a kind=power pass-through device with no `draw_a` is counted as 0 A (the real e-stop, `kitt-system.toml:73-85`), and `supply_volts` takes the upstream `supply_v` as the DCC "peak track voltage" (`:274`). Neither is named in the report.
27. drift, `services/pi_services/cirkitt_wirechecks.py:18-19`, `:103-109`. The colour note is INFO only and covers only DCC wires, and the docstring calls this "decision 9.5"; 9.5 is an undecided recommendation (`docs/cirkitt-designer.md:505-506`, `:859-861`) that says warn, for track and accessory colours. See the owner question.

Dead code

28. dead-code, `services/pi_services/cirkitt_inventory.py:101`; `cirkitt_scene.py:209`. The empty `item_pin` branches cannot run: `kitt_inventory.py:225` requires `item_pin`. Already F174 in the contributor's audit.
29. dead-code, `services/pi_services/cirkitt_edit.py:77-79`. `Draft.dirty` has no production reader; only `test_cirkitt_edit.py:55`, `:63`, `:69`.
30. dead-code, `services/pi_services/cirkitt_mna.py:1-416`. No production module imports the solver on main; its consumers are on unmerged branches (`phase1-2026-12-19.md:15`, `:53`).
31. dead-code, `services/pi_services/cirkitt_build.py:35`. `cirkitt_wire` is imported and never used (F173).
32. dead-code, `services/pi_services/cirkitt_gui.py:427-428`, `:729-730`. `build_page` returns `reload`, `pick`, `panels`, `model` and `editor`, which nothing reads; only `open` is used (`link_monitor_gui.py:3558-3561`). Removal is subject to D-209.

Test gaps

33. test-gap, `tests/unit/test_cirkitt_inventory.py:110-112`, `:132-136`. `:136` asserts retired csb1 is `confirmed` (finding 16), `:110-112` pins WARN for a commissioned detector with no item (finding 12), and no test uses chained bridges (findings 6 and 7).
34. test-gap, `tests/unit/test_cirkitt_edit.py:86-88`, `:94-109`. One save only, so finding 9 is not exercised. No successful `update_place`, `remove_place` or `remove_wire`; untested: redo cleared by a new change (`cirkitt_edit.py:115`), resume with an unreadable saved `.toml` (`:380-381`) or a draft that no longer reads (`:384-385`), non-ASCII round trip (finding 14).
35. test-gap, `tests/unit/test_cirkitt_scene.py:29-32`. Only one wiring-only item is placed; two on one anchor (finding 13), the spare column (`cirkitt_scene.py:133-135`) and pin side choice (`:137-152`) are untested.
36. test-gap, `tests/unit/test_cirkitt_checks.py:120-256`. Never asserted: `check_supply` WARN/FAIL (`cirkitt_checks.py:379-381`), `check_trip_vs_supply` OK/CANNOT (`:391-398`, `:404-405`), the DCC drop WARN band (`:242`), `check_led` `led_if_a` FAIL (`:337-339`) and `resistor_w` WARN (`:341-343`), the content of the CANNOT grouping (`:441-456`). The chained-feeder test (`:224-231`) asserts only wire current, not the short or drop behind finding 1.
37. test-gap, `tests/unit/test_cirkitt_erc.py:152-157`; `test_cirkitt_wirechecks.py`. The ERC test asserts OK for a free-ended pull-up (finding 5); no test has a duplicate link pair (finding 8), a Pi header wire (finding 4), or a wire on an AC link (finding 3).
38. test-gap, `tests/unit/test_cirkitt_gui_start.py:51-62`, `:72-85`. CI installs neither PyGObject nor pycairo (`.github/workflows/ci.yml:15-20`), so every GTK and render test for this area is skipped there. The start tests check only exit code and no traceback, so `:84` passes whether or not the draft was resumed. Untested: the tab's error text, editor handlers, Canvas, the export re-check (`cirkitt_gui.py:649-652`), `simulate_rows` with an inventory or an unreadable one (finding 10).

## Unsure

None. Every finding received a verdict.

## Refuted

- cirkitt-model-9: `v_min` is used in every part file only as a positive minimum supply voltage, so requiring a value above 0 fits; max485 keeps its common-mode range as a note by choice, and the fields have no reader (hardware-toml.md finding 21).
- cirkitt-checks-13: only two of the five checks-unit test files fail to import on Windows, not three; CI and the target are Linux, and the Windows import gap is already in `batch-review-2026-12-19.md:155`.
- cgd-9: the Test panel is not built, the design cannot override `CLAUDE.md` (D-215 and the per-power-on yes bind every powered step), the track-current step runs through the lap process where D-302 and D-323 are enforced, and section 7 keeps every step a person's action. Cross-references can be added when step 9 is designed.
- cgd-12: Build's export folder is designed to be chosen by the person, with `build/cirkitt/` inside the checkout as the default (`CIRKITT_SCOPE.md:61`, `:82`, gitignored); no tracked file can be overwritten, so a working-tree refusal would contradict the design.

Owner question dropped by the checker: whether Cirkitt may start a solver worker process. The owner already accepted "starts no program" (D-229), a thread or idle-time solving is a compliant path, and step 6 is not being built; the design fix is finding 19.

## Questions for the owner

- SAFETY. Cirkitt's gauge, drop, short-margin and colour thresholds are still the recommendations in `docs/cirkitt-designer.md` 9.5: WARN above the 60 degC and FAIL above the 75 degC ampacity; DC drop 3% / 5%; DCC drop 0.5 V / 1 V at trip; predicted short at least 2x the trip current at every point; wire colours a warning. Accept them as written, or set other values? Why: `cirkitt_checks.py:18-19`, `:44` and `cirkitt_wirechecks.py:22` say the owner has not decided them, no entry in `questions.md` asks, and the short margin decides when Cirkitt reports that a short may not trip the CSB1. Ron's advice: accept them as written. They match the AWG table the checks already use and are advice only. The larger gap is how the short and trip checks are worked out (findings 1 and 2), which a PR can fix under any values. If accepted, finding 27 follows: the colour check becomes a WARN for track and accessory wires.
