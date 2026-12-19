# CIRKITT scope, ownership and interfaces

Status: proposed by the CIRKITT contributor on 2026-12-17 from the audit of `e35e4b9`. Needs the
project owner's confirmation (question Q1 in [CIRKITT_DEVELOPMENT_STATUS.md](CIRKITT_DEVELOPMENT_STATUS.md)).
Until confirmed, work stays inside the "owned" rows below.

## 1. Definition

CIRKITT is Cirkitt Designer: the KITT LINK developer tab that models KITT's wiring, checks it,
produces build outputs, guides passive commissioning and shows live readings on the drawing. The
owner's request and design are in `docs/cirkitt-designer.md`. CIRKITT is a viewer: it sends no
command to any board, opens no serial port and starts no program.

## 2. Responsibilities

1. Wiring data model below the system level: `[[place]]` and `[[wires]]` files included from
   `kitt-system.toml`, and the parts library schema.
2. Checks: wire gauge and load, voltage drop, ERC, inventory cross-checks, regulator and supply checks,
   circuit solving (DC and transient) for advice. Advice only; no check gates train movement.
3. Build outputs: wire list, cut list, labels, BOM, netlist; later a KiCad netlist.
4. Draft editing: edits go to a draft under `services/data/cirkitt/draft` and leave as a patch for a
   person to commit. CIRKITT never writes repository files.
5. Test panel (passive commissioning): steps derived from the inventory, wiring and occupancy config;
   results move a device's stage in a draft, with an audit line.
6. LIVE panel: the drawing coloured by readings KITT LINK already holds in memory (taps, usbmon,
   `mega_feed` lines). Read only.
7. CIRKITT tests and documentation, including the safety tests that hold CIRKITT to the viewer rules.

## 3. Excluded

Train routing, dispatch, right of way, staging, opposing moves, deadlock avoidance; the occupancy
engine; block authorization; turnout actuation and its command path; EX-CSB1 and EX-RAIL sketches;
Arduino firmware; `mega_feed` and any serial port owner; KITT LINK tabs other than Cirkitt; the
throttle; the web app and orders; the refrigerator, beer elevator and track lift; MQTT; deployment
and systemd units; version numbers, tags and desktop icons (Mom decides those, `CLAUDE.md:82-90`).

## 4. Files

| Class | Paths |
|---|---|
| Owned | `services/pi_services/cirkitt_*.py`; `tests/unit/test_cirkitt_*.py`; `docs/cirkitt-designer.md`; `docs/cirkitt/*`; `hardware/parts/*` (schema and part files read by `cirkitt_model.py`); `hardware/wiring/test-track.toml` and later pin-level wiring files |
| Shared, coordinate before editing | `hardware/wiring/kitt-system.toml` and its generated SVGs (read by `link_system`, `link_xref`, `test_kitt_mega_sketch`); `hardware/wiring/inventory.toml` and `services/pi_services/kitt_inventory.py` (device inventory; Cirkitt imports it); `services/pi_services/link_system.py` (shared parser that imports `cirkitt_wire`); `services/pi_services/link_admin.py` and `link_monitor_gui.py` (tab definition and hosting); `kitt/layouts/*/occupancy.toml` (`commissioned` flags written through Test drafts); `docs/link-monitor.md` Cirkitt section; `docs/permission-modes.md` rows X10 to X12; `docs/inventory.md`; `tests/unit/test_link_admin.py`, `test_link_system.py`, `test_link_xref.py`, `test_kitt_mega_sketch.py` |
| Read only for CIRKITT | `services/pi_services/occupancy.py` (sensor id format), `link_sensors.py`, `link_decode.py`, `link_usbmon.py`, `link_tap.py`, `mega_feed.py`, `kitt_admin.py`, `firmware/arduino/kitt_mega/*`, `docs/pi-temp-bar.md`, `docs/epicac.md`, `kitt/pi_temp_bar.toml` |

## 5. Integration contracts

CIRKITT sends nothing, so acknowledgement, retry and command timeout semantics do not apply to any
CIRKITT integration. A displayed reading is never proof that something physically happened; LIVE
shows the age of every reading and greys out stale ones.

| Integration | Mechanism | Source of truth | Schema / version | Units, IDs | Stale and fault behaviour | Test double |
|---|---|---|---|---|---|---|
| System model | file `hardware/wiring/kitt-system.toml` via `link_system.parse_system` | the file in git | `schema_version = 1`; devices, links, optional electrical facts (`supply_v`, `draw_a`, `awg`, `length_m`, `trip_a`, ...) | V, A, m, AWG; device ids, link `from -> to` | parse error: tab shows the error, no partial model | real file plus temp copies in tests |
| Wiring detail | TOML files listed in the system file's include list | the files in git | `[[place]]` (id, part, fields), `[[wires]]` (`place:PIN` ends, net, colour, awg, length_m, current_a, status, link) | pin names from the part file | unknown part or pin: ERC error | `test-track.toml`, temp copies |
| Parts | `hardware/parts/*.toml` via `cirkitt_model.load_parts` | the files in git | pins with KiCad electrical types, bridges, ratings | per part | missing part: ERC error | real files |
| Device inventory | `hardware/wiring/inventory.toml` via `kitt_inventory` | the file in git | items, `item_pin` assignments, stage planned/acquired/installed/tested/confirmed | board pin names | mismatch: cross-check finding | real file, temp copies |
| Occupancy config | `occupancy.toml` via `occupancy.load_config` | the file in git | detector `sensor = "mega:<ch>"` or `"csb1:<n>"`, `commissioned` | channel ids | mismatch: cross-check finding. Limit: no board identity for a second Arduino | real file |
| Developer mode | `kitt_admin.AdminSession.is_developer()` | KITT LINK process | Console `dev`, PAM sudo, 10 min idle, 60 min max | | mode lost: tab hidden, draft kept | fake session |
| Live readings (LIVE) | KITT LINK in-memory `MonitorState` / `link_sensors.SensorBook` fed by CSB1 tap, usbmon and `mega_feed` tap | the boards, as last reported | SensorBook keys `occ:<ch>`, `vpin:<n>`, `rfid:tag`, `current:<track>`, `alert:<track>`, `mega:ready`; lines `OCC`, `TAG`, `READY`, `<p>`, `<H>`, `<l>` (`link_decode`) | as reported by firmware | each reading has an age; stale or missing = unknown, shown grey, never assumed | `--demo` feeds, recorded lines |
| Audit log | `services/data/admin_audit.jsonl` via `AdminSession.audit(strict=True)` | the Pi | three record shapes today (`kitt_admin.py:329-335`); CIRKITT needs one defined shape | ISO UTC time | strict write fails: the action is refused | temp file |
| Outputs | files under `build/cirkitt/` and patches outside any git tree | generated | CSV, SVG, text | | write is atomic (PR 95 makes it symlink-safe) | temp dirs |

## 6. Turnout control: one abstraction, decision deferred

The turnout controller is not decided (handoff 2026-12-17; `inventory.toml:578-583`). CIRKITT will
model a turnout as a part with a servo or motor port, driven by a "turnout driver" place whose part
is chosen later (Arduino with PCA9685, Maestro, or a DCC accessory decoder). Checks that depend on the
driver (supply current, signal pin role, wire runs) read the driver's part file. When the owner
decides, only the driver's part and the wires change; checks and panels stay as they are. CIRKITT
does not record any option as decided, and it adds no turnout command path. The IR foul check
(`CLAUDE.md:19-21`) is outside CIRKITT, but CIRKITT will model each foul sensor and its wiring so the
Test panel can commission it.

## 7. Dependency map

```
hardware/parts/*.toml ─┐
test-track.toml (place, wires) ─┤
kitt-system.toml ── link_system ─┼── cirkitt_model ── cirkitt_checks / cirkitt_erc / cirkitt_wirechecks
inventory.toml ── kitt_inventory ┤                  ├─ cirkitt_inventory ── occupancy.load_config (occupancy.toml)
                                 │                  ├─ cirkitt_scene ── cirkitt_gui ── link_monitor_gui (tab, --cirkitt-preview)
                                 │                  ├─ cirkitt_build ── build/cirkitt/*
                                 │                  ├─ cirkitt_edit / cirkitt_toml / cirkitt_editor_gui ── services/data/cirkitt/draft
                                 │                  └─ cirkitt_mna (not yet wired in on main)
link_admin (tab list, gate) ── cirkitt_gui ── link_admin.ui_font
cirkitt_wire (AWG table) ── imported back by link_system
```

## 8. Acceptance criteria (CIRKITT-wide)

1. Every CIRKITT module passes `CirkittStaticSafetyTests` and `CirkittLaunchSafetyTests`.
2. No CIRKITT code writes a repository file or opens a device; drafts and exports only.
3. The CI command passes on Linux, Python 3.11.
4. Changes to shared files keep `test_link_system`, `test_link_xref`, `test_kitt_mega_sketch` and
   `test_link_admin` passing without editing their expectations, unless the owner of that file agrees.
5. Each result is labelled: verified on real hardware, simulated, implemented but untested, or blocked.
