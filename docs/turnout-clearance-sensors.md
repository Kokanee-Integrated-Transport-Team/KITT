# Turnout clearance sensors (IR foul check)

Design only. Nothing is bought, wired, flashed or powered. The power ban (D-215) stands. Task
`G-turnout-clearance` (packet `family/G-turnout-clearance.md` on the `coordination` branch). Times are
UTC (D-358).

This doc settles how a turnout knows its points and fouling zones are clear before any throw, and how
"unknown counts as fouled" (`CLAUDE.md:39-45`, D-001, D-204) holds in three places: in the sensor
wiring, in the controller that refuses the throw, and on the Pi. It is written for the approved
turnout controller (NODE-TC: one Nano per turnout, D-387, D-395, D-397, D-403, D-405) and keeps the
other D-204 controller types in section 5. It follows `review/turnout-interlock-2026-12-21.md`
(part A section 6, owner follow-up section 4) and `review/nano-node-lamps-i2c-can-2026-12-21.md`
(section 1) on the `coordination` branch. Where this doc proposes something those notes leave open,
it says so.

Labels: **CANDIDATE** means a proposal waiting for the owner. **(est.)** means not read from a source.
M- and U- items are Mom-era records, not owner decisions.

## 1. Summary

1. **Three break-beams per turnout** (D-403 sizes the node with 3 IR beam pairs). Beam **P** crosses
   the moving points. Beams **S** and **D** each cross one route at its clearance point, the spot
   beyond the frog where a car on one route stops fouling a train on the other. The turnout reads
   CLEAR only when all three beams are CLEAR.
2. **Sensor, CANDIDATE:** a Vishay TSSP4038 38 kHz receiver with a Vishay TSAL6200 940 nm emitter, one
   pair per beam. The receiver output is active low with a 33 kΩ internal pull-up. Any broken wire
   therefore reads "no beam", which counts as FOULED, never CLEAR. The fallback is the Adafruit 2167
   break-beam, which needs firmware to catch a broken wire (section 3).
3. **States per beam and per turnout:** CLEAR, FOULED, UNKNOWN. Each beam is tested every cycle with
   its emitter on, then with it off. CLEAR requires an unbroken run of good samples for the settle
   time. A FOULED or UNKNOWN sample acts at once.
4. **The node refuses the throw** next to the servo (interlock note part A 4.1 and section 6). This
   covers EX-RAIL, throttle and raw `<a>` paths, and works with the Pi offline.
5. **The IR beams never release a route on their own.** A stopped car gap can sit over a beam. Release
   follows PR #121 section 6 (copied from PR #129 4.3), which needs the OS detector (BD20) EMPTY.
6. **Mid-move foul, proposed:** stop the servo where it is. The turnout then reads UNKNOWN, the frog
   goes dead and the signals show stop. It moves again only on a fresh command after CLEAR. This is a
   new owner question (section 10).

## 2. What the sensors must see (placement)

The test oval is HO scale (`kitt/layouts/oval-4x8/README.md:30`), with turnouts T1 to T4 in the curve
blocks and gaps just past each frog (`kitt/layouts/oval-4x8/README.md:40`). The turnout model is Peco
code 100 Electrofrog; SL-E88 or SL-E89 is still open (interlock note, open point 2).

| Beam | Where | What it catches | Why the other beams don't |
|---|---|---|---|
| P (points) | Across the track at mid-length of the switch rails, between the throwbar and the heel | A wheel, truck or car body over the moving blades: the case where a throw splits a car | The S and D beams are past the frog |
| S (straight) | Across the straight route only, at its clearance point | A car standing between the frog and the clearance point on the straight route, which a train on the diverging route would sideswipe | Beam P is ahead of the frog and cannot see it |
| D (diverging) | Across the diverging route only, at its clearance point | The same case on the diverging route | As above |

Mounting rules:

- **Beam height:** a few millimetres above the railhead, so the beam cuts wheels, trucks, couplers and
  low car bodies. Starting value about 5 mm (est.). An HO wheel of 33 scale inches is about 9.6 mm
  across (computed: 33 in / 87 × 25.4 mm). Set the height on the bench with the shortest-wheeled car
  in the roster.
- **Posts:** the emitter and receiver sit on posts each side of the track, outside the clearance
  envelope of the widest car and loco on the curve (bench-set; NMRA S-7 clearances, not re-read here).
  They are fixed to the baseboard, not to the track, so a track nudge does not misalign them.
- **Clearance point:** found on the layout, not in this doc. Stand two of the widest cars on the two
  routes and slide them apart until they just clear; that spot is the clearance point. Beams S and D
  go at it or slightly towards the frog.
- **Shrouds:** each receiver looks through a short black tube aimed at its own emitter. This limits
  room light and light from the other beams. The TSSP40's directivity is ±45° (datasheet table
  "Electrical and optical characteristics"), so a receiver without a tube would see neighbouring
  emitters.
- **Siding-end sensors** (`IR-NB-W`, `IR-NB-E`, `IR-SB-W`, `IR-SB-E` in
  `kitt/layouts/oval-4x8/occupancy.toml:118-140`) can use the same part and the same per-beam test
  (section 4.1). Their meaning (a stop spot, ON or OFF) belongs to `G-delivery-runs`, not to this doc.

## 3. Sensor type and candidates

### 3.1 Break-beam or reflective

| | Break-beam across the track | Reflective, between the ties, looking up |
|---|---|---|
| Sees | Anything in the beam: wheels, trucks, bodies | Anything over the sensor within its range |
| Range needed | The track width plus the posts, about 50 mm to 80 mm (est.) | From the tie top up to a car floor, more than 10 mm (est.) |
| Fouling-point beams S and D | One beam across one route | Possible, but each sits under one track only and sees only what is directly above it |
| Room light | Rejected by the emitter on/off test and, for a modulated receiver, by the carrier | The same |
| Gaps between cars | A coupler gap can read clear (section 6) | The same, and worse: the spot is smaller than a beam |

**Recommendation: break-beam** for beams P, S and D. The reflective candidates below either cannot
reach a car floor or are discontinued.

### 3.2 Candidates (datasheet values only; nothing tested)

| Part | Kind | Supply | Output | Response | Room light | Size | Source |
|---|---|---|---|---|---|---|---|
| **Vishay TSSP4038** receiver | Modulated break-beam receiver (38 kHz), for light barriers and presence sensing | 2.0 V to 5.5 V | Active low, 33 kΩ internal pull-up (block diagram); output current 5 mA max | Output follows bursts; delay td is 7/f0 to 13/f0, about 0.18 ms to 0.34 ms at 38 kHz (Fig. 1 notes) | Responds only to bursts at the carrier frequency; supply current rated at 40 klx sunlight | 6.0 W × 6.95 H × 5.6 D mm | Vishay doc. 82458 rev. 2.4, 23-May-2025, pp. 1-3, https://www.vishay.com/docs/82458/tssp40.pdf |
| **Vishay TSAL6200** emitter | 940 nm IR LED for the TSSP4038 | IF 100 mA max DC; 200 mA peak at tp/T = 0.5, tp = 100 µs | n/a | n/a | n/a | 5 mm (T-1¾), half-intensity angle ±17° | Vishay doc. 81010 rev. 2.4, 13-Mar-14, pp. 1-2, https://www.vishay.com/docs/81010/tsal6200.pdf. The TSSP40 datasheet rates a light barrier of this pair at 12 m with IF = 50 mA |
| **Adafruit 2167** (3 mm) break-beam pair | Unmodulated emitter and receiver | 3.3 V to 5.5 V | Open collector (100 mA sink); needs a pull-up; reads LOW when the beam is broken (learn guide demo code) | < 2 ms | No carrier. Adafruit: "sunlight has infrared in it" and it works best in a darkened room | 20 × 10 × 8 mm, range about 25 cm, LED angle 10°, emitter 20 mA at 5 V | https://www.adafruit.com/product/2167 and https://learn.adafruit.com/ir-breakbeam-sensors (Arduino page), read 2026-12-21 |
| Adafruit 2168 (5 mm) break-beam pair | As 2167 | As 2167 | As 2167 | < 2 ms | As 2167 | 20 × 10 × 8 mm, range about 50 cm | https://www.adafruit.com/product/2168, read 2026-12-21 |
| Vishay TCRT5000 | Reflective, phototransistor | (emitter IF 60 mA max) | Analog phototransistor current | not read | Daylight-blocking filter | 10.2 × 5.8 × 7 mm | Vishay doc. 83760 rev. 1.7, 17-Aug-09, p. 1: peak operating distance 2.5 mm, range 0.2 mm to 15 mm. **Rejected:** too short to see a car floor reliably from between the ties |
| Sharp GP2Y0D805Z0F (Pololu 1132) | Reflective digital distance, 0.5 cm to 5 cm | 2.7 V to 6.2 V | Low when an object is detected | Update every 2.56 ms typ., 3.77 ms max | not stated | 21.6 × 8.9 × 10.4 mm | https://www.pololu.com/product/1132, read 2026-12-21. **Rejected:** discontinued ("Obsolete" on that page) |

Prices are not given here. The parts go into the D-403 bill of materials, priced in CAD (D-247), once
the owner picks one.

### 3.3 Recommendation for T1 to T4 (CANDIDATE)

**TSSP4038 receiver + TSAL6200 emitter, 3 pairs per turnout, 12 pairs for T1 to T4.** Reasons:

1. **Fail-safe at rest.** "Beam seen" is the only LOW state. Every single-wire fault reads HIGH ("no
   beam", FOULED): a broken OUT wire (the node input's pull-up holds it HIGH), a broken ground (the
   internal 33 kΩ pull-up holds OUT at VS), or a broken VS wire (the node's pull-up holds it HIGH). An
   OUT wire shorted to ground reads LOW all the time, which the emitter-off test catches as UNKNOWN
   (section 4.1). This fixes the node-board problem in `hardware/bos1/pcb/README.md:7` on
   `feature/bos-1`, where a pulled-up input with a "low = detect" sensor read a broken wire as clear.
2. **Room light.** The receiver responds only to 38 kHz bursts, so steady lamp light and daylight do
   not read as "beam seen". The emitter-off test is a second check.
3. **Range margin.** The pair is rated at 12 m; the beam here is under 0.1 m (est.). The emitter can
   therefore run at a low current. The interlock note's power budget uses 20 mA each (est.).

**Cost of this choice:** the emitters need a 38 kHz carrier. The Nano's Timer1 drives the servo, and
the Timer2 outputs are D3 (CAN interrupt) and D11 (SPI MOSI) (nano note section 1). Options are in
section 4.3 and owner question N3.

**Fallback: Adafruit 2167.** It is simpler (no carrier), but its polarity is the wrong way round:
broken beam = LOW, so with the needed pull-up a broken OUT wire reads "beam seen". It is safe only
because of the emitter-off test in section 4.1, which must then never be skipped. It also needs a
dark room.

## 4. States and logic

### 4.1 One beam

The node runs a fixed **emitter cycle**. For each beam it reads the receiver once with that beam's
emitter bursting and once with it off.

| Emitter on | Emitter off | Beam sample |
|---|---|---|
| beam seen (LOW) | no beam (HIGH) | **CLEAR** |
| no beam (HIGH) | no beam (HIGH) | **FOULED** (an object, or a broken wire: both refuse) |
| any | beam seen (LOW) | **UNKNOWN**: foreign light, crosstalk, a stuck receiver or OUT shorted to ground |
| sensor not commissioned (`placeholder = true`) | | **UNKNOWN** |
| fewer than one full settle time of samples since boot | | **UNKNOWN** |

For the Adafruit fallback, swap LOW and HIGH in the table. The off-sample row is then the only thing
that catches a broken wire.

**Timing (starting values, the bench sets them):**

- TSSP4038: a burst of about 600 µs per beam (the datasheet's Fig. 3 test signal uses 600 µs bursts),
  read near the end of the burst. Then 600 µs with no burst, read near the end of that gap, after the
  output delay and the pulse-width tolerance (tpo within tpi ± 4/f0) have passed. Three beams in turn
  take about 4 ms; repeat every 10 ms (est.).
- Adafruit 2167: allow more than 2 ms after each switch (its response time); about 12 ms per
  three-beam cycle (est.).

### 4.2 One turnout (three beams)

| Turnout state | When |
|---|---|
| **CLEAR** | All three beams CLEAR on every sample for the **settle time**. Starting value 300 ms (PR #121 section 3: "a few hundred ms"); the bench sets it |
| **FOULED** | Any beam FOULED on the latest sample |
| **UNKNOWN** | Otherwise: any beam UNKNOWN, boot, settle time not yet passed, sensor not commissioned |

- A FOULED or UNKNOWN sample acts at once and restarts the settle time (PR #121 section 3).
- UNKNOWN is reported with the beam that caused it, so an operator can tell a stuck receiver from a
  car. Both refuse; UNKNOWN also raises an alert (`CLAUDE.md:51-52`, "Ambiguous sensor state → STOP
  and alert").
- **Boot:** UNKNOWN until one full settle time of good cycles has passed after reset. Nothing moves at
  power-up whatever the IR reads (D-204); the node starts from its sensed position (D-395).
- **During a move:** see 4.4.
- **While lined and not moving:** a beam going FOULED is normal (a train is passing). The node takes
  no action on the points. It forces stop on the heads that lead over the points (interlock note
  section 3) and reports the change.

### 4.3 Emitter drive on the NODE-TC

The nano note (section 1) puts the receivers on Nano pins D5, D8 and A1, so the foul check and its CAN
report still work while I2C is hung. All three emitters share A2 through one N-MOSFET, about 60 mA
(est.). This doc keeps the receivers there and proposes two changes to the emitter drive, as owner
question N3:

1. **One emitter at a time.** With a shared drive, a receiver whose own beam is blocked can still see
   a neighbouring emitter at an angle and read CLEAR, which is the unsafe direction. Driving each
   emitter on its own, in turn, makes the emitter-off test also catch crosstalk: while beam 1 is off,
   receivers 2 and 3 are checked too. This needs three emitter drives, for example three MCP23017
   outputs through transistors (the nano note counts 9 of 16 MCP23017 pins in that case). If I2C hangs,
   no emitter fires, every beam reads FOULED and the turnout refuses. That is the safe direction.
2. **The 38 kHz carrier** (TSSP4038 only). The options from the nano note (section 1) are: (a) a
   separate 38 kHz oscillator, gated into each emitter's transistor together with that emitter's
   enable; (b) Timer2 on D3 (OC2B), with the MCP2515 polled over SPI and CAN INT dropped. Proposal:
   (a), because it leaves the CAN and servo timing alone. The oscillator part is not chosen. If the
   carrier stops, every beam reads FOULED.

Other D-204 controller types use the same beam logic; only the pins differ (section 5).

### 4.4 Foul during a move (new owner question N2)

**Proposed: stop where it is.** If any beam turns FOULED or UNKNOWN after the servo starts:

1. The node stops the servo pulses at once (PR #121 section 3 proposed the same; its Q4).
2. The position reads UNKNOWN: neither end contact is made, or the move did not finish within the time
   allowed (D-395, interlock note 1.3).
3. The frog-enable relay drops, because there is no proven position (D-395, D-397 addition 1). The
   signals stay at stop.
4. The node reports `TOREFUSED` with reason "fouled during move" (PR #121 section 7 report format).
5. **No automatic resume.** The points move again only on a fresh command from the CSB1 (D-001), after
   the turnout is CLEAR for the settle time.

Reasons: a wheel over half-moved points is a derailment risk either way, but stopping does not push a
blade into a wheel flange or a finger. The route was not yet lined, so no train has a proceed aspect
over these points (D-320). A turnout left part-moved shows up as UNKNOWN until someone clears it.

The other choice, finishing the move, reaches a proven end sooner. But it drives a blade into whatever
fouled it, and the end it reaches may not be the one the train needs.

## 5. Where the check runs, per controller type (D-204)

| Type | Device that refuses the throw | Pi offline | How the Pi learns the IR state | Status |
|---|---|---|---|---|
| **NODE-TC, one Nano per turnout** (D-387, D-395, D-397) | The node, next to the servo (section 4) | Still refuses: the check is local and covers EX-RAIL routes, throttles and raw `<a>` packets (interlock note section 6 item 1) | CAN report of the turnout state plus per-beam detail, heard by the listen-only gateway (D-400) | **Approved for T1 to T4** (D-403, D-405); bench checks first (D-395) |
| Hut Mega + PCA9685 (PR #121, hut 0) | The hut Mega, before driving the servo board | Still refuses (PR #121 bench step B7) | `TO <name> <pos> IR <state>` lines over the hut link (PR #121 section 7) | Alternative build order (D-330, amended by D-404). Three beams per turnout need 12 receiver pins for T1 to T4, while the hut-0 map has D34 to D41 for eight IR items (section 7) |
| Pololu Maestro (D-218) | Only possible if the Maestro script gates each servo move on the IR input and runs the per-beam test. Not verified that a Maestro script can do the emitter on/off test | A Maestro commanded only by the Pi would stop with the Pi, and the Pi does not command motion (D-001); the command path for a Maestro is Q-042 | Not designed | Not recommended without a NODE-TC-style front end |
| Commercial DCC accessory decoder | None: no decoder named in the repo has a foul input (`review/q033-turnout-controller-2026-12-19.md` 5.3) | Nothing refuses | None | Not recommended; it would need a second controller for the IR |
| Servo driver on the CSB1's own I2C (PR #147 test oval) | The CSB1, only where EX-RAIL checks a sensor before `THROW` | EX-RAIL keeps the check, but a raw `<T id 1>` or `<a>` from a throttle bypasses EX-RAIL logic | Through the CSB1 port owner | Not recommended: the check is not next to the servo for every path. The test oval now uses NODE-TC (D-403, D-405); PR #147 follows the D-395 frog design |

On every type, a check that runs only on the Pi is not enough. The Pi already refuses
(`services/pi_services/right_of_way.py:34-38`, `services/pi_services/throttle_modes.py:29-30`), but
EX-RAIL must stay safe with the Pi offline (`CLAUDE.md:18-19`).

## 6. Route release and the car-gap rule

A single beam can read clear over a coupler gap, or over the gap between a loco and its first car
(PR #121 section 6, copying PR #129 4.3; `feature/test-track-sensor-design`
`docs/test-track-sensors/README.md:88`). At the slowest speeds no settle time covers a gap: a 15 mm
gap passing at 1 scale mile per hour (about 5.1 mm/s in HO, computed) shows the beam clear for about
3 s. A stopped train can leave a gap over a beam indefinitely.

So:

1. **IR CLEAR is necessary, never sufficient.** A throw also needs the CSB1's own checks: blocks on the
   route clear by BD20 and the district live (interlock note owner section 4, step 2; D-395).
   `docs/commissioning.md:84-86` asks for a resistor wheelset on the last car of every train. A car
   left standing alone in a turnout is seen by the BD20 only if it has one too, so any car that may
   be left standing needs one (ties to the homemade wheelset question, Q-103).
2. **Release** follows PR #121 section 6 (PR #129 4.3) unchanged: every release path needs the OS
   section known EMPTY by a fresh, commissioned detector. With three beams, "IR clear for the settle
   time" in those rules means the turnout state CLEAR (all three beams). Three beams make a stopped gap
   over every beam at once less likely, but not impossible, so the OS detector rule stays.
3. **Bench case:** a car gap stopped over each beam in turn must not release a route (PR #121 B6b;
   section 9 step C9 here).

## 7. Wiring to the hut-0 map as proposed (U-03)

The hut-0 map on `main` (`hardware/wiring/inventory.toml`, items `ir_t1` to `ir_t4` and
`ir_t1_emitter`) is Mom-reported and unproven (U-03). It puts the turnout IR receivers on D34 to D37,
the siding IRs on D38 to D41, and pulses all emitters together from D23 through one transistor. It
assumes one beam per turnout. The bus (Q-044) and the default controller (Q-033; see D-330, D-404,
D-405) are open or have since moved.

If the hut-0 Mega is built first (D-404 allows either order):

- Three beams per turnout need 12 turnout receiver inputs, not 4. That means 8 more Mega inputs, for
  example D42 to D49 (not checked against the rest of the hut-0 map).
- The shared D23 emitter drive has the crosstalk blind spot of 4.3 item 1. Per-beam emitter drive
  needs 12 outputs, or a 3-way time multiplex: all P emitters, then all S, then all D (est.).
- For the TSSP4038, the carrier comes from a Mega timer output or a separate oscillator.
- Receivers use the Mega's internal pull-ups. With the TSSP4038 a broken wire reads FOULED (section
  3.3).

None of this changes `inventory.toml` in this PR. The pins follow the owner's sensor choice, in a
later PR.

## 8. Pi side

On `main` today:

- `kitt/layouts/oval-4x8/occupancy.toml:96-116` holds one `[[foul_ir]]` per turnout (`IR-T1` to
  `IR-T4`), all `placeholder = true`.
- `services/pi_services/occupancy.py:286-293` loads them as `FoulIR(id, turnout, placeholder,
  notes)`. Lines 1438-1443 list one commissioning step per sensor: hold a car in the fouling zone,
  FOULED; take it away, CLEAR.
- `docs/commissioning.md:20-21` treats a missing or unknown reading as fouled. Lines 71-72 give the
  step; lines 101-104 are the sign-off rows `IR-T1` to `IR-T4`.
- The planner (`right_of_way.py:34-38`) and the throttle (`throttle_modes.py:29-30`; S16 in
  `docs/permission-modes.md:187`) refuse without a CLEAR reading.

**Mapping:** one `[[foul_ir]]` per turnout stays. Its reading is the node's **turnout state** (4.2),
not a single beam. The node combines the beams, so the Pi never turns three partial readings into a
CLEAR.

**What a later code PR would change** (not this PR):

1. Feed the `[[foul_ir]]` reading from the node's CAN report through the listen-only gateway (D-400).
   A report older than its maximum age reads UNKNOWN, which is fouled (PR #121 section 7 ages: 2.5 ×
   the report period).
2. Add an optional `beams = ["P", "S", "D"]` field for display and commissioning. The turnout-level
   state stays the only input to the refusal.
3. Commissioning: one step per beam (block P, S, D in turn: FOULED; all unblocked: CLEAR after the
   settle time), plus the off-sample check (cover a receiver with a lit IR remote: UNKNOWN). The
   sign-off row stays per turnout and is signed only when all three beams pass.
4. `placeholder = false` only after the sign-off row is filled (`docs/commissioning.md:88-90`).
5. Tests use fakes only (`CLAUDE.md:87`).

## 9. Bench procedure (written only; not run)

**Running it is a later hardware task.** It needs a yes from the owner or the person at the hardware
in that session (`CLAUDE.md:118-121`). Flashing needs the owner's yes and a firmware backup first. It
needs no track power and is done on the bench, off the test oval; anything that touches the test oval
waits for D-215. The servo is not linked to real points.

Setup: one node (or a Nano on a breadboard), three beam pairs on a block of wood with track between
them, one servo on the bench, serial log over USB.

| Step | Do | Pass |
|---|---|---|
| C1 | Power the node with nothing in the beams | UNKNOWN for at least the settle time, then CLEAR; servo does not move at power-up |
| C2 | Emitter test: disable one emitter in firmware | That beam FOULED, turnout FOULED |
| C3 | Hold a car in beam P, then S, then D | Each one FOULED at once; CLEAR only after the settle time once removed |
| C4 | Room light: desk lamp, phone torch and daylight at a window aimed at each receiver | No change (CLEAR stays CLEAR), or UNKNOWN; never a CLEAR while a beam is blocked |
| C5 | Foreign IR: an IR remote pointed at a receiver; another node's emitter beside it | UNKNOWN or FOULED, never a false CLEAR with the beam blocked |
| C6 | Crosstalk: block beam P only, with S and D emitters running | P reads FOULED (with per-beam drive the off-test shows UNKNOWN if P's receiver sees S or D) |
| C7 | Unplug, one at a time, each receiver's OUT, VS and GND; short OUT to GND | Unplugged: FOULED; shorted: UNKNOWN; never CLEAR |
| C8 | Stop the carrier (TSSP4038) or the I2C bus (per-beam drive on MCP23017) | All beams FOULED; throw refused |
| C9 | Stand a car-to-car gap still over each beam in turn | The beam may read CLEAR; with a fake OS-OCCUPIED input, no route release (section 6) |
| C10 | Send a throw with the turnout CLEAR, then FOULED, then UNKNOWN | Moves only when CLEAR; `TOREFUSED` logged otherwise |
| C11 | Block beam P while the servo is moving | Servo stops; position UNKNOWN; frog-enable output off; no resume until a new command after CLEAR |
| C12 | Hold the node in reset; release it | Nothing moves; UNKNOWN until the settle time passes |
| C13 | Time the slowest pass of a short car through each beam | Logged; used to check the settle time against noise, not to cover car gaps |

Record the settle time, beam height and emitter current the bench chose, then copy them to T2 to T4.

## 10. Owner questions

| # | Question | Options | Proposal | Blocks |
|---|---|---|---|---|
| N1 (new; PR #121 Q1, `inventory.toml` confirm rows) | Which IR sensor for the turnout foul beams? | (a) Vishay TSSP4038 + TSAL6200, modulated; (b) Adafruit 2167 break-beam; (c) another | (a), CANDIDATE | The IR lines of the D-403 bill of materials; later `inventory.toml` and Cirkitt part files |
| N2 (new; PR #121 Q4) | A turnout that becomes fouled mid-move: stop where it is, or finish the move? | Stop (section 4.4) or finish | Stop, with no automatic resume | NODE-TC firmware design |
| N3 (new) | Emitter drive on the NODE-TC: one emitter at a time on three MCP23017 outputs (catches crosstalk), or all three on A2 (nano note)? And for (a) in N1, the 38 kHz source: a separate oscillator, or Timer2 on D3 with CAN INT dropped? | Per-beam + oscillator; shared A2 + oscillator; per-beam + Timer2 | Per-beam drive + separate oscillator | The node schematic and its pin budget |
| Q-033 | Default turnout controller type | Largely settled for the test oval by D-330, D-395, D-404, D-405 | n/a | Section 5 rows other than NODE-TC |
| Q-042 | Who commands a turnout node or a Maestro | Default recorded: the CSB1 (D-207, M-02) | n/a | Maestro row |
| Q-044 | RS-485 or CAN for reporting | CAN for NODE-TC (D-397, D-400); the report format here is bus-neutral | n/a | Hut-0 report path |

## 11. Not verified

- No part was tested. All values are from the datasheets and pages cited, read 2026-12-21.
- Beam height, settle time, emitter current and cycle timing are starting values (est.) for the bench.
- Whether the TSSP4038 accepts the burst pattern of 4.1 without its output stretching is to be checked
  on the bench (step C3).
- Whether a Maestro script can run the per-beam test is not checked.
- Clearance points are found on the layout, not computed here.

## 12. Decisions relied on

D-001, D-204, D-207, D-215, D-218, D-247, D-249, D-320, D-328, D-329, D-330, D-358, D-387, D-395,
D-397, D-400, D-403, D-404, D-405. Mom-era: M-02, U-03.
