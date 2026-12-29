# Sources, page 900 Wall Hatches

Fact sheet rev100/facts/G-hatches-layout.md (G-nnn); corrections file applied (G-090/G-102 line numbers: HW-1 is [290] L160, HW-2 L161).

| Fact | Source |
|---|---|
| Plan: Phase 1 track pieces N2 L2 WE WA WT WQ WX WW, roughed-in L1, L3, stubs; turnout positions TW (725,296), TL (796,296), TN (760.5,262), TE (891.4,264) | layout-map/index.html line 202 (path data), phase sets line 206 (KIT, OFF); G-148 |
| Hatch marks: hatch 1 x 796 to 804, y 134 to 161; hatch 2 x 878 to 905, y 273 to 281 | layout-map/index.html line 114; G-151 |
| Wellness room outline x 800.1 to 907.2, y 120 to 277.3 | layout_map_figure.py line 54 (same outline as the earlier report's layout figure) |
| A at (828,122.6), B at (868,205) | layout_map_figure.py line 79 (figure positions) |
| Map plus or minus 15 % | G-147 preface ([TD] L9, L58 to L60) |
| Two motorized hatches where the Phase 1 loop enters and leaves the wellness room; privacy and sound | G-002 |
| Motors from the start, no hand-pulled version | G-003; G-272 |
| Phase 1 work | G-004 |
| Walls not fire-rated | G-009 |
| Trains may run with people in the room; shut hatch stops the trains | G-010 |
| All track dead while a hatch is not proven open: proposed, owners to agree | G-016 |
| Hatches not built or measured; sizes and forces estimates or assumptions | G-006; G-013 |
| On order: 10 Rev H boards (lift designer's word); the two command stations (EX-CSB1), ordered by the host | PR #290 docs/wall-hatches.md b3e1cd34 L76 to L77; finances.md row F-1 (both ordered, delivery 4 to 12 January) |
| No motor before the bench emergency stop is built and tested | G-007 |
| Close: track dead first; 1.5 s; 50 mm/s or less; hard stop; magnet holds | G-234 to G-238 (section 5.1 steps 1 to 5); G-024 |
| Open: OPEN button, hatch stop ES3 or ES4, a master stop (MS1, ES5, MS2, ES6) or loss of power releases the magnet; the track power stop EST and the station stops ES1, ES2a, ES2b leave the hatches energized | stop design (study/stop-design/emergency-stop-design.md) section 2 table, rows ES1, ES2a/ES2b, ES3/ES4, EST, MS1 to ES6, and 3.1 "EST cuts the 15 V only"; lift and hatch design 4.2 (ES3 or ES4 in the hatch 24 V); G-240; G-241 (Fable check, 27 December: "any stop" corrected) |
| Track back on after RESET 1 or 2 and RESET T | G-242; G-243 |
| Hatch 1: W1, under beam 8, one straight track | G-090 (corrected line [290] L160) |
| Hatch 2: south wall, two tracks after the turnout, frozen | G-102 (corrected line [290] L161); G-008 |
| Clear width 125 (130 near a curve); 250 = 95 + 2 x 39 + 38.5 | G-091; G-104 |
| Clear height 143, deck underside 2267 to 2410 (110 above rail) | G-092 |
| Rough 150 x 153, sill 2262, head 2415; 350 x 153 | G-093; G-105 |
| Panel 165 wide 0.21 kg; 290 wide 0.33 kg | G-094; G-106; G-022 |
| Frame about 465 (60 for drive, clutch, spring); about 715 | G-094; G-106 |
| Clear above frame 191 haunch / 291 elsewhere, not measured; hatch 2 not known | G-095; G-107 |
| Status DESIGNED revision 10; hatch 2 frozen | G-005; G-283 (body revision 10); G-008 |
| Wall 92.1 mm stud, 1/2 in board each side, 117.5 mm, not built | G-081 |
| Can car 66 mm, about 80 mm above rail, estimate; half-width 39 on 0.46 m curve, governs | G-085; G-087; G-108 |
| Finger gap at least 25 mm | G-088 |
| Clear height 110 = 80 + 25 + 5, proposed, open for owners | G-089 |
| Overlap 75 mm estimate settled for the report | G-019 |
| Door type A rises into the wall, B slides sideways; after site measured; lift designer (mechanics are the lift designer's area) | G-014; G-012; G-293 |
| Drive revision 9: 20 N slip clutch, 10 N spring, magnet | G-033; G-035; G-037 |
| Lift designer: NEMA 17 belt drive both ways, no spring | G-015; G-271 |
| Owner decision: passive safe state proven with power removed; spring meets it; stands until owners decide | G-271 (D-540 passive safe state; [290] L48; [LH] L20); task instruction of the coordinator for this chapter |
| Hatch 1 wall conflict (north wall W1 vs north-south wall line on the map) | G-275 |
| Hatch 1 rough 150 x 153 vs 200 x 200 coordinator check | G-276 |

## Revision of 27 December (host marks)

| Change or fact | Source |
|---|---|
| "Hatch design at revision 10" | PR #290 docs/wall-hatches.md at b3e1cd34, line 3 (status, revision 10) |
| Why the sizes matter now: openings framed with the walls, not cut later; walls not built yet | PR #290 docs/wall-hatches.md line 156 |
| Headroom at hatch 1 decides the door type | PR #290 docs/wall-hatches.md lines 83, 103 to 104; G-099 |
| Lift designer, 27 December: NEMA 17 belt drive both ways, belt slips at 20 N, no spring | G-015; G-034; PR #290 lines 75 to 77 |
| Owner decision: every machine has a passive safe state, proven with power removed; spring opens the hatch. Belt drive, no spring: door A falls shut, "not a passive safe state as D-540 words it"; door B stays put, free to push: owners accept that as its passive safe state or keep a spring | G-271; PR #290 docs/wall-hatches.md L113 to L126, L433 to L434 (D-540) |
| Drive: design (slip clutch, spring) DESIGNED; lift designer's belt drive PROPOSED | G-033; G-035; G-015 |
| 24 V from the one 24 V main supply, 12 V for the hatch node from a buck converter; ratings and models not known | host decision of 27 December (host marks p184, p187: "24V MAIN AND BUCK CONVERTOR"), as given in the chapter task |
| 3D view, hatch 1 type B, panel open: clear 125 x 143 (z -33 to 110 about the rail), wall 117.5, panel 165 laps 20 each side and 10 above and below, parks 75 past the opening edge, frame about 465 along the wall, 60 mm of it for drive, clutch, spring (closing side), top and bottom guides 40 deep, contact edge on the fixed jamb, OPEN-A and OPEN-B at the open end, can car 66 wide 80 high | G-091; G-092; G-081; G-020; G-094; G-019; G-023; G-027; G-038; G-085 |
| Drive box at the open end, beyond the parked panel and the OPEN-A/OPEN-B end jamb; closed side ends with the 20 mm jamb that holds the contact edge. Frame 82.5 left of the opening centre to 382.5 right of it: 20 jamb + 125 opening + 75 overlap + 165 panel + 20 jamb + 60 drive = 465 | PR #290 b3e1cd34 docs/wall-hatches/make_openings.py L62 to L77, L95 (fend = p0 + pw + JAMB; drive = fend + 60; label at fend + 30); docs/wall-hatches.md L192 to L193 (corrected after the Fable check; the earlier calculated position at the closing side was wrong) |
| Panel passing the rails: not designed (bottom guide drawn only beside the opening) | G-301 |
| Guide and drive box thicknesses, rail section: schematic, not labelled (no source size) | none (stated in the foot) |
| Removed from this page: hatch 1 wall and rough opening conflict (stands on page 904) | G-275; G-276 |

## Host answers of 28 December (D-826)

Source for every row: decisions.md D-826 item (3), 01:20 UTC 29 December (18:20 Vancouver, 28 December), host's words: 'that would be the intent. nned to explore this.' Read as: the 24 V main is intended to replace each machine's own 24 V supply; not designed; the stop, fusing and 0 V separation for one supply are being explored (coordinator). No new stop arrangement, fuse value, wire or rating was added.

| Change | Source |
|---|---|
| Power bullet: '24 V main supply' no longer reads as feeding the hatch drive by decision. Now: 'hatch node 12 V from a buck converter on the 24 V main (host); drive on the main: host intent, being explored (coordinator); ratings, models not known.' The 27 December decision named only the 12 V supplies | D-825 (1); D-826 (3) |
| Foot sources: 'host answer of 28 December' added | D-826 |
