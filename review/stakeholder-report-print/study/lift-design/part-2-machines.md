# Part 2 (proposed): boards of the fridge dispenser, track lift, unloader and wall lift

2026-12-25, for Ron XXIII. Paper only: nothing built, bought or powered (D-451). Everything here is proposed. (E) = estimate. UNVERIFIED = not proven; the bench test (T1 to T14) is in section 10. "Card" = the new machine card of section 2.

## 1. Answer

- **One Rev H per machine is enough on paper, with no change to the board.** Two switches share one input through three resistors. This gives room for 10 signals on 5 inputs (8 or 9 are used) and also shows a cut or shorted wire. It depends on T1; if T1 fails, the unloader and wall lift get a second Rev H for inputs.
- **One small machine card, the same at all four machines**, does what Rev H cannot: motor cut, brake driver, wired permissions and bus link. No stop and no "may I move" goes through a program.
- **Lifts hold with a power-off brake.** The unloader opens by a spring. Riley316 asked on 2026-12-25 to waive D-540 for three machines; that is for the owners (section 9).
- **After a stop or a power cut nothing moves until a person presses RESET**, by wiring.

Rev H facts used (`board.py`, PR #160 at a6d956c; riley316 reports the ten boards ordered on 2026-12-24):

| Socket | Fact |
|---|---|
| J21, J22, J23, J26 (IN1, 2, 3, 6), J24 (IN4, 3 pins) | 10 k to 3.3 V, 4.7 k in series, 100 nF. J25 (IN5) not connected as made |
| J9 (LED2, GP3) | 5 V logic through 330 ohm, low in reset. Free |
| J7 (fan, GP9) | low side switch to 5 V, **on** in reset. No use as a brake output, but good for a pulse |
| J2 | motor supply passes through it; 2-pin XH, 3 A |
| J6 (stop) | read by the program only; 3.1 V, 0.66 mA |
| All 18 controller socket pins are used | no I2C, no spare serial port |

## 2. The machine card

One hand-wired board per machine, beside the Rev H (leads under 0.3 m (12 in)).

| Block | How it works | Fails to |
|---|---|---|
| **Safety relay SR** (type: 24 V module, two channels with cross-fault detection, monitored manual reset, 4 closing contacts, 4 A 24 V DC inductive; not chosen) | Stop button opens both channels. Contact 1: motor feed. Contact 2: brake feed. Contacts 3 and 4, dry: in series with the two "clear" lines of part 1 | open; stays open until RESET |
| **K-P, permission** (proposed: the force-guided relay of part 1 with a 24 V coil, G7SA-2A2B, socket P7SA-10P; 2 working, 2 rest contacts, 6 A 30 V DC) | Coil fed only through the wired chain of section 5. Working contacts in the motor feed and the brake feed, one rest contact to the board | motor off, brake on |
| **K-R, program alive** (same relay) | The program toggles J7 from its main loop, not from a PWM unit. A 74HC123 timer (as in the hut) holds K-R for about 0.1 s per pulse. Steady high or low = off | motor off, brake on |
| **Brake driver** | J9 pin 2 to a logic level transistor with pull-down, in the 0 V side of the brake coil. Diode **and** 24 V zener across the coil, because a plain diode makes the brake late | brake on |
| **Inrush part** | about 10 ohm cold (NTC, 3 A; not chosen) in the J2 lead. Without it the empty 470 uF capacitor pulls the board supply down and strains the contacts | open: no motor |
| **Optos** | "feed live" (either feed), and J6: one opto closes J6 while SR is on, so no low-current stop contact is needed | dark = stop |
| **24 V to 5 V converter and bus bridge** | section 7 | silence = unknown |

Motor path: 24 V, F1, D1, J2.1, SR-1, K-P-1, K-R-1, NTC, J2.2.
Brake path: 24 V, 1 A fuse, SR-2, K-P-2, K-R-2, coil, driver, 0 V.

A brake is therefore released only while SR, K-P, K-R **and** J9 all agree. At each start the board checks "feed live" off with its pulses stopped, then on. Any loss of the feed while moving = position lost: no move until RESET, then slow homing after RONALD has confirmed the train state (D-510). Today's program homes by itself; that must go.

**Two switches on one input.** In the lead: 2.2 k in series, 4.7 k across contact a, 10 k across contact b, all at the switches, 1 %.

| State | At the input |
|---|---|
| shorted wire | 0 V: fault |
| both closed | 0.60 V |
| a open | 1.35 V |
| b open | 1.81 V |
| both open | 2.07 V |
| cut wire | 3.3 V: fault |

Smallest step 0.26 V. The controller's own pull-ups must be switched off. GP13, 12 and 11 use the second converter of the chip; accuracy UNVERIFIED (T1). This is information for the program only: every safety chain has its own contacts.

Other add-ons: I2C expander (no pins), shift register on J9 (takes the brake output), second Rev H (works; the fallback, one of ten boards each).

## 3. Input and output tables

a and b are the two contacts of one input. NC = closed when not pressed.

| Socket | Fridge dispenser | Track lift | Unloader | Wall lift |
|---|---|---|---|---|
| IN1 a, b | barrel HOME; barrel LOAD | bottom (NC); waiting place (spare until decided) | plate open left; right | bottom (NC); top (NC) |
| IN2 a, b | door closed; can waiting | can on cart; guard closed | plate in left; right | empty, lever copy; empty, beam copy |
| IN3 a, b | outlet jammed; "cart at bottom" copy | top (NC); upper zone switch Z2 | lift end (NC); past the release point | tray clear; hand clear |
| IN4 | feed live (J24 pins 2, 3) | can on train, beam (3-wire, JP2 bridged) | can between plates, beam (3-wire, JP2 bridged) | guard closed; spare |
| IN6 a, b | thermistor, alone | feed live; permission | feed live; permission | feed live; permission |
| J3 | barrel motor | belt motor | the one plate motor | screw motor |
| J7 (alive), J9 (brake) | yes, yes | yes, yes | yes, not used (spring) | yes, yes |
| J8 (lamps) | relay box for the fridge, if chosen | 202 LEDs **and** the FLOW panel in one chain; panel supply from its own 5 V converter | none | tower or tray light |
| Used of 10 | 8 | 9 | 9 | 9 |

- **RESET leaves IN6**: it is now the button on SR, and a bus message for the program.
- **To the zone node** (part 1): tag reader, both spot beams, rail taps, "can car at spot", and the unloader's second beam ("car empty").
- **LED2 becomes the brake output;** the FLOW panel moves to J8.
- The unloader has **one** motor (riley316, bill of materials of 2026-12-21, "One NEMA 17 turns one pinion between two racks"). The list above is my reading of his six switches and two beams; he must confirm it.
- Plain Adafruit 2167 beams read "clear" on a cut wire. They are used only where "broken beam" is the proof (can on train, can between plates).

## 4. Holding without power

Load: full can 0.37 kg (0.82 lb). Cart weights are not recorded; I use 0.4 kg for the track lift and 0.8 kg for the wall lift (E).

| | Track lift, GT2 belt, 20 teeth | Wall lift, T8 screw |
|---|---|---|
| Weight on the drive | 7.6 N | 11.5 N |
| Torque at the shaft, no friction | 0.048 Nm (can alone 0.023) | 8 mm lead 0.015 Nm; 4 mm 0.007; 2 mm 0.004 |
| Stepper without power | about 0.01 to 0.02 Nm (E): does not hold | may hold, may creep: no proof |
| Friction needed to self-lock | not possible | 0.35 at 8 mm; 0.18 at 4 mm; 0.09 at 2 mm (steel on plastic or brass is about 0.1 to 0.2, E) |
| Fall from the top, if nothing holds | about 17 J into the foot | winds down |

| Option | For | Against |
|---|---|---|
| **A. Power-off brake on the driven shaft (advice, both lifts)** | Same part, card and test for both; no loss of speed; keeps the motors and the 8 mm screw | Coil and driver; does not hold if the belt breaks |
| B. Single-start screw, 2 mm lead (wall lift) | No electrical part | 1350 mm (53 in) takes 180 s at today's motor speed instead of 45 s; near 120 s at the 340 rpm whip limit (E); thin friction margin with a greased plastic nut |
| D. Counterweight (track lift), cart plus half a can, about 0.59 kg | No electrical part; at most 1.8 N left over | Second belt path; hangs on belts too; hard to fit in the 110 mm frame |

Brake type: spring applied, 24 V DC to release, **at least 0.5 Nm holding**, coil at most 0.5 A, bore for the screw end or the belt shaft; not chosen. That is about 10 times the track lift's need. Stopping at 150 mm/s with 40 ms delay (E) takes about 15 mm (0.6 in): so the upper zone switch must act at least 30 mm (1.2 in) below the lowest part of any train.

A broken belt is not held by A or D. The shaft is closed on all sides and has a foam foot.

**Fridge barrel.** Riley316's worst back stroke with a full box is 0.92 Nm (#172). Direct drive with a 0.5 Nm brake fails. Advice: his 3:1 gear plus the same brake (1.5 Nm at the barrel, 1.6 times the need) and hard stops at LOAD and HOME, so a slipping barrel turns away from release. T5.

## 5. Wired permissions, hand and catches

K-P's coil gets 24 V only through these contacts. ";" means either path, "+" means all in series. From part 1: **RD** = the rail relays' rest contacts, closed only when the rails are really dead; **CS** = "can car at spot", an opto of at most 5 mA, so it lights a solid-state relay (60 V, 0.1 A; not chosen) in the path.

| Machine | K-P closed when | Effect |
|---|---|---|
| Track lift | guard closed + (Z1 not pressed ; RD + CS ; RD + HOME button held by a person) | The cart can go anywhere below the track, but is stopped and braked as it enters the train's path unless the rails are dead and the car is proven. This is the missing wired lock. The third path only lowers a cart left up after a power cut |
| Fridge | door closed + (barrel at HOME ; track lift cart at bottom) | No can leaves without a cart below |
| Unloader | magnet links seated + (both plates open ; RD + CS + ready 1 + ready 2 ; RD + past the release point) | No squeeze without the right car **and** an empty platform. If either proof is lost before release, the motor dies and the spring lowers the can back to the car |
| Wall lift | guard closed + hand clear + (cart below the hand-over zone ; unloader clear) | The platform cannot leave under a can that is moving |

**Upper zone switches Z1, Z2** at the track end of the shaft, each opened by its own long cam on the cart. The cam is longer than the travel from the zone to the top, so the switch stays pressed over the whole range. A lost cam reads "below", so Z2 must change on every trip, else fault.

**"Clear" lines for part 1, track lift, two different principles:** S-CLR1 = a contact **closed by** the cart at the bottom (later a second one in parallel at the waiting place); S-CLR2 = second pole of Z2, closed over the whole range below the train. They change at different heights, so part 1 must allow the travel time between them. Part 1 asks for "closed only when pressed"; S-CLR2 is not, and S-CLR1 covers its lost cam.

**"At the top and empty" (D-744), two channels, fed by the wall lift's 24 V and ending in two relays with isolated coils on the unloader's card:**

| | Position | Empty | Cut wire |
|---|---|---|---|
| Ready 1 | top switch A, own contact, closed by the cart | lever through a slot in the platform floor, closed when no can presses it | not ready |
| Ready 2 | top switch B, separate | beam across the platform, 24 V type that switches **on** when it sees light (PNP) | not ready; dead lamp also not ready |

A stuck lever, or a beam stuck on, is seen because both must change with every can; if they disagree, no next can. All sensors sit on fixed parts, so no cable moves. When the can rolls in, "empty" ends; the "past the release point" contact must then already be closed. That order is UNVERIFIED (T8; riley316's geometry).

**Unloader clear.** Each plate-open switch has two poles: one for the board, one (left and right in series) for two relays K-C1 and K-C2. K-C1: S-CLR1 and the wall lift. K-C2: S-CLR2 and my own chain. No 24 V = not clear = rails dead.

**Hand found, and let go:**

| Place | Finds the hand | Lets go |
|---|---|---|
| Unloader plates (48 N, E) | A magnet link in each plate that slips at about 12 N (riley316's study); its seated contact is in the chain | Motor off, then a spring opens the plates: at least 8 N over the full stroke (his figure to push by hand is 3.7 N). Works with no power and no program. A software time limit is a second layer only (D-482, D-535) |
| Wall lift, going down | Beam across the opening ("hand clear", same type as Ready 2) | The platform only **rests** on the cart and can be lifted by hand: at most its own weight and the can presses, about 8 N (E). A brake can therefore never trap a hand |
| Wall lift, going up | Fixed guard; no fixed edge within 25 mm of the platform's path in reach | same beam |
| Track lift, fridge | Closed guard with switch in the chain | not reachable with the guard closed |

Riley316's fixed bottom tray (concept, 2026-12-24) keeps hands off the moving platform altogether. I advise it; "tray clear" is on IN3. After a hand stop the program waits for a person's reset.

**Catch below each transfer (D-583):** fridge to cart; cart to beer car; beer car over the plates to the platform (it must also cover the 156 x 135 mm shelf notch); platform to tray. Each at most 150 mm (6 in) below the can path, soft, with raised edges: 0.5 J there against 8.3 J from 2.3 m (7.5 ft). A caught can is noticed because the next can sensor stays dark: order held. A can lying on the rails is for part 1's beams.

## 6. Stop buttons and RESET

| Button | Contacts | Goes to |
|---|---|---|
| ES1 at A | 4 NC blocks: 2 for the track lift's SR, 2 for the fridge's SR | both machines; clear lines open, rails at A dead |
| ES2a at the pick-up, ES2b at the unloader | 4 NC blocks each, in series per channel | unloader and wall lift; rails at B dead |
| Master stop, ES5 | none here; the master cuts the 24 V supplies on the mains side | all machines |
| HOME A (hold to lower) | 1 NO block | K-P chain of the track lift |
| RESET A, RESET B | 1 NO block for each SR, at a place that sees both machines | re-arms SR; moves nothing |

Latching buttons, standard 24 V contacts. Four blocks do it: J6 is worked by an opto and part 1's two stop poles by SR contacts 3 and 4. K-R's rest contact is in the reset path: a welded K-R blocks RESET. Master stop released or power back: SR stays off, brakes stay on, plates stay open, rails at A and B stay dead until RESET. B is on the main line, so the loop waits for RESET B.

## 7. Link to the station bus

Rev H's own barrier has only about 0.2 mm on the board, so it is **not counted**: J5 belongs to the machine's side.

| Step | Wires | Supply and 0 V |
|---|---|---|
| J5 to card, 4 wires, under 0.3 m, own colour, glued or keyed (same plug as motor J3) | J5.1 VISO, J5.2 GND_ISO, J5.3 out, J5.4 in | 5 V and 0 V of the **machine** |
| Rated barrier on the card: digital isolator plus isolated 5 V to 5 V converter, about 1 W, or one isolated RS-485 module (not chosen); at least 8 mm kept free of copper | 2 data | crosses from machine 0 V to bus 0 V |
| RS-485 driver (MAX485 is in `hardware/parts`, candidate) with automatic direction | A, B, reference | **bus 0 V only** |
| Three-pole screw plug to Cat5e, 19,200 baud | one pair and one reference wire | bus 0 V |

Addresses: fridge 2, track lift 1, unloader 3, wall lift 4. Firmware still needs the address, a check sum and 19,200 baud (today 115,200). 120 ohm only at the two bus ends. Every other wire between machines ends in an opto, a relay coil or a dry contact. Named 0 V: 0V-FRIDGE, 0V-TLIFT, 0V-UNL, 0V-WLIFT, 0V-BUS; none joined, none to rails or earth.

## 8. 24 V supply, fuse, cable

One floating Class 2 supply per machine, 24 V, 3.5 to 4.2 A (not chosen), after contactor K-M. Worst case (E):

| Load | Fridge | Track lift | Unloader | Wall lift |
|---|---|---|---|---|
| Motor through J2 | 1.0 A | 1.0 A | 1.0 A | 1.0 A |
| Rev H 5 V (controller, lamps) | 0.3 | 0.8 | 0.2 | 0.4 |
| FLOW panel converter | none | 0.3 | none | none |
| Brake | 0.5 | 0.5 | none | 0.5 |
| Card relays, sensors | 0.2 | 0.4 | 0.4 | 0.3 |
| **Sum** | **2.0** | **3.0** | **1.6** | **2.2** |

| Item | Value |
|---|---|
| Fuse at the supply | 4 A. A Class 2 supply may limit first; both protect the cable |
| Fuses at the machine | F1 3 A on Rev H (carries 1.8 A at most); 1 A each for brake, card with sensors, and FLOW panel |
| Cable, one pair per machine | 16 AWG to 12 m (39 ft), 14 AWG to 20 m (66 ft), 12 AWG to 30 m (98 ft): about 4 % lost at 3 A |
| Entry | terminal block at the machine, then 16 AWG to J1 (1.5 mm2 terminal) and to the card |
| J2 lead | 22 AWG, under 0.3 m, driver set to 1.2 A or less |

## 9. Decisions for the owners

| # | Question | Options | Advice | What it changes |
|---|---|---|---|---|
| 1 | Waive D-540 as riley316 asks? | (a) no; (b) only for the wall lift with his tray; (c) for all three | **(a).** With a can waiting just under the track, the track lift would drop it 2.2 m at every power cut. The plate spring is also what clears the train's path | two brakes and one spring |
| 2 | Hold for the wall lift | brake; 2 mm screw; counterweight | brake | person waits 45 s, not 120 to 180 s |
| 3 | Fridge barrel | 3:1 gear and brake; worm gear; sloped tray | gear and the same brake | riley316's drawing |
| 4 | Magnet links before the first run with the train? | yes; later | yes | D-535 already asks for them before full commissioning |
| 5 | Stop buttons | one per station; one per machine | per station, two at B | 3 buttons, not 4 |
| 6 | Do station stops also kill the rails at that spot? | yes; no | yes | the loop stands while B is stopped |
| 7 | Bottom tray at the wall lift | yes; no | yes | no hand at a moving platform |

The two faster loading steps are not needed here. "Next can waits below the track" needs only its switch on IN1 b and no new wiring to the lock.

## 10. Bench tests

T1 two switches on each input: 1,000 changes, long lead, motor running. T2 alive pulse: freeze the program with the motor stepping, K-R off within 0.2 s. T3 J2 reclose with the NTC: scope on VIN. T4 both lifts, full can, 24 V removed: 10 stops, 1 hour hold, no creep; stopping distance. T5 barrel with full box, 24 V removed at every angle. T6 plate spring with a can, no power; force on a scale. T7 link slip force. T8 order of "past release", "empty" and can roll. T9 ready channels: cut and short each wire. T10 bus with one board, meter check. T11 blocked motor: current from the supply. T12 catches with a full can. T13 lift-up force of the platform. T14 before every session: raise the track lift with no train, run the unloader with no car: each must be cut by K-P.

## 11. Single faults

| Fault | What happens | Seen by |
|---|---|---|
| 24 V lost | brakes on, plates open, K-R and SR off, rails at the spot dead | bus silence |
| Program frozen, motor still stepping | K-R off in about 0.1 s; motor off, brake on | bus silence |
| K-P welded | wired lock lost; program and rail cut remain | its rest contact, T14 |
| K-R welded | alive cut lost; stop button still cuts | "feed live" test at start; RESET refused |
| One contact in SR welded | second one cuts | SR refuses reset |
| Stop button wire cut, or the two channels touch | SR off | lamp on SR |
| One stop contact bridged | the other channel still cuts | SR refuses the next reset |
| Brake driver shorted | brake still released only with SR, K-P and K-R on; stays released at rest | cart creeps off its place: fault. Tested at start: brake on, small motor push |
| Brake does not grip | motor holds while alive; else falls to the foam foot | same push test |
| Belt breaks | cart falls inside the closed shaft | limit not reached in time |
| Cam of Z1 lost | wired lock lost; program and rail cut remain | T14 |
| Cam of Z2 lost | S-CLR2 reads "below"; S-CLR1 still keeps the rails dead | Z2 must change each trip |
| One top switch or one "empty" sensor stuck | other channel blocks | both must change each can |
| "Can car at spot" output stuck on | RD still locks the machine until the rails are dead | CS must be seen off before each visit |
| "Past release" stuck on | plates could squeeze without proof | IN3 b must be open with plates open |
| A spring breaks | plates may stay half in; rails stay dead | plate-open switches |
| Bus barrier fails | two machines need two failures to share 0 V | meter check at service |

## 12. Interfaces

I3 to I5 follow part 1 as written today. The zone nodes stay in charge of the rail relays; no machine feeds them.

| # | Wire | From | To | Needs |
|---|---|---|---|---|
| I1 | CS, A and B (part 1, I-3) | zone nodes | track lift card, unloader card | at most 5 mA, 24 V |
| I2 | RD, A and B (part 1, I-2) | rail relays' rest contacts | same cards, K-P chain | about 30 mA, 24 V, machine's 0 V |
| I3 | S-CLR1, S-CLR2 at A, each through an SR contact (part 1, I-1) | bottom switch, Z2, SR of track lift | node A | dry contacts, node's 12 V, 30 mA |
| I4 | S-CLR1, S-CLR2 at B, same | K-C1, K-C2, SR of unloader | node B | same |
| I5 | DONE, clear state | cards | RONALD, station bus | information |
| I6 | "car empty" beam at B (**new for part 1**: its node lists two spot beams only) | zone node B | CAN | information |
| I7 | cart at bottom, own pole | track lift | fridge card | fridge's 24 V through it |
| I8 | ready 1, ready 2 and return | wall lift | unloader card | wall lift's 24 V, two isolated coils |
| I9 | unloader clear | unloader K-C1 | wall lift card | wall lift's 24 V |
| I10 | four 24 V pairs, 4 A fuse each, floating | cupboard (part 3) | terminal block at each machine | lengths, wall crossing |
| I11 | station bus Cat5e | cupboard (part 3) | four cards, then hatches 5 and 6 | three-pole plug, 120 ohm at both ends |

**Space, not solved:** one card about 100 x 80 mm (4 x 3 in) plus SR about 23 mm wide per machine (E) hardly fit in the unloader's cover beside two Rev H. Advice: the Rev H boards of B move into one box with their cards on the wall below. The motor leads get longer. For riley316 and part 3.

Not settled here: cart weights, switch list and cam room (riley316), chosen parts, all lengths.
