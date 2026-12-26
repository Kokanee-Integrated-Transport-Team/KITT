# Changes that the barrier arms bring to the lift design and the stop design

2026-12-25. For the coordinator to merge. Paper only; everything is proposed. Source: `arms-design/barrier-arms-design.md`, **third version** ("AD"): the arms move in time, no train waits for them. LH = `lift-design/lift-and-hatch-design.md`. ES = `stop-design/emergency-stop-design.md`. (E) = estimate. None of these files was changed.

**State of LH used here:** the file of 2026-12-25 01:49, with the stop design already merged in (its 4.6, W80 to W90, question 6 "arms in Phase 1", question 18 (b)).

**Names:** the arm relays are K-TMR (timer, counts the time with live rails) and K-ARM (servo power). The first arms paper called them K-T and K-V, which now belong to the stop circuit.

**Not decided yet:** AD questions 1 (arms at B rest up, no time limit), 8 (timer at A counts live rails, 47 s; marked ‡), 2 (sections: B 2.20 m, A 2.00 m) and 3 (signal at the rail cut). Rows marked † hold only if the answer is yes.

## Part 1. Lift design

### 1.1 Question 6 (LH section 8), new text

Replaces the answer that says "not merged yet".

> **6. Barrier arms (D-639 to D-662): answered by the host (D-758). Four arms in Phase 1, two at A and two at B.** The dead rails stay the real barrier. By wire: rails live only with both arms up and the machine clear; at A for 49.5 s at most; an arm moves only while the rails are dead; the points at A are proven by the bypass hut. Still a program's work: which train it is. Open: may the arms at B rest up, without a time limit (advice: yes)? May the timer at A count the time with live rails (advice: yes)?

Also: LH line 3 ("the barrier arms are not yet") and the rows in section 10 that say "not merged yet" (1.8).

### 1.2 Section 5 steps

| Step | Change |
|---|---|
| 5.1, before 3 | New 2a: **20 s before the train reaches its clear point** (1.23 m before the rail cut at 154 mm/s), order checked: arm lamps flash, both arms rise in 6 to 7 s, rails dead. Proof: U1 and U2. The timer does not count yet ‡. A hand-driven train stops at the signal first. Proof missing after 8 s: one more try, still in time, then FAULT; train held |
| 5.1, 3 | Add "both arms up, hut contact closed (points), timer at zero, route locked". RELEASE 4 s before the clear point, so that the signal shows proceed before the train has to look at it. Arm lamps dark only with live rails |
| 5.1, 5 | Can car at its place within 44 s of live rails, else run-out ‡. Planned 36 s pulled, 38 s pushed. Arm lamps flash with the order to creep |
| 5.1, 6 | Add: blue on, amber flashes, signal red over red. Arms down in 10 to 11 s from the moment the rails are proven dead, **while** steps 7 to 13 go on. The machine does not wait for the arms |
| 5.1, 12 | Add: **arms rise 9 s before the earliest "machine clear"**, only if S1 and S2 were both seen open **after HOLD** (a cart that rises to S-WAIT before the train comes does not count); rails stay dead. If the arms are still coming down, they first reach "down" (the timer needs it) |
| 5.1, 14 | Add: amber off once CS is off and S1 and S2 are closed. Arms not up yet: wait. Machine not clear 15 s after the arms are up: arms down again, FAULT |
| 5.1, 15 | RELEASE at once, as the arms are already up, and only if the next block is reserved for the whole train; blue off |
| 5.1, 17 | Arm lamps flash while the section is seen empty for 3 s; after HOLD arms down in 10 to 11 s. Rest state of A: HELD, arms down |
| 5.2, 2 | Add "both arms up" † |
| 5.2, 3 | Add: blue on, amber flashes, arms come down (10 to 11 s, from HOLD) |
| 5.2, 7 | Add: arms rise 9 s before the plates can be open, under the same condition as at A; an arm still on its way down turns round |
| 5.2, 9 | Arms are up already: amber off, RELEASE, blue off |
| 5.2, 10 | Arms stay up † |
| 5.2, text on time | Add: the arms add no time (simulated, `arms-design/sim/result.md`). Exceptions: a second beer train right behind the first at A, up to 17 s; a train that leaves a closed section without a plan, 7 to 17 s |
| 5.3, 1 | Add: no arm is moving before "may close" |
| 5.4, 4 | Add: RESET A and B move no arm |
| 5.4, 7 | Arms at B must be proven up before RELEASE for B †. If they are down: an order after RESET B raises them |

### 1.3 Pins (LH 3.1, 7.1, §A9)

| Use | Pins | A | B |
|---|---|---|---|
| Servo signal 1, 2; gate 1, 2 | D5, D8; D9, D12 | 4 | 4 |
| DOWN 1, 2; U1, U2 (22 k / 10 k from 12 V, as S1) | D39, D40; D41, D42 | 4 | 4 |
| Arm lamps | D43, D44, D45 | 3 | 3 |
| Arm beams: sender; receivers | D46; D47, D48 | 3 | 3 |
| Signals | A2, A3, A7, A14 | 4 | 4 |
| Blue; sounder; amber | A15; D14; D15 | 3 | 3 |
| Entry reader; timer; HUT | D16, D17; D24, D27, D33; D36 | 6 | none |
| **Added** | | **27** | **21** |
| **New sum, of 65 usable** (D0, D1, D13 left free) | | **64**; A6 since then taken by the beam "opening empty" (WC 10.1): 65, none spare | **63**, spare D16, D17 |

- D24, D27, D33 and D36 have one use at A and another at B (LH: ready test and beam 3). Mark both in the table.
- 3.1: "A: 37 of 68. B: 42 of 68" becomes "A: 64 of 65. B: 63 of 65". 7.1: 64 and 63. §A9 row: 37 becomes 64, 42 becomes 63.
- 1.1 row 2: "more than 30 free pins" is no longer true.
- Broken wire or reset means: UP not up, rails dead; DOWN not down, FAULT; gate off, no movement; lamps dark; signal shows its red (upper red always lit).

### 1.4 Circuit and rules (LH 4.1)

```
12 V - T1 - SR-3 -+- S-CLR1 -(S1)- UP arm 1 -(U1)- [K-TMR] --------- K-H pole 1 - K-R1 coil
                  +- K-ARM coil - node 0 V
12 V - T2 - SR-4 --- S-CLR2 -(S2)- UP arm 2 -(U2)- [K-TMR] - [HUT] - K-H pole 2 - K-R2 coil
12 V - K-ARM - K-R1 rest - K-R2 rest - two 5 V converters - gates - servos        [ ] = A only
```

- K-H closes only if U1 and U2 are lit too, and opens if one of them goes dark.
- U1 or U2 lit with that arm's DOWN closed: FAULT, no RELEASE. This is the only cover for a stuck UP switch.
- **K-TMR counts only while clear line 1 or 2 is energized behind K-H** (one diode from each line, clock gate, 47 s, runs out between 44.5 and 49.5 s) ‡. Back to zero only with both arms down and both lines dark. Its rate pin is checked at every RELEASE, line by line in the test of §A3.
- RESET (D22) at A also goes to the timer, which accepts it only with both arms down.
- LH question 18 (b), the wired latch, not drawn yet: its contacts go behind UP, K-TMR and HUT, so that a returning arm does not bring back the rails. **Two limits for it:** node A has no free pin left (A6 went to the beam "opening empty"), node B two. The clear lines at A already draw 144 mA from their 0.25 A fuse; two more coils of 30 mA make 204 mA.
- §A3: T1 now also drops K-ARM for 0.1 s in the one-by-one test; no servo has power then. T1 and SR-3 carry 72 mA, T2 and SR-4 42 mA.

### 1.5 Parts (LH section 2)

| Part | Was | Now |
|---|---|---|
| K-R1, K-R2 at A and B | 4 x G7SA-2A2B 12 V, 30 mA | 4 x **G7SA-3A3B** 12 V, 41.7 mA |
| Socket P7SA-10 | 22 | 21 (4 less, 3 more) |
| Socket P7SA-14 | 2 | 6 |
| G7SA-2A2B 12 V, new use | none | 3: K-TMR at A; K-ARM at A and at B |
| Servo, turnout model | none | 4 |
| 5 V converter for one servo | none | 4 |
| Arm switches UP; DOWN | none | 4; 4 |
| Light beam at an arm, hut type | none | 4 |
| Lamp chip TBD62083APG | none | 4 (2 at each node) |
| Arm lamps: red, blue; signal mast, two heads; amber lamp; sounder | none | 12, 4; 4; 2; 2 |
| Tag reader | A, B | one more at A (entry) |
| Timer circuit, 47 s of live rails, with clock gate ‡ | none | 1 at A |
| Printed arm set (AD section 6); sign "STOP. DEAD RAIL"; label for the lamps | none | 4; 4; 2 |

### 1.6 Wires (LH 4.3)

Numbers start at W91, because LH and ES end at W90.

| # | From, to | Voltage, worst current | Wire | Length (E) | Plug at the node |
|---|---|---|---|---|---|
| W6, changed | 12 V supply, node A; B | 12 V, 0.75 A; 1.7 A with both servos stalled (E) | as before, 2 A fuse | as before | C5 |
| W10a, W10b, W14, W15, changed | clear lines | 12 V, 42 mA instead of 30 | as before | as before | as before |
| W91, both places | card, behind SR-3; K-ARM coil | 12 V, 30 mA | own 2-core 0.20 mm² (24 AWG) | 2 to 3 m | KK, 5 poles, 3 empty |
| W92 | node; servo, one per arm | 5 V, about 1 A stalled (E) | 3 x 0.33 mm² (22 AWG) | 1 m | 3-pin servo |
| W93 | node; UP switch, one per arm | 12 V, 42 mA | own 2-core 0.20 mm² (24 AWG) | 1 m | KK, 2 poles |
| W94, A only | node; bypass hut, contact HUT | 12 V, 42 mA | own cable 0.20 mm² (24 AWG) | not measured | KK, 3 poles |
| W95 | node; DOWN switch, one per arm | 5 V, 0.5 mA | 2-core 0.20 mm² (24 AWG) | 1 m | XH, 2 poles |
| W96 | node; arm beam | 5 V, under 0.1 A | 0.20 mm² (24 AWG) | 1 m | XH, 6 poles |
| W97 | node; arm lamps, one per arm | 5 V, 3 mA each | 0.13 mm² (26 AWG) | 1 m | XH, 5 poles |
| W98 | node; signal, one per arm | 5 V, under 20 mA (E) | ribbon 0.08 mm² (28 AWG) | 1 m | 10-pin, as turnout masts |
| W99 | node; amber lamp at the machine | 5 V, 10 mA | 2-core 0.20 mm² (24 AWG) | 3 m | XH, 3 poles, 1 empty |
| W100, A only | node; entry reader | 5 V, 0.18 A | 4-core 0.20 mm² (24 AWG) | 1 m | as W12 |

"Named 0 V": the bypass hut must give HUT as a contact without voltage, so that hut and node A stay apart.

### 1.7 Other places in LH

| Where | Change |
|---|---|
| 1, line 3 | Add: both arms must also be up |
| 4.4 | B, both ways, 3 s keep-alive: 1.97 m becomes **2.20 m (87 in)** †. Add: arms stand 0.45 m (A) and 0.48 m (B) from the can's place, inside the section. Check the room again (1.1 row 12, B15) |
| 6 | Add the rows of AD section 7. At least: arm at B stuck or left down stops the loop; UP switch stuck closed is found by program only; timer run-out at A; arms raised early while a clear switch is stuck or the machine jams; K-ARM welded is found by test only |
| 6, closing text on B | Add: a power cut, stop or restart with the arms at B down also stops the loop until RESET B |
| 7.4 | Zone node 0.56 A becomes 0.75 A, 1.7 A at worst (E); supply 3.34 A |
| 9 | Add T1 to T16 of AD. B1: also read the six-pole relay. B15: also the wall side, pivot 88 mm (3.5 in) from the track centre |
| 12 §A1 | Add K-TMR (weld seen at every visit by its rest contact), K-ARM (weld: test only), UP and DOWN switches (every stroke) |
| 12 §A7 | Order to can ready: no change. The tests before A goes live (0.8 s) now fall into the time before the train comes |
| 12 §A9 | Pins 64; 63. G7SA-3A3B 12 V: 4. G7SA-2A2B 12 V: 3 instead of 4. Cables: W91 to W100 |
| 11, last note | "all node pins unchanged" and "times without arms" no longer hold |

### 1.8 Section 10, decisions

| Row | New text |
|---|---|
| D-639 to D-662 | **In force in Phase 1 (D-758).** Four arms, servo only, stay where they are. D-641 and D-643 stay |
| D-653, D-662 | The dead section is the lift section. Wired: arm, machine, time (A), points (A). "Right train" stays a rule in two controllers at A and in one at B |
| D-646 (new) | Kept: 0.39 N down and 4.5 N up at the nearest point that can be touched, 45 mm from the pivot (E, T2) |
| D-648 (new) | Kept at A. How a hand driver asks for the route is not designed |
| D-649 (new) | Each arm has its own signal, but at the rail cut, 0.55 m (A, with 2.00 m of dead rail) or 0.62 m (B, with 2.20 m) ahead of the arm †. The owners must agree |
| D-656 (new) | **Changed at A ‡:** the hardware timer counts the time with live rails, 47 s, not the time an arm is up. Rails live for 49.5 s at most, before 50 s. Still independent of the program, still a person after a run-out. The owners must agree. **Not at B** †: the arms rest up there. The owners must agree |
| D-652 | Unchanged; node B now also runs two arms |

## Part 2. Emergency stop design

### 2.1 What each stop does to the arms

**In every case the arm stays where it is, also half way, and the rails there are dead. No arm moves on RESET.**

| Stop | Servo power | How |
|---|---|---|
| ES1 (A); ES2a, ES2b (B) | off | **by wire:** SR contact 3 opens, K-ARM drops. The other place is not touched |
| MS1, ES5, MS2, ES6 | off at A and B | **by wire:** the machines' 24 V goes, their SR drop, K-ARM drops |
| ES3, ES4, EST, a shut hatch | not cut by wire | **by program:** node sees dead track at tap 1, gates off within 250 ms (E). **Weak place** |
| 12 V of a node lost, program frozen | off | by wire |
| On-screen stop | not cut | a stroke that has begun is ended by the program where it is |

### 2.2 Changes by section

| Where | Change |
|---|---|
| 2, row ES1 | De-energizes: add "servo power of the arms at A". Add: arms stay where they are |
| 2, rows ES2a, ES2b | Same for B |
| 2, rows MS1, ES5, MS2, ES6 | "Zone nodes stay energized": add "but not the servos of the arms" |
| 3.3 | SR contact 3 of the track lift and of the unloader also feeds K-ARM (servo power) |
| 3.6, step 6 | Add: RESET A and B move no arm. Look at the arms first. If a stop came while the arms were up and the machine was in the train's path, RONALD has the arms lowered before that machine moves again. At A, if the timer has run out: RESET A, arms down by an order, RESET A again. At B, if the arms are down: RESET B, then an order raises them, then RELEASE |
| 3.7 | Add: an arm order also counts as a waiting order and is deleted at any stop |
| 5, new rows | "Stop, power cut or restart while the arms at B are down: the loop stands until RESET B." "K-ARM welded: a station stop no longer cuts the servo power; the program's gate still does; found by test." "Hatch or track stop during a stroke: the arm stops by program only: **weak**" |
| 7, ST3 | Add: time from ES1, ES2a, ES2b and a master button to servo power off |
| 7, ST10 | Add: arms up, stop, RESET: no arm moves, no rail goes live. **Also with the stop pressed in the 9 s in which the arms rise and the machine still works** |
| 8 | Add: D-655, D-662 kept: an arm stays where it is on a stop |
| 3.3 and question 10 | The wired latch (b) sits behind the arm contacts; mind the pins and the fuse (1.4 above) |

## Part 3. Points for the coordinator

1. The report has three pages on the arms; the third shows the timing. The map page with arms is a copy, `arms-design/sim/index.html`; the published map shows none.
   **The dispatcher needs** (AD 4.6): a forecast of the clear point for every lift, within 5 s at ARMS UP and 1.5 s at RELEASE; ARMS UP 20 s before it; RELEASE 4 s before it, with the route locked; 25 s between two beer trains at A; a ban on long trains in the siding at A.
2. The pivot moved from 70 to 88 mm (2.8 to 3.5 in) from the track centre. A drawing made from the first version is out of date.
3. The wire numbers W91 to W100 are free in LH, ES, `hardware-check` and AD as of today.
