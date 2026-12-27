"""Bench test for rolling a 355 mL can off the elevator cart and onto the CP flat car. Version 2, open frame.

x = across the track (0 = track centre, elevator side negative), y = along the track, z = up (0 = top of rail), mm.
Car sizes confirmed 2026-12-17: 29.5 to 30 between the side rails; rail and deck heights about as estimated.
The can only touches two narrow runners, two pads and two saddles, so the rest is left open.
Run:  python make_unloading_test.py        writes stl/*.stl and prints the checks
Needs: numpy, trimesh, matplotlib, manifold3d
"""
import math, os
import numpy as np, trimesh
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath
from manifold3d import CrossSection, FillRule, Manifold, set_circular_segments
HERE = os.path.dirname(os.path.abspath(__file__)); set_circular_segments(96)

# ---- car and can ----
RAIL_IN, RAIL_H, DECK = 29.5, 3.5, 13.0               # between side rails, side rail height, deck above top of rail
CAR_W, CAR_L = 36.0, 187.0
CAN_R, CAN_L = 33.1, 123.0
# ---- layout, same as version 1 ----
SEAT = DECK + 3.0                                     # underside of the seated can
CZ = SEAT + CAN_R
TIP_X, TIP_Z = -21.5, SEAT + 5.0
RAMP = math.radians(8.0); TR = math.tan(RAMP)
HX, HR = -59.6, 4.0                                   # front edge of the floor: centre and radius
HZ = TIP_Z + (TIP_X + 59.0) * TR - HR * math.cos(RAMP)
FLOOR_L, FLOOR_T = 94.0, 4.0
WALL_X, FOAM = 36.0, 1.5                              # padded face, 3 mm from the seated can
SENSOR_X = CAN_R + 40.0
ANGLES = (5, 8, 12)
# ---- frame ----
TABLE = -4.0
YF, T = 36.0, 4.0                                     # side frames at y = +-36 (on the straight part of the can), 4 mm thick
BAR = 2.4                                             # height of the base bars
L_TRACK = 190.0
MARK = HX - 65.0                                      # front edge of the angle prop


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def prism(pts, y0, y1):
    """(x, z) outline extruded along y."""
    c = CrossSection([pts]); c = c if c.area() > 0 else CrossSection([pts[::-1]])
    return c.extrude(y1 - y0).transform([[1, 0, 0, 0], [0, 0, -1, y1], [0, 1, 0, 0]])


def rod(r, x, z, y0, y1):
    return Manifold.cylinder(y1 - y0, r).rotate((-90, 0, 0)).translate((x, y0, z))


both = lambda f: f(-1) + f(1)
BT = TABLE + BAR

# 1 frame: rails, two side frames (ramp runner on the left, bumper on the right), sensor post
FX, XE = WALL_X + FOAM, SENSOR_X + 4
z0 = TIP_Z + (TIP_X + 54.8) * TR
ramp = [(-66, TABLE), (TIP_X, TABLE), (TIP_X, TIP_Z), (-54.8, z0), (-54.8, HZ - 1.5), (HX, HZ - 1.5), (HX, HZ), (-66, HZ)]
hole = [(-61, BT + 0.4), (-26.5, BT + 0.4), (-26.5, TIP_Z - 20.5), (-43.75, TIP_Z - 3.2), (-61, TIP_Z - 20.5)]      # 45 degree roof, no support
bump = [(FX, TABLE), (XE, TABLE), (XE, BT), (FX + 6, CZ + 9), (FX, CZ + 9)]
bhole = [(FX + 5, BT + 0.4), (XE - 7, BT + 0.4), (FX + 5, CZ - 14)]
pad = [(FX, CZ - 13), (FX, CZ + 9), (FX + 3, CZ + 9), (FX + 3, CZ - 10)]


def side(s):
    y0, y1 = s * YF - T / 2, s * YF + T / 2
    m = prism(ramp, y0, y1) - prism(hole, y0 - 1, y1 + 1) + prism(bump, y0, y1) - prism(bhole, y0 - 1, y1 + 1)
    m += box(TIP_X - 2, FX + 2, s * YF - 4, s * YF + 4, TABLE, TABLE + 2)                                # under the rails
    p = CrossSection([[(-T / 2, CZ - 13), (T / 2, CZ - 13), (6, CZ - 9), (6, CZ + 9), (-6, CZ + 9), (-6, CZ - 9)]])
    m += p.extrude(3).transform([[0, 0, 1, FX], [1, 0, 0, s * YF], [0, 1, 0, 0]])                          # foam pad, tapered underneath
    return m


frame = both(side) + both(lambda s: box(*sorted((s * 8.25, s * 10.25)), -L_TRACK / 2, L_TRACK / 2, TABLE, 0))
for y in (-92, -64, 64, 92):
    frame += box(-10.25, 10.25, y - 3, y + 3, TABLE, TABLE + 2)
frame += box(-65.6, -60, -YF - 1, YF + 1, TABLE, BT) + box(XE - 6, XE - 0.4, -YF - 1, YF + 1, TABLE, BT)
frame += box(SENSOR_X - 2.4, SENSOR_X, -8.5, 8.5, TABLE, CZ + 10)                                         # sensor board goes on the back face
frame += prism([(SENSOR_X - 14, TABLE), (SENSOR_X - 2, TABLE), (SENSOR_X - 2, CZ - 10)], -1.2, 1.2)         # post rib, below the sensor's view
frame += box(SENSOR_X - 14, SENSOR_X, -8.5, 8.5, TABLE, BT)
frame -= box(SENSOR_X - 4, SENSOR_X + 1, -4, 4, CZ - 5, CZ + 5)
for s in (-1, 1):                                                                                       # screw holes for a scrap board
    for x in (-63, XE - 3):
        e = Manifold.cylinder(BAR, 5.5).translate((x, s * (YF + 6), TABLE)) + box(x - 2.3, x + 2.2, *sorted((s * (YF + 0.5), s * (YF + 6))), TABLE, BT)
        frame += e - Manifold.cylinder(BAR + 2, 2.1).translate((x, s * (YF + 6), TABLE - 1))

# 2 tilting floor: two runners and three cross bars
yr = YF + 4
floor = both(lambda s: box(HX - FLOOR_L - 3, HX, s * YF - 4, s * YF + 4, HZ, HZ + FLOOR_T))
floor += box(HX - 8, HX, -yr, yr, HZ, HZ + FLOOR_T) + (rod(HR, HX, HZ, -yr, yr) ^ box(HX - 5, HX + 5, -yr, yr, HZ, HZ + 9))
floor += box(MARK - 8, MARK + 3, -yr, yr, HZ, HZ + 3) + box(HX - FLOOR_L - 3, HX - FLOOR_L + 2, -yr, yr, HZ, HZ + 3)
floor += both(lambda s: box(HX - FLOOR_L - 3, HX - FLOOR_L, s * YF - 4, s * YF + 4, HZ, HZ + FLOOR_T + 9))
floor -= box(MARK - 0.5, MARK + 0.5, -yr - 1, yr + 1, HZ - 1, HZ + 0.6)


def tilt(m, deg):
    return m.translate((-HX, 0, -HZ)).rotate((0, deg, 0)).translate((HX, 0, HZ))


# 3 angle prop: open tube, three heights. 8 or 5 facing up is the tilt; standing on its open end is 12.
heights = [round(HZ - TABLE + (HX - MARK) * math.tan(math.radians(a)), 1) - 0.1 for a in ANGLES]
h5, h8, h12 = heights


def text(s, h, depth):
    q = [np.array(p) for p in TextPath((0, 0), s, size=h * 1.37, prop=FontProperties(family="Arial", weight="bold")).to_polygons(closed_only=True)]
    v = np.vstack(q); c = (v.min(0) + v.max(0)) / 2
    return CrossSection([(p - c).tolist() for p in q], FillRule.EvenOdd).extrude(depth)


WP = 1.7
prop = Manifold.cube((h5, h8, h12)) - Manifold.cube((h5 - 2 * WP, h8 - 2 * WP, h12 + 2)).translate((WP, WP, -1))
prop -= text("8", 11, 3).rotate((90, 0, 0)).translate((h5 / 2, 0.6, h12 / 2))
prop -= text("5", 11, 3).rotate((90, 0, 90)).translate((h5 - 0.6, h8 / 2, h12 / 2))

# 4 saddle: two triangles joined by a thin strip, between the car's side rails
hw = RAIL_IN / 2 - 0.4
xs = np.linspace(-17, 17, 69); arc = lambda x: SEAT + CAN_R + 0.2 - math.sqrt((CAN_R + 0.2) ** 2 - x * x)
over = DECK + RAIL_H + 0.6
top = [(x, min(arc(x), DECK + 1.6) if abs(x) < 4 else arc(x)) for x in xs]
sad = prism([(-17, over), (-hw, over), (-hw, DECK), (hw, DECK), (hw, over), (17, over)] + top[::-1], -5, 5)

can = rod(CAN_R, 0, CZ, -CAN_L / 2, CAN_L / 2)
car = box(-CAR_W / 2, CAR_W / 2, -CAR_L / 2, CAR_L / 2, DECK - 3, DECK)
for s in (-1, 1):
    car += box(*sorted((s * RAIL_IN / 2, s * (RAIL_IN / 2 + 1))), -78, 78, DECK, DECK + RAIL_H)
    for y in (-70, 70): car += box(*sorted((s * 8.4, s * 9.9)), y - 14, y + 14, 0.02, DECK - 2)
parts = dict(frame=frame, tilting_floor=floor, angle_prop=prop, saddle=sad)


def placed(i=1):
    """All parts where they sit in use, floor tilted to ANGLES[i]."""
    p = [prop.rotate((0, -90, 0)), prop.rotate((90, 0, 0)), prop][i]
    b = p.bounding_box(); p = p.translate((MARK - b[3], -(b[1] + b[4]) / 2, TABLE - b[2]))
    return dict(frame=frame, tilting_floor=tilt(floor, ANGLES[i]), angle_prop=p,
                saddle_a=sad.translate((0, YF, 0)), saddle_b=sad.translate((0, -YF, 0)))


def tm(m):
    g = m.to_mesh(); t = trimesh.Trimesh(np.round(np.array(g.vert_properties)[:, :3], 4), np.array(g.tri_verts)); t.merge_vertices(); t.update_faces(t.nondegenerate_faces()); return t


if __name__ == "__main__":
    print("angle prop %s mm gives %s deg" % (heights, ANGLES))
    for i, a in enumerate(ANGLES):
        p = placed(i); n = list(p); b = p["angle_prop"].bounding_box()
        c = [(a1, b1, round((p[a1] ^ p[b1]).volume(), 1)) for k, a1 in enumerate(n) for b1 in n[k + 1:] if (p[a1] ^ p[b1]).volume() > 0.5]
        print("tilt %2d: prop stands %.1f tall, gap to floor %.2f, overlaps (mm3): %s" % (a, b[5] - b[2], p["angle_prop"].min_gap(p["tilting_floor"], 20), c or "none"))
    p = placed(1)
    for k, m in p.items():
        print("  %-14s to can %5.1f mm, to car %5.1f mm" % (k, m.min_gap(can, 60), m.min_gap(car, 60)))
    print("  can pressed into saddle %.1f mm3 (want 0), can to car %.1f mm" % ((can ^ sad).volume(), can.min_gap(car, 60)))
    sw = rod(CAN_R, 0, CZ, -300, 300) + box(-CAR_W / 2, CAR_W / 2, -300, 300, DECK - 5, DECK + RAIL_H)
    print("  train pulling out: %.1f mm clear of the frame" % min(frame.min_gap(sw, 60), 60))
    cone = Manifold.cylinder(40, 1, 1 + 40 * math.tan(math.radians(12.5))).rotate((0, -90, 0)).translate((SENSOR_X - 2.5, 0, CZ))
    print("  frame inside the sensor's 25 degree view: %.1f mm3 (want 0)" % (cone ^ frame).volume())
    os.makedirs(os.path.join(HERE, "stl"), exist_ok=True); tot = 0
    for k, m in parts.items():
        if k == "saddle": m = m.rotate((90, 0, 0))
        b = m.bounding_box(); m = m.translate((-b[0], -b[1], -b[2])); t = tm(m); v = m.volume() / 1000; tot += v * (2 if k == "saddle" else 1)
        t.export(os.path.join(HERE, "stl", k + ".stl"))
        print("  print %-14s %s mm, %.1f cm3, watertight %s, pieces %d" % (k, np.round(t.extents, 1), v, t.is_watertight, len(m.decompose())))
    print("total %.0f cm3 (version 1 was 436)" % tot)
