# Notes for 38-failsafes.html

Sources: DEC = KITT-coordination/decisions.md; FS = review/drafts/full-size-phase1-2026-12-24/full-size-phase1-system.md; OV = review/drafts/test-oval-2026-12-24/test-oval-system.md; SR3 = the long draft 3 (frozen at D-624).

## Page 1, layers
- Hut checks before and after a move, refuses unsafe orders; signals dark and rails stay when it stops: chapter 50-turnout.html; fig/turnout-hut.png; OV 9.2 F13, F20; D-579 (spring holds, motor powered only in a move).
- A silent hut's track counts as occupied: D-567 (JQ-5), D-587, D-001.
- Command station: only authority for track power and motion D-001; latches off after a trip D-441; stops every train when the Pi is silent D-441, D-670; 0.5 to 1.0 s: OV 9.1 S3, FS 8 row 7 (paper figures, not tested).
- Program hang: trains run on until the broker resets the board after 1.0 s without a reply: OV 9.2 F25 (paper only; the restart behaviour is not known for every case, U-49).
- RONALD lets a train go only into track freshly reported clear: D-001, D-213, D-587.
- A person watches every delivery run: D-518. Within reach of a wired stop: note in D-580. How many people is not on the page: D-580 (one) is not yet in the safety rules.
- Two commands after a stop (clear stop, power on): OV 9; D-441 (power back only by a person).

## Page 1, stops, and the wide page
- E-stop at every station, a master stop, none through the Pi: D-509; wellness room button: D-518.
- What each stop cuts and leaves on: FS section 4 (lines 477 to 500).
- Proposed, not decided: station stops also cut the rails at their spot, and the wellness room stop joins the master (FS section 4, decision 4). Huts stay on after the master stop: open, D-577 (PQ-404), our advice is that they stay on (SR3 C.3.6).
- Fridge 120 V stays on: FS section 4; fig/power24.png.
- Stop on the screen is a software stop: OV 9.1 S2; KITT LINK is not a safety device D-001, D-574.
- Rails at a lift dead while the lift is in the way: loading D-506 (decided); unloading open, PQ-301 in D-583, D-511; fig/loading.png.
- The order on the diagram (master before the track supplies and machine supplies on the mains side, track stop after it, station stop on the 24 V side): FS section 4.

## Page 2, faults
| Row | Source |
|---|---|
| Hut stops | FS 8 row 10; OV F13 |
| Network cable | FS 8 row 9; OV F10, F11 (some cuts leave power on and only hold the trains) |
| Pi stops | FS 8 row 7; OV F8. Lifts do not stop on Pi silence today: SR3 C.4.6; rule D-545 |
| Detector | FS 8 row 11; OV F21; self-test not bench tested (D-378) |
| Reader | OV F16; D-409; lift needs the tag: fig/rfid.png, FS 6.2 |
| Wrong tag | report/facts/RFID.md line 43 (multi-train draft, paper) |
| Turnout motor | FS 8 row 12; OV F19 |
| Lift in the way | FS 6.2, D-506; bypass at A, none at B: D-739; "proposed at B": PQ-301 |
| Lost car | FS 8 rows 16, 17 (marked weak); fig/rfid.png |
| Power cut | FS 8 row 4; D-540; catch D-583; D-511 (unloader opens) |
| Can jams | FS 6.2 (time limits, order held, a person decides) |
| Person reaches in | D-482, D-583 (PQ-304), D-509 |
- Exists today: turnouts and motors on the test track, motors not connected: 50-turnout.html, D-730; the turnouts' own spring: D-579.
- Weak spots: stuck switch or welded relay SR3 C.4.6, FS 8 row 20; car without special wheels FS row 17; can on the track fig/loading.png; run-on OV U-7, U-10; lift moves by itself at power-up SR3 PA-5 against D-510 (2).

## Left open or left out
- Barrier arms at the lifts (D-639 to D-662): not on the page. It is not clear from tonight's rows if they stay in the new layout.
- The wall hatches on a power cut spring open in the hatch draft only (D-502, design open).
- Number and place of the stop buttons (FS: nine) belong to the old phase order, so no number is given.
- "Trains are stopped" for a silent hut follows FS (full stop). OV says power can stay on with nothing able to start when no route is live.
- The review of the present programs found that a broken detector lead can read as clear today (main-audit-2026-12-23.md, AUD-B4-01). The page describes the plan, not today's code.


## Changes by the checker, 2026-12-24
- Command station failure: "off and stays off" was wrong when only its program hangs; now "off within about 1 second" (OVAL F25).
- After a stop the button is also reset by hand (FS section 4, OVAL S1).
- Person reaches in: the stop button alone may not free a hand (D-482).
- Open: D-509 also asks for a stop at the order station; no design has one, and the page does not list it.

## Draft 3
- Language revised to STYLE.md. Numbers and statuses unchanged.
- Operator: "watches every delivery" and "no delivery runs without a person" removed. Now: attends testing and commissioning, resets after a stop; unattended after acceptance. Source: the host's markup on page 3 (2026-12-25), which replaces the use of D-518 and D-628 here.
- Added: provisions that rely on observation (hand in a lift; weaknesses on page 3) must be proven in commissioning, or resolved, before unattended operation. Source: the workflow job text applying the host's markup.
- Reasons added: e-stops hardwired so they work if a computer fails (D-509); proposed huts on after master to keep status reports (long draft C.3.6 (a)); adjacent track off at a lift to keep trains out (D-506); no motion until a new command (D-441).
- About 1 second is marked as a design value (full-size system section 8 row 7: 0.5 to 1.0 s).
- "Special wheels" is now "resistor wheelsets" (section 8 rows 16, 17). "Weak" is now "limited reliability".

## Draft 3, checker, 2026-12-25
- "Or proven acceptable" is removed: it softened the rule and has no source. Hand detection, lift zone interlocks and detection of a can on the track are proven during commissioning before unattended operation (D-749, D-750); the listed weaknesses are called unresolved.
- Wellness room stop opens both hatches "at once" again (full-size system section 4, ES5).
- "A stop is not electrical isolation" became "A stopped system is not safe to touch", as in draft 2 and chapter 30.
- Open: "a check before each session" finds a welded relay at a lift. Who makes this check in unattended operation is not decided.
