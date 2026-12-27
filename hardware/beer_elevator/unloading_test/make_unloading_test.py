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
SEAT = DECK + 1.0                                     # underside of the seated can, 1 mm above the deck (low centre of gravity)
CZ = SEAT + CAN_R
TIP_X, TIP_Z = -21.5, SEAT + 5.0
RAMP = math.radians(8.0); TR = math.tan(RAMP)
HX, HR = -59.6, 4.0                                   # front edge of the floor: centre and radius
HZ = TIP_Z + (TIP_X + 59.0) * TR - HR * math.cos(RAMP)
FLOOR_L, FLOOR_T = 94.0, 4.0
WALL_X, FOAM = 36.0, 1.5                              # padded face, 3 mm from the seated can
ANGLES = (5, 8, 12)
# ---- frame ----
TRACK_H = 4.0                                         # Peco code 100 flex on the table: rail 2.54 + sleeper (not published, estimate). Shims for more
TABLE = -TRACK_H
YF, T = 36.0, 4.0                                     # side frames at y = +-36 (on the straight part of the can), 4 mm thick
BAR = 2.4                                             # height of the base bars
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

# 1 two stands, nothing under the track (2026-12-17): ramp stand on the elevator side, bumper stand on the far side
FX = WALL_X + FOAM
XE = FX + 30.0
z0 = TIP_Z + (TIP_X + 54.8) * TR
ramp = [(-66, TABLE), (TIP_X, TABLE), (TIP_X, TIP_Z), (-54.8, z0), (-54.8, HZ - 1.5), (HX, HZ - 1.5), (HX, HZ), (-66, HZ)]
hole = [(-61, BT + 0.4), (-26.5, BT + 0.4), (-26.5, TIP_Z - 20.5), (-43.75, TIP_Z - 3.2), (-61, TIP_Z - 20.5)]      # 45 degree roof, no support
bump = [(FX, TABLE), (XE, TABLE), (XE, BT), (FX + 6, CZ + 9), (FX, CZ + 9)]
bhole = [(FX + 5, BT + 0.4), (XE - 7, BT + 0.4), (FX + 5, CZ - 14)]
pad = [(FX, CZ - 13), (FX, CZ + 9), (FX + 3, CZ + 9), (FX + 3, CZ - 10)]


def side(s):
    y0, y1 = s * YF - T / 2, s * YF + T / 2
    m = prism(ramp, y0, y1) - prism(hole, y0 - 1, y1 + 1) + prism(bump, y0, y1) - prism(bhole, y0 - 1, y1 + 1)
    p = CrossSection([[(-T / 2, CZ - 13), (T / 2, CZ - 13), (6, CZ - 9), (6, CZ + 9), (-6, CZ + 9), (-6, CZ - 9)]])
    m += p.extrude(3).transform([[0, 0, 1, FX], [1, 0, 0, s * YF], [0, 1, 0, 0]])                          # foam pad, tapered underneath
    return m


frame = both(side)
frame += box(-65.6, -60, -YF - 1, YF + 1, TABLE, BT) + box(-29, -24, -YF, YF, TABLE, BT)                 # ramp stand cross bars
frame += box(FX, FX + 5, -YF, YF, TABLE, BT) + box(XE - 6, XE - 0.4, -YF - 1, YF + 1, TABLE, BT)         # bumper stand cross bars, put weight here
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

# 4 triangle strips: run along the car inside its side rails, one each side
hw = RAIL_IN / 2 - 0.4
STRIP_IN, STRIP_L = 7.0, 100.0                       # 100 long (was 80)
arc = lambda x: SEAT + CAN_R + 0.2 - math.sqrt((CAN_R + 0.2) ** 2 - x * x)
xs = np.linspace(STRIP_IN, hw, 30)
sad = prism([(STRIP_IN, DECK), (hw, DECK)] + [(x, arc(x)) for x in xs[::-1]], -STRIP_L / 2, STRIP_L / 2)
sads = sad + sad.mirror((1, 0, 0))

can = rod(CAN_R, 0, CZ, -CAN_L / 2, CAN_L / 2)
car = box(-CAR_W / 2, CAR_W / 2, -CAR_L / 2, CAR_L / 2, DECK - 3, DECK)
for s in (-1, 1):
    car += box(*sorted((s * RAIL_IN / 2, s * (RAIL_IN / 2 + 1))), -78, 78, DECK, DECK + RAIL_H)
    for y in (-70, 70): car += box(*sorted((s * 8.4, s * 9.9)), y - 14, y + 14, 0.02, DECK - 2)
track = both(lambda s: box(*sorted((s * 8.25, s * 9.25)), -110, 110, TABLE + 1.5, 0))                     # your track, drawn only
for y in range(-105, 106, 10): track += box(-14.8, 14.8, y - 1.3, y + 1.3, TABLE, TABLE + 1.5)
ramp_stand = frame ^ box(-80, -10, -80, 80, -20, 120); bumper_stand = frame ^ box(10, 120, -80, 80, -20, 120)
parts = dict(ramp_stand=ramp_stand, bumper_stand=bumper_stand, tilting_floor=floor, angle_prop=prop, triangle_strip=sad, shim=box(0, 10, 0, 50, 0, 2.5))


def placed(i=1):
    """All parts where they sit in use, floor tilted to ANGLES[i]."""
    p = [prop.rotate((0, -90, 0)), prop.rotate((90, 0, 0)), prop][i]
    b = p.bounding_box(); p = p.translate((MARK - b[3], -(b[1] + b[4]) / 2, TABLE - b[2]))
    return dict(frame=frame, tilting_floor=tilt(floor, ANGLES[i]), angle_prop=p,
                saddles=sads)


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
    print("  can pressed into strips %.1f mm3 (want 0), can to car %.1f mm" % ((can ^ sads).volume(), can.min_gap(car, 60)))
    sw = rod(CAN_R, 0, CZ, -300, 300) + box(-CAR_W / 2, CAR_W / 2, -300, 300, DECK - 5, DECK + RAIL_H)
    print("  train pulling out: %.1f mm clear of the stands" % min(frame.min_gap(sw, 60), 60))
    print("  stands to your track: %.1f mm (want > 0)" % frame.min_gap(track, 30))
    os.makedirs(os.path.join(HERE, "stl"), exist_ok=True); tot = 0
    for k, m in parts.items():
        b = m.bounding_box(); m = m.translate((-b[0], -b[1], -b[2])); t = tm(m); v = m.volume() / 1000; tot += v * dict(triangle_strip=2, shim=4).get(k, 1)
        t.export(os.path.join(HERE, "stl", k + ".stl"))
        print("  print %-14s %s mm, %.1f cm3, watertight %s, pieces %d" % (k, np.round(t.extents, 1), v, t.is_watertight, len(m.decompose())))
    print("total %.0f cm3 (version 1 was 436, version 2 51, version 3 46)" % tot)
