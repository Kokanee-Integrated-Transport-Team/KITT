# Can unloading bench test (2026-12-17)

A 3D-printed bench test, separate from the elevator: a 355 mL can rolls off a tilting cart floor, down a ramp and onto an HO flat car. **Not printed or tested.**

- Car: Walthers Mainline 910-50502 53' flatcar (die-cast, trailer hitch). 29.5 to 30 mm between the side rails, rails about 3.5 mm tall, deck about 13 mm above the top of rail (measured).
- Track: Peco code 100 flex track on the table (design height 4 mm, estimate). Four 2.5 mm shims raise the ramp stand and angle prop if the track sits higher.
- Two separate stands, nothing under the track. The bumper stand must be taped, clamped or screwed down; weight alone does not hold it.
- Two triangle strips (100 mm) go inside the car's side rails so the can sits 1 mm above the deck.

## Print

`BEER_UNLOADING_TEST_V4_PRINT_THIS.3mf`: one sheet, Bambu X1 Carbon, 0.24 mm layers, about 87 min and 46 g (slicer estimate), no supports.

## Files

| File | Use |
| --- | --- |
| `make_unloading_test.py` | Builds the parts (manifold3d, trimesh) |
| `make_print_file.py` | Lays out and slices the print sheet |
| `roll_simulation.py` | pymunk 2D roll and seating simulation |
| `draw_unloading_test.py`, `draw_how_it_works.py` | Pictures |
| `v1_solid/`, `v2_with_sensor/`, `v3_one_frame/` | Earlier versions |

STL and PNG files are not in the repo (`.gitignore`); the 3MF has the parts.
