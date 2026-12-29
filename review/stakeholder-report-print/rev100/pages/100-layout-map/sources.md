# Sources, page 100 Layout Plan by Phase (revised 27 December after the host's marks)

Primary sources: layout-map/index.html line 202 (P), line 206 (phase sets) [MAP]; study/layout-study/variants.py line 22 (GEO: TB, TS legs, S2) [VAR]; study/turning/turning-design.md [TD]; decisions.md; host marks (rev100/host-marks-219.md). Fact sheet G-nnn. Shared geometry: g1map.py in this folder.

| Fact | Source |
|---|---|
| Lead: preliminary layout options; finalizing layout and phasing finalizes controllers and the full communication, logic and power system | host mark, sample p16 |
| Track pieces, positions, phases | [MAP] lines 202, 206 |
| Track per phase 16.5 / 44.0 / 94.0 m; added 16.5 / 27.5 / 50.0 m (16.47, 27.50, 49.98; totals 16.47, 43.97, 93.95), one decimal so the sums agree with page 109 | calc for this page: g1map.metres() over [MAP] paths at 36.1 units/m, L3, CR, NL left out (method of the map page) |
| Double track column: kitchen south second track S2 9.3 m (drawn) | [VAR] line 22 (S2 path), calc 9.34 m; host mark sample p9 "ASSUME DOUBLE TRACK ON SE KITCHEN", p16 "SEPARATE COLUMN FOR IF GOING DOUBLE TRACK" |
| East side second track 4.5 m, not drawn; basis printed on the page (hatch 2 wall to the south-east corner) | calc: hatch 2 wall line y 277.3 to the south-east corner y 440 ([MAP] lines 114, 202), /36.1; no source draws or sizes this track; host mark p9 "ASSUME DOUBLE TRACK ON SE KITCHEN" |
| Loading only at A; C (kitchen east wall, staff lockers) and Nelson unloading as proposed options; E at the offices | host marks p16 ("REMOVE THE LOADING AT CRESTON AND NELSON"), p38 ("EAST WALL STAFF (LOCKERS)"), p172 (C on kitchen east side, D to E); reading to be confirmed (stated on page) |
| West siding (formerly siding at C) | [MAP] WB; host mark p16 "UNLESS USED AS A SECOND DELIVERY POINT" |
| Hatch 2 triangle leg TB, 1.71 m, 2 turnouts, Phase 2 | [TD] lines 112 to 119; [VAR] line 22; G-157; corrections file (Phase 2) |
| South triangle leg TS, 1.50 m, 2 turnouts, arrival bend redrawn, Phase 3 | [TD] section 3.2 (TS); [VAR] line 22 (TSL, ARA, ARRS) |
| Turnouts laid / in use / roughed in 6;2;4, 12;8;4, 16;16;0; 2 fewer without the west siding | [MAP] line 510; D-739; sample p19 footnote |
| Roughed in: Phase 1 TW, TL, TN, TE; Phase 2 WY.E, WY.W, WY.S, TS | [MAP] phase sets and turnout positions (as in the earlier page, layout_map_figure.py lines 39 to 41); host marks p19, p20 |
| How a junction is roughed in: turnout laid so finished track is not reopened; signal red towards the unbuilt part | D-727 ("signal toward an unbuilt part stays red"); sample p18 footnote |
| Power and locking of a roughed-in leg: not known yet (coordinator) | facts/wye.md line 92 ("What the roughed-in wye gets in Phase 1 is not recorded: power on the legs ... how the two turnouts ... are locked"); D-746 is a proposal for the triangle and wye reversing piece only, not decided |
| Reversing rail cuts W-G1 to W-G3 made when the track is laid, bridged by a wire link until trains change direction there (proposed); drawn on built track, not on the stub | [TD] section 2.2 (gap table: W-G1 on L1, W-G2 on L2, W-G3 on N2) and 2.3 ("Phase 1 without the triangle in use still needs W-G1, W-G2 and W-G3 cut now and bridged with a wire link") |
| Rail cut positions follow the final layout | host mark sample p9 (rail cuts not a decision) |
| Triangle in use from Phase 1: 3.2 m of N1 laid early, one reversing output | [TD] lines 88 to 98; G-154 |
| Blocks 5, 10, 16; trains | [MAP] line 510; G-174 |
| Wall openings | G-002, G-074 |
| Supports: Phase 1 designed, H1 to H3, R1 to R8, 52 anchors; Phase 2 rough only, adds H4 to H9, R9 to R12, 64 anchors; Phase 3 rough only, type H at every beam | origin/member/joe-braun-FLOW/track-supports:docs/track-supports.md lines 105 to 108 and 224 to 225 ("Later phases, rough only ... Don't order from these"), head 7ca23618; PR 289 |
| Line names under revision; new names not known (host) | host mark p17 "WINDEMERE LINE MAKES MORE SENSE TO BE CRESTON TURN. NEED TO REVISE NAMES"; D-825 (11); decisions page 982 item 49 |
| Why it matters (table): phase sets what is bought and installed first; roughed-in turnout avoids reopening finished track at 2.3 m | host mark p16 (finalizing layout and phasing finalizes controllers and the full comm, logic, power system); host mark p50 (every table says why it matters); [TD] section 2.3 (avoid work on laid track at 2.3 m); D-727 |
| Radius 610 mm (24 in), 560 mm (22 in) only where space limits it (same figure as page 103) | host mark sample p15; D-825 (2) |

## Host answers of 28 December (D-826)

Source for every line below: decisions.md D-826 (01:20 UTC 29 December, 18:20 Vancouver 28 December, UTC-7).

- Foot: "C and E as read from the host's marks of 27 December (sample page 172); to be confirmed" changed to "C, E and both triangle places confirmed by the host; triangle geometry proposed". Source: D-826 items (1) and (2): C on the kitchen east wall (staff lockers), unloading, optional; the offices are E. Text shortened to keep the page within its frame.
- Lettering checked: C is the dashed box on the kitchen east side ("C, optional") and in the Beer places row (kitchen east wall, staff lockers); E is at the offices on the map and in the Phase 3 column. No D left at the offices. No change needed.
- Map labels "hatch 2 triangle (proposed)" and "south triangle (proposed)" kept: the geometry is still proposed (D-826).
- Line names: "under revision; new names not known yet (host)" kept; new names are to be suggested to the host, not decided (D-826 item (5)).
- Foot sources: "host decisions of 24 to 27 December" changed to "24 to 28 December". Source: D-826.
