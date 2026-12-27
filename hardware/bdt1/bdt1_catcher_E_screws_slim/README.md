# BDT-1 bottom catcher, option E, slim tray with M5 screw pegs

DRAFT. Concept and model only. Nothing here was printed, sliced or tested. Sizes in mm. EST marks an estimate, UNVERIFIED marks a value that was not measured.

This replaces `../bdt1_catcher_E_pegs_in_tray` (printed pegs, 2026-12-25). The owner's correction of 2026-12-26: the pegs are M5 screws, height adjustable, and the tray was far too bulky. "Part of the tray" means the bar that holds the screws is part of the tray print. The screws themselves are hardware.

Pictures: `tray_slim_3d.png` (slim print beside the bulky one, then arriving, lifting, can in tray) and `tray_slim_section.png` (section through a screw peg, enlarged detail, view from above).

## 1. The screw pegs

- Two M5 screws stand up through a strap that is part of the tray print. Each has an M5 dome nut on its top end. The dome nut is what touches the can.
- Thread method: a captive M5 hex nut in a hex pocket in the underside of the strap, and an M5 jam nut on top of the strap. Reasons: the push of the can goes from the screw into the jam nut and onto the strap top face, so no printed thread is loaded; the screw can be turned up and down any number of times without wear; it needs no heat-set tool and no inserts, only M5 nuts the owner has. A self-cut thread in PLA would also work for a few adjustments but wears, and a stall would load it. A heat-set insert in a 10 strap works too but is one more part to buy and one more step.
- Screw: M5 x 60, FULLY threaded, head down. 55.0 is needed from the strap underside to the screw end at the nominal setting; the head then hangs 5.0 below the strap. A socket cap screw M5 x 60 is usually threaded only over the last 22, which does not reach the strap: use a fully threaded screw, a set screw or M5 threaded rod cut to 60.
- Spacing along the can: 66 centres. The first peg concept had 60. At 60 a 14 hole leaves 1.4 of floor between the hole and the corner of the finger slot; at 66 it leaves 3.5. 66 was taken. The 26 of the printed-peg draft is gone.
- Position: 34.1 from the hanger face (89.2 from the wall), 6.0 on the wall side of the can centre line, as the first peg concept.
- Height: dome nut top 15.0 above the seat (15.2 above the cart floor beside it) with the cart on its bottom stop. The can tips over the lip at 13.18, so 1.8 of travel is left. The model works from 14.2 to 17.2. The screws first touch the can with the cart 14.5 above its stop.
- To adjust: cart up, loosen the jam nut, turn the screw by its dome nut, tighten the jam nut. Each screw on its own.
- Dome nut size taken: 8 across with a round top, 10 high, 6 of thread. EST, not measured on the owner's nuts.

## 2. The gondola change

Smallest change found, and it is the same floor change as the printed-peg draft, with smaller openings:

- Two round holes, 14 diameter, through the floor and the belly at x 34.1, y -33 and +33. 3.0 clear all round the dome nut. The finger slot is not changed and the belly is not opened beyond the two holes.
- The floor lip moves from x 56 to 58 and is 3.83 above the floor in front of it (2.5 now), and the ledge is turned to fall 2 deg to the room (it rises 0.73 to the room now). The front edge is not moved, so the top hand-off land stays as tested.
- Is the 3.8 lip still needed with dome nuts: yes. The lip height comes from turning the ledge while keeping the front edge, and the move to 58 from the seated can (at 56 the higher lip would cut 0.38 into the seated can). Neither depends on the peg size. If the ledge is left as it is now (rising to the room), the can tips at a peg height of 10.21 but then has to run uphill 0.73 to leave the cart; that case was not taken.
- The present gondola cannot be used: the screws would hit its floor and belly (157 mm3 overlap in the model).
- Draft tub: 84.6 cm3 (85.6 now), about 103 g and 2.3 h EST. File `GONDOLA_FOR_SCREW_PEGS_DRAFT_DO_NOT_PRINT.3mf`; only the tub differs from the present gondola file.

## 3. The slim tray, before and after

| | Before (printed pegs) | After (this draft) |
|---|---|---|
| Size | 211 x 172 x 85 | 205 x 166 x 85 |
| Solid volume | 622 cm3 | 172 cm3 |
| Mass EST | about 351 g | about 171 g |
| Print time EST | about 8.0 h | about 3.9 h |

Mass and time are estimates from the mesh, scaled on the one sliced tub (103.7 g, 142 min); plus or minus 30 %. Neither tray was sliced.

The outside size hardly changes, and it cannot change much: the length is the reach from the C-beam side slot (2 from the wall) to the front of the tray (207 from the wall), the width is the can length plus clearance, and the height is from the strap under the cart to the clamp screws. What changes is what fills that box.

What the print is now:
- a cradle sheet 2.0 thick (2 deg ramp, 2 dip, 45 deg stop), with a bead under the entry edge and a front flange 2.4 x 17 for the light bar;
- two arms 4 thick, 158 apart inside (17.5 beyond each end of a centred can), each with a window, turning in at 45 deg to a clamp plate 6 thick on the C-beam side face;
- a strap 25 x 10 under the cart for the two screws, joined to the cradle by a web 1.6 thick;
- four ears 14 wide on the arms with 6 holes for the cart-empty beam and the tray beam.

What was removed: the block from the tray down to the print bed and its pockets, the deep side walls, the 60 wide by 10 thick cross plate, the printed pegs and their cones, the thick clamp blocks, the separate posts for the sensors.

It prints in one piece standing on its front flange, 205 high on a first layer of 28 x 166. No face is steeper than 45 deg except the tops of the small holes (EST from the mesh). Whether a print that tall and narrow stays on the bed is UNVERIFIED; a brim is advised.

Further slimming that was not done: the web under the cart (about 20 cm3) could go if the strap is allowed to twist more, and the arms could be 3 thick. Neither was checked.

## 4. Rules and hazards

- Firmware rule decided by the owner: the firmware refuses to start any descent while the tray beam sees a can. Recorded here. No firmware was written or run for it, and the tray beam sensor is not chosen.
- Guard wall: none in this pass. No guard was found that is nearly free: the space under the cart is open from above, and a wall at the tray entry would stand in the path of the can.
- Exposed pinch points:
  1. Tray entry edge. The cart front face comes down 3 in front of the tray edge. The gap is closed from 16.5 above the bottom stop down. Up to 108 N (stall, EST).
  2. The two screws. They stand 49 above the strap, in the path of the cart. With the cart 40 above its stop there is 5 between a dome nut and the cart belly; the cart then comes down over them.
  3. Under the cart. Belly to strap 14 at the bottom stop, 8 at the hard stop; belly to jam nut 4 at the hard stop.
  4. Ends of the cart. 5 between each gondola end wall and the arm beside it, sliding past, not closing.
- A hand lying in the tray seat is not in the path of the cart. The tray beam is 33.5 above the tray floor, so a flat hand in the tray may not block it (inferred from geometry).

## 5. Checks

`check_table.json`: 65 rows. 47 pass, 7 FAIL, 8 NOT RUN, 3 info. Limits are written in each row and none was adjusted.

FAIL:
1. Cart moment while the can rolls in at the top, 4.49 N.m, 84 % of the seller's 5.338 against the 70 % limit taken. This failed before this work (present floor 4.54, 85 %) and is not caused by it.
2. Full tray, cart at the switch trip (3 below the stop): a waiting can 8 off centre is touched (1.5 mm3).
3. Full tray, cart at the hard stop: the gondola meets the waiting can (centred can from 5.2 below the stop, can 8 off centre from 2.5 below).
4. If the cart drives onto a waiting can: 6.4 N.m on the cart at stall, 120 % of the seller's figure.
5. Fingers over the tray entry edge (pinch point 1).
6. Hand under the cart at the screws and the strap (pinch points 2 and 3).
7. One screw taking the whole 108 N stall at 45 deg off its axis: 636 MPa against 450. That screw would bend. Shared by both screws at the full-tray angle (31 deg) it is 194 MPa, and all on one screw at 31 deg it is 389 MPa; both pass.

Rows 2 to 4 are reached only if the cart descends onto a full tray, which the firmware rule in section 4 is meant to prevent. With the cart on its bottom stop the waiting can is not squeezed (pass).

NOT RUN:
1. A can lying skewed or off centre on two pegs 66 apart (not modelled).
2. The firmware rule (no firmware written or run).
3. Whether a hand in the tray blocks the tray beam (inferred only).
4. Fit of the printed nut pocket and whether the jam nut keeps the height (needs a print).
5. Creep and fatigue of the strap.
6. Whether the tall standing print stays on the bed.
7. Slicing (Bambu Studio was not started).
8. Opening the files in Bambu Studio.

Passed, in short: no overlap and at least 2.6 clear between catcher and draft gondola at riding, first touch, tip, bottom stop, switch trip and hard stop, also at the ends of both adjustment ranges; clear of the wheels and of the lift bottom end (1.9 to the bottom mount in the model, real mount UNVERIFIED); the can tips with 1.8 of travel left and runs to the tray seat with no uphill in 18 cases (EST, 2D); top hand-off on the draft gondola 12 of 13 (the one failure is FAIL 1); strap 11.9 MPa at the screw hole at stall against 16.7 (EST); arms 3.2 MPa against 8.3 (EST); tray one watertight body, fits the bed.

Strap stiffness under the 108 N stall with two M5 screws (EST, simple beams): strap sags 1.05, arms droop 0.43, so the pegs go down about 1.5; under one can 0.05. The turn in the arm, the clamp and the twist of the strap are not included; expect more.

Run on the solids: interference rows, can path, full tray, lift bottom end, mesh checks, 3MF files. Run as 2D or roll models (EST): tipping, roll-out, top hand-off. Hand calculation (EST): screw, strap, arm, clamp. Inferred or judged, not run: hand rows, "nothing breakable".

## 6. Hardware

| Item | Count |
|---|---|
| M5 x 60 screw, fully threaded (or M5 threaded rod 60 long) | 2 |
| M5 dome nut | 2 |
| M5 hex nut (1 captive in the strap, 1 jam nut on top, per screw) | 4 |
| M5 x 10 screw for the clamp | 4 |
| M5 T-nut for the C-beam side slots | 4 |
| M5 washer under the clamp screw heads | 4 |
| Light bar, 144 x 16 x 7.5, stuck to the front flange | 1 |
| Beam sensor pairs, 6 holes (cart empty, tray full); type not chosen | 2 |

No wall holes.

## 7. Files

- `TRAY_SLIM_DRAFT_DO_NOT_PRINT.3mf`, `stl/tray_slim_DRAFT.stl`
- `GONDOLA_FOR_SCREW_PEGS_DRAFT_DO_NOT_PRINT.3mf`, `stl/tub_cart_DRAFT_for_screw_pegs.stl`
- `check_table.json`, `es_numbers.json`, `build_result.json`, `check_handoff_E_gondola.json`
- `tray_slim_3d.png`, `tray_slim_section.png`
- Scripts, run in this order with `py -B`: `es_model.py`, `es_build.py`, `es_handoff_check.py`, `es_checks.py`, `es_draw.py`. They read the earlier folders and change nothing outside this one.
