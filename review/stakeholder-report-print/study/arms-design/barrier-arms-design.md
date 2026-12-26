# Barrier arms at the two lifts, Phase 1 (proposed)

2026-12-25, **third version: no train waits for an arm** (section 4; the timing of the second version is replaced). Paper only; nothing is powered, bought or built. (E) = estimate. UNVERIFIED = not proven; T-numbers are tests in section 9. A = fridge lift on the bypass. B = unloader on the single main track. "Lift design" = `lift-design/lift-and-hatch-design.md`; its question 6 advised no arms; the host now wants them. A checker found 11 faults in the first version; section 11 says what became of each; section 12 says what the third version changed. Sums: `arms_timing.py`. Simulation: `sim/`, `sim/result.md`. BD = `backing-design/backing-design.md`.

## 1. The design in ten lines

1. Four arms: one at each end of the dead rails at A and at B.
2. They look and move like a Canadian crossing gate: striped, three red lamps, 6 s up, 10 s down.
3. They stop trains, not cars. So no crossbuck. Blue lamp: train held. Flashing amber lamp at the machine: hands out.
4. The dead rails remain the real barrier. The arm shows it.
5. The arms stand inside the lift design's dead rails. No extra rail cuts.
6. By wire: rails live only if both arms are up **and** the machine is clear. So an arm may be up early: up alone gives no train power.
7. By wire: an arm can move only while the rails are dead.
8. At A the arms rest down and rise 20 s before the beer train needs them. At B and D they rest up and come down only for unloading (question 1).
9. Power cut, stop button or lost proof: the arm stays where it is, rails dead.
10. **A visit takes no longer than without arms:** they are up before the train comes, go down while the machine works, and are up again before it has finished. The first timing cost about 10 s per visit to A and 8 s at B (E).

## 2. Full size against model

| Item | Full size, Canada | 1:87 | We build, and why |
|---|---|---|---|
| Stripes | 406 mm (16 in), red and white, vertical [1] | 4.7 mm | 4.7 mm (0.18 in) |
| Mast to tip | 11.6 m (38 ft) at most [1] | 133 mm | 113 mm (4.4 in); 9.8 m (32 ft) at full size |
| Height when down | 1.1 to 1.4 m (3.5 to 4.5 ft) [1] | 13 to 16 mm | 16 mm (0.63 in) above the rail |
| Arm lamps | three; first 355 to 915 mm from the tip, third at least 2.74 m further, equal spacing [1] | 4 to 10.5; 31.5 mm | 6, 22 and 38 mm from the tip; LEDs 1.6 x 0.8 mm |
| Lamp pattern | tip steady, others alternate [2] | same | same |
| Flash rate | 45 to 65 per minute [1] | same | 55 |
| Lamps before the arm moves | 3 s or more in the old rule [2]; now calculated per crossing [1] | real time | 3 s |
| Down; up | 10 to 15 s; 6 to 12 s [1] | real time | 10 s; 6 s |
| Warning before the train | 20 s or more [1] | | not copied; it warns road users |
| Raised angle | nearly upright [1]; one contact is closed from 83 to 90 degrees, for the flashing lamps [3] | same | 85 degrees |
| Bell | as long as the lamps [1] | | small sounder, off by default: people rest here |
| Mast | 127 mm (5 in) [3] | 1.5 mm | 3 mm plastic; 1.5 mm would break |
| Mechanism | within 650 mm (26 in) of the mast centre [1] | 7.5 mm | dummy box; the servo does not fit |
| Counterweight | steel plates, 380 x 760 mm (15 x 30 in) [3] | 4.4 x 8.8 mm | dummy, under 0.1 g, does no work |
| Bungalow (equipment hut) | no size found | | 34 x 30 x 36 mm, hides the servo |

**What railways put across a track:**

- **Derail:** a lockable device that throws a car off the rail. Trains must stop short of it; a special derail shows a red "D" on yellow [4]. Alberta wants a yellow "DERAIL" sign beside it [5].
- **Blue flag, with a blue light at night:** people are working at the equipment; it must not be moved or coupled to [4].
- **Gates at plant entrances:** a US rule says stop first, and see that the gate is "completely open and secure" [6]. No Canadian text found.

So a crossing arm across a **track** is real parts in an unusual place. The honest version is an industrial loading track: gate, blue lamp, and a sign at each rail cut.

- **Blue says "train held", never "machine running".** To a railway person blue means that people may be at the train. So blue is lit from HOLD until RELEASE while a train stands there and the rails are proven dead. It is an imitation; no worker hangs it.
- **Flashing amber at the machine says "hands out".** It starts with blue, before the machine has its permission, and ends when the permission is off and the machine is proven clear. It covers the machine at the track, not the wall lift below. A dark lamp proves nothing: it may be broken.
- **Label at A and B:** "Blue: train held. Amber flashing: machine moving, hands out. To reach in: press the stop first."
- **Sign at the rail cut:** yellow and upright like a derail sign, but worded "STOP. DEAD RAIL". A real derail stops a pushed or rolling car; dead rails do not (section 7).

## 3. How many arms, and where

| | A | B |
|---|---|---|
| Arms | A-1, A-2 | B-1, B-2 |
| Distance from the can's place | 0.45 m (18 in) | 0.48 m (19 in) |
| Dead rail in front of the arm | 0.55 m (22 in), **if** the section grows from 1.65 to 2.00 m (79 in), as all times in section 4 assume. At 1.65 m only 0.375 m (15 in) | 0.62 m (24 in), **if** the section grows from 1.97 to 2.20 m (87 in) |
| Needed without keep-alive (E) | beer train, locomotive first 0.34 m; car first 0.49 to 0.52 m (BD 5.1) | FREIGHT-01, pulled, 0.56 m |
| Margin (E), UNVERIFIED (T10) | locomotive first 0.21 m (8 in); car first 0.03 to 0.06 m (1.2 to 2.4 in), in the worst case the arm is bent aside (BD 5.1) | 0.06 m (2.4 in) |
| At rest | down, rails dead | up, rails live |

A locomotive with a 3 s keep-alive (stored power) would touch the arm but stop before the machine (E). Such locomotives stay barred until measured.

**Why B rests up:**

- Every train passes B, about every 2 min (E). That uses up the 5,000 tested cycles in a week of running. Resting up: one cycle per can.
- Down by default does not fit any time limit of about a minute: FREIGHT-01 needs about 40 s at Slow (0.103 m/s) with 6 cars, more with 20.
- At B every train is a right train, except while the unloader works.

**Price at B:**

- Two rules change: "down by default" and "60 s".
- The arms are down across the only main track at every unloading. A power cut, a stop or a restart in that time leaves them down. **The loop then stands until a person looks and presses RESET B.** With the lift alone, a RELEASE was enough after a restart.

Until the owners agree, build A first.

**If an arm does not rise:** after 8 s RONALD orders one more try. The raise starts early enough that this second try costs no time either, at A before the train comes. After about 20 s FAULT, and the operator is called.

- **At A** the main track stays open; only loading waits.
- **At B** the loop stands. The screen says: "LOOP STOPPED. Arm B-1 is not up. Look for a hand, a can or a train. Lift the arm, push in the red pin, press RESET B, then release B on the screen." The pinned arm presses its own "up" switch, so trains run again. Unloading stays off until the repair.

## 4. Movement and timing

**The rule (host): no train waits for an arm.** All times are (E), from `arms_timing.py`. Clear point = the last place where a train would have to start braking for a red signal at the rail cut: 1.23 m (4 ft) before it at 154 mm/s, 0.57 m (22 in) at Slow.

### 4.1 The four changes

| | First timing | New timing |
|---|---|---|
| Before a train, at A | raise 8.5 s before the signal: the train sees red and slows, 2 to 4 s lost | **raise 20 s before the clear point.** The signal shows proceed before the train has to look at it: 0 s lost |
| After the stop | 3 s warning after HOLD, then 10 s down | arm lamps flash from the order to creep, at least 3 s before; the arms start down at HOLD. 3 s gained |
| Before the departure | raise only when the machine is clear: 6 to 7 s, and 2 s wait: **8 to 9 s lost at every lift** | **raise 9 s before the earliest moment at which the machine can be clear.** The arms are up when it is: 0 s lost |
| Timer at A | 60 s from the start of the raise | 47 s of live rails (section 5) |

The 2 s wait had no safety purpose of its own. RELEASE still asks for both UP switches, and the relays are still tested one by one (0.5 s at A, 0.8 s at B and D; that test exists without arms too).

### 4.2 Loading at A, second by second

Lift stop 45 s, train pulled. Pushed: the car is in place 2.3 s later, everything after it too. The same from either side.

| First timing, s | New timing, s | Arms, lamps, signal | Train is held by | Machine is held by | Lift design, step |
|---|---|---|---|---|---|
| before | before | down, tip lamp on, red over red | runs far away; rails at A dead | clear, at the bottom, brake | rest |
| 20.3 | **0** | **arm lamps flash, both arms rise** | not yet there; rails dead, signal red | same | 2a |
| 26.3 to 27.3 | 6 to 7 (after a second try 14 to 15) | both proven up; lamps go on flashing | same | same | |
| 28.3 | 16 | RELEASE, relay test | same | S1 and S2 closed, else no RELEASE | 3 |
| 28.8 to 31.3 | 16.5 to 19.5 | rails live, lamps dark, signal red over yellow | | same | 3 |
| | **20** | train passes the clear point at full speed | | same | 4 |
| 30.8 | 28.8 | train enters the section at Slow | | same | 4 |
| 51 | 49 | arm lamps flash again | | same | |
| 54.2 | 52.2 | car in place | speed 0 | same | 5 |
| 54.5 | 52.5 | HOLD, red over red, blue on, amber flashes; **arms start down** | **dead rails; the drive locks by itself; level track** | same | 6 to 9 |
| 67.5 to 68.5 | 62.5 to 63.5 | both down | same | works; brake and wired permission | 10, 11 |
| | **88.2** | **arms rise.** S1 and S2 were both seen open **after HOLD** | dead rails: K-H open, S1 or S2 open | can is on the car; the cart goes down | 12, 13 |
| | 94.2 to 95.2 | both up, lamps flash on | same | cart still on its way down | 13 |
| 99.2 | 97.2 | machine clear, amber off | same, by K-H | bottom, brake | 14 |
| 99.2 to 105.7 | | (first timing: arms rise only now) | same | same | |
| **107.7** | **97.2** | RELEASE, relay test, blue off, lamps dark | leaves | same | 15, 16 |
| | 114.5 | last car off the section | | same | 17 |
| | 117.8 | HOLD, arms down in 10 s | gone | same | 17 |

- **10.5 s sooner at A:** 2 s on the way in, 8.5 s on the way out.
- **With the 30 s stop now assumed for simulations:** arms down at 10.5 to 11.5 after the car is in place, raised from 19.5, up at 25.5 to 26.5, machine clear at 28.5 at the earliest. It fits.
- **Can already waiting below the track (S-WAIT):** the same times. The arms do not depend on the cart.
- **With the shorter lift stop of 20 s:** HOLD 0.5, arms down at 10.5 to 11.5, up again at 16.5 to 18.5, machine clear at 18.5 at the earliest. It fits, but the arms are fully down for less than 2 s. **This stop is now decided** (sum 20.1 s, plan 23 s): machine clear at 19.0 s, arms up at 18.5 s at the latest. They set the shortest possible stop, about 19.6 s.

### 4.3 Unloading at B and at D

| First timing, s | New timing, s | Arms and lamps | Train is held by | Machine is held by | Step |
|---|---|---|---|---|---|
| before | before | **up, rails live:** the arriving train and every passing train meet no arm | signal, guard beams | plates open by spring | 1, 2 |
| 0 | 0 | car in place, speed 0 | speed 0 | same | 3 |
| 0.5 | 0.5 | HOLD, blue on, amber flashes; **arms start down** (first timing: 3 s later) | **dead rails, locked drive, level track** | same | 3 |
| 13.5 to 14.5 | 10.5 to 11.5 | both down | same | plates closed, wired permission | 4 to 7 |
| | **36** (17 with a stop of 26 s) | **arms rise.** S1 and S2 were both seen open **after HOLD** | dead rails: K-H open, both plate switches open | works, or plates opening by spring | 7, 8 |
| | 42 to 43 (23 to 24) | both up, lamps flash on | same | same | 8 |
| 45 | 45 (26) | plates open, permission off, amber off | same, by K-H | spring | 8, 9 |
| **53.5** | **45** (26) | RELEASE, relay test, blue off, lamps dark | leaves | same | 9, 10 |

- **A machine that is ready early:** at B and D an arm on its way down turns round where it is. At A it first reaches "down", because that sets the timer back; the fastest lift stop on paper (20 s) leaves room for it.
- **A loaded train that waits at D** for its order: rails dead, arms up. The arms go down only when the unloader starts, and that costs nothing.
- **The arm reaches past 75 degrees going down in every visit,** and then U1 and U2 must go dark. If one stays lit: FAULT. So a stuck UP switch is still found every time, also when an arm turns round.

### 4.4 Why this is safe

1. **The wires have not changed.** Rails live = both arms up **and** both clear switches closed **and** K-H closed. An arm can move only while both rail relays are at rest. An early arm opens nothing.
2. **The early raise needs a proof.** S1 and S2 must both have been seen open **after HOLD**. Before HOLD does not count: a cart that rises to its waiting place (S-WAIT, decided since) opens S1 once before the train comes. So in those 9 s the rails are kept dead by two clear switches that have just worked, and by K-H.
3. **What is given up, honestly:** in the last seconds the open UP switches no longer add one more gap to the same two lines. In the first 2.5 s after HOLD that gap was always missing too, and without arms it does not exist at all. **While the machine is in the path, any single fault still leaves the rails dead.** Checked with a model of the wires and a program that gives random orders (`check/interlock_result.txt`). One single fault is not covered by wire, early raise or not: an UP switch stuck closed lets the rails go live with that arm down, if the program misses it (section 7).
4. **The arm never was what stops a train.** It bends when hit. Dead rails stop the locomotive; the guard beams at B stop everything else.
5. **The arm must not promise too much.** While it is raised over dead rails, its red lamps flash, the signal is red over red, blue stays on until RELEASE and amber until the machine is proven clear. Lamps dark and signal red over yellow come only with live rails.
6. **Fingers:** the forces and the shield are the same (section 6). The arms already moved while the machine works. The arm stands 0.45 m (18 in) from the lift centre.
7. **If the forecast is wrong,** the train meets a red signal, as before. The forecast decides about time, never about safety.

### 4.5 The cases

| Case | What the arms do | Time lost |
|---|---|---|
| Arrival at A, pulled or pushed, from either side | up 13 s before RELEASE. Rails live per arrival: 36 s pulled, 38 s pushed, 99 % under 42 s with the speed ±10 % | 0 |
| Straight back from B to A (3.1 m, 10 ft) | the raise is ordered while the train still stands at B | 0 |
| Arrival at B or D; any passing train | up at rest | 0 |
| Departure from A, B or D | up before the machine is clear | 0 |
| **Second train right behind the first, at B or D** | up all the time in between | 0 |
| **Second beer train right behind the first, at A** | the arms must go down once in between, because only that sets the timer back. Signal clear again 21 to 25 s after the first train has left the section, without arms 5 to 7 s | **up to 17 s,** if it comes that close |
| Late train | arms wait up, rails dead, timer at zero. RELEASE follows the real train, not the plan | 0 |
| Train that does not come | plan withdrawn, or the train has stood for 5 min without a route: arms down. New raise with the new forecast | 0 for the others |
| Train stalls after RELEASE | HOLD by program if the route is not used; wired at 44.5 s of live rails | a person, after a run-out |
| Early machine | see 4.3 | 0 |
| Empty train that leaves A because it is in the way | the dispatcher's own rule sends it off after another train has stood for 60 or 180 s: raise 9 s before that | 0 |
| **Train that leaves a closed section without a plan** (empty, from A) | rise only then | **7 s; up to 17 s** if the arms are still going down |
| Arm needs a second try | still in time | 0 |
| Machine slower than planned | arms wait up; after 15 s they go down again and the operator is called | FAULT |
| Stop button, hatch, power cut | arms stay where they are; nothing moves on RESET | a person, as before |

**Not caused by the arms:** the slow, exact arrival (50, 30 and 15 mm/s, BD section 4) takes 12 to 15 s longer than the smooth braking on the map page. The older figure "18 to 20 s per lift stop for the arms" was 8 s for the arms plus 10 to 12 s for this. The first part is gone, the second is not, and it is in no simulated time yet.

**Slowest train allowed at A:** 72 % of its speed table pulled, 82 % pushed (before: 78 % and 88 %). A slower one is held at the signal of the block before.

**A beer train driven by hand** stops at the signal. The arms rise when its route is asked for; the rails become live when the driver is ready. The 8 s of reaction no longer count against the timer unless the rails are live.

An arm comes down only while its own light beam is clear; otherwise it stops, and goes on 2 s after the beam clears. Three stops: FAULT.

### 4.6 What the dispatcher needs

| Order | When | Condition |
|---|---|---|
| **Forecast** for every train and every lift on its way: time at the clear point | new at each block entry, tag and lift event; from the plan, the last sure place and the measured speed | error under 5 s at ARMS UP, under 1.5 s at RELEASE |
| ARMS UP at A | **20 s before the clear point.** Latest without loss: 11 s | section dead and empty, arms were down, order checked |
| Second try | 8 s after the first | not proven up |
| RELEASE at A | 4 s before the clear point: 0.5 s relay test, up to 3 s until the signal shows proceed (UNVERIFIED, T15) | route set and locked for this train, both UP, timer at zero, node "stop expected" |
| Arm lamps | with the order to creep | |
| HOLD, then ARMS DOWN | car in place, speed 0; arms down as soon as the rails are proven dead | arm beams clear |
| ARMS UP before the departure | 9 s before the earliest "machine clear". The lift's board gives the event: at A "can on train", with the shorter stop "cart at the top"; at B and D a step count before the plates open | S1 and S2 both seen open after HOLD |
| RELEASE to leave | machine clear; at A: the cart at the waiting place (S-WAIT), opening seen empty, **timer back at zero** | **next block reserved for the whole train,** so that it never stands in the section with live rails |
| ARMS DOWN at A | section empty for 3 s; or forecast withdrawn | |

- **In the plan:** two beer trains at A at least 25 s apart, counted from "section empty" to the clear point; 7 s more for a train that is to leave a closed section.
- **It must look one step further than today:** a train that is still unloading at B and has the next order goes to A next; an empty train that waits at A will have to make room soon. Both are known more than 9 s before.
- **A forecast that is wrong at RELEASE costs its error.** RELEASE is therefore tied to a sure place (block boundary, tag), not to the plan; error there under 1.5 s.
- **Long trains never through the siding at A.** The simulated dispatcher does it, in Phases 1 and 2 often, in Phase 3 now and then. That needs more than 47 s of live rails (and more than the old 60 s), so the timer would stop the train. The rule must become a ban in the program.
- **One more rail address per place** for ARMS UP and ARMS DOWN, next to the one for the mode (BD section 7).

## 5. Electronics

Added to the lift design's two clear lines (K-R1, K-R2 = rail relays; K-H = hold relay; [ ] = A only):

```
line 1: 12 V - T1 - SR-3 -+- S-CLR1 -(S1)- UP arm 1 -(U1)- [K-TMR] ---------- K-H - K-R1
                          +- K-ARM coil - 0 V
line 2: 12 V - T2 - SR-4 --- S-CLR2 -(S2)- UP arm 2 -(U2)- [K-TMR] - [HUT] -- K-H - K-R2
servos: 12 V - K-ARM - K-R1 rest - K-R2 rest - two 5 V converters - gates - servos
yellow: 5 V - K-R1 work - K-R2 work - resistors - yellow lamps
```

- **K-TMR**, timer relay at A, **changed: it counts the time in which the rails are live**, not the time in which an arm is away from "down" (question 8).
  - Counts while clear line 1 or 2 is energized behind K-H (one diode from each line). Holds its count while both are dark.
  - Goes back to zero only with both arms down **and** both lines dark. No program can set it back without lowering the arms.
  - Opens both lines at 47 s (44.5 to 49.5 s), latches until RESET A with both arms down.
  - **Not weaker than before:** the first version ran out at 58 s at the latest, and the rails became live 8 s after its start. So they could be live for 50 s. Now it is 49.5 s.
  - **Found at every visit:** the timer's rate pin must pulse within 2 s of each RELEASE, and in the one-by-one relay test once from line 1 alone and once from line 2 alone. No pulse, or a wrong rate: HOLD and FAULT.
  - After a run-out: a person looks and presses RESET A, the arms come down on an order, and a second press clears the timer.
  - Circuit: `zone-arms-servo-design-2026-12-24.md` 5.3, with finding R1 corrected. Two changes in it, **not drawn yet**: the counter gets its clock through a gate that opens only while a line is energized, and the set time is 47 s instead of 55 s (T12).
- **K-ARM**: stop button or frozen program takes the servo power away. A welded K-ARM is found only by test (T4).
- **K-R1, K-R2** become six-pole relays: three working contacts (two rails, yellow lamps), three rest contacts ("rails dead" lock, report to the node, servo power).
- **HUT**: section 8.

| Relay, 12 V coil | Where | Type | Coil [7] | Socket [7] |
|---|---|---|---|---|
| K-R1, K-R2 | A and B, 4 in all | G7SA-3A3B | 41.7 mA | **P7SA-14**, was P7SA-10 |
| K-TMR | A, 1 | G7SA-2A2B | 30 mA | P7SA-10 |
| K-ARM | A and B, 2 in all | G7SA-2A2B | 30 mA | P7SA-10 |

At A the four coils draw 144 mA through the 0.25 A fuse of the clear lines. Terminal numbers and coil plus: read the sheet's drawing before wiring (T4). The lift design's parts list and contact lists change with this.

| Per arm | Choice |
|---|---|
| Servo | turnout model (AD002), powered only during a move, own 5 V converter |
| Switches | UP closed from 75 degrees (12 V, 42 mA); DOWN closed below 3 degrees |
| Lamps | 3 red and 1 blue LED, 1 kilohm each, about 3 mA. One amber LED at each machine, about 10 mA, 60 flashes per minute |
| Beam | across the track under the blade; the lowered blade covers it (blade present) |
| Signal | standard two-head mast: red over red = stop, red over steady yellow = restricting; upper red always lit |

| Pins (65 usable) | | Count |
|---|---|---|
| Servo signal; gate | D5, D8; D9, D12 | 4 |
| DOWN; U1, U2 | D39, D40; D41, D42 | 4 |
| Arm lamps, both arms together | D43 to D45 | 3 |
| Beams: sender, two receivers | D46; D47, D48 | 3 |
| Signals | A2, A3, A7, A14 | 4 |
| Blue; sounder; amber | A15; D14; D15 | 3 |
| A only: entry reader; timer; HUT | D16, D17; D24, D27, D33; D36 | 6 |

**A: 37 + 27 = 64, and A6 now reads the beam "opening empty" (decided early departure, `../lift-design/waiting-with-can.md` 10.1): 65 of 65, none spare. B: 42 + 21 = 63, 2 spare (D16, D17).** It fits, but is full. The sender of that beam hangs on D46 with the arm beams. Two more lamp chips (TBD62083APG, 8 channels each), 11 channels used.

**Power:** node 0.75 A at 12 V, 1.7 A with both servos stalled (E; stall current unknown). Fuse 2 A.

| Wire, up to 1 m (3 ft) | Size | Connector |
|---|---|---|
| Servo | 0.33 mm² (22 AWG) | 3-pin servo plug |
| UP; HUT | 0.20 mm² (24 AWG), own cables | KK, 2 and 3 poles |
| DOWN; beam | 0.20 mm² (24 AWG) | XH, 2 and 6 poles |
| Lamps | 0.13 mm² (26 AWG); along the blade 0.1 mm enamelled (38 AWG) | XH, 5 poles |
| Amber lamp, up to 3 m (10 ft) | 0.20 mm² (24 AWG) | XH, 3 poles, one empty |
| K-ARM coil, from contact SR-3 on the machine card, up to 3 m (10 ft) | 0.20 mm² (24 AWG), own cable | KK, 5 poles, three empty |
| Signal | 0.08 mm² (28 AWG) ribbon | 10-pin, as turnout masts |

## 6. Mechanics

Pivot 88 mm (3.5 in) from the track centre, on the wall side, 16 mm above the rail. The tip reaches 25 mm past the centre.

**Shield:** two fixed quarter discs of clear plastic, radius 45 mm (1.8 in), one on each side of the plane in which the blade swings, 4 mm apart. They cover the blade root at every angle from 5 degrees below "down" to 95 degrees. Mast, dummy box and bungalow stand outside the gap. So nothing can be squeezed nearer than 45 mm to the pivot, and the clear plastic keeps the look.

**Bending neck:** 46 to 61 mm from the pivot, just outside the shield. Inside it, the blade could not bend when a train runs into it. This is why the pivot moved out by 18 mm (0.7 in) and the blade grew by the same. A bent blade then lies 32 mm (1.3 in) from the track centre, clear of the outline.

| Printed part, per arm | mm (in) |
|---|---|
| Blade, two colours | 113 x 3 x 1.2 (4.4 x 0.12 x 0.05) |
| Bending neck in the blade | 15 x 6 x 0.5 (0.6 x 0.24 x 0.02) |
| Hub with switch cams, stops, pin hole | 20 diameter x 12 (0.8 x 0.5) |
| Bungalow over servo and hub | 34 x 30 x 36 (1.3 x 1.2 x 1.4) |
| Two shield discs, clear, quarter circle | radius 45, 1 thick (1.8; 0.04) |
| Mast; dummy mechanism | 3 diameter x 60; 8 x 8 x 12 (0.12 x 2.4; 0.3 x 0.3 x 0.5) |
| Two tray edges, one each side of the track | 150 x 2 x 12 high (5.9 x 0.08 x 0.5) |
| Red pin | 3 diameter x 25 (0.12 x 1.0) |

| Force | Tip, 113 mm | Edge of the shield, 45 mm | Limit |
|---|---|---|---|
| Down, through a soft spring of 6 to 17 mN·m | 0.16 N (0.03 lbf) | 0.39 N (0.09 lbf) | 0.5 N |
| Up, servo direct, 204 mN·m at 5 V (E) | 1.8 N (0.41 lbf) | 4.5 N (1.0 lbf) | 5 N |
| Train bending the blade aside | 0.3 to 0.4 N (E) | | 0.5 N wanted |

The 204 mN·m come from a seller's 196 mN·m at 4.8 V, raised in step with the voltage. Upward margin at the shield is about 9 % (T2). If the servo turns out stronger, the shield grows. At 20 mm from the pivot it would be 10 N: hence the shield. A person can always lift the blade.

**Clearance**, outline 45 x 80 mm (1.8 x 3.1 in): raised tip 56 mm (2.2 in) away and 129 mm (5.1 in) above the rail; at 75 degrees, where "up" is lost, 36 mm (1.4 in); shield 20 mm (0.8 in). Lowered tip 13.5 mm (0.5 in) from the outline on the next track, at 61 mm centres. A usual 66 mm can, standing, is wider than this outline: then 26 mm remain at 75 degrees, 10 mm at the shield, and 3 mm to the next track. Measure first.

**Tray:** edges 30 mm (1.2 in) from the track centre, just below the blade. Holds a full can: UNVERIFIED (T7).

## 7. Single faults

| Fault | What happens | Dead section |
|---|---|---|
| Stuck up | "down" missing: FAULT, no more beer there | dead for the visit, by relay and machine switches |
| Stuck down | second try, message, pin | dead by wire |
| Half way | FAULT after 8 s (up) or 14 s (down) | dead by wire |
| Blade missing | "down" but beam clear: FAULT | works normally |
| UP switch stuck closed | found by the program whenever that arm is down: U1 or U2 lit with DOWN closed: FAULT, K-H stays open | **not covered by wire:** if only the other arm rises, both lines are closed. A train would push the lowered blade aside |
| DOWN switch stuck closed | FAULT; the other arm's switch keeps the timer running | goes dead |
| Lamp dead | not sensed; monthly look | no effect |
| Servo jitter at power-up | gate off; no servo power while rails are live | dead whenever the arm can move |
| Train under a falling arm | beam stops it; if not, 0.16 N on the roof | already dead |
| Hand under the arm, coming down | at most 0.39 N, the weight of 40 g | dead |
| Hand over the arm, going up | at most 4.5 N at the shield, 1.8 N at the tip; FAULT after 8 s | dead |
| Arm knocked off "up" | train stops; new RELEASE needed | dead at once, by wire |
| Power cut in mid-stroke | arm stays; nothing moves until RESET and a new order | dead |
| **Power cut, stop or restart while the arms at B are down** | arms stay down across the main track; the loop stands. A person looks and presses RESET B; the arms rise on a new order | dead |
| Timer runs out (A): rails live for 44.5 to 49.5 s, train too slow or stalled | a person looks, moves the train by hand if it stands under an arm, then RESET A (section 5) | dead until RESET |
| Blue or amber lamp dark | not sensed; the label says "press the stop first" | no effect |
| **Arms raised early, clear switch S1 or S2 stuck closed** | the early raise is ordered only after S1 and S2 were both seen open after HOLD. One still closed: arms stay down, FAULT | dead: K-H open, the other clear switch open |
| **Arms raised early, then the machine jams in the train's path** | 15 s after the arms are up and the machine still not clear: arms go down again, FAULT, operator called | dead by both clear switches |
| **Stop pressed while the arms rise and the machine still works** | arms and machine stay where they are. RESET moves no arm. Before the machine moves again on an order, RONALD first has the arms lowered | dead by the stop relay, both clear switches and K-H |
| Forecast wrong, arms up too early | arms wait up, rails dead, signal red. No count on the timer | dead until RELEASE |
| Forecast missing or too late | the train meets a red signal and waits for the arms, at most 11 s | dead until RELEASE |
| Arm lamps go dark too early | they flash until the rails are proven live; not sensed | no effect |
| Unpowered servo does not hold | arm sinks, "up" opens; servo rejected (T1) | dead |

Dead rails cannot stop cars pushed ahead of a locomotive, so nothing is pushed through B.

## 8. Is it the right train?

| Proof | At A | At B |
|---|---|---|
| Arms up, machine clear, no stop, program alive | wired | wired |
| Rails live for not longer than 47 s | wired | none (question 1) |
| Points set and locked | bypass hut closes HUT | no points |
| It is the beer train | the node's entry reader **and** the hut's reader, each compared with RONALD's order | tag under the can car, before the unloader may move |

A hand-driven beer train needs the same proofs; how its driver asks for the route, and how the node knows that the train stands at the signal, is not designed.

**Honestly:** identity rests on software; "proven in hardware" is met only for arm, machine and time. At A two controllers must agree before the rails go live; on the way out the hut proves only the points, and the node remembers who came in. A reader in reach of the entry hut: UNVERIFIED.

## 9. Bench tests

Only after the emergency stop is finished and the power ban lifted.

| No. | Test | Pass |
|---|---|---|
| T1 | Unpowered servo, three angles, 10 mN·m, taps | moves under 1 degree |
| T2 | Force down and up, at the tip **and at the shield edge (45 mm)**, five angles, servo at 5 V; along the track. A 12 mm test finger from all sides | 0.5 N; 5 N; 0.5 N along the track; the finger does not reach the blade nearer than 45 mm |
| T3 | 200 strokes, timed, cold and warm, supply at 11.4 and 12.6 V. **The new timing rests on this** | up in 6 to 7 s, none over 7 s; down in 10 to 11 s |
| T4 | Each contact opened or bridged, K-ARM too; relay sheet and coil checked. **By name: UP 1 bridged, arm 1 down, arm 2 up; then the same with UP 2** | rails dead each time, by wire or, for a bridged UP, by FAULT before RELEASE; no servo power while live |
| T5 | Timer, 20 runs; false "down" of 50, 200, 1000 ms while the rails are live. Then 20 arrivals each, pulled, pushed and by hand, from both sides | 44.5 to 49.5 s of live rails; no false pulse sets it back; rails live for 42 s or less per arrival |
| T6 | Power on and off, 20 times, three angles | moves under 2 degrees |
| T7 | Full can rolled off a car, 10 times each side | caught |
| T8 | Beam: blade down, up, removed; every car | right 100 times |
| T9 | 5,000 cycles, then T1, T2; UP switch at 42 mA | all pass; under 0.5 ohm |
| T10 | Run-on of each locomotive and of FREIGHT-01, 20 times | stops before the arm, 0.03 m (1.2 in) or more left |
| T11 | Arm blocked: message, pin, RESET | loop free in 3 min |
| T12 | Timer counts live time only: arms up and rails dead for 5 min; HOLD and RELEASE ten times without lowering the arms; one diode open, one shorted; clock gate stuck | no count while dead; the counts add up; every fault seen before the next signal at proceed |
| T13 | Early raise: 100 visits at A, B and D with the machine at its fastest. Then S1 bridged, S2 bridged, machine stopped in the train's path | arms up before the machine is clear, 100 of 100; bridged switch: arms stay down; rails dead every time |
| T14 | Forecast: 50 arrivals each from both sides, pulled and pushed, among them straight back from B, one train held for 2 min, one that never comes | signal at proceed before the clear point, 50 of 50; no train slows; arms down again when the forecast is withdrawn |
| T15 | Time from RELEASE until the signal shows proceed, 100 times | under 3 s |
| T16 | Lift stop with arms and with the arms pinned up, 30 pairs | difference of the middle values under 0.5 s |

## 10. Open questions

| # | Question | Recommendation |
|---|---|---|
| 1 | May B's arms rest up, without the 60 s limit? | **Yes.** The wired "arms up and machine clear" stays. The price of arms at B: after a power cut, stop or restart during an unloading, the loop stands until a person presses RESET B |
| 2 | Lengthen the dead rails: B to 2.20 m (87 in), A to 2.00 m (79 in)? | **Yes, both**, before track is laid. At A it needs a scale drawing first. With 1.65 m at A a pushed car can reach the machine, so guard beams are needed there (BD 5.1) |
| 3 | Signal beside the arm (as decided) or at the rail cut? | **At the cut**; a train must see it before dead rail |
| 4 | Crossbuck? | **No.** Blue "train held", amber "hands out", and a yellow sign "STOP. DEAD RAIL" |
| 5 | Bell? | **Fit it, switched off** |
| 6 | Raise while the machine still works? | **Yes, answered by the host: no train waits for an arm.** Section 4 |
| 8 | May the timer at A count the time with live rails, 47 s, instead of 60 s from the start of the raise? It changes a rule of the owners | **Yes.** The rails can be live no longer than before (49.5 s against 50 s). With the old rule the arms cannot rise early: the visit would last 64 to 66 s and trip it. Raised at the last moment it is 52 to 54 s and still trips |
| 7 | Real can and car size; room on the wall side, 88 mm (3.5 in) to the pivot plus the hut? | **Measure before drawing** |

## Sources

1. Transport Canada, Grade Crossings Standards, July 2014, articles 12 to 16, figures 12-1 and 12-2, municipal copy: https://www.strathcona.ca/files/files/at-tas-grade-crossing-standards.pdf. The current edition could not be opened: https://tc.canada.ca/en/rail-transportation/standards/grade-crossings-standards
2. C.R.C. c. 1183, **repealed 2014**, seen only as a search extract: https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._1183/. Steady tip lamp in current rules: UNVERIFIED.
3. Siemens S-20 gate manual: https://assets.new.siemens.com/siemens/assets/api/uuid:aab0efbb-4744-4ca2-9558-5e6ad8905f75/crossing-gate-model-s-20.pdf
4. CROR rules 26 and 104.5, June 2020 copy; newer editions exist: https://www.railcan.ca/wp-content/uploads/2020/06/CROR-English-June-24-2020.pdf
5. Alberta, derail device: https://www.alberta.ca/derail-device
6. NTSB RIR-22/02, quoting GCOR 7.10: https://www.ntsb.gov/investigations/AccidentReports/Reports/RIR2202.pdf
7. Omron G7SA sheet J120: https://assets.omron.eu/downloads/latest/datasheet/en/j120_g7sa_relays_with_forcibly_guided_contacts_datasheet_en.pdf

AREMA, CSA: not opened.

## 11. Faults found and fixed

A checker read the first version: 2 major and 9 minor faults. I checked each against the sums, the lift design, the stop design and the sources. Nine are accepted, two in part (6 and 10). "Fixed" means on paper.

| # | Fault | Result |
|---|---|---|
| 1 | Major. The small shield left the rising blade root open: 10 N at 20 mm, 13 N at 15 mm | **Accepted.** Two clear quarter discs, radius 45 mm. The proposed 40 mm would not do as it stood: at the old pivot it would touch a standing 66 mm can, and the bending neck would sit inside the shield and could not bend. So the pivot is now at 88 mm, the blade is 113 mm long, and the neck lies outside. A force-limiting spring for the way up was not chosen: it stores energy, and the blade could jump when a hand lets go |
| 2 | Major. Blue was lit while the machine moved, and to a railway person blue means people may be there | **Accepted.** Blue is "train held" from HOLD to RELEASE; amber at the machine is "hands out". One pin each (D15). Added: a dark lamp proves nothing, so the label says "press the stop first" |
| 3 | A "DERAIL" sign claims a protection that dead rails do not give | Accepted. "STOP. DEAD RAIL" |
| 4 | 196 mN·m is the figure at 4.8 V, not at 5 V | Accepted. 204 mN·m (E). It gave 5.1 N at 40 mm; now 4.5 N at 45 mm |
| 5 | Times did not add up; not said if the unloader waits for the arms | Accepted. 2 s after both arms are up, at A and B: 8 s at each place, so 16 s, not 13 s. The can itself comes only 8 s later. The machine does not wait |
| 6 | The timer limits a slow train; not said | **Accepted, one part rejected.** The limit is stated: 38 s for the car, 39 s for HOLD. Rejected: "raise later widens the margin". It gains under 2 s, else the train meets dead rails at the cut. Instead a hand-driven train stops at the signal first |
| 7 | UP switch stuck closed is not covered by the other line | Accepted. Reworded; named in T4. Two-pole switches in both lines would cover it by wire. Not taken: the program sees the fault each time the arm is down, and the harm is a bent-aside blade |
| 8 | A power cut or stop with the arms at B down stops the loop until a person comes | Accepted. Row in section 7, price in section 3, question 1 |
| 9 | Margins of 10 and 35 mm rest on estimates | Accepted. Section at B 2.20 m: 60 mm. Both marked (E) and UNVERIFIED (T10) |
| 10 | "Up" contact is not the name in the Siemens manual | **Accepted, one part rejected.** The name is gone. But both tables of the manual give this contact to the flashing lamps (one as "spare, suggested for them"); the bell has the next one, 5 to 90 degrees. The checker read that table one line off |
| 11 | Six-pole relays need another socket; the timer relay and the servo power relay were missing from the parts | Accepted. The Omron sheet confirms P7SA-14 and 41.7 mA, so this is no longer an estimate |

**Found while correcting:** the names K-T and K-V of the first version are now taken by the stop circuit; here they are K-TMR (60 s timer) and K-ARM (servo power). The K-ARM coil needs its own cable from the machine card, because W10a has no free core. The old shield also stood where the tray edge is. After a timer run-out, the way back to "arms down" was not described; it is now in section 5.

**Not checked:** the aspect pictures for the signal, source 2, and every figure of the servo (no maker's sheet found). No scale drawing exists yet.

## 12. What the third version changed

Reason: the host, on "18 to 20 seconds per lift stop": no train should have to wait for the arms; their timing should be planned.

| Was | Is | Safety |
|---|---|---|
| Raise at A 8.5 s before the signal | 20 s before the clear point, second try included | rails dead and signal red until RELEASE |
| Raise when the machine is clear, 2 s wait | raise 9 s before it can be clear, no wait | only after both clear switches were seen open; RELEASE as before |
| 3 s warning after HOLD | warning while the train creeps to its mark | same 3 s before the arm moves |
| Arm lamps dark when both arms are up | dark when the rails are live | the raised arm no longer says "open" too early |
| Timer: 60 s from the start of the raise (52 to 58 s) | 47 s of live rails (44.5 to 49.5 s) | rails live for 49.5 s at most, before 50 s. **Needs the owners' yes** (question 8) |
| "UP switch stuck" looked for while the arm is down | looked for in every stroke, below 75 degrees | also found when an arm turns round |

**Kept:** rails live only with both arms up and the machine clear; arms move only over dead rails; forces, shield, spring, neck, beams; an arm stays where it is on a stop or a power cut; no movement on RESET; no person needed in the regular case.

**Simulated** (map page with arms, `sim/result.md`): 256 single beers with the same start: first timing +4.2 s per beer, **new timing 0.0 s, all 256 in the same second as without arms**. Lift stop 54.1 s before, 45.6 s now, 45.6 s without arms. With lift stops of 20 and 26 s: also 0.0 s (128 beers). Six orders spread out: +1.7 s (± 1.8). Four orders at once: +0.7 s (± 2.1) in place of +18.5 s; one beer in 9 waits about 15 s behind another beer train at A

**Still open:** the timer circuit with a clock gate is not drawn; stroke times of the servo are estimates (T3); the time from RELEASE to a signal that shows proceed is not measured (T15); the lift boards must give the event 9 s before "clear".

## 13. Second check of the third version

A second checker, 2026-12-25. Files: `check/`. Paper and simulation only.

- **Interlock:** the program was replaced by random orders, also a dead one. In 60 runs of 400 s for each place and each of 11 cases (no fault, or one fault) the rails were never live with the machine in the path. The model has no relay delays and does not cover the servo relay K-ARM or joined wires.
- **Not covered by wire, as stated before:** an UP switch stuck closed. Rails live with that arm down, if the program misses it.
- **Added time, stops of 30 s, new starts:** 128 single beers, first timing +4.2 s, **new timing 0.0 s, all in the same second as without arms.** Four orders at once, 128 beers: +0.7 s, one beer +90 s.
- **Own monitor in 46 of these runs:** no train moved under an arm that was not up, none during loading or unloading, none on dead rails.
- **The 0.0 s rest on a punctual notice from the lift.** With the raise ordered 6 s instead of 9 s before "clear": +0.2 s per beer on average, 1 s at most.
- **Corrected:** dead rail in front of the arm at A (0.375 m belonged to the old section length); "seen open in this visit" is now "after HOLD"; the sentence on single faults.
