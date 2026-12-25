# Can hand-off: Glacier Station to the gondola

Model check only. Nothing has been printed, built or tested. "EST" marks an estimate. Sizes in mm.

## Verdict

1. Across the track and in height the hand-off works as drawn. The new cart mount left the gondola in the same place: hanger face 55.1 from the wall, gap to the unloader 3.3, gondola sill 3.0 below the unloader land. The can rolls in, touches nothing on the way and stays in.
2. Along the track it does not work as drawn. The unloader accepts a car that stops 6 out of place. The gondola accepts a can only 5.0 off centre, and 3.4 if the can is turned 3 degrees. Past that, the can end meets the front edge of the gondola end wall and the can stops on the land. The earlier unloader check ended at the land and did not test this.
3. Fix: two small printed guide wings on the wall posts of the wall stand (in this folder). With them, a can 6 out enters the gondola. Without them, the train has to stop within 2.5 of the station centre and the C-beam has to be within 1 of it.

## Set-out dimensions

Set the C-beam first, park the gondola at the top, then place the station against the gondola. Measure the gap and the sill height at the gondola; they matter more than the distance to the wall.

| Set out | Nominal | Accept | Check at the gondola |
|---|---|---|---|
| Track centre at the station to the wall face | 195 | 192 to 200 | Gap from the land end to the gondola front 5.3 (2.3 to 10.3) |
| Station centre line to C-beam centre line, along the track | 0 | 1 either way | Same space at both ends of the gondola |
| Shelf top to C-beam top end | 77 | 75 to 79 | Gondola sill 3.0 below the land (1 to 5) |
| Station square to the wall | parallel | 1 over the 133 gondola length | Same gap at both ends |
| Shelf notch for the gondola | 152 wide, 135 from the wall | width 150 to 154, depth 134.5 to 135 | Gondola passes with 5 each side |

- The drawings use 193 for the track. 195 is suggested because the gap can be much larger than 3.3 without harm, but only about 1 smaller. If the track is set at 193, everything still fits.
- The C-beam bottom end is then 1423 below the shelf top (1500 beam).
- The unloader stands on the shelf and needs the rail top 4.0 above the shelf top (EST in the unloader model). If the track is higher (cork under it, for example), pack the unloader up by the same amount and raise the C-beam by the same amount.

## What happens at the edges

Computed with a simple contact model (EST).

| Condition | Result |
|---|---|
| Gap under 2 | The gondola can rub on the land or on the opened wall plate on its way up and down |
| Gap 2.3 to 10.3 | Rolls in |
| Gap 13 to 23 | Still rolls in while the sill is level with the land or lower. Not recommended: the can ends have no guide over the gap |
| Sill 1 to 5 below the land | Rolls in |
| Sill level, or up to 2 above the land | Rolls in within the model at gaps up to 18, with no margin for a dirty or sloping land |
| Sill 3 or more above the land | The can stops on the land or in the gap |
| Sill 8 or more below the land | The can stays in, but the bump on the cart reaches the seller's moment figure |
| Roof | Does not limit the height. The can clears the roof edge by 9.4 and the gussets at the roof ends by 4.5. It gets within 1 of the roof only with the sill 21 below the land |

## Findings

1. **Clearances on the path (nominal).** Roof 4.5, end walls 5.0, hanger 6.9, arm 13.1, magnet catch screw 13.4, top switch 15.8, sensor brackets 16.5, top mount 16.9, C-beam 22.0, mountain cover 25 or more. Gondola to the land 3.3, to the wall plate when open 3.0, to the sensor brackets 9.0.
2. **Speed (EST).** 0.25 m/s at the land end, 0.38 m/s at the foam pad.
3. **Staying in (EST).** The can rolls back 5 off the pad and settles. With a pad twice as springy it rolls back 14. It would have to go back 37 and then climb 3 to leave. The back wall is above the can centre, so it cannot leave on the wall side. An empty can also stays in.
4. **Bump on the cart (EST).** Peak moment 1.2 to 3.3 N.m for a few milliseconds, 23 to 61 percent of the seller's 5.34 N.m. With the sill 5 below the land and the stiffest cart assumed it is 4.5 N.m, 85 percent, which is why the check is marked FAIL. Keep the sill near 3 below the land. If the seller's lower figure (0.507 N.m) is the one that applies, every case is over it. The cart README does not settle which applies.
5. **Shelf notch.** The gondola goes down through the shelf, so the shelf needs a notch at the wall. The decision "no shelf hole" was made for the wiring. The notch in the room models (170 wide, 138.1 deep) is too big: two wood screws of the wall stand (125 from the wall, 85 each side) fall on its edge and 5.6 cm2 of the stand foot has no wood under it. Use the notch in the table.
6. **Ceiling.** With the rail at 2642 and a 2740 ceiling (both rough) the arm on the gondola roof reaches 2757 parked and 2763 on the hard stop: 17 to 23 through the ceiling. The arm is for looks only. Without it the roof reaches 2737 on the hard stop, 3 clear, and lifting the gondola off by 8 leaves 1. Measure both heights before printing the arm.
7. **Ski towers and sensor brackets.** The top ski towers and the C-beam sensor brackets stand in the same place (21 cm3 overlap). Fit one or the other.

## Guide wings

| | |
|---|---|
| Files | `guide_wing_pos_y.stl`, `guide_wing_neg_y.stl`, one of each |
| Size | 34 x 43 x 11, 3.4 cm3 each |
| Print | Flat on the bed as saved, no supports, 3 walls, any PLA or ASA |
| Fixing | One M3 x 10 self tapping screw each, into a 2.5 hole drilled 7 deep in the inner side of the wall post, 52.5 above the rail top (56.5 above the shelf). The lip hooks round the track side of the post and stops it turning |
| Order | After the plates and the wall carriage are in, with the gondola lowered out of the way |
| What they do | Bring the can to 3.5 or less off the station centre before it reaches the gap. That leaves 1.5 for C-beam centre error |
| Clearances | Plates and wall carriage 2.0, gondola 3.3, can riding past 5.9 (2.9 if 3 off centre), light beam 1 6.6 |
| Energy (EST) | A can 6 out uses about 6 of its 13 mJ to be pushed over. Past about 6 out it may stop |

The gondola prints do not change.

## Not verified

1. All rolling, speed and force figures. They rest on assumed stiffness, bounce and friction.
2. Whether a can that touches a wing turns and jams. In the model it needs a 6.8 degree turn. Test on the bench with the car 3 and then 6 out.
3. How closely the train stops.
4. The 0.4 gap between cart plate and C-beam, which moves the gondola front by the same amount.
5. Rail height over the shelf (4.0), track height, ceiling height, wall flatness, shelf depth.
6. A shelf that slopes toward the room, or a C-beam out of plumb. Neither was run. Set both with a level.
7. The new electronics leads near the wall posts were checked by coordinates only: the nearest passes about 2 above the wing.

## Files

| File | What it is |
|---|---|
| `handoff_3d.png` | 3D cut-away, plan and dimensioned section with the can at four positions |
| `check_handoff.json` | 10 checks passed, 5 failed (findings 2 of the verdict, 4, 5, 6 and 7), with all numbers and the sweeps |
| `hc_scene.py`, `hc_sim.py`, `hc_check.py`, `hc_draw.py` | Scripts. Run `py -B hc_check.py`, then `py -B hc_draw.py`. They read the other folders and write only here |
