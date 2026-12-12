# KITT trackside signals under CROR

**Status: DESIGN PROPOSAL, MAJOR CHANGE, waiting for the owner.** Nothing is printed, wired, flashed or coded. This
replaces the home-grown turnout stop-light meanings (branch `feature/turnout-signal`, `docs/turnout-signals.md`
there).

Owner, 2026-12-12: "we're going to modify the requirement for the signal lights. they should adhere to CROR Signal
Rules.pdf saved on desktop. you can modify which colour lights are used as you see fit. also. we will want signal lights
for the train when receive the beer and when delivering. refer to CROR for what is most appropriate for that
application".

Reference: the owner's chart "Canadian Rail Operating Rules (CROR) – Signal Rules" (2 pages, revision 3, 2022) on the
Pi's desktop. It is a third-party chart marked as not an official railway reference, so this document cites rule
numbers only and describes the lamp patterns in its own words. The PDF is not in the repository.

## 1. Summary

- Every turnout is a **controlled location** with **absolute signals** ("A" plaque). Each shows **439 Stop** unless
  KITT *knows* the route is lined, locked by the hut's report, not fouled and clear.
- Three signals per turnout, as the owner asked earlier ("separate set of signal light for trains in b3 and b4
  heading into b2"):
  - a **two-head high signal** facing trains coming from the points side (main route on the upper head, diverging
    route on the lower);
  - a **one-head high signal** on the main leg, facing trains leaving the main toward the points;
  - a **one-head dwarf** on the siding (bypass) leg, facing trains leaving the siding toward the points.
- Diverging moves use the **Slow** aspects (431, 435); Slow is 15 mph, which suits our turnouts. No DV or L plaques.
- The **beer train's load and delivery spots** use **438 Take/Leave Siding**, with KITT's Special Instructions in
  section 5.
- Colours: **red, yellow and green only.** No lunar is needed. 12 lamps per turnout, 48 on the test table (hut 0), on
  the four PCA9685 light boards already agreed (0x48-0x4B), channels 0-11 each.

## 2. Aspects

How to read a column: high signals list heads top to bottom ("R over G" = upper head red, lower head green). "flashing"
means the lamp flashes (the chart draws flashing lamps with rays).

### 2.1 Facing signal at the points (two heads, A plaque)

Upper head = main route, lower head = diverging (siding) route. Each head has red, yellow and green lamps.

| Rule | Name | Upper | Lower | When KITT shows it |
|---|---|---|---|---|
| 439 | Stop | R | R | The default. Anything in "proceed needs" (section 3) is not known to be true. |
| 405 | Clear | G | R | Points reported normal (main); proceed needs met; the next signal (the main-exit signal at the far end of the main) shows a proceed aspect. |
| 411 | Clear to Stop | Y | R | As 405, but the next signal shows 439 Stop. |
| 431 | Slow to Clear | R | G | Points reported reverse (siding); proceed needs met; the next signal (the siding-exit dwarf at the far end) shows a proceed aspect. |
| 435 | Slow to Stop | R | Y flashing | As 431, but the next signal shows 439 Stop. |
| 438 | Take Siding | R | R flashing | A beer run is to stop at a beer spot on this siding. Special Instruction SI-1 (section 5). |
| 436 | Restricting | R | Y | Never automatic. Only for a move driven by a person that a developer has authorised into a **known**-occupied block (permission modes, password). Never on unknown occupancy. |

### 2.2 Main-exit signal on the main leg (one head, A plaque)

| Rule | Name | Lamp | When |
|---|---|---|---|
| 439 | Stop | R | The default. |
| 405 | Clear | G | Points reported normal; proceed needs met for the trunk block; the next signal (the facing signal at the next turnout) shows a proceed aspect. |
| 411 | Clear to Stop | Y | As 405, but the next signal shows 439 Stop. |

### 2.3 Siding-exit dwarf on the siding leg (one head, A plaque)

| Rule | Name | Lamp | When |
|---|---|---|---|
| 439 | Stop | R | The default, and while the beer train is loading or unloading on this siding (SI-2). |
| 431 | Slow to Clear | G | Points reported reverse; proceed needs met for the trunk block; the next signal shows a proceed aspect. |
| 435 | Slow to Stop | Y | As 431, but the next signal shows 439 Stop. On a dwarf with an A plaque the chart shows 435 as a steady yellow. |
| 438 | Leave Siding | R flashing | The beer train may leave its spot. Special Instruction SI-2 (section 5). |

Restricting (436) is not shown on this dwarf: with an A plaque a steady yellow means 435.

### 2.4 The chain of "next signals" on the test table

CW runs T1, B3/B4, T2, B2, T3, B5/B6, T4, B1, T1 (as in `occupancy.toml`). For example, clockwise from B1:
T1 facing signal → (main) T2 main-exit or (siding) T2 siding-exit dwarf → T3 facing signal → T4 main-exit or siding
dwarf → T1 facing signal. Counter-clockwise is the mirror. The B3/B4 → B2 signals the owner asked for are the T2 main
exit and siding dwarf; they also act as the approach signals for T3's facing signal, so no separate distant signals
are needed on a table this size.

## 3. Proceed needs and safety

A signal shows anything other than 439 Stop only when KITT **knows** all of these for the move it governs:

1. **Points known.** The hut reports the turnout's position (KITT trusts the report, never the command), and it is
   not moving.
2. **Not fouled.** The turnout's IR foul sensor is installed, commissioned and reads clear. Unknown counts as fouled.
3. **Block ahead clear.** The block entered is known clear by its detector or by KITT's logic. Unknown is not clear;
   occupancy is never guessed.
4. **Not reserved** for another train by the right-of-way logic.

Further rules:

- **Unknown shows 439 Stop.** The old flashing-red "unknown" is dropped: under CROR a flashing red is 438.
  KITT LINK shows *why* a signal is at Stop (unknown or known).
- **Dark is Stop.** A dark signal is taken as Stop, as on a real railway. The light boards go dark when the Mega
  resets (shared OE on A13 with a pull-up); the LEDs are wired sourcing, so a PCA9685 power-up or OE high keeps them
  dark, never lit (NXP PCA9685 datasheet, Table 11 and the reset defaults).
- **5 s watchdog.** If the Mega hears nothing fresh from the Pi for 5 s, every signal goes to 439 Stop.
- **KITT never reads its own signals.** The same checks 1-4 decide every throw and every move; the lights show them.
- **436 Restricting** and **438** are never shown on unknown occupancy.

## 4. Heads, masts and lamps

| Signal | Where | Heads | Lamps | Plug (common + lamps) |
|---|---|---|---|---|
| Facing (F) | Before the points, on the trunk side, facing trains coming from the curve | 2 on one high mast, with an A plaque | 6 (R/Y/G upper, R/Y/G lower) | 2x4 header (7 used) |
| Main exit (M) | On the main leg, past the clearance point, facing trains leaving the main | 1 on a high mast, with an A plaque | 3 (R/Y/G) | 2x2 header |
| Siding dwarf (S) | On the siding leg, past the clearance point, facing trains leaving the siding | 1 dwarf at ground level, with an A plaque | 3 (R/Y/G) | 2x2 header |

- Three separate units per turnout. Each sits where the move it governs starts, so the three can't share one mast
  (the main and siding exits must stand beyond the frog, the facing signal before the points).
- Each unit: the same printed relay-box plug and hot-glued footing as before, one plywood hole each. The CAD on
  `feature/turnout-signal` is reused: the stacked two-head mast (look B) for F, a one-head mast for M, a low dwarf for S.
- The "A" plaque is a small printed disc on each mast or dwarf.
- Keep every unit clear of the widest car and loco; check with an NMRA gauge before gluing.

### Lamp and channel counts

| | Per turnout | Test table (4 turnouts) |
|---|---|---|
| Red | 4 | 16 |
| Yellow | 4 | 16 |
| Green | 4 | 16 |
| **Lamps / PCA9685 channels** | **12** | **48** |

Each turnout keeps its own light board (sig1-sig4, 0x48-0x4B, agreed with Pin Map): channels 0-2 F upper R/Y/G,
3-5 F lower R/Y/G, 6-8 M R/Y/G, 9-11 S R/Y/G, 12-15 spare. That was 9 channels per board before, so Pin Map and the
inventory items change; Equipment Tags redo the lamp tags. A full-size hut with 2 turnouts needs 24 lamps on 2 boards,
the same pattern. The block occupancy lights have their own board (0x46, all 16 channels used, own OE on D4;
Block Occupancy Lights, PR 117), so the signals take no channels from it.

Lamp tags (Equipment Tags' proposal, for the owner with the other tag questions): F keeps the stem of the move it
guards, with light number 01 for the upper (main) head and 02 for the lower (diverging) head, e.g.
`L-B3-B4-T2-CCW-G-01` and `L-B3-B4-T2-CCW-G-02`; M and S keep the leg tags, e.g. `L-B3-T2-CW-R-01` and
`L-B4-T2-CW-R-01`.

LEDs: the owner's kit (Amazon B073QMYKDM), with size, colours and counts **not known yet**. 48 lamps need 16 of each
colour. If the kit falls short, any purchase is confirm-first.

Flashing (435, 438): the firmware flashes the lamp through the PCA9685. The rate is not on the chart; proposed about
1 flash a second, to be confirmed by the owner.

## 5. Beer train: KITT Special Instructions for Rule 438

The chart says 438 Take/Leave Siding indications are "specified in the Special Instructions". These are KITT's.

**Where the spots are is not known yet:** the load spot depends on the Beer Elevator (handover pending), and the
delivery spot is the Track Lift's deck, whose place on the table is an open question in the Track Lift design. The
instructions below work if each spot is on a **siding** (B4 or B6, or the full-size layout's sidings). If a spot ends
up on a stub spur, section 5.3 adds two small dwarfs.

Inputs these need, as known on 2026-12-12 (Fridge, Track Lift):

- "can on the car": the planned load cell with its HX711 on the car (inventory `loadcell`, D42/D43), not built or
  chosen yet. The fridge's dispense sensor only says a can left the fridge.
- "elevator ready": not defined yet; only the elevator's limit switches and e-stop are planned. It comes with the
  elevator handover.
- "lift ready" (Track Lift, `docs/track-lift.md` section 6.2, PR 105; `lift_feed` not built yet): its STATE line is
  `LOCKED_TOP`, DCC is on for the lift and its approach, the joint beam is clear, there is no FAULT or ESTOP, and the
  line is less than 2 s old. Anything else (a stale or missing line, any move, `LOCKED_LOW`, `UNKNOWN`) is not ready.
- Until an input exists, the signal that needs it stays at 439 Stop.

The beer is unloaded at the **bottom** of the lift, at human level: the lift lowers the train, someone takes the can,
and the lift raises it again only after a local hands-clear button press. If the deck sits in a through track, both
of its ends are joints: the signals at both ends of that track (each turnout's facing signal for entering, each siding
dwarf for leaving) follow the same rules.

### SI-1 Take Siding (facing signal, R over flashing R)

Shown only when all of these are known:

- a beer run is in progress for this train (loading or delivery);
- the points are reported reverse into the siding holding the spot, not fouled, and the siding is known clear;
- for the delivery spot: "lift ready" (above);
- for the load spot: the elevator reports ready.

Indication: enter the siding at Restricted speed and stop at the spot marker. KITT stops the train at the spot itself.

### SI-2 Stop while loading / unloading, then Leave Siding (siding-exit dwarf)

- **439 Stop** from the moment the train is spotted until loading or unloading is confirmed complete:
  - load: the can is confirmed on the car;
  - delivery: from the lift's unlock, through the lowering, the unload at the bottom and the raising, until "lift
    ready" is confirmed again.
- **438 Leave Siding (flashing R)** when loading or unloading is complete and the proceed needs (section 3) hold for
  the move onto the main: the beer train leaves its spot and passes the dwarf at Restricted speed. KITT shows 438 in
  place of 431 or 435 for the beer train leaving a beer spot; other trains get the normal aspects.

### 5.3 If a spot is on a stub spur

Add a **two-lamp dwarf** (red over red, A plaque) at the spur's entry and another at the spot facing out:
439 Stop = red over red; 438 = red over flashing red, with the same Special Instructions. That is 4 more red lamps
and 4 channels per spur, which fit in a light board's spare channels 12-15.

## 6. Not used, and why

- **440 Direction indicator:** our controlled locations are a few feet apart; the next signal is always in sight.
- **DV, L and R plaques, Medium / Limited / Diverging aspects:** one diverging speed (Slow, 15 mph) covers every
  turnout on the table. The full-size layout could add Medium (30 mph) aspects for longer turnouts later.
- **437 Stop and Proceed** (permissive block signals): there are no intermediate block signals on the test table.
  On the full-size layout's long blocks they may come later. Whether the block occupancy lights stay status lights or
  become CROR block signals is a separate question Mom is putting to the owner.
- **Lunar:** no aspect here needs it.

## 7. Questions for the owner

1. Approve the aspect tables (section 2) and the three signals per turnout (section 4).
2. Approve the beer Special Instructions SI-1 and SI-2 (section 5), and say where the load and delivery spots are, or
   that they wait for the elevator and lift designs.
3. Flash rate for 435 and 438: about 1 a second?
4. The LEDs: a photo of the box (B073QMYKDM), with the size and the colour counts; 16 red, 16 yellow and 16 green are
   needed for the test table.
5. Is 436 Restricting wanted at all (only for developer-authorised moves by hand into a known-occupied block), or left
   out?

After approval: the CAD (three units), the inventory channels (12 per board), the lamp tags, and Cirkitt wiring
follow in their own PRs.
