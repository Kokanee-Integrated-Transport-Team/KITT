# Double track with handover: design stage

28 December 2026. Study for decisions D-825, D-826 and D-827 (4). Paper only: nothing here is built, bought, measured or decided. Every part of this design is PROPOSED.

**What is compared.** (a) The layout as drawn. (b) As drawn plus the two short links that let every train change its direction of travel without backing up: the short link just outside hatch 2 (TB, 1.71 m, the hatch 2 triangle) and the arrival link at the kitchen south-west (TS, 1.50 m, the south triangle; host on sample page 45: "YES KEEP THIS"). (c) A double track with handover, as the coordinator suggested and the host agreed to study. "Handover" is not defined by the host; here it means the dispatcher moves a train from one track of the double track to the other at a crossover.

**Line names.** Present names only (D-827 (3)): Windermere Line (wellness room loop), Nelson Line (kitchen loop), BC Rail Port Line (office loop), Fort Langley wye.

**Source keys.** [MAP] `layout-map/index.html` line 202 (track paths), line 104 (outline) and line 114 (hatches). [VAR] `study/layout-study/variants.py` line 22 (TB, TS, S2) and the comment above it (S2 spacing). [TD] `study/turning/turning-design.md`. [PRC] `study/layout-study/prices.json` and `prices.md`. [G] `rev100/facts/G-hatches-layout.md` (row G-nnn). [P100] `rev100/pages/100-layout-map`. Map units: x east, y south, 36.1 units per metre ([TD] lines 57 to 60); curves are sketches, plus or minus 15 %. All lengths below are calculated by `geom.py` from the path data, unless a source is named.

## 1. Geometry

### 1.1 What is proposed

| Piece | Where (map units) | Length | Radius | Source |
|---|---|---|---|---|
| Turnout T2 on N2 | (849.4, 296), 0.52 m (20 in) south of the hatch 2 wall line (y 277.3) | | | TB's turnout place (852, 296) [VAR], moved 0.07 m (3 in) west for the larger radius |
| B1: north curve of track B, T2 to X1 | quarter circle from T2, then straight to (882.4, 332) | 1.52 m (5 ft) | 0.91 m (36 in) | 0.91 m is the radius [TD] line 115 advises for 85 ft cars |
| Crossover X1 (two turnouts and a diagonal) | B point (882.4, 332), A point (891.4, 384) | 1.47 m (4 ft 10 in) drawn | | 1.2 below |
| B2: track B, X1 to X2 | straight down the kitchen east side at x 882.4, corner, then west along y 460.8 | 10.80 m (35 ft 5 in) | corner 0.61 m (24 in) | host minimum 610 mm (24 in), D-825 (2) |
| Crossover X2 | A point (664, 469.8), B point (612, 460.8) | 1.47 m (4 ft 10 in) drawn | | 1.2 below |
| B3: track B, X2 to the kitchen west side | west along y 460.8, then a curve north onto the wye stem line x 568 at y 438.8 | 1.57 m (5 ft 2 in) | 0.61 m (24 in) | D-825 (2) |
| Track A | E1, CM, E2, NW, S1 as drawn [MAP], except the south-east corner | corner redrawn, 0.15 m shorter | corner 0.86 m (34 in), concentric with B's corner | [MAP]; 1.3 |

- **Track B total**, T2 to the kitchen west side: 13.88 m (45 ft 7 in). Parallel straight on the east side: 3.04 m (10 ft); on the south side, corner to X2: 6.88 m (22 ft 7 in).
- **How each end loop joins.** North: the wellness room loop keeps the turnout TE after B (WE to E1 and N2), so the Phase 1 loop stays closed. Its west end N2 now also leads, over T2 and B1, onto track B. So the loop joins track A at TE and track B at T2: one end on each track. South: track A runs straight on from S1 into the arrival track ARRS (BC Rail Port Line); track B curves north into the kitchen west side WC, which leads over the Fort Langley wye to the other end of the Port Line. One end on each track.
- **Taken out against the layout as drawn:** turnout TS at the end of S1 (A no longer branches there); the curve WLOW (0.97 m) whose place B3 takes; the west siding WB (2.93 m) and its turnouts CS and CN, because B3 joins the west side 7.2 units (0.20 m, 8 in) north of where CS stands; WC is 0.20 m shorter; the south-east corner of A is redrawn (1.3). The Creston and Nelson sidings (CR, NL) cannot be built: they are drawn 20.4 units inside track A and would cross track B.
- **Why track B is drawn inside.** Track B is drawn inside because it is joined to N2 at T2, so that the wellness room loop has one end on each track. This is a design choice, not a proven need. An outside track joined to track A by a turnout south of hatch 2 (as S2 joins S1, [VAR]) needs no crossing at that join; it was not drawn or checked here. Its centre would lie 0.19 m (7 in) from the outline at x 907.2; G-183 asks 44 mm beside a track centre, and no source read here gives a rule that 0.19 m breaks. Wall lift at C on the wall side of an outside track, and a shelf at 0.19 m from the outline: not known (coordinator). The layout study's S2 (outside S1, 9.34 m, [VAR]) is not used in this double track; the inside track along the south side takes its place.
- **Coordinator's figure of about 4.5 m for the east side.** Wall line to the south-east corner is 4.51 m (P100 sources). Track B on the east side is 4.48 m (14 ft 8 in): B1 1.52 m plus the straight from X1 (y 332) to the corner (y 438.8), 106.8 map units = 2.96 m (calc, `geom.json` DT_paths B1 and B2). Of this, 3.04 m (from the end of B1's arc at y 329 to the corner) runs parallel.

### 1.2 Track centres and crossover length

- **Drawn at 9 map units, 0.249 m (10 in) centre to centre.** Source: [VAR], comment above line 22: S2 lies "9 map units away (as other parallel tracks on this map are drawn)". Least distance between A and B anywhere, corners included: 0.249 m (`geom.py`).
- **Least real spacing known from a source:** about 90 mm for two trains side by side on straight track (G-130, [H2S] line 36); two loaded cars 66 mm wide touch at 61 mm spacing (G-191). The extra spacing needed on the 0.61 m and 0.91 m curves is **not known** (no source; coordinator, on the test table).
- **Crossover length (E, from a stated model; turnout type not chosen).** Turnout 0.26 m (10 in) long ([TD] line 81), frog angle 10 or 12 degrees (G-129). Model: each turnout turns through the frog angle on a circular arc, then a straight diagonal. Along the track: 1.44 m (4 ft 9 in) at 12 degrees and 1.68 m (5 ft 6 in) at 10 degrees for 0.249 m centres; 0.69 m (27 in) and 0.77 m (30 in) for 90 mm centres. The drawing uses 52 map units (1.44 m) along the track.

### 1.3 Radii used

- 0.91 m (36 in): B1, the north curve.
- 0.61 m (24 in): both corners of track B (south-east and where B joins the west side). The host's minimum is 610 mm, 560 mm only where space limits it (D-825 (2)); 560 mm is not used.
- 0.86 m (34 in): the south-east corner of track A, redrawn as an arc concentric with B's corner so that the centres stay 0.249 m. As drawn, that corner is a sketched curve (S1, [MAP]) whose radius falls to 0.39 m (15 in) at its middle (calc), below the host's minimum. Layouts (a) and (b) keep the drawn corner in this study; redrawing it there would change their lengths a little (not done).

### 1.4 Clashes and site checks

| With | Finding | Status |
|---|---|---|
| Hatch 2 | No new track through hatch 2: the opening keeps the two tracks of today (WE to E1 and N2, the legs of TE). B1 starts on N2 0.52 m (20 in) south of the wall line and runs south and east of it | calc |
| Gap W-G3 | W-G3 (877, 293) [TD] lies on N2 between T2 and TE: 0.77 m (30 in) from T2, 0.50 m (20 in) beyond the end of the 0.26 m turnout; [TD] line 81 asks 0.34 m or more | calc |
| N2 west of T2 | 1.48 m (4 ft 10 in) left between T2 and TL; a 6-car beer train is 1.34 m (G-118); the siding at A has 1.16 m clear ([TD] line 252) | calc |
| Hatch 2 triangle (place confirmed by the host, D-826 (1)) | B1 takes TB's corner and turnout place. TB and B1 cannot both be built (they leave T2 in the same direction). The triangle becomes TE, T2 and X1: TB's turnout K1 on E1 is replaced by X1 | calc; geometry proposed |
| The door | [TD] line 119 asks to check door swing, sprinklers and the free corner at the TB corner. B1 uses the same corner, 0.91 m instead of 1.09 m. Door position: not known | site visit |
| The shelf | Corner shelf for B1: about 1.0 m by 1.0 m (B1 spans 0.91 m east to west and 1.0 m north to south) plus 44 mm beside each track centre (G-183). Double track shelf on the east and south sides: at least 0.249 m + 2 x 44 mm = 0.337 m (13 in) wide. Phase 2 supports are "rough only" (P100 sources, PR 289); loads of 19 kg/m single shelf and 25 kg/m at 500 mm wide (G-182) | calc; supports not checked (track supports designer) |
| RFID readers | Carrier rails start 84 mm from a track centre (G-190). Between the two tracks at 0.249 m that leaves 81 mm for a carrier whose width is not known; at 90 mm centres a reader cannot stand between the tracks | calc; carrier width not known |
| C on the kitchen east wall (place confirmed, D-826 (2)) | C stands on track A, beside the wall. X1 occupies A from about y 332 to 384, beside the spot page 100 draws for C (map y 350 to 364). C must stand south of X1: A has 1.52 m (5 ft) of straight between X1 and the corner; a 6-car beer train is 1.34 m (G-118). With 90 mm centres X1 shrinks to about 0.7 m and frees about 0.75 m more. Beer trains that came onto track B over T2 reach C only by X1 (1.5). Exact position of C along the wall: not known | calc; position not known (host and site) |
| Creston and Nelson sidings | Cannot be built inside track B (1.1). C is served on track A; other trains pass on B | calc |
| South triangle (place confirmed, D-826 (1)) | TS (the S1 end turnout) goes and B3 takes the corner. The arrival link can still be added on the line of the wye stem: a turnout TQ where B3 meets the west side (568, 438.8), a straight leg south to T5 (568, 500), 1.70 m (5 ft 7 in); track A then runs into the redrawn arrival curve of the TS design (radius 0.66 m, [TD] section 3.2). Layout "DTS" in `geom.py` and `polarity_dt.py` | calc; geometry proposed |
| West siding | Clashes with B3 (CS would sit on B3's curve). Keeping it needs CS at least 0.20 m north plus a turnout length; not drawn | calc |
| Kitchen west wall | Both tracks pass the opening on the map (y 455 to 484): B 0.16 m (6 in) from its north end, A 0.39 m (15 in) from its south end. Page 100 gives a framed passage of 650 mm (page.py line 66). Two tracks at 0.249 m need 0.383 m (15 in) finished width by the hatch rule of 33 + 4 + 5 + 25 mm each side (G hatch basis, [H2S] lines 15 to 17), so 650 mm is enough on paper if the tracks are centred in it; position of the passage against the tracks: not known | calc; site visit |
| Outline | A is 0.44 m (17 in) from the east outline and 0.70 m (28 in) from the south outline; B is further in | calc |

### 1.5 Moves the crossovers allow

A single crossover joins the two tracks for two of the four moves. The hands chosen here:

- **X1, B point north of A point:** B southbound to A southbound; A northbound to B northbound.
- **X2, A point east of B point:** A westbound to B westbound; B eastbound to A eastbound.

| Move | How |
|---|---|
| Kitchen loop (Nelson Line) clockwise: TE, A south, A west, to the kitchen west side | A to B at X2 |
| Port Line clockwise: A to ARRS | straight on A |
| Train that came onto B over T2, to C or to ARRS | B to A at X1 |
| Train from the kitchen west side (B eastbound) to C or into the wellness room | B to A at X2 |
| Train on A northbound (from ARRS) to T2, to change its direction of travel at the hatch 2 triangle | A to B at X1 |
| Overtake a train standing on B | at X1 and X2, either direction |
| Pass a train standing on A | on B for trains between T2 and the kitchen west side, either direction, no crossover used (track B is a through route of its own: N2b, T2, B1, B2, B3, WC). Not possible for a train behind it on A (from TE, or from ARRS), and not possible towards ARRS, with these hands |

- So the rule that follows: long trains stand on track B, beer trains use track A, where C is. Reason: a train behind a train standing on B between the crossovers moves to A at X1 (southbound) or X2 (eastbound) and passes it, in both directions; a train standing on A cannot be passed by a train behind it on A, and a train on B cannot get past it towards ARRS.
- The other two moves at each end need a second crossover of the opposite hand (two more turnouts each) or a double crossover (four turnouts and a diamond crossing, no price on record). Not in this design.
- Changing direction of travel: N2 eastbound over T2, B1 and X1 onto A southbound; A northbound over X1, B1 and T2 onto N2 westbound. The same moves as TB gives ([TD] section 3.3), plus B southbound directly.

## 2. Turnouts, track and price

| | (a) As drawn | (b) Two short links | (c) Double track | (c) plus arrival link |
|---|---|---|---|---|
| Turnouts laid, Phase 1 / 2 / 3 | 6 / 12 / 16 [MAP] line 510 | 6 / 14 / 20 (sample page 45: 20) | 6 / 14 / 18 | 6 / 14 / 20 |
| Turnouts added or taken out | | + T2, K1 (Phase 2); + 2 for TS (Phase 3) | + T2, X1 x 2, X2 x 2; minus TS, CS, CN (Phase 2) | + TQ, T5 (Phase 3) |
| Track added, Phase 1 | 16.47 m (54 ft) | 16.47 m | 16.47 m | 16.47 m |
| Track added, Phase 2 | 27.50 m (90 ft 3 in) | 29.11 m (95 ft 6 in) | 40.07 m (131 ft 6 in) | 39.90 m (130 ft 11 in) |
| Track added, Phase 3 | 49.98 m (164 ft) | 51.74 m (169 ft 9 in) | 49.98 m (164 ft) | 51.93 m (170 ft 4 in) |
| Track in all | 93.95 m (308 ft 3 in) | 97.32 m (319 ft 3 in) | 106.52 m (349 ft 6 in) | 108.31 m (355 ft 4 in) |
| More than (a) | | 3.37 m (11 ft 1 in) | 12.57 m (41 ft 3 in) | 14.36 m (47 ft 1 in) |
| Reversing districts; gap places | 2; 7 | 2; 8 | 2; 7 | 2; 8 |
| Price, Phase 2 (low to high, middle) | $12,650 to $15,820 ($14,235) | $13,456 to $16,829 ($15,142) | $13,813 to $17,287 ($15,550) | as (c) |
| Price, Phase 3 | $17,510 to $23,110 ($20,310) | $19,120 to $25,094 ($22,107) | $18,673 to $24,577 ($21,625) | about $807 to $979 more than (c) |

- Track per phase by the method of page 100 (L3, CR and NL not counted); (a) reproduces page 100's 16.47 / 27.50 / 49.98 m. In (b) Phase 2 grows by TB (1.71 m) less 0.17 m of S1 and plus 0.07 m of WLOW, both redrawn for TS (E1 grows and S1 shrinks by 0.15 m for TB; no net change); Phase 3 by the TS leg and the redrawn arrival curve.
- (c) Phase 2: track B 13.88 m plus both crossovers 2.94 m = 16.82 m (55 ft 2 in) new; less WB 2.93 m, WLOW 0.97 m, WC 0.20 m and 0.15 m from the redrawn corner of track A.
- T2 sits on N2, Phase 1 track. By the roughing-in rule of page 100 ("turnout laid with the earlier phase: finished track is not reopened") it would be laid in Phase 1; Phase 1 then has 7 turnouts. The same holds for TB's turnout in (b); no source says so for either. PROPOSED.
- **Prices** (`price.py`). Report totals per phase and the pieces TB, TS and the west siding from [PRC]. The double track piece is priced with the unit rule of [PRC] pieces: per turnout one turnout, hut, hut box and fuse ($369 to $444); per metre flex, shelf and cable ($20.83 to $33.10); per block one detector and one reader ($32.80). Piece: 5 turnouts, 16.82 m, 6 blocks (section 4) = $2,390 to $2,971 (middle $2,681). With flex at the host's invoice figure of $8.97 per metre (page 980 sources line 44): $2,376 to $2,902. Credits: west siding piece $831 to $1,017; turnout TS with its hut $369 to $444 (calculated with the same unit rule, because the report's base row has no breakdown, [PRC] "Check against the report"); 1.33 m of track (WLOW, WC and the corner of A) $28 to $44.
- Arrival link with the double track: 2 turnouts, 1.78 m net track, 1 block by the same rule: $807 to $979. Calculated, not a [PRC] piece.
- Price: not known for rail joiners, roadbed, signal masts, rail cuts, reversing outputs and the wider shelf ([PRC] "Not priced in the records"). None of the three layouts needs a third reversing output (section 3).

## 3. Polarity (SAFETY)

### 3.1 Method

`polarity_dt.py` uses the method of `study/turning/polarity.py`: sections and their joints; a joint of end to start keeps the left rail on the left, end to end or start to start swaps it. Two changes:

1. The joints are not typed by hand. They are found from the drawn paths: two section ends join where they meet within 0.6 map units and their directions run on (the two legs of a turnout leave a point in the same direction and are joined only to the toe). **Check of the finder:** on the layout as drawn it finds exactly the 38 joints that `polarity.py` lists by hand, none more, none less. `polarity.py` itself was run as well; its output is copied into `polarity_result.txt`.
2. Two separate checks on every layout: (check 1) two-colouring of the section graph, as `polarity.py`; (check 2) both rails of every section drawn 0.3 units left and right of its centre line and followed from joint to joint: a section whose two rails end up joined is a short. Gaps cut both rails at their map point ([TD] section 2.2 table).

Then, for each district between gaps, the setting it needs at each of its gaps. A district whose gaps need both settings must be a reversing district.

### 3.2 Results

| Layout | No gaps | With gaps | Gaps | Reversing districts |
|---|---|---|---|---|
| (a) As drawn | short circuit: no assignment of rail polarity exists (both checks). The colouring meets a contradiction at 4 joints; their number and places depend on the section it starts from and do not locate the fault | **clean**, both checks | W-G1, W-G2, W-G3, W-G4, P-G1, P-G2, P-G3 ([TD] table) | Windermere (15.21 m of track), Port (46.91 m, office sidings included) |
| (b) Two short links | short circuit: no assignment of rail polarity exists (both checks). The colouring meets a contradiction at 5 joints; their number and places depend on the section it starts from and do not locate the fault | **clean** | the same seven, P-G3 on the redrawn arrival curve, plus P-G4 on the TS leg | the same two; without P-G4 two Port gaps face opposite rails |
| (c) Double track | short circuit: no assignment of rail polarity exists (both checks). The colouring meets a contradiction at 4 joints; their number and places depend on the section it starts from and do not locate the fault | **clean** with the same seven gaps as (a); W-G3 on N2 between T2 and TE | none at X1, none at X2, none at T2 | the same two; no third output |
| (c) plus arrival link | short circuit: no assignment of rail polarity exists (both checks). The colouring meets a contradiction at 4 joints; their number and places depend on the section it starts from and do not locate the fault | **clean** | seven of (a), P-G3 on the arrival curve, P-G4 on the link | the same two |

- **Order of the colouring.** Started from 40 other section orders, the colouring meets a contradiction at 2 to 4 joints in (a), 4 to 7 in (b), 3 to 7 in (c) and 4 to 8 in (c) plus arrival link (`polarity_result.txt`). The joints it names are where the walk of the graph meets a contradiction, not where the fault is. The no-gap result rests on the fact that no assignment exists, which check 2 confirms independently: both rails of every section are joined.
- **Where opposite rails face each other with the gaps in.** With the seven gaps of (c) (eight with the arrival link), the main district is one consistent piece that includes T2, B1, track B, both crossovers and track A from W-G4 to P-G3 (`polarity_result.txt`, "DT with the seven gaps"). Opposite rails then face each other only across a district gap whose setting is the other one: W-G1 and W-G4 when the Windermere district is set W, W-G2 and W-G3 when it is set N; P-G1 and P-G3 when the Port district is set Y, P-G2 (and P-G4 with the arrival link) when it is set M. No joint at T2, X1 or X2 is among them.
- **Settings found at each gap match [TD]'s table:** W-G1 and W-G4 one setting (N), W-G2 and W-G3 the other (W); P-G1 and P-G3 one (M), P-G2 and P-G4 the other (Y). Unchanged in (c).
- **Every gap of (c) is needed.** Taken out one at a time (each of the seven): the district is then joined to the main district and cannot flip, and two of its remaining gaps have rails of opposite polarity facing each other; a wheel on either shorts the track. This is [TD] section 2.1, "All gaps of a district are needed", confirmed for the new track graph.
- **Wheels and lit cars** bridge a gap as [TD] section 5.1 says; the rule "all gaps of a district that have a train on them must need the same setting" (5.1) is unchanged, because the districts and gaps are unchanged.

### 3.3 The graph check

Shortest cycle of joined sections through each joint of the new pieces, no gaps (`polarity_result.txt`, "--- DT"). This is a check of the joint graph; a train cannot run all of these cycles, because some pass a turnout from leg to leg (N2a, WE, E1 enters and leaves WE by the same end, at the toe of TE; CM, E2, XD1 does the same at the A turnout of X1; B2, B1, XD1 at the B turnout of X1). An odd number of swaps on a cycle means no consistent rail polarity exists on it.

| Joint | Swaps | Cycle of joined sections |
|---|---|---|
| T2: N2 west part to B1 | 1, odd | N2b, N2a, WE, E1, CM, E2, XD1, B1 |
| X1: B1 to the diagonal | 1, odd | the same cycle |
| X2: diagonal to S1a or to B3 | 0, even | XD2, B3, B2, B1, XD1, E2, NW, S1a |
| TE: WE to N2 | 0, even | the wellness room loop alone (Phase 1 needs no gap, as [TD] 2.1) |

- **The drivable fact.** The triangle TE, T2, X1 (sides N2a, E1 with CM, B1 with the X1 diagonal; tails WE, N2b, E2) turns a train, so it has an odd swap count. W-G3 on N2a and W-G4 on E1 cut two of its three sides, so the Windermere district breaks it, as it breaks TB's triangle in (b). Checked by hand against `geom.json` DT_paths and in `polarity_result.txt`.
- The cycles through X2 and the Port Line pass P-G2 or P-G3; the two-colouring with the seven gaps proves that no odd cycle is left anywhere.

### 3.4 The coordinator's reading, tested

Reading: "each crossover joins rails of opposite polarity and needs a reversing section; the loops need none if each loop joins the double track with one end on each track."

- **Pure two-loop line** (layout DOG in the scripts: only the wellness room loop, the double track and the office loop, no TE, no lounge triangle, no kitchen north side, wye with its WYE leg only; a test case, not a proposal):
  - without the crossovers: clean, no gap. **Confirmed:** the loops need none.
  - with the crossovers: odd cycles of joined sections through each crossover (for example WE, the room, L2, N2, B1, XD1, E2, CM, E1: 1 swap; a joint graph cycle, which passes the A turnout of X1 from leg to leg). **Confirmed:** each crossover joins rails of opposite polarity.
  - crossover diagonals cut at both ends: clean on paper, but the piece between the gaps is 0.88 m (35 in) in the test (1.47 m diagonal), shorter than a 6-car beer train (1.34 m, G-118) and far shorter than FREIGHT-01 (5.1 m). A train then bridges both gaps of one district at once and shorts the track ([TD] 5.1 counts the full train length). **Refuted** as a working design.
  - both loops cut off instead (gaps on E1 and N2 at the north, on ARRS and WC at the south): clean; north loop 15.18 m, south loop 48.81 m of track, both longer than every train. So with crossovers **the loops must be the reversing sections**, the opposite of "the loops need none".
- **Double track as proposed here (c)**, with TE, the lounge triangle, the kitchen north side and the wye kept: the two districts of the layout as drawn already break every odd cycle. X1 and X2 then join rails of the **same** polarity, and need no gap and no reversing section of their own. Cutting only the crossover diagonals leaves a short circuit (no assignment of rail polarity exists, both checks): the Fort Langley wye and the lounge triangle still turn trains and nothing then breaks their odd cycles. **Refuted for (c).**

### 3.5 What this needs on site

- Rails cut where the final layout needs them (host, D-825 (5)); the places above are map places from [TD], to be marked on the real shelf after measuring.
- No source checks frog polarity of the four crossover turnouts; each is a normal turnout whose frog follows its route (page 406, turnout frog). Not designed here.

## 4. Signals and blocks (PROPOSED)

Rules used, from the report pages: one detector per block (BD20, C-signals F071; detection H20); a block counts occupied while any turnout in it is not lined (B-turnouts TF-22); each gap is a block limit ([TD] 2.2); up to three masts per turnout, entry, main and siding (page 501, F015); two turnouts joined directly (crossover): no signal between them, the route is set from the signal before the first (page 501, F014); a train books its whole passage up to a standing place that takes its full length ([TD] 5.2); signal red towards a roughed-in leg (page 100, D-727).

**Blocks**

| Block | Extent | Holds | Change against (a) |
|---|---|---|---|
| A north | W-G4 to X1, with the A turnout of X1 | | new |
| A east (block NW of the map) | X1 to the south-east corner | C on the kitchen east wall | reused |
| A south (block S1 of the map) | corner to X2 | one long train | reused |
| A west | X2 to P-G3, with the A turnout of X2 | | new |
| B north | T2 to X1, with the B turnout of X1 (T2 inside N2's block or here: not set) | | new |
| B east | X1 to the south-east corner | | new |
| B south | corner to X2 | long trains | new |
| B west | X2 to the kitchen west side, with the B turnout of X2 | | new |
| West siding WB | | | goes |

Six blocks added, one taken out (the price in section 2 counts six detectors and readers). Whether B east and B south stay two blocks (so that two trains can stand on B) is a dispatcher choice: not set.

**Signals** (masts; heads and aspects as pages 502 and 507)

| At | Signals | Route set |
|---|---|---|
| T2 | entry on N2 for eastbound trains; main on N2 for westbound trains from TE; siding on B1 for northbound trains | straight to TE or curve to B1 |
| X1 | one per track and direction before the crossover: A southbound, A northbound, B southbound, B northbound; none between the two turnouts | straight, or over the diagonal (B to A southbound, A to B northbound) |
| X2 | the same four: A westbound, A eastbound, B westbound, B eastbound | straight, or over the diagonal (A to B westbound, B to A eastbound) |

- 11 masts at the new turnouts. The masts of TS and of the west siding go; their number on the full-size draft is not counted here.
- Aspect for a route over a crossover diagonal: not set by any source. Page 507 gives "Slow route, 431 or 435" only for a move into a triangle; proposed the same for the diagonal and for T2's curve.

## 5. Simulation variants

### 5.1 Files and how they were made

Copied from `study/layout-study` into this folder: `base_today.html` (dispatcher page), `run.py`, `m3.js` (unchanged), `variants.py` (changed, below), `selftest.py` (kept as `selftest_orig.py`). New: `selftest_dt.py`, `eqcheck.py`, `pagecheck.py`, `mkrunlist_dt.py`, `runlist_dt.json`, `probe/` (a copy that also records time on track B).

The harness cannot express a crossover or a second track that runs beside several blocks: it knows sidings beside one block (S2 beside S1), legs between two turnouts (TB, TS) and junctions where a section ends. **Nearest faithful model built:** new add `DT` in `variants.py` = a long S2 from the turnout K1 to TS (11.58 m), 9 map units inside track A, beside CM, E2, NW and S1, used together with TB (which stands for B1) and with the Creston, Nelson and west sidings taken out.

| Variant in the harness | Settings |
|---|---|
| as drawn | `gone []`, `add []` |
| two short links | `gone []`, `add [TB, TS]` |
| double track | `gone [CR, NL, WB]`, `add [TB, DT]` |
| ... lt | the same, long trains may use the new moves (`lt 1`), for the tests where a train changes its direction of travel |

What `DT` changes in the page: track B drawn and in the planner's graph (from WE over E1, and from the kitchen north side over the through section of TB, onto B; from B on as from S1); in the block logic of Phases 1 and 2 a train takes B when any of CM, E2, NW or S1 is held by another train, except a loaded beer train for the kitchen east wall place, which stays on track A; turnout stretches at K1 and TS; a signal at each end of B (as the harness gives every siding).

### 5.2 Every difference between the model and the proposal

1. **X1 is a single junction at K1** where TB (for B1), E1 (track A) and the two tracks south of it meet. All four moves are open: A or TB to A or B. The proposal's X1 allows only B to A southbound and A to B northbound (plus T2, B1, B directly). The model is more permissive here.
2. **K1 is one turnout resource:** only one train at a time passes the whole junction. In the proposal a train on A and a train on B pass X1's area at the same time when neither uses the diagonal. The model is slower here.
3. **X2 and B's join to the kitchen west side are the drawn turnout TS:** both A and B lead to the west side and to ARRS. The proposal sends A only to ARRS and B only to the west side, joined by X2 (A to B westbound, B to A eastbound). The model lets B reach ARRS without X1, and is one resource at TS.
4. **Track B is one block** of 11.58 m, signals at its two ends only; the proposal has four blocks on B (section 4). In the model one train at a time stands on B, and no train follows another onto it.
5. **Lengths and places:** model B 11.58 m from K1 to TS; proposal 12.36 m from X1 to the west side plus the diagonals. The model keeps the drawn (sketched) south-east corner of track A; the proposal redraws it at 0.86 m. T2 at 852 with TB's radius 1.09 m (model) instead of 849.4 and 0.91 m. K1 at y 335.4 against X1 at y 332 to 384.
6. **C on the kitchen east wall** is run on the harness place n (Nelson). In the double track model n stands on track A (NW), as in the proposal; in the other two layouts it stands in the Nelson siding NL, as the harness draws them.
7. **Not in the model:** the arrival link with the double track (layout (c) plus arrival link), rail polarity and gap settings (none of the layouts has them in the harness), barrier arms.

### 5.3 Safety self-test (the harness's own rules)

`selftest_dt.py` applies the pass rule of `study/layout-study/selftest.py`: a run fails on an exception, a red signal passed, two trains touching, two trains holding the same track, a late order, or all trains stopped for good. Loading only at A (D-825 (3)); unloading at B (Phases 1 and 2), B and E (place d, Phase 3), and the kitchen east wall option (place n).

| Layout | Runs | Problems |
|---|---|---|
| as drawn | 120 | 0 |
| two short links | 120 | 0 |
| double track | 120 | 0 |
| two short links, long trains may use the new moves | 24 | 0 |
| double track, long trains may use the new moves | 24 | 0 |
| **All** | **408** | **0** |

- Trains that changed their direction of travel on request: 48 of 48; longest 1,222 s of simulated time.
- First run of the double track found 2 late orders (Phase 2, beer for place n: the beer train kept taking track B past the place). Fixed in `variants.py` (a loaded beer train for n stays on A); then 0 problems. The results file of the passing run is `st_dt_bda372aa.jsonl`.
- **The change leaves the other layouts untouched:** `eqcheck.py` ran the 264 runs of "as drawn" and "two short links" with the original harness of `study/layout-study`: all 264 identical, computing times left out.
- **Track B is used:** probe copy, double track, Phases 2 and 3: a train stood on B in 111 of 112 runs (`probe/probe.jsonl`).
- No beer delivery time is given here. `runlist_dt.json` (1,200 runs: the plan in Phase 2 and Phase 3, the three layouts plus "as drawn" and "two short links" without the west siding, because the double track has none) is prepared for the next stage, not run.

## 6. Not known

| Item | Who finds out |
|---|---|
| What the host means by "handover" | host |
| Real track centres on straight track and on 0.61 m and 0.91 m curves, for 66 mm loaded cars | coordinator, test table |
| Turnout type and frog angle, so the real crossover length | coordinator |
| Position of C along the kitchen east wall | host, site visit |
| Door swing, sprinklers and free corner at the hatch 2 corner | site visit |
| Position of the 650 mm kitchen west wall passage against the tracks | site visit |
| Shelf and supports for the double track on the east and south sides | track supports designer |
| Whether both long trains (5.1 m and 4.9 m) stand on B between X1 and X2 (10.80 m) with clearance | coordinator, after the real geometry |
| Aspect for a route over a crossover diagonal | signal designer |
| Beer delivery time with the double track | next stage (`runlist_dt.json`) |

## 7. Files (all in this folder)

- `design.md`: this file.
- `geom.py`, `geom.json`: paths and lengths of all layouts (AD, SL, DT, DTS, DOG).
- `polarity_dt.py`, `polarity_result.txt`: polarity checks and the graph check.
- `price.py`: track and price calculation.
- Earlier self-test files, kept as record: `st_dt_b93758bf.*` (81 runs before the fix, 2 late orders), `st_dt_f4e7cf43.*` (the same 81 runs after the fix, 0 problems). The passing full run is `st_dt_bda372aa.*`.
- `plan.py`, `plan.svg`, `plan.png`: the drawing.
- `variants.py` (with `DT`), `base_today.html`, `run.py`, `m3.js`, `selftest_dt.py`, `st_dt_bda372aa.json` and `.jsonl` (self-test), `eqcheck.py`, `eq_orig.json` and `.jsonl` (equality check), `pagecheck.py`, `probe/`, `mkrunlist_dt.py`, `runlist_dt.json`, `selftest_orig.py`.
