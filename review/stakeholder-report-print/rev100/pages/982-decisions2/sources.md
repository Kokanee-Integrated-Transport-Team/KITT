# 982-decisions2: sources

Fact sheets: `rev100/facts/<X>.md`; corrections: `rev100/facts/<X>.corrections.md`. 78 = `draft/chapters/78-open-questions.html`. short40 = `short/pages/40-decisions/page.py` (list B, items 16 to 31). "rec." = recommendation in 78 / short40.

| Item | Source |
|---|---|
| 24 control enclosure location, options and rec. | 78 item 12; short40 item 16; H 2.5 (D-543, D-746) |
| 25 KITT LINK screen location | 78 item 13; short40 item 17 |
| 26 ground-fault: one device, two or three groups, four groups (electronics, track, machines, tools); fridge separate (rec.) | A C-17, P-56; 78 item 14; short40 item 18 |
| 27 24 V: one supply and fuse per machine, cut by the master stop (rec.); one 75 W supply for loading lift and unloader, not checked against load | short40 item 19; E corrections (LRS-75-24 vs LH one per machine) |
| 28 J2 at B: no wire link, station stop relay contact in J2; lift designer asks for confirmation; not answered | F corrections (J2, Issue #173 comment 8110654576 item 5) |
| 29 RailSync source: dedicated output (D-412) or main bus through 1.8 kohm (oval draft); open for this report | A C-05 (D-589 PQ-111) |
| 30 Phase 1 feed: three outputs on two boards (stop design); one output for the loop; oval boards move to Phase 1 | A C-07; H corrections (2.8, ES:50); A corrections (D-582 PQ-407 (b)) |
| 31 feeder turns: one turn 8 mA, two axles needed (9.1 mA); two turns 4 mA, one axle | D C14; study/mechanisms/06-occupancy/page.py line 42 |
| Hole size for feeder plus four self-test turns not published | D C13, N02 |
| 32 controllers: one hut per turnout (rec.); one Mega per siding (study); smaller boards | short40 item 20; B TC-20, TC-22 (D-802, D-539) |
| Lamps: plain pins through a driver chip, or an LED driver board (PCA9685) per controller; waits for the report | C F257; B TC-25 (KQ-1) |
| 33 readers: one per block, 16, 15 ordered, 1 more needed (proposal); 24 (earlier draft) | D H46, C05; D corrections (D-741) |
| Readers at the lifts on zone nodes: Rev H has no free input or serial port | D C06 |
| Cable below the shelf (rec.) or on top | 78 item 18; short40 item 21 |
| 34 link: Rev H J5 per board by USB-serial adapter with an isolator each; or RS-485 station bus on Cat5e; settled after the stakeholder meeting | E C14 (D-333, D-695, D-756 (5)); H L6, C18 |
| 35 debug mode entry: admin only (older) or normal or admin (later owner) | H C3, N23 |
| 36 Pi supply new or old after recheck | H N2 (Q-131) |
| Keyboard wired or wireless | H N14 |
| UPS for the main computer | H N21 |
| LIVE TEST light place, colour, pin | H N15 (P135 questions) |
| 37 fridge: small complete fridge on top (rec., after size and wall checks) or a cooling unit from another fridge | short40 item 23; E 2.4 row "Cooling" |
| Capacity, can size (355 or 473 mL), temperature open | E N21 |
| 38 cancelled orders | 78 item 20; short40 item 25 |
| 39 right-of-way rules: first four changed: 2.2, 6.7, 9.5 to 2.0, 2.2, 2.2 min (simulated, loaded train at D) | short40 item 26; origin/main docs/traffic-planner.md lines 153, 159 (proposals 1 to 4) |
| 40 beer car ahead of its locomotive | 78 item 35; short40 item 27 |
| 41 freight locomotives | 78 item 32; short40 item 28 |
| 42 beer at C, Creston, Nelson; bypass at B; loaded train at D | 78 items 10, 11, 34; short40 item 29 |
| 43 budget, parts on hold, passenger train | 78 items 21, 22, 23; short40 item 30 |
| 44 call-out after a stop | 78 item 25; short40 item 31 |
| 45 signals: owner questions (flash rate Q3, slow step Q4, Q1 to Q18); new mast forms into the design and code; block light count; plug at the foot | C F285, F280 (D-725), F292, F293 |
| 46 tag readers as interim detectors, failing toward occupied, needs a written design; or BD20 only | D C31 (D-696; D-222, D-395, D-409) |
| Right-of-way figures: train planner, simulated | origin/main docs/traffic-planner.md lines 150-170 |
| Decided and left out | short40 foot |

## Revision of 27 December after the host's marks

Renumbered 27 to 49. Removed: 24 V supplies (decided: one 24 V main with buck converters, rev100/host-marks-219.md p184, p187), cancelled orders (decided: still delivered, rev100/host-marks-219.md p10), right-of-way rules and budget (rev100/host-marks-219.md p9).

| New or changed item | Source |
|---|---|
| 28 Control enclosure proposed on top of the fridge; same place also proposed for the cooling unit (item 42); not checked against each other | rev100/host-marks-219.md p120; E 2.4 rows 'Cold box' (1018 mm high, 1268 mm with the cooling unit on top), 'Cooling' (small whole fridge on top, not chosen) |
| 42 Fridge: cooling unit on top also competes with the control enclosure (item 28) | E 2.4 rows 'Cold box', 'Cooling'; rev100/host-marks-219.md p120 |
| 38 Train and turnout control from KITT LINK: not barred; train throttle panel designed, not on main; turnout control not designed | rev100/host-marks-219.md p162; H P5 (throttle intents DESIGNED, PR 130 open, not on main); 010-status |
| 40 Supply for the replacement main computer (computer ordered) | rev100/host-marks-219.md p13 |
| 41 Second test table, L-shaped | rev100/host-marks-219.md p14 |
| 44 "changes its direction of travel" | rev100/host-marks-219.md p43 |
| 49 Line names kept, to be revised, new names not given | rev100/host-marks-219.md p17; task text |
