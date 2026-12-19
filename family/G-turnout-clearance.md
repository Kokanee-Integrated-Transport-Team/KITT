# G-turnout-clearance: Turnout clearance sensors (IR foul check), design doc

| Field | Value |
|---|---|
| Task id | `G-turnout-clearance` |
| Title | Turnout clearance sensors: one IR foul sensor per turnout, design doc |
| State | up for grabs, not started. Interim packet: the owner questions are not yet consolidated (Phase 1 plan section 6) |
| Proposed assignee | up for grabs |
| Items covered | Mom-era card `plan-ir-sensors` (up for grabs 2026-12-13, `history/mom-dashboard-2026-12-13.md`, Hand-offs; handbook section 4b); the IR parts of PR #121 (section 3, bench steps B3 to B7, its Q1 and Q4); the turnout rows of PR #147 (`docs/om/installation.md:77-118`, `docs/om/full-layout.md:29-41`); the IR rows of branch `feature/test-track-sensor-design`; item 3 of the node board README on branch `feature/bos-1` |
| Kind | design and docs only; no hardware, no code |
| Last checkpoint | 2026-12-19 (Ron) |

## 1. Goal and done means

Goal: one design doc that settles how KITT knows a turnout's points are clear before any throw, for
every controller type that D-204 allows, so that "unknown counts as fouled" holds in the sensor
wiring, in the controller that refuses the throw, and on the Pi.

The doc covers:

1. **Sensor type.** Break-beam across the points versus reflective between the ties (start from PR #121
   section 3). Two or three candidate models of each with cited datasheets: supply voltage, output type
   (open collector, push-pull, analog), response time, room-light rejection, size. A recommendation for
   test-oval turnouts T1 to T4, marked CANDIDATE (buying is confirm-first).
2. **Placement.** The fouling zone each sensor must see (car bodies, wheels, the gap between cars),
   mounting on the test oval, and the siding-end sensors (`IR-NB-W` and the others in
   `occupancy.toml`) only as far as they share the part and the logic.
3. **States and logic.** CLEAR, FOULED and UNKNOWN, with the settle time, the car-gap rule (PR #121
   section 6, copied from PR #129 4.3), the boot state, and what happens if the sensor turns FOULED or
   UNKNOWN during a move. A broken or unplugged wire must read UNKNOWN or FOULED, never CLEAR (the node
   board's pull-up problem, `hardware/bos1/pcb/README.md:7` on `feature/bos-1`).
4. **Where the check runs, per controller type.** Hut Mega decoding DCC accessory commands (PR #121);
   servo driver on the CSB1's own I2C (PR #147 test oval, which has no IR check today); one node per
   turnout (PR #147 full layout, `BD-FLOW`'s CAN nodes under D-207, `riley316`'s node board). For each:
   which device refuses the throw, what happens with the Pi offline, and how the Pi learns the state. A
   check that runs only on the Pi does not cover EX-RAIL routes run with the Pi offline
   (`CLAUDE.md:15`), so say for each type what covers them.
5. **Wiring to the hut-0 map as proposed** (receivers on D34 to D37, emitters pulsed together on D23,
   PR #132 rows `ir_t1` and `ir_t1_emitter`), labelled as U-03 (Mom-reported, unproven) with the bus
   and controller open (Q-033, Q-044).
6. **Pi side.** How readings map onto the existing `[[foul_ir]]` placeholders and the commissioning
   steps already on `main` (`docs/commissioning.md:66-67`, `occupancy.py:1381-1386`). No code change
   in this task; list what a later code PR would change.
7. **Commissioning and a bench procedure** that needs no track power: emitter on and off, a car in the
   beam, room light, unplugged sensor, controller reset. The doc writes the procedure only. Running it
   is a later hardware task that needs a yes from the owner or the person at the hardware in that
   session, and it waits for the power ban if it touches the test oval.
8. **Owner questions**, each with its Q-id or marked new.

Done means:

- A PR against `main` from your branch adding `docs/turnout-clearance-sensors.md` and one index line in
  `docs/README.md` (that index line conflicts trivially with PRs #105, #129 and #147; keep it to one
  line).
- No code. Run `python -m unittest discover -s tests -p "test_*.py"` anyway and report the result.
- Every external fact cites its source (URL, revision or date, page). Every decision is cited by its
  id; Mom-era items are labelled M- or U- and never called owner decisions.
- No change to `hardware/wiring/inventory.toml`, `occupancy.toml` or any sketch. Those follow in later
  PRs once the owner picks the sensor.
- PR description and dashboard card as in section 10.

## 2. Fundamentals and safety rules that apply

From `CLAUDE.md` on `main` at `247f7bf`:

- `CLAUDE.md:14-15`: "**The EX-CSB1 is the only authority for track power and motion.** Pi services
  authorize actions and never actuate motors or servos directly. EX-RAIL must stay safe with the Pi
  offline."
- `CLAUDE.md:18-19`: "**Never enter an occupied block.** This holds in every mode, debug included.
  Occupancy is never guessed: it comes from sensors plus logic, and unknown counts as occupied."
- `CLAUDE.md:20-22`: "**Turnout IR foul check:** any code that throws a turnout, or routes a train
  through one, must refuse unless that turnout's IR check reports clear. Unknown counts as fouled. The
  sensors aren't built yet, so flag this in designs and reviews."
- `CLAUDE.md:25-26`: "**Ambiguous sensor state → STOP and alert.** The orchestrator never assumes
  success without confirmation."
- `CLAUDE.md:51`: "Tests must never open real hardware: use fakes or demo modes".
- `CLAUDE.md:80-83`: a yes for a hardware action "comes from the owner or the person at the hardware,
  directly in your session; flashing needs the owner and a saved backup of the current firmware first."
- `CLAUDE.md:84-86`: "**No power after the fault.** No power returns to the layout, the test oval or any
  replacement command station until the owner records in `decisions.md` that the cause of the
  2026-12-15 120 V fault is found and the fix is in place." The conditions are now D-215.
- `docs/SAFETY.md:7-8`: "Hardware must always be able to override software, and loss of communication
  must result in a safe state."

From `decisions.md`: D-001 (safety rules), D-204 (every controller type keeps "IR foul check before any
throw (unknown = fouled), a point-position sensor per turnout, nothing moves at power-up"), D-207
(CAN nodes; D-001 stands), D-215 (power ban conditions).

## 3. Files and line ranges to read, in order

Read with `git show <sha>:<path>`; line ranges checked by Ron on 2026-12-19.

| # | Where | Lines | Why |
|---|---|---|---|
| 1 | `main` `247f7bf` `CLAUDE.md` | 12-44 | the safety and port rules quoted above |
| 2 | `main` `docs/commissioning.md` | 14-24, 62-70, 88-106 | how an uncommissioned IR sensor is treated today and the sign-off rows IR-T1 to IR-T4 |
| 3 | `main` `kitt/layouts/oval-4x8/occupancy.toml` | 92-136 | the `[[foul_ir]]` and `[[siding_ir]]` placeholders your doc maps onto |
| 4 | `main` `services/pi_services/occupancy.py` | 277-292, 1381-1393 | how the Pi loads foul sensors and lists their commissioning step |
| 5 | `main` `services/pi_services/right_of_way.py` | 30-36 | the planner's rule: no throw without the foul sensor clear |
| 6 | `main` `services/pi_services/throttle_modes.py` | 385-402 | the throttle's refusals for turnout commands it cannot check |
| 7 | `main` `docs/permission-modes.md` | 160-170 | row S16 (the IR check in every mode) and the X14 developer switch context |
| 8 | `main` `hardware/wiring/inventory.toml` | 367-444 | the eight IR items on `main` (sensor model not chosen) |
| 9 | PR #121, `feature/dcc-accessory-turnouts` `d41f9a7`, `docs/dcc-accessory-turnouts.md` | 47-78 | how a throw works in the hut design and the rules it keeps |
| 10 | same file | 153-218 | section 3 (IR foul check: types, states table, rules) and section 4 (servo drive, power-up) |
| 11 | same file | 295-326 | release only when the train's tail is known clear; the car-gap case |
| 12 | same file | 362-417 | reports to the Pi (`TO`, `TOREFUSED`) and how KITT reads them |
| 13 | same file | 451-501 | bench plan B0 to B8 and the open questions Q1 to Q12 |
| 14 | PR #132, `feature/inventory-hut0-map` `3a8f4ac`, `hardware/wiring/inventory.toml` | 1269-1320 | `ir_t1` and `ir_t1_emitter` (D23) in the proposed hut-0 map |
| 15 | `feature/test-track-sensor-design` `cced23d`, `docs/test-track-sensors/README.md` | 1-94 (whole) | `riley316`'s proposal: 4 turnout IRs plus 4 siding IRs, program rules, open questions |
| 16 | PR #147, `docs/om-manual` `5def1ed`, `docs/om/full-layout.md` | 29-41 | full-layout node refuses on "fouled" only; must also refuse on unknown |
| 17 | same branch, `docs/om/installation.md` | 77-118 | test-oval turnouts on the CSB1's I2C with no IR check |
| 18 | `feature/bos-1` `2e38b14`, `hardware/bos1/pcb/README.md` | 1-12 | the pull-up that makes an unplugged IR sensor read clear |

Also read the records for PR #121, PR #147 and `feature/test-track-sensor-design` in
`review/phase1-2026-12-19.md` on the `coordination` branch (search for `### PR#121`, `### PR#147`,
`### branch:feature/test-track-sensor-design`). They list the conflicts with recorded decisions, so you
need not re-derive them.

Skip: PR #129 beyond what PR #121 section 6 copies; PR #122 (hut CAD, 8.7 MB of mostly binary files);
the rest of `right_of_way.py` and `occupancy.py`; Cirkitt files; the BOS-1 housing and PCB files.

## 4. Decisions that constrain it

- D-001: CSB1 sole authority; IR foul check, unknown = fouled; ambiguous = STOP.
- D-003, D-005: only if you add any code or data (you should not).
- D-007 and D-203: one Mega today; separate microcontrollers approved for later. The sensor design must
  work on the one-Mega test table first.
- D-204: any controller type; every type keeps the IR check, a point-position sensor and nothing moving
  at power-up. The default type is not chosen (Q-033).
- D-207: CAN turnout nodes approved; D-001 stands. Who commands a node is Q-042.
- D-213 and D-214: BD20 per block on the red feeder, double gaps. The release rule in PR #121 uses the
  OS detector, so it must fit one BD20 per block.
- D-215: power ban until H6 passes and Q-011 is decided.
- M-02 (turnouts by DCC accessory command, hut refuses on IR fouled or unknown): Mom's record, matches
  the default recorded for Q-042.
- M-03 (no Maestro) is superseded by D-218: the Maestro is allowed again as a D-204 controller type.
  M-04 (RS-485) is open as Q-044. M-05 (no bus on Serial0) is in
  force.
- M-10: X14 (developer hand-throw without the IR check) exists in `docs/permission-modes.md:291`; your
  doc adds no new bypass and never applies a bypass to anything automatic.
- U-01, U-03: Mom-reported, unproven. Label them as such.

## 5. Overlaps

| Item | Owner | Overlap | How to reach |
|---|---|---|---|
| PR #121 (with #122, #129) hut turnout design | Mom-era PR on `matthew-wahl-FLOW`'s account; held for the owner (Phase 1 plan section 5) | its section 3 and bench plan are your starting text | do not edit its branch; a `for-ron` comment on your PR, and Ron decides how your doc and #121 line up |
| PR #147 O&M for the test oval | `BD-FLOW` (`family/T-post-incident-bd.md`) | Phase 1 asks #147 to add the IR check to the test-oval turnouts and "unknown = fouled" to the nodes; your doc is the reference it can point to | through Ron: dashboard request or `for-ron` comment |
| `feature/test-track-sensor-design`, `feature/bos-1` node board | `riley316` (`family/T-bos1-rfid.md`) | same sensors and the pull-up problem | through Ron |
| Cirkitt backlog 8 (turnout driver abstraction; servo and IR part files) | `flowylinds` (`family/T-cirkitt.md`) | the chosen part becomes a Cirkitt part file | through Ron |
| PR #132 inventory chain | Phase 1 inventory packet | IR rows and pins; you do not edit the inventory | through Ron |
| `G-delivery-runs` | up for grabs | siding IR sensors as stop spots | dashboard card of that task, or Ron |
| `G-pca9685-research` | up for grabs | servo board OE: nothing moves at power-up | dashboard card of that task, or Ron |
| `G-equipment-tag-rules` | up for grabs | IR tags (`IR-T1-01`) | dashboard card of that task, or Ron |

## 6. Branch

`member/<your-github-login>/turnout-clearance-sensors`, from `origin/main`. Never push to `main`, to
`feature/dcc-accessory-turnouts` or to any other task's branch.

## 7. Model, effort and token estimate

- Model: Opus. Effort: high (safety logic, D-001 and D-204). `ultracode`: off (docs only, no code).
- Estimate about 85k tokens (range 65k to 120k). Basis: start-up files (`FAMILY.md`, this packet,
  `decisions.md`, `questions.md`, `people.md`, `CLAUDE.md`) about 61 KB / 3.5 = 17k; the ranges in
  section 3 about 44 KB / 3.5 = 13k, plus the Phase 1 records about 12 KB / 3.5 = 4k; datasheets for 4 to
  6 candidate sensors about 30k; output (doc about 25 KB plus PR text) about 8k; self-check and revision
  about 13k.
- Above 50k, so per the charter (section 8) tell your user the estimate first. Cheaper alternative: no
  web research, sensor models left as owner questions (about 50k).

## 8. Checkpoints, resume and hardware

- Checkpoints: `FAMILY.md` step 7. Resume: `FAMILY.md` step 8.
- Hardware (`FAMILY.md` step 5): none in this task. No buying, wiring, flashing, serial ports or track
  power. The power ban (D-215) stands. A later bench test needs a yes from the owner or the person at
  the hardware in the session doing it.

## 9. Likely questions

| Question | Answer |
|---|---|
| May the Pi do the IR check instead of the turnout controller? | The Pi already refuses (`right_of_way.py:34-36`), but EX-RAIL must stay safe with the Pi offline (`CLAUDE.md:15`), so the controller that moves the points must also refuse. Decided by D-001 and D-204. |
| Is an unknown reading ever allowed to throw? | No. Unknown counts as fouled (`CLAUDE.md:21`, D-204). The only hand exception is X14 in developer mode (M-10), which never applies to anything automatic. |
| Which controller type do I design for? | All the D-204 types. The default is not chosen: Q-033 (owner). Write each type's section. |
| RS-485 or CAN for reporting sensor state? | Open: Q-044 (owner). Keep the report format bus-neutral. |
| Is the Maestro a valid controller here? | Yes, as one D-204 type (D-218, owner, superseding M-03). Give it its own row in the per-controller table: which device refuses the throw and how the IR check reaches it. |
| Who commands a CAN node's turnout? | Default recorded: the CSB1 (D-207, M-02). Open as Q-042 (owner, SAFETY). |
| Which IR sensor model? Break-beam or reflective? | Not decided. New owner question, no Q-id yet (PR #121 Q1; `inventory.toml` confirm rows). Raise it as a dashboard request; Ron assigns the Q-id. |
| Stop or finish a move that becomes fouled mid-move? | Not decided. New owner question, no Q-id yet (PR #121 Q4). Propose one answer with reasons. |
| Where does the IR check run when the CSB1 drives the servo board itself (PR #147 test oval)? | Not decided; tied to Q-033. Lay out the options in the doc. |
| Can I bench-test a sensor on a spare Mega? | Not in this task. A later hardware task, with a yes in that session; nothing connected to the test oval until D-215 is met. |

## 10. Report back

PR description: what the doc decides and proposes; the sensor candidates with sources; the per-controller
table; what you did not verify (no hardware, datasheet values only); decisions relied on by id; owner
questions with Q-ids or marked new; the test command result; "for Ron".

Dashboard card `members/<uid>/tasks/G-turnout-clearance`: status, pct, branch, pr, checkpoint_at,
next, model, effort, tokens_used, tokens_left, reserve_5h, reserve_week.
