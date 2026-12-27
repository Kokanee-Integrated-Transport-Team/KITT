# BOS-1 case, revision 2 (2026-12-16)

**LED ring confirmed: 72 mm outside. Print both files below.** Not printed or test fitted yet. The LEDs must sit at least 1 mm in from the ring's outer edge, because the diffuser rests on that outer 1 mm. Made for a board 40 x 40 x 20 mm, which does not fit the 26 mm deep back box.

| Part | Change | Print file (`bambu/`) | Slicer estimate |
| --- | --- | --- | --- |
| Back box | 40 mm deep (was 26), no board standoffs. The station is 44 mm off the wall (was 30) | `BOS-1_rev2_back_box.3mf` | 82 g, about 1 h 31 min |
| Diffuser, **72 mm LED ring only** | Ring pocket 72.6 mm, back flares to 75 mm | `BOS-1_rev2_diffuser_72mm_ring_2colour.3mf` | 14 g, about 25 min |

Front plate, reader carrier, nameplate and the 68 mm ring diffuser are unchanged.

Assumptions to check with a ruler before printing:

1. The 20 mm height is measured up from the underside of the board. With that, and 2 mm of foam tape under it, the board clears the carrier screw head by about 2 mm.
2. There are no standoffs or screw holes for the board. Hold it to the floor with 2 mm foam tape, at the top of the box, right edge no more than 30 mm right of centre. The board covers the top keyhole and the upper bracket screw, so cover those screw heads with insulating tape first: the solder side must not touch metal.
3. The LED ring is 1.6 mm thick. A ring 68 mm across uses the existing diffuser; a ring 72 mm across needs the new one. Sizes between 68 and 72 need the script run with the measured size.

`python make_order_station.py` makes all parts; `python make_order_station.py 72` makes the diffuser for a 72 mm ring (any size up to about 77 can be given; check the fit again above 72). Tested with manifold3d 3.1.1. `check_fit.py` checks for clashes and draws `rev2_fit_check.png`. `bambu/make_rev2_3mf.py` builds and slices the print files.
