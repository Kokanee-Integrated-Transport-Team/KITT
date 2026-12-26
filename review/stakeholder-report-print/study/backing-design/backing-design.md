# Trains at loading (A) and unloading (B), from either side: how the sensors and the dead rails work

2026-12-25, third version, corrected after a check (worst case at A, trains faster than Slow, 5.1 and 5.2). Proposed, paper only. (E) = estimate; nothing is measured. UNVERIFIED = not proven, test in section 9. Sums: `stop_model.py`. Section 11: what became of the 15 faults a checker found. Section 12: what the third version changed. Changes for the other designs, ready to merge: `changes.md`. TD = `turning/turning-design.md`, TA = the attack on it, `turning/attack.md`.

**The host's rule:** there is no normal direction, and everything must work in every direction. Clockwise and counter-clockwise are only names here. In Phases 1 and 2 all trains run the same way round at one time, and that way may be either one. In Phase 3 trains also run against each other.

## 1. The answer in ten lines

1. **Every train uses A and B from either side, in every phase.** No direction needs a special permission.
2. **Beer trains:** four ways to arrive (from either side, locomotive or car leading) leave only two standing pictures. All four are ordinary arrivals.
3. **FREIGHT-01 passes B from either side.** Its two locomotives lead. Before it runs the other way round, the whole train is turned: at the lounge triangle in Phase 1, over the turn-back leg from Phase 2, also at the wye in Phase 3.
4. **Two wired stops at B, alike on both sides.** Dead rails: 1.04 m (41 in) needed, 1.10 m (43 in) there, with 6 cars or 20 (E). New: a **guard beam** 0.90 m (35 in) from the lift centre on each side. A train that blocks it while B is not released kills all track by wire.
5. **The guard beams do not ask what leads or how long the train is.** In the simulation every train stops before the arm, cars first too: 54 mm (2 in) before it at worst, 0.41 m (16 in) before the machine (E).
6. **Four beams per place, a pair at each end of the car.** Two beams serve only one facing.
7. The stop is taken from the end of the **car**, not the locomotive. At a creep of 15 mm/s (0.6 in/s) 99 % of stops lie between 6 mm short and 4 mm past the mark (E, simulated). The posts are set for one car length, and the node measures the speed of each run (section 4).
8. The second beam of the pair is the overrun beam: the node itself cuts the rails.
9. The beams show **where** something stands, not **what**. The car's own tag and a beam above the deck say what.
10. One spare pin at B is used for the guard beams, none at A. Dead rails at A become **1.00 m (39 in) on each side of the lift**, because a car may lead from either side.

**Advice:** build all of it for both directions, and run every test both ways before the first delivery. Turning in Phase 1 needs the triangle and its tail track from the start (question 9). Without them FREIGHT-01 still runs both ways, with one locomotive at each end (2.5).

## 2. Which way round, and what leads

Side 1 = the side of B that faces A, and at A the hatch 1 side; a clockwise train comes from there. Side 2 = the other. Every train has its locomotive on side 1 or on side 2, and R.O.N.A.L.D. keeps that in its record.

### 2.1 Beer trains

| Move | Leads at the machine | Needed? |
|---|---|---|
| Running the way the locomotive faces, either way round | locomotive | no condition |
| Running the other way round without a turn | car, at A and B | works as it stands; the train need not turn |
| Straight back between A and B, empty or loaded | the end that was last | a choice: 3.1 m (10 ft) in place of 11.3 m (37 ft) round the loop |

- For a train whose locomotive is on the A side, B to A is 3.1 m forward. **For one facing the other way (E):** 116 s forward round the loop; 45 s straight back at Slow (103 mm/s), 66 s at 55 mm/s through the bend. It saves 50 to 70 s per can, but only when the next order waits. It passes no wall hatch, but pushes the car through the bypass turnout.
- **Loaded car:** it may follow or lead, in both directions. Car first, it runs at Slow, and only after T10 is passed with a can of full weight. On 11.3 m that costs up to 36 s (E). R.O.N.A.L.D. may turn the train instead, when no order waits.
- Every locomotive runs in reverse only after its own recorded reverse test.

### 2.2 FREIGHT-01 at B: three ways compared

B is on the only main track, so FREIGHT-01 passes it on every lap, both ways round. **The danger:** it comes to B while the plates, an arm or a beer train stand in the way, and the program is wrong. Then only wires are left. Dead rails stop a locomotive, not a car. What counts for them is how far the last live pickup is behind the front of the train.

Needed from the lift centre = arm 0.48 m + that distance + run-on 0.05 m + margin 0.10 m. There: 1.10 m on each side (E).

| | **1. Turn the train, 645 and 688 in front** | 2. One locomotive at each end | 3. Cars first |
|---|---|---|---|
| Last live pickup behind the front, 6 or 20 cars | **0.41 m, both** | 1.82 or 5.11 m | 1.82 or 5.11 m |
| Dead rail needed on each side, 6 or 20 cars | **1.04 m, both: fits** | 2.45 or 5.74 m: does not fit | 2.45 or 5.74 m: does not fit |
| Stopped by the dead rails alone | **yes,** front 0.16 m (6 in) before the arm | not proven: the rear locomotive is still on live rail and pushes the dead front one on in 17 % of the draws | no: 1.25 m (4 ft) past the arm, through the machine |
| Stopped by the guard beams | yes | yes | yes |
| **Wired stops at B that hold it** | **two** | one | one |
| Parts elsewhere | the triangle, its tail and one self-reversing output, all in TD already | guard beams at A as well (**no pin is left for them:** the last one now reads the beam "opening empty" of the lift): a wrong point leads the train into the siding, and there too the rear locomotive pushes | the same |
| Coupling | the pair stays together, nothing is recoupled | 688 moved to the tail by hand, once; two speeds must match, up to 1.2 N between them (E) | none |
| A coupler opens | cars stay behind; resistor wheels show them | each part keeps a locomotive, both keep moving | the cars ahead roll on, 54 mm (2.1 in) at Slow |
| Time to change direction | 1.5 to 2.5 min in Phase 1 (E) | seconds | seconds |
| Other price | 4.0 to 4.4 m (13 to 14 ft) cars first in Phase 1, away from A and B | 688 has no cab and leads one way | 6 to 20 cars pushed through every turnout of the lap |

**Why longer dead rails do not help ways 2 and 3 (map, E):** on side 2 the turnout after B begins 1.44 m (4 ft 9 in) from the lift centre, hatch 2 stands at 1.8 m (5 ft 11 in), and the reversing gaps lie at 2.41 m (7 ft 11 in). On side 1 the bypass turnout begins at 2.2 m (7 ft 3 in). A dead section of 2.45 m would have to take in both turnouts, their frogs, hatch 2 and a reversing gap.

**What speaks for way 2, honestly:** no turn, no triangle, a change of direction in seconds, and a locomotive at both ends keeps the track detector occupied until the last wheel is clear. The side force on a box car in the 560 mm (22 in) curve stays near 29 % of its weight (E). It is the reserve (2.5).

### 2.3 Recommendation: way 1, and guard beams at B

**A. The locomotives lead, and the train turns to change direction.** So the dead rails at B hold it, from either side.

| Train | Last live pickup behind the front (limit 0.47 m, 18.5 in) | Wired stops at B, from either side |
|---|---|---|
| Beer train, locomotive leads | 0.22 m (9 in) | dead rails and guard |
| Beer train, car leads | 0.47 m (18.5 in), its whole length | dead rails and guard |
| FREIGHT-01, both locomotives in front, 6 or 20 cars | 0.41 m (16 in) | dead rails and guard |
| PASS-01, locomotive in front | 0.2 m (8 in), or its whole length if lit cars join the rails (5.2) | guard; dead rails only after T15 |
| Any long train, cars first or a locomotive at each end | 1.8 m (6 ft) and more | guard only |

The limit: 1.10 less 0.48, 0.05 and 0.10 m.

**B. Guard beams, for the case that the record is wrong, a coupler opens or cars lead.**

- **Rule in wires:** guard beam blocked **and** B not released = all track dead. "Released" means both arms up, plates open, node alive and RELEASE given.
- **Where:** 0.90 m (35 in) from the lift centre on each side, 10 mm (0.39 in) above the rail. That is 0.20 m (8 in) inside the rail cut and 0.42 m (17 in) outside the arm.
- **No false trip in service:** a beer train at its mark ends 0.55 and 0.79 m inside the guard beams (E). Every train that passes has B released.
- **Why not the arm beams,** as TA (F6) proposes: the lowered arm covers its own beam, so every unloading would stop the layout. The idea is theirs and is right; only the place changes.
- **Why not the cut of TD 7.4:** a program has to announce "cars first". A wrong record is the very fault to be covered.

**No train is refused at B because of its direction or because of what leads.** All pass at Slow. A train that has only the guard passes B only if both guard beams were seen dark and light again with the train before it.

**Proof that the right end leads:** the record, changed at every turning move, and the **first tag** read before B. If they disagree, the signal stays at stop. A reader is needed ahead of the signal on each side of B; the places are not chosen.

### 2.4 Phase by phase

| Phase | Trains run | FREIGHT-01 changes direction | Beer trains |
|---|---|---|---|
| 1 | all the same way, either way | 6 cars, 1.84 m. Triangle, with N1 as a tail. Clockwise to counter-clockwise about 150 s with 4.0 m (13 ft) cars first; back about 90 s with 4.4 m (14 ft 5 in) (E) | BEER-01 in all four cases; need not turn, may turn |
| 2 | all the same way, either way | 20 cars, 5.1 m. Running forward, no back-up move: U1 or U2, and U5 or U6 over the turn-back leg (TD 3.3); about 2 min (E) | the same, with BEER-02 |
| 3 | also against each other | as Phase 2; clockwise to counter-clockwise also over the wye and the Port Line | the same; D works like A and B |

- **No car runs over A or B cars first in any of these turns** (TD 3.5, 3.6). The back-up moves in Phase 1 happen on the lounge side, at Slow, after the reverse tests of 645 and 688.
- **At A** FREIGHT-01 always takes the bypass, both ways round. A beer train may stand in the siding meanwhile. If a wrong point leads it into the siding, only the dead rails are left; what they do is in 5.1.
- **At D (Phase 3)** the lift stands on one of the two office sidings, where long trains also run. D then needs guard beams as at B, or long trains take the other siding. Not designed; decide with the drawing of D.
- **At B** one train at a time, whichever side it comes from. The next one waits on the lounge side of its own hatch, clear of it. If a signal fails, dead rails and guard beams are the same on both sides.
- **Trains against each other (Phase 3):** a beer train stands in the siding at A and lets the other pass. No long train waits inside the wellness room; it books the whole passage before it enters (TA F1). Two long trains meet only in the office sidings (TD 3.7).
- **Still unequal in Phase 3, not caused by the lifts:** counter-clockwise trains can turn only through the wellness room and past B, clockwise trains also at the wye (TA F3). That is for the turning design to settle.
- **The beer goes first:** FREIGHT-01 turns only when the turn does not hold up a beer.

### 2.5 If a part of the turning design is missing

| Missing | What then |
|---|---|
| Turn-back leg in Phase 2 | turning still works both ways; one way needs a back-up move with 7.6 m (25 ft) cars first, away from A and B (TD 3.5) |
| Triangle, its tail or the self-reversing output in Phase 1 | **FREIGHT-01 with 6 cars runs both ways with 645 at one end and 688 at the other.** No turn. Guard beams at A and at B are then a condition, as they are the only wired stop |

So FREIGHT-01 uses the loop both ways in Phase 1 in either case, and never needs a hand to turn it.

## 3. Sensors along the track

0 = lift centre = centre of the can and of the car. Locomotive 241 mm (9.5 in) over couplers (E).

**The car.** The only flat car on the host's list is the 60 ft bulkhead car, about 225 mm (8.9 in) over couplers (E). A 53 ft car would be 200 mm (7.9 in). The posts sit at **half the sensed car length, minus and plus 8 mm**, on slides, and are set after T1 and T2.

| Sensor | Car 225, mm (in) | Car 200, mm (in) | Height above the rail | Job |
|---|---|---|---|---|
| b1, b2 | -120.5, -104.5 (-4.7, -4.1) | -108, -92 (-4.3, -3.6) | 10 mm (0.39 in) | free end, locomotive on side 2; else "coupled", and speed measurement |
| b3, b4 | +104.5, +120.5 (4.1, 4.7) | +92, +108 (3.6, 4.3) | 10 mm | free end, locomotive on side 1; else the same |
| Arm beams | -450, +450 at A; -480, +480 at B | the same | **10 mm** | entry, slow down, whole train is in |
| Can beam, B only | 0 | 0 | 65 mm (2.6 in) | can there, can gone |
| "Can on train", A only, at the track lift | 0 | 0 | **30 to 50 mm (1.2 to 2.0 in)** | can on the car; before loading: nothing stands over the lift |
| Tag reader | 0, under the track | 0 | | whose car |

- **At coupler height** deck and couplers read as one solid shape: only true ends make an edge. The coupler centre is about 9.9 mm above the rail, the head about 3.5 mm tall (E). Slit 2 mm wide along the track, upright. **The whole scheme stands on this: UNVERIFIED until T2.**
- **If the beam does not see the coupler heads,** the joint reads open and the edge lies about 6 mm further in. T2 decides; the posts are set from the length the beam sees, not from the length over couplers.
- **At 65 mm** only a can is seen: its top is at 80 mm, the locomotive's at about 55 mm (E). **At 30 to 50 mm** a can or a locomotive is seen, but not the empty deck.
- **Tags** under the centre of each vehicle. At the mark the car tag is over the reader, the locomotive tag 233 mm (car 225) or 220 mm (car 200) away. Reader range: 30 mm (1.2 in) at most. The tag says **which car**, not where: it is no proof of position.
- **Wrong car length:** with posts set for 200 mm the 225 mm car would stop 10 mm past the mark (pulled) or 15 mm short (pushed), and the picture would still look right. So the tag record holds the car length, and the node refuses a car of another length (section 6).
- **At B** the outer beam lies only 1.5 mm inside the end of the unloader's cover (122 mm): a notch, not a hole. With a 200 mm car 14 mm are left.
- **Track detector:** adds "a train is in" and, with resistive wheels, "a car stayed behind". It gives no position and reads "empty" on dead rails.

### The four cases

All four are equal: none needs more proof or another permission than its mirror image. Numbers = mm still to go, car 225, at A (E). At B add 30 to the arm beam figures. Car 200: see `stop_model.py`.

| Case | Order of events |
|---|---|
| **1. From side 1 (clockwise), locomotive leading** (pulled) | near arm beam 804; b1 474; b2 458; near arm beam clear 338; b3 249; b4 and locomotive tag 233; car tag from 30; **b1 clears at 8: stop** |
| **2. From side 2 (counter-clockwise), car leading** (pushed) | near arm beam 563; b4 233; b3 217; near arm beam clear 97; car tag from 30; **b2 blocks at 8: stop** |
| **3. From side 2 (counter-clockwise), locomotive leading** (pulled) | mirror of 1: **b4 clears at 8: stop** |
| **4. From side 1 (clockwise), car leading** (pushed) | mirror of 2: **b3 blocks at 8: stop** |

| Picture b1 to b4 (1 = blocked), UNVERIFIED until T2 | Meaning, **with the car's own tag** |
|---|---|
| 0111 | at the mark, locomotive on side 2 (cases 1 and 2) |
| 1110 | at the mark, locomotive on side 1 (cases 3 and 4) |
| 0110 | car alone: coupler open |
| 0011, or 1111 with the car tag | not at the mark |

- The pair at the joint is blocked only if a vehicle is coupled there: "locomotive on the known side".
- **The picture alone is not enough.** A locomotive without its car, or the nose of a train that stands the other way round, makes the same picture at the stop. Three things catch it:
  - its tag is not the car's tag;
  - at A the "can on train" beam sees the locomotive: "not empty"; at B the can beam at 65 mm sees no can;
  - order of events: the near arm beam must clear **after** the first deck beam blocks. A locomotive alone clears it before.
- The case follows from the side the train comes from and the side its locomotive is on. R.O.N.A.L.D. knows both; beams and tags prove it.
- **First tag:** the locomotive's in cases 1 and 3, the car's in cases 2 and 4. Otherwise: stop at once, no CS.
- **Weak:** in cases 2 and 4 the locomotive never reaches the reader. Its identity comes from the last reader it passed.
- Picture not as recorded for this train: train held, a person looks.

**Are the present two beams enough?** (inner blocked, outer clear)

- At the car's free end: cases 1 and 2 stop correctly, but without proof of coupling or a measured speed. Cases 3 and 4 fail: the locomotive covers the pair.
- At the locomotive's nose, as first planned: slack and lengths add to the error; cases 3 and 4 fail too.
- **Smallest addition: one more pair at each place, and the arm beams at 10 mm.**

## 4. Stopping

**Needed accuracy:** ±8 mm (0.3 in) at B. That figure is from an older unloader. For the plates (29.5 mm travel, across the track) and the cart at A none is written; I assume the same.

| Step | Pulled | Pushed | Speed |
|---|---|---|---|
| Entry | rail cut, signal at proceed, arms proven up | the same | Slow, 103 mm/s (4 in/s) |
| Slow down | near arm beam | near arm beam | 50 mm/s (2 in/s) |
| Measure, or slow further | nose timed from b1 to b3, one car length: true speed v | from b3 (217 mm to go) | pushed: 30 mm/s (1.2 in/s) |
| Creep | when 16 mm + 0.33 s x v + v²/60 is left to the mark (v in mm/s): **74 mm at 50**, 107 mm at 65 | when the near arm beam clears (97 mm to go at A, 127 at B), at the latest 4 s after b3 | 15 mm/s (0.6 in/s), 3 scale mph |
| Stop | first beam of the pair changes; the node waits 0.1 s. **Always speed 0**, whatever the tag says | the same | 0 |
| Prove the stop beam | not needed: the beam went clear | back until b2 clears, forward until it blocks again, stop; about 4 s (E) | 15 mm/s |

- **Why measure:** the first version timed the creep from an assumed 50 mm/s. With ±30 % on the speed, 27 % of pulled and 21 % of pushed trains met the stop beam too fast, and 17 % and 13 % overran, by up to 65 mm.
- The creep rule allows for a locomotive that slows at only 30 mm/s². One that slows more gently breaks it (T3).
- **The tag never decides the stop, only the permission.** A missed tag then costs a person's look, not a runaway to the next beam.
- Speed steps: a measured table for each locomotive, step 24 at most. Steady creep at 15 mm/s is UNVERIFIED.

**Simulation**, whole arrival, 40,000 stops per line, pulled; pushed gives the same within 0.1 mm (beam 10 to 25 ms, message 60 to 250 ms, decoder up to 50 ms, slack 1 to 3 mm, speed ±30 %):

| Creep, mm/s | Middle | 99 % of stops | Within ±8 mm | Overrun beam changes |
|---|---|---|---|---|
| 10 | -4 | -8 to 0 | 100 % | 0 % |
| **15** | **-2** | **-6 to +4** | **100 %** | **none in 40,000** |
| 20 | 0 | -5 to +10 | 98 % | 2 % |
| 30 | +6 | -2 to +26 | 64 % | 35 % |

- **The machine moves a standing car by the slack.** With pairs at ±6 mm, as first drawn, a move of 3 mm either way changed the picture in 11 % of visits. At ±8 mm and with the 0.1 s wait: 1.6 % at 3 mm, 0.1 % at 2 mm. T7 demands under 2 mm.
- **Price of ±8 mm:** the picture by itself allows a car up to about 11 mm off (8, plus post, edge and coupler tip 1 mm each). The stops themselves stay within 8 mm. Question 7.
- After the locomotive slows, the car rolls on alone, closing the slack (pull) or opening it (push), at creep only about 1 mm.

**Overrun.** At the mark, any further beam change means overrun (+8 mm). The node cuts the rails in 20 to 40 ms (E), without network or computer.

**Tries.** A correction is simply the other case: speed 0, RELEASE, creep back to the same beam, about 5 s (E).

- Before that locomotive has passed its reverse test: one more lap, one more try, then a person.
- After it: two at B, then FAULT and a person.
- At A one, and only if it starts within 31 s of the raise. With 1.00 m of dead rail on the entry side no arrival is that early (32 to 35 s), so a miss at A means a timer run-out and a person. In the simulation practically no stop misses by more than 8 mm.

**Time at A. Overtaken by the arms design, third version:** the arms rise 20 s before the train needs a clear signal, and the timer counts only the time with live rails: 36 s pulled, 38 s pushed, 44.5 s allowed; slowest train 72 % and 82 % of its table speed. The table below is the older rule, 38 s from the raise to "car in place" (E):

| Arrival at A, car 225, from either side, 1.00 m of dead rail | At table speed | 10 % slow | 30 % slow | Slowest speed that meets 38 s |
|---|---|---|---|---|
| Pulled, raise 1 m before the signal, as today | 33 s | 36 s | 46 s | 87 % |
| Pushed, with the proving move | 35 s | 39 s | 51 s | **94 %** |
| Pulled, raise 8.5 s before the signal at the measured speed | 32 s | 34 s | 41 s | 78 % |
| Pushed, the same | 34 s | 37 s | 46 s | **88 %** |

So: start the raise by time, not by distance. R.O.N.A.L.D. measures the train in the block before A and holds it at the signal, arms down, if it is slower than the table's limit.

## 5. Safety, from either side

### 5.1 Beer train, car first

Dead rails stop the locomotive, not the car in front of it. **Where the car's front stops** (E; train 0.44 to 0.47 m, run-on 0.05 m, car coupled):

| Dead rails, from lift centre to cut | To the arm | Coupler open, worst sum | To the machine |
|---|---|---|---|
| A, 0.825 m (today's 1.65 m, if centred) | **12 to 14 cm past it** | 17 to 20 cm past it | 21 to 24 cm before |
| **A, 1.00 m (39 in)** | 3 to 6 cm before | 2 cm past to 0.5 cm before | 39 to 41 cm before |
| A, 1.06 m (42 in) | 9 to 12 cm before | 4 to 7 cm before | 45 to 47 cm before |
| B, 1.10 m (43 in; the proposed 2.20 m) | 10 to 13 cm before | 5 to 8 cm before | 46 to 49 cm before |

- **Coupler open:** the car rolls at most 54 mm alone from Slow on **level** track. It starts to roll when the rails die, as the locomotive does, so it probably ends only some 4 mm further than a coupled car. "Worst sum" is the bound: the full 50 mm first, then the full 54 mm.
- **A: 1.00 m on each side, together 2.00 m (79 in).** A car may lead from either side, so both sides are equal. An uncoupled pushed car may then touch the lowered arm, which bends aside; the machine is still 33 cm or more away. With 1.06 m on each side it does not touch.
- **The table above is nominal. The worst case at A,** with the spread of 5.2 (Slow ±30 %, run-on 9 to 300 mm; 40,000 runs, both sides alike, E):

| Dead rail on each side of A | Beer train, locomotive leads | Beer train, car leads | FREIGHT-01, locomotives in front, led into the siding by a wrong point |
|---|---|---|---|
| **1.00 m** | always stops before the arm | 68 % before the arm; worst 0.21 m past it, **0.14 m (6 in) before the machine** | 88 % before the arm; worst 0.16 m past it, 0.20 m before the machine |
| 1.06 m | the same | 89 %; worst 0.20 m before the machine | 96 %; worst 0.26 m before the machine |
| **0.825 m** | 91 %; worst 0.21 m before the machine | none; **reaches the machine in 0.4 % of the runs** | none; worst 0.03 m before the machine |

- So with 1.00 m the wire keeps every one of these trains out of the machine at Slow, but the arm at A may be bent. At 154 mm/s in place of Slow, a beer train with its car in front reaches the machine at A in 4 % of the runs, FREIGHT-01 in 2 % (E).
- Cars first, or a locomotive at each end, are not stopped by the dead rails at A. That needs a wrong point and a wrong record together; the fallback of 2.5 needs guard beams there.
- **Does it fit?** Between the hatch walls TD reads 5.2 m (17 ft) from the map, TA 5.9 m (19 ft 5 in). TA needs 5.6 m (18 ft 4 in) for 2.00 m at A and 2.20 m at B. So it fits by 0.3 m or not at all: scale drawing first (question 4).
- **All dead sections must be level** (T9). A slope of 1 in 100 cancels the drag assumed here: the car would not stop by itself.
- No room: 0.825 m on each side, 1.65 m (65 in) together. All four cases still work. **It is not a full fallback:** a pushed car always bends the lowered arm and nominally stops 21 cm before the machine, but in the worst case it reaches it. So with 0.825 m guard beams are needed at A too (not designed; zone controller A has no free pin left since the lift's beam "opening empty"), or T9 must show a run-on of 0.2 m (8 in) at most.
- With a 3 s keep-alive and 1.65 m a pushed car reaches the machine. Such locomotives stay barred.

### 5.2 Every train running at B when it should not

B not released (plates, an arm or a beer train in the way), signal and program both wrong. Simulated with the document's model, 40,000 runs for each line and each side: speed 103 mm/s ±30 %, run-on 9 to 300 mm, all track dead 0.15 to 0.25 s after the guard beam (E). Side 1 and side 2 agree within 5 mm.

| Train | Dead rails alone: nominal, before the arm | Dead rails alone: runs that end before the arm; worst | With guard beams: nominal | With guard beams: worst |
|---|---|---|---|---|
| Beer train, locomotive leads | 0.35 m | 100 %; 0.10 m before | 0.35 m | 0.11 m before |
| Beer train, car leads | 0.10 m | 90 %; 0.15 m past | 0.35 m | 0.09 m before |
| **FREIGHT-01, 645 and 688 in front, 6 or 20 cars** | **0.16 m** | **97 %; 0.09 m past** | **0.35 m** | **0.09 m before** |
| FREIGHT-01, locomotive at each end | not proven to stop | 1.5 m past, if the rear one pushes on | 0.35 m | 0.09 m before |
| FREIGHT-01, 6 cars first | 1.25 m past | none; through the machine | 0.33 m | 0.08 m before |
| FREIGHT-01, 20 cars first | 4.5 m past | none; through the machine | 0.31 m | **0.05 m (2 in) before** |

- **"Past the arm" is not yet the machine.** The machine begins 0.36 m (14 in) further in. On dead rails alone the worst FREIGHT-01 with its locomotives in front ends 0.27 m (11 in) before it, the worst pushed beer car 0.21 m (8 in).
- **As safe as before, and better:** the old design had the dead rails only, and only for FREIGHT-01 clockwise. That figure is unchanged, holds now from both sides, and a second wired stop is added.
- **Condition: Slow, and Slow is kept by the program only.** At 154 mm/s in place of Slow the nominal stop with guard beams is still 0.28 m before the arm. 91 to 94 % of the runs end before the arm. The worst one bends it and ends 0.02 m before the machine (20 cars first), 0.07 m with the locomotives in front (E). No run reaches the machine.
- **Cars between the plates while the locomotives are already beyond the dead rails:** until now only the machine protected, as it stops within 5 mm outside the car's outline (lift design 4.1). With the guard beams the train stops too, because a passing long train blocks one of them.
- **Lit passenger cars, found now:** a lit car that collects current at both ends joins live and dead rail over its 297 mm (11.7 in). A row of such cars may keep the rails at B live under the whole train, and PASS-01 would run on. The guard beams stop it, because they cut all track. For every other dead section the condition is: each lit car collects from one truck only (E), test T15.
- A 3 s keep-alive adds 0.26 m: such locomotives stay barred.

**The circuit**

```
SR-T  channel 1   ... K-V2.1 - [ K-GB1.1 - K-GB2.1 | or | K-GR1.1 ] - EST.1 ...
      channel 2   ... K-V2.2 - [ K-GB1.2 - K-GB2.2 | or | K-GR2.1 ] - EST.2 ...

K-GB1, K-GB2   24 V loop supply, each pulled in while its guard beam sees light
K-GR1, K-GR2   12 V, coils beside K-R1 and K-R2 on clear lines 1 and 2 of B: pulled in = B released
node D16       rest contacts of K-GB1 and K-GB2 side by side: "a guard beam is blocked"
D31, D4        rest contacts of K-GR1 and K-GR2 in series with those of K-R1 and K-R2
```

- Four relays G7SA-3A1B (a type already in the stop design) and two light barriers, 24 V, output on while they see light (the kind already asked for at the wall lift). None is chosen or bought.
- **Broken wire, dead lamp, dirt, lost supply = blocked.** With B released nothing happens, but D16 shows it; with B not released all track is off.
- **Stuck "clear" or a welded relay:** with every train, from either side, D16 must change before the near arm beam does. If not: FAULT, B is not released again. One welded relay in the "released" path leaves the other channel to cut.
- **Loads (E):** clear lines of B 174 mA of the 0.25 A fuse; loop supply 0.5 A of 1 A. If the wired latch of the lift design (question 18) comes too, the clear lines need a 0.5 A fuse.
- **What the two wired stops share:** both take "B released" from the same two clear lines. A plate or arm switch that is stuck closed on both lines would defeat both. That was so before for the dead rails; the node tests each switch at every visit.
- **Price:** if node B restarts or an arm is knocked while a train stands in a guard beam, all track goes dead, and a person has to press RESET T. RESET T is refused while the beam is blocked and B is not released. So a **hold button at B** with two contacts must bridge the guard while a person watches the train move out. Not drawn yet (question 11).

### 5.3 What stops a pushed car

- **Coupled:** its locomotive, whose drive locks when the current is gone, whether by dead rails or by the cut of all track.
- **Coupler open:** only its own drag. 54 mm (2.1 in) from Slow, 91 mm (3.6 in) if the train is 30 % too fast, on level track (E). A loose car that passes a guard beam ends 0.30 m (12 in) before the arm (E).
- **Beer car:** also the pair of beams at its mark, by order.

### 5.4 Layers and proofs

**Who stops the train, in this order**

| # | Layer | Kind |
|---|---|---|
| 1 | Signal at the rail cut | program |
| 2 | Arms up and machine clear, else rails dead | **wired** |
| 2a | B only: guard beam blocked while B is not released, all track dead | **wired** |
| 3 | Stop order at the mark; R.O.N.A.L.D.'s own time limit | program |
| 4 | Overrun beam: node cuts the rails | node program, wired relay |
| 5 | "Stop expected" and no mark within **35 s** of the arm beam, or far arm beam reached: node cuts | the same |

- **35 s:** the slowest allowed train needs 26 s pulled and 30 s pushed, proving move included (E). The first version said 25 s and would have cut good trains. At A the 60 s timer usually comes first.
- **A purely wired overrun beam is not possible:** trains the other way must pass it. Still wired: a frozen node, or a machine in the path, kills the rails.

**The node's mode** decides whether layers 4 and 5 exist:

- After every start and after every departure the mode is **"stop expected"**.
- The node reports its mode in every frame. No train is sent to A or B until the reported mode matches the order.
- FREIGHT-01 is sent, from either side, only on a reported "pass". A lost "pass" then holds it at the signal, not on dead rail.

**Proof of direction, before anything else.** The car moves **1 to 14 mm** before the first beam changes, depending on where in the window it stood. Limit: the time from order to first movement of this locomotive (T3), plus 16 mm at its slowest creep.

| Departure | Right | Wrong |
|---|---|---|
| Picture 0111, pulled, towards side 2 | b2 clears | b1 blocks: decoder direction wrong, cut |
| Picture 0111, pushed, towards side 1 | b1 blocks | b2 clears: cut |
| Picture 1110, pulled, towards side 1 | b3 clears | b4 blocks: cut |
| Picture 1110, pushed, towards side 2 | b4 blocks | b3 clears: cut |
| Any | | nothing: not moving. Free-end pair unchanged and the joint opens: **car lost** |

- A wrong move ends after some mm, 10 cm (4 in) before the arms.
- The picture shows the side of the locomotive, the first move its direction setting: a train or car placed the wrong way round is found.

**Start with a train inside the section** (every run starts with the beer train at A; also after a power cut or a node start). The node has not seen the beams change, so it has no history.

| What the node sees | What happens |
|---|---|
| Picture 0111 or 1110 and the car's own tag | Proving move, at creep, overrun cut off for at most 25 s: towards the locomotive until the inner beam of the free pair clears, back until the outer beam blocks, forward until it clears; stop as usual. Both beams of the pair are then seen both ways, about 8 s (E). Then CS is allowed |
| Any other picture that shows a locomotive | No CS. The train leaves, pulled, at creep; one lap, either way; enters again |
| 0110, or all clear with the detector occupied | A person |
| Node stayed alive, rails were dead, no beam changed | History is kept; nothing to prove |
| Node stayed alive, a beam changed while the rails were dead | As after a node start: somebody moved the train |

- The joint pair and the arm beams are not proven by this move. They are proven at the first departure. An operator starts every run and looks at the train: that covers the first loading.
- After a power cut at B the loop stands anyway until RESET B.

**Other faults**

| Fault | What happens | Found by |
|---|---|---|
| Coupler opens while pushing | car rolls on at most 54 mm (2.1 in) from Slow, level track (E) | joint beams open: no permission |
| Coupler opens, locomotive leaves | car stays; next train held | first move; detector or beams still blocked |
| Can falls on the way | all trains stop, but only at B | can beam dark at arrival. **Weak** |
| Can falls at A or B | catch tray, or on the rails | only if it blocks a beam. **Weak** |

**Train driven by hand:** it stops at the signal; the program drives the last metre.

## 6. Before "car in position" (CS)

All must hold first. After that, loss of 3, 4 or 8 drops CS (5 and 6 then change normally):

1. "Stop expected" set, machine clear, arms proven up at arrival.
2. All beams seen clear with the section empty, then changed in the right order: near arm beam clear after the first deck beam blocked, first tag as recorded. **Or** the proving move of section 5, for a train that stood inside at the start.
3. The ordered car's own tag is read now, **and its recorded length is the length the posts are set for.**
4. Picture 0111 or 1110, as recorded for this train.
5. Near and far arm beams clear: the whole train is inside.
6. B: can beam blocked. A: the lift's "can on train" beam sees nothing. It is wired to the track lift's board, so R.O.N.A.L.D. checks it before GO.
7. Speed 0 sent; pushed: stop beam proven by the short move. Picture unchanged for 0.5 s.
8. Rails dead (relays at rest, tap 2 dark), picture unchanged for 0.5 s more.

Rows name the beams for a train with its locomotive on side 2; for side 1 read b3 for b2 and b4 for b1.

| Broken part | Reads as | Result |
|---|---|---|
| Wire cut, sender dead, dirt, no 5 V, node in reset | blocked | never "outer clear": no CS |
| Receiver stuck, or stray light | clear | found in the dark slot of every scan: FAULT |
| **Pushed: stop beam b2 goes "blocked" by a fault or a hand,** last 30 mm | the car has arrived | train stops up to 30 mm short, picture and tag look right. **Found by the proving move:** b2 does not clear, or the car creeps on to the real edge |
| **Pulled: inner beam dies after the nose has passed it,** and the car also overruns | in place | **weak, needs two faults in the same arrival:** overrun of up to 30 mm not seen. Found at the next departure: b2 does not clear |
| Inner beam dies while the car stands | blocked, looks right | position was right; found at departure |
| "Can on train" beam, wire cut | nothing there | found at this loading: the can does not appear, train held |
| Post knocked a few mm | wrong place | **weak**: monthly check |

**Dirt, early:** a test at reduced light once per run (T4).

## 7. Electronics

With the arms, node A has 1 free pin and node B 2; one more pair wired as today needs 4. So four beams share the pins of two:

| Pin | Today | New |
|---|---|---|
| D25, D26 | beam 1, beam 2 on | beam number, to a decoder 74HC238 (UNVERIFIED, sheet not opened) |
| D10 | 38 kHz to all | 38 kHz to the decoder's enable input; low = all dark |
| D34 | receiver 1 | receivers **b1 and b4** |
| D35 | receiver 2 | receivers **b2 and b3** |
| **B only:** D27; D36 | beam 3 | third decoder input; receiver of the can beam |
| **A:** D27, D36 | arms (timer; bypass hut line) | unchanged. The decoder's third input is strapped to 0 V |
| **B only:** D16 | free | "a guard beam is blocked" (5.2) |

- **Directions:** b1 and b3 shine one way, b2 and b4 the other. So neighbours shine against each other, and so do the two beams of one line.
- One beam is lit at a time, 2 ms each. The other line must stay "blocked", else FAULT. Light of b1 that strays into receiver b3, over the empty deck, shows on the other line and is caught.
- A dark slot ends every scan of about 10 ms (12 ms at B).
- **New pins for these beams: 0.** The guard beams take D16 at B. Free afterwards: A 1, B 1. The one at A has since gone to the beam "opening empty" of the lift (waiting-with-can.md 10.1).
- Two receivers can share a line (T4). Add 22 kilohm to 5 V on each line, so a cut wire reads "blocked", and pull-downs on D10, D25 and D26, at B also on D27.
- New per place: 1 decoder, 2 senders, 2 receivers, 2 transistors (hut types).
- "Stop expected" and "pass" need one more rail address per place.

| Wire, 1 m (3 ft), 5 V, 20 mA | Size | Connector |
|---|---|---|
| b1 to b4: 5 V, 0 V, 4 senders, 2 receiver lines | 8 x 0.20 mm² (24 AWG) | boxed 2 x 4 header, as today |
| Can beam, B only | 4 x 0.20 mm² (24 AWG) | own coded plug, type open |

| Wire for the guard beams, B only (E) | Voltage, current | Size | Length |
|---|---|---|---|
| W102, loop supply to B | 24 V, 0.15 A | 2 x 0.33 mm² (22 AWG) | 4 to 8 m (13 to 26 ft) |
| W103a, W103b, channels 1 and 2 of SR-T to B and back | 24 V, 0.05 A | two leads, each 2 x 0.33 mm² (22 AWG) | the same |
| W104, one for each guard beam | 24 V, 60 mA | 4 x 0.20 mm² (24 AWG) | 1 m (3 ft) |
| W105, K-GB rest contacts to D16 | 5 V, 0.5 mA | 2 x 0.20 mm² (24 AWG) | 1 m (3 ft) |

## 8. Changes in the other designs

The exact text for the lift, arms and stop designs is in `changes.md`. In short:

| Where | Change |
|---|---|
| Lift design | pins, beam places and height, "can on train" height, K-H rules, 5.1 and 5.2, 2.00 m at A |
| Unloader and track lift | openings for the light at 10 mm above the rail, 104.5 and 120.5 mm from the centre, both sides |
| Arms design | beams at 10 mm, with a tab on the blade that covers them; raise by time; 38 s limit in both arrivals |
| Stop design | the guard in both channels of SR-T; a stop deletes the mode and a proving move; what the node may still trust after a stop |
| Signals | a train leaves A or B, towards either side, only if the next signal on that side shows proceed |
| Lift design, arms design, stop design | B: guard beams and four relays; "FREIGHT-01 never pushed" and the last line of arms section 7 replaced |

## 9. Bench tests

Only after the emergency stop is finished and the power ban lifted. **T5, T9, T10, T14 and T16 are done from both sides, before the first delivery.** Neither direction is released before the other.

| No. | Test | Pass |
|---|---|---|
| T1 | Measure cars, couplers, locomotive nose to last pickup | car lengths within 1 mm; posts set from T1 and T2 |
| T2 | Each vehicle pushed by hand past a beam at 10 mm, 20 passes, coupler swung fully to each side | one edge in, one out; no gap at couplers or under the locomotive; **sensed edge within 1 mm of the coupler face**, else the posts follow the sensed length |
| T3 | Each locomotive, both ways, loaded and empty: slowest steady speed; time from order to first movement; braking from 50 to 15 mm/s | 10 to 20 mm/s, no stalls in 20 runs; slows at 30 mm/s² or more |
| T4 | Beams: neighbours, sunlight, shiny car, empty deck (b1 into b3), dust, cut wires, two receivers on one line | right 1,000 times; every fault "blocked" or FAULT |
| T5 | 50 **whole arrivals** for each case, from the arm beam; delay on a scope | all within ±8 mm; none above creep at the stop beam; then correct the model |
| T6 | Overrun at three speeds, network unplugged | rails dead within 50 ms |
| T7 | Machine force on standing car | under 2 mm |
| T8 | Direction bit reversed; coupler left open; train turned round; locomotive without car; car of another length | refused, no CS; direction found before 20 mm (0.8 in) of travel |
| T9 | Onto dead rails at Slow, 20 times **from each side**: beer car first, **coupled and uncoupled**; FREIGHT-01 with 645 and 688 in front, 6 cars, later 20; run-on of each; slope of the section | coupled, and FREIGHT-01: 3 cm or more before the arm. Uncoupled: machine path not reached. Section level |
| T10 | Car pushed through the bypass turnout and the bend, both ways round, 100 times empty and 100 times with a can of full weight | no derailment, can stays |
| T11 | Reader range along the track, full can, metal near | 30 mm at most |
| T12 | Pushed arrival, b2 covered by hand in the last 30 mm, 20 times | no CS, or CS only at the true edge |
| T13 | Node and power switched off and on with the train at the mark, 5 mm off, 30 mm off, and moved by hand | the table "Start with a train inside" is followed each time |
| T14 | FREIGHT-01 offered to B from each side with a wrong record, and with its first tag missing | signal stays at stop, 20 of 20 |
| T15 | PASS-01's lit cars over the cut, rails dead, from each side | the dead rails stay dead behind the locomotive; train stops before the arm |
| T16 | Guard beams, B not released, dummy plates: every train at Slow **from each side**, locomotives first, cars first, a locomotive at each end, one loose car, 20 times each. Then each wire cut, one beam held "light", one relay bridged | all track dead within 0.25 s; front 3 cm or more before the arm; every fault gives "blocked" or FAULT at the next train |

## 10. Questions for the owners

| # | Question | Recommendation |
|---|---|---|
| 1 | May a beer train go straight back between A and B in place of a whole lap? | **Yes, both ways,** after its reverse test; loaded only after T10 with a full can |
| 2 | Four beams at each place from the start? | **Yes** |
| 3 | Which beer car? One type for all beer trains, as the posts fit one length | **One type.** Plan with the 60 ft bulkhead car on the host's list; the posts can still be set for a 53 ft car |
| 4 | Dead rails at A 2.00 m, 1.00 m on each side, instead of 1.65 m? | **Yes,** as a car may lead from either side. Scale drawing first; decide before track is laid. If it does not fit: 0.825 m on each side **with guard beams at A**, as a pushed car can otherwise reach the machine (5.1) |
| 5 | May the node cut the rails by itself at an overrun? | **Yes.** Cut only; only RELEASE gives power back |
| 6 | Deliver both ways round from the first day? | **Yes.** Sensors, signals and dead rails are equal on both sides; T5, T9 and T10 are done both ways before the first delivery |
| 7 | For the designer of the machines: what stop error do cart, plates and wall lift accept? Room for the light openings? | Plan with ±8 mm; ask whether ±11 mm does harm |
| 8 | May four beams share two receiver lines, with one light at a time? | **Yes, at A and B only**; it changes the one-pin-per-beam rule |
| 9 | FREIGHT-01 passes B in both directions with its locomotives in front and turns when it changes direction. This needs the triangle, its tail N1 and one self-reversing output in Phase 1, and the turn-back leg in Phase 2 (TD questions 2 and 3). Agreed? | **Yes.** Two wired stops at B, with 6 and with 20 cars. If the triangle does not come in Phase 1: one locomotive at each end, with guard beams at A and B |
| 10 | May the arms at A start to rise 8.5 s before the train reaches the signal, by its measured speed? **Replaced by question 8 of the arms design:** 20 s before the train needs the signal, with a timer that counts live rails | **Yes to the new form.** For the old one: otherwise a pushed arrival fits only within 6 % of the table speed and a pulled one within 13 % |
| 11 | Guard beams at B, wired into the cut of all track, with a hold button at B for the way out? | **Yes, from the first day.** They protect against every train from both sides and make a wrong record harmless. Price: four relays, two beams, and a person after each trip |
| 12 | Lit passenger cars that collect current from one truck only? | **Yes,** before PASS-01 is bought or lit |

## 11. Faults found and fixed

A checker read the first version: 4 major and 11 minor faults. The table shows what the second version did. I checked each against the sums, the lift design, the arms design and the rolling stock list. Ten are accepted as they stand, five in part (2, 3, 5, 11 and 15). None is rejected outright. "Fixed" means on paper.

| # | Fault | Result |
|---|---|---|
| 1 | Major. Posts set for a 200 mm car; the only flat car on the list is about 225 mm | **Accepted.** Confirmed in the model: 10 mm past or 15 mm short, with a picture that looks right. Posts follow the sensed length; the car's length is in the tag record and checked before CS |
| 2 | Major. The model started every stop at creep; a timed creep point misses it | **Accepted, one part of the fix changed.** The old rule run through the whole arrival: 27 % and 21 % too fast, 17 % and 13 % overrun. Pulled: speed measured, as proposed. Pushed: creep from b3 would take 3.5 s more than the rule chosen (30 mm/s from b3, creep when the near arm beam clears), and with the proving move of fault 3 it would miss the 38 s at A |
| 3 | Major. In pushed cases the stop is triggered by a beam going "blocked", which is how every fault looks | **Accepted, one part rejected.** The proving move is in. The time window from b3 is not: the train slows inside that stretch and its true creep speed is unknown, so the expected time of the edge varies by a factor of two, too coarse for a 30 mm error. "The same fault hides an overrun when pulled" is right, but it takes two faults in one arrival; it stands in the table as weak |
| 4 | Major. A locomotive alone, or a turned train, makes the right picture | **Accepted.** "Can on train" beam 30 to 50 mm above the rail; order of arm beam and deck beam; first tag. That beam ends at the lift's board, so it stops GO, not CS |
| 5 | No rule for a start with a train inside; read literally, the first loading was forbidden | **Accepted, move corrected.** 12 mm out and back does not show both beams both ways; the move goes out past the inner beam, back past the outer one and forward again |
| 6 | A missed tag gave no stop | Accepted. The beam stops, the tag permits |
| 7 | Limits of 25 s and 38 s inside the speed spread | Accepted. 35 s; slowest speeds stated; a raise by time proposed |
| 8 | Beam at 11 mm sees only part of the coupler; edge place not tested | Accepted. 10 mm, T2 extended, picture table UNVERIFIED until then |
| 9 | Beams on one receiver line shone the same way | Accepted. b1 with b4, b2 with b3 |
| 10 | D27 used twice at A | Accepted. B only |
| 11 | A 3 mm push by the machine drops CS | **Accepted, first fix rejected.** It is worse than stated: counted at both ends of the window, 11 % of visits at 3 mm. Watching only the outer beam does not help: in a pulled arrival it is the beam the car has just passed, and most of the changes happen there. Taken instead: pairs at ±8 mm and a wait of 0.1 s. 1.6 % remain at 3 mm |
| 12 | Proving move is 1 to 12 mm, not 6; 2 s too short; 1110 missing | Accepted. 1 to 14 mm with the wider pairs; limit from T3; mirrored rows added |
| 13 | Mode after a reset not said, not checked | Accepted. "Stop expected" by default, reported in every frame |
| 14 | FREIGHT-01 cannot run counter-clockwise in Phase 1, and nobody says so | Accepted then, and **replaced in the third version:** the train passes B from either side, with its locomotives in front, and turns to change direction (section 2) |
| 15 | Run-on of an uncoupled car not added to the dead-rail sum; level track not stated | **Accepted, sum corrected.** The two distances do not simply add: both begin when the rails die, so the car probably ends 4 mm further, not 54. The full sum is kept as the bound. Level track is now a condition |

**Found while correcting (second version):** the arms' 60 s timer, not the stopping, is now the tightest limit for a pushed arrival at A. And the outer beam at B sits 1.5 mm from the end of the unloader's cover with the 225 mm car.

## 12. What the third version changed

- **Out:** the word for a preferred facing or direction; the advice to run clockwise first; the ban on FREIGHT-01 running counter-clockwise in Phase 1; the rule that a loaded car is always pulled.
- **In:** turning before a change of direction, with the two locomotives in front; guard beams at B, wired; the first tag before B; simulated stops of every train from both sides; 2.00 m at A.
- **Kept:** beams, pictures, creep, accuracy, proving move, pins, wires, faults. The model gives the same stop figures as before.
- **Price:** a pulled arrival at A takes 33 s, not 31 s, because of the longer dead rail on side 1. No time is left there for a correction.
- **New weak points:** lit passenger cars at every dead section; a node restart under a passing train now stops all track (5.2).

**Not checked:** the light barrier type and its answer time; free contacts and the sheet of the four relays; the readers ahead of B; the weights and the grip of 645 and 688, places taken from the map (its scale is right to about 2 %, the curves to 15 %), all lengths, the coupler height, the decoder sheet, and whether the "can on train" beam fits between the parts of the track lift.
