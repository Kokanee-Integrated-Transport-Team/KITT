# Glacier Station unloader: assembly

**Note (2026-12-23).** The room tower back window is being made taller for the electronics (design in progress, `../bdt1_electronics_v3/`). The assembly of the mechanism does not change. The tower part may be reissued; if it is, print the new tower in place of the bench set tower and follow the same steps.

Date: 2026-12-23. For the printed bench set in `../bdt1_bench/` (3 plates, 13 pieces, 681 g by the slicer). Nothing here has been printed or built. Every size is read from the layout P3 model (`_src/pusher_test_p3/make_train_lifter_p3.py`, a copy of the script the bench set STL files came from) by `measure.py`; the figures are in `measure.json`. (est.) marks an estimate. Sizes are in mm.

Pictures: `bdt1_assembly.gif` (animation, same step numbers) and `assembly_steps.png` (still panels and the rod drawing).

Directions used below: the wall side is the gondola and ramp side of the track, the room side is the tower side. "Along the track" means in the direction the train runs. HOME is both plates fully open.

## Where the two steel rods go

1. There are two rods, each 8 dia x 200 long. They are not 400 long in the unit. The buy list buys two 400 lengths of hardened 8 mm shaft; each 400 is cut into one 200 rod and two 90 pins, with about 20 left for the cuts. That gives the 2 rods and the 4 pins.
2. Each rod runs across the track, 96 above the rail top. That is 100 above the board with the track taken as 4 high (est.). One rod is at each end of the station, 196 apart centre to centre (98 each side of the station centre).
3. Wall end: the rod sits 10 deep in a blind hole in the wall post of the wall stand. There are 2 of plastic behind the rod end.
4. Room end: the rod sits 26 deep in the rod block on the tower deck. The bore is open at the back of the tower. The rod end is 6 inside the back face of the tower. Nothing sticks out at either end.
5. Between the wall post and the tower block the rod is bare for 164. On it, from the room side: the LM8LUU bushing of the room carriage, the 8 mm stop collar, the LM8LUU bushing of the wall carriage.
6. Each rod is held by one M3 x 8 screw from above at each end, pressing on the rod: 18 from the room end of the rod and 4 from the wall end. Four screws in all. A printed tie bar outside the blocks on each side joins the wall post to the tower.
7. The rods go in last, from the back of the tower, with both carriages already in place. Measured from the track centre, a fitted rod reaches 72 toward the wall and 128 toward the room.

## Tools

| Tool | Used for |
|---|---|
| Abrasive cut-off disc, file or stone, eye protection | Cutting the hardened shaft to 2 x 200 and 4 x 90, and a chamfer on every cut end |
| Soldering iron with an M3 insert tip | 16 heat-set inserts |
| Small vice or clamp with two flat blocks (est.) | Pressing the four bushings in squarely |
| Hex key 1.5 | M3 set screws; M2 socket heads if those are bought |
| Hex key 2.0 | M3 button heads |
| Hex key 3.0 | M5 button heads |
| Hex key for the collars | As supplied with the 8 mm and 5 mm collars |
| Screwdriver for the wood screws | Stands, ramp and tower |
| Steel rule, 0.5 feeler gauge, a 3.0 spacer | Rod depth, carriage and plate positions, hold-down screws |
| Printed setting gauge and outline gauge | In the print file, plate 3 |
| Paint marker | Marking the set screws once tight |

## Before step 1

Cut the two 400 shafts: one 200 and two 90 from each. Chamfer every cut end so it enters a bushing without catching the balls. Wipe the rods clean.

## Steps

### 1. Bushings and inserts, on the bench

1. Press one LM8LUU bushing into each of the four housings: two housings on each carriage, one for each rod. The housing is 45 long, the same as the bushing, so the bushing ends flush at both ends.
2. Melt the 16 M3 brass inserts in. Carriages: two in each pin boss, from the face that will look at the track (8 in all). Plates: two in each end lug, from the rear face (8 in all).

Hardware: 4 x LM8LUU, 16 x M3 heat-set insert.

Check: no bushing slides out by hand. A rod slides through each bushing freely. An M3 screw runs into every insert. An 8 mm pin passes through every boss and every lug.

### 2. Stands on the board

1. Fix the track to the board. Lay the setting gauge on the rails.
2. Push the room stand and the wall stand against the gauge. Screw each down with 4 wood screws.
3. Screw the bench ramp behind the wall stand with 4 wood screws.
4. Lift the gauge out.

Hardware: 12 x wood screw 3.5 x 16.

Check: the gauge touched both stands and lifts out freely. Neither stand rocks. Do not lean on a wall post before the rods are in.

### 3. Switches and light beams

1. Screw the lever switches to their pedestals, 2 x M2 x 10 each. Seats: HOME, IN and loop on the room stand, and the same three on the wall stand. The bench script needs the two HOME switches; the other four are optional on the bench.
2. Beam 1: one half in the post of the room stand, the other in the post of the wall stand at the opposite corner. Beam 2: in the two posts of the bench ramp. Both beams are optional on the bench.
3. Lead the wall side wires toward where the tie bars will be.

Hardware: 2 to 6 lever switches, 4 to 12 x M2 x 10, 0 to 2 IR break-beam pairs.

Check: every switch clicks when its lever is pressed by hand.

### 4. Plates on the stands

Set the room plate on the ribs of the room stand and the wall plate on the land of the wall stand. Both go in now. The tower covers the room plate in the next step.

Hardware: none.

Check: each plate slides toward the track and back by hand. Each switch clicks as its cam on the plate lug passes.

### 5. Tower with motor and bearings

1. Hold the motor under the tower deck, shaft up through the round hole. Fix it with 4 x M3 x 8 machine screws from above, heads in the counterbores of the pad.
2. Put one 625ZZ bearing on each of the two posts on the deck. Fix each with an M5 x 25 and an M5 washer from above. The screw cuts its own thread in the post.
3. Lower the tower straight down over the room plate and the back of the room stand.
4. Drive 4 wood screws through the holes in the deck into the board.

Hardware: 1 x NEMA 17 motor, 4 x M3 x 8, 2 x 625ZZ, 2 x M5 x 25, 2 x M5 washer, 4 x wood screw 3.5 x 16.

Check: the motor shaft turns freely by hand. Both bearings spin. The tower does not rock. The room plate still slides.

### 6. Carriages

1. Lower the wall carriage into place first. Its long rack reaches over the track to the tower and lies against the bearing on its side.
2. Lower the room carriage over it. The tunnel in its cross beam goes down over the wall rack. Its short rack lies against the other bearing.
3. Hold both at rod height. The underside of the room carriage housings is 4 above the tower deck, so two 4 thick packers on the deck hold the room carriage for the next step (est., not tried). The wall carriage has to be held by hand.

Hardware: none.

Check: the wall rack is inside the tunnel. Each rack has its back to a bearing. The order matters: in the model the wall carriage cannot be lowered in once the room carriage is in place.

### 7. The two steel rods

1. Do one rod at a time. Hold a loose 8 mm collar between the two carriages, in line with the bores.
2. Push the rod in from the back of the tower: through the tower block, through the room carriage bushing, through the collar, through the wall carriage bushing, and into the wall post until it stops.
3. Check the depth: the room end of the rod is 6 inside the back face of the tower. If it is flush or proud, the rod is not home in the wall post.
4. Lock each end with an M3 x 8 from above: one in the tower block, one in the wall post. Snug only. The thread is in plastic.
5. Repeat for the second rod.

Hardware: 2 x rod 8 x 200, 2 x 8 mm collar (left loose until step 11), 4 x M3 x 8.

Check: both rod ends are 6 inside the tower back face. Both collars are on. Neither rod turns or slides when pushed by hand.

### 8. Tie bars

Screw one tie bar to the outside of the rod blocks on each side of the track, 2 x M3 x 8 each: one into the wall post block, one into the tower block. Tie the wall side leads along the tie bars at the notches.

Hardware: 4 x M3 x 8.

Check, with the pinion still off: both carriages slide from end to end by hand with no tight spot. A tight spot means the rods are not parallel: loosen the wall stand screws, let it settle, tighten again.

### 9. Pinion

1. Push both carriages back against their end blocks (HOME).
2. Put the 5 mm collar in the pocket of the pinion hub, its screw in line with the hole in the hub.
3. Turn the motor shaft so its flat faces the back of the tower.
4. Lower the pinion, hub down, onto the shaft between the two racks.
5. Tighten the M3 x 8 in the collar onto the shaft flat, from the back of the tower.

Hardware: 1 x 5 mm collar, 1 x M3 x 8 machine screw (in place of the collar's own screw).

Check: with a rule, both carriages are the same distance from the track centre within 0.3. Turning the pinion by hand moves both carriages the same amount, toward each other and apart, with no tight spot along the racks.

### 10. Pins and plates

1. Drop a pin through each carriage boss into the plate lug below it. Four pins.
2. Set each pin so its top is 4.5 below the top face of the wall carriage, or 9.5 below the top face of the room carriage. That puts the lower end 0.5 above the underside of the plate. Nothing under the lug stops the pin, so hold it at that height while the first set screw is tightened.
3. Put the outline gauge on the rails. With the carriages at HOME, set each plate at HOME with a 3.0 spacer at the fingers: room plate tip 34.4 from the track centre, wall plate tip 31.1.
4. Tighten the 16 M3 x 6 set screws: two on each pin in the carriage boss (from the track side), two on each pin in the plate lug (from the rear). The model check in the P3 README (check 49) gives a clear path 16 long behind each lug with the plates at HOME: use the short arm of the key.
5. Mark each set screw. Take the gauge out.

Hardware: 4 x steel pin 8 x 90, 16 x M3 x 6 cup point set screw.

Check: plate tips at 34.4 and 31.1. Both HOME switches are made at HOME. The plates follow the carriages with no rocking.

### 11. Stop collars

1. Push the plates closed by hand to travel 31.0.
2. Slide each rod collar until it sits between the two housings and touches both. Tighten its set screw.
3. Open the plates again.

Hardware: the two 8 mm collars from step 7.

Check: with the housings against the collars the plate tips are 3.5 apart. Each IN switch has clicked before that (at travel 8.5 in the model). The plates open back to HOME by hand.

### 12. Hold-down screws

1. Put a car at the station.
2. Turn the four M3 x 10 set screws in the plate fingers (one at each end of each plate) down until each tip is 0.5 above the car side rail. Use the feeler gauge.

Hardware: 4 x M3 x 10 set screw, flat point.

Check: the car rolls through with the plates at HOME. The outline gauge and the tallest and widest stock pass through by hand and touch nothing.

After step 12 the unit is ready for wiring and the first power-up checks in `../bdt1_bench_test_kit/bench_test_procedure.md` (Part 1 step 12 onward). Leave the motor unplugged until the switches have been checked.

## Hardware by step

| Step | Hardware | Qty |
|---|---|---|
| Before 1 | Hardened steel shaft 8 dia x 400, cut to 1 x 200 and 2 x 90 each | 2 |
| 1 | Linear bushing LM8LUU, 8 x 15 x 45 | 4 |
| 1 | M3 brass heat-set insert | 16 |
| 2 | Wood screw 3.5 x 16 | 12 |
| 3 | Lever switch, KW11 or SS-5GL size | 2 to 6 |
| 3 | M2 x 10 | 4 to 12 |
| 3 | IR break-beam pair | 0 to 2 |
| 5 | NEMA 17 motor, 5 mm D shaft | 1 |
| 5 | M3 x 8 machine screw (motor) | 4 |
| 5 | Ball bearing 625ZZ, 5 x 16 x 5 | 2 |
| 5 | M5 x 25 and M5 washer | 2 and 2 |
| 5 | Wood screw 3.5 x 16 | 4 |
| 7 | Steel rod 8 x 200 | 2 |
| 7 | Collar, 8 bore, 8 wide, about 16 outside | 2 |
| 7 | M3 x 8 (rod locks) | 4 |
| 8 | M3 x 8 (tie bars) | 4 |
| 9 | Collar, 5 bore, 10 outside | 1 |
| 9 | M3 x 8 machine screw (in the 5 mm collar) | 1 |
| 10 | Steel pin 8 x 90 | 4 |
| 10 | M3 x 6 set screw, cup point | 16 |
| 12 | M3 x 10 set screw, flat point | 4 |

Totals: 16 wood screws, 13 x M3 x 8 (5 machine thread for the motor and the pinion collar, 8 for the rod locks and tie bars), 16 inserts, 16 x M3 x 6 set screws, 4 x M3 x 10 set screws, 2 x M5 x 25 with washers, 4 to 12 x M2 x 10. No nuts and no springs.

## Common mistakes

1. Putting a rod in before both carriages are in place. The rods go in last. A rod already in a block stops the carriage from being lowered.
2. Room carriage before the wall carriage. The wall rack has to be in place first; the tunnel goes down over it.
3. Forgetting a collar. It has to be on the rod between the two carriages as the rod is pushed through. If it is left off, the rod comes out again.
4. Bushings not pressed in before step 6. They cannot be fitted with the carriage on the unit.
5. Tower screwed down before the plates are on their stands, or before the motor and bearings are on it.
6. Rod not pushed home. The room end must be 6 inside the tower back face.
7. Lock screws and tie bar screws over-tightened. They run in plastic.
8. Pinion fitted with the carriages away from HOME. The two plates are then out of step and stay out of step. Both carriages must be against their end blocks when the pinion goes on.
9. Collar tightened in step 7. It is set in step 11, with the plates pushed closed to 31.0.
10. Pins left to drop through the lugs. Hold each pin at height for the first set screw.
11. Inserts melted into the wrong face. Carriage bosses: the face toward the track. Plate lugs: the rear face.
12. Rod ends not chamfered. A sharp cut end can knock the balls out of a bushing.

## Where the model and the lists disagree

The model is followed in every case.

1. Rod length. The short description of the buy list reads as two rods 400 long. The unit uses two rods 200 long and four pins 90 long, all cut from the two 400 lengths. The buy list line itself says "Cut to 2 x 200 and 4 x 90", and the hardware list agrees.
2. 5 mm collar. The pinion hub pocket is 6.2 deep with the screw hole 3.2 from the hub end, drawn for a collar 6 wide. The DIYCNC collar on the buy list is 8 wide (from the buy list, not measured). Seated in the pocket it stands 1.8 out of the hub, which has room (the hole in the motor pad is 22.6 across). Its screw would be about 1.0 off the hole in the hub (est., taking the screw at mid width): the hole would need opening by 1 toward the hub end, or a 6 wide collar found.
3. M3 x 8 for the rod locks and tie bars. The model has 2.5 holes for self tapping screws. The buy list has machine thread button heads in their place. Not tried in a printed hole.
4. M2 x 10 for the switches. The model has 2.0 holes for self tapping screws. The buy list has M2 machine screws, whose thread is also 2.0 across: little grip is expected (est.). The buy list already has this as an open question.
5. M3 inserts. The printed holes are 4.0. The insert size is not stated on the buy list.
6. Counts. Screws, inserts, bushings, bearings, collars and pins in the model match the hardware list and the buy list: no difference found.

## Found in the model while writing this guide

1. Carriage order. The bench set README says to hold both carriages in place and gives no order. In the model the room carriage can be lowered over the wall carriage (0.00 mm3 overlap), and the wall carriage cannot be lowered after the room carriage (overlap about 1000 mm3). Step 6 gives the order.
2. Pinion hub between the racks. The hub is 18 across and the two rows of rack tooth tips are 18 apart: 0.00 clearance in the model, and each rack has 0.1 to its bearing. The hub may be a tight pass on a real print. If it will not go, fit the pinion on the shaft before step 6 and lower each carriage onto it at its HOME position; in the model the carriages go down over a fitted pinion with 0.00 mm3 overlap. Then do the check in step 9.
3. Pin height. The pin holes in the plate lugs are open below and nothing under them stops a pin. Step 10 gives the height to hold.

## Not verified

1. Nothing has been printed or built. Every fit (bushings in the housings, pins in the bosses and lugs, rods in the blocks, inserts, the pinion on the shaft) is nominal.
2. The track height (4, so the rods are 100 above the board) is an estimate in the model.
3. The 4 thick packers in step 6 and the key access in step 10 are read from the model and not tried.
4. The 5 mm collar sizes are from the buy list text. The position of its screw across its width is assumed at mid width.
5. Wiring, switch settings and the bench tests are not part of this guide.
6. No MP4 was made: ffmpeg is not installed on this PC. The GIF is the animation.
7. The tower drawn is the bench set tower. The taller-window tower (electronics v3) was not used.
