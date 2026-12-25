# Part 4: unattended running (proposed, on paper only)

2026-12-25, second version: a checker's 4 major and 11 minor faults are worked in (list at the end). (E) = estimate. Nothing here is built, powered or tested. §A1 to §B4 are headings of this part; B28 to B36 are bench tests.

Basis, decided by the host: trains may run while people are in the wellness room, and only a hatch that is not proven open makes the loop dead. An operator starts every run and resets after every stop. An operator attends testing and commissioning; unattended running comes only after the acceptance tests.

## PART A. Welded relays and stuck switches, found without a person

**Answer.** The relays that let a machine move are switched off and seen off at every visit. A person tests only what a hand must move.

Force-guided relay (G7SA): if a working contact welds, its rest contact cannot close. In the start path, it blocks the next start by wire.

### §A1. Every relay and switch

| Part | Welded or stuck | Found before | Found now | Blocks the next movement |
|---|---|---|---|---|
| **K-P**, 4 machines | permission stays on | unloader: each can; else session test | before every order (§A2) | **wire** |
| **K-RUN**, its timer | frozen program not cut | start, RESET | all contacts stuck: before every order (§A2). Motor or brake contact alone: at RESET, so every run start | program before an order; **wire** at RESET. Until then K-P and the stop relay still cut |
| **The two diodes at K-RUN** | one shorted: no effect; both: K-P buzzes | no | one shorted: **by a person, six months**. One open, or both shorted: "feed live" chatters, FAULT (§A2) | program |
| SR, 6 | one of two cuts lost | RESET | every run start | wire |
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
| **Z1 lost or late; HOME A stuck** | cart enters the zone without CS | session test | every loading (§A5) | program |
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
| Master contactors K-M | power stays on | not stated | run start, rest contacts in the reset path | wire |
| Brake, its transistor | cart may drop | start | track lift: every order; else start | program |
| Soft charge bypass | weak motor or restart | start | same | program |
| Turnout hut: K-KA, K-SV, K-FE, K-RT | outputs stay fed; wrong frog polarity, a short | K-KA at start | K-KA before a run's first route; K-SV: second pole to free pin D22; K-FE, K-RT: person | program: no route |

### §A2. K-P and K-RUN watch each other (each machine card)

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

### §A3. Rail relays one by one, at every RELEASE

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

### §A4. Ready 1 and ready 2

The platform beam's sender moves to the transistor that feeds the hand beam's sender. In the wall lift's pause both go dark: **ready 2 must drop while ready 1 stays.** Joined wires keep both on.

Free rest contacts of K-E1 and K-E2 report to node B, pins D33 and D24 (new plug M1c, 3 poles; 4-core cable W66, one core spare). A cut wire fails the test. No proof since the last can: no CS, plates stay open. B30.

### §A5. Zone switch and brackets

**Z1, HOME A:** at the top, after "can on train", node A takes CS away for 0.3 s. K-P must drop. If not, one of them is stuck: the cart goes down, then FAULT. The cart hangs on its brake meanwhile, so it is proven first at the bottom: the motor pushes up weakly, the switch must stay pressed. B31.

This proves only that Z1 is open **at the top**. A Z1 that opens late would let the cart some millimetres into the train's zone. So Z1 is copied to the track lift's free input half IN1 b by one opto in the Z1 leg, and its place is checked too:

**Brackets:** the board counts motor steps. **Bottom, Z1, Z2 and top** must change where they did at acceptance: 2 mm (0.08 in) off = notice, 4 mm (0.16 in) = FAULT (E). Node A checks the order of S1 and S2. This also finds both bent by one blow. B33.

- **The count is set to zero in every trip:** at the bottom switch going up (track lift), at "plates open" before every closing (unloader). Positions are compared within one trip only and on the way up. Reason: the motor feed is cut at each pause, and the motor may jump up to 2 full steps either way when it returns; carried over a day, that would reach 2 mm and give false notices.
- **The count measures the board's contact, not the lock's.** So the three bottom contacts (S-CLR1, fridge chain, board) must sit on one plunger, and the two Z2 contacts (S-CLR2, board) on another. The switch type is not chosen. Comparing the times of node A and the board instead was looked at: two buses with up to 250 ms delay blur some 20 mm (0.8 in, E) of travel, so it finds a lost cam but not a bent one.

### §A6. Hatch stop poles

```
supply plus -(p)- pole 1 -(a)- loads -(b)- pole 2 -(m)- supply minus
opto 1 + 15 V zener: (a) to (m)     opto 2 + 15 V zener: (p) to (b)
opto 3, "supply present": (p) to (m)
```

**A press counts as a pole test only if opto 3 stays lit while optos 1 and 2 both go dark.** Without opto 3 the test would pass falsely whenever the hatch 24 V is simply off (master stop, K-M open, G3 tripped). One still lit = that pole is bridged or welded: FAULT. The zeners stop optos 1 and 2 lighting each other through the loads.

The optos sit in the cupboard at the supply. W32 from there becomes 5-core: D4 as before, D22 (opto 3), D23, D24 and 0 V of the hatch node. A cut core reads "dark", so RONALD also needs optos 1 and 2 seen lit before the press. B34.

### §A7. Order and time

| When | Test | Added |
|---|---|---|
| Wall lift back at the top | pause | 0 |
| Train on its way | other pauses, brake push | 0 |
| Before A goes live | K-KA 0.3 s, one by one 0.5 s | 0.8 s |
| Lift at the top | CS pause, feed returns | 0.7 s |
| Before the train leaves A | one by one | 0.5 s |
| **Order to can ready** | | **2.0 s (E)**, 1.2 to 1.4 % of the modelled 2.4 to 2.8 min |
| Before the train leaves B | K-KA, one by one | 0.8 s, train only |

Test failed or missing = FAULT, operator called. "Wait" for a hand in the beam is neither.

**With people in the room:** pauses move nothing, the brake push under 1 mm (0.04 in, E). Session tests 1 to 4 (section 9) move a machine without a proof, and a hand could be there: they stay only in acceptance and repairs, with an operator present.

### §A8. What still needs a person

| Interval | Task | Reason |
|---|---|---|
| Run start | with the 24 V on: press the stop named on the screen (ES1 to ES4 in turn). Then a master stop (the two master buttons in turn); release, master reset, RESET. Confirm lamps and sounder | the first press checks its poles or channels, the second K-M, K4 and every SR |
| Month (E) | cover the hand beam with a card during a descent; open each guard; unseat each link; shut each unused hatch (OPEN-A, OPEN-B); press each hatch stop that has no counted pole test in the month; after switch-on hold HOME A: "up" is refused | only a hand changes these |
| Six months (E) | both diodes of each card by meter, power off; frog relays by meter; alarm battery with its charger unplugged: voltage under lamp load after 10 min; springs, cams, trays by eye | hidden first faults, slow wear |
| After work on a machine | its acceptance tests, both diodes by meter | adjustments change |

KITT LINK refuses a run if a task is overdue. A run ends at least daily, so start tests stay fresh. The month is judgement: most of these faults need a second one to do harm. The hand beam and HOME A have no such margin.

**Still weak:** "program" blocks need correct programs, so at acceptance each fault of §A1 is put in by hand.

### §A9. Changed counts

| Item | Before | Now |
|---|---|---|
| Pins, node A; node B | 35; 38 of 68 | **37; 42** |
| Pins, hatch node | 58 | **61** (D22, D23, D24) |
| Pins, turnout hut | 57 | **58** (D22: K-SV pole 2, one wire inside each hut) |
| Pins, hut 0 | D0, D1, D5, D20, D21, D31 to D33 | plus D30, A6, A7 (§B1) |
| Rev H inputs, track lift; fridge | 8; 8 of 10 | **9** (Z1); **9** (HOME) |
| G7SA-2A2B 24 V; G7SA-3A1B 24 V | 12; 2 | **8; 6** (4 K-RUN) |
| Photorelay TLP241A | 2 | **6** (T1, T2 at A and B) |
| Optos | 20 | **30**: hatch stops 6, call card 2, Z1 1, fridge HOME 1 |
| Zeners 15 V | 0 | **8**: hatch optos 4, K-R coils 4 |
| 24 V beams, output | 25 mA or more | **50 mA or more** |
| Cables | W1 to W65 | W32 5-core; W66 (§A4); W67 to W71 (§B1) |

## PART B. Calling the operator after a stop

**KITT is already safe when it calls.** The call only shortens the wait; no lock counts on it. **No remote reset, ever:** no message or web page can reset, release or start.

### §B1. Four layers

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
- **Fuse 1 A at the battery terminal**: the lead runs through the wall to the lounge, and no stop button and no K-M can switch this source off.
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

### §B2. Which way to send

| Way | For | Against |
|---|---|---|
| **Teams workflow** (web link that posts to a channel) | on phones already; outgoing only | firm's permission; needs office Wi-Fi |
| E-mail | simple | easily missed; needs a mailbox |
| Text message by modem | works without Wi-Fi | contract; more hardware |

**Recommendation:** Teams, plus a scheduled workflow in Microsoft 365 as silence watch. If the firm says no: the modem, and the silence watch needs another host. That the firm's licence covers both is UNVERIFIED (B36).

**Only calls are posted to the channel.** The 2 min report goes to the workflow's own store: in the channel it would be 720 posts a day, people would mute it and miss the real call.

The link is a secret. It and the duty list live in one file on KITT's computer, **outside the repo folder**; the public repo holds an empty example. The link is never written to a log and never shown: the screen says "set" or "not set". A failed send shows on the screen.

### §B3. What calls, and what waits

| Reaction | Cause |
|---|---|
| **At once**, all layers | FAULT; stop button; power or computer lost; can missing; machine or train stopped in the path; train overdue; short circuit; hatch half open or hand beam blocked for 2 min |
| **Message only** | "Hatch: RESET needed"; can not taken for 30 min (E); fridge empty |
| **Screen only** | hatch shut for privacy; switch position drifting; hand beam blocked under 2 min; task due soon |

The hatch message gives no reason: many people read the channel, and the reason would tell them when somebody used the room in private.

### §B4. People

- **Who ordered** sees: "KITT has stopped. Your beer is delayed and an operator has been called. Please do not reach into the machines." New orders are refused. The operator delivers or cancels.
- **The operator** reads the screen, looks, and presses the station's stop before reaching in. Then: cause removed, every can found, train positions confirmed, throttles 0, RESET at the machine, "clear stop", "power on", start the run.
- **A can left standing** on the tray is no stop; the next order waits. After a stop no can moves by itself: the operator takes it out and enters it. Over 30 min out of the fridge (E): a new can.
- **Night:** at a set hour RONALD finishes the current order and ends the run. IN USE stays on and the lamps stay dark. A stop outside duty hours sends one message; the lamps flash and KITT waits, safe, until morning. A master stop or power cut also opens the hatches, ending privacy: say so at the door.

## Bench tests (all UNVERIFIED)

| # | Test |
|---|---|
| B28 | Hold K-P in, end permission: feed off in 50 ms, no restart. Hold K-RUN in: found. Short one diode: no buzz. Short both; **open one**: FAULT within 1 s, feed stays off. Hand in the beam at a pause: "wait". J7 stuck high, then low. 1,000 cycles |
| B29 | Join S1 and S2 at card, box, coils: FAULT. Scope: rails dead in every single step; **release time with diode and 15 V zener under 50 ms**, voltage at T1 and T2 under 40 V |
| B30 | Join the ready wires; bridge the platform beam: no CS |
| B31 | Bridge Z1, then HOME A: found. 1,000 CS pauses: no creep, no board restart. **Brake push at reduced motor current, 1,000 times: movement under 1 mm (0.04 in).** That Rev H can reduce the current is part of the test |
| B32 | Hold K-KA in: no RELEASE. Hatch node: K-KA test refused while CLOSED |
| B33 | Move each bracket, **Z1 too**, 3 and 5 mm (0.12 and 0.20 in): notice, FAULT. 1,000 trips with pauses: no false notice |
| B34 | Bridge each hatch stop pole: found. **Press with the hatch 24 V off: not counted** |
| B35 | Pull computer, hut 0, charger, mains: lamps in 5 s, and trains stopped. **Planned run end: lamps stay dark.** Short the lounge pair: fuse opens. Battery alone: 16 h, then the cut-off |
| B36 | Message in 1 min; Wi-Fi off: "may be Wi-Fi"; silence found; planned run end: no call; TEST holds the calls; search log and screen for the link: not found |

## Checker's faults and what was done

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
