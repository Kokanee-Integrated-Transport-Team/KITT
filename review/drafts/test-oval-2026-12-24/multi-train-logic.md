> DRAFT 1, first full draft, not reviewed or attacked yet (D-691, D-692, D-693). Do not build, buy or quote from it.

# KITT test oval: motion logic for several trains

Written 2026-12-24 in answer to D-691, D-692 and D-693. Paper only. Nothing was bought, built, flashed, powered or edited in a repository. This document replaces the motion logic of revision 4 (`test-oval-system.md`): its sections 7.2, 7.3 (routes, hold, turnout request), 7.6 rules 12 to 17, 8.2, 9.1, the motion rows of 9.2, and appendices B and C. Everything else in revision 4 stands: power, the booster script (7.4), the node (7.5) except where section 11 says so, the overload handlers, power-on (950), the stop text (960), clear stop (968).

How to read it. (E) marks an estimate. UNVERIFIED marks a fact nobody read at the source or measured. "A n" is row n of revision 4's appendix A (DCC-EX v5.6.6-Prod, file and line there). "[280]" is a source reading quoted from PR #280 and not re-read here. 1 scale mph = 5.13 mm/s.

Decisions checked at their latest row today: D-204, D-228, D-249, D-323, D-395, D-400, D-409, D-440, D-441, D-587, D-626, D-635, D-670, D-691, D-692. D-693 (the three trains) and D-696 (loading and delivery on B4) were relayed by the coordinator and not read in `decisions.md`. The DCC-EX source was not opened in this session: every firmware fact is from appendix A or is marked UNVERIFIED.

---

## 1. Summary

**What the finished oval does.** Three trains are the working case: beer train 1 (loco 6313; the host typed 6413, every record says 6313), beer train 2 (3176), and units 645 and 688 coupled as one train. They stand in three of the four stands (B3, B4, B5, B6). A train moves by legs: from a stand, over one curve (B1 or B2), into the free stand on the other side. Before a train gets any speed, an EX-RAIL task with no loco (the route task) takes the curve and the destination stand together, throws both turnouts of the curve while it is proven empty, proves them lined and gets both heads reported at proceed. Only then may a second task (the driver, with the train's address) take the leg and move. A train whose next leg is ready before its braking point runs through the stand. Otherwise it slows to a crawl in the stand and stops when its rear is proven clear of the turnout behind it. Automatic trains and a train driven by a person at the Pi's Throttle use the same route tasks and the same driver sequence.

A fault that concerns one train stops that train only, power on (train stop). A fault that means the system cannot account for every train stops everything and cuts power (full stop, as revision 4). A train stop not proven to have worked in 1.5 s (E) becomes a full stop.

A train is a list of units. A coupled train answers on one DCC address, its decoder consist address (CV19), so one stored speed, one reminder and one stop reach every unit (6.2). Each unit's facing is proven by a watched move before coupling and again by the order of its tags after (6.3).

**Maximum number of trains: three,** by the rule "stands in service minus one" (2.4). Four trains lock the oval. With three, some train can always move and every train can reach every stand. Two trains move at once whenever two legs share no block: always possible with two trains, and with three as soon as the first mover has left its stand.

**Where this differs from the starting architecture, and why.**

1. The leg is two EX-RAIL tasks: a route task with no loco that owns reservations, points and heads, and a driver that only sets speed. An ending task e-stops its loco (A 19) and `</ START cab n>` checks nothing (A 20). With the reservations in a task that has no loco, no end, refusal or second start of a driver can leave a block held or free one under a train. It is also the route-only sequence PR #263 3.9 asks for.
2. Hand driving sends no `<t>` speed. The person's request reaches EX-RAIL as request latches and the same driver sequence sends the lower of request and limit. So the cap is enforced in EX-RAIL. Cost: a hand driver has four speeds (stop, crawl, stand speed, leg speed).
3. EX-RAIL has its own clock for each moving train (a timer task). It is the only position check that does not pass through the Pi.
4. The move lock (reservation 7) stays, for the modes in which no leg is live: the commissioning crawl, a person's turnout request, arming, clear stop.
5. A train too long for a stand is not refused. It rests on the stand and the curve behind it together (the long-train rule, 4.5).

**Open problems.**

| # | Problem | What it blocks | What settles it |
|---|---|---|---|
| O1 | **Stand length against train length.** The shortest stand a train needs is S >= a1 + a2 + L + 60 mm (4.4). With the stand 0.5 m (E), the beams 100 mm inside each gap (E) and the pair 0.42 m (E), the pair needs 0.68 m and **does not fit**. It then runs under the long-train rule, which costs one curve while it rests, so mostly one train moves at a time. If a beer train with its can car (0.35 m, E) does not fit either, two long trains can block both curves and **three trains cannot run**: the roster allows one long train only | Two trains moving at once with the pair at rest; perhaps three trains at all | The host's ruler measurements: each stand gap to gap, each beam position, each train over couplers |
| O2 | **No reserved overlap past the stand.** PR #263 3.2 need 7 wants the turnout past the next signal reserved. On the oval that is the other curve; reserving it would allow one moving train only. This design uses a crawl in the stand and an overrun beam 55 mm before the fouling point instead. That covers every train that obeys its decoder. A decoder that ignores commands and runs through a stand at speed can reach a turnout another train is on before the full stop takes effect (3.5 (e)) | Nothing; a stated residual risk | Owner decision D1 |
| O3 | **Every sensor reaches EX-RAIL through the Pi** (D-400, D-587). Speed by position, arrival, overrun and "block empty" are computed by the Pi alone. EX-RAIL's clock and the nodes' own head and throw rules are the only independent checks | Nothing; marked line by line in section 12 | A CSB1-side occupancy source (D-249 route c), later |
| O4 | **Loop pass time of the command station** with 12 tasks alive is not measured (U-47). Every reaction time in section 4 assumes one driver round is 100 ms or less | Speeds above the crawl with two trains moving | Bench test T3; else lower speeds by 4.6 |
| O5 | **Train stop through the booster** (U-13). A train in a stand hears its stop only through the booster | Train stop with power on for a train in a stand | Bench test T5; until then such a train stop is sent with a full stop |
| O6 | **North-only stage** (D-323). No leg exists there. The stage has the crawl and, if agreed, out-and-back shunt legs (2.6). Three trains cannot be shown in it | Automatic multi-train running until D-323 is lifted | Owner decision D2 |
| O7 | **A train stopped across a beam of a turnout cannot get a head again** (the node clears a head only with its three beams clear). A person moves it on with the recovery crawl | Automatic resume in that case | Stands; it is PR #263's "a stop at a signal stands" |
| O8 | **A vehicle that draws no current, dropped between beams,** is seen by nothing (D-204's limit). The length and tag checks find the loss, not the car | Nothing; residual | A drawing wheelset and a tag on the last vehicle of every train; a person looks after "train parted" |
| O9 | **Consist behaviour is decoder behaviour.** That every unit obeys only the consist address when CV19 is set, and reverses with bit 7, is the NMRA rule and was not read for these decoders. The command station's own consist command (`<^ ...>`) was not found in appendix A and the source was not read for it | The coupled pair | Bench test T7, per unit, before coupling |
| O10 | **Limits in force on the locos** (D-297, D-301, M-01): 3176, 688 and 645 forward only at step 24 or below until a recorded first test each; reverse not approved for 6313. A back to back pair has one unit in reverse. This design keeps the limits (8.1); the tests that must come first are in 6.4 | Back to back coupling; any reverse leg | Owner decision D4 |
| O11 | Firmware behaviours used and not in appendix A, marked UNVERIFIED in 10.1 | Flashing | Bench test T1 |

---

## 2. Track model and capacity

### 2.1 Blocks

| Kind | Blocks | Role |
|---|---|---|
| Stand | B3 north main, B4 north bypass, B5 south main, B6 south bypass | A train may be planned to stop only here. One train per stand. B4 is the loading and delivery siding for beer trains only (D-696); B6 is a plain passing siding |
| Curve | B1 west (holds T1, T4), B2 east (holds T2, T3) | Running block, one train. No planned stop except the long-train rest (4.5) and the shunt leg (2.6) |

All six blocks need a BD20 with a passed loop-back. The interim stage with three is section 16.

Sense: **clockwise (CW)** = eastward on the north side, down the east curve, westward on the south side, up the west curve. **CCW** is the opposite. A train's facing is the sense it runs on a forward command.

### 2.2 Sensors by name

- Detectors D-B1 to D-B6.
- Beams, three per turnout: Tn-toe (curve side, outside the blade tips), Tn-M (main leg), Tn-S (bypass leg). Each leg beam must stand **inside the stand's detected section**, 55 mm or more beyond the clearance point (to be measured). So each stand has a beam near each end: B3 has T1-M and T2-M, B4 has T1-S and T2-S, B5 has T4-M and T3-M, B6 has T4-S and T3-S.
- Readers as revision 4 section 2.4, two per block.
- Heads: Tn F (at the toe, for a train coming from the curve), Tn M and Tn S (at the block joint, for a train leaving the stand).

### 2.3 The sixteen legs

One row per direction. C = closed, T = thrown. Heads are DCC addresses. Beams are in the order a good train breaks them. The overrun beam is the far-end beam of the destination stand.

| Leg | Origin, curve, destination | Sense | Origin turnout | Destination turnout | Heads: origin, destination | Beams in order | Overrun beam | Readers in order | Onward legs |
|---|---|---|---|---|---|---|---|---|---|
| L01 | B3, B2, B5 | CW | T2 C | T3 C | 22, 31 | T2-M, T2-toe, T3-toe, T3-M | T4-M | B3-02, B2-01, B2-02, B5-02 | L05, L06 |
| L02 | B3, B2, B6 | CW | T2 C | T3 T | 22, 31 | T2-M, T2-toe, T3-toe, T3-S | T4-S | B3-02, B2-01, B2-02, B6-02 | L07, L08 |
| L03 | B4, B2, B5 | CW | T2 T | T3 C | 23, 31 | T2-S, T2-toe, T3-toe, T3-M | T4-M | B4-02, B2-01, B2-02, B5-02 | L05, L06 |
| L04 | B4, B2, B6 | CW | T2 T | T3 T | 23, 31 | T2-S, T2-toe, T3-toe, T3-S | T4-S | B4-02, B2-01, B2-02, B6-02 | L07, L08 |
| L05 | B5, B1, B3 | CW | T4 C | T1 C | 42, 11 | T4-M, T4-toe, T1-toe, T1-M | T2-M | B5-01, B1-02, B1-01, B3-01 | L01, L02 |
| L06 | B5, B1, B4 | CW | T4 C | T1 T | 42, 11 | T4-M, T4-toe, T1-toe, T1-S | T2-S | B5-01, B1-02, B1-01, B4-01 | L03, L04 |
| L07 | B6, B1, B3 | CW | T4 T | T1 C | 43, 11 | T4-S, T4-toe, T1-toe, T1-M | T2-M | B6-01, B1-02, B1-01, B3-01 | L01, L02 |
| L08 | B6, B1, B4 | CW | T4 T | T1 T | 43, 11 | T4-S, T4-toe, T1-toe, T1-S | T2-S | B6-01, B1-02, B1-01, B4-01 | L03, L04 |
| L09 | B3, B1, B5 | CCW | T1 C | T4 C | 12, 41 | T1-M, T1-toe, T4-toe, T4-M | T3-M | B3-01, B1-01, B1-02, B5-01 | L13, L14 |
| L10 | B3, B1, B6 | CCW | T1 C | T4 T | 12, 41 | T1-M, T1-toe, T4-toe, T4-S | T3-S | B3-01, B1-01, B1-02, B6-01 | L15, L16 |
| L11 | B4, B1, B5 | CCW | T1 T | T4 C | 13, 41 | T1-S, T1-toe, T4-toe, T4-M | T3-M | B4-01, B1-01, B1-02, B5-01 | L13, L14 |
| L12 | B4, B1, B6 | CCW | T1 T | T4 T | 13, 41 | T1-S, T1-toe, T4-toe, T4-S | T3-S | B4-01, B1-01, B1-02, B6-01 | L15, L16 |
| L13 | B5, B2, B3 | CCW | T3 C | T2 C | 32, 21 | T3-M, T3-toe, T2-toe, T2-M | T1-M | B5-02, B2-02, B2-01, B3-02 | L09, L10 |
| L14 | B5, B2, B4 | CCW | T3 C | T2 T | 32, 21 | T3-M, T3-toe, T2-toe, T2-S | T1-S | B5-02, B2-02, B2-01, B4-02 | L11, L12 |
| L15 | B6, B2, B3 | CCW | T3 T | T2 C | 33, 21 | T3-S, T3-toe, T2-toe, T2-M | T1-M | B6-02, B2-02, B2-01, B3-02 | L09, L10 |
| L16 | B6, B2, B4 | CCW | T3 T | T2 T | 33, 21 | T3-S, T3-toe, T2-toe, T2-S | T1-S | B6-02, B2-02, B2-01, B4-02 | L11, L12 |

Names used for a leg L: origin stand s1, curve c, destination stand s2, the other curve o, origin turnout To, destination turnout Td, heads Ho and Hf, departure beam (first in the list), approach beam (Td-toe), entry beam (last in the list), overrun beam.

Speed class of a leg: **Slow** if either turnout is thrown, **Normal** if both are closed. This is stricter than PR #263 3.8 (Slow only until the tail is clear of the diverging points).

Legs into or out of B4 (L03, L04, L06, L08, L11, L12, L14, L16) are granted only to a beer train (the dispatcher's rule, and the 438 rules of PR #263 3.6 when the zone is built). That is a routing rule, not a safety rule: the Pi alone enforces it.

### 2.4 Capacity rule and proof

**Rule.** A layout of stands and running blocks may hold at most S - 1 trains, S being the stands in service, and only if its rest-state graph (every train in a stand; a move is one leg into a free stand) is strongly connected for that number and for the senses each train may run. The Pi computes this from the track plan and roster in `kitt-stage.toml` at start and refuses a roster above it. Oval, stage 3: S = 4, three trains.

**Proof that nothing gets stuck (oval, up to three trains that fit their stands).**

1. A leg is taken whole or not at all with `IFRESERVE`, which never waits (A 25). A train that has started a leg holds everything it needs to finish it. Barring a fault, every leg in flight ends with its train at rest in a stand.
2. Each block has one reservation bit and is reserved before it is entered, so no two trains share a block.
3. Take any state with all trains at rest. At least one stand F is free and both curves are free. If a train stands on the side opposite F it can take a leg to F over either curve, so also in its one permitted sense. If none does, all trains are on F's side, which has one other stand, so there is one train and it can go to either stand opposite. A legal leg always exists.
4. The coordinator's exhaustive model (`leg_model.py`; every order of events; all trains one way, and all trains both ways) found no shared block, no stuck state and no unreachable stand for one, two or three trains, and four trains stuck. Mixed running (some trains forward-only CW, some CCW, as the limits of O10 may force) is covered by step 3 for "never stuck" but was not modelled for "every stand reachable": new test T9.
5. Run-through adds no case. A running train asks for its next leg while it holds the present one. If refused it loses nothing and stops in the stand it holds. It never waits in a curve for a block.

With one long train (4.5) step 3 changes: at rest the long train also holds the curve behind it. The other curve is free. A train opposite F reaches F over the free curve if its permitted sense uses that curve from its side; the long train's own onward leg always uses the free curve. A hand check of the twelve rest states with the pair in a main stand found a legal leg in each, but this is not modelled either (T9). With two long trains both curves can be held at rest and nothing moves: refused by the roster check.

### 2.5 Following, opposite running, three trains

**Following into a stand that is being vacated.** Train A stands in B5 and leaves by L05. Train B in B3 wants L01 (B3, B2, B5). B's route task is refused while B5 is reserved. A's route task frees B5 only when D-B5 and both B5 beams read empty and D-B1 reads occupied (3.3 state A): A's last drawing axle is over the gap and its rear is past T4-M. From then B's route can be taken. B never starts toward a block that is still held; that would need a planned stop in a curve. Headway: A's time to leave plus B's gate, 3 s to 6 s (E) with no turnout to move, and 30 s more where a turnout that A's route cleared a head over must change (the node's approach time).

**Opposite ways.** Two trains are never given one block from two ends, because each holds its whole path to the far end of its destination stand before it moves. A meet is made through the stands. With two trains: A in B3 runs L02 to B6 over B2. As soon as B3 is freed, B in B5 runs L05 to B3 over B1. Both are then moving at the same moment, in opposite directions on opposite sides.

**Three trains.** One stand is free. The first mover takes it. As soon as its origin stand is freed (state A), a second train on the far side may take a leg into that stand over the other curve. So two trains move at once for part of most moves, and continuous circulation is a chain of such moves.

### 2.6 The stage with only the north straight live (stage 2, D-323)

B5 and B6 are dead and not in the stage's block list; district A2 is not in the stage's district list, so its absence is not a fault. T3 and T4 must still be proven lined. Every leg of 2.3 starts or ends in a south stand, so the capacity rule gives **no leg**. Stage 2 has:

- the commissioning crawl (7.4);
- if the owner agrees (D2), four **shunt legs**: out of B3 or B4 over B1 or B2 and back into the same stand. Authority: the stand and the curve. The train runs out at Slow; the Pi stops it when its lead tag is read at the far curve reader; the far toe beam is its overrun beam; it returns in reverse by the arrival rules of section 4. It cannot return to the other north stand, because the near turnout cannot be thrown with a train in its block. Two trains can shunt at once, one on each curve. A shunt leg needs reverse, so today only for a loco whose reverse is approved (O10).

Three trains cannot be shown in stage 2. What the stage shows: each train alone (identity, facing, stops, the pair's rules), reservations, throws, heads, two trains moving at once on separate curves, every stop and recovery.

---

## 3. The leg state machine

### 3.1 Tasks

| Task | Started by | Loco | Owns |
|---|---|---|---|
| **Route task** for leg L | the Pi, `</ START 300+L>` | none | reservations of c and s2, both throws, both heads, the watch of lined and heads, the release of s1 and c on proof |
| **Driver** for leg L | the Pi, `</ START addr n>` after the route is ready | the train's address | the speed: the lower of limit and request; the stop |
| **Timer** for curve c | the driver | none | EX-RAIL's own clock for the movement on c (4.7) |

Per-train signals are keyed by curve (1 = B1, 2 = B2), not by train. A moving train is driven under exactly one leg at a time, that leg has one curve, and a curve has one holder. So two sets of latches serve any number of trains.

### 3.2 Reservations and mirror latches

| Reservation | Meaning | Taken | Given back |
|---|---|---|---|
| 1 to 6 (B1 to B6) | block held | stand: by registration (8.2), or as destination by a route task. Curve: by a route task or a person's turnout request | stand: by the route task of the leg that leaves it, on proof (state A). Curve: by its route task on proof (state C), or on cancel before any driver took the leg |
| 11 to 26 (CLAIM, L01 to L16) | this ready route has a driver | by the driver at its start, or by the route task itself to cancel | by the route task at its end |
| 8, 9 (DRV, curve 1, 2) | a driver task is alive for this curve | driver at entry | driver at every exit |
| 27, 28 (TMR, curve 1, 2) | a timer task is alive | driver, before it starts the timer | the timer at its end |
| 7 | exclusive lock, modes with no leg live | crawl hold, turnout request, arm, register, clear stop | the same sequence at its end |

Each block has a latch **HELD_b** (132 to 137), set by the taker in the opcode after it took the reservation and cleared in the opcode before it frees it. The block guard reads it, because no opcode tests a reservation without taking it.

**Why a reservation is never left held.** (1) Nothing kills a task: `KILLALL`, `KILL` and `PAUSE` are in no sequence and not on the allowlist. (2) Every wait of a route task tests 202 and has a time limit, except the two release waits, which are meant to hold until the train is proven out. (3) A ready route that no driver takes cancels itself after 10 s. (4) The Pi reads `</>` each second: every RESERVED flag must belong to a live route task or to a registered standing train, else alarm "reservation leak" and no new leg over that block (13, N5). (5) A restart of the command station zeroes all flags (A 39).

**Why a reservation is never freed under a train.** (1) Only the task that took it frees it, at three places: cancel (possible only when the route task itself takes CLAIM, so no driver ever had the leg), state A, state C. (2) A and C act on a positive order of readings, never on time: s1 empty with c occupied; then s2 occupied; then c empty. "Empty" is the Pi's EMPTY latch: the raw detector clear and proven by loop-back, and every beam of that block clear, without a break for 0.3 s (E), fresh; and not while a "train parted" or "tag missing at the rear" flag stands for the train that was in it (6.5). (3) The serial `FREE` is not on the allowlist. (4) A driver frees only its own DRV flag.

### 3.3 States of the route task

| State | Entered when | What it does | Leaves to |
|---|---|---|---|
| R0 request | `</ START 300+L>` | Refuse (event 30) if 202 set, 201 clear, ARMED (206) clear, hold (219) set, or HELD_s1 clear. `IFRESERVE(c)`, then `IFRESERVE(s2)`; if the second fails `FREE(c)` and refuse. Set HELD_c, HELD_s2 | R1, or ends |
| R1 throw | both taken | Require EMPTY_c and EMPTY_s2. For To then Td: if the wanted lined latch is not set, require throw allowed (215 to 218), send the throw **once**, `ATTIMEOUT(lined, 5000)`. Then for each: `UNLATCH(lined)`, `ATTIMEOUT(lined, 1000)`, so the Pi must set it again from a fresh report (PR #280 5.4, once). Require the other position's latch clear, EMPTY_c and EMPTY_s2 again, 202 clear | R2, or cancel |
| R2 heads | lined proven | Eight rounds: both proceed aspects, `DELAY(250)`; both head latches set: go on | R3, or cancel |
| R3 ready | heads reported | Clear HALT_c, SLOW_c, END_c. Set READY_L. Event 31. Twenty rounds of 500 ms: re-send aspects; 202, CANCEL_c, a lined or head latch lost, or the last round: cancel; DRVON_c set: go on | A, or cancel |
| cancel | from R0 to R3 | `IFRESERVE(CLAIM_L)`; if it fails a driver has just taken the leg: go to A. Else clear READY_L, Stop to both heads, clear HELD_c and HELD_s2, `FREE(c)`, `FREE(s2)`, `FREE(CLAIM_L)`, event 32, end | ends |
| A leaving | a driver holds CLAIM_L | Every 100 ms: watch lined To, lined Td, heads Ho and Hf, HALT_c, 202. Every fifth round re-send the aspects. Hf's aspect is the "to Stop" code unless an onward leg's READY is set. **Release of the origin:** EMPTY_s1 set and EMPTY_c clear: clear HELD_s1, `FREE(s1)`, Stop to Ho, event 33 | B; on a lost proof: A' |
| B in the curve | origin freed | Watch lined To, lined Td, head Hf, HALT_c, 202. When EMPTY_s2 clears: Stop to Hf | C; or B' |
| C entering the stand | s2 occupied | Watch lined Td, HALT_c. **Release of the curve:** EMPTY_c set: clear HALT_c, LINK_o, DRVON_c, READY_L, HELD_c; `FREE(c)`, `FREE(CLAIM_L)`, event 34, end. s2 stays reserved and HELD | ends; or C' |
| A', B', C' stopped | a proof lost, 202 set, or HALT_c found set | Set HALT_c, clear READY_L, Stop to the heads, event 35. Keep every reservation. Throw nothing. Go on testing the release condition of the same state. On RETRY_c (a person's command): clear it; require 202 clear and lined as wanted; in A' and B' send the heads for eight rounds and require their latches; clear HALT_c, set READY_L, event 31 | back to A, B or C |

A long train (4.5) rests with its route task in state C. The curve is freed when the train has left on its next leg.

| Step | Event | Who evaluates |
|---|---|---|
| request | `</ START 300+L>` | Pi (dispatcher); nothing is trusted |
| reservation | c then s2, both or neither | EX-RAIL |
| throw | once per turnout, curve proven empty | EX-RAIL; the node applies its own hold and beams and may refuse |
| lined | contacts, CAN, Pi latch, confirmed twice | node, Pi, EX-RAIL |
| heads | aspect packets; node shows them only with points proven and far district live; shown aspect back on CAN | EX-RAIL, node, Pi |
| authority | READY_L; driver start with token 210; driver takes DRV, TMR, CLAIM | EX-RAIL; the Pi chooses the address (Pi alone) |
| moving | crawl until departure proven, then leg speed | driver on the Pi's limit latches; timer |
| braking | approach beam: stand speed. Stand entered: crawl | Pi latches; timer SLOW |
| arrived | rear proven clear: limit 0, `STOP` | Pi latch; driver |
| freed | origin in state A, curve in state C | route task on EMPTY latches |

### 3.4 Run-through

The dispatcher starts the route task of an onward leg L2 while the train runs on L. L2's blocks are the other curve o and a stand s3; it shares nothing with L. When L2 is ready the Pi sets THRU_L2. The driver's round tests in this order: THRU_L2, READY_L2, `IFRESERVE(DRV_o)`, `IFRESERVE(TMR_o)`, `IFRESERVE(CLAIM_L2)`. If all pass it sets LINK_o and DRVON_o, starts the timer of o, frees DRV_c, prints event 42 and goes on in L2's driver sequence, reading the limit latches of o. The Pi keeps the limit latches of both curves equal while one train holds both.

The Pi sets THRU_L2 only before the train's approach beam has broken. After that the train is braking and is brought to a stand, and the onward leg is started from rest. So the choice is never made inside the braking distance.

While LINK_o is set the driver also obeys HALT_c. L's route task clears LINK_o when it frees c. So a through train is stopped by a fault on the curve it is leaving, and not once it is proven out of it. s2 is freed by L2's route task in its state A, as any origin.

### 3.5 Hard cases, traced

**(a) Two legs requested in the same loop pass that share a block.** L01 (B3, B2, B5) for one train and L11 (B4, B1, B5) for another: different curves, same destination. Both `START` lines are read between passes; two tasks exist. EX-RAIL runs one opcode of one task per pass (A 23). Pass 1: L01 `IFRESERVE(2)` succeeds. Pass 2: L11 `IFRESERVE(1)` succeeds. Pass 3: L01 `IFRESERVE(5)` succeeds. Pass 4: L11 `IFRESERVE(5)` fails; its next opcode is `FREE(1)`; event 30; it ends. HELD_1 was never set, and the block guard acts only when EMPTY is clear, so the passes with reservation 1 taken and HELD_1 clear change nothing. If the two legs share the curve, the second fails at its first opcode. No order of passes gives both, because test and take are one opcode (A 25).

**(b) A train stop during a throw for another train.** Train A runs L09 over B1. Route L02 (B3, B2, B6) for train B is in R1 and has just sent the throw of T3. Head 41 drops in front of A. A's route goes to B' and sets HALT_1; A's driver sends the e-stop to A's address only. L02's task reads no latch of B1, T1 or T4. T3 finishes its move in B2, which L02 holds and which is proven empty; lined is set and confirmed; L02 goes to R2 and R3; B's driver may start. Power stayed on. If A's stop is not proven (5.4) the full stop comes; L02 sees 202 at its next test and cancels, because B never had the leg, or goes to A' if B had started.

**(c) The Pi restarts with two trains moving.** t = 0: the broker stops. Latch 200 is not set again. The guard's Pi-alive test fires 0.5 s to 1.0 s later: `START(964)`, then every Pi-set latch is cleared. 964: 202, `ESTOPALL`, lock, 100 ms, power off. Run-on before the e-stop: at most 154 mm at leg speed, 51 mm at the crawl; 4.6 shows both stay inside the leg's blocks. Both drivers find 202 and end. Both route tasks go to A', B' or C' and keep their reservations. When a person starts the broker it resets the command station (revision 4 rule 8): flags zero, no task but the guards, unarmed. The broker's journal gives the last known place of each train as a hint only. Recovery is 8.3: each train is located by a watched move, brought into a stand, registered; then arm.

**(d) A full stop while one leg is between reserve and throw.** Route L is in R1 holding c and s2; its train stands in s1 with no driver. R1 tests 202 before the throw and after each wait: cancel. `IFRESERVE(CLAIM_L)` succeeds, since READY_L was never set and no driver can exist. c and s2 are freed. If the stop fell in the one pass between the test and the `THROW` opcode, the packet may reach the rails before power goes off 100 ms later; the turnout then moves in a curve that is held and proven empty, the wait for lined ends on 202, and the cancel follows. The points may lie either way. No train had authority over them. 960 clears ARMED; arming again needs every block empty or held.

**(e) A train overruns its stand into a reserved curve.** Train X arrives in B5 by L01 and does not stop. Train Y is leaving B6 by L08 over B1, T4 thrown. X's rear-clear stop is sent and has no effect. X's head breaks T4-M, X's overrun beam: train stop for X (HALT_2 while X's driver lives, and the Pi's own e-stop for X's address). The 1.5 s proof window starts. X does not stop. Its next event (T4-toe blocked with Y not there, X's tag at B1-02, or T4's blades forced so lined is lost) is "progress after a train stop": the Pi starts 967, the full stop, in that pass. Without the Pi's judgement: forced blades clear T4's lined latch, Y's route goes to A', Y is e-stopped; node TC-04 drops head 43 itself. From T4-M to the fouling point is 55 mm; to the blades about 150 mm (E): 1.0 s at leg speed. The full stop takes about 0.45 s from the second event. So a collision at T4 is possible if X runs at leg speed and Y is on the points in that second. At the crawl, the only speed a working system allows there, X stops within 20 mm of the beam. This is O2.

**(f) The rear still stands on the curve when the front is at the stop point.** The train is longer than its record, or D-c stays occupied. "Curve empty and entry beam clear for 0.3 s" does not come. The train crawls on. Its head breaks the overrun beam: train stop, head about 20 mm past the beam, 35 mm short of fouling. The route task stays in C: c and s2 held, nothing freed. The far turnout's node sees its leg beam blocked, so it refuses throws and clears no head; legs over the other curve that use that turnout wait. Alarm "train does not fit its stand". A person sets the train back with the recovery crawl (7.3) until the overrun beam is clear; the train is then a long train (4.5) and its record is corrected. A train recorded as long never gets this far: it is stopped by the timed crawl of 4.5.

---

## 4. Speed and stopping

### 4.1 Where a train is known to be

| Evidence | Says | Delay to the Pi (E) |
|---|---|---|
| Reservation | the only blocks it may be in | none |
| Detector | at least one drawing axle in the block | node filter 5 ms, BD20 release (U-29), CAN 10 ms |
| Beam goes blocked | the head is at the beam | 3 samples of 5 ms, CAN 10 ms |
| Beam clear for 0.3 s | the rear is past the beam | the same plus 0.3 s |
| Reader | a unit's tag is over the reader: identity; which unit leads; head at reader + that tag's offset | reader slice, not measured; 30 scale mph limit stands |
| Timer | time since the driver started | none |

The Pi keeps a zone per train: berth of s1; departing; in c; approaching; in s2; berthed. Each change needs its beam or detector event in the leg's order. An event out of order is a train stop (5.2).

### 4.2 Speed limit by position

Each speed is a step measured per train. A coupled train uses the lower of its units' caps. Until each loco's first test is recorded, every step is 24 or below (O10).

| Zone | Limit, scale mph | Latches set for the curve | Ends at |
|---|---|---|---|
| Standing, no ready route | 0 | none | |
| Departing | crawl 10 (51 mm/s) | V1 | departure beam blocked and D-c occupied, no other beam of the origin stand blocked, and where a reader lies ahead of the lead tag in the stand, that tag read |
| In the curve | Normal 30 (154 mm/s) or Slow 20 (103 mm/s) | V1, V2, V3 | approach beam blocked, or the lead tag at the second curve reader |
| Approaching | stand speed 20. Leg speed kept if the driver printed event 42; then the lower class of the two legs | V1, V2 | D-s2 occupied or the entry beam blocked |
| In the stand | crawl 10 | V1 | D-c clear, Td-toe and the entry beam clear, 0.3 s |
| Berthed | 0 | none | |

A train whose facing proof is incomplete (6.3) or which was just resumed has the crawl everywhere until proven.

The limit latches are cleared on a fast path: when a CAN frame with a watched change arrives the broker writes the `UNLATCH` at once. A latch is set only in the 100 ms pass. So the fast path can only slow or stop.

### 4.3 The driver's choice

Each round: leg speed if V3 is set and SLOW_c is clear; else stand speed if V2 is set; else crawl if V1 is set; else `STOP` and end. For a hand movement each class also needs its request latch (7.1).

### 4.4 Stopping in the stand: the arithmetic and the formula

Along a stand of length S between gaps: a1 = entry gap to entry beam, a2 = overrun beam to exit gap. Train length L over couplers.

Reaction, beam change to decoder: node 15 ms + CAN 10 ms + Pi fast path 25 ms + serial 2 ms + one driver round 100 ms (O4) + packet and decoder 100 ms = **250 ms** (E). Braking at the crawl with decoder momentum off (CV3 = CV4 = 0, a roster condition): 5 mm (E, U-7).

- The stop is ordered when the rear has been clear of the entry beam for t_c = 0.3 s: rear at a1 + v x t_c = a1 + 15 mm.
- Rear at rest between a1 + 15 and a1 + 15 + 51 x 0.25 + 5 = a1 + 33 mm.
- Head at rest at most a1 + L + 33. It must stay short of the overrun beam.

**Shortest stand for a train:**

S_min = a1 + a2 + L + v_crawl x (t_c + t_react) + d_brake + m

with v_crawl x (t_c + t_react) = 51 x 0.55 = 28 mm, d_brake = 5 mm, and m = 27 mm for measurement error and coupler slack: **S_min = a1 + a2 + L + 60 mm.** Each term is replaced by its measured value.

| Train | L (E) | S_min with a1 = a2 = 100 (E) | with a1 = a2 = 55 (the least the beam rule allows) | Fits 0.50 m | Fits 0.56 m (22 in) |
|---|---|---|---|---|---|
| 645 + 688 | 0.42 m (0.40 to 0.45) | 0.68 m | 0.59 m | no | no |
| Beer train, loco and can car | 0.35 m | 0.61 m | 0.52 m | no | only with beams at 55 mm |
| SD40-2 alone | 0.24 m | 0.50 m | 0.41 m | only just | yes |

So on the figures in hand the pair is a long train, and the beer trains are long unless the beams can stand close to the gaps. Nothing here can be decided before the measurements of O1.

One fault more (the Pi dies in the worst second): the head runs 51 mm further, so at most 24 mm past the overrun beam for a train at its limit, 31 mm short of fouling.

### 4.5 The long-train rule

A train with S_min above the stand's S is recorded **long for that stand**.

- It is stopped by a **timed crawl**: from the entry beam going blocked the Pi allows the crawl for t = (S - a1 - a2 - 60 mm) / v_crawl and then clears V1. That is a time, not a sensor; the overrun beam and the timer back it. Its head rests about 60 mm short of the overrun beam, so the far turnout's beams stay clear and it can be given a head to leave.
- Its tail rests on the destination turnout and in the curve. Its route task stays in state C: the curve and the stand stay held, the turnout behind cannot be thrown and no route over that curve is given (requirement R-69).
- The curve is freed when the train has left on its next leg, which is always over the other curve.
- A long train never reverses out of a stand: its tail is on points lined for its arrival, and a leg the other way would need them and the curve it already holds. It runs one way round.
- **At most one long train** is on the roster. With two, both curves can be held at rest and nothing moves.
- If, after measurement, more than one of the three trains is long for every stand it may use, **three trains cannot run** on this oval. The choices are then: the pair runs as one unit and the other stands dead (unpowered, a wagon with a tag and drawing axles) so nothing changes; shorter beer trains (no can car in multi-train sessions); or longer isolated stands (move the gaps and beams outward if the measured clearance points allow). That is owner decision D3.
- A long train with its tail across the gap keeps two districts joined through its wheels. That is normal in DCC; what it does on a dead district is revision 4's F36.

The loading and delivery stop in B4 (BDR, D-517 DR3) is a spot stop: the same crawl from the entry beam, the stop on the spot beam instead of rear-clear, the timed crawl as its timeout, and "arrived" only when the spot beam, D-B4, the lead tag, speed 0 and the curve empty agree (R-13, R-14). The spot beam is not on revision 4's list (section 15).

### 4.6 Run-on past the end of authority, and what catches it

| Case | Speed | Run-on | Caught by | Ends |
|---|---|---|---|---|
| Normal stop | crawl | 15 to 33 mm past rear-clear | | berthed |
| Stop latch lost on the serial line | crawl | + 51 mm per second | 1 s re-assert; overrun beam | train stop 20 mm past the beam, 35 mm short of fouling |
| Stand entry not seen | stand speed | 103 x 0.25 + 20 = 46 mm past the overrun beam | overrun beam; timer | train stop 9 mm short of fouling (E): no margin, T4 measures it |
| Approach not seen | leg speed | SLOW_c lowers it after its time | D-s2, entry beam, timer | crawl in the stand |
| Pi dies | any | up to 1.0 s at the present speed | guard, 964 | full stop inside its own blocks |
| Decoder ignores commands | any | until power is cut | overrun beam, then any further event: full stop | O2 |

If the measured driver round is T, every run-on grows by speed x (T - 0.1 s). Pass mark T <= 100 ms. Above 200 ms the stand speed becomes the crawl and Normal becomes 20 scale mph before two trains move at once.

### 4.7 EX-RAIL's own clock

A driver that starts on curve c starts the timer of c. The timer checks at T_dep = 6 s that V2 is set (departure proven), else sets END_c; sets **SLOW_c** after T_slow = 0.85 x (approach distance / leg speed), about 9 s (E); sets **END_c** after T_end = 40 s (E). SLOW_c bars leg speed. END_c makes the driver stop, set HALT_c and print event 46 ("late arrival"). The timer ends when DRVON_c clears. A hand movement ignores T_dep and T_end (a person may wait) but not SLOW_c.

---

## 5. Stops

### 5.1 Two levels

| | Train stop | Full stop |
|---|---|---|
| What | e-stop to one address: `FWD(1)`, raw code 1 (A 17), which skips momentum. HALT_c set | revision 4's stop: 202, `ESTOPALL`, lock, power off. Also clears ARMED |
| Power | on | off |
| Other trains | go on | all stopped |
| Reservations | kept | kept, unless the command station restarts |
| Return | a person: look, "retry", "resume" for that train | a person: clear stop, power on, picture check (8.4), arm, resume per train |

This agrees with PR #280 OQ-2 (only that train, power on) and adds the escalation of 5.4.

### 5.2 Causes

| # | Cause | Level | Why | Who acts | Time to the stop packet (E) |
|---|---|---|---|---|---|
| 1 | A head of its route, not yet passed, drops | train | every block is still explained | route task; the node drops the lamp itself | 0.45 s |
| 2 | Lined proof of a turnout of its route lost | train | as 1 | route task | 0.45 s |
| 3 | Late arrival: EX-RAIL's clock ran out | train | it is inside its own blocks | timer, driver | at T_end |
| 4 | Departure not proven in 6 s | train | at the crawl it moved 0.3 m at most | timer | 6 s |
| 5 | A tag that does not belong: another train's tag at a reader of its path; its own tag at a reader in a block another train holds; unit tags in the wrong order | train, each moving train named | identity is in doubt, the blocks are still explained | Pi | 0.25 s |
| 6 | A beam or detector of its own blocks changes out of the leg's order | train | as 5 | Pi | 0.25 s |
| 7 | Overrun beam blocked with no onward leg taken | train; cause 13 armed | still in its own stand | Pi | 0.25 s |
| 8 | Train parted, or slower than 0.6 of its speed between two beams (6.5) | train; its blocks not reported empty until a person confirms | the loss is inside held blocks | Pi | 0.25 s |
| 9 | Hand heartbeat lost | train | only that train depends on the person | guard loop | 0.5 to 1.0 s |
| 10 | A node of its route stale or restarted, every block it reads being held | train | | route task on lost latches | 0.45 s |
| 11 | "Stop train k" at the screen | train | asked | Pi | 0.15 s |
| 12 | A block of the stage that nobody holds is not proven empty for 0.3 s: something is there, or the block is blind (silent node, detector unproven) | **full** | an occupancy nobody can explain, or a place where one could hide | block guard (EX-RAIL) | 0.5 s |
| 13 | Progress after a train stop; no stop in the speed read-back | **full** | the train stop did not work | Pi (967); block guard | 5.4 |
| 14 | A held block shows a second train; a tag nobody knows; any tag in a block nobody holds | **full** | the system cannot account for every train | Pi | 0.35 s |
| 15 | Pi-alive expiry, USB lost, broker restart, in mid-leg or not (D-670) | **full** | nobody is computing positions | guard | 0.5 to 1.0 s |
| 16 | District lost, trip, RailSync lost, power-on timeout | **full**, all trains (coordinator's ruling for now) | revision 4 | guard, handlers | as revision 4 |
| 17 | CAN lost; P6 or P8 hung | **full** | every block blind | guard, block guard | 0.45 s |
| 18 | Loop challenge fails; command station silent | **full**, then reset | revision 4 | Pi | 1 s |
| 19 | Operator stop; Throttle red button; TRACK POWER STOP | **full** | asked | Pi; the switch | as revision 4 |
| 20 | Exclusive crawl: heartbeat or a lined proof lost | **full** | revision 4; nothing else moves in that mode | guard, Pi | as revision 4 |

**How cause 5 and 14 fit the code on main.** The coordinator reports that `services/pi_services/occupancy.py` (about lines 920 to 995 at 53ca07c; not re-read here) halts when a tag is read where KITT does not have that train. That halt stays as the detector, and the broker decides the level: if every block is still held by a known train (the read contradicts who, not where), the trains named are stopped, power on; if the read cannot be fitted to any held block, or the tag is unknown, it is cause 14 and a full stop with power off. So the new rule is narrower than main in the first case and stricter in the second (main leaves power on).

### 5.3 What a train stop does

1. The source sets HALT_c (route task, guard, Pi) or END_c (timer). If the Pi is the source it also sends the e-stop for that address itself (11.2).
2. The driver's next round: `FWD(1)`, HALT_c, event 44, 3 s, free DRV_c, `SETLOCO(0)`, end.
3. The route task finds HALT_c: Stop to its heads, READY_L cleared, event 35, state A', B' or C'. Reservations stay.
4. Nothing moves again by itself. A person looks, gives "retry" (the route proves lined and heads again), then "resume" (the resume entry, 10.6). After a resume the limit is the crawl until the next event of the leg's order.

### 5.4 Escalation

After the e-stop for a train the Pi requires: (a) within 0.3 s `<t addr>` answers with the stop or e-stop speed byte (form U-12); (b) once 1.5 s have passed (E; from the measured coast, U-7), no beam, detector or reader event that shows the train moving on. If (a) fails, or such an event comes after the window, or at any time an event shows the train outside its held blocks: `</ START 967>`. The block guard gives the same full stop without the Pi's judgement when the train makes an unheld block not empty.

### 5.5 The booster and U-13

A train in a stand is on A1 or A2 and hears every packet only through the booster. **Proven from the source:** in BOOST mode the RailSync input pin is routed in hardware to the driver pins (A 4): the booster decodes and re-times nothing, so a stop on CS-MAIN is on the straights bit for bit. The command station repeats a stored speed, so a stop is a standing state, not one packet. **Not proven:** the bit error rate of the RailSync path; whether a decoder crossing a district gap during the packet hears it; U-50. Revision 4 avoided this by cutting power on every stop. Here: bench test T5 (1000 e-stops to a loco in a stand, none missed past the second repeat); the escalation of 5.4, which needs no packet to reach a loco; and until T5 has passed, a train stop of a train with any part in a stand is sent together with a full stop (stage constant `train_stop_in_stand = false`).

---

## 6. Position, facing and identity per train

### 6.1 The records

`kitt-stage.toml` holds the roster. The broker holds the live state.

| Record | Fields |
|---|---|
| Unit | road number, own DCC address, tag UID, length, tag offset from each end, cap step, reverse approved (yes or no), first test recorded (yes or no), **facing on the track** (CW or CCW for a forward command on its own address; unknown until proven) |
| Train | ordered list of units from the front, each **forward or reversed in the train**; the train's address (the unit's own address for one unit, else the consist address 100 + train number); cars with their tags and which axles draw current; length over couplers; long for which stands; kind (beer or not); senses it may run |
| Live state | slot, the blocks it holds, zone (4.1), facing of the train, proof state (unproven, crawl-proven, tag-proven), hand or automatic, last event time, flags (parted, tag missing, stopped) |

Elephant style: units [forward, forward]. Back to back: [forward, reversed]. Nose to nose: [reversed, forward]. Any number of units is a longer list; nothing in the logic depends on two.

### 6.2 How one speed and direction reaches every unit

**Choice: the decoders' own consist address, CV19.** Each unit of a coupled train gets CV19 = the train's consist address, plus 128 if the unit is reversed in the train. The command station, EX-RAIL and the Pi then know one address for the train. Reasons: (1) it needs no command-station feature. A command-station consist (`<^ ...>`) is not in appendix A and the source was not read for it in this session, so nothing may rest on it (UNVERIFIED). (2) One command per cab from one sequence (`SETLOCO` a, `FWD`, `SETLOCO` b, `REV`) puts two slots in the speed table and one opcode per pass between the two commands, so every speed change and every stop reaches the units at different moments, and a task that ends e-stops only the loco it holds at that moment (A 19): that is the failure the requirement forbids. (3) With CV19 there is one slot, one reminder, one stop.

| Act | Effect on a coupled train |
|---|---|
| `FWD`, `REV`, `STOP`, `FWD(1)` from the driver; `<t addr ...>` | one packet to the consist address; every unit obeys it, each in its own sense |
| Stored speed table and reminders | one slot for the consist address. The units' own addresses have no slot, because nothing ever sends them a speed |
| Train stop | e-stop to the consist address: all units |
| `ESTOPALL` | broadcast e-stop and the one slot overwritten: all units |
| A driver task that ends | its loco is the consist address, or none after `SETLOCO(0)` |
| Command station restart | speed table empty; CV19 is kept in the decoders, so the train is still one address. The broker sends speed 0 to every train address after a restart (revision 4 rule 11) |
| A speed to a unit's own address while CV19 is set | ignored by the decoder (NMRA rule, UNVERIFIED per decoder, T7). The broker's allowlist has no own address of a coupled unit |

What CV19 cannot cover: **one unit deaf or dead** (dirty track, a failed decoder, one unit on a dead section). The other then drags it. No command can show this. It is found by speed: the train's time between two beams is longer than its speed allows (cause 8), by the timer (cause 3), or at the start by "departure not proven" (cause 4). Each ends in a stop of the whole train, since it has one address. A unit that will not stop while the other does is cause 13, a full stop.

Speed matching: both units are measured alone at the crawl, stand and leg steps and matched with their speed CVs to within 10 % (T7). Not matched: not coupled.

### 6.3 Proving the facing before a coupled train may run

A typed entry is never proof. The order is fixed and the broker keeps the state.

1. **Each unit alone.** The unit stands alone in a stand, CV19 = 0, under the exclusive crawl (7.4). One watched move at the crawl on its own address, forward: the beam it breaks gives its facing on the track. This is the locate move of 8.3 and it is also where its tag is checked at the next reader.
2. **The entry.** With everything at rest and unarmed, a person records "couple": the units in order and which end is the train's front. From the proven facings of step 1 the broker works out which units are reversed. The person does not type forward or reversed; if they type the arrangement ("back to back") and it differs from what step 1 proved, the entry is refused.
3. **CV19.** Written on the programming track (revision 4 M20) before the unit goes on the oval, or on the main (11.2, M20b) while unarmed with the unit at rest. A write on the main has no read-back, so:
4. **Each unit alone on the consist address.** Before the units touch, each is pulsed at the crawl on the consist address, forward, until one beam event. It must move in the train's forward sense. A unit that moves the other way, or not at all, fails: the couple is refused and the unit is named. So a wrong CV19 is found with the units apart and nothing fights.
5. **Coupling move.** Under the exclusive crawl a person drives one unit up to the other. This is the only move into an occupied block that exists, and it exists only in that mode: one address, crawl, a person at the stop.
6. **First coupled move.** Crawl only (proof state "crawl-proven") until both tags have been read at one reader in the recorded order, with the time between them matching the tag spacing at the crawl within 30 %. Then "tag-proven", and the train may be registered and run at its steps. Wrong order, one tag missing, or the wrong spacing: stop, alarm naming the unit.

If the units do fight in step 6 (a decoder changed between steps), the train does not reach its departure beam: "departure not proven" stops it within 6 s at the crawl. That is the stated time for requirement R-86. Whether a coupler parts in 6 s at the crawl is bench test T7.

Uncoupling is the same act backwards: a recorded entry with the train at rest in a stand and the system unarmed; CV19 set to 0 for each unit; each part is then a train with its own address, place (the same stand) and facing. Two trains in one stand cannot be registered, so automation is refused ("over capacity" or "two trains in B3") until one is crawled or lifted away. A couple or uncouple entry while the train has a route is refused.

After every later read at any reader, the order of the unit tags says which end leads: that is checked against the train's facing and the leg's sense on every leg (cause 5 if it disagrees).

### 6.4 The limits in force, and which test comes first

3176, 688 and 645 are forward only at step 24 or below until each has passed a recorded first test (D-297, D-301); reverse is not approved for 6313 (M-01). The order that follows:

1. Each loco's own first test, alone, forward, as D-301 requires. Nothing below can start for a loco before this.
2. For a unit that will be reversed in a train: a recorded reverse test alone, at the crawl and at the train's steps. Until the owner amends D-301 for it (D4), **the pair may only be elephant style, facing its running sense.**
3. Speed matching of the units (T7).
4. Steps 1 to 6 of 6.3.
5. The pair alone on the oval for one lap in each permitted sense, then with other trains.

A train runs only in senses in which every unit is approved for the direction it then turns. The driver sequences are per leg, not per train, so EX-RAIL cannot refuse a reverse start for one train: this limit is enforced by the Pi alone (section 12, L1).

### 6.5 Two trains close together, a missed tag, a car with no current draw

**Two trains arriving close together.** Every sensor belongs to one block, and every block to one holder, so each event has one owner: the train whose route holds that block. Two trains arriving in B3 and B4 at the same second come over different curves, break beams of different turnouts and pass different readers. A tag read at the reader of the neighbouring track (the 150 mm spacing failing) is "its own tag in a block another train holds": cause 5, and both are stopped. It is not a full stop because both blocks are still held and explained.

**A missed tag.** Tags are a cross-check. Position comes from reservations, detectors and beams, so one missed read stops nothing. The read is "missing" when the train's next beam event after that reader has come. First miss: logged, shown. A miss of the **last vehicle's** tag: the blocks behind are not reported empty at the next release until that tag is read at a later reader ("tag missing at the rear"): they stay held one leg longer. Three misses in a row for one unit: the train finishes its leg and gets no new one until a person has looked. This is "lost train" in the sense of R-65: its blocks stay held, so the others are kept out.

**Length check.** At each beam the Pi times how long the beam is blocked and multiplies by the train's speed for its step. Less than 0.75 of the recorded length, or more than 1.25: "train parted" or "wrong record": train stop, and its blocks are not reported empty until a person confirms. This is the Pi alone and depends on speed matching (E for the limits).

**A vehicle with no current draw.** Rule: the first and the last axle of every train draw current, and the last vehicle has a tag. A loco does both by itself; the pair does at both ends; a can car needs a resistor wheelset and a tag (section 15). A non-drawing vehicle left in a block is seen only while it stands in a beam. Between beams it is seen by nothing; the length check and the rear tag find that it is missing from its train, and its blocks then stay held.

---

## 7. Hand driving under the same supervisor

### 7.1 A hand movement

The person picks a train and a destination stand at the Throttle. The broker starts the same route task as the dispatcher would. When it is ready the broker sets HAND_c and starts the same driver sequence. The Throttle's slider is mapped down to four requests, sent as latches RQ1_c (crawl), RQ2_c (stand speed), RQ3_c (leg speed); none set is stop. The driver sends the lower of request and limit each round, so the train slows and stops at the end of its authority whether or not the person does, by the same latches as an automatic train. The Throttle shows the limit and the head that sets it.

The Throttle's heartbeat becomes HALIVE_c, set by the broker each pass while the heartbeat is younger than 250 ms; the guard loop tests and clears it each 500 ms and sets HALT_c if it is missing while HAND_c and DRVON_c are set: a train stop for that train only (TD's 2 s is met with margin). Automatic trains on the other curve are not touched: they share no latch with it.

Direction: a leg has a sense. To go the other way the person asks for a leg the other way from a stand, if the train's reverse is approved. Take-over of an automatic train (semi-auto) is allowed at rest in a stand: the next leg is started with HAND_c. Hand-back the same way. A take-over in mid-leg is setting HAND_c with the request at leg speed, then lowering it: allowed, since the request can only lower the speed.

No `<t>` speed above 0 is sent by the broker in this mode. Every head must be at proceed, as for an automatic train (D-626). Two hand movements at once are possible (one per curve) if two Throttle windows exist.

### 7.2 What the hand driver cannot do

Pass a head at Stop; enter a block that is occupied or unknown; throw a turnout except by asking for a route or, with no leg over that curve, by the turnout request; run above the lower cap of the train's units; drive a unit of a coupled train by itself.

### 7.3 The recovery crawl inside a held leg

After a train stop with the train where no head can clear again (O7), or to set back a train that overran its berth: the person asks for the recovery crawl for that train. Sequence 620+L (forward) or 640+L (reverse): needs HALT_c set, DRV_c free, HAND_c and the heartbeat, the leg's turnouts lined as they lie, crawl step only, on RQ1_c. Heads are **not** required: this is revision 4's Q14 exception, now inside one leg and beside running trains. The Pi clears V1_c when the train's head or rear reaches the last beam inside the blocks its route still holds. If it leaves them, the block guard gives the full stop. A reverse crawl needs the train's reverse approved.

### 7.4 The commissioning crawl (exclusive)

Sequence 930 as revision 4 7.3 (j) and 7.6 rule 13, with these changes: it runs only **unarmed** (206 clear); it takes reservation 7; any roster address may be named, one at a time, including a unit's own address when the unit is not coupled; it is the only mode in which the broker sends `<t addr s dir>` with s above 0, and only at or below the crawl step. It is used for commissioning, the locate move (8.3), bringing a train into a stand after a full stop, and the coupling move. Nothing else moves while it is live, because nothing is armed.

---

## 8. Session start and recovery, with several trains standing on the track

### 8.1 Roster conditions (checked by the broker before it will arm)

Trains <= stands - 1 and the reachability check (2.4); at most one long train; every unit: first test recorded, cap step, CV3 = CV4 = 0, CV29 analog off, speed matched; every train: length, tags, drawing axles recorded, proof state tag-proven; legs in a sense that needs reverse only for trains with reverse approved.

### 8.2 Registration and arming

- **Register** (sequences 943 to 946 for B3 to B6): unarmed only. Takes reservation b and sets HELD_b for a stand in which the broker has a proven train wholly inside (D-b occupied, both end beams clear).
- **Arm** (940): needs 201 set, 202 and 219 clear, reservation 7 free, and for every block of the stage: EMPTY_b set or HELD_b set. Then ARMED (206). From then the block guard watches, and route tasks are accepted.
- Every full stop clears ARMED.

### 8.3 Session start, and after any command station restart (stop pressed, Pi restart, broker restart)

Flags are zero. Nobody knows where anything is. No train is lifted.

1. Clear stop, power on (revision 4 8.1). Detectors and beams give the picture: which blocks are occupied, which beams blocked.
2. The broker shows its journal's last places as a hint.
3. For each train in turn, a person starts the **locate move**: the exclusive crawl, that train's address, forward, until one beam, detector or reader event, then stop. The block where the event happened holds that train; the event's side gives its facing; the next tag read confirms the address. A train whose first event is the far beam of its stand is set back until that beam is clear.
4. A train in a curve, or across a gap, is driven at the crawl by the person into a stand through the points as they lie. If the stand ahead is occupied it goes the other way (reverse approved) or the other train is moved first. Points that are not lined are lined by a person's turnout request once the curve is empty, or by hand with the stop pressed.
5. Every train is wholly in a stand: register each, arm.
6. Trains start only on new commands.

Risk in step 3: a crawl by an unlocated train toward another vehicle in the same block. It is the same risk as revision 4's crawl: 51 mm/s, one address, a person within reach of the stop.

### 8.4 After a full stop with no restart of the command station

Reservations and route tasks are still there; route tasks are in A', B', C'.

1. The person removes the cause, clears the stop, powers on.
2. **Picture check** (Pi): for every train, the occupied blocks and blocked beams are inside the blocks its route or registration holds, and no unheld block is not empty. Each train's facing and identity are kept, because nobody may touch the track without the stop pressed, and that restarts the command station (8.3).
3. Pass: arm. For each stopped train the person gives retry and resume, one train at a time. Fail: the person uses the commissioning crawl to bring the odd train into its held blocks or a stand; if that cannot be done, press the stop and start at 8.3.

### 8.5 After a train stop

5.3 step 4. The other trains never stopped.

---

## 9. Dispatcher

### 9.1 Requests

The dispatcher is part of the broker process (one port owner). It sends only: start route L; cancel (CANCEL_c); start driver for address a on leg L (after event 31); THRU_L; retry; resume; stop train. Any of these in any order is safe or refused in EX-RAIL: a route start needs the blocks free; a driver start needs READY, the token, DRV, TMR and CLAIM; THRU needs READY and CLAIM. The one thing EX-RAIL cannot check is that the address named is the train standing in s1 (section 12, L1).

### 9.2 One active leg per train

The rule on main of one active dispatch (DD T4) becomes one active leg per train, plus one prepared onward leg for run-through. Conflicts are decided by the reservations.

### 9.3 Fairness and deadlock rule

1. Wants (a train and a goal stand) are queued by priority (beer on an open order, then freight, then passenger; beer off an order ranks as freight), then by age.
2. For the first want the dispatcher searches the rest-state graph (at most 24 states with three trains) for the shortest list of legs that brings that train to its goal, moving other trains out of the way if needed. A goal the graph cannot reach is refused at once with the reason.
3. It starts the first leg of that plan. A lower want is served in the same moment only if its leg uses no block of the first want's remaining plan.
4. The plan is kept until its next leg starts; a priority change does not alter a leg in flight or re-throw a turnout (R-7).
5. No stuck state exists (2.4) and the first want's plan is finite, so the first want is always served; then the next. A stopped train is an obstacle: its blocks are held, plans go round it or wait, and an alarm stands (R-9).
6. A want that waits more than its age limit rises one priority class, so a stream of beer orders cannot starve the pair for ever.

### 9.4 Runs

- **Scheduled:** a slot in UTC makes wants for each train; at the end time each train gets a want for a stand to rest in. A slot late past its grace time is skipped (LS rules unchanged).
- **On demand (a beer order):** a chain of wants for a beer train: to B4, hold; then onward. Each leg is a new request after the step before is confirmed. Between legs the train is at rest, so the elevator and unloader handshakes (BDR) are conditions on starting the next want, in the dispatcher. The train is never released by time.
- **Station stop:** a want with a dwell time; the next want is made when it ends. Others pass by plans that do not use that stand.
- **Meet:** the lower-ranked train's want is replaced by a want for the free passing stand (B6, or B3 or B5 if free); equal rank: the one closer.

### 9.5 Refusal

A refused route (event 30 or 32) costs nothing: no block is held. The dispatcher asks again after 1 s, and after three refusals for the same reason shows it. A refused driver start (event 40) leaves the route ready for its 10 s; a second try is allowed once, then the route cancels itself. A start whose result is unknown (no event in 2 s) is never sent again: the dispatcher reads `</>`, and if it cannot tell, it stops making requests and alarms (R-35).

---

## 10. EX-RAIL text

### 10.1 Facts used. Rows of appendix A, and what is UNVERIFIED

From appendix A: 14 to 20, 23 to 39. Traps and how each is met:

| Trap | Met by |
|---|---|
| `</ START cab n>` checks nothing (A 20) | token 210; READY_L; `IFRESERVE` of DRV, TMR and CLAIM inside the sequence |
| An ending task e-stops its loco (A 19) | every driver exit, refusals included, runs `SETLOCO(0)` before `DONE`; a refusal sends no speed opcode at all |
| A task started with a cab must not harm that cab's running task | a second start fails at DRV_c or CLAIM_L before any speed opcode and drops its loco |
| `FWD(n)` is one off from `<t>` (A 17) | scripts write `FWD(s + 1)`; e-stop is written `FWD(1)` on purpose |
| One opcode per loop pass (A 23) | 10.7 |
| A live handler drops the next event (A 24) | no new handler. PR #280's `ONACTIVATE` handlers are not used (14.2) |
| Latches and reservations share 256 flags (A 26) | 10.2; a latch and a reservation of the same number are different bits |
| An unset latch reads as a pin (A 28) | latch ids only in 60 to 95, 132 to 159 and 200 to 255, which [280] reports free of devices on this board. UNVERIFIED (U-15, T1) |

UNVERIFIED and not in appendix A (bench test T1 for each): (1) a false `IF` skips to its `ELSE` or `ENDIF` inside the same pass; (2) a task waiting in `DELAY` still uses its turn; (3) `FOLLOW` out of an `IF` block is legal (no block stack); (4) the `</>` listing lets the Pi tell which sequence a task is in; (5) `IFRESERVE` may be nested and followed by `ELSE`; (6) sending the same `FWD` every round does no harm to the packet queue.

The text is made by a generator from the leg table of 2.3; nobody types 16 legs by hand. Below, `c`, `o`, `s1`, `s2` are reservation numbers 1 to 6; names in capitals are latch ids from 10.2 for this leg.

### 10.2 Flags

| Id | Name | Meaning | Set by | Cleared by |
|---|---|---|---|---|
| 200 to 205, 208, 209 | as revision 4 | | | |
| 206 | ARMED | every block empty or held; legs may run | 940 | every stop (960) |
| 210 | start token | the broker made its checks for the start it is sending | Pi | the started driver; the Pi next pass; guard |
| 211 to 214, 221 to 224 | lined closed, lined thrown, T1 to T4 | contacts prove, fresh. Refreshed as a whole state every 300 ms (PR #280 4.4) | Pi | Pi; a route task in R1 (once, to force a new proof); guard |
| 215 to 218 | throw allowed | revision 4 rule 6a | Pi | Pi; guard |
| 219, 220, 229 | exclusive hold active; hand alive for it; release | revision 4 | | |
| 225, 226 | HALT_1, HALT_2 | the movement on this curve must e-stop and stay | route task, driver, guard, Pi | route task only: at ready, at retry, at release |
| 227, 228 | LINK_1, LINK_2 | the driver on this curve also depends on the other curve | driver at through entry | the other curve's route task at release |
| 231 to 236 | EMPTY_B1 to B6 | detector clear and proven, all beams of the block clear, 0.3 s, fresh, no parted or rear-tag flag | Pi | Pi (fast path); guard |
| 237, 238 | CANCEL_1, 2 | drop the ready route on this curve | Pi | Pi next pass; guard |
| 239, 240 | RETRY_1, 2 | prove the stopped route again | Pi | the route task |
| 241 to 243 | districts live | revision 4 | | |
| 244 to 255 | head shows proceed | revision 4 | | |
| 132 to 137 | HELD_B1 to B6 | mirror of reservations 1 to 6 | the taker | the taker |
| 138, 139 | DRVON_1, 2 | a driver has taken a leg on this curve | driver | route task at release |
| 140 to 145 | V1_1, V2_1, V3_1, V1_2, V2_2, V3_2 | limit: crawl, stand speed, leg speed allowed | Pi (pass) | Pi (fast path); guard |
| 146, 147 | HAND_1, 2 | the movement is hand driven | Pi | Pi; guard |
| 148 to 153 | RQ1_1 to RQ3_2 | hand request | Pi | Pi; guard |
| 154, 155 | HALIVE_1, 2 | Throttle heartbeat for this movement | Pi | guard, every 500 ms |
| 156 to 159 | SLOW_1, SLOW_2, END_1, END_2 | EX-RAIL's clock | timer | route task at ready |
| 60 to 75 | READY_L01 to L16 | route set, locked, heads at proceed | route task | route task |
| 80 to 95 | THRU_L01 to L16 | run through onto this leg | Pi | Pi; guard |

Reservations: 1 to 6 blocks; 7 exclusive lock; 8, 9 DRV; 11 to 26 CLAIM; 27, 28 TMR. On Pi-alive expiry the guard clears every Pi-set id above. Of 256 flags 108 latch ids and 31 reservation ids are used.

Sequences: 900 guard loop; 901 block guard; 911 to 924 turnout requests; 930 exclusive crawl; 940 arm; 943 to 946 register; 950 power on; 960 to 968 stops and clear stop (revision 4); 969 unexplained occupancy; 701, 702 timers. Per leg L (1 to 16): 300+L route R0 to R2; 320+L R3; 340+L A; 360+L B; 380+L C; 1300+L, 1320+L, 1340+L the stopped states; 1360+L cancel. 400+L driver start forward, 420+L reverse; 440+L body forward, 460+L body reverse; 480+L hand body forward, 500+L reverse; 520+L resume forward, 540+L reverse; 560+L halt; 580+L arrive; 620+L, 640+L recovery crawl.

Events (`PRINT("KITT EVT code arg")`): as revision 4, and 19 unexplained occupancy (arg block), 30 route refused, 31 ready, 32 cancelled, 33 origin freed, 34 curve freed, 35 route stopped, 40 driver refused, 41 driver moving, 42 through onto leg, 43 arrived, 44 halted, 46 clock ran out, 47 registered (arg block), 48 armed, 49 arm refused (arg block). Arg is the leg unless said.

### 10.3 Standing parts that change

**Guard loop 900.** As revision 4 7.3 (c), with: the Pi-alive unlatch list of 10.2; and after the hand-alive test of the exclusive hold, for c = 1, 2: `IF(HALIVE_c) UNLATCH(HALIVE_c) ELSE IF(HAND_c) IF(DRVON_c) LATCH(HALT_c) ENDIF ENDIF ENDIF`.

**Block guard 901** (`AUTOSTART`), one task, for the blocks b of the stage:

```
SEQUENCE(901)
  DELAY(100)
  IF(206)                                  // armed
    IFNOT(EMPTY_1) IFNOT(HELD_1) CALL(902) ENDIF ENDIF
    ... the same for each block of the stage, with 903 to 907
  ENDIF
  FOLLOW(901)
SEQUENCE(902)                              // confirm B1: three more looks, 100 ms apart
  DELAY(100) IF(EMPTY_1) RETURN ENDIF  IF(HELD_1) RETURN ENDIF
  DELAY(100) IF(EMPTY_1) RETURN ENDIF  IF(HELD_1) RETURN ENDIF
  DELAY(100) IF(EMPTY_1) RETURN ENDIF  IF(HELD_1) RETURN ENDIF
  IFNOT(202) PRINT("KITT EVT 19 1") START(969) ENDIF
  RETURN
SEQUENCE(969)  CALL(960) DONE              // full stop; 960 also does UNLATCH(206)
```

The three looks cover the pass between `IFRESERVE` and `LATCH(HELD)`, and one stale report.

**Stop text 960:** revision 4's, with `UNLATCH(206)` after `UNLATCH(201)`.

**Turnout request 911 to 924:** revision 4 (g), and after taking reservation 7: `IFRESERVE(c)` for the turnout's curve (else refuse), `LATCH(HELD_c)`; at the end `UNLATCH(HELD_c)`, `FREE(c)`, `FREE(7)`. So no throw by a person is possible over a curve a route holds.

**Arm 940, register 943 to 946:** as 8.2; each takes reservation 7 for its length.

### 10.4 Route task, written for L01 (B3, B2, B5: c = 2, s1 = 3, s2 = 5, To = T2 closed, Td = T3 closed, Ho = 22, Hf = 31, head latches 248 and 250, onward L05, L06)

```
SEQUENCE(301)                                   // R0
  IF(202) PRINT("KITT EVT 30 1") DONE ENDIF
  IFNOT(201) PRINT("KITT EVT 30 1") DONE ENDIF
  IFNOT(206) PRINT("KITT EVT 30 1") DONE ENDIF
  IF(219) PRINT("KITT EVT 30 1") DONE ENDIF
  IFNOT(HELD_3) PRINT("KITT EVT 30 1") DONE ENDIF
  IFRESERVE(2)
    IFRESERVE(5)
      LATCH(HELD_2) LATCH(HELD_5)
      FOLLOW(1301_gate)                         // written here as the lines below
    ENDIF
    FREE(2)
  ENDIF
  PRINT("KITT EVT 30 1") DONE
// R1, gate (same task)
  IFNOT(EMPTY_2) FOLLOW(1361) ENDIF   IFNOT(EMPTY_5) FOLLOW(1361) ENDIF
  IFNOT(212)                                    // T2 not lined closed
    IFNOT(216) FOLLOW(1361) ENDIF               // throw allowed T2
    CLOSE(102)
    ATTIMEOUT(212, 5000) IFTIMEOUT PRINT("KITT EVT 20 2") FOLLOW(1361) ENDIF
  ENDIF
  IFNOT(213)  ... the same for T3 with 217, CLOSE(103), event 20 3
  IF(202) FOLLOW(1361) ENDIF
  UNLATCH(212) ATTIMEOUT(212, 1000) IFTIMEOUT FOLLOW(1361) ENDIF
  UNLATCH(213) ATTIMEOUT(213, 1000) IFTIMEOUT FOLLOW(1361) ENDIF
  IF(222) FOLLOW(1361) ENDIF   IF(223) FOLLOW(1361) ENDIF     // other position set: contradiction
  IFNOT(EMPTY_2) FOLLOW(1361) ENDIF   IFNOT(EMPTY_5) FOLLOW(1361) ENDIF
// R2, heads: this round written 8 times
  ASPECT(22, a_o) ASPECT(31, a_stop) DELAY(250)
  IF(248) IF(250) FOLLOW(321) ENDIF ENDIF
  ... after the eighth: FOLLOW(1361)

SEQUENCE(321)                                   // R3 ready
  UNLATCH(HALT_2) UNLATCH(SLOW_2) UNLATCH(END_2)
  LATCH(READY_1) PRINT("KITT EVT 31 1")
  // this round written 20 times
  ASPECT(22, a_o) ASPECT(31, a_stop)
  IF(202) FOLLOW(1361) ENDIF      IF(CANCEL_2) FOLLOW(1361) ENDIF
  IFNOT(212) FOLLOW(1361) ENDIF   IFNOT(213) FOLLOW(1361) ENDIF
  IFNOT(248) FOLLOW(1361) ENDIF   IFNOT(250) FOLLOW(1361) ENDIF
  IF(DRVON_2) FOLLOW(341) ENDIF
  DELAY(400)
  ... after the twentieth: FOLLOW(1361)

SEQUENCE(1361)                                  // cancel
  IFRESERVE(CLAIM_1)
    UNLATCH(READY_1) ASPECT(22, 0) ASPECT(31, 0)
    UNLATCH(HELD_2) UNLATCH(HELD_5) FREE(2) FREE(5) FREE(CLAIM_1)
    PRINT("KITT EVT 32 1") DONE
  ENDIF
  FOLLOW(341)                                   // a driver took it first

SEQUENCE(341)                                   // A: this round written 5 times, then the aspect lines, then FOLLOW(341)
  IF(202) FOLLOW(1301) ENDIF      IF(HALT_2) FOLLOW(1301) ENDIF
  IFNOT(212) FOLLOW(1301) ENDIF   IFNOT(213) FOLLOW(1301) ENDIF
  IFNOT(248) FOLLOW(1301) ENDIF   IFNOT(250) FOLLOW(1301) ENDIF
  IF(EMPTY_3) IFNOT(EMPTY_2)
    UNLATCH(HELD_3) FREE(3) ASPECT(22, 0) PRINT("KITT EVT 33 1") FOLLOW(361)
  ENDIF ENDIF
  DELAY(50)
  // after 5 rounds:
  ASPECT(22, a_o)
  IF(READY_5) ASPECT(31, a_thru) ELSE IF(READY_6) ASPECT(31, a_thru) ELSE ASPECT(31, a_stop) ENDIF ENDIF
  FOLLOW(341)

SEQUENCE(361)                                   // B: the same shape; watches 212, 213, 250, HALT_2, 202; re-sends 31
  IFNOT(EMPTY_5) ASPECT(31, 0) FOLLOW(381) ENDIF
  ... FOLLOW(361)

SEQUENCE(381)                                   // C
  IF(HALT_2) FOLLOW(1341) ENDIF   IFNOT(213) FOLLOW(1341) ENDIF
  IF(EMPTY_2)
    UNLATCH(HALT_2) UNLATCH(LINK_1) UNLATCH(DRVON_2) UNLATCH(READY_1)
    UNLATCH(HELD_2) FREE(2) FREE(CLAIM_1)
    PRINT("KITT EVT 34 1") DONE
  ENDIF
  DELAY(50) FOLLOW(381)

SEQUENCE(1301)                                  // A' stopped (1321 = B', 1341 = C' alike, each with its own release test)
  LATCH(HALT_2) UNLATCH(READY_1) ASPECT(22, 0) ASPECT(31, 0) PRINT("KITT EVT 35 1")
SEQUENCE(1302)                                  // its loop (numbered 1400+L in the build)
  IF(EMPTY_3) IFNOT(EMPTY_2)
    UNLATCH(HELD_3) FREE(3) FOLLOW(1321_loop)
  ENDIF ENDIF
  IF(RETRY_2)
    UNLATCH(RETRY_2)
    IFNOT(202) IF(212) IF(213)
      ... the eight head rounds of R2; on success:
      UNLATCH(HALT_2) LATCH(READY_1) PRINT("KITT EVT 31 1") FOLLOW(341)
    ENDIF ENDIF ENDIF
  ENDIF
  DELAY(100) FOLLOW(1302)
```

The aspect codes a_o, a_stop, a_thru for each leg come from the table of PR #263 3.3: Hf shows 411 or 435 ("to Stop") when the train will stop in the stand and 405, 409, 431 or 434 when an onward route is ready; Ho is chosen from Hf's stop code, so it never shows better than is true.

In C' the retry needs only lined Td: the train is past both heads.

### 10.5 Driver, written for L01 forward (start 401, body 441). v1, v2, v3 are the crawl, stand and leg steps

```
SEQUENCE(401)
  IFNOT(210) PRINT("KITT EVT 40 1") SETLOCO(0) DONE ENDIF
  UNLATCH(210)
  IF(202) PRINT("KITT EVT 40 1") SETLOCO(0) DONE ENDIF
  IFNOT(206) PRINT("KITT EVT 40 1") SETLOCO(0) DONE ENDIF
  IFNOT(READY_1) PRINT("KITT EVT 40 1") SETLOCO(0) DONE ENDIF
  IFRESERVE(DRV_2)
    IFRESERVE(TMR_2)
      IFRESERVE(CLAIM_1)
        LATCH(DRVON_2) START(702) PRINT("KITT EVT 41 1")
        FOLLOW(441)
      ENDIF
      FREE(TMR_2)
    ENDIF
    FREE(DRV_2)
  ENDIF
  PRINT("KITT EVT 40 1") SETLOCO(0) DONE

SEQUENCE(441)                                   // one round
  IF(HALT_2) FOLLOW(561) ENDIF
  IF(LINK_2) IF(HALT_1) FOLLOW(561) ENDIF ENDIF
  IF(202) FOLLOW(561) ENDIF
  IF(END_2) PRINT("KITT EVT 46 1") FOLLOW(561) ENDIF
  IFNOT(V1_2) FOLLOW(581) ENDIF
  IF(HAND_2) FOLLOW(481) ENDIF
  IF(THRU_5) IF(READY_5) IFRESERVE(DRV_1) IFRESERVE(TMR_1) IFRESERVE(CLAIM_5)
      LATCH(LINK_1) LATCH(DRVON_1) START(701) FREE(DRV_2) PRINT("KITT EVT 42 5") FOLLOW(445)
    ENDIF FREE(TMR_1) ENDIF FREE(DRV_1) ENDIF ENDIF ENDIF
  ... the same for THRU_6 to 446
  IF(V3_2)
    IF(SLOW_2) FWD(v2 + 1) ELSE FWD(v3 + 1) ENDIF
  ELSE
    IF(V2_2) FWD(v2 + 1) ELSE FWD(v1 + 1) ENDIF
  ENDIF
  FOLLOW(441)

SEQUENCE(561)                                   // halt: the train stop
  FWD(1)                                        // raw code 1 = e-stop (A 17)
  LATCH(HALT_2) PRINT("KITT EVT 44 1")
  DELAY(3000) FREE(DRV_2) SETLOCO(0) DONE

SEQUENCE(581)                                   // limit 0: arrival, or a hold by the Pi
  STOP PRINT("KITT EVT 43 1")
  DELAY(3000) FREE(DRV_2) SETLOCO(0) DONE
```

The through branch as written leaves `FREE(TMR_1)` and `FREE(DRV_1)` to run only when the inner test failed, because success leaves by `FOLLOW`. If nesting `IFRESERVE` this way is not legal (UNVERIFIED 5), the generator writes it as three small sequences.

The hand body 481 is 441 with the speed lines replaced by:

```
  IF(V3_2) IF(RQ3_2) IFNOT(SLOW_2) FWD(v3 + 1) FOLLOW(481) ENDIF ENDIF ENDIF
  IF(V2_2) IF(RQ2_2) FWD(v2 + 1) FOLLOW(481) ENDIF ENDIF
  IF(RQ1_2) FWD(v1 + 1) FOLLOW(481) ENDIF
  STOP FOLLOW(481)
```

and without the END test. The broker sets RQ2 whenever it sets RQ3, and RQ1 whenever RQ2.

**Timer 702** (curve 2):

```
SEQUENCE(702)
  // 12 rounds of: DELAY(500) IFNOT(DRVON_2) FOLLOW(712) ENDIF          (6 s)
  IFNOT(HAND_2) IFNOT(V2_2) LATCH(END_2) ENDIF ENDIF
  // rounds to T_slow, same shape
  LATCH(SLOW_2)
  // rounds to T_end, same shape
  IFNOT(HAND_2) LATCH(END_2) ENDIF
SEQUENCE(712)
  FREE(TMR_2) DONE
```

The timer falls into 712 at its end. A new driver on the curve cannot start until the old timer has freed TMR, at most 0.5 s after the curve was freed.

### 10.6 Resume and recovery crawl

**Resume 521** (L01 forward): token and the tests of 401; `IF(HALT_2)` refuse (the route has not been proven again); then `IFRESERVE(CLAIM_1)`: if it **succeeds** nobody had the leg, which is wrong for a resume: `FREE(CLAIM_1)`, refuse. Then `IFRESERVE(DRV_2)`, `IFRESERVE(TMR_2)`, `START(702)`, event 41, `FOLLOW(441)`. A second resume while a driver lives fails at DRV_2 and sends nothing.

**Recovery crawl 621** (forward; 641 reverse): token; 202 clear; `IFNOT(HALT_2)` refuse; `IFNOT(HAND_2)` refuse; `IFRESERVE(DRV_2)`; lined latches of the leg set; then the round: `IF(202)` end; `IFNOT(V1_2)` end; `IF(RQ1_2) FWD(v1 + 1) ELSE STOP ENDIF`. The guard cannot signal a lost heartbeat through HALT_2 here, because HALT_2 is already set. So the broker clears RQ1_2 and V1_2 when the heartbeat is older than 250 ms, and the guard clears both on Pi-alive expiry: a lost Throttle with the Pi alive is stopped by the Pi alone in this mode. Ends with `STOP`, 3 s, `FREE(DRV_2)`, `SETLOCO(0)`, `DONE`. HALT_2 stays set throughout, so no ordinary driver can run beside it.

### 10.7 How many tasks, and the effect on latency

| Situation | Tasks alive |
|---|---|
| At rest, armed | 2 (guard, block guard) |
| One train on a leg | + route, driver, timer = 5 |
| Two trains on legs | 8 |
| One through train, onward route ready, other train's route in R1 | 2 + (2 routes, driver, 2 timers for a moment) + 1 = 8 |
| Worst: two trains moving, a third route in its gate, a turnout request refused, power sequences idle | 10 to 12 |

EX-RAIL gives one opcode to one task per pass (A 23). A driver round is about 10 opcodes on its longest path, so with K tasks a round takes 10 x K passes: 120 passes at K = 12. At a pass of 0.5 ms (E; U-47) that is 60 ms; at 0.8 ms it is the 100 ms assumed in section 4; at the pass mark of revision 4's step 20 (10 ms) it would be 1.2 s and this design could not run above the crawl. So the pass time with 12 tasks alive is the first thing to measure (T3). The route task's watch round is about 12 opcodes and a 50 ms delay: the same order. The guard's Pi-alive test is one tick of 100 ms plus its place in the round. The overload handlers still run in the pass that raised them (A 12): a new task goes next.

---

## 11. Pi rules and messages that change

### 11.1 Broker rules (revision 4 7.6)

| Rule | Change |
|---|---|
| Loop | A fast path beside the 100 ms pass: on a CAN frame with a change of a beam, detector or head that a limit, EMPTY, lined or head latch depends on, the `UNLATCH` is written at once. Setting stays in the pass. Lined latches are sent as a whole state every 300 ms |
| 5 | The `</>` check also compares every RESERVED flag and every route task with the train records (leak check), each second |
| 10 allowlist | Speeds: `<t a 0 d>` and the e-stop form for any roster train address at any time; `<t a s d>` with s above 0 only under the exclusive crawl. Latches: the Pi-set ids of 10.2 and HALT_1, HALT_2 (set only, never cleared). Starts: 300 to 316, 911 to 924, 940, 943 to 946, 950, 966 to 968 without a cab; 930 and the driver, resume and recovery sequences with a roster train address. Never: `FREE`, `RESERVE`, `KILL`, `PAUSE`, `<1>`, `<T>`, `<a>`, `<A>`, own addresses of coupled units, any consist command |
| 12 | A roster of trains (6.1, 8.1) in place of one session cab |
| 13 | Speeds above 0 from the Pi only in the exclusive crawl, which runs only unarmed |
| 14 | Driver start: fresh `</>` within 300 ms showing 201, 206, not 202, READY_L, DRV_c free, no task with that address; the train's record says it stands in s1, tag-proven, facing fits the entry (forward or reverse) and reverse is approved if needed; then token 210 and the start. **The match of address to stand is the Pi alone** |
| 16 | One proof per train (6.1 to 6.3, 8.3), gained by the locate move, kept by the picture rules of 8.4, lost on any command station restart |
| 17 | Per train: causes 5 to 8, 11, 13, 14 of 5.2. Train stop = `</ LATCH HALT_c>` and the e-stop for the address. Full stop = `</ START 967>` |
| 18 lamp | Unchanged |
| new 19 | Limit latches from the zone (4.2). The same value on both curve keys while one train holds both |
| new 20 | Dispatcher (section 9) and hand requests (7.1) are clients inside the broker; they have no port |
| new 21 | Journal: each train's blocks, zone and facing written at every change. Read at start as a hint only |

### 11.2 Message rows that change (revision 4 7.7)

| # | Message | From, to | Form | Rate | Timeout | Status |
|---|---|---|---|---|---|---|
| M1 | Train speed | EX-RAIL driver to rails; Pi only in the exclusive crawl | `FWD`, `REV`, `STOP` on the train's address; `<t a s d>` in the crawl; `<t a>` read-back | each driver round | 0.3 s read-back after a train stop | TO WRITE |
| M1b | Train e-stop from the Pi | Pi to command station | the e-stop form of `<t>` for one address. The form (speed -1, UNVERIFIED) is recorded at step 19; if there is none, only HALT_c is used | on cause | 5.4 | TO WRITE |
| M7 | Latches | Pi to EX-RAIL | ids of 10.2; lined as whole state | change, fast path for clears, 300 ms lined, 1 s all | guard | TO WRITE |
| M9 | Node state | node to Pi | unchanged layout; **a beam change is sent within 20 ms** (three samples), not at the next 100 ms frame | 100 ms and on change | 250 ms | TO WRITE |
| M10 | RFID read | node to Pi | unchanged; two reads close together (a coupled pair) must both be sent | on read | | TO WRITE |
| M16a | Route request | Pi to EX-RAIL | `</ START 300+L>` | on a want | event 31 within 13 s, or 30 or 32 | TO WRITE |
| M16b | Driver start, resume, recovery crawl | Pi to EX-RAIL | `</ LATCH 210>`, `</ START addr n>`, `</ UNLATCH 210>` next pass | after event 31 | event 41 in 1 s, or 40 | TO WRITE |
| M16c | Through, cancel, retry | Pi to EX-RAIL | latches THRU_L, CANCEL_c, RETRY_c | on a want | event 42, 32, 31 | TO WRITE |
| M17c | Train stop | Pi to EX-RAIL | `</ LATCH HALT_c>` with M1b | on cause | event 44, 35; 5.4 | TO WRITE |
| M18 | Events | EX-RAIL to Pi | codes of 10.2 added | | | TO WRITE |
| M20b | CV19 on the main | Pi to command station | the write-on-main command for CV19 only, a roster unit, unarmed, at rest. Its form was not read (UNVERIFIED); else CV19 is written on the programming track only | on a couple or uncouple entry | none: proven by 6.3 step 4 | TO WRITE |
| M22 | Hand alive | Throttle to broker to EX-RAIL | HALIVE_c per hand movement; 220 for the exclusive crawl | 100 ms | guard 500 ms | TO WRITE |
| M23 | Hand request | Throttle to broker to EX-RAIL | RQ1_c to RQ3_c | on change, re-asserted 1 s | cleared with the heartbeat | TO WRITE |
| M24 | Register, arm | Pi to EX-RAIL | `</ START 943..946>`, `</ START 940>` | a person's command | events 47, 48, 49 | TO WRITE |

Serial load (E): Pi alive 150 characters/s; lined whole state 8 x 16 / 0.3 = 430; 1 s re-assert of about 80 Pi-set ids = 1300; fast-path clears small; `</>` reply about 90 lines x 22 = 2000. About 3900 of 11520 characters per second, 34 %. The receive buffer has not been checked (PR #280 section 9): the re-assert is spread over the second.

---

## 12. Motion permission table

"Pi alone" is marked in bold. A way not listed does not exist: one port owner, one allowlist.

**Part 1. Trains**

| # | Way | Checks | Enforced by | If a check's source is lost | What stops it |
|---|---|---|---|---|---|
| L1 | Automatic leg: route start, then driver start | Route: armed, origin held, c and s2 free and empty, points thrown only in an empty held curve, lined confirmed, heads reported. Driver: token, READY, DRV, TMR, CLAIM. **That the address is the train in s1, faces as the entry needs, is tag-proven and may run that sense: Pi alone** | EX-RAIL; node (head only with points proven and district live; its throw hold). **Pi alone for the match** | Pi stops: 964. Node or CAN stale: latches clear, route cancels or stops its train. `</>` late: no start | Wrong address: it moves at the crawl only; its departure beam does not come; clock, 6 s, at most 0.3 m; an unexpected beam: train stop; an unheld block: full stop |
| L2 | Speed by position | Limit latches from the zone | **Pi alone**, except: leg speed for at most T_slow, the whole leg for at most T_end, crawl only until departure is proven (EX-RAIL timer) | Pi dies: 964 in 1.0 s. Pi wrong but alive: the timer; overrun beam is also the Pi | Timer; train stop; full stop |
| L3 | Run-through | THRU, READY of the onward leg, DRV, TMR, CLAIM | EX-RAIL. **When THRU may be set (before the approach beam): Pi alone** | No THRU: the train stops in the stand | As L1 |
| L4 | Hand movement | As L1 and L2, and each speed class needs its request latch; heartbeat | EX-RAIL for the cap and the heartbeat; **Pi alone for the limit, as L2** | Throttle hangs: train stop in 1.0 s | As L1; the person |
| L5 | Recovery crawl in a held leg | HALT set, hand, heartbeat, DRV, lined, crawl step; heads not required (Q14 exception) | EX-RAIL for those. **Where it must stop: Pi alone.** A person at the stop | Heartbeat lost with the Pi alive: the broker clears the request and V1 (**Pi alone**). Pi lost: the guard clears them | Block guard if it leaves its blocks |
| L6 | Exclusive crawl, locate move, coupling move | Unarmed; reservation 7; token; one address; crawl step; every fitted turnout lined | EX-RAIL for the hold and 220; **every speed: Pi alone** (revision 4 L4) | Revision 4 | 967; the person |
| L7 | Resume after a train stop | A person's retry and resume; route proven again; CLAIM already held; DRV | EX-RAIL | Head cannot clear: no resume (O7) | As L1; crawl until re-proven (**Pi alone**) |
| L8 | Clear stop, power on, command station restart, booster restart, node restart | Revision 4 L5 to L10. After a restart the broker sends speed 0 to every train address | EX-RAIL, firmware | | Nothing moves without a new command |
| L9 | A stored speed from before a stop | Wiped by `ESTOPALL` and again in 968; one slot per train | EX-RAIL | | Revision 4 L11 |
| L10 | A second start for an address that has a driver | Fails at DRV or CLAIM before any speed opcode; `SETLOCO(0)` | EX-RAIL | | The running train is not touched |
| L11 | A unit of a coupled train addressed alone | Not on the allowlist; ignored by the decoder with CV19 set | **Pi alone**, then the decoder (UNVERIFIED) | | Departure or speed checks: train stop |
| L12 | A coupled train with a wrong facing or CV19 | 6.3 steps 1, 4 and 6 | **Pi alone** | | Units apart at step 4; "departure not proven" in 6 s at the crawl |
| L13 | A person places, lifts, turns, couples by hand | Only with the TRACK POWER STOP pressed: all proofs void | **A rule for people**, backed by 8.3 | A unit turned in its place with power on is seen by nothing until its tags read in the wrong order | Cause 5 |
| L14 | A train pushed, rolling, or a decoder that ignores commands | None possible | Nobody | | Overrun beam; block guard: full stop. O2 |
| L15 | Steady DC, a second throttle, programming | Revision 4 L16, L18, L19 | | | |

**Part 2. Points**

| # | Way | Checks | Enforced by | If lost | What stops it |
|---|---|---|---|---|---|
| P1 | A route's throw (R1) | The route holds the curve and the stand; no driver exists for it; throw allowed (curve detector clear 3 s, beams, node hold, 30 s); EMPTY_c | EX-RAIL (reservation, order); **Pi alone for the 3 s and the readings**; node (its own hold and beams) | Latch not set: no throw | Beam broken in the move: abort (node). Sent once |
| P2 | A person's turnout request | Reservation 7 and the curve's reservation; 202 clear, 201 set; throw allowed | EX-RAIL; Pi (latch); node | As P1 | As P1 |
| P3 | A throw not from a sequence | Not on the allowlist | Broker; then the node alone | | Node hold and beams |
| P4 | A throw with a train in the curve | Impossible by P1 and P2: the reservation is held by that train's route, which is past R1, and throw allowed needs the detector clear. A long train at rest holds its curve | EX-RAIL and Pi | | |
| P5 | A throw toward a train approaching from the other curve | The other curve's train can reach these points only through a stand it must stop in (O2) | Section 4 | | Overrun beam |
| P6 | Repeat, stored throw, node restart, servo power, aborted move, blades moved by hand, trailing through | Revision 4 P4 to P9. For P9: a leg always has both turnouts lined for it; only the exclusive crawl can trail through points set against it | | | |

---

## 13. Single faults

### 13.1 Rows of revision 4 section 9.2 that change

| # | Change |
|---|---|
| F1 to F6, F16 district and trip faults | Still a full stop for all trains. Afterwards 8.4, not a crawl: reservations survive unless a board restarted. F5 and a restart of the command station: 8.3 |
| F8, F9, F47 Pi, USB, broker | Full stop, then 8.3 for every train |
| F10, F11a CAN lost | Full stop by the district latches and the block guard |
| F11b, F11c, F12, F13, F14, F15 one or two nodes dark | The node's blocks are blind. If each is held: train stop for the holders (cause 10). If any is unheld: full stop by the block guard (cause 12). In practice a dark node is a full stop unless trains stand in or hold all its blocks |
| F17 to F20 contact, servo, beam | Before a leg: the route cancels, nothing was held longer than its waits. With its train moving toward the turnout: train stop of that train only |
| F21 BD20 dead | Its block is not empty: if unheld, full stop; if held, the route never frees it: alarm |
| F24 packet lost | A lost aspect while moving: after 1250 ms the head drops: train stop of that train (was a full stop) |
| F29 command station resets | Full stop, flags zero, 8.3 |
| F43 turnout request while a route holds the curve | Refused at the curve's reservation |
| F44 second start | Fails at DRV or CLAIM; the running train is not touched |
| F46 loco not where the proof says | Per train: L1's last column |

### 13.2 New faults

| # | Fault | What happens | Level | Return |
|---|---|---|---|---|
| N1 | Two trains in one block (an overrun, a wrong start, a hand-placed vehicle) | Events on two fronts, or a foreign tag with occupancy: cause 14. If the block is unheld the block guard acts first | full | 8.3 or 8.4 |
| N2 | A train stop that does not work (deaf decoder, packet lost through the booster) | No stop in the read-back, or progress after 1.5 s: 967. Without the Pi: the block guard when it leaves its blocks | full | The loco is found by 8.3; its decoder is checked on the programming track |
| N3 | A train stalls on the points (dead frog, dirt) | No further event; the clock ends the leg: train stop, event 46. Curve and stand stay held; the other curve runs on. Wants that need this curve wait; alarm | train | A person: recovery crawl, or the stop and a hand |
| N4 | A swapped tag (stickers exchanged between two locos, or two units) | The first read does not fit the address that was commanded: cause 5, train stop naming both. The address that moved is the truth; the tag record is wrong | train | A person corrects the roster; both trains crawl-proven again |
| N5 | A reservation leak (a route task waits for a release that cannot come: detector stuck occupied, rear tag never read; or a flag with no task) | Seen by the `</>` check: alarm; no new leg over that block. Never freed by time | none; the block is lost to traffic | A person clears the cause. If nothing does, a full stop and the stop pressed: the restart zeroes the flags |
| N6 | A dropped car | With a drawing axle: its block stays occupied; the route does not free it; the train's length check fails at the next beam: train stop. Without: 6.5; the rear tag is missed and the blocks stay held one leg | train | A person looks |
| N7 | One unit of a coupled train deaf or stalled | 6.2: slow between beams, or departure not proven: train stop of the whole train | train | A person; T7 again |
| N8 | Units of a coupled train set against each other | 6.3: found with the units apart; else departure not proven in 6 s | train | Uncouple entry, prove again |
| N9 | The timer task missing (a script fault) | The driver start fails if TMR is held; if the timer died early its flag stays taken and no driver starts on that curve: alarm from the `</>` check | none | Restart |
| N10 | The Pi alive but its limit latches wrong (a fault in the zone logic) | Leg speed ends at T_slow, the leg at T_end; overrun is seen by the same Pi | train at most | This is O3 |
| N11 | A long train's tail in the curve when a node on that curve restarts | The curve is held: train stop of a standing train, no effect | none | |
| N12 | The block guard task dead | The loop challenge covers only 900. The broker checks in `</>` that task 901 is alive each second: alarm and 967 if not | full | Restart |

---

## 14. Agreement with the other two documents

Ruling as revision 4: PR #263 sets the rules; this document sets the oval's parts, numbers and scripts. The stricter stands unless it cannot be built here or would stop normal running.

### 14.1 Against PR #263 (docs/cror-signals.md at c3d0692)

| # | Point | PR #263 | This design | Which stands | What must change in #263 |
|---|---|---|---|---|---|
| 1 | When a turnout may be thrown | 3.5: four proofs; a train may stand in the approach block if reported standing short | Only by a route task or a person's request that holds the curve; curve proven empty with no exception; lined confirmed twice; node hold; 30 s | This design: stricter on proof 2. Proof 3 ("no train in a block next to the points moving toward them") is met by: a train in a neighbouring stand has no leg toward these points unless it holds this curve | 3.5 proof 3: allow "every neighbouring train is at rest in a stand without a route over these points" in place of the distance count |
| 2 | Node's own refusal | 3.5, 4.3 | Unchanged from revision 4 | #263 | Nothing |
| 3 | Beams per turnout | one | three, and now used as position sensors (departure, approach, entry, overrun) | This design | 3.9 line 561: say the oval has three and that leg beams stand inside the stands. "Where the beam and the block gap must be" asks for beam then gap; the oval needs gap then beam on the legs. One of the two must give: here the trailing signal is passed on the detector, not the beam |
| 4 | Hand throws | Q5: `<T>` from the screen | No `<T>`; a request sequence that needs the curve's reservation | This design | As revision 4 row 4 |
| 5 | Aspect timing | 1 s, 2.5 s windows | 500 ms, 1250 ms, 250 ms | This design | As revision 4 row 5 |
| 6 | Hand driving | Cap from the speed rule by position, drive process sends the cap | In the system again. The cap is the limit latches by zone; EX-RAIL sends the lower of request and limit; four speeds; route asked for through the route-only sequence with no cab, as 3.9 says | Both agree in substance | 3.9 "Hand-driven trains": allow the cap to be applied in EX-RAIL from Pi latches instead of by `<t>` from the drive process. The distance count is replaced on the oval by beam zones |
| 7 | A head that drops in front of a moving train | Stop that train, alert, the stop stands until a person clears it, points held | Train stop; HALT stays; retry and resume by a person; reservations kept so the points cannot be thrown | Agree. Revision 4's full stop is gone | Nothing |
| 8 | A beam fouled under a cleared signal | 4.3 item 3: 439 on every signal | A head needs all beams clear to go to proceed; a beam that breaks after does not drop it | This design, as revision 4 row 8 | As revision 4 |
| 9 | Person's release of a held turnout | 3.5 | None. A stopped train is moved by the recovery crawl | This design for now | B263-1 |
| 10 | **Overlap past the next signal** | 3.2 need 7: the next signal's turnout is reserved for the move | Not reserved. A stopping train crawls in the stand; overrun beam 55 mm before fouling; arithmetic in 4.4, 4.6 | **This design, as a stated exception (O2):** with the overlap reserved every leg would hold both curves and only one train could ever move | 3.2 need 7: allow "an overlap inside the destination block, proven by a supervised overrun beam and the crawl" where the next turnout lies in another running block. Owner decision D1 |
| 11 | Passing a signal; distance bounds; pass pending | 3.9: IR foul plus two distance bounds; creep while pending | Facing head: passed when the toe beam blocks with the head reported at proceed, in the leg's order. Trailing head: passed when the departure beam blocks and the curve reads occupied. No distance count: the order of beam events and EX-RAIL's clock replace it. No creep while pending: the train leaves at the crawl until its departure is proven, but it passes the facing head at leg speed and slows from the toe beam | This design on the oval: it has more sensors per turnout and no count | 3.9: allow beam order in place of the count where three beams exist. The "what remains" gaps (a foreign foul taken as a pass) remain here too |
| 12 | Direction proof | Reader pair order; restrictive pair until proven; proof ends after standing long | Locate move, then tag order at every reader; crawl until tag-proven. A proof does not end by time at rest: it ends on any command station restart, which every hand on the track causes | #263 is stricter on time. This design relies on the stop being pressed | 3.9 "When a direction proof ends": allow the restart rule in place of the standing time where the TRACK POWER STOP rule of revision 4 8.3 is in force; or the oval adopts the time (it then needs a locate move after long stands) |
| 13 | Speed classes | Slow until the tail clears the points | Slow for the whole leg | This design, stricter | Nothing |
| 14 | Stop and alert raised by the Pi through a stop latch | 3.5 | HALT_c | Agree | Name the latch |

### 14.2 Against PR #280 (turnout lined confirmation)

| # | Point | PR #280 | This design | Which stands | What must change in #280 |
|---|---|---|---|---|---|
| 1 | Latch ids | 200 + 5 x (n - 1); 199, 196, 255 | 10.2 | One table must exist. This design's, because revision 4's ids are in use across the oval documents | Section 3: take the ids of 10.2; its free ranges (43 to 99, 132 to 163) are where the new ids went |
| 2 | LINED needs IR clear | 4.2 item 2 | Lined is the contacts only. Beams are checked before a throw and before a head clears, and are position sensors while the train moves | This design: with IR in LINED every train loses its latch on the points, which #280 itself says (section 6) | 4.2 item 2 and 4.3: drop IR from LINED; keep it in the gate |
| 3 | PASS and OQ-3 | A PASS latch, never sent until #263 settles recognition | Not needed (row 2) | This design | Remove PASS; OQ-3 is answered: the train's own passage is told by beam order, and an object that falls on the points after the head cleared is not caught (as 14.1 row 8) |
| 4 | Expiry | One task per turnout on a FRESH latch, 1.0 s | The Pi sends the whole lined state every 300 ms and reads `</>` each second; the guard clears everything on Pi-alive expiry; R1 clears the latch itself and waits for a new one | #280 is stricter for one case: the Pi alive, one `UNLATCH` lost and the next whole-state refresh also lost. Four more tasks would add a third to every latency of 10.7 | Either accept the 300 ms whole-state refresh as the expiry for the oval, or the oval adds the four tasks after T3 shows the pass time allows it |
| 5 | Pi-alive | 1.0 s, `ESTOPALL` repeated, no lock | 0.5 to 1.0 s, full stop with lock and power off | This design, stricter, and it meets D-441's "no motion returns" by clear stop | 5.2: use revision 4's stop; the reason given against `ESTOP_PAUSE` is met by wiping before and after |
| 6 | THROWN and the `ONACTIVATE` handlers | Catch any throw the command station sees | Not used: no throw exists outside a sequence that holds the curve, `<T>` and `<a>` are off the allowlist, and a handler adds tasks and the dropped-event trap (A 24) | This design on the oval. #280's case (a console throw) cannot happen with one port owner | 5.3: say it is for a layout where `<T>` is allowed |
| 7 | The gate | Confirm twice, 1.5 s apart, settle 2.0 s | Confirm once after the wait for lined, record limit 250 ms | #280 is stricter in count, this design in age (250 ms against 1.25 s) | 5.4: allow one confirmation where the record limit is 250 ms |
| 8 | Stop when a confirmation is lost | E-stop that train, keep reservations, throw nothing, alert, a person | The same (train stop) | Agree | OQ-2 answered as proposed, with the escalation of 5.4 added |
| 9 | `KILL ALL`, `PAUSE` | Section 7 rules 1 to 6 | Never, anywhere | This design, stricter (no `KILL ALL` even in a stop) | Section 7 rule 2: no `KILL ALL` at all |
| 10 | Report period | 0.5 s | 100 ms and on change | This design | Section 9 |
| 11 | OQ-1 console driving with the Pi off | E-stop every second | The command station starts STOPPED and locked; no console has the port | This design | Nothing |

---

## 15. Parts, bench tests, owner decisions

### 15.1 Parts, sensors and messages added

| Item | Count | Reason |
|---|---|---|
| BD20 | 3 more (6 in all) | Every block needs a detector. They were "to buy" in revision 4 and are now required; the host is buying them |
| Resistor wheelsets | 2 per can car, 2 cars, 2 spare sets: 6 (E) | First and last axle of every train must draw current |
| Tags | 1 per unit and per car: 4 locos + 2 cars, 4 spare (E; stickers are in hand) | Rear tag, unit order |
| Spot beam at the B4 loading and delivery spot | 1 pair, on a free node input (none was checked) | The precise stop of BDR; not needed for plain running |
| No other sensor | | The twelve beams become position sensors by where they are mounted (2.2), which must be measured |
| Messages | M1b, M16a to M16c, M17c, M20b, M23, M24; M9 timing | Section 11 |
| Latches and sequences | 108 latch ids, 31 reservations, about 30 sequences per leg from a generator | Section 10 |

### 15.2 New bench tests

| # | Test | Pass mark |
|---|---|---|
| T1 | The six UNVERIFIED behaviours of 10.1, and no device on the latch ids used | each as written |
| T2 | Two route starts in one serial burst for legs that share a curve, then a stand: 1000 times | never both ready; no flag left taken |
| T3 | Pass time and driver round with 12 tasks alive | round 100 ms or less |
| T4 | Stopping: 50 arrivals per train per stand at the crawl; overrun at stand speed with the entry sensors unplugged | rear and head inside the figures of 4.4; never past fouling |
| T5 | 1000 e-stops to a loco in a stand through the booster, and across a gap | none missed past the second repeat |
| T6 | Train stop that fails: decoder address changed | full stop inside 5.4's times |
| T7 | Each unit: CV19 obeyed, own address ignored, bit 7 reverses; speed match; a wrong CV19 found with units apart; units set against each other at the crawl for 6 s | as written; no coupler parts |
| T8 | Block guard: a resistor across an unheld block; a node unplugged; during a reservation | full stop in 0.5 s; none during a reservation |
| T9 | Model: `leg_model.py` copied and extended with mixed senses, one long train, B4 for beer trains only | no stuck state; every permitted stand reachable |
| T10 | Kill the broker with two trains moving; restart; 8.3 without lifting | both back under automation |
| T11 | Every row of section 12 where a check's source is removed | the stated stop |

### 15.3 Owner decisions

- **D1.** May a train stop in a stand at a crawl, with a beam 55 mm before the fouling point, in place of keeping the next curve empty for it? Yes: two trains can move at once. No: one train moves at a time. Advice: yes.
- **D2.** In the north-only stage, may a train run out onto a curve, stop at a sensed point and come back? Advice: yes, for locos whose reverse is approved.
- **D3.** After the ruler measurements: if the coupled pair, or a beer train with its can car, is longer than a stand allows, which is wanted: the long-train rule for one train (it rests with its tail on the curve, and mostly one train moves at a time); beer trains without the can car in three-train sessions; or longer stands by moving gaps and beams? Advice: the long-train rule for the pair, and measure before choosing for the beer trains.
- **D4.** May a unit run in reverse inside a coupled train whose facing is proven, after its own recorded reverse test? Without it the pair is elephant style only and every train runs one way round. Advice: yes.
- **D5.** Is a dark turnout node a full stop for all trains (as written), or only for trains that need it? Advice: full stop for now; it is the same rule as "a block nobody can see".

---

## 16. Interim test stage with three BD20: tags in place of the missing detectors

**This is a separate, temporary stage. It is not part of the finished system and it departs from decisions; it needs the host's yes to the exact rule below.** The host is buying the three BD20s, so it may never be used.

**Placing.** The three BD20s go on B1, B2 and B4 (the beer siding, where the arrival check needs a detector). B3, B5 and B6 are "tag stands".

**Rule.**

1. A tag stand is occupied from the moment a route reserves it.
2. It becomes empty only when all of these hold: the tag on the **last vehicle** of the train that was in it is read at the first curve reader beyond it; the curve's BD20 reads occupied; both end beams of the stand have been clear for 0.3 s. A missed read, a stale node, a restart or a full stop leaves it occupied.
3. At session start, and after every full stop, it is occupied until a person confirms at the screen, by eye, that it is empty or names the train in it.
4. Any end beam of a tag stand blocked while no route holds that stand is a full stop (this replaces the block guard for it).
5. Every train has a tag on its last vehicle in each sense it runs. A loco alone has one; the pair has one on each unit; a can car needs one.
6. **One train moves at a time.** With a tag stand the proof that a train has left rests on one read; a second movement would rest on that read too.

**What it cannot see.** A vehicle set down by hand between the beams of a tag stand. A car with no tag left behind by a train whose rear tag is on the loco (so the rear tag must really be on the last vehicle). A train or car that rolls inside the stand without reaching a beam. In each case the stand reads empty with something in it. A train that rolls back out is seen by the beam (rule 4).

**Does it fail toward occupied?** For everything the system put there: yes. For something a person put there: **no**. It cannot be made to. The cover is rule 3 and the standing rule that hands go on the track only with the stop pressed.

**Departs from:** D-222 (two trains only with per-block detection: kept by rule 6, but three trains stand on the track); D-395 and D-567 JQ-5 ("occupied unless proven clear by a fresh detector": here by inference); D-409 condition 3 (a reader fault must not affect safety: here a missed read holds a block, which is the safe side, but the readers become part of the safety path).

**What a person must do.** Confirm each tag stand by eye at start and after every stop; keep the rear tag on the last vehicle; press the stop before touching anything.

---

## 17. Requirements check (`multi-train-requirements.md`, 90 rows)

"Met" names the section. "Hook" means the motion logic gives the place where the behaviour attaches and the behaviour itself is application code or a machine outside this document. "Not met" gives the reason.

| Rows | Result |
|---|---|
| R-1 | Met: 2.4, 8.1. A fourth train is refused by the roster check |
| R-2 | Met: 3.2, 3.3 (EMPTY and reservation before any speed); never by timing |
| R-3 | Met: 2.5 |
| R-4 | Met: 3.3 R2, 4.2; a train stopping in a stand never reaches the exit head (4.4) |
| R-5 | Met: 3.4 |
| R-6, R-7, R-8 | Met: 9.3, 9.4; B6 is the passing siding (D-696) |
| R-9 | Met: 9.3 item 5 |
| R-10 | Met: 3.3 R1, section 12 part 2. "Standing short" is replaced by "curve empty" (14.1 row 1) |
| R-11 | Met, more strictly: Slow for the whole leg (2.3) |
| R-12 | Met: 9.4 |
| R-13, R-14 | Met in outline: 4.5 last paragraph. Needs the spot beam (15.1). "Read by the command station itself" is **not met**: every sensor reaches EX-RAIL through the Pi (O3); the timeout is EX-RAIL's own (4.7) |
| R-15 | Met for all four stands, not only the bypasses: every stand has an entry and an overrun beam (2.2). A long train is the exception (4.5) |
| R-16, R-17, R-19 to R-22, R-24, R-27 to R-29, R-31 | Hook: 9.4. Each is a condition on making or starting the next want |
| R-18 | Met: 9.2, 9.4 |
| R-23, R-30 | Hook: 2.3 (B4 legs for beer trains only, Pi alone). The arm and the dead section are not designed here |
| R-25 | Hook: a hatch is one more Pi-set latch required in R1 for legs over that block. Not designed |
| R-26, R-49, R-70 | Cannot on this oval, as the list says |
| R-32 | Met: 9.1; one exception stated: the address-to-stand match is the Pi alone (section 12, L1) |
| R-33 | Met: 3.5 (a), 2.5 |
| R-34 | Met for trains that fit: 2.4. With a long train: argued, not modelled (T9) |
| R-35 | Met: 9.5; reservations are never released on a guess (3.2) |
| R-36, R-37, R-38 | Met: 9.4 (slot rules unchanged from LS) |
| R-39, R-40 | Met: 7.1 |
| R-41 | Met: 7.1 (train stop within 1.0 s) |
| R-42 | Met: 7.1 |
| R-43 | Met for occupied and unknown blocks: 7.2. "Throttle debug enters an unknown block": **not met**; the only such mode is the exclusive crawl, unarmed (7.4) |
| R-44 | Met: 4.2, 8.1; reverse per train is the Pi alone (6.4) |
| R-45 | Met: revision 4 (Wi-Fi off, one port) |
| R-46, R-47 | Met: 10.4 (aspect codes from #263 3.3), 4.2 |
| R-48 | Met: 5.2 cause 1, 5.3 |
| R-50 | Met: section 5 |
| R-51, R-53, R-54, R-55 | Met: 5.2 causes 15, 19; 8.3 |
| R-52 | Met: block guard, power off (coordinator's ruling) |
| R-56 | Met, more strictly: a dark node is a full stop unless all its blocks are held (D5) |
| R-57 | Hook only; station stops are not in the motion logic |
| R-58 | Met: 5.3, 8.5; except O7 (a person's recovery crawl) |
| R-59 | Met: 8.3, 8.4. "Proven again from detectors and readers" needs one locate move per train after a restart |
| R-60 | **Not met as written:** a proof does not end by standing time (14.1 row 12) |
| R-61, R-62 | Hook: 9.4, 11.1 journal |
| R-63 | Met: section 6 |
| R-64 | Met: 5.2 causes 5, 14; N4 |
| R-65 | Met in part: a train with missed tags keeps its blocks and gets no new leg (6.5). "The blocks next to it" are not barred: its position is still known from detectors |
| R-66 | Met: an unknown tag or an unregistered vehicle in a stand: the stand is not empty and not held: arming is refused, or cause 12 or 14 |
| R-67 | Met differently: the first proof is a locate move, not a typed entry (8.3) |
| R-68 | Met: 6.1, 6.5, 15.1 |
| R-69 | Met: 4.5, 3.5 (f) |
| R-71, R-72 | Met: 6.5, N6 |
| R-73 to R-76 | Met: revision 4, unchanged; all trains stop (5.2 cause 16). R-76 with the pair across a gap: revision 4 F36 |
| R-77 to R-82 | Hook: the broker's train records (6.1) and events (10.2) hold what the screens need. Screens are not designed here |
| R-83 | Met if the lengths allow: O1, 4.4, 4.5 |
| R-84 | Met: 6.1; the screen shows what the proof found |
| R-85 | Met: 6.3 |
| R-86 | Met: 6.3 step 4 (units apart), else 6 s at the crawl |
| R-87 | Met: 6.3 last paragraphs |
| R-88 | Met: 6.2 (one address) |
| R-89 | Met by speed and departure checks, not by any command: 6.2, N7 |
| R-90 | Met as a check: 4.4. The answer on today's estimates is that the pair does not fit and runs as a long train (4.5, D3) |

