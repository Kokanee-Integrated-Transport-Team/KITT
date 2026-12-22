# Beer delivery runs (design)

Design only. No code, no sketch change, no change to the dispatch map or `beer_orders.py`. Nothing is
bought, wired, flashed or powered; the power ban (D-215) stands, and every live step below is for after
D-215 is met. Task `G-delivery-runs` (packet `family/G-delivery-runs.md` on the `coordination` branch).
Times are UTC (D-358).

This doc is an input to the basis of design for the whole delivery system that Ron writes after the
current rounds (D-399, Q-117). It covers the part on the track: an order already in the queue, the beer
train that serves it, the precise stop at the loading and delivery spots, and what KITT LINK shows. It
builds on `docs/turnout-clearance-sensors.md` (PR #193, branch
`member/joe-braun-FLOW/turnout-clearance-sensors`, head `f984900`, not merged), cited below as "the
clearance doc".

Labels: **CANDIDATE** means a proposal waiting for the owner. **(est.)** means not read from a source.
**NEW** marks an EX-RAIL piece, map entry or file that does not exist yet. M- and U- items are Mom-era
records, not owner decisions.

## 1. Summary

1. **A run is a chain of short legs.** Each leg is one EX-RAIL route that the dispatcher starts with
   `</ START n>`. It moves the beer train from one stop spot to the next and ends with the train
   stopped. EX-RAIL drives and stops the train. The Pi only decides whether to start the next leg,
   after it has confirmed the step before. Nothing on the CSB1 waits for a Pi message, so with the Pi
   offline a leg runs to its stop and nothing more starts (`CLAUDE.md:18-19`, D-001).
2. **Every step is confirmed by a sensor or by a person.** Arrival: the stop-spot IR, the block's BD20
   and the RFID reader agree. Loading: the elevator reports `LOADED` and then `STATE BOTTOM`. Unloading:
   a person types that the can was taken (no lift or unloader is being designed; owner work list item F).
   Any missing, late, stale or disagreeing reading means HOLD and alert (`CLAUDE.md:54-55`).
3. **The stop authority is the far siding-end IR, read by the CSB1 itself** (CANDIDATE). The train
   slows to a creep speed at the near siding-end IR and stops when its nose breaks the far one. An
   EX-RAIL `ATTIMEOUT` stops it anyway if the far IR is not reached in time. These are the siding IRs
   `IR-NB-W`, `IR-NB-E`, `IR-SB-W` and `IR-SB-E` (`kitt/layouts/oval-4x8/occupancy.toml:118-142`),
   built with the same part and per-beam test as the turnout beams (clearance doc sections 2 and 4.1).
4. **The train is held at the loading spot until the elevator reports `STATE BOTTOM`.** It is not
   restarted on `LOADED`, as the elevator protocol on `feature/bos-1` says (D-265, D-294).
5. **The beer train and its limits are those approved today:** 6313 only, test oval only, forward only,
   at speed step 24 or below (M-01). Beer train 2 (3176) needs a new owner approval. Nothing runs on
   the oval's south straight until the B5/B6 shorts are fixed (D-323).
6. **KITT LINK only reads.** It shows the order state from `beer_orders.py` plus the run step, and it
   never starts, holds or releases a run.

## 2. Where things stand on `main` (`1b6f512`)

| Item | Fact | Source |
|---|---|---|
| Order states | queued, in progress, dispensing, waiting for restock, partially delivered, cancel pending, cancelled, delivered, released mid-order | `services/pi_services/beer_orders.py:78-86` |
| Train on an order | `WITH_TRAIN` = in progress, dispensing, cancel pending; only these give beer priority (D-312) | `beer_orders.py:90`, `:228-234` |
| Train choice | `free_trains`: a roster beer train that no person is driving and that is not on another order | `beer_orders.py:381-385` |
| Beer trains | 6313 and 3176 (`DEFAULT_BEER_TRAINS`) | `beer_orders.py:75` |
| One beer per dispense | The simulator dispenses one beer per step and counts it delivered when the dispense ends | `beer_orders.py:826-829`, `:872-899` |
| What KITT LINK shows | "queued: delivery not built yet" until delivery is built | `beer_orders.py:99`, `:388-391` |
| Parking siding | PLACEHOLDER, not defined | `beer_orders.py:76`; `occupancy.toml` `[parking]` |
| Dispatcher | Request states, rules P1-P7 and T1-T7, dry run by default; live needs a sign-off, an armed transport and a store (not built) | `docs/dispatch-design.md` sections 4, 5, 7, 10 |
| Flashed sketch | Logical blocks 1-3, turnouts 1-2, routes 1-3, lap route 101 and sequence 201; automations 10, 20, 30 commented out; VPINs 40-42 not configured | `kitt/ex-csb1/myAutomation.ino:12-23`, `:35-51`, `:107-152`, `:166-196` |
| Delivery momentum | "Delivery runs use MOMENTUM(ACCEL_MS, 0), so STOP takes effect with no ramp" | `myAutomation.ino:97-99` |
| Oval plan | 6 blocks, T1-T4, alignment routes 11-14, all `VIRTUAL_TURNOUT` placeholders | `kitt/layouts/oval-4x8/README.md` "Blocks", "Turnouts and routes" |
| Speed zones | The beer run's zones are a commented placeholder (`route = 103`, delivery block locked) | `kitt/layouts/oval-4x8/automation.toml:22-34` |
| Turnout routes | Routes 1, 2, 3 are blocked: no IR foul check | `docs/routes.md:45` |

The flashed sketch and the oval plan do not match: the flashed sketch is the old scaffold (main loop,
staging siding, delivery spur); the oval plan is what the test table is built to. This design targets
the oval plan. The flashed sketch's `BLOCK_DELIVERY_SPUR` and `SENSOR_DELIVERY_EXIT` (vpin 42) are names
only; nothing is wired to them.

## 3. The run, step by step

Names used below (all **parameters**, not decided; owner question DR1):

- `LOAD_SPOT`: the loading siding and its far IR. Riley's drawing assumes the north bypass
  (`feature/test-track-sensor-design` `cced23d`, `docs/test-track-sensors/README.md:18`).
- `DELIVERY_SPOT`: the delivery siding and its far IR. The same drawing assumes the south bypass, which
  D-323 bars until the B5/B6 shorts are fixed.
- `PARK_SPOT`: the beer trains' parking siding (placeholder today).
- `RUN_SPEED`: the leg speed on the main; `CREEP_SPEED`: the speed inside a stop siding. Both at or
  below DCC step 24 for 6313 (M-01) (DR6).

Leg timeouts are written as formulas. The speeds are not calibrated yet, so the bench sets the numbers.
`T(leg) = 2 x (leg length / measured speed) + 10 s` (est.). Values not reached in the time count as
FAILED, never as "probably arrived".

| # | Step | Command, sent by | Confirmed by | Timeout | On timeout or unknown |
|---|---|---|---|---|---|
| 0 | Order queued | KITT LINK or the web app writes the order; `BeerQueue.place` | Queue file and log written (`beer_orders.py:9-15`) | n/a | Order not placed; the person is told |
| 1 | Beer train picked | Pi run service: `free_trains` and `service_order` (special guests first, then first come, first served) | Order `in progress` with `train` set (`_start_next`, `beer_orders.py:840-870`) | none: waits for a free beer train | "waiting for a free beer train" (existing note) |
| 2 | Pre-run gates | Pi run service | Section 5 gates all pass: dispatcher live and not halted, track power known ON, the run's blocks known EMPTY, turnouts CLEAR and lined, elevator `STATE BOTTOM` with heartbeat, fridge not known empty | 10 s for the gate check (est.) | Not started; order stays `in progress`, note says which gate failed |
| 3 | Leg A: to the loading spot | Dispatcher `</ START LEG_LOAD>` (NEW route, section 4) | Arrival check (section 3.1) at `LOAD_SPOT` | `T(leg A)`, and EX-RAIL's own `ATTIMEOUT` | Missed stop (section 7) |
| 4 | Arm the elevator | Pi elevator service sends `GO` | `ACK GO`, `STATE ARMED` | 2 s for the ACK (est.) | `NAK` or nothing: HOLD, alert |
| 5 | Dispense one can | Pi fridge service (not designed; PR #99) | Elevator `BEER 1` then `STATE UP`; order `dispensing 1 beer` | elevator's own 30 s (`ARM_TIMEOUT_MS`), then `NOBEER` | `NOBEER`: HOLD, alert, the order stays `in progress` (section 7) |
| 6 | Can onto the train | Elevator (its own sequence) | `STATE TOP`, then `LOADED` (sensor 4 sees the can on the train) | elevator's own 10 s (`ON_TRAIN_TIMEOUT_MS`), then `FAULT` | `FAULT`: HOLD, alert |
| 7 | Cart clear of the train | Elevator (moves down) | `DONE <n>` and `STATE BOTTOM` | 15 s after `LOADED` (est.; the elevator's travel time is not recorded) | HOLD, alert. The train is never started on `LOADED` alone (D-265, D-294) |
| 8 | Leg B: to the delivery spot | Dispatcher `</ START LEG_DELIVER>` (NEW) | Arrival check at `DELIVERY_SPOT` | `T(leg B)` | Missed stop |
| 9 | Can taken | A person types `TAKEN` at the run's terminal (section 6.2) | The typed answer, logged with name and UTC time | none: the train waits | The train waits; after 10 min (est.) KITT LINK shows "waiting for pickup" |
| 10 | Order updated | Pi run service: `dispensed` (one beer delivered) | Queue write and log line | n/a | Write fails: the change is undone (existing rule), HOLD |
| 11 | More beers on this order | Back to step 2 (one can per trip; DR4) | | | |
| 12 | Back to parking | Dispatcher `</ START LEG_PARK>` (NEW) when the order is delivered, cancelled, or waiting for a restock | Arrival check at `PARK_SPOT` | `T(leg C)` | Missed stop |

The run service never moves to the next row until the row before is confirmed. Every row is logged
(order id, train, step, UTC time, result) next to the existing `beer_queue_log.jsonl` lines.

### 3.1 Arrival check (both spots)

The train counts as **at the spot** only when all of these hold, read after the leg's EX-RAIL task has
ended:

1. The far stop IR reads FOULED (the train's nose is in the beam) and the near siding IR reads FOULED
   or the train is long enough to be past it (per the measured train length).
2. The siding block's BD20 reads OCCUPIED (D-213), fresh and commissioned.
3. The siding's RFID reader read the beer train's own tag (`test-track-sensors/README.md:40`, 62).
4. The CSB1 reports the loco at speed 0 (`<l 6313 ...>`).
5. No block outside the siding that the train had no reason to be in reads OCCUPIED (an overrun or a
   split train).

Any one missing or disagreeing: **HOLD and alert**. The elevator gets no `GO` and the person is not
asked to take the can. The IR stops the train, but the IR alone never confirms that the train is in
position, for the same reason the clearance doc gives in section 6: a gap between cars can sit in a beam.

## 4. Command path and EX-RAIL pieces

```
order (queue) -> Pi run service --request--> dispatcher --</ START n>--> CSB1 (EX-RAIL drives, stops)
                       ^                          ^                         |
                       |                          +-- <Q>, <l>, <p> replies-+
                       +-- elevator, fridge, BD20, RFID, IR states (read only)
KITT LINK: reads the queue and the run step; sends nothing.
```

- **The dispatcher** (`docs/dispatch-design.md`) is the only thing that sends to the CSB1. The run
  service files a request per leg; the dispatcher applies P1-P7 and T1-T7 to it. The beer run adds no
  new kind of command: only `</ START n>`.
- **Each leg is an EX-RAIL route** that reserves its blocks with `IFRESERVE` (never waits, as route 101
  does), requires lined confirmation of every turnout it passes (D-249, latch expiry D-400), gives the
  loco to a sequence with `SENDLOCO`, and ends with the loco stopped and the blocks freed except the
  siding the train stands in.
- **Nothing in a leg waits on a Pi message.** The waits between legs (elevator, person) are on the Pi;
  the waits inside a leg (stop IR, timeout) are on the CSB1.

### 4.1 Pieces needed (proposed; none changed in this PR)

| Piece | Exists? | Notes |
|---|---|---|
| Alignment routes 11-14 | In the oval candidate sketch only (`kitt/layouts/oval-4x8/myAutomation.ino`) | Turnouts are `VIRTUAL_TURNOUT` placeholders; flashing them moves nothing |
| Routes 1-3 (old scaffold) | Flashed | Not used by the beer run (blocked, `docs/routes.md:45`) |
| `ROUTE(LEG_LOAD)` for 6313 | **NEW** | Reserves the blocks to `LOAD_SPOT`, checks lined, `SENDLOCO(6313, SEQ_LEG_LOAD)`. One route per loco, because `SENDLOCO` names the loco |
| `ROUTE(LEG_DELIVER)`, `ROUTE(LEG_PARK)` for 6313 | **NEW** | As above |
| Leg sequences | **NEW** | `MOMENTUM(ACCEL_MS, 0)` (`myAutomation.ino:97-99`), `FWD(RUN_SPEED)`, `AT(near IR)`, `FWD(CREEP_SPEED)`, `ATTIMEOUT(far IR, T_creep)`, `STOP` in both branches, `IFTIMEOUT` marks the missed stop, `FREE` the blocks behind |
| Stop-spot sensor aliases | **NEW** | One `SENSOR_` alias per siding IR, configured as a CSB1 input (section 6.1). Vpins 40-42 are not configured today (`myAutomation.ino:18-20`) |
| Dispatch map targets | **NEW** | One `[targets.*]` per leg, `confirm = "sensor"`, `confirm_sensor` = the far IR, `blocks` = the leg's blocks, each with an occupancy sensor (P6) |
| `automation.toml` beer route | Placeholder | Fill the commented example (route, locked zone in the stop sidings) |
| Pi run service (`beer_run.py`) | **NEW** | Stdlib only (D-003); opens no port; talks to the dispatcher's store and reads the elevator service. Dry run by default |
| Pi elevator service | **NEW** | The one owner of the elevator's USB port (D-002, D-267), off by default |

Every **NEW** sketch line needs a sketch PR approved by the owner and a reflash with the owner's yes and
a firmware backup first (`CLAUDE.md`, flashing rule; FAMILY step 5).

## 5. Gates

A delivery run is live train motion, so it carries every gate the supervised lap carries, plus the beer
gates. Default in this doc: **every run is a supervised live test** (DR2).

| Gate | Source |
|---|---|
| Dry run by default: the run service and the dispatcher send nothing until armed | `CLAUDE.md:20-21`, `docs/dispatch-design.md` section 7 |
| Dispatcher live only with a sign-off in the map, an armed `SerialTransport` and a store; starts HALTED(startup) | `docs/dispatch-design.md` sections 7, 10 |
| A person present on the test track (two and an e-stop on the full layout); checklist, `ON` and `GO` answered by the person, never pre-answered or scripted. They may keep Enter defaults, as the lap's prompts may (D-374, D-498); `CHECKED` (D-306) is still typed in full, with nothing shown | `CLAUDE.md:56-58`; D-374, D-498 |
| Safe start: every roster loco at speed 0, power off, only a typed `ON` | M-09, `docs/lap-test.md` step 4 |
| Only roster locos on the track (checklist item) | D-307 |
| 6313 only, forward only, step 24 or below, test oval only | M-01 |
| Every block on the leg known EMPTY by a fresh, commissioned BD20 | D-001, D-213, D-222; dispatcher P6, T5 |
| Every turnout on the leg: IR CLEAR and lined confirmed | D-001, D-249, D-400; clearance doc |
| No run through the south straight (B5, B6, T3, T4) until the shorts are fixed | D-323 |
| A dry run with no beverage before any user-facing demo | `docs/SAFETY.md:64` |
| Nothing runs before D-215 is met | D-215 |

The two named test-oval exceptions (D-315 sensorless main loop, D-317 by-eye turnout checklist) cover
the supervised lap and the supervised drive only. They do not cover a delivery run, which is automatic.
No mode widens an approval (D-255).

Scheduling: runs are on demand, one order at a time. Any delivery hours, quiet hours or "no run during
a scheduled lap" window is written in UTC with Vancouver time for reference only (D-358). Overlap with
a lap is already refused by the dispatcher (T4 `dispatch_active`, T7 `block_claimed`).

## 6. Precise stop

### 6.1 Which sensor stops the train

| Option | Stops the train with the Pi offline? | Accuracy | Weak points |
|---|---|---|---|
| `SENSOR_DELIVERY_EXIT` (vpin 42, old scaffold) | Only once configured as a CSB1 input | As the sensor behind it | A name only; the scaffold's spur is not on the oval |
| **Siding-end IR read by the CSB1** (CANDIDATE) | Yes: EX-RAIL `AT`/`ATTIMEOUT` on the CSB1 input | The beam is a line across the track: the nose stops within the overrun of 6.2 | A receiver stuck at "beam seen" never stops the train (covered by the timeout and the per-beam test below) |
| BD20 at the siding | Only if wired to a CSB1 input; today the BD20s go to the hut 0 Mega (USB to the Pi) | Says the block is occupied, not where | Cannot place the can car |
| RFID in the siding | No: read by the turnout Mega, which reports to the Pi over CAN (D-409, D-410) | Only as the tag passes | Confirms which train, not where it stopped |
| BD20 + RFID agreement on the Pi | No: the Pi decides | As above | Breaks the Pi-offline rule if used to stop |

**Proposal: the far siding-end IR is the stop authority; the BD20 and RFID confirm (section 3.1).** The
IR reaches EX-RAIL as a CSB1 sensor, so the stop does not depend on the Pi, any Mega or CAN. Two ways
to get it there (DR3):

- **(a) A siding node does the per-beam test** (emitter on, emitter off; clearance doc 4.1) and drives
  one CSB1 input, wired so that a broken wire, an unpowered node or a failed test reads **"train at the
  stop"**. A fault therefore stops the train short of the spot, and the arrival check then fails and
  holds. This is the safe direction.
- **(b) The receiver straight to a CSB1 input** (the D-416 pair, TSSP4038 receiver with the TSAL6200
  emitter at 38 kHz: output HIGH = no beam; broken wire = HIGH = stop). Simpler, but nothing tests the beam, so a receiver stuck at "beam seen" is not caught before a
  run. If (b) is chosen, the run service's pre-run gate must see the far IR go FOULED and back to CLEAR
  on the previous arrival, or the run is refused.

Which CSB1 input pins or I2C expander carry these sensors is not checked here; it goes with the CSB1
pin plan.

Two extra backstops inside every leg:

1. **`ATTIMEOUT` on the far IR** stops the loco when the creep has lasted longer than `T_creep`
   (2 x siding length / creep speed + 2 s, est.). The leg then ends as a missed stop.
2. **The near IR sets the creep speed.** If the near IR is never seen, the train keeps `RUN_SPEED` into
   the siding; the leg's outer `ATTIMEOUT` on the near IR stops it instead.

### 6.2 Stopping distance

With `MOMENTUM(ACCEL_MS, 0)` and decoder momentum off (6313: CV3 = CV4 = 0, `myAutomation.ino:88-89`),
the overrun past the beam is roughly:

`overrun = v_creep x (t_receiver + t_input + t_exrail + t_dcc + t_decoder) + coast`

| Term | Value | Source |
|---|---|---|
| `t_receiver` | 0.18 ms to 0.34 ms (TSSP4038) | clearance doc 3.2 |
| `t_input` (node test cycle, option a) | about 10 ms (est.) | clearance doc 4.1 |
| `t_exrail` (task loop poll) | a few ms (est.) | not measured |
| `t_dcc` (next speed packet) | tens of ms (est.) | not measured |
| `t_decoder` + `coast` (flywheel, gear train) | not known | bench |

Example only (est.): at a creep of 30 mm/s and 60 ms of total delay, 30 x 0.06 = 1.8 mm, plus coast. At
150 mm/s without creep, 9 mm plus coast. The creep step is what makes the stop precise; the bench
measures `v_creep`, the delay and the coast and sets the beam position so the can car lines up with the
elevator. The tolerance the elevator needs is not recorded (ask riley316 through Ron; section 10).

The can car must sit at the same place in every train (`test-track-sensors/README.md:43-44`), and the
siding must leave stopping room before its rail gap.

### 6.3 Elevator hand-over

- `GO` is sent only after the arrival check passes and the leg's EX-RAIL task has ended.
- The next leg is requested only after `STATE BOTTOM` follows `LOADED` (D-265, D-294). The elevator
  protocol on `feature/bos-1` (`2e38b14`, `firmware/beer_elevator/PI_PROTOCOL.md:36`, `:64`, `:90-91`) says
  "Restart the train" on `LOADED` while the cart is still moving down; that text must change before the
  elevator joins the run (for riley316, through Ron).
- `NOBEER`, `FAULT`, `STATE STOPPED`, a lost heartbeat (no `HB` for 3 s, est.; the protocol sends one a
  second, `PI_PROTOCOL.md:40`), a `RESTARTING`, or the STOP line: **HOLD**. The run never sends
  `RESET`; a person does, after looking.
- The elevator's Pi link is USB through an isolator, never the Pi's GPIO header (D-267, D-266, D-287).
  `PI_PROTOCOL.md:3-21` still shows the GPIO UART and GPIO17 STOP wire.
- **Pi-independent hold, proposed (DR8):** the elevator's "cart at bottom" contact also drives a CSB1
  input, and each leg route refuses to start the loco unless it reads "at bottom". Then a route started
  by hand from the CSB1 console cannot move the train under a raised cart either.

### 6.4 Unloading (no lift yet)

There is no lift or unloader in development, so a person confirms the can was taken (owner work list
item F). The train waits at `DELIVERY_SPOT` with no timeout for moving: it never leaves on a timer. The
person types `TAKEN` at the run's terminal (the same place the checklist, `ON` and `GO` are typed); the
run then logs one beer delivered and continues. KITT LINK cannot confirm, because it is a viewer
(`CLAUDE.md:20-21`). A can-present sensor at the delivery spot would let the run check the typed answer;
it is not designed (DR7).

## 7. Failures

| Case | What happens | Order afterwards |
|---|---|---|
| Fridge empty mid-order (stock known 0) | After the current trip, leg to `PARK_SPOT`; existing rule `beer_orders.py:818-823` | `waiting for restock`; the train ranks as freight (D-312) |
| Occupied or unknown block ahead | Dispatcher refuses the leg (T5, P6); the train stays where it is | `in progress`, note says which block |
| Turnout IR not CLEAR, or not lined | The leg is refused; inside a leg, EX-RAIL does not move the loco without lined confirmation (D-249) | `in progress`, note |
| Missed stop (far IR not seen, `ATTIMEOUT`) | EX-RAIL stops the loco; dispatcher `unconfirmed` and HALT; nothing more starts | `in progress` with **needs attention**; a person checks the train and the siding |
| Overrun past the far IR (seen late) | The arrival check sees the next block OCCUPIED or the near IR clear: HOLD | needs attention |
| Can not loaded (`NOBEER`) | HOLD at the loading spot; a person checks the fridge and may retry `GO` once (DR5) | `in progress` |
| Elevator `FAULT` or `STOPPED` | HOLD; nothing moves until a person resets the elevator and the run sees `STATE BOTTOM` | `in progress`, needs attention |
| Pi offline mid-leg | The leg finishes on the CSB1 to its stop or timeout; no new leg starts. On return the dispatcher reconciles and halts (`unknown_after_restart`) | Unchanged in the file; the run step shows "interrupted: needs attention" |
| Hut 0 Mega offline (BD20 stale) | Stop is unaffected (stop IR on the CSB1); the arrival check and the next leg fail as UNKNOWN | needs attention |
| Turnout Mega or CAN offline (RFID stale, D-409, D-410; turnout state UNKNOWN) | Stop is unaffected (stop IR on the CSB1); the arrival check fails as UNKNOWN; no leg through that turnout starts, since unknown counts as fouled (D-001, D-413) | needs attention |
| CSB1 restart mid-run | Track power off, EX-RAIL tasks lost (`docs/dispatch-design.md` section 6); safe start (M-09) before any power; the run does not resume by itself | needs attention; a person checks for a can on the train |
| A person takes over the train | Only with the train stopped: `release_mid_order` with typed CONFIRM (`beer_orders.py:734-762`) ends the run | `released mid-order`, needs attention (existing) |
| Cancel while a can is on the elevator | Existing `cancel pending`; the train goes to `PARK_SPOT` with the can | `cancelled`, note "the last beer dispensed is on the train" (existing) |
| Disagreeing sensors at any step | STOP (or HOLD if already stopped) and alert (`CLAUDE.md:54-55`) | needs attention |

"Needs attention" orders are not served again until a person clears them (`requeue`, existing).

## 8. KITT LINK queue

KITT LINK reads the queue file as today, plus a **run step** written by the run service (NEW, a later
code PR). It sends nothing.

| Order state (existing) | Run step (NEW) | Orders tab shows |
|---|---|---|
| queued | none | `queued` (today: `queued: delivery not built yet`, until delivery is built) |
| in progress | gates | `in progress: train 6313 waiting for <gate>` |
| in progress | leg A | `in progress: train 6313 to the loading spot` |
| in progress / dispensing | loading | `dispensing 1 beer` (existing text) |
| in progress | leg B | `on the way: 1 beer on train 6313` |
| in progress | at delivery spot | `at the delivery spot: take your beer` |
| in progress | interrupted | `in progress: needs attention (<reason>)` |
| waiting for restock | leg C or parked | `waiting for restock` (existing) |
| delivered | none | `delivered` (existing) |

Times on the tab follow D-358 (`HH:MM UTC (HH:MM Vancouver, UTC-7)`). KITT LINK is not a safety device
(`CLAUDE.md:66`): nothing in the run reads its display.

## 9. Dependencies and build order

Each step is its own small PR, dry run first, approved by the owner at its head.

1. **Turnout IR foul sensors** (`G-turnout-clearance`, PR #193; TSSP4038 with TSAL6200, D-416) on the
   turnout controllers: one Arduino Mega 2560 per turnout, linked on CAN, for the test track (D-408;
   D-395, D-403). Each takes its DCC from its own district's track bus (D-412).
2. **Lined confirmation** (D-249) with the latch expiry (D-400).
3. **One BD20 per block** (D-213), commissioned, and the resistor wheelsets (D-385, D-386).
4. **B5/B6 shorts fixed and recorded** (D-323), if a spot or the loop uses the south straight.
5. **Stop-spot IRs** at the siding ends, as CSB1 inputs (section 6.1), and their commissioning step.
6. **Dispatcher store and service loop** (`docs/dispatch-design.md` section 10).
7. **Leg routes in the sketch** (section 4.1): sketch PR, then a reflash with a firmware backup.
8. **Bench and test-oval runs without a can:** legs one at a time, measure speeds, overrun and timeouts,
   then set the beam positions.
9. **Elevator Pi link and port owner** (USB, isolated, off by default; D-002, D-267) and the protocol
   change of 6.3.
10. **Run service in dry run**, then supervised with no beverage (`docs/SAFETY.md:64`), then with a can.
11. **KITT LINK run step** (read only).

This fits the owner's progressive test order (work list item F): one loco, no turnouts, then turnouts,
then block detection, then the beer train with loading, before any multi-train automation.

## 10. Owner questions

| # | Question | Options | Proposal | Blocks |
|---|---|---|---|---|
| DR1 (new) | Where are the loading spot, the delivery spot and the beer trains' parking siding on the test oval? | North bypass loads, south bypass unloads (Riley's drawing); both on the north side; other | Keep them as named parameters; note that D-323 bars the south straight today | Leg routes, map targets, beam positions |
| DR2 (new) | Is every delivery run a supervised live test (person present, checklist, `ON`, `GO`)? | Every run; once per session; never (unattended) | Every run, for now | The run service's gates |
| DR3 (new) | How does the stop-spot IR reach the CSB1? | (a) siding node with the per-beam test drives one CSB1 input, fail-to-stop; (b) receiver straight to a CSB1 input | (a) | Stop design, CSB1 pin plan |
| DR4 (new) | One can per trip (as the simulator does), or several cans per trip? | One; several (more cars or a larger car) | One, as the code does | Trip count per order, the can car |
| DR5 (new) | After `NOBEER`, may the run retry `GO` once on its own, or must a person always decide? | Auto retry once; person decides | Person decides | Failure handling |
| DR6 (new) | Run speed and creep speed for 6313 within step 24 | Bench values | Bench sets them; creep as low as reliably moves | Leg sequences |
| DR7 (new) | Unloading: typed `TAKEN` only, or add a can-present sensor at the delivery spot later? | Typed only; typed + sensor | Typed now; sensor when the unloader is designed | Section 6.4 |
| DR8 (new) | Should the elevator's "cart at bottom" contact also be a CSB1 input that every leg checks? | Yes; Pi gate only | Yes | Elevator board, sketch |
| DR9 (new) | Beer train 2 (3176) on delivery runs | Approve with a cap and direction after a recorded first test (like D-301); not yet | Not yet; 6313 only (M-01) | Second beer train |
| Phase 1 (no Q-id) | BOS-1 card taps as orders, and where the card-to-user list lives (`services/data/`, D-005) | | Not part of this doc | Order intake |

For riley316 (through Ron): the elevator protocol's `LOADED` restart text and GPIO link (6.3), and the
alignment tolerance the elevator needs (6.2). For the D-399 basis of design: this doc's legs, gates and
failures, the wall hatches as further interlocked stations on a leg.

## 11. Not verified

- No hardware was used. No run, speed, timing or stopping distance was measured; every (est.) value is
  for the bench to replace.
- The EX-RAIL leg sketch in 4.1 is described, not compiled. Whether `ATTIMEOUT` behaves as described on
  CommandStation-EX 5.6.6 on the CSB1 is to be checked on the bench.
- Which CSB1 inputs are free for stop-spot sensors is not checked.
- The elevator's travel time and the fridge dispenser are not designed or measured.

## 12. Decisions relied on

D-001, D-002, D-003, D-005, D-203, D-206, D-207, D-213, D-215, D-222, D-249, D-255, D-265, D-266,
D-267, D-287, D-294, D-301, D-307, D-312, D-315, D-317, D-323, D-358, D-395, D-399, D-400, D-403.
Added after review: D-228 (the CSB1 is the only authority; Q-042), D-385 and D-386 (resistor wheelsets;
Q-103), D-408 (one Mega 2560 per turnout on CAN), D-409 and D-410 (siding RFID on the turnout Megas),
D-412 (DCC from each controller's own district bus), D-413 (a turnout fouled while moving stops where
it is), D-416 (TSSP4038 with TSAL6200).
Mom-era: M-01, M-09, M-11.
