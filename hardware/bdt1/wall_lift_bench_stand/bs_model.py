"""Bench stand for wall lift v2: numbers, wood parts, printed parts. Units mm.
Frame as ../wall_lift_v2/wl2_model.py: x out from the wall face (here the front face of the 2x6), y across, s up from the rail bottom end.
Nothing has been built. EST = estimate."""
import sys, os
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
sys.path[:0] = [HERE, HERE + "/../wall_lift_v2"]; sys.path += [HERE + "/../gondola_cart_mount", HERE + "/../basket_gondola_print"]
import wl2_model as W
from manifold3d import Manifold
box, rod_x, rod_y, rod_z = W.box, W.rod_x, W.rod_y, W.rod_z
def prism_y(pts, y0, y1):
    """polygon in x, s extruded along y"""
    from manifold3d import CrossSection, FillRule
    return Manifold.extrude(CrossSection([pts], FillRule.NonZero), y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0])

# ---- wood
T26, W26 = 38.0, 140.0            # 2x6 dressed size
PLY = 18.0                        # plywood 18 (3/4 in. sheathing is 18 to 19)
RAIL_UP = 90.0                    # rail bottom end above the top of the foot board: motor cover ends at s -64, 26 free
UPRIGHT = 1600.0                  # 2x6 length: reaches s 1510, 1 above the top end mount
FOOT = 610.0                      # square, half of a 610 x 1220 (2 x 4 ft) panel
FOOT_X = (-330.0, FOOT - 330.0)   # foot board from 330 behind the 2x6 front face to 280 in front
GUS_X, GUS_H = 280.0, 600.0       # plywood gusset: 280 along the foot, 600 up, one each side
BLOCK = GUS_X - T26               # 2x6 offcut lying flat behind the upright, between the gussets
S_FOOT = -RAIL_UP                 # top face of the foot board
FEET_T, FEET_SQ, FEET_IN = 8.0, 40.0, 5.0     # printed feet, inset from the board edge
S_FLOOR = S_FOOT - PLY - FEET_T   # -116
def wood():
    b = S_FOOT
    up = box(-T26, 0, -W26 / 2, W26 / 2, b, b + UPRIGHT)
    ft = box(*FOOT_X, -FOOT / 2, FOOT / 2, b - PLY, b)
    bl = box(-T26 - BLOCK, -T26, -W26 / 2, W26 / 2, b, b + T26)
    tri = [(-GUS_X, b), (0.0, b), (0.0, b + GUS_H), (-T26 - 2, b + GUS_H), (-GUS_X, b + 60)]
    g = prism_y(tri, W26 / 2, W26 / 2 + PLY); return dict(upright=up, foot=ft, block=bl, gusset_r=g, gusset_l=g.mirror([0, 1, 0]))
WOOD = wood()

# ---- printed: STOP button holder on the right edge of the 2x6, button facing sideways (+y), away from the gondola
STOP_S = 880.0                    # button centre, 996 above the floor
SW_HOLE = 22.4                    # LA38 type, 22 mount
SW_DEPTH = 58.0                   # room behind the panel for the two contact blocks and leads. EST, measure the button
HW, TW, PW = 38.0, 3.2, 4.0       # part width (x), side wall, panel
HS = 23.0                         # half height inside
HX = (-38.0, 0.0)
def stop_holder():
    y0 = W26 / 2; s0 = STOP_S; y1 = y0 + SW_DEPTH + PW; o = HS + TW
    m = box(*HX, y1 - PW, y1, s0 - o, s0 + o)
    for k in (1, -1):
        a, b = sorted((s0 + k * HS, s0 + k * o)); m += box(*HX, y0, y1, a, b)                         # side walls
        a, b = sorted((s0 + k * HS, s0 + k * (o + 18))); m += box(*HX, y0, y0 + 4.0, a, b)              # foot tabs on the 2x6 edge
        xc = sum(HX) / 2; sc = s0 + k * (o + 9.5); m -= rod_y(2.4, xc, sc, y0 - 1, y0 + 5) + rod_y(4.5, xc, sc, y0 + 2.0, y0 + 5)
        m -= box(xc - 5, xc + 5, y0 + 10, y0 + 13, s0 + k * o - 5, s0 + k * o + 5)                      # cable tie slot for the lead
    return m - rod_y(SW_HOLE / 2, sum(HX) / 2, s0, y1 - PW - 1, y1 + 1)
def foot_pad():
    """square pad under each corner of the foot board, one countersunk wood screw from below. Built centred, floor face at 0"""
    m = box(-FEET_SQ / 2, FEET_SQ / 2, -FEET_SQ / 2, FEET_SQ / 2, 0, FEET_T)
    return m - rod_z(2.4, 0, 0, -1, FEET_T + 1) - rod_z(5.0, 0, 0, -1, 4.0)
HOLDER = stop_holder()
FC = [(x, y) for x in (FOOT_X[0] + FEET_IN + FEET_SQ / 2, FOOT_X[1] - FEET_IN - FEET_SQ / 2) for y in (-1, 1)]
def pads():
    m = Manifold(); yo = FOOT / 2 - FEET_IN - FEET_SQ / 2
    for x, k in FC: m += foot_pad().translate([x, k * yo, S_FLOOR])
    return m
def stop_button():
    x = sum(HX) / 2; y1 = W26 / 2 + SW_DEPTH + PW
    return box(x - 15, x + 15, y1 - PW - 45, y1 - PW, STOP_S - 20, STOP_S + 20), rod_y(14.5, x, STOP_S, y1, y1 + 3) + rod_y(10, x, STOP_S, y1, y1 + 14) + rod_y(20, x, STOP_S, y1 + 14, y1 + 26)

# name, solid, how it is turned to the bed, quantity
PRINT = dict(stop_holder=("STOP button holder", HOLDER, lambda m: m.rotate([0, 90, 0]), 1, "On its side edge, hole axis level. No supports"),
             foot_pad=("Foot pad", foot_pad(), lambda m: m.rotate([180, 0, 0]), 4, "Flat, wood side down, countersink up. No supports"))
def print_pose(k):
    m = PRINT[k][2](PRINT[k][1]); b = m.bounding_box(); return m.translate([-b[0], -b[1], -b[2]])
