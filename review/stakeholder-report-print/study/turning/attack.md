# Attack on turning-design.md

2026-12-25. Paper only. Nothing is built, powered or measured. The design file was not changed.

**Marks**
- (P) = from the plan: computed from the drawn track at 36.1 map units per metre.
- (E) = estimate. (D) = read on dcc-ex.com on 2026-12-25, through a summarizing reader.
- (S) = DCC-EX 5.6.6 program as recorded with line numbers in `KITT-coordination/system-review.md` (P5-401, P5-402). I did not open the program itself.
- UNVERIFIED = not proven. **There is no measured number in this file.**
- Program: `attack_check.py`, my own reading of the drawn curves. It uses nothing from `polarity.py` or `turning_check.py`.

## 1. Verdict

- **The core holds.** I could not break it: two reversing districts, seven gap places, every train at full length.
- **The one-way finding holds.** The drawn track turns clockwise trains only. The new leg TB cures it.
- **The traffic rule fails.** As written it can lock two trains for ever (F1), and it does not put beer first (F2).
- **Phase 3 is still not equal both ways.** One turning direction has a place away from the lifts, the other has none (F3).
- **The flip can happen when nobody wants it:** any overload flips the district, also a locomotive waking up at a lift (F4).
- **TB is worth more than the design says.** With it, trains can lap the kitchen without entering the wellness room (F5).

| # | Fault | Severity |
|---|---|---|
| F1 | Rule 6 holds a long train where the other train must pass: deadlock | **High** |
| F2 | First come, first served; beer is not first; waiting times too low | **High** |
| F3 | Phase 3: counter-clockwise trains can turn only through the room and past B | **High** (hard requirement) |
| F4 | Unwanted flip at every overload or inrush, for example at RELEASE | **High**, size UNVERIFIED |
| F5 | The lap round the room by L3 and TB is missed | Medium, a gain |
| F6 | The "wired" cut at B depends on a program | **High** |
| F7 | A long train can need both districts at once; no rule for it | Medium |
| F8 | Space between the hatches is wrong; the turnout after B is too close to hatch 2 | Medium |
| F9 | Start-up of output B, and a bench test that is too easy | Medium |
| F10 | The new report sentence promises too much | Medium |
| F11 | TB does not fit exactly as drawn, and its cost is not counted | Medium |
| F12 | A train on W-G3 or W-G4 defeats the fast cut at hatch 2 | Low |
| F13 | Claims the DCC-EX pages do not support | Low |
| F14 | Test table: programming spur left inside the reversing district | Low |

## 2. What I checked and could not break

| Claim | My result |
|---|---|
| Scale 36.1 | **Holds.** Five site sizes give 35.3 to 36.7 units per metre, for example wellness room 2.92 x 4.32 m: 36.7 and 36.4 (P) |
| Section lengths | Agree with the design. `polarity.py` is too low for ARRS, WW and S1, as the designer says |
| No short with all seven gaps | **Holds,** also with TB, Creston and Nelson. With one district only, or none, a conflict remains |
| Gap positions | Agree with the table within 1 map unit (28 mm, 1.1 in) |
| Way between contrary gaps | 11.36 m (37 ft) and 29.74 m (98 ft) (P). Port by P-G1 and P-G2: 26.32 m (86 ft); the design does not list this way |
| Contrary gaps under one train | None on any forward way, from every start, both ways round, for 5.1 m, for 5.9 m (15 % longer) and for 8.0 m (26 ft) |
| Drawn track turns one way only | **Holds.** Without TB no counter-clockwise train comes back clockwise, in any phase |
| TB needs no gap | **Holds** |
| Back-up moves of 3.5 and 3.6 | Three end positions recomputed by hand agree within 0.25 m (10 in): 0.74 m before hatch 2, 1.9 m before hatch 1 (design: 1.7 m), nose 2.16 m inside in 3.5. I did not search for shorter moves |
| Frogs | Every gap is 0.5 m (20 in) or more beyond a 0.26 m (10 in) turnout (E). Each frog lies in one district |
| Output switched off while a train joins it to a live one | No fault found. On this board "off" puts the driver to sleep, which isolates its output (board drawing as read in `oval-A-track.md`; chip data sheet). Still to be shown in T8 |

## 3. Faults

### F1. Holding a long train inside the room locks both trains (High)

**Where:** 5.2 rule 6: a long train on the Windermere loop "is held wholly inside the wellness room or wholly on another track until the other has passed".

**Proof**
- A Nelson train goes in over W-G1 and out over W-G4, or back. Both ways run over the single main track past B.
- The held train stands on that same track. The bypass at A takes only 1.16 m (3 ft 10 in) (P).
- So the Nelson train can never pass. It waits for the track, the held train waits for the setting.
- "Another track" does not exist for it: between W-G3 and W-G2 there are 3.01 m (9 ft 11 in) (P).
- Where can a 5.1 m train stand inside, 0.15 m (6 in) clear of both hatches?

| Train | Both hatches and B free | Both hatches free, B blocked |
|---|---|---|
| FREIGHT-01, 6 cars, 1.84 m | yes, much room | yes |
| PASS-01, 4.9 m | **nowhere** | yes |
| FREIGHT-01, 20 cars, 5.1 m | **nowhere** | only a window of 0.25 m (10 in) |

- So "6.3 m of run to spare" is room to **move**, not room to **wait**.

**Fix**
- Book the whole passage at once: entry gap, room, exit gap with its setting, and a standing place beyond. If one part is missing, the train waits outside.
- No train over 1.84 m is ever planned to wait in the room.
- A long train laps the Windermere loop only while no other train needs the room. It leaves by the Nelson Line when one does.

### F2. Beer is not first, and the waits are longer than stated (High)

**Where:** 5.2 rule 6, "Requests are served in the order of arrival". 5.2: 33 s and 50 s are "the longest wait the rule itself causes".

**Proof**
- The project's working rule is that beer goes before every other train (recorded in `edit_beer.py` in this folder). The design does not mention beer in its rule at all.
- Rule 1 (same setting is granted) also contradicts rule 6: two trains that renew W in turn can keep a train that needs N out for ever.
- The last place outside where a 5.1 m train can stand is S1. The claim must run from there:

| Setting held by a 5.1 m train (P, E) | At 154 mm/s (6 in/s) | At 103 mm/s (4 in/s) |
|---|---|---|
| One gap only, as the design counts | 33 s | 50 s |
| Windermere loop, W-G3 and W-G2 overlap | **53 s of each 93 s lap** | **79 s of each 140 s lap** |
| From S1 to clear of W-G4 | **58 s** | **87 s** |
| From S1 to clear of W-G1 | **97 s** | **145 s** |

**Fix**
- Order: beer with an order first, by age of the order; then all others by age.
- Before a long train leaves S1 (or the office sidings), compare its table time with the arrival of every beer at the same gaps. If it would hold up the beer, it stays.
- A claim can be taken back until the train passes its last stopping point.
- Put the four rows above into the design and into the dispatcher's tests.

### F3. Phase 3: one turning direction is worse off (High, hard requirement)

**Where:** table in 3.4: clockwise trains may use U3 and U4 "away from A and B"; counter-clockwise trains have only U5 and U6.

**Proof** (`attack_check.py`; "turned" = runs over S1 the other way round, forward only)

| Track | Clockwise to counter-clockwise without the room | Counter-clockwise to clockwise without the room |
|---|---|---|
| Phase 2 with TB | no | no |
| Phase 3 with TB | **yes** | **no** |
| Phase 3 with TB and a second leg "TS" | yes | **yes** |

- Phase 2 is equal both ways. Phase 3 is not.
- So a counter-clockwise PASS-01 must pass B to turn. While B unloads, or arms at B stay down, only the other direction can turn.
- This is the preferred direction the host ruled out, made by the track instead of by a rule.

**Fix: a second turn-back leg "TS"**
- From the west leg (WC, south end) to the arrival leg (ARRS), about 2.0 m (6 ft 6 in), two turnouts, Phase 3 (P).
- It needs one more gap place, **P-G4**, both rails. Its setting is **M**, the same as P-G1 and P-G3. No third district (P, computed).
- **It does not fit the drawing yet.** My trial curve crosses the C siding. The first bend of the arrival leg and the C siding must be drawn again. UNVERIFIED until then.
- Section 9 of the design rejects this leg as "the same logic". It is not: it is the only one found that makes Phase 3 equal.
- **If the owners do not want TS,** the design must say plainly that one direction depends on B.

### F4. The district also flips when nobody is on a gap (High, size UNVERIFIED)

**Where:** 4.3 and 5.3 treat the flip as an answer to a train on a gap.

**Proof**
- DCC-EX: the signal is reversed "when a short circuit or overload is detected" (D). It does not ask why.
- It flips once, on the change from "on" to "alert" (S). In "alert" it does not flip again. "On" returns after about 20 ms without a fault (S).
- The rails at A are dead at rest. **Every RELEASE at A or B puts a locomotive back on a live output.** Its capacitors draw a short pulse. If that pulse reaches the 3.0 A trip, the district flips.
- With no train on a gap this does no harm. With another train rightly on a gap, the flip **makes** a short. The second flip does not come, output A trips, and all track stops.
- The same can happen at power-on with a train on a gap. The design's row "if that is wrong, it shorts and flips at once" misses it: the pulse can turn a right setting into a wrong one.
- This is no rare case: two RELEASEs per beer (E).

**Fix**
- Rule: no RELEASE while any gap of that district is occupied or booked for the next second. A beer waiting for its RELEASE comes first, so the other train is held before the gap.
- Limit the pulse in hardware: a soft-start part in the feed of each lift section.
- New test **T3b:** 200 RELEASEs with each locomotive and a lit car, current on a scope. Pass: peak under half the trip, no flip in the log. The same at power-on of the whole district.
- Count every flip. A flip without a train on a gap is an alarm.

### F5. TB gives a lap round the wellness room (Medium, a gain not used)

- With TB: N1, L3, N2 west part, TB, E1, S1, west leg, N1. **26.3 m (86 ft), both ways round, no gap, no flip** (P). Today's Nelson lap is 34.2 m (112 ft).
- The design calls TB only a turning leg.
- **Effect:** long trains need the room only to turn. B, A, the hatches and the claim rule then see mainly beer trains.
- **Price:** this lap shares L3 and 1.70 m (5 ft 7 in) of N2 with the Windermere loop. A 5.1 m train blocks that for about 57 s at 154 mm/s. Through the room it is 107 s (P, E).
- **Fix:** add this lap as a route in both directions and make it the usual lap for long trains when beer runs. It is also a strong reason to say yes to TB.

### F6. The new cut at B is not a wired protection (High)

**Where:** 7.4: all track goes dead "by wire" when a route is set for a train **with cars first**; the contact is "bridged when no such route is set".

**Proof**
- Only the program knows whether cars or locomotive lead. The bridge is therefore a program's decision.
- A wrong record after a turn is exactly the likely mistake. Then the bridge is closed and nothing protects B.
- Each trip also drops SR-T: the command station restarts and a person must press RESET T.

**Fix: a guard that asks nothing about the train**
- Use the two arm beams at B, 0.48 m (19 in) on each side of the lift centre. Give each a relay output.
- **Wired rule: beam blocked and plates not proven open = all track dead.** Broken wire = blocked.
- It works for every train, both ways, cars or locomotive first, and also for a car that rolls.
- A beer train at its mark stands clear of both beams, so normal unloading does not trip it (E, from `backing-design`).
- Distance: 0.36 m (14 in) from beam to machine. Needed: 21 mm in 0.2 s at 103 mm/s, plus 50 mm run-on, together about 70 mm (3 in) (E). A pushed long train may need more: UNVERIFIED, test T9 at B.
- Same guard at A, if the main track beside it turns out to need one (B15).

### F7. Port and Windermere can both be under one train (Medium)

**Proof**
- From P-G1 over NA, N1 and L1 to W-G1 there are **5.12 m (16 ft 10 in)** (P). The 20-car freight is 5.1 m (E). The spare of 2 cm (0.8 in) is far below the error of either number.
- Electrically this is allowed: ordinary track lies between, and each district flips by itself.
- The rule has no answer: a train may hold P-G1 and wait for W-G1. It cannot stand between them. Two such waits can lock each other.

**Fix**
- A train over 3 m (10 ft) books both districts before its first wheel reaches either gap, always in the same order (Windermere, then Port), whatever way it runs.
- Test: one train on P-G1 and W-G1 at once, both needing a flip.

### F8. Space at the lifts and at hatch 2 (Medium)

**Proof**
- The design gives 5.2 m (17 ft) between the hatch walls. I get **5.91 m (19 ft 5 in)** along the track (P).
- The need is also too low. With the lift design's own formula (E):

| Item | Least | With 3 s stored power in a locomotive |
|---|---|---|
| Clear of hatch 1 | 0.15 m | 0.41 m |
| Siding at A for 2.00 m of dead rail | 2.32 m | 2.74 m |
| Its two turnouts | 0.52 m | 0.52 m |
| Dead rail at B | 2.20 m | 2.20 m |
| Turnout after B, clear of hatch 2 | 0.41 m | 0.67 m |
| **Sum** | **5.60 m (18 ft 4 in)** | **6.54 m (21 ft 5 in)** |
| Against 5.91 m | 0.31 m to spare | **0.63 m too long** |

- The toe after B is 0.37 m (15 in) from the wall (P). The turnout ends about 0.11 m (4 in) before the panel. The lift design asks for 0.15 to 0.41 m.
- At the panel the two tracks are only 45 mm (1.8 in) apart (P). Both go through one opening.

**Fix**
- Correct both numbers.
- Decide the turnout after B in the B15 drawing: move it 0.04 to 0.30 m (2 to 12 in) towards B, or put it wholly outside hatch 2.
- W-G3 and W-G4 move with the toe. The 6.3 m of run changes by the same amount and stays ample.
- Keep locomotives with stored power barred, as the lift design already proposes.

### F9. Start-up of output B, and test T3 (Medium)

**Proof**
- After every start the board sets output A to MAIN and **output B to PROG** (S). The design sets B in the start block but does not say what holds if that fails. The room would then be on the programming output.
- The Throttle may change track modes after a confirmation (P5-145 in the system review). One wrong change on A would flip the reference for all other outputs.
- Outputs are checked one per program loop (S). With the shield there are four. **T3 with two outputs and an idle program is faster than the real thing** and can pass where Phase 3 fails.

**Fix**
- Read back all modes and trip limits before any power-on. Not as expected: power stays off.
- Lock mode changes while the layout is in service. A is never an AUTO or inverted output.
- Run T3 and T4 with the shield fitted, all four outputs on, the full automation program, network and screen running. Record the longest flip, not the average.
- If the longest is over 2 ms, use the separate module.

### F10. The new sentence for the report promises too much (Medium)

**Where:** 6.3: "Every train can turn at full length, in both directions".

**Proof**
- True forward only with TB, which is not decided. Without TB one direction needs up to 7.6 m (25 ft) cars first.
- Not true for Phase 1 as planned.
- Not shown for PASS-01: the corners are 0.39 m (15 in) as drawn, 0.56 m (22 in) as true quarter circles (P). For 85 ft cars 0.91 m (36 in) is advised. TB's wide curve does not help, because U5 and U6 run through those corners too.

**Fix, proposed text**
- "On paper every train is short enough to turn at full length in both directions: the two reversing districts are 11.4 m (37 ft) and 29.7 m (97 ft) long, the longest train 5.1 m (17 ft). Running forward both ways needs one added leg of about 1.5 m (5 ft), not yet decided. Nothing is tested. Whether PASS-01 fits the curves is open."

### F11. TB as drawn (Medium)

**Proof**
- Its turnout on N2 needs 0.26 m (10 in) of straight track. East of the drawn toe there is 0.13 m (5 in) (P).
- Two more turnouts make 16 at full build-out, 18 with TS. The earlier size estimate already finds 14 turnouts too many for the command station: about 290 flags of 256 (E, `full-size-phase1-system.md`, O5).
- Detectors, signals and tag readers for TB are not counted.

**Fix**
- Move the toe about 0.15 m (6 in) west. Then about 1.55 m (5 ft) of N2 is left, still enough for a beer train to stand on. The gap W-G3 gains the same 0.15 m.
- Count TB (and TS) in the flag, detector and signal lists **before** the owners decide.

### F12. Fast cut at hatch 2 (Low)

- The design sees that track beyond the gaps is on output A. It does not see that **a train standing over W-G3 or W-G4 feeds the room from A** after K4 has cut it, also inside the opening.
- The slower cut of all track ends it in under 0.2 s (E). Loss: about 26 mm (1 in) at 154 mm/s.
- **Fix:** no claim for the fast cut at hatch 2. Judge the hatch by the slower cut. Do ST3 with a train on the gap.

### F13. Claims about DCC-EX (Low)

| Claim in the design | What I found |
|---|---|
| "The page advises gaps in both rails" | **Not supported.** The page has no such advice for reversing. It says "only use dual insulated tracks", about mixing DC and DCC blocks (D). The need stands on its own reasoning |
| MAIN_INV is documented | Only its name is listed, no explanation (D) |
| MAIN_AUTO acts as auto reverser | **Supported** (D) |
| Auto-reverse per output, four outputs with the shield | **Supported** (D) |
| Beta on this processor family in 5.4.6 | **Supported** (D). Later state UNVERIFIED |
| Flip time | The pages give none (D). 5 ms and 100 ms agree with the 5.6.6 review (S) |
| "One flip in vain, then off, latched" | Only with KITT's own build. The stock program switches power on again after 40 ms (S). Say so in 5.3 |
| Board 2 as programming track **and** Port booster | UNVERIFIED. The manual does not say which modes work beside booster mode (D) |

### F14. Test table (Low)

- The proposed far-loop district contains turnout P1 and the programming spur. The spur has its own output.
- **Fix:** both rails cut on the spur behind P1. Never programme while the far loop is live.
- The gap "on N1 beside W1" falls in a piece 12 mm (0.5 in) long between two turnouts (P). Use insulated joiners at that rail joint.

## 4. Direction check

- No sentence of the design prefers a direction. The gap table, the four arrivals and the beams are equal both ways.
- **Two places still are not equal by effect:** F3 (track), and Phase 2 without TB (3.5).
- The wait for cars-first long trains at B (7.4) is equal both ways. With the guard of F6 it can fall.

## 5. New rule for section 5 (replaces 5.2 rules 1, 5 and 6)

1. A train books its whole passage in one step: gaps with their settings, track between, and a standing place beyond that takes its full length.
2. Two bookings may overlap only if they share no track and need the same setting at the same moment.
3. If a train needs both districts, it books both before the first gap.
4. Beer with an order goes first, the oldest order first. Others by age. No other train is given a booking that would hold up a beer.
5. A booking can be taken back until the train passes its last stopping point.
6. No long train waits in the wellness room.
7. No RELEASE at a lift while a gap of that district is occupied.

UNVERIFIED: this rule is reasoned, not simulated. T7 must run it with four trains, two each way, before anything is built.

## 6. Not checked

- The DCC-EX program itself, and the version that will be loaded.
- Inrush of any locomotive or lit car. No figure exists.
- Site: corner for TB, corner for TS, both hatch walls.
- Several trains at once in a simulation.
- Detector BD20 and huts during a flip (T5).

**Sources:** `turning-design.md`, `turning_check.py`, `polarity.py`, map page, lift, arms, backing and stop designs, `answers/test_table_layout.py`, `system-review.md`; dcc-ex.com: TrackManager page, EX-CSB1 manual, news of 5.4.6; DRV8874 data sheet (search extract only).
