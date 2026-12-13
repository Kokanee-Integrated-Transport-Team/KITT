# KITT trackside signals under CROR

**Status: DESIGN PROPOSAL, MAJOR CHANGE, waiting for the owner.** Nothing is printed, wired, flashed or coded. This
replaces the home-grown turnout stop-light meanings (branch `feature/turnout-signal`, `docs/turnout-signals.md`
there). Revision 3 (2026-12-12) answers Mom's second review (lock release proven by the train's tail, hut
reboot, hung-hut reset, next-signal from the hut's report, messages shared word for word with PR 121). Revision 2
answered the first review: approach logic, route and approach locking in the hut, the lift
as a general need, reservations, failure handling, freshness, 436 gating, the old block-signal heads, and what the
signals show before commissioning.

Owner, 2026-12-12: "we're going to modify the requirement for the signal lights. they should adhere to CROR Signal
Rules.pdf saved on desktop. you can modify which colour lights are used as you see fit. also. we will want signal lights
for the train when receive the beer and when delivering. refer to CROR for what is most appropriate for that
application".

Reference: the owner's chart "Canadian Rail Operating Rules (CROR) – Signal Rules" (2 pages, revision 3, 2022) on the
Pi's desktop. It is a third-party chart marked as not an official railway reference, so this document cites rule
numbers only and describes the lamp patterns in its own words. The PDF is not in the repository.

## 1. Summary

- Every turnout is a **controlled location** with **absolute signals** ("A" plaque). Each shows **439 Stop** unless
  KITT *knows* every proceed need (section 3) and the hut has **locked** the points for the route (section 4).
- Three signals per turnout, as the owner asked earlier ("separate set of signal light for trains in b3 and b4
  heading into b2"):
  - **F**, a two-head high signal facing trains coming from the points side;
  - **M**, a one-head high signal on the main leg, facing trains leaving the main toward the points;
  - **S**, a one-head dwarf on the siding (bypass) leg, facing trains leaving the siding toward the points.
- Diverging moves use the **Slow** aspects (431, 435). No DV or L plaques.
- Each aspect is chosen from the **next signal's aspect** (section 2.4), as CROR's speed signalling requires.
- The **beer train's load and delivery spots** use **438 Take/Leave Siding**, with KITT's Special Instructions in
  section 7.
- Colours: **red, yellow and green only.** No lunar. 12 lamps per turnout, 48 on the test table, channels 0-11 of
  each turnout's light board (0x48-0x4B).

## 2. Aspects

High signals list heads top to bottom ("R over G" = upper head red, lower head green). "flashing" means the lamp
flashes (the chart draws flashing lamps with rays). Every signal carries an "A" plaque.

### 2.1 F: facing signal at the points (two heads)

Each head has red, yellow and green lamps.

| Rule | Name | Upper | Lower | When |
|---|---|---|---|---|
| 439 | Stop | R | R | The default; anything in sections 3-4 not met. |
| 405 | Clear | G | R | Points locked normal (main); the next signal (M at the far end of the main) shows 405 or 411. |
| 411 | Clear to Stop | Y | R | Points locked normal; the next signal shows anything else (section 2.4). |
| 435 | Slow to Stop | R | Y flashing | Points locked reverse (siding). On the test table the next signal (S) never shows a clear-speed aspect, so the diverging route always shows 435 (section 2.4). |
| 431 | Slow to Clear | R | G | Points locked reverse and the next signal shows 405 or 411. Not reachable on the test table (S is always a Slow signal); kept for layouts where the diverging route leads to a clear-speed signal. |
| 438 | Take Siding | R | R flashing | Beer run into a beer spot on this siding: SI-1 (section 7). |
| 436 | Restricting | R | Y | Never automatic. A developer-authorised move into a known-occupied block: section 6. |

### 2.2 M: main-exit signal on the main leg (one head)

| Rule | Name | Lamp | When |
|---|---|---|---|
| 439 | Stop | R | The default. |
| 405 | Clear | G | Points locked normal; the next signal (F at the next turnout) shows 405 or 411. |
| 411 | Clear to Stop | Y | Points locked normal; the next signal shows anything else, including Slow aspects (431, 435), 436, 438 or 439. |

CROR's 409 Clear to Slow has no single-head high form, so a one-head M shows 411 when the next signal is Slow
(owner option 1 in section 9 adds a second head).

### 2.3 S: siding-exit dwarf on the siding leg (one head)

| Rule | Name | Lamp | When |
|---|---|---|---|
| 439 | Stop | R steady | The default, and while the beer train is loading or unloading on this siding (SI-2). |
| 431 | Slow to Clear | G | Points locked reverse; the next signal (F at the next turnout) shows 405 or 411. |
| 435 | Slow to Stop | Y steady | Points locked reverse; the next signal shows anything else. On an A-plaque dwarf the chart shows 435 as a steady yellow. |
| 438 | Leave Siding | R flashing | The beer train leaves its spot: SI-2 (section 7). |

With an A plaque a steady yellow on this dwarf means 435, so S never shows 436.

### 2.4 Choosing the aspect from the next signal

The next signal's aspect sets how fast the train may pass it, and this signal must warn of that:

| Next signal shows | F, main route | F, siding route | M | S |
|---|---|---|---|---|
| 405 Clear or 411 Clear to Stop (passed at clear speed) | 405 | 431 | 405 | 431 |
| 431 or 435 (passed at Slow) | (can't happen: M is never Slow) | 435 | 411 | 435 |
| 439, 438, 436, dark, unknown, or older than its maximum age | 411 | 435 | 411 | 435 |

- A signal approaching a 438 shows its "to Stop" aspect.
- **The next signal's aspect** is the more restrictive of what the Pi computed for it and what its hut last reported
  shown (`SIG`, within its maximum age, section 5.2). A FORCED, missing or stale `SIG` counts as 439. When both
  signals are on the same hut, the hut also downgrades locally.
- 410 Clear to Restricting is not needed: the only signal that can show 436 is F, and F is never the next signal for
  F's main route (that is M), so the substitution never arises.
- CROR's "to Slow" (409) and "Slow to Slow" (434) need more heads than these signals have, so the next-more-restrictive
  "to Stop" aspect is used instead. Section 9 lists the owner options and their lamp counts.

### 2.5 The chain of next signals on the test table

CW runs T1, B3/B4, T2, B2, T3, B5/B6, T4, B1, T1 (as in `occupancy.toml`). Clockwise from B1: T1 F → (main) T2 M or
(siding) T2 S → T3 F → T4 M or S → T1 F. Counter-clockwise is the mirror. The B3/B4 → B2 signals the owner asked for
are T2's M and S; they also act as the approach signals for T3's F, so no separate distant signals are needed.

## 3. Proceed needs

A signal shows anything other than 439 Stop only when **all** of these are known and fresh (section 5.2) for the
move it governs:

1. **Points locked.** The hut's position switch reports the points at the route's end (KITT trusts the report, never
   the command), they are not moving, and the hut reports the lock (`LOCK <turnout> ROUTE`, section 4).
2. **Not fouled.** The turnout's IR foul sensor is installed, commissioned and reads clear. Unknown counts as fouled.
3. **Block ahead clear.** The block entered is known clear by its detector or by KITT's logic. Unknown is not clear;
   occupancy is never guessed. Freshness is measured from the detector's reading, not from when KITT LINK wrote its
   report. (436 replaces this need: section 6.)
4. **Reserved for this train.** The block entered, plus the overlap (the next controlled location's points and foul
   zone), is reserved for this train and this direction, atomically, before the signal clears. The overlap points are
   reserved (no other route may use them) but not locked; the next signal, which protects them, stays at 439 until
   its own lock. No two signals into one block are ever off Stop together. When a signal is taken back, the
   reservation (and overlap) is held until that signal's approach lock is released by the rules in section 4; only
   then may another signal into that block clear.
5. **Lift ready**, for every signal that lets any train (beer or not) onto or off the lift deck or its approach
   section: the lift's STATE line (Track Lift, `docs/track-lift.md` section 5.4 and 6.2, PR 105) is `LOCKED_TOP`, DCC
   is on for the lift and the approach section, the joint beam is clear, there is no fault or e-stop, the line is
   fresher than 2 s, and every check of Track Lift's section 5.6 passes. If the deck sits in a through track, this
   holds for **both** joints. Anything else (no answer, a stale line, any move, `LOCKED_LOW`, `UNKNOWN`) means 439.

## 4. Route and approach locking (in the hut)

A position report is not a lock: an EX-RAIL route, a right-of-way divert or a hand throw could move the points under a
proceed aspect. So the **hut** that owns the turnout locks it and keeps the last word on its signals. This section and
PR 121 `docs/dcc-accessory-turnouts.md` section 6 (Block Controller Hut) use the same words.

### 4.1 Messages

| Direction | Message | Meaning |
|---|---|---|
| Pi → hut | `LOCK <turnout> <NORMAL\|REVERSE>` | Lock the points in that position for a route. |
| Pi → hut | `UNLOCK <turnout>` | The Pi no longer needs the lock. The hut still releases a route lock only by section 4.3; a boot lock only on this (section 4.4). |
| Pi → hut | `ASPECT <signal> <aspect>` | The aspect wanted: 439, 405, 411, 431, 435; 436 and 438 only from their gated paths (sections 6, 7); 409 if owner option 1 is chosen. |
| Pi → hut | `APPROACH <signal> <EMPTY\|OCCUPIED\|UNKNOWN>` | The signal's approach section, as the Pi knows it. |
| Pi → hut | `BEYOND <signal> <YES\|NO\|UNKNOWN>` | The train that passed this signal is known in the block beyond. |
| Pi → hut | `OS <turnout> <EMPTY\|OCCUPIED\|UNKNOWN>` | The detection section holding the points, when its detector is on another hut (section 4.3). EMPTY only from a fresh, commissioned detector. |
| Pi → hut | `STOPPED <signal> <YES\|NO\|UNKNOWN>` | Whether the train approaching this signal is known stopped. Missing or stale = UNKNOWN. |
| hut → Pi | `LOCK <turnout> <NONE\|BOOT\|ROUTE <NORMAL\|REVERSE>\|REFUSED reason>` | The lock state, and which position is locked. Refusal reasons include ROUTE_LOCKED, BOOT_LOCKED and POS_UNKNOWN. |
| hut → Pi | `SIG <signal> <shown> <WANTED\|FORCED reason>` | What the signal is really showing, and why. |

- **Signal ids**: the turnout plus F, M or S, e.g. `T2F`, `T2M`, `T2S`. Each signal has its own approach section, so
  `APPROACH`, `STOPPED` and `BEYOND` are per signal.
- Proceed need 1 is met only by a fresh `LOCK <turnout> ROUTE <position>` matching the route.

### 4.2 Locking and the local permit

- **Route locking.** The Pi asks for the lock; the hut grants it only if its own position switch and IR agree. No
  lock, no permit. While locked, a request for the **other** position, from any source (CSB1 accessory command,
  EX-RAIL route, right-of-way divert, KITT LINK, a developer), is refused with `ROUTE_LOCKED`. A request for the
  position the points already have, and DCC repeats of it, are answered, not refused.
- **Local permit, no Pi needed.** For every signal governing that turnout the hut drops the permit, and shows 439 at
  once, when: the IR reads fouled or unknown; the position switch leaves its end or disagrees with the locked route;
  a request for the other position arrives (reported `SIG <signal> 439 FORCED THROW_REQUEST`); the Pi feed is stale
  (older than 3 expected polls, section 5.2); and at boot. **Lamps shown = the Pi's aspect AND the hut's permit.**
- **Recovery** after a permit drop needs a fresh `LOCK <turnout> ROUTE <position>` and a fresh `ASPECT`.

### 4.3 Release: only when the train's tail is known clear

A single IR beam can read clear over a coupler gap or the gap between a loco and its first car, so "the IR saw the
train pass" is not enough. Once the signal is back at 439, the lock is released only on one of:

1. **The train has cleared:** the **OS section** (the detection section holding the points: the turnout's own
   section if it is gapped, otherwise the block containing it) is known EMPTY by a fresh, commissioned detector
   (the hut's own BD20, or `OS ... EMPTY` from the Pi), AND the IR has read clear for the settle time, AND the train
   is known in the block beyond (`BEYOND <signal> YES`). The IR clear must come after the signal was cleared.
2. **Nothing was approaching:** the signal's approach section was known EMPTY when the signal was taken back, and
   stays EMPTY.
3. **Approach time:** a train in the approach section is known STOPPED short of the signal for a continuous 30 s
   (owner question, PR 121 Q11). The timer starts when the signal is taken back with the approach section not known
   empty; it restarts whenever `STOPPED` goes NO or UNKNOWN.

Unknown is never empty or stopped. **With the Pi offline** the lock is released only when the hut's own detector (its
BD20 on the OS section) shows the OS empty with the IR clear for the settle time, or by the owner's manual release
(PR 121 Q10). Bench step B6b gets a case: a car gap stopped over the IR beam must **not** release the lock.

### 4.4 Hut reboot

A hut boots with its signals dark, then 439, and with every turnout it owns **locked in its sensed position**
(`LOCK <turnout> BOOT`). Throws are refused with `BOOT_LOCKED`, and while a turnout's position is UNKNOWN with
`POS_UNKNOWN`. A boot lock is released only by an explicit `UNLOCK` from the Pi, sent after the Pi has checked the
release rules of section 4.3, or by the owner's manual release (PR 121 Q10). Bench step B6b gets a case: a hut reset
while a signal is cleared and a train approaching.

### 4.5 Boards

- **Channels the hut drives**: section 8's map (0-2 F upper, 3-5 F lower, 6-8 M, 9-11 S) on its turnout's board.
- **Which hut.** The hut that owns a turnout drives that turnout's signal board, so the permit works without the Pi.
  Now: hut 0 (the test-table Mega) drives T1-T4 on 0x48-0x4B (owner-approved hut-0 map). Later (PR 121): each hut has
  its own I2C bus and the addresses repeat per hut: H1 drives T1 (0x48) and T4 (0x49), H2 drives T2 (0x48) and T3
  (0x49); H3-H6 have no signal boards.

## 5. Failure and freshness

### 5.1 Failure

A hung Mega, an unacknowledged I2C write or a reboot must never leave or bring back a proceed aspect.

- **Dark is Stop.** A dark signal is taken as Stop, as on a real railway. The LEDs are wired sourcing, so a PCA9685
  power-up, or OE high, keeps them dark, never lit (NXP PCA9685 datasheet, Table 11 and the reset defaults).
- **OE high on a failed write.** If an I2C write to a light board is not acknowledged, the Mega sets OE high (all
  dark) and reports it; the boards stay dark until a full rewrite succeeds.
- **Boot order.** At start-up the Mega writes each light board's own registers (MODE1/MODE2, every channel full off,
  ALLCALL cleared), then 439 to every signal, and only then drives OE low. It does not use the bus-wide SWRST general
  call, which would also reset the 50 Hz servo board. After any restart every signal stays at 439 until fresh reports arrive (section 5.2).
- **OE pull-up at each board,** to the board's own VDD, so a cut OE wire also means dark. OE path: hut pin (A13 on
  hut 0) → keep-alive → OE of every light board that hut drives.
- **Silent Mega.** `mega_feed` resets a Mega that has gone silent (its DTR recovery after 3 s); the reset leaves OE
  floating, so the pull-ups make every signal dark.
- **Pi feed watchdog.** If the hut's feed from the Pi is older than 3 expected polls (section 5.2), every signal goes
  to 439.
- **A hung hut must go dark.** A hut that drives signals and hangs would freeze its last aspect, so a reset is
  mandatory, by at least one of: the **AVR watchdog**, enabled after a bench test shows the Mega's bootloader recovers
  from a watchdog reset; or an **external keep-alive on OE** (a retriggerable timer or charge pump that holds the
  boards' OE high, dark, unless the hut keeps toggling a pin). Either way the signals go dark and the hut reboots into
  its boot locks. Recommended: the keep-alive, which works even if the hut hangs with its watchdog untested; the part
  is confirm-first and modelled in Cirkitt. Owner question (PR 121 Q12).
- **Lamps.** The firmware never lights two lamps in one head at once. A head that should be lit but is dark (a failed
  LED cannot be sensed by the PCA9685) reads as Stop. Flashing lamps (435 on F, 438) flash about once a second
  (owner question).

### 5.2 Maximum age of every input

Stale counts as unknown, and unknown means 439.

| Input | Maximum age |
|---|---|
| Turnout position, lock state, IR and `SIG` (hut report) | 3 report periods (PR 121 section 7): 750 ms on hut 0's USB link (4 reports a second); 3 missed polls on RS-485 (cycle up to 160 ms for 40 huts). A stale hut counts as lost: its turnouts UNKNOWN, its signals Stop. The hut's local permit does not wait for this: it acts at once. |
| Block and OS occupancy, measured from the detector's reading | 2 s (the block lights' reader accepts 10 s; signals are stricter), to confirm against the detectors' report rate |
| Lift STATE line | 2 s (Track Lift) |
| Next signal's aspect | its latest computed aspect, from inputs within these ages |
| The Pi's feed, as the hut sees it | 3 expected polls (the hut's watchdog above) |

After any restart, of the Pi, `mega_feed` or the Mega, everything stays at 439 until fresh reports arrive. A restored
last-known state never clears a signal.

## 6. 436 Restricting (F only)

Never automatic. Shown only when:

- needs 1, 2 and 5 hold;
- need 4 becomes: the block is reserved for this move, and its occupant is known stopped (`STOPPED` YES or speed 0
  reported by the command station);
- need 3 is replaced by: the block is **known occupied** by a fresh, commissioned detector, and the occupant is
  identified (not unknown, not an unidentified train);
- a developer has authorised it for this signal and this one move (permission modes, password). The developer's occupied-block
  override (X14 in the permission modes) never lifts need 2 (the IR foul check).

It drops back to 439 as soon as the train passes the signal, the move ends, a timeout runs out (proposed 60 s from
authorisation), or developer mode ends.
Every authorisation and drop is written to the audit log. Only F can show 436; in the other direction (M and S) there
is no Restricting aspect, so such a move stays a hand-signalled developer move with the signal at 439.

## 7. Beer train: KITT Special Instructions for Rule 438

The chart says 438 Take/Leave Siding indications are "specified in the Special Instructions". These are KITT's.

**Where the spots are is not known yet:** the load spot depends on the Beer Elevator (handover pending); the delivery
spot is the Track Lift's deck, whose place on the table is an open owner question. SI-1 and SI-2 apply when a spot
is on a **siding** (B4 or B6, or a full-size siding). Section 7.3 covers a stub spur, and 7.4 a main or curve.

Inputs, as known on 2026-12-12 (Fridge, Track Lift):

- "can on the car": the planned load cell with its HX711 on the car (inventory `loadcell`, D42/D43), not built or
  chosen yet. The fridge's dispense sensor only says a can left the fridge.
- "elevator ready": not defined yet; it comes with the elevator handover.
- "lift ready": need 5 (section 3).
- Until an input exists, the signal that needs it stays at 439.

The beer is unloaded at the **bottom** of the lift, at human level: the lift lowers the train, someone takes the can,
and the lift raises it again only after a local hands-clear button press. If the deck sits in a through track, both
of its ends are joints, and the signals at both ends of that track follow these rules.

### SI-1 Take Siding (F, R over flashing R)

Shown on the F that leads into the siding holding the spot, only when all of these are known:

- a beer run is in progress for this train (loading or delivery);
- proceed needs 1, 2, 4 and 5, with the points locked reverse into that siding; and the siding known clear (need 3);
- for the load spot: the elevator reports ready.

Indication: enter the siding at Restricted speed and stop at the spot marker. KITT stops the train at the spot.

### SI-2 Stop while loading / unloading, then Leave Siding (S)

On the S at the end of the siding by which the beer train will leave:

- **439 Stop** from the moment the train is spotted until loading or unloading is confirmed complete:
  - load: the can is confirmed on the car;
  - delivery: from the lift's unlock, through the lowering, the unload at the bottom and the raising, until "lift
    ready" (need 5) is confirmed again.
- **438 Leave Siding (flashing R)** when loading or unloading is complete and proceed needs 1-5 hold for the move onto
  the main: the beer train leaves its spot and passes S at Restricted speed. KITT shows 438 in place of 431 or 435 for
  the beer train leaving a beer spot; other trains get the normal aspects.

### 7.3 A spot on a stub spur

A stub spur leaving a turnout is that turnout's diverging leg, so its F lower head (438 Take Siding) governs entry and
its S governs leaving (SI-2), as for a siding. No extra dwarfs. Only if a spur leaves the layout somewhere without a
signalled turnout would it need its own signals; that is designed when such a spur exists.

### 7.4 A spot on a main or a curve

No 438 (it is a siding aspect). The signals leading out of that block stay at 439 from the moment the train is
spotted until loading or unloading is complete (the same conditions as SI-2), then show their normal aspects.

### 7.5 Speeds

- **Slow** (15 mph on the chart) applies to a move made on a Slow aspect (431, 435): through the turnouts it governs
  and, by the aspect, to the next signal. It is not a limit on every turnout. KITT sets it as a speed step in
  `automation.toml` when this is built (today every zone is "free").
- **Restricted**, per the chart: able to stop within half the range of vision of equipment, a mislined switch or a
  broken rail, and never more than Slow. For KITT's automatic moves this is the creep speed it uses to spot a train;
  the speed steps are set in `automation.toml` at build time.

## 8. Heads, masts, lamps and boards

| Signal | Where | Heads | Lamps | Plug (common + lamps) |
|---|---|---|---|---|
| F | Before the points, on the trunk side, facing trains coming from the curve | 2 on one high mast | 6 (R/Y/G upper, R/Y/G lower) | 2x4 header (7 used) |
| M | On the main leg, past the clearance point, facing trains leaving the main | 1 on a high mast | 3 (R/Y/G) | 2x2 header |
| S | On the siding leg, past the clearance point, facing trains leaving the siding | 1 dwarf at ground level | 3 (R/Y/G) | 2x2 header |

- Three separate units per turnout: each stands where the move it governs starts, so they can't share one mast.
- Each unit has the printed relay-box plug and hot-glued footing, one plywood hole each. The CAD on
  `feature/turnout-signal` is reused: the stacked two-head mast (look B) for F, a one-head mast for M, a low dwarf for S.
- The "A" plaque is a small printed disc on each mast or dwarf.
- Keep every unit clear of the widest car and loco; check with an NMRA gauge before gluing.

| | Per turnout | Test table (4 turnouts) |
|---|---|---|
| Red | 4 | 16 |
| Yellow | 4 | 16 |
| Green | 4 | 16 |
| **Lamps / PCA9685 channels** | **12** | **48** |

- Boards: one per turnout, sig1-sig4 at 0x48-0x4B (agreed with Pin Map). Channels 0-2 F upper R/Y/G, 3-5 F lower R/Y/G,
  6-8 M R/Y/G, 9-11 S R/Y/G, 12-14 spare (12-13 if owner option 1 is chosen). On hut 0, 0x48 ch15 drives
  the street lamps (Block Controller Hut; a MOSFET gate, steady, dark when undriven). OE: hut 0's A13 → keep-alive (section 5.1) → OE of every light board,
  with a pull-up at each board.
- The block occupancy lights keep their own board (0x46, own OE on D4; PR 117).
- A full-size hut with 2 turnouts needs 24 lamps on 2 boards, the same pattern.
- **The old block-signal heads** (`kitt/layouts/oval-4x8/block_signals.toml`: 12 red/green heads, one per block end,
  on PCA9685s at 0x40/0x41, never built) are **retired** by this design: every block end on the test table is at a
  turnout, and these signals cover it. That frees 0x40/0x41, and the `pca9685_led1/led2` and `signal_heads`
  inventory items go with them. Owner question (section 9).
- Lamp tags (Equipment Tags' proposal): F keeps the stem of the move it guards, with light number 01 for the upper
  head and 02 for the lower, e.g. `L-B3-B4-T2-CCW-G-01` and `L-B3-B4-T2-CCW-G-02`; M and S keep the leg tags, e.g.
  `L-B3-T2-CW-R-01` and `L-B4-T2-CW-R-01`.
- LEDs: the owner's kit (Amazon B073QMYKDM), with size, colours and counts **not known yet**. 48 lamps need 16 of each
  colour. Any purchase is confirm-first.

## 9. Not used, owner options, and questions

**Not used:** 440 direction indicators (the next signal is always in sight); DV, L and R plaques and Medium / Limited /
Diverging aspects (one diverging speed, Slow, covers every turnout; the full-size layout could add Medium later);
437 Stop and Proceed block signals (no intermediate block signals on the test table; whether the block occupancy
lights become CROR block signals is a separate owner question); lunar.

**Owner options:**

1. **A second head on M** (lower head red and yellow): M then uses the two-head forms 439 R/R, 405 G/R, 411 Y/R, and
   can show 409 Clear to Slow (Y/Y) instead of 411 when the next F is set for the siding. +2 lamps per turnout: 14 per turnout,
   56 on the test table (20 red, 20 yellow, 16 green), channels 12-13.
2. **434 Slow to Slow** on F (a third head) so the diverging route can show less than "to Stop": +3 lamps per turnout.
   Not recommended; the bypasses are short.

**Questions for the owner:**

1. Approve the aspect tables and the next-signal rules (section 2) and the three signals per turnout (section 8).
2. Approve the locking in the hut (section 4), including the release rules; the 30 s approach time and a manual
   release are PR 121's Q10/Q11.
3. Approve the beer Special Instructions (section 7), and say where the load and delivery spots are, or that they wait
   for the elevator and lift designs.
4. Is 436 Restricting wanted at all (section 6), or left out?
5. Retire the old block-signal heads at 0x40/0x41 (section 8)?
6. **Until commissioned:** today every input is unknown, so every signal would show 439 all the time, including during
   supervised laps. Which do you want until the sensors are commissioned?
   - (a) the light boards are not fitted or not powered;
   - (b) they are lit and show 439, and KITT LINK marks the signals "not in force", so laps ignore them (recommended);
   - (c) laps obey them (no lap can run until the sensors are commissioned).
7. The hung-hut reset (section 5.1, PR 121 Q12): the external keep-alive on OE (recommended, a small part,
   confirm-first), the AVR watchdog after a bench test, or both?
8. Flash rate for 435 and 438: about once a second?
9. Owner option 1 (second head on M): yes or no?
10. The LEDs: a photo of the box (B073QMYKDM), with the size and colour counts.

After approval: the CAD (three units), the hut locking with Block Controller Hut, the inventory channels, the lamp
tags, and the Cirkitt wiring follow in their own PRs.
