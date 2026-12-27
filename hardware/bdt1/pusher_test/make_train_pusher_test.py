"""Train pusher bench test: geometry, numbers, checks, STL, 3MF and slice.

A NEMA 17 with a printed pinion drives a printed rack sled that pushes a 355 mL can sideways off the HO flat car,
over a fixed lip and onto a 5 degree ramp with a catch stop. Nothing here has been printed or tested.

x = across the track (0 = track centre, pusher on +x, ramp and wall on -x), y = along the track,
z = up (0 = top of rail), mm. The table is at z = -4 (track height on the table is an estimate from unloading_test).
Car, can, triangle strip, switch and motor sizes are taken from unloading_test/make_unloading_test.py and
fridge_unloader/make_fridge_unloader.py. Values marked EST are estimates.

Run:  py make_train_pusher_test.py            checks, STL, 3MF, slice
      py make_train_pusher_test.py nofile     checks and STL only
Needs: numpy, trimesh, manifold3d, and the Bambu presets in ../../order_station/bambu (read only).
"""
import sys, os, io, json, math, re, subprocess, uuid, zipfile
sys.dont_write_bytecode = True
import numpy as np, trimesh
from manifold3d import CrossSection, Manifold, set_circular_segments

HERE = os.path.dirname(os.path.abspath(__file__)); set_circular_segments(64)
ROOT = os.path.dirname(os.path.dirname(HERE))
OSB = os.path.join(ROOT, "order_station", "bambu")
G = 9.81

# ---------------- from the files ----------------
CAN_R, CAN_L, CAN_M = 33.1, 123.0, 0.39            # 355 mL can; mass EST
RAIL_IN, RAIL_H, DECK = 29.5, 3.5, 13.0            # car: between side rails, side rail height, deck above rail top
CAR_W, CAR_L = 36.0, 187.0
SEAT = DECK + 1.0                                  # underside of the seated can
CZ = SEAT + CAN_R                                  # 47.1
STRIP_IN, STRIP_L = 7.0, 100.0                     # printed triangle strips (unloading_test)
STRIP_OUT = RAIL_IN / 2 - 0.4                      # 14.35
TABLE = -4.0                                       # EST: Peco code 100 track on the table
GAUGE_HALF = 8.25
OUT_W, OUT_H = 45.0, 80.0                          # train clearance outline, EST (pusher_basket concept). Not an NMRA figure.
M_CAR = 0.10                                       # kg EST (pusher_basket concept)
NEMA, NEMA_HOLES, PILOT_D, SHAFT_L = 42.3, 31.0, 22.0, 24.0
T_HOLD = 0.59                                      # N.m
SW_L, SW_H, SW_T, SW_HOLE_SP, SW_TOP = 19.8, 10.2, 6.4, 9.5, 7.3     # KW11 / SS-5GL size, EST
SW_FREE, SW_OP, SW_LIMIT, SW_PRESS = 11.5, 8.8, 7.2, 8.0             # lever tip above the hole line, EST
MU = 0.3                                           # friction EST
FLANGE = 0.64                                      # mm, HO wheel flange depth EST (RP-25 type wheel, not measured)

# ---------------- design choices ----------------
BAR = 2.4                                          # base bar height
FACE_HOME = 45.0                                   # push face at HOME
STROKE = 50.0                                      # HOME to EXTENDED
OVER = 2.0                                         # travel past EXTENDED before the hard stop
BAR_Z = (20.0, 32.0)                               # push bar and sled
BAR_HY = 76.0
CONTACT_Z = 30.5                                   # corner of the push face that touches the can
FING_Y = (66.0, 76.0)                              # hold-down fingers, beyond the can ends, over the car side rails
FING_Z = DECK + RAIL_H + 0.4                       # finger underside, 0.4 above the side rail
FING_LEAD = 19.5                                   # finger tip ahead of the push face
RAIL_Y = (16.0, 22.0)                              # sled rails
RAIL_END = 172.0                                   # rear end of the sled at HOME
MOD, TEETH, PA = 1.5, 18, 20.0                     # rack and pinion
RP = MOD * TEETH / 2                               # 13.5 pitch radius
PITCH = math.pi * MOD
XP = 86.0                                          # pinion and motor axis
PLATE_Z = (34.0, 39.0)                             # motor plate; motor face on top
POST_X = ((60.0, 68.0), (104.0, 112.0))
POST_Y = (22.3, 31.0)
KEEP_GAP = 0.2                                     # keeper pad above the sled rail
X_FIXED = 38.0                                     # nothing fixed on the pusher side is closer to the track than this
LIP_FACE, LIP_X, LIP_Z = -24.5, -26.0, DECK + 4.25  # ramp lip: face, top, height (same height as the strip top)
RAMP_DEG = 5.0
STOP_X = -118.0
PLATE_Y = 36.0                                     # ramp side plates at y = +-36
FENCE_Y = (63.5, 66.0)
V_PUSH, V_BACK = 20.0, 40.0                        # mm/s
MICRO = 16

TR = math.tan(math.radians(RAMP_DEG))
ramp_z = lambda x: LIP_Z - (LIP_X - x) * TR
strip_z = lambda x: SEAT + CAN_R + 0.2 - math.sqrt((CAN_R + 0.2) ** 2 - x * x)     # top of a triangle strip
STRIP_TOP = strip_z(STRIP_OUT)                     # 17.25


# ---------------- solid helpers (same style as unloading_test and fridge_unloader) ----------------
def box(x0, x1, y0, y1, z0, z1):
    x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); z0, z1 = sorted((z0, z1))
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def prism(pts, y0, y1):
    """(x, z) outline extruded along y."""
    y0, y1 = sorted((y0, y1))
    c = CrossSection([[tuple(map(float, p)) for p in pts]]); c = c if c.area() > 0 else CrossSection([[tuple(map(float, p)) for p in pts[::-1]]])
    return c.extrude(y1 - y0).transform([[1, 0, 0, 0], [0, 0, -1, y1], [0, 1, 0, 0]])


def prism_z(pts, z0, z1):
    """(x, y) outline extruded along z."""
    c = CrossSection([[tuple(map(float, p)) for p in pts]]); c = c if c.area() > 0 else CrossSection([[tuple(map(float, p)) for p in pts[::-1]]])
    return c.extrude(z1 - z0).translate((0, 0, z0))


def rod_y(r, x, z, y0, y1):
    return Manifold.cylinder(abs(y1 - y0), r).rotate((-90, 0, 0)).translate((x, min(y0, y1), z))


def rod_z(r, x, y, z0, z1):
    return Manifold.cylinder(z1 - z0, r).translate((x, y, z0))


def union(ms):
    out = Manifold()
    for m in ms: out += m
    return out


both = lambda f: f(-1) + f(1)


def ear(x, y):
    return Manifold.cylinder(BAR, 5.5).translate((x, y, TABLE)) - Manifold.cylinder(BAR + 2, 2.1).translate((x, y, TABLE - 1))


def tri_window(x0, x1, zb, y0, y1):
    """Triangular window with 45 degree sides (prints without support)."""
    h = (x1 - x0) / 2
    return prism([(x0, zb), (x1, zb), ((x0 + x1) / 2, zb + h)], y0, y1)


# ---------------- things that are not printed ----------------
can_at = lambda x, z: rod_y(CAN_R, x, z, -CAN_L / 2, CAN_L / 2)
hw = STRIP_OUT
_xs = np.linspace(STRIP_IN, hw, 30)
_strip = prism([(STRIP_IN, DECK), (hw, DECK)] + [(x, strip_z(x)) for x in _xs[::-1]], -STRIP_L / 2, STRIP_L / 2)
STRIPS = _strip + _strip.mirror((1, 0, 0))
CAR = box(-CAR_W / 2, CAR_W / 2, -CAR_L / 2, CAR_L / 2, DECK - 3, DECK)
for s in (-1, 1):
    CAR += box(s * RAIL_IN / 2, s * (RAIL_IN / 2 + 1), -78, 78, DECK, DECK + RAIL_H)
    for y in (-70, 70): CAR += box(s * 8.4, s * 9.9, y - 14, y + 14, 0.02, DECK - 2)
TRACK = both(lambda s: box(s * 8.25, s * 9.25, -125, 125, TABLE + 1.5, 0))
for y in range(-120, 121, 10): TRACK += box(-14.8, 14.8, y - 1.3, y + 1.3, TABLE, TABLE + 1.5)
OUTLINE = box(-OUT_W / 2, OUT_W / 2, -300, 300, 0, OUT_H)
CAN_SWEEP = rod_y(CAN_R, 0, CZ, -300, 300) + box(-CAR_W / 2, CAR_W / 2, -300, 300, DECK - 3, DECK + RAIL_H + 0.75)
MOTOR = box(XP - NEMA / 2, XP + NEMA / 2, -NEMA / 2, NEMA / 2, PLATE_Z[1], PLATE_Z[1] + 40) + rod_z(PILOT_D / 2, XP, 0, PLATE_Z[1] - 2, PLATE_Z[1]) \
    + rod_z(2.5, XP, 0, PLATE_Z[1] - SHAFT_L, PLATE_Z[1])
ZH = BAR_Z[0] - SW_PRESS                           # switch hole line under the sled tab
SW_Y = (33.6, 40.0)
SW_X = {"HOME": (150.7, 170.5), "EXTENDED": (115.5, 135.3)}       # switch bodies
SW_TIP = {"HOME": 168.0, "EXTENDED": 118.0}                       # lever tips
SWITCHES = {k: box(a, b, SW_Y[0], SW_Y[1], ZH - (SW_H - SW_TOP), ZH + SW_TOP) for k, (a, b) in SW_X.items()}
REST_X = STOP_X + CAN_R                            # can centre at rest against the stop
ZH3 = ramp_z(REST_X) - SW_PRESS                    # ramp end switch hole line: the can holds the lever at the pressed height
SW3_X = (-88.0, -68.2)
SWITCHES["RAMP END"] = box(SW3_X[0], SW3_X[1], -3.2, 3.2, ZH3 - (SW_H - SW_TOP), ZH3 + SW_TOP)


# ---------------- rack and pinion ----------------
def pinion_outline(backlash=0.1):
    rb, ra, rf = RP * math.cos(math.radians(PA)), RP + MOD, RP - 1.25 * MOD
    inv = lambda a: math.tan(a) - a
    s = PITCH / 2 - backlash
    half = lambda r: s / (2 * RP) + inv(math.radians(PA)) - inv(math.acos(min(rb / r, 1.0)))
    rs = np.linspace(rb, ra, 10); pts = []
    for k in range(TEETH):
        c = 2 * math.pi * k / TEETH
        flank = [(rf, half(rb))] + [(r, half(r)) for r in rs]
        for r, h in flank: pts.append((r * math.cos(c - h), r * math.sin(c - h)))
        for r, h in flank[::-1]: pts.append((r * math.cos(c + h), r * math.sin(c + h)))
    return pts


RACK_X = (76.0, 151.0)                             # toothed length at HOME
RACK_PITCH_Y = -RP


def rack_teeth(backlash=0.1):
    """Teeth point to +y. A tooth space is centred on the pinion axis when the sled is at HOME."""
    out = Manifold(); s = PITCH / 2 - backlash; t20 = math.tan(math.radians(PA))
    k0 = math.ceil((RACK_X[0] - XP) / PITCH - 0.5); x = XP + (k0 + 0.5) * PITCH
    while x <= RACK_X[1]:
        a, b = s / 2 + 1.25 * MOD * t20, s / 2 - MOD * t20      # half width at the root and at the tip
        out += prism_z([(x - a - 0.1, RACK_PITCH_Y - 1.25 * MOD - 0.3), (x - a, RACK_PITCH_Y - 1.25 * MOD), (x - b, RACK_PITCH_Y + MOD),
                        (x + b, RACK_PITCH_Y + MOD), (x + a, RACK_PITCH_Y - 1.25 * MOD), (x + a + 0.1, RACK_PITCH_Y - 1.25 * MOD - 0.3)], *BAR_Z)
        x += PITCH
    return out


def pinion(travel=0.0):
    """Pinion on the shaft. A tooth points at the rack (-y) at HOME; it turns as the sled moves `travel` toward the track."""
    g = prism_z(pinion_outline(), 20.5, 31.5).rotate((0, 0, -90.0 + 180.0 / TEETH * 0))
    hub = rod_z(9.0, 0, 0, 12.5, 20.5)
    m = g + hub
    bore = rod_z(2.6, 0, 0, 10, 33) ^ box(-3, 2.1, -3, 3, 10, 33)                  # D bore, flat toward +x
    m -= bore
    m -= box(4.0, 6.6, -2.85, 2.85, 12.5, 20.5)                                    # M3 nut slot, open to the hub end
    m -= Manifold.cylinder(9, 1.6).rotate((0, 90, 0)).translate((1.5, 0, 17.0))    # M3x6 set screw onto the flat
    return m.rotate((0, 0, -math.degrees(travel / RP))).translate((XP, 0, 0))


# ---------------- printed parts ----------------
def make_sled():
    f = FACE_HOME
    m = box(f, f + 3.6, -BAR_HY, BAR_HY, *BAR_Z) + box(f + 9, f + 12, -BAR_HY, BAR_HY, 24, 32)
    for y in (-45, 0, 45): m += box(f, f + 12, y - 1.2, y + 1.2, 24, 32)
    tip = f - FING_LEAD
    fing = [(tip + 1, FING_Z), (f + 12, FING_Z), (f + 12, 32), (tip + 12.5, 32), (tip, FING_Z + 2.5), (tip, FING_Z + 1)]
    m += both(lambda s: prism(fing, s * FING_Y[0], s * FING_Y[1]))
    m += box(f, RAIL_END, RAIL_Y[0], RAIL_Y[1], *BAR_Z)                                                       # plain rail
    m += box(f, RAIL_END, -RAIL_Y[1], RACK_PITCH_Y - 1.25 * MOD, *BAR_Z) + rack_teeth()                       # rack rail
    m += box(RAIL_END - 4, RAIL_END, -RAIL_Y[1], RAIL_Y[1], 24, 32)                                           # rear cross bar
    t0 = RAIL_END - 8
    m += prism([(t0, 22), (t0 + 2, 20), (RAIL_END - 2, 20), (RAIL_END, 22), (RAIL_END, 32), (t0, 32)], RAIL_Y[1] - 0.1, 39.5)   # switch tab
    m -= prism([(f - 1, CONTACT_Z), (f - 1, 33), (f + 1.5, 33), (f + 1.5, 32), (f, CONTACT_Z)], -BAR_HY - 1, BAR_HY + 1)      # 45 degree chamfer above the contact corner
    return m


def make_base():
    m = both(lambda s: box(X_FIXED, 182, s * RAIL_Y[0], s * RAIL_Y[1], TABLE, TABLE + BAR))
    m += box(X_FIXED, 44, -47, 47, TABLE, TABLE + BAR) + box(176, 182, -47, 47, TABLE, TABLE + BAR) + box(118, 124, -22, 42.4, TABLE, TABLE + BAR)
    m += box(60, 72, 22, 47, TABLE, TABLE + BAR)
    wall = [(X_FIXED, TABLE), (112, TABLE), (112, BAR_Z[0]), (X_FIXED, BAR_Z[0])]
    for s in (-1, 1):
        y0, y1 = sorted((s * RAIL_Y[0], s * RAIL_Y[1]))
        w = prism(wall, y0, y1)
        for a in (42, 76): w -= tri_window(a, a + 30, TABLE + BAR + 0.4, y0 - 1, y1 + 1)
        m += w
        for x0, x1 in POST_X:
            m += box(x0, x1, s * (RAIL_Y[1] - 0.5), s * POST_Y[1], TABLE, BAR_Z[0]) + box(x0, x1, s * POST_Y[0], s * POST_Y[1], BAR_Z[0], PLATE_Z[0])
            m -= rod_z(1.4, (x0 + x1) / 2, s * 26.5, 22, PLATE_Z[0] + 1)
        m += box(RAIL_END + 3, RAIL_END + 7, y0, y1, TABLE, 28)                                                # HOME hard stop
    sp = box(110, 182, 40, 42.4, TABLE, 17)                                                                    # switch plate, slots along the stroke
    for k, (a, b) in SW_X.items():
        c = (a + b) / 2; x0, x1 = c - SW_HOLE_SP / 2 - 3, c + SW_HOLE_SP / 2 + 3
        sp -= rod_y(1.4, x0, ZH, 39, 44) + rod_y(1.4, x1, ZH, 39, 44) + box(x0, x1, 39, 44, ZH - 1.4, ZH + 1.4)
    m += sp
    blk = box(60, 72, 41, 47, TABLE, 20)                                                                       # sensor mast block
    for z in (6.0, 14.0): blk -= rod_y(1.4, 66, z, 40, 48)
    m += blk
    for x in (41, 179):
        for s in (-1, 1): m += ear(x, s * 50)
    return m


def make_motor_plate():
    m = box(58, 114, -32.5, 32.5, *PLATE_Z) - rod_z(PILOT_D / 2 + 0.25, XP, 0, 30, 45)
    for sx in (-1, 1):
        for sy in (-1, 1):
            m -= rod_z(1.7, XP + sx * NEMA_HOLES / 2, sy * NEMA_HOLES / 2, 30, 45) + rod_z(3.1, XP + sx * NEMA_HOLES / 2, sy * NEMA_HOLES / 2, 30, PLATE_Z[0] + 3.0)
    for x0, x1 in POST_X:
        for s in (-1, 1):
            m -= rod_z(1.7, (x0 + x1) / 2, s * 26.5, 30, 45)
            m += box(x0, x1, s * (RAIL_Y[0] + 0.3), s * (RAIL_Y[1] - 0.3), BAR_Z[1] + KEEP_GAP, PLATE_Z[0] + 0.1)   # keeper pad
    return m


def make_ramp():
    side = [(LIP_FACE, TABLE), (LIP_FACE, LIP_Z - 1.5), (LIP_X, LIP_Z), (STOP_X, ramp_z(STOP_X)), (STOP_X, 34), (STOP_X - 5, 34), (STOP_X - 5, 12), (-139, 0), (-139, TABLE)]
    m = both(lambda s: prism(side, s * PLATE_Y - 2, s * PLATE_Y + 2))
    fence = [(-40, TABLE), (-40, 30), (STOP_X - 5, 30), (STOP_X - 5, TABLE)]
    for s in (-1, 1):
        y0, y1 = sorted((s * FENCE_Y[0], s * FENCE_Y[1]))
        f = prism(fence, y0, y1)
        for a in (-118, -79): f -= tri_window(a, a + 34, TABLE + BAR + 0.4, y0 - 1, y1 + 1)
        m += f
    for a, b in ((-29.5, LIP_FACE), (-84, -79), (-139, -133)): m += box(a, b, -FENCE_Y[1], FENCE_Y[1], TABLE, TABLE + BAR)
    sp = box(-92, -64, 3.2, 5.6, TABLE, 9)                                                                     # ramp end switch plate, slots up and down
    c = (SW3_X[0] + SW3_X[1]) / 2
    for x in (c - SW_HOLE_SP / 2, c + SW_HOLE_SP / 2):
        sp -= rod_y(1.4, x, ZH3 - 2, 2, 7) + rod_y(1.4, x, ZH3 + 2, 2, 7) + box(x - 1.4, x + 1.4, 2, 7, ZH3 - 2, ZH3 + 2)
    m += sp + box(-92, -64, 0, 8, TABLE, TABLE + BAR)
    for x in (-31, -136):
        for s in (-1, 1): m += ear(x, s * 70)
    return m


def make_mast():
    prof = [(60, TABLE), (72, TABLE), (72, 100), (-13, 100), (-13, 92), (50, 92), (60, 82)]
    m = prism(prof, 47, 52)
    for z in (6.0, 14.0): m -= rod_y(1.7, 66, z, 46, 53)
    shelf = box(-13, 13, 26, 47.1, 92, 94.4) - rod_z(4.0, 0, 34, 90, 96)
    for x in (-10, 10): shelf -= box(x - 1.2, x + 1.2, 30, 38, 90, 96)
    return m + shelf


def make_gauge():
    m = box(LIP_FACE, X_FIXED, -38, 38, 0, 2) + box(-8.15, 8.15, -38, 38, -1.5, 0)
    m -= box(-5.5, 5.5, -30, 30, -3, 3) + box(-20, -12.5, -30, 30, -3, 3) + box(12.5, 33.5, -30, 30, -3, 3)
    m -= box(-1, 1, 36, 39, -3, 3)                                                                           # centre notch
    return m


SLED, BASE, PLATE, RAMP, MAST, GAUGE, PINION = make_sled(), make_base(), make_motor_plate(), make_ramp(), make_mast(), make_gauge(), pinion(0)
sled_at = lambda t: SLED.translate((-t, 0, 0))
PARTS = dict(pusher_base=BASE, motor_plate=PLATE, pinion=PINION.translate((-XP, 0, 0)), sled=SLED, ramp_stand=RAMP, sensor_mast=MAST, setting_gauge=GAUGE)
NAMES = dict(pusher_base="Pusher base", motor_plate="Motor plate", pinion="Pinion, 18 teeth", sled="Push bar sled with rack",
             ramp_stand="Ramp stand with lip, stop and fences", sensor_mast="Sensor mast", setting_gauge="Setting gauge")
FLIP = Manifold.rotate
POSE = dict(pusher_base=lambda m: m, ramp_stand=lambda m: m, motor_plate=lambda m: m.rotate((180, 0, 0)), pinion=lambda m: m.rotate((180, 0, 0)),
            sled=lambda m: m.rotate((180, 0, 0)), setting_gauge=lambda m: m.rotate((180, 0, 0)),
            sensor_mast=lambda m: m.transform([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0]]))


def print_pose(k, m):
    m = POSE[k](m); b = m.bounding_box(); return m.translate((-b[0], -b[1], -b[2]))


def tm(m):
    g = m.to_mesh(); return trimesh.Trimesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), process=False)


# ---------------- the can path and the forces ----------------
def _terrain():
    pts = [(-x, strip_z(x)) for x in np.linspace(STRIP_IN, STRIP_OUT, 60)] + [(x, strip_z(x)) for x in np.linspace(STRIP_IN, STRIP_OUT, 60)]
    pts += [(LIP_FACE - 1.5 * u, LIP_Z - 1.5 + 1.5 * u) for u in np.linspace(0, 1, 20)]
    pts += [(x, ramp_z(x)) for x in np.arange(LIP_X, STOP_X - 0.01, -0.1)]
    return np.array(pts)


_T = _terrain()


def can_z(x):
    x = np.atleast_1d(np.asarray(x, float)); dx = x[:, None] - _T[None, :, 0]
    h = np.where(np.abs(dx) < CAN_R, _T[None, :, 1] + np.sqrt(np.maximum(CAN_R ** 2 - dx * dx, 0)), -1e9)
    return h.max(axis=1)


def can_for_face(face):
    """Can centre x when the push face corner (face, CONTACT_Z) touches it. None if the bar has not reached the can."""
    xs = np.arange(0.0, REST_X, -0.02); zs = can_z(xs)
    d = np.hypot(xs - face, zs - CONTACT_Z) - CAN_R
    i = np.argmax(d >= 0)                         # first position, moving away from the bar, that the bar corner does not enter
    return None if i == 0 and d[0] >= 0 else float(xs[i])


def forces():
    """Quasi static push over the triangle strip edge: the can pivots on the strip edge P, the bar corner slides on the can (friction MU)."""
    W = CAN_M * G; P = np.array([-STRIP_OUT, STRIP_TOP]); rows = []
    for face in np.arange(29.4, 10.0, -0.1):
        xc = can_for_face(face)
        if xc is None or xc < P[0] + 0.05: continue
        c = np.array([xc, float(can_z(xc)[0])]); q = np.array([face, CONTACT_Z])
        n = (c - q) / np.linalg.norm(c - q); t = np.array([-n[1], n[0]]) * (1 if -n[1] > 0 else -1)   # t: up the can surface on the bar side
        t = np.array([n[1], -n[0]]) if t[1] < 0 else t
        cr = lambda a, b: a[0] * b[1] - a[1] * b[0]
        d = n - MU * t                                                                          # force on the can at the bar corner, per unit normal force
        den = cr(q - P, d)
        if abs(den) < 1e-9: continue
        Nq = -cr(c - P, np.array([0, -W])) / den
        if Nq <= 0: continue
        Fq = Nq * d; Fp = -(np.array([0, -W]) + Fq)                                              # on the can at P
        car = -Fp                                                                               # on the car at P
        pivot = np.array([-GAUGE_HALF, 0.0])
        M_over = cr(P - pivot, car)                                                            # N.mm, positive tips the car toward the ramp
        rows.append(dict(face=float(face), xc=float(xc), push=float(-Fq[0]), lift=float(Fq[1]), Nq=float(Nq), car_v=float(-car[1]), car_h=float(-car[0]), M_over=float(M_over)))
    return rows


def numbers():
    d = {}; W = CAN_M * G; F = forces()
    d["can_weight_N"] = W
    d["push_force_max_N"] = max(r["push"] for r in F)
    d["push_force_no_friction_N"] = W * math.tan(math.asin(STRIP_OUT / CAN_R))
    d["bar_down_load_max_N"] = max(r["lift"] for r in F)
    d["climb_mm"] = STRIP_TOP + CAN_R - CZ
    d["car_overturn_max_Nmm"] = max(r["M_over"] for r in F)
    d["car_overturn_weight_only_Nmm"] = W * (STRIP_OUT - GAUGE_HALF)
    d["car_restoring_Nmm"] = M_CAR * G * GAUGE_HALF
    arm = RAIL_IN / 2 + 0.5 + GAUGE_HALF
    d["hold_down_force_N"] = (d["car_overturn_max_Nmm"] - d["car_restoring_Nmm"]) / arm
    d["car_mass_to_stay_down_kg"] = d["car_overturn_max_Nmm"] / (G * GAUGE_HALF)
    front, rear = (POST_X[0][0] + POST_X[0][1]) / 2, 112.0
    play = KEEP_GAP * (rear - (RAIL_IN / 2 + 0.5)) / (rear - front)
    d["finger_gap_nominal"] = FING_Z - (DECK + RAIL_H); d["finger_play_from_guide"] = play
    d["wheel_lift_worst_mm"] = (d["finger_gap_nominal"] + play) * 2 * GAUGE_HALF / arm
    d["wheel_lift_gap_set_0p2_mm"] = (0.2 + play) * 2 * GAUGE_HALF / arm
    d["flange_mm"] = FLANGE
    d["travel_per_rev_mm"] = 2 * math.pi * RP
    d["steps_per_mm"] = 200 * MICRO / d["travel_per_rev_mm"]
    d["stroke_steps"] = round(STROKE * d["steps_per_mm"])
    d["mm_per_full_step"] = d["travel_per_rev_mm"] / 200
    d["rpm_push"] = V_PUSH / d["travel_per_rev_mm"] * 60
    d["t_push_s"], d["t_back_s"] = STROKE / V_PUSH, STROKE / V_BACK
    d["step_delay_us_push"] = int(1e6 / (V_PUSH * d["steps_per_mm"]))
    d["force_at_holding_torque_N"] = T_HOLD / (RP / 1000)
    d["force_usable_N"] = 0.5 * d["force_at_holding_torque_N"]                # EST: half the holding torque is usable at this low speed
    d["force_margin"] = d["force_usable_N"] / d["push_force_max_N"]
    d["torque_needed_Nm"] = d["push_force_max_N"] * RP / 1000
    drop = ramp_z(LIP_X) - ramp_z(REST_X)
    d["ramp_drop_mm"] = drop
    d["v_stop_m_s"] = math.sqrt((V_PUSH / 1000) ** 2 + 2 * G * drop / 1000 / 1.1)   # 1.1: shell turns, liquid does not (EST), no losses: upper bound
    d["roll_time_s"] = 2 * (LIP_X - REST_X) / 1000 / (d["v_stop_m_s"] + V_PUSH / 1000)
    d["sag_strip_to_lip_mm"] = CAN_R - math.sqrt(CAN_R ** 2 - ((STRIP_OUT + LIP_X) / 2) ** 2) if False else CAN_R - math.sqrt(CAN_R ** 2 - ((-LIP_X - STRIP_OUT) / 2) ** 2)
    xc_end = can_for_face(FACE_HOME - STROKE)
    d["can_centre_when_extended_if_it_did_not_roll"] = xc_end
    d["first_contact_face_x"] = max(r["face"] for r in F)
    d["first_contact_travel"] = FACE_HOME - d["first_contact_face_x"]
    d["finger_tip_at_contact"] = d["first_contact_face_x"] - FING_LEAD
    d["switch_force_note"] = "can weight %.1f N on the ramp end lever against about 0.5 N to work it (EST)" % (W * math.cos(math.radians(RAMP_DEG)))
    return d


# ---------------- checks ----------------
def gap(a, b, lim=60.0):
    return float(min(a.min_gap(b, lim), lim))


def vol(a, b):
    return float((a ^ b).volume())


def checks():
    rows = []; N = numbers()
    C = lambda name, ok, note: (rows.append((name, bool(ok), note)), print(("PASS  " if ok else "FAIL  ") + name + ": " + note))
    fixed_p = dict(base=BASE, motor_plate=PLATE, motor=MOTOR, mast=MAST, sw_home=SWITCHES["HOME"], sw_ext=SWITCHES["EXTENDED"])
    fixed_r = dict(ramp=RAMP, sw_ramp=SWITCHES["RAMP END"])
    fixed = {**fixed_p, **fixed_r}
    # 1 fixed parts do not overlap
    ks = list(fixed); ov = [(a, b, round(vol(fixed[a], fixed[b]), 2)) for i, a in enumerate(ks) for b in ks[i + 1:] if vol(fixed[a], fixed[b]) > 0.01]
    ov += [("pinion", k, round(vol(PINION, m), 2)) for k, m in fixed.items() if k != "motor" and vol(PINION, m) > 0.01]
    C("fixed parts do not overlap each other", not ov, "overlaps: %s" % (ov or "none"))
    # 2 sled through the stroke
    worst, mins = 0.0, {}
    ts = np.arange(0.0, STROKE + OVER + 1e-6, 1.0)
    for t in ts:
        s = sled_at(t)
        for k, m in fixed.items():
            v = vol(s, m); worst = max(worst, v)
            if abs(t % 10) < 1e-6 or t >= STROKE: mins[k] = min(mins.get(k, 99), gap(s, m, 20))
    C("sled clears every fixed part from HOME to the hard stop (%d positions)" % len(ts), worst < 0.01,
      "largest overlap %.2f mm3; smallest gaps: %s" % (worst, ", ".join("%s %.2f" % (k, v) for k, v in sorted(mins.items(), key=lambda kv: kv[1]))))
    N["sled_gaps"] = mins
    # 3 rack and pinion mesh
    wv, mg = 0.0, 99
    for t in np.arange(0.0, STROKE + OVER + 1e-6, 0.5):
        p = pinion(t); s = sled_at(t); wv = max(wv, vol(s, p)); mg = min(mg, gap(s, p, 5))
    C("rack and pinion turn together without overlap (%d positions)" % len(np.arange(0.0, STROKE + OVER + 1e-6, 0.5)), wv < 0.05, "largest overlap %.3f mm3, smallest gap %.2f mm (backlash)" % (wv, mg))
    N["mesh_gap"] = mg
    x_first = min(XP + (k + 0.5) * PITCH for k in range(-40, 40) if XP + (k + 0.5) * PITCH >= RACK_X[0])
    need = (XP - 6, XP + STROKE + OVER + 6)
    C("rack teeth cover the pinion over the whole travel", x_first - PITCH / 2 <= need[0] and RACK_X[1] >= need[1], "teeth %.1f to %.1f at HOME, needed %.1f to %.1f" % (x_first - PITCH / 2, RACK_X[1], *need))
    # 4 sled against the car, strips and track
    carset = CAR + STRIPS + TRACK; wv, mg = 0.0, 99
    for t in ts:
        s = sled_at(t); wv = max(wv, vol(s, carset)); mg = min(mg, gap(s, carset, 20))
    C("sled passes over the car, side rails, triangle strips and track without touching", wv < 0.01 and mg >= 0.35, "largest overlap %.2f mm3, smallest gap %.2f mm (finger over the side rail)" % (wv, mg))
    N["finger_gap_model"] = mg
    # 5 loading gauge at HOME
    home = dict(fixed_p, sled=sled_at(0), pinion=PINION)
    g_out = {k: gap(m, OUTLINE, 80) for k, m in {**home, **fixed_r}.items()}; g_can = {k: gap(m, CAN_SWEEP, 80) for k, m in {**home, **fixed_r}.items()}
    lo, lc = min(g_out, key=g_out.get), min(g_can, key=g_can.get)
    C("pusher at HOME: every part is outside the train outline %.0f x %.0f (EST)" % (OUT_W, OUT_H), min(g_out.values()) >= 1.9, "closest: %s %.1f mm; sled %.1f, pusher base %.1f, ramp stand %.1f"
      % (lo, g_out[lo], g_out["sled"], g_out["base"], g_out["ramp"]))
    C("pusher at HOME: every part clears a can riding past on a car", min(g_can.values()) >= 3.0, "closest: %s %.1f mm; sled %.1f, ramp stand %.1f, sensor mast %.1f, pusher base %.1f"
      % (lc, g_can[lc], g_can["sled"], g_can["ramp"], g_can["mast"], g_can["base"]))
    N["gauge_gaps"], N["can_sweep_gaps"] = g_out, g_can
    # 6 nothing under the track
    under = box(-16, 16, -300, 300, TABLE - 1, 0.0)
    C("nothing printed is under or between the rails", all(vol(m, under) < 0.01 for m in fixed.values()), "pusher base starts %.0f mm and the ramp lip %.1f mm from the track centre" % (X_FIXED, -LIP_FACE))
    # 7 can path
    frames = cycle_frames(); wv, mg, wf = 0.0, 99, 99
    still = RAMP + CAR + STRIPS; dbg = []
    for fr in frames[::2]:
        if fr["can"] is None: continue
        c = can_at(*fr["can"]); s = sled_at(fr["travel"])
        v = vol(c, s) + vol(c, still); wv = max(wv, v); dbg.append((round(fr['t'],2), round(vol(c,s),2), round(vol(c,RAMP),2), round(vol(c,CAR+STRIPS),2))); wf = min(wf, gap(c, RAMP ^ box(-200, 0, 60, 80, -10, 60), 20), gap(c, RAMP ^ box(-200, 0, -80, -60, -10, 60), 20))
    C("can does not pass through the bar, car, strips or ramp through the cycle", wv < 2.0, "largest overlap %.2f mm3 (rolling contact, numerical); can end to fence %.1f mm each side when centred" % (wv, wf))
    N["can_fence_gap"] = wf
    xs = np.arange(0, REST_X, -0.5); zs = can_z(xs)
    C("can never drops below its seat height before the lip", float(zs[xs >= LIP_X].min()) >= float(can_z(0)[0]) - 1e-6, "lowest centre %.2f against seat %.2f; strip edge to lip opening %.1f mm, sag %.2f mm"
      % (float(zs[xs >= LIP_X].min()), float(can_z(0)[0]), -LIP_X - STRIP_OUT, N["sag_strip_to_lip_mm"]))
    C("fingers are over the car side rail before the bar touches the can", N["finger_tip_at_contact"] <= RAIL_IN / 2 - 2, "bar touches the can after %.1f mm of travel; finger tip is then at x = %.1f, side rail at %.2f to %.2f"
      % (N["first_contact_travel"], N["finger_tip_at_contact"], RAIL_IN / 2, RAIL_IN / 2 + 1))
    C("stroke moves the can past the lip", N["can_centre_when_extended_if_it_did_not_roll"] <= LIP_X - 3, "at EXTENDED a can that had not rolled on its own would have its centre at x = %.1f; the lip is at %.1f"
      % (N["can_centre_when_extended_if_it_did_not_roll"], LIP_X))
    # 8 switches
    tab = lambda t: (RAIL_END - 6 - t, RAIL_END - 2 - t)                # flat part of the tab underside
    h, e = tab(0), tab(STROKE)
    C("HOME and EXTENDED levers are under the sled tab at the ends of the stroke only", h[0] <= SW_TIP["HOME"] <= h[1] and e[0] <= SW_TIP["EXTENDED"] <= e[1] and tab(10)[1] + 2 < SW_TIP["HOME"] and SW_TIP["EXTENDED"] < tab(STROKE - 10)[0] - 2,
      "tab flat %.0f to %.0f at HOME (lever tip %.0f), %.0f to %.0f at EXTENDED (lever tip %.0f); lever held at %.1f, operating point %.1f, end of travel %.1f above the hole line (EST switch sizes)"
      % (*h, SW_TIP["HOME"], *e, SW_TIP["EXTENDED"], SW_PRESS, SW_OP, SW_LIMIT))
    c = can_at(REST_X, float(can_z(REST_X)[0]))
    C("ramp end switch body is below the can at rest", gap(c, SWITCHES["RAMP END"], 20) > 0.3, "body top %.2f mm below the can; free lever tip %.1f mm above the rolling line" % (gap(c, SWITCHES["RAMP END"], 20), SW_FREE - SW_PRESS))
    # 9 gauge
    gg = min(gap(GAUGE, BASE, 10), gap(GAUGE, RAMP, 10)); gv = vol(GAUGE, BASE + RAMP + TRACK)
    C("setting gauge sits on the rails and touches both stands", gv < 0.01 and gg < 0.01, "overlap %.2f mm3, gap to the stands %.2f mm, lug %.1f wide between rails 16.5 apart" % (gv, gg, 16.3))
    # 10 numbers
    C("motor force margin", N["force_margin"] >= 3, "push force %.1f N (EST) against %.0f N usable (EST, half of %.0f N at holding torque): margin %.0f" % (N["push_force_max_N"], N["force_usable_N"], N["force_at_holding_torque_N"], N["force_margin"]))
    C("can speed at the stop is inside the bench test limit of 0.30 to 0.40 m/s", N["v_stop_m_s"] <= 0.40, "%.2f m/s (EST upper bound, no losses), drop %.1f mm" % (N["v_stop_m_s"], N["ramp_drop_mm"]))
    C("car stays on the rails with the fingers set as printed", N["wheel_lift_worst_mm"] < FLANGE, "car overturning %.0f N.mm against %.0f N.mm restoring: the car tips without the fingers. Worst wheel lift %.2f mm with the finger gap as printed, %.2f mm with the gap set to 0.2; flange %.2f mm (all EST)"
      % (N["car_overturn_max_Nmm"], N["car_restoring_Nmm"], N["wheel_lift_worst_mm"], N["wheel_lift_gap_set_0p2_mm"], FLANGE))
    return rows, N, frames


# ---------------- cycle for the animation and the can path check ----------------
def cycle_frames(dt=0.05):
    """Sled travel and can centre against time for one cycle (push phase only; the train is added by the animation)."""
    out = []; t = 0.0; rolled = None
    n_out = int(STROKE / V_PUSH / dt)
    xr = np.arange(LIP_X - 2.0, REST_X - 1e-6, -0.25); zr = can_z(xr)
    v = np.sqrt((V_PUSH / 1000) ** 2 + 2 * G * np.maximum(zr[0] - zr, 0) / 1000 / 1.1); ds = np.hypot(np.diff(xr), np.diff(zr)) / 1000
    tr = np.concatenate([[0], np.cumsum(ds / (0.5 * (v[1:] + v[:-1])))])
    for i in range(n_out + 1):
        tv = min(i * dt * V_PUSH, STROKE); face = FACE_HOME - tv
        xc = can_for_face(face)
        if rolled is None and xc is not None and xc <= LIP_X - 2.0: rolled = i * dt
        if rolled is not None:
            x = float(np.interp(i * dt - rolled, tr, xr))
        else:
            x = 0.0 if xc is None else xc
        out.append(dict(t=i * dt, travel=tv, can=(x, float(can_z(x)[0])), phase="push"))
    t0 = out[-1]["t"]; n_back = int(STROKE / V_BACK / dt)
    for i in range(1, n_back + 1):
        tt = t0 + i * dt; x = float(np.interp(tt - rolled, tr, xr)) if rolled is not None else out[-1]["can"][0]
        out.append(dict(t=tt, travel=STROKE - i * dt * V_BACK, can=(x, float(can_z(x)[0])), phase="back"))
    while rolled is not None and out[-1]["t"] - rolled < tr[-1] + 0.3:
        tt = out[-1]["t"] + dt; x = float(np.interp(tt - rolled, tr, xr))
        out.append(dict(t=tt, travel=0.0, can=(x, float(can_z(x)[0])), phase="settle"))
    return out


# ---------------- STL ----------------
def export():
    os.makedirs(os.path.join(HERE, "stl"), exist_ok=True); rows = []
    for k, m in PARTS.items():
        m = print_pose(k, m); t = tm(m); v = m.volume() / 1000
        t.export(os.path.join(HERE, "stl", k + ".stl"))
        t2 = trimesh.load(os.path.join(HERE, "stl", k + ".stl")); t2.merge_vertices()
        rows.append(dict(part=k, name=NAMES[k], size=np.round(t.extents, 1).tolist(), cm3=round(v, 1), watertight=bool(t2.is_watertight), pieces=len(m.decompose()), fits=bool(max(t.extents[:2]) <= 250 and t.extents[2] <= 250)))
        print("  print %-14s %s mm, %.1f cm3 solid, watertight %s, pieces %d, within 250 mm %s" % (k, rows[-1]["size"], v, rows[-1]["watertight"], rows[-1]["pieces"], rows[-1]["fits"]))
    return rows


# ---------------- Bambu file: same method as fridge_unloader (writer copied from make_fridge_unloader.py) ----------------
NS = ('xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
      'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p"')
PLATE_STEP = 256 * 1.2
OUT = "TRAIN_PUSHER_TEST_PRINT_THIS.3mf"


def write_3mf(path, plates):
    """plates: list of lists of (name, mesh, (x, y) on that plate)."""
    files, top, build, cfg, rels, pl = {}, [], [], [], [], []
    cols = int(math.ceil(math.sqrt(len(plates)))); i = 0
    for pi, objs in enumerate(plates):
        ox, oy = (pi % cols) * PLATE_STEP, -(pi // cols) * PLATE_STEP; inst = []
        for name, m, (x, y) in objs:
            i += 1; lo, hi = m.vertices.min(0), m.vertices.max(0); c = (lo + hi) / 2; hh = (hi[2] - lo[2]) / 2
            v = "".join('<vertex x="%.4f" y="%.4f" z="%.4f"/>' % tuple(p) for p in m.vertices - c)
            t = "".join('<triangle v1="%d" v2="%d" v3="%d"/>' % tuple(f) for f in m.faces)
            op = "/3D/Objects/object_%d.model" % i
            files[op[1:]] = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" %s><metadata name="BambuStudio:3mfVersion">1</metadata>'
                             '<resources><object id="%d" p:UUID="%s" type="model"><mesh><vertices>%s</vertices><triangles>%s</triangles></mesh></object></resources><build/></model>'
                             % (NS, i, uuid.uuid4(), v, t))
            rels.append('<Relationship Target="%s" Id="rel-%d" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>' % (op, i))
            aid = 1000 + i
            top.append('<object id="%d" p:UUID="%s" type="model"><components><component p:path="%s" objectid="%d" p:UUID="%s" transform="1 0 0 0 1 0 0 0 1 0 0 %.4f"/></components></object>'
                       % (aid, uuid.uuid4(), op, i, uuid.uuid4(), hh))
            build.append('<item objectid="%d" p:UUID="%s" transform="1 0 0 0 1 0 0 0 1 %.3f %.3f 0" printable="1"/>' % (aid, uuid.uuid4(), x + ox, y + oy))
            cfg.append('<object id="%d"><metadata key="name" value="%s"/><metadata key="extruder" value="1"/><part id="%d" subtype="normal_part"><metadata key="name" value="%s"/>'
                       '<metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 %.4f 0 0 0 1"/><metadata key="extruder" value="1"/></part></object>' % (aid, name, i, name, hh))
            inst.append('<model_instance><metadata key="object_id" value="%d"/><metadata key="instance_id" value="0"/><metadata key="identify_id" value="%d"/></model_instance>' % (aid, 100 + i))
        pl.append('<plate><metadata key="plater_id" value="%d"/><metadata key="plater_name" value=""/><metadata key="locked" value="false"/>%s</plate>' % (pi + 1, "".join(inst)))
    files["3D/3dmodel.model"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" %s><metadata name="Application">BambuStudio-02.05.03.61</metadata>'
                                 '<metadata name="BambuStudio:3mfVersion">1</metadata><metadata name="Title">Train pusher bench test</metadata><resources>%s</resources>'
                                 '<build p:UUID="%s">%s</build></model>' % (NS, "".join(top), uuid.uuid4(), "".join(build)))
    files["3D/_rels/3dmodel.model.rels"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">%s</Relationships>' % "".join(rels))
    files["Metadata/model_settings.config"] = '<?xml version="1.0" encoding="UTF-8"?>\n<config>%s%s<assemble></assemble></config>' % ("".join(cfg), "".join(pl))
    with zipfile.ZipFile(os.path.join(OSB, "_two_fil.3mf")) as ref:
        files["Metadata/project_settings.config"] = ref.read("Metadata/project_settings.config").decode("utf-8")
    files["[Content_Types].xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                                    '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                                    '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>'
                                    '<Default Extension="png" ContentType="image/png"/><Default Extension="gcode" ContentType="text/x.gcode"/></Types>')
    files["_rels/.rels"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                            '<Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for k, v in files.items(): z.writestr(k, v)


def layout_spec():
    """Plates: (name, part, turn about the vertical in degrees, centre on the plate)."""
    p1 = [(NAMES["pusher_base"], "pusher_base", 0, (95, 128)), (NAMES["motor_plate"], "motor_plate", 0, (212, 80)), (NAMES["pinion"], "pinion", 0, (212, 170))]
    p2 = [(NAMES["sled"], "sled", 0, (95, 128)), (NAMES["setting_gauge"], "setting_gauge", 0, (212, 128))]
    p3 = [(NAMES["ramp_stand"], "ramp_stand", 0, (80, 128)), (NAMES["sensor_mast"], "sensor_mast", 0, (200, 128))]
    return [p1, p2, p3]


def layout():
    out = []
    for objs in layout_spec():
        row = []
        for name, k, a, c in objs:
            t = trimesh.load(os.path.join(HERE, "stl", k + ".stl"))
            if a: t.apply_transform(trimesh.transformations.rotation_matrix(math.radians(a), [0, 0, 1]))
            row.append((name, t, c))
        out.append(row)
    return out


def print_file(layer="0.24", name=OUT):
    Pd = os.path.join(OSB, "presets"); src, dst, prc = os.path.join(HERE, "_src.3mf"), os.path.join(HERE, name), os.path.join(HERE, "_process.json")
    if os.path.exists(dst): os.remove(dst)
    pj = json.load(open(os.path.join(Pd, "process_0.20mm_BOS1.json"), encoding="utf-8"))
    pj.update(layer_height=layer, wall_loops="2", sparse_infill_density="10%", top_shell_layers="3", bottom_shell_layers="3", enable_support="0")
    json.dump(pj, open(prc, "w", encoding="utf-8"))
    write_3mf(src, layout())
    exe = r"C:/Program Files/Bambu Studio/bambu-studio.exe"
    r = subprocess.run([exe, "--slice", "0", "--load-settings", "%s;%s" % (os.path.join(Pd, "machine_X1C_0.4.json"), prc),
                        "--load-filaments", "%s;%s" % (os.path.join(Pd, "filament_white_PLA.json"), os.path.join(Pd, "filament_blue_PLA.json")),
                        "--export-3mf", name, src], cwd=HERE, capture_output=True, text=True)
    if not os.path.exists(dst):
        rj = os.path.join(HERE, "result.json")
        print("NOT SLICED", r.stdout[-800:], open(rj).read()[:600] if os.path.exists(rj) else ""); return None
    res = []
    with zipfile.ZipFile(dst) as z:
        s = z.read("Metadata/slice_info.config").decode()
        for q in re.findall(r"<plate>.*?</plate>", s, re.S):
            res.append(dict(plate=int(re.search(r'key="index" value="(\d+)"', q).group(1)), parts=re.findall(r'<object [^>]*name="([^"]+)"', q),
                            minutes=round(int(re.search(r'key="prediction" value="(\d+)"', q).group(1)) / 60), grams=[float(g) for g in re.findall(r'used_g="([\d.]+)"', q)],
                            supports=re.findall(r'key="support_used" value="(\w+)"', q), warnings=re.findall(r'<warning msg="([^"]+)"', q)))
            print("plate", res[-1])
        keep = {n: z.read(n) for n in z.namelist() if not re.search(r"plate_\d+\.gcode|slice_info|plate_\d+\.json", n)}   # saved unsliced: Bambu Studio slices it when opened
    k = "Metadata/model_settings.config"
    keep[k] = re.sub(rb'\s*<metadata key="gcode_file"[^>]*/>', b"", keep[k])
    for n in list(keep):
        if n.endswith(".rels"): keep[n] = re.sub(rb"<Relationship [^>]*gcode[^>]*/>", b"", keep[n])
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
        for n, b in keep.items(): z.writestr(n, b)
    for n in ("_src.3mf", "result.json", "_process.json"):
        if os.path.exists(os.path.join(HERE, n)): os.remove(os.path.join(HERE, n))
    return res


if __name__ == "__main__":
    if "sliceonly" not in sys.argv:
        rows, N, frames = checks(); parts = export()
        ok = all(p["watertight"] and p["pieces"] == 1 and p["fits"] for p in parts)
        rows.append(("every printed part is one watertight solid and fits a 250 mm plate", ok, "%d parts" % len(parts)))
        print(("PASS  " if ok else "FAIL  ") + rows[-1][0])
        json.dump(dict(checks=[dict(name=a, ok=b, note=c) for a, b, c in rows], numbers=N, parts=parts, forces=forces()[::10]), open(os.path.join(HERE, "check_result.json"), "w"), indent=1, default=str)
        json.dump(frames, open(os.path.join(HERE, "cycle_frames.json"), "w"))
        print("%d checks, %d PASS, %d FAIL" % (len(rows), sum(b for _, b, _ in rows), sum(not b for _, b, _ in rows)))
    if "nofile" not in sys.argv:
        sl = print_file()
        if sl: json.dump(sl, open(os.path.join(HERE, "slice_result.json"), "w"), indent=1)
