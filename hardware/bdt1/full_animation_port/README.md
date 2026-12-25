# Full unloader concept animation in two versions: PORT and MOUNTAIN

NOT VERIFIED: concept animations, model only. Nothing has been printed, built or tested. The sensor beams are infrared and invisible in real life; they are drawn as thin red dashed lines.

Sizes are in mm. "(est.)" marks an estimate or an assumption. World axes: x out from the wall, y along the wall (unloader at 0, elevator at -610), z up from the floor.

Date: 2026-12-24. Made so the team can compare the two ideas in full. Both versions have the same story, cameras, length, captions and frame numbers. They differ only in the dress: the top cover, the colours of the unloader, the cart on the wall lift and the colours of the tray. Started from `../full_animation_v2/` (kept, not changed).

## Files

| File | What it is |
|---|---|
| `unloader_animation_port.gif` | Version A, PORT. 1000 x 620, 272 frames at 80 ms a frame, 21.8 s plus a 1 s hold on the last frame, loops |
| `unloader_animation_mountain.gif` | Version B, MOUNTAIN. Same size, frame count and timing |
| `unloader_animation_side_by_side.gif` | Port on the left, mountain on the right, 1286 x 423, the same frame number in both halves, labelled |
| `storyboard_port.png`, `storyboard_mountain.png` | Ten key frames of each version, the same frame numbers on both sheets |
| `render_port.py` | One script for both versions. `py -B render_port.py port all 8` and `py -B render_port.py mountain all 8` render every frame on 8 processes, then build the GIF and the storyboard. `py -B render_port.py sbs` builds the side-by-side file from the frames of both. `py -B render_port.py mountain still cover:0.9 fast` renders single frames for a check |
| `_frames_port/`, `_frames_mountain/` | One PNG per frame, the cached cover meshes and the FLOW panel insets |
| `render_log.txt` | Output of the last full render |

The earlier single file `full_system_animation_port.gif` (old bin, no light bar, no cover shot) is replaced by `unloader_animation_port.gif` and was removed from this folder.

Nothing outside this folder was changed. The script reads the project models with byte-code writing switched off, as v2 does. The port cover, container cart, catcher and tray geometry is copied into `render_port.py`.

## The two versions

| | A, PORT | B, MOUNTAIN |
|---|---|---|
| Top cover | Container block of 4 tiers, yard crane relief with VANCOUVER on the girder, two red-orange gantry frames and the walkway beam. One lift-off piece | Glacier Mountain C, the owner's chosen cover: base, two scree fans, long and short flank, with the rock paint guide and snow. One lift-off piece |
| Free-standing scenery | Two light masts (moved to 245 either side so they stand clear of the cover in the cover shot), port office, bollards | GLACIER STATION board on the shelf edge, left out of the cover shot where the frame edge would cut it. No ski towers |
| Unloader colours | Stands and tie bars red-orange, both plates yellow | Grey stands, orange and blue plates, as v2 |
| Cart on the wall lift | Closed dark red container, KITT LINES on the roof, door rods on the -y end, open on the room-facing long side | White and blue ski gondola, no roof arm |
| Pegs | Two M5 pegs with dome nuts on springs, on a bar under the cart | The same catcher is drawn. The gondola can use rigid pegs (container README) |
| Tray colours | Asphalt deck, grey cheeks, yellow and black striped ends on the front wall | Wood deck, white cheeks |
| Train shot | Camera looks down through the open gantry, cover solid | Same camera. Mountain C has a roof over the track, so it fades to see-through |

Made-up marks only: KITT LINES and GLACIER FREIGHT. No real company names or logos. VANCOUVER is a place name.

## Shots (the same in both versions)

| Step | Segment | Animation time | What the shot shows |
|---|---|---|---|
| 1 Order placed | `wide_order` | 0.0 to 1.5 s | Room-scale view. Camera moves in on the FLOW panel, lit blue. Light bar dim white |
| 2 Can goes up the elevator | `wide_lift` | 1.5 to 3.2 s | Elevator cart with the can rises. FLOW panel white |
| 3 Loaded on the train | `load` | 3.2 to 4.7 s | The can rolls down the loader ramp onto the flat car |
| 4 Train runs to the unloader | `run` | 4.7 to 6.8 s | Train runs through the short snow shed and stops at the unloader |
| 5 Top cover | `cover` | 6.8 to 9.4 s | From the room: the cover solid and in place. It lifts straight up 115 as one piece. Then the window plug of the room tower is left out, so the boards are in view |
| 5 Unload | `close`, `roll`, `hold` | 9.4 to 12.7 s | Cut-away along the track, cover back in place and see-through. Plates close, the can lifts off the car, rolls into the cart and blocks the top beam |
| 6 Cart lowers | `descend` | 12.7 to 15.1 s | The cart starts down and the light bar turns red. Cut to a camera under the shelf, which follows the cart down to 18 above the bottom stop |
| 7 Pegs push the can out | `pegs` | 15.1 to 17.7 s | Cut-away along the can. The cart lowers the last 18 slowly, the pegs come up through the floor, the can climbs the lip and rolls into the tray. Light bar red |
| 8 Take your beer | `rise` | 17.7 to 19.0 s | The empty cart goes back up. Light bar red until it has left |
| 8 Take your beer | `ready` | 19.0 to 19.9 s | Light bar green |
| 8 Take your beer | `hand`, `clear` | 19.9 to 22.7 s | A hand takes the can from the front and above. The bin beam clears, the light bar goes back to dim white, the FLOW panel to blue after a 3 to 1 hold count. The last frame holds for 1 s |

On every frame: version name at the top left, step number and caption at the bottom left, a status box at the bottom right (FLOW panel, light bar, top beam, cart beam, bin beam). Outside the room-scale shots a small inset shows the FLOW panel in its current colour.

## Pick-up tray (owner's pick: idea 6, big light bar)

After `../lit_sensor_holders_concept/` (README, `tray_ideas_shipping_yard.png` panel 6). All est.

| Item | Value drawn |
|---|---|
| Light bar | One bar 144 x 16, flush in the front wall of the tray, top at the stop height. Drawn as one lit block; the 9 pixels and the diffuser wall are not modelled |
| Cheeks | Solid, 15 thick (80 to 95 from the centre), top 45 above the can seat line, from 96 to 159 from the hanger face, front corners rounded 14. A small dark window on the inner face marks the bin beam sensor inside |
| Arm posts | Plain, 15 thick, 30 long, same height, at the can seat in the cart. They hold the cart-empty beam |
| Arms | 6 x 34, clamp pads on the C-beam sides |
| Tray | 2 degree ramp, dip, 45 degree stop, drain holes. Starts 3 from the cart front edge and 1.5 lower |
| STOP pod | On the outside of the +y cheek, button facing the room |
| Tray front | About 214 from the wall |

No posts, masts, bollards, lit containers or other small parts are on the tray.

## Light and beam states shown (suggested, not from the firmware)

| Item | State | When in the animation |
|---|---|---|
| Light bar | Dim white, idle | Start until the cart starts down, and again a moment after the hand has taken the can |
| Light bar | Red, cart moving, keep clear | From the cart starting down, through the pegs and the roll into the tray, until the empty cart has left upward |
| Light bar | Green, can ready to take | From the cart having left until a moment after the can is taken |
| FLOW panel | Blue, white, green | White while the elevator cart moves. Blue until the light bar turns green, then green until the hold time has run out. Picture only: the firmware logic is not changed |
| Top beam | Blocked | From the can rolling into the cart until the cart has lowered about one can radius |
| Cart beam | Blocked | While the can sits in the cart near the bottom stop, until the pegs have moved it off the seat |
| Bin beam | Blocked | From the can reaching the tray until the hand lifts it out |

The FLOW panel and the light bar agree: the panel does not turn green while the bar is red.

## Dimensions used for the container and the pegs

From `../container_cart_concept/ccc_model.py`, `closed_container_catcher.json` and the README section "Closed container with the peg catcher". All est.

| Item | Value used |
|---|---|
| Container outside | 148 long, 77 deep, roof top 77.7 above the can seat line, roof underside 75.9 |
| Floor | Falls 2 degrees toward the wall. Lip line 58 from the hanger face, lip top 3.8 above the floor there. The ledge falls 2 degrees to the room, front edge 3.79 |
| Floor holes | 2 of 14 diameter, 60 centres, 6 on the wall side of the can centre line |
| Pegs | M5 with dome nut 8 across, top 15.2 above the can seat line at the bottom stop, spring sleeve drawn on each |
| Push | First touch 14.7 above the bottom stop. The can is on top of the lip when the cart is 2.0 above the bottom stop, then rolls on by itself |

## Timing values (illustrative, not the firmware's)

1. Whole sequence 22.7 s on the timeline. In reality it takes several minutes (est.).
2. Elevator, loading, train run, plate close and roll into the cart: as v2.
3. Cover lift of 115 shown in 1.1 s. In reality it is lifted off by hand.
4. Cart descent of 1332 shown in 2.2 s. At 30 mm/s (`wall_lift/lift_design.py`) it takes about 45 s.
5. The last 18 of travel shown in 1.3 s. The real slow speed is a firmware setting.
6. Roll from the lip to rest in the tray shown in about 1.0 s with a smooth curve. Not a dynamics result.
7. Cart return shown in 1.1 s.
8. Hold time after the bin beam clears shown as a 3 to 1 count in 1.0 s. The real hold time was not read.

## Assumed or simplified

1. Mountain cover: Glacier Mountain C. The mesh is not read from a file. It is built in memory by `../glacier_mountain_C/mc_model.py`, function `build()` (the generator of `GLACIER_MOUNTAIN_C_PRINT_THIS_FIXED.3mf`, copied to `_CURRENT/06 Mountain C cover/` as the one-piece base print file), and coloured by `paint()` in `../glacier_mountain_C/mc_draw.py`, the paint guide of `mountain_C_3d.png`. Parts drawn: base shell, scree fan 1, scree fan 2, long flank, short flank. Each solid is simplified to a 0.1 tolerance for rendering (base 554,198 triangles to about 75,000). The result is cached in `_frames_mountain/_cover_C.pkl`. Both scripts are read only; the build reads `_cache_top.npz` there and writes nothing.
2. Gondola: the gondola model that v2 draws (through `sensor_housings/housings.py`), with the roof arm left out and two 14 holes cut in the floor at the peg centres (picture only). The 143 inside length of `../gondola_cart_mount/` and the re-sloped front ledge are not modelled.
3. The can follows the same path in both versions: the container floor of the fit check (2 degree floor, lip at 58). The gondola floor differs from it by about 1.
4. The mountain version shows the sprung peg bar of the container. Rigid pegs would do for the gondola.
5. The unloader drawn is the `bdt1_narrow` unit that v2 uses. That model has one board in the room tower. The second board is a stand-in: a copy of the board 16 higher. The port concept was checked against the electronics v3 unit, which has the same outside box; its 4.25 clearance was not checked again here.
6. The window plug of the room tower is left out at the end of the cover shot so the boards show. It is back in the later shots.
7. In the cut-away unload the cover is drawn back in place, see-through, although the shot before shows it lifted.
8. Can path at the bottom: quasi-static. For each cart height the can sits where the floor, the lip and the peg dome allow. After the top of the lip the roll is a smooth curve. No bounce, no friction.
9. The bin-full case (a can left in the tray when the next one arrives) is not shown. The cart-empty beam is drawn and reported in the status box, but no fault case is shown.
10. The gap from the land to the cart front is 3.3 as in the v2 models; the port README quotes a 5.3 set-out.
11. Rail top is 2400 above the floor as in the models. The owner's later figure is about 2642; not applied.
12. The beams are drawn in 2D over the picture. Parts in front of them do not hide them, and the cart end walls passing a beam are not shown as blocking.
13. The train stays at the unloader after unloading.
14. No wires are drawn. The light bar brightness and glow are not to scale.
15. The hand now comes from the front and above and stays clear of the tray stop. It is a simple shape.

## Checked on the frames

Last render, 2026-12-24:

| File | Frames | Size | Decode check |
|---|---|---|---|
| `unloader_animation_port.gif` | 272 | 6.57 MB | largest difference 0 |
| `unloader_animation_mountain.gif` | 272 | 7.68 MB | largest difference 0 |
| `unloader_animation_side_by_side.gif` (1286 x 423) | 272 | 8.06 MB | largest difference 0 |

Viewed: both storyboards (10 frames each, same frame numbers) and frames 30, 85, 110, 222 and 230 of the side-by-side file.

1. The two versions show the same shot, caption, step number and status rows on every frame viewed.
2. Captions, tags and the status box are legible at full size and at the 640 wide halves of the side-by-side file.
3. Light bar: dim white, red and green are easy to tell apart in both versions.
4. The hand is over the upper front of the can and does not pass through the tray stop.
5. Nothing important is cut by the frame.

Points that look wrong or are not shown:

1. The gondola's re-sloped front ledge is not modelled.
2. The scree fans and flanks make Mountain C wider than the old rock block: 256 x 319 over all.
3. The pegs are hidden by the can until it rolls out.
4. In the see-through train shot the mountain is hard to read as a mountain.
5. A full tray when a second order arrives is not shown.
