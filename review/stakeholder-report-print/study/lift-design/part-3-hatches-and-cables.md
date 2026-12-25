# Part 3: wall hatches, cable way and cupboard, Phase 1 (proposed)

On paper only (D-451). Everything here is **proposed**; nothing is bought, built or powered. All lengths are **estimates (E)**. "PR 267" is `docs/wall-hatches.md`, revision 7, ae45ca0; I found no review of that revision; the review of f44dc78 did not pass.

## 1. The answer

1. **Hatch:** a sideways panel, spring open, held closed by a magnet. No power means open. This keeps PR 267's principle.
2. **Rails:** in Phase 1 the track is one loop, so a shut hatch stops all traffic anyway. **While either hatch is not proven open, the whole loop is dead**, not just a zone. Zones of 2 m each side would take about 4 m of the about 6.4 m of track in the room (E) and reach into A and B.
3. **First step without a motor:** a person pulls the panel shut and the magnet holds it. Letting go opens it. The motor of PR 267 is a later add-on on the same circuit. This departs from L6 (D-522), so the owners decide.
4. **Cupboard:** inside the wellness room for Phase 1. The catch: nobody can reach it while the room is in private use.

## 2. Hatch design

### 2.1 What is decided, what PR 267 draws

Decided: two motorised hatches with OPEN and CLOSED proven (L6, D-522); a stop at each hatch and in the room, none through the Pi (D-509, D-518); trains both ways, reverse only later (D-701, D-702). **Not decided:** PR 267's spring, magnet, light curtains, contact edge and two OPEN switches (Q-155, Q-156). D-702 also asks for a beam that cuts the approach; PR 267 has no such circuit.

**Fire:** W1 is recorded as not rated (D-546), and the study lists the wellness south wall with it. If either wall is rated, spring open is wrong: it would need a listed closure that fails closed. Confirm before cutting.

**People:** the hatch is not an exit; door D718 is. Without a motor, the only closing force is the person's own hand. A hand in the gap is freed by letting go. A shut panel must yield to 20 N (4.5 lbf) or less, PR 267's own figure.

### 2.2 Core circuit, one per hatch

Each hatch has its own floating 24 V supply (D-333).

```
H24+ -fuse- ES5 pole - ES3 pole -+- SR supply
H24- ------ ES5 pole - ES3 pole -+- magnet: K-MAG contact - coil with diode
SR channel 1: OPEN-A    SR channel 2: OPEN-B
SR start: reset button + rest contacts of K4a and K4b in series
Loop feed: board output - K4a (both rails) - K4b (both rails) - loop bus
K4a coil: hatch 1's 24 V - SR1 contact 1 - SR2 contact 1 - coil
K4b coil: hatch 1's 24 V - SR1 contact 2 - SR2 contact 2 - coil
```

Hatch 2 uses ES4 in place of ES3.

**Why a safety relay (SR):** PR 267's own reset stage failed review for a timing race. A bought two-channel safety relay does that job. It must start only on a fresh press and release, find shorts between channels, and check K4a and K4b before each start. I could not open a maker's sheet: **UNVERIFIED**. If none fits, fall back to PR 267's stage.

| Part, per hatch | Needed | State |
|---|---|---|
| SR1 or SR2 | 24 V DC, 2 channels, monitored manual start, feedback loop, 2 NO + 1 signal contact | not chosen |
| K4a, K4b (one pair for both hatches) | force-guided, 24 V coil, 2 NO above the board's trip (2.0 or 3.0 A) + 2 NC | not chosen |
| OPEN-A, OPEN-B | two different switches, each worked by its own part of the panel; 2 separate contacts: SR and node | not chosen; SR contacts must suit small currents |
| CLOSED | one contact, to the node | microswitch in hand (`microswitch-spdt`) |
| Magnet | 24 V DC, 0.25 A or less (E), net hold 20 N or less | not chosen |
| K-MAG, magnet driver | the hut's relay K-SV (Omron G2R-2 5 V); no servo here | type known, still to buy |
| Panel, spring, guide, pull rod, damper | opens from every position without power | riley316's area |
| Beams, one on each wall face | hut's 38 kHz beam parts | as huts |
| ES3, ES4 | 2 direct-opening poles, 24 V DC-13 | not chosen |
| ES5 | 6 poles: 2 per hatch, 2 for the master loop | not chosen; may need 2 blocks |

**24 V load per hatch (E):** magnet 0.25 A, SR 0.2 A, K4 coils 0.15 A: **0.6 A**. With the later motor, curtains and edge: about 2 A. Fuse 1 A now, 3 A later.

**Contact loss:** the current passes four K4 contacts. At 3 A the bus loses 0.50 V over 10 m (33 ft), so each contact may have at most about 0.04 ohm to stay inside the 1 V rule. Bench test.

### 2.3 Hatch node pins

One hut controller (Mega) per hatch, without servo and frog relays, on its own 12 V so it still reports after a stop. The hut's table holds, except:

| Pin | Use here | Safe state |
|---|---|---|
| D3 | tap 1, ahead of K4a: "board output live" | dark = DISTRICT DEAD |
| A12 | tap 2, behind K4b: "loop live" | dark = not live |
| D4 (input only) | SR signal contact: released or at rest | open = not proven |
| D5 | magnet supply present after K-MAG, through an opto | |
| D6 | K-MAG coil; coil supply taken **behind** keep-alive relay K-KA | frozen program = magnet off |
| D7 | keep-alive pulse, made in the main loop only | as hut |
| D8 | lamp "you may close" | dark |
| D28, D30, D31 | CLOSED, OPEN-A copy, OPEN-B copy | open = not proven |
| D10, D25, D26, D34, D35 | two beams | tested emitter-off before each close |
| A8 to A11, A13 | node id, five straps | |

Count: the hut's 56, less D9, plus D4, D5 and A13 = **58 of 68** at most. The 24 V side touches the node only through relay contacts and optos.

### 2.4 Closing and opening

1. The command station stops all trains and holds the loop. RONALD checks: no train in either opening, every train at least D from a panel, beams clear and tested, detectors clear. Detectors miss cars without resistor wheels, so all cars need them (D-702).
2. The command station sends "hatch may close" (accessory address, proposed 117 and 118; check for clashes). The node lights its lamp and feeds the magnet.
3. A person pulls the panel shut. Leaving OPEN drops SR, then K4a and K4b: **the loop is dead before the panel reaches the track** (panel overlap at OPEN 30 mm (1 1/4 in) or more, proposed).
4. A broken beam, a lost permit or a dark tap 1 drops the magnet: open.
5. To open: OPEN button, a stop, a push, or RONALD's request. All need less power, never more.
6. A person looks, sets all throttles to 0 and presses reset. SR starts only if both switches read open and K4a and K4b are at rest. Then "clear stop" and "power on" as usual (D-441).

A tripped track or a restarted command station opens a shut hatch. Safe, but privacy is lost.

### 2.5 Dead length

D = run-on + 0.10 m margin; relay time adds millimetres. Dead length each side = D + the length pushed ahead of the last driving loco.

| Speed | Keep-alive | D | BEER-01, 0.45 m | FREIGHT-01, 1.84 m |
|---|---|---|---|---|
| Slow, 0.103 m/s | none | 0.15 m (6 in) | 0.60 m (2.0 ft) | 1.99 m (6.5 ft) |
| Slow | 3 s, assumed | 0.41 m (16 in) | 0.86 m (2.8 ft) | 2.25 m (7.4 ft) |
| 30 scale mph, 0.154 m/s | 3 s, assumed | 0.56 m (22 in) | 1.01 m (3.3 ft) | 2.40 m (7.9 ft) |

- The whole-loop cut meets every row. D stays as the stop distance before each panel. Run-on is **UNVERIFIED**: measure each loco.
- **When laying track,** cut both rails at the FREIGHT-01 distance each side anyway and feed across the cuts. Phase 2 needs separate zones, because kitchen trains must run while a hatch is shut.
- **D-702 (3) beam:** no separate beam relay in Phase 1. The dead loop stops a pushed train too, and K4a and K4b in series cover one weld. This narrows what the host asked for: owner question 3. Zones in Phase 2 need the choice again.
- Limit all approaches to Slow.

### 2.6 Messages

| From | To | Way | Message |
|---|---|---|---|
| Hatch node | Pi (listens only) | CAN, every 100 ms, stale after 250 ms | OPEN, CLOSED, MOVING, FAULT; loop LIVE, SHUT, DISTRICT DEAD, UNKNOWN; beams; permit |
| Command station | Hatch node | DCC accessory on the rails, by tap 1 | may close / must open |
| Later motor board | Pi | station bus addresses 5 and 6 | state, request |

SHUT needs two agreeing proofs: D4 at rest and tap 2 dark. Any disagreement over 250 ms is UNKNOWN: full stop.

### 2.7 Later motor module

One Rev H per hatch, as PR 267. **All six inputs are used, none spare.** SR replaces PR 267's K4 reset stage.

| Rev H | Use |
|---|---|
| IN1, IN2, IN5 | OPEN-A, CLOSED, OPEN-B (IN5 only after JP3 is changed) |
| IN3 | curtains and contact edge clear |
| IN4, IN6 | K1 and K2 at rest; SR at rest |
| LED1, LED2 | close request; hold pulses |
| Fan output | **nothing**: it is on during reset |
| J2, J3, J5, J6 | motor supply through stop, K1 and K2; motor; station bridge; stop status |

Extra per hatch: K1, K2, close timer, trip latch, two light curtains, contact edge, slip clutch. None chosen; a small enough curtain is UNVERIFIED.

## 3. Cable way

No way into the room exists today. Proposed: three closed sleeves in the **fixed** frame beside each opening, never in the panel. Seal the ends; a rated wall needs a listed firestop.

| Sleeve | Carries | Never carries |
|---|---|---|
| T, track | loop bus, detected wires, DCC taps | 12 V, 24 V, data |
| L, low voltage | 12 V pairs, 24 V, stop loop (each its own cable) | track, 120 V |
| D, data | CAN Cat5e; one spare | power |

**120 V goes through none of them.** The electrician brings it in the wall. Keep T 50 mm (2 in) from L and D, crossing at right angles. Use different plug families.

With the cupboard in the room:

| Cable | Wire | Run (E) | Crosses wall |
|---|---|---|---|
| Loop bus, to the far point | 14 AWG, 16 AWG tail at the board | 10 m (33 ft) | yes, T |
| 12 V to nodes at A, B and the hatches | 18 AWG pair, 2 A fuse each | 4 to 7 m | no |
| 12 V to turnout huts | 18 AWG pair | to 12 m (39 ft) | yes if in the lounge, L |
| 24 V to 4 machines | 16 AWG pair, ending on a terminal block | 4 to 8 m | no |
| Hatch 24 V through ES5 and ES3 or ES4 | two 2-core 18 AWG: plus in one, minus in the other | 12 m go and return | yes, L |
| OPEN-A, OPEN-B to SR | 4-core 22 AWG | 5 m | no |
| Magnet, from the hatch terminal to K-MAG | 2-core 20 AWG | 1 m | no |
| CAN | Cat5e, RJ45, one line with 120 ohm at both ends | 25 m | yes, D |
| Station bus | Cat5e, 3-pole screw plug | 10 m | **no** |
| Master stop loop | 4-core, two channels | 25 m | yes, L |

CAN order: cupboard, node A, hatch 1, lounge huts, hatch 2, node B, end. Splitting plus and minus means one crushed cable can defeat only one of the two stop poles.

**Losses:** 18 AWG 12 m at 1.34 A: 0.67 V (5.6 %), under 8 %. 16 AWG 8 m at 3 A: 0.63 V (2.6 %).

## 4. Cupboard

| Test | In the wellness room | Lounge side of W1 | Pool table, corridor wall (E2) | Print area (E1) |
|---|---|---|---|---|
| Loop bus, 1 V at 3 A | 10 m, 14 AWG: 0.50 V | 11 m: 0.55 V | 18 m: 0.90 V, tight | 16 m: 0.80 V |
| 24 V machines | 4 to 8 m, 16 AWG | 6 to 10 m, 16 AWG | 12 to 17 m, 14 AWG | 14 to 20 m, 14 AWG |
| 12 V, 8 % | 18 AWG | 18 AWG | 16 AWG | 16 AWG |
| Cables through a wall | few | all machines | all machines | all machines |
| Phases 2 and 3 | long buses; second booster place likely | same | better | better |
| Heat, about 40 W, 100 W worst (E) | small room, 2.9 x 4.3 m; warms it | open area | open | open |
| Noise | contactor click; no fan | hardly heard inside | fine | fine |
| Moisture | spills and fridge: keep off the floor | none noted | none noted | none noted |
| Who can open it | only when the room is free; lock it | anyone passing; lock it | lock it | lock it |
| Outlet on N17 | yes, at 2.40 m (7 ft 10 in) on the demising wall | none recorded | yes | none recorded |
| Master stop in reach | in the room; a second one outside needed | outside; ES5 inside | not at A or B | not at A or B |
| Keyboard in sight of B | **yes** | no | no | no |

**Advice: in the room**, as a floor-standing or wall cabinet by the door, off the demising wall (taken as a fire separation; no fixings), not under the track, not beside the fridge. Two conditions: a master stop outside the room, and no trains during private use. The second also fits the closed hatches.

**If private use matters more: lounge side.** Cables are nearly as short, but every machine cable crosses the wall and TAKEN needs its own place at B (a wireless keyboard on the receiver in `hardware/parts`, or BOS-1). After D-744, TAKEN no longer releases the train, only the order and the wall lift.

That outlet is 0.1 m above rail height. Ask the electrician for a low one at the cupboard and a cover on the high one.

### 4.1 GFCI groups, for the electrician

| Group | Loads | If it trips |
|---|---|---|
| G1 electronics | Pi, hut 0, stop loop, 4 x 12 V | contactors open: all stops; hatches open |
| G2 track | up to 2 x 15 V, behind K-M | rails dead, nodes still report |
| G3 machines | 6 x 24 V, behind K-M | machines rest, hatches open, loop dead |
| G4 tools | tool outlet only | nothing else |
| Fridge | own circuit and GFCI | not ours; warm beer |

12 V count: hatch nodes 1, turnout huts 1, zone nodes at A and B 2 (D-652). Four GST40A12 leak up to about 1.5 mA; six unknown 24 V supplies may leak 2 mA or more, near a GFCI's 4 to 6 mA limit: measure. Load about 940 W, **7.8 A** (E, with 150 W assumed per machine) of 12 A on a 15 A circuit; N17's breaker is unread. Ask for a circuit of its own.

## 5. Start-up order

1. G1 on: stop loop, 12 V, Pi. Nodes report; loop reads DISTRICT DEAD.
2. Stops released, person presses K-M reset. **Track** supplies start; outputs stay off.
3. A wired delay of about 2 s (proposed), then the **24 V** supplies. This splits the switch-on surge. No machine homes by itself.
4. Hatches are open by spring. SR stays off.
5. Person looks at both hatches, sets throttles to 0, presses reset 1 and reset 2.
6. "Clear stop", then "power on". Tap 2 live: LIVE.
7. Pi confirms where trains are (D-510). Then a person resets each machine.


## 6. Single faults

| Fault | Result | Found |
|---|---|---|
| G1 trips or stop loop loses 24 V | everything stops; hatches open | at once |
| G2 trips | rails dead; machines held by "no train proven" | tap 1 |
| G3 trips, or one hatch's 24 V fails | hatch opens, loop dead | D4, D5 |
| One 12 V supply fails (two hatch nodes) | magnets drop; both silent: full stop | 250 ms |
| Pi fails | command station stops trains (D-441); rails and hatches unchanged | screen |
| Hatch node freezes | K-KA drops, magnet off, silence: full stop | 250 ms |
| K-MAG welds | hatch stays shut, loop dead; stop or push opens it | CLOSED does not break |
| K4a or K4b welds | the other still cuts | SR refuses next reset |
| OPEN-A sticks, or its pair is shorted | OPEN-B still drops SR | SR refuses until both have changed |
| OPEN wire breaks | loop dead | D4 |
| Spring breaks | panel stays put; not proven open, loop dead | no OPEN |
| Panel knocked off OPEN with a train near | loop dead; train runs on up to D and may touch the light panel | D4 |
| One beam reads clear wrongly | permit refused | emitter-off test |
| CAN cut | nodes beyond silent: full stop | 250 ms |
| Loop bus cut or shorted | dead part, or board trips | taps |
| Hatch 24 V cable crushed | fuse blows, or one stop pole lost; the other works | **not by itself**: monthly test of each pole |
| 24 V touches track | loco may run away | separation, plugs; analog mode off (D-438) |

## 7. Bench tests before any track goes through a wall

Opens without power from ten positions. Push force at CLOSED. Residual magnet hold. SR: button held, taped, welded, supply returning. Each K4 held in by hand. K4 contact resistance. Loop dead before the panel reaches the track. Run-on per loco. GFCI leakage and surge. **On site:** headroom at hatch 1 (216 or 316 mm; 8 1/2 or 12 1/2 in), opening for a can on its side, wall ratings, studs, all lengths, both hatches visible from the reset buttons.

## 8. Owner decisions

| # | Question | Options | Advice | What it changes |
|---|---|---|---|---|
| 1 | Hatch in Phase 1 | (a) hand-closed, magnet-held; (b) motor from the start; (c) open frames, panel later | (a) | (b) adds curtains, edge, clutch, timer and about 1.5 A per hatch; (c) no privacy |
| 2 | Without power | open, or closed | open, if no wall is rated | closed would trap a hand or block a train |
| 3 | Dead rails when shut | whole loop, or zones | whole loop in Phase 1, cuts laid for zones | zones take about 4 m in the room; whole loop needs no beam relay (D-702 (3)) |
| 4 | Reset by a person after every opening | yes, or automatic | yes | one walk per opening |
| 5 | Cupboard | in the room, or lounge side | in the room | lounge side if private use matters more |
| 6 | Trains during private use | no, or yes | no | yes needs open hatches |
| 7 | Keep-alive locos through hatches | barred until measured, or allowed | barred until measured | D from 0.15 to 0.41 m |

## 9. Interfaces

| With | They need or give | This part |
|---|---|---|
| Part 1, lift spots and rails | rail-cut relays at A and B sit **behind** K4b; they feed off the loop bus | bus after K4b, trip 2.0 or 3.0 A |
| Part 1 | tap 1 of the A and B nodes must sit **ahead of K4a** | one unswitched DCC pair, 22 AWG, fused, to each node |
| Part 1 | keep spots and the bypass turnouts at least D from a panel | rail cuts at 1.99 m or more each side |
| Part 1 | 12 V and CAN at each zone node | own 12 V supply, 2 A fuse, 18 AWG; RJ45 in and out |
| Part 2, machine boards | 24 V per machine | floating supply, 4 A fuse, 16 AWG pair to a terminal block |
| Part 2 | station bus addresses 1 to 4 | screw plug, Cat5e; 5 and 6 kept for hatches |
| Part 2 | machine stop buttons and their contacts | theirs; supplies lie behind K-M with the 2 s delay |
| Part 2 | no homing when 24 V returns | start-up step 7 relies on it |
| Part 2 | brake and motor currents | needed to confirm 16 AWG and G3 |
| Both | cupboard space and heat of their supplies | needed for the cabinet size |
