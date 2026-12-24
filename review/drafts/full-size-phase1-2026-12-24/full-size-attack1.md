# Attack 1 on "KITT full-size layout, phase 1: one system on paper"

Written 2026-12-24. Paper only. Nothing was powered, bought, posted, pushed or edited in a repository. Target: full-size-phase1-system.md (called "the doc" below). Line numbers are the doc's own unless a file is named. Section 5 attacks the host's answers of D-702 as relayed by the coordinator during this work.

Keys: [HATCH] = docs/wall-hatches.md at pr/267 (710 lines, read in full); [ST] = full-size-layout-study-2026-12-22.md; [OVAL] = test-oval-system.md; [SAF] = docs/SAFETY.md; D-nnn = decisions.md (rows read: D-206, D-215, D-267, D-400, D-440, D-441, D-451, D-481, D-506, D-509, D-510, D-518, D-524, D-532, D-535, D-540, D-554, D-574, D-580, D-582, D-633, D-652, D-670, D-683, D-685, D-690 to D-701; D-702 was not in the file when I read it). (E) = my estimate built on the doc's estimates. No length has been measured by anyone.

---

## 1. Verdict

**Not ready to show as one working system.** The doc is honest about nine open problems, and most of its arithmetic and every count I re-added is right. But four things that it presents as working do not work when the parts are put together, and none of the four is in P1 to P9:

1. The hard-wired dead section at each station cannot fit inside the siding for both directions of arrival. It needs about 0.93 m (E); the loading siding has 0.76 m clear and the unloading siding 0.46 m.
2. The two-beam "in the spot" test is true at the gap between the can car and the loco when the train arrives car first. The unloader can be told the can is in place when the train is one loco length short.
3. Nobody says what a dead hatch zone reads. By [HATCH] and the safety rules it reads unknown, which counts as occupied; by the doc's block guard an occupied section with no holder is a full stop. Both hatch zones are dead after every power-up until a person resets each hatch.
4. The coupled pair (645 with 688) fits neither unloading track in any option the doc lists, and the logic has no leg that runs through without stopping. As drawn the pair cannot get from the loading pair to the south leg. The model treats UM and US as stands for every train, so the headline "three trains never get stuck" is not shown for the roster the doc names.

Of the doc's own problems, **P1, P2 and P6 have no working way out yet, and P5 has none at the stations**; P5 at the hatches has one (section 5.3); P3's way out works for the beer trains only; P4, P7, P8 and P9 have ways out that hold on paper.

Counts: **4 BLOCKING, 12 SHOULD, 9 MINOR**, plus 3 findings on the D-702 answers (section 5).

---

## 2. BLOCKING

### B1. The station cut-out cannot fit in either siding for two-way arrival

**Case.** Loading siding, cart not at the bottom, rails of the dead part off (D-506). The doc puts the loco at the clockwise (south) end of every beer train (line 127) and says the dead part lies inside LS with the turnouts outside it (line 420), and that it "must reach past the cart's path by the pushed length (P5) on both sides" (line 424).

A loco stops on dead rails only when every pickup wheel is on them; D-506 says so in its design points: "a loco bridging the gap can feed itself from the live side". So:

- Arriving clockwise, loco first: the loco must stop before its nose reaches the cart's path. North margin = nose to last pickup about 0.19 m (E, loco 0.22 m = 0.35 m train less 0.13 m car) + stopping 0.05 m + margin 0.10 m = **0.34 m**.
- Cart's path along the track: the can lies along the track, about **0.12 m**.
- Arriving the other way, car first: the car reaches the path while the loco is still behind it. South margin = car 0.13 m + nose to last pickup 0.19 m + 0.05 m + 0.10 m = **0.47 m**.
- Dead length needed: 0.34 + 0.12 + 0.47 = **0.93 m (E)**.

Against that: LS clear length 0.76 m (line 95), US clear length 0.46 m (line 98), 0.54 m with medium turnouts (line 118). Short by 0.17 m at loading and 0.39 to 0.47 m at unloading. Stretching the dead part over the turnouts' siding legs does not help at unloading and breaks [ST 6.6] ("the two siding turnouts and their fouling points stay outside the cut-out").

**Why it blocks.** This dead section is the only hold on a train at a moving machine that does not pass through the Pi (D-506, D-510 item 1), and the doc also hangs ES1 and ES2 on it (lines 334, 335, 342). D-481 keeps locos off live laps until the train side of the unloader interlock exists.

**Sources.** Doc lines 95, 98, 127, 405, 420, 424; D-506 row; [ST 6.6] lines 708 to 714.

**Smallest fix that keeps the behaviour.** Keep one spot and both directions, but state the dead length as: whole train plus run-on plus margin on the car side, loco pickup base plus run-on plus margin on the loco side, plus the machine's path. Then either (a) the sidings grow to about 1.7 m overall at loading and at unloading (D-700 fixed "about" 1.5 m and 1.2 m, so this needs the host, and it waits for the train measurements like P3), or (b) the cut-out protects one direction of entry by hard wiring and entry from the other end is barred by a second, separately switched dead length on the approach track outside the turnout. Say which, with the lengths, before the drawing is shown.

### B2. "In the spot" is true at the coupler gap when the train arrives car first

**Case.** Line 128: two beams 8 mm apart at the loco-nose edge; in the spot = inner beam blocked and outer beam clear; "Arriving car first, the whole train passes both beams and stops when the nose uncovers the outer one."

Arriving car first the train moves north across the pair, outer (south) beam first. When the rear of the can car has cleared the outer beam and not yet the inner one, the state is inner blocked, outer clear. A coupler gap is wider than 8 mm, and a beam at deck height sees it. That is the in-spot state with the can car about one loco length (0.22 m, E) north of the machine. The same false state can come from any gap in the body line, such as between trucks at a low beam.

Line 445 lets the unloader move on "spot beams in the in-spot state read by its own board" plus a "train at spot, speed 0" from the Pi. The Pi's stop is triggered by the same beams, so both proofs agree on the wrong place. The unloader then closes on the coupler or the loco at 2.3 m. The doc gives that same outcome for a wrongly recorded facing (fault 25, line 553: "unloader may close on a loco") but treats the two-way spot itself as sound (line 163: stop spots per station, added 0).

**Sources.** Doc lines 127, 128, 163, 445, 553; +/-8 mm at [ST] line 304.

**Smallest fix.** Keep one beam pair and one spot. Add one more condition that the gap cannot meet: the spot reader must read the can car's own tag at the machine (the doc already has a reader at each spot, lines 95 and 98, and the host has now said every car gets a tag), and the unloader's board gets that proof as a hard input or checks it itself. State that the in-spot state counts only after the reader proof and only at speed 0.

### B3. A dead hatch zone has two different readings, and one of them stops the layout at every start

**Case.** [HATCH 2.6] power-up (lines 266 to 269): after every power-up, 24 V loss, e-stop or close, K4a and K4b are latched off until a person presses the reset at that hatch. So after every start, and after every master stop (the doc feeds the hatch supplies after K-M, line 249), both hatch zones are dead while district A2 is live.

- [HATCH 2.4 item 2] (line 139): "A dead district or dead cut-out section reads unknown". The safety rule: unknown counts as occupied ([SAF] lines 18 to 21).
- The doc, line 103: BD20-H1 "reads only when live". Nothing in 2.5 or 5.2 gives the hatch node the K4 state: both DCC taps of BN-H1 and BN-H2 are used as proofs of district A2 (line 367), not of the cut-out.
- The doc's block guard, line 461: "any section occupied with no holder = full stop".

So either the zone reads occupied with no holder and the whole layout is in full stop until a person has walked to both hatches (and again whenever a hatch is closed, which line 403 says leaves the loop running), or the zone reads clear on a silent detector, which breaks "unknown counts as occupied" and hides a coasting train in the opening. Line 410 ("Rails dead, route shut. Loop runs on") and the model's "wellness shut" rows depend on a third state that nobody defined.

**Sources.** Doc lines 103, 147, 148, 367, 403, 410, 461; [HATCH] lines 139, 266 to 269, 347 to 348, 360; [SAF] lines 18 to 21.

**Smallest fix.** (a) Give each hatch node the K4 rest contact (or put its second tap on the cut-out side of K4) so "dead by K4" is a reported state, never a guess. (b) Make the hatch gate a named holder: while a hatch is not proven open and reset, the gate holds H1, H2 and the stands of the wellness route, so the block guard sees a holder and the loop runs. (c) Add to the start sequence: "reset at hatch 1 and hatch 2, by a person" with its owner, or start with the wellness route shut.

### B4. The coupled pair cannot pass the unloading pair, and the model does not show that it can

**Case.** Lines 114 to 119: the pair (0.42 m, needs 0.59 m clear) "does not fit" in the unloading siding at 1.2 m, at 1.2 m with medium turnouts, or at 1.3 m. UM has the same clear length as US (lines 97, 98: 0.46 m; "Holds a lone loco only"). No train on the roster is a lone loco (line 35). Rule R1 (line 185) lets a route task take "its turnout section and its destination stand together". There is no leg LM or LS, through X-LU, UM or US, X-U, to SL taken whole. So under the doc's own rules the pair has nowhere to stop between the loading pair and SL and no leg that does not stop: it cannot go round the loop. The 32 legs of line 164 do not include one. This does not wait for the train measurements: no option on the table holds the pair.

**The model.** phase1_both_ways_model.py, lines 24 to 27, makes UM and US stands for every train. I reran it: every figure in the table of 2.6 is reproduced exactly. Then I changed one assumption in a scratch copy: beer trains may not rest in UM, the pair may not rest in UM or US, and a train may run through a barred stand only if that stand and the stand beyond are both free (a leg the doc does not have).

| Case, three trains | Doc's table | With real stand lengths and through legs added |
|---|---|---|
| As 2.3, any direction | 990 states, 0 stuck, 0 doomed | 648 states, 0 stuck, 0 doomed |
| As 2.3, all the same way, forward only | 0, 0 | 0, 0 |
| As 2.3, mixed ways, forward only | good set 762 of 990 | 450 of 648, 6 stuck, 92 doomed |
| Wellness shut, mixed ways, forward only | good set 200 of 336 | **good set empty, all 180 doomed** |
| Without the through leg | not modelled | the pair cannot leave LM or LS southward at all |

So line 35 ("for every placement and every order of moves (model, 2.6)") holds only if a through leg is added to the logic, and the "wellness shut" row for mixed directions is wrong for this roster. I also checked that each good set is one connected class (R3 at line 187 depends on it; the model never prints that count): it is one class in every non-empty case.

**Sources.** Doc lines 35, 97, 98, 114 to 119, 164, 185, 187, 191 ("a train longer than its stand" is listed as not covered, but the summary does not say the pair is such a train); model lines 24 to 37.

**Smallest fix.** Add the through leg as a named leg kind (two turnout sections, the track between, and the stand beyond, taken whole, no stop), count it in 7.3, put a stand length per train in the section list and in the model, rerun, and correct line 35 and the table. R4 must refuse mixed forward-only rosters with the wellness route shut.

---

## 3. SHOULD

### S1. No GFCI on the outlet that mains tools use
[SAF] lines 58 to 60: before power returns to the full layout, GFCI covers "the layout's mains supply and the outlet that mains tools use" (D-327 item 1, D-331, D-451). The doc's GFCI sits in front of the layout power panel only (lines 232, 308). The four K receptacles on N17 are at 2400 mm, beside the track ([ST] line 145), and the fit-out adds no GFCI receptacle (D-542). A soldering iron or vacuum plugged into one of them is the D-206 fault again, with no GFCI. Fix: one tool outlet on the load side of the layout GFCI, labelled, and the rule "mains tools plug in there only"; keep the feeder rule (D-436).

### S2. The room stop is slower and weaker than the hatch design asks, and stops are not within reach on half the loop
(a) Line 333 puts ES5 in the master loop only. The master cuts the mains side of every supply (line 332). The time from mains off to a dead output is not known even for the oval ([OVAL] U-10, line 1085). [HATCH 2.7] (lines 289 to 298) gives ES5 four direct poles in both hatches' motor loops and safety supplies, so a welded contactor or a supply's stored charge cannot defeat it. Fix: ES5 keeps the four poles of [HATCH 2.7] and also opens the master loop.
(b) D-580's note: with one person, that person is within reach of a hard-wired stop for the whole run. Line 348 admits 12 m to the nearest button and adds none. On SL, WL and NW (about 14 m, line 181) and in the lounge the only buttons are ES3 (a hatch stop, which does not stop trains elsewhere) and the master at the enclosure. A person on a stepladder at T-L or the T-W place has none. Fix: master-loop buttons at the T-W place, the T-S place and the lounge now, in the count of line 589.
(c) D-580's reading is "to confirm" and [SAF] line 81 still says two people. Line 348 states one person as the rule. Say "two until the wording change is approved".

### S3. P5's length rule leaves out the loco's pickup base, and its fix collides with P2's
Line 405: pushed can car 0.13 + 0.05 + 0.10 = 0.3 m per side. The loco is not dead until its last pickup is on dead rail, so add the pickup base, about 0.19 m (E): **0.47 m** per side for a beer train. For the pair the whole train must be inside: 0.45 + 0.05 + 0.10 = **0.60 m** per side. The doc also treats the cut-out as track where "no train stops" (line 103), so it is taken off the stand: WE is 1.6 m (line 106): 1.6 - 0.60 cut-out - 0.59 clear stand - 0.11 to the clearance point of T-E = 0.30 m spare, and P2's way out "T-E moved north onto the wellness line" (line 24) takes 0.26 m of that. Fix: see 5.3; the cut-out and the stand may share the same track, because the cut-out is live whenever the hatch is proven open.

### S4. The station link has two descriptions, and one "unknown" is in fact recorded
- Line 257: "Each Rev H board sits behind its own rated isolator (D-695)". Lines 383 and 601: one adapter and one isolator for the whole station bus. D-695's condition is a rated isolator "in the lead between the board and the Pi"; one isolator at the Pi protects the Pi but leaves the boards joined to each other through J5, which D-695 counts as functional isolation only. Line 257 also says no 0 V is shared between machines.
- Line 385 calls J5 unknown. [SAF] lines 70 to 72 record it: Rev H reaches the Pi "only through J5 (ISO7742DWR, then a USB-to-serial adapter)". That is an isolated serial link with a single partner, not a bus port. [HATCH] lines 216 and 228 show every Rev H input in use on a hatch. So the proposed bus has no other end on the board as made.
- The boards for the unloader, wall lift and fridge are "not read" (line 361), and BOS-1 has no board, supply, stop contact or address anywhere in the doc, yet it is on the bus (line 383) and takes orders (line 497).
Fix: see 5.2.

### S5. The keyboard cannot be dropped, and the release of the train has two descriptions
D-574 (PQ-306 a): at full size `TAKEN`, "which releases the next leg", is confirmed on the Pi keyboard placed within sight of the pickup. Line 385 says "the keyboard moves to a hub or is dropped". Line 447 releases the train when the unloader reports clear and closes the order on `TAKEN` or on a BOS-1 report. The pickup is in the pool table room north-east corner ([ST] line 702); from enclosure place E1 it is out of sight. Fix: keep the keyboard on a hub within sight of the pickup, state that this fixes the enclosure at E2 or needs a long keyboard lead, and state plainly which event releases the train; if it is no longer `TAKEN`, that is a change to D-574 for the owner.

### S6. The two zone nodes are left out of every sum
D-652: each beer siding gets a zone node, "about 18 W at 12 V ... on its own 12 V supply, not the D-633 turnout supplies". The doc lists them (line 360, supply "UNVERIFIED") and gives them the spot beams (line 150), then leaves them out of the power tree (lines 236 to 241), the wall load (lines 261 to 268: add about 36 W), the supply count, the CAN count (10 boxes at line 373; 12 gives 52 / 4 x 12 = 156 frames/s, 16.8 %), the node ids (1 to 10), and the parts table. P7's way out (b) depends on this node. Fix: add them everywhere or say the turnout nodes do the job and ask to amend D-652.

### S7. The unloader to wall lift hand-over has no owner, and no catch is shown under the lift paths
Step 12 (line 508): the unloader "hands it to the wall lift". Line 446: the wall lift "is not joined to the trains until fully tested (D-524)". Nothing says who proves the lift platform is at the top and empty before the unloader lets go, by wire or by message, or where the can goes in phase 1 if the lift is not joined. A 0.39 kg can dropped from 2.3 m to the 1.05 m pickup has 0.39 x 9.81 x 1.25 = 4.8 J, at the place where a hand waits. [ST] L22 (line 218): "stations that lift a can have a catch below the lift path"; the doc names a catch tray only under the track (lines 544, 578). I did not read the unloader's own design (#173), so the interlock may exist there; the doc must name it. Fix: one row in 6.3 for the hand-over proof and its owner, and the L22 catch under the elevator, unloader and lift paths in section 10.

### S8. The beer run is traced one way only
7.5 traces clockwise. Line 512: "a beer run always passes the east leg southbound". For a train running the other way the run is: SL to UM or US (empty), X-LU, LS (load), then back south through X-LU to US (unload), then north again through X-LU and LM to NE. That is three passes of X-LU and two changes of direction, with followers waiting on SL and WL. The model allows it (any direction, 0 stuck), but there is no step table, no owner for the "which way round" choice, and no word on whether a train may pass the unloader's spot unloaded and come back. D-701 asks for stop points and interlocks for both directions at stations. Fix: a second trace in 7.5, and the planner row in 7.2 owns the choice.

### S9. Protective earth and what stays live are not stated
Line 257 says every output floats and stops there. Not stated: earth for the metal panel that holds mains contactors K-M, the GFCI and about 16 supplies; whether a metal shelf, hangers and catch tray are bonded or left floating; the fridge cabinet, which is earthed through its own circuit (line 252) while the dispenser inside it is a floating 24 V domain on the layout. After the master stop the fridge compressor's 120 V is still live inside a machine a person may reach into; the stop table (line 332) does not list it under "stays alive". The 12 V node supplies and their servo rails also stay live after the master (line 238), so points can still move under a hand. Fix: one earthing paragraph in 3.1, and add both items to the "stays alive" column.

### S10. "Every fault is seen" is contradicted by section 8
Line 37: "Every single fault in section 8 ends in a stopped train or a stopped machine, and is seen." Section 8 itself: fault 16 "weak", fault 17 "found only by the check before a session", fault 18 "roster rule only" (a keep-alive loco into a closed hatch at 2.3 m; [HATCH] line 592 leaves that choice to the owner, the doc decides it by rule at line 405), fault 20 "only by test", and line 556 lists three things no part can see. Fix: reword line 37 to "except faults 16, 17, 18 and 20", and move the keep-alive choice to 12.1.

### S11. What would be torn out when later phases are added
Line 39 says later phases "add sections, nodes and a district" without changing a rule. By the doc's own text these would be rebuilt:
- **Booster placement.** RailSync must stay under 0.5 m (line 287), so every booster lives in the enclosure, and the bus to the far end is 41 m: 2.04 V at 3 A in 14 AWG (line 300), twice the doc's own 1 V rule. Either the bus is replaced by heavier wire or a new RailSync link is designed. D-582 says no new boards now, so only three outputs exist.
- **12 V node feeds.** Past 25 m the supplies move out to the track and need mains at 2.3 m (line 312). The five supplies in the enclosure and their 110 m of pair are then partly scrap.
- **T-W and T-S.** Line 110 says a later turnout "needs no new box". It needs the track lifted and re-gapped for a new turnout section with its own BD20 (BN-TW has one spare input, BN-TS none, lines 145 and 146), a third head, a third beam, the frog relays that the boundary box was built without (line 359), and a reader. With the west leg "just west of W2" both later junctions land on WL, the single line (line 218).
- **A1 on the 2 A output.** Line 283 already says it would be better on the 3 A output; moving it later means re-terminating two buses and moving the turnout-command source.
- **The wall circuit.** 9.2 A of 12 A on N17 with three other receptacles on it (line 270); [ST] line 753 advises splitting N17. A later split rebuilds the panel.
- **Flags and the Pi's table.** The scheme at 139 flags per 6 blocks is already over the limit at phase 1 (P6).
Fix: build phase 1 with the bus sized for 41 m, a spare conduit for mains to the far side, full turnout boxes at T-W and T-S, and the panel laid out for two circuits. List these as phase 1 costs.

### S12. Diagrams asked for by D-683 are not here
D-683 reading (3): "every proposed system has its own whole-system power and data diagrams". The doc has one track sketch and one power tree in text. There is no data diagram (Pi, isolators, command station, node bus, station bus, stop loop), which is where P1 and S4 would have shown at once. The host has also asked for a map of every path a train can take; the model's edge list (16 edges, lines 24 to 27) is that map in text form, to be drawn with the through legs of B4 added. Fix: one power diagram, one data diagram, one path map, each link labelled with voltage, cable, length and owner, taken from table 11.1.

---

## 4. MINOR

- **M1.** Lines 96 and 131: LD-S and UL-N are toe to toe, not "heel to heel" (LD-S joins going south, UL-N splits going south). Lengths are unchanged.
- **M2.** Line 186: "a table of at most 1320 rows". R4 (line 188) allows five trains: 55,440 states as drawn, 95,040 with the north siding (my rerun).
- **M3.** Line 30: "about 14 switch-mode supplies". The tree has 2 track + 5 node + Pi + stop loop + hut 0 + 6 station = 16, and 18 with the zone nodes. It matters for the leakage sum of P8.
- **M4.** D-690: the central control system is named RONALD in the stakeholder report and new documents. The doc never uses it.
- **M5.** Heads TE-F and LDN-F face each other inside X-EL, and LDS-F and ULN-F inside X-LU, where no train ever stops (line 80). Four heads and 24 lamps show aspects nobody can obey, and each proceed aspect costs rail time (line 489). The "Signals into it" column for LM and LS names heads that face away from an entering train.
- **M6.** Line 283, R5: 70 % of 2.0 A is 1.4 A. The pair at an assumed 0.5 A per loco is 1.0 A, so in A1 (all of loading and unloading) nothing else may move while the pair moves. Line 280 says three trains can be inside at once; inside, yes, moving, no.
- **M7.** P2's arithmetic: medium turnouts save 4 x 39 mm = 0.16 m of the 0.36 m; that alone leaves 0.20 m short. Both ways out together leave 0.06 m spare, and P3's option (a) (1.3 m) takes 0.10 m of it back. The doc lists them as alternatives.
- **M8.** D-582 left the place of the 12 V supplies to wait for the report (PQ-406). C10 (line 645) settles it in the enclosure; mark it as a proposal.
- **M9.** Line 5 says the sources were read as digests. Line 385 (J5) and line 30 (supply count) are two places where the digest was wrong or thin; a stakeholder copy should say which sections were re-read at source.

---

## 5. The host's answers (D-702), attacked

### 5.1 Staged two-way running: holds, with three things to write down
My rerun: all trains the same way, forward only, gives 0 stuck and 0 doomed in every case, also with real stand lengths and the through leg (B4). Opening reverse one loco at a time is safe in the model: two trains free, one forward only, 0 doomed in every case.
- **A train put on the wrong way round.** The facing check works "at the first move" (line 472), so the first move is already against the flow. With one train wrong and all forward only, the base case has 10 stuck and 110 doomed states; with the wellness route shut and real stand lengths the good set is empty. Nothing can be turned (D-699), so the only cure is a person lifting a train at 2.3 m. Fix: the facing proof is a person's recorded check before power, plus the reader check on a first leg that is safe in either sense (the Pi offers it only with the next stand free both ways).
- **The pair on day one** must be elephant style, both units facing clockwise: a back to back pair needs one unit in reverse (D-693).
- **Beer runs on day one** are clockwise only (S8). Say so.

### 5.2 Station bus on Cat5e: the cable is fine, the ends are the problem
Cat5e is more than enough for 6 to 12 m at this speed. What is not settled:
- **The board end.** Rev H's link is an isolated serial pair for one partner (S4). A bus needs a small bridge at every station (serial on the board side, bus on the other, rated isolation), 7 or more new parts with their own supply. Without it the "bus" is seven point to point leads.
- **Isolation.** Decide it once: a rated barrier at each station (then line 257 is true) or one at the Pi (then it is not, and D-695's reading needs the host's word).
- **Two identical Cat5e chains.** The node bus is listen-only by decision (D-400). The station bus is one the Pi sends on. Line 383 separates them by "different colour and keyed plugs"; an RJ45 plug fits any RJ45 socket. A cross-plug puts Pi commands on the node bus. And an RJ45 near an office invites a patch into a network port, some of which put about 48 V on the pairs. Fix: a different connector family for the station bus, or a different pin-out and bit rate so a cross-plug is a dead bus, and a label on both.
- **Spare pairs.** No stop contact and no power on the spare pairs: the doc's rule (line 346, shared raceway, no shared conductor) must be kept for this cable too.
- **BOS-1, fridge, unloader, wall lift** have no defined end on this bus yet (S4).

### 5.3 Beams in front of the hatches: where the beam stands and how long the dead section is

**Do tags and resistor wheelsets help?** For the hard-wired stop, no: a resistor wheelset draws nothing on dead rail and a tag is read by the Pi's side. They do help the detector see a pushed car on live rail and they give the tail proof that CLOSE needs ([HATCH] line 600).

**Geometry, each side of each hatch.** Let L = longest train, r = run-on after power is cut, t = relay drop time, v = speed, m = margin, D = distance from the beam to the hatch face.
- The head breaks the beam at D. The rails must be dead under every pickup at that moment, and the last pickup can be a full train length behind the head (loco pushing). So the dead section reaches back **L** behind the beam.
- The head must stop before the hatch: **D = v x t + r + m**.
- Dead section per side = **D + L**.

| Case (E) | v | r | D = v x 0.03 s + r + 0.10 m | Dead section, pair L = 0.45 m | Dead section, beer train L = 0.35 m |
|---|---|---|---|---|---|
| Slow, no keep-alive | 0.103 m/s | 0.05 m | 0.15 m | **0.60 m** | 0.50 m |
| Faster, no keep-alive (speed and run-on assumed) | 0.30 m/s | 0.15 m | 0.26 m | 0.71 m | 0.61 m |
| Slow, keep-alive of 3 s (assumed) | 0.103 m/s | 0.31 m | 0.41 m | 0.86 m | 0.76 m |
| Faster, keep-alive of 3 s | 0.30 m/s | 0.90 m | 1.01 m | 1.46 m | 1.36 m |

No run-on, keep-alive time or speed above Slow has been measured. A keep-alive with no time limit has no finite answer; such a loco stays barred or has its run-on time set and measured.

**Four findings on the beam proposal.**
1. **The beam does not shorten anything.** A section that is simply dead whenever the hatch is not proven open (the K4 of [HATCH]) needs L + r + m = 0.45 + 0.05 + 0.10 = 0.60 m for a pushed train: the same length as the beam version. The length was the fix; the doc's 0.3 m was short (S3).
2. **The beam adds one dangerous fault that K4 does not have.** A lost supply or cable reads as broken, as proposed. A receiver that reads "light seen" when it should not (stray infrared, sunlight through the opening, a shorted output) leaves the rails live with the hatch shut. So the beam must not replace "dead unless open". Use both: K4 as [HATCH] has it over the whole D + L section, and the beam as the second channel and as the tail proof for CLOSE, tested at every close by switching its emitter off and requiring "broken".
3. **A beam cut must latch.** If the rails come back when the beam clears, a train stopped with a coupler gap in the beam is powered again, moves, breaks the beam again, and walks into the hatch in steps. The cut holds until a person resets or the hatch is proven open, like K4.
4. **The dead section and the stand can share track.** The section is dead only while the hatch is not proven open, and by line 403 the wellness route is emptied first. So it does not have to be taken off WE, WR or WLo as the doc does (line 103). Only the stand's stop point must keep the head D clear of the hatch.

**Is the space between hatch 2 and T-E enough?** WE is 1.6 m (E, line 106).
- As a cut-out: 0.60 m (Slow, no keep-alive) to 0.86 m (Slow, 3 s keep-alive) fits in 1.6 m, and in 1.34 m if T-E moves north (P2). 1.46 m (faster, keep-alive) fits only in 1.6 m, with 0.14 m spare, and not if T-E moves.
- As a stand on the same track: D 0.15 m + 0.59 m clear for the pair + 0.11 m to the clearance point of T-E = 0.85 m of 1.6 m. Fits, 0.75 m spare; 0.49 m spare if T-E moves.
- So **yes on estimates, at Slow, with no keep-alive or a short measured one**, and only if the cut-out and the stand share the track. If they are kept apart as in the doc: 0.60 + 0.59 + 0.11 = 1.30 m, 0.30 m spare, 0.04 m if T-E moves.
- The other three approach sections (WLo 6.4 m, both ends of WR 6.0 m) have room in every case of the table.

**To add to the doc.** A speed limit of Slow on all four approach sections, enforced by the heads and by R2; the beam at D from the hatch face on each side; the dead section D + L on each side; both measured on the oval in test S2 of [HATCH] with a pushed car, each loco, and the pair.

### 5.4 Unloading siding length
Left for the train measurements, as asked. B4 does not wait for them: the pair fits in no option, so the through leg is needed whatever the tape says.

---

## 6. The doc's own P1 to P9: does each way out work?

| # | Way out offered | Does it work on paper? |
|---|---|---|
| P1 | Second "station bus" | **No, not yet.** The board's only link is an isolated serial pair (S4, 5.2). Needs a bridge per station or the USB fall-back; isolation is described two ways. |
| P2 | Medium turnouts, or T-E moved north, or more room | **No, on estimates.** Either one alone is still short (M7); both together leave 0.06 m and collide with P3 (a). Only a tape measure can close it. |
| P3 | 1.3 m, or medium turnouts at 1.2 m | **Partly; waits for measurements.** Beer trains fit with 0.02 m spare on unmeasured lengths. The pair never fits (B4). |
| P4 | Day one all trains one way, forward | **Yes** (5.1). D-701 is not delivered on day one and the doc says so. |
| P5 | Longer cut-out sections | **Yes at the hatches** with the lengths of 5.3. **No at the stations** (B1). |
| P6 | Compact flag scheme, about 100 flags | **Not shown.** Line 485 says it is "not designed and not checked". The serial load has no figure for the new scheme. |
| P7 | Creep at 15 mm/s, or a node-driven local relay | **Yes on paper.** 0.25 s x 15 mm/s = 3.75 mm. The window is the 8 mm between the beams, one-sided, and braking distance is not in the sum. Way (b) lets a node cut track power, which needs the same ruling as D-257 and D-506, and the stored-speed rule of D-441 on re-power. Neither helps B2. |
| P8 | Class II supplies, measure, split | **Yes.** Count 16 to 18 supplies, not 14. |
| P9 | Prove on the oval first | **Yes**, as a list. The oval has no hatch, no station bus and no siding of these lengths; items 7 and 9 of section 9 are stand-ins. |

Softened: line 37 (S10); the keep-alive choice (S10); the keyboard (S5); the one-person rule (S2 c). I found no other required behaviour dropped without a mention.

---

## 7. What I checked and found right

- **Model.** Reran phase1_both_ways_model.py unchanged: every figure in the table of 2.6 matches (990, 720, 720, 336, 210, 1320 states; 10, 8, 12, 10 stuck; good sets 762, 580, 430, 200, empty, 1158; four and five trains 0 stuck, 0 doomed). Each non-empty good set is a single connected class. The code does what its header says; its limit is the stand list (B4).
- **Section arithmetic.** 17 sections, 17 detectors on 20 inputs, 24 readers on 30 ports, 26 heads, 96 lamps: all re-added and correct. Loop sum 21.8 m is correct from the table. Siding clear lengths (S - 0.74 m; 0.46, 0.54, 0.56, 0.76) and the "longest train" column are correct.
- **Voltage drop.** All 16 cells of the table in 3.4 are correct to two places. Phase 1 passes the 1 V rule in 14 AWG at 18 m and 3 A (0.90 V) and 20 m and 2 A (0.66 V). The short test has wide margin: 20 m of 14 AWG is 0.33 ohm against 3.75 ohm allowed, so the district trip (2 A or 3 A, 5 to 100 ms) acts well before the wire limits the current.
- **Supply sums.** 3.4 A and 4.15 A of 5 A; wall load 1099 W = 9.2 A (before S6).
- **Stops.** Positions ES1 to ES5 match [ST 6.6]. No stop passes through the Pi. The track power stop is on the mains side of the two 15 V supplies as [OVAL] line 28 has it, and a magnetic paddle switch after K-M will not restore track power by itself when K-M closes again. Station stops that also kill the spot's rails go beyond D-509 and the doc says so.
- **Decisions.** The doc's use of D-440 (three districts and a programming track), D-441, D-451, D-506, D-509, D-518, D-535, D-540, D-554, D-670, D-693, D-697 to D-701 matches the rows. D-699 is correctly marked not final. D-700 and D-698 item 3 are correctly set against each other (C11).
- **Hatch facts.** 117.5 mm wall, K4a and K4b on both sides, person's reset after every close, spring open, 24 V 3 A limit, no propelling, keep-alive locos: all as [HATCH] has them. The doc's rule that hatches stand open during runs and that closing is a person's act agrees with [HATCH] line 360.
- **USB sockets.** The oval uses four (command station, CAN adapter, hut 0, keyboard; [OVAL] lines 388 to 391), as the doc says.
- **CAN.** 52 frames/s for 4 nodes scaled to 10 gives 14 %; the line-not-ring warning is right.

## 8. What I did not check

The multi-train draft, dispatch-design.md, the unloader and wall lift designs (#173), the Rev H board files, the fridge and elevator fit on the room side (C13), any maker's data sheet, and any site length. docs/full-size-layout.md and docs/beer-delivery-runs.md were searched for the points above, not read in full. The D-702 row itself was not in decisions.md when I read it; section 5 works from the coordinator's relay of it. All lengths in B1, S3, M7 and 5.3 are estimates built on the doc's estimates; the relay time of 0.03 s, the faster speed of 0.30 m/s and the 3 s keep-alive are my assumptions, marked in the table.
