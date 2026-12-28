# 501-signal-places: sources

| Fact on the page | Source |
|---|---|
| Entry on trunk side before the points; main on straight leg before the clearance point; siding on diverging leg before the clearance point | F013 (P263:192-196) |
| Forms and light counts: entry high mast two sets 6; main high mast one set A plate 3; siding short mast one set 3; 12 per turnout; only the lights each signal needs | F008 (D-725, decisions.md line 522) |
| Heights above the shelf 113.9, 88.8, 58.8 mm | F029; recomputed here from `turnout_signal_masts.scad` echo formulas: base_t 2 + foot_h 15 + expo 45/45/15 + head_h(2) 51.9 / head_h(1) 26.8 (pitch 6.7, set_h 20.1, sock_h 5.5, set_gap 5, top_t 1.2) |
| Imperial 4.5, 3.5, 2.3 in | converted here (113.9/25.4 = 4.48; 88.8/25.4 = 3.50; 58.8/25.4 = 2.31) |
| DESIGNED: draft CAD (not printed) | F018-F020; MASTS:3 "DRAFT: not printed, not tested" |
| Crossover: no signals between two turnouts joined directly; route governed by the signal before the first | F014 (P263:1057-1058) |
| Siding signals on the link left out (crossover drawing) | consequence of F014: the link is the diverging leg of both turnouts |
| Mast to track centre 32 mm straight; 45 mm inside, 50 mm outside on 22 in curves; NMRA RP-7.3 HO; curved turnout leg counts as a curve; check with the longest car | F042 (SIG:219, CHK:36); SIG line 219 opened: "Check with the longest real car ... a turnout's curved leg counts as a curve" |
| Shelf hole 14 mm (9/16 in) under each foot, for the flat cable | F035 (MASTS:7); MASTS line 7 opened |
| Toe to toe: entry signals between them left out (four on the full-size draft); up to three masts per turnout | F015 (CHK:42); CHK lines 54-56 opened ("FS 2.7 leaves out four F signals ... Say up to three") |
| Turnout laid for a later phase: signal stays red toward the unused track | F016 as corrected: D-738 (decisions.md line 535, "signals stay red only toward unused track"), with D-733 and D-739 |
| Room or wall side, exact positions, wire lengths NOT KNOWN; coordinator, measured on site | F288 |
| Names entry, main, siding on drawings; F, M, S in the design document | F011 (D-725); F013 |
| Addresses on the test oval: hut number x 10 + 1 to 3, 11/12/13 at TC-01 to 41/42/43 at TC-04: PROPOSED | F130 (OVAL:118-121; FSC:63) |
| Drawn at 439 Stop | drawing state chosen; power-up state F207 |

Not sourced, left as not known: mast side of the track and wire lengths (coordinator, on site).

## Revision after the host marks of 27 December

| Change on the page | Source |
|---|---|
| Pointer to the junction page | page 507 |
| Turnout laid for a later phase: signal stays red toward the unused track | C-signals.corrections.md: cite D-738 ("signals stay red only toward unused track") with D-733 and D-739; replaces F016 citation of D-712/D-727 |

## Revision after the Fable check of 27 December

| Change on the page | Source |
|---|---|
| Placement Data heading states why the table matters: needed to drill the shelf and set each mast clear of passing cars | host mark p50 (host-marks-219.md line 13); rows of the table (clearances NMRA RP-7.3, shelf hole, addresses) |
