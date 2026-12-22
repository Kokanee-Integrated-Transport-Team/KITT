# Delivery system basis of design, order to pickup (paper only)

Owner work list item I (`coordination:handoff/owner-work-list-2026-12-20.md:73`), asked for in issue #190
(riley316) and decided as D-399 (`coordination:decisions.md:196`). Phase 5 has started (D-487,
`decisions.md:284`). Written by Bassam for Ron's review; not committed by the writer.

Paper only. Nothing here is bought, built, wired, flashed or powered. The power ban stands (D-215 as
amended by D-451, `decisions.md:85`, `:248`), and live laps with locomotives stay refused (D-302, D-323,
D-481). No decision is made here: this document gives facts and options. Times are UTC (D-358).

Sources read (branch heads at the time of writing): `main` `3aeddf1`, `coordination` `05fa58d`
(decisions.md and questions.md line numbers are from this read), `feature/bos-1` `681375a` (PR #189),
`member/riley316/beer-elevator` `a6d956c` (PR #160), issues #172, #173 and #190 with their comments.
"(est.)" marks a number that is an estimate in its source. "inferred" marks a statement drawn from the
sources but not written in any of them.

## 1. Summary

The delivery system takes one order from a card tap at the BOS-1 order station, releases one can from
the fridge onto the beer elevator's cart, lifts it to the train, runs the beer train on short EX-RAIL legs
to an unloading station, transfers the can to a wall lift that lowers it to pickup height, and returns the
train to parking (#190 body, "Delivery path"; `main:docs/beer-delivery-runs.md:84-96`). The CSB1 stays the
only authority for track power and motion (D-001, D-228); the Pi only decides whether to start the next
leg after the step before is confirmed by a sensor or a person, and with the Pi offline a leg runs to its
stop and nothing more starts (`beer-delivery-runs.md:21-26`). Every station is a Pi-commanded device on its
own supply with a USB-only, wired link to the Pi (D-267, D-344, D-242). The track run is designed on
paper (#196, merged as D-455); the fridge (D-437) and the unloader with its lift (D-426, D-480) are approved
for detailed design; the elevator board Rev H is approved as noted (D-333); BOS-1 is approved as a design,
not ordered (D-311). The two wellness room wall hatches are not designed anywhere; this document sets
their requirements and options (section 6). The main open items are where the stations sit (no floor plan
yet), how each station's "safe for the train" state reaches the train (through the Pi, D-425, or also as
a CSB1 input, DR3 and DR8), and the hatch interlock and power-loss state.

| Station | What it does | Interlock with the train | Power | Status |
|---|---|---|---|---|
| BOS-1 order station | Reads a 13.56 MHz card (PN532 V3) and sends `TAP <id> <uid>` to the Pi; LED ring shows accepted, queued, refused, delivered (`feature/bos-1:firmware/bos1/BOS1_PROTOCOL.md:19-41`) | None directly; it only places an order. The Pi answers `OK`, `QUEUED`, `NO`, `DONE`, `CANCEL` | Perfboard: own 5 V supply (`feature/bos-1:hardware/bos1/README.md:22`). Board v1 as drawn takes the Pi's USB 5 V, not allowed on the layout (D-311, D-242) | Design approved, order not placed (D-311); PR #189 open; not tested with the Pi (`README.md:8`) |
| Fridge and can release | Holds about 24 cans; a barrel on a NEMA 17 releases one can per cycle onto the elevator cart (#172 body; comment 2026-12-20 21:53) | None to the train. Feeds the elevator only after `GO` and `STATE ARMED` (`PI_PROTOCOL.md:59-61`) | Compressor loop from a donor unit on mains (D-377); stepper and sensors on a controller not yet chosen (#172 Q6); outlet and GFCI arrangement open (Q-129) | Detailed design approved with a thermistor range fault, compressor minimum off time and door interlock (D-437) |
| Beer elevator (loading) | Lifts the can from the fridge outlet to the train and places it on the can car; reports `LOADED`, then `STATE BOTTOM` (`PI_PROTOCOL.md:28-40`) | Train held at the loading spot until `STATE BOTTOM` follows `LOADED` (D-265, D-294; `beer-delivery-runs.md:35`). Proposed CSB1 input "cart at bottom" (DR8) | Rev H board on its own 24 V supply on J1, fuse F1 3 A; local STOP on J6, wired closed to run (`beer-elevator:.../revH/README.md:17-30`) | Rev H approved as noted (D-333); firmware stop on missed heartbeat or USB loss not written; no motor run until it is (`revH/README.md:84-86`) |
| Beer train and its legs | 6313 runs leg A (to load), leg B (to unload), leg C (to park); EX-RAIL drives and stops; far siding-end IR is the proposed stop authority (`beer-delivery-runs.md:27-33`) | Arrival check (IR, BD20, RFID, speed 0) before any station acts (`beer-delivery-runs.md:101-116`); every block known EMPTY, every turnout lined (section 5 of #196) | Track power from the CSB1 and boosters; USB isolators CSB1 to Pi and Pi to Mega (D-327); GFCI for the full layout (D-451) | Designed on paper (#196, D-455); 6313 only, test oval only, forward only, step 24 or below (M-01); no live laps (D-302, D-323, D-481) |
| Unloader (train to wall) | Two plates close on the can, lift it off the car and roll it over the wall-side plate into the gondola (#173, comment 2026-12-22 00:07) | Pusher or plates move only after the Pi confirms the train stopped, and are retracted and locked out otherwise; Pi holds the next leg until the train-release sensor reads clear (D-425). Train controller side not designed (D-481) | Two Rev H boards (pusher and lift) linked through J5 (#173 comment 2026-12-21 01:20, point 3; Ron's reply 01:41); 24 V supply held for design review (D-426, D-427) | Detailed design approved (D-426); parts may be ordered (D-480); pinch hazard to-do (D-482, card `R-unloader-pinch`) |
| Wall lift (gondola) to pickup | Lowers the can about 1.35 m from rail height (2.40 m) to pickup at about 1.05 m on a C-beam and T8 lead screw (#173 body, steps 5 and 6) | None to the train directly (inferred: it only receives a can after the unloader cycle). Hand-clear sensor S6 gating descent is an open question (#173 Ron's comment 2026-12-21 05:25, point 4) | Rev H board (second of the two), NEMA 17; 24 V supply held (D-426) | Mechanical parts approved for purchase (D-426, D-427); sensors, supply, wall fixings, guard held (D-427) |
| Pickup point | A person lifts the can out through an opening in a clear guard at about 1.06 m (#173 body, step 6) | `#196` today: a person types `TAKEN`; the train waits with no timeout, and KITT LINK shows "waiting for pickup" after about 10 min (est.) (`beer-delivery-runs.md:93`, section 6.4) | None of its own (inferred) | Typed `TAKEN` in #196; can-present sensor open (DR7); light and sensor towers in the #173 BOM (D-480) |
| Wellness room wall hatches (2) | Close the two wall openings where the track passes through, and open for a train (#190) | Required: "proof of OPEN and CLOSED, interlocked like a turnout" (owner work list item I); "a train does not enter the block before OPEN is proven and the hatch does not close on a train" (#190). Inferred from D-249 and D-400: the OPEN proof must also be fresh, and the hatch never closes on an occupied path | Not designed | Not designed; requirements only (section 6); wall rating known to the owner (D-399 note, `decisions.md:196`) |
| Track lift | A lift section whose relay in series with the CSB1 output closes only at LOCKED_TOP (D-257) | Relay in series; open on fault or unknown (D-257) | Own supply (inferred from `main:docs/full-size-layout.md:355-356`, isolatable lift circuits) | Controller on `main` fails unsafe; no firmware or wiring passes Ron's check until fixed (D-435). Its place on the delivery path is not shown in any source |

## 2. Scope

In scope: one beer order from the card tap to the person lifting the can out, on the test oval first and
then the full layout, with every station, its interlock with the train, its power and its tests (#190,
"Suggested contents" 1 to 8).

Out of scope here: the turnout node design (D-395, D-408; work list items D and J), the RFID reader
evaluation (D-410, item A), the communications step of Phase 5 (D-487), Cirkitt (item E), and any code.
Rules from those areas are cited where a station depends on them.

## 3. Delivery path, step by step

The path from #190 is: order (BOS-1), fridge release, elevator, train loading, route, unloading station,
lift to pickup height, pickup. The run steps from #196 (`beer-delivery-runs.md:84-96`) map onto it as
below.

| # | Step | Station | Confirmed by | Source |
|---|---|---|---|---|
| 1 | Card tapped; Pi answers within 4 s with `OK`, `QUEUED` or `NO` | BOS-1 | `TAP`, then the Pi's reply; no reply in 4 s: red flashes, tap forgotten | `BOS1_PROTOCOL.md:21`, `:42` |
| 2 | Order written to the queue | Pi (`beer_orders.py`) | Queue file and log | `beer-delivery-runs.md:84` |
| 3 | Beer train picked (special guests first, then first come) | Pi run service | Order `in progress` with a train set | `beer-delivery-runs.md:85`; D-312 |
| 4 | Pre-run gates | Pi run service | Dispatcher live, power known ON, blocks EMPTY, turnouts lined, elevator `STATE BOTTOM` with heartbeat, fridge not known empty | `beer-delivery-runs.md:86` |
| 5 | Leg A to the loading spot | Train | Arrival check | `beer-delivery-runs.md:87`, `:101-116` |
| 6 | Elevator armed (`GO`), fridge releases one can onto the cart | Elevator, fridge | `ACK GO`, `STATE ARMED`, then `BEER 1`, `STATE UP` | `beer-delivery-runs.md:88-89`; `PI_PROTOCOL.md:59-61` |
| 7 | Can placed on the can car; cart back down | Elevator | `LOADED`, then `DONE <n>` and `STATE BOTTOM` | `beer-delivery-runs.md:90-91` |
| 8 | Leg B to the unloading spot, through the wellness room hatches if the route passes them | Train, hatches | Arrival check; hatch OPEN proven before entry (section 6) | `beer-delivery-runs.md:92`; #190 |
| 9 | Can moved from the car to the gondola; train released | Unloader | Train stopped confirmed by the Pi before the plates move; release sensor clear before the next leg | D-425; #173 |
| 10 | Gondola lowers to pickup; person lifts the can out | Wall lift, pickup | Can in basket, basket bottom, basket empty and hand clear (#173 body, "Sensors as drawn") | #173 |
| 11 | Order updated; BOS-1 told `DONE <id>` | Pi | Queue write; ring back to blue | `beer-delivery-runs.md:94`; `BOS1_PROTOCOL.md:35` |
| 12 | More beers: back to step 4 (one can per trip, DR4); otherwise leg C to parking | Train | Arrival check at `PARK_SPOT` | `beer-delivery-runs.md:95-96` |

Two facts to reconcile (no decision here):

1. #196 says no lift or unloader is being designed and has a person type `TAKEN` at the delivery spot
   (`beer-delivery-runs.md:26-27`, section 6.4). Since then the unloader and lift are approved for
   detailed design and ordering (D-426, D-480). Steps 9 and 10 above follow #173; step 9 of #196 (typed
   `TAKEN`) remains the method until the unloader is built and commissioned (inferred). Owner question 10.
2. On `CANCEL` the BOS-1 ring shows two red flashes for an accepted order that could not be delivered
   (`NOBEER`, elevator fault) (`BOS1_PROTOCOL.md:36`). #196 keeps such an order `in progress` and holds
   for a person (`beer-delivery-runs.md:89`, section 7). When the Pi sends `CANCEL` to BOS-1 for a held
   order is not stated in either source.

## 4. Route through the building

What the sources give:

1. Rail top about 2.40 m above the floor; pickup height about 1.05 m (#173 body, "Given").
2. Track centre about 183 mm from the wall face at the unloading station in the first concept (#173 body),
   193 mm in the BOM design with gaps of 2.5 mm to the gondola and 3.3 mm to the tower legs, and "about
   205 mm would ease this" (#173 comment 2026-12-22 00:07, open points). The present offset is not known.
   A shelf notch of about 170 x 133 mm is needed for the lift (#173 body).
3. The fridge sits in a gap of about 300 mm between the wall and the elevator; box about 285 deep x 246
   wide x 1018 high, 1268 with the cooling unit (#172 comment 2026-12-20 21:53).
4. The track passes through the wellness room walls, in and out (#190). Wall: 3-5/8 in steel stud with
   1/2 in gypsum each side (Q-117, `coordination:questions.md:47`). The owner stated the wall rating is
   known and no separate rating check is needed (`decisions.md:196`, D-399 note). The rating itself is not
   written in any source read.
5. Clearance outline used by the unloader design: 45 x 80 mm, assumed, not measured (#173 BOM open points).
   The hatch opening size depends on it (#190).
6. No floor plan, track plan or outlet list has arrived (`main:docs/full-size-layout.md:15`, `:32-42`). The
   fixed station positions (fridge and dispense point, elevator and lift, ordering station, enclosure,
   parking siding) are owner items from the floor plan (`full-size-layout.md:38-39`, `:358-371`).
7. On the test oval, the loading, delivery and parking spots are parameters (DR1,
   `beer-delivery-runs.md:334`). Riley's drawing assumes the north bypass loads and the south bypass
   unloads; D-323 bars the south straight today (`beer-delivery-runs.md:71-74`).

Not covered by any source: curve and grade limits on the full route, the order of rooms along the route,
and where the wellness room sits relative to the loading and unloading stations. These wait on the floor
plan.

## 5. Stations

### 5.1 BOS-1 order station (PR #189)

- Hardware: Waveshare ESP32-S3-Zero, red PN532 V3 on SPI, 24-LED ring (`hardware/bos1/README.md:16-20`).
  The full layout uses the same reader type (D-446).
- Link: 3-wire serial at 9600 baud to a 3.3 V USB-to-serial adapter on the Pi; "do not connect the
  adapter's 5 V or 3.3 V pin: the station has its own power" (`BOS1_PROTOCOL.md:3`, `:11`). This fits
  D-267 (USB only). Whether this link has a USB isolator is not stated (D-267 says each Pi USB link is
  behind a USB isolator under Q-011; D-327 names only CSB1 to Pi and Pi to Mega).
- States and faults: the Pi must send a line every 3.5 s or the station shows offline and ignores taps;
  `READER FAULT` with a retry every 5 s (`BOS1_PROTOCOL.md:13`, `:20`).
- Open: board v1 powers from the Pi's USB-C and links over USB serial while `main.py` uses GP7/GP8
  (`README.md:41-43`); D-311 requires its own supply before layout use. Buzzer code and level shifter
  (`README.md:44-46`). Where the card-to-user list lives (#196 "Phase 1" row, `beer-delivery-runs.md:343`;
  D-005: `services/data/` never in git). The full-size plan also names the KITT webapp on a screen, wired
  or over Wi-Fi, as the ordering station (paraphrased) (`full-size-layout.md:368-369`); D-344's no-wireless rule
  covers the elevator, fridge and lift (`decisions.md:141`).

### 5.2 Fridge and can release (#172)

- Barrel release on a NEMA 17, one can per cycle, HOME and LOAD lever switches on a cam; motor and switches
  outside the cold box (#172 body; comment 2026-12-20 22:49).
- Sensors and outputs listed: HOME, LOAD, door switch, can waiting at the barrel, box temperature,
  compressor on/off; optional low stock and outlet door shut (#172 comment 2026-12-20 22:49).
- Conditions (D-437, `decisions.md:234`): the elevator's conditions (D-265, D-267, D-287, D-294, D-333),
  the D-377 statement of mains and refrigerant handling before any build, a thermistor range fault
  (compressor off until a person clears it), a compressor minimum off time after every stop and board
  start, and a door interlock.
- Known problem: return-stroke torque may exceed the motor's holding torque with 2 or more cans, est.
  (#172 body, "Known problem"; full box 0.92 N.m against 0.59 N.m, comment 21:53).
- Open: controller and its link to the Pi (#172 Q6); can count; outlet flap sticking; Q-129 (GFCI and
  outlet for the compressor relay box, `questions.md:35`, not yet answered).

### 5.3 Beer elevator (Rev H, PR #160; firmware on `feature/bos-1`)

- Sensors: bottom limit, beer on cart, top limit, beer on train (`feature/bos-1:firmware/beer_elevator/README.md:14`).
- States: `HOMING`, `BOTTOM`, `ARMED`, `UP`, `TOP`, `DOWN`, `STOPPED`, `FAULT`; `NOBEER` after 30 s
  without a can; `FAULT` if the can is not on the train within 10 s (`PI_PROTOCOL.md:28-38`, `:68`).
- Link: J5 through the ISO7742DWR to a USB-to-serial adapter; the Zero's USB-C is bench only
  (`revH/README.md:36-37`; D-333).
- Conflicts with decided rules, on `feature/bos-1` (already listed in #196 section 6.3): the protocol
  says "Restart the train" on `LOADED` (`PI_PROTOCOL.md:36`), against D-265 and D-294 (hold until
  `BOTTOM`); and it shows the GPIO UART and GPIO17 STOP wire (`PI_PROTOCOL.md:8-21`), against D-267.
  These are for riley316 through Ron.
- Open: alignment tolerance the elevator needs at the can car (`beer-delivery-runs.md:236`); the
  elevator's travel time (`beer-delivery-runs.md:91`, est. 15 s); DR5 and DR8.

### 5.4 Beer train and its legs (#196)

- One EX-RAIL route per leg, reserving blocks with `IFRESERVE`, requiring lined confirmation (D-249,
  latch expiry D-400), ending stopped (`beer-delivery-runs.md` section 4).
- Stop: creep at the near siding-end IR, stop at the far one, `ATTIMEOUT` backstop (CANDIDATE,
  `beer-delivery-runs.md:30-33`); how the IR reaches the CSB1 is DR3.
- Arrival check: far IR FOULED, BD20 OCCUPIED and fresh (D-213), RFID read of the train's tag, speed 0,
  no unexpected block occupied; any miss is HOLD and alert (`beer-delivery-runs.md:101-116`).
- Limits: 6313 only, test oval, forward, step 24 or below (M-01); 3176 needs approval (DR9).
- Stopping tolerance: the unloader needs about +/-8 mm along the track (#173 body, "Numbers"); the
  elevator's tolerance is not recorded (`beer-delivery-runs.md:236`).

### 5.5 Unloader (#173)

- Design history: pusher bar (first concept), layout G rack and pinion (2026-12-21 02:40), then the
  two-plate lifter above the board in the BOM (2026-12-22 00:07). D-425's text names the pusher; D-482
  names the plates.
- Sensors as first drawn: car in position, can on car, can in basket, basket top and bottom limits, basket
  empty and hand clear, pusher home (#173 body). Proposed split: one Rev H board for the unloader and one
  for the lift, each linked to the Pi (#173 comment 2026-12-21 01:20, point 3).
- Interlock decided (D-425, `decisions.md:222`): the train-release sensor (S7) and other interlocks go
  through the Pi over J5, not straight to the CSB1; the Pi holds the train by not starting the next leg
  until S7 reads clear; the mechanism moves only after the Pi confirms the train stopped, and is retracted
  and locked out whenever it has not, because a train driven from the CSB1 console bypasses the Pi.
- riley316 proposed a hard-wired backup: the HOME switch's second contact in the station block's track
  feed (#173 comment 01:20, point 2). Ron's reply: cutting the block makes its BD20 read clear with the
  train still there; suggested instead a "not home" input to the CSB1 or the station node that holds the
  station signal at stop (#173 comment 2026-12-21 01:41). Not decided.
- Safety points asked of riley316 (#173 comment 2026-12-21 05:25): local stop and link-loss behaviour;
  fail-safe wiring of limits and S7; the Pi-confirmed extend; S6 hand clear gating; the power-off hold
  test. Pinch hazard: plates close at up to 48 N, unguarded; release, not only power cut (D-482).
- D-481: no live lap testing with locomotives until the train controller's side of this interlock is
  developed.

### 5.6 Wall lift (gondola) and pickup (#173)

- C-beam with T8 lead screw, NEMA 17; travel about 38 s each way at 36 mm/s; full cycle about 92 s; can
  in reach about 46 s after the train stops (all est., #173 body).
- The lead screw is not self-locking; power-off hold relies on detent torque, not verified (#173 body,
  risk 5); Ron asked for the power-off hold test and a 4 mm lead fallback (#173 comment 05:25, point 5).
- Basket returns when a sensor reads it empty and the hand clear (#173 body, step 6).
- Light and sensor towers (IR break-beam pairs) at the top and at pickup (#173 BOM section 3; D-480).

### 5.7 Track lift (#105)

D-257 allows its relay in series with the CSB1 output, closed only at LOCKED_TOP, open on fault or
unknown. D-435 brings its purchases under D-344 and records that its controller on `main` fails unsafe.
No source places the track lift on the delivery route. Owner question 19.

## 6. Wellness room wall hatches (not designed)

### 6.1 Requirements from the sources

1. Two hatches, one per wall, where the track passes in and out of the wellness room; each closes its
   opening for privacy and sound and lifts when a train comes (#190).
2. Each needs a motor, proof of OPEN and proof of CLOSED, and an interlock so a train does not enter the
   block before OPEN is proven and the hatch does not close on a train; state on power loss and on a fault
   to be decided (#190).
3. Owner work list item I: "proof of OPEN and CLOSED, interlocked like a turnout"
   (`owner-work-list-2026-12-20.md:73`). Inferred from D-249 and D-400, not in item I or #190: the OPEN proof
   must be fresh, and the hatch never closes on an occupied path.
4. Wall rating: known per the owner (D-399 note); not written down (section 4, item 4).
5. Open in #190: hole size (set by the clearance outline with a can), one board for both hatches or one
   each, and how the dispatcher treats a hatch (riley316 suggests "like a signal or a turnout that must
   prove its position").

### 6.2 Rules that apply by analogy (inferred unless a decision names hatches)

The turnout rules are the nearest decided pattern; none of them names a hatch.

| Turnout rule | Hatch equivalent (inferred) |
|---|---|
| Points proven by two end-of-travel contacts; lined only when sensed and fresh (D-395) | OPEN proven by an OPEN contact and not CLOSED; position UNKNOWN between them or when stale |
| Unknown counts as fouled or occupied (D-001) | Hatch not proven OPEN counts as closed; its block is not entered |
| EX-RAIL moves a train through a turnout only after a positive lined confirmation; no confirmation means the train waits (D-249), with a latch that expires on its own (D-400) | A leg through a hatch block needs a positive OPEN confirmation that expires |
| Commands start on the CSB1; no node or Pi service moves a turnout on its own (D-228) | Option: the hatch is commanded from the CSB1 like a turnout. Other option: Pi-commanded like the unloader (D-425). Not decided |
| Foul beams, 38 kHz modulated, broken wire reads FOULED (D-416) | A beam across each opening to see an obstruction or a train in the opening |
| Fouled while moving: stop where it is, UNKNOWN, no automatic resume (D-413) | An obstruction while closing stops the hatch; whether it then stops or reopens is open (owner question 13) |
| Pinch: release, not only power cut (D-482, unloader) | A closing hatch on a hand or a car needs the same evaluation (inferred) |

### 6.3 Interlock with the train: options

| Option | How OPEN reaches the train | With the Pi offline | Source of the pattern |
|---|---|---|---|
| A. Through the Pi | Hatch board reports to the Pi over USB; the Pi does not start a leg through the hatch until OPEN is proven and fresh, and refuses CLOSE while the path is occupied or unknown | No new leg starts (the leg design); a train driven from the CSB1 console is not stopped by the hatch | D-425, `beer-delivery-runs.md:21-26` |
| B. CSB1 input per hatch | The hatch's OPEN contact (wired so a broken wire reads "not open") drives a CSB1 input; each leg through the hatch refuses to start or stops before the hatch block unless it reads OPEN | Works without the Pi; also covers console-started routes | DR3 option (a), DR8 (`beer-delivery-runs.md:253`) |
| C. Both | A for the run logic, B as the hard hold | As B | inferred |

For "never closes on an occupied path", the inputs available are the hatch block's BD20 (fresh,
commissioned, unknown = occupied, D-001, D-213), the opening beam (section 6.2), and the run step (no
close while a leg through the hatch is reserved). Which of these gate the close command is owner
question 14.

The block before each hatch must leave stopping room if OPEN is lost before the train reaches it
(inferred, from the stopping distance terms in `beer-delivery-runs.md` section 6.2).

### 6.4 Power-loss and fault state: options

1. Stays where it is (lead screw or worm, not back-drivable): an open hatch stays open, a closed one stays
   closed. A train already committed meets the state it last proved.
2. Opens by spring or weight on power loss: the train path is never blocked by a dead hatch; privacy and
   sound are lost until power returns.
3. Closes by spring or weight on power loss: privacy kept; a train in or near the opening can be struck.
   This conflicts with item 3 of 6.1 unless the close is prevented mechanically while a train is present
   (inferred).

In every option the hatch reads UNKNOWN until both contacts are read fresh after power returns, and no
leg through it starts until a person or the run confirms OPEN (inferred from D-001 and D-395).

### 6.5 Hardware: options from the sources

- A Rev H board per hatch or one for both: own 24 V supply, J5 isolated link, local STOP (D-333; the
  unloader pattern, #173).
- A turnout-style controller on CAN (D-408 Megas or D-395 nodes), commanded from the CSB1 (D-228),
  reporting on CAN to the listen-only gateway (D-400).
- One board for both hatches or one each is open (#190).

## 7. Interlocks between stations and the train

| Pair | Interlock | Decided or open | Source |
|---|---|---|---|
| BOS-1 and Pi | Taps ignored when the Pi heartbeat is missing; tap forgotten after 4 s without a reply | In the firmware on `feature/bos-1` (not reviewed as a decision) | `BOS1_PROTOCOL.md:13`, `:42` |
| Fridge and elevator | Fridge releases a can only after the elevator is `ARMED` (Pi-sequenced) | Protocol text; fridge controller not designed | `PI_PROTOCOL.md:59-61`; #172 |
| Fridge door | Door interlock required | Decided as a condition (D-437) | `decisions.md:234` |
| Elevator and train | Train held at the loading spot until `STATE BOTTOM` follows `LOADED`; `GO` only after the arrival check | Decided (D-265, D-294); protocol text to change | `beer-delivery-runs.md:241-256` |
| Elevator and CSB1 | "Cart at bottom" as a CSB1 input that every leg checks | Open (DR8) | `beer-delivery-runs.md:253` |
| Elevator STOP | Local STOP wired closed to run; stop on missed heartbeat or USB loss | Decided (D-267, D-287); firmware not written | `revH/README.md:17`, `:84-86` |
| Unloader and train | Mechanism moves only after the Pi confirms the train stopped; locked out otherwise; next leg held until S7 reads clear | Decided (D-425); train controller side not designed (D-481) | `decisions.md:222`, `:278` |
| Unloader hard backup | HOME contact in the block feed (riley316) or a CSB1 or station node input (Ron's suggestion) | Open | #173 comments 01:20 and 01:41 |
| Wall lift and person | Descent past the opening and power-up homing gated by S6 hand clear | Open (asked of riley316) | #173 comment 05:25, point 4 |
| Hatch and train | OPEN proven and fresh before entry; no close on an occupied path | Required (item I); method open (section 6) | #190 |
| Track lift and train | Relay in series, closed only at LOCKED_TOP | Decided (D-257); controller fails unsafe today (D-435) | `decisions.md:112`, `:232` |
| Turnouts on every leg | IR CLEAR and lined confirmed | Decided (D-001, D-249, D-400, D-413, D-416) | `beer-delivery-runs.md` section 5 |
| Any sensor disagreement | STOP or HOLD and alert | Decided (D-001) | `decisions.md:23` |

## 8. Power

| Station | Supply | Pi link | Isolation and stop | Source |
|---|---|---|---|---|
| BOS-1 | Own 5 V (perfboard); board v1 must get its own supply before layout use | USB-to-serial adapter, 3.3 V, adapter power pins not connected | Isolator on this link not stated | `README.md:22`, `:41-42`; `BOS1_PROTOCOL.md:3`, `:11`; D-311 |
| Fridge | Mains compressor loop with a relay box; logic supply not stated | Controller not chosen | Outlet and GFCI open (Q-129); no power from the Pi, USB only, no wireless (D-344) | D-377, D-437, #172 |
| Elevator | Own 24 V on J1, F1 3 A, 5 V buck for logic; J2 motor supply switch | J5, ISO7742DWR, USB-to-serial adapter | Local STOP on J6; USB-only mode for bench programming only | `revH/README.md:11-39`; D-333 |
| Unloader and wall lift | Two Rev H boards; 24 V supply held (D-426 gives no release condition) | J5 on each | As the elevator (D-426 conditions) | D-426, D-427; #173 |
| Track and train | CSB1 and boosters on the switched power bar | CSB1 to Pi USB isolator | Feeders unplugged before cleaning and before mains tools touch the track (D-327, D-436); GFCI for the full layout (D-451) | `decisions.md:292`, `:233`, `:248` |
| Turnout controllers | 12 V supply, about 48 W worst case for 4 nodes against a 40 W supply (under evaluation) | CAN, listen-only gateway | D-412 DCC from each district; D-400 | `owner-work-list-2026-12-20.md:75` (item J) |
| Hatches | Not designed | Not designed | Not designed | #190 |
| All Arduinos and boards | Own supply each; USB for data only | | | D-242 |

Full layout: lift and elevator supplies each get their own switch, separate from track supplies
(`full-size-layout.md:355-356`); the fridge preferably on a circuit away from the track and electronics
supplies (`full-size-layout.md:347-348`). Power returns when the USB isolators are procured (D-451).

## 9. Decided

D-001 (unknown is occupied, CSB1 sole authority), D-002 (one owner per port), D-005, D-215 and D-451
(power ban and its condition), D-228 (CSB1 the only authority with CAN nodes), D-242 (own supply per board),
D-249 and D-400 (lined confirmation and latch expiry), D-257 (track lift relay), D-264 (bench supply only),
D-265 and D-294 (elevator conditions, train held until BOTTOM), D-266, D-267 and D-287 (USB only, isolated
UART, local STOP), D-302, D-323 and D-481 (live laps refused), D-311 (BOS-1 design yes, order not yet),
D-312 (beer priority only on an open order), D-327 (isolators, feeder unplug), D-333 (Rev H as noted),
D-344 and D-435 (purchase scope for elevator, fridge and both lifts: no Pi power, USB only, no wireless),
D-377 (donor compressor), D-395, D-397, D-408, D-409, D-410, D-412, D-413, D-416 (turnout and reader rules
that legs depend on), D-399 (this document; wall rating known), D-425 (unloader interlock through the Pi),
D-426 and D-427 (unloader detailed design, lift parts), D-436 (feeders unplugged for mains tools), D-437
(fridge detailed design), D-446 (BOS-type reader for the full layout), D-455 (#196 merged), D-480 (unloader
order), D-482 (pinch to-do), D-487 (Phase 5 started, paper only).

## 10. Open

- DR1 to DR9 (`beer-delivery-runs.md:334-342`): spots, supervision, stop IR path, cans per trip, `NOBEER`
  retry, speeds, unloading confirmation, cart-at-bottom input, second beer train.
- Q-129 (fridge outlet and GFCI), Q-044 (hut and lift bus, deferred to after Phase 5).
- Hatches: everything in section 6.
- BOS-1: board v1 power and link, card-to-user list, ordering screen (section 5.1).
- Fridge: controller, can count, return-stroke torque (section 5.2).
- Elevator: protocol text and GPIO link, alignment tolerance, travel time, firmware stop (section 5.3).
- Unloader: hard backup path, train controller side (D-481), pinch (D-482), power-off hold, S6 (section 5.5).
- Route: floor plan, clearance outline, track offset at the unloader, station positions (section 4).
- `R-unloader-pinch` task (D-482).

## 11. Test order

Each stage starts only when the one before is recorded as passed. Every live step waits on D-215 as
amended by D-451; every lap or run with a locomotive waits on D-302, D-323 and D-481.

### 11.1 Bench (each station alone, own bench supply, D-264)

1. BOS-1: tap, every ring state through `TEST <state>`, offline on missing heartbeat, `READER FAULT`
   (`BOS1_PROTOCOL.md`).
2. Fridge: 1 can, then 2, then 3 (#172 test plan); thermistor range fault, minimum off time, door
   interlock (D-437).
3. Elevator: the firmware stop on missed heartbeat and USB loss before any motor run (`revH/README.md:86`);
   local STOP; `NOBEER` and `FAULT` timeouts.
4. Unloader: car tipping and finger clearance on the bench jig (#173); pinch release (D-482); power-off
   hold of the lift (#173 comment 05:25); S6 hand clear.
5. Hatch (once designed): OPEN and CLOSED proof, broken wire on each contact, stale reading, obstruction
   in the opening while closing, power loss in each position (section 6).
6. Stop-spot IR and creep: overrun, delays, coast (`beer-delivery-runs.md` section 6.2).
7. Bench pairs (inferred): fridge to elevator cart; elevator to a parked can car (alignment tolerance);
   unloader to a can car placed at +/-8 mm.

### 11.2 Test oval (after power returns and the lap gates are met)

Per `beer-delivery-runs.md:307-328` and work list item F: one loco with no turnouts, then turnouts with
lined confirmation, then block detection, then the beer train with legs one at a time and no can
(measure speeds, overrun, timeouts, set beam positions), then the elevator with its USB link, then the
run service in dry run, then supervised with no beverage (`docs/SAFETY.md:64` as cited in #196), then
with a can. The unloader and a hatch stand-in join the oval only if the owner places them there (owner
questions 1 and 15).

### 11.3 Full layout (after the floor plan and GFCI, D-451)

1. Route built and the clearance outline measured with a can on the car.
2. Wall openings cut only after the wall rating is recorded (owner question 11); hatches commissioned at
   each wall (OPEN, CLOSED, obstruction, power loss) before any train passes.
3. Each station commissioned in place: BOS-1, fridge, elevator, unloader, wall lift.
4. Full order-to-pickup dry run with no beverage, supervised; then with a can.

## Questions for the owner

Candidate cards for Ron. DR1 to DR9 are from #196 and are to be put with this document (work list item I).

1. DR1: where are the loading spot, delivery spot and parking siding on the test oval? Options: north
   bypass loads and south bypass unloads (Riley's drawing; D-323 bars the south straight today); both on
   the north side; other.
2. DR2: is every delivery run a supervised live test? Options: every run; once per session; never.
3. DR3: how does the stop-spot IR reach the CSB1? Options: (a) siding node with the per-beam test, fail to
   stop; (b) receiver straight to a CSB1 input.
4. DR4: one can per trip, or several? Options: one; several (more cars or a larger car).
5. DR5: after `NOBEER`, may the run retry `GO` once on its own? Options: auto retry once; a person decides.
6. DR6: run and creep speeds for 6313 within step 24. Options: bench values.
7. DR7: unloading confirmation. Options: typed `TAKEN` only; typed plus a can-present sensor.
8. DR8: should the elevator's "cart at bottom" contact also be a CSB1 input every leg checks? Options:
   yes; Pi gate only.
9. DR9: beer train 2 (3176) on delivery runs. Options: approve with a cap and direction after a recorded
   first test; not yet.
10. Unloading at the first runs: #196 uses typed `TAKEN`; the unloader is now approved for detailed design
    (D-426). Options: typed `TAKEN` until the unloader is commissioned; unloader from the first run.
11. Wall rating: what is the wellness room wall's rating, so it can be written into this document before
    any opening is cut? Options: no rating; sound rating only; fire-resistance rating (state it).
12. Hatch interlock path to the train. Options: A through the Pi (as D-425); B a CSB1 input per hatch;
    C both.
13. Hatch obstruction while closing. Options: stop where it is (as D-413); stop and reopen.
14. What gates a hatch CLOSE? Options: hatch block BD20 clear and fresh; opening beam clear; no leg
    reserved through it; all three.
15. Hatch power-loss state. Options: stays where it is; opens by spring or weight; closes by spring or
    weight.
16. Hatch command source. Options: the CSB1, like a turnout (D-228); the Pi, like the unloader (D-425).
17. Hatch boards. Options: one board for both hatches; one per hatch; Rev H pattern or turnout
    controller pattern.
18. Hatch stand-in on the test oval before the full layout? Options: yes, at one block; no, full layout
    only.
19. Is the track lift (D-257) on the delivery route? Options: yes, as an interlocked station; no.
20. Unloader hard backup (beyond D-425). Options: none, Pi only; "not home" input to the CSB1 or station
    node (Ron's #173 suggestion); HOME contact in the block feed (riley316; Ron noted the BD20 then reads
    clear).
21. BOS-1 on the layout. Options: perfboard with own 5 V and the USB-to-serial link; board v1.2 with its
    own supply. And: a USB isolator on its Pi link, yes or no.
22. Ordering point at full size. Options: BOS-1 card station only; webapp on a screen only; both. If a
    screen: wired only, or Wi-Fi allowed (D-344 covers elevator, fridge and lift only).
23. Where does the BOS-1 card-to-user list live? Options: `services/data/` on the Pi (D-005); other.
24. Fridge controller. Options: a Rev H board as the elevator (D-333); another board (riley316 to propose).
25. Floor plan: when can the floor plan, outlet list and station positions be given
    (`full-size-layout.md:32-42`)? The route, hatch positions and test order 11.3 wait on it.

## Not yet covered

- The clearance outline, curve and grade limits, and track height along the full route (no floor plan).
- The detailed station state machines and fault actions for the fridge, unloader and lift (riley316's
  sheets are images on #173 and were not read here).
- #159 (order list) and #153 (Rev H thread) comments were not read.
- The communications step of Phase 5 (D-487) and the turnout node power evaluation (item J), which
  affect sections 6.5 and 8.

## Checker's findings (Bassam, 2026-12-22)

Adversarial check of the load-bearing claims against the sources at the heads the document names (`main` `3aeddf1`, `coordination` `05fa58d`, `feature/bos-1` `681375a`, `member/riley316/beer-elevator` `a6d956c`) and issues #173 and #190. Not checked: #172 comments, the #173 BOM comment times, `docs/SAFETY.md:64`.

| Claim (document line) | Verdict | Evidence |
| --- | --- | --- |
| BOS-1 protocol: `TAP`, reply within 4 s, heartbeat 3.5 s, `READER FAULT` retry 5 s, `DONE`, `CANCEL` two red flashes (L36, L64, L83, L127-128) | Confirmed | `BOS1_PROTOCOL.md:3`, `:11`, `:13`, `:20`, `:21`, `:35`, `:36`, `:42` at `681375a` |
| D-267 puts each Pi USB link behind an isolator under Q-011; D-327 names only CSB1 to Pi and Pi to Mega (L124-125) | Confirmed | D-267 and D-327 rows; D-327 item (2) lists only those two links |
| BOS-1 board v1 takes the Pi's USB 5 V; D-311 requires its own supply before layout use; perfboard has its own 5 V (L129, L302) | Confirmed | D-311 row; `hardware/bos1/README.md:22`, `:41-46` at `681375a` |
| Full-size plan quoted as "the KITT webapp on a screen, wired or Wi-Fi" (L131-132) | Wrong as a quote | `docs/full-size-layout.md:368-369` reads "the KITT webapp on a screen, at a spot the owner chooses ... whether it is wired or Wi-Fi". The substance (Wi-Fi is an open owner choice) is right |
| D-344's no-wireless rule covers the elevator, fridge and lift only (L133, L422) | Confirmed | D-344 at `decisions.md:141`; D-377 applies it to the fridge, D-435 to both lifts; no other decision row names wireless or Wi-Fi |
| D-265, D-294: train held until the elevator reports BOTTOM (L38, L287) | Confirmed | D-265 and D-294 rows; `beer-delivery-runs.md:244` |
| Elevator protocol says "Restart the train" on `LOADED` (`PI_PROTOCOL.md:36`) and shows the GPIO UART and GPIO17 STOP wire (`:8-21`), against D-265, D-294 and D-267 (L157-159) | Confirmed | `firmware/beer_elevator/PI_PROTOCOL.md:8-21`, `:36` at `681375a`; D-267 row |
| `GO` then `STATE ARMED` before the fridge feeds (L37); states and timeouts (L153-154) | Confirmed | `PI_PROTOCOL.md:28-40`, `:59-61`, `:68` |
| D-425 (`decisions.md:222`): interlocks through the Pi over J5, next leg held until S7 reads clear, mechanism moves only after the Pi confirms the train stopped; D-425 names the pusher (L179-180, L184, L290) | Confirmed | D-425 row at line 222 of `05fa58d` |
| D-482 names the plates, 48 N, unguarded; release, not only power cut (L180, L194, L241) | Confirmed | D-482 row; #173 BOM comment "The plates close at up to 48 N and are not guarded" |
| Finding: #173 moved from pusher to plates, so D-425's wording and D-482 differ (L178-180) | Confirmed | #173 BOM comment ("The train stops with the car between two plates"); D-425 text says "pusher" |
| D-481: no live laps until the train controller side of the D-425 interlock exists (L195) | Confirmed | D-481 row at line 278 |
| Finding: #196 says no lift or unloader is designed and uses typed `TAKEN`; out of date against D-426 and D-480 (L79-81, L399) | Confirmed | `beer-delivery-runs.md:28`, `:93`, section 6.4 at `:257-259`; D-426 (detailed design), D-480 (may order) |
| #196 keeps a `NOBEER` order `in progress` and holds (L84-85) | Confirmed | `beer-delivery-runs.md:89`, section 7 |
| `TAKEN`: the train waits with no timeout (L42) | Confirmed, incomplete | `beer-delivery-runs.md:93` also says that after 10 min (est.) KITT LINK shows "waiting for pickup" |
| Finding: wall rating known (D-399) but not written in any source (L100-102) | Confirmed | D-399 row at `decisions.md:196`; Q-117 at `questions.md:47` says rating not confirmed; #190 body asked for a check before any hole is cut, which D-399 later set aside |
| Hatch rule attributed to owner work list item I (`owner-work-list-2026-12-20.md:73`) and #190: "never passes unless OPEN is proven and fresh; never closes on an occupied path" (L43, L222-223) | Wrong attribution | Item I says only "proof of OPEN and CLOSED, interlocked like a turnout". #190 says "a train does not enter the block before OPEN is proven and the hatch does not close on a train". "Fresh" and "occupied path" are not in either source |
| #190 suggests treating a hatch "like a signal or a turnout" (L226) | Confirmed | #190 body, open points |
| Turnout analogies D-228, D-249, D-400, D-413 (L237-240) | Confirmed | D-228, D-249, D-400, D-413 rows |
| #173 numbers: rail 2.40 m, pickup 1.05 m, 183 mm, 193 mm, 205 mm, notch 170 x 133 mm, 45 x 80 mm assumed, +/-8 mm, 46 s, detent torque not verified (L92-96, L103, L173, L201-203) | Confirmed | #173 body lines "Given", "Numbers", questions 3 to 5; BOM comment open points |
| Rev H: STOP wired closed to run, J5 only on the layout, USB-C bench only, heartbeat and link-loss stop not in firmware (L156, L289); D-333 own 24 V | Confirmed | `revH/README.md:17`, `:36-37`, `:84-86` at `a6d956c`; D-333, D-287 rows |
| D-437 conditions include a door interlock (`decisions.md:234`) (L141-144, L286) | Confirmed | D-437 row at line 234 |
| Unloader and wall lift: "24 V supply held until the design review" (D-426) (L305) | Unverifiable | D-426 lists the 24 V supply under "Held" and gives no release condition; "until the design review" is not in the row |
| Power: D-242 own supply per board, USB for data only (L309, L318) | Confirmed | D-242 row (written for every Arduino; D-333 applies it to Rev H) |
| D-257 relay closed only at LOCKED_TOP; D-435 says the track lift controller on `main` fails unsafe (L209-210) | Confirmed | D-257 and D-435 rows |
| Finding: no source places the track lift on the delivery route (L211) | Unverifiable | Absence claim; nothing contrary found in the sources read for this check |
| Decision line numbers `:141`, `:196`, `:222`, `:233`, `:234`, `:248`, `:278`, `:292` (L133, L100, L184, L306, L286, L290) | Confirmed at `05fa58d` | At the current `coordination` head `48a4c9e`, D-327 is at line 293, so the numbers hold only for the commit named in L11-12 |

Corrections the document needs:

1. L43 and L222-223: quote owner work list item I as written ("proof of OPEN and CLOSED, interlocked like a turnout") and #190 as written ("does not enter the block before OPEN is proven ... does not close on a train"); mark "fresh" and "occupied path" as inferred from D-249 and D-400.
2. L131-132: remove the quotation marks or quote `full-size-layout.md:368-369` exactly.
3. L305: remove "until the design review" or give its source; D-426 lists the 24 V supply as held with no condition.
4. L42: add that `beer-delivery-runs.md:93` shows "waiting for pickup" on KITT LINK after about 10 min (est.); the train still waits.

Corrections 1 to 4 above were applied by Bassam on 2026-12-22 after the check.
