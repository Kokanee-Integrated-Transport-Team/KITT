# The test table: what it is, a second sheet with a wye, and long cars

Written 2026-12-24 for Ron XXIII. Paper only: nothing was built, bought, powered, posted or changed. The power ban stands (D-215, D-451).
Marks: **(E)** = estimate. **UNVERIFIED** = not checked at a source or not measured. All lengths come from the 4 x 8 ft plan, not from the real table: **no measurements exist (D-720)**.
Drawing: `test-table.svg`. It is made and checked by `test_table_layout.py` (same folder). Run the script again with measured numbers.

## Short answers

1. **Today's table** is one 4 x 8 ft oval with two inside sidings, four turnouts and a loose 1 ft programming track. I found no record of a "phase 0" or "phase 1" test table.
2. **Two stages: yes.** Finish the oval first, then add the second sheet. The strongest reason is new: on the plan, **the oval's sidings look too short for two 0.45 m trains to pass each other**.
3. **Layout:** put sheet 2 end to end with sheet 1 (4 x 16 ft). Only sheet 1's east curve is laid again. The wye, a passing siding, both stations, a drive-on programming spur, a hatch mock-up and a roughed-in turnout all fit.
4. **Rolling stock:** two full-length passenger cars, nothing else. No six-axle locomotive: the two SD40-2 already are six-axle, and already longer than the NMRA advises for 22 in curves.
5. **Digital:** one folder per layout, frozen with a tag, chosen by one setting, with a simulator scenario that keeps running for ever.

## 1. What the test track is today

| Thing | Fact | Source |
|---|---|---|
| Table | 4 x 8 ft (1219 x 2438 mm) | `kitt/layouts/oval-4x8/README.md` on main |
| Track | An oval: two half circles of 22 in (559 mm) radius, 46 in (1168 mm) apart. Track centre about 2 in from the long edges | README |
| Sidings | One inside each straight, 2 in (50.8 mm) from the main. North: main B3, bypass B4. South: main B5, bypass B6 | README |
| Curves | West curve B1 holds T1 and T4. East curve B2 holds T2 and T3 | README |
| Turnouts | Four Peco large-radius, live frog: SL-E88 right-hand, SL-E89 left-hand (D-541). 258 mm long, 12 degrees [S1]. The model on the table is still to confirm | D-541, `docs/om/products.md` |
| Rail | Atlas code 100 flex track on the owner's list; code 100 not confirmed on the table | owner work list 2026-12-20; `docs/test-track-sensors/README.md` |
| Programming | A loose 1 ft piece in the middle, joined to nothing | README |
| Gaps | 16 cuts, both rails, at both ends of B3 to B6 | README, D-214 |
| Trains | 6313 with a car, 3176 with a car, and 645 + 688 coupled | D-693 |
| Barred | South straight, until the shorts in B5 and B6 are found and fixed. So no full lap yet | D-323 |

**Hut 0 and the huts.** "Hut 0" is the test table itself, with the one old Arduino Mega (`docs/equipment-tags.md`). It is not a building. HUT-01 to HUT-06 belong to the full-size layout and are bought later (D-246). The oval gets four small boxes, one beside each turnout (D-408, D-456).

**Stages.** The names "phase 0 table, only hut 0" and "phase 1 table, all huts" are **not in the records I searched** (decisions, questions, family and handoff files, reviews, main and the open branches). What is there:
- D-330: run the oval on the hut 0 Mega first, then change to one controller per turnout. This is the closest match to what the host remembers.
- D-408 is newer: four turnout Megas from the start; hut 0 stays for lamps and EPICAC.
- The draft `test-oval-system.md` section 10 has its own order: no-power work, bench work, one curve, north straight, south straight, first lap.
- "Phase 0" elsewhere means setting up the AI coordinator. "Phase 1 to 3" now means the full-size layout (D-712).

**Advice:** say **"stage 1 table"** (one sheet) and **"stage 2 table"** (two sheets), so nobody mixes them with the full-size phases.

**Drawing error found.** In `track-plan.svg` the oval sits about 42 mm too far north: the north track is drawn 8.5 mm from the table edge, while the README says about 2 in. Fix it when the real table is measured.

## 2. Two stages?

### Recommendation: yes
Keep the oval as it is for stage 1. Draw sheet 2 now, cut it only when the stage 1 list below is done.

### Why
- **The oval cannot show everything D-691 asks for.** It has no wye and no reversing section (`multi-train-requirements.md` R-26, R-49).
- **A real meet probably does not fit.** Two cars on neighbouring tracks touch if the tracks come too close. I used 45.5 mm between track centres (13 ft in HO, NMRA RP-7.1). Computed clear length in each siding:

| Case | Clear length |
|---|---|
| As drawn, with 258 mm turnouts | **284 mm** |
| Tracks 40 mm apart accepted (bodies almost touching) | 387 mm |
| The same, and tighter 22 in curves behind the turnouts | 414 mm |
| The same, and all turnouts moved out to the curve ends | 516 mm |

  A beer train is about 450 mm (E). It would stick out into the other track. One locomotive alone (241 mm) fits. The earlier figure of "0.5 m" is the length between the rail cuts, not the clear length.
- **The project already planned for it.** The owner's list of 2026-12-20 asks for the test layout to be written so it can be expanded with more plywood. D-720 lists the second sheet with the wye as a wish.

### What must be true before stage 2 starts
1. The host has measured the table and trains (D-698: no change of the track plan before that).
2. The B5 and B6 shorts are fixed (D-323), and one full lap is recorded.
3. Two trains have followed each other automatically, and two locomotives alone have met at a siding.
4. Every stop (stop button, dead Pi, dead turnout box) has been shown.

### Five-minute check now, no power
Push one car along B4 toward T1, with another standing on B3, until they touch. Mark the place. Do the same at T2. The distance between the marks is the true clear length.

### What it costs or loses
More table space, eight turnouts and their boxes, and time. The alternative is to go from the oval straight to full size. Then the wye, the reversing electronics and the hatch would first be tried at 2.3 m height, where the host never wants to climb.

## 3. The two-sheet layout

### 3.1 Which shape

| Shape | Verdict | Why |
|---|---|---|
| **4 x 16 ft, end to end** | **Recommended** | Only the east curve changes. Everything is within 2 ft of an edge if you can walk along both sides |
| 8 x 8 ft square | No | A track that leaves past T2 and turns north at 22 in reaches x = 2569 mm; the sheet ends at 2438. The middle is also 4 ft from any edge |
| L shape | No | The return track needs a third sheet |
| Wye on sheet 1 alone | Impossible | A wye on a straight needs 1401 mm from turnout to turnout. The straight is 1168 mm |

### 3.2 How it works
Two loops share the west end. The **small loop** is today's oval (6.5 m). The **big loop** runs round both sheets (10.8 m). A diagonal track, RV, joins the north side to the south side. The triangle X1, X2, W2 is the wye.

This copies the full-size plan of D-703. A clockwise train turns end for end **without backing up**. A counter-clockwise train needs **one** back-up move. The script finds both.

### 3.3 Positions
Zero is the south-west corner of sheet 1. x runs east, y runs north, in mm. "Toe" is the single-track end. "Legs end" is where the turnout stops.

| Turnout | Type | Toe (x, y) | Legs end at x | Job |
|---|---|---|---|---|
| T1, T2, T3, T4 | as today | (686, 1168) (1753, 1168) (1753, 51) (686, 51) | 944, 1495, 1495, 944 | not touched |
| X1 | right | (1982, 1182) | 2240 | wye corner, north |
| X2 | left | (1982, 38) | 2240 | wye corner, south |
| W1 | right | (2475, 1182) | 2733 | start of the diagonal |
| W2 | right | (3973, 38) | 3715 | wye corner, east |
| S1 | right | (2745, 1182) | 3003 | siding, west end |
| S2 | left | (4240, 1182) | 3982 | siding, east end |
| P1 | left | (3979, 38) | 4237 | programming spur |
| R1 | left | (2475, 38) | 2733 | roughed in, locked |

| Track | Geometry |
|---|---|
| B2, new east curve | radius 559 mm, centre (2124, 610), 156 degrees between X1 and X2 |
| Lead-ins to X1 and X2 | gentle S of 1000 mm radius, moving each line 13 mm outward |
| RV, diagonal | from (2733, 1156) to (3715, 63): curve 559 mm, 474 mm straight, curve 559 mm |
| B7, far curve | radius 572 mm, centre (4245, 610) |
| N3, siding | 50.8 mm inside the north line, y = 1131 |
| Spur | radius 559 mm, then straight from (4680, 610) to (4680, 890) |
| Hatch mock-up | across the south line at x = 2978 |

### 3.4 What fits where
"Longest train" follows the draft stopping rule: clear length less 170 mm (`multi-train-logic.md` 4.4, beams 55 mm inside each end).

| Place | Clear length | Longest train | Use |
|---|---|---|---|
| N2 and N3 | 712 mm each | 542 mm | A true passing place. **N3 is loading**, N2 is its bypass |
| B8, east of the hatch | 627 mm | 457 mm | **Unloading**; the small loop round B2 is its bypass (as place D, D-708, a stop on a main line) |
| B8, west of the hatch | 629 mm | 459 mm | Waiting place in front of the hatch |
| B2 | 1375 mm | 1205 mm | Second passing place, against B8 |
| RV | 1397 mm | 1227 mm | Reversing section |
| B7 | 1712 mm | 1542 mm | Long train may wait |
| Spur | 951 mm | 781 mm | Room for the three 0.30 m pieces proposed in `track-electrics.md` |

B8's two places have only 7 to 9 mm to spare for a 450 mm train. **Measure the trains first.** The pair 645 + 688 (420 mm, E) fits everywhere on sheet 2.

**Turning.**
- **Longest train that can turn: about 1.2 m if it may have to stop inside RV, 1.4 m at most if it runs through (E).** RV is 1547 mm between its cuts. 1.2 m is the pair with four box cars.
- **Shortest tail:** a dead-end tail for a 450 mm train is **620 mm** past the toe. Here the tail is the big loop, with 2.07 m before the next turnout, so the tail is not the limit.

**Script checks, all passed:** joints meet within 0.05 mm; smallest radius 558.8 mm; no crossings; least distance from track centre to plywood edge 37.6 mm; tracks that share no turnout are never closer than 57 mm; no turnout lies over the sheet joint. The NMRA minimum for straight track is 45 to 49 mm by era, and for two curved tracks near 22 in about 71 to 73 mm [S2, S3]. No two main tracks run side by side on a curve here.

**The turnout model is an approximation**: 258 mm, 12 degrees, and 50.8 mm between tracks. Print the maker's own full-size plan sheet [S1] and lay it on the table before cutting. The maker's page for the live-frog version says 259 mm.

### 3.5 Which leg is the reversing section, and what it needs
**RV, the diagonal.** Follow the two rails round the wye and they meet with opposite polarity. The script tries each section: only RV is long enough to cut out and fix it. The other two that would work on paper are 235 mm and 6 mm long.

RV needs:
1. **Both rails cut at both ends**, just past W1 and W2.
2. **A power output of its own** that can swap polarity. The CSB1 firmware does this per whole output: MAIN_AUTO, or BOOST_AUTO on the booster [S4; system-review P5-401]. Nothing else may share that output. The output that feeds RailSync must never be the one that swaps.
3. **Its own block detector and its own "power is live" proof** (D-395).
4. **Only one train at a time**, and never longer than the section. A train that touches both ends at once is a short circuit.
5. **A bench test first.** The swap happens after a short is seen, and the neighbour may trip first (P5-402): 20 crossings each way, no trip.

**Outputs are short.** The two CSB1 have four outputs, all used by D-440 (curves, north straight, south straight, programming).

| Option | Gains | Loses |
|---|---|---|
| (a) Both sheet 1 straights on one booster output, RV on the other **(advised)** | Nothing to add | One power district less; changes D-440 |
| (b) A separate auto-reverser board | D-440 stays | A new part; its fault is not seen by the software |
| (c) A third CSB1 | Closest to the full build-out, which counts three (system-review.md) | Most cost and wiring |

BOOST_AUTO on RailSync is **UNVERIFIED** on the bench (U-403).

### 3.6 Rework of sheet 1
- Lift the east curve from the outer ends of T2 and T3. Lay it again with X1 and X2.
- Move B2's feeder, detector lead, readers and beams.
- **Untouched:** west curve, all four turnouts and their boxes, both sidings and all 16 gaps.
- Build and wire sheet 2 first, beside the oval. Change over last, so tests lose the least time.
- Four tracks cross the joint between the sheets (two square, two at about 34 degrees). Bolt the tables, cut the rails there and use plugs for the wires.
- The new lines run 37.6 mm from the edge. Fit a clear edge strip so a derailed car cannot fall.

### 3.7 New material, by type (E, no shopping done)
Eight turnouts (4 right-hand, 4 left-hand, the same type as today); about 10 m of flex track (12 lengths of 3 ft with waste); one plywood sheet with legs; seven more turnout controllers by D-387 (R1 is locked and needs only a contact and a red signal); about 11 more block detectors (E); signals to match.
**To save:** build X1, X2, W1 and W2 first. That is the wye and the big loop, with four controllers. Add S1 and S2 next, then P1 and R1.

### 3.8 What is dropped, and why

| Dropped | Why |
|---|---|
| Two stations that each have their own private bypass track | Only one siding of useful length fits. Unloading uses the other loop as bypass |
| Loading and unloading on B4 (D-696) in stage 2 | B4's clear length is too short. Every loop also uses sheet 1's straights, so a train sticking out of B4 stops all traffic |
| The 24-car siding (D-705) and 4 to 5 m trains (D-704) | The whole big loop is 10.8 m |
| Two hatches, as in the wellness room | One mock-up tests the lock. B8 is not long enough for two |
| Turning counter-clockwise trains without backing up | Needs a second diagonal, which would cross RV |

## 4. Rolling stock for the curve test

### Recommendation: two full-length passenger cars (85 ft type), the kind meant for PASS-01. Nothing else.

NMRA RP-11 (2018) gives the smallest advised radius by length [S5]. 22 in is its class I.

| Vehicle | Have it? | Model length | NMRA advice | Against 22 in |
|---|---|---|---|---|
| Box cars and flat cars up to 60 ft, couplers on the body | yes | up to 210 mm | 22 in | fits |
| M420 645 and 688, four-axle, about 60 ft (UNVERIFIED) | yes | about 210 mm | 23 in | just outside |
| **SD40-2 6313 and 3176, six-axle, 68 ft 10 in (UNVERIFIED)** | yes | 241 mm | **32 in** | **outside** |
| 85 ft passenger car | no | 297 mm | **36 in** | far outside |

- This is advice, not a limit. Many makers state a smaller radius for their models. The makers' figures for these four locomotives are **UNVERIFIED**: look in their manuals.
- **So test what you own first.** Push 6313 and 3176 by hand round B1 and through T1 and T4, coupled to a car, with no power.
- **Why passenger cars:** they are the longest thing planned (16 of them, D-704), and full-length cars on 22 in were never checked (D-704). At 22 in an 85 ft car swings about 10 mm inward at the middle and 10 mm outward at the ends (computed).
- **Why two:** the ends of two long cars rub and pull each other sideways. One car alone does not show that.
- **One is enough to begin.** If the first car fails alone, the second is not needed.
- **Not an 89 ft flat car:** none is planned. If one is ever wanted, the same test tells most of the answer.
- **Not another six-axle locomotive:** you have two.

**Tests:** by hand, then pulled, then pushed; through a curve, through T1 set to the siding, and through RV on sheet 2 (left curve after right curve). Pass: 20 runs each way, no wheel lifts, couplers stay shut, nothing touches the next track.

**Do this before the full-size plan is fixed.** If the cars fail, either the curves grow (up to 36 in by the NMRA figure) or PASS-01 uses shorter cars. Both change the wall shelves. Cost: two cars that PASS-01 would need anyway.

## 5. Keeping the test layouts digitally

### Recommendation: treat each layout as a frozen, runnable product, never as an old version of the next one.

1. **One folder per layout**, beside each other: `kitt/layouts/oval-4x8/` (stage 1), a new `table-4x16/` (stage 2), a new folder for full size. A new layout starts as a copy. Nobody edits an old folder to make a new one.
2. **What each folder holds:** track plan drawing, map, signals, sensors, automation, command station script (all there today for the oval), **plus** a geometry file with measured positions (D-541 part 3), the pin and wiring list, board addresses, the trains with lengths and facing, photos, and a short record of which tests passed.
3. **Freeze with a tag** on the day the last test passes, for example `layout-oval-4x8-v1`. The repository already uses tags for KITT LINK. Attach the exact firmware files for every board, with checksums and the DCC-EX version.
4. **One setting picks the layout.** Today the oval is written into the code in several places (`link_layout.py`, `block_lights.py`, `table_routing.py`, `occupancy.py`). Move them to one setting without a silent default.
5. **Boards say which layout they are for.** Command station, turnout boxes and Pi each report a layout name and version. If they differ, nothing may move. This prevents running the full-size layout with test table files.
6. **A frozen simulator scenario per layout.** Same trains, same start, same faults, same expected result, saved as a file. It runs on every code change for ever. The route simulator of D-717 is the place for it; its test oval comes first. Small pieces exist (`right_of_way.py`, `tests/integration/sim_train_run.py`), a full scenario does not.

**Costs or loses:** each program change must keep the old scenarios passing. That is some extra work, and it is the point.

**One clash to settle.** D-582 moves the oval's boards to full-size phase 1 after the oval's tests pass. Then the table survives only on the screen. If the host wants a **working** test table later, it needs its own boards. Advice: keep the table working at least until stage 2's tests (wye, reversing, hatch) have passed.

## 6. Still open

**Only the host can say**
- True clear length of B4 and B6, the train lengths, and the turnout type on the table.
- Is there a place for 16 x 4 ft, with a way to walk along both long sides?
- What "phase 0 table" and "phase 1 table" meant, if it was more than D-330.
- Whether the test table stays alive after stage 2 (D-582).

**Against, or not covered by, a decision**
- D-698: no track change before measuring. This design is only a proposal until then.
- D-696: both stations on B4. Stage 2 would move them to N3 and B8.
- D-440: district plan changes for RV.
- D-703 and D-699 still wait for matthew-wahl-FLOW. The test wye is useful only if the full-size wye stays.
- D-301 and D-702: backing up needs a recorded test per locomotive. The forward-only turn does not.

**Not known**
- Whether the polarity swap beats the neighbour's trip (P5-402).
- The signal and train logic for a wye is not designed (`signals.md` 1.7).
- Real width of the models; 45.5 mm is a general figure.

## Sources
- [S1] Peco SL-88 page and "SL-88 & SL-89 Plan Sheet", peco-uk.com: 258 mm, 12 degrees, 1524 mm (search extract; plan sheet itself not opened)
- [S2] NMRA RP-7.1, https://www.nmra.org/sites/default/files/standards/sandrp/General/RP/rp-7.1_tangent_track_centers_and_clearance_diagrams_2019.01.pdf
- [S3] NMRA RP-7.2, https://www.nmra.org/sites/default/files/standards/sandrp/General/RP/rp-7.2_curved_track_centers_july_2017.pdf (table columns were hard to extract; check before use)
- [S4] https://dcc-ex.com/trackmanager/index.html ; firmware lines in `system-review.md` P5-401, P5-402
- [S5] NMRA RP-11, March 2018, https://www.nmra.org/sites/default/files/standards/sandrp/General/RP/rp-11_2018.03.03r.pdf (read directly)
- Records: `decisions.md` rows named above; `kitt/layouts/oval-4x8/` on main; `out-2026-12-24/multi-train-logic.md`, `multi-train-requirements.md`, `test-oval-system.md`
