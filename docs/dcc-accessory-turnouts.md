# Turnouts by DCC accessory command, decoded in the hut

Design for how KITT throws turnouts on the test table and on the full-size layout.

**The test table in two stages** (owner, 2026-12-12, relayed by Mom: "soon, yes. currently only one.
allow for advancing design while still keeping the current one mega setup functional"):
- **Now:** the test table is **hut 0**, its one Mega, and it keeps working. DCC board address 200,
  T1–T4 on sub-addresses 0–3. The bench uses 200/0.
- **Next (planned, "soon"):** six test-table huts **H1–H6**, one beside each block, each with its own
  Mega and BD20. H1 (B1: T1, T4) = 201 and H2 (B2: T2, T3) = 202 are the turnout huts. H3–H6 = 203–206
  are reserved, with no turnouts. Hut positions and the BD20's size are still open.
- Huts talk to the Pi over **RS-485** on daisy-chained Cat5e (owner: "Yes, RS-485"). Hut 0 stays on
  USB for now.

## SAFETY: the existing lap route would move real points

`kitt/ex-csb1/myAutomation.ino` (flashed) defines `TURNOUT(1, 100, 0, …)` and `TURNOUT(2, 101, 0, …)`,
and 6313's lap `ROUTE(101)` runs `CLOSE(1)` and `CLOSE(2)`. **The moment any hut decodes accessory
100/0 or 101/0 and drives a servo on real points, running that lap moves real points**, with no Pi
involved.

Rules until the owner decides how the route changes (Q7):
- **No hut acts on 100/x or 101/x.** The address plan starts at 200, and the hut firmware ignores
  100/x and 101/x as well. The bench uses its own address, 200/0 (section 10).
- Any CSB1 route or turnout edit needs the owner's yes.

## The owner's decision (2026-12-12)

> Block Controller Hut's idea — CSB1 sends DCC accessory commands on the track, each hut decodes them
> (optocoupler + NmraDcc), checks its own IR foul sensors, then moves its servo — I want this
> designed. Rules: the hut refuses a throw if IR is fouled or unknown; every hut reports its real
> turnout position and any refusal back to the Pi, and KITT trusts that report, never the command;
> works with the Pi offline. Start with a design doc and one test-table turnout on the bench (one DCC
> input circuit, one IR pair), then copy to the other huts. Any CSB1 turnout/accessory config change
> needs my yes.

Same day:

> Drop the Mini Maestro from the design entirely — test table and full-size layout. We want
> everything as transferable as possible: the test table should work exactly like a full-size hut
> ("hut 0"). Turnout servos run from the Mega via a PCA9685 at 50 Hz (ServoEasing for slow motion),
> with the IR foul check on the Mega.

Power, also 2026-12-12: every Arduino gets its own supply; USB or the bus carries data only; LED
driver boards and servos get their own 5 V supply (memory: `arduino-own-power`).

## How a throw works

```
 Pi (gated program)          EX-RAIL route
        |  <T id 0|1>            |  CLOSE(id) / THROW(id)
        v                        v
   EX-CSB1  --- DCC accessory packet on the track (address, gate) --->
                                                                      |
   hut Mega:  optocoupler -> NmraDcc -> "is this my address?"         |
              -> IR foul check (fouled or unknown = REFUSE)  <--------+
              -> PCA9685 servo, slow move (ServoEasing)
              -> throwbar position switch confirms
              -> report: position, or refusal + reason
        |
        v  (hut 0: USB to the Pi; the planned huts: RS-485, polled by the Pi)
   Pi: KITT trusts the report, never the command it sent
```

### CLAUDE.md rules this keeps

- **"The EX-CSB1 is the only authority for track power and motion. Pi services authorize actions and
  never actuate motors or servos directly."** The Pi never moves a servo. It can only ask the CSB1 for a
  turnout (`<T id 0|1>`). The CSB1 sends the DCC packet, and the hut's own Arduino moves the servo,
  after its own safety check.
- **"EX-RAIL must stay safe with the Pi offline."** Huts decode packets straight off the track, so
  EX-RAIL routes still throw points with the Pi off. The gap is that EX-RAIL doesn't learn of a refusal;
  see "Pi offline" below.
- **"Turnout IR foul check ... unknown counts as fouled."** The check runs in the hut, next to the
  servo, so no path can skip it: not EX-RAIL, not the throttle, not a raw `<a>`.
- **"Occupancy is never guessed."** A turnout's position is only what its position switch reports.
  The command sent and `<H>` echoes are never taken as the position.

## 1. DCC input circuit

One optocoupler input per hut. It reads the DCC signal on the track bus next to the hut.

- **Circuit:** the NmraDcc library's reference DCC input. A high-speed optocoupler (6N137 is the
  candidate; H11L1 is an alternative) has its LED fed from the two DCC rails through a series
  resistor, with a reverse diode (1N4148) across the LED. The output is open-collector, pulled up to
  the Mega's 5 V, into an external-interrupt pin. Exact parts and values come from the Component
  Datasheets session's part files (candidates, not chosen). Nothing is bought.
- **Values differ between sources** (Component Datasheets, PR 123, all parts CANDIDATE):
  - Vishay's 6N137 datasheet recommends a 330 Ω–4 kΩ output pull-up, while the DCC circuits linked
    from NmraDcc use 10 kΩ;
  - Kuffer/OpenDCC uses a 1.5 kΩ series resistor and a 1N4148;
  - the ISE ARD-DCCSHIELD uses 1 kΩ, an amber LED and an optional 330 pF.

  The bench (B1/B2) picks the values by looking at the edges on a scope and checking decoding, and
  the Cirkitt model then carries the chosen values.
- **NmraDcc on the Mega:** version 2.0.17 doesn't list the Mega 2560 as tested, and its examples use
  pin 2, the same as the hut map. B2 is where it's proven on the Mega.
- **Isolation:** the track side and the Mega side share nothing but light. The hut's logic ground is
  never tied to a rail.
- **Where it connects:** the DCC bus feeders at the hut, on the same district as the turnout it
  drives. On the test table, the track bus at the turnout's block.
- **Mega pin: D2** (INT4), in the standard hut pin map that Hardware Architecture & Pin Map has
  written up as the hut-0 map (shared notes `hut0-pin-map-proposal.md`), **approved by the owner on
  2026-12-12** ("Yes, approve the hut-0 map"). NmraDcc needs an external-interrupt pin. On the Mega those are D2, D3, D18, D19, D20
  and D21 (Arduino `attachInterrupt` reference); D20/D21 are I2C. The Pi temperature bar moves to its own PCA9685, which frees D2 and leaves D3 as a spare
  interrupt. Serial1 is then free for RS-485 (DE on D22), and the RFID readers are on D17 and D15.
  Pin Map moves DCC from D19 (PR 119) to D2 in the inventory.
- **Track power off:** no packets, so no throws. That is a safe default: points don't move while
  the power is cut.

## 2. Decoding and the address plan

### Decoder

- NmraDcc as an accessory decoder in output-addressing mode (`FLAGS_DCC_ACCESSORY_DECODER |
  FLAGS_OUTPUT_ADDRESS_MODE`), fed from the input pin's interrupt.
- It acts on the accessory callback with the gate (0/1) and the activation flag. It acts once per
  change; DCC repeats packets, and a repeat of the current state only re-sends the report.
- Packets with a bad checksum are dropped by the library.
- **Polarity:** the flashed CSB1 sketch uses the DCC++ classic convention (`DCC_TURNOUTS_RCN_213` is
  off in `config.h`, per Testing & Automation's reading of CommandStation-EX 5.6.6). So
  **CLOSE = gate 0 = NORMAL (main)** and **THROW = gate 1 = REVERSE (siding/bypass)**. If the
  sketch is ever rebuilt with RCN-213, the hut's mapping must flip in the same change.
- Bench check: NmraDcc and DCC-EX must agree on the address arithmetic. Some decoders are off by
  4 (one board address). Step B2 of the bench plan proves it with a real packet.

### Address plan (proposal)

One DCC accessory **board address per hut, 200 + hut number**. Each hut's turnouts take sub-addresses
0–3 (up to 4 turnouts per hut). The hut number comes from the hut's DIP switch, so a spare Mega needs
no reflash. Starting at 200 keeps every hut clear of 100 and 101, which the flashed sketch and 6313's
lap already use (see SAFETY).

| Hut | Board address | Turnouts (sub 0, 1, …) | Linear addresses (DCC-EX `<a>` form) |
|---|---|---|---|
| hut 0 (test table, now) | 200 | T1, T2, T3, T4 (the bench uses 200/0 = T1) | 797, 798, 799, 800 |
| H1 (test table, next) | 201 | T1, T4 | 801, 802 |
| H2 (test table, next) | 202 | T2, T3 | 805, 806 |
| H3–H6 (test table, next) | 203–206 | none (reserved) | 809–824 |
| n | 200 + n | | 4 × (199 + n) + 1 … + 4 |

**The flashed sketch** (Testing & Automation, from `kitt/ex-csb1/myAutomation.ino`) has
`TURNOUT(1, 100, 0, …)` and `TURNOUT(2, 101, 0, …)`, and the oval's T1–T4 are `VIRTUAL_TURNOUT`s in
the unflashed oval sketch. Pointing T1–T4 at the hut addresses above is a **CSB1 sketch change, so the
owner says yes first**. It would be four lines like `TURNOUT(1, 201, 0, "…")`, with CLOSE = main and
THROW = bypass as in the oval sketch.

**Warning for the lap:** 6313's `ROUTE(101)` runs `CLOSE(1)` and `CLOSE(2)`. As soon as a hut
decodes 100/0, a 6313 lap moves real points. Before any hut is connected, either the route is changed
(owner's yes) or the lap requires the hut to report the points already lined before GO, so the
CLOSEs do nothing (Testing & Automation's proposal).

## 3. IR foul check

The IR pair is **not chosen**. Two kinds:

| | Break-beam across the points | Reflective, looking up at the points |
|---|---|---|
| Sees | anything in the beam, wheels or body | anything over the sensor |
| Mounting | emitter and receiver either side of the track | one part, between the ties |
| Room light | rejected by pulsing the emitter | rejected by pulsing the emitter |
| Notes | the beam height must catch car bodies and wheels | the range must reach car floors and not see the ceiling |

Either way the emitter is pulsed. In the hut-0 map proposal, all the hut's IR emitters are pulsed
together from D23 (A14 went to the enclosure fans). The hut reads the
receiver with the emitter on and with it off:

| Reading | State |
|---|---|
| Emitter on: beam seen; emitter off: beam not seen | **CLEAR** (for a break-beam; reversed for a reflective) |
| Emitter on: beam not seen | **FOULED** |
| Emitter off: beam "seen" (room light, a stuck receiver) | **UNKNOWN** |
| Presence wire missing (sensor unplugged) | **UNKNOWN** |
| Hut just booted, fewer than N good samples | **UNKNOWN** |
| Sensor not commissioned (inventory/config) | **UNKNOWN** |

Rules:
- A throw goes ahead only if the turnout's IR has been **CLEAR continuously** for a short settle time
  (a few hundred ms; the bench sets the number). FOULED or UNKNOWN means **REFUSE**.
- Any FOULED sample is acted on at once; CLEAR needs the full settle time.
- **During a move:** if the IR turns FOULED or UNKNOWN, the hut stops the servo where it is and
  reports MOVING-ABORTED as UNKNOWN. A wheel over half-moved points is a derailment risk either way,
  and stopping avoids pushing the blade into the wheel. The owner should confirm this (Q4).
- Each turnout has its own IR pair. A turnout pair (main + siding) has two turnouts and two IR pairs.

## 4. Servo drive (with Turnout Servos)

- **Board:** PCA9685 at **I2C 0x42** on the hut Mega (D20/D21), the same on every hut. Agreed with
  Hardware Architecture & Pin Map and recorded in its hut-0 proposal; the Pi temperature bar's board
  takes 0x43. Taken or held: 0x40/41, 0x43, 0x44/45, 0x48–4B (turnout lights),
  0x58–5B, 0x70 (All Call, never used). Which PCA9685 breakout is **not known** (owner question).
  Adafruit 815 is the Datasheets session's candidate (part file `adafruit-pca9685-815.toml`).
- **50 Hz.** The PCA9685's oscillator isn't trimmed, so the firmware calibrates each board's frequency.
- **ALLCALL is cleared** at init (MODE1 bit 0), so an All Call write to 0x70 can't change the servo
  board. Nothing on a hut bus uses All Call.
- **Own OE pin: D46** (active low, with a pull-up so a reset gives no pulses), separate from the
  light boards' OE on A13. The Mega holds the servo OE high (outputs off) except while it is moving or
  holding a servo.
- **ServoEasing** for slow, realistic moves. The **end points are per turnout**, set on the bench, and
  kept in config (EEPROM), not code. They are just enough to hold the blade without stalling.
- **After a move,** pulses stop **only if the bench shows the turnout holds its points without the
  servo** (its own spring or over-centre), and the owner confirms it per turnout. Otherwise the servo
  keeps holding. A blade that creeps off the stock rail could let a train split the points. If the
  position switch ever opens while pulses are off, the position is UNKNOWN: treat it as fouled and
  refuse routes through it. (Turnout Servos' open question 3 to the owner.)
- **Power-up:** after power-on the PCA9685 sleeps with every output off, and the first pulse snaps the
  servo at full speed. So:
  - the hut starts each servo at its **sensed** position (position switch), or the last confirmed one;
  - it never starts from a default angle;
  - if neither is known, the turnout stays UNKNOWN and unmoved until a throw command arrives and
    the IR is clear.
- **Mega reset with the PCA9685 still powered:** the board keeps its last pulses. Bench check: does
  the library's `begin()` reset the board and drop them? If so, the hut reads the registers back
  before writing anything.
- **Power:** servos on their own 5 V supply on the PCA9685's V+ terminal, never the Mega's 5 V; grounds
  common. The supply model is not chosen.

## 5. Real position

Owner: "KITT trusts that report, never the command." A PCA9685 only sends pulses, and a hobby servo
reports nothing back. So **each turnout needs a position switch**: a microswitch or a reed and magnet
on the throwbar, two contacts (NORMAL, REVERSE) or one (NORMAL, with "not NORMAL" ≠ REVERSE). No model
is chosen.

| Switches read | Report |
|---|---|
| NORMAL contact made, REVERSE open | NORMAL |
| REVERSE made, NORMAL open | REVERSE |
| both open, during a move | MOVING |
| both open after the move time-out, or both made | UNKNOWN (fault) |
| switch unplugged (presence wire) | UNKNOWN |
| no switch fitted yet | UNKNOWN |

Until the switches exist, every turnout reports UNKNOWN to KITT, so every train that needs it holds.
That is the owner's rule working as intended, not a fault.

## 6. Signals, route locking and approach locking

From the review of the CROR signal design (Turnout Stop Lights, PR 129, `docs/cror-signals.md`
section 4). Each turnout has three absolute signals (facing F, main exit M, siding dwarf S). **Agreed
between Block Controller Hut and Turnout Stop Lights; not yet approved by the owner.**

**The hut that owns a turnout also drives that turnout's signal board.** The hut's local permit (below)
has to act without the Pi, so the lamps must hang off the same Mega that sees the IR and the position
switch. Each hut has its own I2C bus, so every hut can use the same addresses (0x48 for its first
turnout's signals, 0x49 for its second).

| Test table | Turnouts | Signal boards |
|---|---|---|
| Now: hut 0 (the one Mega) | T1–T4 | 0x48–0x4B, as PR 129 has them |
| Next: H1 | T1, T4 | 0x48 (T1), 0x49 (T4) on H1's own bus |
| Next: H2 | T2, T3 | 0x48 (T2), 0x49 (T3) on H2's own bus |
| Next: H3–H6 | none | none |

This section and PR 129 (`docs/cror-signals.md` section 4, at cd746ad) say the same thing. Neither
changes without the other.

**Lamps = the Pi's aspect AND the hut's permit.** The Pi decides each signal's wanted aspect from PR
129's proceed needs, and the hut shows it only while its own permit for that signal holds. The permit
drops, showing **439 at once, without the Pi**, when:
- the IR goes FOULED or UNKNOWN;
- a position switch leaves its end, or disagrees with the route the aspect is for;
- a throw request **for the other position** arrives (before anything else is checked). A request for
  the position the points are already in doesn't drop it;
- the Pi's feed is stale (older than 3 poll periods; see section 7);
- the hut boots (dark, then 439; dark is Stop).

Once dropped, the permit comes back only after a **fresh `LOCK ROUTE` and a fresh `ASPECT`** from the
Pi. Nothing old is re-used.

**Route locking.** Before a signal leaves Stop, the Pi asks the hut to lock the points on that route.
The hut grants the lock only if its own position switch shows the route's position and the IR reads
CLEAR. Its reply names the position: `LOCK <turnout> ROUTE <NORMAL|REVERSE>`. No lock means no permit,
so the signal stays at 439. While locked, the hut refuses every throw of those points from any source
(CSB1 accessory command, EX-RAIL route, right-of-way divert, KITT LINK, developer) with the reason
**ROUTE_LOCKED**. A request for the position the points are already in is not a move; the hut answers
it with the current position.

**Boot.** A hut boots with **every turnout it owns locked in its sensed position** (`LOCK <turnout>
BOOT`), and every signal at 439. While a turnout's position is UNKNOWN (no switch fitted, switch open,
switch unplugged) every throw is refused with POS_UNKNOWN. A boot lock is released only by an explicit
`UNLOCK` from the Pi, after the Pi has checked the release rules below, or by the owner's manual
release (Q10).

**Release.** The signal must be back at 439 first. Then the lock releases only when one of these holds:
- **The train's tail is known clear of the points.** All of:
  - the turnout's own section (the OS section) is known EMPTY by a fresh, commissioned detector:
    the hut's own BD20 when it's on this hut, otherwise the Pi's `OS <turnout> EMPTY`;
  - the IR has read CLEAR for the full settle time;
  - the Pi reports the train in the block beyond.

  An IR that goes FOULED then CLEAR is **not** enough on its own: a car-to-car gap stopped over the
  beam reads CLEAR while the train still stands on the points.
- **The approach is known empty:** the Pi reports this signal's approach block known EMPTY.
- **Approach time:** the approach time has run out (30 s proposed, owner Q11) with the train approaching
  this signal **known stopped**.

Unknown is never empty and never stopped. **With the Pi offline**, the only release is the hut's **own**
BD20 showing the turnout's section empty (fresh and commissioned), or the owner's manual release (Q10).
Otherwise the lock holds and the points stay put, which is the safe side.

**Hut reset is mandatory for signal-driving huts.** A hung Mega must not leave a proceed aspect lit. Two
ways, at least one required (owner Q12; the external keep-alive is recommended):
- **external keep-alive** on the light boards' OE, specified here as hut hardware. While signals are
  permitted, the Mega toggles the OE pin (A13 on hut 0) at ≥ 100 Hz. A retriggerable one-shot or a
  diode–capacitor charge pump holds the boards' OE low only while the toggling continues. When it stops,
  the boards' OE pull-up darkens every lamp within about 50 ms. The parts are chosen with Component
  Datasheets and proven on the bench;
- the AVR hardware watchdog, enabled after a bench test with the owner's OK.

Either way the signals go dark, which is Stop, and the hut reboots into the boot locks above.

**Messages (proposal):**
- Signal ids are the turnout plus F, M or S: `T2F`, `T2M`, `T2S`.
- Pi → hut, each poll:
  - `LOCK <turnout> <NORMAL|REVERSE>` / `UNLOCK <turnout>`;
  - `ASPECT <signal> <439|405|411|431|435|436|438|409>`;
  - `APPROACH <signal> <EMPTY|OCCUPIED|UNKNOWN>`;
  - `STOPPED <signal> <YES|NO|UNKNOWN>`;
  - `BEYOND <signal> <YES|NO|UNKNOWN>` (the train is in the block beyond);
  - `OS <turnout> <EMPTY|OCCUPIED|UNKNOWN>`: the section holding the points, when its detector isn't on
    this hut. EMPTY only from a fresh, commissioned detector. With the Pi offline, only the hut's own BD20
    counts.

  APPROACH, STOPPED and BEYOND are **per signal**, because each signal has its own approach. 436 and
  438 are gated on the Pi (PR 129), and 409 only if the owner picks a second head on M. The hut shows
  every aspect under the same local permit.
- Hut → Pi: `LOCK <turnout> <NONE|BOOT|ROUTE <NORMAL|REVERSE>|REFUSED reason>` and
  `SIG <signal> <aspect shown> <WANTED|FORCED reason>`. PR 129's "points known" needs
  `LOCK <turnout> ROUTE` naming the route's position.
- Channels on each turnout's board (PR 129): 0–2 F upper R/Y/G, 3–5 F lower, 6–8 M, 9–11 S.

## 7. Reports to the Pi

Per turnout. On hut 0's USB link they're sent on every change and **4 times a second** (every 250 ms).
On RS-485 a hut only answers the Pi's poll (rule 3 below).

**Ages, as multiples of the period (so nothing flaps):**
- **Polling period:** on RS-485 each hut is polled once per cycle, about 4 ms per node, so ≤ 160 ms
  for 40 nodes (study, "Polling time"). On hut 0's USB link the period is 250 ms.
- **The Pi:** a hut report is stale after **3 periods** (3 missed polls on RS-485, 750 ms on hut 0).
  A stale hut counts as lost: its blocks are UNKNOWN, its turnouts UNKNOWN (fouled), and its signals are
  taken as Stop.
- **The hut:** the Pi's feed is stale after 3 expected polls. The permit drops, and every signal shows
  439 (this is PR 129's watchdog, expressed as poll periods).

The report lines:

```
TO <name> <NORMAL|REVERSE|MOVING|UNKNOWN> IR <CLEAR|FOULED|UNKNOWN>
TOREFUSED <name> <FOULED|IR_UNKNOWN|POS_UNKNOWN|NOT_COMMISSIONED|ROUTE_LOCKED|BOOT_LOCKED> <gate requested>
```

(Testing & Automation's proposed form, plus ROUTE_LOCKED.) Plus the signal and lock lines from section 6,
and each hut's boot flag and reset counter, as in the study.

**Link:**
- **Hut 0 and the bench, now:** text lines on the Mega's USB serial, read by `mega_feed`, the port's
  single owner (CLAUDE.md "one owner each"). Nothing else opens the port. These are new lines in the
  existing feed, behind an opt-in flag until the bench passes. Hut 0 keeps working on USB throughout.
- **The planned huts (H1–H6, then the full layout):** the same content over **RS-485 (decided)**.
  The rules come from the Mega Firmware & Power Lamp session's bench result (PR 83; memory
  `mega-reset-bootloader-gap`):
  1. **The RS-485 transceiver goes on Serial1/2/3, never Serial0 (pins 0/1).** The stk500v2
     bootloader listens only on Serial0. A byte arriving during its wait after a reset kept it stuck
     (3 of 3 on the bench). On a daisy-chained bus every hut hears all traffic, so a hut that browned
     out would stick, with no DTR to free it. The standard map uses Serial1 (D18/D19, DE on D22).
     Serial0 stays USB, for flashing on the bench.
  2. **Recovery without DTR:** a remote hut can't be reset over USB, so it needs another path. Either
     the AVR hardware watchdog (bench-tested first, with the owner's OK), or a reset from the hut's
     own power.
  3. **Half-duplex, master/slave:** the Pi polls each hut by its id (= hut number, from the DIP
     switch). A hut answers only when polled and never sends on its own.

**How KITT reads them** (Testing & Automation's proposal; their PR does the Pi side):
- `link_layout` shows hut-reported positions; `<H>` is ignored for hut turnouts.
- The occupancy engine treats MOVING or UNKNOWN as "could be either way".
- `right_of_way.plan(...)` takes positions and IR from the hut. A planned throw is a request; REFUSED
  or UNKNOWN means the train holds.
- The supervised lap and drive replace the typed turnout checklist with "hut reports lined for this
  route" before ON and GO.
- The dispatcher grants a block only once every turnout on the route is reported lined.

**What KITT sends:** only `<T id 0>` and `<T id 1>`, two exact strings per turnout, from gated programs
(lap, drive, dispatcher), never from KITT LINK and never raw `<a>`. **New command strings need the
owner's yes** (permission-modes N8 already blocks raw `<a>`/`<A>`).

## 8. Pi offline

What still works:
- EX-RAIL routes send CLOSE/THROW.
- Every hut decodes them and refuses when fouled or unknown.
- Servos move only with the IR clear.

The gap: **EX-RAIL doesn't know a hut refused.** It carries on as if the points moved, and a train
could take the old path. The ways to close it:

| Option | How | Works with the Pi offline | Cost |
|---|---|---|---|
| **A. Routes wait for a "lined" sensor (recommended)** | Each EX-RAIL route that throws a turnout then waits (`AT`/`IF`) on a per-turnout "lined" sensor in the CSB1 before moving a train. With the Pi up, the Pi sets that sensor from the hut report. | **Fails safe**: with the Pi off nobody confirms, so trains hold at the route start | Pi → CSB1 sensor writes, `</ LATCH>`-style, which permission-modes N8 blocks today. New command string plus sketch change: owner's yes |
| B. Hut wired to a CSB1 input | A hut output per turnout ("lined and confirmed") wired to a CSB1 input pin, read by the route | Yes, fully | Only practical where the CSB1 is close (hut 0); 170 ft of wire per turnout isn't. CSB1 input pins and sketch change: owner's yes |
| C. No turnout routes without the Pi | EX-RAIL routes don't throw points; only Pi-supervised programs do | Fails safe (no routes run) | Loses "works with the Pi offline" for routes |

Recommended: **A everywhere, and B on the test table as well** (hut 0 now, H1/H2 next; they and the
CSB1 are on the same table), if the CSB1 has free inputs. The owner decides (Q3).

## 9. Grounding and power

From Full-Size Layout Design's review:
- **DCC side:** the optocoupler isolates the track. The BD20 detectors are current transformers, so
  they're isolated too. **No hut ground ever touches a rail, on any booster district.**
- **Hut logic:** each Mega has its own supply (owner). On the full layout that is a per-hut regulator
  from a 12 V accessory bus. LED and servo boards have their own 5 V regulator. All grounds within a
  hut are common.
- **Between huts on different districts:** the huts share only the accessory bus ground and the RS-485
  signal ground. Neither connects to a booster output. Run the RS-485 signal-ground pair through
  **100 Ω at each hut** (common RS-485 practice), so the Cat5e can't carry return current that belongs
  to the 12 V bus. Isolated transceivers in the huts are the fallback if noise shows up.
- **Pi end:** an isolated USB–RS-485 adapter, so the Pi/CSB1 ground isn't tied to the hut network.

## 10. Bench test: one test-table turnout (hut 0)

Rules for every step:
- **Owner's yes in this session** for each flash, each wire to the track, track power and each CSB1
  change.
- One person; on the test track no e-stop is needed (CLAUDE.md).
- The servo is **not** linked to real points until B8.

| Step | What | Pass | Needs the owner's yes for |
|---|---|---|---|
| B0 | Parts on hand: optocoupler + diode + resistors, one IR pair, one servo, one PCA9685, its 5 V supply, one position switch | owner confirms models | buying anything |
| B1 | Build the DCC input on a breadboard; connect it to the test track's bus, with **no loco on the track** | scope or LED shows the DCC signal at the Mega pin | wiring to the track, track power on |
| B2 | Flash a bench sketch (hut firmware, decode only, logging to USB under `mega_feed`'s opt-in flag). It acts on **one bench address only** (200/0 = hut 0's T1, linear 797, used by no route) and ignores 100/x and 101/x (see SAFETY). Send close/throw for the bench address | the hut logs 200/0 with gates 0 then 1; other addresses are ignored | the flash; the way the bench address is sent (a bench `TURNOUT` line in the sketch, or one approved command) |
| B3 | Add the IR pair, pulsed. Test clear, blocked (a car), room light, unplugged | CLEAR / FOULED / UNKNOWN / UNKNOWN as in section 3 | — |
| B4 | Add the PCA9685 and the servo (on the bench, not the points). Set end points; throw with the IR clear, then with it blocked. Check whether a turnout holds its points with pulses off | moves slowly when clear; refuses when fouled or unknown, with TOREFUSED logged; hold-or-release decided per turnout | whether pulses stop after a move |
| B5 | Add the position switch; jam the servo by hand mid-move; unplug the switch | NORMAL/REVERSE only from the switch; jam → UNKNOWN after the time-out; unplugged → UNKNOWN | — |
| B6 | Power-up and reset: cut and restore the Mega's power; reset the Mega with the PCA9685 powered | no snap; it starts from the sensed position; UNKNOWN until the switch is read | — |
| B6b | Signals and locking, with one light board and one signal on the bench. Clear the signal (fresh LOCK ROUTE + ASPECT), then: send a throw for the other position; block the IR; take the signal back to Stop and stand a **car-to-car gap over the IR beam** with cars still on the points; feed "approach EMPTY", then "approach UNKNOWN"; repeat with the Pi feed cut; reboot the hut; hang the firmware on purpose | the other-position throw is refused (ROUTE_LOCKED) and 439 is forced at once; the gap does **not** release the lock; it releases only with the section EMPTY + IR CLEAR + train beyond, or approach EMPTY; with UNKNOWN or the Pi cut it stays locked (only the hut's own BD20 empty releases it); boot comes up with the points locked and every signal at 439; the hang goes dark and resets | — |
| B7 | Pi offline: stop `mega_feed` and KITT; send CLOSE/THROW from the CSB1 | the hut still refuses when fouled; the servo moves only when clear | — |
| B8 | Fit the servo and switch to real T1 on hut 0 (200/0). When the planned H1 exists, the same circuit moves there as 201/0 | as B4–B6 on the real points; only after the owner has decided ROUTE(101) (SAFETY) | fitting to the layout; the address; any ROUTE change |

After B8 passes: copy the same firmware and circuit to T2–T4, then to the full-size huts.

## Open questions for the owner

| # | Question |
|---|---|
| Q1 | Which IR pair, break-beam or reflective (exact model)? |
| Q2 | Which position switch per turnout (microswitch, reed + magnet; one contact or two)? |
| Q3 | Pi-offline feedback: A (routes wait for a "lined" sensor set by the Pi), plus B on the test table, or another option? |
| Q4 | A turnout that becomes fouled mid-move: stop where it is (proposed), or finish the move? |
| Q5 | Address plan: board address 200 + hut number, sub-addresses 0–3 per hut (needs CSB1 sketch changes for T1–T4)? |
| Q6 | Which PCA9685 board (a photo or a link)? |
| Q7 | **SAFETY:** the 6313 lap's `ROUTE(101)` CLOSE(1)/CLOSE(2): change the route, or require "lined" before GO? No hut acts on 100/x or 101/x until this is decided |
| Q10 | A turnout locked (route or boot lock) with the Pi offline: who may release it by hand, and with what check? |
| Q12 | Hut reset for signal-driving huts: AVR watchdog (after a bench test) or an external keep-alive on OE? |
| Q11 | Approach-locking time (30 s proposed)? |
| Q9 | After a throw: release the servo (only where the turnout holds its own points) or keep holding? |
| Q8 | When hut 0 moves from USB to RS-485 (the hut pin map itself is approved) |

## Who does what

| Session | Part |
|---|---|
| Block Controller Hut | this design, hut firmware, the hut CAD |
| Turnout Servos | servo end points and power-up behaviour, on the bench |
| Testing & Automation | the Pi side: `<T>` strings, reading reports in link_layout, occupancy, right of way, lap/drive checks |
| Hardware Architecture & Pin Map | pins (DCC in D2, IR emitters D23, servo OE D46), I2C 0x42, the hut-0 pin map, inventory items |
| Component Datasheets | part files: optocoupler, diode, PCA9685, IR pair and switch once chosen |
| Cirkitt Designer | the DCC input and servo wiring in the model, ERC |
| Turnout Stop Lights | signal aspects (PR 129); light boards 0x48–0x4B, OE on A13, never All Call; agreeing the section 6 interface |
