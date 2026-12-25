# Emergency stop design (proposed)

2026-12-25, second version. Paper only: nothing here is approved, built or tested. (E) = estimate. UNVERIFIED = not proven; tests ST1 to ST10 are in section 7. LH = the lift and hatch design; its names (A, B, SR, K-P, K-RUN, K-R, K-H, K4, W) are kept. A checker found 13 faults in the first version; section 9 says what became of each.

## 1. The stop system in ten lines

1. Every station has a red latching button that cuts its motors by wire.
2. At A and B the same button kills the rails there.
3. Master buttons cut all track and all machines.
4. A separate button cuts track only. A hatch stop, or a hatch that is not open, also cuts all track.
5. No stop passes through a computer. RONALD (the main computer) is only told.
6. Circuits are closed to run: a broken wire or lost supply stops.
7. Two channels: one welded contact defeats no stop, and the next RESET is refused.
8. The master cuts at the supply outputs, with no 120 V in the stop circuit. Stored speeds should be lost with the power: UNVERIFIED (ST2, ST4, ST7).
9. Releasing a button starts nothing. RESET starts no machine. That no train starts still depends on programs in two places (3.7): UNVERIFIED (ST4, ST10).
10. A stop does not free a trapped hand, and the fridge's 120 V stays on.

## 2. Every stop

Red latching mushroom buttons, contacts forced open (NC). The operator resets after looking.

| Stop | Place | Contacts | De-energizes | Stays energized | Reset |
|---|---|---|---|---|---|
| **ES1** | A: fridge and track lift | 4 NC | both motors; brakes grip; rails at A | other track, B, hatches, huts | RESET A, in sight of both |
| **ES2a, ES2b** | B: pick-up (wall lift); unloader | 4 NC each, in series | unloader (spring opens it), wall lift, rails at B: the loop stops | other track, A, hatches, huts | RESET B, in sight of both |
| **ES3, ES4** | hatch 1; hatch 2 | 2 NC, plus and minus | hatch magnet (panel springs open); **all track**: first the output that feeds the hatches, then the command station and booster | A and B machines, huts | RESET 1 or 2, at the hatch, **then RESET T** |
| **EST**, track power stop | cupboard | 2 NC | command station and booster: all track | machines, hatches, huts, RONALD | RESET T, cupboard |
| **MS1**, master | cupboard | 2 NC | all track, all machines, both hatches (they open) | RONALD, huts, zone nodes, stop circuit, the 15 V and 24 V supplies as far as K-T and K-S (cupboard only), **fridge 120 V** | RESET M, then 1, 2 and T |
| **ES5**, wellness room | inside, by the door | 2 NC | as MS1 | as MS1 | as MS1 |
| **MS2**, second master | outside the room, lounge side | 2 NC | as MS1 | as MS1 | as MS1 |
| **ES6**, was missing | order station (no motor of its own) | 2 NC | as MS1 | as MS1 | as MS1 |
| On-screen stop | KITT LINK | none | trains, by command | everything else | "clear stop", "power on" |

- **The on-screen stop is not an emergency stop:** it needs a working computer and stops no machine.
- **Button count:** 3 with four NC blocks (ES1, ES2a, ES2b), 7 with two (ES3, ES4, EST, MS1, ES5, MS2, ES6).
- Any master button opens the hatches and ends privacy in the room. Say so at the door.
- Further master buttons along the track join the same loop: one within 6 m (20 ft, E) of each work place.
- **A shut hatch acts like ES3 on the track:** all track is off, and the command station with it, until the hatch is open again and RESET 1 or 2 and RESET T are pressed.

## 3. Circuit

### 3.1 What the master switches

| Option | Time (E) | Stored speeds on return | Verdict |
|---|---|---|---|
| 120 V side | 0.1 to 2 s; supplies hold about 2 J | lost once empty | too slow |
| Track feed only | 0.05 s | **kept: trains drive off** | never alone |
| **Supply outputs, 15 V and 24 V** | under 0.25 s | lost: command station restarts STOPPED, outputs off (UNVERIFIED) | **chosen** |

Phase 1 has **three track outputs on two boards** (stations on the command station, loop and wellness on the booster). Only the cut of both 15 V supplies kills all three, and the programming track.

- **The master cuts all track through SR-T.** A second way exists: it cuts hatch 1's 24 V, K4a and K4b drop, and these open the hatch output at once and SR-T again.
- **A hatch stop or a shut hatch does the same through K4.** The rail contacts of K4 cut only the output that feeds the hatches; this is the fast cut ahead of the panel. A third contact of K4a and of K4b, one in each channel of SR-T, cuts the rest.
- **EST** cuts the 15 V only.

Speeds are lost only if:

- the USB lead to the command station has **no 5 V wire**, else the board stays awake;
- KITT's own program starts STOPPED with outputs off (report decision 1a);
- the decoder does not remember a speed itself. RONALD sends speed 0 to every loco after "clear stop" and before "power on" (3.7); a loco that still moves stays off the layout (ST4).

### 3.2 Master loop

```
LOOP SUPPLY 24 V, floating, always on, 1 A fuse

SR-M  channel 1   S11 - MS1.1 - ES5.1 - MS2.1 - ES6.1 - S12
      channel 2   S21 - MS1.2 - ES5.2 - MS2.2 - ES6.2 - S22
      reset       RESET M - rest contacts of K-S1a, K-S1b, K-S2a, K-S2b
      contact 1   coils K-S1a, K-S1b
      contact 2   coils K-S2a, K-S2b

SR-T  channel 1   S11 - SR-M contact 3 - K4a.3 - K-V1.1 - K-V2.1 - EST.1 - S12
      channel 2   S21 - SR-M contact 4 - K4b.3 - K-V1.2 - K-V2.2 - EST.2 - S22
      reset       RESET T - rest contacts of K-T1, K-T2
      contact 1   coil K-T1
      contact 2   coil K-T2

15 V supply 1 -+- 100 ohm - coil K-V1
               +- K-T1 - K-T2 - command station
15 V supply 2 -+- 100 ohm - coil K-V2
               +- K-T1 - K-T2 - booster          (third poles spare)

each 24 V supply - 4 A fuse - K-S1 - K-S2 - W17 - terminal block at the machine
      a: fridge, track lift, hatch 1     b: unloader, wall lift, hatch 2

at each machine's terminal block, plus to minus: 100 uF 50 V and a clamp below 38 V
```

- **SR** = safety relay module: compares two channels, finds a short between them, accepts RESET only when pressed **and released**. Eight in all, one type (six are in LH).
- **K-S, K-T** = six force-guided relays G7SA-3A1B, 24 V, a type already in LH. If a working contact welds, its rest contact cannot close: RESET is refused.
- **K4a, K4b** become G7SA-**3A3B** (LH: 2A2B): two working contacts for the rails, the third for SR-T; two rest contacts for the start paths of SR1 and SR2 as in LH, one spare. Omron: 6 poles, coil 20.8 mA at 24 V, 2,500 V AC test between poles in a socket. Socket P7SA-14F or -14P.
- **K-V1, K-V2, "15 V is there":** one small two-pole relay across each 15 V supply, ahead of K-T. If a supply fails or its plug is pulled, SR-T drops and only RESET T brings the track back. Without them K-T stays closed and only the command station's program keeps the outputs off when the supply returns. 12 V coil with the 100 ohm resistor in series, resistor flameproof, 3 W, at the supply terminal. Not chosen (question 9).
- **100 uF and clamp:** every RESET M closes a live 24 V onto 4 to 8 m (13 to 26 ft) of W17 while J2 of each Rev H is still open. The board then has only about 9.5 uF behind a diode, and the voltage can swing toward twice the supply, past the 38 V limit of its regulator. The 100 uF (ordinary aluminum type, not low-resistance) damps the swing, the clamp catches the rest. Neither is chosen; ST6 proves them.
- **No fuse in the 15 V lines.** The supply should limit itself near 5 A (E); a 5 A fuse would run at 83 % at the booster and open no sooner. The wire (1.3 mm2) carries more than the supply gives. How the supply behaves in a short is UNVERIFIED: if it can hold more than 5 A, one fuse per line goes in ahead of K-T, because the plug is rated 5 A.
- Only the plus is switched. Supplies float.

### 3.3 Station loops

```
A   SR track lift   ES1.1 | ES1.2         SR fridge      ES1.3 | ES1.4
B   SR unloader     ES2a.1 - ES2b.1 | ES2a.2 - ES2b.2
    SR wall lift    ES2a.3 - ES2b.3 | ES2a.4 - ES2b.4

SR  contact 1   motor feed, J2 of Rev H
    contact 2   brake feed
    contact 3   "clear" line 1 - K-R1      (track lift and unloader)
    contact 4   "clear" line 2 - K-R2      (same)
    reset       RESET - K-RUN rest contact

HATCH   24 V plus - ES3.1 - magnet, SR1 - ES3.2 - 24 V minus
        SR1 and SR2 in series - coils K4a, K4b
        K4a.1, .2 - K4b.1, .2   both rails of the output that feeds the hatches
        K4a.3; K4b.3            SR-T, channel 1; channel 2
```

**Rails at A and B:** contacts 3 and 4 open, both rail relays drop, the rails are dead. This cut is wired. **That they stay dead is not:** the zone node's program opens K-H and keeps it open. RESET does not close it; only RONALD's RELEASE does, after speed 0 to every train. The command station is not touched by a station stop and still holds the speeds. So a mistake in the node's program could let RESET A or B start the train standing there, beside the person who pressed it. LH calls this weak (question 18). **Recommended here: LH's option (b),** a wired latch with two relays per spot, set only by a RELEASE pulse. Until it is drawn, ST10 is the only proof.

### 3.4 Times (E, ST3)

| From button to | Steps | Total |
|---|---|---|
| Station: motor off | SR 20, board's capacitor 10 to 50 ms | under 0.1 s |
| Station: rails there dead | SR 20, K-R 10 ms | 0.03 s |
| Hatch stop or panel leaving "open": hatch output dead | SR 20, K4 10 ms | 0.03 s |
| Hatch stop: all track dead | SR 20, K4 10, SR-T 20, K-T 10, boards' capacitors to 100 ms | under 0.2 s |
| Master: brakes grip, magnets off | SR-M 20, K-S 10, brake 50 ms | 0.1 s |
| Master: all track dead | SR-M 20, SR-T 20, K-T 10, boards' capacitors to 100 ms | 0.15 to 0.25 s |
| Master, second way: hatch output dead | SR-M 20, K-S 10, K4 10 ms | 0.05 s |
| EST: all track dead | SR-T 20, K-T 10, boards' capacitors to 100 ms | under 0.2 s |

At 60 scale mph (0.31 m/s) 0.25 s is 78 mm (3 in), plus the loco's run-on, not measured.

### 3.5 Reporting to RONALD

| Stop | Signal | Route |
|---|---|---|
| Station | opto on SR contact 2 | J6 of Rev H, J5, station bus |
| Hatch | SR contact 3 | hatch node, CAN |
| Master; track | opto across K-S1 coils; across K-T1 coil | hut 0, two inputs, USB isolator |

An opto passes light, not current: RONALD cannot hold a stop closed. Dark, or a cut wire, means "stop". RONALD compares each report with a second fact (huts see dead rails, boards are silent); if they disagree, no run starts. **No message can reset.**

### 3.6 Return after a master stop

1. Remove the cause, release every button.
2. **All throttles to 0, also the ones in a hand or a pocket.**
3. RESET M: machines powered, still.
4. RESET 1 and 2 at the hatches: both proven open. The track stays off.
5. RESET T: the command station starts STOPPED, outputs off. It is refused as long as a hatch is not open.
6. RESET A and B.
7. Confirm trains and cans. "Clear stop"; RONALD sends speed 0 to every loco; "power on"; start the run.

After a hatch stop or a shut hatch: steps 1, 2, 4 (that hatch), 5, 7. After EST: 1, 2, 5, 7.

### 3.7 What RONALD must do at every stop (rule, proposed)

The wires stop everything without RONALD. But RONALD stays energized, so it must not start a train again by itself.

| When | RONALD |
|---|---|
| any stop report, a dead district, a silent board or node, or a lost link to the command station | sets every speed to 0 in its own memory, deletes every waiting train order, refuses new ones |
| after that | keeps "stopped" until a person gives "clear stop"; a returning link or supply never ends it |
| "clear stop" | sends speed 0 to every loco before "power on" is accepted |
| a throttle that is not at 0 | is ignored until it has been seen at 0 once |
| a hatch shut on purpose | the same, shown as "hatch shut"; the silent command station is then expected and calls nobody |

This is a program's work and therefore a weak place (section 5). ST4 tests it with RONALD running.

## 4. Bench version for the machine designer

The page to work from is `bench-stop-one-page.md`; this section holds the reasons.

One motor, no layout, no main computer. **No motor is connected until the firmware stop is approved and merged** (D-333). Steps 1 to 4 need no motor. A person says yes to each power-on.

### 4.1 Wiring

```
BENCH SUPPLY 24 V, floating, limit 2.5 A - FUSE 3 A slow - TB+        TB0 = 0 V
100 uF 50 V from TB+ to TB0

TB+ - J1.1, TB0 - J1.2                     Rev H (own F1 3 A, D1)
TB+ - FUSE 1 A -+- SR supply - TB0
                +- SR contact 2 -+- 4.7 k - O1 light - TB0
                                 +- later: brake

ES-B    S11 - contact 1 - S12              24 V, 0.05 A (E)
        S21 - contact 2 - S22
RESET   SR start input, 1 NO

J2.1 - SR contact 1 -(M)- diode 3 A - 22 ohm - J2.2      24 V, 1.0 A
                                   +- K-SC -+            contact across the 22 ohm
J2.2 - coil K-SC (24 V) - TB0              pulls in at about 18 V (E); diode across the coil
(M) - 4.7 k - O2 light - TB0

J6.1 - O1 transistor - J6.2                3.1 V, 0.7 mA, dark = STOP
J26.1 - O2 transistor - J26.2              3.3 V, 0.3 mA, "feed is live"
J3 - motor                                 24 V chopped, 1.2 A or less
J5 - USB-to-serial adapter - bench computer (not the main computer)
```

- **J6 does not stop the motor;** it informs the program. **J2 is the stop:** it cuts the driver's supply.
- **Pin 1 is the square pad. Do not use the legends on the back:** on Rev H as made they run in reverse order. J2.1 is the supply side, J6.1 the 3.3 V side, J1.1 the plus. A swap fails to the safe side, but costs a day.
- **O2** shows the program that J2 is open, so a shorted J6 is noticed. The diode keeps the board's charged capacitor from lighting O2.
- **22 ohm** fills that capacitor gently; without it the board probably restarts at each RESET. At 1.0 A it would drop 22 V and burn, so **K-SC** bridges it as soon as the capacitor is at about 18 V, some 30 ms after RESET (E). No timer, no program.
- **K-SC needs a pause:** its coil and the capacitor hold each other for up to 2 s after a stop (E). Wait 3 s before RESET, else the capacitor may be filled without the resistor and the board may restart; it then comes back stopped (rule 9).
- **K-SC stuck open:** weak motor, and the resistor burns open (flameproof, fusible type). **Stuck closed:** the board may restart at RESET. Test 3 finds both.
- **100 uF:** with J2 open, plugging in live 24 V may overshoot the board's 38 V limit (ST6). Wire J1 first, then switch the supply on at its 120 V side.
- J2, J6, J7 and the inputs share one plug type. **Label J2, coloured housing:** any closed switch plugged there bypasses the stop. J3 and J5 share one too.
- **Link to the screen: J5 only,** through the adapter. The board's isolator keeps the bench supply floating; the adapter feeds the isolated side. **USB-C is for loading the program only, with the 24 V off:** its ground is the board's 0 V, and with 24 V on the board pushes about 4.6 V back into the computer. If the program cannot use J5 yet: USB-C through an isolator that passes no 5 V. Without one the supply no longer floats, so that is not allowed with 24 V on.
- Never plug or pull the motor with the supply on.

The safety relay is **not chosen** (ratings: LH section 2); terminal names vary.

### 4.2 Firmware stop rules

| # | Rule |
|---|---|
| 1 | J6 open or low = STOP. No internal pull-up |
| 2 | Read J6 every millisecond, also while moving. Three low readings = STOP |
| 3 | On STOP, within 10 ms: step pulses off, EN high, brake output off, J7 pulses off |
| 4 | STOP latches. Waiting orders are deleted, new ones refused |
| 5 | **J6 back to "run": nothing moves.** State "READY, POSITION LOST" |
| 6 | Position is also lost after a program start, an exception or an unexpected loss of feed |
| 7 | Movement needs a new order. First move: slow homing in the safe direction |
| 8 | J6 and "feed is live" disagree for 0.3 s: FAULT, latched as STOP |
| 9 | No homing at power-up. If J6 reads "run" at program start, ask for a press of the button first |
| 10 | Any exception: rule 3. Watchdog 1 s, then rule 9 |
| 11 | No message clears a STOP. The board only reports it |

The elevator program reviewed on 2026-12-24 breaks rules 1, 7, 9 and 10.

**Not covered yet:** if the program hangs while stepping, the button still stops the motor, but RESET would start it again. **So no RESET unless the screen says STOPPED; otherwise supply off, wait 10 s, start again.** This works because the board has no other source (J5 gives it none). K-RUN closes this hole.

### 4.3 Test sheet

Motor clamped, shaft bare, paper flag. Supply off for every wiring change. Record results.

| # | Do | Pass |
|---|---|---|
| 1 | Supply off, meter: button contacts, J2 path, J1. Then pin 1 of J1, J2 and J6 against the square pads | closed under 1 ohm, open when pressed; J2 open; no short; J2.1 to J1.1 shows F1 and D1, J2.2 does not |
| 2 | Supply on, touch nothing | SR off, J6 "STOP", J2.1 peak under 30 V (scope) |
| 3 | RESET and stop, 10 times, 3 s between. Scope on J2.2, meter across the 22 ohm | READY, no step pulses; J2.2 rises over 10 ms or more, not at once (K-SC not stuck closed); 1 s later under 0.1 V across the 22 ohm (not stuck open, that gives about 0.3 V); a restarted board comes back stopped |
| 4 | Open channel 1, then 2, then join them | SR off each time, RESET refused until repaired |
| 5 | **After the merge:** motor at full speed, press, 20 times | still within 0.1 s, after release, and after RESET |
| 6 | Bridge button contact 1, run, press; then contact 2 | the other stops it; RESET refused |
| 7 | Hold RESET, release the button. Then cut and return the supply | SR stays off both times |
| 8 | Pull J6 while running, put it back. Then bridge J6, run, press, RESET | pulled: program stops within 50 ms, no return. Bridged: J2 stops it, FAULT, no return |
| 9 | Freeze the program while stepping, press | still within 0.1 s; hang rule followed, no movement. **With K-RUN: RESET is accepted, the motor stays without feed, "feed is live" stays off** |
| 10a | **On the machine, before 10b (ST9):** button pressed, J2 open, first with the supply off, then on. Lower the dummy weight by hand on a cord, slowly, then faster, nobody under it. Scope on J2.2 | under 29 V. If not: stop, a clamp across J2.2 and TB0 comes first |
| 10b | Dummy weight of a full can, press, 10 times, hands away. **Start 0.1 m (4 in) above the foot,** then a quarter, then half height; scope on J2.2 | under 29 V each time; held, or caught at the guarded foot; no return; distance recorded |

**Why 10a:** a falling load turns the motor into a generator. With J2 open the two diodes block every way out, so all of it goes into one 470 uF capacitor. It takes about 0.15 J from 24 to 35 V; 1 kg over 1 m gives about 10 J (E). The driver works up to 29 V; its limit is unread.

**First can:** all tests passed, and 9 repeated with K-RUN fitted. **A hand near it:** only with the button pressed **and** the supply off, never under a raised load. A stop also removes the motor's grip: without a brake the load may drop.

### 4.4 How it grows

| Bench | Layout |
|---|---|
| ES-B, body for 4 contact blocks | add two blocks: ES1 or ES2 |
| SR | same; contacts 3 and 4 take the rail lines |
| Optos, diode, 22 ohm, K-SC, fuses, leads | same, on the machine card. K-SC can replace LH's 0.1 s timer |
| **100 uF 50 V at TB+** | **same, at every machine's terminal block, with a clamp below 38 V** |
| RESET | add contact blocks |
| Bench supply | replaced by the machine's 24 V behind K-S |
| J5, adapter, bench computer | J5 to the machine card, station bus |
| Added to the card | K-RUN before the first can; **brake or spring before the main computer: the owner of the machine design still has to add it**; K-P before the track. With K-P, rule 8 must allow "run, feed off" |

## 5. Faults

| Fault | What happens | Seen by |
|---|---|---|
| Welded contact, K-S or K-T | the second relay cuts | RESET refused |
| Welded contact, K4a or K4b | the other cuts the hatch output and its channel of SR-T | RESET 1, 2 and T refused |
| Welded contact in an SR | its second internal contact cuts | RESET refused |
| Broken wire | stop | stop shown, no button latched |
| Channels shorted together | stop | same |
| One button contact shorted, or its block fallen off | the other channel cuts | RESET refused after a press |
| **Both blocks off, or button jammed** | **that button is dead** | **weak:** test press only. Choose a button that opens when its block comes off |
| Button stuck pressed | stays stopped | RESET has no effect |
| K-S or K-T stuck open | no power | nothing starts |
| Loop supply lost | as a master stop | hut 0; RESET needed |
| **A 15 V supply fails and returns** (plug, G2) | K-V drops SR-T: all track dead, stays dead | RESET T needed |
| Very short dip of a 15 V supply; K-V welded | K-V may not drop; the command station restarts STOPPED, outputs off | **weak:** a program's work, ST4 |
| Machine 24 V lost | brake grips, plates open, rails there dead | board silent; RESET needed |
| **Zone node's program closes K-H by mistake after a station stop** | RESET A or B feeds the rails there; a stored speed starts the train | **weak:** wired latch recommended (LH question 18 b); ST10 |
| **RONALD sends an old speed or order after a return** | a train starts after "power on" | **weak:** rule 3.7, "clear stop" and "power on" by a person; ST4 |
| RONALD dead | every stop works; the command station stops the trains (planned) | screen dark |
| Damping at a machine lost (100 uF open) | the board may be overstressed at RESET M | **weak:** the clamp remains; yearly meter check (E) |
| Status opto wrong | the stop works, the screen may lie | second fact disagrees |
| Two stops pressed | both cuts hold; each needs its own release and RESET | both shown |
| RESET held or taped | nothing: SR wants press and release | RESET refused |

## 6. Power and wires

**Loop supply (E):** SR-M and SR-T 0.20 A, six coils of 15 mA 0.09 A, lamps and optos 0.05 A: **0.34 A**. Choose 24 V, 1 A, Class 2, floating. K4a and K4b hang on hatch 1's 24 V: 42 mA instead of 30.

**Bench supply (E):** motor 1.0, board 0.3, SR, optos and K-SC 0.17, later brake 0.5: **1.97 A** of 2.5 A.

**15 V lines (E), from the test oval design:** command station 3.00 output + 0.25 programming + 0.15 board = **3.40 A**; booster 2.00 + 2.00 + 0.15 = **4.15 A**; supplies 5 A each.

**Contacts:** those two currents at 15 V, track lift 3.0 A at 24 V (E). G7SA: 6 A at 30 V DC. At Omron's limit of 0.1 ohm, two contacts would lose 0.83 V at the booster (ST1).

T = screw terminal with ferrule. XH = the board's own plug. Lengths (E). Other station wires stay as in LH. Numbers start at W80 because LH already uses W70 and W71 for the call card.

| # | From, to | Voltage, current | Conductor | Length | Connector |
|---|---|---|---|---|---|
| W80 (was LH W37) | SR-M, master buttons, back | 24 V, 0.05 A | 4 x 0.33 mm2 (22 AWG) | 35 m (115 ft) | T |
| W81 | loop supply, SR, coils | 24 V, 0.34 A | 0.82 mm2 (18 AWG) | 0.5 m (1 ft 8 in) | T |
| W82, W83 | 15 V supplies, K-T, command station; booster | 15 V, 3.40 A; 4.15 A | 1.3 mm2 (16 AWG) | 1 m (3 ft) | T; 2.1 mm barrel, 5 A |
| W84 | six 24 V supplies, K-S, W17 | 24 V, 3.0 A | 1.3 mm2 (16 AWG) | 0.5 m (1 ft 8 in) | T |
| W85 | EST, SR-T | 24 V, 0.05 A | 4 x 0.33 mm2 (22 AWG) | 1 m (3 ft) | T |
| W86a, W86b | RESET M; RESET T | 24 V, 0.05 A | two leads, each 2 x 0.33 mm2 (22 AWG) | 1 m (3 ft) | T |
| W87 | status optos, hut 0 | 5 V, 0.5 mA | 3 x 0.20 mm2 (24 AWG) | 1 m (3 ft) | T; 3-pole plug |
| W88 | USB isolator, command station | data, **no 5 V wire** | data lead | 1 m (3 ft) | USB |
| W89a, W89b | K4a.3; K4b.3, K-V contacts, SR-T channel 1; 2 | loop 24 V, 0.05 A | two leads, each 2 x 0.33 mm2 (22 AWG) | 0.5 m (1 ft 8 in) | T |
| W90 | 15 V supplies, 100 ohm, K-V1; K-V2 | 15 V, 30 mA | 2 x 0.33 mm2 (22 AWG) each | 0.5 m (1 ft 8 in) | T |
| N1 | bench supply, fuse, TB | 24 V, 2.5 A | 0.82 mm2 (18 AWG) | 1 m (3 ft) | T |
| N2 | TB, J1 | 24 V, 1.8 A | 1.3 mm2 (16 AWG) | 0.3 m (1 ft) | T |
| N3 | J2.1, SR, diode, 22 ohm, J2.2 | 24 V, 1.0 A | 0.33 mm2 (22 AWG) | 0.3 m (1 ft) | XH 2; T |
| N4 | ES-B, SR | 24 V, 0.05 A | 4 x 0.33 mm2 (22 AWG) | 2 m (7 ft) | T |
| N5 | RESET, SR | 24 V, 0.05 A | 2 x 0.33 mm2 (22 AWG) | 1 m (3 ft) | T |
| N6 | O1, J6.1 and J6.2; O2, J26.1 and J26.2 | 3.3 V, 0.7 mA | two leads, each 2 x 0.20 mm2 (24 AWG) | 0.3 m (1 ft) | T; XH 2 |
| N7 | J3, motor | 24 V, 1.2 A | 4 x 0.33 mm2 (22 AWG) | 1 to 3 m (3 to 10 ft) | XH 4 |
| N8 | small 24 V wiring behind the 1 A fuse: SR supply; SR contact 2, O1 light; (M), O2 light; all to TB0 | 24 V, under 0.2 A | 0.33 mm2 (22 AWG) | 0.3 m (1 ft) | T |
| N9 | K-SC: contact across the 22 ohm; coil J2.2 to TB0 | 24 V, 1.0 A; 15 mA | 0.33 mm2 (22 AWG) | 0.2 m (8 in) | T |
| N10 | 100 uF 50 V, on the TB+ and TB0 terminals | 24 V | its own leads | under 50 mm (2 in) | T |
| N11 | J5 (1 V, 2 GND, 3 TXO, 4 RXI), adapter: 3 to its RX, 4 to its TX | adapter's own 5 V, its logic at the same voltage | 4 x 0.20 mm2 (24 AWG) | 0.3 m (1 ft) | XH 4; adapter |
| N12, later | SR contact 2, brake, TB0 | 24 V, 0.5 A | 0.52 mm2 (20 AWG) pair | 2 m (7 ft) | T |

## 7. Decisions and open points

| # | Question | Recommendation |
|---|---|---|
| 1 | Where the master cuts | **Supply outputs.** 120 V contactors are simpler and avoid the hot switching of 3.2, but are slower |
| 2 | Track stop reset (report decision 1) | **(a):** latching, manual RESET, KITT's own program |
| 3 | Order station stop | **Master button,** with a collar against knocks |
| 4 | Huts in the master stop (report decision 5) | **No:** they report dead rails. A faulty turnout could still move |
| 5 | One button for fridge and track lift | **Yes,** if both are within reach; else one each |
| 6 | Station stops kill the rails there | **Yes** (LH question 11) |
| 7 | Use the track part on the test track first | **Yes.** The corded switch proposed there has no confirmed Canadian mark |
| 8 | Who may reset | The operator on duty, on the spot |
| 9 | A hatch stop, a shut hatch and a failed 15 V supply also drop SR-T, so RESET T is always needed | **Yes.** Price: the command station is off while a hatch is shut, and one more press |
| 10 | What keeps the rails at A and B dead after RESET (LH question 18) | **(b), wired:** two more relays per spot. A person stands there when RESET is pressed. LH advises (a), the program, if its test passes |

**Not chosen:** safety relay (first; all else waits for it), buttons, loop supply, optos, 22 ohm, K-SC, K-V, 100 uF, clamps, serial adapter, hut 0 pins. No safety rating is claimed.

| # | UNVERIFIED | Bench test |
|---|---|---|
| ST1 | Contact resistance and inrush, K-T and K-S | milliohm meter, scope, 1,000 closings, K-S with the 100 uF at the end of the lead |
| ST2 | A quick stop and RESET empties the command station | as fast as a hand can, 20 times: always STOPPED. Else a 2 s wait in RESET T |
| ST3 | Times in 3.4 | scope or fast video, every button; **each of the three track outputs and the programming track by itself**; a panel pushed fast by hand: hatch output dead before it reaches the track |
| ST4 | No loco moves on return | RONALD running, a hand throttle left at speed, each loco running. Then EST; master; hatch stop; hatch shut and opened; 15 V plug pulled and returned, also only for an instant. Reset, "clear stop", "power on". 20 times each: no loco moves |
| ST5 | Safety relay behaviour | tests 4, 6 and 7 on the chosen type |
| ST6 | Rev H with J2 open | bench: scope on J2.1 and 5 V at power-on and RESET. **Layout: K-S closing onto the longest W17, J2 open: J2.1 under 30 V.** 1,000 stops and 1 hour stopped: motor driver still good |
| ST7 | Command station is dead with 15 V cut and USB in | meter the lead; watch the board. **The serial link works with the 5 V wire removed** |
| ST8 | Status is honest | cut and short each opto wire: RONALD refuses a run |
| ST9 | A falling load does not overcharge the driver's supply | tests 10a and 10b: J2.2 under 29 V, also with the brake fitted later |
| ST10 | Rails at A and B stay dead (LH B24) | loco on the section at a speed step; press the stop, RESET; cut and return the 24 V; restart the node; open a hatch and reset. No movement before RELEASE or "power on" |

## 8. What this changes

| Where | Change (proposed) |
|---|---|
| LH section 2, 7.4 and part 4, "contactors K-M" | SR-M, SR-T and six G7SA-3A1B at the supply outputs; two RESETs replace the delay |
| LH section 2, K4a and K4b | G7SA-3A3B instead of 2A2B, with 6-pole sockets; third working contact in SR-T |
| LH section 2, stop buttons with two blocks | **7, not 4:** ES3, ES4, EST, MS1, ES5, MS2, ES6. Those with four stay 3. RESET M and T are two more buttons |
| LH section 2 and 3.4, machine card | 100 uF 50 V and a clamp below 38 V at the 24 V input of every card; K-SC may replace the soft charge timer |
| LH 1.1 row 7 | hatches open without waiting for an empty supply |
| LH 4.2, 5.3 and the hatch RESET row in section 6 | the command station is off by wire while a hatch is not open. RESET 1 or 2 alone feeds nothing; RESET T must follow. No longer only a program's work |
| LH 5.4 step 2 | order: RESET M, hatches, RESET T |
| LH 7.2 | the K4 rail contacts now only give the faster cut. If the track voltage fails (B1), they may go, once ST3 shows the output dead in time without them |
| LH "feed live" | tap needs the diode of 4.1 |
| LH question 18 | (b) recommended here |
| Phase 1 plan, master loop | 4 wires, not 2; ES5 needs no direct hatch poles |
| Report, Emergency Stops | add order station and second master; hatch stops cut all track |
| D-509, D-518, D-441, D-574 | carried out as decided |
| D-751, D-752 | kept: a shut hatch kills all three outputs; no return after a power cut without a person |
| D-333, D-264 | kept: bare board first, motor after the merge |
| D-540, D-671, D-754 | kept; added: no hand under a raised load without a brake |
| D-577 | the master stop part still waits for the owners |

## 9. Faults found and fixed

A checker read the first version: 7 marked major and 6 minor (its own summary says 6 and 7). I opened the evidence for each. All 13 describe something real. In 1, 2 and 13 I chose another cure. "Fixed" means on paper.

| # | Fault | Result |
|---|---|---|
| 1 | Major. RESET 1 or 2 could bring back the rails with speeds still stored | **Accepted, other cure.** The proposed rest contacts of K-T in the start path make a person press EST first, or the hatch cannot be reset. Instead K4a and K4b drop SR-T: the 15 V is always off after a hatch stop, with no step to forget, and RESET T must follow (3.2) |
| 2 | Major. A hatch stop killed one of three track outputs, not the loop; the master's 0.05 s covered one output | **Accepted, other cure.** Not a pair of poles per output (six rail contacts in each relay) but the same K4 to SR-T path: all outputs die. 3.1 and 3.4 corrected, ST3 per output |
| 3 | Major. RONALD, a throttle or a returning 15 V supply could start a train | Accepted. Rule 3.7, throttles in 3.6, ST4 widened, line 8 marked. Beyond the proposal: K-V1 and K-V2 make a failed 15 V supply need RESET T by wire |
| 4 | Major. RESET M switches live 24 V onto boards with J2 open | Accepted. 100 uF and clamp at every machine, ST6 on the longest lead. The clamp example in the board review holds below 38 V only at small currents by my reading (E), so no type is named |
| 5 | Major. The bypass of the 22 ohm was not drawn | Accepted. K-SC from J2.2, row N9, both failures in test 3. Found with it: after a stop it holds for up to 2 s, hence the 3 s pause |
| 6 | Major. A falling load could overcharge the driver's supply | Accepted. Test 10a before 10b, low start, ST9 |
| 7 | Major. "Rails stay dead" is a program's work, stated as if wired | Accepted. 3.3, line 9, a weak row in section 5, ST10, question 10 |
| 8 | Minor. No link to a screen drawn; USB-C joins grounds | Accepted. J5 with an adapter, row N11; USB-C only with 24 V off |
| 9 | Minor. Wrong pass mark in test 9 with K-RUN | Accepted. A frozen program leaves K-RUN at rest, so RESET is accepted and the motor has no feed |
| 10 | Minor. Bench wires missing | Accepted. N8 to N12; J26 with both poles |
| 11 | Minor. Reversed legends on the back of Rev H | Accepted. Pin note in 4.1, check in test 1 |
| 12 | Minor. Long stop with logic on and motor supply off; link without the 5 V wire | Accepted. ST6 and ST7 |
| 13 | Minor. Currents without basis, 15 V fuse, W76, button count | Accepted except the fuse: reason in 3.2, with the case in which it does go in |

**Found while correcting:** wire numbers W70 and W71 were already used by LH for the call card, so this list now starts at W80. The supplies stay energized inside the cupboard after a master stop; section 2 now says so. A shut hatch now silences the command station, so RONALD must treat that as planned (3.7).

**Not checked:** the safety relay and every other part that is not chosen; the command station's behaviour without the USB 5 V wire; the motor driver's limits; the 15 V supply in a short. Read: Omron's G7SA sheet (contact forms, coil, times, insulation), the Rev H circuit and its review.
