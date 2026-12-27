# Wall gondola lift, version 2 (for the owner's cart)

Status: design only. Nothing here has been printed, built or tested. Bought part sizes are from seller pages and standard drawings, not from the parts. "(est.)" marks an estimate. Date: 2026-12-22; changed 2026-12-23: the owner chose the 8 mm lead screw (45 s each way), and a magnet catch was added at the top.

Dimensions in mm. Along the rail, s is measured up from the rail bottom end (s 0) to the rail top end (s 1500). Heights above the floor use the project models: rail 973 to 2473, track rail top 2400. The real track is about 2642 (unmeasured); every height moves with it.

Nothing outside this folder was changed. `wall_lift/` (v1) and `wall_lift_motor_top/` are kept as they were.

## Files

| File | What it is |
|---|---|
| `LIFT_BUY_LIST.md` | Every bought part for the complete lift, prices, sellers, and which lines of the 2026-12-26 buy list change |
| `wall_lift_v2_3d.png` | Whole lift on the wall with the gondola at the top and at the pick-up; close views of the top end, bottom end and motor, cart and nut block, switches and stops |
| `wall_lift_v2_sections.png` | Dimensioned sections of both end mounts, the travel chain to 1500, the screw chain to 1500, the wall distance chain to 55.1 |
| `WALL_LIFT_V2_PRINT_THIS.3mf` | Bambu Studio project, 1 plate, 3 parts. Saved unsliced; it slices when opened |
| `stl/top_mount.stl`, `stl/bottom_mount.stl`, `stl/motor_cover.stl` | The printed parts, in print position |
| `check_wall_lift_v2.json` | 19 checks passed, 0 failed, 5 reported for information. Numbers, tight gaps, screw figures for leads 2 to 14, magnet catch, power loss, faster than 45 s, test script values |
| `slice_result.json` | Grams and time from the slicer |
| `wl2_model.py` | All numbers, the screw calculations, the printed parts as solids |
| `wl2_check.py`, `wl2_draw.py`, `wl2_build.py` | Checks, pictures, STL and 3MF. Run with `py`, in that order |

## What changed from v1

| Item | v1 (`wall_lift/`) | v2 |
|---|---|---|
| Cart | XLarge plate 125 x 125, solid V wheels outside the beam | Owner's standard plate 77.15 x 77.15 x 6, four mini V wheels inside the channel |
| End mounts | Printed blocks filling 38 of the channel at each end | Printed mounts ON the rail ends. The top mount puts nothing in the channel. The bottom mount has a tower in the lowest 40 of the channel, below where the wheels go |
| Travel | 1350 needed, but only 1332.8 possible with the inside cart | 1350, with 14.8 to spare |
| Top bearing | In the channel | On top of the top mount, flange up. One collar above it; the screw hangs there |
| Bottom bearing and coupler | Bearing in the channel, coupler below the rail | Coupler inside the channel end, bearing above it in the tower. The coupler doubles as the lower collar |
| Screw | 8 mm lead, 1500 | 8 mm lead, 1500 (owner's choice). 4 mm lead is the alternative |
| Parked at the top, motor off | Nothing | Magnet catch: 8 x 3 magnet on the hanger, loose steel screw in the top mount |
| Lock collars | 2 | 1 |
| Nut | Floating in a printed cradle on the 125 plate | Anti-backlash nut block bolted to the cart plate with 2 x M5 x 20 (the standard arrangement of this cart) |
| Stops | Pad across the plate edge, switch pressed head-on by the plate edge | Two pads at each end, one each side of the screw, on the plate edge. Bottom pad face at s 58.85 (1031.85 above the floor; v1 984) |
| Switches | In the end blocks, pressed head-on | Beside the plate path on an ear of each mount, wiped by the plate side edge. Over-travel cannot crush them |
| Motor | Bottom, cage below the rail, motor bottom at 880.5 | Bottom, directly under the rail end, motor 915 to 963, printed cover to 909 |
| Wall brackets | 8 corner brackets, 4 levels | Same |
| Printed parts | 5 parts, about 440 g with the basket (est.) | 3 parts, 110 g |

## Decisions

### Lead: 8 mm (owner's choice, 2026-12-23), 4 mm (alternative)

Screw: T8, 2 mm pitch, pitch diameter 7.0, root 5.5 (formula, not checked on the part). Friction coefficient of the steel screw on a POM or brass nut taken as 0.10, 0.15 and 0.20: these are estimates; published ranges for both nut materials are about 0.1 to 0.25. Moving mass 0.73 kg (est.: can 0.39, gondola 0.125, hanger 0.021, plate 0.083, wheels and screws 0.08, nut block 0.03; the brief said 0.6). Motor taken as 0.59 N.m at 2.0 A, detent 15 mN.m (est., not on the drawing). Bearing and nut friction 5 mN.m (est.).

| | Lead 2 | Lead 4 | Lead 8 |
|---|---|---|---|
| Lead angle | 5.2 deg | 10.3 deg | 20.0 deg |
| Friction angle at 0.10 / 0.15 / 0.20 | 5.9 / 8.8 / 11.7 deg | same | same |
| Self-locking | yes at all three (needs 0.088) | no at 0.10 and 0.15, yes at 0.20 (needs 0.176) | no (needs 0.35) |
| Back-drive torque, full can, at 0.10 / 0.15 | none | 1.9 / 0.65 mN.m | 6.3 / 4.9 mN.m |
| Hold with power off, friction alone | holds | margin 2.6 / 7.7 | margin 0.8 / 1.0 |
| Hold with power off, with the motor detent (est.) | holds | margin 10 / 31 | margin 3.2 / 4.0 |
| Speed at 225 rpm | 7.5 mm/s | 15 mm/s | 30 mm/s |
| Time for 1350 | 180 s | 90 s | 45 s |
| Torque to lift at 0.15, with friction | 11.3 mN.m | 13.7 mN.m | 18.8 mN.m |
| Torque margin | 9.3 at 0.5 A | 5.3 at 0.35 A | 5.6 at 0.5 A |
| Stall force on a stop | 239 N at 0.5 A | 120 N at 0.35 A (172 at 0.5 A) | 108 N at 0.5 A |
| Steps per mm at 1/16 | 1600 | 800 | 400 |

Whip: the longest free length of screw is 1400 (nut at the top, down to the bottom bearing). Critical speed about 327 rpm on the root diameter with both ends simply held (est.; 416 on the pitch diameter). Run speed 225 rpm is 69 percent of that; the limit used is 80 percent, 261 rpm. A 45 s lift would need 900 rpm with lead 2 and 450 rpm with lead 4. Both are above the critical speed, so the fine leads cannot be made fast. Seller straightness is not guaranteed over 1000.

Design: lead 8, 225 rpm, 30 mm/s, 45 s each way, 400 steps per mm at 1/16, 12 000 steps per second. These are the values the test script already has. Lead 4 is the alternative if the drop test fails: it holds a full can with the power off without the motor, and takes 90 s. Lead 2 is not recommended: 180 s, and the highest stall force.

### Lead 8: currents and holding

| State | Current (RMS) | Result (est.) |
|---|---|---|
| Run | 0.5 A | Usable torque 104 mN.m against 18.8 needed: margin 5.6 (5.1 at friction 0.20). Stall force 108 N |
| Homing | 0.3 A | Stall force 65 N on the top pads |
| Hold, can aboard, driver on | 0.15 A (TMC2209 standstill setting 9 of 31, with the trimmer at 0.5 A) | Holding torque 63 mN.m against 4.9 to 6.3 back-drive: margin 10 to 13 before friction and detent |
| Motor off, EMPTY gondola (0.34 kg, 3.33 N) | 0 | Back-drive 2.3 to 2.9 mN.m against 5 friction plus 15 detent: margin 6.9 to 8.7. On friction alone 1.7 to 2.2 |
| Motor off, full can (0.73 kg) | 0 | Margin 3.2 to 4.0 with detent, 0.8 to 1.0 on friction alone. Not the parked case |

Rule for the firmware: driver on at the hold current whenever a can is aboard; driver off only at the top position with the gondola empty, where the magnet catch holds it.

### Magnet catch at the top position

- An 8 x 3 neodymium disc (N35 or stronger) is glued on the top face of the hanger, on its left ear (x 50.5 from the wall, y -31, the side away from the switch). No change to the hanger print is needed; a 0.5 deep recess in the `gondola_cart_mount` hanger would locate it (that folder was not changed).
- The top mount has a nose 8 wide x 14 x 9 in front of the plate, over that ear. A steel M4 x 20 socket head cap screw hangs head down through a 4.6 hole in the nose, on a nyloc nut and washer on top. The screw is loose.
- At the top position the magnet meets the screw head and lifts the screw 0.5. The gondola then hangs from the magnet, the screw and the nut. Set the nut so the screw lifts about 0.5 when the cart is at the top position.
- Above the top position the screw rides up with the magnet: 3.5 at the switch trip point, 6.5 at the hard stop, where the head goes into a 4.5 deep counterbore in the nose. The catch cannot stop the plate reaching the pads.
- Force (est.): an 8 x 3 disc is sold with 10 to 15 N pull on thick steel. On a 7 x 4 screw head 60 percent is assumed: 6 to 9 N. The empty gondola weighs 3.33 N: margin 1.8 to 2.7 with no help from screw friction or the motor. Measure it with a kitchen scale before relying on it. If it is low, use an 8 x 5 magnet (set the nut 2 higher) or a second magnet in place of the screw head.
- Pull free: the motor gives about 65 N at the 0.3 A homing current and 108 N at run current, against at most 15 N. The magnet gives a small tug at the start of each descent and a click on arrival.
- Clearances: magnet to the top mount 1.0 at the hard stop; nose to the gondola back wall 0.9; nothing near the wheels, nut block, switch (other side) or pads. The nose prints flat on the bed with the rest of the top face.
- Use a plain or zinc plated steel screw. A2 stainless is only weakly magnetic.

### Power loss part way down with a full can

Expected (est.): it stops and stays. Back-drive is 4.9 to 6.3 mN.m against about 20 mN.m of friction plus detent. If the motor detent is much lower than assumed it creeps down.

| Speed onto the bottom pads | Energy | Force if stopped in 1 mm (est.) | Acceptable |
|---|---|---|---|
| 30 mm/s (normal run speed) | 4 mJ | about 7 N | yes |
| 100 mm/s | 41 mJ | about 80 N, similar to a stall at run current | yes |
| 577 mm/s: upper bound, no detent, friction 0.10, no electrical braking, falling all 1350 | 1.4 J | over 1 kN | **no**: nut, posts and cart are at risk, and the screw is far above its whip speed |

Nearly all the energy is in the spinning rotor and screw, not in the falling can. The upper bound is not expected: the detent and the unpowered driver (its diodes brake the motor; not calculated) both oppose it. It is the reason test T5 (pull the supply with a full can aboard, at the top and part way down) has to pass before a full can is left on the lift with the power off. If T5 shows any run-away: fit the 4 mm lead screw, or add a relay that shorts the motor windings when the supply drops.

### Can it go faster than 45 s?

The limit is whip, not torque. Critical speed is about 327 rpm (est.); 80 percent of it is 261 rpm. The script's speed limit of 34 mm/s is 255 rpm.

| Lead (2 mm pitch assumed for 10, 12, 14) | At 225 rpm | At 261 rpm (80 percent) | Torque margin at 0.5 A | Motor off, full can, with detent | Motor off, empty, with detent / friction alone |
|---|---|---|---|---|---|
| 8 | 45.0 s | 38.7 s (34.9 mm/s) | 5.1 | 3.2 to 4.0 | 6.9 / 1.7 |
| 10 | 36.0 s | 31.0 s | 4.5 | 2.4 to 2.9 | 5.1 / 1.3 |
| 12 | 30.0 s | 25.8 s | 4.0 | 1.9 to 2.2 | 4.1 / 1.0 |
| 14 | 25.7 s | 22.1 s | 3.6 | 1.6 to 1.8 | 3.4 / 0.9 |

Ramps add about 1.5 s to each time. Torque is not short with any of them. What is lost is holding: with a 12 or 14 lead a full can with the power off depends on a detent figure that is not published, with a margin under 2, and the power-loss descent gets faster.

Recommendation: stay at lead 8 and 225 rpm. After the screw is fitted and seen to run without whip, raising `RUN_MM_S` to 34 gives about 40 s with no new part. A 10 mm lead (36 s, or 31 s at 261 rpm) is the next step if that is not enough: only the screw and nut block change (DIYCNC per cm, $73.50 CAD plus $2.99 CAD fee for 150 cm, one piece length not confirmed), with `LEAD_MM` 10. Not recommended before lead 8 has passed the drop test. A shorter time by a stiffer screw (T10 or T12) would need a different nut block, bearings and coupler.

The nut block must be bought for the same lead as the screw.

### Screw length: 1500. Order 150 cm

| From | To | Length |
|---|---|---|
| Screw bottom end, s 19.5 | Rail top end | 1480.5 |
| Rail top end | Top of the top mount | 9 |
| Bearing flange, shim | | 2 |
| Collar | | 8 |
| Proud of the collar | | 0.5 |
| Total | | 1500.0 |

Any length from 1495 to 1505 works; the coupler takes the difference. At the bottom, 9.75 of screw and 9.75 of motor shaft are in the coupler with 5.5 between them. A 1500 screw in 8 mm lead is sold by Spool3D (stock not confirmed). DIYCNC sells per cm in any lead (the page states no maximum length: ask before relying on it).

### End mounts: printed, on the rail ends

Bought C-Beam end mount plates (DIYCNC, two plates with low profile screws, $12.09 CAD) were looked at and not chosen:

1. Size, bearing recess and motor pattern are not stated on the DIYCNC page (only "10 x 6 x 5 cm"). OpenBuilds type plates are made for NEMA 23; the motor here is NEMA 17, so a printed adapter would be needed anyway.
2. A plate 12 thick on each rail end makes the screw about 1550 long with a collar and coupler outside the plates. That is longer than the 1500 sold by Spool3D.
3. The rail ends would need M5 threads cut in them.
4. A plate taller than the hanger face (55.1 from the wall) at the top would be in the way of the gondola, which rises above the rail top end. The plate height is not known.
5. Stops and switches would still need printed parts.

If bought plates are wanted anyway, every piece: 2 end mount plates, 8 x M5 x 20 low profile screws into M5 threads cut in the rail end holes, 2 x 688ZZ bearings (8 x 16 x 5), 2 x 8 mm lock collars, 2 to 4 shims 8 x 12 x 1, a NEMA 17 to NEMA 23 adapter plate with 4 x M5 and 4 x M3 screws, coupler 5 to 8, and a screw about 1550 long. Travel available would be 1406.8.

The printed mounts need none of that. They clamp to the two slots in each rail side with 4 x M5 x 10 and T-nuts each. The screw load pushes the top mount down onto the rail end, so the T-nuts only locate it.

### Travel

Chain along the rail: stop posts 56.85 + pad 2 + 3 + 3 + plate 77.15 + travel 1350 + 3 + 3 + pad 2 = 1500.

| Case | Travel available |
|---|---|
| v1 end blocks, cart inside the channel | 1332.8 (17.2 short) |
| v2 as drawn | 1350 used |
| v2, stop posts cut to 2 above the bearing tower | 1364.8 |
| Mount fully below the rail end, or bought end plates, screw about 1550 | 1406.8 |

Top position: plate top edge at s 1492, 8 below the rail top end, the same place as in v1 and the cart mount model, so the gondola lines up with the roll-off as before. Pick-up: plate bottom edge at s 64.85; gondola floor 1061 and can centre 1094 above the floor in the models.

### Motor: at the bottom (recommended)

| | Bottom | Top |
|---|---|---|
| Holding | Same. The screw hangs from the top bearing in both | Same |
| Wiring | Motor lead about 3 m if the board is in the Glacier Station bay (est.). Run it in the rail side slot, apart from the sensor leads | Motor lead about 1.5 m shorter |
| Height | Screw top end 2492.5, below the gondola arm (2521) | Motor top about 108 above the rail top end: 2581, 181 above the track rail top. Ceiling height is not known |
| Looks | Motor is under the pick-up at about 0.9 m, in a printed cover 54 x 90 x 54 | Motor stands above the rail beside the mountain |
| Service | In reach | On a ladder |

What changes for the top: the top mount gets a cage about 51 high and a motor plate above the collar; the bottom mount keeps the tower, posts and switch and loses the motor base and cover. A 1500 screw still reaches (bottom end moves up to s 31, tower about 11 taller). The printed parts would need to be redrawn; the buy list does not change except the motor lead length.

### Stops and switches

- Hard stop at each end: two 2 thick rubber pads, one each side of the screw (y 21 to 38), met by the plate edge. Top pads are on the underside of the top mount; bottom pads are on two posts of the bottom mount that stand in front of the rail legs. Pads and posts stay inside the plate thickness, so the hanger tail and the gondola foot pass in front of them (0.9 gap).
- Stall on a stop (est.): 108 N at 0.5 A RMS run current and 65 N at 0.3 A homing current with lead 8. The pads are 13.3 in front of the screw axis, so a stall puts 1.44 N.m (run) or 0.86 N.m (homing) of pitch moment on the cart, against the seller's 5.338 N.m static figure (axis not stated). Keep the current down: at the full 2 A it is about 306 N.
- The screw is pulled in a stall at either end, never pushed: at the top by the collar, at the bottom by the coupler meeting the bottom bearing after 0.5 of lift. Its buckling load is only about 44 N (est.).
- Switches: lever microswitch, SS-5GL or KW11-3Z size, on an ear on the right side (+y) of each mount, body beside the plate path, 2.2 from the plate side edge. The plate corner runs onto the lever from the hinge end: hinge end down at the top, hinge end up at the bottom. Each switch slides 3 each way in slots (2 x M2 x 12 and nuts). Set the trip point by test: 3 past the working position.
- Top switch is home. Bottom switch is over-travel, 3 below the pick-up.

### Wall brackets and anchors (owner's call)

Wall: 3-5/8 in. steel stud with 1/2 in. gypsum board each side. As v1: 8 corner brackets in the rear side slot, pairs at s 150, 550, 950 and 1350; one fixing each. Where a bracket is on board only: 3/16 in. snap toggle (1/2 in. hole). Where it lands on a stud flange: a toggle through board and flange, or a no. 8 x 1-1/4 in. fine thread self-drilling screw. Find the studs and check for services first. The lift is about 5 kg (est.); about 6 N shear per fixing. Shim behind the brackets if the wall is not flat: the rail must be straight for the wheels.

### Cable route

Top switch and top beam leads go down the rear side slot under the printed slot covers of the sensor bracket design. Motor lead in the slot on the other side. The end mount cheeks cover the top 20 and the bottom 22 of the side slots; the leads leave the slot below and above them. The motor cover is open to the wall and at the top for the leads.

### Hand load on the gondola

The cart mount check found that 50 N down on the gondola front edge takes the mini wheel cart to 96 percent of the seller's moment figure. Options looked at:

| Option | Result |
|---|---|
| Second plate or second pair of wheels below | Needs about 80 more channel. 14.8 is spare. Not possible on a 1500 rail without giving up travel |
| Fixed rest under the gondola at the pick-up | The gondola must be free to go 6 lower (over-travel), so a rest that close would be hit by the motor in a fault. Not used |
| Guide shoe on the hanger | Needs the hanger redrawn, and only the push side gains: about 25 percent less wheel load (est.) |
| Limit note | **Recommended.** Mark the gondola "lift off, do not lean". Lift it off by the hook end. Bench test with a kitchen scale: 2 kg on the front edge is 38 percent of the seller figure; watch the wheels |

No part was added.

## Printed parts

Bambu X1, ASA, no supports (slicer result, one plate).

| Part | Size | Lies on the bed |
|---|---|---|
| Top end mount | 54.2 x 98.7 x 39 (with the catch nose) | Top face (bearing side) down |
| Bottom end mount with motor mount | 52 x 98.7 x 95.8 | Motor face down. The bridge that holds the bottom bearing spans 22 |
| Motor cover | 54.4 x 90.4 x 63 | Floor down |

Total 110.0 g, 3 h 49 min. 0.20 layer, 4 walls, 25 percent infill. The slicer shows the same bed temperature warning as the other ASA files. The 3MF was opened in Bambu Studio on 2026-12-23: it loaded with no error window. No printing is planned before the parts arrive: measure the rail, bearing, collar, coupler and switches first (list below).

## Assembly order (short)

1. Bottom mount: press the bottom F688ZZ up into the tower bridge from below, flange down. Screw the motor on with 4 x M3 x 10 from above.
2. Slide the bottom mount onto the rail bottom end: tower into the channel, posts in front of the legs. 4 x M5 x 10 into T-nuts.
3. Cart onto the rail from the top. Nut block on the cart.
4. Screw down through the nut and the bottom bearing. Shim, then coupler onto the screw and the motor shaft, reached through the open front of the tower.
5. Top mount on the rail top end, 4 x M5 x 10. Top F688ZZ over the screw into its bore, flange up. Shim, collar.
6. Lift the screw until the coupler shim touches the bottom bearing, lower it 0.5, tighten the collar.
7. Pads, switches, cover.
8. Magnet catch: glue the magnet on the hanger top, left ear, centred 4.1 from the back face. Drop the M4 x 20 up through the nose from below (before the cart is at the top), washer and nyloc nut on top. Drive the cart to the top position and set the nut so the screw is lifted about 0.5.

## Values for the test script (`gondola_lift_test_kit/gondola_lift_test.py`, not edited)

With the 8 mm lead the script stays as it is:

| Name | Value |
|---|---|
| `LEAD_MM`, `STEPS_PER_MM` | 8.0, 400 |
| `RUN_MM_S`, `HOME_MM_S`, `SLOW_MM_S`, `START_MM_S` | 30 (225 rpm, 12 000 steps per second), 10, 8, 2 |
| `ACCEL_MM_S2`, `SPEED_LIMIT_MM_S` | 40, 34 (255 rpm, 78 percent of the whip estimate) |
| `PICKUP_MM`, `BACKOFF_MM`, `SOFT_MIN_MM`, `SOFT_MAX_MM` | 1350, 3, 0, 1351 |
| Switch positions | top trip -3, bottom trip about 1353, pads -6 and 1356 |
| `T_DOWN_MS`, `T_UP_MS`, `T_HOME_MS` | 62 000, 64 000, 160 700 |
| Currents | run 0.5 A RMS, homing 0.3 A, hold 0.15 A with a can aboard (est.) |
| `MOTOR_END` | "bottom" |

New for the firmware, not in the script: turn the driver off only at the top position with the gondola empty. The first 1 of each descent pulls the catch free (no change needed).

If the 4 mm lead is fitted instead: `LEAD_MM` 4, 800 steps per mm, speeds 15 / 5 / 4 / 1, ramp 20, limit 17, time limits 116 000 / 118 000 / 311 400, run 0.35 A, homing 0.25 A.

The drop test (T5) is needed with either lead.

## Assumptions

1. C-beam section: 40 x 80, back web 20, channel 40 wide x 20 deep, side slots 10 and 30 from the back. Standard profile, not checked against the DIYCNC bar.
2. Cart geometry is from `gondola_cart_mount/cm_model.py`: plate back 0.4 in front of the rail face, wheel span 75.23, nut block from 20 below to 13 above the plate centre.
3. F688ZZ 8 x 16 x 5 with an 18 x 1 flange. Collar up to 25 x 8. Coupler D19 L25. Motor 42.3 square, 48 long, 24 shaft, 22 boss, M3 on 31.
4. Switch body 19.8 x 10.2 x 6.4, holes 9.5 apart, operating point about 1.5 from the body.
5. Friction, detent, usable torque and mass figures as listed under "Lead".
6. Sensor bracket pads are at x 1 to 20 on the rail sides, ending 1.2 below the top mount cheeks.

## Measure before printing

1. Rail as delivered: length, 80 width over the side faces (the cheeks have 0.2 clearance each side), channel 40 x 20, slot positions on the side faces.
2. On the cart: gap between plate back and rail face (0.4 assumed); how far the plate side edges are from the rail sides (plate 77.15 on an 80 rail: 1.4 each side assumed).
3. Bearing outside diameter (bore in the prints is 16.16) and flange.
4. Collar outside diameter and height. Coupler diameter and length.
5. Motor: body length, shaft length, boss diameter.
6. Switch: body size, hole spacing, hole position, and the lever position when it clicks.
7. Nut block: lead marked on it, hole spacing against the cart plate (20 expected), and that its screws do not reach the channel floor.
8. Track rail top above the floor and ceiling height at the lift.
9. Stud positions.

## Not verified

1. Spool3D stock and price of the 1500 screw. Everything about the DIYCNC parts beyond the page text: one piece 150 cm screws, pitch of the 10, 12 and 14 leads, nut block hole spacing, end plate size, shipping.
2. Power off hold: calculated on estimated friction and an estimated motor detent. Do the drop test with a full can.
2a. Magnet catch force: seller pull figures and a 60 percent share on the screw head are estimates. Magnet prices were not read from a seller page.
3. Whip speed: calculated. Not tested; a bent screw lowers it.
4. Stall force and the cart's moment limit: estimates against a seller figure with no axis stated.
5. Switch wipe by the plate corner: the plate corner radius is 4.6 in the model; not tried with a real switch. A roller lever switch is the fallback and fits the same ear.
6. The 22 bridge in the bottom mount prints without support in the slicer; not printed.
7. T-nut grip of the bottom mount under the motor weight and a bottom stall (est. 300 N per T-nut, 4 T-nuts).
8. Overlap checks use the cart mount solids and simple shapes for bought parts. Wiring, T-nuts and the sensor bracket bodies are not in them.
