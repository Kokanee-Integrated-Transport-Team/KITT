# The loading lift waits with a can below the track (ELEV-LOAD-01, the same at Creston)

2026-12-25, second version: a checker's 18 faults are worked in (section 18). Paper only; nothing is built, powered or bought. **Decided by the host (D-804): the lift may wait with a can just below the track before the train arrives.** Everything else here is proposed. (E) = estimate. UNVERIFIED = not proven, test in section 12.

- Picture: `waiting-with-can.png` (`waiting_draw.py`). Sums: `waiting_model.py`.
- LH = `lift-and-hatch-design.md`, AD = `../arms-design/barrier-arms-design.md`, BD = `../backing-design/backing-design.md`. Names of switches and relays as in LH. R.O.N.A.L.D. = the main computer.
- "By wire" = switches and relays, no program needed. "Program" = it needs a computer that works correctly.
- **HELD** = the rails at A are dead by relay. **LIVE** = they carry power. **RELEASE** = the order that makes them live. **Mark** = the place where the beer car must stand.

## 1. The answer in ten lines

1. The cart waits with its floor **150 mm (6 in) below the top of the rail**. The top of the can is then 84 mm (3.3 in) below the rail, 59 mm (2.3 in) in the worst case (E).
2. Trains, guards and barrier arms are all above the rail, and the arms stand 0.45 m (18 in) away. None of them can touch the waiting cart or can.
3. One new switch, **S-WAIT**, with two contacts. The track at A can be live only with the cart at the bottom or at S-WAIT, by wire.
4. **While the track at A is live, the lift has no motor power and its brake cannot be let go, by wire** (new, section 3). So the cart cannot rise towards an arriving or passing train on that track.
5. **While the track is dead, the cart may move, but only up to the stop line,** 40 to 50 mm (1.6 to 2 in) above the waiting place. Beyond it the wire asks for "car at its mark". **That word comes from the zone controller's program.** The wire only carries it. That was so before.
6. The brake holds cart and can, about ten times the load (E). Motor and brake have no power during the wait: no heat, and one failed transistor does not drop the can.
7. A can waits about 50 s as planned, **10 min at most**. Then the track is made dead and the cart goes down. The can cannot go back into the fridge by itself.
8. **30 s is not met if the cart returns to the bottom.** The honest sum is about 34 s, against 47 s for the old way (E). The first version said 30 to 32 s; it left out 1.5 s of small steps.
9. **30 s is met, with about 10 s to spare, if the train leaves when the empty cart is back at S-WAIT:** sum 20 s, plan with **23 s**. This needs the owners' yes, and a light beam that proves the opening of the shaft empty.
10. **30 s holds at B only if the wall lift is back at the top and empty before the car is at its mark.** Between two cans it needs about 96 s (E).

**Conditions that stay:** no motor runs before the emergency stop is built and tested (D-756). No waiting with a can before the brake is fitted and tested (D-754).

**Not solved, and it needs the owners: a hand in the upper opening of the shaft** (section 4.1).

## 2. Heights

0 = top of the rail. The can lies on its side, 66 mm (2.6 in) in diameter.

| Place | Cart floor | Top of the can | What changes there |
|---|---|---|---|
| Hand-over | +24 mm (1 in) | +90 mm | top switch; the floor tips |
| **Stop line, second switch** Z1 | **-100 mm (-4 in)** | -34 mm | above it: motion only with "car at its mark" |
| **Stop line, first switch** Z2 | **-110 mm (-4.3 in)** | -44 mm | the same, and track dead by clear line 2 |
| **Waiting place**, S-WAIT | **-150 mm (-6 in)**, closed from -140 to -160; the cart stops in the middle | **-84 mm (-3.3 in)** | clear line 1 closed |
| Bottom | about -2,210 mm (-7 ft 3 in) | | clear line 1 closed; fridge may give a can |

| Allowance (E) | mm | Waiting, worst | Runs away, cut at Z1 |
|---|---|---|---|
| Top of the can, nominal | | -84 | -34 |
| Window of the switch | 10 | 10 | |
| Bracket moved; at 4 mm the board gives FAULT (LH section 12 §A5) | 4 | 4 | 4 |
| Rail height against the shaft (two separate supports) | 5 | 5 | 5 |
| Part of the cart higher than the can | 4 | 4 | 4 |
| Can hops when the cart stops short | 2 | 2 | 2 |
| Run-on after the cut, 150 mm/s, 0.1 s | 15 | | 15 |
| **Highest point** | | **-59 mm (-2.3 in)** | **-4 mm (-0.2 in)** |

- **A runaway at the program's top speed ends below the rail,** also if Z2 fails and only Z1 cuts. Normally Z2 cuts first, 10 mm lower.
- **The top speed is a setting of the program, not of the wire.** At twice the speed the can would end up to 11 mm (0.4 in) above the rail (E). It would still be inside the shaft, beside the train, because the floor tips only at +24 mm. LW4 is done at the highest speed the motor can reach.
- **The 0.1 s in the table must be measured with the brake's own coil protection.** A plain diode across the coil can make a brake grip several times later. Use the diode with a zener, as at the rail relays.
- **Sideways:** the shaft begins 55 mm (2.2 in) from the centre of the loading track (E, not measured). A can on the car reaches 33 mm (1.3 in). The shaft wall is closed at the waiting place and up to the rail, so the can cannot roll out.
- **Arms:** 0.45 m (18 in) from the lift centre along the track; the shaft ends 95 mm (3.7 in) from it. 355 mm (14 in) free.
- **Taller cans:** a 473 mL can has the same diameter, only longer. The heights stay. A can of another diameter is not allowed.
- **Room for the cams (open):** Z1 and Z2 must stay pressed from their height up to the hand-over. That needs cams of 140 and 150 mm (5.5 and 6 in) on the cart. They fit only if they run from 85 mm below the cart floor to 65 mm above it, so the base needs two slots. The machine designer has to confirm it.

## 3. The switch and the wires

**S-WAIT:** one plunger, two separate contacts, pressed by a 20 mm cam on the cart. Closed only while pressed. **Its own cam, its own lane and its own bracket:** the long cams of Z1 and Z2 and the bottom cam must not be able to press it.

```
CLEAR LINE 1   12 V - T1 - SR-3 -+- S-CLR1 (bottom) ---+-(S1)- UP arm 1 ... K-R1 coil
                                 +- S-WAIT contact 1 --+
CLEAR LINE 2   12 V - T2 - SR-4 --- S-CLR2 (Z2, not pressed) -(S2)- UP arm 2 ... K-R2 coil      unchanged

LIFT MAY MOVE  24 V - RD -(P1)-+- Z1 -(P4)- Z2 contact 2 -(P5)- D -+- guard - [K-P]
               (both track      +- CS (car at its mark) -(P2)- D ---+
               relays at rest) +- HOME A (held by a person) -- D --+
BOARD          S-WAIT contact 2 - input IN4 a        P4 - IN1 b        P5 - IN3 b
```

SR = safety relay of the stop button. RD = rest contacts of both track relays: closed only when both have let go. K-P = relay that lets motor and brake have power. D = diode. P1 to P5 = optos (a lamp and a light sensor in one part) that show the board or the node what the wire does.

**Two changes by the checker**

| Change | Before | Why |
|---|---|---|
| **RD now stands before all three paths** | only before CS and HOME A | the first version said that a rising cart is stopped "unless the track is dead". But a runaway cart opens S-WAIT and Z2 and **so makes the track dead itself.** RD would then have closed. The only real barrier was CS. Now nothing can start while the track is live |
| **The board sees Z2 by an opto (P5) behind Z2 contact 2**, not by a contact of its own | board contact on Z2; the stop line contact as a third contact, tested by a person every month | two switches in series hide each other: the test at the top passes if one of them opens. Now each is seen at its own height at every loading |

- **It costs no time and no freedom.** The cart moves only while A is HELD in any case, because every movement opens clear line 1. In detail: fridge, trip to S-WAIT, loading, trip down.
- **Price of it:** if a track relay welds, the lift cannot move at all, not even down. The brake holds; section 8 says how a person gets the can out.

**What each switch does**

| Switch | By wire |
|---|---|
| S-WAIT contact 1 | the track can be live with the cart here. Leaving the place upward or downward kills it within about 20 ms (E) |
| RD | track live: motor off, brake on |
| Z2 | cart above -110 mm: track dead; motor off and brake on unless CS is on |
| Z1 | the same for the motor at -100 mm, on another cam and bracket |

- **S-WAIT does not hold the cart down.** It proves that the cart is out of the way. RD and the stop line hold it down.
- **S-WAIT and Z2 stay two different kinds of proof:** S-WAIT must be pressed, Z2 must not be. A broken wire on either gives a dead track.
- **S-WAIT and S-CLR1 are tested with every can,** because S1 must be seen dark between the bottom and the waiting place, and again above it. If it stays lit: FAULT, no RELEASE, and the other line still cuts. "S1 seen open in this visit" (AD, for the arms) counts only **after HOLD**, not from the trip before.
- **Between bottom and S-WAIT the track at A is dead.** That is the rest state of A. The node gives no RELEASE and the wire none either.
- **The third path, HOME A:** a person holds the button to lower a cart after a stop. The wire does not know up from down; the board refuses "up" there. **Program only: weak,** as before. A stuck HOME A or CS is found at every loading by the test at the top.

**The lift sleeps while it waits (rule for the program)**

1. At S-WAIT and at the bottom the board stops its pulses on J7. The relay K-RUN lets go: motor and brake have no power, by contact.
2. The board reports AT WAIT or CLEAR only when it reads "feed off". **RELEASE comes only after that.** Otherwise the one-by-one test of the track relays would switch K-P on and off, and motor and brake would lose power together.
3. It wakes only when the node reports HELD, and only for an order, for the 10 min limit or if S-WAIT opens.

Reason: in the first version the brake was held on only by one transistor being off, for up to 10 min. **If that transistor fails shorted, the brake lets go and the can falls 2 m (7 ft).** Asleep, the short does nothing. What remains: a short that happens during the wait shows when the lift wakes. The cart then drops at once and probably falls to the foot (E). The train stands, the shaft is closed; the can is lost.

| Wire | From, to | Voltage, current | Conductor | Length (E) | Ends |
|---|---|---|---|---|---|
| W106 | S-WAIT contact 1; card, parallel to S-CLR1 | 12 V of node A, 42 mA | own 2 x 0.20 mm² (24 AWG) | 2.5 m (8 ft) | soldered; screw terminal |
| W107 | S-WAIT contact 2, with its resistors; board J24 | 3.3 V, 0.3 mA | 2 x 0.20 mm² (24 AWG) | 2.5 m | soldered; XH, 3 poles, shared with the beam "can on train" (W59) |
| W108 | Z2 contact 2; card, behind Z1 | 24 V of the lift, 34 mA | own 2 x 0.20 mm² (24 AWG) | 2.5 m | soldered; screw terminal |
| W40, changed | Z1; card | 24 V, 38 mA | as before | as before | as before |
| W22, longer | bottom contact, **then guard contact 3**; fridge card | 24 V of the fridge, 34 mA | as before | 2.5 m | soldered; screw terminal |

- W106, W107, W108 and W22 carry four different supplies and are never in one cable.
- RD carries 46 mA. Lift board: all 10 inputs are then used. Zone controller A: no new pin for this; the further proposal of 10.1 needs its last one.
- The switch must be a low-current type for the 0.3 mA contact (LH test B12).

## 4. What holds the can, and what catches it

**The brake, spring applied, power only to let go, 0.5 Nm** on the shaft of the belt pulley (radius 6.4 mm). Not chosen yet.

| Load (E, cart not weighed) | Force | Torque | Margin |
|---|---|---|---|
| 355 mL can, cart 0.4 kg | 7.6 N (1.7 lbf) | 0.048 Nm | 10 |
| 473 mL can, cart 0.4 kg | 8.8 N (2.0 lbf) | 0.056 Nm | 9 |
| 473 mL can, cart 1.0 kg | 14.7 N (3.3 lbf) | 0.094 Nm | 5 |

- **Required:** at least 3 times the measured load after wear, measured with a spring scale after the first month, then twice a year.
- The motor alone, without power, holds about 0.01 to 0.02 Nm (E). That is not enough, so there is no waiting without the brake.

**Order of steps at the waiting place**

1. Cart slows to 25 mm/s and stops **10 mm after** S-WAIT closes, in the middle of its window. Stopped at the edge, as first written, a drop of 1 mm would open it.
2. Brake on. Then wait 0.2 s. Then motor off, then pulses off (sleep). The other way round, or both at once, the cart drops 10 to 40 mm (0.4 to 1.6 in) before the brake grips (E), and leaves the window.
3. **Brake proof:** 2 s asleep. S-WAIT must stay pressed. Only then does the board report AT WAIT, and only then is a train let in. **This proves that the brake holds now, not how much reserve it has.** A brake worn to 1.1 times the load passes. The reserve is shown only by the measurement with the scale.
4. While it waits, S-WAIT is watched. If it opens: track dead by wire. Then the board wakes, motor on, cart down slowly, FAULT, operator. That helps against a slow creep, not against a brake that lets go.
5. Before it rises: feed back 0.3 s, motor on 0.1 s, brake off 0.1 s, move. **0.5 s, counted in section 10.**

Step 2 also belongs in the 0.3 s test at the top (LH section 12 §A5). There both lose power at the same moment, so the empty cart would drop about 10 mm with each can.

**What catches a falling cart**

- The shaft, closed on all sides, and the foam foot. From the waiting place it is a fall of 2.06 m (6 ft 9 in): 16 J, or up to 30 J with the heavy cart (E).
- **The foot must give way by 50 mm (2 in) or more.** With the 14 mm gap in today's drawing the shock would be about 150 times gravity; with 50 mm about 40 times (E). There is no room for that under the cart today. Open, machine designer.
- A broken belt or a loose pulley is not held by the brake. Only the foot helps.
- **New danger: a hand in the lower shaft while a can hangs 2 m (7 ft) above it.** The guard switch stops the motor but does not hold the door. So: a **latch on the lower guard that only the cart itself pushes open when it is at the bottom**, without electricity.
- **If the latch breaks:** "guard open" while the cart is not at the bottom = FAULT and a call, at once, by program. The motor is off by wire, but a hand could be there.
- **Cart stuck higher up:** a steel pin goes through two holes in the shaft walls just below the waiting place, from outside. Only then a tool opens the guard. No prop from below: a hand would have to place it under the can.
- **The next can, too:** the fridge may turn while the cart is at the bottom. A person who takes an old can out there makes the cart "empty", and the next order could roll a can onto the hand. So the **guard gets a third contact in the fridge's own chain:** guard open, fridge barrel cannot turn, by wire.

### 4.1 A hand in the upper opening: not solved

The opening towards the track must let a 66 mm can through, so a hand fits too. The drawings show no cover there, and LH says only that the closed guard keeps hands out.

- **Waiting makes it worse:** the cart used to need 17 s to arrive. Now it comes from a hidden place just below in under 4 s.
- Its push is about 40 to 60 N (9 to 14 lbf, E; motor type not recorded). The unloader's plates have magnet links for 48 N.
- **For:** the opening is about 2.3 m (7 ft 6 in) above the floor. Only somebody who rerails a car from a step reaches it. The amber lamp flashes from HOLD (AD).
- **Against:** deliveries are to run unattended with people in the room (D-750, D-751).
- **Ways out:** (a) a fixed hood so long that a hand does not reach the cart's path; (b) a light beam across the opening. By wire in the CS path it needs a circuit of its own, because the can crosses it too; (c) less motor current for the last 174 mm, which is program only and so not enough alone.
- **Advice:** (a), settled in the drawing of B15. **No unattended running at A before it is.** Until then: press the stop at A before reaching there. ES1 does not free a trapped hand, because the brake holds the cart.

**Also looked at**

- *Not chosen:* a spring hook in the shaft just below the waiting cart. It would shorten the fall to some millimetres, but it needs a magnet to let go, one more output that the board does not have, and it can jam.

## 5. Heat

| Who holds | Heat | Result |
|---|---|---|
| **Brake, motor and brake coil off** (this design) | 0 W | no limit in time |
| Motor, 1.0 to 1.2 A, no brake | 3 to 8 W (E) | about 20 to 55 °C (35 to 100 °F) above the room: too hot for a printed holder |
| Brake let go during travel | 12 W for about 25 s per can | small |

- The current of the motor is not set yet and its type is not recorded: UNVERIFIED.
- Today's lift program never switches the motor off. It holds the cart with full current all the time. That must change.
- **Water:** a can at 4 °C drips in a warm room. Switches, brake and motor stand below it or beside it: a rim on the cart floor, and a look in LW9.

## 6. Trains that pass while the can waits

| Train | What happens |
|---|---|
| On the second track beside A, either direction, any speed | it passes. That track stays live. Nothing of the waiting lift is within its path |
| **Any train on the track at A, any speed, also one that does not stop** | track live: the cart has no power, by wire. Track dead: the train rolls on, at worst past the lift (BD 5.1). The waiting cart is below the rail and is not touched |
| **The same while the cart is above the stop line** | needs a wrong route **and** CS on: the train standing at A is in the way, the arms are down, the track is dead. BD 5.1 gives the distances |
| **Wrong train led into A** | wrong tag, CS stays off, cart stays down. **Program.** The arms are down and the track is dead, so it normally stops before the arm |
| Train leaves the rails beside the lift | the opening of the shaft begins at the rail. A car or a can could fall into it, onto the waiting can. Rare, not covered |

- Shaking by trains should not move a brake with a margin of 5 or more, nor open S-WAIT for some milliseconds. An opened S-WAIT stops the train. Tested in LW6.
- **The transfer itself is another matter:** from the stop line to the top, the lift and its foam stop must stay clear of the second track. The foam stop for the can stands 36 to 53 mm (1.4 to 2.1 in) from the centre of the loading track. With 61 mm (2.4 in) between the tracks, a train on the second track reaches to 38 to 43 mm. **They overlap on paper** if the second track lies on that side. LH test B15 must settle this before the track is laid.

## 7. How long may the can wait

355 mL can, 4 °C (39 °F) at the start, room at 22 to 24 °C (E, not measured):

| Out of the fridge | 1 min | 5 min | **10 min** | 20 min | 30 min |
|---|---|---|---|---|---|
| Can | 4.3 °C | 5 to 6 °C | **6 to 7 °C (43 to 45 °F)** | 8 to 10 °C | 10 to 12 °C (50 to 54 °F) |

**Proposed limits**

1. The fridge gives the can as late as is safe: about 80 s before the train is due (section 9). Normal wait: about 50 s.
2. **10 min at the waiting place** (program). Then HOLD: the track is made dead first, and if a train is just coming in, the cart waits for it. Then the cart goes down to the bottom. That does not cool the can; it takes it off its height and into a person's reach.
3. The next order gets this can first, **if it can be on the train within 30 min** of leaving the fridge.
4. Over 30 min: not served any more (LH section 12 §B4). The screen says: "Old can on the loading lift. Take it out." The lift at A is blocked until then.

**Can it go back into the fridge? Not by itself.** The outlet is a flap that the can pushes open, and the way slopes from the fridge to the cart. A return would need a second opening, a floor that tips the other way and a drive. Not worth it: a person puts the can back at the top, and the count of the fridge goes up by one.

## 8. The cases

| Case | What the lift does |
|---|---|
| **Order cancelled before the fridge has moved** | nothing; the fridge order is deleted |
| **Order cancelled, can on the cart** | the can goes to the next order. No order: it waits up to 10 min, then down |
| **Train late** | the can waits; the limit counts. If the train is known to be more than 10 min late: down at once |
| **Train does not come** | HOLD; arms go down after 5 min (AD 4.5), cart after 10 min |
| **Wrong train at A** | no CS, cart stays, the clock of the can runs on |
| **Right train, wrong place** | no CS; one new try by the train (BD section 4) |
| **Second order** | its can stays in the fridge. By wire: the fridge cannot turn while the cart is not at the bottom. The second can comes after the first train has gone. If the first order is cancelled, the second takes the waiting can |
| **Can not seen on the car after the hand-over** | **nothing moves,** train held by dead track, operator. The can may hang between cart and car. **The lift cannot tell:** its sensor "can on cart" stands at the bottom, by the comment in today's program. The first version let the cart go down |
| **A can already on the car** | "can on train" must be dark before GO, else no GO (BD section 6) |
| **Computer or its link silent** | cart finishes its trip to S-WAIT or to the bottom, whichever is ahead of it, and sleeps. It never starts a new trip. **The 10 min limit does not run then:** the can hangs on the brake until an operator comes |

**Power failure, emergency stop, restart with a can on the cart**

1. Motor off, brake on. A rising cart runs on at most 15 mm, one going down some 20 to 60 mm (E). At S-WAIT nothing moves at all.
2. Track at A dead by the stop relay, and it stays dead.
3. Power returns: **nothing moves, no homing by itself.** The board says "position lost, can on the cart".
4. The operator looks, then presses RESET A. Still nothing moves.
5. R.O.N.A.L.D. gives the order "down slowly". The board accepts only "down" until it has seen the bottom switch. The track at A is dead anyway, and by wire it must be.
6. At the bottom: the can's time out of the fridge is on the computer's disk. Under 10 min it may go up again for the same order. Longer, or unknown: a person takes it out.
7. Was the cart above the stop line: track dead, HOME A held down, then as from step 5.
8. **If the lift cannot move** (track relay welded, brake stuck, motor dead): stop pressed, steel pin in below the cart, then the can is taken out from above by the opening. Nobody works below it.

## 9. What R.O.N.A.L.D. tells the lift, and when

T = car at its mark. Times from AD 4.2, pulled train.

| When | Order or answer | Condition |
|---|---|---|
| T minus 80 s | CAN, order number, to the fridge | A is HELD, cart at the bottom, train on its way |
| T minus 70 s | lift: CAN ON CART | 1 s steady |
| at once | WAIT, order number | A is HELD |
| T minus 52 s | arms rise (as in AD) | does not depend on the cart |
| T minus 49 s | lift: **AT WAIT** | S-WAIT closed, brake proof passed, asleep |
| **T minus 36 s** | **RELEASE for the track** | S1 and S2 closed. **The cart must be at S-WAIT and asleep by now;** 13 s reserve |
| T | train stands, HOLD, track dead | |
| T plus 2 s | GO, order number | CS on, "can on train" dark; lift wakes |
| T plus 15 s | lift: LOADED | can seen on the car (one sensor) |
| | DOWN (or, further proposal, BACK TO WAIT) | |
| | lift: CLEAR, asleep, then DONE | S1 and S2 closed, both seen open after HOLD; at the bottom "can on cart" dark |

- **T is the moment the car is proven at its mark.** A pushed train first makes a short proving move: 2.3 s in AD, about 4 s in BD. It comes before T and is in none of the times here.
- **Fridge to AT WAIT takes about 31 s (E),** of which 10 s for the fridge are a guess.
- **Order later than 67 s before T:** the cart cannot be up in time. It then stays at the bottom with the can, the train comes in, and loading takes about 47 s. The other choice, to hold the train up to 30 s, is worse unless less than 13 s are missing. The dispatcher takes the quicker one.
- **Every order has a number.** The board obeys only the number it was given the can for. An order is deleted by any stop.
- **The order GO is no protection.** A GO at a wrong time ends at the stop line.

## 10. Time at A, second by second

All (E). Speeds of today's lift program: 150 mm/s, the last 100 mm at 25 mm/s.

| Step | Old | New, back to the bottom | Further proposal, back to S-WAIT | Real? |
|---|---|---|---|---|
| Picture steady 0.5 s, track relays let go 0.25 s, still in place 0.5 s, messages | 2.0 | 2.0 | 2.0 | adds up, no spare |
| Wake the lift: feed, motor, brake off | 0.2 | **0.5** | **0.5** | new, was missing |
| Cart rises | 17.2 | 3.5 | 3.5 | calculated |
| Floor tips, can rolls onto the car, sensor agrees | 8.0 | 8.0 | 8.0 | **a guess; the largest item** |
| Test at the top; brake off again | 0.9 | 0.9 | 0.9 | 0.2 was missing; the brake goes on while the can still rolls |
| Cart goes down | 17.2 | 17.2 | 3.5 | calculated |
| To the middle of the window | | | **0.4** | was missing |
| Brake on, before the motor loses power | **0.2** | **0.2** | **0.2** | was missing |
| Clear lines read, DONE, CS off, RELEASE sent | **0.6** | **0.6** | **0.6** | was missing |
| Test of the track relays | 0.5 | 0.5 | 0.5 | LH section 12 §A3 |
| **Sum** | **46.9 s** | **33.5 s** | **20.1 s** | |
| **Plan with** (3 s reserve, as at B) | 50 s | **37 s** | **23 s** | |
| Allowances used so far | 45 s | 30 s | 18 s | too short |

- **30 s in the simulations is right only with the further proposal,** and then it holds about 10 s of reserve. With the way back to the bottom it is 4 s too short, before any reserve.
- **A shorter slow part (60 mm in place of 100 mm)** saves 2.7 s: 30.8 s. Still not 30 s. It needs a test that the can does not jump.
- **Arms (AD):** up again at 18.5 s at the latest, so they do not delay the train in either case.
- **A pushed train** makes its proving move before the clock starts (section 9).

**If the beer train already stands at A when the order comes,** the can cannot be waiting. Then the fridge and the whole way up count too: about **57 s** from the order, or **44 s** with the further proposal (E). As far as I can read the map page, it counts 30 s in this case too, which is too short. It matters in Phase 1, where the waiting beer train stays at A (D-798).

### 10.1 Further proposal, not decided: the train leaves when the cart is back at S-WAIT

**Is the way to the bottom needed? Not for the train's path:** S-WAIT and Z2 prove that the cart is below it. **But the bottom gives one proof more:** only there does the lift see that the cart is empty.

- **How:** the cart goes down 174 mm (7 in), stops in the window, brake on, sleep. Both clear lines are closed. RELEASE, relay test, the train leaves. By wire the cart cannot move while it does.
- **What would be lost:** "can on the car" would rest on one sensor alone. A can that hangs half out of the opening would then stand in the path of the leaving train.
- **So it needs one part more:** a light beam across the opening, "opening empty", read before RELEASE. It takes the last free pin of zone controller A (A6). LH question 18 (a wired latch) may want the same pin. The reading is a program's work.
- **The cart stays there until the last car is off the section and A is HELD again,** about 21 s. Then it goes down for the next can. Too early is not possible: RD keeps the motor off.
- **Not chosen: let the cart pass the switch without a stop.** It would save about 2 s, but clear line 1 would then need a switch that is closed when *not* pressed, like Z2. Both proofs would be of the same kind, and one lost cam bracket could defeat both.
- **What it needs:** the owners' yes; the beam; tests LW3 and LW5; the program of the lift. The safety check on paper is this one: **accepted with the beam, not without it.**
- **Price in time:** the next can is at the waiting place 68 s after the departure, not 40 s (E). For a second beer train close behind, the dispatcher may choose the bottom instead, visit by visit.
- **The timer for live track at A (47 s, AD section 5) is not touched** by either way.

## 11. Unloading at B

The wall lift must be **back at the top and empty before the beer train arrives.** Then:

| Step | Seconds (allowance) |
|---|---|
| Train stands, track dead, car proven | 0 to 2 |
| Plates close and lift the can | 2 to 10 |
| Can rolls onto the wall lift, two sensors agree | 10 to 20 |
| Spring opens the plates, car seen empty | 20 to 26 |
| Relay tests 0.8 s, messages 0.6 s, then the train leaves | about 27.5 |
| **Plan with** | **30 s, 2.5 s reserve** |

- **30 s holds at B on paper, on this condition.** The 8, 10 and 6 s are allowances; nobody has timed them. A pushed train makes its proving move (2 to 4 s) before the clock starts.
- The rule is already wired: without "top" and "empty", each proven twice, the unloader does not get its permission.
- The rest at B is already as short as the further proposal at A: the train leaves when the plates are proven open (D-744), not when the can is down.
- **The wall lift needs about 96 s between two cans (E):** 45 s down, 5 s into the tray, 45 s up, 1.4 s tests. If the tray is still full, the cart keeps the second can at the top, and a third must wait until a person takes one.
- **Rule for the dispatcher:** the wall lift reports "ready in ... s". A loaded train leaves A only if the lift is ready by the time it arrives. **It waits at A, not at B:** B is on the only main line, A is not. Without this rule, a second can shortly after the first makes the train stand up to 96 s at B and holds up the loop.
- A can on the wall lift, waiting at the top for an empty tray, hangs on the brake of that lift in the same way: brake proof, then sleep, and a hand release lever (D-754). There the closed plates cut motor and brake power by wire.
- D in Phase 3 works like B.

## 12. Faults

### 12.1 One fault

| Fault | What happens | Seen |
|---|---|---|
| S-WAIT does not close, or its wire is cut | track stays dead; the board stops by step count, at the latest the stop line does | same trip, FAULT |
| S-WAIT contact 1 or S-CLR1 stuck closed, or wires shorted | clear line 2 still cuts | S1 not dark between bottom and waiting place, every can |
| S-WAIT pressed by the wrong cam, or its bracket has moved | Z2 still limits "clear" to -110 mm: can 44 mm below the rail | step count, every trip; own lane |
| Contact 2 (board) fails alone | board and zone controller disagree | same trip |
| Z1 or Z2 contact 2 stuck closed | the other one still stops the cart | P4 and P5, by step count, every loading |
| Wire of Z1, Z2 contact 2, RD or guard cut | lift cannot move, brake holds | at once |
| RD wires shorted | the cart could move with the track live, up to the stop line; its first movement kills the track | node: RD seen closed while LIVE, FAULT |
| Track relay welded | RD stays open: lift cannot move, not even down | same visit; section 8, step 8 |
| Lift program orders "up" while the track is live | **nothing: no power, by wire** | FAULT |
| Lift program orders "up" while the track is dead | stop line: motor off, brake on, can below the rail | FAULT, at once |
| Motor turns the wrong way after the hand-over | cart at the top: top switch, then motor time limit; track dead | FAULT |
| Brake grips badly | in the 2 s proof or during the wait the cart leaves S-WAIT: track dead by wire. A slow creep is caught by the motor, a fast fall only by the foot | at once |
| **Brake transistor shorted** | asleep: nothing. In motion: nothing, until the next stop. On waking: the can falls to the foot | push test at the bottom before every can; else at once |
| Brake does not let go | motor cannot move the cart; it stays below the track | time limit |
| Belt breaks, or the pulley slips on the shaft | cart falls to the foot, **the brake does not help**; track dead. "Bottom" may close again | S-WAIT opened without an order: FAULT, no RELEASE |
| Lift program frozen | motor steps may go on: K-RUN lets go after 0.1 s; at the worst the cart runs to the stop line | bus silent |
| Zone controller frozen | track dead, CS off | 250 ms |
| 24 V lost; 12 V lost | brake on; track dead | at once |
| Car moves while the cart rises | CS off: motor off, brake on, above the stop line | at once; HOME A |
| CS photorelay shorted | stop line open whenever the track is dead; the cart would still need a wrong "up" | node: CS seen on while it is off, FAULT |
| **CS wrongly on by a program error, no car there** | cart rises over dead track; the can falls on the track or into the tray | "can on train" beam; **weak, program only** |
| Can forgotten on the cart | the next order gets no second can: the fridge asks for "cart at bottom **and** empty" | "empty" is program only: **weak** |
| Guard latch broken | guard can be opened under a hanging can; motor and fridge off by wire | "guard open, cart not at the bottom": FAULT, program |

### 12.2 Two faults, the first one hidden

| First, hidden | How long | Second | Result |
|---|---|---|---|
| Brake worn, still above the load | up to half a year | shock, heavier can, water on the brake | can falls inside the closed shaft. **Not covered better than by the foot, the latch and the measurement twice a year** |
| Brake transistor shorted during the wait | 10 min at most | none needed | see 12.1 |
| Latch broken | until the guard is next opened | a hand, and the brake fails | **the worst case on this page.** Monthly: try the guard with the cart at S-WAIT |
| Guard contact 1 or 3 stuck closed | a month | hand at the bottom while cart or fridge moves | board compares its own guard contact with K-P and the fridge's chain is tried monthly |
| Z1 stuck closed | one loading | Z2 fails, and the program orders "up" | three faults: not followed further |
| One zener or diode at the brake coil open or shorted | not seen | runaway | longer run-on; the can stays in the shaft. Measure the time in LW4 yearly |
| Foam foot aged or missing | until somebody looks | belt breaks | can bursts at the foot. Look twice a year |
| One clear switch stuck closed | one trip | the other one too | track live with the cart in the path: needs both in one trip, plus a wrong RELEASE |

### 12.3 What hangs on a program alone

Nothing in this list may be called safe by itself.

- **"Right car at its mark" (CS):** zone controller.
- "Down only" with HOME A held: lift board.
- "Cart empty" before the next can; "can on the car"; "opening empty".
- Sleep during the wait. Without it, a track that is dead still leaves the brake to one transistor.
- The 10 min limit, the 30 min limit, order numbers.
- FAULT that stays until a person comes; "no homing by itself".

## 13. Parts and price

Canadian dollars, before tax, from the project's price list `../layout-study/cost-book/unit-prices.md`. No seller was looked up.

| Part, per loading place | Count | Low | Middle | High | Class |
|---|---|---|---|---|---|
| Lever switch, S-WAIT | 2 contacts | 2.78 | 3.90 | 3.90 | known |
| Lever switch, guard contact 3 | 1 | 1.39 | 1.95 | 1.95 | known |
| Opto P5 with resistors | 1 | 0.60 | 1.00 | 1.80 | estimate |
| Cams, bracket, guard latch, printed, 0.1 kg | 1 set | 2.20 | 3.00 | 3.80 | estimate |
| Cable for W106 to W108, W22 longer | 8 m (26 ft) | 5.60 | 8.80 | 13.60 | estimate |
| Three resistors | 1 set | 0.20 | 0.30 | 0.60 | estimate |
| **Together** | | **$13** | **$19** | **$26** | |
| Beam "opening empty", further proposal only | 1 | 7.95 | 7.95 | 7.95 | known; its cable and holder not priced |

- Z2 contact 2 costs nothing: it is the contact that went to the board before.

- **Already in the price of a loading place (about $2,960, middle):** the brake, $40 to $130, middle $75, estimate; safety relay, card, guard.
- **Not priced in the records:** a foam foot with 50 mm of travel; the steel pin; a hood over the opening (section 4.1).
- **Already acquired: nothing of this list for certain.** The 16 small switches in hand are planned for turnouts and arms. The lift designer reports lever switches of his own; the number is not recorded.
- Creston, if built, needs the same set again. The further proposal costs about $8 more, for the beam.

## 14. Tests before use

All only after the emergency stop is built and tested, with an operator present and nobody's hand in the shaft. LW1 to LW4 with a dummy weight, no train.

| No. | Test | Pass |
|---|---|---|
| LW1 | Weigh cart and full can; measure rail height, shaft, cams, second track | the table of section 2 with real figures: 25 mm (1 in) or more left while waiting |
| LW2 | Brake at the waiting place with 1.5 times the load, lift asleep: 1 hour; then 24 V removed 20 times. Scale: load at which it slips. Water on the brake | creep under 1 mm (0.04 in) in 1 hour; S-WAIT stays pressed; slips at 3 times the load or more |
| LW3 | 1,000 trips bottom, S-WAIT, top, S-WAIT, bottom | stop within 3 mm of the mark; S1 and S2 right every time; no false notice |
| LW4 | Order "up" with the track live; then with the track dead and no car, at the program's speed and at the highest speed the motor reaches, 20 times each; with Z2 contact 2 bridged too. Scope: cut to standstill | track live: no movement. Else the can ends below the rail at 150 mm/s and inside the shaft at any speed; 0.1 s or less |
| LW5 | Bridge S-WAIT contact 1, then contact 2, S-CLR1, Z1, Z2 contact 2, RD, CS, HOME A, **the brake transistor (asleep, and at the bottom)**, each alone; cut each wire | each found as section 12 says; no train let in |
| LW6 | Trains on both tracks, both directions, can waiting, 100 passes | no movement, no contact, no fault |
| LW7 | Can stays still on the cart: stops from full speed, at S-WAIT and at the stop line, 50 times | can does not leave the cart |
| LW8 | Emergency stop, 24 V off, computer off, node off, at S-WAIT, in travel and at the top | no movement before RESET and an order; then down only |
| LW9 | Cold can in the shaft with a thermometer: 5, 10, 20, 30 min | corrects the table of section 7; no water on switches, brake or motor |
| LW10 | 30 full loadings timed, old way, new way, and with the return to S-WAIT, pulled and pushed; each step of section 10 by itself | 95 % within the planned time; then the simulations use the measured figure |
| LW11 | Drop of the dummy from the waiting place onto the foot | nothing breaks out of the shaft; a full can does not burst |
| LW12 | Lower guard with the cart at the bottom, at S-WAIT and at the top; guard open: order a can from the fridge. Steel pin in: brake let go, dummy weight | opens only at the bottom; barrel does not turn; pin holds the cart |
| LW14 | A can left half in the opening; "can on train" bridged; a dummy hand in the opening | no RELEASE; the way chosen in 4.1 works |
| LW13 | At B: two cans one after the other, tray full, tray empty | second train is held at A until the wall lift is ready; 30 s kept |

## 15. What changes in the other designs

LH is corrected (2026-12-25). The rest is still to be done.

| Where | Change |
|---|---|
| LH 1, 2, 3.3, 3.5, 4.1, 4.3, 5.1, 5.5, 6, 9, section 12 §A5, §A7 | **done:** S-WAIT, RD before all paths of the lift, P5, sleep, guard contact 3, W22, W40, W53, W106 to W108, times, faults |
| AD | "S1 and S2 seen open in this visit" means after HOLD; RELEASE at A also waits for AT WAIT or CLEAR with the lift asleep |
| Stop design | hanging can: guard latch, steel pin; restart steps of section 8 |
| Lift program (PR 189, today) | it homes by itself at start, goes straight to the top, never switches the motor off and knows no brake, no S-WAIT and no sleep. All must change |
| Report pages 11, 23, 43, 78 | "needs owner approval" for the waiting can becomes "decided"; item 3 (b) of page 78 stays open; **the 30 s bar "cart returns to the bottom" becomes 34 s** |
| Simulations | 30 s at A stands only if question 1 is answered yes. Else 37 s |

## 16. Questions for the owners

| # | Question | Recommendation |
|---|---|---|
| 1 | May the train leave as soon as the empty cart stands at the waiting switch, not at the bottom? | **Yes, with the beam "opening empty"** (about $8). Without this step 30 s cannot be met |
| 2 | A hand can reach the upper opening of the shaft, and the cart now arrives in under 4 s. Which protection? | **A fixed hood,** settled in the scale drawing. No unattended running at A before |
| 3 | 10 min at the waiting place, then down? | **Yes** |
| 4 | A can over 30 min out of the fridge blocks lift A until a person takes it out. Or shall the next person be offered it, marked "not cold"? | **Block it** at first. It should be rare, as the can is given late |
| 5 | Latch on the lower guard, and a guard contact that also stops the fridge? | **Yes to both.** From now on a can hangs above that door |
| 6 | No motion of the lift by wire while the track at A is live? | **Yes.** No extra part. Price: a welded track relay also stops the way down |
| 7 | May a can be brought up before anybody has ordered, when the train already stands at A? It saves about 27 s | **Not yet.** It would leave a can to get warm every time nobody orders |

## 17. Found on the way, not solved here

1. **The foam stop of the can and a train on the second track overlap on paper** (section 6).
2. **The arm pivot and the second track:** AD puts the pivot 88 mm (3.5 in) from the track centre on the wall side. If the second track is also on the wall side, as the lift on the other side suggests, both want the same place. Scale drawing first (LH B15).
3. The map page counts 30 s for a train that already waits at A (section 10).
4. The foot of the shaft has no room for 50 mm of soft travel.

**Not checked:** weight of the cart, type of motor and brake, time of the fridge, real rail height, the drawings of the lift itself (not in the repository), and the figure of 8 s for the hand-over, on which every time above rests. The circuit change of section 3 is checked on paper by the one who proposed it, not yet by another.

## 18. Faults found by the checker, and the fix

| # | Fault in the first version | Fix |
|---|---|---|
| 1 | Major. During the wait one shorted transistor let the brake go: can falls 2 m | sleep: no power at brake and motor (section 3) |
| 2 | Major. "Unless the track is dead" was no barrier: a runaway cart makes the track dead itself | RD before all three paths |
| 3 | Major. Two switches in series hid each other in the test at every loading | P5; both seen at their own height |
| 4 | Major. 30 s was called possible; its own sum said 32 s, and 1.5 s were missing | section 10: 33.5 s; 30 s only with question 1 |
| 5 | Major. A hand in the upper opening was not looked at | section 4.1, open |
| 6 | Major. A person at the open lower guard could get the next can on the hand | guard contact 3 in the fridge chain |
| 7 | Major. "Cart empty" cannot be known at the top or at S-WAIT: the sensor stands at the bottom | sections 8 and 9; beam for the further proposal |
| 8 | The further proposal "needs no part" | it needs the beam and the last free pin |
| 9 | After a failed hand-over the cart went down with a can that may hang half out | nothing moves, operator |
| 10 | The cart stopped at the edge of the switch window | stops 10 mm inside |
| 11 | After 10 min the cart went down even if a train was coming in on live track | HOLD first |
| 12 | "Every can tests the brake" | it shows that it holds now, not its reserve |
| 13 | "Even at full speed" holds only for the program's speed | said; LW4 at the motor's highest speed |
| 14 | A prop under the cart had to be placed by a hand under the can | steel pin from outside |
| 15 | A can could reach 40 min out of the fridge | must be on the train within 30 min |
| 16 | S-WAIT could be pressed by another cam | own lane |
| 17 | No list of double faults, and none of what is program only | 12.2, 12.3 |
| 18 | Water from the cold can not mentioned | section 5, LW9 |
