# A smaller wall opening at hatch 2

2026-12-25. Track arrangement and width only. The hatch and the supports are designed by another team member. Nothing has been measured on site.

**Result: put the turnout outside the wall, so that one track passes through it. The rough opening drops from 450 mm (18 in) to 200 mm (8 in), the same as hatch 1.** The track outside moves 0.55 m (22 in) further from the wall. Picture: `hatch-2-today-and-proposed.png`.

**The price is beer delivery time:** about 4 to 6 s more for a single beer, and 15 to 18 s more (4 %) with four orders at once, against today's plan. Simulated.

Words used here
- *Rough opening*: the hole in the wall frame. *Finished*: the clear width left after lining.
- *South leg*: the track outside the wellness room that runs back to the lounge.
- *Toe*: the single-track end of a turnout.

## Why 200 mm (8 in) is about the smallest
- Half a can is 33 mm. Add 4 mm sway, 5 mm track position and 25 mm finger gap: 67 mm on each side, 134 mm in all. Finished width 140 mm (5 1/2 in).
- Add 12 mm lining and 10 mm framing on each side: 178 mm. Next nominal size: 200 mm (8 in).
- These are the allowances of `../pr-290/check.json`. Only a smaller finger gap would make it narrower.

## Widths (mm)
Calculated by `sweep2.py`. A second calculation, `check_sweep.py`, was written separately and cuts the car with the whole wall thickness: every value for today's plan, for A and for D agrees within 1 mm. The "rough" column is the calculated need; the nominal size follows.

| Arrangement | Finished, can car: room face / far face | Finished, 85 ft car: room face / far face | Rough need | Nominal rough | South leg moves out |
|---|---|---|---|---|---|
| Turnout as drawn on the map, about 790 mm radius | not split by car: 181 / 227 for all cars | same | 271 (298 if the turnout ends up 50 mm further in) | 300 (12 in) | 0 |
| **Today's plan:** turnout moved 0.17 m towards B, 900 mm radius | 250 / 326 | 222 / 296 | 370 (411 with 50 mm tolerance) | 450 (18 in), as in `check.json` | 0 |
| **A. Turnout outside, 900 mm (36 in)** | **134 / 135** | **106 / 110** | **179** | **200 (8 in)** | **0.55 m (22 in)** |
| A, 700 mm (28 in) | 134 / 135 | 106 / 110 | 179 | 200 (8 in) | 0.39 m (16 in) |
| A, 559 mm (22 in) | 134 / 135 | 106 / 110 | 179 | 200 (8 in) | 0.28 m (11 in) |
| B. Turnout further inside, tracks parallel, 61 mm apart | 195 / 200 | 171 / 174 | 244 | 250 (10 in) | 0.38 m (15 in) |
| C. Curve begins 0.09 m inside, turnout outside, 12 degrees | 137 / 138 | 115 / 115 | 193 | 200 (8 in) | 0.55 m (22 in) |
| C. Curve begins 0.27 m inside, 24 degrees | 139 / 142 | 118 / 119 | 220 | 225 (9 in) | 0.35 m (14 in) |
| D. One straight track at 10 degrees | 135 / 135 | 106 / 106 | 200 | 200, no spare | see D |
| D. One straight track at 20 degrees | 138 / 138 | 107 / 107 | 225 | 225 (9 in) | see D |

- In A the result does not depend on the exact turnout position: 50 mm nearer or further gives 180 or 178 mm. Other turnout sizes (185 to 258 mm long, 10 or 12 degrees) give 178 to 179 mm.
- 61 mm is the track spacing in the supports draft. At 50 mm, B needs 233 mm: still 250 (10 in) nominal. For two trains side by side the spacing would have to be about 90 mm (66 + 2 x 4 + 2 x 5, plus 6 clear), but only one train at a time uses this turnout.

## The variants

**A. Turnout outside: recommended.**
- Toe 100 mm (4 in) outside the wall centre, just past the hatch trim and the 20 mm shelf gap. It is then 0.18 m from the panel; the lift design asks for 0.15 m.
- The shelf starts 99 mm from the wall centre (59 half wall, 20 trim, 20 gap), so the turnout starts right at the shelf end. If the hatch frame needs more room, the turnout can go up to 50 mm further out. The opening stays the same and the south leg moves out by the same 50 mm.
- The turnout is outside the hatch and is reached from the pool table side, on a stepladder. A light curtain on that wall face, and the cable sleeves below the opening, have to clear the turnout and its motor. Their sizes there: not known yet.
- Trains in the room that wait for this turnout have to stop at least 0.23 m (9 in) from the wall centre, so that they stand 0.15 m clear of the panel. The map stops them 0.18 m from the wall centre, so its stopping point moves 50 mm (2 in) north.
- With locomotives that store 3 s of power that rule is 0.41 m. The toe would go 0.23 m further out and the leg with it. Those locomotives are barred for now.
- Straight track in the wall. Passenger cars run straight through on their way to the kitchen. Both running directions and all trains can use it.

**B. Turnout further inside: not recommended.** Opening 250 mm, and the turnout sits 1.21 m from B. A train with 6 beer cars reaches 1.34 m and would stand on it. The frame does not fit.

**C. Curve begins inside: not recommended.** At 12 degrees it saves no room outside. At 24 degrees it saves 0.20 m, but the opening is larger and the kitchen track lands 0.18 m further west and needs an S-bend.

**D. Slanted crossing or shifted track.** A slant makes a single-track opening wider, and does not remove the spread of two tracks. A sideways shift changes where the opening sits, not its size.

**E. Others looked at.**
- Undo the 0.17 m move: 300 mm (12 in), but the turnout ends 0.11 m from the wall centre, against the 0.15 m asked for.
- Turnout inside the wall itself: about the same width as A, but the panel and the shelf gap would cut through the turnout.
- Branch to the kitchen from the south leg: that puts the kitchen track across the middle of the pool table room. Rejected.

## What A changes on the map

| | Today | A, 900 mm |
|---|---|---|
| South leg from the wall centre | 0.52 m (20 in) | 1.07 m (42 in) |
| Phase 1 loop | 14.4 m (47 ft 2 in) | 15.4 m (50 ft 6 in) |
| B to the turnout | 1.44 m on the map, 1.27 m after the 0.17 m move | 1.91 m (6 ft 3 in) |
| Lap through the kitchen | | 0.70 m (28 in) longer |
| Track to lay, all of Phase 2 | | 0.71 m (28 in) more |
| Turnouts, blocks | | same number |

- **B:** the lift stays where it is. A loaded train with 6 beer cars reaches 1.34 m (4 ft 5 in) past B. It stands clear of the turnout and 0.39 m (15 in) short of the hatch panel. On today's plan, moved turnout, it stands on the turnout.
- **Dead rail at B** for 6 cars was put at 4.2 m in all (`beer-rush/sizes.py`). That does not fit between B and the hatch in any variant. Open point of the beer train study.
- **Lounge triangle:** keeps its shape and moves 0.55 m with the leg. In Phase 3 the track towards the wye needs an S-bend; there are 3.24 m for it and it needs 1.30 m at 900 mm radius.
- **Short new leg beside the wellness room (proposed for Phase 2):** moves with it, about 0.08 m further west. 1.47 m of leg is left beside it, was 1.55 m.
- **Turning moves:** all still possible, both ways round. The leg between the lounge triangle and the gap outside hatch 2 is as long as before (2.25 m), and the track towards the wye is 0.15 m longer.
- **Reversing electronics:** same number of gaps and parts. The gaps move with their turnouts. The section inside grows from 11.4 m to about 12.4 m, so trains fit better. The gap outside hatch 2 lies 1.07 m from the wall centre, was 0.60 m.
- **Kitchen east side:** the track between this turnout and the Creston turnout becomes 1.36 m, was 1.83 m. That turnout has to move about 0.47 m south, or the signal between them stands inside the turnout. Then **Creston and Nelson sidings together are about 0.2 m too long**, or 0.43 m with the short new leg. One of them fits; both need a redraw.
- **"New track" proposal:** its kitchen shortcut runs 0.33 m south of today's leg and would have to move too. Not drawn.

## Does it fit in the room outside?
- **Walls:** yes on the plans. The leg ends 0.91 m (36 in) north of the end of the kitchen wall.
- **Beams and ducts:** the leg still crosses beams 7 and 8, further along. The next duct enclosure is about 2.1 m (7 ft) further south.
- **Supports:** H2 and H3 slide 0.55 m along their beams. R8 to the middle of H2 becomes about 2.75 m along the track. The nearer posts of H2 stand 0.25 m closer, so the free span is about 2.50 m; the load check covers 2.65 m. Corrected from 2.66 m. R8 then stands under the turnout, 0.17 m from the wall centre. Moving R8 0.3 m south takes it off the points and shortens the span to 2.20 m. No extra support by this count. The author has to confirm it.
- **Furniture:** the leg runs over the pool table area at 2.3 m height. The schematic supports plan TS-1 writes "pool table" exactly on the new line. D-532 accepts track over the pool table, with earthquake restraint and a catch edge. The units on the east wall are lower than 2.2 m. Position of the pool table, lights and sprinkler heads: not known yet.

## Does the parked panel and drive fit?
From the track centre line, by the author's own rule (75 overlap + panel + 20 jamb + 60 drive). Room: 438 to 457 mm to the east wall, 457 to 476 mm to the glass.

| | Towards the east wall | Towards the glass | Fits |
|---|---|---|---|
| Today's plan | 520 | 620 | no |
| **A** | **405** | **405** | **yes, by 33 to 52 mm east, 52 to 71 mm towards the glass** |
| B | 465 | 525 | no |

The plans are read to about 50 mm, so the spare is as large as the uncertainty. Towards the glass is the better side.

## Cost
- Parts with a rate on record (`layout-study/prices.json`): flex track $9.83 to $13.10, shelf $7 to $12, cable $4 to $8 per metre.
- A: **$21 to $34 more in Phase 1, $15 to $24 more in total after Phase 2.** Same turnouts and electronics.
- Saving on the narrower hatch and panel: no price on record by width, so not known yet.

## Beer delivery time
Simulator copied from `optimization`, 30 s stops, same orders and starts in each case, both directions, planner fault cured (`fix:1`). Mean from order to delivered. The range is twice the standard error of the paired difference. Phases 1 and 2 were run again with new starts for this check; the table holds both sets (`check_times.py`).

"Map" is the map as drawn. "Today's plan" has the turnout moved 0.17 m, the plan behind the 450 mm opening. The first version compared with the map only, which made the change look smaller.

| | Beers per case | Map | Today's plan | A, 900 mm | A against the map | A against today's plan |
|---|---|---|---|---|---|---|
| Phase 1, one order at a time | 520 | 149 s | 146 s | 150 s | +1 s (+/- 2) | **+4 s (+/- 3)** |
| Phase 1, four at once | 816 | 450 s | 444 s | 462 s | +12 s (+/- 3) | **+18 s (+/- 4), 4 %** |
| Phase 2, one at a time | 520 | 161 s | 158 s | 164 s | +4 s (+/- 3) | **+6 s (+/- 3), 4 %** |
| Phase 2, four at once | 816 | 357 s | 354 s | 369 s | +12 s (+/- 8) | **+15 s (+/- 8), 4 %** |
| Phase 3, one at a time | 320 | 91 s | not run | 90 s | -1 s (+/- 6), no change seen | |
| Phase 3, four at once | 256 | 403 s | not run | 413 s | +10 s (+/- 24), not certain | |

- Loading to B directly is the same length, 3.11 m. Only the way back round the loop is longer.
- The other variants against the map, four at once, first runs only: Phase 1 +17 s (A, 700), +14 s (A, 559), +4 s (B), +8 s (C, 24 degrees). Phase 2 +17, +13, +9, +7 s. A tighter curve does not win time back. All in `runs/table.txt`.
- No red signal passed and no trains touched in these runs.

**24 beers at once**, minutes until the last beer is delivered, against the map:

| | Runs each | Map | A, 900 mm | Change |
|---|---|---|---|---|
| Phase 1, one beer per train | 36 | 79.7 | 82.1 | +2.4 (+/- 0.2) |
| Phase 1, capacity for 6 beers | 12 | 39.6 | 40.2 | +0.6 (+/- 0.4) |
| Phase 2, one beer per train | 36 | 53.1 | 54.7 | +1.6 (+/- 5.1), not certain |
| Phase 2, capacity for 3 beers | 66 | 30.4 | 31.0 | +0.6 (+/- 0.2) |
| Phase 2, capacity for 6 beers | 76 | 33.2 | 34.4 | +1.3 (+/- 0.4) |

- **Fault found, not caused by this change:** with two 6-car beer trains and FREIGHT-01 in Phase 2, all three can block each other in the small loop. 1 of 80 runs on the map as drawn, 1 of 78 on today's plan, 3 of 80 with A. Too few to say that A is worse. The Phase 2 rule "at most two trains in the loop" has a hole. With 3 beer cars: none in 66 and 70 runs.

## Which phases and options
- **A:** Phases 1, 2 and 3. Lounge triangle, the short new leg, siding at A, siding at C: yes. Creston or Nelson: one as drawn, both after a redraw.
- In Phase 1 the turnout can be left out or only prepared, as today. The curve should be laid in its final place from the start.
- **B:** Phases 1 to 3, but not with 6-car beer trains at B. **C:** Phases 1 to 3 with an S-bend towards the kitchen.
- If only Phase 1 is ever built, one plain curve starting outside is enough, with the same 200 mm opening.

## Limits
- Turnout size: 258 mm, 12 degrees, from a search extract; angle point 120 mm from the toe is assumed.
- Can car and passenger car sizes are taken from the records or scaled, not measured.
- The map states +/- 15 % for positions. The curves on it are sketches.
- The simulator used no Creston or Nelson lifts here, and trains did not use the short new leg.

## Files
`check_sweep.py` and `check_times.py` second check. `sweep2.py` widths, `sweep2.json` all values at each plane. `make_sims.py` new track lengths, `lengths.json`. `mklists.py`, `mkcars.py`, `mkcars2.py` run lists. `table.py` tables, `runs/` results. `picture.py` picture.
