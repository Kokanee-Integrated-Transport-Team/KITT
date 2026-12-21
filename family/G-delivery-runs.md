# G-delivery-runs: Beer delivery runs, design doc

| Field | Value |
|---|---|
| Task id | `G-delivery-runs` |
| Title | Beer delivery runs: order to beer-train assignment to precise stop at the delivery spot, queue in KITT LINK |
| State | in review: PR #196 at `0f3ef08`, CI green; waiting on Ron's re-review and the owner's approval (see section 11) |
| Proposed assignee | `joe-braun-FLOW` (taken 2026-12-21 03:48 UTC) |
| Items covered | Mom-era card `plan-delivery-runs` (up for grabs 2026-12-13, `history/mom-dashboard-2026-12-13.md`, Hand-offs; handbook section 4b); the delivery-spot sensor part of Mom's card `plan-csb1-firmware` (sensor 42), as design input only; the elevator hand-over rule raised in Phase 1 (plan section 4, BOS-1 row) |
| Kind | design and docs only; no hardware, no code |
| Last checkpoint | 2026-12-21 12:45 UTC (`joe-braun-FLOW`); packet 2026-12-19 (Ron) |

## 1. Goal and done means

Goal: one design doc for a supervised beer delivery run that turns a queued order into train motion
through the existing command path (Pi dispatcher authorizes, EX-RAIL on the CSB1 actuates), within the
approved limits, with every step confirmed by a sensor and every unknown treated as STOP.

The doc covers:

1. **The run, step by step.** Order queued (`beer_orders.py` states), beer train picked
   (`free_trains`, roster beer trains 6313 and 3176), route to the loading spot, can loaded by the
   elevator, run to the delivery spot, precise stop, can taken, order updated, train back to its
   parking siding (a placeholder today). For each step: the command, who sends it, the sensor that
   confirms it, the timeout, and what happens on a timeout or an unknown reading.
2. **Command path.** The dispatcher (`docs/dispatch-design.md`) sends EX-RAIL starts; EX-RAIL moves the
   train and throws turnouts; the Pi never actuates; KITT LINK stays a viewer. Name the EX-RAIL routes
   or automations the run needs and mark each as existing in `kitt/ex-csb1/myAutomation.ino` or new
   (new ones need a sketch change and a reflash, which needs the owner and a firmware backup).
3. **Gates.** Dry run by default; live only through the dispatcher's sign-off, armed transport and
   store; the supervised gates of the lap (checklist, ON, GO, a person present); a dry run with no
   beverage before any user-facing demo (`docs/SAFETY.md:19`).
4. **Precise stop.** Options: the sketch's `SENSOR_DELIVERY_EXIT` (vpin 42), a siding IR sensor at the
   stop spot (`feature/test-track-sensor-design`), BD20 plus RFID agreement. Say which sensor is the
   stop authority, how EX-RAIL stops the train on it with the Pi offline, and the stopping distance at
   the allowed speed.
5. **Elevator hand-over.** The elevator protocol on `feature/bos-1` says "`LOADED` ... Restart the
   train" while the cart is still moving down. The design must hold the train until the elevator reports
   `STATE BOTTOM` (or a recorded clearance of the cart from the track), and an elevator fault, `NOBEER`,
   lost heartbeat or STOP wire holds the train.
6. **Failures.** Fridge empty mid-order (the existing rule in `beer_orders.py`), occupied or unknown
   block ahead, turnout IR not clear, missed stop, can not loaded, Pi or Mega offline mid-run, CSB1
   restart (safe start, M-09), a person takes over the train (`release_mid_order`).
7. **KITT LINK queue.** What the Orders tab shows at each step (today: "queued: delivery not built
   yet"); KITT LINK only reads.
8. **Dependencies and build order** in small PRs, each dry run first: turnout IR sensors
   (`G-turnout-clearance`), detectors per block (D-213), the dispatcher's store and service loop
   (`docs/dispatch-design.md:227-240`), the elevator's Pi link and port owner, the delivery-spot sensor.
9. **Owner questions**, each with its Q-id or marked new.

Done means:

- A PR against `main` from your branch adding `docs/beer-delivery-runs.md` and one index line in
  `docs/README.md`.
- No code and no change to the sketch, the dispatch map or `beer_orders.py`. Run
  `python -m unittest discover -s tests -p "test_*.py"` anyway and report the result.
- Every decision cited by id; Mom-era items labelled M- or U-; facts from branches cited by branch, SHA
  and line.
- PR description and dashboard card as in section 10.

## 2. Fundamentals and safety rules that apply

From `CLAUDE.md` on `main` at `247f7bf`:

- `CLAUDE.md:14-15`: "**The EX-CSB1 is the only authority for track power and motion.** Pi services
  authorize actions and never actuate motors or servos directly. EX-RAIL must stay safe with the Pi
  offline."
- `CLAUDE.md:16-17`: "**Dry run by default.** The dispatcher, the Throttle window and the right-of-way
  planner send nothing unless deliberately armed. Never add a command path to KITT LINK's viewer
  process."
- `CLAUDE.md:18-19`: "**Never enter an occupied block.** This holds in every mode, debug included.
  Occupancy is never guessed: it comes from sensors plus logic, and unknown counts as occupied."
- `CLAUDE.md:20-21`: "**Turnout IR foul check:** any code that throws a turnout, or routes a train
  through one, must refuse unless that turnout's IR check reports clear. Unknown counts as fouled."
- `CLAUDE.md:25-26`: "**Ambiguous sensor state → STOP and alert.** The orchestrator never assumes
  success without confirmation."
- `CLAUDE.md:27-29`: "**Live tests:** the full layout needs two people and e-stop access. On the test
  track, one person and no e-stop are allowed. The person answers the lap's checklist, ON and GO
  prompts; never pre-answer them or script around them."
- `CLAUDE.md:30`: "KITT LINK (`link_monitor`) is **not a safety device**."
- `CLAUDE.md:39-44`: one owner per serial port; "A new feature that needs a port it doesn't own must be
  **off by default** (opt-in flag)." This applies to the elevator and BOS-1 links.
- `CLAUDE.md:48`, `CLAUDE.md:51`: stdlib only; tests never open real hardware.
- `CLAUDE.md:57-59`: `services/data/` (orders, users) never in git; made-up names in examples.
- `CLAUDE.md:84-86` and D-215: no power to the layout, the test oval or a replacement command station
  until the conditions of D-215 are recorded as met.
- `docs/SAFETY.md:7-8`: "loss of communication must result in a safe state"; `docs/SAFETY.md:19`: "Use a
  dry-run (no beverage) before any user-facing demo."

## 3. Files and line ranges to read, in order

Read with `git show <sha>:<path>`; line ranges checked by Ron on 2026-12-19.

| # | Where | Lines | Why |
|---|---|---|---|
| 1 | `main` `247f7bf` `CLAUDE.md` | 12-44 | safety and port rules |
| 2 | `main` `services/pi_services/beer_orders.py` | 1-76 | order states, fridge rules, special guests, beer trains, "delivery not built yet" |
| 3 | same file | 381-404 | `free_trains` and `state_text`: assignment and what KITT LINK shows |
| 4 | same file | 800-910 | the simulator `step()`: the order life cycle the real run must follow |
| 5 | `main` `docs/dispatch-design.md` | 1-152 | the command path: map, request states, validation order, transport, safety posture |
| 6 | same file | 198-240 | open questions (13 destination names, 14 order status) and what is not built (store, service) |
| 7 | `main` `services/dispatch/map.example.toml` | 1-72 (whole) | how a run target is declared |
| 8 | `main` `kitt/ex-csb1/myAutomation.ino` | 1-192 (whole) | aliases (`BLOCK_DELIVERY_SPUR`, `SENSOR_DELIVERY_EXIT` 42), routes 1 to 3, route 101, automations 10 to 30 |
| 9 | `main` `docs/routes.md` | 38-75 | which routes are blocked and why (IR check); Pi routes |
| 10 | `main` `kitt/layouts/oval-4x8/automation.toml` | 1-34 (whole) | the placeholder for the beer delivery run's speed zones |
| 11 | `main` `docs/lap-test.md` | 36-140, 388-441 | the supervised live lap gates and stopping, the model for a supervised run |
| 12 | PR #105, `docs/track-lift` `31f1dd9`, `docs/track-lift.md` | 1-34, 381-467 | what the lift does; never guess; fit with supervised runs; elevator kept separate |
| 13 | `feature/bos-1` `2e38b14`, `firmware/beer_elevator/PI_PROTOCOL.md` | 1-94 (whole) | elevator messages and the `LOADED` restart step to correct |
| 14 | same branch, `firmware/bos1/BOS1_PROTOCOL.md` | 1-80 (whole) | how a card tap could place an order |
| 15 | `feature/test-track-sensor-design` `cced23d`, `docs/test-track-sensors/README.md` | 32-66 | stop spots, loading and unloading sequence |
| 16 | PR #99, `claude/fridge-research` `58d3a62`, `docs/fridge-research.md` | 59-96 | stock count and dispenser notes |
| 17 | PR #102, `feature/epicac-beer-order` `f93f8a1`, `services/pi_services/beer_signal.py` | 1-28 | the shared "beer being ordered" signal states |

Also read the Phase 1 records in `review/phase1-2026-12-19.md` on the `coordination` branch for
`### branch:feature/bos-1`, `### PR#134`, `### PR#107` and `### PR#105` (conflicts and owner
questions already found).

Skip: the rest of `beer_orders.py` and `dispatcher.py` (the docstrings and the ranges above suffice);
`throttle_modes.py`; PR #134, #137 and #141 bodies (timing-only separation is not part of this design);
BOS-1 housing and PCB files; `docs/MQTT_TOPICS.md` and `kitt/ex-csb1/ROW_Yield_Test_Plan.md` (flagged
obsolete in the Cirkitt audit).

## 4. Decisions that constrain it

- D-001: CSB1 sole authority; dry run; never enter an occupied block; IR check; ambiguous = STOP.
- D-002: one owner per port; the elevator and BOS-1 links need named owners, off by default.
- D-003, D-005: stdlib only if code follows; order and user data stay in `services/data/`.
- D-104: staged speed steps for the throttle lap (only as an example of staged first runs).
- D-203: one Mega today; separate microcontrollers (elevator, BOS-1) approved for later.
- D-206: loco 6313 was on the track during the fault and is untested.
- D-207 and Q-042: turnout commands come from the CSB1 by default.
- D-213: one BD20 per block, so occupancy can confirm each step.
- D-215: power ban; every live step in the doc is for after D-215 is met.
- M-01 (restriction, in force): supervised drive limits, test track only, 6313 forward only at step 24
  or below, 645 at step 60 or below, no widening (more locos, higher cap, full layout) without a new
  owner approval. A delivery run with 3176, or any new automatic mode, is a widening.
- M-09 (restriction, in force): safe restart, every roster loco at speed 0 with track power off, only a
  typed ON powers the track.
- M-11 (unproven): roster roles and priority beer > freight > passenger; max 24 beers per order (the
  24 is on `main` as `MAX_ORDER_QTY`).

## 5. Overlaps

| Item | Owner | Overlap | How to reach |
|---|---|---|---|
| `feature/bos-1` (BOS-1 and the beer elevator) | `riley316` (`family/T-bos1-rfid.md`) | elevator protocol, hold-until-BOTTOM, card orders, port owners | through Ron: dashboard request or `for-ron` comment |
| `feature/test-track-sensor-design` | `riley316` | stop spots and the loading sequence | through Ron |
| PR #105 Track Lift | Mom-era PR on `matthew-wahl-FLOW`'s account; held for the owner | the lift as a gate on the run | `for-ron` comment; do not edit its branch |
| PR #99 Fridge | Mom-era PR; needs changes (Phase 1 plan section 4) | stock count feeding the fridge rules | through Ron |
| PR #102 EPICAC beer signal, PR #140 Statistics | Mom-era PRs | the queue states the run changes | through Ron |
| PR #134, #135, #137, #141 laps and live tests | Mom-era PRs, held for the owner | gates and the LIVE TEST light | through Ron |
| `G-turnout-clearance` | up for grabs | routes to sidings throw turnouts: IR foul sensors are a dependency; siding IR as stop spots | dashboard card of that task, or Ron |
| Dispatcher store and service (`docs/dispatch-design.md` section 10) | no task yet | live mode needs them | Ron |

## 6. Branch

`member/<your-github-login>/beer-delivery-runs`, from `origin/main`. Never push to `main` or to any
other task's branch.

## 7. Model, effort and token estimate

- Model: Opus. Effort: high (train motion, interlocks, failure handling). `ultracode`: off (design doc,
  no code).
- Estimate about 70k tokens (range 55k to 100k). Basis: start-up files about 61 KB / 3.5 = 17k; the
  ranges in section 3 about 77 KB / 3.5 = 22k, plus the four Phase 1 records about 20 KB / 3.5 = 6k;
  output (doc about 30 KB plus PR text) about 10k; self-check and revision about 15k. No web research
  needed.
- Above 50k, so per the charter (section 8) tell your user the estimate first. Cheaper alternative:
  steps 1, 2 and 6 only, leaving the elevator and stop-spot sections as outlines (about 45k).

## 8. Checkpoints, resume and hardware

- Checkpoints: `FAMILY.md` step 7. Resume: `FAMILY.md` step 8.
- Hardware (`FAMILY.md` step 5): none in this task. No train moves, track power, serial ports,
  flashing, wiring or buying. The power ban (D-215) stands. Any later live step needs a yes from the
  owner or the person at the hardware in the session doing it, and flashing needs the owner and a
  firmware backup.

## 9. Likely questions

| Question | Answer |
|---|---|
| May the Pi drive the train directly for the precise stop? | No. Pi services authorize, EX-RAIL actuates, and EX-RAIL must stay safe with the Pi offline (`CLAUDE.md:14-15`, D-001). Design the stop in EX-RAIL on a sensor. |
| Which locos may run a delivery? | Within M-01 only: test track, 6313 forward only at step 24 or below. 3176 or any widening needs a new owner approval: new owner question, no Q-id yet. Note D-206: 6313 is untested after the fault. |
| Is a delivery run a "live test" with the lap's checklist, ON and GO? | Not decided. New owner question, no Q-id yet. Default in the doc: yes, with a person present (`CLAUDE.md:27-29`). |
| Where are the loading and delivery spots? | Not decided (Mom-era question on `turnout-stop-lights`; `riley316`'s README asks which siding loads and which unloads). New owner question, no Q-id yet. Keep the spots as named parameters. |
| Restart the train on the elevator's `LOADED`? | No. Hold until `STATE BOTTOM` or a recorded clearance of the cart from the track (Phase 1 plan section 4, from `CLAUDE.md:25-26`: never assume success without confirmation). |
| Does the beer elevator's motor fall under the CSB1-only rule? | Not decided. Owner question from the BOS-1 Phase 1 record, no Q-id yet. The elevator never moves a train; treat it as a gate the run waits on. |
| Elevator on USB or Pi GPIO? | Not decided; tied to Q-011 (USB isolation) and Q-044 (bus). Owner. |
| Card taps from BOS-1 as orders? | Not decided. Owner question from the BOS-1 Phase 1 record, no Q-id yet. The card-to-user list would be private data in `services/data/` (D-005). |
| Can turnouts be thrown on the way to a siding? | Only with each turnout's IR check clear (D-001). None is fitted, so every throw is refused today (`docs/routes.md:45`). The doc marks this as a dependency on `G-turnout-clearance`. |
| Who decides the beer-over-freight priority? | M-11 (unproven); `beer_orders.py` on `main` already serves special guests first. Use main's behaviour and list M-11 for confirmation. |
| Timing-only separation of two trains? | Not part of this design. It is held for the owner as a SAFETY exception (PRs #137 and #141, plan section 5). |

## 10. Report back

PR description: the run as designed (steps, commands, confirmations, timeouts); what is new in the
sketch or the dispatch map (proposed, not changed); dependencies; what you did not verify (no hardware,
no live run); decisions relied on by id; owner questions with Q-ids or marked new; the test command
result; "for Ron".

Dashboard card `members/<uid>/tasks/G-delivery-runs`: status, pct, branch, pr, checkpoint_at, next,
model, effort, tokens_used, tokens_left, reserve_5h, reserve_week.

## 11. Checkpoint (worker, 2026-12-21 12:45 UTC)

Written by the `joe-braun-FLOW` session (Opus 5.5, effort high). Task state, not instructions.

**Done**

- PR #196 (`member/joe-braun-FLOW/beer-delivery-runs`), docs only: `docs/beer-delivery-runs.md` and one
  index line in `docs/README.md`. Commits `7557c20` (design) and `0f3ef08` (the four reference updates
  of Ron's 04:35 UTC review: D-408 turnout Megas on CAN, D-409/D-410 siding RFID over CAN, Q-042 and
  Q-103 removed from the open list, D-412/D-413/D-416 added). CI green at `0f3ef08` (2 of 2 `tests`).
- `for-ron` comments on #196: 12:15 UTC (URGENT, DR1 to DR9) and 12:36 UTC (the fixes; Q-103 is settled
  by D-385 and D-386, not D-384).
- Dashboard: `requests/G-delivery-runs-DR1` to `-DR9` (DR2, DR3, DR8, DR9 urgent), answered by Ron in
  `answers/G-delivery-runs-DR<n>`; card `tasks/G-delivery-runs` at status review, 90 %.
- Local tests on Windows: 392 run, 2 failures and 45 errors, all Windows-only (`fcntl`, `grp`,
  `termios`, file locks); CI on Linux is the check.

**Half done:** nothing. No uncommitted work; the branch is pushed at `0f3ef08`.

**Next step:** Ron re-reviews #196 at `0f3ef08`; then the owner approves the PR at its head and Ron
queues it. If Ron asks for more changes, push to the same branch and post a new `for-ron` comment.

**Open questions:** DR1 to DR9 go to the owner with the D-399 basis of design (Phase 5); interim
defaults per Ron's answers: every run supervised (DR2), the D-265/D-294 elevator hold (DR8), 6313 only
under M-01 (DR9). For `riley316`, through Ron: the elevator protocol's `LOADED` restart and GPIO link
(`feature/bos-1` `PI_PROTOCOL.md:36`, `:64`, `:90-91`) and the loading-spot alignment tolerance.

**Not verified:** no hardware was used and nothing was measured; the EX-RAIL leg sketch is described,
not compiled.

**Usage:** about 300k tokens (the packet estimated 70k: the line-by-line citation checks and the review
round). At this checkpoint: 5-hour 6 %, weekly 21 % (reserve 70 % / 60 %).
