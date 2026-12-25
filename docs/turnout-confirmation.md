# Turnout lined confirmation for EX-RAIL (design)

**SAFETY. Design only.** Nothing here is built, flashed or tested on hardware. The power ban stands
(D-215 as amended by D-451; `CLAUDE.md`, "No power after the fault"). Task: `T-turnout-confirmation`,
step 2, issue #273.

**The rule (D-249).** EX-RAIL moves a train through a turnout only while it holds a current, positive
"lined" confirmation for that turnout, in the position the route needs. Refused, lost, unknown, stale,
Pi down: all of these mean no confirmation, and the train waits or stops.

## How to read this

- **D-**, **M-** and **Q-** numbers are in `decisions.md` and `questions.md` on the `coordination` branch.
- **P5-** numbers are findings in `review/phase5-step2-communications-2026-12-22.md` there.
- **[S file:line]** is the DCC-EX CommandStation-EX source at tag `v5.6.6-Prod` (commit `289a42e5`), read for
  this design. The replacement EX-CSB1's firmware version is not known (H3). Step 1 of the task checks it, and
  every [S] statement must be checked again if the version differs.
- **[#263]** is the open CROR signal design PR at `c3d06925`. It is proposed, not decided.
- **(R)** marks the author's own reasoning or proposal. No decision, review or source states it.
- "Pi" means the one Pi process that holds the EX-CSB1 port. "Controller" means the turnout's own board.

## 1. Summary

1. The turnout's controller senses the points and the IR beam. The Pi turns that into latches on the CSB1.
2. Each latch lasts about a second unless the Pi repeats it. An EX-RAIL task on the CSB1 clears it when the
   repeats stop (D-400).
3. A second expiry, for the Pi itself, e-stops every loco when the Pi stops refreshing it (D-441, D-670).
4. Before a train starts, EX-RAIL clears each latch itself and waits for the Pi to set it again, twice. An old
   latch can therefore not release a train.
5. While the train moves, EX-RAIL watches every turnout still ahead of it or under it. Losing one e-stops the
   train, keeps its track reserved, and raises an alert.
6. Every throw the CSB1 can see also sets a "thrown" flag that the Pi cannot clear. A moving train stops on it.

Three findings change work outside this document:

- **KITT's own stop and clear sequences would switch the expiry off.** `</ KILL ALL>` deletes every EX-RAIL task,
  the expiry tasks included, and does not clear the latches. The lap sends it in its clear step *before
  power-on* as well as when it stops. The drive and its guardian reuse those sequences (section 7).
- **A train fouls the IR beam of the turnout it is crossing.** If "IR clear" were required to the end, every
  train would e-stop itself on the points. Section 6 gives the rule this needs, and what it depends on.
- **Nothing on the CSB1 stops a hand throttle from driving over an unlined turnout.** The latch only governs
  EX-RAIL sequences (section 8).

## 2. What the latch is, from the source

| Fact | Source | What it means here |
|---|---|---|
| `</ LATCH id>` and `</ UNLATCH id>` set and clear one flag bit | [S EXRAIL2Parser.cpp:349-353] | The Pi can set and clear a confirmation |
| Only ids 0 to 255 exist; for any other id the CSB1 answers `<X>` | [S EXRAIL2.h:174; EXRAIL2.cpp:1359-1360; DCCEXParser.cpp:970-973] | Ids are scarce (section 3) |
| Success gives no reply | [S EXRAIL2Parser.cpp:49-51] | Silence is not proof. `</>` lists latches and tasks |
| All flags are zeroed when EX-RAIL starts | [S EXRAIL2.cpp:195] | At CSB1 boot every latch starts cleared |
| Latches do not age | No timer touches the flag in EXRAIL2.cpp | The expiry has to be built (D-400) |
| `IF(id)` and `AT(id)` are true if the latch is set **or** the real pin with that number reads active | [S EXRAIL2.cpp:457-468] | A latch id must have no device on it |
| `IF(-id)` is true when that pin reads *inactive* | [S EXRAIL2.cpp:464-465] | Never use a negative latch id: with nothing set it reads "lined" |
| `ATTIMEOUT` tests its sensor about every 50 ms | [S EXRAIL2.cpp:745-752] | The time resolution of the expiry |
| EX-RAIL runs one step of one task in each pass of the main loop, and serial commands are read between passes | [S EXRAIL2.cpp:527-534; CommandStation-EX.ino:189, 208] | Two tests in a sequence are never at the same instant |

A turnout's state in the CSB1 (`IFTHROWN`, `IFCLOSED`, `<H>`) is only the last command, never the points
(`review/q033-open-facts-2026-12-19.md`, fact 4). It is never used as confirmation.

## 3. Latch ids

Five ids for each turnout, on a base of `200 + 5 x (turnout number - 1)` (R):

| Offset | Name | Set by | Meaning |
|---|---|---|---|
| +0 | `LINED_N` | Pi | Points proven **normal** (closed), IR clear, reports fresh |
| +1 | `LINED_R` | Pi | Points proven **reverse** (thrown), IR clear, reports fresh |
| +2 | `PASS` | Pi | The route's own train is crossing: IR fouled by it, points still proven (section 6) |
| +3 | `FRESH` | Pi | "I have just repeated this turnout's state." The expiry task uses it up |
| +4 | `THROWN` | CSB1 only | A throw was commanded since the last gate. Stays set until a gate clears it (5.3) |

| Turnout | LINED_N | LINED_R | PASS | FRESH | THROWN |
|---|---|---|---|---|---|
| T1 | 200 | 201 | 202 | 203 | 204 |
| T2 | 205 | 206 | 207 | 208 | 209 |
| T3 | 210 | 211 | 212 | 213 | 214 |
| T4 | 215 | 216 | 217 | 218 | 219 |

For the whole layout:

| Id | Name | Set by | Meaning |
|---|---|---|---|
| 199 | `ALIVE` | CSB1 only | The Pi is refreshing. Watched by every moving train, and never cleared by a gate |
| 196 | `ALIVE_PROOF` | CSB1 only | The same, for gates to clear and wait on |
| 255 | `ALIVE_FRESH` | Pi | "The Pi is alive." The Pi-alive task uses it up |

**Why this range.** On the CSB1 (an ESP32) the low pin numbers are the board's own pins, 40 to 42 are named in the
flashed sketch, and DCC-EX claims 100 to 131 and 164 to 195 by default for servo and input boards
[S IODevice.cpp:54, 80-97]. That leaves 43 to 99, 132 to 163 and 196 to 255.

**Reservations.** A reservation is another bit of the same numbered flag [S EXRAIL2.h:163-165], so a latch and a
reservation may share a number, but a *block* and a *turnout* reservation may not. Blocks already use the low
numbers. A turnout is therefore reserved on its base id (200 for T1), not on its turnout number.

**Rules for the ids** (R):

- No device may ever be defined on 196 to 255. Step 1 lists the CSB1's devices (`<D HAL SHOW>`) and records that.
- One table in the repo holds the ids. The sketch and the Pi are both checked against it by a unit test.
- The ids only the CSB1 sets are kept more than one damaged bit away from the ids the Pi sends for "alive".
- The range holds 11 turnouts. The expiring "block clear" latches of D-587, and any the signal design needs, come
  from 55 to 99 and 132 to 163. (43 to 54 is left out: a turnout id with a digit lost can land there.)
- If the full layout needs more, DCC-EX has `Bitmap` pins that hold a value with no hardware
  [S IO_Bitmap.h:26-41] and can lie above 255. They are set by a different command, so that would change D-249's
  first build and goes back to the owner.

## 4. The Pi: when it sets and clears

### 4.1 What the Pi needs from each turnout

One state record per turnout, whatever carries it (Q-033 and Q-044, section 12):

- position: `NORMAL`, `REVERSE`, `MOVING` or `UNKNOWN`, from the two end-of-travel contacts (D-395, D-567);
- IR: `CLEAR`, `FOULED` or `UNKNOWN`;
- district live or not (D-412, D-589);
- a sequence counter that advances on every report, and a boot counter (P5-105);
- the id of the reporting controller, matched to the turnout it was commissioned for (P5-106).

The Pi stamps each record with its own monotonic clock when it arrives. A record is **fresh** only if its sequence
advanced and its age is within the limit in section 9. A repeated or backward sequence is stale (P5-105).

### 4.2 Set

The Pi sets `LINED_N` or `LINED_R` only when **all** of these hold in the newest record:

1. the position is the one the latch names, never the position that was commanded;
2. the IR is `CLEAR`;
3. the district is live;
4. the record is fresh, and comes from the expected controller;
5. there is no gateway error or overrun since that record;
6. the CSB1 is answering, and has not restarted since the Pi last checked it;
7. after any throw the Pi knows of, the record arrived at least the settle time (section 9) after that throw.

The Pi does not see every throw, because EX-RAIL can throw without telling it. `THROWN` (5.3) covers that.

### 4.3 Clear

The Pi sends `</ UNLATCH>` for that turnout's `LINED_N`, `LINED_R` and `PASS` at once, without waiting for the next
repeat, on any of:

- a throw request for the turnout, from any source the Pi can see;
- a refusal reported by the controller;
- position `MOVING` or `UNKNOWN`, both contacts made, or neither made;
- IR `FOULED` or `UNKNOWN` (section 6 covers the route's own train);
- the district not live;
- the controller silent past the age limit, or its boot counter changed;
- the gateway or feed lost, or in error (then for every turnout);
- the Pi's port owner starting, stopping or reconnecting (for every turnout, before anything else is sent);
- a CSB1 restart (for every turnout).

The port owner keeps no lined state across a restart (P5-104). It starts from "nothing is lined" and needs new
records.

### 4.4 Repeat the whole state, not only the changes

`UNLATCH` gets no reply, so one lost on the wire would leave a latch set while the Pi believes it is clear. Every
refresh therefore states the turnout's complete state (R):

| State | Sent on every refresh, in this order |
|---|---|
| Lined normal | `UNLATCH LINED_R`, `LATCH FRESH`, `LATCH LINED_N`, `UNLATCH PASS` |
| Lined reverse | `UNLATCH LINED_N`, `LATCH FRESH`, `LATCH LINED_R`, `UNLATCH PASS` |
| Own train passing | `LATCH FRESH`, `LATCH PASS`, `UNLATCH LINED_N`, `UNLATCH LINED_R` |
| Anything else | `UNLATCH LINED_N`, `UNLATCH LINED_R`, `UNLATCH PASS`, and no `FRESH` |

- The order matters. The new confirmation is set before the old one is cleared, so a good train never sees a gap.
- A lost command is repaired by the next refresh. One damaged into another turnout's id is undone by that turnout's
  own refresh. One damaged into an id nobody refreshes is found by the `</>` check (section 7, rule 4).
- `LINED_N` and `LINED_R` both set is a contradiction and counts as not lined (D-001).
- One `<X>` reply is treated as a lost command. Two in a row make the Pi stop refreshing and raise an alert.

**The refresh must come from the loop that does the checking.** It is sent by the same loop that reads the records
and judges their age, never by a timer or thread of its own. Otherwise a hung check could leave a healthy-looking
refresh running, which P5-103 names as the main risk.

## 5. The CSB1: expiry, gate and watch

The listings show the logic. They are not compiled and are not for flashing. The sketch change is step 4 of the
task, with its own PR, the owner's yes and a firmware backup first.

### 5.1 Lined expiry, one task per turnout (D-400)

```cpp
AUTOSTART SEQUENCE(901)            // T1
  ATTIMEOUT(T1_FRESH, 1000)        // wait up to 1 s for a repeat
  IFTIMEOUT
    UNLATCH(T1_LINED_N) UNLATCH(T1_LINED_R) UNLATCH(T1_PASS)
  ELSE
    UNLATCH(T1_FRESH)              // use it up, so the next one must be new
  ENDIF
FOLLOW(901)
```

**This task only ever clears.** It never sets a confirmation. If it did, a clear from the Pi could land between its
test and its set, and the latch would come back on after the Pi had withdrawn it (R).

One task per turnout, not one for all, covers a case the Pi-alive expiry cannot: the Pi runs, but has stopped
confirming one turnout and its `UNLATCH` was lost.

### 5.2 Pi-alive expiry (D-441, D-670)

```cpp
AUTOSTART SEQUENCE(900)
  ATTIMEOUT(ALIVE_FRESH, 1000)
  IFTIMEOUT
    UNLATCH(ALIVE) UNLATCH(ALIVE_PROOF)
    ESTOPALL                       // repeats about every second until the Pi is back
  ELSE
    UNLATCH(ALIVE_FRESH)
    LATCH(ALIVE) LATCH(ALIVE_PROOF)
  ENDIF
FOLLOW(900)
```

- It covers **every** motion the Pi commands or holds, by hand or automatic, whether or not signals are lit (D-670).
- `ESTOPALL` sets each loco's stored speed to emergency stop [S DCC.cpp:1203-1213]. `ESTOP_PAUSE` is not used: its
  release lets every loco take up its old speed again [S DCC.cpp:1191-1201]. D-441 forbids that for the TRACK POWER
  STOP, and the same reason applies here (R).
- `ESTOPALL` does not end EX-RAIL sequences, so one could drive its loco off again. Two things act against that: it
  repeats while the Pi is away, and every KITT sequence ends itself when `ALIVE` is lost (5.5).
- When the Pi comes back, nothing may move by itself. A person starts the next move.
- The Pi sends `ALIVE_FRESH` only while its control loop is turning, the CSB1 is answering, and the program that is
  driving (lap, drive, dispatcher) is alive. P5-103 proposes to stop it as well when *any* turnout or occupancy
  feed is stale. This design lets each stale turnout expire alone, so one dead controller stops the trains that
  need it and not the whole layout (R; section 12).

### 5.3 A throw marks the turnout on the CSB1 itself

A throw can come from EX-RAIL, the Pi or a console. The CSB1 must not wait for the Pi to notice. Each turnout gets two
handlers, `ONACTIVATE` and `ONDEACTIVATE` on its DCC address. Each one latches `THROWN`, then unlatches `LINED_N`,
`LINED_R` and `PASS`.

**Why `THROWN` is needed.** Clearing LINED is not enough. Until the controller reports movement, the Pi's newest
record still says "normal, clear, fresh", so its next refresh can set LINED again within 0.3 s. A watch that looks a
few times a second could miss the gap. `THROWN` stays set, the Pi never touches it, and only a gate that holds the
turnout's reservation clears it.

What the handlers catch and miss:

- They catch a turnout command (`<T>`, `THROW`, `CLOSE`) on a DCC accessory turnout, which sends an accessory command
  [S Turnouts.cpp:378-387], and `<a>`, because an accessory command raises the event [S DCC.cpp:402-404].
- They miss raw packets (`<M>`, `<P>`), extended accessory packets (`<A>`) and an "off only" accessory command. KITT's
  Throttle refuses to send those by hand (`services/pi_services/throttle_modes.py`). For these, only the controller's
  report shows the movement.
- A second identical event is dropped while the handler for the first still runs [S EXRAIL2.cpp:1613-1623]. The
  handler is four steps with no wait, and `THROWN` is its first step, so the mark is made either way.

### 5.4 The gate: before a train starts

Run with the train standing, for every turnout between it and its next stopping point. "Wanted" is the position the
route needs. "Confirm" means: clear the latch, wait for the Pi to set it, wait 1.5 s, clear it, wait for it again. The
pause is longer than a record may live (1.25 s), so the two confirmations rest on two different reports.

1. **Pi alive.** Clear `ALIVE_PROOF` and wait for it to come back. This proves that the Pi is refreshing *and* that the
   expiry task runs. A gate never clears `ALIVE`, because trains already moving are watching it.
2. **Reserve** the blocks and turnouts with `IFRESERVE`, which does not wait. `RESERVE` would wait for ever
   [S EXRAIL2.cpp:705-712]. If one is taken, free those this sequence has just taken, and refuse.
3. **Look for a real pin.** Unlatch both LINED ids and test them at once. If one still reads set, try once more, because a
   refresh can land in that instant, then refuse. This is a partial check. The device list in section 3 is the real one.
4. **Throw only if needed, and only with a proven clear beam.** Confirm whichever position the Pi reports.
   - Wanted: no throw.
   - The other one: the points are known and the beam is clear, so clear `THROWN`, then send `THROW` or `CLOSE`.
     `THROWN` must come back within 1 s, which proves the handler works. If it does not, refuse.
   - Neither: refuse. EX-RAIL never throws points whose IR or position is not known (D-001).

   The controller makes its own IR check as well and may still refuse (D-204). [#263] section 3.5 proposes stricter
   conditions for a throw near a train. Those would add to this step, not replace it.
5. **Clear `THROWN`, then wait the settle time** (2.0 s), thrown or not. After that no record from before any earlier throw is
   still in use. A throw from now on sets `THROWN` again, and it stays set.
6. **Confirm the wanted position.** The other position must not be set.
7. **The turnout's expiry task must be running.** Its `FRESH` flag must be used up within 0.2 s of the last confirmation. If
   it stays set, the task is dead: refuse.
8. **Last look.** When every turnout has passed, test for each one that the wanted latch is set, and that the other position and
   `THROWN` are not. Test `ALIVE`. Then give the first speed command and go straight into the watch (5.5).

The tests in step 8 run one after another, so a confirmation can be lost between its test and the start. The first round of
the watch catches that, and the train has then moved for one round only.

**Waiting has a limit**, proposed 30 s for each turnout (R). On a refusal or a timeout the sequence frees what it took, since the
train has not moved, prints the reason and ends. It does not wait on, to start a train later when nobody expects it.

Because EX-RAIL clears the latches itself, the gate does not depend on the expiry having worked. A latch left over from a
crash, a killed task or an earlier run is wiped before it can be read.

### 5.5 The watch: while the train moves

The sequence that drives the train checks these continually, including while it waits for a sensor or a delay:

- `ALIVE` is set;
- for each turnout ahead of the train or under it:
  - the wanted LINED latch **or** `PASS` is set. If neither, read the pair once more before stopping, because the Pi may be
    changing from one to the other between the two reads;
  - the LINED latch of the other position is not set;
  - `THROWN` is not set.

A plain `AT(sensor)` or a long `DELAY` would stop the checking. Each wait therefore becomes a loop of short waits
(about 0.1 s) with the checks between them. A turnout leaves the watch, and its reservation is freed, only when
the train is proven clear of it, never after a time.

### 5.6 Stop sequence when a confirmation is lost mid-route

1. **`ESTOP`** the train. Speed 1 skips command-station momentum [S DCC.cpp:125-131]. `STOP` would ramp down and
   run further.
2. **Keep every reservation.** The train may stand on or foul the points.
3. **Throw nothing.**
4. **Alert.** Print one fixed line naming the turnout, for the Pi to show and log.
5. **End.** The sequence stays ended. If the confirmation comes back, the train does **not** go on.
6. **A person** looks, then clears the train and its reservations (D-001: stop and alert, never assume).

If the cause is a **dead district**, D-589 (PQ-117 (b)) already decides more: e-stop *every* loco and power off that output.

The Pi, if it is running, also acts on its own evidence. An e-stop is a DCC message, so it works only if the loco receives
it. The latching TRACK POWER STOP (D-441) in a person's reach is what remains when it does not.

## 6. The train's own passage

The packet asks for "IR clear" to set the latch, and for the stop sequence when the latch is lost mid-route. Taken
literally, a train that reaches the points fouls their beam, loses the latch and e-stops on the points, every time.

The rule (R):

- **Until the train reaches the points**, a foul is a foul. The latch is lost and the train stops.
- **When the foul is this train's own**, the Pi sets `PASS` in the same refresh that clears LINED. The watch accepts `PASS`
  in place of LINED.
- `PASS` may follow only a LINED latch that was current just before, and stands for that same position. It cannot start from
  "not lined", and never moves from one position to the other.
- `PASS` still needs the points proven in that position, the district live and the record fresh. If the points
  move or go unknown under the train, `PASS` is cleared and the train stops.
- `PASS` never counts at a gate. It cannot start a train.
- `PASS` is given only for the train and position of the route that holds the reservation. The Pi has to be told which
  route that is. It knows the route it started, and EX-RAIL prints a fixed line when a gate releases a train.

**How the Pi recognises its own train is not settled.** A guess from time is not enough. [#263] section 3.9 proposes a test
in two parts: a pass may *begin* only if the foul comes within a counted distance band, and it is *pending*, with the
train held to creep speed, until the block past the points goes occupied. This design needs the first part judged at
the moment of the foul, in the same loop. `PASS` then covers the pending time, the train creeps, and `PASS` is
withdrawn if the second part does not follow. At a trailing signal [#263] has the two events in the other order.
Whatever is approved there is adopted here, with no second rule. It has to supply that pending state.

**Until that exists, `PASS` is never sent.** Trains then stop when they foul the beam, so no automated run can pass
a turnout. That is a real limit of this design as it stands, and it fails toward a stop.

## 7. `KILL ALL`, `PAUSE` and `RESUME`

**`</ KILL ALL>` deletes every EX-RAIL task** [S EXRAIL2Parser.cpp:319-322]. The e-stop it gives reaches only locos that
a task was driving [S EXRAIL2.cpp:433-437]. Afterwards both expiries are gone, and latches and reservations stay as they
were. A hand-driven loco then has no Pi-alive stop at all. [#263] section 3.9 found the same for its own tasks.

On `main` today, `services/pi_services/supervised_lap.py:167-168` sends it in **both** the clear step before power-on and
the stop sequence. `supervised_drive.py:241` and `drive_guardian.py` reuse them. So with the expiry flashed and the
Pi code unchanged, every lap and drive would switch the expiry off before it moved.

Rules (R), for step 3:

1. The clear step before power-on no longer sends `KILL ALL`.
2. A stop sequence sends `<!>` **before** `KILL ALL`, and again after it, then the pause and power off. Today `KILL ALL` comes
   first. If the Pi died right after it, a hand-driven loco would keep its speed with no expiry left to stop it.
3. After any `KILL ALL`, track power is not turned on again until the CSB1 has been restarted. That brings back the
   tasks and clears every latch and reservation. Starting the tasks again by hand could leave two copies.
4. Before power-on, and every few seconds after it, the Pi reads `</>`. It checks that each expiry task is there exactly once
   and that no unexpected latch is set. The list shows no sequence numbers [S EXRAIL2Parser.cpp:212-227], so a task is
   recognised by the `FRESH` id it is waiting on. A task between two waits can look missing, so the Pi reads again
   before it acts. If the fault stays, it runs the stop sequence.
5. `</ PAUSE>` freezes the expiry with everything else, and `</ RESUME>` gives task-driven locos their old speed back
   [S EXRAIL2Parser.cpp:271-296; EXRAIL2.cpp:517-525]. KITT never sends either.
6. The Throttle's allowlist accepts `PAUSE`, `KILL ALL` and `KILL n` today. It must refuse `PAUSE` and `KILL n`, and
   treat `KILL ALL` as in 2 and 3.

## 8. What the latch does not protect

- **Hand driving.** A `<t>` speed command checks nothing in EX-RAIL. For a hand drive from the Pi, the drive process has
  to make the same checks from the same records and refuse or stop. The supervised drive on the test oval keeps its
  named exception (D-317).
- **A console with the Pi disconnected.** The Pi holds the CSB1's USB port, and `kitt/ex-csb1/myConfig.h` has WiFi and
  Ethernet off, so a console normally means the Pi is not connected. Then the task in 5.2 e-stops every loco about
  once a second. **That interrupts console driving. It does not prevent it.** A throttle can start a loco again straight
  after an e-stop [S DCC.cpp:1191-1194], and it then runs until the next one, up to about 1.1 s later: about 340 mm
  at 60 scale mph, and again with every new command. Such a train can be walked over an unlined turnout (OQ-1).
- **A person who types `LATCH` or `KILL ALL` at a console.** Nothing in DCC-EX prevents that. P5-104 asks that the
  Throttle's refusal of `LATCH` and `UNLATCH` becomes permanent, and this design depends on that.
- **A hand throw under a moving train.** `THROWN` stops an EX-RAIL train within one round of the watch, but a train
  already close cannot stop in time. The controller's own refusal while its IR is fouled is the protection there (D-204,
  D-548). A throw by raw packet is seen only when the controller reports it.
- **A controller that lies.** If both contacts and the IR report wrongly but consistently, the Pi confirms a turnout
  that is not lined. That is guarded in the controller's design and its commissioning (D-329, D-395, P5-106).
- **A CSB1 that hangs.** Nothing in this design runs then. The TRACK POWER STOP is the stop.

## 9. Times

All of these are proposals (R), to be measured on the bench before use. D-400 and D-441 require expiries and set no
number.

| Time | Proposed | Why |
|---|---|---|
| Controller report period | 0.5 s, plus at once on any change | Faster than the 1 s that [#263] assumes. Belongs in the CAN message specification (P5-105) |
| Oldest record the Pi accepts | 1.25 s from arrival | Rides out one missed report |
| Pi refresh period | 0.3 s, and at once on any clear | Three refreshes in one expiry (P5-103 asks for at least two) |
| CSB1 expiry, lined and Pi-alive | 1.0 s (up to 1.1 s with the 50 ms test steps) | Short, but rides out two lost refreshes |
| Settle time after a throw | 2.0 s | Longer than 1.25 s + 0.3 s |
| Pause between two confirmations | 1.5 s | Longer than 1.25 s |
| Longest wait for the points after a throw | 10 s | Must exceed the slowest real throw. Bench |
| One round of the watch | 0.2 s | Target: 0.1 s of waiting, plus steps x tasks x loop time. Bench |

The oldest report a LINED latch can rest on is 1.25 + 1.1 = 2.35 s, counted from its arrival at the Pi. That is inside the 2.5 s
that [#263] section 3.4 proposes, with little to spare.

**From the event to the CSB1's stop command (nominal):**

| Event | Time |
|---|---|
| A throw the CSB1 sees | 0.2 s |
| The controller reports a loss | 0.2 s after the report reaches the CSB1, or 0.5 s if one `UNLATCH` is lost |
| The Pi stops | 1.1 s, by `ESTOPALL` |
| The controller goes silent | 1.25 + 0.3 + 0.2 = 1.75 s, or 2.05 s if one `UNLATCH` is lost |
| The controller goes silent, and the Pi stops just before it would notice | 1.25 + 1.1 = 2.35 s |
| The controller goes silent, and every `UNLATCH` is lost | 1.25 + 1.1 + 0.2 = **2.55 s** |

These leave out two delays nobody has measured: from the controller to the Pi, and the few extra loop passes each EX-RAIL
step takes. This design allows 0.15 s for both together and works with **2.7 s**. The bench figure replaces it.

**This sets a distance.** Speed in HO is 5.13 mm/s for each scale mph (1:87.1). In 2.7 s a train covers:

| Scale speed | Distance in 2.7 s |
|---|---|
| 15 mph | 208 mm (8.2 in) |
| 30 mph | 416 mm (16.4 in) |
| 60 mph | 831 mm (32.7 in) |

The loco's own stopping distance comes on top and has not been measured. A train that waits for a turnout must stop at
least that far before it, or run slower. On the oval, where a straight is about 46 in long
(`kitt/layouts/oval-4x8/README.md`), 60 scale mph would leave little room. A train closer than that when the
confirmation is lost can reach the points, and this design does not claim otherwise.

**Serial load.** One turnout's refresh is 56 characters. Four turnouts and the Pi-alive flag are 237 characters every
0.3 s, about 7 % of 115,200 baud. Eleven turnouts would take about 18 %. The `</>` reply comes on top, in the other direction.
The refreshes should be spread over the period and not sent as one block: the CSB1 handles one command per pass of its
main loop [S SerialManager.cpp:143-148], and its receive buffer has not been checked.

## 10. One port owner

- Only the process that holds the CSB1 port sends these commands (`CLAUDE.md`, "Serial ports: one owner each"). No
  second program opens the port to refresh a latch.
- The turnout records reach that process from the program that reads the controllers. The feed is one-way. KITT LINK
  shows the state and never supplies it, because it is not a safety device.
- The allowed commands are exact strings generated from the id table: `LATCH` and `UNLATCH` for the Pi's own ids, and
  nothing wider. `ALIVE`, `ALIVE_PROOF` and `THROWN` are not among them, since only the CSB1 sets them. The allowlist
  changes only through an owner-approved PR (D-249, D-255).
- When the port changes hands, both expiries run out and everything stops. That is safe. But today the lap, the drive
  and the dispatcher each open the port for themselves, so the refresher would have to be in each one. P5-103
  proposes one standing owner that the others ask. This design works with either and is simpler and easier to
  test with one (section 12).
- The refresh must go to the command station, never to the booster CSB1 (D-440). If it goes to the wrong board, the
  command station sees no refresh and stops everything.

## 11. What happens when things fail

| Failure | Result |
|---|---|
| Pi loses power, hangs, or its USB is pulled | All locos e-stopped in about 1.1 s. All lined latches clear. No route can start |
| Port owner crashes and restarts | As above. It clears every latch first and needs new records. Nothing resumes |
| CSB1 restarts | Latches start cleared. Track power stays off until a person turns it on (sketch `AUTOSTART POWEROFF`) |
| Controller dies or its cable is cut | Its turnout expires, and its whole block counts as occupied (D-567 JQ-5). On the oval a curve block holds two turnouts, so routes through the other one stop too |
| Gateway fails | Every turnout becomes not lined |
| District dead | Not lined, and D-589 applies: every loco e-stopped, that output powered off |
| Throw refused | The points stay, the wanted latch never comes, the gate times out and the train stands |
| Points stop half way | Position `UNKNOWN`, not lined. EX-RAIL will not throw them again without a person |
| Points moved by hand | Reported at once, latch cleared, a moving train on that route e-stops |
| `UNLATCH` lost on the wire | Repeated within 0.3 s. If the Pi also stops, it expires |
| An expiry task is killed | The next gate refuses. The Pi's `</>` check finds it within seconds |
| Expiry task killed **and** Pi stopped while a train moves | Not covered. Two faults, as long as rule 2 of section 7 is followed. TRACK POWER STOP |

**Pi offline is the intended "everything waits" state** (D-249, D-587). A CSB1-side source that would work without the Pi
(route c) is not planned for now, so runs through turnouts stay supervised (D-587, PQ-103). That narrows step 5 of the
task packet.

## 12. Open points

**For the owner (SAFETY):**

- **OQ-1. Console driving with the Pi off.** While the Pi is not refreshing, should the CSB1 e-stop every loco about once a
  second from power-up on, even one driven from a console? This goes further than D-441 and D-670, which speak of
  motion the Pi commands or holds. *Proposed: yes.* It makes console driving impractical but does not block it. A true
  block exists in DCC-EX (`ESTOP_PAUSE`), but releasing it gives every loco its old speed back, so it would need its own design.
  The cost either way is that no loco runs properly without the Pi, not even for a quick test.
- **OQ-2. How much stops when one turnout is lost.** Only the train that needs it, with track power left on, or every
  train? *Proposed: only that train.* Already decided and not part of this question: every train stops if the Pi is lost
  (D-441) or a district is dead (D-589).
- **OQ-3. The train's own passage.** Is it accepted that a recognised train may keep moving over a beam it fouls itself,
  on the points' position alone (section 6)? *Proposed: yes, with the recognition test from #263 once approved.* If
  not, EX-RAIL cannot take a train through a turnout at all.

**For Ron:**

- One standing port owner (P5-103) before step 3, or the refresher in each program?
- Pi-alive refresh: stop it on any stale feed (P5-103), or let each turnout expire alone (5.2)?
- The times in section 9, together with the CAN message specification (P5-105) and #263 section 3.4.
- Latch ids shared with the signal design and the "block clear" latches.
- D-302's lap work: `ROUTE(101)` and routes 1 to 3 set turnouts with no gate. They need section 5.4 before a lap can run.

**Q-033 (turnout controller).** `questions.md` records it as answered by D-330: one controller per turnout, with the
oval on hut 0 first. D-408 later gave each oval turnout its own Mega, as a working assumption until the Phase 5
evaluation. This design needs only the record in 4.1 and works with any type (D-204).

**Q-044 (how the reports travel).** Deferred until after Phase 5. D-400 and D-587 assume CAN with a listen-only gateway.
Another carrier would change the record's transport and the report time, not the latches.

## 13. What has to be proven before use

Step 1, when the replacement CSB1 is here: the firmware version; `LATCH`, `UNLATCH`, `IF`, `ATTIMEOUT` and `</>` behave
as in section 2; no device on 196 to 255.

With fakes, in step 3: every row of 4.2 and 4.3; stale, repeated and backward sequences; a lost command; both positions
set; a record from before a throw; the PASS and LINED handover both ways; a restart of either side; the order of the stop
sequence; exact allowlist; id table equal to the sketch.

On the bench with no train, after the power ban is lifted and with the yes `CLAUDE.md` requires:

1. Stop the Pi process, freeze it, pull the USB on each side of the isolator, cut the Pi's power. Record the time to
   `ESTOPALL` for each.
2. Stop one controller, unplug one contact, block one beam, cut the gateway. Record the time to not lined.
3. Throw by every route while a sequence waits at a gate and while one is in its watch loop.
4. Run one sequence in its watch loop while another passes a gate. The first must not stop.
5. Send `KILL ALL`, then try to start a route. It must refuse.
6. Leave a latch set, kill its expiry task, then try to start a route. It must refuse.
7. Measure the longest pass of the main loop with every task running.

**Order of rollout** (R). The Pi code comes first, then the sketch. With the new Pi code and the old sketch, rule 4 of
section 7 finds no expiry tasks and refuses power-on. With the new sketch and the old Pi code, every loco is e-stopped once
a second. Both are safe, but nothing runs until both are in.

## 14. How this was checked

One adversarial check was made on the first draft, from the source only. It found five must-fix defects, ten lesser ones
and some minor points, and all of them are answered in this text. The changes made in answer to it, `THROWN` and the new gate order above all, have
been stepped through by the author but not checked a second time. Nothing has been compiled or run.
