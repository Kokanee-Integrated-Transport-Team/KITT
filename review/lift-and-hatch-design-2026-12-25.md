# Lifts and wall hatches, Phase 1: one joined design (proposed)

2026-12-25, for Ron XXIII and the owners. On paper only: nothing is powered, bought or built (D-451). **Everything here is proposed.** (E) = estimate; no length is measured. UNVERIFIED = not proven; the bench test (B-number) is in section 9. Made from part 1 (lift spots), part 2 (machines) and part 3 (hatches and cables). Where this text differs from a part, this text wins; sections 1.1 and 11 say why. A checker's faults are worked in; section 11 lists them.

Places: **A** = Creston end, fridge and track lift, on a bypass. **B** = unloader and wall lift (riley316's BDT-1), on the single main line. "Clear" = no part of a machine in the train's path.

## 1. The design in 15 lines

1. A small controller (zone node) stands at A and one at B. It reads the car's tag and the light beams, and says "can car at spot".
2. The rails at A and at B are a separate piece. Two relays in series feed it.
3. Each of the two relays has its own switch on the machine. Machine not clear, wire broken or power lost: those rails are dead.
4. The rails are made dead **before** the machine moves. This order is kept by the node's program. The wired lock "rails really dead" acts at the edge of the train's path: at A from the zone switch upward, at B from the moment the plates leave "open". If a machine starts too early, its own switches kill the rails.
5. A machine enters the train's path only with two things: rails dead (wired) and the right car in place (the node).
6. Every machine has the same small card beside its Rev H board: stop relay, permission relay, "program is alive" relay, brake output.
7. No stop button and no lock goes through a computer.
8. Without power the track lift and the fridge barrel are held by a brake, and the unloader's plates are opened by a spring.
9. After a stop or a power cut no machine moves until a person presses RESET. RESET never makes the rails live: that takes a new RELEASE from RONALD, after speed 0.
10. The unloader closes on a can only if two sensors agree that the wall lift is at the top and empty.
11. The train leaves when the machine is proven clear and the rails are proven live. It does not wait for a person to take the can (D-744).
12. Each wall hatch is a sliding panel that a spring opens. A person pulls it shut and a magnet holds it. No power means open.
13. While either hatch is not proven open, the whole loop is dead.
14. The cupboard stands in the wellness room, so only track, 12 V, data, stop wires and the hatches' own 24 V (out to their stop buttons and back) cross the wall.
15. It works on paper, with three catches: a machine fault at B stops the whole loop; the locks depend on parts that are not chosen; riley316's machines need switches that his drawings do not have yet.

### 1.1 Where the parts did not fit, and what I chose

| # | Mismatch | Settled as | Why |
|---|---|---|---|
| 1 | "Can car at spot": part 1 gives an opto of 5 mA, part 2 needs a second solid-state relay behind it | One photorelay TLP241A in the node, straight in the machine's permission chain | One part less. Toshiba: 40 V, 2 A, 5000 V isolation, 3 mA to switch on. The type is already in the zone arm design |
| 2 | Both parts ask that RD and CS are "seen off before every visit". Part 2's input tables have no input for it | The machine card sends both back to the node (RDS and CSS, section 4.1). The node checks what it sent | No Rev H input is free. The node has more than 30 free pins. Found on every visit, not once per session |
| 3 | Part 2 feeds K-C1 **and** K-C2 from one wire through both plate switches. One short to 24 V would report "clear" twice | K-C1 from the left plate's switch, K-C2 from the right plate's switch, each on its own wire | Otherwise the two channels at B are really one |
| 4 | Part 1: clear switches "closed only when pressed". Part 2: S-CLR2 at A is closed while not pressed | Part 2's way. S-CLR1 is pressed, S-CLR2 is not | Two different principles. S-CLR1 covers a lost cam on S-CLR2. The node demands that both open and close again in every visit |
| 5 | Part 1 has stop button contacts in the clear lines, part 2 has safety relay contacts | Safety relay contacts 3 and 4 | Four contact blocks per button are then enough |
| 6 | Third beam "car empty" at B was in nobody's pin table | Zone node B, pins D27 and D36 | The hut's third beam position |
| 7 | ES5 with 6 poles (part 3) | ES5 is an ordinary master stop button with 2 poles | The master stop already cuts the hatches' 24 V supplies. Lost: some tenths of a second (E) until the supplies run empty (B13) |
| 8 | Two different relays called K-R | K-R1, K-R2 = rail relays. The machine's "program alive" relay is now **K-RUN** | |
| 9 | Addresses 191 and 201 (part 1), 117 and 118 (part 3) | Address = 100 + node id: hatches 117, 118; **A = 119, B = 120** | One rule, as for the turnouts. 191 and 201 look like signal numbers (node x 10 + 1), and 201 is also a latch number of the command station |
| 10 | RESET at the stop relay and another RESET at the node | One RESET button per station with 3 separate contacts | One press where both machines are in sight. It moves no machine, and it leaves the rails dead: the node dropped K-H at the stop (section 4.1) |
| 11 | Four different safety relays and unnamed K4 relays | One safety relay type for 4 machines and 2 hatches; one relay family (Omron G7SA) for all locks | Fewer spare parts, one test |
| 12 | Hatch rail cuts of 1.99 to 2.25 m on each side do not fit in the room beside A (1.65 m) and B (1.97 m): about 7.6 m needed, about 6.4 m there (E) | On the room side the hatch cut lies at the **far end of the lift's own section**. In Phase 2 that lift section belongs to the hatch's zone | No cut inside a lift section. Phase 1 feeds across all hatch cuts |
| 13 | Four K4 contacts plus four K-R contacts in one path | See 7.2 | |
| 14 | Hatch node pin D4 reads the safety relay in the cupboard; no wire was listed | Wire W32 added | |
| 15 | Part 1 "LOOP DEAD", part 3 "SHUT" | Same fact, seen from two places. RONALD needs both to agree, else UNKNOWN | |
| 16 | When does CS go off? Not said | CS goes off, and is seen off, **before** the rails return | Else the lock would be half open for the next train |
| 17 | Where FREIGHT-01 waits for B | On the lounge side, its whole 1.84 m (6.0 ft) plus D clear of both hatches | The room has no place for it. UNVERIFIED: scale drawing |

### 1.2 What riley316's PR #282 changes

Opened 2026-12-25 05:51 UTC, draft, head 011d1e2. I read its README, SEQUENCE and the electronics and lift pages, not its models.

- The plates do not travel along anything. They close 29.5 mm; the can rolls over at 27.2 mm. "HOME" there is "plates open" here.
- **No switch exists at the closed end.** This design needs one that closes before the can rolls (contact REL). The room is only about 2.3 mm. REL only bridges the last 2 mm; the spring opens the plates in every cycle anyway (5.2). So test first without REL (B9): if the can always finishes its roll when the permission drops as it lands, **leave REL out**. The lock is then simpler.
- His lift parks **3 mm below** the top switch. This design needs both top switches **pressed** while parked, or "at the top" is never true.
- His stop button has 2 contacts and leaves J2 closed. Here it needs 4 contact blocks, and the motor feed is cut in J2.
- **Room needed:** in the open position each plate must stand at least 5 mm (0.2 in, E) outside the largest car outline (45 x 80 mm, D-511), and its switch must let go in the first 2 mm of travel (section 4.1, B25). I found no such figure of his.
- He puts both boards in the tower at the track ("keep it all on top"). The two cards and stop relays do not fit there. My advice: one box for both on the wall below. Question 14.
- His question "who holds the full-tray rule": **the wall lift's own board**. The cart does not leave the top until the tray reads empty.

## 2. Parts (both spots, both hatches, four machines)

State: *in hand*, *ordered*, *proposed* (type named), *not chosen* (ratings only). No prices or sellers were looked up.

| Part | Where | Count | State |
|---|---|---|---|
| Arduino Mega 2560 with hut electronics, no servo and no frog relays | 2 zone nodes, 2 hatch nodes | 4 (plus 2 turnout huts) | proposed; none ordered (D-746) |
| Rev H board | fridge, track lift, unloader, wall lift | 4 of 10. Fallback 6 (second board at B's two machines) | ordered, says riley316 |
| Machine card, hand-wired, about 100 x 80 mm (4 x 3 in) | one per machine | 4 | proposed |
| G7SA-2A2B **12 V** (30 mA) | K-R1, K-R2 at A and B | 4 | proposed |
| G7SA-2A2B **24 V** (15 mA) | K-P 4, K-RUN 4, K-E1 and K-E2 2, K4a and K4b 2 | 12 | proposed |
| G7SA-3A1B 24 V | K-C1, K-C2 at the unloader | 2 | proposed |
| Socket P7SA-10P (board) or P7SA-10F (rail) | one per G7SA | 18 | proposed |
| Omron G2R-2 5 V | K-KA and K-H per zone node; K-KA and K-MAG per hatch node | 8 | proposed (the hut's type) |
| Photorelay TLP241A | CS output | 2 | proposed |
| Safety relay SR: 24 V, two channels with cross-fault detection, monitored manual reset, feedback loop, 4 closing contacts of 4 A at 24 V DC inductive | 4 machines, 2 hatches | 6 | **not chosen** |
| Safety relay and contactors K-M of the master stop, 2 s delay for the 24 V group | cupboard | 1 set | not chosen |
| Power-off brake: 24 V to release, 0.5 Nm or more, 0.5 A or less; at the wall lift **with a hand release lever** | track lift, fridge; wall lift by question 1 | 2 or 3 | **not chosen** |
| 3:1 gear | fridge barrel | 1 | riley316's drawing |
| Plate spring, at least 8 N over the full stroke; magnet links that slip at about 12 N, with a seated contact | unloader | 1 set, 2 links | not chosen; links in riley316's study |
| Optos (transistor output) | RDS and CSS 4, RELS 1, J6 4, feed live 4, wall lift copies 4 (top, lever, beam, hand), "cart at bottom" at the fridge 1, "magnet fed" at the hatch nodes 2 | 20 | not chosen; optocoupler parts exist in `hardware/parts` |
| 74HC123 timer, coil transistors, zeners, diodes | cards | 4 sets | 74HC123 as in the hut |
| Soft charge: 22 ohm resistor, flameproof and fusible, 5 W or more, with a bypass (transistor or relay, 3 A) that a timer closes 0.1 s after the feed comes on | cards, motor feed | 4 | not chosen; replaces the NTC |
| Tap resistors 510 ohm 0.5 W flameproof, two per tap; one fuse per tap 1, about 32 mA, 250 V AC, 674 ohm or less when hot | tap 1 in the cupboard; tap 2 at its source | 6 tap 1, 4 tap 2 (two turnout huts as in the oval) | fuse not chosen (oval U-46) |
| 24 V to 5 V converter for the FLOW panel, 1.5 A or more, on 0V-TLIFT | track lift | 1 | not chosen |
| Relay box of the fridge, off when its 5 V trigger is dark | fridge, if wanted | 1 | not chosen |
| Isolated RS-485 with its own isolated 5 V, 8 mm clear | cards | 4 | not chosen; MAX485 in `hardware/parts` only with a rated isolator |
| Light beams, 38 kHz, hut type | A 2, B 3, hatches 4 | 9 | as huts |
| Light beams, 24 V, output **on** when it sees light, 25 mA or more | wall lift: platform empty, hand clear. The hand beam needs a sender with its own feed wires, for the light-off test | 2 | not chosen |
| Beam Adafruit 2167 | can on train; can between plates; tray | 3 | riley316's list; tray: concept |
| PN532 tag reader | A, B | 2 of those ordered | ordered |
| BD20 | A, B, other blocks | 5 to 7 (E) | 4 in hand |
| Switch contacts, single pole | section 3.5 | about 43 (E) | 16 microswitches in hand, 4 of them for the turnouts. Low-current type needed for board inputs (B12) |
| Stop button, latching, 4 NC blocks | ES1, ES2a, ES2b | 3 | not chosen |
| Stop button, latching, 2 NC blocks | ES3, ES4, ES5, one master outside the room | 4 | not chosen |
| RESET with 3 NO blocks; RESET with 1 NO; HOME A 1 NO (hold); OPEN 1 NC | A and B; hatches; A; hatches | 2; 2; 1; 2 | not chosen |
| Hatch panel, spring, guide, pull rod | hatches | 2 | riley316's area |
| Holding magnet 24 V, 0.25 A or less, lets go below 20 N (4.5 lbf) | hatches | 2 | not chosen |
| 12 V supply GST40A12 | huts 1, hatch nodes 1, node A 1, node B 1 | 4 | type decided (D-633) |
| 24 V supply, Class 2, floating, 3.5 to 4.2 A | machines | 4 | not chosen |
| 24 V supply, floating, 1 A or more now, 3 A with a later motor | hatches | 2 | not chosen |
| Catch trays | 4 transfer points | 4 | design by riley316 |

G7SA read from Omron's sheet J120: 6 A at 30 V DC; 1 A inductive at 24 V DC; coil 30 mA (12 V) or 15 mA (24 V), polarised, pulls in at 75 %; rail contacts open within 10 ms; gold-plated contacts with a 5 V 1 mA reference load, so 12 V 30 mA is no problem for it; contact resistance 0.1 ohm at most. The brake (0.5 A) and motor (1.0 A) are inside it. Coil pin numbers are not read (B1).

## 3. Pin and input tables

### 3.1 Zone node (Mega), A = id 19, B = id 20

| Pin | Dir | Use | Broken wire or reset means |
|---|---|---|---|
| D2, D50 to D53 | | CAN controller | node missing: not proven |
| D3 | in | DCC tap 1, ahead of K4a | DISTRICT DEAD |
| A12 | in | DCC tap 2, behind K-R2, ahead of the BD20 | not LIVE |
| D7 | out | keep-alive pulse, main loop only, to K-KA | outputs off |
| D6 | out | K-H coil, pull-down | rails dead |
| D28, D30 | in | S1, S2: clear lines, 22 k / 10 k divider from 12 V | not clear |
| D31, D4 | in | K-R1, K-R2 rest contacts | not at rest |
| D29 | in | switched 5 V present | fault |
| D18, D19 | serial | tag reader | no tag |
| D10; D25, D26 | out | 38 kHz; beams 1 and 2 on | no light |
| D34, D35 | in | beam receivers 1 and 2 | blocked |
| **D27; D36** | out; in | beam 3, "car empty", **B only** | not empty |
| D32; D11 | in; out | BD20; its self-test | occupied |
| D23 | out | CS photorelay, its light fed from the **K-KA switched** 5 V | no permission |
| **A4, A5** | in | **RDS, CSS**: what the machine really receives; low = on, 10 k pull-up, 10 k in series, so that a touch of 12 V in the cable does no harm | not received |
| **A6** | in | **RELS, B only**: the REL path is fed; wired like A4 | not fed; must be seen fed once in every visit |
| D22 | in | RESET contact, acts on a new press only. It clears a FAULT and **never switches K-H on** | no reset |
| A8 to A11, A13 | in | id, five straps | checked at start |
| D49, A0, A1 | out | block lights, if fitted | dark |

**A: 35 of 68. B: 38 of 68.** D24 stays free (part 1's second CS output is not needed).

Outputs D6 and D23 work only through the keep-alive relay's 5 V. A frozen program therefore gives rails dead **and** permission gone.

### 3.2 Hatch node (Mega), ids 17 and 18

The hut's table without servo and frog, and: D3 tap 1 ahead of K4a; A12 tap 2 behind K4b; D4 safety relay on; D5 magnet fed, **through an opto on the node board** whose light side hangs across the magnet's two terminals (hatch's 24 V, 4 mA; 5 mm (0.2 in) from the node's side); D6 K-MAG (behind K-KA); D8 lamp "you may close"; D28 CLOSED; D30, D31 copies of OPEN-A and OPEN-B; D10, D25, D26, D34, D35 two beams; five id straps. **58 of 68 at most.**

### 3.3 Rev H inputs

Five inputs work (IN5 is not connected as made). Two switches share one input: 2.2 k in series, 4.7 k across contact a, 10 k across contact b, at the switches.

| State | shorted wire | both closed | a open | b open | both open | cut wire |
|---|---|---|---|---|---|---|
| Volts | 0 | 0.60 | 1.35 | 1.81 | 2.07 | 3.3 |

| Socket | Fridge (bus 2) | Track lift (bus 1) | Unloader (bus 3) | Wall lift (bus 4) |
|---|---|---|---|---|
| IN1 a, b | barrel HOME; LOAD | bottom; waiting place (free now) | plate open left; right (from K-C1, K-C2 rest contacts) | bottom; top (opto behind top A) |
| IN2 a, b | door closed; can waiting | can on cart; guard | plate in left; right | empty by lever; empty by beam (optos) |
| IN3 a, b | outlet jammed; cart at bottom (opto) | top; zone switch Z2 | closed end; REL | hand clear (opto); **tray empty** |
| IN4 | feed live | can on train (beam) | can between plates (beam) | guard; free |
| IN6 a, b | thermistor, alone | feed live; permission | feed live; permission | feed live; permission |
| Used of 10 | 8 | 8, 9 with waiting place | 9 | 9 |

Contact b is the one at 0 V. A sensor with a transistor to 0 V (Adafruit 2167, at the tray) can only be b. That sensor reads "empty" on a cut wire, so the program accepts "tray empty" only if the last can broke the beam.

These inputs only inform the program. Every lock has its own contacts. If the two-switch input fails its test (B2), the unloader and wall lift get a second Rev H each for inputs.

Outputs: J3 motor. J7 (fan) = alive pulse. **J9 (LED2) = brake**; free at the unloader. J8 = lamps at the track lift and wall lift; at the fridge it is the trigger of the fridge's relay box (5 V through 330 ohm, low at start). The FLOW panel is the last part of the track lift's lamp chain for **data only**: its 5 V comes from its own converter, because the 3 A converter of Rev H cannot carry the 202 lamps and the panel. J6 = stop status from an opto. J5 = data to the card. J2 = motor feed through the card.

Rules for the program of every machine board (proposed):

- **No pulses on J7 while J6 reads "stop", nor after a start until J6 reads "run".** Otherwise K-RUN stays in and blocks RESET.
- A program start always means "position lost", also if J6 already reads "run": no move until a person has looked and RONALD orders the slow homing.
- "Feed live" off **at rest** is normal (unloader after each can, wall lift while the plates are closed). Off **while stepping** means position lost.
- After "feed live" comes back: wait 0.3 s, then switch the driver on.
- Track lift: until the bottom switch has been seen after a start, only "down" is accepted.

### 3.4 Machine card, terminals

24 V in; J2 out and back; brake; J5 (4 wires); J6; J7; J9; stop button (2 channels); RESET; **RD in and out; CS in and out; RDS, CSS, RELS (B), node 0 V**; clear lines 1 and 2 through SR-3 and SR-4 (A and B only); station bus (3 poles); machine switches; optos for copies. The node's 0 V touches the card only on the far side of optos and contacts, 5 mm (0.2 in) from the rest.

### 3.5 Contacts, single pole each

One contact never serves two different 0 V. That sets the count.

| Machine | Contacts |
|---|---|
| Track lift, 10 (12 with the waiting place) | bottom 3 (S-CLR1; fridge chain; board), top 1, Z1 1 (chain), Z2 2 (S-CLR2; board), guard 2, can on cart 1 |
| Fridge, 7 | HOME 2, LOAD 1, door 2, can waiting 1, jam 1 |
| Unloader, 9 | plate open 2 (K-C1; K-C2), plate in 2, closed end 1, REL 2, links seated 2 |
| Wall lift, 7 | top A, top B, lever, bottom, below hand-over zone, guard 2 |
| Each hatch, 5 | OPEN-A 2, OPEN-B 2, CLOSED 1 |

S-CLR1 and S-CLR2 sit on two separate brackets, with two separate cams.

## 4. Circuits and wires

### 4.1 Rail cut and permission, same pattern at A and B

```
RAILS   board - K4a - K4b - loop bus - K-R1 - K-R2 - tap 2 - BD20 - dead section   (both rails)

NODE    12 V -0.25 A-+- SR-3 - S-CLR1 -(S1)- K-H pole 1 - K-R1 coil - node 0 V
                     +- SR-4 - S-CLR2 -(S2)- K-H pole 2 - K-R2 coil - node 0 V

A       24 V -+- Z1 (closed below the zone) ------------------ D -+- guard - K-P coil - 0V-TLIFT
              +- RD (K-R1 rest, K-R2 rest) - P1 -+- CS - P2 -- D -+
                                                 +- HOME A --- D -+

B       24 V -+- K-C1 - K-C2 (both plates open) --------------- D -+- link L - link R - K-P coil - 0V-UNL
              +- RD - P1 -+- CS - P2 - K-E1 - K-E2 ------------ D -+
                          +- REL (can past the release point) - P3 - D -+

FRIDGE  24 V -+- barrel HOME -------------+- door - K-P coil - 0V-FRIDGE
              +- track lift cart at bottom +
WALL L. 24 V - hand beam output -+- below hand-over zone -+- guard - K-P coil - 0V-WLIFT
                                 +- K-C1 - K-C2 ----------+

READY   (wall lift's 24 V)  top A - lever empty - K-E1 coil    |   beam empty - top B - K-E2 coil

MOTOR   24 V - F1 3 A - D1 - J2.1 - SR-1 - K-P - K-RUN - (22 ohm, bypassed after 0.1 s) - J2.2
BRAKE   24 V - 1 A - SR-2 - K-P - K-RUN - coil - transistor (J9) - 0 V
SR      reset path: RESET - K-RUN rest contact
```

P1 lights the RDS opto, P2 the CSS opto and P3 the RELS opto (about 4 mA each) back to the node. The diodes D stop one path from feeding another. RDS **on while the rails are LIVE** = shorted lock: FAULT. CSS on while CS is off = FAULT. **RELS on while the plates are open (S1 and S2 closed) = FAULT**, seen before GO: CS alone would not help, because the REL path goes past it, so RONALD gives no GO and the train is held. RDS off while HELD = machine off: no CS, not latched.

**What may close K-H (rule for the node, proposed).** Without K-H the rails cannot come back.

| K-H | When |
|---|---|
| closes | only on RELEASE, and only if S1 and S2 are closed, K-R1 and K-R2 are both at rest and no FAULT stands. RONALD sends RELEASE only after speed 0: after a planned HOLD to the train standing there, after a stop, a fault or a start to **every** loco |
| opens within 20 ms and **stays open** | on HOLD; **if S1 or S2 opens or a K-R rest contact closes without a HOLD**; if tap 1 or tap 2 is dark for 250 ms; on FAULT; at every start. The first 250 ms after RELEASE do not count, that is the time the relays need. The node keeps the reason (HOLD, by itself, LOOP DEAD) and sends it until the next RELEASE |
| is not touched | by RESET (D22) |

So if a stop is pressed, the 24 V fails or the plates move while a train passes, the rails die by the wires and stay dead: state HELD, with "not by HOLD" in the frame. Neither RESET nor a spring that opens the plates again can start the train standing there. Cutting is wired; only "stay dead" rests on the node's program, and a frozen node cuts by K-KA. B24 proves it. A wired version is possible: one relay for each clear line that holds itself in and is set only by a RELEASE pulse, so two more relays for each spot. Not drawn; question 18.

**HOME A.** The wires permit any movement while the button is held, with the rails dead. That it only goes down is the program's work: RONALD orders only "down", and the board refuses "up" until it has seen the bottom switch. The person holding the button looks at the shaft and lets go if it is wrong. The button is used only after a start, before the cart has been homed.

**Plates and a passing train.** With the plates open, K-P is fed even if the rails are live. A wrong start of the plates is stopped by the plate-open switches: they drop K-C1 and K-C2, and these drop K-P and the rails. Until the motor stands still the plate runs on about 3 mm (E: 0.1 s at 30 mm/s, speed UNVERIFIED), after at most 2 mm for the switch to let go. Hence the 5 mm of 1.2 (B25).

**Hand beam of the wall lift.** Its sender is fed by a small transistor on the card that works from the same "program alive" signal as K-RUN. Before each descent the program stops its pulses for 0.3 s: K-RUN drops, the sender goes dark and "hand clear" must go off. If it stays on, the beam's output is stuck: FAULT, no descent. This needs no further output of the board. The cart stands at the top meanwhile. It stands there without motor power in every unloading too, because the closed plates take its K-P away: so its hold (brake, or friction if B7 passes) is used every time.

K-RUN: the program toggles J7 from its main loop. If the pulses stop for about 0.1 s, motor and brake feed drop. Steady high or low also counts as stopped.

**Soft charge.** Every time the feed closes, an empty 470 uF capacitor on the board must be filled. At the unloader this happens after **every** can. Through 22 ohm it draws at most 1.1 A and is full in 0.05 s. The NTC of part 2 is still warm after a few seconds and would hardly limit. Bypass stuck closed: the board may restart, position lost. Bypass stuck open: weak motor, the board misses its switch in time and stops. With a shorted board as well, the resistor burns open and does not catch fire (flameproof type).

### 4.2 Hatch circuit

```
Hatch n 24 V -1 A- ES3 or ES4 (one pole in plus, one in minus) -+- SR supply
                                                                +- OPEN button - K-MAG - magnet with diode
SR channel 1 = OPEN-A     SR channel 2 = OPEN-B
SR start = RESET + K4a rest + K4b rest
K4a coil: hatch 1's 24 V - SR1-1 - SR2-1 - coil       K4b coil: hatch 1's 24 V - SR1-2 - SR2-2 - coil
```

Leaving OPEN drops the safety relay, then K4a and K4b, before the panel reaches the track. The panel overlaps its OPEN switches by 30 mm (1 1/4 in) or more. Each K4 has two rest contacts: one for each hatch's start path.

K-MAG has the node's 5 V on its coil only; its contact and the opto for D5 are on the hatch's 24 V.

After RESET 1 and RESET 2 the loop is fed again if the command station is still on. So the command station must switch its output off at LOOP DEAD, and a person sets all throttles to 0 before RESET (5.3). This is a program's work: listed as weak in section 6.

### 4.3 Every wire

All lengths (E). "Contact" = no voltage of its own. Worst current = in normal use; a short is limited by the fuse named or by the board's own resistor.

**Connector codes** (families proposed, part numbers not chosen; each crimp must be read against its wire size):

| Code | Connector |
|---|---|
| T | fixed screw terminal on the card, relay socket, safety relay, supply or terminal block, wire end with ferrule |
| C5 | pluggable screw terminal, 5.08 mm, 2 poles: only for 12 V on node boxes, as in the hut |
| C3 | pluggable screw terminal, 3.81 mm, coded: only for DCC taps on node boxes, as in the hut |
| KK | Molex KK 254 class: 4 poles for node plugs M1a and M1b; 2 or 6 poles for RESET, D4, D8 and the hatch switches |
| MF | Mini-Fit class, 4.2 mm, 4 poles: node plug M2 only, fits nothing else on the box |
| XH | JST XH on Rev H (fixed by the board) and on the node for the reader; 22 AWG at most |
| PH | JST PH class, 4 poles: BD20, as in the hut |
| IDC | boxed 2 x 4 header: light beams (8 wires) |
| RJ | RJ45 |
| S | soldered or crimped at the switch, magnet, sensor or rail |

Before use every plug of a box is tried in every other socket, as on the oval: none may seat, except M1a and M1b.

**Track, 12 V, data and node wires**

| # | From | To | Ends | Wire | Voltage, worst current | Length |
|---|---|---|---|---|---|---|
| W1 | command station or booster output | K4a, K4b, cupboard | board's own plug; T | 16 AWG tail | DCC 15 V, trip 2.0 or 3.0 A | 0.5 m |
| W2 | K4b | loop bus to the far point, sleeve T | T; T | 14 AWG pair | same | 10 m (33 ft) |
| W3 | loop bus at A and B | K-R1, K-R2 in the node box, then BD20 and section | T; T at the box; feeders S on the rail | **16 AWG** to the relays and on to the section; feeders 20 AWG under 0.3 m | same | 2 m each |
| W4 | terminal ahead of K4a: **two 510 ohm resistors and a fuse (about 32 mA) for each node, in the cupboard** | tap 1 of nodes A, B, 17, 18 and the two turnout huts | T; C3 | 6 separate 22 AWG pairs, sleeve T | DCC 15 V, 10 to 14 mA each; **a short can pass about 15 mA** (30 mA through one resistor alone) | 4 to 12 m |
| W5 | behind K-R2 (A, B); loop bus (17, 18): two 510 ohm resistors at this end | tap 2 of the same node | T; C3, other code than tap 1 | 22 AWG pair | 14 mA | 0.5 m |
| W6 | 12 V supply A; B | node 12 V plug | T; C5 | 18 AWG pair, 2 A fuse | 12 V, 0.56 A | 4 to 7 m (23 ft) |
| W7 | 12 V supply hatches | nodes 17 and 18 | T; C5 | 18 AWG pair each, 2 A fuse each | 12 V, 0.6 A | 4 to 7 m |
| W8 | 12 V supply huts | turnout huts, sleeve L if in the lounge | T; C5 | 18 AWG pair each, 2 A fuse each | 12 V, 1.34 A | to 12 m (39 ft) |
| W9 | CAN adapter, cupboard (120 ohm) | node A, 17, lounge huts, 18, node B (120 ohm plug) | T; RJ in and out | Cat5e, sleeve D | isolated 5 V level | 25 m (82 ft) |
| W10a | node plug M1a: 12 V, S1, RDS, node 0 V | card A or B, clear line 1 | KK; T | **own** 4-core 24 AWG | 12 V 30 mA; RDS 5 V 0.5 mA | 2 to 3 m |
| W10b | node plug M1b: 12 V, S2, CSS; RELS at B, free at A | same card, clear line 2 | KK; T | **own** 4-core 24 AWG | 12 V 30 mA; CSS, RELS 5 V 0.5 mA | 2 to 3 m |
| W11 | node plug M2: RD pair, CS pair | same card | MF; T | 4-core 24 AWG | machine's 24 V, 30 mA (K-P 15, three optos 12) | 2 to 3 m |
| W12 | node | reader; beams | XH, pin header on the reader; IDC, S | 24 AWG 4-core; 8-core | 5 V, 0.18 A; under 0.1 A | 1 m or less |
| W13 | node BD20 plug | BD20 | PH; T | 24 AWG 4-core | 5 V, under 0.05 A | 0.5 m |
| W14 | SR-3, SR-4 on card A | S-CLR1 (bottom), S-CLR2 (Z2) and back | T; S | 2 x 2-core 24 AWG, one per bracket | node's 12 V, 30 mA | 2.5 m |
| W15 | card B | K-C1 and K-C2 contacts on the same card | soldered | on the card | node's 12 V, 30 mA | 0.1 m |
| W16 | card B 24 V | plate-open left - K-C1 coil; plate-open right - K-C2 coil | T; S | 2 separate 2-core 24 AWG | 24 V, 15 mA | 3 m |
| W27 | RESET A; RESET B, 3 NO each | two SR and the node's D22 | T; T at SR, KK with 2 poles at the node | 3 x 2-core 24 AWG | 24 V twice, 5 V 0.5 mA | 2 m |

If M1a and M1b are swapped, CSS lights before CS: seen at the first visit. If S1 and S2 touch inside a box, one closed switch feeds both relays; the wires no longer lie in one cable, and B11 tests the boxes.

**Power and motion, each machine on its own 0 V**

| # | From | To | Ends | Wire | Voltage, worst current | Length |
|---|---|---|---|---|---|---|
| W17 | four 24 V supplies, cupboard | terminal block at each machine | T; T | 16 AWG pair, 4 A fuse | 24 V: fridge 2.0, track lift 3.0, unloader 1.6, wall lift 2.2 A | 4 to 8 m (26 ft) |
| W18 | terminal block | Rev H J1; card | T; T | 16 AWG; 20 AWG behind 1 A fuses | 24 V; 1.8 A; under 1 A | 0.3 m |
| W19 | card, motor path out and back | J2 | T; XH 2, marked | 22 AWG | 24 V, 1.0 A | under 0.3 m |
| W20 | card | brake | T; brake's own leads on T | 20 AWG pair | 24 V, 0.5 A | 2 m |
| W21 | Rev H J3 | motor, each coil twisted | XH 4; motor's own plug or T | 22 AWG x 4 | 24 V chopped, 1.2 A setting or less | 1 to 3 m |
| W38 | card | safety relay module: contacts 1 to 4, two channels, reset, supply | T; T | 20 AWG motor and brake, rest 24 AWG; node's 12 V wires (contacts 3, 4) apart | 24 V, 1.0 A; 12 V, 30 mA | 0.3 m |
| W39 | terminal block, 1 A fuse | FLOW panel's own 24 V to 5 V converter, then the panel | T; T, panel's own plug | 20 AWG pair; 5 V side 18 AWG, short | 24 V 0.3 A; 5 V 1.1 A (E) | 1 m |

**Contacts in the wired permission chains (24 V of the machine that owns the chain)**

| # | From | To | Ends | Wire | Voltage, worst current | Length |
|---|---|---|---|---|---|---|
| W22 | track lift, third bottom contact | fridge card | S; T | 2-core 24 AWG | fridge's 24 V, 19 mA (K-P 15, opto 4) | 2 m |
| W23 | wall lift: ready 1, ready 2, return | K-E1, K-E2 coils on the unloader card | T; T | 3 cores; ready 1 and ready 2 not side by side | wall lift's 24 V, 15 mA each | 3 m, or in one box |
| W24 | K-C1, K-C2 second contacts in series | wall lift's K-P chain | T; T | 2 cores | wall lift's 24 V, 15 mA | same |
| W40 | track lift: zone switch Z1 | track lift card | S; T | own 2-core 24 AWG | 24 V, 15 mA | 2.5 m |
| W41 | track lift: guard, contact 1 | track lift card | S; T | 2-core 24 AWG | 24 V, 15 mA | 2 m |
| W42 | HOME A button | track lift card | T; T | own 2-core 24 AWG | 24 V, 15 mA | 2 m |
| W43 | fridge: barrel HOME, contact 1 | fridge card | S; T | 2-core 24 AWG | 24 V, 15 mA | 2 m |
| W44 | fridge: door, contact 1 | fridge card | S; T | 2-core 24 AWG | 24 V, 15 mA | 2 m |
| W45 | unloader: REL, contact 1 | card B, P3 | S; T | **own** 2-core 24 AWG | 24 V, 19 mA (K-P 15, opto 4) | 3 m |
| W46 | unloader: links seated, left and right, in series | card B | S; T | 2 x 2-core 24 AWG | 24 V, 15 mA | 3 m |
| W47 | wall lift: top A; lever, in series | wall lift card, ready 1 | S; T | 2 x 2-core 24 AWG | 24 V, 23 mA (K-E1 15, two optos 8) | 2 m |
| W48 | wall lift: platform beam (feed, out, 0 V; sender feed), then top B | wall lift card, ready 2 | sensor's plug, S; T | 3-core and 2-core for the beam, 2-core for top B | 24 V, feed under 50 mA (E), out 19 mA | 2 m |
| W49 | wall lift: hand beam (feed, out, 0 V); **its sender on its own pair** | wall lift card | sensor's plug; T | 3-core; 2-core 24 AWG | 24 V, feed under 50 mA (E), out 19 mA | 2 m |
| W50 | wall lift: "below hand-over zone" | wall lift card | S; T | 2-core 24 AWG | 24 V, 15 mA | 2 m |
| W51 | wall lift: guard, contact 1 | wall lift card | S; T | 2-core 24 AWG | 24 V, 15 mA | 2 m |

**Rev H leads (information and outputs, machine's 0 V)**

The three ladder resistors of an input sit at the switch nearest the board; between switch a and switch b runs one more pair. Contacts that come from the card (relay rest contacts, optos) have their resistors on the card.

| # | From | To | Ends | Wire | Voltage, worst current | Length |
|---|---|---|---|---|---|---|
| W52 | fridge switches: HOME 2 and LOAD; door 2 and can waiting; jam (with the card's opto as b) | J21; J22; J23 | S (jam by way of the card, T); XH 2 | 3 x 2-core 24 AWG | 3.3 V, 0.3 mA | 2 m |
| W53 | track lift switches: bottom 2 and waiting place; can on cart and guard 2; top and Z2 board contact | J21; J22; J23 | S; XH 2 | 3 x 2-core 24 AWG | 3.3 V, 0.3 mA | 2.5 m |
| W54 | unloader switches: plate in left and right; closed end and REL 2 | J22; J23 | S; XH 2 | 2 x 2-core 24 AWG | 3.3 V, 0.3 mA | 3 m |
| W55 | unloader card: K-C1 and K-C2 rest contacts | J21 | T; XH 2 | 24 AWG pair | 3.3 V, 0.3 mA | under 0.3 m |
| W56 | wall lift: bottom switch with opto "top" as b; optos lever and beam; opto "hand clear" with the tray sensor as b | J21; J22; J23, by way of the card | S, T; XH 2 | 24 AWG pairs | 3.3 V, 0.3 mA | 2 m; 0.3 m |
| W57 | card: optos "feed live" and K-P rest contact (all but the fridge); fridge: thermistor alone | J26 | T or S; XH 2 | 24 AWG pair | 3.3 V, 0.3 mA | 0.3 m; 2 m |
| W58 | fridge: opto "feed live"; wall lift: guard, contact 2 | J24, poles SIG and GND | T or S; XH 3 | 24 AWG pair | 3.3 V, 0.3 mA | 0.3 m; 2 m |
| W59 | beam "can on train" (track lift), "can between plates" (unloader), Adafruit 2167 | receiver: J24, JP2 bridged to 5 V; sender: 5 V of the card | S; XH 3, T | 3-core; 2-core 24 AWG | 5 V, 20 mA; signal 3.3 V | 2.5 m |
| W60 | tray sensor, Adafruit 2167 | wall lift card (5 V, 0 V, signal; sender 5 V, 0 V) | S; T | 3-core; 2-core 24 AWG | 5 V, 20 mA; signal 3.3 V | 2 m |
| W61 | card, opto "stop relay is on" | J6 | T; XH 2 | 24 AWG pair | 3.1 V, 0.7 mA | under 0.3 m |
| W62 | J7 (5 V and switched side) | card, input of the K-RUN timer, 1 k to 5 V there | XH 2; T | 24 AWG pair | 5 V, 5 mA | under 0.3 m |
| W63 | J9, data and 0 V only, pole 1 empty | card, brake transistor (not at the unloader) | XH 3; T | 24 AWG pair | 5 V through 330 ohm, 1 mA | under 0.3 m |
| W64 | J8: track lift 202 lamps, then **data and 0 V only** to the FLOW panel; wall lift lamps; fridge relay box (data and 0 V) | lamps, panel, box | XH 3; own plugs | 22 AWG 3-core; 24 AWG pair to panel and box | 5 V, under 3 A together with the board (lamp limit in the program); trigger 5 V through 330 ohm | 1 to 3 m |
| W29 | Rev H J5 | card | XH 4; T | 4 wires, glued or keyed (J3 has the same plug) | 5 V, machine's 0 V | under 0.3 m |

**Stop buttons, hatches, station bus**

| # | From | To | Ends | Wire | Voltage, worst current | Length |
|---|---|---|---|---|---|---|
| W25 | ES1, 4 NC | track lift SR; fridge SR | T; T | 2 x 4-core 22 AWG, one per machine | each machine's 24 V, SR input current (not chosen) | 2 m |
| W26 | ES2a (pick-up) in series with ES2b (unloader), 4 NC each | unloader SR; wall lift SR | T; T | 2 x 4-core 22 AWG | same | 2 + 3 m |
| W28 | Pi RS-485 adapter (behind a USB isolator) | cards 1, 2, 3, 4 in a line; 120 ohm at both ends | T; 3-pole screw plug, 3.5 mm | Cat5e: one pair, one reference wire | 5 V level, bus 0 V only | 10 m |
| W30 | hatch 24 V supply | ES3 or ES4 and back, sleeve L | T; T | two 2-core 18 AWG: plus in one, minus in the other | 24 V, 0.6 A, 1 A fuse | 12 m there and back |
| W31 | OPEN-A, OPEN-B | SR1 or SR2 in the cupboard | S; T | 4-core 22 AWG | hatch's 24 V, SR input current (not chosen) | 5 m |
| W32 | SR1 or SR2 contact 3 | node 17 or 18, pin D4 | T; KK, 2 poles | 2-core 24 AWG, own cable | node's 5 V, 0.5 mA | 5 m |
| W33 | SR1, SR2 contacts 1 and 2; K4a, K4b rest contacts, one set for each hatch | K4a, K4b coils; start path of SR1 and of SR2 | T; T | 20 AWG in the cupboard | coils: hatch 1's 24 V, 15 mA each; start paths: each hatch's own 24 V | 0.5 m |
| W34 | hatch 24 V, OPEN button, K-MAG in the hatch node | magnet; D5 opto across it, on the node board | T; T at the node box, S at the magnet | 2-core 20 AWG | 24 V, 0.25 A, opto 4 mA | 1 m; feed 5 m |
| W35 | hatch switches, second contacts | node 17 or 18 | S; KK, 6 poles | 6-core 24 AWG | node's 5 V, 0.5 mA | 1 m |
| W36 | RESET 1, RESET 2 | SR1, SR2 | T; T | 2-core 22 AWG each | hatch's 24 V | 5 m |
| W65 | hatch node D8, 220 ohm on the board | lamp "you may close" | KK, 2 poles; S | 2-core 24 AWG | node's 5 V, 15 mA | 1 m |
| W37 | master stop loop, all master buttons and ES5 | safety relay of K-M | T; T | 4-core, two channels, sleeve L | 24 V, relay input current (not chosen) | 25 m (82 ft) |

Hatch node beams, taps, 12 V and CAN: W12, W4, W5, W7 and W9. Block lights at A and B, if fitted: as in the hut. Inside the cupboard, the mains side and the track supplies are not in this table; they belong to the track plan.

**Named 0 V, none joined to another, to the rails or to earth:** node A, node B, node 17 and node 18 (these two share one supply), huts, 0V-FRIDGE, 0V-TLIFT (also the FLOW panel and its converter), 0V-UNL, 0V-WLIFT, hatch 1, hatch 2, station bus, CAN bus, stop loop, track.

**Sleeves** beside each opening, in the fixed frame: T (track, tap 1), L (12 V, 24 V, stop), D (data). 120 V in none. T at least 50 mm (2 in) from the others.

### 4.4 Length of the dead rails

Slow (0.103 m/s, 8 in in 2 s). Nothing measured.

| Section between cuts | No keep-alive | 3 s keep-alive |
|---|---|---|
| A, both ways | 1.13 m (44 in) | **1.65 m (65 in)** |
| A, one way | 0.88 m (35 in) | 1.14 m (45 in) |
| B, both ways, FREIGHT-01 never pushed | 1.45 m (57 in) | **1.97 m (78 in)** |
| B, one way | 1.16 m (46 in) | 1.42 m (56 in) |
| Hatch, each side, FREIGHT-01 | 1.99 m (6.5 ft) | 2.25 m (7.4 ft) |

Cut both rails, opposite each other, when the track is laid. A at 1.65 m needs about 2.39 m clear between its two turnouts. Lift spots and turnouts stay at least D from a hatch panel: 0.15 m without, 0.41 m (16 in) with a 3 s keep-alive.

**The main beside A is 61 mm away.** If the lift's arm or can reaches over it, the main needs the same cut. UNVERIFIED (B15). This must be known before the track is laid.

## 5. The proof chains

States of a spot: **LIVE** (both relays in, tap 2 sees power), **HELD** (both at rest, tap 2 dark), **MACHINE** (HELD, and a clear line is open), **DISTRICT DEAD**, **LOOP DEAD** (a hatch is shut; the node drops K-H), **FAULT / UNKNOWN**. RONALD treats every state except LIVE as occupied: a detector on dead rails always reads empty. A frame older than 250 ms is UNKNOWN.

HOLD and RELEASE go from the command station over the rails to 119 or 120, three times. RONALD acts on the reported state, never on having sent. **LIVE ends by itself, never begins by itself:** if a clear line opens without a HOLD, the state becomes HELD, and only a new RELEASE ends it (section 4.1). RONALD then holds all trains and tells a person.

### 5.1 Loading at A

| # | Step | What proves it | Kind | Proof missing |
|---|---|---|---|---|
| 1 | Order. Fridge gives a can to the cart | cart at bottom (own contact in the fridge's chain); door closed | wired | barrel cannot leave HOME |
| 2 | Can is on the cart | "can on cart"; "outlet jammed" off | program | order held, a person looks |
| 3 | Spot is ready for the train | S1 and S2 closed; RELEASE; relays in; tap 2 live; RDS off | wired + node | train is not sent |
| 4 | BEER-01 comes at Slow, route locked | turnout contacts | wired + program | train is not sent |
| 5 | Right car, right place | own tag read now; inner beam blocked, outer clear, 0.5 s; each beam seen both ways since the last visit | node | leg timeout, train held |
| 6 | Speed 0, HOLD: rails go dead | K-R1 and K-R2 at rest, tap 2 dark, within 250 ms | wired | FAULT, latched |
| 7 | Machine sees "rails dead" | RDS on, CSS still off | wired, checked | no CS; order held |
| 8 | Train still in place 0.5 s after the rails died | beams, tag | node | no CS |
| 9 | "Can car at spot": CS on, CSS on | the above, all the time | node | no permission |
| 10 | GO for this order | RONALD, station bus | program | nothing moves |
| 11 | Cart rises. At the zone switch it needs RD **and** CS | K-P | **wired** | motor off, brake on, cart stops below the train |
| 12 | Can is on the car | beam "can on train", "can on cart" off | program | one alarm, train held |
| 13 | Cart goes down to the bottom | Z2 changed back, bottom switch, S1 and S2 closed; both were seen open in this visit | wired | rails stay dead |
| 14 | CS off | CSS off | node | FAULT |
| 15 | DONE; speed 0 sent again; RELEASE | relays in, RDS off, tap 2 live, state LIVE | wired + node | train held |
| 16 | **Train leaves** | block and next route free | RONALD | train held |
| 17 | HOLD again when the section is free | detector (self-test good) and both beams clear for 3 s; then K-R1, K-R2 at rest | wired + node | FAULT; no new train is sent to A |

**HELD is the rest state of A.** Its rails are live only from step 3 to step 17. The main beside it stays live, unless B15 says it needs the same cut.

If the car moves or the node stops during 11 to 13, CS drops: a cart in the zone stops and is braked. The rails stay dead by the machine's own switches. S1 may be open while S2 is closed for the cart's travel, 30 s at most (E).

### 5.2 Unloading at B

| # | Step | What proves it | Kind | Proof missing |
|---|---|---|---|---|
| 1 | Wall lift at the top and empty | ready 1 (top A, lever) **and** ready 2 (top B, beam); both changed since the last can | wired | train is not sent; unloader cannot close |
| 2 | Plates open, spot LIVE | K-C1, K-C2 | wired | rails dead; every train waits outside |
| 3 | Train arrives, tag, beams, speed 0, HOLD, RDS, CS | as loading 4 to 9 | as there | as there |
| 4 | GO. Plates close | K-P through RD + CS + ready 1 + ready 2; links seated | **wired** | motor off, spring opens the plates |
| 5 | Can lifted. Any proof lost now | | wired | plates open, can goes back down onto the car |
| 6 | REL closes, then the can rolls to the platform | K-P now held by RD + REL; RELS on | wired | feed drops, spring opens the plates, a person looks |
| 7 | **Can has arrived.** The program stops stepping and switches the motor driver off | lever **and** beam both say "not empty"; beam 3 at the node says "car empty" | program | "can lost": no DONE, rails stay dead, a person looks. The can may lie in the train's path |
| 8 | **The spring opens the plates**, not the motor. After about 2 mm REL opens; ready 1 and 2 are already gone, so K-P drops and the motor feed is off. When both plates are open, K-P and the feed come back through the soft charge | RELS off, then left: K-C1, right: K-C2, within 3 s (E) | wired | rails stay dead, no DONE, a person looks |
| 9 | CS off, CSS off; DONE; speed 0; RELEASE | relays in, tap 2 live, LIVE | wired + node | train held |
| 10 | **Train leaves.** No TAKEN needed (D-744) | RONALD | program | train held |
| 11 | Wall lift goes down | tray empty (its own board); unloader clear; light-off test of the hand beam good, then hand clear; guard | wired + program | cart waits at the top with the can; next order waits |
| 12 | Person takes the can, types TAKEN; the cart returns | tray sensor; TAKEN closes the order | person | next order waits |

The node's part adds about 1.5 s per visit (E).

**The return by spring is the normal return, with every can.** The good side: the safety spring is proven in every cycle, and so is the drop of K-P. The price: spring, rack and motor must allow it easily (B8), and the motor feed is cut and closed again every time (B4). A driven return needs one more relay that holds K-P from REL until both plates are open; it would also take the ready proof out of the lock for the whole return. I do not advise it.

While the plates are closed, the wall lift has no motor power either (its K-P needs K-C1 and K-C2). Its platform must stand still while the can lands (B7).

### 5.3 Shutting and opening a hatch

1. All trains stop and are held. No train in an opening; every train at least D from a panel; beams clear and tested with their light off.
2. "May close" (117 or 118): lamp on, magnet fed.
3. A person pulls the panel shut. OPEN-A and OPEN-B open: loop dead, then the panel reaches the track.
4. To open: OPEN button, stop button, a push, or loss of power. All need less power, never more.
5. The command station has switched its output off when it saw LOOP DEAD. A person looks, checks that, sets all throttles to 0 and presses RESET. The safety relay starts only if both OPEN switches are closed and K4a and K4b are at rest.
6. "Clear stop", "power on" (D-441). B needs a new RELEASE; A stays HELD until the next beer train.

Trains do not run while the room is in private use (question 8).

### 5.4 Switching on

1. Electronics on. Nodes report DISTRICT DEAD.
2. Stops released, master reset: track supplies, then after 2 s the 24 V supplies. Nothing moves. The rails at A and B are dead.
3. Speed 0 to every loco and all throttles at 0. RESET 1, RESET 2 at the hatches; "clear stop"; "power on".
4. RONALD and a person agree where every train is (D-510). A train standing on the dead rails at A or B is confirmed by eye.
5. The person presses RESET A and RESET B. The boards are not pulsing J7 yet, so K-RUN is at rest and the safety relay accepts RESET. J6 then reads "run", the pulses start, and the boards check "feed live". Rails at A and B stay dead. Machines may now home slowly, on RONALD's order only.
6. A cart left in the train's path is lowered with HOME A held down.
7. Speed 0 to every loco again, then RELEASE for B. A gets its RELEASE with the first beer train.

### 5.5 The two faster steps, later

- **Next can waits just below the track:** already possible. Zone switch Z1 is the wired limit part 1 asked for. Add the waiting switch on IN1 b, and a second S-CLR1 contact in parallel there.
- **Train leaves as soon as the cart is below the path:** S-CLR1 must then be closed over the whole lower range, like S-CLR2 but with its own cam and bracket. **Leave room for that second long cam now.**
- With a can waiting high in the shaft, the brake is no longer optional.

## 6. Single faults

"Weak" = the design still depends on something that is only checked now and then.

| Fault | What happens | Seen |
|---|---|---|
| **Power and programs** | | |
| 24 V of a machine lost | brake on or plates open; clear lines open; rails there dead, and dead after it returns | bus silent |
| All power lost | hatches open; brakes on; plates open; no movement on return | at once |
| Machine program frozen, motor still stepping | K-RUN off in 0.1 s: motor off, brake on | bus silent |
| Zone node frozen or its 12 V lost | rails dead **and** CS off; machine stops | 250 ms |
| RONALD or the Pi stops | command station stops the trains (D-441); a machine finishes or stops in its own lock | at once |
| CAN cut | nodes beyond the cut unknown: full stop | 250 ms |
| Station bus cut | no GO, no DONE: train held | bus silent |
| **Rails at A and B** | | |
| Clear switch or coil wire broken | rails dead | same visit |
| One clear switch stuck closed, or its wires shorted | the other relay still cuts | that line was not seen open in the visit: FAULT before RELEASE |
| The two clear lines S1 and S2 joined inside a box | one closed switch feeds both relays | **weak:** at A the two switches change at different heights, so it is seen in the same visit; at B they change together. Separate cables; B11 |
| K-R1 or K-R2 welded | the other cuts; RD stays open; machine locked | same visit |
| K-H contact welded | RD stays open; machine locked | same visit |
| Both clear switches wrong (one bent bracket) | K-H and RONALD remain | **weak:** two brackets; test before each session |
| Loco runs on with a keep-alive | stops inside the section if 3 s or less | **weak:** roster rule |
| Stop pressed, 24 V lost or plates move **while a train passes**; then RESET, or the spring opens the plates again | rails die by the wires; K-H drops: HELD. No restart without RELEASE | at once; **weak:** "stay dead" is node program, B24 |
| Tap 1 pair touches a rail or the bus | about 15 mA at most: cannot drive a train; or its fuse opens | tap 2, if the section is empty |
| BD20 dead | self-test fails: occupied | node |
| **Permission to move** | | |
| RD wire broken | machine cannot move | RDS missing |
| RD wires shorted | RDS on while LIVE: FAULT, no visit starts | before the next visit |
| CS photorelay or its wires shorted | RD still locks; CSS on while CS is off: FAULT | same visit |
| RDS or CSS opto dead, or stuck on | FAULT or no CS | same visit |
| K-P welded | wired lock lost; program and rail cut remain | rest contact on IN6: at the unloader in every cycle, elsewhere by the test before each session |
| K-RUN welded | "alive" cut lost; stop button still cuts | start test; RESET refused |
| Program sends pulses on J7 while stopped | RESET does not work: nothing moves | SR lamp; rule in 3.3 |
| HOME A held and the program orders "up" | the wires allow it, with the rails dead | **weak:** RONALD and the board both refuse; the person lets go; test before each session |
| Zone cam Z1 lost | cart could enter the zone without RD and CS; the rails still die through S-CLR | **weak:** test before each session |
| Zone cam Z2 lost | S-CLR1 still keeps the rails dead | must change on every trip |
| Beam or reader dead | no CS | light-off test, timeout |
| **Unloader and wall lift** | | |
| Plate rack or spring broken on one side | that K-C stays off: rails dead | plate switches differ |
| 24 V shorted to one plate-open wire | the other K-C still cuts | S1 and S2 differ |
| One top switch or one "empty" sensor stuck | the other channel blocks | both must change with every can |
| Ready 1 and ready 2 wires touch | one real channel is left | **weak:** test before each session (B9) |
| REL stuck closed, or its wires shorted | plates could squeeze with RD, but without CS and ready | RELS on while the plates are open: FAULT before GO |
| REL wire broken, or RELS opto dead | permission drops as the can lands; or no RELS seen | must be on once in every visit |
| Plate-open switch lets go too late | a plate could reach the car outline before the lock acts | B25; at each check of the machine |
| Spring too weak to open the plates | not open within 3 s: rails stay dead | same visit |
| Hand beam output stuck "clear" | wall lift would not stop for a hand; it still rests loose and can be lifted | light-off test before each descent |
| Tray sensor wire cut | reads "empty" | not accepted: the last can did not break the beam |
| Can jams half way | no "arrived" from both sensors: rails stay dead | step 7 |
| Can falls onto the track | not seen for sure; "car empty" and no "arrived" hold the train | catch trays; a further beam is possible |
| **Lifts** | | |
| Brake does not grip | motor holds while alive; else falls to the foam foot, about 17 J | push test at each start |
| Brake transistor shorted | brake still needs SR, K-P and K-RUN | start test |
| Belt breaks | cart falls inside the closed shaft | limit not reached |
| **Stops** | | |
| Stop wire cut, or channels touch | SR off | SR lamp |
| One stop contact bridged | the other channel cuts | SR refuses the next reset |
| Soft charge bypass stuck closed; open | board may restart: position lost; weak motor | feed test at start; limit not reached |
| Bus isolation of one card fails | two failures needed to join two 0 V | meter check |
| **Hatches** | | |
| K4a or K4b welded | the other cuts | SR refuses the next reset |
| One OPEN switch stuck or shorted | the other drops the SR | SR refuses |
| K-MAG welded | panel stays shut, loop dead; stop button or push opens it | CLOSED does not end |
| Spring broken | not proven open: loop dead | no OPEN |
| Panel knocked with a train near | loop dead; train runs on up to D and may touch the light panel | D4 |
| RESET at a hatch while the command station still feeds a stored speed | trains could start | **weak:** command station off at LOOP DEAD, throttles to 0 first (5.3); B24 |
| Hatch 24 V cable crushed | fuse blows, or one of the two stop poles is lost | **weak:** test each pole monthly |
| 24 V touches the track | a loco may run away | sleeves, plug families, analog mode off (D-438) |

**B stands on the main line.** Unloader stuck, ES2 pressed, its 24 V lost or node B dead: the whole loop stops until a person comes. This is safe, and only a bypass at B removes it.

## 7. Sums

### 7.1 Pins, ids, addresses

| | A | B | Hatch 1 | Hatch 2 | Huts |
|---|---|---|---|---|---|
| Node id (CAN) | 19 | 20 | 17 | 18 | 1 to 16 |
| Address on the rails | 119 | 120 | 117 | 118 | 101 to 116 |
| Pins of 68 | 35 | 38 | 58 | 58 | 57 (hut 56 plus fifth strap) |

Five straps give ids 1 to 31. Station bus: track lift 1, fridge 2, unloader 3, wall lift 4, hatch motor boards 5 and 6 later. On addresses 117 to 120: one direction = HOLD or "must open", the other = RELEASE or "may close". I found no use of 117 to 120 in the two system drafts; check the address list in the repo before use.

### 7.2 Track voltage and contacts

Eight relay contacts lie in the path to A and B (four K4, four K-R, both rails counted). I hold the whole path to KITT's rule: at most 1 V lost at the trip current. Each length counts twice, there and back.

| Part of the path | Ohm | At 3.0 A | At 2.0 A |
|---|---|---|---|
| W1, 0.5 m of 16 AWG | 0.013 | 0.04 V | 0.03 V |
| W2, 10 m of 14 AWG | 0.166 | 0.50 V | 0.33 V |
| W3, 2 m of 16 AWG | 0.053 | 0.16 V | 0.11 V |
| Feeder, 0.3 m of 20 AWG | 0.020 | 0.06 V | 0.04 V |
| **Wires** | **0.252** | **0.76 V** | **0.50 V** |
| Left for eight contacts | | 0.24 V | 0.50 V |
| **Each contact may have** | | **0.010 ohm** | **0.031 ohm** |
| At Omron's limit of 0.1 ohm, contacts alone | 0.8 | 2.4 V: rule broken | 1.6 V: rule broken |

W3 was 18 AWG and not in this sum; 18 AWG would lose 0.25 V at 3.0 A. Even at the limit a short at A or B still draws far more than the trip (15 V over about 1.05 ohm), so the protection works; the cost is a slower train. **Advice:** 2.0 A trip for the loop if the measured locos allow it, and measure every contact (B1). At 3.0 A I expect the rule to fail. If the contacts are too high: put both contacts of a double relay in parallel per rail, which costs more relays.

### 7.3 24 V, worst case (E)

| | Fridge | Track lift | Unloader | Wall lift | Each hatch |
|---|---|---|---|---|---|
| Motor | 1.0 A | 1.0 | 1.0 | 1.0 | none |
| Board and lamps | 0.3 | 0.8 | 0.2 | 0.4 | none |
| Panel | none | 0.3 | none | none | none |
| Brake or magnet | 0.5 | 0.5 | none | 0.5 if fitted | 0.25 |
| Relays, sensors | 0.2 | 0.4 | 0.4 | 0.3 | 0.35 |
| **Sum** | **2.0** | **3.0** | **1.6** | **2.2** | **0.6** |
| Lost in 8 m of 16 AWG | 1.8 % | 2.6 % | 1.4 % | 1.9 % | under 1 % |

All under a 4 A Class 2 supply. A fan or ordering box is not counted.

### 7.4 12 V and mains

- Zone node 0.56 A; hatch node about 0.6 A; turnout hut 1.34 A. Four GST40A12 (3.34 A each) carry 0.56, 0.56, 1.2 and 2.7 A. The last is at 80 %.
- Mains by these sums: about 460 W out, 540 W in, **4.5 A** at 120 V. By the supplies' plates: about 940 W, 7.8 A. Both are under the 12 A allowed on a 15 A circuit; N17 is shared and its breaker is unread. The fridge has its own circuit.

| GFCI group | Loads | If it trips |
|---|---|---|
| G1 electronics | Pi, hut 0, stop loop, 4 x 12 V | master contactors open: all stop, hatches open |
| G2 track | up to 2 x 15 V, behind K-M | rails dead, nodes still report |
| G3 machines | 6 x 24 V, behind K-M, 2 s later | machines rest, hatches open, loop dead |
| G4 tools | tool outlet | nothing else |
| Fridge | own circuit and GFCI | not ours |

Four GST40A12 may leak about 1.5 mA. The leakage of the 24 V supplies is not known; a GFCI trips at 4 to 6 mA (B14).

## 8. Decisions for the owners, most important first

| # | Question | Options | Advice, and what it changes |
|---|---|---|---|
| 1 | riley316 asks to waive the "holds without power" rule (D-540) for track lift, wall lift and plates | (a) no; (b) only for the wall lift; (c) all three | **(b), with conditions.** *Track lift: no.* His view: built, foam pads, risk accepted. Mine: the cart with a can falls about 2.2 m (17 J, E) at every power cut in the wrong moment, and the faster loading step parks a can up there. *Plates: no.* The hand force left is small (3.3 N, his figure), but the spring also clears the train's path, frees the loop, and is the normal return after every can (5.2). *Wall lift: yes, if* the fixed tray is built, his drop test with a full can passes, and the platform can be lifted by hand. If the test fails: brake (45 s a trip) or 4 mm screw (90 s; its hold is an estimate). Both would hold a trapped hand after a stop, so D-583 asks for a way out: (1) fixed tray and guard, so that no hand is there; (2) the platform only rests on the cart and lifts off with about 8 N (E, B7); (3) a **hand release lever** on the brake. The screw has no (3), so I prefer the brake. Until you answer, D-540 stands |
| 2 | May the node cut the rails before the machine moves? | (a) yes, cut or withhold only; (b) machine switches alone (D-506 as written) | **(a).** With (b) the machine starts beside live rails and the wired "rails dead" lock cannot be used at the start |
| 3 | Dead section at B on the main line (open: PQ-301) | (a) yes, the loop stops while unloading; (b) also a bypass at B, about 2.7 m (9 ft); (c) none | **(a)**, and keep room for (b). With (c) a loco can drive into the unloader |
| 4 | Hatches in Phase 1 | (a) pulled shut by hand, magnet holds; (b) motor from the start; (c) open frames, panel later | **(a).** It departs from L6 (motorised, D-522). (b) adds light curtains, contact edge, clutch and timer per hatch. (c) no privacy |
| 5 | Hatch without power | open or closed | **Open**, but only if neither wall is fire rated. W1 is recorded as not rated; the south wall is less sure. A rated wall needs a listed closure that shuts by itself |
| 6 | Do the zone arms still hold (D-639 to D-662)? | (a) all; (b) at A only; (c) none in Phase 1, dead rails at A instead | **(c).** Rails at A dead by default, live only for a beer train (5.1, steps 3 and 17). **What you give up:** D-653 and D-662 ask that the rails are fed only for the right train, *proven in hardware*. With (c) that is a rule in the node and in RONALD; wired is only "machine clear". Also lost: the visible arm, the wired 60 s limit, the second node's check of the train. Trays and the 61 mm spacing stay. Until a row is written, the arms are in force |
| 7 | Magnet links in the plates before the first run with the train | yes; later | **Yes.** They are the hand protection when powered: up to 48 N by his estimate |
| 8 | Cupboard, and trains during private use | in the room; or lounge side of its wall. Trains: no; yes | **In the room, no trains.** Short cables, keyboard in sight of B. The catch: nobody reaches it while the room is in use, so a master stop outside is needed. If private use matters more: lounge side, and every machine cable crosses the wall |
| 9 | Zone nodes instead of "the lift's own controller" (D-741) | (a) zone node; (b) lift's board | **(a).** Rev H has no input or serial port for it |
| 10 | Rail cuts | (a) both-way lengths; (b) one-way lengths | **(a)** where they fit. Later means lifting track |
| 11 | Stop buttons | one per station, two at B, also killing the rails there; or motors only, or one per machine | **One per station, rails too.** At B this stops the loop |
| 12 | While a hatch is shut | (a) whole loop dead; (b) zones | **(a)** in Phase 1, cuts laid for (b). It also drops the separate hatch beam relay of D-702 (3) |
| 13 | Reset after every hatch opening | a person; automatic | **A person** |
| 14 | Place of the unloader and wall lift boards | (a) in the tower at the track, as riley316 drew by his owner's wish; (b) one box on the wall below | **(b).** The cards and stop relays do not fit in (a), and (b) needs no ladder. Motor leads get longer. Ask riley316 |
| 15 | Fridge barrel hold | 3:1 gear and the same brake; worm gear; sloped tray | **Gear and the same brake** (0.92 Nm worst, his figure; about 1.5 Nm held) |
| 16 | Fixed tray at the wall lift | yes; no | **Yes.** No hand goes near a moving platform. Condition of 1 (b) |
| 17 | Locos with a keep-alive at hatches and lifts | barred until measured; allowed | **Barred until measured** |
| 18 | After a stop, what keeps the rails at A and B dead until RELEASE | (a) the node's program; (b) also wired, two more relays for each spot | **(a), if B24 passes.** The cut itself is wired in both cases. (b) also covers a mistake in the node's program |

## 9. UNVERIFIED, and the test that settles it

| # | Not proven | Bench test |
|---|---|---|
| B1 | G7SA pin numbers and coil polarity; contact resistance; rest contact opens before the rail contacts close | read the drawing, then meter; scope both contacts |
| B2 | Two switches on one Rev H input, on the chip's second converter too | 1,000 changes, long lead, motor running |
| B3 | K-RUN drops within 0.2 s of a frozen program | freeze it with the motor stepping |
| B4 | Closing the motor feed again does not reset the board, and the motor driver bears having no motor voltage | scope on VIN with the 22 ohm soft charge; then 1,000 full unloading cycles with a can |
| B5 | Track lift holds and stops | full can, 24 V removed: 10 stops, 1 hour, no creep. Distance (15 mm, E) under the 30 mm (1.2 in) of zone margin |
| B6 | Barrel holds with a full box | 24 V removed at every angle |
| B7 | Wall lift: stays or winds down slowly; top switches stay pressed while a can lands with no motor power; platform lifts off with about 8 N | full can, 24 V removed at the top and half way (his test T5); 100 landings; scale |
| B8 | Plates open by spring in every cycle, driver off, motor turned backwards, within 3 s; with a can too; link slips near 12 N | force on a scale; 1,000 full cycles with a can, time of each return |
| B9 | Order at release: REL, can roll, "empty" ends; ready lines | slow run, first **without** REL (1.2), then with it; then cut, short and join each ready wire |
| B10 | Top switches stay pressed while parked | after riley316 changes the 3 mm back-off |
| B11 | Lock loop: RDS, CSS, RELS; tap 1 | short RD, CS and the REL pair, join S1 with S2, cut each wire: each must give FAULT, no CS or no GO; joined S1 and S2 at B is expected not to show. Tap 1 pair on a dead section: 15 mA or less |
| B12 | Small switches at 3.3 V 0.3 mA, 12 V 30 mA and 24 V 15 mA | read the minimum load; else a low-current type |
| B13 | Time from any stop to motor off, magnet off, rails dead | stopwatch or scope, each button |
| B14 | GFCI leakage and switch-on surge of all supplies | meter per group |
| B15 | Does anything at A reach over the main; do sections, bypass and boxes fit; FREIGHT-01's waiting place | scale drawing, then tape measure |
| B16 | Run-on of each loco, one and two together | push onto dead rails at Slow, 20 times |
| B17 | Tag reads under a full can beside a metal frame, within 30 mm along the track | reader, loaded car, frame |
| B18 | Surge when rails return under a sound loco | 20 times; if it trips, a slower return |
| B19 | Station bus with one card; no 0 V joined | bus run, then meter |
| B20 | Hatch opens without power from ten positions; push below 20 N; no magnet hold left; loop dead before the panel reaches the track | by hand and scale |
| B21 | Safety relay: button held, taped, contact welded, supply returning | after a type is chosen |
| B22 | Every catch holds a dropped full can | drop from each transfer |
| B23 | On site: headroom at hatch 1 (216 or 316 mm against 220), wall ratings, studs, both hatches in sight of their RESET buttons | visit |
| B24 | **Rails do not return by themselves** | loco on the section at a speed step. Press the stop, RESET; cut and return the 24 V; push a plate and let it go; stop and restart the node; open a hatch and RESET. The loco must never move before RELEASE or "power on" |
| B25 | K-C1 and K-C2 drop, and the plate stands still, before either plate crosses the car outline of 45 x 80 mm | plates started at full speed from "open"; measure the gap left, each side alone |
| B26 | Hand beam: light-off test finds a stuck output | bridge the output to 24 V: no descent |

**Before every session**, with nobody's hands at the machines:

1. A, HOLD set, no train: order "up". The cart must stop at the zone switch (no CS), and the node must have seen both clear lines open. Also, right after switching on and before homing: hold HOME A and order "up"; the board must refuse.
2. B, rails LIVE, no car: order the plates. They must stop and spring open, and the rails must stay dead until RELEASE.
3. B, HOLD set, no car: order the plates again. Now "rails dead" is closed, so only CS, ready and REL can stop them. RELS must stay dark.
4. B, empty beer car at the spot, wall lift lowered: order the plates. They must stop (no ready 1 and 2).
5. Wall lift: cover the hand beam while it moves. It must stop.
6. Press each stop, then RESET. The rails there must stay dead until RELEASE.

**No type chosen yet, so no circuit is final:** safety relay, brake, magnet, 24 V supplies, 24 V beams, bus isolator, stop buttons, tap fuse, soft charge parts, FLOW panel converter, fridge relay box.

## 10. What this changes in earlier decisions (all proposed, none written)

| Decision | Change |
|---|---|
| D-741 (as D-746 already proposes) | Reader, beams and "can car at spot" on a zone node, not on the lift's controller |
| D-506 | The cut may also come from the node, before the cart moves. Two relays and two switches, not one. No unloading siding at B in Phase 1 |
| D-583 (PQ-304) | Kept: wall lift with tray, loose platform and, if a brake is fitted, its hand release |
| D-583 (PQ-301), D-511 | The dead section at B is answered with yes, if the owners agree |
| D-425, D-511 (4), D-481 | The unloader's interlock is wired as well as going through the Pi. PR #282 still says the second HOME contact "does not cut track power" |
| D-540, D-671 | Stand, unless question 1 is answered (b) |
| D-535 | Links earlier: before the first run with a train |
| D-639 to D-662 | Arms not in Phase 1, if question 6 is (c). D-641 and D-643 stay |
| D-652 | A zone node also at B, which has no siding |
| D-653, D-662 | The dead section becomes the lift section. "Right train, proven in hardware" becomes a rule in the node, if question 6 is (c) |
| D-522 (L6), D-502 | Hand-closed hatches first; motor later on the same circuit |
| D-702 (3) | No separate hatch beam relay in Phase 1 |
| D-509, D-518 | Kept: a stop at every station and in the room, none through the Pi. The room's button is a master stop |
| D-510 | Kept. Wired: no machine moves before RESET. Program: homing only after the trains are confirmed |
| D-441 | Kept at A and B: rails never return by themselves; node rule of 4.1, B24 |
| D-744 | Designed: steps 7 to 10 of 5.2 |
| D-695, D-333 | Rev H used as designed. The rated barrier sits on the card, and the Pi link is the station bus |
| D-633 | Phase 1 has four 12 V supplies: huts, hatches, A, B |
| D-739 | Ids to 20 with a fifth strap on A13. The bypass at A must clear hatch 1 by D |

**Next, on paper:** riley316 confirms the switch list of 3.5, the top parking position and REL; a scale drawing of the room; then types for the safety relay and the brake. Before any build: a design PR and the final review of D-659.

Sources beyond the repo: [Omron G7SA sheet](https://assets.omron.eu/downloads/latest/datasheet/en/j120_g7sa_relays_with_forcibly_guided_contacts_datasheet_en.pdf), [Toshiba TLP241A](https://toshiba.semicon-storage.com/us/semiconductor/product/isolators-solid-state-relays/photorelay-mosfet-output/detail.TLP241A.html) (search summary of the product page, not the full sheet).

## 11. Faults found and fixed

A checker read the first version and found 5 major and 10 minor faults. I opened the evidence of each. All are accepted; where I differ in a detail, it says so. "Fixed" means fixed on paper.

| # | Fault | Fix |
|---|---|---|
| 1 | Major. After a stop, a 24 V loss or a plate that moved, the rails at A and B could come back by themselves with a train on them | K-H rule in 4.1: it drops at once, RESET never closes it, only RELEASE does. B24 and session test 6. A wired version is question 18. Lines 4 and 9 of section 1 corrected |
| 2 | Major. The unloader's return stroke is by spring in every cycle, not driven | Said in 5.2; driver off at "arrived"; 22 ohm soft charge instead of the NTC; B4 and B8 over 1,000 cycles. Driven return named and not advised |
| 3 | Major. One contact, REL, goes past three proofs, and a short was not seen | Tap P3 and signal RELS to node B, pin A6; session test 3; option to leave REL out. One difference: at B the "rails dead" lock closes again some ms after the plates leave open, because their own switches kill the rails. So the old session test was unclear, not blind |
| 4 | Major. The tap 1 pair carried live track power past the cut relays into every node box | Two 510 ohm resistors and a fuse for each node in the cupboard; at most about 15 mA |
| 5 | Major. The wire table missed switch pairs, Rev H leads and the hatch's D5, and named no connectors | Section 4.3 rewritten: W38 to W65 added, both ends named; D5 by an opto. The connector part numbers and crimp sizes stay open |
| 6 | S1 and S2 in one cable | W10a and W10b, own cables. A join inside a box at B stays weak (section 6) |
| 7 | "HOME A only lowers a cart" was not true of the wires | Text in 4.1, rule in 3.3, session test 1 |
| 8 | RESET blocked if the program keeps pulsing | Rule in 3.3: no J7 pulses while J6 reads "stop" |
| 9 | Track voltage sum left out W3 | 7.2 redone with W1, W3 and feeders; W3 now 16 AWG. Limits are 0.010 and 0.031 ohm per contact, not 0.021 and 0.042 |
| 10 | "Dead by default" at A was not in the steps, and it is no hardware proof | Step 17 in 5.1; question 6 and section 10 say what is given up |
| 11 | Fridge relay box trigger and the FLOW panel's own converter were lost | Back in 3.3, parts list, W39 and W64 |
| 12 | Wall lift brake or screw could hold a trapped hand | Question 1: tray and guard, loose platform, hand release lever on the brake; brake preferred to screw |
| 13 | Stuck output of the hand beam not covered | Light-off test before each descent without a further output; row in section 6; B26 |
| 14 | No figure for plates that start under a passing train | 5 mm (E) in 1.2 and 4.1; B25. riley316 must confirm the room |
| 15 | Three mentions of an outside trade that the host does not want in the text | Removed; technical content kept |

**Found while reading once more:** the same return by itself exists for the whole loop after a hatch RESET (5.3, section 6, B24; still weak, a program's work). The tray sensor reads "empty" on a cut wire (3.3). The wall lift stands without motor power while the can lands (5.2, B7). The hatches' 24 V does cross the wall (line 14 of section 1).

**Not checked:** PR #282 is not in the local repo, so what 1.2 says about it rests on an earlier reading.

## 12. Added by Ron XXIII: unattended operation and a can on the track (proposed, not attacked yet)

D-749 lets normal deliveries run with nobody watching, after acceptance (D-750). Sections 6 and 9 still count on a person before every session. Proposed instead:

| Test | By whom | When |
|---|---|---|
| 1 (without HOME A), 2, 3 and 4 of section 9: order each machine while one proof is missing; it must stop. K-P's rest contact is read in every test | the program, alone; the result goes in the log | every day before the first delivery, and after every restart |
| Light-off test of every beam | the program | before each use, as now |
| Every stop button and each of its poles, HOME A, hand beam covered by hand, both clear switches (one bent bracket), ready 1 with ready 2 joined, S1 with S2 joined at B | a person, with a written list | every month, and after any work on the machine |

- **A test that fails or is missing blocks deliveries** until a person has looked.
- **Test 4 needs an empty beer car at B.** Without one, it runs at the first arrival before the can is unloaded.
- **What stays weak:** between two monthly tests, one of the person's faults can be present unseen. It then takes a second fault to do harm, except where section 6 says "weak" for one fault alone (joined S1 and S2, a bent bracket, HOME A).
- The month is my estimate, not a calculated interval.

**Every can is counted, so a lost can stops the trains. No new part is needed.**

| Place | Sensors that exist in the design | Rule |
|---|---|---|
| Leaving A | "can on train" on, "can on cart" off | else the train is held |
| Arriving at B | node B's beam 3 | the car must arrive with its can. Missing: every train stops, one alarm, a person looks along the track |
| Leaving B | beam 3 "car empty", and lever and beam "not empty" at the wall lift | else the can may lie on the track: rails at B stay dead |

- **What stays weak:** a can lost between A and B is only noticed at B. Another train could reach it first. The holder on the car must keep the can in place at a full stop and at a derailment; that is a bench test (B27: full can, emergency stop from Limited, 20 times, on a curve).
- A second beam pair at hatch 1 would halve that distance. Not advised before B27 has a result.
