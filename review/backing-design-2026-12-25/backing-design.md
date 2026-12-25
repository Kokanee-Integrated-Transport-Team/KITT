# Trains backing into loading (A) and unloading (B): how the sensors work

2026-12-25, second version. Proposed, paper only. (E) = estimate; nothing is measured. UNVERIFIED = not proven, test in section 9. Sums: `stop_model.py`. A checker found 15 faults in the first version; section 11 says what became of each. Changes for the other designs, ready to merge: `changes.md`.

## 1. The answer in ten lines

1. No beer train ever **has** to back in or out, in any phase, while it runs clockwise. Locomotive first, it reaches A, B and A again.
2. Backing is a choice. B straight back to A is 3.1 m (10 ft), round the loop 11.3 m (37 ft). It saves 50 to 70 s per can (E), but only when the next order waits.
3. Counter-clockwise running forces it: no train can be turned in Phase 1, so the car then leads.
4. Four ways to arrive leave only **two standing pictures**: locomotive on one or the other side of the car.
5. Two beams per place serve only one facing. **Fit four, a pair at each end of the car:** that covers all four cases.
6. The stop is taken from the end of the **car**, not the locomotive. Coupler slack then almost drops out. The posts are set for one car length.
7. At a creep of 15 mm/s (0.6 in/s) 99 % of stops lie between 6 mm short and 4 mm past the mark (E). This holds only if the creep starts early enough: the node measures the speed of each run (section 4).
8. The second beam of the pair is the overrun beam: the node itself cuts the rails.
9. The beams show **where** something stands, not **what**. Two more proofs say what: the car's own tag, and a beam above the deck.
10. No new pins are needed. Dead rails at A should grow by 0.18 m (7 in) on the side towards B.

**Advice:** build the sensors for all four cases now, but run clockwise and forward first. Allow backing later, empty, after a reverse test.

## 2. When does a train back?

Side 1 = where a clockwise train comes from (at A the hatch 1 side, at B the A side). Side 2 = the other. **Normal facing** = locomotive at the clockwise end.

| Move | Leads at the machine | Needed? | Avoided by |
|---|---|---|---|
| B straight back to A, empty | car, into A from side 2 | no; saves time | the loop |
| Beer train counter-clockwise, normal facing | car, at A and B | only if that direction must be used | running clockwise |
| **FREIGHT-01 counter-clockwise, normal facing** | the box cars, at B | **not allowed: it is never pushed through B** | see below |

**Turning** (checked on the map's track plan): impossible in Phase 1, except by hand. Possible from Phase 2 by the straight side of the triangle (drawn, not used), in Phase 3 also by the wye, but only from clockwise to counter-clockwise. Turning back needs one reversing move there, not at A or B.

**Consequence for FREIGHT-01, said plainly:** B is on the only main track. So in Phase 1 FREIGHT-01 **cannot run counter-clockwise round the loop at all**, unless it is turned by hand. This touches the rule that every part must be usable in either direction. The track, signals and sensors do allow both directions; the train does not. Question 9.

- **Why not pushed:** its box cars would stand in the unloader before its locomotives reach dead rail. Dead rail for that would be about 2 m (6.5 ft) on each side with 6 cars, over 5 m (16 ft) with 20 (E); the room does not have it.
- **Who enforces it:** R.O.N.A.L.D. refuses a route through B for every train that is recorded with cars leading, except the beer train. This is program, not wire. PASS-01 falls under the same rule. Pulled, its sum is that of two locomotives, 0.56 m (E); it is checked again when the train is chosen.

**Time from B to A (E):** 116 s forward round the loop; 45 s backing at Slow (103 mm/s), 66 s at 55 mm/s through the bend. Backing passes no wall hatch, but pushes the car through the bypass turnout.

**Rule:** a loaded car is always pulled, except for corrections and proving moves of some mm.

## 3. Sensors along the track

0 = lift centre = centre of the can and of the car. Locomotive 241 mm (9.5 in) over couplers (E).

**The car.** The only flat car on the host's list is the 60 ft bulkhead car, about 225 mm (8.9 in) over couplers (E). A 53 ft car would be 200 mm (7.9 in). The posts sit at **half the sensed car length, minus and plus 8 mm**, on slides, and are set after T1 and T2.

| Sensor | Car 225, mm (in) | Car 200, mm (in) | Height above the rail | Job |
|---|---|---|---|---|
| b1, b2 | -120.5, -104.5 (-4.7, -4.1) | -108, -92 (-4.3, -3.6) | 10 mm (0.39 in) | free end, normal facing |
| b3, b4 | +104.5, +120.5 (4.1, 4.7) | +92, +108 (3.6, 4.3) | 10 mm | free end, turned; else "coupled", and speed measurement |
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

Numbers = mm still to go, car 225, at A (E). At B add 30 to the arm beam figures. Car 200: see `stop_model.py`.

| Case | Order of events |
|---|---|
| **1. From side 1, locomotive leading** (normal, pulled) | near arm beam 804; b1 474; b2 458; near arm beam clear 338; b3 249; b4 and locomotive tag 233; car tag from 30; **b1 clears at 8: stop** |
| **2. From side 2, car leading** (normal, pushed; also B back to A) | near arm beam 563; b4 233; b3 217; near arm beam clear 97; car tag from 30; **b2 blocks at 8: stop** |
| **3. From side 2, locomotive leading** (turned) | mirror of 1: b4 clears at 8 |
| **4. From side 1, car leading** (turned) | mirror of 2: b3 blocks at 8 |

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

- Forward only: one more lap, one more try, then a person.
- Reverse allowed: two at B, then FAULT and a person.
- At A one, and only if it starts within 31 s of the raise. After a pulled arrival at table speed (31 s) that is just possible; a slower train goes to a timer run-out and a person.

**Time at A.** The arms design allows 38 s from the raise to "car in place" (E):

| Arrival at A, car 225 | At table speed | 10 % slow | 30 % slow | Slowest speed that meets 38 s |
|---|---|---|---|---|
| Pulled, raise 1 m before the signal, as today | 31 s | 35 s | 44 s | 82 % |
| Pushed, with the proving move | 35 s | 39 s | 51 s | **94 %** |
| Pulled, raise 8.5 s before the signal at the measured speed | 30 s | 32 s | 39 s | 72 % |
| Pushed, the same | 34 s | 37 s | 46 s | **88 %** |

So: start the raise by time, not by distance. R.O.N.A.L.D. measures the train in the block before A and holds it at the signal, arms down, if it is slower than the table's limit.

## 5. Safety when the car comes first

Dead rails stop the locomotive, not the car in front of it. **Where the car's front stops** (E; train 0.44 to 0.47 m, run-on 0.05 m, car coupled):

| Dead rails, from lift centre to cut | To the arm | Coupler open, worst sum | To the machine |
|---|---|---|---|
| A, 0.825 m (today's 1.65 m, if centred) | **12 to 14 cm past it** | 17 to 20 cm past it | 21 to 24 cm before |
| **A, 1.00 m (39 in)** | 3 to 6 cm before | 2 cm past to 0.5 cm before | 39 to 41 cm before |
| A, 1.06 m (42 in) | 9 to 12 cm before | 4 to 7 cm before | 45 to 47 cm before |
| B, 1.10 m (43 in; the proposed 2.20 m) | 10 to 13 cm before | 5 to 8 cm before | 46 to 49 cm before |

- **Coupler open:** the car rolls at most 54 mm alone from Slow on **level** track. It starts to roll when the rails die, as the locomotive does, so it probably ends only some 4 mm further than a coupled car. "Worst sum" is the bound: the full 50 mm first, then the full 54 mm.
- **A: 1.00 m on side 2, 0.83 m on side 1, together 1.83 m (72 in).** An uncoupled pushed car may then touch the lowered arm, which bends aside; the machine is still 33 cm or more away. With 1.06 m (together 1.89 m, 74 in) it does not touch. If trains turned at the triangle or wye shall load there: 2.00 m.
- **All dead sections must be level** (T9). A slope of 1 in 100 cancels the drag assumed here: the car would not stop by itself.
- No room: keep 1.65 m. A pushed car then bends a lowered arm aside, but stops before the machine.
- With a 3 s keep-alive and 1.65 m a pushed car reaches the machine. Such locomotives stay barred.

**Who stops the train, in this order**

| # | Layer | Kind |
|---|---|---|
| 1 | Signal at the rail cut | program |
| 2 | Arms up and machine clear, else rails dead | **wired** |
| 3 | Stop order at the mark; R.O.N.A.L.D.'s own time limit | program |
| 4 | Overrun beam: node cuts the rails | node program, wired relay |
| 5 | "Stop expected" and no mark within **35 s** of the arm beam, or far arm beam reached: node cuts | the same |

- **35 s:** the slowest allowed train needs 26 s pulled and 30 s pushed, proving move included (E). The first version said 25 s and would have cut good trains. At A the 60 s timer usually comes first.
- **A purely wired overrun beam is not possible:** trains the other way must pass it. Still wired: a frozen node, or a machine in the path, kills the rails.

**The node's mode** decides whether layers 4 and 5 exist:

- After every start and after every departure the mode is **"stop expected"**.
- The node reports its mode in every frame. No train is sent to A or B until the reported mode matches the order.
- FREIGHT-01 is sent only on a reported "pass". A lost "pass" then holds it at the signal, not on dead rail.

**Proof of direction, before anything else.** The car moves **1 to 14 mm** before the first beam changes, depending on where in the window it stood. Limit: the time from order to first movement of this locomotive (T3), plus 16 mm at its slowest creep.

| Departure | Right | Wrong |
|---|---|---|
| Picture 0111, pulled, clockwise | b2 clears | b1 blocks: decoder direction wrong, cut |
| Picture 0111, pushed, towards side 1 | b1 blocks | b2 clears: cut |
| Picture 1110, pulled, counter-clockwise | b3 clears | b4 blocks: cut |
| Picture 1110, pushed, towards side 2 | b4 blocks | b3 clears: cut |
| Any | | nothing: not moving. Free-end pair unchanged and the joint opens: **car lost** |

- A wrong move ends after some mm, 10 cm (4 in) before the arms.
- The picture shows the side of the locomotive, the first move its direction setting: a train or car placed the wrong way round is found.

**Start with a train inside the section** (every run starts with the beer train at A; also after a power cut or a node start). The node has not seen the beams change, so it has no history.

| What the node sees | What happens |
|---|---|
| Picture 0111 or 1110 and the car's own tag | Proving move, at creep, overrun cut off for at most 25 s: towards the locomotive until the inner beam of the free pair clears, back until the outer beam blocks, forward until it clears; stop as usual. Both beams of the pair are then seen both ways, about 8 s (E). Then CS is allowed |
| Any other picture that shows a locomotive | No CS. The train leaves, pulled, at creep; one lap; enters again |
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

- **Directions:** b1 and b3 shine one way, b2 and b4 the other. So neighbours shine against each other, and so do the two beams of one line.
- One beam is lit at a time, 2 ms each. The other line must stay "blocked", else FAULT. Light of b1 that strays into receiver b3, over the empty deck, shows on the other line and is caught.
- A dark slot ends every scan of about 10 ms (12 ms at B).
- **New pins: 0. Free afterwards: A 1, B 2.**
- Two receivers can share a line (T4). Add 22 kilohm to 5 V on each line, so a cut wire reads "blocked", and pull-downs on D10, D25 and D26, at B also on D27.
- New per place: 1 decoder, 2 senders, 2 receivers, 2 transistors (hut types).
- "Stop expected" and "pass" need one more rail address per place.

| Wire, 1 m (3 ft), 5 V, 20 mA | Size | Connector |
|---|---|---|
| b1 to b4: 5 V, 0 V, 4 senders, 2 receiver lines | 8 x 0.20 mm² (24 AWG) | boxed 2 x 4 header, as today |
| Can beam, B only | 4 x 0.20 mm² (24 AWG) | own coded plug, type open |

## 8. Changes in the other designs

The exact text for the lift, arms and stop designs is in `changes.md`. In short:

| Where | Change |
|---|---|
| Lift design | pins, beam places and height, "can on train" height, K-H rules, 5.1 and 5.2, length at A |
| Unloader and track lift | openings for the light at 10 mm above the rail, 104.5 and 120.5 mm from the centre, both sides |
| Arms design | beams at 10 mm, with a tab on the blade that covers them; raise by time; 38 s limit in both arrivals |
| Stop design | a stop deletes the mode and a proving move; what the node may still trust after a stop |
| Signals | a train may leave B backwards only if the side 2 signal at A shows proceed |

## 9. Bench tests

Only after the emergency stop is finished and the power ban lifted.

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
| T9 | Pushed onto dead rails at Slow, 20 times, **coupled and uncoupled**; run-on of car and locomotive; slope of the section | coupled: 3 cm or more before the arm. Uncoupled: machine path not reached. Section level |
| T10 | Empty car pushed through the bypass turnout and the bend, 100 times | no derailment |
| T11 | Reader range along the track, full can, metal near | 30 mm at most |
| T12 | Pushed arrival, b2 covered by hand in the last 30 mm, 20 times | no CS, or CS only at the true edge |
| T13 | Node and power switched off and on with the train at the mark, 5 mm off, 30 mm off, and moved by hand | the table "Start with a train inside" is followed each time |

## 10. Questions for the owners

| # | Question | Recommendation |
|---|---|---|
| 1 | May a beer train back from B to A? | **Yes, later:** empty, after its reverse test |
| 2 | Four beams at each place from the start? | **Yes** |
| 3 | Which beer car? One type for all beer trains, as the posts fit one length | **One type.** Plan with the 60 ft bulkhead car on the host's list; the posts can still be set for a 53 ft car |
| 4 | Dead rails at A 1.83 m instead of 1.65 m? | **Yes**, 1.89 m if the room allows it; decide before track is laid |
| 5 | May the node cut the rails by itself at an overrun? | **Yes.** Cut only; only RELEASE gives power back |
| 6 | Deliver counter-clockwise too? | **Not as the normal run.** Sensors, signals and dead rails are built for it, so it can be allowed after T5, T9 and T10 |
| 7 | For the designer of the machines: what stop error do cart, plates and wall lift accept? Room for the light openings? | Plan with ±8 mm; ask whether ±11 mm does harm |
| 8 | May four beams share two receiver lines, with one light at a time? | **Yes, at A and B only**; it changes the one-pin-per-beam rule |
| 9 | FREIGHT-01 cannot run counter-clockwise through B in Phase 1. Accept this? | **Yes:** turn it by hand if wanted, until the triangle can turn it. The other way, a bypass at B, needs room that is not there |
| 10 | May the arms at A start to rise 8.5 s before the train reaches the signal, by its measured speed? | **Yes**; otherwise a pushed arrival fits only within 6 % of the table speed |

## 11. Faults found and fixed

A checker read the first version: 4 major and 11 minor faults. I checked each against the sums, the lift design, the arms design and the rolling stock list. Ten are accepted as they stand, five in part (2, 3, 5, 11 and 15). None is rejected outright. "Fixed" means on paper.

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
| 14 | FREIGHT-01 cannot run counter-clockwise in Phase 1, and nobody says so | Accepted. Section 2 and question 9; R.O.N.A.L.D. refuses the route |
| 15 | Run-on of an uncoupled car not added to the dead-rail sum; level track not stated | **Accepted, sum corrected.** The two distances do not simply add: both begin when the rails die, so the car probably ends 4 mm further, not 54. The full sum is kept as the bound. Level track is now a condition |

**Found while correcting:** the arms' 60 s timer, not the stopping, is now the tightest limit for a pushed arrival at A. And the outer beam at B sits 1.5 mm from the end of the unloader's cover with the 225 mm car.

**Not checked:** all lengths, the coupler height, the decoder sheet, and whether the "can on train" beam fits between the parts of the track lift.
