> DRAFT 1, first full draft, not reviewed or attacked yet (D-683, D-699 to D-701). All sizes are estimates. Do not build, buy or quote from it.

# KITT full-size layout, phase 1: one system on paper

Written 2026-12-24 for the coordinator, for the stakeholder meeting (D-683, D-685). Paper only. Nothing was bought, built, wired, powered, posted or edited in a repository (D-215, D-451).

**How to read it.** (E) marks a length or figure estimated by me from the study's coordinates or by ratio from the oval; nobody has measured the site (D-685). UNVERIFIED marks a fact nobody read from the maker or measured. A key in square brackets names the source: [OVAL n] = test-oval-system.md section n; [MT n] = multi-train-logic-draft1.md section n; [ST n] = full-size-layout-study-2026-12-22.md section n; [FS n] = docs/full-size-layout.md; [BR n] = docs/beer-delivery-runs.md; [DD n] = docs/dispatch-design.md; [SAF] = docs/SAFETY.md; [HATCH n] = docs/wall-hatches.md on PR #267; D-nnn = decisions.md. Most source files were read for me by four helper agents who returned digests with section numbers; I did not re-read each figure at its source. Treat every quoted figure as "as digested".

**Changes received while writing, all applied:** D-700 (loading and unloading stay on the room side of the east leg, about 1.5 m and 1.2 m with turnouts (E)); the west leg's place is open (kitchen side of W2, just west of W2, or over the island); D-701 (every part, expansion included, must be drivable in either direction). D-699 (T-L faces eastbound, no reversing section) is used and is not final until the other owner agrees; D-554's version is named as the alternative in 2.7.

---

## 1. Summary

### 1.1 The answer

Phase 1 can be defined as one system on paper, and this file does it: 11 standing sections, 4 turnout throats, 2 hatch zones, 3 power districts on the two boards already ordered, 10 node boxes of the oval's type on one CAN bus, one layout power panel with a GFCI and a master stop, and the motion rules of the multi-train draft extended to two-way running. The oval's node is already a two-way design (three heads, three beams and three readers at every turnout), so D-701 adds no new kind of box.

It does NOT yet work as a whole. Nine open problems stand between this paper and a system that would work. None of them was solved by dropping a required behaviour. They are listed first.

### 1.2 Open problems (most serious first)

| # | Problem | Why it blocks | Ways out |
|---|---|---|---|
| P1 | **No data link exists for the stations and hatches.** Every station board (elevator, unloader, wall lift, fridge, two hatches, BOS-1) is designed to hang on the Pi by USB (D-267, D-695), each behind its own isolator. From either enclosure place the hatches are 6 to 12 m away [ST 6.7] and [HATCH] says its link is "beyond one USB segment". The Pi has four USB sockets and the oval fills all four [OVAL 10]. The CAN adapter is listen-only by decision (D-400), so the Pi cannot command anything over the node bus. | Without it there is no GO to the elevator, no CLOSE to a hatch, no state back. | A second, separate "station bus" (5.4). Needs a decision and a check that the Rev H board can join it (UNVERIFIED). |
| P2 | **The east leg is too short for what is on it, on estimates.** Straight track between the two corner curves is about 2.6 m (E). T-E, a 1.5 m loading siding and a 1.2 m unloading siding need about 2.96 m (E) end to end. | The host's "squished" (D-698) is real: about 0.36 m short (E). | Peco medium turnouts on the two sidings (saves about 0.16 m, E), T-E moved north onto the wellness line, or a tape measure showing more room. See 2.4. |
| P3 | **The 1.2 m unloading siding cannot hold a beer train clear of its turnouts, on estimates.** Clear standing length about 0.46 m (E); a beer train needs 0.52 m (E) [MT 4.4]. Short by about 6 cm. | The tail fouls a turnout, so nothing can pass a train that is unloading. D-506 asks for sidings "so others can bypass". The move to the south leg was refused (D-700), so the length is the only lever. | 1.3 m, or medium turnouts at 1.2 m (just fits, E). If neither: accept no bypass at unloading; the model shows three trains still run (2.6), but see P4. |
| P4 | **Forward-only locos (D-301, D-693) and two-way running (D-701) collide.** No train can be turned once D-699 stands. So "the other direction" is a loco running in reverse, which no loco is approved for. With forward-only trains facing opposite ways, the model finds states that can never recover; with the wellness route shut and no bypass at unloading, opposite-facing forward-only trains cannot share the layout at all (2.6). | Two-way running is not available on day one. | Stage it: day one all trains face the same way and run forward; two-way running opens loco by loco after each loco's recorded reverse test. The track, signals and logic are two-way from the start. |
| P5 | **A pushed can car arrives before its loco.** A track cut-out (hatch K4, loading cut-out D-506) stops a loco when its pickups reach the dead rails. A can car pushed ahead is already 0.13 m (E) or more inside. [HATCH 3] therefore says "no propelling through a hatch", which D-701 now overrules. | The hard-wired protection is too short for reverse running. | Each cut-out section at least as long as the longest unpowered length pushed, plus stopping distance, plus margin, on both sides (6.1). The section between hatch 2 and T-E is about 1.6 m (E) and may not hold that plus a stand. |
| P6 | **The command station's flag space and serial link are too small if the oval's scheme is copied one to one.** The draft uses 139 of 256 EX-RAIL flags for 6 blocks and 16 legs [MT 10]; phase 1 has 17 blocks and 32 legs, about 350 flags by ratio (E). The Pi's latch refresh uses 34 % of the serial link on the oval (E) [MT 11.2]; by ratio about 85 % here (E). | Reservations and latches are the heart of "the CSB1 is the sole authority" [SAF]. | Count again with a compact scheme (7.3); read the firmware's flag limit; send changes plus a rolling refresh. Must be proven on the oval first (section 9). |
| P7 | **Stop accuracy at the unloader.** It needs +/-8 mm [ST 4.4]. Every sensor reaches EX-RAIL through the Pi [MT O3], reaction about 250 ms (E). At the crawl of 51 mm/s that is 13 mm before braking. | The can misses the machine. | Final approach at 15 mm/s or less (UNVERIFIED that the locos run that slowly), or the spot beam read by the node that also drops a local cut-out. See 6.3. |
| P8 | **GFCI leakage.** One GFCI (D-331) in front of about 14 switch-mode supplies. Each leaks a little to earth (figure UNVERIFIED). A class A GFCI trips at about 5 mA. | Nuisance trips stop the whole layout, Pi included. | Two-pin (class II) supplies where possible, measure the sum, split onto two GFCIs if over 2 mA (3.5). |
| P9 | **Nothing in the motion logic has been attacked or run.** The multi-train draft is a first draft [MT]; 11 of its own open problems (O1 to O11) apply here unchanged; 51 oval facts are UNVERIFIED [OVAL 13]. | Paper only. | Section 9: what the oval must prove first. |

### 1.3 What works as a whole, if P1 to P9 close

- Three trains (6313 with its can car, 3176 with its can car, 645 coupled with 688) run on the loop and the wellness route without ever sharing a section and without getting stuck, in either direction, for every placement and every order of moves (model, 2.6).
- A beer run from order to return crosses every part with a named owner for each step (7.5).
- Every single fault in section 8 ends in a stopped train or a stopped machine, and is seen.
- Stops are hard-wired and none passes through the Pi (section 4).
- Later phases join at T-W and T-S without changing a rule: they add sections, nodes and a district (2.8).

### 1.4 The range it holds for

| Quantity | Phase 1 as drawn | Holds up to | What breaks first beyond that |
|---|---|---|---|
| Main loop | about 76 ft (23 m) [ST 6.3c]; my sum from coordinates is about 71 ft (E) | 30 m of bus run per district in 14 AWG, 19 m in 16 AWG, for 1 V drop at 2 A (3.4) | Voltage drop on the longest district, then the count of districts (only 3 outputs owned) |
| Trains | 3 (4 locos) | 5 by the track model (2.6); about 3 by rail time for signal aspects (7.4) and by district current (3.3) | Aspect refresh on the rails, then district current, then EX-RAIL pass time [MT O4] |
| Train length | 0.45 m (E) longest [MT 4.4] | 0.59 m in the 1.5 m siding; 0.29 m in the 1.2 m siding (E) | The unloading siding (P3) |
| Node boxes on CAN | 10 | about 30 at the oval's frame rates (5.3); 63 by the address scheme | Bus load, then addresses |
| CAN cable | about 40 m (E) | about 180 m for 20 nodes [ST 6.7, L-117] | Not close |
| 12 V node feed | up to 20 m (E) | 25 m in 16 AWG for 0.9 V drop (3.6) | Move supplies out along the route |
| USB | 2 m inside the enclosure | 5 m | P1 |

---

## 2. Track sections and signals

### 2.1 The route

Main loop: north straight, east leg, south leg, west leg. Wellness route: leaves the north straight at T-L (between grids 7 and 8 [ST 6.3b]), lounge, hatch 1, wellness room, hatch 2, joins the top of the east leg at T-E. "Clockwise" below means: north straight eastbound, east leg southbound, south leg westbound, west leg northbound, and on the wellness route from T-L to T-E. Every section may be run either way (D-701).

```
            T-W           T-L                       (hatch 1)
   +---------o----- NW ----o------ NE ------+   WLo ..[H1].. WR
   |         .             \________________|______ lounge    |  wellness room
   WL  west leg             wellness route  |               [H2]
   |  (place open)                         T-E <---- WE ------+
   |                                   [X-EL]
   |                                 LM  |  LS  loading (elevator, fridge)
   |                                   [X-LU]
   |                                 UM  |  US  unloading (unloader, wall lift, BOS-1)
   |                                   [X-U]
   +---------o--------- SL -----------------+
            T-S          south leg
```

### 2.2 The rule for where trains wait

The oval taught that a stand must hold the longest train clear of its turnouts [MT 4.4, O1]: clear length needed = beam offset + beam offset + train + 60 mm. With beams 55 mm inside the clearance points: 0.52 m for a beer train (0.35 m, E) and 0.59 m for the coupled pair (0.42 m, range 0.40 to 0.45, E). No train length has been measured (D-644, D-696).

Phase 1 follows the draft's "plan C", the only plan that ran every mix of long and short trains [arc_stand_model.py]: **each turnout, or each back-to-back pair of turnouts, is its own short section in which no train ever stops.** Trains wait only in stands. A stand is a plain piece of track between two such sections.

Turnout size: Peco SL-E88/E89 [ST L13], about 258 mm long, 12 degrees (UNVERIFIED, from memory, not read at the maker). From the end of the turnout a siding needs about 0.11 m (E) more before the two tracks are clear of each other. So a siding of overall length S has clear length about S - 0.74 m (E).

### 2.3 Section table (west leg on the kitchen side; other places in 2.9)

Lengths are (E). District: M = CS-MAIN, A1 and A2 = booster. Each section has one BD20 on its red feeder (D-213). "Readers" are PN532 (D-446), one at each end of a stand (D-409). Heads are named by the node that shows them (2.5).

| Section | Kind | Length (E) | Purpose | Detector | Readers | Signals into it | District |
|---|---|---|---|---|---|---|---|
| NW | stand, running | 3.0 m | North straight, T-W to T-L | BD20-NW | 2 | TW head E, TL head F | M |
| X-L | turnout section (T-L) | 0.26 m | Chooses main or wellness. Toe to the west (D-699) | BD20-XL | 0 | TL heads F, M, S | M |
| NE | stand, running | 4.3 m | North straight east end and corner. Passing place with the wellness route | BD20-NE | 2 | TL head M, TE head M | A1 |
| X-EL | turnout section (T-E and LD-N, toe to toe) | 0.52 m | Joins NE and WE to the loading pair | BD20-XEL | 0 | TE heads F, M, S; LDN heads F, M, S | A1 |
| LM | stand, main | 0.76 m clear | Through track beside loading | BD20-LM | 2 | LDN head M, LDS head M | A1 |
| LS | stand, siding, station | 0.76 m clear (1.5 m overall, D-700) | Loading spot under the elevator. Dead cut-out section inside it (D-506) | BD20-LS, plus spot beams in the dead part | 2 + 1 at the spot | LDN head S, LDS head S | A1 |
| X-LU | turnout section (LD-S and UL-N, heel to heel) | 0.52 m | Joins the loading pair to the unloading pair | BD20-XLU | 0 | LDS and ULN heads | A1 |
| UM | stand, main | 0.46 m clear | Through track beside unloading. Holds a lone loco only (P3) | BD20-UM | 2 | ULN head M, ULS head M | A1 |
| US | stand, siding, station | 0.46 m clear (1.2 m overall, D-700) | Unloading spot at the unloader. Beer train does not clear (P3) | BD20-US, spot beams | 2 + 1 at the spot | ULN head S, ULS head S | A1 |
| X-U | turnout section (UL-S) | 0.26 m | Joins the unloading pair to the south leg | BD20-XU | 0 | ULS heads F, M, S | A1 |
| SL | stand, running | 6.9 m | South-east corner and south leg to T-S | BD20-SL | 2 | ULS head F, TS head E | M |
| WL | stand, running | 4.4 m | South-west corner, west leg, north-west corner | BD20-WL | 2 | TS head W, TW head W | M |
| WLo | stand, running | 6.4 m | Lounge leg, T-L to hatch 1 | BD20-WLo | 2 | TL head S, H1 head W | A2 |
| H1 | hatch zone | cut-out each side + wall (117.5 mm [HATCH 1]) | Hatch 1. No train stops here. Rails dead unless hatch proven open | BD20-H1 (reads only when live), 2 beams | 0 | H1 heads W and E | A2 through K4 |
| WR | stand, running | 6.0 m | Wellness room, between the hatches | BD20-WR | 2 | H1 head E, H2 head N | A2 |
| H2 | hatch zone | as H1 | Hatch 2 | BD20-H2, 2 beams | 0 | H2 heads N and S | A2 through K4 |
| WE | stand, running | 1.6 m (P5) | Hatch 2 to T-E | BD20-WE | 2 | H2 head S, TE head S | A2 |

Totals: 11 stands, 4 turnout sections, 2 hatch zones = 17 detected sections, 17 BD20, 24 readers. Loop sum 21.8 m (71.6 ft, E) against the study's "about 76 ft"; wellness 14 m (46 ft) [ST 6.3b].

T-W and T-S are plain block boundaries in phase 1, each with a boundary node (2.5). A turnout dropped in there later needs no new box, only a servo and frog relay fitted to the box already there. That is the growth choice (D-569).

### 2.4 What the sidings hold, and what that does to a beer train's stop

| Siding | Overall (D-700, E) | Clear (E) | Longest train it holds clear, beams at 55 mm | 6313 or 3176 with can car (0.35 m, E) | 645 + 688 (0.42 m, E) |
|---|---|---|---|---|---|
| Loading | 1.5 m | 0.76 m | 0.59 m | fits, 0.24 m spare | fits, 0.17 m spare |
| Unloading | 1.2 m | 0.46 m | 0.29 m | does NOT fit, 0.06 m short | does not fit |
| Unloading, medium turnouts (219 mm, UNVERIFIED) | 1.2 m | 0.54 m | 0.37 m | fits, 0.02 m spare | does not fit |
| Unloading at 1.3 m | 1.3 m | 0.56 m | 0.39 m | fits | does not fit |

What it does to the stop:

1. The train enters through the curved leg of a turnout, so the whole approach is at Slow or less [MT 2.2].
2. In the loading siding there is about 0.24 m of slack. The can car's spot can sit anywhere in the middle 0.24 m.
3. In the 1.2 m unloading siding there is no slack at all. The stop spot fixes the train's place to the millimetre, and on the estimates the tail still stands on the turnout. The route task then stays in its state C, holding the turnout section [MT 3.3], and nothing passes on UM.
4. The creep into the spot is short: at most 0.46 m. That is enough to slow from Slow (103 mm/s) to creep.
5. **Which end stops at the spot.** With D-699 no train can ever be turned. So a train put on the track with its loco at the clockwise end keeps it there for ever, whichever way it is driven. Rule: every beer train is put on with the loco at the clockwise end, can car behind, and that facing is recorded (D-693). Then the can car stands at the same place at each machine for both directions of arrival, and one stop spot per station serves both. Arriving clockwise the loco leads; arriving the other way the loco pushes the can car in.
6. The stop sensor is a pair of beams 8 mm apart (E) at the loco-nose edge of the train's footprint. "In the spot" = inner beam blocked and outer beam clear. Arriving nose first, the train stops when the nose blocks the inner beam. Arriving car first, the whole train passes both beams and stops when the nose uncovers the outer one. The same pair, the same end state, both directions.
7. If trains could face either way (D-554's alternative, or a person placing one the other way round), each siding would need both footprints: 0.57 m clear plus beams, so 1.5 m overall at loading (just) and about 1.5 m at unloading.

East leg fit (P2): T-E 0.26 + loading 1.5 + unloading 1.2 = 2.96 m (E) against about 2.6 m of straight (12.2 ft between the north straight and the south leg [ST 6.3b, inferred], less two 22 in curves [ST L13]). "Every turnout sits on straight track" [ST 6] is kept.

### 2.5 Nodes and signals, both directions

Every turnout has one node of the oval's type (D-387, D-408) with three heads: F facing a train that comes to the toe, M and S facing trains that come along each heel leg [OVAL 2.4]. That already covers both directions. A plain boundary (T-W, T-S, each side of a hatch) has the same box with no servo and two heads, one for each direction.

| Node | Place | Heads | Beams | Readers on its 3 ports | BD20 inputs (2) |
|---|---|---|---|---|---|
| TC-TL | T-L | F, M, S | 3 | NW east, NE west, WLo south | X-L, NW |
| TC-TE | T-E | F, M, S | 3 | NE east, WE south | NE, WE |
| TC-LDN | LD-N | F, M, S | 3 | LM north, LS north | X-EL, LM |
| TC-LDS | LD-S | F, M, S | 3 | LM south, LS south, LS spot | LS, X-LU |
| TC-ULN | UL-N | F, M, S | 3 | UM north, US north, US spot | UM, US |
| TC-ULS | UL-S | F, M, S | 3 | UM south, US south, SL east | X-U, SL |
| BN-TS | T-S place | 2 | 2 | SL west, WL south | WL |
| BN-TW | T-W place | 2 | 2 | WL north, NW west | spare |
| BN-H1 | Hatch 1 | 2 | 2 (tail proof each side) | WLo north, WR west | WLo, H1 |
| BN-H2 | Hatch 2 | 2 | 2 | WR south, WE north | WR, H2 |

Ten boxes. 17 BD20 on 20 inputs. 24 readers on 30 ports. The four spot beams (two per station) go to the zone node of each beer siding (D-652; its design was not read by me, UNVERIFIED).

**What two-way running adds**, against a one-way phase 1:

| Item | One way | Both ways | Added |
|---|---|---|---|
| Signal heads | 13 | 26 | 13 |
| Lamps (F head 6, others 3 [OVAL 6.3]) | 48 | 96 | 48 |
| Readers | 13 | 24 | 11 |
| Beams | 26 | 30 | 4 |
| Mega pins per node | no change: the oval node already has all 12 lamp pins, 3 beams, 3 reader ports | | 0 |
| Node boxes | 10 | 10 | 0 |
| Hatch cut-out sections | 2 | 4 (already in [HATCH 3]) and longer (P5) | 2 |
| Stop spots per station | 1 | 1 (2.4 point 5) | 0 |
| Legs in the logic | 16 | 32 | 16 |
| Loco tests | forward | forward and reverse, each loco, and the pair | 4 tests |

### 2.6 Three trains do not get stuck: the model

File: `phase1_both_ways_model.py`, beside this one. It lists every placement of the trains on the stands and every single move, and checks three things: states with no legal move; states from which some train can never again reach some stand ("doomed"); and the "good set", the states inside which every train can reach every stand for ever.

| Case | Stands | 3 trains, any direction | 3 trains forward only, same way | 3 trains forward only, mixed ways |
|---|---|---|---|---|
| Phase 1 as in 2.3 | 11 | 990 states, 0 stuck, 0 doomed | 0 stuck, 0 doomed | 10 stuck, 110 to 122 doomed, good set 762 of 990 |
| No train rests in the wellness room | 10 | 720, 0, 0 | 0, 0 | 8 stuck, good set 580 of 720 |
| Unloading has no bypass (P3 not fixed) | 10 | 720, 0, 0 | 0, 0 | 12 stuck, good set 430 of 720 |
| Wellness route shut (a hatch closed) | 8 | 336, 0, 0 | 0, 0 | 10 stuck, good set 200 of 336 |
| Wellness shut AND no bypass at unloading | 7 | 210, 0, 0 | 0, 0 | **good set empty: cannot run** |
| With a north passing siding inside the loop (D-698 item 2) | 12 | 1320, 0, 0 | 0, 0 | 8 stuck, good set 1158 of 1320 |
| 4 and 5 trains, any direction, as in 2.3 | 11 | 0 stuck, 0 doomed | | |

**Where trains can pass in phase 1.** (a) LM beside LS. (b) UM beside US, once P3 is fixed. (c) NE beside the whole wellness route: the wellness route is a second way round between T-L and T-E, 14 m long against 4.3 m. There is no passing place on SL, WL and NW: about 14 m of single line.

**Head-on.** Two trains can never be in one section: a leg is taken whole or not at all, by `IFRESERVE` on the command station [MT 3.2], and each section has one holder. So "head-on" means two trains at rest, each wanting the other's section. The rules that keep that from lasting for ever:

- **R1, whole leg.** A route task takes its turnout section and its destination stand together, or nothing [MT 3.1]. Unchanged from the draft.
- **R2, safe state.** The Pi offers the command station a leg only if the rest state after it is in the good set for today's roster and each loco's allowed directions. The good set is a table of at most 1320 rows built by the model's own code from the section list. For trains allowed both ways the table is every state, and R2 never refuses. For forward-only trains R2 is what stops a clockwise train entering the single line toward an oncoming one.
- **R3, one plan.** When two trains block each other the Pi picks one to give way: the train with the older order keeps its path, the other gets a "make way" leg to the nearest free stand. That is a normal route. Because the good set is one connected set, a plan to any goal always exists.
- **R4, roster.** The Pi refuses a roster for which the good set is empty (last row but one of the table) and refuses more than five trains, the largest roster the model checked.
- R2 to R4 live in the Pi. If the Pi is wrong, R1 on the command station still keeps trains apart; the worst result is a stand-off that a person clears, never a collision.

**What the model does not cover:** timing; faults; two moves at the same moment (safe by R1: moves that share no section are the same as some one-at-a-time order); a train longer than its stand; a stand closed because its machine is busy; phases after phase 1; the west leg's place (same graph, other lengths); overrun past a stand [MT O2]. The draft's own exhaustive models covered the oval only, and not mixed directions [MT 2.4].

### 2.7 The alternative: D-554's reversing junction

If the other owner does not agree to D-699, T-L faces westbound and the wellness route is a reversing section [ST 6.3b]. That adds:

- one auto-reverser, and gaps in both rails at each end, about 10.4 m apart [ST 6.3b]; whether the DCC-EX board can do it or a separate board is needed is UNVERIFIED [ST 6.3b];
- a clockwise train must reverse up the east leg to enter, or run the loop the other way;
- both hatches lie inside the reversing section, with a polarity swap under way while a train crosses a cut-out [HATCH 5];
- a BD20 behind a reverser, UNVERIFIED;
- trains come out turned end for end. Then facing is no longer fixed, each station needs both footprints (2.4 point 7), the unloading siding grows to about 1.5 m, the Pi must track each train's facing as a safety fact, and the coupled pair's facing proof (D-693) must be redone after every such run;
- the district proof for the section must follow the reverser's polarity (D-577).

It removes nothing. With D-701 in force a train can reach every section both ways without it (coordinator's check, full_route_both_ways.py). Advice: D-699.

### 2.8 How later phases join

At T-W and T-S a turnout replaces the plain boundary; the boundary node becomes a turnout node. New sections get new node ids, a new district on a new booster, and rows in the Pi's section list; the good-set table is rebuilt by the same code. No rule changes. A north passing siding inside the loop (D-698 item 2) adds two turnouts and one stand on NW and shortens the single line; the model shows it helps mixed-direction running most. It is not in phase 1's count of 8 [ST 6.3c]; D-577 still holds turnout placement over desks for the report.

### 2.9 The west leg: three places, one section table

| | Kitchen side of W2 (X about 54) | Just west of W2 | Over the island |
|---|---|---|---|
| Wall opening in phase 1 | none | one: the south leg through W2 (the opening D-554 already accepted for later) | none |
| Loop length (E) | 22 to 23 m | about 25 m | about 20 m |
| Changes in 2.3 | as written | NW and SL each about 1.4 m longer | NW and SL each about 1.5 m shorter; NW still holds any train |
| Site issue | cupboards: about 1.7 ft off the faces, rail below cupboard tops (D-700) | W2 is a plumbing wall [ST 2.3] | catch tray over the island (L22, D-532) |
| Later arrival leg | its own strip west of W2 | **the same strip.** The study ran the arrival leg south there and the west leg north. Under D-701 one track can do both, so later T-W and T-S sit on this strip and the arrival leg shares WL. That saves a track and loses a parallel path: WL becomes the busiest single line of the build-out | its own strip |
| Sections, nodes, districts, logic | same | same | same |

Nothing in sections 3 to 8 depends on the choice, except cable lengths, all inside the ranges of 1.4.

---

## 3. Power, from the wall to the rails and to every box

### 3.1 Tree

```
Wall receptacle, circuit N17 "KITT train rec." (breaker not read [ST 2.5])
  |
  GFCI (D-331, D-451: required for the full layout)                     [new]
  |
  LAYOUT POWER PANEL in the enclosure
  |
  +-- ALWAYS bus (stays on when a stop is pressed)
  |     Pi 5 supply 27 W [OVAL 4.4] ...... Pi, 3 or 4 USB isolators
  |     5 x 12 V 3.34 A node supplies (GST40A12 [OVAL 4.2]), 2 nodes each,
  |         2 A fuse per node, outputs floating, never joined
  |     24 V stop-loop supply ............. master stop loop, stop lamps
  |     9 V hut 0 supply [OVAL 4.5]
  |
  +-- master contactor pair K-M (dropped by the master stop loop, section 4)
        |
        +-- TRACK POWER STOP (the oval's latching paddle switch, reused)
        |     15 V 5 A supply 1 -> command station: CS-MAIN 3.0 A, CS-PROG 0.25 A
        |     15 V 5 A supply 2 -> booster: A1 2.0 A, A2 2.0 A
        |
        +-- STATION bus, one 24 V supply per machine (D-540), each fused,
              each through its own station stop:
              elevator | unloader | wall lift | fridge dispenser | hatch 1 | hatch 2
Fridge compressor: its own circuit and its own GFCI [FS 7].
```

Each node makes its own three 5 V rails from 12 V (logic; accessory behind the keep-alive relay; readers) [OVAL 4.3]. That holds at any size.

Isolation: as the oval [OVAL 4.7]. Every supply output floats. The Pi touches the layout only through USB isolators (D-451). The node CAN bus is isolated at every node. Each Rev H board sits behind its own rated isolator (D-695). New here: each station's 24 V is its own domain; the stop loop is its own domain; no 0 V is shared between machines.

### 3.2 Loads on the wall circuit (E)

| Load | Watts |
|---|---|
| Two track supplies | 150 |
| Five node supplies at worst case (32 W per pair [OVAL 4.2]) | 160 |
| Pi, hut 0, loop supply | 45 |
| Two hatches, 24 V 3 A at most each [HATCH 2.6] | 144 |
| Elevator, unloader, wall lift, fridge dispenser | UNVERIFIED; 150 each assumed = 600 |
| Sum | about 1100 W = 9.2 A at 120 V |

A 15 A circuit allows 12 A continuous [FS 7]. N17's breaker has not been read, and N17 also feeds three other receptacles [ST 2.5]. What breaks first: the station motors' real draw.

### 3.3 Districts and boosters

Only two boards exist, and D-582 says no new CSB1 for phase 1. That gives three districts and the programming track, the same shape as the oval (D-440).

| District | Output | Trip setting [OVAL 2] | Sections | Bus run from enclosure E2 (E) | Trains that can be inside at once |
|---|---|---|---|---|---|
| CS-MAIN | command station A | 3.0 A | NW, X-L, SL, WL | 18 m | 3 |
| A1 | booster A | 2.0 A | NE, X-EL, LM, LS, X-LU, UM, US, X-U | 8 m | 3 |
| A2 | booster B | 2.0 A | WLo, H1, WR, H2, WE | 20 m | 3 |
| CS-PROG | command station B | 0.25 A | programming track in the enclosure | 1 m | 1 |

Current sums. Supply 1: 3.0 + 0.25 + 0.15 = 3.4 A of 5 A. Supply 2: 2.0 + 2.0 + 0.15 = 4.15 A of 5 A [OVAL 4.2]. Standing load of the node taps: about 15 mA per tap [OVAL 4.6], two per node, 0.3 A in all. Running current per loco is UNVERIFIED (U-7 of the oval). At an assumed 0.5 A per loco, four locos in A1 draw 2.0 A, which is the trip. So: **rule R5, district load: the Pi admits a leg only if the locos moving in each district stay under 70 % of its trip**, with measured figures. A1, the busiest, would be better on the 3.0 A output; that moves the turnout-command source and is a detail for the oval's first current test.

Every section boundary has both rails cut (D-214). District boundaries: X-L to NE, X-L to WLo, WE to X-EL, X-U to SL. One phase rule for all (red = inner rail [OVAL 2.1]); with D-699 there is no reversing section, so it holds round both loops. A train bridging two districts joins two outputs for a moment; the oval's back-feed tests [OVAL F36, U-13, U-40] decide whether that is safe, on the oval, first.

RailSync from the command station to the booster stays a lead under 0.5 m [OVAL 4.6]; both boards therefore stay side by side. That is why a booster cannot be put out along the route later without a new link design.

### 3.4 Bus and feeder wire, with voltage drop

The board plugs take 16 AWG at most [OVAL 4.6]. The study asked for 14 AWG bus [ST 6.7]. Both hold: 14 AWG bus along the shelf, a 16 AWG tail of under 0.3 m from a terminal strip to the plug. Feeders 20 AWG, under 0.3 m, one pair per section and every 1.5 m (D-566; [FS 1] found 22 AWG failing at 6 ft).

Copper: 16 AWG 0.0132 ohm/m [OVAL 4.6]; 14 AWG 0.0083 ohm/m (standard table, not read at a maker). Drop = 2 x run x ohm/m x amps.

| Bus run | 14 AWG at 1 A | 14 AWG at 2 A | 16 AWG at 2 A | 14 AWG at 3 A |
|---|---|---|---|---|
| 8 m | 0.13 V | 0.27 V | 0.42 V | 0.40 V |
| 20 m | 0.33 V | 0.66 V | 1.06 V | 1.00 V |
| 30 m | 0.50 V | 1.00 V | 1.58 V | 1.49 V |
| 41 m (full build-out far end [ST 6.7]) | 0.68 V | 1.36 V | 2.16 V | 2.04 V |

Rule: 1 V at the trip current. Phase 1 passes in 14 AWG from either enclosure place. Short test: a coin across the rails at the far end of each district must trip it [FS 1]; the loop must pass twice the trip current, so 3.75 ohm or less for a 2 A district and 2.5 ohm for 3 A [OVAL 4.6]. A 20 m run of 14 AWG is 0.33 ohm. What breaks first: voltage drop at about 30 m, long before the short test fails.

Each DCC tap to a node keeps its small fuse at the bus end [OVAL 4.6].

### 3.5 GFCI

One device in front of the layout power panel covers everything, the stations included (D-331, D-522 L7). The fit-out adds no GFCI receptacle (D-542), so it is a plug-in or in-line device of ours (part not chosen). It protects a person who touches one live conductor and earth. It does not protect against mains across the two rails [OVAL 9.3]; the rule "unplug the feeders before any mains tool" stays (D-436). When it trips, everything stops, the Pi too; trains stop because the rails die. See P8 for leakage.

### 3.6 Power to the nodes

Five 12 V supplies in the enclosure, one per pair of neighbouring nodes, one fused pair of wires to each node [OVAL 4.2]. Worst node 1.34 A at 12 V. In 16 AWG: 20 m gives 0.71 V drop, 25 m gives 0.88 V. The node's regulators accept that (minimum input UNVERIFIED). Beyond 25 m the supply moves out to the nodes, and then needs mains there: that is the first thing to change in a later phase (D-582 left this place open).

### 3.7 What happens on a short

1. The board cuts that output in 5 to 100 ms and tries once after 40 ms [OVAL 2].
2. The overload handler's first act is power off; then every loco's speed is wiped, the stop latch is set, all districts go off (the oval's "every stop is one stop" [OVAL 7]).
3. The nodes see every district dead within 250 ms and show Stop everywhere. Blocks read occupied (D-395).
4. Stations do not move: a station moves only with a fresh "train state" from the Pi (D-510). Hatches stay as they are; a closed one may be opened by a person.
5. A person finds the short, then "clear stop", then "power on" (D-441, D-670).

All trains stop for one short. That is the safe choice and the simple one, and it is what the oval proves. A stop for one district only is later work; it needs the draft's train stop to be proven through the booster first [MT O5].

---

## 4. Emergency stops (D-509, D-518)

None passes through the Pi. The Pi may show their state (D-574).

| Stop | Where [ST 6.6] | Wired how | Cuts | Stays alive |
|---|---|---|---|---|
| MASTER | At the enclosure | Latching red button, two closed contacts in the 24 V stop loop. The loop holds the two master contactors K-M in. A monitored safety relay refuses to close K-M if either is welded (part TO SELECT, UNVERIFIED) | Both track supplies and every station supply, on the mains side | Pi, node supplies, CAN, signals (all at Stop), stop lamps |
| ES5 | Inside the wellness room (D-518) | **In the master loop** | Same as master. Hatches lose power and spring open [HATCH 3] | Same |
| ES1 | Loading | Contact 1 in the elevator's and fridge dispenser's motor feed. Contact 2 in the coil feed of the loading cut-out relay, in series with the cart-at-bottom switch (D-506). Contact 3 to the board, for show only | Elevator and dispenser motors; rails of the loading spot | Trains elsewhere, everything else |
| ES2 | Unloading and BOS-1 | Same pattern: unloader and wall lift motor feeds; rails of the unloading spot | Unloader, wall lift; rails of the spot | The rest |
| ES3 | Hatch 1, lounge face | In hatch 1's motor supply break (its J2) and safety circuit [HATCH 2.6] | Hatch 1 motor and magnet: it springs open. K4 drops: rails each side dead until a person resets | The rest |
| ES4 | Hatch 2, pool table face | Same for hatch 2 | Same | The rest |
| TRACK POWER STOP | At the enclosure | The oval's switch (D-441), after K-M | Track only | Stations, Pi, nodes |

Why ES5 is in the master loop: a person shut in a room with a train overhead and two moving panels needs one button that stops all of it and opens both ways out. Wiring it to "the room's own things" would need three circuits to agree.

Station stops also kill the rails at their spot. D-509 only asks for motor power. I add the rail contact because a train creeping into a machine a person has just stopped is the case the button is for. It uses relays that are there anyway.

After the master: every machine is in its passive safe state (D-540). The command station is dead, so on return it starts STOPPED with all outputs off [OVAL 1.2]. Motion returns only by reset of the button, the K-M reset push, "clear stop", "power on", and for each station a fresh train state from the Pi (D-510).

Loop length: 24 V at about 0.1 A; 100 m of 22 AWG pair drops under 1.1 V. Not a limit. The loop and the station bus share a raceway [ST 8] but no conductor.

One person at the layout must be within reach of a hard-wired stop (D-580 as read by the coordinator; the two-person rule in [SAF] is older). From the far side of the loop the nearest button is up to 12 m away: more stop buttons on the master loop cost a button and two wires each, and the loop is built to take them.

---

## 5. Nodes, pins, CAN

### 5.1 Boxes

| Box | Count | Where | Supply |
|---|---|---|---|
| Turnout node (Mega, oval design, D-408) | 6 | at T-L, T-E, LD-N, LD-S, UL-N, UL-S | 12 V pair from the enclosure |
| Boundary node (same box, no servo, no frog relays) | 4 | T-W place, T-S place, hatch 1, hatch 2 | same |
| Zone node per beer siding (D-652) | 2 | loading, unloading | UNVERIFIED |
| Rev H station board (D-530, D-695) | elevator 1, hatches 2; unloader, wall lift, fridge: board not read | at each machine | own 24 V |
| Hut 0 Mega | 1 | enclosure | 9 V |
| Pi 5, command station, booster | 1 each | enclosure | 3.1 |

### 5.2 Pins

The turnout node uses the oval's pin table unchanged: 54 of 68 pins, 12 lamp pins, 3 beam pairs, 3 reader ports, 2 BD20 inputs with loop-back, 2 DCC taps, CAN on SPI [OVAL 6.3]. A boundary node leaves the servo, contact and frog pins unused and uses 6 of the 12 lamp pins. Tap 1 is on the node's own district, tap 2 on the district across the nearest boundary, so every district has at least two proofs [OVAL 2.3]: CS-MAIN is proven by TC-TL, BN-TS, BN-TW; A1 by TC-TE and the four siding nodes; A2 by BN-H1, BN-H2 and TC-TL's tap 2.

A third BD20 input is needed nowhere (2.5). The node has no free hardware interrupt [OVAL 6.3]; nothing here asks for one.

### 5.3 The node CAN bus

Same link as the oval [OVAL 5]: isolated at every node, 125 kbit/s, Cat5e daisy chain, RJ45, 120 ohm at each end, ids = class x 64 + node id, node ids 1 to 10. The Pi listens through the listen-only adapter behind an isolator (D-400).

- Length: one chain from the enclosure round the loop and up the wellness route, about 40 m (E). The study allows about 180 m for 20 nodes [ST 6.7, L-117].
- Load: the oval's 4 nodes send 52 frames/s = 5.6 % [OVAL 5]. Ten nodes: 14 %. About 30 nodes reach 42 %; I would stop there at this bit rate and frame rate.
- Addresses: 63 nodes.
- The chain is a line, not a ring. A cut loses every node beyond it; their sections read occupied and their heads go to Stop within 250 ms, and the Pi orders a full stop (CAN lost is a full-stop cause [MT 5.2]). The oval's hope that a short bus works with one terminator [OVAL U-17] must not be relied on at 40 m: a cut is treated as loss of the far part.
- What does not hold from the oval: there, two nodes borrow a block reading from a neighbour's frame [OVAL 5]. Here every section's BD20 goes to a node of its own (2.5), so no node depends on another.

### 5.4 The station bus (proposal for P1)

A second, separate CAN segment for boards the Pi must command: the Rev H boards and BOS-1. Own USB adapter in normal mode behind its own isolator; same cable type, different colour and keyed plugs; isolated at every board. It is not a safety path: every interlock stays hard-wired, and a board acts on a bus request only when its own inputs agree (D-265, D-294, D-510). It keeps D-400 intact, because the node bus stays listen-only.

Not verified: that a Rev H board has, or can take, a CAN transceiver; what its J5 "link to Pi" is [HATCH 2.6]. D-267 says the Pi connects by USB only; a USB adapter to a bus keeps the letter of that. Fall-back: USB with one isolator per board and active extension leads, which needs a powered hub and seven isolators. The Pi's four sockets then go: command station, node CAN, station bus, hut 0; the keyboard moves to a hub or is dropped.

---

## 6. Hatches, elevator, unloader, wall lift

### 6.1 Hatches [HATCH], both directions

Design as proposed in PR #267: spring open, powered closed, held by a watched magnet. Only OPEN lets a train in.

| Interlock | Who | Direction |
|---|---|---|
| Rails dead for a cut-out length on BOTH sides of each hatch unless both OPEN switches prove open (relays K4a, K4b) | hard-wired at the hatch | both |
| The route task takes the hatch zone like a turnout section; the Pi offers a leg through it only with a fresh OPEN state | command station + Pi | both |
| The boundary node shows Stop on both hatch heads unless the zone is taken for that train and the district is live | node | both |
| CLOSE is accepted only when no leg is reserved through it, WLo, WR, WE and both zones read clear and fresh, both tail beams are clear, the light curtains and edge are clear, no stop is pressed | Rev H board + Pi | n/a |
| Close sequence: drop K4, wait the worst stopping time, then move | hatch safety circuit | both |

Rule added here: **before a hatch is closed the Pi empties the whole wellness route**, then marks it shut. The model's "wellness shut" rows show the loop still runs three trains (2.6). A person's reset at the hatch is needed after every close [HATCH 3], so a hatch is not part of any automatic run: hatches stand open while trains run, and closing one is a person's act.

Cut-out length for D-701 (P5): at least the longest unpowered length that can be pushed ahead of the first pickup, plus stopping distance at the speed allowed there, plus margin. For a pushed can car about 0.13 m + 0.05 m + 0.10 m = 0.3 m (E). If 688 has no motor (UNVERIFIED) the pair pushed 688-first needs about 0.5 m. A loco with a keep-alive ignores dead rails: such a loco is barred from the wellness route [HATCH 3].

| Failure | Result |
|---|---|
| 24 V lost, stop pressed, firmware hung, Pi link lost | Hatch springs open; K4 stays dropped; trains held off by dead rails and Stop heads until a person resets |
| An OPEN switch fails | Not proven open: rails dead, route shut. Loop runs on |
| Magnet relay welded, hatch held closed | Rails dead each side. A person pushes it open [HATCH 3] |
| K4 welded closed (rails live with hatch shut) | The second proof is the Pi and the heads. Monitored by input IN6 before each close |
| Train stopped across a hatch (power lost) | Beams and curtain blocked: CLOSE refused |
| Train on a keep-alive runs into a dead section | Not stopped by it. Roster rule only (weak; listed in section 8) |

Not designed anywhere: the hatch circuit and its parts list [HATCH 6]; headroom at hatch 1 (216 or 316 mm, section 11).

### 6.2 Loading: fridge and elevator

The loading spot is a short dead section inside LS, both rails cut at both ends, fed through a relay that closes only while the cart-at-bottom switch is made (D-506) and ES1 is not pressed (section 4). Turnouts lie outside it. The BD20 cannot see a train on dead rails [ST 6.6], so the two spot beams and the spot reader are the proof that the train is there.

| Step | Interlock | Either direction |
|---|---|---|
| Train may enter the spot | cart at bottom: rails live. Otherwise the train stops at the edge of the dead part, short of the cart's path | same from both ends; the dead part must reach past the cart's path by the pushed length (P5) on both sides |
| Elevator may move | its board has a fresh "train at spot, speed 0, held" from the Pi (D-510), and the cart leaving the bottom kills the rails, so the train cannot leave | same |
| Train may leave | `DONE` and `STATE BOTTOM` from the elevator, not `LOADED` alone (D-265, D-294 [BR 3]) and the rails live again | leaves either way |

| Failure | Result |
|---|---|
| Cart switch fails open | Rails dead: train cannot reach or leave the spot. Seen as a leg timeout |
| Cart switch fails closed | Hard-wired hold lost. The board's states and the Pi remain. Found only by the test before each session |
| Elevator board silent 3 s [BR 3] | Run held; train stays; operator called |
| No can (`NOBEER`), or jam | Order held; train released empty only by a person's choice |
| Power cut with cart up | Cart held by brake or self-locking stage (D-540). Rails dead |

The elevator's needed stop accuracy is not recorded anywhere [BR 6].

### 6.3 Unloading: unloader, wall lift, BOS-1

The unloader needs the can car within +/-8 mm [ST 4.4]. D-506 left open whether the unloader gets a track cut-out (PQ-301). For one system I assume the same pattern as loading: a dead section at the spot, live only while the unloader is proven clear of the track ("train clear" interlock, D-481), and dead on ES2.

| Step | Interlock |
|---|---|
| Train may enter | unloader arms proven clear: rails live |
| Unloader may move | fresh "train at spot, speed 0" from the Pi, spot beams in the "in spot" state (2.4 point 6) read by its own board, and its own move kills the rails |
| Wall lift may move | can present on its platform, door closed. It is not joined to the trains until fully tested (D-524); in phase 1 the train's part ends when the unloader reports the can taken off |
| Train may leave | unloader reports clear, rails live. The order closes when a person takes the can (`TAKEN` [BR 3]) or BOS-1 reports it |

The magnetic release links must be fitted before the full layout is commissioned (D-535). Rail height: the unloader and wall lift were drawn for 2.40 m; the rail is planned at 2.30 m (D-523). Not checked.

Stop accuracy (P7). Two ways, both to be tried on the oval: (a) creep at 15 mm/s for the last 50 mm: 250 ms is 3.8 mm; (b) the zone node reads the spot beams itself and opens a local stop relay for the spot's rails, so the stop does not wait for the Pi; the Pi's stop command follows. (b) keeps the command station as the authority for motion and gives it a hard-wired helper.

---

## 7. Pi, broker, programs, messages, logic

### 7.1 Reused from the oval as they are [OVAL 7]

The broker as sole owner of the command station's port, with its allowlist and 100 ms loop; the CAN reader; the occupancy engine with "stale is occupied"; RFID to loco identity; the node firmware and its commissioning tool; the booster's config and script (the firmware switches its outputs off 100 ms after RailSync stops); power-on as one EX-RAIL sequence that proves every district; one stop that wipes speeds and latches until a person clears it; Pi-alive expiry on the command station (D-441, D-670); hut 0's lamp.

From the multi-train draft, as the pattern [MT 3, 5, 10]: route task (no loco; owns reservations, throws, heads), driver (one per train; only sets speed), reservations taken whole or not at all, two stop levels (train stop, full stop), block guard (any section occupied with no holder = full stop).

### 7.2 New for phase 1

| Program | What |
|---|---|
| Section list | One file: sections, legs, turnouts, heads, districts, stands' lengths. Everything else is generated from it (EX-RAIL routes, node tables, the good-set table) |
| Planner | R2 to R5 of this file; one active leg per train [MT 9.2] |
| Order desk | Orders from KITT LINK in person or BOS-1 only (D-501); queue; one can per trip (D-517) |
| Station link | Station bus driver; states of elevator, unloader, wall lift, fridge, hatches; heartbeats |
| Hatch gate | Empties the wellness route, marks it shut, permits CLOSE |
| Facing record | Each train's recorded facing (D-693), checked against reader order at the first move |
| Dispatcher change | [DD 5] allows one dispatch at a time (T4); it becomes one per train. Its allowlist [DD 2] must grow to what the draft needs [MT 11.1] |

### 7.3 Counts against the command station's limits (P6)

| | Oval draft [MT 10] | Phase 1 by ratio (E) |
|---|---|---|
| Blocks | 6 | 17 |
| Legs | 16 | 32 |
| Flags used (of 256, latches and reservations together) | 139 | about 350 |
| Serial load of latch refresh | 34 % (E) | about 85 % |
| Tasks with three trains | 10 to 12 | the same; grows with trains, not track |

A compact scheme is possible on paper: one reservation per section (17), one move lock, one driver claim per train instead of one per leg (3), one lined latch per turnout (6), one EMPTY and one HELD latch per section (34), heads (26), district and stop latches (12): about 100 flags. It is not designed and not checked against the draft's reasons for per-leg claims.

### 7.4 Signals on the rails

Two heads at proceed use 14.7 % of rail time on the oval [OVAL 10]. Three trains moving need about six heads at proceed: about 44 % (E). That is the practical limit of the present scheme and the first thing to break at four trains.

### 7.5 A beer run, traced

Trains face clockwise. Train 6313 with its can car rests on NW.

| # | Step | Parts touched | Proof before the next step |
|---|---|---|---|
| 1 | A person orders at KITT LINK or BOS-1 | BOS-1, station bus, order desk | order stored |
| 2 | Pre-run gates: power proven, no stop latched, every node fresh, stations at rest, a person present (D-518) | Pi, nodes, CAN, hut 0 lamp | all true for 10 s (E) [BR 3] |
| 3 | Planner picks 6313 and the path NW, NE, LS. R2 and R5 pass | Pi | |
| 4 | Leg NW to NE: route task takes X-L and NE, throws T-L to main, waits for the lined proof, sets heads TL-F | command station, DCC to TC-TL, node contacts, CAN, Pi latch | lined fresh; head reported at proceed |
| 5 | Driver runs 6313 at Normal; BD20-XL then BD20-NE; reader NE west reads its tag; X-L and NW are freed when clear | districts M then A1 (boundary crossed), nodes, Pi | NE occupied, X-L clear |
| 6 | Leg NE to LS: takes X-EL and LS; T-E and LD-N thrown; Slow | TC-TE, TC-LDN | as 4 |
| 7 | Creep onto the dead part (live: cart at bottom). Nose blocks the inner spot beam: stop | loading cut-out, zone node, spot beams, spot reader | in-spot state; tag read; speed 0 [BR 3.1] |
| 8 | Pi sends "train at spot" and `GO`; elevator: `ACK`, `ARMED` | station bus, elevator board | |
| 9 | Fridge gives one can; cart goes up: rails die; `BEER 1`, `UP`, `TOP`, `LOADED` | fridge, elevator, cut-out | elevator's own 30 s and 10 s limits [BR 3] |
| 10 | Cart back down: `DONE`, `STATE BOTTOM`; rails live | elevator | both messages |
| 11 | Leg LS to US: takes X-LU and US; LD-S and UL-N thrown; creep; stop when in spot | TC-LDS, TC-ULN, zone node | in-spot state within +/-8 mm (P7) |
| 12 | Pi sends "train at spot"; unloader takes the can: rails die; hands it to the wall lift; reports clear | unloader, wall lift, cut-out | "clear"; rails live |
| 13 | Wall lift lowers the can to about 1.05 m [ST 4.4]; a person takes it; `TAKEN` | wall lift, BOS-1 | order closed |
| 14 | Return: legs US to SL, SL to WL, WL to NW, each as 4 and 5 | TC-ULS, BN-TS, BN-TW, district A1 to M | train at rest on NW, all else free |

While this runs, 3176 may use LM and UM to pass (UM only if P3 is fixed), and the coupled pair may go round by the wellness route. Loading comes before unloading, so a beer run always passes the east leg southbound: the train comes from NE as above, or from WE off the wellness route. After unloading it may also back out north through LM if the south leg is taken, pushing its can car, once reverse is approved for that loco.

### 7.6 Reverse running

- **Loco pushing its can car.** The car leads. It draws no current unless it has resistor wheelsets on its first and last axle [OVAL 1.3]; these are required for every can car. Beams give the head-end proof at turnouts and hatches. Speed: Slow at most until a recorded test says more.
- **Loading and unloading.** One spot, one facing (2.4).
- **The coupled pair.** 645 and 688 run as one train on one consist address (CV19, UNVERIFIED [MT O9]). In reverse 688, which has no cab, leads. Facing of each unit is recorded and proven before running (D-693).
- **Limits in force.** 3176, 688 and 645 are forward only at step 24 or less until a recorded first test; reverse is not approved for 6313 (D-301, D-693). So on day one every leg against the clockwise sense is refused by R2. Each loco's reverse test, done on the oval, opens the other 16 legs for that loco.

---

## 8. Single faults

"Full stop" = speeds wiped, all districts off, latched until a person clears it. "Seen" = how a person knows.

| # | Fault | Trains | People and machines | Seen |
|---|---|---|---|---|
| 1 | Short in any district | full stop | none move | Pi screen, hut 0 lamp flashing, all heads at Stop |
| 2 | A track supply dies | districts dead; full stop by district-lost | none | same |
| 3 | RailSync lead open | booster off in 100 ms; A1, A2 dead; full stop | hatches' rails dead | same |
| 4 | GFCI trips or mains fails | all stop, rails dead | hatches spring open; lifts hold (D-540); Pi down unless on a UPS | everything dark |
| 5 | Master or ES5 pressed | all stop | all machines to safe state | stop lamp |
| 6 | A station stop pressed | trains at that spot held by dead rails; others run | that machine stops | stop lamp; Pi shows it |
| 7 | Pi dies or hangs | Pi-alive expiry: full stop in 0.5 to 1.0 s (D-670) | stations do nothing without fresh train state | hut 0 lamp |
| 8 | USB to command station lost | same as 7 | | same |
| 9 | Node CAN cut or adapter lost | nodes beyond the cut go stale: their sections occupied, full stop | | Pi names the nodes |
| 10 | One node dies or loses 12 V | its sections occupied, its heads dark, its points held; full stop. A pair shares a supply: both go [OVAL F12] | | Pi names it |
| 11 | BD20 lead open | loop-back test fails: section occupied [OVAL 19a] | | Pi |
| 12 | Points not proven | route never gets "lined": no head, no move, route times out in 5 s | | event on the Pi |
| 13 | Beam blocked at a turnout | no throw (D-204) | | Pi |
| 14 | Train passes a head at Stop | enters a section it does not hold: block guard, full stop in about 0.5 s [MT 10.3]. No overlap beyond the stand [MT O2] | | event |
| 15 | Decoder ignores commands | train stop fails, escalates to full stop in 1.5 s [MT 5.4] | | event |
| 16 | Train parts, or the can car derails | tail without current is unseen by BD20; beams and the reader order catch it only at the next turnout. Catch tray below (L22) | a can may fall into the tray | weak: see 17 |
| 17 | Can car loses its resistor wheelset | unseen when pushed, until a beam | | found only by the check before a session |
| 18 | Loco with keep-alive on the wellness route | not stopped by dead rails at a closed hatch | hatch is light and spring-open; contact edge stops the motor | roster rule only |
| 19 | Hatch switch, magnet or K4 fault | 6.1 | 6.1 | hatch board state |
| 20 | Cart-at-bottom switch fails closed | hard-wired hold lost; logic hold remains | | only by test |
| 21 | Station board hangs | run held at that station; train waits | machine stops where it is (D-540) | heartbeat lost, 3 s |
| 22 | Station bus cut | stations beyond it unreachable; trains run; no beer runs | | Pi |
| 23 | Stop loop wire breaks | same as master pressed | | stop lamp |
| 24 | K-M contact welds | the other contactor still opens; safety relay refuses the next start | | start refused |
| 25 | Wrong facing recorded for a train | stop spot wrong by a loco length: can misses the machine; in the 1.2 m siding the train overruns the clear length | unloader may close on a loco | the facing check at the first move (7.2) |
| 26 | Stand-off (planner error) | trains wait; R1 keeps them apart | | leg timeouts |

Cannot be seen by any part of this design: steady DC of one polarity on dead-looking rails; a vehicle that draws no current and stands between beams; mains across both rails. No screen text ever means safe to touch [OVAL 1.3].

---

## 9. Build order

D-582: the oval's boards move to phase 1 after the oval's tests pass. Reading D-582 with D-685 and D-691 (the oval is to be perfected and to simulate the full layout): the oval is taken apart only when the list below is done. New node boxes for phase 1 can be built meanwhile; the two track boards cannot be in two places.

**Must be proven on the oval first:**

1. Everything in the oval's own build order to its first lap [OVAL 10].
2. Two trains, then three, under route task, driver and reservations; the block guard; both stop levels [MT].
3. The train stop through the booster [MT O5]; back-feed across a district gap [OVAL F36].
4. EX-RAIL pass time and flag count with the compact scheme at phase 1 size, loaded as a dummy table (P6).
5. Each loco's running current, slowest steady speed and stopping distance; each loco's reverse test; the pair's consist; a pushed can car with resistor wheelsets through a turnout (P4, P5, P7).
6. A spot stop to +/-8 mm, both ways of arriving (P7).
7. A dead cut-out section, with a pushed car, as the stand-in for hatch and loading (tests S1 to S9 of [HATCH]).
8. One boundary node (a turnout node with no servo).
9. The station bus with one Rev H board on the bench (P1).
10. GFCI leakage with all supplies plugged in (P8).
11. Mixed-direction running under R2 with one forward-only loco.

**Then, on site:** measurements (12.2); shelf and catch tray; track and gaps; layout power panel, GFCI, master loop, tested on lamps before anything else is connected (D-509: stop wiring tested before any live run [SAF]); buses and the coin test per district; nodes one by one; CAN; one train at a crawl, forward; stations one at a time with no can (dry run [SAF]); hatches last (their design waits for the report, D-577).

---

## 10. Parts by group (counts only)

| Group | Need | Already owned or ordered | On the oval's list, moves over | New |
|---|---|---|---|---|
| Command station and booster (EX-CSB1 with 15 V 5 A supply) | 2 | 2 ordered (D-687) | 2 | 0 |
| Track power stop | 1 | 0 | 1 (to buy for the oval) | 0 |
| GFCI, master contactors, safety relay, loop supply, panel | 1 set | 0 | 0 | 1 set |
| Stop buttons | 7 (master, ES1 to ES5; one spare place) | 0 | 0 | 7 |
| BD20 | 17 | 6 (3 in hand, 3 bought, D-697) | 6 | 11 (D-378 allows 18 more after the bench check) |
| Turnouts | 6 (8 if T-W and T-S are laid now) | 4 on the oval | D-582 names boards, not track | 6 to 8 |
| Node boxes (Mega, shield, CAN, regulators, relays) | 10 + 1 bench | 0 (approved, not ordered) | 4 + 1 | 6 |
| Servos | 6 | 8 in hand (D-687) | 4 | 0 |
| Point contacts | 12 | 16 in hand | 8 | 0 |
| PN532 readers | 24 | 15 ordered | 12 | 9 |
| Tags | 2 per vehicle | 50 ordered | | 0 |
| IR beam pairs | 30 | 0 | 12 | 18 |
| Signal heads / lamps | 26 / 96 | 0 | 12 heads | 14 heads |
| 12 V node supplies | 5 | 3 (D-633, D-634) | 2 | 2 |
| Pi 5, isolators, node CAN adapter | 1, 3, 1 | isolators 4 ordered (D-686); Pi and adapter approved | all | 0 |
| Station bus adapter and isolator | 1 + 1 | 1 isolator spare | | 1 adapter |
| Rev H boards | elevator 1, hatches 2, others unknown | 10 ordered (D-530) | | 0 known |
| Hatch mechanism and safety circuit | 2 | 0 | | 2, no parts list exists [HATCH 6] |
| Station cut-out relays | 2 | 0 | | 2 |
| Resistor wheelsets | 2 per can car, 2 per unpowered unit | 0 | 6 (E) [MT 16] | as counted |
| Wire: 14 AWG bus, 16 AWG node feed, 20 AWG feeders, Cat5e x 2 chains, loop pair | about 50 m, 110 m, 20 m, 90 m, 60 m (E) | | | all |
| Shelf, hangers, catch tray | route length | | | support list comes later (D-685) |

---

## 11. Cross-check: links between parts, and the contradictions found

### 11.1 Each link

| Link | Voltage / signal | Connector / cable | Address or id | Owner of the truth | Timing | Agrees? |
|---|---|---|---|---|---|---|
| Wall to panel | 120 V | cord, GFCI | n/a | panel | n/a | N17 breaker unread |
| Panel to track supplies | 120 V through K-M and the stop | | | master loop | | yes |
| Supply to boards | 15 V 5 A | board's J201 | | | | yes [OVAL] |
| Board to bus | DCC about 14 V | plug takes 16 AWG; bus 14 AWG | district name | command station | trip 5 to 100 ms | **C1** |
| Command station to booster | RailSync | 22 AWG pair under 0.5 m | | command station | off 100 ms after last packet | yes; limits booster placement |
| Bus to section | DCC through BD20 | 20 AWG feeder | section name | | | yes |
| Bus to node (taps) | DCC through fuse and opto | 22 AWG pair | accessory address | command station | proof fresh 250 ms | addresses for 6 turnouts and 26 heads not yet given: extend the oval's scheme (turnouts 101 up, heads node x 10 + 1 to 3) |
| Node to Pi | CAN 125 kbit/s | Cat5e RJ45 | class x 64 + node | node | state every 100 ms, stale 250 ms | yes |
| Pi to command station | USB serial 115200 through isolator | made lead, no 5 V | | broker | Pi alive every 100 ms, expiry 0.5 to 1 s | **C7** (load) |
| Pi to stations | not defined | not defined | not defined | station board | heartbeat 3 s (E) | **C2** |
| Station to train | dead rails by relay | both rails | | station, hard-wired | | **C4** |
| Hatch to train | dead rails by K4 | both rails, both sides | | hatch, hard-wired | wait one stopping time before closing | **C3** |
| Stops | 24 V loop, mains contactors, motor feeds | | ES1 to ES5 | hard-wired | | **C9** |
| Node supply | 12 V | 16 AWG pair, 2 A fuse | | | | **C10** |

### 11.2 Contradictions, with my resolution

| # | Between | The contradiction | Resolution used here |
|---|---|---|---|
| C1 | [ST 6.7] and [OVAL 4.6] | 14 AWG bus; the board's plug takes 16 AWG at most | 14 AWG bus, short 16 AWG tail from a terminal strip |
| C2 | D-267, D-695, [HATCH], [ST 6.7], [OVAL] | Stations hang on the Pi by USB; they are 6 to 12 m away; the Pi's sockets are full; the CAN adapter may not send (D-400) | Open problem P1; station bus proposed (5.4) |
| C3 | [HATCH 3] and D-701 | "No propelling through a hatch"; every part must be drivable both ways | Longer cut-out sections sized for the pushed length (6.1); P5 |
| C4 | [BR 1.3] and [MT O3] | The stop beam is "read by the CSB1 itself"; every sensor reaches EX-RAIL through the Pi; [HATCH] says the board has no free pin | The draft is right. Spot stop helped by a node-driven local relay (6.3); P7 |
| C5 | D-554 and D-699 | Junction faces west with a reverser; junction faces east, no reverser | D-699 used; D-554 in 2.7; owner decision 1 |
| C6 | D-301, D-693 and D-701 | Forward only; drivable either way | Track and logic two-way; running opens per loco after its test (P4) |
| C7 | [MT 10, 11] and phase 1's size | 139 flags and 34 % serial load for 6 blocks | P6; compact scheme, oval test 4 |
| C8 | [BR 1.1] and [MT 5.2], D-670 | "With the Pi offline a leg runs to its stop"; Pi-alive expiry is a full stop mid-leg | D-670 wins: full stop |
| C9 | D-509 and D-518, [ST 6.6] | Station stops cut motor power only; the room button's reach is not defined | ES5 in the master loop; station stops also kill the rails at their spot (section 4). Both go beyond D-509 and need the owner's yes |
| C10 | D-582 and [OVAL 4.2] | 12 V supply place left open; the oval allows 3 m of 18 AWG | Supplies in the enclosure, 16 AWG, to 25 m (3.6) |
| C11 | D-700 and D-698 item 3, D-506 | Sidings stay at 1.5 m and 1.2 m; they need more room; unloading must allow a bypass | P2, P3: length or shorter turnouts, on measurement |
| C12 | [ST 6.3c] and [ST 6.3b] coordinates | Loop "about 76 ft"; the legs' coordinates give about 71 ft; 76 + 46 is written as 121 | Both shown; nothing depends on it |
| C13 | [ST 6] / [ST 6.6] and [ST 6.3b], D-549 | Stations "against the east wall"; the main line is 1.4 ft from that wall with the sidings on the room side | Room side (D-549, D-700). Machines stand on the room side of their siding. Whether fridge and elevator fit there is not checked by anyone |
| C14 | [ST 6.1] and [ST 7], flagged in [HATCH 1] | Headroom at hatch 1: 216 mm or 316 mm | Measure (12.2) |
| C15 | D-523 and the station designs | Rail at 2.30 m; unloader and wall lift drawn for 2.40 m | Not resolved; owner of the mechanism to check |
| C16 | [DD 5 T4], [DD 2] and [MT 9.2, 11.1] | One dispatch at a time and a three-command allowlist; one leg per train and many commands | The draft's needs win; dispatcher changes (7.2) |
| C17 | [SAF] and D-580 | Two people for the full layout; one person for any testing | D-580 is later; reading to be confirmed by the owner. D-518 still makes every run a supervised test |
| C18 | D-542 and D-331 | No GFCI receptacle in the fit-out; GFCI for the whole layout | Our own in-line GFCI at the panel |
| C19 | D-687 | Two boards ordered under one part name; D-440 needs one to act as booster | Assumed either can be flashed as a booster [OVAL 7.4]; check on arrival |
| C20 | [FS] throughout | Says no floor plan exists, about 100 ft, a track lift, a wye | Stale. The study and D-524, D-549 win. The doc needs an update PR |
| C21 | [SAF] "never enter an occupied block" and D-693 coupling | Coupling 645 to 688 is a move into an occupied block [MT 6.3] | Done by hand with the stop within reach, outside automatic running |
| C22 | D-506 "sidings so others can bypass" and the unloader cut-out left open (PQ-301) | | Same cut-out pattern assumed at unloading (6.3); owner decision 4 |

---

## 12. Decisions and measurements

### 12.1 Owner decisions (few)

| # | Question | Options | Advice |
|---|---|---|---|
| 1 | Which way does the lounge junction face? | (a) Eastbound, no reverser (D-699). (b) Westbound with a reversing section (D-554) | (a). With two-way running (D-701) every section is reached without it, and (b) turns trains round, which doubles the station footprints (2.7) |
| 2 | How do the stations and hatches talk to the Pi? | (a) A second, separate bus the Pi may send on. (b) USB with extension leads, a hub and seven isolators | (a), after one bench check of the Rev H board |
| 3 | Unloading siding: 1.2 m cannot hold a beer train clear (on estimates) | (a) 1.3 m. (b) 1.2 m with shorter turnouts. (c) Leave it; no passing during unloading | Wait for the tape measure; then (a) if the wall allows |
| 4 | Do station stops also kill the rails at their spot, is the wellness room button a master stop, and does the unloader get the loading spot's cut-out? | yes / no, each | Yes to all three |
| 5 | Two-way running on day one? | (a) Built two-way, run one way until each loco passes a reverse test. (b) Wait for all tests before any running | (a) |
| 6 | Where does the west leg go? | kitchen side of W2 / just west of W2 / over the island | No advice from the electrical side: all three work (2.9). Just west of W2 makes that strip the future pinch point |
| 7 | Enclosure place for phase 1 | E2, pool table room corridor wall / E1, print area [ST 6.7] | E2 for phase 1: stations 2 to 6 m, shortest busy bus. E1 is nearer the middle of the full build-out. Waits for the report (D-543) |

### 12.2 Measurements, one person, one visit, one tape measure

Trains (on a table):
1. Length over couplers: 6313, 3176, 645, 688, 645 and 688 coupled, one can car, each beer train coupled.
2. Can car: distance from the loco-side coupler face to the centre of the can; width and height with the can on its side.
3. Does 688 have a motor and pickups? (look underneath)

Site:
4. East wall of the pool table room: clear straight length from the lounge-side corner to the corridor wall, at 2.3 m height. Note anything in the way: bike rack, door swing, sprinkler heads.
5. Depth from that wall into the room that is free at 2.3 m height, at the loading place and at the unloading place.
6. Hatch 2: distance from the wall face south to where the north straight's line would cross (the length of WE).
7. Hatch 1 and hatch 2: wall thickness; clear height from 2.30 m to whatever is above, at each hatch.
8. West leg: cupboard depth, door width, cupboard top height, on the kitchen side of W2; clear width of the strip just west of W2; the island's position.
9. Distance along the planned route from each enclosure place (E1, E2) to: hatch 1, hatch 2, the loading place, the far corner of the loop.
10. The four K receptacles: read the breaker label for N17; note which receptacles are GFCI type.
11. Beam soffit height and ceiling height at each corner of the loop.
12. The lounge leg: length from the north straight to hatch 1 along the wall.

---

## Files

- This file: %USERPROFILE%/Ron/out-2026-12-24/full-size-phase1-system.md
- Model: %USERPROFILE%/Ron/out-2026-12-24/phase1_both_ways_model.py (run with `py -3`; prints the table of 2.6)
