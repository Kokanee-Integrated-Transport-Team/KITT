# Bench stand for wall lift v2

Status: design only, 2026-12-23. Nothing has been printed, built or tested. Dimensions in mm. "(est.)" marks an estimate. Picture: `bench_stand_3d.png`.

## Recommendation

Stand the rail upright on a 2x6 with a plywood foot, fixed with the same 8 wall brackets the lift uses on the wall. This allows every test, including the hold and drop tests.

| Option | Tests possible | Not possible | Result |
|---|---|---|---|
| (a) Rail flat on a table on two cradles | Direction, switches, homing, travel, magnet catch alignment | Hold, drop test, full can, real lift torque. The gondola lies on its back | First look only. No cradles needed: lay the 2x6 flat on a table with the lift on it |
| **(b) Upright on a 2x6 with a plywood foot** | All of `lift_test_procedure.md` | None | **Recommended** |
| (b2) Upright, clamped to a door frame or bench leg | All | | The bracket feet are 120 wide in all, and most door frames and bench legs are narrower. Clamps would sit in the way of the gondola |
| (c) Leaning 5 to 10 degrees on a wall | Nearly all: 98.5 percent of gravity still acts along the screw at 10 degrees | Beam and can alignment are slightly affected | Can slide at the foot, and the top end mount would bear on the wall. Not chosen |

**Use a 2x6, not a 2x4.** The bracket feet reach 60 each side of the centre line (120 in all). A 2x4 laid flat is 89 wide, so the feet would hang off it. A 2x6 is 140 wide and leaves 10 each side.

## Stability (hand calculation on estimated masses)

Full can in the gondola at the top position. The push is a steady push at the gondola, 1589 above the floor.

| | Total mass | Centre of mass above the floor | Tilt before it tips | Push that starts to tip it |
|---|---|---|---|---|
| Stand alone | 14.3 kg | 549 | 28 degrees or more in every direction | 26 N (about 2.7 kg) |
| With 10 kg on the foot, 5 kg each side of the 2x6 | 24.3 kg | 330 | 42 degrees or more | 44 N (about 4.5 kg) |

- Own targets: 10 degrees of tilt without ballast and 40 N of push with ballast. Both pass.
- Use the ballast whenever the lift is upright. For the drop test also tie the top of the 2x6 to a wall or door frame with a cord.
- Weight on the gondola front edge cannot tip the stand: that edge is at 132 from the 2x6 face and the foot pads reach 275.
- The lift itself pushes on the stand with less than 0.1 N when it speeds up.
- A child or a dog can push harder than 44 N. Do not leave it standing unattended without the cord.

## Printed parts

`BENCH_STAND_PRINT_THIS.3mf`: one plate, grey ASA, no supports, 43 g, 1 h 24 min (slicer). PLA also works; change the filament in Bambu Studio.

| Part | Qty | Note |
|---|---|---|
| STOP button holder | 1 | On the right edge of the 2x6, button about 1000 above the floor, facing sideways away from the gondola. 22.4 hole for the 22 mount LA38 type button. 58 of room behind the panel (est.) |
| Foot pad 40 x 40 x 8 | 4 | One under each corner so the board does not rock |

## Cut list

| Piece | From | Size | Qty |
|---|---|---|---|
| Upright | 2x6 (38 x 140), 8 ft long, straight | 1600 | 1 |
| Block behind the upright | same 2x6 | 242 | 1 |
| Foot board | Plywood 18, one 2 ft x 4 ft panel (610 x 1220) | 610 x 610 | 1 |
| Gusset | same panel | 280 x 600, cut to a triangle: 40 wide at the top, 60 high at the back edge | 2 |

| Screw | Where | Qty |
|---|---|---|
| Wood screw no. 8 x 2 in. | Foot board up into the upright 3, and into the block 4; each gusset into the upright 4 and into the block 2 | 19 |
| Wood screw no. 8 x 1-1/4 in., pan head or with a washer | Wall brackets to the 2x6, one each | 8 |
| Wood screw no. 8 x 3/4 in. | Foot pads 4, STOP button holder 2 | 6 |
| Cord about 2 m and a screw eye | Top of the 2x6 to a wall or door frame | 1 |
| Ballast, about 5 kg each | On the foot, left and right of the 2x6 | 2 |

None of the wood, screws or ballast is on the Boxing Week buy list and no price has been read. The 8 brackets and their T-nuts are already on it.

## Assembly

1. Screw the foot pads under the corners of the foot board.
2. Mark the 2x6 position: front face 280 from the front edge of the board, centred. Drill pilot holes. Countersink the seven screws under the board.
3. Screw the block and the upright to the board from below, then add the gussets on both edges. The upright must be square to the board.
4. Lay the stand on its back. Put the built lift on the 2x6 with the rail bottom end 90 above the foot board. The motor cover then clears the board by 26.
5. Brackets at 150, 550, 950 and 1350 from the rail bottom end, both sides. Shim behind a bracket if the 2x6 is bowed or twisted: the rail must stay straight.
6. Fit the STOP button holder. Stand it up, add the ballast, tie the cord.

The lift comes off the stand complete, and the same brackets go to the wall.

## Checked in the model (`check_bench_stand.json`, 8 of 8 pass)

- Gondola path to the wood 40, to the STOP holder and button 51. Lowest moving part 128 above the foot board at the bottom hard stop, 134 at the pick-up.
- No overlap with the rail, end mounts, motor cover or brackets. The sensor brackets can stay on.
- Wood bending under a 40 N push at the top about 2 MPa. Sway about 0.7 for each 10 N (est., joints taken as stiff).

## Not verified

1. All masses: lift 5 kg (lift README), 2x6 at 420 kg/m3, plywood at 500 kg/m3.
2. LA38 button depth and hole. Measure the button before printing the holder.
3. Bracket hole position in the bought brackets.
4. How straight the 2x6 is.

Files: `bs_model.py`, `bs_check.py`, `bs_build.py`, `bs_draw.py` (run with `py -B`), `stl/`, `slice_result.json`.
