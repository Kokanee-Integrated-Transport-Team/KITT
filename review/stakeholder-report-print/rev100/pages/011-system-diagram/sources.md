# 011-system-diagram: sources

Fact sheets: `rev100/facts/<X>.md`; corrections: `rev100/facts/<X>.corrections.md`. Base diagram: H 9.1, A 9.1, A 9.2, A 9.4.

| Fact on the page | Source |
|---|---|
| Wall receptacle 120 V, circuit N17, breaker not read | A P-30; G G-192 |
| GFCI groups G1 electronics, G2 track, G3 machines (proposed); fridge on its own circuit and GFCI | A P-56 (LH:736-742); A C-17 (open) |
| Oval: no GFCI before first power-on | A C-18 (D-451) |
| Oval: track stop on the mains side of the 15 V supplies | A P-02, C-01 (OV:283-294) |
| Hut 0 supply 9 V 1 A proposed, input not decided | H 2.2 row "Hut 0 supply" (Q-132 open); A P-14 |
| Pi supply 27 W, 5.1 V 5.0 A, USB-C; approved conditionally | H 2.1 row "Pi supply" (D-401); A P-13 |
| 24 V main supply with buck converters in place of the 12 V node supplies (host decision); bucks 24 V to 12 V for huts and nodes; ratings and models not known yet. Whether it also replaces the own 24 V supply of each machine (groups a and b, cut by K-S1, K-S2): not known, host | decisions.md D-825 (1) ('one 24 V main supply with buck converters in place of separate 12 V supplies'); rev100/host-marks-219.md p184, p187; A P-44 to P-49 (own 24 V supply per machine) |
| Bucks feed the huts and nodes (the loads of the former 12 V node supplies) | B TH-60, TP-12 (12 V node supplies fed huts and nodes); host decision above |
| Machine feeds through K-S1, K-S2 (master stop) | H corrections (3.1); A P-44 to P-49 |
| Stop loop supply 24 V 1 A Class 2, 1 A fuse, proposed | A H-35, P-50; G G-062 |
| 15 V supplies, 5 A each, in the kits, bought; through K-T1, K-T2 (proposed) | A H-15, H-16, P-31, P-32 |
| R.O.N.A.L.D. (main computer software name), Raspberry Pi 5; replacement ordered | host marks p12 ('Main computer' struck, 'R.O.N.A.L.D.' written), p13 'ORDERED' (host statement, host-marks-219.md); H 2.1 row "Main computer (replacement)" |
| R.O.N.A.L.D. software on main; dispatcher and planner dry run | H 9.4; H 5.3, 5.4 (D-814) |
| USB isolators Adafruit 2107, 4 bought; on command station, hut 0, CAN, order station links | H 2.4 row "USB isolator" (D-686, D-687; assignment CS-Pi, Pi-Mega, BOS-1, spare or CAN) |
| Machine links: no isolator assigned | F 2.4 row "Inline USB isolator" (the 4 isolators assigned to other links) |
| Hut 0 Mega 2560, built tested (pin test 67 of 68); USB 115200 | H 2.2 row "Hut 0 controller"; H L2 |
| CAN adapter listen only, 125 kbit/s, designed not ordered | H L3; H 2.4 row "CAN gateway" (D-400) |
| CAN chain to nodes on Cat5e | G G-219; B TH-64 |
| Turnout huts, one Mega per turnout; DCC tap, servo, lamps; designed (draft) | B TH-34, TH-35, TH-42, TP-13, TP-26 |
| Zone nodes A, B: Mega, ids 19, 20; rail relays K-R1, K-R2; proposed | D H65, H81; E 2.2 row "Zone node A" |
| Hatch nodes 17, 18: Mega; beams, OPEN switches, magnet relay; proposed | G G-044, G-045, G-207, G-217, G-218 |
| Loading lift A: mark BUILT (STATED), not BUILT, TESTED: built by the designer's statement, no test record in the repo; no brake chosen; Rev H board on order (bench firmware ran on a Rev G breadboard) | E 2.1 rows "Elevator machine", "Bench status", "Brake"; F corrections (2.4); 000-cover (BUILT, TESTED needs a recorded test); 010-status |
| Fridge at A: concept, parked; 120 V not cut by stops | E 2.4 row "Whole unit"; A P-56; E 3.1 row "Fridge compressor or whole fridge" |
| Unloader at B: two-plate lifter, Rev H board A; designed (design files only) | F 1.1, 1.4, 2.4 |
| Wall lift at B: C-beam, lead screw, Rev H board B; designed | F 1.1 (C-beam, T8 lead screw), 2.4 |
| Hatches 1, 2: motor board, magnet; SR1, SR2; ES3, ES4; designed | G G-002, G-037, G-041, G-046, G-047 |
| Order station: bench only; own 5 V USB-C supply; built tested on perfboard | F 1.4; F 3.2 row "Perfboard 5 V rail" |
| Stop circuit: SR-M master buttons open K-S1, K-S2; SR-T: EST, hatches, 15 V open K-T1, K-T2; none through the main computer; proposed | H 4.3 S1 to S6; H 9.2; D-509 in H 2.6 |
| Command station and booster EX-CSB1, ordered; arrival estimated 4 to 12 January | A H-01, H-02 (D-687) |
| Booster RailSync input, source not decided | A C-05 (D-589 PQ-111) |
| Command station link: USB, DCC-EX text 115200; lead without 5 V conductor proposed | H L1; H 2.4 row "Lead to command station with VBUS open" |
| Order station link: serial 9600 baud, 3 wires, heartbeat every 1 s, offline after 3.5 s | H L5; F 5.2 (OFFLINE after 3.5 s) |
| Machine boards: Rev H J5 by USB-serial adapter, or a station bus: not settled | H L4, L6; E C14 (D-756 (5)) |
| Command station A, B: oval main B1, B2 and turnouts, 3.0 A trip; programming 0.25 A | A P-04, P-05 |
| Full-size Phase 1 track feed: which board output feeds the stations and the loop is not decided (stop design ES:50: stations on the command station, loop and wellness room on the booster; lift and hatch design LH:334: one "command station or booster output"); full-size trip 2.0 or 3.0 A not decided | H corrections (2.8: ES:50); A P-38, C-07 (no decision); D-822 |
| Booster A, B: oval A1, A2, 2.0 A trip each | A P-06, P-07 |
| Trip 2.0 or 3.0 A not decided | A C-03 (D-822) |
| Full-size series, proposed: output, K4a, K4b (hatch relays), loop bus, K-R1, K-R2 at each lift spot, then tap, BD20, dead section; drawn on its own row, not on the test oval booster line | A P-38 (order on the rails); G G-210 |
| BD20 on each block; DCC taps to nodes | A H-49, P-09; G G-202 |
| Communications drawn thin blue dashed, power thick solid; legend | host mark p13 "DIFFERENTIA BETWEEN COMMUNICATIONS AND POWER" |
| How R.O.N.A.L.D. plans: traffic planner (order, times, speed, turnouts wanted), right of way (may this train enter this block now), dispatcher (checks and releases a command, dry run), EX-CSB1 (track power and motion) | H 5.3 (TP:17-22) |
| Beer first in the planner | host-preferences.md "Beer never waits" |
| Planner not connected to the dispatcher; needs its own design and approval | H 5.3 note (TP:30; D-255; D-814) |
| How turnouts report: two end-of-travel contacts per turnout, lined only when sensed and fresh | B TH-18 (D-395) |
| IR beam clear required for LINED; position as sensed, never the commanded one | B TL-54 (PR280:124-132) |
| CAN adapter listen only, 125 kbit/s | H L3 |
| LINED latch on the command station refreshed every 0.3 s, cleared if not repeated within 1.0 s | B TL-55 (PR280:154-213) |
| No LINED within 5 s: event 20, the train waits | B TL-30, TL-38, TL-49 |
| Not built | B overall status ("no hut program is written"); H 6.2 (lined latch required, not built) |


## R.O.N.A.L.D. meaning (after the Fable check, 28 December)

"Main computer software" changed to the central control system: the main computer, hut 0 and the control network they run (decisions.md D-690, D-767).

## Host answers of 28 December (D-826)

Source for every row: decisions.md D-826 item (3), 01:20 UTC 29 December (18:20 Vancouver, 28 December), host's words: 'that would be the intent. nned to explore this.' Read as: the 24 V main is intended to replace each machine's own 24 V supply; not designed; the stop, fusing and 0 V separation for one supply are being explored (coordinator). No new stop arrangement, fuse value, wire or rating was added.

| Change | Source |
|---|---|
| 24 V main box, third line 'machine 24 V supplies: kept or replaced by the main, not known (host)' replaced by 'machines too: intended by the host, not designed; stop, fusing and 0 V separation for one supply being explored (coordinator)'; first line shortened to keep the box at three lines (the repeated '(host decision)' dropped; the box title still says host decision) | D-826 (3) |
| Foot: 'K-S1, K-S2: drawn for one supply per machine; to be revised for the 24 V main.' (the stop circuit box shows SR-M opening K-S1, K-S2) | D-826 (3); stop design ES:84-85 (one supply per machine cut by K-S1, K-S2); fact sheet A H-69, H-72 |
| Foot sources: 'host, 27 December (24 V main; replacements ordered) and 28 December (machines from the main)' | D-825, D-826 |
| 24 V main box status changed from 'designed' (DESIGNED, blue) to 'unknown' (NOT KNOWN, red outline), as on 701, 710 and 801 and drawn red on 204; the box text said 'not designed' under a DESIGNED tag. Title and three lines unchanged (Fable check of p24) | D-826 (3); 701, 710, 801, 204 page.py |
