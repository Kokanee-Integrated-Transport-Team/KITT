# Container cart shells and a bottom catcher (concept pictures only)

Status: pictures and thoughts. No print files, nothing checked, nothing built. Every number is an estimate (est.) taken from the project models. Sizes in mm, heights above the floor.

## Closed container with the peg catcher (owner decision, checked concept, 2026-12-24)

Status: geometry worked out with numbers in `ccc_model.py`, then drawn. No print files. Nothing printed or tested. Forces, speeds, mass and time are estimates (est.). Heights in this section are above the seat, the point where the seated can touches the floor.

Picture: `closed_container_catcher.png` (`py -B closed_container_catcher.py`). Numbers: `closed_container_catcher.json` (`py -B ccc_model.py`).

### Verdict

1. The closed container works with the pegs in normal use. The roof underside goes up from 68.0 to 75.9 and the can then clears it by 5.2 at its highest point (2.7 with a can 1 oversize, a 1 dent and 0.5 of print error).
2. One case cannot be fixed by geometry: a can still in the bin when the next one arrives. The second can cannot leave, the pegs lift it, and it meets the roof 0.5 before the bottom stop. With rigid pegs the motor then stalls on it: 6.4 N.m at the cart, 120 % of the seller's figure. This needs sprung pegs (recommended) or firmware rules (below).
3. The top hand-off has less room than the gondola had: 3.5 between the can and the roof edge, 1.5 at worst. The sill has to be set 2 to 4 below the land (the gondola allowed 1 to 5).

### What changed from the earlier peg concept

- A finding first: the gondola floor is not flat. It falls 2 degrees to the wall, has a 2.5 step 21 in from the front edge, and a ledge that rises to the front edge (`gondola_long.py`, `FLOOR_TOP`). The earlier concept assumed a flat floor and a 5 sill on the edge. The container now uses the gondola's floor, so the seat and the hand-off heights are the ones already checked in `handoff_check/`.
- Roof underside 75.9 (was 68.0). Roof 1.8 thick, top 25.9 above the hanger top.
- Lip 3.8 above the floor in front of it (was 3), 19 in from the front edge (was 20). The ledge falls 2 degrees to the room.
- Peg top 15.4 above the floor at the bottom stop (was 12). 12 was the exact height at which the can tips, with nothing spare.
- Peg spacing 60 (was 72), so a peg stays under the straight part of the can body when the can is 10 off centre. Where the can neck starts (about 46 from the can middle) is an estimate: measure a can.
- Pegs on springs, on a peg bar lower down (20 deep guide). Rigid pegs are the fallback.
- A second beam for "can still in the cart".
- All container detail (castings, door rods, name) is flush, inside the gondola's 148 x 77 outline.

### Final dimensions

| Item | Value |
|---|---|
| Floor | Falls 2 degrees to the wall (the gondola's floor). Seat unchanged: can centre 40.1 from the hanger face |
| Lip | Top 4.5 above the seat, 3.8 above the floor in front of it, 19 in from the front edge |
| Ledge | 19 long, falls 2 degrees to the room. Front edge 3.0 below the land, as the gondola |
| Pegs | 2 x M5 with dome nuts (8 across), 60 centres, 6 on the wall side of the can centre line, 89 from the wall |
| Peg height | Top 15.4 above the floor at the bottom stop. The can tips at 13.4. Adjustable 4 up or down |
| Floor holes | 14 diameter, 3 clear all round the dome |
| Inside height | 75.9 over the seat, 71.4 over the lip |
| Opening height | 72.9 over the front edge. Full inside height, no header. 0.8 x 3 chamfer under the roof edge |
| Roof | 1.8 thick, top 25.9 above the hanger top (limit 26, gondola 26.2) |
| Outside | 148 x 77 x 81. Inside length 143 |

### 1. Can path at the bottom

- Start: centre at 40.1, 33.1 (from the hanger face, above the seat), on the foam pad. Can top 66.2, 9.7 under the roof.
- The pegs touch 14.7 before the bottom stop. The can rolls 1.4 up the floor to the lip, then turns on the lip corner.
- Peak: centre at 58.0, 37.6, directly over the lip. Can top 70.7, 5.2 under the roof. The centre has moved 18 out and 4.4 up.
- Leaving: the can rolls down the ledge. Its top is 70.6 as it passes under the roof edge.
- Bin: gap 3, step down 1.5, 2 degree ramp, 2 dip, 45 degree stop, as before.
- The lip top sets the peak height. Cart side play and the peg setting do not change it. That is why margin was only taken for the can (1 oversize, 1 dent) and the print (0.5): 2.7 left.
- The earlier container (roof underside 68.0, 3 lip) was 1.2 short. It jammed.

Options looked at:

| Option | Result |
|---|---|
| a. More headroom | Used. It is the only option that clears the peak |
| b. Floor sloped to the room, lip as the only hold | Not used. The hold at the lip falls from 3.8 to about 3.2 and a can that rebounds off the pad runs straight at the lip. The floor falls to the wall, as the gondola's does |
| c. Lower or moved lip | The lip top is tied to the land at the top, so the peak cannot be lowered this way. A deeper seat behind the lip costs no headroom, so the lip is 3.8 and not 3 |
| d. Pegs nearer the centre line, or more pegs | Nearer saves 2.5 of peg rise and no headroom. Kept 6 off. Two pegs kept, at 60 centres |
| e. Roof arched inside | No gain. The tight place is the flat front edge at the top hand-off |
| f. Chamfer on the top edge of the opening | Used. Adds 0.6 at the top hand-off |

### 2. Height budget

- Roof top 25.9 above the hanger top. With the rough room heights in the gondola README: 9.3 clear parked, 3.3 at the hard stop.
- Nothing grows downward. The floor underside is the gondola's (3.4 below the seat at the back). The back, hook and foot tab are the gondola's.
- The container is inside the gondola's plan outline (148 x 77) and below its roof height, so the gondola's clearances to the top mount, nose, catch screw, switches, bottom mount, stop pads, motor cover, unloader land, shelf notch (156 x 135) and sensor brackets still hold. Not re-run in the check scripts.
- Catcher: peg bar top 54 below the seat, 44 below the floor underside at the hard stop. The washer on top of each spring is 1.8 below the floor underside at the hard stop. Arms 6 clear of the shell ends. Pegs are 34 in front of the hanger face, clear of the bottom mount and motor cover in plan.

### 3. Travel

- The can sits between the foam pad and the 3.8 lip, on a floor that falls 2 degrees to the wall.
- To leave it needs about 0.27 m/s sideways (est.). The lift runs at 0.03 m/s, along the rail.
- A stop from 30 mm/s and the magnet catch act along the rail. Neither pushes the can toward the lip.
- A sideways knock has to exceed 0.035 g to move the can off the pad at all.

### 4. Top hand-off

- Can on the land: top 73.0. Roof underside 75.9. Least clearance 3.5 as the can passes under the chamfered edge (3.2 if the gap is 3.3). With a can 1 oversize and the land 1 high: 1.5.
- Set the sill 2 to 4 below the land.
- The can drops 2.7 onto the ledge 8 in from the edge, rolls up 0.4 to the lip and drops 3.8 into the seat.
- Bounce (est.): 0.40 m/s at the pad, back at 0.20, 0.27 needed to climb out. Energy ratio 1.9. With the earlier 3 lip it was 1.6.
- The bump on the cart was not re-run in `handoff_check/`. The drops are 2.7 and 3.8 against the gondola's 3.0 and 2.5, and the second one lands nearer the wall, so about the same is expected (est.).
- Floor holes: they are under the seated can. The contact line bridges 7 at each hole. With the can 10 off centre its end is 14 past the hole edge.
- 143 inside length: same closed end walls as the gondola. A can 10.0 off centre, or 8.4 off and turned 3 degrees, still goes in. 7 is needed.

### 5. Sensors

- Bin beam: unchanged, along the can axis in the bin sides.
- "Can still in the cart": needed. Nobody can see into the closed cart and a jammed can would go back up. Simplest: a second beam on the same catcher arms, along the can axis, through a 12 hole in each end wall. The top beam bracket uses the same holes. Blocked after the push means the can is still aboard.

### 6. Cart moment and jam

- Normal push: 2.9 N on both pegs together, 3.2 N with friction 0.3 (est.). The pegs push on the can and not on the cart, so the cart moment falls from 0.35 N.m.
- Bin full: the second can meets the first 0.6 short of the peak and is lifted to the roof 0.5 before the bottom stop (2.0 with an oversize can).
- Rigid pegs in a jam: stall 108 N at 0.5 A is 6.4 N.m at the cart, 120 % of the seller's 5.338 N.m. At 0.3 A it is 72 %, at 0.15 A 36 %. The same force lifts the shell on its hook.
- Sprung pegs (recommended): each M5 screw slides in the bar on a spring with about 4 N preload (the push needs 1.6 N a peg). Spring about 7.5 outside diameter, 53 free, 0.25 N/mm (est.; choose from stock). Both pegs then give 20 N at most, 1.2 N.m, 23 % of the figure, at any motor current.
- Firmware, for the owner (not changed here): a time limit alone does not limit the force. With rigid pegs the lift needs a slow last 20 of travel at about 0.15 A, and it must not lower the last 20 while the bin beam is blocked. With sprung pegs these are a second line.

### 7. Printing (est.)

- PLA, as the gondola. ASA if the lift gets direct sun: dark red runs hotter than white.
- Colours on the AMS: dark red body, black corner castings, light grey door rods, white KITT LINES. All colour changes are in the first 3 layers.
- Orientation: body (floor, back, hook) on end, red only. Roof top face down. Two end walls outside face down. Joints as the gondola's end walls and roof.
- Mass 167 g for the shell (gondola 165 g). About 180 g with purge, 5 to 6 h.
- Magnet catch margin 1.6 to 2.4, the same as the gondola.
- Back: the gondola's back exactly. Cleat hook, key ribs, M3 lock screw under its cap, foot tab on the hanger tail. The hanger and its magnet pockets are not touched.

### The ski gondola with the same pegs

- It works, and it is easier than the closed container.
- The gondola roof ends 36 from the hanger face (roof underside 75.7). The can peaks 56 out, so it is open above. 13.2 between the can and the roof edge. Nothing to jam against, so springs are not needed.
- Changes: the tub only. Two 14 floor holes, and the ledge turned to fall to the room (it rises 0.7 to the room now, so a can lifted over the step would roll back in). The step (2.5 high, 21 in from the edge) is already where the pegs need the lip.
- Not affected: end wall windows for the beams, magnet catch, hanger, roof, end walls, heights.

### Risks left

1. Top hand-off roof clearance, 3.5 nominal. It depends on the land height, which is set out on site.
2. Bounce at the top, energy ratio 1.9 (est.). Try a slow can and a full-speed can.
3. The bin-full jam, if the pegs are rigid and the firmware rules are not in.
4. Spring rate and preload are estimates.
5. Where the can neck starts, for the 60 peg spacing.
6. A 1.8 roof with a 1.0 front edge over a 143 span: stiff enough for its own weight (est.), not for a hand.

## Thoughts

1. The grab problem is the roof. The closed container leaves 2 over a 66 can, so fingers cannot get round it. Any open shell (half-height, open-top, flat rack, tank frame) fixes that with no other change.
2. Recommendation: use an open shell, and add the fixed catcher with the pegs through the cart floor (the owner's idea). Fit the open shell first and try it by hand; add the catcher second. The catcher needs the open shell anyway.
3. Why add the catcher when an open shell is already easy to grab from: a 50 N hand load on the shell front is 96 % of the cart moment rating (gondola README). With the catcher no hand touches the cart, the hand load goes into the C-beam, and the cart can go back up at once.
4. What it costs against grabbing from the cart: one more hand-off that can stall, a lip that moves, two holes in the cart floor, a rule for the bin being full, and a part 213 out from the wall at hip height. Grabbing from the cart has none of these and nothing to adjust.
5. The pegs cannot work with the 5 lip on the front edge. A peg on the wall side of the can centre line only tips the can over a lip that is within 33 (the can radius) in front of the peg, and the front edge is 40 away. The lip has to come down to 3 and move 20 in from the edge. That is the one real change to the cart, and it has to be tried at the top hand-off before anything is printed for the bottom.
6. The fixed sweep as first described (a blade pushing the can from the side) cannot work: the wall side of the can is the hanger and the beam. Anything fixed has to come up through the floor, so it turns into the peg idea.
7. The tipping floor was ruled out by the owner: the cart is going down, not up, so pegs from below do the job with no hinge.

## Pictures

- `cart_shell_ideas.png` (`py -B cart_shell_ideas.py`): six shells, same camera and scale as `container_cart_options.png`.
- `bottom_bin_concepts.png` (`py -B bottom_bin_concepts.py`): the catcher, the pegs, two alternatives, a port look for the bin.
- `container_cart_options.png` (`py container_concept.py`): the earlier closed container and spreader.
- The scripts read the model and renderer in `../gondola_cart_mount` and change nothing there.

## Shell ideas

- Flat rack under a spreader frame: 148 x 77 x 82, top 26 above the hanger top (level with the gondola roof). Hand from the front, full 66 opening. Easy. The matching cart for the pegs.
- Open-top container: top 16 above the hanger top. Hand from above or the front. Easy.
- Half-height container: top 14 below the hanger top. Top half of the can is clear. Easiest. The hanger shows above it.
- Tank container frame, the can is the tank: top 20 above. Open all round. Easy. Thin members, and the end braces are the only end stop.
- Crane operator cab: top 20 above. Front only, under a visor. Hard.
- Closed container (from before): top 20 above. Front only, 63 opening for a 66 can. Hardest.
- None of them is higher than the gondola (26 above the hanger top).

## Catcher with pegs through the floor (lead idea)

- Pegs: 2 x M5 screws up through a fixed bar, dome nuts on top (8 across), lock nuts, 72 centres. 6 on the wall side of the can centre line, 89 from the wall. Tops 12 above the cart floor at the bottom stop, adjustable 4 up or down.
- Lip: 3 high (was 5), 20 in from the front edge, with a 2 degree run-off to the edge. 3 is what the gondola has now. The can needs about 0.24 m/s to climb it and rebounds off the pad at up to 0.19 m/s.
- Push: over the last 12 of travel. The can centre moves 17 out and 3 up at about 1.4 times the cart speed (42 mm/s at 30 mm/s). The first 1 to 2 mm is quicker, about 5 times. A slow last 15 of travel is a firmware matter.
- After the lip: rolls 20 at 2 degrees, gap 3, step down 1.5, bin ramp 2 degrees, dip 2, 45 degree stop (the top can catcher pattern). Fall about 5, no drop, 0.25 to 0.3 m/s at the stop. The top hand-off today is 0.38.
- Floor holes: 14 for the 8 dome, 3 all round for cart side play and set-out.
- Top hand-off: the lip is the sill, 3 below the land. The can crosses the ledge and settles 3 lower. The holes are under the can body; with the can 10 off centre its end is still 8 past the hole edge, so an end cannot drop in.
- Can not taken and the next one arrives: the bin holds one and there is 12 between the two cans. In an open shell the second can is lifted, leans on the first, and rolls out when the first is taken. Rule: the cart does not lower the last 15 while the bin beam is blocked.
- Cart moment: the pegs push up on the can, not the cart, so the moment falls from 0.355 N.m toward the empty cart as the can leaves. Under a roof the can jams, and motor stall (108 N) at the peg is about 6.4 N.m, 120 % of the rating. Open shells only.
- Break-beam: in the bin sides, along the can axis. The pick-up sensor brackets come off.

## Catcher fixing: one assembly on the C-beam sides

- Two arms, 6 x 34, one each side of the rail, joined in front below the cart path by the peg bar and the bin. No wall holes. It slides on the rail to set the height.
- Each arm pad takes 2 x M5 x 10 and T-nuts in the rear side slot, the same fixing as the sensor brackets, on rail s 75 to 129 where the pick-up sensor pads are now: 2 above the bottom mount cheek, 20 from the limit switch, about 75 above the motor cover.
- Clearances: shell 5 each side between the arms, hanger and plate 41 each side, over the full travel. Cart underside at 6 over-travel is 6 above the peg bar. Pegs and bar are in front of the hanger, clear of the bottom mount and stop pads in the channel.
- Bending: a full can in the bin and a 20 N hand on the bin front give about 4.6 N.m at the pads, about 2 MPa in the arms, and 1 to 2 of sag at the bin front. None of it reaches the cart.
- STOP pod: move it onto the +y arm. It stays beside the can at 1.1 m and saves the wall holes. On the wall it would sit about 27 from the arm.
- Bin position: can centre about 1092 above the floor and 173 from the wall (in the cart: 1094 and 95). Bin front 213 from the wall.
- Port look: the bin as a truck trailer (deck is the ramp, headboard is the stop) or a quay pallet (slats are the runners, bollards are the stop).

## Alternatives kept for comparison

- Comb or fork: the shell floor is 5 fingers and the bin has 6 that pass between. Nothing moves, no drop, 0.25 to 0.3 m/s, the 5 sill stays. Against: the bin fingers are in the cart path with 3 side clearance, there is a shear point for a hand, and a finger clash at stall is about 11 N.m, twice the cart rating.
- Fixed sweep: two long sloped fins up through long floor slots, 5 lip kept. The can is lifted over the lip and drops about 8, 0.45 to 0.5 m/s. Worst for foam.

## Open questions

1. Does a can still roll in and stay in at the top with a 3 lip set 20 in from the edge? Try it with a slow can and a full-speed can before printing the catcher.
2. Real cart side play and the real slot positions on the bought C-beam (the hole size and arm clearance depend on them).
3. Does the +y arm pad clear the bottom limit switch and its nuts? The sensor bracket check says the switch must be fitted first.
4. Is 213 out from the wall at hip height acceptable where the lift stands?
5. Which shell: half-height (easiest grab) or flat rack under the spreader frame (best port look)?
6. STOP pod on the arm or left on the wall.
