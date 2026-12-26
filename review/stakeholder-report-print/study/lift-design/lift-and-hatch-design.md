# Lifts and wall hatches, Phase 1: one joined design (proposed)

2026-12-25, for Ron XXIII and the owners. On paper only: nothing is powered, bought or built (D-451). **Everything here is proposed.** (E) = estimate; no length is measured. UNVERIFIED = not proven; the bench test (B-number) is in section 9. Made from part 1 (lift spots), part 2 (machines) and part 3 (hatches and cables). Where this text differs from a part, this text wins; sections 1.1 and 11 say why. Part 4 (unattended running) is section 12; sections 2 to 7 and 9 are in line with it. The stop design (`stop-design/emergency-stop-design.md`, tests ST1 to ST10) is merged in; the barrier arms are not yet (question 6). A checker's faults are worked in; section 11 lists them. **The loading lift may wait with a can just below the track (decided by the host, D-804):** the design is `waiting-with-can.md` ("WC"); this text is corrected to it. **The train may leave A as soon as the empty cart is back at that place (decided by the host, D-811);** second safety check: WC section 19, passed on paper with conditions.

Places: **A** = Creston end, fridge and track lift, on a bypass. **B** = unloader and wall lift (riley316's BDT-1), on the single main line. "Clear" = no part of a machine in the train's path.

## 1. The design in 15 lines

1. A small controller (zone node) stands at A and one at B. It reads the car's tag and the light beams, and says "can car at spot".
2. The rails at A and at B are a separate piece. Two relays in series feed it.
3. Each of the two relays has its own switch on the machine. Machine not clear, wire broken or power lost: those rails are dead.
4. The rails are made dead **before** the machine moves. This order is kept by the node's program. The wired lock "rails really dead" acts at the edge of the train's path: at A for every movement of the lift, at B from the moment the plates leave "open". If a machine starts too early, its own switches kill the rails.
5. A machine enters the train's path only with two things: rails dead (wired) and the right car in place (the node's program; the wire only carries it).
6. Every machine has the same small card beside its Rev H board: stop relay, permission relay, "program is alive" relay, brake output.
7. No stop button and no lock goes through a computer.
8. Without power both lifts and the fridge barrel are held by a brake, and the unloader's plates are opened by a spring.
9. After a stop or a power cut no machine moves until a person presses RESET. RESET never makes the rails live: that takes a new RELEASE from RONALD, after speed 0.
10. The unloader closes on a can only if two sensors agree that the wall lift is at the top and empty.
11. The train leaves when the machine is proven clear and the rails are proven live. It does not wait for a person to take the can (D-744).
12. Each wall hatch is a sliding panel that a spring opens. A person pulls it shut and a magnet holds it. No power means open.
13. While either hatch is not proven open, the whole loop is dead. All other track is off too, with the command station.
14. The cupboard stands in the wellness room, so only track, 12 V, data, stop wires, the hatches' own 24 V (out to their stop buttons and back) and the alarm pair to the lounge (W71, 12 V, 1 A fuse) cross the wall.
15. It works on paper, with three catches: a machine fault at B stops the whole loop; the locks depend on parts that are not chosen; riley316's machines need switches that his drawings do not have yet.

### 1.1 Where the parts did not fit, and what I chose

| # | Mismatch | Settled as | Why |
|---|---|---|---|
| 1 | "Can car at spot": part 1 gives an opto of 5 mA, part 2 needs a second solid-state relay behind it | One photorelay TLP241A in the node, straight in the machine's permission chain (four more of them now switch the rail relays one by one, section 12 §A3) | One part less. Toshiba: 40 V, 2 A, 5000 V isolation, 3 mA to switch on. The type is already in the zone arm design |
| 2 | Both parts ask that RD and CS are "seen off before every visit". Part 2's input tables have no input for it | The machine card sends both back to the node (RDS and CSS, section 4.1). The node checks what it sent | No Rev H input is free. The node has more than 30 free pins. Found on every visit, not once per session |
| 3 | Part 2 feeds K-C1 **and** K-C2 from one wire through both plate switches. One short to 24 V would report "clear" twice | K-C1 from the left plate's switch, K-C2 from the right plate's switch, each on its own wire | Otherwise the two channels at B are really one |
| 4 | Part 1: clear switches "closed only when pressed". Part 2: S-CLR2 at A is closed while not pressed | Part 2's way. S-CLR1 is pressed, S-CLR2 is not | Two different principles. S-CLR1 covers a lost cam on S-CLR2. The node demands that both open and close again in every visit |
| 5 | Part 1 has stop button contacts in the clear lines, part 2 has safety relay contacts | Safety relay contacts 3 and 4 | Four contact blocks per button are then enough |
| 6 | Third beam "car empty" at B was in nobody's pin table | Zone node B, pins D27 and D36 | The hut's third beam position |
| 7 | ES5 with 6 poles (part 3) | ES5 is an ordinary master stop button with 2 poles | The master stop cuts the hatches' 24 V at the supply outputs, so they open without waiting for an empty supply |
| 8 | Two different relays called K-R | K-R1, K-R2 = rail relays. The machine's "program alive" relay is now **K-RUN** | |
| 9 | Addresses 191 and 201 (part 1), 117 and 118 (part 3) | Address = 100 + node id: hatches 117, 118; **A = 119, B = 120** | One rule, as for the turnouts. 191 and 201 look like signal numbers (node x 10 + 1), and 201 is also a latch number of the command station |
| 10 | RESET at the stop relay and another RESET at the node | One RESET button per station with 3 separate contacts | One press where both machines are in sight. It moves no machine, and it leaves the rails dead: the node dropped K-H at the stop (section 4.1) |
| 11 | Four different safety relays and unnamed K4 relays | One safety relay type for 4 machines and 2 hatches; one relay family (Omron G7SA) for all locks | Fewer spare parts, one test |
| 12 | Hatch rail cuts of 1.99 to 2.25 m on each side do not fit in the room beside A (1.65 m) and B (1.97 m): about 7.6 m needed, about 6.4 m there (E) | On the room side the hatch cut lies at the **far end of the lift's own section**. In Phase 2 that lift section belongs to the hatch's zone | No cut inside a lift section. Phase 1 feeds across all hatch cuts |
| 13 | Four K4 contacts plus four K-R contacts in one path | See 7.2 | |
| 14 | Hatch node pin D4 reads the safety relay in the cupboard; no wire was listed | Wire W32 added | |
| 15 | Part 1 "LOOP DEAD", part 3 "SHUT" | Same fact, seen from two places. RONALD needs both to agree, else UNKNOWN. Once the track supplies are off, A and B say DISTRICT DEAD; that agrees with SHUT (section 5) | |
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
| G7SA-2A2B **24 V** (15 mA) | K-P 4, K-E1 and K-E2 2 | 6 | proposed |
| G7SA-3A1B 24 V | K-C1, K-C2 at the unloader 2, K-RUN 4; stop circuit 6: K-S1a, K-S1b, K-S2a, K-S2b, K-T1, K-T2 | 12 | proposed |
| G7SA-**3A3B** 24 V (20.8 mA) | K4a, K4b | 2 | proposed |
| Socket P7SA-10P (board) or P7SA-10F (rail) | one per G7SA with 4 poles | 22 | proposed |
| Socket P7SA-14P (board) or P7SA-14F (rail) | K4a, K4b, 6 poles | 2 | proposed |
| Omron G2R-2 5 V | K-KA and K-H per zone node; K-KA and K-MAG per hatch node | 8 | proposed (the hut's type) |
| Photorelay TLP241A | CS output 2; T1 and T2 at A and B 4 | 6 | proposed |
| Safety relay SR: 24 V, two channels with cross-fault detection, monitored manual reset, feedback loop, 4 closing contacts of 4 A at 24 V DC inductive | 4 machines, 2 hatches; SR-M (master stop) and SR-T (track stop) in the cupboard | 8 | **not chosen** |
| K-V1, K-V2, "15 V is there": two-pole relay, 12 V coil, with 100 ohm 3 W flameproof in series | cupboard, one per 15 V supply | 2 | not chosen |
| Loop supply of the stop circuit: 24 V, 1 A, Class 2, floating, 1 A fuse | cupboard, on G1 | 1 | not chosen |
| Capacitor 100 uF 50 V (ordinary aluminum type) and a clamp below 38 V | 24 V input of each machine card, at the terminal block | 4 of each | not chosen |
| Power-off brake: 24 V to release, 0.5 Nm or more, 0.5 A or less; at the wall lift **with a hand release lever** | track lift, fridge, wall lift | 3 | **not chosen** |
| 3:1 gear | fridge barrel | 1 | riley316's drawing |
| Plate spring, at least 8 N over the full stroke; magnet links that slip at about 12 N, with a seated contact | unloader | 1 set, 2 links | not chosen; links in riley316's study |
| Optos (transistor output) | RDS and CSS 4, RELS 1, J6 4, feed live 4, wall lift copies 4 (top, lever, beam, hand), "cart at bottom" at the fridge 1, "magnet fed" at the hatch nodes 2, hatch stop poles 6, Z1 1, Z2 1, fridge HOME 1, call card 2, stop status to hut 0 2 | 33 | not chosen; optocoupler parts exist in `hardware/parts` |
| 74HC123 timer, coil transistors, zeners, diodes (two in series at each K-RUN, two in the fridge's chain) | cards | 4 sets | 74HC123 as in the hut |
| Zener 15 V | hatch stop optos 4; with a diode across each K-R coil 4 | 8 | not chosen |
| Call card: K-CALL G2R-2 12 V, 74HC123, 5 V regulator, cut-off 10.5 V, flasher, 30 s timer | cupboard | 1 | proposed; section 12 §B1 |
| Alarm battery 12 V 1.2 Ah, lead; 1 A fuse at its terminal; float charger with floating output on G1 | cupboard | 1 each | not chosen |
| Key switch IN USE, 2 separate NO contacts; LED lamp 12 V, 0.1 A or less; sounder 12 V, 0.2 A or less | beside the screen; room and lounge; lounge | 1; 2; 1 | not chosen |
| Soft charge: 22 ohm resistor, flameproof and fusible, 5 W or more, with a bypass (transistor or relay, 3 A) that a timer closes 0.1 s after the feed comes on; 3 A diode ahead of the resistor | cards, motor feed | 4 | not chosen; replaces the NTC. A relay K-SC may replace the timer (4.1) |
| Tap resistors 510 ohm 0.5 W flameproof, two per tap; one fuse per tap 1, about 32 mA, 250 V AC, 674 ohm or less when hot | tap 1 in the cupboard; tap 2 at its source | 6 tap 1, 4 tap 2 (two turnout huts as in the oval) | fuse not chosen (oval U-46) |
| 24 V to 5 V converter for the FLOW panel, 1.5 A or more, on 0V-TLIFT | track lift | 1 | not chosen |
| Relay box of the fridge, off when its 5 V trigger is dark | fridge, if wanted | 1 | not chosen |
| Isolated RS-485 with its own isolated 5 V, 8 mm clear | cards | 4 | not chosen; MAX485 in `hardware/parts` only with a rated isolator |
| Light beams, 38 kHz, hut type | A 3 (one is "opening empty"), B 3, hatches 4 | 10 | as huts |
| Light beams, 24 V, output **on** when it sees light, **50 mA or more** (the hand beam feeds K-P and K-RUN) | wall lift: platform empty, hand clear. Both need a sender with its own feed wires, for the light-off test | 2 | not chosen |
| Beam Adafruit 2167 | can on train; can between plates; tray | 3 | riley316's list; tray: concept |
| PN532 tag reader | A, B | 2 of those ordered | ordered |
| BD20 | A, B, other blocks | 5 to 7 (E) | 4 in hand |
| Switch contacts, single pole | section 3.5 | about 46 (E) | 16 microswitches in hand, 4 of them for the turnouts. Low-current type needed for board inputs (B12). The three bottom contacts, the two Z2 contacts and the two S-WAIT contacts, each set on one plunger (3.5) |
| Stop button, latching, 4 NC blocks | ES1, ES2a, ES2b | 3 | not chosen |
| Stop button, latching, 2 NC blocks | ES3, ES4 (hatches); EST (track power stop, cupboard); four master buttons: MS1 (cupboard), ES5 (in the room), MS2 (outside, lounge side), ES6 (order station) | 7 | not chosen |
| RESET with 3 NO blocks; RESET with 1 NO; HOME A 1 NO (hold); OPEN 1 NC | A and B; hatches, RESET M and RESET T in the cupboard; A; hatches | 2; 4; 1; 2 | not chosen |
| Hatch panel, spring, guide, pull rod | hatches | 2 | riley316's area |
| Holding magnet 24 V, 0.25 A or less, lets go below 20 N (4.5 lbf) | hatches | 2 | not chosen |
| 12 V supply GST40A12 | huts 1, hatch nodes 1, node A 1, node B 1 | 4 | type decided (D-633) |
| 24 V supply, Class 2, floating, 3.5 to 4.2 A | machines | 4 | not chosen |
| 24 V supply, floating, 1 A or more now, 3 A with a later motor | hatches | 2 | not chosen |
| Catch trays | 4 transfer points | 4 | design by riley316 |

G7SA read from Omron's sheet J120: 6 A at 30 V DC; 1 A inductive at 24 V DC; coil 30 mA (12 V) or 15 mA (24 V), with 6 poles 20.8 mA (24 V), polarised, pulls in at 75 %; rail contacts open within 10 ms; gold-plated contacts with a 5 V 1 mA reference load, so 12 V 30 mA is no problem for it; contact resistance 0.1 ohm at most. The brake (0.5 A) and motor (1.0 A) are inside it. Coil pin numbers are not read (B1).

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
| **D37, D38** | out | T1, T2: photorelays ahead of clear lines 1 and 2, their lights fed from the **K-KA switched** 5 V. Both on, except in the one-by-one test of section 12 §A3 | rails dead, S1 and S2 dark |
| **D33, D24** | in | rest contacts of K-E1, K-E2, **B only** | ready test fails: no CS |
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
| **A6** | in | **"opening empty", A only**: receiver of the beam in front of the shaft, 22 k to 5 V, light = low; its sender hangs on D46 with the arm beams (WC 10.1) | blocked: no RELEASE |
| D22 | in | RESET contact, acts on a new press only. It clears a FAULT and **never switches K-H on** | no reset |
| A8 to A11, A13 | in | id, five straps | checked at start |
| D49, A0, A1 | out | block lights, if fitted | dark |

**A: 38 of 68 (with the beam "opening empty"; its sender comes with the arms, D46). B: 42 of 68.** With the barrier arms: A 65 of 65 usable, B 63 (`../arms-design/`). Part 1's second CS output is not needed.

Outputs D6, D23, D37 and D38 work only through the keep-alive relay's 5 V. A frozen program therefore gives rails dead **and** permission gone.

### 3.2 Hatch node (Mega), ids 17 and 18

The hut's table without servo and frog, and: D3 tap 1 ahead of K4a; A12 tap 2 behind K4b; D4 safety relay on; D5 magnet fed, **through an opto on the node board** whose light side hangs across the magnet's two terminals (hatch's 24 V, 4 mA; 5 mm (0.2 in) from the node's side); D6 K-MAG (behind K-KA); D8 lamp "you may close"; D28 CLOSED; D30, D31 copies of OPEN-A and OPEN-B; D10, D25, D26, D34, D35 two beams; five id straps. New: D22 "supply present", D23 and D24 the two stop poles, through three optos in the cupboard (4.2). **61 of 68 at most.**

The K-KA test runs at a hatch node only at run start, never while CLOSED or while the magnet is fed: K-MAG would drop and the hatch would spring open during private use. The turnout huts use D22 for the second pole of K-SV: 58 of 68.

### 3.3 Rev H inputs

Five inputs work (IN5 is not connected as made). Two switches share one input: 2.2 k in series, 4.7 k across contact a, 10 k across contact b, at the switches.

| State | shorted wire | both closed | a open | b open | both open | cut wire |
|---|---|---|---|---|---|---|
| Volts | 0 | 0.60 | 1.35 | 1.81 | 2.07 | 3.3 |

| Socket | Fridge (bus 2) | Track lift (bus 1) | Unloader (bus 3) | Wall lift (bus 4) |
|---|---|---|---|---|
| IN1 a, b | barrel HOME; LOAD | bottom; **zone switch Z1 (opto)** | plate open left; right (from K-C1, K-C2 rest contacts) | bottom; top (opto behind top A) |
| IN2 a, b | door closed; can waiting | can on cart; guard | plate in left; right | empty by lever; empty by beam (optos) |
| IN3 a, b | outlet jammed; cart at bottom (opto) | top; **zone switch Z2 (opto)** | closed end; REL | hand clear (opto); **tray empty** |
| IN4 | HOME copy of the chain (opto); feed live | **waiting place S-WAIT**; can on train (beam) | can between plates (beam) | guard; free |
| IN6 a, b | thermistor, alone | feed live; permission | feed live; permission | feed live; permission |
| Used of 10 | 9 | 10 | 9 | 9 |

Contact b is the one at 0 V. A sensor with a transistor to 0 V (Adafruit 2167, at the tray) can only be b. That sensor reads "empty" on a cut wire, so the program accepts "tray empty" only if the last can broke the beam.

These inputs only inform the program. Every lock has its own contacts. If the two-switch input fails its test (B2), the unloader and wall lift get a second Rev H each for inputs.

Outputs: J3 motor. J7 (fan) = alive pulse. **J9 (LED2) = brake**; free at the unloader. J8 = lamps at the track lift and wall lift; at the fridge it is the trigger of the fridge's relay box (5 V through 330 ohm, low at start). The FLOW panel is the last part of the track lift's lamp chain for **data only**: its 5 V comes from its own converter, because the 3 A converter of Rev H cannot carry the 202 lamps and the panel. J6 = stop status from an opto. J5 = data to the card. J2 = motor feed through the card.

Rules for the program of every machine board (proposed):

- **No pulses on J7 while J6 reads "stop", nor after a start until J6 reads "run".** Otherwise K-RUN stays in and blocks RESET.
- A program start always means "position lost", also if J6 already reads "run": no move until a person has looked and RONALD orders the slow homing.
- **The track lift sleeps** at the bottom and at S-WAIT: brake on, 0.2 s, motor off, pulses off. It reports CLEAR or AT WAIT only with "feed off" read, and RELEASE for A comes only after that. It wakes only while A is HELD (WC section 3).
- "Feed live" off **at rest** is normal (track lift asleep, unloader after each can, wall lift while the plates are closed). Off **while stepping** means position lost.
- After "feed live" comes back: wait 0.3 s, then switch the driver on.
- **The pause** before every order, machine standing: J7 stops for 0.3 s; feed off and K-P at rest must be read, then feed on (section 12 §A2). J7 stays high in one pause and low in the next. Wall lift with "hand clear" off: the result is "wait", not FAULT.
- **"Feed live" changes more than twice in 0.5 s: stop the J7 pulses, FAULT.** It means that a diode at K-RUN is open, or that both are shorted.
- The step count is set to zero in every trip: at the bottom switch (track lift), at "plates open" before every closing (unloader). Switch positions are compared within one trip only, on the way up.
- Track lift: until the bottom switch has been seen after a start, only "down" is accepted.

### 3.4 Machine card, terminals

24 V in; J2 out and back; brake; J5 (4 wires); J6; J7; J9; stop button (2 channels); RESET; **RD in and out; CS in and out; RDS, CSS, RELS (B), node 0 V**; clear lines 1 and 2 through SR-3 and SR-4 (A and B only); station bus (3 poles); machine switches; optos for copies; at the unloader K-E1 and K-E2 rest contacts to the node (M1c, W66). The node's 0 V touches the card only on the far side of optos and contacts, 5 mm (0.2 in) from the rest.

### 3.5 Contacts, single pole each

One contact never serves two different 0 V. That sets the count.

| Machine | Contacts |
|---|---|
| Track lift, 13 | bottom 3 (S-CLR1; fridge chain; board), S-WAIT 2 (clear line 1; board), top 1, Z1 1 (chain), Z2 2 (S-CLR2; chain), guard 3 (chain; board; fridge chain), can on cart 1 |
| Fridge, 7 | HOME 2, LOAD 1, door 2, can waiting 1, jam 1 |
| Unloader, 9 | plate open 2 (K-C1; K-C2), plate in 2, closed end 1, REL 2, links seated 2 |
| Wall lift, 7 | top A, top B, lever, bottom, below hand-over zone, guard 2 |
| Each hatch, 5 | OPEN-A 2, OPEN-B 2, CLOSED 1 |

S-CLR1 and S-CLR2 sit on two separate brackets, with two separate cams. S-WAIT has a third bracket, its own cam and its own lane. The three bottom contacts sit on one plunger, the two Z2 contacts on another, the two of S-WAIT on a third: the board's step count then measures the same movement that the lock sees (section 12 §A5). The board sees Z1 and the chain contact of Z2 through one opto each, P4 and P5.

### 3.6 Hut 0, for the call card (new)

| Pin | Dir | Use | Broken wire or reset means |
|---|---|---|---|
| D30 | out | pulse to the K-CALL timer, through an opto on the call card, main loop only | lamps on |
| A6 | in | K-CALL is pulled in, through an opto on the call card | "dropped": a stop |
| A7 | in | IN USE, second pole of the key switch, own contact | "off": no run starts |
| not chosen | in | master stop: opto across the coils of K-S1a and K-S1b (W87) | "stopped" |
| not chosen | in | track stop: opto across the coil of K-T1 (W87) | "stopped" |

Used before: D0, D1, D5, D20, D21, D31 to D33. Hut 0 stays on its own floating 9 V; nothing else on the call card touches it. All five pins must be entered in the hut 0 pin map before use.

## 4. Circuits and wires

### 4.1 Rail cut and permission, same pattern at A and B

```
RAILS   board - K4a - K4b - loop bus - K-R1 - K-R2 - tap 2 - BD20 - dead section   (both rails)

NODE    (at A, S-WAIT lies parallel to S-CLR1)
        12 V -0.25 A-+- T1 - SR-3 - S-CLR1 -(S1)- K-H pole 1 - K-R1 coil - node 0 V
                     +- T2 - SR-4 - S-CLR2 -(S2)- K-H pole 2 - K-R2 coil - node 0 V
        across each K-R coil: diode and 15 V zener in series

A       24 V - RD (K-R1 rest, K-R2 rest) - P1 -+- Z1 - P4 - Z2 - P5 - D -+- guard - [K-P] - 0V-TLIFT
               (Z1, Z2: closed below the zone)  +- CS - P2 ---------- D -+
                                                +- HOME A ----------- D -+

B       24 V -+- K-C1 - K-C2 (both plates open) --------------- D -+- link L - link R - [K-P] - 0V-UNL
              +- RD - P1 -+- CS - P2 - K-E1 - K-E2 ------------ D -+
                          +- REL (can past the release point) - P3 - D -+

FRIDGE  24 V -+- barrel HOME --------------- D -+- door - [K-P] - 0V-FRIDGE
              +- track lift: cart at bottom - guard closed - D -+
WALL L. 24 V - hand beam output -+- below hand-over zone -+- guard - [K-P] - 0V-WLIFT
                                 +- K-C1 - K-C2 ----------+

[K-P]   end of chain - K-RUN work 3 -(Q)- K-P coil - 0 V
ALIVE   24 V - K-P rest 2 -+- K-RUN coil - alive transistor - 0 V
        (Q) - 2 diodes ----+

READY   (wall lift's 24 V)  top A - lever empty - K-E1 coil    |   beam empty - top B - K-E2 coil

MOTOR   24 V - F1 3 A - D1 - J2.1 - SR-1 - K-P - K-RUN -(M)- diode 3 A - (22 ohm, bypassed after 0.1 s) - J2.2
FEED    (M) - "feed live" opto - 0 V
BRAKE   24 V - 1 A - SR-2 - K-P - K-RUN - coil - transistor (J9) - 0 V
SR      reset path: RESET - K-RUN rest contact
```

P1 lights the RDS opto, P2 the CSS opto and P3 the RELS opto (about 4 mA each) back to the node. P4 and P5 light the Z1 and Z2 optos on the track lift's card, read on IN1 b and IN3 b; they can be read only while the rails are dead.

**RD before all three paths at A (changed with the waiting place).** Before, the cart could start below the zone with the rails live, 2.1 m (7 ft) away. Now it may rest 40 mm (1.6 in) below the zone. A runaway cart makes the rails dead itself and so would close RD: only CS would then have stopped it. With RD first, the lift has no motor power while the rails at A are live. The lift never needs to move then. Price: a welded K-R also stops the way down.

Faults seen in these taps: The diodes D stop one path from feeding another. RDS **on while the rails are LIVE** = shorted lock: FAULT. CSS on while CS is off = FAULT. **RELS on while the plates are open (S1 and S2 closed) = FAULT**, seen before GO: CS alone would not help, because the REL path goes past it, so RONALD gives no GO and the train is held. RDS off while HELD = machine off: no CS, not latched.

**K-P and K-RUN watch each other.** K-RUN can pull in only while K-P is at rest; then K-P may pull in, and Q holds K-RUN. A welded K-P therefore keeps K-RUN out as soon as the permission ends: motor off, brake on, no restart, all by wire. The two diodes are in series so that one shorted diode does no harm; that first short is found only by a meter, every six months. One open diode, or both shorted, makes the two relays chatter: the program rule in 3.3 stops it. Each permission chain carries K-P and K-RUN, 30 mA. Details: section 12 §A2.

**What may close K-H (rule for the node, proposed).** Without K-H the rails cannot come back.

| K-H | When |
|---|---|
| closes | only on RELEASE, and only if S1 and S2 are closed, K-R1 and K-R2 are both at rest and no FAULT stands; **at A also only with the opening beam clear, seen blocked and clear again if the cart was above Z2 in this visit, and the timer of the arms at zero (WC 10.1).** RONALD sends RELEASE only after speed 0: after a planned HOLD to the train standing there, after a stop, a fault or a start to **every** loco |
| opens within 20 ms and **stays open** | on HOLD; **if S1 or S2 opens or a K-R rest contact closes without a HOLD**; at A if the opening beam is blocked for 50 ms; if tap 1 or tap 2 is dark for 250 ms; on FAULT; at every start. The first 700 ms after RELEASE do not count for tap 2 and the K-R rest contacts: in that time K-R1 and K-R2 are tested one by one (section 12 §A3). S1 and S2 lit together while only one of T1 and T2 is on = FAULT at once. The node keeps the reason (HOLD, by itself, LOOP DEAD) and sends it until the next RELEASE |
| is not touched | by RESET (D22) |

So if a stop is pressed, the 24 V fails or the plates move while a train passes, the rails die by the wires and stay dead: state HELD, with "not by HOLD" in the frame. Neither RESET nor a spring that opens the plates again can start the train standing there. Cutting is wired; only "stay dead" rests on the node's program, and a frozen node cuts by K-KA. B24 proves it. A wired version is recommended: one relay for each clear line that holds itself in and is set only by a RELEASE pulse, so two more relays for each spot. Not drawn yet; question 18.

**HOME A.** The wires permit any movement while the button is held, with the rails dead. That it only goes down is the program's work: RONALD orders only "down", and the board refuses "up" until it has seen the bottom switch. The person holding the button looks at the shaft and lets go if it is wrong. The button is used only after a start, before the cart has been homed.

**Plates and a passing train.** With the plates open, K-P is fed even if the rails are live. A wrong start of the plates is stopped by the plate-open switches: they drop K-C1 and K-C2, and these drop K-P and the rails. Until the motor stands still the plate runs on about 3 mm (E: 0.1 s at 30 mm/s, speed UNVERIFIED), after at most 2 mm for the switch to let go. Hence the 5 mm of 1.2 (B25).

**Hand beam of the wall lift.** Its sender is fed by a small transistor on the card that works from the same "program alive" signal as K-RUN. The platform beam's sender hangs on the same transistor. Before each descent the program stops its pulses for 0.3 s: K-RUN drops, both senders go dark and "hand clear" must go off. If it stays on, the beam's output is stuck: FAULT, no descent. If "hand clear" does not come back afterwards, a hand may be there: "wait", repeat when clear, and call the operator only after 2 min. In the pause ready 2 must also drop while ready 1 stays, which proves that the two ready wires are not joined (section 12 §A4). This needs no further output of the board. The cart stands at the top meanwhile. It stands there without motor power in every unloading too, because the closed plates take its K-P away: so its brake is used every time.

K-RUN: the program toggles J7 from its main loop. If the pulses stop for about 0.1 s, motor and brake feed drop. Steady high or low also counts as stopped.

**Soft charge.** Every time the feed closes, an empty 470 uF capacitor on the board must be filled. At the unloader this happens after **every** can. Through 22 ohm it draws at most 1.1 A and is full in 0.05 s. The NTC of part 2 is still warm after a few seconds and would hardly limit. Bypass stuck closed: the board may restart, position lost. Bypass stuck open: weak motor, the board misses its switch in time and stops. With a shorted board as well, the resistor burns open and does not catch fire (flameproof type). The diode keeps the charged capacitor from lighting "feed live", which is tapped ahead of it at (M).

A relay **K-SC**, its coil on J2.2, may replace the timer: it bridges the 22 ohm at about 18 V (E). But coil and capacitor can hold it for up to 2 s (E), and the pause of section 12 §A2 lasts only 0.3 s. The timer stays until B4 shows that the board does not restart then.

**24 V input.** RESET M closes live 24 V onto W17 while J2 is still open, and the voltage can swing past the board's 38 V limit. The 100 uF at the terminal block damps the swing, the clamp catches the rest (ST6).

### 4.2 Hatch circuit

```
Hatch n 24 V -1 A- ES3 or ES4 (one pole in plus, one in minus) -+- SR supply
                                                                +- OPEN button - K-MAG - magnet with diode
SR channel 1 = OPEN-A     SR channel 2 = OPEN-B
SR start = RESET + K4a rest + K4b rest
K4a coil: hatch 1's 24 V - SR1-1 - SR2-1 - coil       K4b coil: hatch 1's 24 V - SR1-2 - SR2-2 - coil
K4a contacts 1, 2 and K4b contacts 1, 2: both rails     K4a contact 3; K4b contact 3: SR-T, channel 1; channel 2 (4.6)
```

```
supply plus -(p)- pole 1 -(a)- loads -(b)- pole 2 -(m)- supply minus
opto 1 + 15 V zener: (a) to (m)     opto 2 + 15 V zener: (p) to (b)     opto 3: (p) to (m)
```

The three optos sit in the cupboard and report to D23, D24 and D22 of the hatch node. A press of ES3 or ES4 proves its two poles only if opto 3 ("supply present") stays lit while optos 1 and 2 go dark. With the 24 V off, all three are dark and the press is not counted. The tap (p) lies **behind K-S2** (4.6): the supply itself stays on in a master stop, and ahead of K-S opto 3 would stay lit.

Leaving OPEN drops the safety relay, then K4a and K4b, before the panel reaches the track. The panel overlaps its OPEN switches by 30 mm (1 1/4 in) or more. Each K4 has three rest contacts: one for each hatch's start path, one spare.

K-MAG has the node's 5 V on its coil only; its contact and the opto for D5 are on the hatch's 24 V.

The third contacts of K4a and K4b drop SR-T. So the command station and the booster are off **by wire** while a hatch is not proven open. RESET 1 or 2 alone feeds nothing: RESET T must follow (5.3). The command station then starts STOPPED, outputs off (UNVERIFIED, ST2, ST4).

### 4.3 Every wire

All lengths (E). "Contact" = no voltage of its own. Worst current = in normal use; a short is limited by the fuse named or by the board's own resistor.

**Connector codes** (families proposed, part numbers not chosen; each crimp must be read against its wire size):

| Code | Connector |
|---|---|
| T | fixed screw terminal on the card, relay socket, safety relay, supply or terminal block, wire end with ferrule |
| C5 | pluggable screw terminal, 5.08 mm, 2 poles: only for 12 V on node boxes, as in the hut |
| C3 | pluggable screw terminal, 3.81 mm, coded: only for DCC taps on node boxes, as in the hut |
| KK | Molex KK 254 class: 4 poles for node plugs M1a and M1b; 3 poles for M1c; 2, 5 or 6 poles for RESET, W32, D8 and the hatch switches |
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
| W11 | node plug M2: RD pair, CS pair | same card | MF; T | 4-core 24 AWG | machine's 24 V, 46 mA (K-P 15, K-RUN 15, four optos 16) | 2 to 3 m |
| W66 | node B plug M1c: D33, D24, node 0 V | K-E1, K-E2 rest contacts on card B | KK, 3 poles; T | 4-core 24 AWG, one spare | node's 5 V, 0.5 mA | 2 to 3 m |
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
| W17 | K-S2, cupboard (4 A fuse ahead of K-S1) | terminal block at each machine | T; T | 16 AWG pair, 4 A fuse | 24 V: fridge 2.0, track lift 3.0, unloader 1.6, wall lift 2.2 A | 4 to 8 m (26 ft) |
| W18 | terminal block | Rev H J1; card | T; T | 16 AWG; 20 AWG behind 1 A fuses | 24 V; 1.8 A; under 1 A | 0.3 m |
| W19 | card, motor path out and back | J2 | T; XH 2, marked | 22 AWG | 24 V, 1.0 A | under 0.3 m |
| W20 | card | brake | T; brake's own leads on T | 20 AWG pair | 24 V, 0.5 A | 2 m |
| W21 | Rev H J3 | motor, each coil twisted | XH 4; motor's own plug or T | 22 AWG x 4 | 24 V chopped, 1.2 A setting or less | 1 to 3 m |
| W38 | card | safety relay module: contacts 1 to 4, two channels, reset, supply | T; T | 20 AWG motor and brake, rest 24 AWG; node's 12 V wires (contacts 3, 4) apart | 24 V, 1.0 A; 12 V, 30 mA | 0.3 m |
| W39 | terminal block, 1 A fuse | FLOW panel's own 24 V to 5 V converter, then the panel | T; T, panel's own plug | 20 AWG pair; 5 V side 18 AWG, short | 24 V 0.3 A; 5 V 1.1 A (E) | 1 m |

**Contacts in the wired permission chains (24 V of the machine that owns the chain)**

| # | From | To | Ends | Wire | Voltage, worst current | Length |
|---|---|---|---|---|---|---|
| W22 | track lift, third bottom contact, then guard contact 3 | fridge card | S; T | 2-core 24 AWG | fridge's 24 V, 34 mA (K-P 15, K-RUN 15, opto 4) | 2.5 m |
| W23 | wall lift: ready 1, ready 2, return | K-E1, K-E2 coils on the unloader card | T; T | 3 cores; ready 1 and ready 2 not side by side | wall lift's 24 V, 15 mA each | 3 m, or in one box |
| W24 | K-C1, K-C2 second contacts in series | wall lift's K-P chain | T; T | 2 cores | wall lift's 24 V, 30 mA | same |
| W40 | track lift: zone switch Z1 | track lift card | S; T | own 2-core 24 AWG | 24 V, 38 mA (K-P 15, K-RUN 15, two optos 8) | 2.5 m |
| W106 | track lift: S-WAIT, contact 1 | track lift card, parallel to S-CLR1 | S; T | own 2-core 24 AWG | **node A's 12 V**, 30 mA (42 mA with the arms) | 2.5 m |
| W107 | track lift: S-WAIT, contact 2 | J24, with W59 | S; XH 3 | 2-core 24 AWG | 3.3 V, 0.3 mA | 2.5 m |
| W108 | track lift: zone switch Z2, chain contact | track lift card, behind Z1 | S; T | own 2-core 24 AWG | 24 V, 34 mA (K-P 15, K-RUN 15, opto 4) | 2.5 m |
| W109 | node A: A6, D46 (through the sender's transistor) | beam "opening empty" in front of the shaft, hut type: receiver; sender | S; XH 6 | 3-core; 2-core 24 AWG | 5 V, 20 mA; signal 5 V, 0.25 mA | 1 to 1.5 m each (E) |
| W41 | track lift: guard, contact 1 | track lift card | S; T | 2-core 24 AWG | 24 V, 30 mA | 2 m |
| W42 | HOME A button | track lift card | T; T | own 2-core 24 AWG | 24 V, 30 mA | 2 m |
| W43 | fridge: barrel HOME, contact 1 | fridge card | S; T | 2-core 24 AWG | 24 V, 34 mA (K-P 15, K-RUN 15, opto 4) | 2 m |
| W44 | fridge: door, contact 1 | fridge card | S; T | 2-core 24 AWG | 24 V, 30 mA | 2 m |
| W45 | unloader: REL, contact 1 | card B, P3 | S; T | **own** 2-core 24 AWG | 24 V, 34 mA (K-P 15, K-RUN 15, opto 4) | 3 m |
| W46 | unloader: links seated, left and right, in series | card B | S; T | 2 x 2-core 24 AWG | 24 V, 30 mA | 3 m |
| W47 | wall lift: top A; lever, in series | wall lift card, ready 1 | S; T | 2 x 2-core 24 AWG | 24 V, 23 mA (K-E1 15, two optos 8) | 2 m |
| W48 | wall lift: platform beam (feed, out, 0 V; sender feed), then top B | wall lift card, ready 2 | sensor's plug, S; T | 3-core and 2-core for the beam, 2-core for top B | 24 V, feed under 50 mA (E), out 19 mA | 2 m |
| W49 | wall lift: hand beam (feed, out, 0 V); **its sender on its own pair** | wall lift card | sensor's plug; T | 3-core; 2-core 24 AWG | 24 V, feed under 50 mA (E) plus the output, out 34 mA (K-P 15, K-RUN 15, opto 4) | 2 m |
| W50 | wall lift: "below hand-over zone" | wall lift card | S; T | 2-core 24 AWG | 24 V, 30 mA | 2 m |
| W51 | wall lift: guard, contact 1 | wall lift card | S; T | 2-core 24 AWG | 24 V, 30 mA | 2 m |

**Rev H leads (information and outputs, machine's 0 V)**

The three ladder resistors of an input sit at the switch nearest the board; between switch a and switch b runs one more pair. Contacts that come from the card (relay rest contacts, optos) have their resistors on the card.

| # | From | To | Ends | Wire | Voltage, worst current | Length |
|---|---|---|---|---|---|---|
| W52 | fridge switches: HOME 2 and LOAD; door 2 and can waiting; jam (with the card's opto as b) | J21; J22; J23 | S (jam by way of the card, T); XH 2 | 3 x 2-core 24 AWG | 3.3 V, 0.3 mA | 2 m |
| W53 | track lift switches: bottom 2 (with the card's Z1 opto as b); can on cart and guard 2; top (with the card's Z2 opto as b) | J21; J22; J23 | S; XH 2 | 3 x 2-core 24 AWG | 3.3 V, 0.3 mA | 2.5 m |
| W54 | unloader switches: plate in left and right; closed end and REL 2 | J22; J23 | S; XH 2 | 2 x 2-core 24 AWG | 3.3 V, 0.3 mA | 3 m |
| W55 | unloader card: K-C1 and K-C2 rest contacts | J21 | T; XH 2 | 24 AWG pair | 3.3 V, 0.3 mA | under 0.3 m |
| W56 | wall lift: bottom switch with opto "top" as b; optos lever and beam; opto "hand clear" with the tray sensor as b | J21; J22; J23, by way of the card | S, T; XH 2 | 24 AWG pairs | 3.3 V, 0.3 mA | 2 m; 0.3 m |
| W57 | card: optos "feed live" and K-P rest contact (all but the fridge); fridge: thermistor alone | J26 | T or S; XH 2 | 24 AWG pair | 3.3 V, 0.3 mA | 0.3 m; 2 m |
| W58 | fridge: optos "HOME copy" and "feed live"; wall lift: guard, contact 2 | J24, poles SIG and GND | T or S; XH 3 | 24 AWG pair | 3.3 V, 0.3 mA | 0.3 m; 2 m |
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
| W30 | hatch 24 V behind K-S2 | ES3 or ES4 and back, sleeve L | T; T | two 2-core 18 AWG: plus in one, minus in the other | 24 V, 0.6 A, 1 A fuse | 12 m there and back |
| W31 | OPEN-A, OPEN-B | SR1 or SR2 in the cupboard | S; T | 4-core 22 AWG | hatch's 24 V, SR input current (not chosen) | 5 m |
| W32 | SR1 or SR2 contact 3; the three stop pole optos of that hatch | node 17 or 18, pins D4, D22, D23, D24 | T; KK, 5 poles | 5-core 24 AWG, own cable: D4, D22, D23, D24, node 0 V | node's 5 V, 0.5 mA | 5 m |
| W33 | SR1, SR2 contacts 1 and 2; K4a, K4b rest contacts, one set for each hatch | K4a, K4b coils; start path of SR1 and of SR2 | T; T | 20 AWG in the cupboard | coils: hatch 1's 24 V, 21 mA each; start paths: each hatch's own 24 V | 0.5 m |
| W34 | hatch 24 V, OPEN button, K-MAG in the hatch node | magnet; D5 opto across it, on the node board | T; T at the node box, S at the magnet | 2-core 20 AWG | 24 V, 0.25 A, opto 4 mA | 1 m; feed 5 m |
| W35 | hatch switches, second contacts | node 17 or 18 | S; KK, 6 poles | 6-core 24 AWG | node's 5 V, 0.5 mA | 1 m |
| W36 | RESET 1, RESET 2 | SR1, SR2 | T; T | 2-core 22 AWG each | hatch's 24 V | 5 m |
| W65 | hatch node D8, 220 ohm on the board | lamp "you may close" | KK, 2 poles; S | 2-core 24 AWG | node's 5 V, 15 mA | 1 m |
| W80 (was W37) | master buttons MS1, ES5, MS2, ES6, in series | SR-M and back | T; T | 4 x 0.33 mm2 (22 AWG), two channels, sleeve L | loop 24 V, 0.05 A | 35 m (115 ft) |
| W67 | hut 0: D30, A6, 0 V | call card, hut side of the two optos | T; T | 4-core 24 AWG, one spare | hut 0's 5 V, 5 mA | 1 m |
| W68 | hut 0: A7, 0 V | IN USE pole 2 | T; T | own 2-core 24 AWG | hut 0's 5 V, 0.5 mA | 1 m |
| W69 | battery with its 1 A fuse; IN USE pole 1 | call card | T; T | 2 x 2-core 20 AWG | 12 V, 0.4 A | 1 m |
| W70 | call card | lamp in the room | T; S | 2-core 20 AWG | 12 V, 0.1 A | 5 m |
| W71 | call card | lamp and sounder in the lounge, sleeve L | T; S | 3-core 20 AWG | 12 V, 0.3 A, 1 A fuse | 8 m |

**Stop circuit, in the cupboard** (numbers as in the stop design; W72 to W79 are not used)

| # | From | To | Ends | Wire | Voltage, worst current | Length |
|---|---|---|---|---|---|---|
| W81 | loop supply, 1 A fuse | SR-M, SR-T, relay coils | T; T | 0.82 mm2 (18 AWG) | loop 24 V, 0.34 A | 0.5 m (1 ft 8 in) |
| W82; W83 | 15 V supply 1; 2, through K-T1 and K-T2 | command station; booster | T; 2.1 mm barrel plug, 5 A | 1.3 mm2 (16 AWG) | 15 V, 3.40 A; 4.15 A | 1 m (3 ft) |
| W84 | six 24 V supplies, each through its fuse, K-S1 and K-S2 | W17; W30 | T; T | 1.3 mm2 (16 AWG) | 24 V, 3.0 A | 0.5 m (1 ft 8 in) |
| W85 | EST | SR-T | T; T | 4 x 0.33 mm2 (22 AWG) | loop 24 V, 0.05 A | 1 m (3 ft) |
| W86a; W86b | RESET M; RESET T | SR-M; SR-T | T; T | two leads, each 2 x 0.33 mm2 (22 AWG) | loop 24 V, 0.05 A | 1 m (3 ft) |
| W87 | the two stop status optos | hut 0 | T; 3-pole plug | 3 x 0.20 mm2 (24 AWG) | hut 0's 5 V, 0.5 mA | 1 m (3 ft) |
| W88 | USB isolator | command station | USB | data lead, **no 5 V wire** | data | 1 m (3 ft) |
| W89a; W89b | K4a contact 3; K4b contact 3, then the K-V contacts | SR-T channel 1; 2 | T; T | two leads, each 2 x 0.33 mm2 (22 AWG) | loop 24 V, 0.05 A | 0.5 m (1 ft 8 in) |
| W90 | 15 V supplies, 100 ohm at the supply terminal | K-V1; K-V2 coils | T; T | 2 x 0.33 mm2 (22 AWG) each | 15 V, 30 mA | 0.5 m (1 ft 8 in) |

Hatch node beams, taps, 12 V and CAN: W12, W4, W5, W7 and W9. Block lights at A and B, if fitted: as in the hut. Inside the cupboard, the mains side is not in this table; it belongs to the track plan.

**Named 0 V, none joined to another, to the rails or to earth:** node A, node B, node 17 and node 18 (these two share one supply), huts, 0V-FRIDGE, 0V-TLIFT (also the FLOW panel and its converter), 0V-UNL, 0V-WLIFT, hatch 1, hatch 2, station bus, CAN bus, stop loop, hut 0, 0V-CALL (alarm battery, charger and call card), track.

**Sleeves** beside each opening, in the fixed frame: T (track, tap 1), L (12 V, 24 V, stop, alarm), D (data). 120 V in none. T at least 50 mm (2 in) from the others.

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

### 4.5 Calling the operator (new)

K-CALL holds in while hut 0 pulses its timer. It drops on a stop, on a computer silent for 3 s, and when hut 0, the charger or the mains is dead. Its rest contact then feeds the lamps and the sounder from the alarm battery. The circuit, its parts and its limits are in section 12 §B1. The call locks nothing, and nothing in it can reset, release or start.

### 4.6 Master stop and track stop (new)

Reasons, times and RONALD's rules at every stop: stop design, sections 3.1 to 3.7.

```
LOOP SUPPLY 24 V, floating, always on, 1 A fuse

SR-M  channels 1, 2    MS1 - ES5 - MS2 - ES6, one NC block of each button in each channel
      reset            RESET M - rest contacts of K-S1a, K-S1b, K-S2a, K-S2b
      contacts 1; 2    coils K-S1a, K-S1b; coils K-S2a, K-S2b
SR-T  channel 1        SR-M contact 3 - K4a.3 - K-V1.1 - K-V2.1 - EST.1
      channel 2        SR-M contact 4 - K4b.3 - K-V1.2 - K-V2.2 - EST.2
      reset            RESET T - rest contacts of K-T1, K-T2
      contacts 1; 2    coil K-T1; coil K-T2

15 V supply 1 -+- 100 ohm - coil K-V1
               +- K-T1 - K-T2 - command station
15 V supply 2 -+- 100 ohm - coil K-V2
               +- K-T1 - K-T2 - booster

each 24 V supply - fuse (W17 4 A, W30 1 A) - K-S1 - K-S2 - machine or hatch
      a: fridge, track lift, hatch 1     b: unloader, wall lift, hatch 2
```

- The cut is at the supply outputs; the supplies, the loop supply and the fridge's 120 V stay on. Two RESETs replace the 2 s delay: RESET M powers the machines, which stand still; RESET T powers the track.
- SR-T also drops on EST, on a hatch stop or a hatch not proven open (K4), and when a 15 V supply fails (K-V). Only RESET T brings the track supplies back.

## 5. The proof chains

States of a spot: **LIVE** (both relays in, tap 2 sees power), **HELD** (both at rest, tap 2 dark), **MACHINE** (HELD, and a clear line is open), **DISTRICT DEAD**, **LOOP DEAD** (a hatch is shut; the node drops K-H; after about 0.2 s SR-T has cut the track supplies, tap 1 is dark too, and it reads DISTRICT DEAD: the hatch node's OPEN and CLOSED tell the reason), **FAULT / UNKNOWN**. RONALD treats every state except LIVE as occupied: a detector on dead rails always reads empty. A frame older than 250 ms is UNKNOWN.

HOLD and RELEASE go from the command station over the rails to 119 or 120, three times. RONALD acts on the reported state, never on having sent. **LIVE ends by itself, never begins by itself:** if a clear line opens without a HOLD, the state becomes HELD, and only a new RELEASE ends it (section 4.1). RONALD then holds all trains and tells a person.

### 5.1 Loading at A

| # | Step | What proves it | Kind | Proof missing |
|---|---|---|---|---|
| 1 | Order. Fridge gives a can to the cart | cart at bottom (own contact in the fridge's chain); door closed | wired | barrel cannot leave HOME |
| 2 | Can is on the cart | "can on cart"; "outlet jammed" off | program | order held, a person looks |
| 2a | **Cart rises to the waiting place while A is HELD** (if the order comes at least 67 s before the car is at its mark; else it stays at the bottom) | S-WAIT closed; brake holds for 2 s with motor and brake off; "feed off" read: AT WAIT (WC) | program; **wired:** it cannot pass Z2 without CS | order held, cart down |
| 3 | Spot is ready for the train | S1 and S2 closed; lift asleep, at the bottom or at S-WAIT; RELEASE; relays in; tap 2 live; RDS off | wired + node | train is not sent |
| 4 | BEER-01 comes at Slow, route locked | turnout contacts | wired + program | train is not sent |
| 5 | Right car, right place | own tag read now; inner beam blocked, outer clear, 0.5 s; each beam seen both ways since the last visit | node | leg timeout, train held |
| 6 | Speed 0, HOLD: rails go dead | K-R1 and K-R2 at rest, tap 2 dark, within 250 ms | wired | FAULT, latched |
| 7 | Machine sees "rails dead" | RDS on, CSS still off | wired, checked | no CS; order held |
| 8 | Train still in place 0.5 s after the rails died | beams, tag | node | no CS |
| 9 | "Can car at spot": CS on, CSS on | the above, all the time | node | no permission |
| 10 | GO for this order | RONALD, station bus | program | nothing moves |
| 11 | Cart rises. It needs RD all the way, and CS from the zone switches upward | K-P | **wired** | motor off, brake on, cart stops below the train |
| 12 | Can is on the car | beam "can on train". "Can on cart" can be read only at the bottom, where its sensor stands (today's lift program) | program, one sensor | one alarm, nothing moves, train held |
| 12a | CS pause of 0.3 s, cart standing on its brake at the top (section 12 §A5). **CS comes back only if the opening beam was blocked and is clear again** | K-P drops, feed returns | program | feed does not drop: cart goes down, then FAULT. Opening blocked: nothing moves, operator |
| 13 | **Cart goes down to the waiting place** | Z2 changed back, S-WAIT, S1 and S2 closed; both were seen open after HOLD; opening beam clear; lift asleep | wired; asleep and beam: program | rails stay dead |
| 14 | CS off | CSS off | node | FAULT |
| 15 | DONE; speed 0 sent again; RELEASE | relays in, RDS off, tap 2 live, state LIVE | wired + node | train held |
| 16 | **Train leaves** | block and next route free | RONALD | train held |
| 17 | HOLD again when the section is free | detector (self-test good) and both beams clear for 3 s; then K-R1, K-R2 at rest | wired + node | FAULT; no new train is sent to A |
| 18 | Cart goes down to the bottom for the next can | bottom switch; "can on cart" off | wired; "can on cart": program | no next can |

**HELD is the rest state of A.** Its rails are live only from step 3 to step 17. The main beside it stays live, unless B15 says it needs the same cut.

If the car moves or the node stops during 11 to 13, CS drops: a cart in the zone stops and is braked. The rails stay dead by the machine's own switches. S1 may be open while S2 is closed for the cart's travel, 30 s at most (E).

**Time at A (E, WC section 10): 20 s, plan with 23 s.** 34 s if the cart had to go back to the bottom, 47 s without the waiting place.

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

The node's part adds about 1.5 s per visit (E). The automatic tests of section 12 add 2.2 s from order to can ready, and 0.8 s before the train leaves B (E). They run inside the steps above: K-KA and the one-by-one test at every RELEASE, the pauses while a machine stands.

**The return by spring is the normal return, with every can.** The good side: the safety spring is proven in every cycle, and so is the drop of K-P. The price: spring, rack and motor must allow it easily (B8), and the motor feed is cut and closed again every time (B4). A driven return needs one more relay that holds K-P from REL until both plates are open; it would also take the ready proof out of the lock for the whole return. I do not advise it.

While the plates are closed, the wall lift has no motor power either (its K-P needs K-C1 and K-C2). Its platform must stand still while the can lands (B7).

### 5.3 Shutting and opening a hatch

1. All trains stop and are held. No train in an opening; every train at least D from a panel; beams clear and tested with their light off.
2. "May close" (117 or 118): lamp on, magnet fed.
3. A person pulls the panel shut. OPEN-A and OPEN-B open: K4 cuts the output that feeds the hatches before the panel reaches the track (ST3), and SR-T drops: all track and the command station are off. RONALD expects this, shows "hatch shut" and calls nobody.
4. To open: OPEN button, stop button, a push, or loss of power. All need less power, never more.
5. A person looks, sets all throttles to 0 and presses RESET 1 or 2. The safety relay starts only if both OPEN switches are closed and K4a and K4b are at rest. The track stays off.
6. RESET T, refused while a hatch is not proven open: the command station starts STOPPED, outputs off. "Clear stop", speed 0 to every loco, "power on" (D-441). B needs a new RELEASE; A stays HELD until the next beer train.

Trains may run while people are in the room (decided by the host). Only a hatch that is not proven open makes the loop dead; so closing a hatch for privacy stops the trains, and people do not. By the stop design it switches off all other track as well.

### 5.4 Switching on

An operator starts every run. There is no automatic start after a power cut, a restart or a stop, and every stop needs an operator's reset. The run start presses and the test of the lamps are in section 12 §A8.

1. Electronics on. Nodes report DISTRICT DEAD.
2. Stops released, all throttles at 0. RESET M: the machines have 24 V and stand still.
3. RESET 1, RESET 2: both hatches proven open. RESET T: the command station starts STOPPED, outputs off. All rails are dead.
4. The person presses RESET A and RESET B. The boards are not pulsing J7 yet, so K-RUN is at rest and the safety relay accepts RESET. J6 then reads "run", the pulses start, and the boards check "feed live". Rails at A and B stay dead.
5. RONALD and a person agree where every train and every can is (D-510). A train standing on the dead rails at A or B is confirmed by eye. "Clear stop", speed 0 to every loco, "power on". Machines may now home slowly, on RONALD's order only.
6. A cart left in the train's path is lowered with HOME A held down.
7. Speed 0 to every loco again, then RELEASE for B. A gets its RELEASE with the first beer train.

### 5.5 The two faster steps

- **The can waits just below the track: decided (D-804).** Cart floor 150 mm (6 in) below the rail, new switch S-WAIT parallel to S-CLR1. Design, faults and tests LW1 to LW14: WC. Not before the brake is fitted and tested.
- **Train leaves as soon as the cart is below the path: decided (D-811).** The cart stops at S-WAIT on its way down; no second long cam for S-CLR1 is needed. A light beam proves the opening of the shaft empty (A6, last free pin of node A), by the rules of WC 10.1. Checked a second time on paper: passed with six conditions (WC section 19). Until they are met, the train waits for the bottom switch.
- **Open: a hand in the upper opening.** The cart arrives there in under 4 s from the waiting place (WC 4.1).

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
| The two clear lines S1 and S2 joined, anywhere | one closed switch feeds both relays | at every RELEASE: K-R1 and K-R2 are fed one by one (section 12 §A3). B11, B29 |
| K-R1 or K-R2 welded | the other cuts; RD stays open; machine locked, the track lift also on its way down (steel pin, WC section 8) | same visit; also one by one at RELEASE |
| K-H contact welded | RD stays open; machine locked | same visit |
| Both clear switches wrong (one bent bracket) | K-H and RONALD remain | every trip, by step count: 2 mm (0.08 in) notice, 4 mm (0.16 in) FAULT. **Weak:** a program's work; B33 |
| T1 or T2 shorted, or no zener left at a coil | the clear switches still cut | at every RELEASE |
| Loco runs on with a keep-alive | stops inside the section if 3 s or less | **weak:** roster rule |
| Stop pressed, 24 V lost or plates move **while a train passes**; then RESET, or the spring opens the plates again | rails die by the wires; K-H drops: HELD. No restart without RELEASE | at once; **weak:** "stay dead" is node program, B24 |
| Tap 1 pair touches a rail or the bus | about 15 mA at most: cannot drive a train; or its fuse opens | tap 2, if the section is empty |
| BD20 dead | self-test fails: occupied | node |
| **Permission to move** | | |
| RD wire broken | machine cannot move | RDS missing |
| RD wires shorted | RDS on while LIVE: FAULT, no visit starts. Track lift: could move with the rails live up to the zone; its first movement kills the rails | before the next visit |
| CS photorelay or its wires shorted | RD still locks; CSS on while CS is off: FAULT | same visit |
| RDS or CSS opto dead, or stuck on | FAULT or no CS | same visit |
| K-P welded | K-RUN drops when the permission ends: motor off, brake on, no restart, by wire | at once; also the pause before every order |
| K-RUN welded | "alive" cut lost; K-P and the stop button still cut | all contacts: pause before every order. Motor or brake contact alone: RESET refused at the next run start |
| One of the two diodes at K-RUN shorted | nothing | **weak:** only by meter, six months |
| Both shorted, or one open | K-P and K-RUN chatter, motor feed chopped | "feed live" changes more than twice in 0.5 s: pulses off, FAULT. B28 |
| Program sends pulses on J7 while stopped | RESET does not work: nothing moves | SR lamp; rule in 3.3 |
| HOME A held and the program orders "up" | the wires allow it, with the rails dead | **weak:** RONALD and the board both refuse; the person lets go; tested by a person every month. HOME A stuck: CS pause at every loading |
| Zone switch Z1 or chain contact of Z2 lost, stuck or late | the other one stops the cart; the rails die through S-CLR | P4 and P5, by step count on the way up, every loading. **The CS pause does not find it:** the other switch hides it. B31, B33 |
| Zone cam Z2 lost | S-CLR1 and S-WAIT still keep the rails dead; Z1 stops the cart | must change on every trip |
| S-WAIT stuck closed | S-CLR2 still cuts | S1 not dark between bottom and waiting place, every can |
| Can stuck half way, or left on the cart | opening beam: CS does not come back, no RELEASE | same visit |
| Opening beam dirty, cut, bent or stuck on "light" | train held, or FAULT | dark slot; "blocked, then clear" with every can |
| Hand in the upper opening of the shaft | **not covered** | WC 4.1, open |
| Beam or reader dead | no CS | light-off test, timeout |
| **Unloader and wall lift** | | |
| Plate rack or spring broken on one side | that K-C stays off: rails dead | plate switches differ |
| 24 V shorted to one plate-open wire | the other K-C still cuts | S1 and S2 differ |
| One top switch or one "empty" sensor stuck | the other channel blocks | both must change with every can |
| Ready 1 and ready 2 wires touch | one real channel is left | every can: ready 2 must drop alone in the wall lift's pause, else no CS (section 12 §A4). B30 |
| REL stuck closed, or its wires shorted | plates could squeeze with RD, but without CS and ready | RELS on while the plates are open: FAULT before GO |
| REL wire broken, or RELS opto dead | permission drops as the can lands; or no RELS seen | must be on once in every visit |
| Plate-open switch lets go too late | a plate could reach the car outline before the lock acts | every can, by step count from "plates open"; B25 |
| Spring too weak to open the plates | not open within 3 s: rails stay dead | same visit |
| Hand beam output stuck "clear" | wall lift would not stop for a hand; it still rests loose and can be lifted | light-off test before each descent; by a person every month |
| Hand in the beam when a pause ends | the feed does not return: nothing moves | not a fault: "wait"; the operator is called after 2 min |
| Tray sensor wire cut | reads "empty" | not accepted: the last can did not break the beam |
| Can jams half way | no "arrived" from both sensors: rails stay dead | step 7 |
| Can falls onto the track | not seen for sure; "car empty" and no "arrived" hold the train | catch trays; a further beam is possible |
| **Lifts** | | |
| Brake does not grip | motor holds while alive; else falls to the foam foot, about 17 J | track lift: push test before every order, 2 s at the waiting place; both show only that it holds now; other brakes at each start |
| Brake transistor shorted | brake still needs SR, K-P and K-RUN; the waiting lift is asleep, so K-RUN is out and the can stays up. On waking it falls | track lift: push test before every order; others: start test |
| Belt breaks | cart falls inside the closed shaft, the brake does not help; a latch keeps the lower guard shut unless the cart is at the bottom (WC) | limit not reached, or S-WAIT opens without an order |
| **Stops** | | |
| Stop wire cut, or channels touch | SR off | SR lamp |
| One stop contact bridged | the other channel cuts | SR refuses the next reset |
| One contact of K-S or K-T welded | the second relay in series cuts | RESET M or RESET T refused |
| Loop supply lost | as a master stop | hut 0; RESET needed |
| A 15 V supply fails and returns | K-V drops SR-T: all track dead, and stays dead | RESET T needed. **Weak:** a very short dip or a welded K-V; then the command station's program keeps the outputs off, ST4 |
| 100 uF at a machine lost | the clamp remains; the board may be overstressed at RESET M | **weak:** by meter, yearly (E) |
| Soft charge bypass stuck closed; open | board may restart: position lost; weak motor | feed test at start; limit not reached |
| Bus isolation of one card fails | two failures needed to join two 0 V | meter check |
| **Hatches** | | |
| K4a or K4b welded | the other cuts the loop and its channel of SR-T | RESET 1, 2 and T refused |
| One OPEN switch stuck or shorted | the other drops the SR | SR refuses, at the next closing of that hatch; monthly by a person. Not at a run start |
| K-MAG welded | panel stays shut, loop dead; stop button or push opens it | CLOSED does not end |
| Spring broken | not proven open: loop dead | no OPEN |
| Panel knocked with a train near | loop dead; train runs on up to D and may touch the light panel | D4 |
| RESET at a hatch with a speed still stored | RESET 1 or 2 feeds nothing: the command station is off by wire until RESET T, then starts STOPPED | UNVERIFIED: ST2, ST4, B24 |
| RONALD sends an old speed or order after a return | a train starts after "power on" | **weak:** RONALD's rules (stop design 3.7), throttles to 0; ST4 |
| Hatch 24 V cable crushed | fuse blows, or one of the two stop poles is lost | each press with the hatch 24 V on (4.2); a pole without such a press for a month: by a person. B34 |
| Hatch 24 V off when a stop is pressed | all three optos dark | the press is not counted as a pole test |
| 24 V touches the track | a loco may run away | sleeves, plug families, analog mode off (D-438) |
| **Calling the operator** (locks nothing) | | |
| Computer, hut 0, its link or its supply dead | K-CALL drops: lamps and sounder; RONALD, if alive, also stops the trains | 5 s |
| Charger dead | K-CALL drops: lamps and sounder from the battery | at once |
| Alarm battery flat or its fuse open | no effect with mains present; in a power cut no lamp and no sounder, only the silence watch | **weak:** six-month task |
| Lounge pair shorted | the 1 A fuse opens; no lamps, no sounder. Screen, message and silence watch remain | next run start test |
| IN USE left off | no run starts | hut 0 reads its second pole |
| Message route dead | lamps, sounder and screen remain | number test at run start; screen |

**B stands on the main line.** Unloader stuck, ES2 pressed, its 24 V lost or node B dead: the whole loop stops until an operator comes; section 12 §B1 calls one. This is safe, and only a bypass at B removes it.

## 7. Sums

### 7.1 Pins, ids, addresses

| | A | B | Hatch 1 | Hatch 2 | Huts |
|---|---|---|---|---|---|
| Node id (CAN) | 19 | 20 | 17 | 18 | 1 to 16 |
| Address on the rails | 119 | 120 | 117 | 118 | 101 to 116 |
| Pins of 68 | 37 | 42 | 61 | 61 | 58 (hut 56, fifth strap, K-SV pole 2) |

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

The four K4 contacts now only give the faster cut, because K4 also drops SR-T. If B1 fails, they may go once ST3 shows the loop dead in time without them; each of the other four may then have 0.020 ohm at 3.0 A or 0.062 ohm at 2.0 A. K-T lies ahead of the command station and the booster and is not in this sum: at Omron's limit its two contacts lose 0.83 V of the booster's 15 V (ST1).

### 7.3 24 V, worst case (E)

| | Fridge | Track lift | Unloader | Wall lift | Each hatch |
|---|---|---|---|---|---|
| Motor | 1.0 A | 1.0 | 1.0 | 1.0 | none |
| Board and lamps | 0.3 | 0.8 | 0.2 | 0.4 | none |
| Panel | none | 0.3 | none | none | none |
| Brake or magnet | 0.5 | 0.5 | none | 0.5 | 0.25 |
| Relays, sensors | 0.2 | 0.4 | 0.4 | 0.3 | 0.35 |
| **Sum** | **2.0** | **3.0** | **1.6** | **2.2** | **0.6** |
| Lost in 8 m of 16 AWG | 1.8 % | 2.6 % | 1.4 % | 1.9 % | under 1 % |

All under a 4 A Class 2 supply. A fan or ordering box is not counted. Hatch 1 also feeds K4a and K4b, now 42 mA instead of 30: 0.61 A.

Stop circuit, on its own supply (E): SR-M and SR-T 0.20 A, six coils 0.09 A, lamps and optos 0.05 A: **0.34 A** of 1 A.

### 7.4 12 V and mains

- Call card: charger 0.3 A or less at 13.6 V, about 5 W, on G1. K-CALL coil 45 mA; lamps flashing 25 mA on average (E). Hut 0 gains 7 mA, the two stop inputs included: 0.10 A in all, regulator heat 0.32 W against 0.77 W allowed.
- Zone node 0.56 A; hatch node about 0.6 A; turnout hut 1.34 A. Four GST40A12 (3.34 A each) carry 0.56, 0.56, 1.2 and 2.7 A. The last is at 80 %.
- Mains by these sums: about 460 W out, 540 W in, **4.5 A** at 120 V. By the supplies' plates: about 940 W, 7.8 A. Both are under the 12 A allowed on a 15 A circuit; N17 is shared and its breaker is unread. The fridge has its own circuit. The stop circuit's 0.34 A at 24 V adds less than 0.1 A at 120 V.

| GFCI group | Loads | If it trips |
|---|---|---|
| G1 electronics | Pi, hut 0, stop loop, 4 x 12 V, alarm battery charger | SR-M and SR-T drop: all stop, hatches open; lamps and sounder from the battery |
| G2 track | 2 x 15 V, K-T at their outputs | rails dead, nodes still report; RESET T needed |
| G3 machines | 6 x 24 V, K-S at their outputs | machines rest, hatches open, all track dead |
| G4 tools | tool outlet | nothing else |
| Fridge | own circuit and GFCI | not ours |

Four GST40A12 may leak about 1.5 mA. The leakage of the 24 V supplies is not known; a GFCI trips at 4 to 6 mA (B14).

## 8. Decisions for the owners, most important first

| # | Question | Options | Advice, and what it changes |
|---|---|---|---|
| 1 | riley316 asks to waive the "holds without power" rule (D-540) for track lift, wall lift and plates | (a) no; (b) only for the wall lift; (c) all three | **Answered by the owners: (a). The rule stays for all three machines.** *Track lift:* brake. Without it the cart with a can falls about 2.2 m (7 ft 3 in; 17 J, E) at a power cut in the wrong moment, and since D-804 a can waits up there. *Plates:* spring. It also clears the train's path, frees the loop, and is the normal return after every can (5.2). *Wall lift:* brake (45 s a trip) or 4 mm screw (90 s; its hold is an estimate). The owners look at the wall lift again only with all three: the fixed tray, a passed drop test with a full can and the power removed, and a platform that lifts off by hand. Brake and screw would both hold a trapped hand after a stop, so D-583 asks for a way out: (1) fixed tray and guard, so that no hand is there; (2) the platform only rests on the cart and lifts off with about 8 N (E, B7); (3) a **hand release lever** on the brake. The screw has no (3), so I prefer the brake |
| 2 | May the node cut the rails before the machine moves? | (a) yes, cut or withhold only; (b) machine switches alone (D-506 as written) | **(a).** With (b) the machine starts beside live rails and the wired "rails dead" lock cannot be used at the start |
| 3 | Dead section at B on the main line (open: PQ-301) | (a) yes, the loop stops while unloading; (b) also a bypass at B, about 2.7 m (9 ft); (c) none | **(a)**, and keep room for (b). With (c) a loco can drive into the unloader |
| 4 | Hatches in Phase 1 | (a) pulled shut by hand, magnet holds; (b) motor from the start; (c) open frames, panel later | **(a).** It departs from L6 (motorised, D-522). (b) adds light curtains, contact edge, clutch and timer per hatch. (c) no privacy |
| 5 | Hatch without power | open or closed | **Open**, but only if neither wall is fire rated. W1 is recorded as not rated; the south wall is less sure. A rated wall needs a listed closure that shuts by itself |
| 6 | Do the zone arms still hold (D-639 to D-662)? | (a) all; (b) at A only; (c) none in Phase 1, dead rails at A instead | **Answered by the owners: barrier arms are included in Phase 1.** Their design is separate (`arms-design/barrier-arms-design.md`) and not merged yet: pins, relays, wires, 12 V loads and times in this text are without arms. The dead rails stay the barrier, at A dead by default and live only for a beer train (5.1, steps 3 and 17). **Open until the merge:** D-653 and D-662 ask that the rails are fed only for the right train, *proven in hardware*. Here that is a rule in the node and in RONALD; wired is only "machine clear". Both designs use the names K-T and K-V for different relays: rename one pair |
| 7 | Magnet links in the plates before the first run with the train | yes; later | **Yes.** They are the hand protection when powered: up to 48 N by his estimate |
| 8 | Cupboard | in the room; or lounge side of its wall | **In the room.** Short cables, keyboard in sight of B. The catch: nobody reaches it while a hatch is closed for privacy, so a master stop outside is needed. If private use matters more: lounge side, and every machine cable crosses the wall. *Trains with people in the room: answered by the host, yes. Only a hatch that is not proven open makes the loop dead* |
| 9 | Zone nodes instead of "the lift's own controller" (D-741) | (a) zone node; (b) lift's board | **(a).** Rev H has no input or serial port for it |
| 10 | Rail cuts | (a) both-way lengths; (b) one-way lengths | **(a)** where they fit. Later means lifting track |
| 11 | Stop buttons | one per station, two at B, also killing the rails there; or motors only, or one per machine | **One per station, rails too.** At B this stops the loop |
| 12 | While a hatch is shut | (a) whole loop dead; (b) zones | **(a)** in Phase 1, cuts laid for (b). By the stop design all other track is off too, and RESET T follows every hatch opening (its question 9). It also drops the separate hatch beam relay of D-702 (3) |
| 13 | Reset after every hatch opening | a person; automatic | **Answered by the host: every stop needs an operator's reset, and an operator starts every run** |
| 14 | Place of the unloader and wall lift boards | (a) in the tower at the track, as riley316 drew by his owner's wish; (b) one box on the wall below | **(b).** The cards and stop relays do not fit in (a), and (b) needs no ladder. Motor leads get longer. Ask riley316 |
| 15 | Fridge barrel hold | 3:1 gear and the same brake; worm gear; sloped tray | **Gear and the same brake** (0.92 Nm worst, his figure; about 1.5 Nm held) |
| 16 | Fixed tray at the wall lift | yes; no | **Yes.** No hand goes near a moving platform. Also one of the three conditions in question 1 |
| 17 | Locos with a keep-alive at hatches and lifts | barred until measured; allowed | **Barred until measured** |
| 18 | After a stop, what keeps the rails at A and B dead until RELEASE | (a) the node's program; (b) also wired, two more relays for each spot | **(b).** The cut itself is wired in both cases. (b) also covers a mistake in the node's program, and a person stands there when RESET is pressed. Until it is drawn, B24 and ST10 are the only proof. **Node A has no pin left for it;** the set pulse on D6 and the cut by T1 and T2 may do without one |

## 9. UNVERIFIED, and the test that settles it

Tests ST1 to ST10 of the stop circuit are in the stop design, section 7.

| # | Not proven | Bench test |
|---|---|---|
| B1 | G7SA pin numbers and coil polarity; contact resistance; rest contact opens before the rail contacts close | read the drawing, then meter; scope both contacts |
| B2 | Two switches on one Rev H input, on the chip's second converter too | 1,000 changes, long lead, motor running |
| B3 | K-RUN drops within 0.2 s of a frozen program | freeze it with the motor stepping |
| B4 | Closing the motor feed again does not reset the board, and the motor driver bears having no motor voltage | scope on VIN with the 22 ohm soft charge; then 1,000 full unloading cycles with a can. With K-SC: also the 0.3 s pause |
| B5 | Track lift holds and stops | full can, 24 V removed: 10 stops, 1 hour, no creep. Distance (15 mm, E) under the 30 mm (1.2 in) of zone margin; the first switch, Z2, stands 44 mm (1.7 in) below the rail for the top of the can, Z1 34 mm. With the can waiting: also LW1 to LW14 (WC section 14) |
| B6 | Barrel holds with a full box | 24 V removed at every angle |
| B7 | Wall lift: brake holds; top switches stay pressed while a can lands with no motor power; platform lifts off with about 8 N. The same without a brake only if question 1 is to be opened again | full can, 24 V removed at the top and half way (his test T5); 100 landings; scale |
| B8 | Plates open by spring in every cycle, driver off, motor turned backwards, within 3 s; with a can too; link slips near 12 N | force on a scale; 1,000 full cycles with a can, time of each return |
| B9 | Order at release: REL, can roll, "empty" ends; ready lines | slow run, first **without** REL (1.2), then with it; then cut, short and join each ready wire |
| B10 | Top switches stay pressed while parked | after riley316 changes the 3 mm back-off |
| B11 | Lock loop: RDS, CSS, RELS; tap 1 | short RD, CS and the REL pair, join S1 with S2, cut each wire: each must give FAULT, no CS or no GO; joined S1 and S2 must show in the one-by-one test at RELEASE (B29). Tap 1 pair on a dead section: 15 mA or less |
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
| B27 | The can stays on the car | full can, emergency stop from Limited, 20 times, on a curve |
| B28 | K-P and K-RUN watch each other; the pause; the diodes | Hold K-P in, end permission: feed off in 50 ms, no restart. Hold K-RUN in: found. Short one diode: no buzz. Short both; **open one**: FAULT within 1 s, feed stays off. Hand in the beam at a pause: "wait". J7 stuck high, then low. 1,000 cycles |
| B29 | Rail relays one by one | Join S1 and S2 at card, box, coils: FAULT. Scope: rails dead in every single step; **release time with diode and 15 V zener under 50 ms**, voltage at T1 and T2 under 40 V |
| B30 | Ready 1 and ready 2 apart | Join the ready wires; bridge the platform beam: no CS |
| B31 | CS pause; brake push | Bridge Z1, then HOME A: found. 1,000 CS pauses: no creep, no board restart. **Brake push at reduced motor current, 1,000 times: movement under 1 mm (0.04 in).** That Rev H can reduce the current is part of the test |
| B32 | K-KA test | Hold K-KA in: no RELEASE. Hatch node: K-KA test refused while CLOSED |
| B33 | Step count finds a moved bracket and gives no false notice | Move each bracket, **Z1 too**, 3 and 5 mm (0.12 and 0.20 in): notice, FAULT. 1,000 trips with pauses: no false notice |
| B34 | Hatch stop pole test | Bridge each hatch stop pole: found. **Press with the hatch 24 V off: not counted** |
| B35 | Lamps, sounder, battery | Pull computer, hut 0, charger, mains: lamps in 5 s, and trains stopped. **Planned run end: lamps stay dark.** Short the lounge pair: fuse opens. Battery alone: 16 h, then the cut-off |
| B36 | Messages and silence watch; whether the firm's licence covers both | Message in 1 min; Wi-Fi off: "may be Wi-Fi"; silence found; planned run end: no call; TEST holds the calls; search log and screen for the link: not found |

**At acceptance and after work on a machine**, with an operator present and nobody's hands at the machines. Not before every run: these tests order a machine to move while a proof is missing, and people may be in the room. In daily running the automatic tests of section 12 take their place.

1. A, HOLD set, no train: order "up". The cart must stop at the zone switch (no CS), and the node must have seen both clear lines open. Also, right after switching on and before homing: hold HOME A and order "up"; the board must refuse.
2. B, rails LIVE, no car: order the plates. They must stop and spring open, and the rails must stay dead until RELEASE.
3. B, HOLD set, no car: order the plates again. Now "rails dead" is closed, so only CS, ready and REL can stop them. RELS must stay dark.
4. B, empty beer car at the spot, wall lift lowered: order the plates. They must stop (no ready 1 and 2).
5. Wall lift: cover the hand beam while it moves. It must stop.
6. Press each stop, then RESET. The rails there must stay dead until RELEASE.

**No type chosen yet, so no circuit is final:** safety relay, loop supply, K-V, 100 uF and clamp, brake, magnet, one-plunger switches, alarm battery with charger, key switch, lamps and sounder, 24 V supplies, 24 V beams, bus isolator, stop buttons, tap fuse, soft charge parts, FLOW panel converter, fridge relay box.

## 10. What this changes in earlier decisions (all proposed, none written)

| Decision | Change |
|---|---|
| D-741 (as D-746 already proposes) | Reader, beams and "can car at spot" on a zone node, not on the lift's controller |
| D-506 | The cut may also come from the node, before the cart moves. Two relays and two switches, not one. No unloading siding at B in Phase 1 |
| D-583 (PQ-304) | Kept: wall lift with tray, loose platform and a brake with hand release |
| D-583 (PQ-301), D-511 | The dead section at B is answered with yes, if the owners agree |
| D-425, D-511 (4), D-481 | The unloader's interlock is wired as well as going through the Pi. PR #282 still says the second HOME contact "does not cut track power" |
| D-540, D-671 | Stand, for all three machines (question 1, answered) |
| D-535 | Links earlier: before the first run with a train |
| D-639 to D-662 | Arms are in Phase 1 (question 6, answered); their design is separate and not merged yet |
| D-652 | A zone node also at B, which has no siding |
| D-653, D-662 | The dead section becomes the lift section. "Right train, proven in hardware" is only a rule in the node until the arms are merged |
| D-522 (L6), D-502 | Hand-closed hatches first; motor later on the same circuit |
| D-702 (3) | No separate hatch beam relay in Phase 1 |
| D-509, D-518 | Kept: a stop at every station and in the room, none through the Pi. The buttons in the room and at the order station are master stops; a second master is outside the room |
| D-577 | The master stop part still waits for the owners |
| D-751, D-752 | Kept: a shut hatch kills all three track outputs; no return after a power cut without a person |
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
| 1 | Major. After a stop, a 24 V loss or a plate that moved, the rails at A and B could come back by themselves with a train on them | K-H rule in 4.1: it drops at once, RESET never closes it, only RELEASE does. B24 and session test 6. A wired version is recommended in question 18. Lines 4 and 9 of section 1 corrected |
| 2 | Major. The unloader's return stroke is by spring in every cycle, not driven | Said in 5.2; driver off at "arrived"; 22 ohm soft charge instead of the NTC; B4 and B8 over 1,000 cycles. Driven return named and not advised |
| 3 | Major. One contact, REL, goes past three proofs, and a short was not seen | Tap P3 and signal RELS to node B, pin A6; session test 3; option to leave REL out. One difference: at B the "rails dead" lock closes again some ms after the plates leave open, because their own switches kill the rails. So the old session test was unclear, not blind |
| 4 | Major. The tap 1 pair carried live track power past the cut relays into every node box | Two 510 ohm resistors and a fuse for each node in the cupboard; at most about 15 mA |
| 5 | Major. The wire table missed switch pairs, Rev H leads and the hatch's D5, and named no connectors | Section 4.3 rewritten: W38 to W65 added, both ends named; D5 by an opto. The connector part numbers and crimp sizes stay open |
| 6 | S1 and S2 in one cable | W10a and W10b, own cables. A join inside a box is now found at every RELEASE (section 12 §A3) |
| 7 | "HOME A only lowers a cart" was not true of the wires | Text in 4.1, rule in 3.3, session test 1 |
| 8 | RESET blocked if the program keeps pulsing | Rule in 3.3: no J7 pulses while J6 reads "stop" |
| 9 | Track voltage sum left out W3 | 7.2 redone with W1, W3 and feeders; W3 now 16 AWG. Limits are 0.010 and 0.031 ohm per contact, not 0.021 and 0.042 |
| 10 | "Dead by default" at A was not in the steps, and it is no hardware proof | Step 17 in 5.1; question 6 and section 10 say what is still open |
| 11 | Fridge relay box trigger and the FLOW panel's own converter were lost | Back in 3.3, parts list, W39 and W64 |
| 12 | Wall lift brake or screw could hold a trapped hand | Question 1: tray and guard, loose platform, hand release lever on the brake; brake preferred to screw |
| 13 | Stuck output of the hand beam not covered | Light-off test before each descent without a further output; row in section 6; B26 |
| 14 | No figure for plates that start under a passing train | 5 mm (E) in 1.2 and 4.1; B25. riley316 must confirm the room |
| 15 | Three mentions of an outside trade that the host does not want in the text | Removed; technical content kept |

**Found while reading once more:** the same return by itself existed for the whole loop after a hatch RESET (since cut by wire: K4 drops SR-T, 4.2). The tray sensor reads "empty" on a cut wire (3.3). The wall lift stands without motor power while the can lands (5.2, B7). The hatches' 24 V does cross the wall (line 14 of section 1).

**Not checked:** PR #282 is not in the local repo, so what 1.2 says about it rests on an earlier reading.

## 12. Unattended running (proposed, on paper only)

Part 4, second version, with a checker's 15 faults worked in. Nothing here is built, powered or tested. §A1 to §B4 are headings of this section; B28 to B36 are bench tests, in section 9.

Basis, decided by the host: trains may run while people are in the wellness room, and only a hatch that is not proven open makes the loop dead. An operator starts every run and resets after every stop. An operator attends testing and commissioning; unattended running comes only after the acceptance tests.

### Part A. Welded relays and stuck switches, found without a person

**Answer.** The relays that let a machine move are switched off and seen off at every visit. A person tests only what a hand must move.

Force-guided relay (G7SA): if a working contact welds, its rest contact cannot close. In the start path, it blocks the next start by wire.

#### §A1. Every relay and switch

| Part | Welded or stuck | Found before | Found now | Blocks the next movement |
|---|---|---|---|---|
| **K-P**, 4 machines | permission stays on | unloader: each can; else session test | before every order (§A2) | **wire** |
| **K-RUN**, its timer | frozen program not cut | start, RESET | all contacts stuck: before every order (§A2). Motor or brake contact alone: at RESET, so every run start | program before an order; **wire** at RESET. Until then K-P and the stop relay still cut |
| **The two diodes at K-RUN** | one shorted: no effect; both: K-P buzzes | no | one shorted: **by a person, six months**. One open, or both shorted: "feed live" chatters, FAULT (§A2) | program |
| SR, 8 | one of two cuts lost | RESET | every run start | wire |
| K-R1, K-R2 | one rail cut lost | each visit | also one by one (§A3) | wire: RD open |
| K-H | HOLD does not cut | each visit | same | wire: RD open |
| K-KA, zone nodes | frozen node keeps outputs | start | each visit: D7 stops 0.3 s, D29 must go dark | program: no RELEASE |
| K-KA, hatch nodes | same | start | run start only, **never while CLOSED or while the magnet is fed**: K-MAG hangs behind K-KA, and the hatch would spring open during private use | program: no "may close" |
| CS photorelay | CS always on | each visit | same | program; RD still locks |
| T1, T2 (§A3) | one-by-one test blind | new | every RELEASE | program: no RELEASE |
| K-C1, K-C2 | "plates open" false | each can | same | wire: rails; program: plates |
| K-E1, K-E2 | "ready" false | no | each can (§A4) | program: no CS |
| **S1, S2 joined at B** | one switch feeds both rail relays | no | every RELEASE (§A3) | program: K-H opens |
| **Ready 1, 2 joined** | one channel left | session test | each can (§A4) | program: no CS |
| **Clear switches, bent brackets** | "clear" too early | session test | every trip (§A5) | program: no RELEASE |
| **Z1 or Z2 chain contact lost or late; HOME A stuck** | cart enters the zone without CS | session test | every loading (§A5) | program |
| **S-WAIT** | "clear" at the wrong place | new | every can: S1 dark below and above it | program: no RELEASE |
| Z2 | S-CLR1 remains | every trip | same | program |
| REL | goes round CS and ready | each can | same | program |
| Plate-open switch late | plate nears the car | machine check | each can: opens within 2 mm (0.08 in) by step count from "plates open" | program |
| Top A, B, lever, platform beam | one channel left | each can | same | wire: other channel |
| Wall lift "below zone" | descends with plates closed | session test | each can: K-P must drop while plates are closed | program |
| Hand beam | hand not seen | each descent | same | program |
| Fridge HOME; cart at bottom | can falls without a cart | second one only | both copied, each can | program |
| Door, guards, links | open one not seen | session test | door: each refill, two contacts compared; else person | program |
| K4a, K4b | one loop cut lost | RESET | every run start | wire |
| OPEN-A, OPEN-B | one of two channels lost | closing | at each closing of the hatch; else monthly by a person. They move only with the panel, so a run start proves nothing about them. The second OPEN switch still cuts | wire |
| K-MAG | panel held, loop dead | opening | run start, panel open: on 0.3 s, off, D5 follows | program |
| **Hatch stop poles** | one of two lost | monthly | each press **made with the hatch 24 V on** (§A6); a pole without such a press for a month: by a person | program |
| Other stop buttons | one channel lost | when pressed | run starts, in turn | wire: SR |
| Master and track stop relays K-S (4), K-T (2) | power stays on | not stated | run start, rest contacts in the reset path | wire |
| Brake, its transistor | cart may drop | start | track lift: every order; else start | program |
| Soft charge bypass | weak motor or restart | start | same | program |
| Turnout hut: K-KA, K-SV, K-FE, K-RT | outputs stay fed; wrong frog polarity, a short | K-KA at start | K-KA before a run's first route; K-SV: second pole to free pin D22; K-FE, K-RT: person | program: no route |

#### §A2. K-P and K-RUN watch each other (each machine card)

K-RUN becomes G7SA-**3A1B** (already used); K-P stays 2A2B.

```
PERMISSION  end of chain (4.1) - K-RUN work 3 -(Q)- K-P coil - 0 V
ALIVE       24 V - K-P rest 2 -+- K-RUN coil - alive transistor - 0 V
            (Q) - 2 diodes ----+
MOTOR       ... SR-1 - K-P work 1 - K-RUN work 1 - J2      as now
BRAKE       ... SR-2 - K-P work 2 - K-RUN work 2 - coil    as now
RESET       RESET - K-RUN rest 1 - SR                      as now
BOARD       K-P rest 1 - IN6 b                             as now
```

- K-RUN can pull in only while K-P is at rest. Then K-P may pull in, and Q holds K-RUN.
- **K-P welded:** when permission ends, Q is dead and K-P rest 2 stays open, so K-RUN drops: motor off, brake on, within 50 ms (E), and no restart. This also works during a movement.
- **K-RUN welded:** the feed stays on in the pause. If only its motor or its brake contact welds, K-P still cuts, the pause reads "feed off", and the weld is found at RESET.
- All contacts are used (2 + 2 and 3 + 1).
- **Two diodes in series, so that one shorted diode does no harm.** No automatic test finds that first short: a person measures both every six months and after work on the machine (§A8). Both shorted: K-P buzzes without permission. One open: K-P and K-RUN chase each other and chop the motor feed. Program rule for both: **"feed live" changes more than twice in 0.5 s = stop the J7 pulses, FAULT.** K-RUN then drops and stays out.
- The chain carries 15 mA more: RD pair 45 mA, W22, W40 and W45 34 mA, the other permission wires 30 mA. The hand beam's output must carry 50 mA.
- Fridge: a diode in each leg, else one copy sees both; a second opto brings HOME to IN4's free half. K-P rest 1 stays unread there; a weld shows as "feed does not return".

**The pause**, before every order, machine standing: J7 stops for 0.3 s. The board must read feed off and K-P at rest, then feed on. Total 0.7 s (E). J7 stays high in one pause and low in the next, because the timer must treat both as "stopped". D7 of the nodes does the same in the K-KA test. B28.

**A hand in the beam is not a fault.** The wall lift's chain starts at the hand beam, so with a hand there the feed does not return after its pause. If "hand clear" is off, the result is **"wait"**, not FAULT. The pause is repeated when the beam is clear; only the 2 min rule of §B3 calls the operator.

#### §A3. Rail relays one by one, at every RELEASE

```
12 V - T1 - SR-3 - S-CLR1 -(S1)- K-H pole 1 - K-R1 coil
12 V - T2 - SR-4 - S-CLR2 -(S2)- K-H pole 2 - K-R2 coil
across each K-R coil: diode and 15 V zener in series
```

T1, T2: photorelays TLP241A in the node, pins D37 and D38, lit from the K-KA switched 5 V. Reset means rails dead. **Outside the test both are on**, else S1 and S2 could not be read while the rails are HELD.

The diode with the zener keeps the switch-off voltage at the photorelay near 28 V, under its 40 V, and lets the relay release faster than a plain diode would.

| Step | On | Must be read |
|---|---|---|
| 0.10 s | K-H, T1 | K-R1 in, K-R2 at rest; S2, RDS, tap 2 dark |
| 0.10 s | K-H | both at rest |
| 0.10 s | K-H, T2 | mirror image |
| 0.10 s | K-H | both at rest |
| then, 0.10 s | all | LIVE |

The rest steps are 0.10 s because Omron's 20 ms release time holds without a coil diode; bounce and the node's scan come on top. Total 0.5 s.

If S1 and S2 touch anywhere, both relays pull in at the first step and K-H opens within 20 ms: FAULT. Acceptable: the machine is proven clear and speed 0 was sent. The node's 250 ms blind time after RELEASE becomes 700 ms. B29.

#### §A4. Ready 1 and ready 2

The platform beam's sender moves to the transistor that feeds the hand beam's sender. In the wall lift's pause both go dark: **ready 2 must drop while ready 1 stays.** Joined wires keep both on.

Free rest contacts of K-E1 and K-E2 report to node B, pins D33 and D24 (new plug M1c, 3 poles; 4-core cable W66, one core spare). A cut wire fails the test. No proof since the last can: no CS, plates stay open. B30.

#### §A5. Zone switch and brackets

**Z1, HOME A:** at the top, after "can on train", node A takes CS away for 0.3 s. K-P must drop. If not, HOME A or CS is stuck, or both zone switches are: the cart goes down, then FAULT. The cart hangs on its brake meanwhile, so it is proven first at the bottom: the motor pushes up weakly, the switch must stay pressed. **Before the pause the brake goes on and 0.2 s pass;** otherwise motor and brake lose power together and the cart drops 10 to 40 mm (0.4 to 1.6 in, E). B31.

This proves only that **one of the two** zone switches is open **at the top**. One that opens late would let the cart some millimetres into the train's zone. So Z1 is copied to IN1 b by opto P4 and the chain contact of Z2 to IN3 b by opto P5 behind it, and the place of each is checked:

**Brackets:** the board counts motor steps. **Bottom, S-WAIT, Z2, Z1 and top** must change where they did at acceptance: 2 mm (0.08 in) off = notice, 4 mm (0.16 in) = FAULT (E). Node A checks the order of S1 and S2. This also finds both bent by one blow. B33.

- **The count is set to zero in every trip:** at the bottom switch going up (track lift), at "plates open" before every closing (unloader). Positions are compared within one trip only and on the way up. Reason: the motor feed is cut at each pause, and the motor may jump up to 2 full steps either way when it returns; carried over a day, that would reach 2 mm and give false notices.
- **The count measures the board's contact, not the lock's.** So the three bottom contacts (S-CLR1, fridge chain, board) must sit on one plunger, and the two Z2 contacts (S-CLR2, chain with opto P5) on another. The switch type is not chosen. Comparing the times of node A and the board instead was looked at: two buses with up to 250 ms delay blur some 20 mm (0.8 in, E) of travel, so it finds a lost cam but not a bent one.

#### §A6. Hatch stop poles

```
supply plus -(p)- pole 1 -(a)- loads -(b)- pole 2 -(m)- supply minus
opto 1 + 15 V zener: (a) to (m)     opto 2 + 15 V zener: (p) to (b)
opto 3, "supply present": (p) to (m)
```

**A press counts as a pole test only if opto 3 stays lit while optos 1 and 2 both go dark.** Without opto 3 the test would pass falsely whenever the hatch 24 V is simply off (master stop, K-S open, G3 tripped). One still lit = that pole is bridged or welded: FAULT. The zeners stop optos 1 and 2 lighting each other through the loads.

The optos sit in the cupboard behind K-S2. W32 from there becomes 5-core: D4 as before, D22 (opto 3), D23, D24 and 0 V of the hatch node. A cut core reads "dark", so RONALD also needs optos 1 and 2 seen lit before the press. B34.

#### §A7. Order and time

| When | Test | Added |
|---|---|---|
| Wall lift back at the top | pause | 0 |
| Before A goes live, lift then asleep | its pause, brake push, 2 s brake proof at S-WAIT | 0 |
| Train on its way | other pauses | 0 |
| Before A goes live | K-KA 0.3 s, one by one 0.5 s | 0.8 s |
| Lift at the top | CS pause, feed returns | 0.7 s |
| Before the train leaves A | brake on 0.2 s, one by one 0.5 s | 0.7 s |
| **Order to can ready** | | **2.2 s (E)**, 1.3 to 1.5 % of the modelled 2.4 to 2.8 min |
| Before the train leaves B | K-KA, one by one | 0.8 s, train only |

Test failed or missing = FAULT, operator called. "Wait" for a hand in the beam is neither.

**With people in the room:** pauses move nothing, the brake push under 1 mm (0.04 in, E). Session tests 1 to 4 (section 9) move a machine without a proof, and a hand could be there: they stay only in acceptance and repairs, with an operator present.

#### §A8. What still needs a person

| Interval | Task | Reason |
|---|---|---|
| Run start | with the 24 V on: press the stop named on the screen (ES1 to ES4 and EST in turn). Then a master stop (the four master buttons in turn); release, then the resets in the order of 5.4. Confirm lamps and sounder | the first press checks its poles or channels, the second K-S, K-T, K4 and every SR |
| Month (E) | cover the hand beam with a card during a descent; open each guard; unseat each link; shut each unused hatch (OPEN-A, OPEN-B); press each hatch stop that has no counted pole test in the month; after switch-on hold HOME A: "up" is refused | only a hand changes these |
| Six months (E) | both diodes of each card by meter, power off; frog relays by meter; alarm battery with its charger unplugged: voltage under lamp load after 10 min; springs, cams, trays by eye | hidden first faults, slow wear |
| After work on a machine | its acceptance tests, both diodes by meter | adjustments change |

KITT LINK refuses a run if a task is overdue. A run ends at least daily, so start tests stay fresh. The month is judgement: most of these faults need a second one to do harm. The hand beam and HOME A have no such margin.

**Still weak:** "program" blocks need correct programs, so at acceptance each fault of §A1 is put in by hand.

#### §A9. Changed counts

| Item | Before | Now |
|---|---|---|
| Pins, node A; node B | 35; 38 of 68 | **37; 42** |
| Pins, hatch node | 58 | **61** (D22, D23, D24) |
| Pins, turnout hut | 57 | **58** (D22: K-SV pole 2, one wire inside each hut) |
| Pins, hut 0 | D0, D1, D5, D20, D21, D31 to D33 | plus D30, A6, A7 (§B1) |
| Rev H inputs, track lift; fridge | 8; 8 of 10 | **9** (Z1), later 10 (S-WAIT); **9** (HOME) |
| G7SA-2A2B 24 V; G7SA-3A1B 24 V | 12; 2 | **8; 6** (4 K-RUN) |
| Photorelay TLP241A | 2 | **6** (T1, T2 at A and B) |
| Optos | 20 | **30**: hatch stops 6, call card 2, Z1 1, fridge HOME 1 |
| Zeners 15 V | 0 | **8**: hatch optos 4, K-R coils 4 |
| 24 V beams, output | 25 mA or more | **50 mA or more** |
| Cables | W1 to W65 | W32 5-core; W66 (§A4); W67 to W71 (§B1) |

The stop circuit (4.6) comes on top: G7SA-2A2B 24 V **6**, 3A1B **12**, 3A3B **2**; optos **32**; two more inputs at hut 0; W80 to W90, W80 in place of W37. The node pins stay.

### Part B. Calling the operator after a stop

**KITT is already safe when it calls.** The call only shortens the wait; no lock counts on it. **No remote reset, ever:** no message or web page can reset, release or start.

#### §B1. Four layers

**1. Lamps and sounder**, on a call card with its own 0 V ("0V-CALL")

```
G1 - float charger --------+- 39 ohm - K-CALL coil - timer 74HC123 (5 V regulator) - 0V-CALL
                           +- diode -+
battery 12 V 1.2 Ah - fuse 1 A ------+- cut-off 10.5 V - IN USE pole 1 - K-CALL rest contact -+
          +-----------------------------------------------------------------------------------+
          +- flasher, 10 % on - lamps: room, lounge
          +- 30 s timer - sounder, lounge
hut 0 D30 - opto - timer       K-CALL pole 2 - opto - hut 0 A6       IN USE pole 2 - hut 0 A7
```

- **IN USE** is a key switch turned by hand, never by a program. Hut 0 reads its second pole. IN USE off: no run starts; turned off during a run: KITT finishes the order and ends the run.
- **Hut 0 pulses K-CALL while the computer is up and no call is open, also outside a run.** A planned run end keeps the pulses, so it gives no alarm.
- **K-CALL (G2R-2, 12 V) drops** on: a stop or FAULT (RONALD opens a call); computer silent for 3 s; hut 0 dead; charger supply dead; mains lost. Then the lamps flash and the sounder runs 30 s.
- **RONALD reads K-CALL. "Dropped" without a call of its own, or no reading for 3 s, is a stop.** So there is never an alarm while trains go on running.
- **The operator turns IN USE off only before shutting KITT down.** The screen says so at shutdown.
- **Its own supply.** Hut 0 has only a floating 9 V supply with little regulator margin, and no 12 V. The coil and the timer therefore hang on the charger, and hut 0 touches the card only through two optos. The charger feeds the coil ahead of the diode, so the battery never holds K-CALL in.
- **Fuse 1 A at the battery terminal**: the lead runs through the wall to the lounge, and no stop button and no K-S can switch this source off.
- **Endurance (E):** two LED lamps of 0.1 A, 10 % on, with the card 25 mA on average: 24 h from half of 1.2 Ah. With mains present the charger carries the lamps. The cut-off protects a lead battery in a longer power cut; the lamps then go dark.
- Every run start stops the pulses for 2 s: the operator confirms lamps and sounder. **This does not prove the battery,** because the charger may be feeding the lamps; that is the six-month task. Until then a dead battery is hidden, and in a power cut only layer 4 is left. B35.

| Part (none chosen) | Count |
|---|---|
| Call card: K-CALL G2R-2 12 V, 74HC123, 5 V regulator, 2 optos, diode, 39 ohm, cut-off, flasher, 30 s timer | 1 |
| Lead battery 12 V 1.2 Ah; fuse 1 A with holder at its terminal; float charger, 13.6 V at the battery, 0.3 A or more, output not joined to earth | 1 each |
| Key switch IN USE, 2 separate NO contacts | 1 |
| LED lamp 12 V, 0.1 A or less; sounder 12 V, 0.2 A or less | 2; 1 |

| Cable | From | To | Wire |
|---|---|---|---|
| W67 | hut 0: D30, A6, 0 V | call card, hut side of the two optos | 4-core 24 AWG, one spare, 5 V, 5 mA |
| W68 | hut 0: A7, 0 V | IN USE pole 2 | own 2-core 24 AWG, 5 V, 0.5 mA |
| W69 | battery and fuse; IN USE pole 1 | call card | 2 x 2-core 20 AWG, 12 V, 0.4 A, fuse 1 A |
| W70 | call card | lamp in the room | 2-core 20 AWG, 12 V, 0.1 A |
| W71 | call card | lamp and sounder in the lounge, **sleeve L** | 3-core 20 AWG, 12 V, 0.3 A |

**2. KITT LINK screen:** reason, place, first step: "Wall lift: hand beam blocked. Look at the platform, keep hands out."

**3. Message** to the operator on duty, entered at run start: at 0 and 5 min; at 10 min also to a second operator; then every 30 min (E), until someone acknowledges **at the KITT keyboard**. It names nobody. The run start sends a three-digit number that the operator types in, which proves the route.

**4. Silence watch:** KITT reports every 2 min during a run, and reports the planned run end, after which the watch rests. Something outside KITT calls after 6 silent minutes with its own text: **"KITT silent, may be Wi-Fi"**, so that nobody reads it as a proven stop.

**Test state.** Entered at the keyboard, outside a run only. It holds layers 1, 3 and 4 during the monthly tasks and the run start presses; the screen shows TEST. No run can start in it, and it ends by itself after 60 min (E).

#### §B2. Which way to send

| Way | For | Against |
|---|---|---|
| **Teams workflow** (web link that posts to a channel) | on phones already; outgoing only | firm's permission; needs office Wi-Fi |
| E-mail | simple | easily missed; needs a mailbox |
| Text message by modem | works without Wi-Fi | contract; more hardware |

**Recommendation:** Teams, plus a scheduled workflow in Microsoft 365 as silence watch. If the firm says no: the modem, and the silence watch needs another host. That the firm's licence covers both is UNVERIFIED (B36).

**Only calls are posted to the channel.** The 2 min report goes to the workflow's own store: in the channel it would be 720 posts a day, people would mute it and miss the real call.

The link is a secret. It and the duty list live in one file on KITT's computer, **outside the repo folder**; the public repo holds an empty example. The link is never written to a log and never shown: the screen says "set" or "not set". A failed send shows on the screen.

#### §B3. What calls, and what waits

| Reaction | Cause |
|---|---|
| **At once**, all layers | FAULT; stop button; power or computer lost; can missing; machine or train stopped in the path; train overdue; short circuit; hatch half open or hand beam blocked for 2 min |
| **Message only** | "Hatch: RESET needed"; can not taken for 30 min (E); fridge empty |
| **Screen only** | hatch shut for privacy; switch position drifting; hand beam blocked under 2 min; task due soon |

The hatch message gives no reason: many people read the channel, and the reason would tell them when somebody used the room in private.

#### §B4. People

- **Who ordered** sees: "KITT has stopped. Your beer is delayed and an operator has been called. Please do not reach into the machines." New orders are refused. The operator delivers or cancels.
- **The operator** reads the screen, looks, and presses the station's stop before reaching in. Then: cause removed, every can found, train positions confirmed, throttles 0, RESET at the machine (after a master or hatch stop: the resets in the order of 5.4), "clear stop", "power on", start the run.
- **A can left standing** on the tray is no stop; the next order waits. After a stop no can moves by itself: the operator takes it out and enters it. Over 30 min out of the fridge (E): a new can.
- **Night:** at a set hour RONALD finishes the current order and ends the run. IN USE stays on and the lamps stay dark. A stop outside duty hours sends one message; the lamps flash and KITT waits, safe, until morning. A master stop or power cut also opens the hatches, ending privacy: say so at the door.

### Part C. Every can is counted

A lost can stops the trains. No new part is needed.

| Place | Sensors that exist in the design | Rule |
|---|---|---|
| Leaving A | "can on train" on, "can on cart" off | else the train is held |
| Arriving at B | node B's beam 3 | the car must arrive with its can. Missing: every train stops, one alarm, a person looks along the track |
| Leaving B | beam 3 "car empty", and lever and beam "not empty" at the wall lift | else the can may lie on the track: rails at B stay dead |

- **What stays weak:** a can lost between A and B is only noticed at B. Another train could reach it first. The holder on the car must keep the can in place at a full stop and at a derailment; that is bench test B27.
- A second beam pair at hatch 1 would halve that distance. Not advised before B27 has a result.

### Checker's faults and what was done

All 15 were checked against the design and accepted. Differences in detail:

| # | Fault | Done, or done differently |
|---|---|---|
| 1 | Hatch pole test passes with the 24 V off | opto 3 on D22; press made before the master stop (§A6, §A8) |
| 2 | IN USE and "well" contradict | hand key switch, pulses outside a run too (§B1) |
| 3 | Battery without fuse, charger, cut-off | all three added; also: the charger hides a dead battery, said in §B1 |
| 4 | No 12 V at hut 0 | call card with its own 0 V. IN USE pole 2 needs no opto: a separate contact, only hut 0's 5 V on it |
| 5 | OPEN switches not tested at run start | cell split |
| 6 | Z1 opens late | copied to IN1 b, in the step list. Of the two ways offered for the bottom contacts, one plunger is chosen; the time comparison is too coarse (§A5) |
| 7 | First shorted diode hidden | meter task, chatter rule, B28 |
| 8 | Hand in the beam = FAULT | "wait" |
| 9 | Rest steps too short | 0.10 s, diode with zener. The final check of LIVE is now counted too: 0.5 s per test, 2.0 s per order |
| 10 | K-KA test at a hatch node | run start only, never while CLOSED; levels alternate |
| 11 | K-RUN cell | split |
| 12 | Step count drifts | zero in every trip |
| 13 | False and ignored calls | own store, own text, test state, K-CALL read back |
| 14 | Hatch message, secret link | done |
| 15 | Counts | §A9. Optos are 30: Z1 and the call card came on top |

**2026-12-25, later:** the changes of the stop design (its section 8) are merged. Safety relays 8 instead of 6; six G7SA-3A1B instead of contactors; K4a and K4b with 6 poles; stop buttons 10 instead of 7, with 26 NC blocks instead of 20; RESET M and RESET T; 100 uF and clamp at each machine; W37 is now W80, W81 to W90 are new. Unchanged: about 43 switch contacts, all node pins, the 24 V sums of the machines. Questions 1 and 6 carry the owners' answers; the barrier arms are not merged. Found while merging and settled here, not in the stop design: opto 3 of the hatch stop test must be tapped behind K-S2 (4.2); a shut hatch now reads DISTRICT DEAD at the nodes (section 5); K-SC may be too slow for the 0.3 s pause (4.1).

**2026-12-25, the waiting can (D-804):** WC is worked in, after its safety check. Changed here: lines 4 and 5 of section 1; 3.3, 3.5; 4.1 (RD before all paths at A, Z2 in the stop line, guard in the fridge's chain); W11, W22, W40, W53 and new W106 to W108; 5.1, 5.5; sections 6 and 9; section 12 §A1, §A5, §A7. Counts: optos 33 instead of 32, about 46 switch contacts instead of 43, all 10 inputs of the track lift's board used. The barrier arms are still not merged (`arms-design/changes-to-lift-design.md`); its counts and pins come on top.
