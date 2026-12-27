SUPERSEDED 2026-12-26: owner wants M5 screw pegs and a slimmer tray, see bdt1_catcher_E_screws_slim

# BDT-1 bottom catcher, option E, pegs printed in the tray

DRAFT. Concept and model only. Nothing here was printed, sliced or tested. Sizes in mm. EST marks an estimate, UNVERIFIED marks a value that was not measured.

Owner decision 2026-12-25: option E (rigid pegs, open gondola), with the pegs and their bar made as part of the catcher tray and not as a separate part.

Frame used in all files: x from the hanger face toward the room (the wall is at -55.1), y along the can, z up from the seat (the point where the seated can touches the cart floor). Heights are given with the cart on its bottom stop unless stated. The switch trips 3 below the bottom stop and the hard stop is 6 below it.

## 1. What changed from E as first described

| Item | E as first described (bdt1_catcher_simplified README) | This draft |
|---|---|---|
| Pegs | two M5 bolts with 8 dome nuts on a separate bar | two printed pegs, 16 diameter with a hemisphere top, printed with the tray |
| Bar | separate bar under the cart | cross plate 10 thick that is part of the tray print |
| Peg spacing | 60 centres, two 14 holes in the floor | 26 centres, both pegs come up through the finger slot |
| Peg height | 12.2 above the seat | 13.9 above the seat (14.1 above the floor beside the peg) |
| Cart floor step | 2.5 high at x 56, ledge rises 0.73 to the room | lip 3.8 high at x 58, ledge falls 0.66 (2 deg) to the room |
| Parts to print | tray, bar, plus bolts and nuts | one print, plus the draft gondola tub |

Reasons, each from the model:

1. A printed peg has to be much thicker than a bolt (section 3). A 16 peg needs a 22 opening. At 60 centres that opening breaks into the finger slot (the land left would be -3.3). The pegs were moved in to 26 centres and the finger slot was lengthened 14.9 toward the wall, so there are no separate peg holes.
2. The ledge has to fall to the room or the can stops on it. The front edge was left where it is (3.79 above the seat) so the top hand-off is not disturbed, which raises the lip to 4.45 above the seat.
3. With the higher lip left at x 56 the lip corner would cut 0.38 into the seated can. At x 58 it is 0.70 clear.
4. The 12.2 in the earlier README is confirmed for the present 2.5 step and an 8 dome nut (the model gives 10.21 to tip, plus 2). It does not apply to this draft: the lip is higher and further out and the dome is 16. Here the can tips at 12.12 and the peg top is set 1.8 above that.

## 2. Numbers

### Pegs
- Diameter 16, hemisphere top radius 8.
- Position: x 34.1 from the hanger face (89.2 from the wall), 6.0 on the wall side of the can centre line, 13 each side of the centre (26 centres).
- Top 13.9 above the seat with the cart on its bottom stop. Length above the cross plate 47.9.
- Foot: cone from 16 at 12 below the seat to 21 at the plate, root fillet radius 3. The cone top is 3.4 below the cart floor at the hard stop.
- Clearance to the floor opening: 3.0 all round at the bottom stop, the switch trip and the hard stop (run on the solids).
- The pegs first touch the can with the cart 13.4 above its stop. The can centre is over the lip with the cart 1.8 above its stop.
- Force to push the can over the lip, both pegs together: 2.9 N without friction, 3.6 N at friction 0.5 (EST). Stall is about 108 N.

### Cross plate and tray
- Cross plate: x 20 to 80, 160 wide, 10 thick, top 34 below the seat. Clear of the cart belly: 14 at the bottom stop, 11 at the switch trip, 8 at the hard stop.
- Tray starts 3 in front of the cart front edge and 2.5 below it. 2 deg ramp, 2 dip, 45 deg stop. Can centre in the tray 173.5 from the wall. Front of the print 213.1 from the wall, light bar front 214.6.
- Side arms 6 thick, 6 clear of each end of the cart. Clamp block on each side face of the C-beam with 2 x M5 x 10 and T-nuts per side (4 screws).
- The clamp block stops 2.9 short of the lift's bottom mount. The clamp pad of the earlier concept would have cut 837 mm3 into the bottom mount in the model.
- Posts with 6 holes for two beam sensors: one line through the can in the cart, one through the can in the tray. Sensor type not chosen, fit UNVERIFIED.

### The one site setting
The only setting is the height of the whole catcher on the C-beam. The pegs cannot be set one by one.

- How to set it: cart on its bottom stop, slide the catcher until the tray entry is 2.5 below the cart front edge, tighten the four M5 screws.
- Working range: tray entry 0.5 to 3.3 below the cart front edge (catcher 2.0 high to 0.8 low; peg tops 15.9 to 13.1 above the seat).
- Low limit: peg tops 1.0 above the height that tips the can.
- High limit: tray entry still 0.5 below the cart front edge.
- If a second can is to wait in the cart on a full tray without touching the roof, lying up to 8 off centre, the high limit drops to 0.4 above nominal (run on the solids).

### Print
- One piece, printed as it sits on the lift, pegs up: 211.1 x 172.0 x 85.1. It fits the 256 x 256 x 256 bed (250 used). No split is needed.
- One watertight body, 622 cm3 solid. Mass about 350 g, time about 8 h (EST from the mesh, scaled on the one sliced tub; plus or minus 30 %). Not sliced.
- Supports: none expected (EST from the mesh). The pocket ceilings under the tray are bridges 22 to 23 wide between ribs. The tops of the screw and sensor holes are small.
- Layers lie across the pegs.

## 3. Strength of a printed peg (EST)

Material figures are estimates and were not measured on this printer or filament: printed PLA about 50 MPa along the layers, about 25 MPa across them, limit taken as strength divided by 3 (8.3 MPa across the layers).

| Case | Worst stress, MPa | Limit, MPa | Result |
|---|---|---|---|
| Full-tray jam at stall, shared by both pegs (27 deg off the peg axis) | 2.0 | 8.3 | pass |
| Same, all 108 N on one peg | 4.0 | 8.3 | pass |
| Stall on one peg, load 45 deg off the axis | 7.3 | 8.3 | pass |
| 50 N sideways knock on one peg top | 3.1 | 8.3 | pass |

Compression alone is under 1 MPa in every case. Bending governs, at the top of the cone.

Compared with the bolt version, for a sideways load at the peg top:

- M5 A2-70 bolt (grade UNVERIFIED) starts to bend at about 74 N.
- A printed peg of the same size as the bolt and nut (8) breaks at about 27 N. A printed peg is weaker than the bolt at equal size and it breaks along a layer line without warning. The bolt bends and stays in one piece.
- Plain printed pegs break at about 53 N (10), 92 N (12), 147 N (14), 219 N (16).
- 16 on the cone foot breaks at about 388 N. That is the size chosen. 14 on the same cone gives about 260 N.

Creep, fatigue and impact were not assessed.

## 4. Draft gondola for the pegs

Only the tub changes. End walls, inlays, roof, stripe, lock cap and hanger are the current parts.

- Lip moved from x 56 to x 58 and raised from 3.06 to 4.45 above the seat (3.8 above the floor in front of it, was 2.5).
- Ledge turned: it falls 0.66 from the lip to the front edge. The front edge height is not changed.
- Finger slot lengthened from x 38 to x 23.1 and made 48 wide over that length (44 at its wall end now).
- Belly opened under the pegs: x 21 to 47, 38 wide, pointed ends.
- Tub 81.76 cm3, was 85.59. One watertight body, print size 84.7 x 104.0 x 143.0, unchanged. About 99 g and 2.3 h (EST).
- New bridges when the tub prints on end: the two flat ends of the lengthened slot, 16.9 long and 2 deep (EST).
- The present gondola does not work on this catcher: the pegs hit its floor and belly (1639 mm3 overlap in the model).

## 5. Checks

Full table with values and limits: `check_table.json`. 57 rows: 43 pass, 6 FAIL, 6 NOT RUN, 2 information only.

| Group | Rows | Pass | FAIL | NOT RUN | Info |
|---|---|---|---|---|---|
| 1 Catcher to gondola (solids) | 11 | 10 | 0 | 0 | 1 |
| 2 Can out of the cart | 7 | 6 | 0 | 1 | 0 |
| 3 Top hand-off on the draft gondola | 13 | 12 | 1 | 0 | 0 |
| 4 Full tray | 8 | 3 | 3 | 1 | 1 |
| 5 Hand in the tray | 4 | 1 | 2 | 1 | 0 |
| 6 Printed peg strength | 7 | 6 | 0 | 1 | 0 |
| 7 Print files | 7 | 5 | 0 | 2 | 0 |

### Failed
1. Top hand-off, cart moment while the can rolls in: 4.49 N.m, 84 % of the seller's 5.338 N.m against a 70 % limit (sill 5 below the land, stiffest cart, EST). This row failed before this work (4.54 N.m, 85 %, on the present floor). It is not caused by the pegs.
2. Full tray, switch trip: a second can lying 8 off centre is touched by the gondola 3.0 below the bottom stop. A centred can is 2.2 clear at the switch trip.
3. Full tray, hard stop: the gondola meets the waiting can 5.8 below the bottom stop (centred can). The cart reaches the bottom stop itself without touching the can (4.8 clear centred, 0.8 clear with the can 8 off centre).
4. Full tray, if the cart drives onto the waiting can: the motor stalls at 108 N on the pegs, 6.4 N.m on the cart, 120 % of the seller's figure (EST). The clamp does not slip (EST).
5. Hand, fingers over the tray entry edge toward the wall: the cart front face comes down 3 in front of the tray edge. The gap is closed from 16.5 above the stop down. The 15 hold does not cover it.
6. Hand under the cart: the pegs stand in the cart path and the cart comes down onto them. No guard in this draft.

### Not run
1. Can skewed or off centre on two pegs 26 apart (not modelled, needs a test print).
2. Firmware rule for the full tray (no firmware written or run).
3. Firmware hold with a hand in the tray beam (same).
4. Creep, fatigue and impact of the pegs.
5. Slicing: Bambu Studio was not started.
6. Opening the 3MF files in Bambu Studio.

### What was run and what was inferred
- Run on the solid models: all interference rows, the setting limits, the can against the cart while pushed, the lift bottom end, the full-tray clearances, watertight, single body, bed fit, overhang faces.
- Run as a 2D model (EST): peg height and tip point, push force, roll into the tray, timing, the top hand-off roll model (44 cases, all end at rest on the pad).
- Hand calculation (EST): peg and plate stresses, bolt comparison, stall moment, clamp slip.
- Inferred, not run: no supports needed, mass and time, behaviour of a skewed can, anything about firmware.

## 6. Firmware rule

No descent of the last 15 with the tray beam blocked.

- The pegs first touch the can 13.4 above the stop, so a hold at 15 is before any lifting.
- If the rule is broken with a can in the tray, the second can is lifted by the pegs until it leans on the first (about 4 N on the pegs, 1.9 N on the first can, EST) and stays behind the lip. The cart reaches its bottom stop. It jams only if the cart overruns the bottom stop.
- The 15 hold does not protect fingers on the tray entry edge. A hold at about 41 above the stop would be needed to leave 25 open there (25 is this draft's own figure, not from a standard).
- Going up: only when the cart beam is clear.
- Elevator speeds, timeouts and STOP logic are not changed by this work.

## 7. Unverified

- That a full can lifted on two pegs 26 apart tips straight over the lip.
- That a full can rolls off a 2 deg printed ledge and down a 2 deg printed ramp.
- PLA strength figures, and the M5 screw grade used for comparison.
- Cart side play and the real position of the bottom stop. The 3 clearance in the opening is taken from the earlier peg concept.
- Can diameter 66.2 and length 123 are model values.
- T-nut grip of 300 N each (figure from wall_lift_v2, EST).
- Beam sensor type and fit in the 6 holes.
- No supports, print mass and print time: not sliced.
- Strength of the gondola floor with the longer slot and the opened belly: not checked.
- The top hand-off roll model does not contain the floor slot.

## 8. Open questions for the owner

1. Lip height: the lip is now 3.8 above the floor (was 2.5) because the front edge was kept. The alternative is to keep a 2.5 step and drop the front edge 1.4, which changes the top hand-off. Which is preferred?
2. Hold height: keep the rule at 15, or raise it to about 41 so the tray entry edge stays open when the tray beam is blocked?
3. Is a guard wanted over the gap between the cart front and the tray edge, and at the two ends under the cart?
4. Catcher height: set at nominal, or 0 to 0.4 above nominal at most if a second can is expected to wait on a full tray?
5. Is 26 between the pegs acceptable, or should a test print of the pegs and one tub come first?
6. Which beam sensors, so the posts can be drawn to fit?

## 9. Files

| File | What |
|---|---|
| `ce_model.py` | geometry, 2D can model, strength, clearances. Writes `ce_numbers.json` |
| `ce_build.py` | STL and 3MF files, mesh checks. Writes `build_result.json` |
| `ce_handoff_check.py` | top hand-off re-run on the draft gondola. Writes `check_handoff_E_gondola.json` |
| `ce_checks.py` | pass and fail table. Writes `check_table.json` |
| `ce_draw.py` | the two pictures |
| `TRAY_WITH_PEGS_DRAFT_DO_NOT_PRINT.3mf` | one plate, the one-piece tray with pegs |
| `GONDOLA_FOR_PEGS_DRAFT_DO_NOT_PRINT.3mf` | three plates, draft tub plus the unchanged gondola parts |
| `stl/tray_with_pegs_DRAFT.stl`, `stl/tub_cart_DRAFT_for_pegs.stl` | the two meshes |
| `tray_with_pegs_3d.png` | the part alone, then arriving, pegs lifting the can, can in the tray |
| `tray_with_pegs_section.png` | dimensioned section through a peg, enlarged peg, view from above |

Run order: `py -B ce_model.py`, `py -B ce_build.py`, `py -B ce_handoff_check.py`, `py -B ce_checks.py`, `py -B ce_draw.py`.

No file outside this folder was changed. The existing models are imported and read only.
