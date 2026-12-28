# Sources, page 408 One Controller for Two Turnouts

Revised 27 December: the three-option concept of sample page 140 (host: "THE CONCEPT OF THIS PAGE IS GOOD") is back, with the second reading by the next hut from the one-Mega paper study. OMS = review/stakeholder-report-print/study/layout-study/one-mega/one-mega.md and build_report.py (coordinator paper study, committed 25 December; its prices are estimates and are not shown). "Pi and EX-RAIL" in the diagrams is now R.O.N.A.L.D. (host's name for the main computer software).

Fact sheet: rev100/facts/B-turnouts.md (row ids). TOS = test-oval system draft (marked do not build). OBN = oval-B-node.md backup draft. LHD = lift-and-hatch-design-2026-12-25.md. HUT = host-question sheets hut2_part.html. FSC = full-size-connections-fable-2026-12-25.md (lead). TIL = review/turnout-interlock-2026-12-21.md.

| Fact on the page | Source |
|---|---|
| Decided: one controller per turnout, close pairs included; each turnout keeps its own controller and two confirmations | TL-61 (DEC D-387 L184) |
| Study: one Mega for both turnouts of a siding, with design, failure analysis and price; D-387 in force until the owners decide | TL-63 (DEC D-802 L599) |
| Study: Mega or Nano, per turnout against per pair; D-408 the working assumption | TL-62 (DEC D-539 L336) |
| Mega per turnout working assumption until the Phase 5 evaluation | TH-35; TC-20 (DEC D-408 L205) |
| 54 of 68 pins (TOS); 53, 56 with street lamps (OBN); 58 (LHD, HUT hut2): not settled | TL-24; TC-18 |
| Over 80 pins and too few reader ports (HUT hut2); about 83 of 68 and 3 serial ports, NOT POSSIBLE (FSC H33) | TL-65; TL-66 (FSC:138) |
| 3 readers on Serial 1 to 3 | TL-21 |
| Shared pair: both turnouts lost together, both UNKNOWN, all signals at Stop | TIL:375 (section 2.1, "Per pair" bullet) |
| Shared pair loses layer 5 independence (two confirmations from two controllers) | TL-64 (TIL:370-376, 396); DEC D-387 |
| Earlier analysis: a Mega can run 4 turnouts with direct I/O, before readers; lamps on a PCA9685 | TL-64; TIL:370 ("one PCA9685 per 16 lamps is still simpler") |
| Study result: keep one controller for each turnout at every length; 84 pins for two turnouts, 56 with four register chips for the lights; widens two faults (one controller can move either turnout; leads of both turnouts exchanged in one box) | OMS "In short" bullets 1, 3, 4, 6 |
| Second reading: the next box reads the same switches through its own two wires ("main" and "proven"), the main computer needs both answers; the next box must not be the pair's own box; its report in its own message; 2 of the 8 or more spare pins | OMS replacement table row 2 and the bullets below it (build_report.py lines 217, 222-224) |
| Second reading catches a controller that lies, hangs or misreads; does not catch points moved under a train, a stuck switch, a shared program mistake; a dead box also stops the turnout it reads | OMS fault table (build_report.py 198-206) and row 2 of the replacement table; "Its price in operation" bullet |
| Position switch that stays pressed passes in every option; remedy: old end must go off, new end not sooner than servo travel; gauge at commissioning and service | OMS correction section (build_report.py 127-128) |
| Second reading proposed for all turnouts ("Advice: yes") | OMS "What the owners would have to decide", item 2 |
| No turnout controller bought yet, so the choice is free | OMS "In short", last bullet; fact sheet overall status |
| Fault table rows 1 turnout / 2 turnouts | OMS fault table, columns (a) and (b) |
| Price comparison: prices in the study are estimates, not shown | OMS ("e" or "estimate" = no price in the project records) |
| Pin budget by function: D3, A12; D2, D50 to D53; D6, D9; D7; D8; D10, D25 to D27, D34 to D36; D28, D30, D31, D29; D32, D33, D11, D12; D37 to D48; D49, A0 to A2; D14 to D19; D20, D21; A8 to A11; total 54 of 68 | TL-01 to TL-23; TL-24 (TOS:459-489, 6.3 table) |
