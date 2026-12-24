> DRAFT 2, answers the first attack; not attacked again yet (D-683, D-698 to D-706). All sizes are estimates. Do not build, buy or quote from it.

# KITT full-size layout, phase 1: one system on paper (draft 2)

Written 2026-12-24 for the coordinator, for the stakeholder meeting (D-683, D-685). Paper only. Nothing was bought, built, wired, powered, posted or edited in a repository (D-215, D-451). Draft 1 is kept as full-size-phase1-system-draft1.md. The central control system (the Pi and its programs) is called **RONALD** (D-690).

**Draft 2** answers every finding of full-size-attack1.md (4 blocking, 12 should, 9 minor, and its section 5) in the design; section 13 says where. It uses the sizes read from the host's drawings (full-size-plan-sizes-2026-12-24.md, each about +/- 5 cm, "do not scale"), D-700 to D-706 as relayed by the coordinator, and the DCC-EX source check (multi-train-firmware-check.md). Loading and unloading are not final (D-704, D-706): sections 2.3 to 2.7 and 6 to 11 are written for both stations on the east wall as drawn (place D); section 2.10 compares the four places and recommends a pair.

**Not done in this draft, stated first:**
- The route of the train path map (D-706, train-paths/index.html) was NOT read. My lengths come from the study's coordinates and the sizes note. They must be checked against the map's path data.
- D-703 (long trains), D-704 (wye) and D-706 (four station places) arrived late. They are answered in 2.8, 2.9 and 2.10 by estimates and one quick model. The section table, node table, link list and beer run were not redone for the recommended station pair.
- The long north siding of the expansion (D-705) is not analysed.

**How to read it.** (E) = estimated, by me or by the sizes note; nobody has measured the site or a train. UNVERIFIED = nobody read it from the maker or measured it. Keys: [OVAL n] test-oval-system.md; [MT n] multi-train-logic-draft1.md; [FW n] multi-train-firmware-check.md; [ST n] the layout study of 2026-12-22; [SZ n] the sizes note; [BR n] docs/beer-delivery-runs.md; [DD n] docs/dispatch-design.md; [SAF] docs/SAFETY.md; [HATCH n] docs/wall-hatches.md on PR #267; [A1 x] attack 1; D-nnn decisions.md.

**What I read myself and what I did not.** Read by me in full: attack 1, the sizes note, items 1 to 10 and the limits table of the firmware check, the first 120 lines of the oval definition. Everything else reached me as digests with section numbers made by four helper agents. Two digest errors were found by the attack (the Rev H link J5, the supply count) and are corrected here. A stakeholder copy should treat every figure keyed [OVAL], [MT], [ST], [HATCH], [BR], [DD] as "as digested".

---

## 1. Summary

### 1.1 The answer

Phase 1 is defined here as one system: 11 stands, 6 turnout sections, 2 hatch zones, 3 districts on the two boards on order, 10 turnout-type node boxes and 2 zone nodes on one listen-only CAN bus, a separate station bus on Cat5e, one layout power panel with GFCI, a master stop loop and nine stop buttons, and the multi-train rules extended to two-way running with through legs.

It is still paper, and it does not yet work as a whole. What is open is below. Nothing was closed by dropping a required behaviour.

### 1.2 Still open (most serious first)

| # | Open | State after draft 2 | Who or what closes it |
|---|---|---|---|
| O1 | **Where the stations go.** Four places are on the table (D-706). On the east wall (D) twelve units stand where both machines go [SZ], and a duct band crosses the unloading end. 2.10 recommends loading at D and unloading at C (outside the kitchen wall), with both at D as the fall-back. | Compared, a pair recommended. The rest of this file still describes both at D. | Host. Then one pass over sections 2, 3, 5, 10, 11. |
| O2 | **Long trains (D-703): FREIGHT-01 about 4.0 m, PASS-01 about 5.0 m.** Phase 1 was laid out for 0.45 m trains. A 5 m train can rest in three places only. It cannot be pushed, cannot pass hatch 2 northbound under hard-wired protection, cuts both stations off while it passes, and with the wellness route shut it cuts the loop for every other train. Curves, couplers and current are unchecked. | What phase 1 can and cannot do is listed plainly (2.9). Not designed further. | Decision 8; floor and bench tests. |
| O3 | **Station dead section, both ways.** It needs about 0.93 m (E). With both stations at D it fits a 1.5 m siding only if the dead rails run out to the frog gaps, which the study forbids [ST 6.6]; strictly it needs 1.67 m each, 3.34 m against 3.1 m (2.4). With one station at D and one at C both fit strictly (2.10). | A design that fits is given for each case, with its formula. Waits for the train measurements. | Decision 3; measurements M1, M2. |
| O4 | **The station bus has no end on any board yet.** The Rev H board's only link is an isolated serial pair for one partner [SAF]. A bridge at each station is specified (5.4) but no part is chosen, the board firmware needs an address, and the unloader, wall lift, fridge and BOS-1 controllers were not read by anyone for this file. | Specified to the connector and pin. Not designed to the part. | Bench check with one Rev H board. |
| O5 | **The command station's script size and flag space.** Sized here (7.3): phase 1 fits at 181 of 256 flags and about 20,000 of 32,768 bytes (E), about 28,500 with long-train legs. The 14-turnout build-out does not fit either limit (about 290 flags, about 40,000 bytes, E). | Phase 1 fits on paper. No listing exists. The build-out needs a different scheme or a second command station. | Generator and a dummy build on the oval. |
| O6 | **The wye of the expansion (D-704)** brings back a reversing section and lets trains be turned. Then "one spot, one facing" at the stations no longer holds by itself, and a reversing leg must be longer than the longest train with metal wheels, about 5.2 m (E), which a wye leg beside the kitchen will not be (2.8). | Phase 1's allowance is given (2.8). The wye is not designed. | Expansion design. |
| O7 | **The can's hand-over from unloader to wall lift.** The wall lift is not joined to the trains until fully tested (D-524). Without it the can ends at 2.3 m. The unloader's own design was not read. | An interlock row with an owner is given (6.3). The mechanism is not mine to design. | Owner of the unloader design. |
| O8 | **Stop accuracy +/-8 mm** at the unloader against about 250 ms through RONALD [MT O3]. | Two ways out on paper (6.3). Braking distance unmeasured. | Oval test. |
| O9 | **GFCI leakage** of 18 supplies on one device. | Way out on paper (3.5). | Bench measurement. |
| O10 | **Heights:** hatch headroom 216 or 316 mm; rail at 2.30 m against stations drawn for 2.40 m (D-523); the elevator's height above the rail against a beam or duct (2.10); locker height against the rail. | Unchanged. | Measurements M4, M6, M7. |
| O11 | **The motion logic is an unattacked draft** with 11 open problems of its own [MT] and ten source findings [FW]; 51 oval facts are UNVERIFIED [OVAL 13]. | Unchanged. | The oval. |
| O12 | **D-699 waits for the other owner.** The one-person rule (D-580) waits for its wording. | This file uses D-699 and **two people** until D-580's wording is approved [SAF]. | Owners. |

Closed on estimates by the new sizes: draft 1's P2 (east leg too short). It now has 3.1 m (E).

### 1.3 What works as a whole, once those close

- Three short trains (BEER-01: 6313 and can car; BEER-02: 3176 and can car; 645 with 688) never share a section and never get stuck: for every placement and every order of moves when all run the same way; and in either direction once reverse is approved. This rests on the model with a stand list per train and through legs (2.6). It does NOT hold for forward-only trains facing opposite ways with the wellness route shut; RONALD refuses that roster.
- With FREIGHT-01 or PASS-01 added the model still finds no stuck state while the wellness route is open, but much less is possible (2.9).
- A beer run is traced across every part in both senses (7.5).
- Every single fault in section 8 ends in a stopped train or a stopped machine and is seen, **except faults 16, 17, 18 and 20**, which are found only by a check before the session or by a roster rule, and three things no part can see (end of section 8).
- No stop passes through RONALD (section 4).

### 1.4 What the real sizes changed

| | Draft 1 | Draft 2 [SZ] |
|---|---|---|
| West leg | kitchen side of W2, in doubt | **just west of W2**, now the plan (D-706). The inner one fails: cupboard doors reach the shelf. One wall crossing, through the upper cupboard row. Beam at grid 6 above: about 316 mm rail to beam |
| South leg | about 0.7 m from the corridor wall | about **1.1 m** (open locker doors) |
| Loop | 21.8 m (E) | about **23.3 m (76 ft)** (E): north and south legs 8.35 m each, east and west 3.3 m each, by coordinates |
| East leg below T-E | 2.6 m, 0.36 m short | **3.1 m**; the wellness line runs straight on south into the east leg and the north straight joins it by T-E's curved leg |
| Hatch 2 to T-E (stand WE) | 1.6 m | about **1.0 m** (E) |
| Stations | free wall | 12 units in the way at D; four candidate places (2.10) |

### 1.5 The range it holds for

| Quantity | Phase 1 | Holds to | What breaks first |
|---|---|---|---|
| Loop and wellness route | 23 m + 14 m | 30 m of bus per district in 14 AWG (1 V at 2 A) | voltage drop, then the three outputs owned |
| Trains | 3 short (4 locos) | 5 short by the track model; 3 by aspect rail time and by district current | aspect refresh on the rails (7.4) |
| Train length L | 0.4 m to 5.0 m (D-703) | at stations and WE: 0.59 m. On NE and WL: 3.7 to 3.8 m. On NW: 4.0 m. Lounge leg and wellness room: 5.5 to 6.1 m. SL: 7.9 m | resting places, then hatch 2 for a pushed train, then pushing at all (2.9) |
| Sections / turnouts / heads / train slots | 19 / 8 / 24 / 5 | 256 flags: 3S + 3T + H + 10N + 26 (7.3) | flags, at about 33 sections |
| Legs | 40, plus about 12 long-train legs | about 70 at 140 opcodes a leg (E) | the 32,768-byte limit [FW 1] |
| Nodes on CAN | 12 | about 30 | bus load |
| CAN cable | 45 m (E) | 180 m for 20 nodes [ST 6.7] | not close |
| 12 V node feed | 20 m (E) | 25 m in 16 AWG | supplies must move out |
| Station bus | 25 m (E), 7 stations | 32 unit loads, hundreds of metres at 19,200 baud (standard RS-485 figures, UNVERIFIED for the part) | not close |

---

## 2. Track sections and signals

### 2.1 The route

"Clockwise": north straight eastbound, east leg southbound, south leg westbound, west leg northbound; on the wellness route from T-L to T-E. Every section may be run either way (D-701). Station places A, B, C, D are those of D-706.

```
       T-W                  T-L                  (A)   (hatch 1)
   +---o-------- NW ---------o--------- NE -----+   WLo ...[H1]... WR
   |  (later: north straight  \_________________|______ lounge       |  wellness room
   |   goes on west; wye)      wellness route   |                (B) |
   WL  west leg, just                           |                  [H2]
   |   west of wall W2                         T-E <------ WE -------+
  (C)  (T-Y place for the                   [X-EL]   (wellness line runs straight on)
   |    later wye)                         LM  |  LS   loading: fridge, elevator      (D)
   |                                        [X-LU]
   |                                       UM  |  US   unloading: unloader, wall lift, BOS-1
   |                                         [X-U]
   +---o--------------- SL ---------------------+
       T-S   south leg, 1.1 m from the corridor wall
```

### 2.2 Where trains wait

A stand must hold a train clear of its turnouts [MT 4.4]: clear length = beam offset a + beam offset a + train L + 60 mm, a = 55 mm, so L + 0.17 m. Each turnout, or pair of turnouts toe to toe, is its own section where no train stops (the draft's plan C, the only one that ran every mix [arc_stand_model.py]).

Turnout: Peco SL-E88/E89 [ST L13], T = 258 mm, 12 degrees (UNVERIFIED, from memory). Beyond the turnout a siding needs k = 0.11 m (E) more before the tracks are clear of each other. The frog gap lies about g = 0.21 m (E) inside the clearance point.

### 2.3 Section table (both stations at D)

Lengths (E). Districts: ST = stations (command station, 3.0 A), LP = loop (booster A, 2.0 A), WL = wellness (booster B, 2.0 A); see 3.3. One BD20 per section on its red feeder (D-213). Readers are PN532 (D-446), one at each end of a stand (D-409). The last column names the head a train meets when it LEAVES the section in each direction; a head stands at the entry of every turnout section and hatch zone.

| Section | Kind | Length (E) | Purpose | Detector | Readers | Heads met on leaving (clockwise / other way) | District |
|---|---|---|---|---|---|---|---|
| X-W | turnout section (T-W, locked for the loop in phase 1) | 0.26 m | Later: north straight goes on west | BD20 | 0 | n/a | LP |
| NW | stand | 4.2 m | North straight, T-W to T-L | BD20 | 2 | TL-F / TW-M | LP |
| X-L | turnout section (T-L, toe west, D-699) | 0.26 m | Main or wellness | BD20 | 0 | n/a | LP |
| NE | stand | 3.9 m | North straight east end and the curve into T-E | BD20 | 2 | TE-S / TL-M | ST |
| X-EL | turnout section (T-E and LD-N, toe to toe) | 0.52 m | Joins NE and WE to the loading pair | BD20 | 0 | n/a | ST |
| LM | stand, main | S_L - 0.74 m clear | Through track beside loading | BD20 | 2 | LDS-M / LDN-M | ST |
| LS | stand, siding, station | S_L - 0.74 m clear | Loading spot; dead section (2.4, 6.2) | BD20, spot beams, spot reader | 2 + 1 | LDS-S / LDN-S | ST |
| X-LU | turnout section (LD-S and UL-N, toe to toe) | 0.52 m | Joins the two pairs | BD20 | 0 | n/a | ST |
| UM | stand, main | S_U - 0.74 m clear | Through track beside unloading | BD20 | 2 | ULS-M / ULN-M | ST |
| US | stand, siding, station | S_U - 0.74 m clear | Unloading spot; dead section (6.3) | BD20, spot beams, spot reader | 2 + 1 | ULS-S / ULN-S | ST |
| X-U | turnout section (UL-S) | 0.26 m | Joins the unloading pair to the south leg | BD20 | 0 | n/a | ST |
| SL | stand | 8.1 m | South-east corner and south leg | BD20 | 2 | TS-F / ULS-F | LP |
| X-S | turnout section (T-S, locked for the loop in phase 1) | 0.26 m | Later: south leg goes on west through W2 | BD20 | 0 | n/a | LP |
| WL | stand | 4.0 m | West leg and its two corners. Place C; place for the wye's turnout (2.8) | BD20 | 2 | TW-F / TS-M | LP |
| WLo | stand | 6.4 m | Lounge leg, T-L to hatch 1. Place A | BD20 | 2 | H1-W / TL-S | WL |
| H1 | hatch zone | D + L each side of the wall (6.1); shares track with WLo and WR | No train stops. Dead unless hatch proven open | BD20, 2 beams, K4 state | 0 | n/a | WL through K4 and KB |
| WR | stand | 6.0 m | Wellness room. Place B | BD20 | 2 | H2-N / H1-E | WL |
| H2 | hatch zone | as H1; shares track with WR and WE | as H1 | BD20, 2 beams, K4 state | 0 | n/a | WL through K4 and KB |
| WE | stand | 1.0 m | Hatch 2 to T-E | BD20 | 2 | TE-M / H2-S | WL |

Totals: 11 stands, 6 turnout sections, 2 hatch zones = 19 detected sections, 19 BD20, 24 readers, 8 turnouts laid (T-W and T-S locked), which is the study's "8 in all" [ST 6.3c].

WE at 1.0 m (E) holds the pair: stop point D = 0.15 m from the hatch face, 0.59 m clear, 0.11 m to T-E's clearance point = 0.85 m [A1 5.3]. Spare 0.15 m on estimates.

### 2.4 The sidings: formulas, and what a siding holds

The unloading length waits for the host's train measurements (D-702). So both lengths are formulas. Symbols: L train; c can car; b loco nose to its last pickup wheel; P the machine's path along the track; r run-on after power is cut; m margin; T, k, g as in 2.2.

**F1, to stand clear:** S >= L + 2a + 0.06 + 2(T + k) = **L + 0.91 m** (large turnouts), L + 0.83 m (medium, T = 219 mm, UNVERIFIED).

**F2, the dead section for both directions of arrival** [A1 B1]: a loco is dead only when all its pickups are on dead rail. Loco at the clockwise end, car behind (point 3 below).
- Loco arrives first: it must stop before its nose reaches the machine's path: b + r + m on the car side.
- Car arrives first: the car reaches the path while the loco is still outside: c + b + r + m on the loco side.
- **Ld = P + c + 2(b + r + m).**
- Dead rails kept between the clearance points [ST 6.6]: S >= Ld + 2(T + k) = Ld + 0.74 m.
- Dead rails run out to the frog gaps: S >= Ld + 2(T + k - g) = **Ld + 0.32 m**.

With the estimates (c 0.13, b 0.19, P 0.12, r 0.05, m 0.10; L 0.35 beer train, 0.42 pair): Ld = 0.93 m.

| Requirement | Siding length needed (E) |
|---|---|
| Beer train stands clear (F1) | 1.26 m |
| Pair stands clear (F1) | 1.33 m |
| Dead section, between clearance points (F2) | 1.67 m |
| Dead section, out to the frog gaps (F2) | 1.25 m |
| Available below T-E at D [SZ] | 3.1 m |

| Plan with both stations at D | Loading | Unloading | Sum | Verdict (E) |
|---|---|---|---|---|
| D-700 as said | 1.5 m | 1.2 m | 2.7 m | Unloading fails F1 for every train and F2 both ways |
| Strict dead sections | 1.67 m | 1.67 m | 3.34 m | 0.24 m too long; 0.08 m too long with medium turnouts |
| Both at D, proposed | 1.5 m | 1.5 m | 3.0 m | Fits with 0.1 m spare. Every short train stands clear on LM, LS, UM, US. Dead section 0.93 m fits only if it runs to the frog gaps (available 1.18 m) |
| One station at D, the other elsewhere (2.10) | 1.67 m | n/a | 1.67 m | Fits strictly with 1.4 m spare |

Running dead rails to the frog gaps breaks the study's rule that fouling points stay outside the cut-out. What that costs: a train caught by dead rails at the very edge stands foul of the main until a person acts. No collision follows, because the route task still holds that turnout section [MT 3.3]; the main is blocked, not unprotected. It needs the owner's yes (decision 3).

What the length does to a beer train's stop:

1. Entry is through a curved turnout leg, so the approach is at Slow or less [MT 2.2].
2. With 0.76 m clear the train has 0.24 m of slack; the spot sits in the middle.
3. **One spot, one facing.** With D-699 no train can be turned in phase 1. Every beer train is put on with the loco at the clockwise end and the can car behind (D-693). The can car then stands at the same place at each machine whichever way the train arrived.
4. **The facing proof** [A1 5.1]: a person records each train's facing before power. RONALD then offers a first leg only where the next stand is free in both senses, and checks the order of the two tag reads on that leg against the record. A train found the wrong way round is lifted by a person; nothing else can turn it in phase 1.
5. **"In the spot" has three parts, in this order** [A1 B2]: (i) the spot reader, which sits under the can car's place at the machine, reads the can car's own tag (every car has one, D-702); (ii) the beam pair at the loco-nose edge shows inner blocked, outer clear; (iii) speed 0 for 0.5 s. The coupler gap can make (ii) true a loco length early, but then the can car is about 0.22 m from the reader and (i) is false. The reader's read range must be under about 30 mm along the track (UNVERIFIED; oval test).
6. Once trains can be turned (D-554's alternative now, or the wye later, 2.8), each station needs both footprints: clear length L + (L - c) + 0.17 m, about 0.74 m (E), which a 1.5 m siding just holds, and two spot beam pairs.

### 2.5 Place D: the stations and the twelve units on the east wall

Positions along the east wall, measured south from the wellness room wall (E, from [SZ] and 2.4):

| Thing | From | To |
|---|---|---|
| Hatch 2 and stand WE | 0 | 1.0 m |
| T-E | 1.0 m | 1.25 m |
| Loading siding (1.5 m) | 1.25 m | 2.75 m |
| Unloading siding (1.5 m) | 2.75 m | 4.25 m |
| South duct band above (soffit about 316 mm over the rail) [ST 7] | about 3.2 m | about 4.0 m |
| South-east corner | 4.35 m | 4.9 m |
| **The 12 units, 46 cm deep, doors swing to 76 cm** | **0.8 m** | **4.45 m** |
| K receptacle at 2.4 m height [ST 2.5] | about 1.4 m | |

The main line runs about 0.43 m from the wall [ST 6.3b], so it is above the units if they are lower than the shelf (about 2.2 m; their height is not known). The sidings are on the room side at about 0.48 m, just past the unit fronts. The machines stand on the room side of their siding (D-549).

| Station at D | On the floor (E; footprints UNVERIFIED, the designs were not read) | On the wall | Units it shuts |
|---|---|---|---|
| Loading: fridge and elevator | A frame about 0.8 m along the wall by 0.5 m deep, its back about 0.55 m from the wall, centred near 2.0 m, in a coffer. Slab anchors after X-ray [ST 4.4]. A floor receptacle on its own circuit for the fridge, which the fit-out does not give (D-542). Standing room 0.8 m by 0.8 m in front for loading the fridge. Catch below the elevator path (L22) | Nothing: the main line is between the frame and the wall. Stop button ES1 on the frame at 1.2 m | about 4 (numbers 3 to 6) |
| Unloading: unloader, wall lift, BOS-1 | A frame about 0.6 m by 0.5 m, centred near 3.5 m, under the duct band. Slab anchors. Standing room in front for the pickup at 1.05 m. Catch below the unloader and the lift path (L22) | The wall lift cannot use the wall face: the main line and the units are in the way. It rides on the frame. Stop button ES2 on the frame | about 3 (numbers 8 to 10) |
| Both | A cable drop from the shelf to each frame for 24 V, the station bus and the stop wires | Reach to the K receptacle above the units | |

So with both stations at D about 7 of 12 units cannot open their doors, the frames stand in the door swing, and if the units are taller than about 2.2 m the shelf itself does not fit. Either the units move or the stations do [SZ 5].

### 2.6 Three short trains do not get stuck: the model

Files beside this one: `phase1_model_v2.py` (this draft) and `phase1_both_ways_model.py` (draft 1; the attack reran it and got every figure [A1 7]). The new model has a stand list per train, through legs, and a train that rests foul shutting the track beside it. Roster: beer train, beer train, pair.

A **through leg** is a new kind of leg: the route task takes two turnout sections, the stand between and the stand beyond, all or nothing, and the train runs through without stopping [A1 B4]. It is needed wherever a train cannot rest in a stand. Eight exist for short trains: LM or LS, through UM or US, to SL, and back.

| Three trains | Sidings 1.5 m and 1.2 m (D-700) | Both sidings 1.5 m |
|---|---|---|
| States | 648 | 990 |
| Any direction | 0 stuck, 0 doomed | 0, 0 |
| All the same way, forward only (day one) | 0, 0 | 0, 0 |
| Two free, one forward only (reverse opened loco by loco, D-702) | 0, 0 | 0, 0 |
| Mixed ways, forward only | 10 to 12 stuck; good set 388 to 408 | 10 stuck; good set 762 |
| Day one, D-700 sizes, WITHOUT the through leg | **good set empty: the pair cannot pass unloading** | n/a |
| Wellness shut, any direction / same way / one forward only | 180 states; 0, 0 | 336; 0, 0 |
| Wellness shut, mixed ways, forward only | **good set empty** | good set 200 of 336 |

Each non-empty good set is one connected class (printed by the model), so a plan to any goal exists inside it.

**Where trains pass.** LM beside LS. UM beside US (only if both hold the trains: F1). NE beside the whole wellness route, a second way round between T-L and T-E. SL, WL and NW are 16 m of single line with no passing place.

**Rules.**
- **R1, whole leg.** A route task takes every section of its leg together or nothing, by `IFRESERVE` on the command station [MT 3.2; FW U5]. Two trains can never be in one section. "Head-on" can only mean two trains at rest wanting each other's section.
- **R2, safe state.** RONALD offers a leg only if the rest state after it is in the good set for today's roster, stand lists, each loco's allowed directions and the hatch state. The table has at most 1,320 rows for three trains and up to 95,040 for five [A1 M2]; it is built by the model's code from the section list.
- **R3, one plan.** In a stand-off the train with the older order keeps its path; the other gets a "make way" leg. A normal route.
- **R4, roster.** RONALD refuses a roster whose good set is empty. Today that means: no forward-only trains facing opposite ways while the wellness route is shut and the unloading siding is short; never more than five trains; and the long-train limits of 2.9.
- **R5, district load** (3.3).
- R2 to R5 live in RONALD. If RONALD is wrong, R1 still keeps trains apart; the worst case is a stand-off a person clears.

**Not covered:** timing; faults; two moves at once (safe by R1); a stand shut because its machine is busy; overrun past a stand [MT O2]; later phases; the station pair recommended in 2.10 (a siding on WL in place of one on the east leg: a similar graph with one more passing place, not run).

### 2.7 Nodes and signals

A turnout node (D-387, D-408) has three heads: F faces a train coming to the toe, M and S face trains on each heel leg [OVAL 2.4]. Where two turnouts stand toe to toe, their F heads would face each other inside a section where nobody stops; those four heads are left out [A1 M5]. T-W and T-S are full turnout nodes now, servo and frog relays fitted, points locked for the loop, the head for the leg not yet laid left off [A1 S11].

| Node | Id | Place | Heads | Beams | Readers (3 ports) | BD20 inputs (2) |
|---|---|---|---|---|---|---|
| TC-TW | 1 | T-W | F, M | 3 | WL north, NW west | X-W, NW |
| TC-TL | 2 | T-L | F, M, S | 3 | NW east, NE west, WLo south | X-L, NE |
| TC-TE | 3 | T-E | M, S | 3 | NE east, WE south | X-EL, WE |
| TC-LDN | 4 | LD-N | M, S | 3 | LM north, LS north | LM, LS |
| TC-LDS | 5 | LD-S | M, S | 3 | LM south, LS south | X-LU, spare |
| TC-ULN | 6 | UL-N | M, S | 3 | UM north, US north | UM, US |
| TC-ULS | 7 | UL-S | F, M, S | 3 | UM south, US south, SL east | X-U, SL |
| TC-TS | 8 | T-S | F, M | 3 | SL west, WL south | X-S, WL |
| BN-H1 | 9 | hatch 1 | 2 (W, E) | 2, at D from each wall face | WLo north, WR west | WLo, H1 |
| BN-H2 | 10 | hatch 2 | 2 (N, S) | 2 | WR south, WE north | WR, H2 |
| ZN-L | 11 | loading (D-652) | 0 | spot pair | LS spot | 0 |
| ZN-U | 12 | unloading (D-652) | 0 | spot pair | US spot | 0 |

19 BD20 on 20 inputs. 24 readers. 24 heads: 4 F heads of 6 lamps and 20 of 3 lamps = 84 lamps. 32 beams. The zone node's own design (D-652: about 18 W at 12 V, own supply) was not read by me; here it does three things: reads the spot beams and the spot reader, gives the station board the hard "can car at spot" input (6.2, 6.3), and reports on CAN.

**What two-way running adds** against a one-way phase 1: 11 heads, 39 lamps, 11 readers, 4 beams, 20 legs, a longer dead section at each station and each hatch side, 4 loco reverse tests. It adds no pins and no boxes: the oval's node is already a two-way design.

### 2.8 The alternative junction, the later wye, and what phase 1 builds for later

**D-554's reversing junction** would add: an auto-reverser and gaps about 10.4 m apart [ST 6.3b] (board support UNVERIFIED); both hatches inside the reversing section; a BD20 behind a reverser (UNVERIFIED); trains coming out turned, so two footprints and two spots per station (2.4 point 6), a facing record that changes during running, and the pair's facing proof redone after every such run. With D-701 every section is reached both ways without it. Advice: D-699.

**The wye of the expansion (D-704).** In the expansion the arrival leg north of the south leg link is gone, and a wye joins the north straight to the west leg beside the kitchen. A wye turns trains, so one of its legs is a reversing section. What phase 1 must allow:

| Allowance | In phase 1 |
|---|---|
| A place for the wye's turnout T-Y on the west leg | 0.3 m of straight track kept free of curves and hangers on WL, with both rails already gapped at each end of that 0.3 m and bonded across by removable links, and a node position with a 12 V feed and a CAN tap beside it. No turnout is laid: its exact place is not known. If a station goes to place C (2.10) it shares the same 3.8 m of straight (E): siding 1.67 m + T-Y 0.3 m fits |
| WL becomes two stands when T-Y comes | Each half must still hold a train: about 1.8 m each (E) |
| A district for the reversing leg | It cannot be part of LP: it needs its own output through an auto-reverser, with both rails gapped at both ends. The panel keeps a place for a third board; the raceway to the west leg keeps room for its bus |
| Length of the reversing leg | It must be longer than the longest train that has metal wheels, or a wheel at each end bridges both gaps at once and the reverser cannot settle. For PASS-01 that is about 5.2 m (E). A wye leg beside the kitchen will be 1 to 2 m. So either long trains are barred from the reversing leg, or the reversing section is made longer by putting its gaps further out. Not designed (O6) |
| Trains can then be turned | "One spot, one facing" stops being true by itself. A 1.5 m siding holds both footprints of a beer train (2.4 point 6); the facing record is already a checked fact (2.4 point 4); a second spot beam pair per station is added then. Until that is built RONALD bars beer trains from the reversing leg |
| District proof on a reversing leg | Follows the reverser's polarity (D-577) |

**Built now so later phases tear nothing out** [A1 S11]:

| Item | Phase 1 cost |
|---|---|
| T-W and T-S laid as real turnouts with full nodes, gaps and BD20 | 2 turnouts, 2 full boxes, 2 BD20 (in the counts above) |
| The T-Y place on WL | gaps, links, one spare node position |
| The busiest district on the 3.0 A output from the start (3.3) | none |
| A raceway with room for later buses of 10 or 12 AWG. At 41 m [ST 6.7] the 1 V rule needs 10 AWG at 3 A (0.81 V) or 12 AWG at 2 A (0.85 V) (standard copper table, not read at a maker) | wider raceway |
| A spare conduit for mains to the far side, for node supplies beyond 25 m | one conduit |
| The power panel laid out for two wall circuits and a third track board; N17 may have to be split [ST 8] | panel space |
| Boosters: RailSync must stay under 0.5 m [OVAL 4.6], so every booster stays in the enclosure until a new link is designed | none now; named as a limit |
| The flag and script scheme of 7.3 does not reach the build-out | named as a limit (O5) |

### 2.9 Long trains: 0.4 m to 5.0 m (D-703)

FREIGHT-01: 645 and 688 with 20 box cars, 6 today, about 4.0 m (E); with 6 cars about 1.5 m (E, my figure). PASS-01: one locomotive not yet on the roster and 16 passenger cars, about 5.0 m (E). This rests on one quick model (`phase1_long_trains_model.py`) and on estimates. Nothing in it is designed to the level of the rest.

**Where a train of length L can rest** (stand length at least L + 0.17 m; at WE L + 0.43 m):

| Stand | Length (E) | Longest train at rest | BEER | Pair | Freight, 6 cars (1.5 m) | FREIGHT-01 (4.0 m) | PASS-01 (5.0 m) |
|---|---|---|---|---|---|---|---|
| LM, LS, UM, US | 0.76 m clear | 0.59 m | yes | yes | no | no | no |
| WE | 1.0 m | 0.57 m | yes | yes | no | no | no |
| NE | 3.9 m | 3.7 m | yes | yes | yes | no | no |
| WL | 4.0 m | 3.8 m | yes | yes | yes | no | no |
| NW | 4.2 m | 4.0 m | yes | yes | yes | only just, 0.03 m spare | no |
| WR, wellness room | 6.0 m | 5.5 m with D kept at both hatches | yes | yes | yes | yes | yes |
| WLo, lounge leg | 6.4 m | 6.1 m | yes | yes | yes | yes | yes |
| SL, south leg | 8.1 m | 7.9 m | yes | yes | yes | yes | yes |

**A train longer than a stand holds several sections.** The through leg of 2.6 is made general: a route task takes every section from the train's resting stand to its next resting stand, all or nothing, and the train runs the whole chain without stopping. For PASS-01 leaving SL clockwise the next resting place is the lounge leg (taking X-S, WL, X-W, NW, X-L, WLo: six sections) or SL again after a whole lap (every section of the loop). Sections behind the tail are freed one by one as their detector reads clear; that needs the last car to draw current, which every car does (D-702). While it runs, the train lies over up to four sections and two districts at once.

**What it does to three or four trains** (model; sidings 1.5 m; long trains never enter LS or US):

| Roster | Wellness open | Wellness shut |
|---|---|---|
| Two beer trains + freight with 6 cars | 0 stuck, all states good, any direction and all clockwise | 0 stuck, all good |
| Two beer trains + FREIGHT-01 | 0 stuck, all good | any direction: all good. All clockwise forward only: 2 stuck, good set 64 of 84, R2 needed |
| Two beer trains + PASS-01 | 0 stuck, all good | **The loop is cut.** PASS-01's only resting place is SL, so no other train can ever pass SL. Beer trains can shuttle on the other side, and PASS-01 can lap only while both beer trains hide in LS and US |
| Two beer trains + FREIGHT-01 + PASS-01 (four trains) | any direction: 0 stuck. All clockwise forward only: 4 stuck, good set 516 of 648, R2 needed. Beer trains free and long trains clockwise: 0 stuck, all good | **Cannot run as a system** |

So with long trains the wellness route stops being an extra and becomes the place where long trains wait. A long train standing in the wellness room or the lounge leg means the hatches cannot be closed.

**Hatches with a 5 m train passing.** At Slow (0.103 m/s) a 5 m train takes about 50 s to clear a hatch. CLOSE is refused the whole time (beams, curtain, zone held). The dead length on each side is D + L (6.1). For L = 5.0 m that is 5.15 m:

| Side | Track there (E) | D + L = 5.15 m fits? |
|---|---|---|
| Hatch 1, lounge side | WLo 6.4 m | yes |
| Hatch 1, room side; hatch 2, room side | WR 6.0 m | yes; the two dead lengths overlap, which is allowed (they share the track) |
| **Hatch 2, east leg side** | **WE 1.0 m** | **no.** Beyond WE lies T-E and the stations district |

D + L is only needed when the loco is at the back, pushing. A train pulled by its loco needs only b + r + m, about 0.34 m. So: **a train longer than about 0.85 m (E) may not approach hatch 2 from the east leg side loco-last.** With every train facing clockwise that means no long train runs the wellness route anticlockwise. Clockwise, pulled, is protected. To lift this limit the dead length would have to reach through T-E into the stations district, which is not designed.

**Station cut-outs and beams.** Long trains never enter the station sidings, so Ld does not grow. A long train passing on LM and UM lies across X-EL, X-LU and X-U at once for about 50 s; no beer train can enter or leave a station in that time. The spot beams are not affected. Every leg timer must be set from length: (leg + L) / speed, not the draft's fixed 40 s [MT 4.7].

**22 in curves.** The minimum radius is 22 in [ST L13]. Passenger cars of full length (about 0.30 m each, E, from 16 cars in about 5 m) are commonly given a larger minimum by their makers; the figure for these cars is UNVERIFIED, as are their couplers. Pulling 16 cars round four 22 in corners pulls the front cars toward the inside of the curve; light cars near the front can be pulled off. Whether one locomotive can pull 16 cars round this loop at all is UNVERIFIED. The freight has two locomotives and short cars; less risk, still unmeasured. All of it at 2.3 m above people, with the catch tray as the only protection (L22).

**Pushing 16 to 20 cars.** Pushing a long train through 22 in curves and through the curved legs of turnouts buckles it at the couplers. Nothing in this design makes it safe, and no hard-wired cut-out can cover it (the loco is up to 5 m behind the head). **Phase 1 does not push long trains.** For FREIGHT-01 and PASS-01, "either direction" (D-701) needs a locomotive at each end, or turning on the later wye, or a decision that D-701 means short trains only for now. That is decision 8.

**Current.** Twenty cars with resistor wheelsets draw about 60 mA in all at an assumed 10 kilohm per axle (UNVERIFIED). Lit passenger cars are the unknown: 16 cars at 20 to 100 mA each is 0.3 to 1.6 A, on top of the locomotive. In a 2.0 A district R5 allows 1.4 A moving; PASS-01 alone may use all of it. A 5 m train also bridges a district boundary for about 50 s at a time, not for a moment; the oval's back-feed question [OVAL F36] decides whether two outputs may be joined that long.

**What phase 1 cannot do with long trains, plainly:**
1. Rest PASS-01 anywhere on the loop except the south leg.
2. Run PASS-01 with other trains while the wellness route is shut.
3. Push FREIGHT-01 or PASS-01, so it cannot run them in both directions.
4. Protect a pushed long train at hatch 2.
5. Load or unload beer at D while a long train passes the east leg.
6. Promise that 16 passenger cars go round a 22 in corner.
7. Close a hatch while a long train rests in the lounge leg or the wellness room.
8. Fit the extra long-train legs into the script size without a recount (O5).

What would change that: a passing siding as long as the longest train (the expansion's long north siding, D-705, not analysed here; in phase 1 only the south leg at 8.1 m could take one), larger curves on the long trains' route, and the wye for turning.

### 2.10 Where loading and unloading go: four places compared (D-706)

Places: **D** the east wall by the pool table, as drawn. **A** the wall between the lounge and the wellness room, at hatch 1, lounge side. **B** the east side inside the wellness room, about 2.6 m of straight (E). **C** outside the kitchen wall on the arrival side, on the west leg, about 3.8 m of straight (E). One station needs a siding of 1.67 m to hold its 0.93 m dead section strictly for both directions (2.4), or 1.25 m with dead rails to the frog gaps. Everything here is (E) and on the stated needs of machines whose designs I did not read: unloader 118 mm above the rail and wall door 220 mm [ST 7]; the elevator's height above the rail is recorded nowhere I saw.

**Loading (fridge and elevator; a person restocks the fridge from the floor)**

| | D east wall | A at hatch 1 | B in the wellness room | C outside the kitchen wall |
|---|---|---|---|---|
| Machine and dead section, both directions | 1.67 m fits strictly if loading is alone at D (3.1 m); with unloading also at D only by the frog-gap rule | Straight length there is not known. The siding and its dead section would lie inside hatch 1's own dead length D + L, two hard-wired cut-outs on one piece of track. Not designed; I would not | 1.67 m fits in 2.6 m. A second station does not | 1.67 m fits in 3.8 m, with the T-Y place |
| What a person reaches; who is in the way | Fridge at floor level in front of the units; pool players | Lounge seating; the hatch's reset button and stop are there too | The person restocking must go into the wellness room | Arrival and kitchen traffic; near the kitchen, which suits restocking |
| Hatches opened per beer run | 0 | 1 or 2, or a pushed move back out | **2, every run.** The wellness route can never be shut while beer runs | 0 |
| Other trains passing | Passing track on the east leg; a long train blocks it for 50 s | The lounge leg is a long-train waiting place (2.9): lost while loading | The wellness room is a long-train waiting place: lost | **Adds a passing place on the 16 m single line**, the one thing phase 1 lacks |
| Floor and wall | About 4 of the 12 units shut; fridge receptacle missing (D-542) | Lounge floor | Room floor; a machine and a fridge in a wellness room | Floor outside the kitchen wall; wall is a plumbing wall [ST 2.3] |
| Beam or duct above | In a coffer between 1.25 m and about 3.1 m from the wellness wall: room for an elevator. The south part is under a duct band | Next to the grid 8 beam; headroom 216 or 316 mm (O10) | Not known | **Under the grid 6 beam: about 316 mm over the rail** [SZ 2]. Enough for an elevator only if it needs less than that: not known |
| Power and data from E2 / E1 | 2 to 6 m / 8 to 11 m | about 12 m / 9 m | 6 to 10 m | about 20 m / 2 to 4 m |

**Unloading (unloader, wall lift, pickup at 1.05 m, BOS-1; rule L21: the pickup must be reachable without entering the wellness room)**

| | D east wall | A at hatch 1 | B in the wellness room | C outside the kitchen wall |
|---|---|---|---|---|
| Machine and dead section, both directions | as loading | as loading: not advised | fits | fits |
| **L21** | meets it | meets it (lounge side) | **fails. B cannot be the unloading place** | meets it |
| What a person reaches; who is in the way | Pickup in front of the units, in the pool players' space | Pickup among lounge seats | n/a | Pickup where people come in and by the kitchen: the natural place to be handed a drink |
| Hatches per run | 0 if loading is at D or C | 1 or 2 | n/a | 0 if loading is at D or C |
| Other trains passing | as loading | as loading | n/a | adds a passing place on the single line. A train waiting for `TAKEN` (D-574) then waits off the main |
| Floor and wall | about 3 units shut | lounge | n/a | floor outside the kitchen wall |
| Beam or duct above | Under the south duct band if it stays south of loading: 316 mm. The unloader (118 mm) and wall door (220 mm) fit on their stated needs | 216 or 316 mm | n/a | Under the grid 6 beam, 316 mm: the unloader and wall door fit on their stated needs. The lift works below the rail |
| The keyboard for `TAKEN` in sight of the pickup (D-574) | enclosure at E2 | neither | n/a | enclosure at E1, print area, 2 to 4 m away |

**Recommendation.**

- **Pair: load at D, unload at C.** Each station has a straight to itself, so both dead sections fit strictly and the study's rule is kept (O3 closes on estimates). The elevator stands in a coffer at D; the unloader and lift, which need the least height, stand under the beam at C. No hatch is opened for a beer run, and the wellness route can be shut at any time. C puts a passing place on the single line. Only about 4 of the 12 units are shut, and none if the units' north end moves about 1.3 m. The loaded trip is the south leg only, about 10 m. L21 is met. It is close to the first owner sketch, which had the ordering station with the lift at C.
- What it costs: the enclosure question (decision 7) turns toward E1, or the keyboard needs a second place; the stations district is no longer one short bus (the unloading dead section hangs on the loop district, 2.0 A); two turnouts, two nodes and one zone node move from the east leg to the west leg, with no change in counts; C shares its straight with the wye's turnout place; sections 2.3, 2.7, 3.3, 7.5 and 11 must be redone for it and the model rerun.
- **Fall-back: both at D**, as sections 2 to 11 describe: 1.5 m each, dead rails to the frog gaps (decision 3), the units moved (decision 2), the unloader under the duct band.
- Not advised: B for anything (two hatches every run, people in the wellness room, fails L21 for unloading; this is where the first owner sketch had the fridge and elevator). A for anything until its straight length is measured and someone designs a station inside a hatch's dead length.
- Not checked: the elevator's and the fridge's real sizes; the heights at C and D; the path map's own lengths for B and C.

---

## 3. Power

### 3.1 Tree

```
Wall receptacle, circuit N17 (breaker not read [ST 2.5]); panel has room for a second circuit
  |
  GFCI of ours, in line (D-331; the fit-out adds none, D-542)
  |
  LAYOUT POWER PANEL (metal, earthed), in the enclosure
  |
  +-- TOOL OUTLET, labelled: the only place a mains tool is plugged in (D-327) [A1 S1]
  |
  +-- ALWAYS bus
  |     RONALD's Pi 5 supply 27 W ............ Pi, USB isolators, hub
  |     5 x 12 V node supplies (GST40A12 [OVAL 4.2]), two turnout nodes each, 2 A fuse per node
  |     2 x 12 V zone node supplies, one each (D-652)
  |     24 V stop-loop supply ................ master loop, stop lamps
  |     9 V hut 0 supply
  |     NODE POWER switch for maintenance: cuts the seven 12 V supplies (note below)
  |
  +-- master contactor pair K-M (section 4)
        +-- TRACK POWER STOP (the oval's latching switch)
        |     15 V 5 A supply 1 -> command station: ST 3.0 A, programming track 0.25 A
        |     15 V 5 A supply 2 -> booster: LP 2.0 A, WL 2.0 A
        +-- STATION bus, one 24 V supply per machine (D-540), fused, each through its station stop:
              elevator | unloader | wall lift | fridge dispenser | hatch 1 | hatch 2
Fridge compressor: its own circuit and GFCI [ST 8]; NOT cut by any stop of ours.
BOS-1: supply not defined in anything I read.
```

18 mains supplies: 2 track, 5 node, 2 zone, Pi, loop, hut 0, 6 station [A1 M3].

Each node makes its three 5 V rails from 12 V [OVAL 4.3]. Unchanged at this size.

**Isolation.** As the oval [OVAL 4.7]: every supply output floats; RONALD touches the layout only through USB isolators (D-451); the node CAN bus is isolated at every node. New: each station's 24 V is its own domain; each station has a rated barrier in its bridge to the station bus (5.4), so no two machines share 0 V; the stop loop is its own domain.

**Earth** [A1 S9]. The metal panel is earthed through its cord; every mains part is inside it. Supplies with an earth pin have it connected; their outputs still float (metered at build, as the oval's step 15). No mains runs along the shelf in phase 1. Rails float. Metal hangers, shelf brackets and catch trays within reach of the K receptacles should be bonded to earth at one point so that a mains fault from a tool trips a breaker; this is my advice and must be confirmed in the code review (D-523), it is not a read fact. The fridge cabinet is earthed through its own circuit; the dispenser inside it is a floating 24 V domain of ours, kept apart from the cabinet's mains parts (not designed).

**Note on node power.** The 12 V node supplies stay on after every stop, so the nodes can report dead districts. With the command station dead no throw command exists, but a servo rail is live. Hands near points: NODE POWER off.

### 3.2 Load on the wall circuit (E)

Track 150 W; node supplies 160 W; zone nodes 36 W (D-652); Pi, hut 0, loop 45 W; hatches 144 W [HATCH 2.6]; elevator, unloader, wall lift, dispenser 600 W (150 W each assumed, UNVERIFIED). Sum about 1,135 W = 9.5 A. A 15 A circuit allows 12 A [SAF, 80 % rule]. N17 also feeds three other receptacles and its breaker is unread.

### 3.3 Districts

Two boards, three outputs (D-440, D-582).

| District | Output | Trip [OVAL] | Sections | Bus from E2 (E) |
|---|---|---|---|---|
| ST, stations | command station A | 3.0 A | NE, X-EL, LM, LS, X-LU, UM, US, X-U | 8 m |
| LP, loop | booster A | 2.0 A | SL, X-S, WL, X-W, NW, X-L | 20 m |
| WL, wellness | booster B | 2.0 A | WLo, H1, WR, H2, WE | 20 m |
| programming track | command station B | 0.25 A | in the enclosure | 1 m |
| later: wye reversing leg | a third board, through an auto-reverser | | 2.8 | |

Supply 1: 3.4 A of 5 A. Supply 2: 4.15 A of 5 A [OVAL 4.2]. Node taps about 15 mA each, 24 taps, 0.36 A in all.

**R5:** RONALD admits a leg only if the load moving in each district stays under 70 % of its trip. Loco current is UNVERIFIED (0.5 A assumed). In ST: 2.1 A, so the pair and two beer trains may move. In LP and WL: 1.4 A, so while the pair (1.0 A) moves there nothing else moves in that district [A1 M6]; PASS-01 with lit cars may need all of it (2.9). Three trains may be inside any district; how many move is set by R5.

Both rails are cut at every section boundary (D-214). One phase rule round both loops (no reversing section in phase 1, D-699). District boundaries: NE to X-L, WLo to X-L, WE to X-EL, X-U to SL.

### 3.4 Bus and feeders

14 AWG bus, with a 16 AWG tail under 0.3 m into the board's plug, which takes no more [OVAL 4.6]. 20 AWG feeders under 0.3 m, one pair per section and every 1.5 m (D-566). Drop = 2 x run x ohm/m x amps; 14 AWG 0.0083, 16 AWG 0.0132 ohm/m.

| Run | 14 AWG, 2 A | 14 AWG, 3 A | 16 AWG, 2 A |
|---|---|---|---|
| 8 m | 0.27 V | 0.40 V | 0.42 V |
| 20 m | 0.66 V | 1.00 V | 1.06 V |
| 30 m | 1.00 V | 1.49 V | 1.58 V |
| 41 m | 1.36 V | 2.04 V | 2.16 V |

Rule: 1 V at the trip current. Phase 1 passes (the attack re-added every cell [A1 7]). A coin at the far end of each district must trip it; 20 m of 14 AWG is 0.33 ohm against 3.75 ohm allowed. Each DCC tap has its fuse at the bus end [OVAL 4.6].

### 3.5 GFCI

One device ahead of the panel covers the layout, the stations and the tool outlet (D-327, D-331). It does not protect against mains across the two rails [OVAL 9.3]; feeders are unplugged before any mains tool touches the track (D-436), and mains tools use the tool outlet only. Leakage (O9): 18 supplies; choose two-pin supplies where a choice exists, measure the sum on the bench, and split onto two devices (track and stations; electronics) if it is over 2 mA.

### 3.6 Node feeds

Proposal (D-582 left the place open for the report): the seven 12 V supplies in the enclosure, one fused 16 AWG pair to each node. Worst turnout node 1.34 A: 20 m drops 0.71 V, 25 m 0.88 V. Beyond 25 m the supplies move out and need mains there, by the spare conduit of 2.8.

### 3.7 A short

The board cuts the output in 5 to 100 ms [OVAL 2]; the overload handler powers off first, then every speed is wiped and all districts go off, latched (one stop for all, as the oval proves it). Nodes report every district dead in 250 ms; all heads at Stop. Stations do not move without a fresh train state (D-510). A person finds the short, then "clear stop", then "power on" (D-441, D-670). A stop for one district only is later work [MT O5].

---

## 4. Emergency stops (D-509, D-518)

None passes through RONALD. RONALD may show their state (D-574).

| Stop | Where | Wired | Cuts | Stays alive |
|---|---|---|---|---|
| MASTER, 4 buttons on one loop | enclosure; T-W place; T-S place; lounge by T-L [A1 S2] | Latching buttons, two closed contacts each, in a 24 V loop that holds two contactors K-M. A monitored safety relay refuses a start if one is welded (part TO SELECT, UNVERIFIED) | Both track supplies and every station supply, mains side | RONALD, node and zone supplies (servo rails live), CAN, heads at Stop, stop lamps, **the fridge compressor's 120 V** |
| ES5 | inside the wellness room (D-518) | **Four direct poles as [HATCH 2.7]**: in each hatch's motor loop and each hatch's safety supply. **And** two contacts in the master loop | Both hatches at once and by wire: they spring open. Then everything the master cuts | as master |
| ES1 | loading frame | Pole 1: elevator and dispenser motor feed. Pole 2: coil feed of the loading dead-section relay. Pole 3: to the board, for show | Elevator, dispenser; rails of the loading dead section | trains elsewhere, all else |
| ES2 | unloading frame | Same for unloader and wall lift, and the unloading dead section | Unloader, wall lift; rails of that dead section | the rest |
| ES3 | hatch 1, lounge face | In hatch 1's motor break and safety circuit [HATCH 2.6] | Hatch 1 springs open; K4 drops; rails each side dead until a person resets | the rest |
| ES4 | hatch 2, pool table face | same | same | the rest |
| TRACK POWER STOP | enclosure | the oval's switch (D-441), after K-M; it does not come back on by itself when K-M closes [A1 7] | track only | stations, RONALD, nodes |

Nine buttons. The wait from mains off to dead outputs is not known even for the oval [OVAL U-10]; that is why ES5 keeps its direct poles and why the station stops act on the 24 V side.

Station stops also killing the rails at their spot, and ES5 joining the master loop, go beyond D-509's words and need the owner's yes (decision 4).

After any stop no screen text means safe to touch. After the master: machines in their passive safe state (D-540); the command station restarts STOPPED with outputs off; motion returns by button reset, K-M reset push, "clear stop", "power on", and a fresh train state for each station (D-510).

People: two at the layout until the D-580 wording is approved [SAF]; with D-580, one, within reach of a hard-wired stop for the whole run. The four master buttons put one within about 6 m (E) of every stepladder place on the loop; the wellness route has ES3, ES5, ES4 and the lounge master.

The stop loop and the station bus may share a raceway. They share no cable and no conductor; nothing but data is on the station bus cable [A1 5.2].

---

## 5. Nodes, pins, buses

### 5.1 Boxes

Turnout node: 8 (2.7). Boundary node at each hatch, the same box without servo and frog relays: 2. Zone node: 2 (D-652). Station boards: Rev H for the elevator and each hatch (D-530, D-695); the unloader, wall lift, fridge and BOS-1 controllers were not read. Station bridge: 7 (5.4). Hut 0, Pi, command station, booster: 1 each.

### 5.2 Pins

The turnout node uses the oval's pin table unchanged: 54 of 68 pins [OVAL 6.3]. Tap 1 is on the node's own district; tap 2 on the district across the nearest boundary, so each district has at least two proofs: ST by nodes 3 to 7; LP by 1, 2, 8 and tap 2 of 7; WL by tap 2 of 2 and 3 and tap 1 of 9 and 10.

**New on a hatch boundary node (for B3):**
- Tap 1 on the WL bus, ahead of K4 and KB: "district live".
- Tap 2 on the hatch zone's rails, after K4 and KB: "zone live".
- Pin D4 (spare [OVAL 6.3]): the rest contacts of K4a and K4b in series, from the hatch's safety circuit through an opto: "cut-outs at rest".
- Pin D5 (spare): KB latched state, the same way.

It reports one of four zone states on CAN: **LIVE** (tap 2 sees DCC, D4 says picked), **SHUT** (tap 1 sees DCC, tap 2 does not, D4 says at rest), **DISTRICT DEAD** (tap 1 dark), **UNKNOWN** (anything else, or the two disagree for more than 250 ms).

### 5.3 The node CAN bus (RONALD only listens, D-400)

As the oval [OVAL 5]: isolated at every node, 125 kbit/s, Cat5e daisy chain, **RJ45**, 120 ohm each end, id = class x 64 + node id, ids 1 to 12. One chain, about 45 m (E). Load: 12 nodes, 156 frames/s, 16.8 % [A1 S6]. A cut loses the nodes beyond it; their sections read occupied and a full stop follows. No node borrows a reading from another's frame.

### 5.4 The station bus (D-702: on Cat5e)

For the boards RONALD must command. Not a safety path: every interlock is hard-wired and a board acts on a request only when its own inputs agree (D-265, D-294, D-510).

| | |
|---|---|
| Electrical | RS-485, two wires, half duplex, 19,200 baud, RONALD asks and each station answers by address |
| Cable | Cat5e, one twisted pair for A and B, one wire for the bus reference. No power, no stop contact, nothing else on it |
| **Connector** | **Not RJ45.** A three-pole pluggable screw terminal at each bridge and at RONALD's adapter. A station bus cable has no plug that fits a node, a network port or a wall jack; a node CAN lead has no end that fits a bridge. Cross-plugging is not possible without cutting a plug off |
| If someone splices them anyway | The two buses do not speak each other's signalling. A node's CAN controller reads RS-485 bytes as bus errors and its frames stop: sections read occupied, full stop. RONALD's CAN adapter is listen-only and cannot send. So the worst case is a stop, never a command on the node bus |
| Station end: the **station bridge** | A small board at each station: an RS-485 transceiver that switches direction by itself, behind a **rated** isolation barrier with its own isolated DC-DC, fed from the station's side (the node CAN front end's pattern [OVAL 3.3]). On the board side it meets the Rev H link J5, which is an isolated serial pair for one partner [SAF]. Part TO SELECT, UNVERIFIED |
| RONALD's end | One USB to RS-485 adapter behind its own USB isolator |
| Isolation, decided once | A rated barrier at every station and one at RONALD. D-695's condition (a rated isolator in the lead between each board and the Pi) is met at each station; no two machines share 0 V |
| Addresses | 1 elevator, 2 fridge, 3 unloader, 4 wall lift, 5 hatch 1, 6 hatch 2, 7 BOS-1 |
| Messages | The words of [BR 3] (`GO`, `ACK`, `STATE`, `BEER`, `LOADED`, `DONE`, `FAULT`, `TAKEN`), each line with address and check sum. Heartbeat: each station asked every 0.5 s; 3 s of silence = that station unknown [BR 3] |
| Still to do | Rev H firmware: an address and the line format. The unloader, wall lift and fridge controllers: one serial port each (not read). BOS-1: has no board, supply or stop contact in anything I read; it needs all three before it can be address 7 |

USB sockets on the Pi: command station; node CAN adapter; station bus adapter; one powered hub for the keyboard and hut 0. **The keyboard stays** [A1 S5]: D-574 has `TAKEN` confirmed on the Pi's keyboard within sight of the pickup. With unloading at D that fixes the enclosure at E2 (about 4 to 5 m from the pickup, E); with unloading at C, at E1 (2.10).

---

## 6. Hatches, elevator, unloader, wall lift

### 6.1 Hatches

Mechanism as PR #267: spring open, powered closed, held by a watched magnet. Hatches stand open while trains run. Closing is a person's act and needs a person's reset at the hatch afterwards [HATCH 3].

**Two hard-wired channels, both, on each side of each hatch** [A1 5.3]:

1. **Dead unless proven open (K4a, K4b).** The rails for a length D + L on each side are fed only while both OPEN switches prove the hatch open and a person has reset.
2. **Latched beam cut (KB).** A beam stands at D from each wall face. If it is broken while OPEN-B does not prove the hatch open, relay KB drops and stays dropped until the hatch is proven open or a person resets. KB's contacts are in series with K4's in the same rail feed. It covers a welded K4. The beam is tested at every close: emitter off, "broken" required, else CLOSE is refused. A beam that fails dark reads broken (safe); a receiver that wrongly sees light is covered by channel 1.

Lengths: **D = v x t + r + m; dead length each side = D + L**, L the longest train that may be pushed there, because a pushing loco's last pickup can be a train length behind the head. For a train pulled by its loco, b + r + m is enough.

| Case (E, [A1 5.3]) | D | Dead length, pair (0.45 m) |
|---|---|---|
| Slow (0.103 m/s), no keep-alive | 0.15 m | 0.60 m |
| Slow, keep-alive of 3 s (assumed) | 0.41 m | 0.86 m |

- **Speed limit Slow on all four approaches**, by the heads and by R2.
- The dead length **shares track with the stands** WLo, WR, WE: it is live whenever the hatch is open. Only each stand's stop point keeps D clear of the wall.
- WE is 1.0 m (E): 0.60 m fits; 0.86 m fits; the pair's stand needs 0.85 m. Long trains: 2.9.
- A loco whose keep-alive time is not measured and set is barred from the wellness route. That choice is the owner's [HATCH 5] (decision 6).
- Tags and resistor wheelsets (D-702) do not help the hard-wired stop. They let the BD20 see a pushed car on live rail and give the tail proof for CLOSE.

**A dead hatch zone has one meaning** [A1 B3]:

- The node reports the zone LIVE, SHUT, DISTRICT DEAD or UNKNOWN (5.2). SHUT is a known state, proven by two things that must agree: the K4 rest contact and "district live, zone not".
- On the command station a **hatch gate** task per zone holds that zone's reservation whenever the zone is not LIVE. It takes it at start-up (`AUTOSTART`), because every start leaves K4 at rest until a person resets. So a shut zone always has a holder, and the block guard (occupied with no holder = full stop [MT 10.3]) does not fire. No route can take a zone the gate holds, so no train is ever sent into it.
- The gate frees the zone only when RONALD's latch says: LIVE, fresh, BD20 clear with its loop-back proven, both beams clear, for 3 s.
- The gate takes a zone only when it is free. Before a person may close a hatch RONALD empties WLo, WR and WE, marks the wellness route shut for R2, lets the gates take both zones, and only then permits CLOSE.
- **The layout starts with the wellness route shut.** The loop runs. Opening the route is: a person resets at hatch 1 and hatch 2; the zones report LIVE; the gates free them. Nobody has to walk to a hatch to start the loop.
- A zone that drops to SHUT while a route holds it (a stop pressed at the hatch with a train near): the train is on dead rails. RONALD orders a train stop for that train [MT 5.1], the route keeps its reservations in its stopped state, the others run on. Not a full stop.
- A beam broken in a SHUT zone means something moved into it: train stop for the nearest train, and CLOSE refused.
- UNKNOWN for more than 1 s, or DISTRICT DEAD, is treated as the oval treats a lost district: full stop.

| Failure | Result | Seen |
|---|---|---|
| 24 V lost, stop pressed, hatch firmware hung, station bus lost | Hatch springs open; K4 at rest; zone SHUT; gate holds it; loop runs | hatch state on RONALD |
| An OPEN switch fails | Not proven open: zone SHUT | same |
| K4 welded closed | Zone reads LIVE with K4 "at rest": UNKNOWN, full stop. KB still cuts on the beam | RONALD names the zone |
| KB or beam fails | Dark = broken = cut. Wrong "light" found at the next close test | close refused |
| Magnet relay welded, hatch held shut | Rails dead both sides; a person pushes it open [HATCH 3] | hatch state |
| Train stopped across a hatch | Beams and curtain blocked: CLOSE refused | |
| Keep-alive loco with unmeasured time | Barred by roster. Weak: fault 18 | check before the session |

Not designed anywhere: the hatch circuit and its parts [HATCH 6]; KB is an addition to it for the owner of that design.

### 6.2 Loading: fridge and elevator (place not final)

A dead section of length Ld (2.4) inside the loading siding, both rails cut at both ends, fed through a relay that is closed only while the cart-at-bottom switch is made (D-506) and ES1 is not pressed. A BD20 cannot see a train on dead rails [ST 6.6]; the spot beams and the spot reader on the zone node are the proof.

| Step | Interlock, the same for both directions of arrival |
|---|---|
| Train may reach the spot | cart at bottom: rails live. Otherwise the loco stops with all pickups on dead rail before any part of the train reaches the cart's path (that is what Ld is sized for) |
| Elevator may move | hard input "can car at spot" from the zone node (2.4 point 5), and a fresh "train at spot, speed 0, held" from RONALD (D-510). The cart leaving the bottom kills the rails |
| Train may leave | `DONE` and `STATE BOTTOM`, never `LOADED` alone (D-265, D-294), and the rails live again |

Failures: cart switch open: train cannot reach or leave; seen as a leg timeout. Cart switch closed (fault 20): the hard hold is lost, the board and RONALD remain; found only by the check before each session. Board silent 3 s: run held. No can or a jam: order held; the train leaves empty only by a person's choice. Power cut with the cart up: held by brake or self-locking stage (D-540), rails dead. A catch stands below the cart's path (L22). The elevator's needed stop accuracy is recorded nowhere [BR 6].

### 6.3 Unloading: unloader, wall lift, BOS-1 (place not final)

Same dead-section pattern, live only while the unloader is proven clear of the track (the "train clear" interlock, D-481) and ES2 is not pressed. D-506 left this open (PQ-301); decision 4 asks for it.

| Step | Interlock | Owner |
|---|---|---|
| Train may reach the spot | unloader proven clear: rails live | unloader, hard-wired |
| Unloader may move | hard input "can car at spot" from the zone node; fresh "train at spot, speed 0" from RONALD; its move kills the rails | zone node, RONALD, unloader |
| **Unloader may let go of the can** | hard input "receiver ready": the wall lift's platform at the top and empty, two switches wired from the lift to the unloader's controller. Until the wall lift is joined (D-524) the receiver is a fixed tray at rail height with an "empty" switch, and the delivery ends there, taken by a person on a ladder | **owner of the unloader and wall lift design. Not designed in anything I read (O7)** |
| Wall lift may move | can on the platform, door closed, its own limits | wall lift |
| Order closes | `TAKEN`, typed on the keyboard in sight of the pickup (D-574), or BOS-1 | person |
| **Train may leave** | **`TAKEN`**, as D-574 has it ("which releases the next leg"), and unloader clear, rails live | RONALD |

The last row follows D-574. It keeps the train in the unloading siding until a person takes the can ("waiting for pickup" after 10 min (E) [BR 3]); meanwhile others pass on the main beside it. Releasing the train when the unloader is clear would free the spot sooner and is a change to D-574 for the owner (decision 5).

Catches below the unloader and the lift path (L22). Release links fitted before commissioning (D-535).

**Stop accuracy (O8).** (a) Creep at 15 mm/s for the last 50 mm: 250 ms is 3.8 mm, plus braking, unmeasured; whether the locos run that slowly is UNVERIFIED. (b) The zone node, on its own reading of the spot, opens a local relay that makes the spot's rails dead; RONALD's stop follows. A node cutting rails needs the same ruling as D-506 gave the cart switch, and on re-power the stored-speed rule of D-441 applies: the speed is wiped before the rails return.

---

## 7. RONALD, programs, messages, logic

### 7.1 Reused from the oval [OVAL 7]

The broker as sole owner of the command station's port; the CAN reader; the occupancy engine (stale is occupied); tag to loco identity; the node firmware and commissioning tool; the booster's config (outputs off 100 ms after RailSync stops); power-on as one sequence that proves every district; one stop that wipes speeds and latches; Pi-alive expiry (D-441, D-670); hut 0's lamp. From the multi-train draft as the pattern [MT 3, 5, 10]: route task, driver, whole-leg reservations, train stop and full stop, block guard.

### 7.2 New

| Program | What |
|---|---|
| Section list | One file: sections, legs and through legs, turnouts, heads, districts, **a stand length per section and a length per train**. EX-RAIL, node tables and the good-set table are generated from it |
| Generator | Writes the EX-RAIL script; computes every sequence's byte offset and refuses a build with a start at or above 32,768 [FW 1]; maps aspects to 0 to 31 and checks the range [FW 5]; emits the table of byte offset to sequence that the leak check needs [FW U4] |
| Planner | R2 to R5; one leg per train; **chooses the sense of each beer run** (7.5); day one: clockwise only; long trains clockwise only (2.9) |
| Order desk | Orders from KITT LINK in person or BOS-1 (D-501); one can per trip (D-517) |
| Station link | Station bus driver, states, heartbeats |
| Hatch gate (RONALD's part) | Empties the wellness route, marks it shut, permits CLOSE; writes the zone latches |
| Facing record | 2.4 point 4 |
| Dispatcher change | One dispatch per train, not one in all [DD 5]; its allowlist grows to what the draft needs [MT 11.1] |

### 7.3 Sizing the compact scheme against the firmware's limits

Limits read from the source [FW]: 256 flags for latches and reservations together; every sequence must START below byte 32,768, 3 bytes an opcode, so about 10,900 opcodes; aspect values 0 to 31; one opcode of one task per pass; one serial command per pass; no table limit on sequences, but a compile-time depth that was not in the source.

**Flags.** One scheme, with S sections, T turnouts, H heads, N train slots:

| Use | Per | Phase 1 (S 19, T 8, H 24, N 5) |
|---|---|---|
| Reservation of a section | S | 19 |
| EMPTY latch (RONALD's) and HELD mirror | 2S | 38 |
| Lined closed, lined thrown, throw allowed | 3T | 24 |
| Head reported at proceed | H | 24 |
| Per train slot: driver claim, timer, READY, HALT, three speed limits, RETRY, THRU, CANCEL | 10N | 50 |
| Fixed: move lock, system latches (Pi alive, power, STOPPED, trip, challenge, token and so on) 14, districts 3, hatch zones 4, stations 4, wellness shut 1 | 26 | 26 |
| **Total: 3S + 3T + H + 10N + 26** | | **181 of 256 (71 %)** |

The draft's claim per leg (16 on the oval, 40 here) becomes one claim per train slot; the leg a driver may run is the one whose READY latch its route set. That swap is the main saving and has not been checked against the draft's reasons for per-leg claims.

Full build-out (about S 40, T 14, H 50, N 5, E): 292. **It does not fit.** The scheme reaches about 33 sections.

**Sequences and bytes (E, a sizing, not a listing).**

| Part | Sequences | Opcodes |
|---|---|---|
| One leg: gate and tests 12, reservations of up to 4 sections 12, up to 3 turnouts thrown and proven by `ATTIMEOUT` 18, two heads and their waits 10, READY and its wait 8, release states 15, stopped states 15, cancel 5: route about 95. Driver: claims 8, loop 15 [FW 3], exits 22: about 45. Waits by `ATTIMEOUT`, shared parts by `CALL` [FW 1] | 8 | 140 |
| 32 legs + 8 through legs = 40 | 320 | 5,600 |
| Fixed: guards, stops, clear stop, power on, two hatch gates, timers, shared subroutines | about 60 | about 900 |
| **Total** | **about 380** | **about 6,500 = 19,500 bytes, 60 % of 32,768** |

Long trains add legs of up to 19 sections each (2.9): about 12 more legs of about 250 opcodes (E), about 9,000 bytes: about 28,500 bytes, 87 %. Tight; not counted line by line.

Build-out at about 90 legs: about 40,500 bytes. **It does not fit.** The limit is near 70 legs.

**Passes.** A driver round is 15 passes of its own [FW 3]; with 12 tasks alive (three trains: route, driver and timer each, two guards, one gate at work) a round is 180 passes. The pass time is not measured [MT O4]; the pass mark stays a round of 100 ms or less.

**Serial.** The oval draft: about 3,900 characters a second for 108 latch ids (E) [MT 11.2]. Here about 140 latch ids: about 5,100 characters a second, 44 % of 11,520 (E). One command is parsed per pass [FW 9], so about 360 commands a second need at least that many passes a second. The `</>` listing can hold the loop about 0.2 s [FW 2]: RONALD uses the event lines, not the listing, while any train moves.

### 7.4 Signals on the rails

Two heads at proceed take 14.7 % of rail time on the oval [OVAL 10]. Three trains moving need about six: about 44 % (E). That is the practical limit of this scheme and the first thing to break at four trains.

### 7.5 A beer run, traced both ways (both stations at D)

Every beer train faces clockwise (loco at the clockwise end).

**Clockwise (day one and after).** BEER-01 rests on NW.

| # | Step | Parts | Proof before the next step |
|---|---|---|---|
| 1 | Order at KITT LINK or BOS-1 | BOS-1, station bus, order desk | stored |
| 2 | Gates: power proven, no stop latched, nodes fresh, stations at rest, people present | RONALD, nodes, CAN, hut 0 | true for 10 s (E) [BR 3] |
| 3 | Planner picks BEER-01, clockwise; R2, R5 pass | RONALD | |
| 4 | Leg NW to NE: route takes X-L and NE, throws T-L, waits for lined, sets head TL-F | command station, DCC, node 2, CAN, RONALD's latch | lined fresh; head at proceed |
| 5 | Driver runs at Normal; BD20 X-L, then NE; tags read in order; X-L and NW freed | districts LP to ST | NE occupied, X-L clear |
| 6 | Leg NE to LS: takes X-EL and LS; T-E, LD-N thrown; Slow | nodes 3, 4 | as 4 |
| 7 | Creep, loco first, across the cart's path (rails live: cart at bottom). Stop: car tag at the spot reader, beam pair, speed 0 | dead section, ZN-L | in the spot (2.4 point 5) |
| 8 | "Train at spot"; `GO`; `ACK`, `ARMED` | station bus, elevator | |
| 9 | One can; cart up: rails die; `BEER 1`, `UP`, `TOP`, `LOADED` | fridge, elevator | elevator's own 30 s and 10 s limits |
| 10 | Cart down: `DONE`, `STATE BOTTOM`; rails live | elevator | both |
| 11 | Leg LS to US: X-LU and US; creep; stop in the spot | nodes 5, 6, ZN-U | in the spot, +/-8 mm (O8) |
| 12 | Unloader takes the can (rails die), lets go only on "receiver ready", reports clear | unloader, wall lift | clear; rails live |
| 13 | Lift lowers the can to about 1.05 m; a person takes it and types `TAKEN` | wall lift, keyboard | order closed; train released (D-574) |
| 14 | Legs US to SL, SL to WL, WL to NW | nodes 7, 8, 1 | at rest on NW |

With the recommended pair (load at D, unload at C) step 11 becomes two legs, LS to SL and SL to the siding on the west leg, and step 14 is one leg to NW. No hatch is used in either case.

**The other way round (after that loco's reverse test).** BEER-01 rests on SL, facing clockwise, so it now pushes its can car north.

| # | Step | Note |
|---|---|---|
| 1 to 3 | as above; the planner picks this sense because the train is nearer by it, or the loop is busy the other way | planner owns the choice |
| 4 | SL to UM, then UM to LS through X-LU. It passes unloading on the MAIN (UM), never through the unloader's spot with no can to give | car first, Slow |
| 5 | Arrives at loading car first. If the cart is not down, the loco is on dead rail before the car reaches the cart's path (the long side of Ld) | same spot, same three proofs |
| 6 | Loading as steps 8 to 10 | |
| 7 | **Change of direction.** Leg LS to US, now loco first, forward | |
| 8 | Unloading as steps 12, 13 | |
| 9 | It leaves forward to SL, where it began | two passes of X-LU, one change of direction |

### 7.6 Reverse running (D-702: staged, loco by loco)

- Day one: every train faces clockwise and runs forward. **The pair is coupled elephant style, both units facing clockwise**; back to back would put one unit in reverse (D-693). Beer runs are clockwise only.
- Each loco's recorded reverse test, on the oval, opens the other sense for that loco in R2's table. The model shows "two free, one forward only" has no stuck and no doomed state.
- A pushed can car leads. Every car has resistor wheelsets and a tag (D-702), so the BD20 sees it on live rail and the readers identify it. Beams give the head-end proof at turnouts.
- The pair runs on one consist address (CV19; written by `<w addr 19 value>` [FW 7]; decoder behaviour UNVERIFIED [MT O9]). In reverse 688, with no cab, leads.
- Long trains are not pushed (2.9).
- Limits in force until each test: 3176, 688, 645 forward only at step 24 or less; reverse not approved for 6313 (D-301, D-693).

---

## 8. Single faults

"Full stop" = speeds wiped, all districts off, latched until a person clears it.

| # | Fault | Trains | People and machines | Seen |
|---|---|---|---|---|
| 1 | Short in a district | full stop | none move | RONALD, hut 0 lamp, heads at Stop |
| 2 | A track supply dies | full stop by district lost | none | same |
| 3 | RailSync lead open | booster off in 100 ms; full stop | hatch zones DISTRICT DEAD | same |
| 4 | GFCI trips or mains fails | all stop, rails dead | hatches spring open; lifts hold (D-540); RONALD down unless on a UPS | all dark |
| 5 | Master or ES5 | all stop | all machines safe; fridge compressor still live | stop lamp |
| 6 | Station stop | trains at that spot held by dead rails; others run | that machine stops | stop lamp; RONALD shows it |
| 7 | RONALD dies or hangs | Pi-alive expiry: full stop in 0.5 to 1.0 s (D-670) | stations do nothing without fresh train state | hut 0 lamp |
| 8 | USB to command station lost | as 7 | | same |
| 9 | Node CAN cut, adapter lost, or wrong cable spliced in | nodes beyond go stale: occupied, full stop | | RONALD names the nodes |
| 10 | One node dies or loses 12 V | its sections occupied, heads dark, points held; full stop | | RONALD names it |
| 11 | BD20 lead open | loop-back fails: occupied | | RONALD |
| 12 | Points not proven | no head, no move; route times out in 5 s | | event |
| 13 | Beam blocked at a turnout | no throw (D-204) | | RONALD |
| 14 | Train passes a head at Stop | enters a section it does not hold: block guard, full stop in about 0.5 s; no overlap [MT O2] | | event |
| 15 | Decoder ignores commands | train stop escalates to full stop in 1.5 s [MT 5.4] | | event |
| 16 | Train parts or a car derails | resistor wheelsets keep the section occupied while the car is on live rail; a car off the rails is unseen until tag order fails at the next reader. Catch tray below (L22). A long train makes this more likely (2.9) | a car or can may fall into the tray | **weak** |
| 17 | A car loses a resistor wheelset | unseen when pushed, until a beam | | **only by the check before a session** |
| 18 | Keep-alive loco with unmeasured time on the wellness route | not stopped in D by dead rails | hatch is light and spring-open; contact edge stops its motor | **roster rule only** (decision 6) |
| 19 | Hatch faults | 6.1 | 6.1 | zone state |
| 20 | Cart-at-bottom or unloader-clear switch fails closed | hard hold lost; board and RONALD remain | | **only by test** |
| 21 | Station board hangs | run held; train waits | machine stops (D-540) | heartbeat, 3 s |
| 22 | Station bus cut | trains run; no beer runs beyond the cut; hatches open, zones SHUT | | RONALD |
| 23 | Stop loop wire breaks | as master | | stop lamp |
| 24 | K-M contact welds | the other opens; next start refused | | start refused |
| 25 | Wrong facing recorded | found by the first-leg tag order check before any station is used (2.4 point 4); if missed, the spot reader never reads the car's tag at the spot and no machine moves | none | run held |
| 26 | Spot beams true at a coupler gap | car tag not at the reader: not "in the spot" | no machine moves | leg timeout |
| 27 | Stand-off (planner error) | trains wait; R1 keeps them apart | | leg timeouts |
| 28 | Zone node dies | no "can car at spot": machine does not move; train held at the station | | RONALD |

No part of this design can see: steady DC of one polarity on dead-looking rails; a vehicle that draws no current and stands between beams; mains across both rails. No screen text ever means safe to touch [OVAL 1.3].

---

## 9. Build order

D-582 moves the oval's boards to phase 1 after the oval's tests pass; D-685 and D-691 want the oval perfected as the full layout's stand-in. Read together: the oval is taken apart only when the list below is done. New node boxes can be built meanwhile.

**On the oval first:**
1. Its own build order to the first lap [OVAL 10].
2. Two, then three trains under route task, driver, reservations, both stop levels, block guard [MT].
3. The ten firmware changes of [FW], above all the script size and the pass time during a listing.
4. A dummy build of the phase 1 table: 181 flags, about 380 sequences, size line read at start (O5).
5. Train stop through the booster [MT O5]; back-feed across a district gap, held for 50 s [OVAL F36].
6. Each loco: running current, slowest steady speed, run-on with power cut, pickup base b; each loco's reverse test; the pair's consist; a pushed car with resistor wheelsets through a turnout.
7. A through leg; a leg over several sections with the tail freed section by section.
8. A spot stop to +/-8 mm both ways, with the three proofs; the reader's read range along the track (O8).
9. A dead section of length Ld with a train arriving each way; a dead length D + L with a latched beam cut as the hatch stand-in (tests S1 to S9 of [HATCH]). The oval has no hatch and no siding of these lengths: these are stand-ins [A1 6].
10. A gate task holding a "shut" section with the block guard running.
11. One hatch boundary node with the K4 input; one zone node.
12. The station bus: one Rev H board, one bridge, RONALD's adapter (O4).
13. GFCI leakage with all supplies (O9).
14. Long trains, on a floor loop of 22 in curves before anything at height: 16 passenger cars pulled; 20 box cars pulled; current of the lit train (O2).

**Then on site:** measurements (12.2); the station places settled (O1); shelf, catch trays; track and gaps; power panel, GFCI, stop loop and all nine buttons proven on lamps before anything else is connected [SAF]; buses and the coin test; nodes one by one; CAN; one train at a crawl, forward; stations one at a time with no can; hatches last (their design waits for the report, D-577).

---

## 10. Parts by group (counts only)

| Group | Need | Owned or ordered | Moves over from the oval | New |
|---|---|---|---|---|
| Command station and booster with 15 V 5 A supplies | 2 | 2 ordered (D-687) | 2 | 0 |
| Track power stop | 1 | 0 | 1 | 0 |
| GFCI, panel, K-M pair, safety relay, loop supply, tool outlet, node power switch | 1 set | 0 | 0 | 1 set |
| Stop buttons | 9 (4 master, ES1 to ES5; ES5 with 6 poles) | 0 | 0 | 9 |
| BD20 | 19 | 6 (D-697) | 6 | 13 (D-378 allows 18 after the bench check) |
| Turnouts | 8 | 4 on the oval | track is not named in D-582 | 8 |
| Turnout-type node boxes | 10 + 1 bench | approved, not ordered | 4 + 1 | 6 |
| Zone nodes (D-652) | 2 | 0 | 0 | 2 |
| Servos / point contacts | 8 / 16 | 8 / 16 in hand (D-687) | | 0 / 0 |
| PN532 readers | 24 | 15 ordered | 12 | 9 |
| Tags | 2 per vehicle; about 45 vehicles with both long trains | 50 ordered | | about 40 |
| IR beam pairs | 32 | 0 | 12 | 20 |
| Heads / lamps | 24 / 84 | 0 | 12 heads | 12 heads |
| 12 V supplies | 7 | 3 (D-633, D-634) | 2 | 4 |
| Pi 5, USB isolators, node CAN adapter, hub, keyboard | 1, 3, 1, 1, 1 | 4 isolators ordered (D-686) | all | hub |
| Station bus: adapter, bridges, terminal plugs | 1, 7, 16 | 0 | 0 | all |
| Rev H boards | 3 known | 10 ordered (D-530) | | 0 known |
| Hatch mechanism, safety circuit, KB relay and beam | 2 sets | 0 | | 2, no parts list exists [HATCH 6] |
| Station dead-section relays | 2 | 0 | | 2 |
| Catches below elevator, unloader, lift (L22) | 3 | 0 | | 3 |
| Resistor wheelsets | every car, both end axles (D-702): about 80 with both long trains | 0 | | as counted |
| Wire: 14 AWG bus 50 m; 16 AWG node feed 130 m; 20 AWG 25 m; Cat5e 45 m (CAN) and 25 m (station bus); stop loop pair 70 m (all E) | | | | all |
| Shelf, hangers, catch tray, raceway, spare conduit | by route | | | support list later (D-685) |

The counts do not change with the station places of 2.10; cable lengths do.

---

## 11. Every link, ready to be drawn (D-683)

Three drawings come out of this one list: power (P), data (D), paths (T). Lengths (E) from enclosure E2, both stations at D.

### 11.1 Power links

| Id | From | To | What | Cable | Length | Protection | Owner |
|---|---|---|---|---|---|---|---|
| P1 | Wall receptacle N17 | GFCI | 120 V | cord | 2 m | breaker (unread) | building |
| P2 | GFCI | Panel | 120 V | cord | 0.5 m | GFCI | panel |
| P3 | Panel | Tool outlet | 120 V | inside | | GFCI | panel |
| P4 | Panel, ALWAYS | Pi supply; 7 x 12 V; loop 24 V; hut 0 9 V | 120 V | inside | | panel fuse each | panel |
| P5 | Panel, ALWAYS | K-M | 120 V | inside | | | master loop |
| P6 | K-M | Track power stop | 120 V | inside | | | panel |
| P7 | Track power stop | 15 V supply 1 and 2 | 120 V | inside | | | panel |
| P8 | K-M | 6 station 24 V supplies | 120 V | inside | | fuse each | panel |
| P9 | 15 V supply 1 | Command station | 15 V 5 A | barrel lead | 1 m | supply limit | command station |
| P10 | 15 V supply 2 | Booster | 15 V 5 A | barrel lead | 1 m | supply limit | booster |
| P11 | Command station A | ST bus | DCC, 3.0 A trip | 16 AWG tail, 14 AWG bus | 8 m | board trip | command station |
| P12 | Booster A | LP bus | DCC, 2.0 A | same | 20 m | board trip | booster |
| P13 | Booster B | WL bus | DCC, 2.0 A | same | 20 m | board trip | booster |
| P14 | Command station B | Programming track | DCC, 0.25 A | 20 AWG | 1 m | board trip | command station |
| P15 | Each bus | Each section (19) | DCC through one BD20 | 20 AWG pair | 0.3 m | | section |
| P16 | WL bus | H1 rails, H2 rails, each side | DCC through K4a/K4b and KB | 20 AWG | 1 m | relay contacts, both rails | hatch safety circuit |
| P17 | ST bus | Loading dead section | DCC through the cart relay and ES1 | 20 AWG | 1 m | both rails | elevator, hard-wired |
| P18 | ST bus | Unloading dead section | DCC through the unloader-clear relay and ES2 | 20 AWG | 1 m | both rails | unloader, hard-wired |
| P19 | Each bus | Node taps (24) | DCC | 22 AWG pair | 0.5 m | tap fuse | node |
| P20 | 12 V supply (5) | Turnout-type nodes (10) | 12 V | 16 AWG pair | to 20 m | 2 A fuse each | node |
| P21 | 12 V supply (2) | Zone nodes (2) | 12 V | 16 AWG pair | 8 m | fuse | zone node |
| P22 | Station 24 V supply (6) | Its machine, through its stop | 24 V | 16 AWG pair | 3 to 12 m | fuse; stop pole | station |
| P23 | Loop 24 V | 4 master buttons, ES5, safety relay, K-M coils | 24 V, 0.1 A | 22 AWG pair | 70 m round | fuse | master loop |
| P24 | ES5 | Hatch 1 and hatch 2 motor loops and safety supplies | 4 poles | 4 pairs | 2 to 8 m | | hatch safety circuit |
| P25 | Fridge receptacle (own circuit, own GFCI) | Fridge compressor | 120 V | cord | | building | building; not ours |

### 11.2 Data links

| Id | From | To | Signal | Cable and connector | Length | Address | Timing | Owner of the truth |
|---|---|---|---|---|---|---|---|---|
| D1 | Pi | Command station | USB serial 115,200 | USB through isolator 1; made lead, no 5 V | 1 m | /dev/kitt/csb1 | Pi alive each 100 ms; expiry 0.5 to 1 s | broker |
| D2 | Command station | Booster | RailSync | 22 AWG pair, under 0.5 m | 0.4 m | | off 100 ms after the last packet | command station |
| D3 | Command station | Every node, by the rails | DCC accessory and aspect packets | taps P19 | | turnouts 101 to 108; heads node x 10 + 1 to 3; aspect 0 to 31 | sent once, never repeated from store | command station |
| D4 | Nodes 1 to 12 | Pi | CAN 125 kbit/s, listen-only at the Pi | Cat5e, **RJ45**, daisy chain; adapter through isolator 2 | 45 m | class x 64 + id | state each 100 ms; stale 250 ms | node |
| D5 | Pi | Stations 1 to 7 | RS-485, 19,200 | Cat5e, **3-pole screw plug**; adapter through isolator 3; bridge at each station | 25 m | 1 to 7 | asked each 0.5 s; silent 3 s = unknown | station |
| D6 | Station bridge | Station board | isolated serial | board's J5 | 0.2 m | | | station |
| D7 | Pi | Hub: keyboard, hut 0 (through isolator 4) | USB | USB | 1 m; keyboard to 5 m | | | RONALD |
| D8 | BD20 | Node input | logic level with loop-back | 3 wires | to 2 m | section | fresh 250 ms | node |
| D9 | Reader | Node serial port | serial | 4 wires | to 2 m | tag id | read sent 3 times | node |
| D10 | Beam | Node | 38 kHz | 3 wires | to 1 m | | change in 20 ms | node |
| D11 | Hatch safety circuit | Hatch node D4, D5 | K4 rest contacts, KB state, through optos | 2 pairs | 1 m | | 250 ms | hatch safety circuit |
| D12 | Zone node | Elevator board; unloader controller | "can car at spot", one wire each, through an opto | pair | 1 m | | level | zone node |
| D13 | Wall lift | Unloader controller | "receiver ready", two switches in series | pair | 1 m | | level | wall lift |
| D14 | Each stop button | Its station board (show only) | third pole | pair | 1 m | ES1 to ES5 | | hard-wired stop |
| D15 | Cart-at-bottom switch | Loading relay coil | 24 V | pair | 1 m | | | elevator |
| D16 | Person | Hatch reset, K-M reset | push buttons | | | | | person |

### 11.3 Paths (every way a train can go; to be checked against the path map of D-706)

Nodes are stands; an edge is a leg, run either way. Through legs are marked.

NW - NE (X-L). NW - WLo (X-L). WLo - WR (H1). WR - WE (H2). NE - LM, NE - LS, WE - LM, WE - LS (X-EL). LM - UM, LM - US, LS - UM, LS - US (X-LU). UM - SL, US - SL (X-U). SL - WL (X-S). WL - NW (X-W). Through: LM - SL and LS - SL, each by UM or by US (X-LU, the stand, X-U). 16 edges and 4 through edges; 40 directed legs. Long trains: chains between SL, NW, WLo and WR over the stands they cannot rest in, by LM and UM only. Later: X-W and X-S each gain a third edge to the west, and WL gains the wye's turnout.

### 11.4 Contradictions between the documents, with the resolution used

| # | Between | Contradiction | Resolution |
|---|---|---|---|
| C1 | [ST 6.7], [OVAL 4.6] | 14 AWG bus; the plug takes 16 AWG | 14 AWG bus, 16 AWG tail |
| C2 | D-267, D-695, [HATCH], [SAF], D-400 | Stations on USB at 6 to 12 m; Pi sockets full; CAN may not send; J5 is one-to-one | Station bus with a bridge per station (5.4); O4 |
| C3 | [HATCH 3], D-701 | "No propelling through a hatch"; drivable both ways | Dead length D + L with K4 and the latched beam cut (6.1); not for long trains at hatch 2 (2.9) |
| C4 | [BR 1.3], [MT O3] | Stop beam "read by the CSB1 itself"; every sensor through the Pi; no free pin | The draft is right; zone node helps by wire (6.3) |
| C5 | D-554, D-699, D-704 | Junction west with reverser; east without; a wye later brings a reverser back | D-699 for phase 1; wye allowance in 2.8 |
| C6 | D-301, D-693, D-701 | Forward only; either way | D-702: staged loco by loco (7.6) |
| C7 | [MT 10, 11], [FW], this size | The oval's scheme overflows 256 flags and 32,768 bytes | Sized scheme of 7.3; fits phase 1, not the build-out (O5) |
| C8 | [BR 1.1], D-670 | Leg finishes with the Pi offline; Pi-alive expiry is a full stop | D-670 wins |
| C9 | D-509, D-518, [HATCH 2.7] | Station stops cut motor power only; reach of the room button | Section 4; decision 4 |
| C10 | D-582, [OVAL 4.2] | 12 V supply place open | Proposal: in the enclosure (3.6) |
| C11 | D-700, D-698, D-506, [ST 6.6], [A1 B1] | 1.5 m and 1.2 m; more room; bypass; dead section between clearance points | 2.4, 2.10; decision 3; O3 |
| C12 | D-549, [SZ], D-706 | Stations on the room side of the east leg; twelve units stand there; four places now allowed | 2.10; O1 |
| C13 | [ST 6.1], [ST 7] | Hatch 1 headroom 216 or 316 mm | Measure |
| C14 | D-523, station designs | Rail 2.30 m; stations drawn at 2.40 m | Open (O10) |
| C15 | [DD 5, 2], [MT 9.2, 11.1] | One dispatch at a time, three commands; one leg per train, many commands | The draft's needs win |
| C16 | [SAF], D-580 | Two people; one person | Two until the wording is approved |
| C17 | D-542, D-331, D-327 | No GFCI receptacle in the fit-out; GFCI for layout and tool outlet | Our own in-line GFCI and tool outlet |
| C18 | D-687, D-440 | Two boards under one part name; one must be a booster | Assumed either can be; check on arrival |
| C19 | D-574, draft 1 | `TAKEN` on the keyboard releases the train; draft 1 dropped the keyboard and released on "unloader clear" | D-574 (6.3); decision 5 |
| C20 | D-652, draft 1 | Zone node on its own supply; draft 1 left it out of every sum | Counted everywhere |
| C21 | D-524, [BR], draft 1 | Wall lift not joined to the trains; the run ends at 1.05 m | "Receiver ready" row; O7 |
| C22 | D-703, D-701, [ST L13] | 4 m and 5 m trains; every part drivable either way; 22 in curves and sidings for 0.45 m trains | 2.9; decision 8 |
| C23 | Rule L21, the first owner sketch | Pickup reachable without entering the wellness room; fridge and elevator drawn inside it | B not advised (2.10) |
| C24 | docs/full-size-layout.md | Says no floor plan, 100 ft, a track lift, a wye tail as the reversing section | Stale; needs an update PR |
| C25 | [SAF] "never enter an occupied block", D-693 | Coupling 645 to 688 enters an occupied block | By hand, stop within reach, outside automatic running |

---

## 12. Decisions and measurements

### 12.1 Owner decisions

| # | Question | Options | Advice |
|---|---|---|---|
| 1 | Lounge junction | eastbound, no reverser (D-699) / westbound with a reversing section (D-554) | D-699 |
| 2 | Where loading and unloading go (2.10) | load at D and unload at C / both at D with the twelve units moved / another pair | Load at D, unload at C. Fall-back: both at D |
| 3 | Station dead sections, if both stations stay at D | dead rails out to the frog gaps in 1.5 m sidings / 1.67 m each (does not fit 3.1 m) | The first, after the trains are measured. Not needed with the recommended pair |
| 4 | Station stops also kill the rails at their spot; ES5 also opens the master loop; the unloader gets a dead section like loading | yes / no, each | Yes to all |
| 5 | What releases the train at unloading | `TAKEN` (D-574) / unloader reports clear | D-574 as it stands for phase 1 |
| 6 | Locos with a keep-alive on the wellness route | barred / allowed after a measured, set run-on time | Barred until measured |
| 7 | Enclosure place | E2, pool table room / E1, print area | Follows decision 2: the keyboard must be in sight of the pickup (D-574). E1 with unloading at C; E2 with unloading at D. Waits for the report (D-543) |
| 8 | Long trains and "either direction" | (a) long trains run one way only in phase 1 and are never pushed; (b) a locomotive at each end; (c) wait for the wye | (a). And a floor test of 16 cars on 22 in curves before PASS-01 is promised to anyone |

### 12.2 Measurements, one person, one visit, a tape measure

Trains, on a table:
- M1. Length over couplers: 6313, 3176, 645, 688, the pair coupled, a can car, each beer train coupled, one box car, one passenger car (gives L and c).
- M2. Each loco: nose to the last pickup wheel (b). Can car: coupler face to can centre; width and height with the can lying along the track (P).
- M3. Does 688 have a motor and pickups? Does any loco have a keep-alive? Are the passenger cars lit? What minimum radius do their boxes state?

Station places:
- M4. D: the twelve units: height, depth, door width, first and last edge from the wellness room wall; where the duct band starts and ends along the wall; free depth into the room at 2.3 m height.
- M5. C: straight length outside the kitchen wall; clear height from 2.30 m to the beam; floor space and door swings below.
- M6. A and B: straight length at each; hatch 1 and hatch 2 wall thickness; clear height above 2.30 m at each hatch.
- M7. Beam soffit and ceiling height at each corner of the loop and at the west leg's wall crossing. The elevator's height above the rail, from its drawing.

Elsewhere:
- M8. Wellness room wall to corridor wall along the east wall.
- M9. Corridor wall lockers: height, depth, door width (the south leg at 1.1 m).
- M10. Lounge leg: north straight to hatch 1 along the wall.
- M11. Along the route from E2 and from E1 to: hatch 1, hatch 2, D, C, the far corner.
- M12. Breaker label for N17; which K receptacles are GFCI type.

---

## 13. Where each finding of attack 1 is met

| Finding | Met in | How |
|---|---|---|
| B1 dead section does not fit | 2.4, 2.10, 6.2, O3, decisions 2 and 3 | Formula F2 with the pickup base. Fits strictly with one station per straight (recommended pair); with both at D only by the frog-gap rule. Waits for the owner and the measurements |
| B2 in-spot true at the coupler gap | 2.4 point 5, 6.2, 6.3, 2.7, faults 25, 26, D12 | Car tag at the spot reader first, then beams, then speed 0; hard "can car at spot" input to the machine |
| B3 dead hatch zone has two readings | 5.2, 6.1, 7.3, D11 | Four reported zone states; gate task holds a zone that is not LIVE; start with the wellness route shut; SHUT is not a full stop |
| B4 the pair cannot pass unloading | 2.6, 7.2, 7.3, 11.3, phase1_model_v2.py | Through leg as a leg kind, counted; stand list per train in the model; table and summary corrected; R4 |
| S1 tool outlet | 3.1, 3.5 | On the load side of the GFCI |
| S2 room stop, reach, one person | 4 | ES5 with four direct poles and the master loop; three more master buttons; two people until D-580's wording |
| S3 cut-out length | 6.1 | D + L, shared with the stands |
| S4 station link described two ways | 5.4, 3.1 | Bridge and rated barrier at each station; J5 corrected; unread boards and BOS-1 named as open (O4) |
| S5 keyboard and release | 5.4, 6.3, decisions 5 and 7 | Keyboard stays; `TAKEN` releases, per D-574 |
| S6 zone nodes | 2.7, 3.1, 3.2, 5.3, 10 | In every sum |
| S7 hand-over and catches | 6.3, 2.5, 10, O7 | "Receiver ready" row with owner; three catches. The mechanism itself is not designed |
| S8 beer run one way only | 7.5, 7.2 | Second trace; planner owns the sense |
| S9 earth and what stays live | 3.1, 4 | Earth paragraph; fridge and servo rails in "stays alive"; node power switch |
| S10 "every fault is seen" | 1.3, 8, decision 6 | Reworded with the four exceptions |
| S11 what later phases tear out | 2.8, 3.3 | Built now: full turnouts at T-W and T-S, the T-Y place, stations on the 3 A output, raceway, conduit, panel. Named limits: boosters, flags |
| S12 diagrams | 11.1 to 11.3 | One list of every link for power, data and paths. The drawings themselves are not made here |
| M1 toe to toe | 2.3 | Corrected |
| M2 table size | 2.6 R2 | 1,320 to 95,040 rows |
| M3 supply count | 3.1, O9 | 18 |
| M4 RONALD | throughout | Used |
| M5 heads facing each other | 2.7 | Four F heads left out; column renamed |
| M6 R5 in a 2 A district | 3.3 | Stated; stations moved to 3 A |
| M7 P2 arithmetic | 1.2, 1.4, 2.4 | Redone with 3.1 m |
| M8 12 V place is a proposal | 3.6 | Marked |
| M9 digests | header | Said what was read at source |
| 5.1 staging | 2.4 point 4, 7.6 | Facing proof before power and on a safe first leg; pair elephant style; clockwise beer runs on day one |
| 5.2 station bus ends | 5.4 | Bridge, isolation decided, connector family differs, nothing else on the cable |
| 5.3 hatch beams | 6.1 | Both channels, latched, tested at each close, Slow, lengths |
| 5.4 unloading length | 2.4 | Formula; through leg regardless |

**Findings I could not fully meet:** B1 (closed only by a station move or by the owner's yes to dead rails out to the frog gaps, and on unmeasured trains); S4 and 5.2 in part (no bridge part chosen; four controllers unread); S7 (the hand-over mechanism belongs to a design I did not read); S12 (the list is here, the drawings are not). The late inputs D-703, D-704 and D-706 are answered by estimates and one quick model only (2.8, 2.9, 2.10); they have not been attacked, the path map was not read, and the main tables still describe both stations at D.

---

## Files

- This file: %USERPROFILE%/Ron/out-2026-12-24/full-size-phase1-system.md
- Draft 1: %USERPROFILE%/Ron/out-2026-12-24/full-size-phase1-system-draft1.md
- Models (run with `py -3`): %USERPROFILE%/Ron/out-2026-12-24/phase1_model_v2.py, %USERPROFILE%/Ron/out-2026-12-24/phase1_long_trains_model.py, %USERPROFILE%/Ron/out-2026-12-24/phase1_both_ways_model.py
