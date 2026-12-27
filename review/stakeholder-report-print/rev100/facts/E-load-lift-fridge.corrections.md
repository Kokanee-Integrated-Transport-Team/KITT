# Checker corrections to E-load-lift-fridge.md (Fable, 27 December 2026)

These override the sheet where they conflict.

- MISSING: Coverage note. About 680 of roughly 1,090 fact rows were opened at the cited source (most test-oval-system, decision, part-sheet, PR 280/121/263/160/105/189/282, ES, LH, TD, FS, BKD, BAD, main-branch rows). Every one of those matched except the items listed. Not opened row by row: the hardware-check hut.md rows cited in sheet C (H-numbers), SIG/CHK/FIG/CH60/MECH5 lines in sheet C, occupancy.py and link_layout.py lines in sheet D, PR 193 lines, TIL/DCCF lines in sheet B, and rows marked 'lead, not re-read'.
  Source: n/a
- WRONG: 2.1 'Loading point: 244.5 mm from the wall; track runs straight at 193 mm and the elevator is placed on site to meet it', status DESIGNED
  Problem: Mixes a superseded figure with its correction. 244.5 mm was where the elevator loaded the car before the fix; the 2026-12-23 comment drops the longer loader ramp and places the elevator on site so that it meets the track at 193 mm.
  Correct: Track straight at 193 mm from the wall (model value, D-426 says about 183, open); the elevator is placed on site to meet it; the owner's existing loader is kept; about 248 mm is then left behind the elevator for the fridge (estimate).
  Source: Issue #173 comments 7937913418 (2026-12-22 05:07 UTC, item 2) and 7975194105 (2026-12-23 01:38 UTC, item 1)
- WRONG: 2.1 Motor: where = 'top box (by I173 riley316 2026-12-27 04:06, "top box is redrawn")'
  Problem: Inference, not a stated fact. The comment says a longer brake motor would mean the top box is redrawn and reprinted; no source read states where the present motor sits.
  Correct: Motor position: not stated in a source; riley316 writes that a brake motor is longer (estimate) 'so the top box is redrawn and reprinted'. Mark the position as inferred or NOT KNOWN.
  Source: Issue #173 comment 8111475567 (2026-12-27 04:06 UTC)
- WRONG: 3.1 and N4: elevator 24 V supply 'model to be confirmed by the owner'; LH proposes one Class 2 floating supply of 3.5 to 4.2 A per machine
  Problem: A newer designer statement exists and conflicts with the coordinator's proposal; not in the sheet.
  Correct: riley316's price list (2026-12-27 15:58 UTC): one Mean Well LRS-75-24, 24 V 75 W, $15.89 CAD, 'likely enough for the loading lift and the unloader (not checked against the load)'; not ordered. LH sums 3.0 A for the track lift and 1.6 A for the unloader and asks for one supply per machine; the stop design cuts each machine's supply separately (K-S groups a and b). Conflict to list in section 7.
  Source: PR #189 comment 8124401935; review/stakeholder-report-print/study/lift-design/lift-and-hatch-design.md:106, 723; review/emergency-stop-design-2026-12-25.md:84-85
- MISSING: Brake for ELEV-LOAD-01, designer's statements of 2026-12-27: the present motor has no rear shaft for a bolt-on brake (not confirmed on the part), so a brake means a new brake motor, about $47 USD, longer than the present one (estimate); Rev H has no brake output and a 24 V brake coil needs a switched feed that is not on the board; about $150 USD in motors for three machines before reprints (estimate). Belongs in 2.1 (Brake row) and 8 (N3).
  Source: Issue #173 comments 8110654576 and 8111475567 (2026-12-27)
- MISSING: Rev H connection facts confirmed by script against board.kicad_pcb at a6d956c (riley316, 2026-12-27): GND pour 0.20 mm from the outline of U4 pin 16 (VISO) and 0.25 mm from its rounded pad, U4 pad rows 7.25 mm apart; U2 socket: 16 holes of 0.8 mm against 1.0 mm at J10 and J11, a 0.64 mm square leg is 0.91 mm across corners; back legends reversed, on J5 'V' sits at pin 4 (RXI); pin 1 is the square pad (stop design 4.1). Needed on the Rev H hardware page so nobody wires to the legends.
  Source: Issue #153 comment 8111804375 (2026-12-27 04:25 UTC); review/emergency-stop-design-2026-12-25.md:203
- MISSING: Bench stop wiring for a Rev H board in the stop design (section 4.1 and 4.2): J2 is the stop (cuts the driver supply) and J6 only informs; K-SC bridges the 22 ohm at about 18 V; 3 s wait before RESET; bench supply sum 1.97 A of 2.5 A; firmware stop rules 1 to 11 (J6 read every ms, three low readings = STOP, no internal pull-up, STOP latches, no homing at power-up, watchdog 1 s); 'the elevator program reviewed on 2026-12-24 breaks rules 1, 7, 9 and 10'. Sheet H cites rules 1 and 2 only; sheet E has none of it.
  Source: review/emergency-stop-design-2026-12-25.md:198-233, 299
- MISSING: Fridge barrel torque in the issue body (3-can tester): 1.06 N.m with 3 cans, 0.70 with 2, 0.34 with 1, against 0.59 N.m holding; to leave HOME with 3 cans about 0.16 N.m (friction 0.3 assumed); landing speed 0.23 to 0.26 m/s on a 1 degree landing ramp (all est.).
  Source: Issue #172 body
