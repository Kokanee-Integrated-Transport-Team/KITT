"""Bench test for rolling a 355 mL can off the elevator cart and onto the CP flat car. Separate from the elevator.

x = across the track (0 = track centre, elevator side negative), y = along the track, z = up (0 = top of rail), mm.
Car sizes confirmed 2026-12-17: 29.5 to 30 between the side rails; rail height and deck height about as estimated.
Run:  python make_unloading_test.py        writes stl/*.stl and prints the checks
Needs: numpy, trimesh, manifold3d
"""
import math, os
import numpy as np, trimesh
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath
from manifold3d import CrossSection, FillRule, Manifold, set_circular_segments
HERE = os.path.dirname(os.path.abspath(__file__)); set_circular_segments(96)

# ---- car ----
RAIL_IN = 29.5        # between the inner faces of the car's side rails
RAIL_H = 3.5          # side rail height above the deck
DECK = 13.0           # deck above top of rail
CAR_W, CAR_L = 36.0, 187.0
# ---- can ----
CAN_R, CAN_L = 33.1, 123.0
# ---- layout ----
LIFT = 3.0            # can underside above the deck
SEAT = DECK + LIFT
TIP_X, TIP_Z = -21.5, SEAT + 5.0
RAMP = math.radians(8.0); TR = math.tan(RAMP)
HX, HR = -59.6, 4.0                                   # floor hinge bead: centre and radius
HZ = TIP_Z + (TIP_X + 59.0) * TR - HR * math.cos(RAMP)
FLOOR_W, FLOOR_L, FLOOR_T = 134.0, 94.0, 4.0
W = 144.0                                             # ramp and floor width outside
TABLE = -7.0                                          # rails stand on a 3 mm plate
WALL_X, FOAM = 36.0, 1.5                              # padded face, 3 mm from the seated can
SENSOR_X = WALL_X - 3 + 40.0                          # sensor face, 40 mm from the seated can
ANGLES = (5, 8, 12)
TAB_Y = (-45.0, 45.0)


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def prism(pts, y0, y1):
    """(x, z) outline extruded along y."""
    c = CrossSection([pts]); c = c if c.area() > 0 else CrossSection([pts[::-1]])
    return c.extrude(y1 - y0).transform([[1, 0, 0, 0], [0, 0, -1, y1], [0, 1, 0, 0]])


def rod(r, x, z, y0, y1):
    return Manifold.cylinder(y1 - y0, r).rotate((-90, 0, 0)).translate((x, y0, z))


def tabs(sx, reach, gap=0.0, h=3.0):
    out = Manifold()
    for y in TAB_Y:
        out += box(*sorted((sx * 19.5, sx * (reach - 8))), y - 5 - gap, y + 5 + gap, TABLE - (1 if gap else 0), TABLE + h)
        out += box(*sorted((sx * (reach - 9 - gap), sx * (reach + gap))), y - 9 - gap, y + 9 + gap, TABLE - (1 if gap else 0), TABLE + h)
    return out


# 1 track plate with two printed rails at HO gauge (16.5 mm between inner faces)
plate = box(-20, 20, -122, 122, TABLE, TABLE + 3) + tabs(-1, 36) + tabs(1, 54)
for s in (-1, 1):
    plate += box(*sorted((s * 8.25, s * 10.05)), -122, 122, TABLE + 2.9, 0)

# 2 ramp block: hinge ledge, 8 degree ramp, side guides that centre the can
z0 = TIP_Z + (TIP_X + 54.8) * TR
ramp = prism([(-66, TABLE), (TIP_X, TABLE), (TIP_X, TIP_Z), (-54.8, z0), (-54.8, HZ - 1.5), (HX, HZ - 1.5), (HX, HZ), (-66, HZ)], -W / 2, W / 2)
for s in (-1, 1):
    g = CrossSection([[(-54.8, 67.0), (TIP_X, 63.0), (TIP_X, 72.0), (-54.8, 72.0)]])
    g = g if g.area() > 0 else CrossSection([[(-54.8, 72.0), (TIP_X, 72.0), (TIP_X, 63.0), (-54.8, 67.0)]])
    g = g.extrude(z0 + 12 - (TIP_Z - 4)).translate((0, 0, TIP_Z - 4))
    ramp += g if s > 0 else g.mirror((0, 1, 0))
ramp -= rod(CAN_R + 2.0, 0, SEAT + CAN_R, -W, W)          # keeps the guides clear of the can as the train pulls out
ramp -= tabs(-1, 36, gap=0.3, h=3.4)

# 3 tilting floor (stands in for the cart floor), flat underneath, front edge rounded on top. Groove marks the block position
fl = box(HX - FLOOR_L, HX, -W / 2, W / 2, HZ, HZ + FLOOR_T) + (rod(HR, HX, HZ, -W / 2, W / 2) ^ box(HX - 5, HX + 5, -W, W, HZ, HZ + 9))
MARK = HX - 65.0
fl -= box(MARK - 0.5, MARK + 0.5, -W, W, HZ - 1, HZ + 0.6)
fl += box(HX - FLOOR_L - 4, HX - FLOOR_L, -W / 2, W / 2, HZ, HZ + FLOOR_T + 10)
for s in (-1, 1):
    fl += box(HX - FLOOR_L - 4, HX - 5, *sorted((s * FLOOR_W / 2, s * W / 2)), HZ, HZ + FLOOR_T + 12)


def tilt(m, deg):
    return m.translate((-HX, 0, -HZ)).rotate((0, deg, 0)).translate((HX, 0, HZ))


# 4 angle block: one block, three heights. Its front edge stands on the groove line under the floor.
heights = []
for a in ANGLES:                                       # lowest point of the floor underside over the block
    t = math.radians(a); heights.append(round(HZ - TABLE + (HX - MARK) * math.tan(t), 1) - 0.1)

# 5 saddle: two triangles joined by a thin strip, sits between the car's side rails
hw = RAIL_IN / 2 - 0.4
xs = np.linspace(-17, 17, 69); arc = lambda x: SEAT + CAN_R + 0.2 - math.sqrt((CAN_R + 0.2) ** 2 - x * x)
over = DECK + RAIL_H + 0.6
top = [(x, arc(x) - (0.5 if abs(x) < 6 else 0)) for x in xs]
sad = prism([(-17, over), (-hw, over), (-hw, DECK), (hw, DECK), (hw, over), (17, over)] + top[::-1], -6, 6)

# 6 catch wall with the sensor tunnel
FX = WALL_X + FOAM; CZ = SEAT + CAN_R; BACK = SENSOR_X - 2
wall = box(FX, FX + 3.5, -55, 55, TABLE, CZ + 28) + box(FX, BACK, -55, 55, TABLE, TABLE + 6)
for y in (-55, 51):
    wall += prism([(FX, TABLE), (BACK, TABLE), (BACK, TABLE + 12), (FX + 3.5, CZ + 28), (FX, CZ + 28)], y, y + 4)


def taper(a, b, x0, x1):
    return CrossSection.square((a, a), True).extrude(x1 - x0, scale_top=(b / a, b / a)).transform([[0, 0, 1, x0], [0, 1, 0, 0], [-1, 0, 0, CZ]])


wall += taper(31, 19, FX, BACK + 2) + box(BACK - 1, BACK + 2, -16, 16, CZ - 12, CZ + 12)
wall -= taper(25, 13, FX - 0.1, BACK)
wall -= box(BACK - 1, BACK + 3, -4, 4, CZ - 5, CZ + 5)                      # the 13 x 18 mm sensor board stands upright over this window
wall -= tabs(1, 54, gap=0.3, h=3.4)

can = rod(CAN_R, 0, CZ, -CAN_L / 2, CAN_L / 2)
car = box(-CAR_W / 2, CAR_W / 2, -CAR_L / 2, CAR_L / 2, DECK - 3, DECK)
for s in (-1, 1):
    car += box(*sorted((s * RAIL_IN / 2, s * (RAIL_IN / 2 + 1))), -78, 78, DECK, DECK + RAIL_H)
    for y in (-70, 70): car += box(*sorted((s * 8.4, s * 9.9)), y - 14, y + 14, 0.02, DECK - 2)
parts = dict(track_plate=plate, ramp_block=ramp, tilting_floor=fl, catch_wall=wall, saddle=sad)
h5, h8, h12 = heights


def placed(i=1):
    """All parts where they sit in use, floor tilted to ANGLES[i]."""
    o = [k for k in range(3) if k != i]
    b = box(MARK - heights[o[0]], MARK, -heights[o[1]] / 2, heights[o[1]] / 2, TABLE, TABLE + heights[i])
    return dict(track_plate=plate, ramp_block=ramp, tilting_floor=tilt(fl, ANGLES[i]), angle_block=b, catch_wall=wall,
                saddle_a=sad.translate((0, 38, 0)), saddle_b=sad.translate((0, -38, 0)))


def text(s, h=13.0, depth=0.8):
    q = [np.array(p) for p in TextPath((0, 0), s, size=h * 1.37, prop=FontProperties(family="Arial", weight="bold")).to_polygons(closed_only=True)]
    v = np.vstack(q); c = (v.min(0) + v.max(0)) / 2
    return CrossSection([(p - c).tolist() for p in q], FillRule.EvenOdd).extrude(depth + 1)


def angle_block():
    """The number on the top face is the tilt in degrees."""
    b = Manifold.cube((h5, h8, h12))
    b -= text("12").translate((h5 / 2, h8 / 2, h12 - 0.8))
    b -= text("8").rotate((90, 0, 0)).translate((h5 / 2, 0.8, h12 / 2))
    b -= text("5").rotate((90, 0, 90)).translate((h5 - 0.8, h8 / 2, h12 / 2))
    return b


def tm(m):
    g = m.to_mesh(); t = trimesh.Trimesh(np.round(np.array(g.vert_properties)[:, :3], 4), np.array(g.tri_verts)); t.merge_vertices(); t.update_faces(t.nondegenerate_faces()); return t


if __name__ == "__main__":
    print("angle block %s mm gives %s deg" % (heights, ANGLES))
    for i, a in enumerate(ANGLES):
        p = placed(i); n = list(p)
        c = [(a1, b1, round((p[a1] ^ p[b1]).volume(), 1)) for k, a1 in enumerate(n) for b1 in n[k + 1:] if (p[a1] ^ p[b1]).volume() > 0.5]
        print("tilt %d: overlaps between parts (mm3):" % a, c or "none")
    p = placed(1)
    for k, m in p.items():
        print("  %-14s to can %5.1f mm, to car %5.1f mm" % (k, m.min_gap(can, 60), m.min_gap(car, 60)))
    print("  can pressed into saddle %.1f mm3 (want 0)" % (can ^ sad).volume())
    print("  can to car rails/deck %.1f mm" % can.min_gap(car, 60))
    # the train pulls out along y: sweep the can and the car the full length
    sw = rod(CAN_R, 0, CZ, -300, 300) + box(-CAR_W / 2, CAR_W / 2, -300, 300, DECK - 5, DECK + RAIL_H)
    print("pulling out: ramp %.1f mm clear, wall with foam %.1f mm clear" % (ramp.min_gap(sw, 60), wall.min_gap(sw, 60) - FOAM))
    d = lambda x: SENSOR_X - x - CAN_R
    print("sensor to can: seated %.0f mm, stuck on the ramp tip %.0f mm" % (d(0), d(TIP_X)))
    os.makedirs(os.path.join(HERE, "stl"), exist_ok=True)
    parts["angle_block"] = angle_block()
    flat = dict(catch_wall=lambda m: m.rotate((0, -90, 0)), saddle=lambda m: m.rotate((90, 0, 0)))
    for k, m in parts.items():
        m = flat.get(k, lambda q: q)(m); b = m.bounding_box(); m = m.translate((-b[0], -b[1], -b[2])); t = tm(m)
        t.export(os.path.join(HERE, "stl", k + ".stl"))
        print("  print %-14s %s mm, %.0f cm3 solid, watertight %s, pieces %d" % (k, np.round(t.extents, 1), m.volume() / 1000, t.is_watertight, len(m.decompose())))
