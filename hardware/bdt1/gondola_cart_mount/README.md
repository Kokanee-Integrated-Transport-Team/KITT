# Gondola on the OpenBuilds C-Beam cart (standard plate, cart inside the channel)

Status: design only. Nothing here has been printed or fitted. Changed 2026-12-23: magnet pockets added to the hanger for the top catch of `wall_lift_v2`; Changed 2026-12-24: gondola 10 longer, roof arm removed, colours white and tower blue in PLA with a grey ASA hanger; two print files. The hole pattern is from published drawings, not from the owner's cart. Measure the cart (list at the end) before printing.

The owner's cart is the standard C-Beam Gantry Plate, 77.15 x 77.15 x 6 (sold as 77.5), with four mini V wheels running inside the channel of the 40 x 80 C-beam. This folder is for that plate. The files in `xlarge_variant/` are for the 125 x 125 XLarge plate with wheels outside the beam. That is NOT the owner's cart. They are kept for reference only.

## Files

| File | What it is |
|---|---|
| `GONDOLA_PLA_WHITE_BLUE_PRINT_THIS.3mf` | Whole gondola, PLA, white with tower blue accents, AMS. 3 plates |
| `GONDOLA_HANGER_ASA_PRINT_THIS.3mf` | Cart hanger and two magnet spacers, grey ASA, one plate |
| `stl/` | All ten printed parts in print position: hanger, tub, lock cap, magnet spacer, two end walls, two inlays, roof, stripe |
| `gondola_long.py` | The longer gondola without the arm, built from the `basket_gondola_print/` model (read only) |
| `cart_mount_3d.png` | Assembled, gondola off, exploded in assembly order, sections |
| `cart_hole_patterns.png` | Researched hole pattern, which holes are used, how the plate sits on the beam |
| `template_standard_1to1.pdf` | 1:1 paper template. This is the one to use. Print at 100 % and check the scale bars |
| `check_cart_mount.json` | Check results: 23 passed, 2 failed (both failures are explained below) |
| `slice_result.json` | Grams per colour and time from the slicer, both files |
| `cm_model.py`, `cm_check.py`, `cm_build.py`, `cm_draw.py`, `cm_sheet.py`, `cm_templates.py`, `cart_patterns.py` | Scripts. Run with `py` |
| `xlarge_variant/` | Old XLarge plate design. Not the owner's cart |

## The plate pattern

Coordinates in mm from the plate centre, seen from the room side. u is along the beam (up the wall), v is across the beam.

| Feature | Position | Used by |
|---|---|---|
| Wheel holes, 5.1 with 9 x 1.5 counterbore | (u +/-30, v -14.25) | 2 mini V wheels on 6 mm spacers |
| Wheel holes, 7.2 with 12 x 1.5 counterbore | (u +/-30, v +14.25) | 2 mini V wheels on 6 mm eccentric spacers |
| M5 x 0.8 tapped | (u +/-10, v +/-30), 4 off | The hanger |
| M5 x 0.8 tapped | (u +/-20, v +/-20), 4 off | Free |
| Nut block holes, 5.1 | two holes 20 apart at v +/-10, at u -10 or u 0 | Stand-off ACME nut block, in the channel under the plate, 2 x M5 x 20 |
| Other 5.1 through holes, centre slot, 29.9 square x 1.5 recess | see `cart_hole_patterns.png` | Free |

Sources:

1. Ooznest drawing and listing of the Medium C-Beam Gantry Plate: https://ooznest.co.uk/product/c-beam-gantry-plate/ and https://resources.ooznest.co.uk/aluminium-extrusion-system/linear-motion/extrusion-gantries/c-beam-gantry-plates/medium-c-beam-gantry-plate-77-5x77-5mm-var-cbgp-m (size 77.15, thickness 6, recess 1.5, M5x0.8 threads, 5.1 holes, spacings 20, 40, 60).
2. Ooznest motion set MS-003 (2 x 5x10x6 spacer, 4 x M5 x 25 low profile screw, 4 mini V wheels, 4 nyloc nuts, 2 x 6 mm eccentric spacers): https://resources.ooznest.co.uk/aluminium-extrusion-system/linear-motion/ms-003-motion-set-var-ms-003
3. Ooznest transmission set TS-012 (2 x M5 x 20 low profile screw, 2 nyloc nuts, stand-off nut block): https://resources.ooznest.co.uk/aluminium-extrusion-system/transmission/ts-012-transmission-set-var-ts-012
4. bd_warehouse `open_builds.py`, a parametric model of the OpenBuilds parts (hole positions, wheel hole spacing 28.5, wheel 15.23 x 8.8): https://bd-warehouse.readthedocs.io/en/latest/_modules/open_builds.html

Confirmed by two sources: size, thickness, recess depth, spacings 20, 40, 60, and that the eight holes at (10, 30) and (20, 20) are threaded M5.

Not confirmed:

- Wheel hole spacing 28.5 across the beam: still one source (4). A second was not found. It is consistent with a 15.23 wheel in a 40 wide channel. The hanger does not use the wheel holes, so an error here only affects the clearance pockets.
- Plate back to beam face gap, 0.4: an estimate, not from a drawing (wheel plane 30 from the wall, half of the 8.8 wheel, 6 spacer). Measure it.
- Which pair of nut block holes the owner's cart uses, and how far the wheel and nut block screw heads stand above the plate front.
- The seller's load ratings do not say which axis each figure is for.
- The OpenBuilds store pages could not be read (they redirect), so every figure is from the Ooznest version of the plate and the bd_warehouse model.

## How the screws are hidden

The back of this plate faces into the channel, so a screw cannot be put in from behind. The fixing is from the front:

1. The hanger (78 x 95.8 x 8.7) lies on the plate front. Four M5 x 10 button head screws (ISO 7380, 3 hex key) go through counterbores in the hanger front into the plate's tapped holes at (u +/-10, v +/-30). The heads sit 1.25 below the hanger face. Thread in the plate 5.3; the tip stops 0.7 short of the plate back. Do not use M5 x 12: the beam leg is 0.4 behind the plate at these holes.
2. The gondola back wall lies flat on the hanger face and covers all four counterbores. The back windows are above them.
3. The gondola hangs on a 45 degree cleat with two key ribs, and is locked by one M3 x 30 socket cap screw down through the hook into an M3 nut in a slot in the hanger back. The head sits 6.5 down a bore in the hook top and a printed cap pushes in over it.
4. The wheel screw heads and the nut block screw heads on the plate front sit in blind pockets in the hanger back (2.2 deep).

Sight line check: 421 eye points (room side 400 to 3000 from the wall, 1000 to 1800 high, up to 2500 to each side; and from the side 100 to 300 out from the wall, up to 2300 high), at three gondola heights. No line reaches an M5 head or the M3 head. Without the printed cap the M3 head can be seen looking down from beside the gondola within about 200 of the wall, and not from the room.

To take the gondola off: pick the cap out with a pin (it has a 1.5 hole), undo the M3 screw from above with a 2.5 hex driver, lift the gondola 8, pull it out. The cart, the hanger and the four M5 screws stay on the beam. The check passes with zero overlap.

Hardware:

| Qty | Item |
|---|---|
| 4 | M5 x 10 button head screw, ISO 7380, steel |
| 1 | M3 x 30 socket cap screw |
| 1 | M3 hex nut |
| 1 | Neodymium disc magnet 8 diameter x 3, N35 or stronger (buy 2: one spare for the right pocket). Fallback 8 x 5 |
| | Epoxy or thick CA glue for the magnet |

No heat-set inserts.

Assembly order: M3 nut into its slot in the hanger back; spacer disc and magnet glued into the left ear pocket; hanger on the plate; four M5 screws from the front (snug only, they are in plastic); gondola down onto the cleat; M3 lock screw; cap.

## Magnet pockets (top catch of the lift)

The lift in `wall_lift_v2/` parks the empty gondola at the top, motor off, on one magnet on the hanger under a loose steel screw head in the top mount. The hanger now has the pockets printed in, so it does not need a reprint when the catch is fitted.

| | |
|---|---|
| Pockets | Two, in the top face of the hanger: left ear (the lift's catch) and right ear (spare, left empty) |
| Axis | 4.1 from the hanger back face (50.5 from the wall), 31 each side of the centre line. Same axis as the lift's catch screw |
| Pocket diameter | 8.1 (EST for ASA with the hole lying flat in the print: light press. If it is tight, clean it with an 8 drill by hand) |
| Depth | Floor 2 below the hanger top face, in a boss that stands 2.5 above it (13 wide). Pocket 4.5 deep to the boss top |
| 8 x 3 magnet | On the printed 7.8 x 2 spacer disc. Top face 3 above the hanger top face, 0.5 above the boss: the height the lift model expects (1493 along the rail at the top position) |
| 8 x 5 magnet (fallback if 8 x 3 is too weak) | Straight on the pocket floor, no spacer. Same top face height, so the lift's nut setting does not change |
| Back of the pocket | Open to the plate side, because the wall there would be 0.05. The cart plate closes it. Front wall 0.55 at its thinnest point |

Glue: the gondola hangs from this magnet, and each descent pulls on it with up to about 15 N, so the press fit is not enough. Use a drop of slow epoxy (or thick CA) on the pocket floor, the spacer and the magnet rim. Fit the magnet and spacer before the hanger goes on the plate, or slide them in from the top afterwards. Keep glue off the top face. Either pole up works against a steel screw head.

Checked against the lift model (`wl2_model.py`, read only), at the top position, the switch trip point (+3) and the hard stop (+6): no overlap with the top mount, nose, catch screw, switch, lever, stop pads, rail or bearing. Magnet to the top mount at the hard stop 1.00 (lift model: 1.0); boss to the top mount 1.50. The screw head lands on the magnet and not on the boss. Right ear with a spare magnet in it: 1.78 to the switch body and 1.20 to its lever, so the spare pocket is kept. Magnets to wheels 14.9, nut block 27.0, gondola 3.3 (the back wall is in front of them). Gondola to the nose 0.9. The gondola still comes off at the top position with the top mount and catch screw in place: cap out, M3 out, lift 8, pull, zero overlap.

Seen from the room: the boss and the magnet are behind the gondola back windows (the windows are 24 to 48 off the centre line and 43 to 58 up; the magnet is at 31 and 52 to 55). With no can aboard they can be seen through the windows. They are not screws, but they are not hidden.

Other magnets considered:

- Spare pocket on the right ear: added. It costs nothing, it clears the switch, and it allows a second magnet or a catch on the other side without a reprint.
- Bottom catch in the hanger tail: not added. At the pick-up the cart is 6 above the bottom stop pads and has nowhere to fall, the lift has no bottom catch, and an 8 mm pocket in the 8.7 thick tail would leave a 0.35 to 0.55 wall on the plain face that shows below the gondola.
- Magnet in the gondola foot or tub: not added. Nothing in the lift or the station uses one, and the owner's rule is no sensors on the gondola.

## Wall distance

Beam 40 + gap 0.4 (EST) + plate 6 + hanger 8.7 = 55.1 from the wall to the hanger face. This is the same 55.1 as before, so the Glacier Station chain 55.1 + 77 + 3.3 + 57.6 = 193 to the track centre is unchanged.

The 0.4 is an estimate. If the measured gap is different, the hanger face moves by the same amount. Change `STANDOFF` in `cm_model.py` and rebuild: the hanger thickness is adjusted to hold 55.1. A thinner hanger leaves less than the present 4.7 of plastic under the screw heads; below about 3 (EST) use a shallower counterbore check before printing.

## Vertical position and stops

The weight moment on the cart is the same at any height on the plate, so the height was chosen for the other two things that matter: the cleat is 1.1 above the plate centre, between the two rows of fixing screws, and the plate top edge is where the XLarge plate top edge was, so the top stop is unchanged.

| | Height above floor |
|---|---|
| Plate centre, top position | 2426.4 |
| Plate centre, pick-up | 1076.4 |
| Plate top edge, top position | 2465.0 (unchanged) |
| Plate bottom edge, pick-up | 1037.85 (was 990.0 with the XLarge plate) |
| Bottom stop pad face needed | about 1031.85 (was 984) |

## Strength

Loads: full can 0.39 kg plus gondola 0.125 kg (EST) = 5.05 N, acting 39 in front of the hanger face, 64.2 in front of the wheel plane.

| Item | Normal use | 3 x (bump) | Limit |
|---|---|---|---|
| Pitch moment on the cart | 0.33 N.m | 0.98 N.m | 5.338 N.m seller static figure (axis not stated) |
| Load along each wheel axle (60 wheel base) | 2.8 N | 8.2 N | no published figure |
| Upper M5 screws, each | 1.7 N | 5 N | about 2.9 kN thread strip in the 6 mm plate, about 2.1 kN head pull through the plastic (EST) |
| Hanger bending | 0.04 MPa | 0.1 MPa | 30 MPa (EST for printed ASA) |

Margin on the cart is 16 in normal use and 5 at 3 x. If the seller's 0.507 N.m figure were the one that applies, the margin in normal use would be 1.5.

Hand load of 50 N down on the gondola front edge: not acceptable for the cart. The printed parts and screws are fine (hanger 1.3 MPa, screws 27 N each), but the moment is 5.1 N.m, 96 % of the seller's static figure, and about 43 N along each mini wheel axle. 20 N gives 38 %. A push toward the wall on one end of the gondola twists the cart about the beam on the 28.5 wheel track: at the 0.507 N.m figure that allows only 7.6 N. Do not lean on the gondola. Lift it off by the hook end.

## What the other designs need changed

Nothing in `wall_lift/` or `sensor_on_cbeam_print/` was edited. The lift has since been redone as `wall_lift_v2/` for the cart inside the channel; the list below is the finding against the first `wall_lift/` and is kept for the record. The check against it still reports FAIL for that reason.

`wall_lift/` (assumed the 125 plate with wheels outside the beam):

1. End blocks. The printed end blocks fill 38 of the channel at each rail end. The wheels now run in the channel: at the top position the top wheels would be 29 inside the top block. Channel between the blocks 1424; needed 1441.2 (wheel span 75.2 + travel 1350 + over-travel and pads 16): 17.2 short. Options: end mounts on the rail ends in place of blocks in the pocket; or shorten each block by about 9; or accept about 17 less travel.
2. Bottom stop. The pad face must rise from 984 to about 1031.85. The hanger tail and gondola foot reach 20.6 and 18.9 below the plate bottom edge in front of the stop, so the stop bar must stay behind the hanger (within the plate thickness zone).
3. Top stop and top switch: height unchanged (plate top edge still 2465.0). The switch lever was drawn at 20 to 40 from the centre line; the plate edge now reaches only 38.6, so move the lever inward.
4. Lead screw nut. The printed floating nut cradle on the 125 plate does not fit between the wheels of this plate. Use the stand-off nut block bolted to the plate with 2 x M5 x 20. Lead screw axis is still 30 from the wall.
5. Motor mount below the rail end, wall brackets: not affected. Wall brackets no longer have wheel screws passing them.
6. Moving mass is about 0.15 kg lower (plate 83 g against 232 g). The wheel load check must use the mini wheel figures above.

`sensor_on_cbeam_print/`: the print file works unchanged. The brackets clamp on the side slots, which are now free of wheels over the whole travel. Checked: smallest plan gap from a bracket to anything that travels 7.0; to the hanger and plate 20.45; slot covers and wire saddles 26.8.

## Longer gondola, no roof arm (owner decisions 2026-12-24)

The gondola parts are rebuilt here by `gondola_long.py`. It runs the model of `basket_gondola_print/gondola_print.py` (read only) with three changes: inside half length 66.5 to 71.5, roof eave 2 to 0, no arm. Every part is the same construction at the new length. `basket_gondola_print/` is not edited and its print file is now out of date: do not print from it.

| | Before | Now |
|---|---|---|
| Inside length | 133 | 143 |
| Outside length | 138 over the end walls, 142 over the roof eaves | 148 over the end walls and the roof (eave removed) |
| Room at each end of the 123 can | 5.0 | 10.0 |
| Can offset along the track that still rolls in, straight | 5.0 | 10.0 |
| Same, can turned 3 degrees | 3.4 | 8.36 |

Needed: 6 (train stop error the unloader accepts) plus 1 (C-beam centre set-out error) = 7. Margin 1.36 with the can turned 3 degrees, 3.0 with it straight. The plate cheeks of the unloader hold the can to 8.5 off, so with a straight can the gondola is no longer the limit. The guide wings of `handoff_check/` are not needed.

Why +10 and not more: the pylon on the pick-up sensor bracket. The gondola side passes it with 3.4 (rule 3). Each 1 of extra length takes 0.5 off that. The roof eave was removed for the same reason. To go longer, the sensor brackets have to move out.

Lead-in chamfers: the end walls already have a 0.8 chamfer round the whole inside edge. A bigger one would cut into the 0.6 inlay on the outside face, so none was added.

Roof arm: removed. The roof is one closed shell with no arm screw holes, so nothing is left unfinished.

Heights (the roof top is now the highest point):

| | |
|---|---|
| Above the hanger top face | 26.2 |
| Above the C-beam top end, at the top stop | 16.2 (was 42.2 with the arm) |
| Above the C-beam top end, at the hard stop | 22.2 |
| With the track rail top at 2642 and a 2740 ceiling (both rough, not measured) | 9 clear parked, 3 on the hard stop, 1 while the gondola is lifted 8 to take it off at the top |

Mass (EST: printed volume at 1.2 g per cm3 as sliced, plus pad and screws): gondola 0.165 kg (the lift model has 0.125). Empty moving mass 0.38 kg (was 0.34), with a can 0.77 kg (was 0.73). Magnet catch 6 to 9 N against 3.72 N: margin 1.6 to 2.4 (was 1.8 to 2.7; the lift check asks for 1.5). Motor, lead 8, friction 0.15, full can: torque margin 5.3 (was 5.6), hold margin with detent 3.8 (was 4.1). The margins in `wall_lift_v2/README.md` still hold, a little lower. Cart moment with a full can 0.355 N.m (was 0.331): margin 15 against the seller's 5.338.

Rechecked with the longer gondola:

| Item | Result |
|---|---|
| Sensor brackets on the beam, whole travel and both hard stops | Top pair 4.0, pick-up pair 3.4 (pylon). Rule 3. Were 7.0 and 6.4. The beam still crosses the can on its axis at both stops |
| Ski towers | 4.0 |
| Lift v2 top mount and nose | 0.9 (unchanged), catch screw 1.1 |
| Lift v2 switches, stop pads, bottom mount | 8.7 or more |
| Gondola lift-off (cap out, M3 out, lift 8, pull) | Zero overlap, also at the top position with the top mount in place |
| Screws in view | None (421 eye points, 3 heights) |
| STOP pod on the wall | 36.6 clear of the gondola path (was 39.6) |
| Unloader wall stand and land | 3.3, unchanged (the gondola front did not move) |

Shelf notch: 156 wide x 135 from the wall (was 152 x 135). Accept 155 to 157 wide. The gondola is 148 wide and passes with 4.0 each side and 2.9 in front. The wall stand foot starts 79 from the centre line, so 158 is the widest notch that leaves wood under all of the foot. The stand wood screws at 85 each side are 7 from the notch edge to the screw centre (9 with the 152 notch): drill pilot holes so the shelf does not split. Shelf material and screw size are not known here.

## Print

Bambu X1C, 0.4 nozzle, AMS, no supports. Two files, written with `print_file_load_fix/bambu_out_fixed.py` and sliced from the command line only; neither was opened in Bambu Studio. The filament presets hold the 0.4 nozzle system values and each has a system parent.

| File | Plates | Grams | Time |
|---|---|---|---|
| `GONDOLA_PLA_WHITE_BLUE_PRINT_THIS.3mf` (whole gondola, PLA Matte) | 1 white: tub on end, lock cap. 2 white end walls with blue skyline inlay (AMS two colour). 3 blue: roof, front stripe | white 131.0, tower blue 21.0 | 251 min |
| `GONDOLA_HANGER_ASA_PRINT_THIS.3mf` (grey ASA) | 1: cart hanger, two magnet spacers | grey 21.9 | 42 min |

By plate, gondola file: 1 tub and cap 103.7 g white, 142 min; 2 end walls 27.3 g white and 2.5 g blue, 49 min; 3 roof and stripe 18.5 g blue, 60 min. Grams include purge and the prime tower.

Blue (tower blue PLA): the roof, the front stripe (a separate dovetail strip that slides into the groove in the tub front) and the skyline inlay in each end wall (mountain line, stripe and gable; the first 3 layers of the end wall). White: tub with its hook, end walls, lock cap. Tower blue is drawn as #0A5CCC in the file; the colour printed is the spool loaded.

Colour changes happen only on plate 2, in the first 3 layers, and that plate has a prime tower 3 layers high. No other plate changes colour. Without an AMS, load white for plate 2 and paint the inlay, or print it in one colour.

Bed temperature notice: the slicer reports "bed temperature too high" on every plate. The plate type stored in both files is already Textured PEI. The notice comes from Bambu's own presets, which set the bed at or above the filament's softening figure (PLA Matte: bed 55 C, softening 45 C; ASA: 100 and 100). It would go away only by lowering the bed temperature below Bambu's value, which was not done. For PLA in the closed X1C, Bambu's advice with this notice is to open the door or the lid.

The earlier files (`GONDOLA_CART_MOUNT_PRINT_THIS.3mf`, `GONDOLA_CART_MOUNT_PLA_PRINT_THIS.3mf`) are deleted. The ASA white and grey gondola route is dropped.

## PLA: what changes

Verdict by part:

| Part | PLA | Reason |
|---|---|---|
| Tub, end walls, roof, stripe, lock cap | Acceptable (the owner's choice) | Stresses are far below any creep limit (below). Keep it out of direct sun |
| Magnet spacers | Acceptable | Compression only |
| Hanger | Acceptable on stress, but print it in the grey ASA the owner has | It is the structural part, it is clamped by four screws (PLA relaxes under a clamp faster than ASA), and it sits against an aluminium plate and rail. ASA costs nothing extra here. PETG would also do |

Dimensions: none changed for PLA. PLA shrinks less than ASA (about 0.3 % against about 0.5 %, EST), which is 0.02 on an 8 mm feature and below what the printer holds. The fits were set as geometric clearances, not tuned on ASA prints: magnet pocket 8.1 for an 8.0 magnet (hanger only, ASA), M3 nut slot 5.7 for a 5.5 nut (hanger only, ASA), lock cap 5.8 in a 5.9 bore, cleat notch 0.5 each side, key grooves 0.3. In PLA the cap may be slightly looser in its bore: a touch of glue stick or a wrap of tape holds it; it is not a snap fit and has nothing to break.

Creep under the constant load (hand calculation, limits EST): can plus gondola 5.4 N on the cleat while a can is aboard, empty gondola otherwise; the moving mass in the lift model is 0.34 kg empty and 0.73 kg with a can. Cleat bearing 0.034 MPa, hook root shear 0.014 MPa, hanger tail bending 0.04 MPa, magnet glue shear 0.044 MPa parked and 0.20 MPa at the pull free. Long-term limit taken for PLA at room temperature: 5 MPa in the layer plane and 2.5 MPa across layers (about 10 % and 5 % of the short-term strength). The largest sustained stress is 57 times below the lower figure. The hook is printed with its profile in the layer plane, which is the strong direction.

Brittleness: PLA cracks where ASA bends. The places to watch are the hook if the gondola is knocked hard sideways, and thin edges on the tub windows. The 0.55 magnet pocket wall is in the hanger (ASA) and is backed by the plate and the gondola wall.

Temperature: PLA softens at about 55 to 60 C. Indoors on a wall that is fine. In direct sun through a window a part can reach that, and a loaded hook would then sag; white reflects most of it, the blue accents get hotter. If the lift is in a sunny spot, print the gondola in ASA.

## Checks

23 passed, 2 failed. The two failures are findings, not defects of the mount:

1. The first `wall_lift` end blocks and stops do not work with the cart inside the channel (see above). `wall_lift_v2` replaces that design; the magnet pocket check against `wall_lift_v2` passes.
2. A 50 N hand load on the gondola front edge is not acceptable for the cart (see above).

## Measure these on the actual cart before printing

Use calipers. Expected values in brackets.

1. Plate size and thickness (77.15 square, 6).
2. Wheel screw centres (60 along the beam, 28.5 across).
3. The four tapped holes the hanger uses: centres (20 along the beam, 60 across), each 30 from the plate centre line across the beam. Confirm they are empty and threaded M5 right through. Lay the 1:1 template on the plate.
4. Gap between the plate back and the beam face (0.4), and plate front face to the wall (46.4). This sets the hanger thickness.
5. Height of the wheel screw heads and nut block screw heads above the plate front face (2.1 or less; low profile heads in the counterbores should be about 0.4).
6. Which two holes hold the nut block (u -10 or u 0, v +/-10).
7. Whether the ends of the M5 x 25 wheel screws clear the channel floor (the model shows them just touching, about 0.1; a real cart that rolls freely clears).
8. Depth available for a screw in the tapped holes before it touches the beam leg behind (5.3 used, 6.4 available with the 0.4 gap).
