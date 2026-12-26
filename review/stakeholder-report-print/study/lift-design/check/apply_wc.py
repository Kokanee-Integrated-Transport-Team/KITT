import io
p='waiting-with-can.md'; s=io.open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("2026-12-25, second version: a checker's 18 faults are worked in (section 18). Paper only; nothing is built, powered or bought. **Decided by the host (D-804): the lift may wait with a can just below the track before the train arrives.** Everything else here is proposed.",
"2026-12-25, third version. Paper only; nothing is built, powered or bought. **Decided by the host: the lift may wait with a can just below the track before the train arrives (D-804), and the train may leave as soon as the empty cart is back at that waiting place (D-811).** The second safety check of both is section 19: **passed on paper, with six conditions.** Everything else here is proposed.")
r("UNVERIFIED = not proven, test in section 12.","UNVERIFIED = not proven, test in section 14.")
r("Sums: `waiting_model.py`.","Sums: `waiting_model.py`. Second check: `check/early_departure_check.py`, output in `check/early_departure_result.txt`.")
r("""8. **30 s is not met if the cart returns to the bottom.** The honest sum is about 34 s, against 47 s for the old way (E). The first version said 30 to 32 s; it left out 1.5 s of small steps.
9. **30 s is met, with about 10 s to spare, if the train leaves when the empty cart is back at S-WAIT:** sum 20 s, plan with **23 s**. This needs the owners' yes, and a light beam that proves the opening of the shaft empty.""",
"""8. **The train leaves when the empty cart is back at S-WAIT (decided):** sum **20 s**, plan with **23 s** (E). That is 7 s below the 30 s of the simulations. 8 s of the sum, the can rolling onto the car, are assumed.
9. **It needs one more light beam, "opening empty",** in front of the shaft, and the rules of section 10.1. The beam as first proposed was not enough. If the proof is missing, the train is held. With the cart back at the bottom instead, the stop would be about 34 s; the old way took 47 s.""")
r("Zone controller A: no new pin for this; the further proposal of 10.1 needs its last one.","Zone controller A: no new pin for this. The beam \"opening empty\" (10.1) takes its last one, A6.")
r("| Any | ","| Any | ",s.count("| Any | "))
r("| T plus 15 s | lift: LOADED | can seen on the car (one sensor) |\n| | DOWN (or, further proposal, BACK TO WAIT) | |\n| | lift: CLEAR, asleep, then DONE | S1 and S2 closed, both seen open after HOLD; at the bottom \"can on cart\" dark |",
"""| T plus 14 s | lift: LOADED | can seen on the car; zone controller: opening seen blocked, then clear |
| | BACK TO WAIT (DOWN, if the next can is urgent) | the zone controller gives CS back after the pause only with the opening clear |
| T plus 19 s | lift: AT WAIT, asleep, then DONE | S1 and S2 closed, both seen open after HOLD |
| T plus 20 s | rails live, train leaves | RELEASE: all points of 10.1 |
| train gone, A is HELD | DOWN | "can on cart" must be dark at the bottom, else no next can |""")
r("| Step | Old | New, back to the bottom | Further proposal, back to S-WAIT | Real? |","| Step | Old | Can waits, cart back to the bottom | **Decided: cart back to S-WAIT** | Real? |")
r("| Clear lines read, DONE, CS off, RELEASE sent | **0.6** | **0.6** | **0.6** | was missing |","| Clear lines and beam read, DONE, CS off, RELEASE sent | **0.6** | **0.6** | **0.6** | was missing; the beam adds nothing, it is read while the cart goes down |")
i=s.index("- **30 s in the simulations is right only"); j=s.index("## 11. Unloading at B")
s=s[:i]+"""- **The decided way keeps the 30 s of the simulations, with 7 s left after the reserve.** They stay met until the can takes about 15 s to roll over in place of the 8 s assumed; without the reserve, 18 s.
- **The arms set the shortest stop: about 19.6 s.** At A they must reach "down" before they rise, because only that sets the timer back: down at 11.5 s, up again at 18.5 s at the latest, cart clear at 19.0 s. They cost no time now, but a quicker can would gain no more than 0.5 s.
- An arm that needs its second try: about 27.6 s. Late, not unsafe.
- **The sum ends when the rails are live.** Until the train moves, the signal must show proceed: 0.5 to 3 s, not measured (AD T15). It is in no column.
- **A pushed train** makes its proving move before the clock starts (section 9).

**If the beer train already stands at A when the order comes,** the can cannot be waiting. Then the fridge and the whole way up count too: about **44 s** from the order (57 s with the cart back to the bottom) (E). As far as I can read the map page, it counts 30 s in this case too, which is too short. It matters in Phase 1, where the waiting beer train stays at A (D-798).

### 10.1 Decided: the train leaves when the cart is back at S-WAIT

**What proves that nothing is in the train's path**

| What | Proof | Kind |
|---|---|---|
| Cart | S-WAIT pressed, Z2 not pressed: two switches, two principles, two relays | **wired** |
| Cart cannot rise again | RD: no motor power while the rails are live | **wired** |
| Can has left the cart, and does not hang half way | beam "opening empty": seen blocked, then clear | program of the zone controller |
| Can is on the car | beam "can on train" | program of the lift |

- The bottom gave one proof that is gone now: only there does the lift see "can on cart". The new beam takes its place.
- **"Can on train" alone is no proof.** Its line crosses the track and the opening, so a can stuck half way blocks it too, and so may a train on the second track. Only both beams together say where the can is.

**The beam**

- **Place:** along the track, just in front of the shaft: 44 mm (1.7 in) from the track centre, ±4 mm; 50 mm (2 in) above the rail, ±10 mm; posts 70 mm (2.8 in) on each side of the lift centre. Calculated from the ramp and can sizes of the unloading test. There it sees every can that could touch a train, and stays 4 to 12 mm clear of a can that lies on the car.
- **Type: the hut type (38 kHz), not the type first priced ($7.95).** That one reads "light" when its wire is cut, which here means "opening empty". The hut type reads "blocked".
- **Pins:** receiver to A6 with 22 kilohm to 5 V, the last free pin of zone controller A. The sender hangs on D46 with those of the two arm beams, so it needs no pin and goes dark with them.
- **Ramp:** its lip at least 2 mm (0.08 in) above the edge of the highest car. If the car stands too high, the can may come to rest 14 to 29 mm from the track centre. The drawing has 1.75 mm.

**Rules for RELEASE at A, all of them** (new ones in bold)

1. S1 and S2 closed, both seen open after HOLD; cart AT WAIT, lift asleep, CS off, both arms up.
2. **Opening clear for 0.5 s, and dark in every dark slot of the scan.** Also before the train comes in.
3. **If the cart was above Z2 in this visit: opening clear until the cart was at the top, then blocked, then clear.** Any other order = FAULT.
4. **After the CS pause at the top the zone controller gives CS back only with the opening clear.** A can stuck half way then stops the cart by wire: motor off, brake on.
5. **"Can on train" dark before GO, then lit without a break until RELEASE.** Both its posts stand between the shaft and the foam stop, so that a train on the second track cannot block it.
6. **Timer of the arms seen back at zero.**
7. **Speed 0 confirmed for the train at A, and no second train stands on the dead rails at either cut.** A train that ran past the red signal stands there unseen, and RELEASE would start it too.

**While the rails at A are live:** opening blocked for 50 ms = the zone controller cuts the rails, as for any overrun.

- **How:** the cart goes down 174 mm (7 in), stops in the window, brake on, sleep. RELEASE, relay test, the train leaves. By wire the cart cannot move while it does.
- **No 2 s brake proof here:** the empty cart has just hung on its brake at the top. If the brake slips now, the cart sinks away from the train, S-WAIT opens and the rails die.
- **The cart stays there until the last car is off the section and A is HELD again,** about 21 s. Then it goes down for the next can. Too early is not possible: RD keeps the motor off.
- **Not chosen: let the cart pass the switch without a stop.** It would save about 2 s, but clear line 1 would then need a switch that is closed when *not* pressed, like Z2. Both proofs would be of the same kind, and one lost cam bracket could defeat both.
- **Price in time:** the next can is at the waiting place 68 s after the departure, not 40 s (E). For a second beer train close behind, the dispatcher may choose the bottom instead, visit by visit.
- **The timer for live track at A (47 s, AD section 5) is not touched** by either way.

"""+s[j:]
r("- The rest at B is already as short as the further proposal at A: the train leaves","- B works in the same way as A now: the train leaves")
r("| Can forgotten on the cart | the next order gets no second can: the fridge asks for \"cart at bottom **and** empty\" | \"empty\" is program only: **weak** |",
"""| Can stays on the cart at the top | opening never seen blocked: train held | same visit; again at the bottom: "can on cart" |
| **Can stuck half way** | opening blocked: CS does not come back, motor off, brake on; train held, rails dead by S1, S2 and K-H | same visit, operator |
| Can rolls back half way while the cart goes down | opening blocked: no RELEASE | same visit |
| **Beam "opening empty": dirty, dead lamp, wire cut, bent into the can's path** | reads "blocked": train held. No danger, but a person is needed | before the next train is let in |
| The same: stuck on "light", or stray light | dark slot lit: FAULT | 12 ms |
| The same: bent into the shaft, or upward over the can | blocked too early, or never blocked: FAULT | same visit |
| Zone controller restarts after the can has rolled | the history is lost: no RELEASE, a person looks | at once |
| Can lying between ramp and car, below the beam | the ramp ends 1 mm inside the train's outline: no room for a can. **Upright or beyond the posts it is not seen;** then "can on train" is dark | train held |
| Cart sinks from S-WAIT while the train leaves | rails dead by wire; train stops part way; cart is below and falls away from it | at once |
| "Can on train" never lit | train held | same visit |
| Can forgotten on the cart | the next order gets no second can: the fridge asks for "cart at bottom **and** empty" | "empty" is program only: **weak** |""")
r("| One clear switch stuck closed | one trip | the other one too | track live with the cart in the path: needs both in one trip, plus a wrong RELEASE |",
"""| One clear switch stuck closed | one trip | the other one too | track live with the cart in the path: needs both in one trip, plus a wrong RELEASE |
| "Opening empty" stuck on "light" | 12 ms, by the dark slot | can stuck half way | train held |
| Beam bent out of place | until the next can | can stuck half way in that visit | wrong order of the signals: train held |
| "Can on train" falsely lit after GO | that visit | the can falls beside both beams | **not covered:** the train could leave with a can beside the rail. The catch for a falling can is not designed (question 8) |""")
r('- "Cart empty" before the next can; "can on the car"; "opening empty".','- "Cart empty" before the next can; "can on the car" (lift board); "opening empty" (zone controller). The last two are in two different computers, and both must agree.\n- "No second train on the dead rails" and "speed 0" before RELEASE: main computer.')
r('| Beam "opening empty", further proposal only | 1 | 7.95 | 7.95 | 7.95 | known; its cable and holder not priced |',
"""| Beam "opening empty", hut type, with driver | 1 | 2.50 | 4.00 | 7.00 | estimate |
| Its cable W109, holder 0.04 kg printed | 3 m (10 ft) | 3.00 | 4.50 | 6.60 | estimate, length not measured |
| **With the beam** | | **$18** | **$27** | **$40** | |""")
r("Creston, if built, needs the same set again. The further proposal costs about $8 more, for the beam.",
"""Creston, if built, needs the same set again.
- **The early departure itself: about $9 ($6 to $14).** The $8 first named was another sensor without cable and holder.

**Which requirement causes which cost** (middle values, estimates from the project records)

| Requirement | Causes | If it is changed | Who may change it | Risk then |
|---|---|---|---|---|
| Train may leave early (D-811) | beam, $9 | beam falls away; stop 34 s, not 20 s | host | none; 30 s are not met |
| Can may wait below the track (D-804) | S-WAIT and its parts, about $11 of the $19 | they fall away, the brake stays; stop 47 s | host | none; more waiting |
| A machine holds its load without power (D-540) | brake, $75 | brake falls away, and with it the waiting place and the early departure | owners | a full can falls 2.2 m (7 ft) at a power cut |
| No hand below a hanging can | latch, guard contact 3, foot; about $4 of the $19, the foot is not priced | they fall away only without the waiting place | owners | hand under a falling can |
| No motion while the track is live | nothing: the same contacts in another order | | | |""")
r("| LW14 | A can left half in the opening; \"can on train\" bridged; a dummy hand in the opening | no RELEASE; the way chosen in 4.1 works |",
"""| LW14 | A **shiny** can set in the opening in steps of 5 mm from the cart to the car, straight and askew, highest and lowest car; "can on train" bridged; a dummy hand in the opening | "blocked" at every step from 14 to 58 mm from the track centre; no RELEASE; the way chosen in 4.1 works |
| LW15 | Beam: wire cut, lamp covered, receiver bridged, post bent 10 mm in and up, sun and room lamps, arms moving | cut or covered: "blocked"; all others: FAULT in the same visit |
| LW16 | 200 departures with the cart at S-WAIT, a train passing on the second track in half of them; brake let go by hand in 5 of them (no train) | no false cut; no contact; rails dead when S-WAIT opens |
| LW17 | Can on the cart held back; can pushed half way; can pulled back as the cart goes down; node restarted; a locomotive on the dead rails at the cut with a speed set | train held every time |""")
r('| AD | "S1 and S2 seen open in this visit" means after HOLD; RELEASE at A also waits for AT WAIT or CLEAR with the lift asleep |',
'| AD | "S1 and S2 seen open in this visit" means after HOLD; RELEASE at A also waits for AT WAIT or CLEAR with the lift asleep, and to leave for the points of 10.1; A6 is used. **Done** |\n| Backing design | guard beams at A (only if its dead section stays at 1.65 m) can no longer have the last free pin: it is used. The section of 2.00 m is needed |\n| Wired latch (LH question 18 b) | no pin is left at A. D6 as its set pulse and T1, T2 as its cut may do without one; not drawn |')
r("""; item 3 (b) of page 78 stays open; **the 30 s bar "cart returns to the bottom" becomes 34 s** |""","""; the early departure is decided: **20 s, plan 23 s** on pages 11, 23 and 78 (done); page 43 still to follow |""")
r("| Simulations | 30 s at A stands only if question 1 is answered yes. Else 37 s |","| Simulations | 30 s at A is on the safe side; 23 s is the planned figure. 47 s instead for a train that already stands at A when the order comes (44 s and 3 s reserve) |")
r("| 1 | May the train leave as soon as the empty cart stands at the waiting switch, not at the bottom? | **Yes, with the beam \"opening empty\"** (about $8). Without this step 30 s cannot be met |",
"| 1 | May the train leave as soon as the empty cart stands at the waiting switch, not at the bottom? | **Answered by the host: yes, with one more light beam** (D-811). Rules: 10.1 |")
r("| 7 | May a can be brought up","| 8 | What catches a can that falls between cart and car? It is the one case left that neither beam is sure to see (12.2) | **An edge or tray at the opening,** in the same drawing as the hood of question 2 |\n| 7 | May a can be brought up")
r("The circuit change of section 3 is checked on paper by the one who proposed it, not yet by another.","The circuit change of section 3 is now checked on paper by a second person (section 19).")
r("| 7 | \"Cart empty\"","| 7 | \"Cart empty\"",0) if '| 7 | "Cart empty"' in s and 0 else None
s=s.rstrip('\n')+"""

## 19. Second safety check: changed circuit and early departure

2026-12-25, by a second checker, from the circuits and not from the first check. Paper model only: `check/early_departure_check.py`. Relay delays and program faults inside the lift board are not in the model.

**Verdict**

- **The changed permission circuit (section 3): passes.**
- **The early departure as first proposed ("beam read before RELEASE"): does not pass.** In five cases one faulty beam and one stuck can would have let the train go.
- **With the rules of 10.1: passes on paper.** Time and price do not change.

**1. The circuit.** Every combination of nine orders, right or wrong, in seven cart positions, arms up or down:

| Question | No fault | One of 23 faults | Two faults (253 pairs) |
|---|---|---|---|
| Rails live with the cart in the path? | never | **never** | 22 pairs; both must happen within one visit, since each alone is seen in one |
| Lift has power while the rails are live? | never | only with the RD wires shorted; seen at the next relay test, and the first 10 mm of movement kill the rails | plus one pair: K-P and K-RUN both welded |
| Cart has power in the path without "car in place"? | never | CS or HOME A shorted; both seen at each visit; rails dead in both cases | |

- **No hidden fault is left:** each of the 23 shows a wrong reading somewhere in one normal visit.
- **Arms up early** change nothing here: the model has them up in every position. The rails stay dead by S1, S2 and K-H.
- One loss of the Z2 cam takes both its contacts. S1 and Z1 still hold; seen in the same visit.
- During the relay test RD closes twice for 0.1 s. The lift is asleep; if it were not, the cart could move about 1 mm (0.04 in).
- **From "cart at S-WAIT" to RELEASE, 0.6 s, only K-H holds the rails,** as it did at the bottom. A wrong K-H then starts a train only if a speed is stored; hence the confirmed speed 0. The wired latch (LH question 18 b) would cover this. Still recommended.

**2. The can and the beam**

| # | Fault found in the proposal | Severity | Fix |
|---|---|---|---|
| 1 | The priced sensor type reads "light" on a cut wire = "opening empty" | major | hut type: cut wire = blocked |
| 2 | A beam stuck on "light", or bent, was never noticed; the next stuck can would be driven into | major | dark slot; "blocked, then clear" with every can, in the right order |
| 3 | A can that stays on the cart was seen only at the bottom, after the train had left | major | the same order rule |
| 4 | "Can on train" also sees a can in the opening, and a train on the second track if its post stands beyond it | major | both beams together; posts before the foam stop |
| 5 | No place for the beam was given. In the plane of the shaft wall it misses a can near the car | major | 44 mm from the track centre, 50 mm high |
| 6 | With a car 1 to 5 mm too high the can can come to rest between ramp and car | major | lip of the ramp 2 mm above the highest car edge |
| 7 | RELEASE to leave did not ask for the timer of the arms at zero: the train could stop part way out | minor | rule 6 |
| 8 | A second train that overran the red signal onto the dead rails would start with the first | major, was so before | rule 7 |
| 9 | The last free pin was promised to three uses | minor | the beam has it; section 15 names the other two |

**3. The cases asked for**

| Case | Result |
|---|---|
| Arms rise early | rails dead until RELEASE; no fault alone changes that. Can stuck: arms go down again after 15 s |
| Trains on both tracks at A | the lift never leaves the shaft while a train runs at A. The second track stays live: whether the foam stop is clear of it is still open (section 6) and is not changed by leaving early |
| Can stuck half way | motor off, brake on, train held |
| Beam dirty or misaligned | train held, or FAULT in the same visit |
| Last pin | enough for this. Zone controller A is then full |

**4. Conditions, all six before a train may leave early**

1. Emergency stop built and tested; brake fitted and tested (as before).
2. Rules 1 to 7 of 10.1 in the programs of zone controller, lift and main computer.
3. Beam, type and place as in 10.1; ramp lip set.
4. Every part that reaches over the rail for the hand-over rides on the cart, or stands outside the train's outline: S-WAIT and Z2 prove the cart only.
5. Tests LW3, LW5 and LW14 to LW17 passed.
6. Until then the train waits for the bottom switch: 34 s.

**Not covered:** a can that falls beside both beams while "can on train" is falsely lit; the hand in the upper opening (4.1). Neither is made worse by leaving early. **No unattended running at A before the hood is settled.**
"""
io.open(p,'w',encoding='utf-8',newline='\n').write(s)
