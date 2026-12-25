# Part 1: the lift spots and the rails there (A and B)

2026-12-25, for Ron. Proposed, on paper only. Nothing is powered, bought or built (D-451). (E) = estimate. UNVERIFIED items have a bench test in section 9. "Clear" = no part of the machine, or of a can on it, in the train's path.

## 1. The idea in short

- One **zone node** at A and one at B: the hut's electronics without servo and frog relays.
- A **dead section** of rail at each lift, fed through **two force-guided relays in series**. Each has its own switch on the machine. A broken wire opens a relay: dead rails.
- The node can **take power away or withhold it, never give it** against the machine's switches.
- **Rails dead before the machine moves.** The machine's permission passes through the relays' rest contacts. Those contacts can close only when both rail feeds are really open.
- D-506 alone kills the rails only once the cart has left its place. This closes that gap and finds a welded relay every visit, but the node's cut needs an owner's yes (section 8, no. 1).

## 2. The rail cut

**Relays K-R1, K-R2:** Omron G7SA-2A2B DC12, already named in the zone arm design (`review/zone-arms-servo-design-2026-12-24.md` section 5, sheet J120-E1-1). Proposed, not bought. 2 working + 2 rest contacts, force-guided; 6 A at 30 VDC; coil 12 V, 30 mA, 400 ohm, polarised; pulls in at 9.0 V or less. Socket P7SA-10P. The district trips at 2.0 or 3.0 A, under 6 A.

| Contact | K-R1 | K-R2 |
|---|---|---|
| Working 1 | red rail | red rail, in series |
| Working 2 | black rail | black rail, in series |
| Rest 1 | "rails dead" loop RD to the machine | same loop, in series |
| Rest 2 | node D31 | node D4 |

All 8 contacts are used.

**Feed order:** district bus -> K-R1 -> K-R2 -> **tap 2** -> BD20 -> rails. Tap 2 must sit ahead of the BD20: a tap draws about 13 mA and a BD20 trips at 8 mA, so behind it the section would always read occupied. Contacts add at most 0.4 ohm, 0.8 V at 2 A, on top of the 1 V bus rule.

**Coil circuit, all from the node's 12 V and node 0 V:**

```
12 V -F(0.25 A)-+- ES pole a - S-CLR1 -(S1)- K-H pole 1 - K-R1 coil - 0 V
                +- ES pole b - S-CLR2 -(S2)- K-H pole 2 - K-R2 coil - 0 V
```

- **S-CLR1, S-CLR2:** two separate switches on the machine, closed only when pressed by the machine standing clear. The machine gives dry contacts, so no 0 V is shared.
- **ES poles:** two contacts of the lift's stop button. Pressed = motor off and rails dead.
- **K-H, the hold relay:** Omron G2R-2 DC5, the hut's type, in the place of the servo relay. Its coil hangs on the 5 V rail that the keep-alive relay K-KA switches. Frozen program or lost 5 V = K-H open = rails dead.
- **S1, S2:** read by the node ahead of K-H, 22 k / 10 k divider (12 V gives 3.75 V; the Mega needs 3.0 V).
- One 1N4148 across each coil. No semiconductor feeds K-R1 or K-R2.

**How a stuck part is found, every visit:**

| Step | Must be seen within 250 ms | Finds |
|---|---|---|
| K-H opens, machine still clear | D31 and D4 both "at rest", tap 2 dark | welded K-H pole, welded K-R1 or K-R2, feed around the relays |
| Machine leaves clear | S1 and S2 both open | stuck switch, two shorted wires |
| Machine back, before K-H closes | S1 and S2 both closed, both relays at rest | broken wire, lost switch |
| K-H closes | D31 and D4 both open, tap 2 live | relay that does not close (FAULT), dead feed (LOOP DEAD) |

S1 and S2 get the machine's travel time, not 250 ms. Any mismatch latches FAULT in the node's memory: K-H stays open until a person presses the node's RESET button. With one welded relay the other still cuts, and RD stays open, so the machine cannot move.

## 3. Length of the dead section

A loco is dead only when its **last** pickup is on dead rail. While it straddles a cut, its own wiring feeds the section. So on each side: **b + r + m** when pulled, **train length + r + m** when pushed.

Used (E, nothing measured): last pickup b = 0.19 m for one loco, 0.41 m for two together; run-on r = 0.05 m at Slow (0.103 m/s), or 0.31 m with a 3 s keep-alive; margin m = 0.10 m; machine path P = 0.19 m at A, 0.245 m at B. I read FREIGHT-01's 1.84 m as 6 cars and two locos.

| Dead rail ahead of the machine's path | No keep-alive | 3 s keep-alive |
|---|---|---|
| BEER-01 pulled | 0.34 m (13 in) | 0.60 m (24 in) |
| BEER-01 pushed | 0.60 m (24 in) | 0.86 m (34 in) |
| FREIGHT-01 pulled | 0.56 m (22 in) | 0.82 m (32 in) |
| FREIGHT-01 pushed | 1.99 m (78 in) | 2.25 m (89 in) |

On the leaving side the standing loco must be wholly on dead rail: 0.35 m (E).

| Section between cuts | No keep-alive | 3 s keep-alive |
|---|---|---|
| A, one way, beer train only | 0.88 m (35 in) | 1.14 m (45 in) |
| A, both ways | 1.13 m (44 in) | **1.65 m (65 in)** |
| B, one way, both trains pulled | 1.16 m (46 in) | 1.42 m (56 in) |
| B, both ways, FREIGHT-01 never pushed | 1.45 m (57 in) | **1.97 m (78 in)** |

**Proposed:** cut both rails, opposite each other, for the bold lengths when the track is laid. A at 1.65 m needs about 2.39 m clear between the bypass turnouts, or 1.97 m if dead rail runs to the frogs; not drawn to scale. If it does not fit: 1.14 m, one way only (D-702 already starts one way).

**Conditions:** Slow through both sections. FREIGHT-01 may not be pushed through B. A loco whose run-on is not measured, or is over 3 s, may not pass A's bypass or B.

**The main beside A** is only 61 mm from the bypass. If the elevator's arm or can reaches over it, the main needs the same cut. UNVERIFIED: no scale drawing.

## 4. What the detector shows, and FREIGHT-01 at B

A BD20 on dead rails always reads empty. So the node never sends "empty" for a dead section, and RONALD treats every state except LIVE as occupied. After a return to LIVE the section is free only when the BD20 (loop-back proven) and both beams are clear for 3 s.

**At B on the single main line:**

1. RONALD holds B's block whenever the spot is not LIVE, like the hatch gate. FREIGHT-01 waits at the signal before B, about 26 to 45 s per can (E). Its waiting place must keep its 1.84 m clear of both hatches (part 3).
2. If it runs past the signal, it dies on dead rail before the machine's path. While its loco straddles the cut the section turns live again; tap 2 sees this, the node withdraws its permission and the unloader stops.
3. RONALD sets speed 0 for every train near before it asks for power back (D-441).
4. **Unloader stuck, stop pressed, or node dead at B: the whole loop stops** until a person comes. Only a bypass at B removes this.

## 5. The zone node

**Where:** beside the track, reader lead 1 m or less, off the machine's metal frame, never under the can path. At A on the wall side past the elevator; at B past the unloader's cover. The place is not drawn (UNVERIFIED).

**Supply:** its own 12 V feed (D-652), GST40A12 type, 2 A fuse, 18 AWG up to 17 m.

| Load | Current |
|---|---|
| Logic rail peak (hut figure) | 0.61 A at 5 V |
| K-H, optos, lights 0.16 A; reader 0.18 A | 0.34 A at 5 V |
| K-R1, K-R2 coils | 0.06 A at 12 V |
| **Worst case at 12 V** | **about 0.56 A, 6.7 W (E)** |

**Ids (proposed):** fifth strap on A13. Huts 1 to 16, hatches 17 and 18, **A = 19, B = 20**.

| Pin | Dir | Use | On a broken wire or reset |
|---|---|---|---|
| D2, D50 to D53 | | CAN controller | node missing: not proven |
| D3 | in | DCC tap 1, ahead of the hatch relays K4a and K4b (part 3): commands, "district live" | dark |
| A12 | in | DCC tap 2, behind the relays: "section live" | dark; blocks LIVE |
| D7 | out | Keep-alive to K-KA | all outputs off |
| D6 | out | K-H gate, 10 k pull-down | rails dead |
| D28, D30 | in | S1, S2, 10 k pull-down | not clear |
| D31, D4 | in | K-R1, K-R2 rest contacts, pull-down | "not at rest" |
| D29 | in | Switched 5 V readback | fault |
| D18, D19 | serial | Tag reader, Serial1 | no tag |
| D10; D25, D26 | out | 38 kHz drive; beam 1, 2 on | no light |
| D34, D35 | in | Beam receivers 1, 2 | reads blocked |
| D32; D11 | in; out | BD20; its loop-back | self-test fails |
| D23 | out | CS opto, machine 1 (elevator / unloader) | no permission |
| D24 | out | CS opto, machine 2 (spare) | no permission |
| D22 | in | RESET button, acts on the press only | no reset |
| A8 to A11, A13 | in | Id straps | checked at start |
| D49, A0, A1 | out | Block lights, if B or A is a block end | dark |

34 of 68 pins (31 without lights), D0 and D1 not counted. Free: Serial2, Serial3 and all servo and signal pins, enough to add a third beam. Arms would nearly fill it (that design uses 64).

**CAN frame SPOT** (id = class x 64 + node; 10 a second and on change; about 1.4 % bus load per node): state, S1, S2, K-R1, K-R2, K-H, both taps, both beams, BD20 with self-test, tag class, fault code, counter. Tag number in the ordinary tag frame.

| State | Meaning |
|---|---|
| LIVE | both relays pulled in, tap 2 sees DCC |
| HELD | both at rest, tap 2 dark, K-H open |
| MACHINE | as HELD, and S1 and S2 open |
| DISTRICT DEAD | tap 1 dark: K-H opens |
| LOOP DEAD | tap 1 live, both relays in, tap 2 dark (a hatch is shut, or the feed is broken): K-H opens, not latched. RONALD compares it with the hatch state |
| FAULT / UNKNOWN | anything else |

**Commands:** RONALD only listens on CAN (D-400). HOLD and RELEASE go out from the command station over the rails to addresses 191 (A) and 201 (B), three times each. RONALD acts on the reported state, never on having sent. Lost DCC or a restart opens K-H, and only a new RELEASE closes it.

## 6. The proof chain

**In:**

| # | Proof | By | Kind |
|---|---|---|---|
| 1 | Speed 0 ordered for this train, route locked | RONALD, command station | program |
| 2 | Can car's own tag read now | reader; node's own list of can cars | program |
| 3 | Inner beam blocked, outer clear, unchanged 0.5 s. Each beam was seen both ways since the last visit, and reads "blocked" with its light off | node | program |
| 4 | HOLD: K-H opens, both relays at rest, tap 2 dark | relays | **wired** |
| 5 | Beams and tag still unchanged 0.5 s after the rails died | node | program |
| 6 | **RD** loop closed: both rest contacts | relays | **wired** |
| 7 | **CS** "can car at spot" on: 2 to 5 all true, continuously | node, opto | program |
| 8 | `GO` for this order | RONALD | program |
| | **Machine may move: RD and CS and GO** | machine board (part 2) | |

If 2 to 5 fail while the machine moves, CS drops and the machine stops. The rails stay dead because its own switches are open.

**Out:**

| # | Proof | By |
|---|---|---|
| 1 | Machine reports done and clear | part 2, bus |
| 2 | S-CLR1 and S-CLR2 both closed | **wired** |
| 3 | RONALD: speed 0 for this train; sends RELEASE | program |
| 4 | K-H closes, relays pull in. The rest contacts open **before** the rail contacts close, so the machine is locked before the rails are live | **wired** |
| 5 | Tap 2 sees DCC, state LIVE, frame fresh | node |
| | **Train may leave.** `TAKEN` is not needed (D-744) | RONALD |

The chain adds about 1.5 s per visit (E).

**After a power cut** with the machine not clear, the rails are dead and no train stands proven at the spot, so CS is off. Homing then needs RD plus a person's reset at the machine, never CS alone.

**The two faster steps, later.** "Clear" may become a range or two places without any change here: part 2 only decides where S-CLR1 and S-CLR2 close. While a waiting cart moves with a switch open, the bypass at A is dead; the main is not. What must be added: a wired limit that stops the cart rising past "clear" while RD is open.

## 7. Single faults

| Fault | Result | Seen |
|---|---|---|
| Switch or coil wire broken | rails dead | S1/S2 differ, or timeout |
| S-CLR1 stuck closed, or its wires shorted | channel 2 still cuts | S1/S2 differ: FAULT |
| K-R1 or K-R2 welded | the other cuts; RD open; machine locked | same visit |
| K-H pole welded | that relay stays in; RD open; machine locked | same visit |
| Both rail switches wrong (bent bracket) | rails could go live with the machine in the way; K-H and RONALD remain | **weak:** mount them on two separate brackets, test before each session |
| RD wire broken | machine cannot move | machine timeout |
| RD wires shorted | wired lock lost; CS and GO remain | machine must see RD open before each visit |
| CS opto shorted | RD and GO remain | machine must see CS off before each visit |
| Node program frozen, node or its 12 V lost | K-H open, CS off: dead, stopped | frame missing |
| Reader dead, wrong car | no CS | leg timeout |
| Beam dead, or receiver always "sees light" | no CS | light-off test, step 3 |
| BD20 dead | self-test fails: occupied | SPOT frame |
| Keep-alive loco runs on | stops within the length if 3 s or less | roster rule; **weak** |
| CAN cut | state unknown: trains held | RONALD |
| Reset with old speeds stored | K-H stays open until RELEASE | state HELD |
| Can falls on the track | **not seen** | a third beam could; pins free |

## 8. Decisions for the owners

| # | Question | Options | Advice, and what it changes |
|---|---|---|---|
| 1 | May the node cut the rails before the machine moves? | (a) yes, cut or withhold only; (b) machine switches alone (D-506 as written) | **(a).** With (b) the machine starts on live rails and the RD lock cannot be used at the start |
| 2 | Do the zone arms still hold (D-639 to D-662)? | see below | **(c)** |
| 3 | Dead section at B (open since D-506, PQ-301) | (a) as here, loop stops while unloading; (b) also a bypass at B, about 2.7 m (E); (c) none | **(a)** now, leave room for (b). (c) lets a loco drive into the unloader |
| 4 | Lengths | (a) bold lengths; (b) one-way lengths | **(a)** where they fit; cutting later means lifting track |
| 5 | Stop button also kills the lift's rails? | (a) yes; (b) motors only | **(a).** At B it also stops the loop |
| 6 | Controller | (a) zone node; (b) the lift's own board (D-741) | **(a).** Rev H has no inputs or serial port for it. D-741's wording changes |

**Zone arms.** Their purpose was to keep the wrong train out. The host's plan has changed since: A is a bypass, B is the single main line.

- **(a) Keep all as decided.** At B every train passes, so an arm there would have to rise for FREIGHT-01 on every lap, and a stuck arm stops the loop. It costs four more G7SA relays per arm, and the arm positions are unproven.
- **(b) Arms at A only.** Two arms, nearly full node, one more visible barrier.
- **(c) No arms in Phase 1, keep their protection.** At A the section is **dead by default** and goes live only by RELEASE for a beer train with the route set: the dead section of D-653 without the arm. At B it stays live unless held. Same parts. Trays (D-641) and 61 mm centres (D-643) stay. Lost: the visible arm, the wired 60 s limit, and the second node's independent check of the train's identity.

Until a row is written, D-639 to D-662 are in force.

## 9. UNVERIFIED, and the test that settles each

| Fact | Test |
|---|---|
| Run-on of each loco on dead rails, one and two together | push onto a dead section at Slow, 20 times each |
| Tag reads under a full can beside the metal frame, within 30 mm along the track | reader, loaded car, frame |
| Relay drop and pull-in; rest contact opens first | scope on both contacts |
| Current surge when rails return under a sound loco | clamp and trip record, 20 times; if it trips, a slower return is needed |
| G7SA coil + terminal and rail wiring | read the sheet drawing, then meter |
| Switch and K-H contacts at 12 V, 30 mA may be too light a load | read the minimum load on each sheet; low-level type or a load resistor |
| BD20 false trips; HOLD heard | bench node |
| Every length here, and the place of the node | tape measure and a scale drawing |

## 10. Parts per spot beyond a hut's own

2 G7SA-2A2B DC12 with sockets, K-H (G2R-2 DC5), 2 transistor-output optos (30 V, 5 mA or more, not chosen), RESET button (not chosen), 0.25 A fuse, a 12 V supply. The 4 BD20 in hand do not cover these two as well as the blocks.

## 11. Interfaces

| # | From -> to | Wires | Voltage, worst current | 0 V |
|---|---|---|---|---|
| I-1 | Node plug M1 -> stop poles and S-CLR1, S-CLR2 -> back | 4 x 24 AWG, 1 to 2 m | 12 V, 0.03 A each, 0.25 A fuse | node |
| I-2 | Node plug M2, RD pair -> machine's motor enable | 2 x 24 AWG | machine's own, max 30 VDC, keep under 1 A | machine |
| I-3 | Node plug M2, CS + and - -> machine input | 2 x 24 AWG | machine's own, 3.3 to 24 V, max 5 mA | machine |
| I-4 | District bus -> K-R1 -> K-R2 -> BD20 -> rails | 18 AWG, short feeders 20 AWG | DCC 15 V, 3 A trip | track |
| I-5 | Tap 1 (from ahead of K4a) and tap 2 (from behind K-R2) -> node | 22 AWG pairs | about 14 mA through 2 x 510 ohm | track, isolated |
| I-6 | Cupboard -> node 12 V | 18 AWG pair, to 17 m | 12 V, 0.56 A, 2 A fuse | node |
| I-7 | CAN in and out | Cat5e, RJ45 | isolated | bus |

M1 and M2 must be of different plug families: swapped, they would put the node's 12 V into the machine. M2's wires keep 5 mm from node and track wires on the board.

**Needed from part 2:** two separate switches per machine that close only when clear, their place, and dry contacts; two stop poles in series with them; RD wired into the motor enable, not only read by a program; CS and RD each seen off before every visit; `DONE` and clear state on the station bus; no homing without a person's reset. The fridge and wall lift need neither RD nor CS.

**Needed from part 3:** two 12 V feeds; ids 17 and 18 kept for the hatches; CAN line through both spots; a district bus drop at each; an unswitched, fused DCC pair (22 AWG) from ahead of K4a for tap 1 of each node; both spots need a new RELEASE after a hatch reset; the 1 V sum with their four relay contacts and my four in one path: at the sheet's 0.1 ohm limit it fails, so measure or use a lower trip; FREIGHT-01's waiting place clear of both hatches.
