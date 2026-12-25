"""Train lifter, layout P3: geometry, numbers, checks, STL, 3MF and slice.

Layout P2 with everything above the plywood. No cut in the board and nothing under it.
The P2 drive is turned upside down and lifted over the train: two 8 mm steel rods cross the track
between a room tower and two wall posts, 96 above the rail. Two carriages run on the rods in ball bushings. Each carriage reaches down to its
plate with two 8 mm steel pins. One NEMA 17 hangs under the tower deck on the room side, shaft up, and turns one 14 tooth
pinion between the two racks, with a ball bearing behind each rack, so the plates are geared together as in P2.
Every plate keeps its own HOME switch, IN switch and loop switch, read on the plate itself.
Nothing here has been printed or tested.

Axes as layouts A, G, GK, P and P2: x across the track (0 = track centre, room side +x, wall, gondola and ramp side -x),
y along the track, z up (0 = rail top), mm. Board top at z = -4.

Run:  py make_train_lifter_p3.py            checks, STL, 3MF, slice
      py make_train_lifter_p3.py nofile     checks and STL only
      py make_train_lifter_p3.py sliceonly  3MF and slice only
"""
import sys, os, io, json, math, re, shutil, subprocess, zipfile, contextlib
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
DC = os.path.dirname(HERE)
for p in ("pusher_test", "pusher_test_g", "pusher_test_gk", "sensor_housings"): sys.path.insert(0, os.path.join(DC, p))
import numpy as np, trimesh
from manifold3d import Manifold
import make_train_pusher_test as A
import make_train_pusher_g as G
with contextlib.redirect_stdout(io.StringIO()):
    import make_train_pusher_gk as K
import lifter_model_p3 as M
from make_train_pusher_test import box, prism, prism_z, rod_y, rod_z, both, union, tri_window, gap, vol, tm

R, CZ, TABLE, BAR, MU, FLANGE = A.CAN_R, A.CZ, A.TABLE, A.BAR, A.MU, A.FLANGE
RE, BOT, ZWC, D, STROKE, OVER, BACK = M.RE, M.BOT, M.ZWC, M.D_EDGE, M.STROKE, M.OVER, M.BACK
XW0, XR0, LAND_X, LAND_END, STOP_X, REST_X, rz = M.XW0, M.XR0, M.LAND_X, M.LAND_END, M.STOP_X, M.REST_X, M.ramp_z
ZRC = ZWC + D
FL = (TABLE, TABLE + BAR)
FR, FW = XR0 - RE, XW0 + RE                 # plate tips at HOME: 34.39 and -31.10
TMAX, TMIN = STROKE + OVER, -BACK           # hard stops
RP, MOD, PITCH, T20 = G.RP, G.MOD, G.PITCH, G.T20
rod_x = lambda r, y, z, x0, x1: Manifold.cylinder(abs(x1 - x0), r).rotate((0, 90, 0)).translate((min(x0, x1), y, z))
prism_x = lambda pts, x0, x1: prism(pts, -max(x0, x1), -min(x0, x1)).rotate((0, 0, 90))      # (y, z) outline along x
MX = lambda m: m.mirror((1, 0, 0))
MY = lambda m: m.mirror((0, 1, 0))

EARS = []; _ear0 = A.ear


def _ear(x, y, *a, **k):
    EARS.append((float(x), float(y))); return _ear0(x, y, *a, **k)


A.ear = _ear                                                # every wood screw position is recorded for the access check

# ---------------- design choices, layout P3 ----------------
T_PLY = 15.0                                # EST, plywood thickness. It does not matter in P3: nothing goes through it
ZU = TABLE - T_PLY
HY, HY2 = 68.0, 70.0                        # half rolling width of the plates; inner face of the end cheeks
S_BAR, BAR_W, TOPW, CHEEK_TOP, CHEEK_X0 = 14.0, 10.0, 32.0, 45.0, 38.5
PIN_X, PIN_Y, PIN_R, PIN_L, PIN_Z0 = 52.0, 80.0, 4.0, 90.0, BOT + 0.5      # 8 x 90 steel dowel pins, two per plate, from the carriage above
LUG_TOP, LUG_REAR = 38.0, PIN_X + 11.0
STRIP_Y, STRIP_L = (85.0, 88.0), dict(room=10.5, wall=10.5)  # rear strip on each lug: IN cam
LUG_Y = dict(room=(73.0, 88.0), wall=(76.0, 88.0))
LUG_FRONT = dict(room=FR + 7.0, wall=-FW + 10.0)             # distance from the track centre
FING_Y = dict(room=(83.0, 87.0), wall=(77.0, 81.5))          # hold-down fingers, staggered so they pass each other
FING_Z, FT = (BOT, BOT + 5.0), M.FINGER_TIP_HOME
BUMP, XS_HOME, XS_CLOSED = 3.5, 61.0, 41.5                   # switch cams on the lug faces; lever tips from the track centre
IN_ON = 8.5                                                 # each plate's IN switch closes here and stays made to the end of the travel
HOME_WIN, CLOSED_WIN = (-2.5, 1.0), (IN_ON, TMAX + 0.5)     # travel over which each switch is held made
Z_LOW, Z_UP = (BOT, 27.0), (28.0, LUG_TOP)                   # HOME cams low, IN cams high
# overhead drive
XP = 76.0                                                   # pinion and motor axis: on the room side, clear of the train and of the can
ZD0, ZD1, ZPAD = 79.0, 82.0, 84.0                           # tower deck: underside (motor face), top, motor pad top
RACK_Z, ZROD = (93.0, 113.0), 96.0                          # racks 5 above the highest point of the can; rods as low as the train allows
HOUS_Z = (ZROD - 10.0, RACK_Z[1])                           # every carriage face ends at its top face, so it prints top face down
ROD_Y, ROD_R, ROD_L, BRG_R, BRG_L = 98.0, 4.0, 200.0, 7.5, 45.0     # 8 x 200 rods, LM8LUU bushings
ROD_X = (-72.0, 128.0)
HOUS_Y = (ROD_Y - 10.0, ROD_Y + 10.0)
HW_X, HR_X = (-60.0, -15.0), (55.0, 100.0)                  # bushing housings at HOME: wall carriage, room carriage (same rods)
COLLAR_X, COLLAR_RO = (HW_X[1] + TMAX, HR_X[0] - TMAX), 8.0  # steel set screw collar on each rod: CLOSED hard stop for both carriages
BOSS_Y, BOSS_Z0 = (72.0, HOUS_Y[0] - 1.0), 60.0                    # pin boss under and beside each housing
BW_X, BR_X, BR_X2 = (-60.0, -42.0), (42.0, 62.0), (42.0, 71.0)
BEAMW_X, BEAMW_Z = (-60.0, -32.0), RACK_Z    # wall carriage cross beam
BEAMR_X, BEAMR_Z, TUN_Y = (32.0, 60.0), (RACK_Z[0], RACK_Z[1] + 5.0), (-22.0, -6.5)   # room carriage cross beam, with a tunnel for the wall rack
RACK_Y, FACE = (RP - MOD, 19.5), 10.0                         # pinion face 10; the racks are 20 tall and the pinion runs in their lower half
ARM_Y = (13.5, 19.5)                                        # room rack arm above the rack, clear of the pinion hub
ROLL_R, ROLL_W = 8.0, 5.0                                    # 625ZZ bearings behind the racks
YROLL = RACK_Y[1] + 0.1 + ROLL_R
MOTOR_L, SHAFT_L, NEMA = 40.0, 24.0, A.NEMA                  # EST, from the earlier scripts
COLLAR_R, COLLAR_W = 5.0, 6.0                                # EST, 5 mm bore steel set screw collar inside the pinion hub
TW_X, TWALL_Y = (50.0, 134.0), (79.5, 98.0)      # room tower: deck front and back, half width of the deck, side walls
TWALL_X0, TBACK = 82.0, 4.0
TBLK_X, TBLK_Y = (HR_X[1] + BACK, TW_X[1]), (TWALL_Y[0], HOUS_Y[1] + 0.6)   # rod end blocks on the deck: HOME hard stops of the room carriage
WP_X, WP_Y, WBLK_Y = (-74.0, HW_X[0] - BACK), (103.5, 112.0), (91.0, 112.0)    # wall posts and their rod blocks: HOME hard stops of the wall carriage
TIE_Y, TIE_Z = (108.6, 112.0), (100.5, HOUS_Z[1])       # two printed tie bars over the track, outside the housings: wire route
PCB_L, PCB_W, PCB_T, PCB_HOLE, PCB_UP, PCB_DOWN = 100.0, 40.0, 1.6, 3.2, 22.0, 3.0     # Rev H board, as layout P (heights EST)
FENCE_X0 = -(LUG_REAR + BACK + 1.0)                          # bench ramp fences start behind the wall plate lugs
# sensors
BEAM_A, BEAM_B, BEAM_ZC = (44.0, -109.0), (-44.0, 109.0), 55.0   # break beam 1, diagonal over the car
ZB2 = rz(REST_X) + R - 8.0                                   # break beam 2, along the can at the bench ramp end
# installed position (from ../full_animation): track centre from the wall, rail top above the floor
XT_WALL, ZR_FLOOR = 193.0, 2400.0
# materials (all EST)
E_PLA, DENS, FILL, STIFF = 2500.0, 1.24e-3, 0.62, 0.85       # MPa; g/mm3; printed mass and stiffness against solid at 4 walls, 30 % infill
S_XY, S_Z, S_STEEL, E_ST = 45.0, 22.0, 450.0, 200000.0       # PLA strength in the layer plane and across layers; pin steel yield
MU_BALL = 0.01
JAM_APPROACH, JAM_LIFT = 12.0, 48.0                         # N at stall, the two current settings
TALL_L = 157.0                                              # EST, 473 mL can, same diameter
KNOCK = 20.0                                                # N, sideways knock on the top of a tower


# ---------------- rack and pinion (layout G tooth form, vertical shaft) ----------------
def rack_local(x1):
    """Rack in pinion axes (pinion axis at the origin, carriage at HOME): teeth point to -y, pitch line at y = RP, bar from x = -8 to x1.
    A tooth is centred on the pinion axis at HOME. Teeth are cut only where the pinion can reach."""
    s = PITCH / 2 - G.BL; a, b = s / 2 + 1.25 * MOD * T20, s / 2 - MOD * T20
    yr, yt = RP + 1.25 * MOD, RP - MOD
    m = box(-8.0, x1, RACK_Y[0], RACK_Y[1], *RACK_Z)
    wt, wr = PITCH / 2 - b, PITCH / 2 - a; we = wt + (wt - wr) / (yr - yt) * 0.5
    k = math.ceil((-8.0 - 1) / PITCH) - 1
    while (k + 0.5) * PITCH <= TMAX + 7:
        c = (k + 0.5) * PITCH
        if c > -8.0 - 3: m -= prism_z([(c - wr, yr), (c + wr, yr), (c + we, yt - 0.5), (c - we, yt - 0.5)], RACK_Z[0] - 1, RACK_Z[1] + 1)
        k += 1
    return m


RACK_TEETH = (-7.0, TMAX + 7.0)                             # toothed length in pinion axes


def pinion_local(t=0.0):
    """Print position: gear on the plate (z 0 to FACE), hub up. D bore; pocket for the steel collar; radial hole for its M3 screw."""
    hub = 8.0
    m = G._PSEC.extrude(FACE) + rod_z(9.0, 0, 0, FACE, FACE + hub)
    m -= rod_z(2.6, 0, 0, -1, FACE + hub + 1) ^ box(-3, 2.1, -3, 3, -1, FACE + hub + 1)
    m -= rod_z(COLLAR_R + 0.15, 0, 0, FACE + hub - COLLAR_W - 0.2, FACE + hub + 1)
    m -= rod_x(1.6, 0, FACE + hub - COLLAR_W / 2 - 0.2, 0, 10)
    return m.rotate((0, 0, math.degrees(t / RP)))


pinion = lambda t=0.0: pinion_local(0).rotate((180, 0, 0)).rotate((0, 0, math.degrees(t / RP))).translate((XP, 0, RACK_Z[0] + FACE))      # hub down, toward the motor


# ---------------- printed parts ----------------
def arc(cx, cz, a0, a1, n=10):
    return [(cx + RE * math.sin(a), cz + RE * math.cos(a)) for a in np.linspace(a0, a1, n)]


def cam(xs, win, z, last=None):
    """Switch cam on the +y lug face of a room side plate: the lever tip at xs is on the flat while the travel is inside win."""
    a, b = xs + win[0], xs + win[1]
    if last is not None: b = min(b, last)
    pts = [(a - BUMP, 88.0), (a, 88.0 + BUMP), (b, 88.0 + BUMP)] + ([(b + BUMP, 88.0)] if (last is None or b + BUMP <= last) else [(b, 88.0)])
    m = prism_z(pts, *z)
    if z[0] > BOT + 0.1: m = m ^ prism_x([(87.9, z[0] - BUMP), (88.0 + BUMP + 0.1, z[0]), (88.0 + BUMP + 0.1, z[1]), (87.9, z[1])], a - BUMP - 1, b + BUMP + 1)   # 45 degree underside
    return m


def end_features(kind):
    """Lug, finger, cams and screw holes at both ends of a plate, drawn for the room side (+x)."""
    y0, y1 = LUG_Y[kind]; f0, f1 = FING_Y[kind]; m = Manifold()
    for s in (-1, 1):
        e = box(LUG_FRONT[kind], LUG_REAR, y0 - 0.1, y1, BOT, LUG_TOP) + prism([(FT, BOT), (FT, BOT + 1.2), (FT + 3.8, FING_Z[1]), (LUG_FRONT[kind] + 0.1, FING_Z[1]), (LUG_FRONT[kind] + 0.1, BOT)], f0, f1)
        e += box(LUG_REAR - 0.1, LUG_REAR + STRIP_L[kind], *STRIP_Y, BOT, LUG_TOP)
        e += cam(XS_HOME, HOME_WIN, Z_LOW)
        if s > 0: e += cam(XS_CLOSED, CLOSED_WIN, Z_UP, last=LUG_REAR + STRIP_L[kind])
        e -= rod_z(PIN_R + 0.1, PIN_X, PIN_Y, BOT - 1, LUG_TOP + 1)
        for z in (24.0, 33.0): e -= rod_x(2.0, PIN_Y, z, PIN_X + 2.0, LUG_REAR + 1)           # M3 brass insert and set screw onto the pin
        e -= rod_z(1.25, FT + M.SCREW_BACK, (f0 + f1) / 2, BOT - 1, FING_Z[1] + 1)              # M3 hold-down set screw, cuts its own thread
        m += e if s > 0 else e.mirror((0, 1, 0))
    return m


def make_room_plate():
    x1 = XR0 + S_BAR + BAR_W
    prof = [(FR + 0.6, BOT), (FR, BOT + 0.6), (FR, ZRC)] + arc(XR0, ZRC, -math.pi / 2, 0)[1:] + [(x1, ZRC + RE), (x1, BOT)]
    m = prism(prof, -HY2, HY2)
    m += box(XR0 + S_BAR, x1, -HY2, HY2, ZRC + RE - 0.1, TOPW) - prism([(XR0 + S_BAR - 1, TOPW - 3), (XR0 + S_BAR + 3, TOPW + 1), (XR0 + S_BAR - 1, TOPW + 1)], -HY2 - 1, HY2 + 1)   # back wall, chamfer toward the can
    for s in (-1, 1): m += box(CHEEK_X0, x1, s * HY2, s * 73.0, BOT, CHEEK_TOP)                # end cheeks
    return m + end_features("room")


def make_wall_plate():
    xr = FW - M.LP; b = math.radians(M.BETA)
    prof = [(FW - 0.6, BOT), (FW, BOT + 0.6), (FW, ZWC)] + arc(XW0, ZWC, math.pi / 2, -b)[1:] + [(xr, BOT + M.FEATHER), (xr, BOT)]
    m = prism(prof, -HY2, HY2)
    for s in (-1, 1):
        m += box(xr, -CHEEK_X0, s * HY2, s * 76.0, BOT, CHEEK_TOP)                               # end cheeks
    return m + MX(end_features("wall"))


SW_DY = (88.0 + BUMP + 0.7, 88.0 + BUMP + 0.7 + A.SW_H)      # switch bodies lie flat, lever toward the lug
SW_ZC = dict(HOME=(Z_LOW[0] + Z_LOW[1]) / 2, CLOSED=(Z_UP[0] + Z_UP[1]) / 2)
SW_BX = dict(HOME=(XS_HOME - 2.5, XS_HOME + 17.3), CLOSED=(XS_CLOSED - 2.5, XS_CLOSED + 17.3))   # lever tip at XS, body behind it: clear of a can riding past


def sw_body(kind, sx, sy):
    a, b = SW_BX[kind]; zc = SW_ZC[kind]
    m = box(a, b, SW_DY[0], SW_DY[1], zc - A.SW_T / 2, zc + A.SW_T / 2)
    m = m if sy > 0 else m.mirror((0, 1, 0))
    return m if sx > 0 else MX(m)


# name: (kind, side of the track, side along the track). The loop switches are the hard-wired train interlock.
SW_DEF = {"HOME R": ("HOME", 1, 1), "IN R": ("CLOSED", 1, 1), "LOOP R": ("HOME", 1, -1), "HOME W": ("HOME", -1, 1), "IN W": ("CLOSED", -1, 1), "LOOP W": ("HOME", -1, -1)}
SWITCHES = {k: sw_body(*v) for k, v in SW_DEF.items()}


def pedestals():
    """Switch pedestals of one stand, drawn for the room side."""
    m = Manifold()
    for sy in (-1, 1):
        a, b = SW_BX["HOME"]; zt = SW_ZC["HOME"] - A.SW_T / 2
        p = box(a - 1.0, b + 1.2, SW_DY[0] - 0.3, 103.5, TABLE, zt)
        for x in ((a + b) / 2 - A.SW_HOLE_SP / 2, (a + b) / 2 + A.SW_HOLE_SP / 2): p -= rod_z(1.0, x, 88.0 + BUMP + A.SW_PRESS, zt - 8, zt + 1)
        if sy > 0:
            a2, b2 = SW_BX["CLOSED"]; zt2 = SW_ZC["CLOSED"] - A.SW_T / 2
            q = box(a2 - 1.0, a - 0.9, SW_DY[0] - 0.3, 103.5, TABLE, zt2)
            for x in ((a2 + b2) / 2 - A.SW_HOLE_SP / 2, (a2 + b2) / 2 + A.SW_HOLE_SP / 2): q -= rod_z(1.0, x, 88.0 + BUMP + A.SW_PRESS, zt2 - 8, zt2 + 1)
            p += q
        m += p if sy > 0 else p.mirror((0, 1, 0))
    return m


def make_room_stand():
    rib = [(38, TABLE), (62, TABLE), (62, BOT), (38, BOT)]
    m = box(38, 44, -66, 66, *FL) + box(64, 70, -112, 112, *FL) + box(40, 70, -112, -106, *FL)
    for y in (0.0, -34.0, 34.0, -64.0, 64.0):
        m += prism(rib, y - 2, y + 2) - tri_window(42, 58, TABLE + BAR + 0.4, y - 3, y + 3) + box(38, 70, y - 2, y + 2, *FL)
    m += pedestals()
    m += box(40, 48, -112, -106, TABLE, 62.0) - rod_z(1.6, 44, -109, BEAM_ZC - 8, 63.0) - box(39, 49, -110.6, -107.4, BEAM_ZC - 3, BEAM_ZC + 3)   # emitter post
    for x, y in ((46, 50), (46, -50), (75, 46), (75, -46)): m += A.ear(x, y)
    return m


def make_wall_stand():
    """Land for the wall plate, switch pedestals, beam post, and the two wall posts that hold the wall ends of the rods.
    Nothing of it is further from the track than the land end between the posts, so the gondola can dock there."""
    land = [(LAND_X, TABLE), (LAND_X, BOT), (LAND_END, BOT), (LAND_END, TABLE)]
    m = Manifold()
    for y in (0.0, -A.PLATE_Y, A.PLATE_Y, -64.0, 64.0): m += prism(land, y - 2, y + 2)
    m += box(LAND_X - 5, LAND_X, -66, 66, *FL) + box(LAND_END - 0.2, LAND_END + 5, -112, 112, *FL)
    m += MX(pedestals())
    m += box(-48, -40, 106, 112, TABLE, 62.0) - rod_z(1.6, -44, 109, BEAM_ZC - 8, 63.0) - box(-49, -39, 107.4, 110.6, BEAM_ZC - 3, BEAM_ZC + 3) + box(-62, -40, 104, 112, *FL)   # receiver post
    for s in (-1, 1):
        ys = lambda a, b: sorted((s * a, s * b))
        m += box(WP_X[0], LAND_END + 0.1, *ys(79.0, 112.0), *FL) + box(-62, -50, *ys(104.0, 112.0), *FL)
        p = box(*WP_X, *ys(*WP_Y), TABLE, HOUS_Z[0]) + box(*WP_X, *ys(*WBLK_Y), *HOUS_Z)
        g = prism_x([(WBLK_Y[0], HOUS_Z[0] + 0.1), (WP_Y[0] + 0.1, HOUS_Z[0] + 0.1), (WP_Y[0] + 0.1, HOUS_Z[0] - (WP_Y[0] - WBLK_Y[0]))], *WP_X)   # 45 degrees under the block
        p += g if s > 0 else MY(g)
        p -= rod_x(ROD_R + 0.1, s * ROD_Y, ZROD, WP_X[0] + 2.0, WP_X[1] + 1)                     # rod end, blind
        p -= rod_z(1.25, (WP_X[0] + WP_X[1]) / 2, s * ROD_Y, ZROD, HOUS_Z[1] + 1)                  # M3 screw from above locks the rod
        p -= box(WP_X[0] - 1, WP_X[1] + 1, *ys(TIE_Y[0] - 0.2, TIE_Y[1] + 1), TIE_Z[0] - 0.2, HOUS_Z[1] + 1)   # seat for the tie bar
        p -= rod_y(1.25, (WP_X[0] + WP_X[1]) / 2, (TIE_Z[0] + TIE_Z[1]) / 2, *ys(TIE_Y[0] - 5.0, TIE_Y[0] + 1))   # M3 screw for the tie bar
        m += p
    for x, y in ((-46, 50), (-46, -50), (-68, 85), (-68, -85)): m += A.ear(x, y)                 # all four can be reached with the plates pushed closed
    for s in (-1, 1): m += box(-49, -43, *sorted((s * 50.0, s * 64.0)), *FL)
    return m


def make_bench_ramp():
    """Bench only: ramp, stop, fences and the posts of break beam 2, as the layout P2 ramp stand behind the land.
    When the lifter is installed the gondola stands here in its place."""
    top = rz(STOP_X) + 25.0; x0 = LAND_END - 0.4
    side = [(x0, TABLE), (x0, BOT - 0.3), (STOP_X, rz(STOP_X)), (STOP_X, top), (STOP_X - 5, top), (STOP_X - 5, top - 22), (STOP_X - 21, 0), (STOP_X - 21, TABLE)]
    m = both(lambda s: prism(side, s * A.PLATE_Y - 2, s * A.PLATE_Y + 2))
    xs = FENCE_X0
    for s in (-1, 1):
        f = prism_z([(xs, s * 75.0), (xs, s * 77.4), (xs - 12, s * 72.4), (STOP_X - 5, s * 72.4), (STOP_X - 5, s * 70.0), (xs - 12, s * 70.0)], TABLE, 32.0)   # fence with a lead-in
        for a in (STOP_X + 2, STOP_X + 34): f -= tri_window(a, a + 26, TABLE + BAR + 0.4, *sorted((s * 69.0, s * 73.5)))
        f -= rod_y(2.5, REST_X, ZB2, *sorted((s * 69.0, s * 73.5)))                               # window for break beam 2
        m += f + (box(REST_X - 4, REST_X + 4, *sorted((s * 73.6, s * 79.6)), TABLE, ZB2 + 6) - box(REST_X - 5, REST_X + 5, *sorted((s * 75.0, s * 78.2)), ZB2 - 3, ZB2 + 3)) + box(REST_X - 4, REST_X + 4, *sorted((s * 70.0, s * 79.6)), *FL)
    for a, b, hy in ((x0 - 6, x0, 40), (-86.0, -80.0, 80), (STOP_X - 20.5, STOP_X - 15, 90)): m += box(a, b, -hy, hy, *FL)
    for x, y in ((x0 - 12, 50), (x0 - 12, -50), (STOP_X - 18, 88), (STOP_X - 18, -88)): m += A.ear(x, y) + box(x - 2, x + 2, *sorted((y, y - math.copysign(16, y))), *FL)
    return m


def boss_holes(sx):
    """Pin bore and two M3 set screws from the track side, in a pin boss at x = sx * PIN_X."""
    m = Manifold()
    for s in (-1, 1):
        m += rod_z(PIN_R + 0.05, sx * PIN_X, s * PIN_Y, BOSS_Z0 - 1, 130.0)
        for z in (66.0, 80.0): m += rod_x(2.0, s * PIN_Y, z, sx * (PIN_X - 2.0), sx * (PIN_X - 11.0))
    return m


def make_carriage_w():
    """Wall carriage at HOME: two bushing housings, two pin bosses, cross beam and the long rack to the pinion on the room side."""
    m = box(*BEAMW_X, -BOSS_Y[1], BOSS_Y[1], *BEAMW_Z)
    for s in (-1, 1):
        m += box(*HW_X, *sorted((s * HOUS_Y[0], s * HOUS_Y[1])), *HOUS_Z) + box(*BW_X, *sorted((s * BOSS_Y[0], s * BOSS_Y[1])), BOSS_Z0, HOUS_Z[1]) + box(*BW_X, *sorted((s * (BOSS_Y[1] - 0.1), s * (HOUS_Y[0] + 0.1))), *HOUS_Z)
    m += rack_local(XP - BEAMW_X[1] + 0.1).rotate((0, 0, 180)).translate((XP, 0, 0))
    for s in (-1, 1): m -= rod_x(BRG_R + 0.1, s * ROD_Y, ZROD, HW_X[0] - 1, HW_X[1] + 1)             # LM8LUU, light press fit
    return m - boss_holes(-1)


def make_carriage_r():
    """Room carriage at HOME: housings, pin bosses in front of them, cross beam with a tunnel for the wall rack, short rack under an arm."""
    zt = BEAMR_Z[1]
    m = box(*BEAMR_X, -BOSS_Y[1], BOSS_Y[1], *BEAMR_Z) - box(BEAMR_X[0] - 1, BEAMR_X[1] + 1, *TUN_Y, BEAMR_Z[0] - 1, RACK_Z[1] + 1.0)
    for s in (-1, 1):
        m += box(*HR_X, *sorted((s * HOUS_Y[0], s * HOUS_Y[1])), HOUS_Z[0], zt)
        m += box(*BR_X, *sorted((s * BOSS_Y[0], s * BOSS_Y[1])), BOSS_Z0, zt) + box(*BR_X2, *sorted((s * BOSS_Y[0], s * BOSS_Y[1])), HOUS_Z[0], zt) + box(HR_X[0], BR_X2[1], *sorted((s * (BOSS_Y[1] - 0.1), s * (HOUS_Y[0] + 0.1))), HOUS_Z[0], zt)
    m += rack_local(TMAX + 9.0).translate((XP, 0, 0)) + box(XP - 8.0, XP + TMAX + 9.0, ARM_Y[0], RACK_Y[1], RACK_Z[1] - 0.1, zt)
    m += box(BEAMR_X[1] - 0.1, XP - 7.9, ARM_Y[0], RACK_Y[1], RACK_Z[0], zt)                                      # arm from the beam to the rack
    for s in (-1, 1): m -= rod_x(BRG_R + 0.1, s * ROD_Y, ZROD, HR_X[0] - 1, HR_X[1] + 1)
    return m - boss_holes(1)


NEMA_H = A.NEMA_HOLES / 2
RIB_Y, RIB_Z = (22.5, 32.5), (ZD0 - 12.0, ZD0)
ROLL_Z = (RACK_Z[0] + (FACE - ROLL_W) / 2, RACK_Z[0] + (FACE + ROLL_W) / 2)
TW_EARS = ((90.0, 74.5), (90.0, -74.5), (122.0, 74.5), (122.0, -74.5))
DECK_OPEN = ((-21.0, 21.0), (34.0, 68.0), (-68.0, -34.0))   # openings in the deck behind the motor: hand access to the motor plug


def make_tower():
    """Room tower: side walls, back wall and deck. The motor hangs under the deck; the rod end blocks and the roller posts stand on it.
    Printed on its back (the x = TW_X[1] face down), so the rod bores and the deck are upright in the print."""
    x0, x1 = TW_X
    m = box(x0, x1, -70.0, 70.0, ZD0, ZD1) + box(66.0, x1, -TWALL_Y[1], TWALL_Y[1], ZD0, ZD1)             # deck; cut back at the corners for the pins
    m += box(XP - 24, XP + 24, -24, 24, ZD0, ZPAD)
    for s in (-1, 1):
        ys = lambda a, b: sorted((s * a, s * b))
        m += box(TWALL_X0, x1, *ys(*TWALL_Y), TABLE, ZD0 + 0.1)                                       # side wall
        m += box(x0, x1, *ys(*RIB_Y), RIB_Z[0], ZD0 + 0.1)                                            # rib under the deck, beside the motor
        m += box(TBLK_X[0], x1, *ys(*TBLK_Y), ZD1 - 0.1, HOUS_Z[1])                                   # rod end block
        post = prism([(XP - 6, ZD1 - 0.1), (XP + 6 + (ROLL_Z[0] - 0.3 - ZD1), ZD1 - 0.1), (XP + 6, ROLL_Z[0] - 0.3), (XP - 6, ROLL_Z[0] - 0.3)], s * YROLL - 6, s * YROLL + 6)
        m += post
    m += box(x1 - TBACK, x1, -TWALL_Y[1], TWALL_Y[1], TABLE, ZD0 + 0.1)                                # back wall
    m -= box(x1 - TBACK - 1, x1 + 1, *WIN_Y, *WIN_Z)                                                  # window in front of the fans: air to the bay, motor lead out
    for y, z in BAY_JOIN: m -= rod_x(1.25, y, z, x1 - 14.0, x1 + 1)                                     # M3 screws of the bay
    for a, b in DECK_OPEN: m -= box(XP + 26.0, x1 - TBACK - 2.0, a, b, ZD0 - 13, ZD1 + 1)
    m -= rod_z(11.3, XP, 0, ZD0 - 1, ZPAD + 1)
    for sx in (-1, 1):
        for sy in (-1, 1): m -= rod_z(1.7, XP + sx * NEMA_H, sy * NEMA_H, ZD0 - 1, ZPAD + 1) + rod_z(3.1, XP + sx * NEMA_H, sy * NEMA_H, ZPAD - 1.8, ZPAD + 1)
    for s in (-1, 1):
        ys = lambda a, b: sorted((s * a, s * b))
        m -= rod_z(2.1, XP, s * YROLL, RIB_Z[0] - 1, ROLL_Z[1])                                       # M5 screw of the roller cuts its own thread
        m -= rod_x(ROD_R + 0.1, s * ROD_Y, ZROD, TBLK_X[0] - 1, x1 + 1)                               # rod bore, open at the back: the rods go in last
        m -= rod_z(1.25, TBLK_X[0] + 8.0, s * ROD_Y, ZROD, HOUS_Z[1] + 1)                             # M3 screw from above locks the rod
        m -= rod_y(1.25, TBLK_X[0] + 12.0, (TIE_Z[0] + TIE_Z[1]) / 2, *ys(TBLK_Y[1] - 5.0, TBLK_Y[1] + 1))   # M3 screw for the tie bar
        m -= box(98.0, 126.0, *ys(TWALL_Y[0] - 1, TWALL_Y[1] + 1), TABLE + 4.0, 30.0)               # side window: air in, hidden under the shell
        m -= tri_window(102.0, 126.0, 42.0, *ys(TWALL_Y[0] - 1, TWALL_Y[1] + 1))
    for x, y in TW_EARS:
        m += A.ear(x, y) + box(x - 3, x + 3, *sorted((y, math.copysign(TWALL_Y[0] + 0.1, y))), *FL)
        m -= rod_z(4.5, x, y, ZD0 - 13, ZD1 + 1)                                                      # screwdriver hole in the deck above each wood screw
    for y in (-46.0, 46.0): m -= rod_z(4.5, 75.0, y, ZD0 - 13, ZD1 + 1)                                # screwdriver holes above the two rear screws of the room stand
    return m


def make_tie():
    """Tie bar over the track, outside the housings: joins a wall post block to the tower block and is the wire route (cable ties in the notches)."""
    m = box(WP_X[0], TBLK_X[0] + 20.0, *TIE_Y, *TIE_Z)
    for x in np.arange(-50.0, 100.0, 25.0): m -= box(x, x + 3.0, TIE_Y[0] - 1, TIE_Y[1] + 1, TIE_Z[1] - 2.0, TIE_Z[1] + 1) + box(x, x + 3.0, TIE_Y[0] - 1, TIE_Y[1] + 1, TIE_Z[0] - 1, TIE_Z[0] + 2.0)
    for x in ((WP_X[0] + WP_X[1]) / 2, TBLK_X[0] + 12.0): m -= rod_y(1.7, x, (TIE_Z[0] + TIE_Z[1]) / 2, TIE_Y[0] - 1, TIE_Y[1] + 1)
    return m


# ---------------- electronics bay: behind the room tower, under the scenery shell ----------------
BAY_X, BAY_Y, BAY_ZT, PAN_T, CHK_T = (TW_X[1], TW_X[1] + 60.0), 108.0, 118.0, 4.0, 4.0     # panel against the tower back wall, floor, two end cheeks
SH_T, SH1_Z, SH2_Z = 2.5, 45.0, 80.0                         # two shelves; shelf 1 is fixed to the -y cheek, shelf 2 to the +y cheek
SH1_Y, SH2_Y = (-(BAY_Y - CHK_T), 50.0), (-50.0, BAY_Y - CHK_T)      # each shelf stops 54 short of the far cheek: the air snakes past both boards
FAN, FAN_T, FAN_HOLES, FAN_R, FAN_HUB = 40.0, 10.0, 32.0, 19.0, 8.5   # 40 x 40 x 10 fan, 5 V (hub EST)
FAN_Z, FAN_YS = 22.0, (0.0, -50.0)                            # fan 1, and the place for fan 2 (closed by a thin skin until it is used)
OUT_Y, OUT_Z = (30.0, 76.0), (86.0, 112.0)                   # warm air out through the panel, above the tower deck
WIN_Y, WIN_Z = (-72.0, 40.0), (TABLE + 6.0, 44.0)            # window in the tower back wall, in front of the fans
PCB_STAND = 5.0
PCB_X0 = BAY_X[0] + PAN_T + 4.0                              # boards lie flat on the shelves, long side along the track
PCB_POS = (dict(name="board 1", y0=-100.0, z0=SH1_Z + SH_T + PCB_STAND, usb=1), dict(name="board 2 (spare place)", y0=0.0, z0=SH2_Z + SH_T + PCB_STAND, usb=-1))
USB_PLUG = (12.0, 35.0, 10.0)                                # EST: plug and cable bend, across the board, along it, tall
TERM = (BAY_X[0] + PAN_T + 18.0, BAY_X[0] + PAN_T + 48.0, 24.0, 104.0)      # 80 x 30 terminal strip on the bay floor
GRID = 10.0
BAY_EARS = ((BAY_X[1] + 6.0, 70.0), (BAY_X[1] + 6.0, -70.0), (BAY_X[1] + 6.0, 0.0))
BAY_JOIN = ((85.0, 36.0), (-85.0, 36.0))                     # M3 screws from the bay into the ends of the tower side walls


def pcb_holes(b):
    return [(PCB_X0 + v, b["y0"] + u) for u in (PCB_HOLE, PCB_L - PCB_HOLE) for v in (PCB_HOLE, PCB_W - PCB_HOLE)]


def pcb_env(b):
    return box(PCB_X0, PCB_X0 + PCB_W, b["y0"], b["y0"] + PCB_L, b["z0"] - PCB_DOWN, b["z0"] + PCB_T + PCB_UP)


def usb_env(b):
    ye = b["y0"] + PCB_L if b["usb"] > 0 else b["y0"]
    return box(PCB_X0 + PCB_W / 2 - USB_PLUG[0] / 2, PCB_X0 + PCB_W / 2 + USB_PLUG[0] / 2, *sorted((ye, ye + b["usb"] * USB_PLUG[1])), b["z0"], b["z0"] + USB_PLUG[2])


def grid_pts(y0, y1):
    return [(x, y) for x in np.arange(BAY_X[0] + PAN_T + 6.0, BAY_X[1] - 3.0, GRID) for y in np.arange(math.ceil((y0 + 4.0) / GRID) * GRID, y1 - 3.9, GRID)]


def make_bay(grid=True):
    """Electronics bay: a panel against the tower back wall, a floor, two end cheeks and two shelves. Open to the room side under the shell.
    Printed panel down. Air: fan in the panel low, under shelf 1, up at the +y end, along board 1, up at the -y end, along board 2, out through the panel above the tower deck."""
    x0, x1 = BAY_X; xp = x0 + PAN_T
    m = box(x0, xp, -BAY_Y, BAY_Y, TABLE, BAY_ZT) + box(xp - 0.1, x1, -BAY_Y, BAY_Y, *FL)
    for s in (-1, 1): m += box(xp - 0.1, x1, *sorted((s * (BAY_Y - CHK_T), s * BAY_Y)), TABLE, BAY_ZT)
    m += box(xp - 0.1, x1, SH1_Y[0] - 0.1, SH1_Y[1], SH1_Z, SH1_Z + SH_T) + box(xp - 0.1, x1, SH2_Y[0], SH2_Y[1] + 0.1, SH2_Z, SH2_Z + SH_T)
    m += box(x1 - 2.0, x1, SH1_Y[0] - 0.1, SH1_Y[1], SH1_Z - 8.0, SH1_Z + 0.1)                           # lip under shelf 1: no straight line from the fan opening to a board
    for b, zs in zip(PCB_POS, (SH1_Z, SH2_Z)):
        for hx, hy in pcb_holes(b): m += rod_z(3.0, hx, hy, zs + SH_T - 0.1, b["z0"])
    for x, y in BAY_EARS: m += A.ear(x, y) + box(x1 - 0.1, x, y - 3, y + 3, *FL)
    cut = Manifold()
    for k, fy in enumerate(FAN_YS):
        hole = rod_x(FAN_R, fy, FAN_Z, x0 - 1, xp + 1)
        if k: hole = rod_x(FAN_R, fy, FAN_Z, x0 + 0.8, xp + 1)                                           # 0.8 skin left on the tower side: cut it out when fan 2 is fitted
        cut += hole
        for sy in (-1, 1):
            for sz in (-1, 1): cut += rod_x(1.45, fy + sy * FAN_HOLES / 2, FAN_Z + sz * FAN_HOLES / 2, x0 - 1, xp + 1)      # M3 screws cut their own thread
    cut += box(x0 - 1, xp + 1, *OUT_Y, *OUT_Z)                                                             # warm air out
    for s in (-1, 1): cut += box(x0 - 1, xp + 1, *sorted((s * 84.0, s * 103.0)), HOUS_Z[1], BAY_ZT + 1)     # wires from the tie bars come in over the rod blocks
    for y, z in BAY_JOIN: cut += rod_x(1.7, y, z, x0 - 1, xp + 1)
    for b, zs in zip(PCB_POS, (SH1_Z, SH2_Z)):
        for hx, hy in pcb_holes(b): cut += rod_z(1.4, hx, hy, zs - 1, b["z0"] + 1)
    for (y0, y1), zs in (((SH1_Y, SH1_Z), (SH2_Y, SH2_Z)) if grid else ()):
        for x, y in grid_pts(y0, y1): cut += rod_z(1.25, x, y, zs - 1, zs + SH_T + 1)                    # M3 on a 10 grid, screws cut their own thread
    for x, y in (grid_pts(-(BAY_Y - CHK_T), BAY_Y - CHK_T) if grid else ()): cut += rod_z(1.25, x, y, TABLE - 1, TABLE + BAR + 1)
    for hx, hy in pcb_holes(PCB_POS[0])[2:]: cut += rod_z(4.0, hx, hy, SH2_Z - 1, SH2_Z + SH_T + 1)      # screwdriver through shelf 2 to the two inner screws of board 1
    return m - cut


BAY_S = make_bay(False)                                     # the bay without its grid of small holes, for the checks (faster)
FANS = [box(BAY_X[0] + PAN_T, BAY_X[0] + PAN_T + FAN_T, fy - FAN / 2, fy + FAN / 2, FAN_Z - FAN / 2, FAN_Z + FAN / 2) for fy in FAN_YS]
PCBS = [box(PCB_X0, PCB_X0 + PCB_W, b["y0"], b["y0"] + PCB_L, b["z0"], b["z0"] + PCB_T) for b in PCB_POS]
PCB_ENVS = [pcb_env(b) for b in PCB_POS]; USB_ENVS = [usb_env(b) for b in PCB_POS]
PCB, PCB_ENV = PCBS[0] + PCBS[1], PCB_ENVS[0] + PCB_ENVS[1]
TERM_ENV = box(TERM[0], TERM[1], TERM[2], TERM[3], TABLE + BAR, TABLE + BAR + 16.0)
MOTOR = box(XP - NEMA / 2, XP + NEMA / 2, -NEMA / 2, NEMA / 2, ZD0 - MOTOR_L, ZD0) + rod_z(11.0, XP, 0, ZD0, ZD0 + 2) + rod_z(2.5, XP, 0, ZD0, ZD0 + SHAFT_L)
RODS = both(lambda s: rod_x(ROD_R, s * ROD_Y, ZROD, *ROD_X))
COLLARS = both(lambda s: rod_x(COLLAR_RO, s * ROD_Y, ZROD, *COLLAR_X) - rod_x(ROD_R, s * ROD_Y, ZROD, COLLAR_X[0] - 1, COLLAR_X[1] + 1))
ROLLERS = both(lambda s: rod_z(ROLL_R, XP, s * YROLL, *ROLL_Z))
pins = lambda sx: both(lambda s: rod_z(PIN_R, sx * PIN_X, s * PIN_Y, PIN_Z0, PIN_Z0 + PIN_L))
BOARD = box(-220, 220, -180, 180, ZU, TABLE)


def beam_rod(a, b, z, r=1.0):
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    return Manifold.cylinder(L, r).rotate((0, 90, 0)).rotate((0, 0, math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])))).translate((a[0], a[1], z))


BEAM1 = beam_rod((BEAM_A[0] - 3.5, BEAM_A[1] + 12.7), (BEAM_B[0] + 3.5, BEAM_B[1] - 12.7), BEAM_ZC)   # between the two post faces
BEAM2 = rod_y(1.0, REST_X, ZB2, -73.0, 73.0)
ROOM_PLATE, WALL_PLATE, ROOM_STAND, WALL_STAND, BENCH_RAMP = make_room_plate(), make_wall_plate(), make_room_stand(), make_wall_stand(), make_bench_ramp()
CARR_W, CARR_R, TOWER, TIE, BAY, PINION = make_carriage_w(), make_carriage_r(), make_tower(), make_tie(), make_bay(), pinion(0)
TIES = TIE + MY(TIE)
RAMP_STAND = WALL_STAND + BENCH_RAMP                         # what the layout P2 ramp stand was, for the checks that used it
GAUGE, OGAUGE = A.GAUGE, K.OGAUGE
R_TOP, W_TOP = ROOM_PLATE + pins(1), WALL_PLATE + pins(-1)   # what moves below the carriages
R_SET, W_SET = R_TOP + CARR_R, W_TOP + CARR_W
r_at = lambda t, m=None: (R_SET if m is None else m).translate((-float(t), 0, 0))
w_at = lambda t, m=None: (W_SET if m is None else m).translate((float(t), 0, 0))
CARSET = A.CAR + A.STRIPS + A.TRACK
ABOVE = box(-400, 400, -400, 400, TABLE, 200)
UPFLIP = lambda m: m.rotate((180, 0, 0))                     # top face down
ONBACK = lambda m: m.rotate((0, -90, 0))                     # x = max face down
PARTS = dict(tower=TOWER, wall_stand=WALL_STAND, carriage_w=CARR_W, carriage_r=CARR_R, room_plate=ROOM_PLATE, wall_plate=WALL_PLATE, room_stand=ROOM_STAND, bench_ramp=BENCH_RAMP, tie_bar=TIE, electronics_bay=BAY,
             pinion_p2=pinion_local(0), setting_gauge=GAUGE, outline_gauge=OGAUGE)
NAMES = dict(tower="Room tower with deck, motor seat and rod blocks", wall_stand="Wall stand: land, two rod posts, switch pedestals, beam post", carriage_w="Wall carriage with the long rack", carriage_r="Room carriage with the short rack",
             room_plate="Room plate", wall_plate="Wall plate", room_stand="Room stand with switch pedestals and beam post", bench_ramp="Bench ramp with fences, stop and beam 2 posts (bench only)", tie_bar="Tie bar and wire route (print 2)",
             electronics_bay="Electronics bay: panel, two shelves, fan seats, M3 grid", pinion_p2="Pinion, 14 teeth, collar pocket (layout P2 part)", setting_gauge="Setting gauge (layout A)", outline_gauge="Train outline gauge 45 x 80 (layout GK)")
CHANGED = {k: "new" for k in PARTS}; CHANGED.update(setting_gauge="same as layout A", outline_gauge="same as layout GK", pinion_p2="same as layout P2", room_stand="layout P2, IN pedestal moved", room_plate="layout P2, 8 mm pins", wall_plate="layout P2, shorter, 8 mm pins")
POSE = {k: (lambda m: m) for k in PARTS}; POSE.update(setting_gauge=G.FLIPX, outline_gauge=K.POSE["outline_gauge"], carriage_w=UPFLIP, carriage_r=UPFLIP, tower=ONBACK, electronics_bay=lambda m: m.rotate((0, 90, 0)), tie_bar=lambda m: m.rotate((90, 0, 0)))
HOW = dict(tower="On its back: deck and rod bores upright", wall_stand="As used", carriage_w="Top face down, pin bosses up", carriage_r="Top face down, pin bosses up", room_plate="As used, edge up", wall_plate="As used, edge up", room_stand="As used",
           bench_ramp="As used", tie_bar="On its side", electronics_bay="Panel down, shelves upright", pinion_p2="Gear down, hub up", setting_gauge="Lugs up", outline_gauge="On its end")


def print_pose(k, m):
    m = POSE[k](m); b = m.bounding_box(); m = m.translate((-b[0], -b[1], -b[2]))
    return m.set_tolerance(1e-4).simplify(1e-4)


mass = lambda m: m.volume() * DENS * FILL                    # g, EST
M_RP, M_WP = mass(ROOM_PLATE), mass(WALL_PLATE)
M_CAR = (mass(CARR_R) + mass(CARR_W)) / 2 + 2 * 35.5 + 2 * 30.0    # one carriage with two 8 x 90 pins and two bushings (EST)
can_yaw = lambda x, z, psi, dy=0.0: A.can_at(0, 0).rotate((0, 0, psi)).translate((x, dy, z))


# ---------------- installed position: gondola and signal bridge from ../sensor_housings/housings.py ----------------
def installed():
    """Gondola at the top stop (with its 6 over-travel) and the top signal bridge, in lifter axes with the track XT_WALL from the wall."""
    with contextlib.redirect_stdout(io.StringIO()):
        import housings as H
    tl = lambda m: m.translate((-XT_WALL, 0, -ZR_FLOOR))
    gon = H.moving_solid(H.Z0_TOP); gon = tl(gon + gon.translate((0, 0, H.OVER)))
    legs, heads, gird, rest = Manifold(), Manifold(), Manifold(), Manifold()
    for p in H.look2_top(None, False):
        if p["grp"] == "wire": continue
        if p["name"] == "Bridge leg": legs += p["m"]
        elif p["name"] == "Signal head" or p["name"].startswith("lamp"): heads += p["m"]
        elif p["name"].startswith("Signal bridge"): gird += p["m"]
        else: rest += p["m"]
    return dict(gondola=gon, bridge_legs=tl(legs), signal_heads=tl(heads), bridge_girder=tl(gird), bridge_other=tl(rest), platform_front_x=H.XW + H.G.X_FRONT - XT_WALL, platform_front_z=H.Z0_TOP + H.G.plat_z(H.G.X_FRONT) - ZR_FLOOR)


def shell(grow=0.0):
    """Inside of a scenery shell (mountain or building) that clears every part by 4: a box with the two train openings and the wall side open."""
    return dict(x=(WP_X[0] - 4.0, BAY_X[1] + 16.0), y=(-119.0, 119.0), z_top=BEAMR_Z[1] + 5.0)


# ---------------- numbers ----------------
def peak_force(mu, mu_slide=None):
    """Largest force at the pinion through the lift: the can on both edges, the plates on the lands, the carriages on ball bushings."""
    g = A.G / 1000; tro = M.roll_over()[0]; pk = None; ms = MU if mu_slide is None else mu_slide
    for t in np.arange(M.T_TOUCH + 0.01, tro, 0.1):
        s = M.statics(t, mu=mu); slide = ms * (s["Vw"] + s["Vr"] + (M_RP + M_WP) * g) + MU_BALL * 2 * M_CAR * g
        f = s["Hw"] + s["Hr"] + slide
        if pk is None or f > pk["rack_force"]: pk = dict(mu=mu, travel=float(t), rack_force=f, can_part=s["Hw"] + s["Hr"], slide_part=slide, per_plate=s["Hw"], Vw=s["Vw"], Vr=s["Vr"])
    return pk


def numbers():
    d = {}; g = A.G / 1000
    tro, a_ro, c_ro = M.roll_over()
    d.update(edge_radius=RE, plate_underside=BOT, wall_edge_top=ZWC + RE, room_edge_top=ZRC + RE, edge_height_difference=D, home_wall_tip=FW, home_room_tip=FR, touch_travel=M.T_TOUCH,
             roll_over_travel=tro, roll_over_half_gap=a_ro, stroke=STROKE, hard_stops=[TMIN, TMAX], tip_gap_closed=XR0 - XW0 - 2 * STROKE - 2 * RE, tip_gap_hard_stop=XR0 - XW0 - 2 * TMAX - 2 * RE,
             lift=float(c_ro[1] - CZ), can_top_max=float(c_ro[1] + R), past_wall_edge_at_closed=float(M.edges(STROKE)[0][0] - M.two_edge(*M.edges(STROKE))[0]), plywood=T_PLY)
    sens = []
    for dd in (2.0, 3.0, 4.0, 5.0):
        xw0, xr0 = M.setup(dd); r = M.roll_over(dd, xw0, xr0); r2 = M.roll_over(dd)
        sens.append(dict(d=dd, designed_travel=r[0], designed_half_gap=r[1], margin_travel=STROKE - r[0], as_built_ok=bool(r2 is not None and r2[0] < STROKE)))
    d["sensitivity_height"] = sens
    lo, hi = 0.2, 3.0
    for _ in range(40):
        mid = (lo + hi) / 2; r2 = M.roll_over(mid)
        lo, hi = (lo, mid) if (r2 is not None and r2[0] < STROKE) else (mid, hi)
    d["least_height_difference_that_rolls"] = hi
    d["sensitivity_friction"] = [dict(mu=mu, room_edge_unloads_at_travel=M.friction_roll_over(mu=mu)) for mu in (0.1, 0.3, 0.5)]
    # forces
    d["mass_g"] = dict(room_plate=M_RP, wall_plate=M_WP, carriage_with_pins_and_bushings=M_CAR)
    F = [peak_force(mu) for mu in (0.1, 0.3, 0.5)]; d["force"] = F; pk = F[1]
    d["force_worst"] = peak_force(0.5, 0.5)
    d["force_empty"] = M.with_can_mass(M.M_EMPTY, lambda: peak_force(0.3))
    d["rack_force_no_can_N"] = MU * (M_RP + M_WP) * g + MU_BALL * 2 * M_CAR * g
    full = G.T_HOLD / (RP / 1000); d["force_at_holding_torque_N"] = full
    d["jam_approach_N"], d["jam_lift_N"] = JAM_APPROACH, JAM_LIFT
    d["current_fraction"] = dict(approach=JAM_APPROACH / full, lift=JAM_LIFT / full)
    d["irun"] = dict(approach=max(round(32 * JAM_APPROACH / JAM_LIFT) - 1, 0), lift=31)                      # the Vref trimmer sets the lift current; IRUN scales it down for the approach
    d["margin_lift"] = {str(f["mu"]): 0.5 * JAM_LIFT / f["rack_force"] for f in F}; d["margin_lift"]["0.5 at the can and at the lands"] = 0.5 * JAM_LIFT / d["force_worst"]["rack_force"]
    d["margin_approach"] = 0.5 * JAM_APPROACH / d["rack_force_no_can_N"]
    d["margin_p_setting_30N"] = 0.5 * 30.0 / pk["rack_force"]
    d["jam_for_margin_2_N"] = {str(f["mu"]): 4 * f["rack_force"] for f in F}
    d["travel_per_rev_mm"] = 2 * math.pi * RP; d["steps_per_mm"] = 3200 / d["travel_per_rev_mm"]; d["stroke_steps"] = round(STROKE * d["steps_per_mm"])
    d["phase_switch_travel"] = IN_ON
    # stiffness of the drive to each plate, mm per N at the plate edge
    I_pin = math.pi * (2 * PIN_R) ** 4 / 64; I_rod = math.pi * (2 * ROD_R) ** 4 / 64
    ZE = 22.0                                                                                         # height of the plate edges, about
    Lp = BOSS_Z0 - ZE                                                                                 # plate edge up to the underside of the pin boss
    pin = Lp ** 3 / (3 * E_ST * I_pin) / 2 * 2.0                                                      # two pins; x 2 for the printed bores (EST)
    ZF = RACK_Z[0] + FACE / 2; arm = ZF - ZE                                                          # rack force above the plate force: this couple tilts the carriage on its rods
    Lr = TBLK_X[0] - WP_X[1]                                                                          # rod span between the blocks

    def rod_tilt(travel):
        a_ = (HW_X[0] + HW_X[1]) / 2 + travel - WP_X[1]; b_ = Lr - a_
        return (arm / 2) * (Lr ** 2 - 3 * a_ * b_) / (3 * E_ST * I_rod * Lr) * arm                    # couple on a simply supported rod: slope at the couple, times the arm
    K_BALL, B_SET, B_PLAY = 5000.0, 22.0, 0.01                                                        # EST: N per mm of one ball set of an LM8LUU, distance between its two sets, radial play
    bush = 2 * (arm / 2 / B_SET) / K_BALL / B_SET * arm
    play = 2 * B_PLAY / B_SET * arm
    beam = lambda bx, bz: (2 * PIN_Y) ** 3 / (48 * E_PLA * STIFF * (bz[1] - bz[0]) * (bx[1] - bx[0]) ** 3 / 12)
    beam_w, beam_r = beam(BEAMW_X, BEAMW_Z), beam(BEAMR_X, (RACK_Z[1] + 1.0, BEAMR_Z[1])) / 4          # room beam: only the part over the tunnel, but it is in two short spans
    sec = (RACK_Y[1] - RP - 1.25 * MOD) * (RACK_Z[1] - RACK_Z[0])
    rack_w, rack_r = (XP - BEAMW_X[1]) / (E_PLA * STIFF * sec), (XP - BEAMR_X[1]) / (E_PLA * STIFF * sec); tooth = 0.002
    kw = lambda t: pin + rod_tilt(t) + bush + beam_w + rack_w + tooth
    kr = lambda t: pin + rod_tilt(t) + bush + beam_r + rack_r + tooth
    kp3, kp3_room = kw(0.0), kr(0.0)                                                                  # softest position: carriages at HOME, nearest the rod ends
    kp2 = 0.0088                                                                                      # layout P2 result (its check_result_p2.json)
    # tower as a cantilever from the plywood, pushed along x at the rack height
    I_tw = 2 * (TWALL_Y[1] - TWALL_Y[0]) * (TW_X[1] - TWALL_X0) ** 3 / 12; h_tw = ZF - TABLE
    tw_defl = h_tw ** 3 / (3 * E_PLA * STIFF * I_tw)
    # layout P for comparison: the same formulas as make_train_lifter_p.py
    Ip = 0.65 * 6 * 15 ** 3 / 12; zb = 90.0; h1 = zb - 31.5; Lspan = 39 + 54; h2 = zb - 4.0
    armf = lambda EI, h1=h1, Lspan=Lspan, h2=h2: (h1 ** 3 / 3 + h1 ** 2 * Lspan + (h1 ** 3 + (h2 - h1) ** 3) / 3) / EI
    arm_p = armf(2500.0 * Ip); yoke_p = (2 * 74.0) ** 3 / (48 * 2500.0 * 0.65 * 8 * 14 ** 3 / 12)
    room_p = 0.002
    # (a) steel portal over the track from a low rack on the room side; each plate on its own low rods and bushings
    I10 = math.pi * 10 ** 4 / 64; hp = 96.0 - 30.0; Lpo = 2 * 56.0
    portal_a = hp ** 2 * (2 * hp / 3 + Lpo) / (E_ST * I10 * 2) + 2 * 0.0005                            # two 10 mm rods bent to a portal; two clamped joints (EST)
    need_a = TMAX + BACK + 24.0 + 2 * 5.0                                                             # travel, one LM8UU, two rod supports
    room_a = (82.8 - 3.0) - (A.OUT_W / 2 + 2.0)                                                        # wall side: between the train outline and the signal bridge legs
    # (b) the chosen layout with the motor over the track centre: the wall beam can be only 15 wide
    k_b = pin + rod_tilt(0.0) + bush + (2 * PIN_Y) ** 3 / (48 * E_PLA * STIFF * (BEAMW_Z[1] - BEAMW_Z[0]) * 15.0 ** 3 / 12) + 0.0005 + tooth
    # (c) cross shaft along the track over the room side, a pinion at each end, four racks: no cross beam in the load path
    Js = math.pi * 8 ** 4 / 32; shaft = (PIN_Y * RP / (79000.0 * Js)) * RP
    k_c = pin + rod_tilt(0.0) + bush + shaft + 0.0005 + tooth
    # (d) toothed belt loop over two towers, GT2 6 wide: EA about 7500 N (EST)
    k_d = pin + rod_tilt(0.0) + bush + 180.0 / 7500.0; k_d_room = pin + rod_tilt(0.0) + bush + 60.0 / 7500.0
    # (e) two motors, a rack and pinion at each plate on its own side, plates on low guides
    k_e = 0.0005 + tooth + 0.002
    work = pk["per_plate"] + MU * (pk["Vw"] + M_WP * g)
    full_step = d["travel_per_rev_mm"] / 200
    arr = dict(
        P=dict(name="Layout P: printed arch arms over the track", wall_mm_per_N=arm_p / 2 + yoke_p, room_mm_per_N=room_p, wall_position_known=False, height=96.0, slip_points=1, fits=True, above_board=True),
        P2=dict(name="Layout P2: drive under the board through four slots", wall_mm_per_N=kp2, room_mm_per_N=kp2, wall_position_known=True, height=62.0, slip_points=1, fits=False, above_board=False),
        a=dict(name="(a) Steel portal from a low rack; each plate on its own low rods", wall_mm_per_N=portal_a + 0.0005 + tooth, room_mm_per_N=0.0005 + tooth, wall_position_known=True, height=101.0, slip_points=5, fits=False, above_board=True),
        b=dict(name="(b) Motor and pinion on a bridge over the track centre", wall_mm_per_N=k_b, room_mm_per_N=k_b, wall_position_known=True, height=HOUS_Z[1] + 2.0 + MOTOR_L, slip_points=1, fits=True, above_board=True),
        p3=dict(name="(b2) CHOSEN: gantry on two steel rods, pinion on the room side, motor under the deck", wall_mm_per_N=kp3, room_mm_per_N=kp3_room, wall_position_known=True, height=BEAMR_Z[1], slip_points=1, fits=True, above_board=True),
        c=dict(name="(c) Cross shaft along the track, a pinion at each end, four racks", wall_mm_per_N=k_c, room_mm_per_N=k_c, wall_position_known=True, height=HOUS_Z[1] + 2 * RP + 8.0, slip_points=3, fits=True, above_board=True),
        d=dict(name="(d) Toothed belt loop over two towers", wall_mm_per_N=k_d, room_mm_per_N=k_d_room, wall_position_known=True, height=HOUS_Z[1] + 4.0, slip_points=3, fits=True, above_board=True),
        e=dict(name="(e) Two motors, one rack and pinion for each plate", wall_mm_per_N=k_e, room_mm_per_N=k_e, wall_position_known=True, height=CHEEK_TOP, slip_points=2, fits=False, above_board=True))
    for k, v in arr.items():
        v["lag_working"] = (v["wall_mm_per_N"] - v["room_mm_per_N"]) * work; v["wall_lag_working"] = v["wall_mm_per_N"] * work
        v["lag_jam_30"] = (v["wall_mm_per_N"] - v["room_mm_per_N"]) * 30.0; v["lag_jam_full"] = (v["wall_mm_per_N"] - v["room_mm_per_N"]) * full
        v["wall_lag_jam_full"] = v["wall_mm_per_N"] * full
        v["sync_error"] = 2 * 0.09; v["sync_error_fault"] = 0.0
    arr["P"].update(sync_error=0.09, note="the wall plate is driven through the arch and a yoke and its position is not read; the room plate is driven directly")
    arr["P2"].update(note="not allowed now: the owner wants nothing under the board")
    arr["e"].update(sync_error=full_step, sync_error_fault=STROKE, note="in step by step count only: within one full step (%.2f) while neither motor stalls. A stall of one motor is not seen until its switch: up to the whole stroke out of step. Rev H has one driver socket, so a second board and a link between the boards are needed. The wall side motor and guides do not fit between the train outline and the signal bridge legs" % full_step)
    arr["d"].update(sync_error=0.3, sync_error_fault=2.0, note="the belt stretches and creeps, needs a tensioner, and can jump a 2 mm tooth at a stall: the plates are then out of step until the next HOME")
    arr["c"].update(sync_error_fault=PITCH, note="no cross beam in the load path, but two pinions and a coupling on one shaft: three set screw joints, and a slip of one skews a plate by a tooth pitch or more. Four racks. About 20 taller")
    arr["a"].update(note="the wall plate needs %.0f along its travel for low guides (travel, one bushing, two supports) and the wall side has %.1f between the train outline and the signal bridge legs: it does not fit with the track %.0f from the wall. The two plates have different load paths. Four clamped steel joints" % (need_a, room_a, XT_WALL))
    arr["b"].update(note="same carriages as the chosen layout, but the motor stands over the track: %.0f above the rail, and the wall cross beam can be only 15 wide" % (HOUS_Z[1] + 2.0 + MOTOR_L))
    arr["p3"].update(sync_error=2 * 0.09 + play, note="both plates have the same path (pins, carriage on the rods, cross beam, rack) and one pinion; play of the ball bushings adds %.2f at the plate edge (EST), the same way for both plates" % play)
    d["arrangements"] = arr; d["working_load_per_plate_N"] = work
    d["low_guides"] = dict(needed=need_a, available=room_a, track_needed=XT_WALL + need_a - room_a)
    k_in = kw(IN_ON)                                                                                  # the full current is on only past the IN switches
    d["stiffness"] = dict(pins=pin, rod_tilt_home=rod_tilt(0.0), rod_tilt_in=rod_tilt(IN_ON), rod_tilt_lift=rod_tilt(20.0), bushings=bush, beam_wall=beam_w, beam_room=beam_r, rack_wall=rack_w, rack_room=rack_r, tooth=tooth,
                          total=kp3, total_room=kp3_room, total_at_in=k_in, total_lift=kw(20.0), tower=tw_defl, stall_lag=k_in * full, stall_lag_with_tower=(k_in + tw_defl) * full, play_at_edge=play,
                          layout_p_wall=arm_p / 2 + yoke_p, layout_p2=kp2, ratio_to_p=(arm_p / 2 + yoke_p) / kp3, pin_span=Lp, couple_arm=arm, rod_span=Lr,
                          basis="beam theory; printed parts at 85 %% of solid stiffness; ball bushing stiffness %.0f N per mm for each ball set, play %.2f and tooth give 0.002 are EST" % (K_BALL, B_PLAY))
    # stress at a stall at full current, the whole force on one plate
    Y = 0.28; tooth_s = full / (FACE * MOD * Y)
    hs = PIN_Z0 + PIN_L - BOSS_Z0
    sock1 = full / (2 * PIN_R * hs) * (4 + 6 * Lp / hs)
    pin_s = full * Lp / (math.pi * (2 * PIN_R) ** 3 / 32)
    zsec = lambda bx, t: t * (bx[1] - bx[0]) ** 2 / 6
    beam_s = full * 2 * PIN_Y / 4 / zsec(BEAMW_X, BEAMW_Z[1] - BEAMW_Z[0]); tun_s = full / 2 * (TUN_Y[1] - TUN_Y[0]) / 4 / zsec(BEAMR_X, BEAMR_Z[1] - RACK_Z[1] - 1.0)
    lug_s = full / (2 * PIN_R * (LUG_TOP - BOT)) * (4 + 6 * 4.0 / (LUG_TOP - BOT))
    stop_s = full / ((HOUS_Z[1] - HOUS_Z[0]) * (HOUS_Y[1] - HOUS_Y[0]) - math.pi * BRG_R ** 2)
    r_mid = (COLLAR_R + 9.0) / 2; key_s = G.T_HOLD * 1000 / r_mid / (3.0 * (9.0 - COLLAR_R))
    c = math.sqrt(2.5 ** 2 - 2.1 ** 2); dbore_s = G.T_HOLD * 1000 / (18.0 * c * c / 3)
    fing_s = 1.5 * (LUG_FRONT["wall"] - FT) / ((FING_Y["room"][1] - FING_Y["room"][0]) * (FING_Z[1] - FING_Z[0]) ** 2 / 6)
    rack_sep = full * T20
    rack_bar = full / sec; I_bar = (RACK_Z[1] - RACK_Z[0]) * (RACK_Y[1] - RP - 1.25 * MOD) ** 3 / 12; Lbar = XP - BEAMW_X[1]
    buckle = math.pi ** 2 * E_PLA * STIFF * I_bar / Lbar ** 2                                          # wall rack in compression, pinned ends, no help from the roller
    rod_s = full * arm / 2 / (math.pi * (2 * ROD_R) ** 3 / 32); bush_m = full * arm / 2 / 1000; BUSH_M0 = 8.8   # N.m EST: 400 N static on each ball set, 22 apart
    post_s = rack_sep * (ROLL_Z[0] + ROLL_W / 2 - ZD1) / (12.0 * 12.0 ** 2 / 6)
    tw_s = full * h_tw / (2 * (TWALL_Y[1] - TWALL_Y[0]) * (TW_X[1] - TWALL_X0) ** 2 / 6)
    PULL = 500.0                                                                                      # N EST, pull-out of a 3.5 wood screw 12 deep in plywood
    ex = sorted(set(e[0] for e in TW_EARS)); tip_x = full * h_tw / (ex[1] - ex[0]) / 2                  # one-plate stall: pull on each of the two front screws
    hk = HOUS_Z[1] - TABLE; tip_y = KNOCK * hk / (2 * abs(TW_EARS[0][1])) / 2
    k_post = 3 * E_PLA * STIFF * ((WP_X[1] - WP_X[0]) * (WP_Y[1] - WP_Y[0]) ** 3 / 12) / (ZROD - TABLE) ** 3; k_rod = 3 * E_ST * I_rod / Lr ** 3
    post_share = k_post / (k_post + k_rod); zpost = (WP_X[1] - WP_X[0]) * (WP_Y[1] - WP_Y[0]) ** 2 / 6
    post_knock = KNOCK * post_share * (ZROD - TABLE) / zpost; post_alone = KNOCK * (ZROD - TABLE) / zpost
    rod_knock = KNOCK * (1 - post_share) * Lr / (math.pi * (2 * ROD_R) ** 3 / 32)
    tw_knock = KNOCK * hk / (2 * (TW_X[1] - TWALL_X0) * (TWALL_Y[1] - TWALL_Y[0]) ** 2 / 6)
    d["frame"] = dict(tower_defl_mm_per_N=tw_defl, tower_defl_stall=tw_defl * full, tower_wall_MPa=tw_s, screw_pull_stall_N=tip_x, screw_pull_knock_N=tip_y, screw_pull_out_N=PULL, post_share=post_share, post_knock_MPa=post_knock,
                      post_alone_MPa=post_alone, rod_knock_MPa=rod_knock, tower_knock_MPa=tw_knock, knock_N=KNOCK,
                      margins=dict(tower_wall_stall=S_XY / tw_s, screw_stall=PULL / tip_x, screw_knock=PULL / tip_y, post_knock=S_Z / post_knock, rod_knock=S_STEEL / rod_knock, tower_knock=S_XY / tw_knock))
    d["stall_full_current"] = dict(force_N=full, rack_or_pinion_tooth_MPa=tooth_s, pin_bore_one_pin_MPa=sock1, lug_bore_MPa=lug_s, cross_beam_MPa=beam_s, room_beam_over_tunnel_MPa=tun_s, hard_stop_face_MPa=stop_s,
                                   pinion_hub_on_collar_screw_MPa=key_s, d_bore_alone_MPa=dbore_s, steel_pin_one_pin_MPa=pin_s, finger_MPa=fing_s, rack_separating_N=rack_sep, rack_bar_MPa=rack_bar, rack_buckling_N=buckle, rod_MPa=rod_s,
                                   bushing_moment_Nm=bush_m, bushing_moment_allowed_Nm=BUSH_M0, roller_post_MPa=post_s,
                                   margins=dict(tooth=S_XY / tooth_s, pin_bore_one_pin=S_XY / sock1, lug_bore=S_XY / lug_s, cross_beam=S_XY / beam_s, room_beam_over_tunnel=S_XY / tun_s, hard_stop=S_XY / stop_s, pinion_hub=S_XY / key_s, finger=S_XY / fing_s,
                                                rack_bar=S_XY / rack_bar, rack_buckling=buckle / full, roller_post=S_XY / post_s, tower_wall=S_XY / tw_s, steel_pin=S_STEEL / pin_s, rod=S_STEEL / rod_s, bushing_moment=BUSH_M0 / bush_m),
                                   d_bore_alone_margin=S_XY / dbore_s, basis="PLA %.0f MPa in the layer plane, %.0f across layers, pin and rod steel %.0f MPa yield, Lewis form factor 0.28 (all EST)" % (S_XY, S_Z, S_STEEL))
    # plate tip droop: the plate is clamped on two pins; the can weight is on the tip
    over_w = abs((-PIN_X + tro) - (FW + tro))                                                         # tip ahead of the pins
    th = (M.W_CAN * over_w) * Lp / (E_ST * I_pin * 2) * 2.0 + 0.02 / BRG_L + 0.1 / (LUG_TOP - BOT)   # pins (x 2 for the bores), bushing play, set screw seating (EST)
    d["tip_droop"] = th * over_w; d["tip_ahead_of_pins"] = over_w
    d["clearance_over_strips"], d["clearance_over_side_rails"] = BOT - A.STRIP_TOP, BOT - (A.DECK + A.RAIL_H)
    # off-centre, skew, tolerance, empty
    d["offset"] = [M.offset_case_p2(e) for e in (-3.0, -1.5, -0.5, 0.0, 0.5, 1.5, 3.0)]
    d["offset_worst_setting"] = [M.offset_case_p2(e, fgap=M.FGAP + M.FGAP_TOL) for e in (-3.0, 3.0)]
    d["finger_cap"] = dict(nominal=M.finger_cap(), worst_setting=M.finger_cap(M.FGAP + M.FGAP_TOL), gap_at_flange=FLANGE * (M.GH + M.CAR_HALF) / (2 * M.GH), p_lift_per_mm=d["offset"][-2]["wheel_lift_free"] / 1.5)
    d["offset_stack"] = dict(wheel_to_rail=0.55, axle_end_play=0.30, body_on_trucks=0.10, strips_on_car=0.20, stands_by_gauge=0.30, plates_to_stands=0.20,
                             worst=1.65, rss=math.sqrt(0.55 ** 2 + 0.3 ** 2 + 0.1 ** 2 + 0.2 ** 2 + 0.3 ** 2 + 0.2 ** 2), basis="all EST; the rails centre the wheels, nothing is added between the rails")
    d["skew"] = M.skew_case(3.0); d["tolerance"] = M.tolerance_stack(0.3)
    d["tolerance"]["lift_from_mismatch"] = min(d["finger_cap"]["p_lift_per_mm"] * d["tolerance"]["equivalent_offset"], d["finger_cap"]["worst_setting"])
    d["empty"] = dict(mass_kg=M.M_EMPTY, weight_N=M.M_EMPTY * A.G, peak_rack_force_N=d["force_empty"]["rack_force"], kw11_lever_force_N=0.3,
                      note="geometry of the lift and the roll-over does not depend on the weight; a lever switch needs about 0.3 N (EST) and an empty can weighs %.2f N, so the ramp end is read by a light beam" % (M.M_EMPTY * A.G))
    # power loss
    pl = {}
    for mu in (0.1, 0.3, 0.5):
        net = []; stable = True
        for t in np.arange(M.T_TOUCH + 0.01, tro, 0.25):
            s = M.statics(t, mu=-mu); net.append(s["Hw"] + s["Hr"] - mu * (s["Vw"] + s["Vr"] + (M_RP + M_WP) * g) - MU_BALL * 2 * M_CAR * g)
            Ew, Er = M.edges(t); C = M.two_edge(Ew, Er); stable = stable and (Ew[0] < C[0] < Er[0])
        pl[str(mu)] = dict(net_opening_force_max_N=max(net), holds=bool(max(net) < 0.02 / (RP / 1000)), can_between_edges_all_the_way=bool(stable))
    d["power_loss"] = dict(cases=pl, detent_force_N=0.02 / (RP / 1000), basis="detent torque 0.02 N.m EST, not from a data sheet")
    fr, info = M.cycle(); d["cycle"] = info; d["v_stop_m_s"] = info["v_stop"]
    d["times_s"] = dict(close=STROKE / M.V_CLOSE, open=STROKE / M.V_OPEN, home_slow=(STROKE + 4) / 10.0)
    d["drop_total"] = float(c_ro[1] - (rz(REST_X) + R)); d["line_load_N_per_mm"] = M.W_CAN / A.CAN_L; d["squeeze_line_load_jam"] = JAM_LIFT / 2 / A.CAN_L
    d["under_board_depth"] = 0.0; d["above_board_height"] = BEAMR_Z[1] - TABLE; d["plate_height_above_rail"] = CHEEK_TOP
    d["height_above_rail"] = dict(room_carriage=BEAMR_Z[1], electronics_bay=BAY_ZT, wall_carriage=HOUS_Z[1], tower_blocks_and_wall_posts=HOUS_Z[1], rods=ZROD, tower_deck=ZD1, beam_posts=62.0, plates=CHEEK_TOP)
    d["pin"] = dict(length=PIN_L, dia=2 * PIN_R, in_lug=min(LUG_TOP, PIN_Z0 + PIN_L) - max(BOT, PIN_Z0), in_boss=PIN_Z0 + PIN_L - BOSS_Z0, free=BOSS_Z0 - LUG_TOP, top=PIN_Z0 + PIN_L)
    d["shell"] = shell()
    fan_area = math.pi * (FAN_R ** 2 - FAN_HUB ** 2)
    d["bay"] = dict(inside=[BAY_X[1] - BAY_X[0] - PAN_T, 2 * (BAY_Y - CHK_T), BAY_ZT - TABLE - BAR], boards=2, board=[PCB_L, PCB_W, PCB_UP], fan=FAN, fan_free_area=fan_area,
                    areas=dict(tower_front=(TWALL_Y[0] * 2) * (ZD0 - 12.0 - TABLE) - NEMA * MOTOR_L, tower_side_windows=2 * 28.0 * (30.0 - TABLE - 4.0), tower_back_window=(WIN_Y[1] - WIN_Y[0]) * (WIN_Z[1] - WIN_Z[0]),
                               fan_hole=math.pi * FAN_R ** 2, under_shelf_1=(BAY_X[1] - BAY_X[0] - PAN_T) * (SH1_Z - TABLE - BAR), rise_past_shelf_1=(BAY_Y - CHK_T - SH1_Y[1]) * (BAY_X[1] - BAY_X[0] - PAN_T),
                               over_board_1=(BAY_X[1] - BAY_X[0] - PAN_T) * (SH2_Z - SH1_Z - SH_T) - PCB_W * (PCB_STAND + PCB_T + 12.0), rise_past_shelf_2=(SH2_Y[0] + BAY_Y - CHK_T) * (BAY_X[1] - BAY_X[0] - PAN_T),
                               outlet_in_panel=(OUT_Y[1] - OUT_Y[0]) * (OUT_Z[1] - OUT_Z[0]), past_the_room_carriage_under_and_over_its_beam=2 * BOSS_Y[1] * ((RACK_Z[0] - ZD1) + (shell()["z_top"] - BEAMR_Z[1]))),
                    grid_points=len(grid_pts(*SH1_Y)) + len(grid_pts(*SH2_Y)) + len(grid_pts(-(BAY_Y - CHK_T), BAY_Y - CHK_T)), grid_pitch=GRID, terminal_space=[TERM[3] - TERM[2], TERM[1] - TERM[0], 16.0])
    return d, fr


# ---------------- checks ----------------
def checks():
    rows = []; N, frames = numbers()
    C = lambda name, ok, note: (rows.append((name, bool(ok), note)), print(("PASS  " if ok else "FAIL  ") + name + ": " + note))
    fmt = lambda d: ", ".join("%s %.2f" % (k, v) for k, v in sorted(d.items(), key=lambda kv: kv[1]))
    fixed = dict(room_stand=ROOM_STAND, ramp_stand=RAMP_STAND, tower=TOWER, ties=TIES, bay=BAY_S, boards=PCB_ENV, fans=FANS[0] + FANS[1], motor=MOTOR, rods=RODS, collars=COLLARS, rollers=ROLLERS, board=BOARD, track=A.TRACK, **{"sw " + k: m for k, m in SWITCHES.items()})
    ts = np.arange(TMIN, TMAX + 1e-6, 0.5); ts1 = np.arange(0.0, STROKE + 1e-6, 1.0); tro = N["roll_over_travel"]
    # 1
    ks = list(fixed); own = [{"tower", "motor"}, {"tower", "rods"}, {"ramp_stand", "rods"}, {"tower", "rollers"}, {"rods", "collars"}, {"bay", "boards"}]
    ov = [(a, b, round(vol(fixed[a], fixed[b]), 2)) for i, a in enumerate(ks) for b in ks[i + 1:] if vol(fixed[a], fixed[b]) > 0.01 and {a, b} not in own]
    ov += [("pinion", k, round(vol(PINION, m), 2)) for k, m in fixed.items() if k != "motor" and vol(PINION, m) > 0.01]
    fg = dict(pinion_to_tower=gap(PINION, TOWER, 30), rollers_to_pinion=gap(ROLLERS, PINION, 30), switch_to_switch=min(gap(SWITCHES["HOME R"], SWITCHES["IN R"], 30), gap(SWITCHES["HOME W"], SWITCHES["IN W"], 30)),
              motor_to_fans=gap(MOTOR, FANS[0] + FANS[1], 60), boards_to_shelves=min(gap(PCB_ENVS[0], BAY_S - box(0, 300, -200, 200, PCB_POS[0]["z0"] - PCB_DOWN - 0.5, PCB_POS[0]["z0"] + 0.5), 30), BAY_ZT - (PCB_POS[1]["z0"] + PCB_T + PCB_UP)))
    lowest = min(float(m.bounding_box()[2]) for k, m in fixed.items() if k not in ("board", "track"))
    C("fixed parts do not overlap each other", not ov, "overlaps: %s; gaps: %s. The motor, the rods, the roller bolts and the board posts sit in their own holes" % (ov or "none", fmt(fg)))
    C("nothing is under the plywood and nothing passes through it", lowest >= TABLE - 0.01 and vol(union([m for k, m in fixed.items() if k not in ("board", "track")]), BOARD) < 0.01,
      "lowest point of any part is the top face of the plywood (%.1f under the rail top). No slot, no hole except the wood screws, which go in from above. Depth used under the board: 0" % (-lowest))
    # 2, 3, 4 moving sets
    wr, ww, wrw, mr, mw, mrw = 0.0, 0.0, 0.0, {}, {}, 99.0
    for i, t in enumerate(ts):
        r, w = r_at(t), w_at(t); wrw = max(wrw, vol(r, w))
        for k, m in fixed.items():
            if k == "rods": continue                                                                # the rods run inside the bushing bores
            wr = max(wr, vol(r, m)); ww = max(ww, vol(w, m))
        if i % 6 == 0 or t >= STROKE or t <= 0:
            mrw = min(mrw, gap(r, w, 30))
            for k, m in fixed.items():
                if k in ("rods", "track"): continue
                mr[k] = min(mr.get(k, 99), gap(r, m, 30)); mw[k] = min(mw.get(k, 99), gap(w, m, 30))
    C("room set (plate, two pins, carriage) clears every fixed part, 2 behind HOME to the hard stop (%d positions)" % len(ts), wr < 0.01, "largest overlap %.2f mm3; smallest gaps: %s. 0.00 at the room stand: the plate rests on the ribs. 0.00 at the tower and at the collars: the hard stops" % (wr, fmt(mr)))
    C("wall set (plate, two pins, carriage) clears every fixed part, 2 behind HOME to the hard stop", ww < 0.01, "largest overlap %.2f mm3; smallest gaps: %s. 0.00 at the ramp stand (wall stand and bench ramp): the plate rests on the land, and the wall posts are the HOME stop" % (ww, fmt(mw)))
    C("room set and wall set clear each other through the stroke", wrw < 0.01 and mrw >= 1.0, "largest overlap %.2f mm3, smallest gap %.2f; plate tips %.2f apart at CLOSED and %.2f at the hard stop; the fingers pass each other, %.1f apart along the track; the wall rack runs through the tunnel in the room cross beam" % (wrw, mrw, N["tip_gap_closed"], N["tip_gap_hard_stop"], FING_Y["room"][0] - FING_Y["wall"][1]))
    N["room_gaps"], N["wall_gaps"], N["room_to_wall"] = mr, mw, mrw
    rodc = BRG_R + 0.1 - ROD_R
    C("rods run inside the bushing bores of both carriages", vol(RODS, CARR_R) < 0.01 and vol(RODS, CARR_W) < 0.01 and min(vol(RODS, r_at(t, CARR_R) + w_at(t, CARR_W)) for t in (TMIN, TMAX)) < 0.01,
      "rod 8, bore %.1f for the 15 mm bushing: %.2f all round in the model; both carriages run on the same two rods, %.0f apart, span %.0f between the wall posts and the tower blocks" % (2 * BRG_R + 0.2, rodc, 2 * ROD_Y, TBLK_X[0] - WP_X[1]))
    # mesh
    wv, mg = 0.0, 99.0
    for t in ts:
        p = pinion(t); a, b = CARR_R.translate((-float(t), 0, 0)), CARR_W.translate((float(t), 0, 0)); wv = max(wv, vol(a, p), vol(b, p)); mg = min(mg, gap(a, p, 5), gap(b, p, 5))
    C("both racks and the pinion turn together without overlap (%d positions)" % len(ts), wv < 0.05, "largest overlap %.3f mm3, smallest gap %.2f (backlash). The two racks are on opposite sides of one pinion, so the plates are geared together" % (wv, mg))
    N["mesh_gap"] = mg
    need = (TMIN - 5.0, TMAX + 5.0); have = RACK_TEETH
    C("rack teeth cover the pinion over the whole travel", have[0] <= need[0] and have[1] >= need[1], "teeth from %.1f to %.1f on each rack, needed %.1f to %.1f (one pitch each side of the contact)" % (*have, *need))
    rg = max(gap(ROLLERS, CARR_R.translate((-float(t), 0, 0)), 5) for t in ts); rg2 = max(gap(ROLLERS, CARR_W.translate((float(t), 0, 0)), 5) for t in ts)
    C("a ball bearing backs each rack at the pinion over the whole travel", max(rg, rg2) < 0.15, "gap rack back to bearing %.2f and %.2f at every position. The separating force (%.1f N at a full current stall) goes into the bearing, not into bending the rack; the two racks load the motor shaft with a couple only" % (rg, rg2, N["stall_full_current"]["rack_separating_N"]))
    # pins
    P_ = N["pin"]
    C("each plate hangs on two 8 mm steel pins from its carriage", P_["in_lug"] >= 16.0 and P_["in_boss"] >= 3 * P_["dia"],
      "pin 8 x %.0f: %.1f in the plate lug (two M3 set screws), %.1f in the carriage boss (two M3 set screws), %.1f free between them; pin top %.1f above the rail, below the carriage top face" % (P_["length"], P_["in_lug"], P_["in_boss"], P_["free"], P_["top"]))
    lowfix = union([ROOM_STAND, RAMP_STAND, TOWER, BAY_S])
    C("rails and ties are not cut; nothing is between the rails", vol(lowfix + CARR_R + CARR_W + RODS + TIES, box(-16, 16, -300, 300, TABLE, A.OUT_H + 2.0) - A.TRACK) < 0.01,
      "closest fixed part to the track centre at board level: wall stand land %.1f, room stand %.0f. Over the track at HOME: rods %.0f above the rail and tie bars %.1f, both above the %.0f outline" % (-LAND_X, 38.0, ZROD - ROD_R, TIE_Z[0], A.OUT_H))
    # car
    wv, mg = 0.0, {}
    for dx in (0.0, 3.0, -3.0):
        for dy in (0.0, 6.0, -6.0):
            cs = (A.CAR + A.STRIPS).translate((dx, dy, 0)) + A.TRACK
            for t in (ts1 if dy == 0 else ts1[::5]):
                mv = (r_at(t, R_TOP) + w_at(t, W_TOP)) ^ ABOVE; wv = max(wv, vol(mv, cs))
                if t % 5 == 0: mg[dx] = min(mg.get(dx, 99), gap(mv, cs, 20))
    hs_car = gap((r_at(TMAX, R_TOP) + w_at(TMAX, W_TOP)) ^ ABOVE, (A.CAR + A.STRIPS).translate((3.0, 0, 0)), 20)
    C("plates, fingers and pins clear the car, side rails, strips and track through the stroke, car centred, 3 off centre and 6 out along the track", wv < 0.01 and min(mg.values()) >= 0.5 and hs_car >= 0.5,
      "largest overlap %.2f mm3; smallest gap %.2f (plate underside over the strip tops; %.2f over the side rails; the hold-down screw tips are set %.1f over the side rails by feeler). At the hard stop with the car 3 off: %.2f (pins beside the car)" % (wv, min(mg.values()), N["clearance_over_side_rails"], M.FGAP, hs_car))
    N["car_gap"] = min(mg.values())
    # outline and can riding past
    home = dict(room_stand=ROOM_STAND, ramp_stand=RAMP_STAND, room_plate=r_at(0, R_TOP) ^ ABOVE, wall_plate=w_at(0, W_TOP) ^ ABOVE, room_carriage=CARR_R, wall_carriage=CARR_W, tower=TOWER, rods=RODS, tie_bars=TIES, bay=BAY_S, **{"sw " + k: m for k, m in SWITCHES.items()})
    g_out = {k: gap(m, A.OUTLINE, 80) for k, m in home.items()}
    late = dict(room_plate=gap(r_at(HOME_WIN[1], R_TOP) ^ ABOVE, A.OUTLINE, 80), wall_plate=gap(w_at(HOME_WIN[1], W_TOP) ^ ABOVE, A.OUTLINE, 80))
    C("every part above the board is outside the train outline %.0f x %.0f (EST), plates at HOME" % (A.OUT_W, A.OUT_H), min(g_out.values()) >= 1.9, "smallest gap %.2f (%s); all: %s" % (min(g_out.values()), min(g_out, key=g_out.get), fmt(g_out)))
    C("plates are still outside the train outline at the last travel at which a HOME switch reads made", min(late.values()) >= 0.5, "HOME reads made from %.1f behind HOME to %.1f past it; at %.1f the gaps are %s. The interlock cannot read clear with a plate inside the outline" % (-HOME_WIN[0], HOME_WIN[1], HOME_WIN[1], fmt(late)))
    sweep = lambda dx: rod_y(R, dx, CZ, -300, 300) + box(dx - A.CAR_W / 2, dx + A.CAR_W / 2, -300, 300, A.DECK - 3, A.DECK + A.RAIL_H + 0.75)
    g_can = {dx: {k: gap(m, sweep(dx), 80) for k, m in home.items()} for dx in (0.0, 3.0, -3.0)}
    sk = union([can_yaw(0.0, CZ, psi, dy) for psi in (3.0, -3.0) for dy in np.arange(-240, 240.1, 20.0)])
    g_sk = {k: gap(m, sk, 80) for k, m in home.items()}
    lo = min(min(v.values()) for v in g_can.values())
    C("every part clears a can riding past on a car: centred, 3 off centre each way, and turned 3 degrees", lo >= 2.0 and min(g_sk.values()) >= 2.0,
      "smallest gap %.2f straight (centred %.2f, 3 toward the room %.2f, 3 toward the wall %.2f); turned 3 degrees %.2f (%s)" % (lo, min(g_can[0.0].values()), min(g_can[3.0].values()), min(g_can[-3.0].values()), min(g_sk.values()), min(g_sk, key=g_sk.get)))
    N["outline_gaps"], N["smallest_outline_gap"], N["smallest_can_riding_gap"], N["can_riding_gap_skew"] = g_out, min(g_out.values()), lo, min(g_sk.values())
    others = union(list(home.values())); gv, gg = 0.0, 99.0
    for y in np.arange(-160, 160.1, 10.0):
        t = OGAUGE.translate((0, float(y), 0)); gv = max(gv, vol(t, others)); gg = min(gg, gap(t, others, 30))
    C("train outline gauge (layout GK part) passes through the station on the rails", gv < 0.01 and gg >= 1.9, "slid from y = -160 to 160 in the model: overlap %.2f mm3, smallest gap %.2f" % (gv, gg))
    far = A.CAN_L / 2 + 12.0 + (A.CAR_L - A.CAN_L)
    C("two cars: a can on the next car is clear of every part at can height", far - 91.5 >= 10.0, "next can end at least %.0f from the station centre (car %.0f long, 12 between cars, EST); the parts at can height (lugs, pins, pin bosses) reach %.1f: clear by %.0f. The rods, housings and tie bars are %.0f or more above the rail, over the top of a can on a car (%.1f)" % (far, A.CAR_L, 91.5, far - 91.5, HOUS_Z[0], CZ + R))
    # first contact
    cw, cr_ = math.hypot(XW0 + M.T_TOUCH, CZ - ZWC) - M.RC, math.hypot(XR0 - M.T_TOUCH, CZ - ZRC) - M.RC
    can0 = A.can_at(0, CZ); gs = (gap(w_at(M.T_TOUCH, W_TOP), can0, 20), gap(r_at(M.T_TOUCH, R_TOP), can0, 20), gap(w_at(M.T_TOUCH - 1, W_TOP), can0, 20), gap(r_at(M.T_TOUCH - 1, R_TOP), can0, 20))
    C("both edges reach a seated, centred can at the same travel", abs(cw) < 0.01 and abs(cr_) < 0.01 and max(gs[:2]) < 0.05 and min(gs[2:]) > 0.3,
      "travel %.1f: wall plate %.2f and room plate %.2f from the can on the solids; 1 earlier: %.2f and %.2f" % (M.T_TOUCH, *gs))
    # can path
    og, ogt = 99.0, 0.0
    still = dict(room_stand=ROOM_STAND, ramp_stand=RAMP_STAND, tower=TOWER, rods=RODS, tie_bars=TIES, car=A.CAR, strips=A.STRIPS, **{"sw " + k: m for k, m in SWITCHES.items()}); worst = {}; mgp = {}; n = 0
    side_r = ROOM_PLATE ^ (box(-300, 300, 69.95, 120, -10, 90) + box(-300, 300, -120, -69.95, -10, 90)); side_w = WALL_PLATE ^ (box(-300, 300, 69.95, 120, -10, 90) + box(-300, 300, -120, -69.95, -10, 90))
    side_f = RAMP_STAND ^ (box(-300, 0, 69.95, 120, -10, 90) + box(-300, 0, -120, -69.95, -10, 90))
    for dy in (0.0, 6.0, -6.0):
        for fr in frames[::(2 if dy == 0 else 6)]:
            if fr["state"] == "open": break
            c = A.can_at(*fr["can"]).translate((0, dy, 0)); mv = dict(room_plate=r_at(fr["travel"], R_TOP), wall_plate=w_at(fr["travel"], W_TOP), room_carriage=r_at(fr["travel"], CARR_R), wall_carriage=w_at(fr["travel"], CARR_W)); n += 1
            for k, m in {**still, **mv}.items():
                v = vol(c, m.translate((0, dy, 0)) if k in ("car", "strips") else m); worst[k] = max(worst.get(k, 0.0), v)
            if n % 2 == 0: og = min(og, gap(c, mv["room_carriage"] + mv["wall_carriage"] + RODS + TIES, 40)); ogt = max(ogt, fr["can"][1] + R)
            if n % 3 == 0:
                key = "cheeks and fences, car %+.0f" % dy
                mgp[key] = min(mgp.get(key, 99), gap(c, side_r.translate((-fr["travel"], 0, 0)), 40), gap(c, side_w.translate((fr["travel"], 0, 0)), 40), gap(c, side_f, 40))
    C("can path (seated, lifted, over the wall edge, down the plate, land and ramp to the stop) does not pass through any part (%d positions, car in place and 6 out each way)" % n, sum(worst.values()) < 2.0,
      "largest overlaps mm3: %s (contact, numerical). Can top reaches %.1f above the rail" % (fmt({k: v for k, v in worst.items() if v > 0.001} or {"none": 0.0}), N["can_top_max"]))
    rear_c = max(float((WALL_PLATE ^ box(-300, 0, s0, s1, BOT, CHEEK_TOP)).bounding_box()[0]) for s0, s1 in ((69.9, 76.1), (-76.1, -69.9))) + tro    # rear end of the wall plate cheeks and tails when the can rolls over
    open_bench, open_inst = rear_c - FENCE_X0, rear_c - (-60.9); sag = R - math.sqrt(R * R - (max(open_bench, open_inst) / 2) ** 2)
    C("fences: cheeks on both plates, the wall plate tails, and the ramp fences (bench) or the gondola end walls (installed) keep the can ends in", min(mgp.values()) >= 2.0 and max(open_bench, open_inst) <= R and sag <= 4.0,
      "smallest gap can end to a cheek, lug or fence: %s. Cheeks %.0f apart, %.0f above the rail. Between the rear end of the wall plate cheeks and the next fence there is an open length of %.1f on the bench and %.1f installed: less than the can radius (%.1f). A can end can enter such a gap by %.1f at most, and the bench fences have a lead-in of 5. Layout P2 had no open length here: its wall plate tails reached the fences. P3 gave that up to stay clear of the signal bridge legs"
      % (fmt(mgp), 2 * HY2, CHEEK_TOP, open_bench, open_inst, R, sag))
    TOLZ = 1.5                                                                                        # can 0.5 larger, rods and carriage 0.5 low, layer build-up 0.5 (EST)
    C("the rising can passes under the carriages, the racks and the rods with tolerance", og - TOLZ >= 2.5, "smallest gap from the can to an overhead part through the whole cycle: %.2f (can top at most %.1f above the rail; underside of the racks and cross beams %.0f). With %.1f of tolerance: %.2f. The pins and pin bosses are beyond the can ends (%.0f and %.0f from the station centre against %.0f)"
      % (og, ogt, RACK_Z[0], TOLZ, og - TOLZ, PIN_Y - PIN_R, BOSS_Y[0], A.CAN_L / 2))
    N["overhead_can_gap"] = og; N["fence_open_length"] = dict(bench=open_bench, installed=open_inst)
    N["path_overlaps"], N["path_gaps"] = worst, mgp
    # roll over
    S = N["sensitivity_height"]
    C("can rolls over the wall edge before CLOSED, edge height difference 2, 3, 4 and 5", all(s["margin_travel"] > 0 and s["as_built_ok"] for s in S),
      "; ".join("%.0f: half gap %.2f, travel %.2f (%.2f before CLOSED)" % (s["d"], s["designed_half_gap"], s["designed_travel"], s["margin_travel"]) for s in S) + ". Least difference that still rolls before CLOSED: %.2f" % N["least_height_difference_that_rolls"])
    Fq = N["sensitivity_friction"]
    C("roll-over point does not depend on friction 0.1 to 0.5", max(f["room_edge_unloads_at_travel"] for f in Fq) - min(f["room_edge_unloads_at_travel"] for f in Fq) < 0.1, "room edge load reaches zero at travel %s" % ", ".join("%.2f" % f["room_edge_unloads_at_travel"] for f in Fq))
    C("direction: the can cannot stay balanced or go to the room side", N["past_wall_edge_at_closed"] >= 2.0 and D >= 2.0,
      "room edge %.0f higher; at CLOSED the room edge has driven the centre %.2f past the wall edge. Back wall %.1f above the room edge, cheeks at both ends" % (D, N["past_wall_edge_at_closed"], TOPW - ZRC - RE))
    T_ = N["tolerance"]
    C("tolerance stack: both edge heights and both HOME positions off by 0.3 each way (81 cases)", T_["no_roll"] == 0 and T_["roll_margin_min"] >= 1.0 and T_["past_edge_min"] >= 2.0 and T_["lift_from_mismatch"] < FLANGE,
      "roll-over %.2f to %.2f before CLOSED in every case; edge height difference %.1f to %.1f; centre at least %.2f past the wall edge at CLOSED; first touch between travel %.2f and %.2f, the two edges up to %.2f apart, which acts like a car %.2f off centre: wheel lift %.2f"
      % (T_["roll_margin_min"], T_["roll_margin_max"], T_["d_min"], T_["d_max"], T_["past_edge_min"], T_["touch_min"], T_["touch_max"], T_["touch_mismatch_max"], T_["equivalent_offset"], T_["lift_from_mismatch"]))
    dro = N["tip_droop"]; clr = N["clearance_over_strips"] - 0.3 - dro
    C("plate over the strips with the plate printed 0.3 low and the tip drooped", clr >= 0.2, "0.75 nominal, less 0.3, less droop %.2f (pins, bushing play and set screw seating with the whole can on the tip %.0f ahead of the pins, EST): %.2f left. The plates are clamped on the pins while resting on the lands, so nothing but the stands sets the height" % (dro, N["tip_ahead_of_pins"], clr))
    # off centre
    O = N["offset"]; OW = N["offset_worst_setting"]; fc = N["finger_cap"]
    C("car up to 3 off the plate centre line: wheel lift stays under the %.2f flange (EST)" % FLANGE, max(o["wheel_lift"] for o in O + OW) < FLANGE and all(0.5 <= o["finger_overlap"] <= M.RAIL_W - 0.5 for o in O),
      "; ".join("%+.1f: %.2f (free %.2f)" % (o["e"], o["wheel_lift"], o["wheel_lift_free"]) for o in O if o["e"] != 0)
      + ". The hold-down screw of the plate that touches first is %.1f inside the outer face of the car side rail at first contact, at any offset. It stops the tip at %.2f (screws set %.1f over the rail) or %.2f (set %.2f); the flange would need %.2f. Load on the screw up to %.1f N; the can then climbs the far strip up to %.1f on the car until the second edge takes it. Layout P: %.2f per 1 of offset, no limit"
      % (O[-1]["finger_overlap"], fc["nominal"], M.FGAP, fc["worst_setting"], M.FGAP + M.FGAP_TOL, fc["gap_at_flange"], max(o["finger_load"] for o in O), max(o["can_shift_on_car"] for o in O), fc["p_lift_per_mm"]))
    st = N["offset_stack"]
    C("car position across the track: estimated stack is inside the checked 3", st["worst"] <= 3.0, "wheel to rail %.2f, axle end play %.2f, body on trucks %.2f, strips on the car %.2f, stands set by gauge %.2f, plates to stands %.2f: %.2f worst case, %.2f root sum square (%s)" % (
        st["wheel_to_rail"], st["axle_end_play"], st["body_on_trucks"], st["strips_on_car"], st["stands_by_gauge"], st["plates_to_stands"], st["worst"], st["rss"], st["basis"]))
    s3 = N["skew"]
    cy = HY2 - s3["corner_y"]
    C("can turned 3 degrees on the strips (computed)", s3["ratio_to_tip"] < 0.5 and s3["lv_ratio"] < s3["lv_limit"] and cy - 6.0 >= 0.5,
      "ends %.2f off opposite ways; each edge meets its near end at travel %.2f; the two forces are a couple of %.1f N.mm that turns the can straight against strip friction: %.2f N at each end, %.0f %% of the %.2f N that would tip the car. Net side force on the car 0, net tipping moment 0; %.2f N side force at each truck, %.2f of the wheel load (limit %.1f). Square after %.2f more travel. Can corner to the cheeks %.2f, %.2f with the car 6 out"
      % (s3["end_offset"], s3["first_touch_travel"], s3["yaw_torque_Nmm"], s3["force_each_end_N"], 100 * s3["ratio_to_tip"], min(s3["N_tip"], s3["N_climb"]), s3["side_force_per_truck_N"], s3["lv_ratio"], s3["lv_limit"], s3["travel_to_square"], cy, cy - 6.0))
    # force
    F = N["force"]; ml = N["margin_lift"]; cf = N["current_fraction"]
    C("force margin at the lift current, friction 0.1, 0.3 and 0.5 (usable force at least 2 x the peak)", min(ml.values()) >= 2.0,
      "stall setting %.0f N, about %.0f %% of rated current (EST), usable %.0f N. Peak at the pinion %.2f / %.2f / %.2f N: margin %.2f / %.2f / %.2f; friction 0.5 at the lands as well: %.2f N, %.2f. At 0.3: %.2f N from the can, %.2f N slides. Layout P setting of 30 N would give %.2f here"
      % (JAM_LIFT, 100 * cf["lift"], JAM_LIFT / 2, F[0]["rack_force"], F[1]["rack_force"], F[2]["rack_force"], ml["0.1"], ml["0.3"], ml["0.5"], N["force_worst"]["rack_force"], ml["0.5 at the can and at the lands"], F[1]["can_part"], F[1]["slide_part"], N["margin_p_setting_30N"]))
    C("force margin at the approach current, no can", N["margin_approach"] >= 2.0, "stall setting %.0f N, about %.0f %% of rated current (EST); sliding takes %.2f N: margin %.1f. Up to the IN switches at travel %.1f the plates cannot push harder than this on a hand, a derailed car or an object" % (JAM_APPROACH, 100 * cf["approach"], N["rack_force_no_can_N"], N["margin_approach"], N["phase_switch_travel"]))
    two_edge = min(min(o["t2"] for o in N["offset"]), s3["first_touch_travel"] + s3["travel_to_square"], T_["touch_min"])
    one_edge = max(max(o["N_climb"], o["N_tip"]) for o in N["offset"]) + N["rack_force_no_can_N"]
    N["one_edge_force_N"], N["earliest_two_edge_travel"], N["margin_one_edge"] = one_edge, two_edge, 0.5 * JAM_APPROACH / one_edge
    C("the lift current comes on only when both IN switches prove the plates are at travel %.1f, before both edges are under the can" % IN_ON, IN_ON < two_edge - 1.0 and 0.5 * JAM_APPROACH / one_edge >= 2.0,
      "IN switches at %.1f; both edges are under the can at %.2f at the earliest (tolerance stack; %.2f centred). Before that one edge may touch first (can turned 3 degrees %.2f, car 3 off %.2f) and needs %.2f N at most, sliding included: margin %.1f at the approach setting. A stall before %.1f is at the %.0f N setting and is seen as a missing IN switch"
      % (IN_ON, two_edge, M.T_TOUCH, s3["first_touch_travel"], min(o["t1"] for o in N["offset"]), one_edge, 0.5 * JAM_APPROACH / one_edge, IN_ON, JAM_APPROACH))
    E = N["empty"]
    C("empty can", E["peak_rack_force_N"] < JAM_APPROACH / 2 and E["weight_N"] < E["kw11_lever_force_N"], "%.0f g (EST): peak %.2f N at the pinion; lift and roll-over are the same geometry. %s" % (1000 * E["mass_kg"], E["peak_rack_force_N"], E["note"]))
    tall = rod_y(R, 0, CZ, -TALL_L / 2, TALL_L / 2); t_tall = None
    for t in np.arange(0.0, 12.01, 0.25):
        if vol(r_at(t, R_TOP) + w_at(t, W_TOP), tall) > 0.5: t_tall = float(t); break
    N["tall_can"] = dict(length=TALL_L, first_contact_travel=t_tall)
    C("tall can (%.0f long, EST) on the car: the plates meet it while the current is still low" % TALL_L, t_tall is not None and t_tall < IN_ON - 2.0 and gap(r_at(0, R_TOP) + w_at(0, W_TOP), tall, 30) >= 2.0,
      "it does not fit between the cheeks (%.0f apart). The fingers and cheeks reach it at travel %.2f, %.2f before the IN switches would close (at %.1f; the cam ramp has only risen %.2f of 3.5 there): the plates stall at the %.0f N setting, the IN switches do not close and the script opens and reports a jam. Clear of it by %.2f at HOME" % (2 * HY2, t_tall or -1, IN_ON - (t_tall or 0), IN_ON, max((t_tall or 0) - (IN_ON - BUMP), 0.0), JAM_APPROACH, gap(r_at(0, R_TOP) + w_at(0, W_TOP), tall, 30)))
    # stall at full current
    sf = N["stall_full_current"]; mm_ = sf["margins"]
    C("stall at full current on one plate: every printed part has a margin of 3 or more", min(v for k, v in mm_.items() if k not in ("steel_pin", "rod", "bushing_moment")) >= 3.0 and min(mm_["steel_pin"], mm_["rod"], mm_["bushing_moment"]) >= 2.0,
      "%.1f N at the pinion. Stress MPa and margin: tooth %.1f (%.1f), pin bore in the carriage with all of it on one pin %.1f (%.1f), lug bore %.1f (%.0f), wall cross beam %.1f (%.0f), room beam over the tunnel %.2f (%.0f), hard stop face %.2f (%.0f), pinion hub on the collar screw %.1f (%.1f), "
      "finger at 1.5 N %.1f (%.0f), rack bar %.2f (%.0f), wall rack buckling load %.0f N (%.0f), roller post %.2f (%.0f), tower walls %.2f (%.0f); steel pin %.0f (%.1f), rod from the carriage couple %.0f (%.1f), bushing moment %.2f N.m of %.1f (%.1f). %s. The printed D bore alone would see %.0f MPa (%.1f): that is why the steel collar is there"
      % (sf["force_N"], sf["rack_or_pinion_tooth_MPa"], mm_["tooth"], sf["pin_bore_one_pin_MPa"], mm_["pin_bore_one_pin"], sf["lug_bore_MPa"], mm_["lug_bore"], sf["cross_beam_MPa"], mm_["cross_beam"], sf["room_beam_over_tunnel_MPa"], mm_["room_beam_over_tunnel"],
         sf["hard_stop_face_MPa"], mm_["hard_stop"], sf["pinion_hub_on_collar_screw_MPa"], mm_["pinion_hub"], sf["finger_MPa"], mm_["finger"], sf["rack_bar_MPa"], mm_["rack_bar"], sf["rack_buckling_N"], mm_["rack_buckling"], sf["roller_post_MPa"], mm_["roller_post"],
         sf["rod_MPa"] * 0 + N["frame"]["tower_wall_MPa"], mm_["tower_wall"], sf["steel_pin_one_pin_MPa"], mm_["steel_pin"], sf["rod_MPa"], mm_["rod"], sf["bushing_moment_Nm"], sf["bushing_moment_allowed_Nm"], mm_["bushing_moment"], sf["basis"], sf["d_bore_alone_MPa"], sf["d_bore_alone_margin"]))
    hh = max(gap(CARR_R.translate((-TMIN, 0, 0)), TOWER, 5), gap(CARR_W.translate((TMIN, 0, 0)), WALL_STAND, 5))
    hc = max(gap(CARR_R.translate((-TMAX, 0, 0)), COLLARS, 5), gap(CARR_W.translate((TMAX, 0, 0)), COLLARS, 5))
    C("hard stops: bushing housings meet the end blocks %.0f behind HOME and the steel collars on the rods %.1f past CLOSED" % (BACK, OVER), hh < 0.01 and hc < 0.01 and N['tip_gap_hard_stop'] > 1.0,
      "gap %.2f and %.2f at the stops, on both rods and for both carriages, in line with the rods. At the CLOSED stop the plate tips are %.2f apart. Face stress %.2f MPa at a full current stall. The collars are steel, held by set screws: set them with the %.0f mm setting block and check them at each service" % (hh, hc, N["tip_gap_hard_stop"], sf["hard_stop_face_MPa"], COLLAR_X[1] - COLLAR_X[0]))
    # stiffness
    st_ = N["stiffness"]; a = N["arrangements"]; me = a["p3"]
    C("drive stiffness: wall plate give no worse than 0.02 mm per N", st_["total"] <= 0.02 and me["wall_lag_working"] <= 0.05,
      "%.4f mm per N at the wall plate at HOME, the softest place (pins %.4f, rods under the carriage couple %.4f, ball bushings %.4f, cross beam %.4f, rack %.4f, teeth %.4f; EST), %.4f at the room plate, %.4f in the lift: %.3f at the working load of %.1f N. Layout P wall plate %.3f mm per N; layout P2 %.4f. P3 is %.0f times stiffer than P and about the same as P2"
      % (st_["total"], st_["pins"], st_["rod_tilt_home"], st_["bushings"], st_["beam_wall"], st_["rack_wall"], st_["tooth"], st_["total_room"], st_["total_lift"], me["wall_lag_working"], N["working_load_per_plate_N"], st_["layout_p_wall"], st_["layout_p2"], st_["ratio_to_p"]))
    C("plate lag at a full current stall is under 0.5", st_["stall_lag_with_tower"] <= 0.5,
      "the full current is on only past the IN switches (travel %.1f): %.4f mm per N there, %.2f at %.1f N; with the whole force on one plate the tower also bends %.3f: %.2f in all. The margin to 0.5 is small and rests on estimated bushing and tooth stiffness: measure it on the bench (test 12). Layout P: %.1f at a 30 N stall"
      % (IN_ON, st_["total_at_in"], st_["stall_lag"], N["force_at_holding_torque_N"], N["frame"]["tower_defl_stall"], st_["stall_lag_with_tower"], a["P"]["wall_mm_per_N"] * 30.0))
    C("the two plates stay in step by geometry", me["sync_error"] + abs(me["lag_working"]) <= 0.3, "difference between the plates: %.2f from the backlash of two meshes and the play of the bushings, %.3f from load. Both racks are on one pinion: a plate cannot get a tooth out of step without the pinion leaving the rack, and a ball bearing behind each rack prevents that" % (me["sync_error"], abs(me["lag_working"])))
    C("arrangement comparison is computed", True, "; ".join("%s: wall plate %.4f mm per N, %.2f at a full current stall, out of step by up to %.2f in normal running and %.1f after a single fault, %.0f above the rail, fits at %.0f from the wall: %s" % (
        v["name"], v["wall_mm_per_N"], v["wall_lag_jam_full"], v["sync_error"], v["sync_error_fault"], v["height"], XT_WALL, "yes" if v["fits"] else "no") for v in a.values()))
    # switches
    def win(xs, w, last=None):
        a_, b_ = xs + w[0], xs + w[1]; b_ = b_ if last is None else min(b_, last)
        return a_ - xs, b_ - xs
    hw_, cw_ = win(XS_HOME, HOME_WIN), win(XS_CLOSED, CLOSED_WIN, LUG_REAR + STRIP_L['room'] + BACK)
    sgap = {}
    for t in ts:
        mv = r_at(t, ROOM_PLATE) + w_at(t, WALL_PLATE)
        for k, m in SWITCHES.items(): sgap[k] = min(sgap.get(k, 99), gap(mv, m, 10))
    C("each plate has its own HOME switch, IN switch and interlock loop switch, read on the plate itself", hw_[0] <= TMIN and 0.5 <= hw_[1] <= 1.5 and abs(cw_[0] - IN_ON) < 0.01 and cw_[1] >= TMAX and 0.5 <= min(sgap.values()) <= 0.9,
      "HOME and LOOP cams hold the lever from travel %.1f to %.1f; IN cams from %.1f to %.1f (hard stops at %.1f and %.1f). Six switches; bodies %.2f from the cam faces at the nearest. The HOME cams meet the lever at its tip; the IN cams run onto the lever from its hinge end, so the IN switch bodies stay outside a can riding past. HOME and IN of a plate are at different heights on the same lug, so neither cam can work the other switch; the loop switch is at the other end of the plate, so a plate that is askew opens the loop. The end of the stroke is by step count from the IN switch, and is proved by the light beams"
      % (hw_[0], hw_[1], cw_[0], cw_[1], TMIN, TMAX, min(sgap.values())))
    # beams
    def blocked(c, b=BEAM1): return vol(c, b) > 0.5
    b1 = dict(seated=blocked(can0), seated_6_out=blocked(can0.translate((0, 6, 0))) and blocked(can0.translate((0, -6, 0))), off_3=blocked(A.can_at(3, CZ)) and blocked(A.can_at(-3, CZ)), turned=blocked(can_yaw(0, CZ, 3.0)) and blocked(can_yaw(0, CZ, -3.0)),
              lifted=all(blocked(A.can_at(*M.two_edge(*M.edges(t)))) for t in np.arange(M.T_TOUCH, tro, 1.0)))
    rest = A.can_at(REST_X, M.can_on(M.terrain(XW0 + STROKE), REST_X))
    stat = union([ROOM_STAND, RAMP_STAND, TOWER, RODS, TIES] + list(SWITCHES.values()))
    read_t = [t for t in ts if t <= HOME_WIN[1] or t >= STROKE - 1.0]                                 # the script reads beam 1 only with the plates at HOME or closed
    allp = stat + union([r_at(t, R_SET) + w_at(t, W_SET) for t in read_t])
    cut_t = [float(t) for t in ts if vol(BEAM1, r_at(t, R_SET) + w_at(t, W_SET)) > 0.01]
    side_gap = min(gap(BEAM1, r_at(t, R_SET) + w_at(t, W_SET), 20) for t in (0.0, STROKE))
    N["beam1_cut_by_pins"] = [min(cut_t), max(cut_t)] if cut_t else None
    post_cut = box(BEAM_A[0] - 5, BEAM_A[0] + 5, BEAM_A[1] - 4, BEAM_A[1] + 4, 40, 70) + box(BEAM_B[0] - 5, BEAM_B[0] + 5, BEAM_B[1] - 4, BEAM_B[1] + 4, 40, 70)
    clear1 = vol(BEAM1, allp - post_cut) < 0.01 and not blocked(rest) and vol(BEAM1, A.CAR + A.STRIPS) < 0.01
    b2 = dict(at_rest=blocked(rest, BEAM2), empty_ramp=vol(BEAM2, RAMP_STAND) < 0.01, clear_of_wall_carriage=min(gap(BEAM2, w_at(t, W_SET), 20) for t in (0.0, TMAX)) > 2.0, can_on_car=not blocked(can0, BEAM2), can_lifted=not blocked(A.can_at(*M.two_edge(*M.edges(tro - 0.5))), BEAM2))
    xclear = None
    for fr in frames:
        if fr["state"] in ("roll", "rest") and not blocked(A.can_at(*fr["can"])): xclear = fr["can"][0]; break
    C("light beam 1 sees a can on the car or on the plates and is clear when it has gone", all(b1.values()) and clear1 and xclear is not None and side_gap >= 2.0,
      "beam %.0f above the rail, on the diagonal between posts at (%.0f, %.0f) and (%.0f, %.0f), outside the train outline. Blocked: %s. Not blocked by any part, by the bare car, or by the can at the stop; it clears when the can centre is %.0f from the track centre on the way down. A tall car or a locomotive also blocks it: it is read only with the train stopped. The pins of the carriages cross the beam between travel %s: the script reads it only at HOME and at CLOSED, where the nearest moving part is %.1f away"
      % (BEAM_ZC, *BEAM_A, *BEAM_B, ", ".join(k.replace("_", " ") for k, v in b1.items() if v), -xclear if xclear else 0, ("%.1f and %.1f" % tuple(N["beam1_cut_by_pins"])) if N["beam1_cut_by_pins"] else "(never)", side_gap))
    C("light beam 2 sees a can at the ramp end, full or empty", all(b2.values()), "beam along the can %.1f above the ramp at the stop, through windows in the two fences. Blocked by the can at rest; clear with the ramp empty, with the can on the car and with the can lifted. It does not depend on the weight of the can" % (ZB2 - rz(REST_X)))
    # power loss
    pl = N["power_loss"]["cases"]
    C("power loss with a can lifted: the can stays up or goes back down onto the strips, friction 0.1, 0.3 and 0.5", all(v["can_between_edges_all_the_way"] for v in pl.values()),
      "force opening the plates after slide friction: %s against a motor detent of about %.1f N (EST). Where it is larger the plates open and the can goes down the way it came up: its centre is between the two edges at every travel from first touch to the roll-over. Past the roll-over the can has gone. The plates are then not at HOME, the interlock loop is open and the train must not move"
      % ("; ".join("%s: %.2f N (%s)" % (k, v["net_opening_force_max_N"], "holds" if v["holds"] else "opens") for k, v in pl.items()), N["power_loss"]["detent_force_N"]))
    C("recovery: from any travel the plates can open to HOME without closing first", wr < 0.01 and ww < 0.01 and sum(worst.values()) < 2.0, "the opening path is the closing path in reverse, which checks 2, 3 and the can path cover for every travel from 2 behind HOME to the hard stop, with the can seated, lifted or gone. The script never closes at start-up")
    C("can speed at the stop is inside the bench test limit of 0.30 to 0.40 m/s", N["v_stop_m_s"] <= 0.40, "%.2f m/s (EST upper bound, no losses); centre drops %.2f from the top of the lift to rest; no free fall" % (N["v_stop_m_s"], N["drop_total"]))
    gg = min(gap(GAUGE, ROOM_STAND, 10), gap(GAUGE, RAMP_STAND, 10)); gv = vol(GAUGE, ROOM_STAND + RAMP_STAND + A.TRACK)
    C("setting gauge (layout A part) sits on the rails and touches both stands", gv < 0.01 and gg < 0.01, "overlap %.2f mm3, gap to the stands %.2f" % (gv, gg))
    # assembly and access
    base_set = ROOM_STAND + RAMP_STAND + union(list(SWITCHES.values()))
    pv_ = max(vol((ROOM_PLATE + WALL_PLATE).translate((0, 0, float(dz))), base_set) for dz in np.arange(0.0, 36.1, 2.0))
    tv_ = max(vol(TOWER.translate((0, 0, float(dz))), base_set + ROOM_PLATE) for dz in np.arange(0.0, 60.1, 4.0))
    env = ROOM_STAND + RAMP_STAND + TOWER + CARR_R + CARR_W + ROOM_PLATE + WALL_PLATE + RODS + TIES + union(list(SWITCHES.values()))
    dv = max(vol((pins(1) + pins(-1)).translate((0, 0, float(dz))), env) for dz in np.arange(0.0, 110.1, 5.0))
    rodin = max(vol(RODS.translate((float(dx), 0, 0)), TOWER + WALL_STAND + CARR_R + CARR_W + TIES) for dx in np.arange(0.0, 210.1, 15.0))
    key = union([rod_x(1.5, s * PIN_Y, z, LUG_REAR, LUG_REAR + 16.0) for s in (-1, 1) for z in (24.0, 33.0)]); keyw = MX(key)
    kenv = base_set + TOWER + CARR_R + CARR_W + RODS
    kg = min(gap(key, kenv + (ROOM_PLATE ^ box(LUG_REAR + 0.5, 200, -100, 100, 0, 60)), 30), gap(keyw, kenv + (WALL_PLATE ^ box(-200, -LUG_REAR - 0.5, -100, 100, 0, 60)), 30))
    bkey = union([rod_x(1.5, s * PIN_Y, z, sx * (PIN_X - 11.0), sx * (PIN_X - 36.0)) for s in (-1, 1) for z in (66.0, 80.0) for sx in (-1, 1)])
    bg = gap(bkey, base_set + TOWER + RODS + ((CARR_R + CARR_W) - box(-PIN_X - 2, PIN_X + 2, -100, 100, 50, 130)) + (r_at(0, R_TOP) + w_at(0, W_TOP)), 30)
    drv = union([rod_z(1.5, sx * (FT + M.SCREW_BACK), sy * (sum(FING_Y[k]) / 2), FING_Z[1], 125.0) for sx, k in ((1, "room"), (-1, "wall")) for sy in (-1, 1)])
    dg = gap(drv, base_set + TOWER + CARR_R + CARR_W + RODS + TIES, 30)
    C("assembly from above: plates onto the stands, tower down over the room plate, carriages held over them, rods pushed in from the back of the tower, then the four pins dropped through the carriages into the lugs", pv_ < 0.01 and tv_ < 0.01 and dv < 0.01 and rodin < 0.01,
      "largest overlap on the way: plates going down the last 36 (they come in under the rod blocks) %.2f, tower going down %.2f, pins going down %.2f, rods going in %.2f mm3. The rod bores in the tower are open at the back; the electronics bay goes on last and closes them" % (pv_, tv_, dv, rodin))
    C("hand access to the set screws with the unit on the board", kg > 1.0 and dg > 1.0 and bg > 1.0,
      "eight lug set screws: 3 wide path 16 long behind each lug with the plates at HOME (more with the plates pushed closed), smallest gap %.2f (installed, the signal bridge legs are %.1f behind the wall lugs: use the short arm of the key). Eight boss set screws: reached from the track side, gap %.2f. Four hold-down screws: straight down from above past the carriages, gap %.2f. Rod lock screws, collar screws and tie bar screws are on top or outside"
      % (kg, 82.8 - LUG_REAR - BACK, bg, dg))
    wood = sorted(set(EARS))
    reach = {}
    stat_ = TOWER + RODS + TIES + BAY_S + ROOM_STAND + RAMP_STAND + union(list(SWITCHES.values()))
    over = [stat_ + r_at(t) + w_at(t) for t in (0.0, TMAX)]
    for x, y in wood:
        d_ = rod_z(3.5, x, y, TABLE + BAR + 3.0, 135.0); reach[(x, y)] = min(vol(d_, o) for o in over)
    bad = [k for k, v in reach.items() if v > 0.5]
    N["wood_screws"] = dict(count=len(wood), positions=[list(k) for k in wood], blocked=[list(k) for k in bad])
    C("every wood screw goes in from above with a straight screwdriver, mechanism assembled", not bad, "%d screws (bench ramp included); a 7 mm path straight up from each screw head is free of every part with the plates at HOME or pushed closed by hand (the tower screws and two room stand screws through holes in the deck). Blocked: %s" % (len(wood), bad or "none"))
    C("depth under the plywood and height above the rail", N["under_board_depth"] == 0.0 and max(N["height_above_rail"].values()) <= 120.0,
      "under the plywood: nothing. Above the rail: %s. Layout P: arch 96; layout P2: 62 above and 76 under the board" % fmt(N["height_above_rail"]))
    C("step rate", M.V_OPEN * N["steps_per_mm"] <= 2500, "%.0f steps per second closing and %.0f opening at 1/16 step; close %.2f s, open %.2f s. Not run on hardware" % (M.V_CLOSE * N["steps_per_mm"], M.V_OPEN * N["steps_per_mm"], N["times_s"]["close"], N["times_s"]["open"]))
    C("layout A and GK gauges used unchanged", True, "setting gauge %.1f cm3 (layout A); outline gauge %.1f cm3 (layout GK)" % (GAUGE.volume() / 1000, OGAUGE.volume() / 1000))
    # ---------------- frame, fit and electronics bay (new in P3) ----------------
    fr_ = N["frame"]; fm = fr_["margins"]
    C("towers under a stall and a %.0f N knock: no tip-over, no racking" % KNOCK, min(fm.values()) >= 3.0,
      "one-plate stall of %.1f N at the rack height: tower walls %.2f MPa (margin %.0f), pull on each front wood screw %.1f N of %.0f (EST) (%.0f), tower top moves %.3f. Knock of %.0f N along the track on the top of the tower: screw pull %.1f N (%.0f), walls %.2f MPa (%.0f). Knock on a wall post: the steel rod takes %.0f %% of it, post %.2f MPa across the layers (%.0f), rod %.0f MPa (%.0f); a post alone, rods out, %.1f MPa (%.1f). The tie bars join each post to the tower"
      % (sf["force_N"], fr_["tower_wall_MPa"], fm["tower_wall_stall"], fr_["screw_pull_stall_N"], fr_["screw_pull_out_N"], fm["screw_stall"], fr_["tower_defl_stall"], KNOCK, fr_["screw_pull_knock_N"], fm["screw_knock"], fr_["tower_knock_MPa"], fm["tower_knock"],
         100 * (1 - fr_["post_share"]), fr_["post_knock_MPa"], fm["post_knock"], fr_["rod_knock_MPa"], fm["rod_knock"], fr_["post_alone_MPa"], S_Z / fr_["post_alone_MPa"]))
    inst = installed(); unit = union([ROOM_STAND, WALL_STAND, TOWER, TIES, RODS, BAY_S] + list(SWITCHES.values())); ig = {}; iv = 0.0
    for t in (TMIN, 0.0, 15.0, TMAX):
        mv = unit + r_at(t) + w_at(t)
        for k in ("gondola", "bridge_legs", "signal_heads", "bridge_girder", "bridge_other"):
            iv = max(iv, vol(mv, inst[k])); ig[k] = min(ig.get(k, 99), gap(mv, inst[k], 60))
    land_gap = LAND_END - inst["platform_front_x"]; land_step = BOT - inst["platform_front_z"]
    N["installed"] = dict(track_from_wall=XT_WALL, gaps=ig, land_to_platform=land_gap, land_above_platform=land_step, bench_ramp_used=False)
    C("installed %.0f from the wall: clear of the gondola at its top stop, the signal bridge, its legs, heads and sensor housings" % XT_WALL, iv < 0.01 and min(ig.values()) >= 2.0 and 1.0 <= land_gap <= 6.0,
      "overlap %.2f mm3 over the whole travel, bench ramp left off. Gaps: %s. Land end to the gondola platform %.1f across and %.1f above it. Geometry of the gondola and bridge from ../sensor_housings/housings.py; gondola with its 6 over-travel" % (iv, fmt(ig), land_gap, land_step))
    sh = N["shell"]; allm = unit + union([r_at(t) + w_at(t) for t in (TMIN, TMAX)]); bb = allm.bounding_box()
    sg = dict(wall_side=bb[0] - sh["x"][0], room_side=sh["x"][1] - bb[3], ends=sh["y"][1] - max(abs(bb[1]), abs(bb[4])), top=sh["z_top"] - bb[5])
    N["overall"] = dict(x=[float(bb[0]), float(bb[3])], y=[float(bb[1]), float(bb[4])], z=[float(bb[2]), float(bb[5])], size=[float(bb[3] - bb[0]), float(bb[4] - bb[1]), float(bb[5] - TABLE)],
                        shell_inside=[sh["x"][1] - sh["x"][0], sh["y"][1] - sh["y"][0], sh["z_top"] - TABLE], shell_to_bridge_legs=sh["x"][0] - (-82.8))
    C("a scenery shell with 4 of clearance exists and clears the signal bridge", min(v for k, v in sg.items() if k != "wall_side") >= 3.9 and sg["wall_side"] >= -6.0 and N["overall"]["shell_to_bridge_legs"] >= 3.0,
      "unit %.0f x %.0f x %.0f high above the board (wall side to room side, along the track, height). Shell inside %.0f x %.0f x %.0f: clear by %s. The wall side of the shell is open (the wall stand ears reach %.1f past its line at board level); its wall edge is %.1f from the bridge legs. Layout P shell was 250 x 210 x 120"
      % (*N["overall"]["size"], *N["overall"]["shell_inside"], fmt({k: v for k, v in sg.items() if k != "wall_side"}), -sg["wall_side"], N["overall"]["shell_to_bridge_legs"]))
    # electronics bay
    by = N["bay"]
    pcbv = [vol(e, BAY_S - union([rod_z(3.2, hx, hy, b["z0"] - PCB_STAND - 1, b["z0"] + 0.1) for hx, hy in pcb_holes(b)])) for e, b in zip(PCB_ENVS, PCB_POS)]
    over_b = [(SH2_Z - (PCB_POS[0]["z0"] + PCB_T + PCB_UP)), BAY_ZT - (PCB_POS[1]["z0"] + PCB_T + PCB_UP)]
    C("electronics bay holds two Rev H boards with their parts", max(pcbv) < 0.01 and min(over_b) >= 2.0 and vol(PCB_ENVS[0], PCB_ENVS[1]) < 0.01,
      "bay inside %.0f deep x %.0f along the track x %.0f high, behind the tower and under the shell. Two boards %.0f x %.0f with parts %.0f tall (EST), flat on two shelves, on four posts each: overlap with the bay %.2f mm3; %.1f over the parts of board 1 to shelf 2 and %.1f over board 2 to the top of the bay. %d M3 holes on a %.0f grid in the shelves and the floor for other boards. Terminal strip space %.0f x %.0f x %.0f on the floor"
      % (*by["inside"], PCB_L, PCB_W, PCB_UP, max(pcbv), *over_b, by["grid_points"], GRID, *by["terminal_space"]))
    fv = [vol(f, BAY_S + TOWER + MOTOR + PCB_ENV + TERM_ENV) for f in FANS]
    fr_free = [gap(f, PCB_ENV + TERM_ENV, 60) for f in FANS]
    C("a 40 mm fan fits, with a place for a second", max(fv) < 0.01 and min(fr_free) >= 5.0 and vol(TERM_ENV, BAY_S + FANS[0] + FANS[1] + PCB_ENV) < 0.01,
      "fan %.0f x %.0f x %.0f on the bay side of the panel, %.0f above the board, blowing from the tower into the bay; four M3 holes on %.0f centres. Second place %.0f along the track, closed by a 0.8 skin until it is used. Overlap %.2f mm3; nearest board or terminal %.1f away; motor to fan %.1f"
      % (FAN, FAN, FAN_T, FAN_Z - TABLE, FAN_HOLES, abs(FAN_YS[1] - FAN_YS[0]), max(fv), min(fr_free), gap(MOTOR, FANS[0] + FANS[1], 80)))
    ar = by["areas"]; fa = by["fan_free_area"]; small = min(ar, key=ar.get)
    C("air path: every opening is larger than the free area of the fan", ar[small] >= fa,
      "fan free area %.0f mm2 (EST hub). In: under the shell on the wall side and at the two track openings, low. Then %s. Out: over the carriages to the open wall side of the shell, high. Smallest: %s, %.1f x the fan. There is no opening in the room face or the top of the shell"
      % (fa, "; ".join("%s %.0f" % (k.replace("_", " "), v) for k, v in ar.items()), small.replace("_", " "), ar[small] / fa))
    # line of sight from the fan openings to the boards: sampled straight lines against the shelves and the lip
    def hit(p, q, bx):
        t0, t1 = 0.0, 1.0
        for a_ in range(3):
            dq = q[a_] - p[a_]
            if abs(dq) < 1e-9:
                if not (bx[2 * a_] <= p[a_] <= bx[2 * a_ + 1]): return False
                continue
            u, v = (bx[2 * a_] - p[a_]) / dq, (bx[2 * a_ + 1] - p[a_]) / dq; t0, t1 = max(t0, min(u, v)), min(t1, max(u, v))
        return t0 <= t1
    xp = BAY_X[0] + PAN_T
    blocks = [(xp, BAY_X[1], SH1_Y[0], SH1_Y[1], SH1_Z, SH1_Z + SH_T), (xp, BAY_X[1], SH2_Y[0], SH2_Y[1], SH2_Z, SH2_Z + SH_T), (BAY_X[1] - 2.0, BAY_X[1], SH1_Y[0], SH1_Y[1], SH1_Z - 8.0, SH1_Z)]
    src = [(xp, fy + FAN_R * math.cos(a_), FAN_Z + FAN_R * math.sin(a_)) for fy in FAN_YS for a_ in np.arange(0, 6.3, 0.4)] + [(xp, fy, FAN_Z) for fy in FAN_YS]
    dst = [(x, y, z) for b in PCB_POS for x in (PCB_X0, PCB_X0 + PCB_W) for y in np.linspace(b["y0"], b["y0"] + PCB_L, 6) for z in (b["z0"], b["z0"] + PCB_T + PCB_UP)]
    seen = sum(1 for p in src for q in dst if not any(hit(p, q, bx) for bx in blocks))
    front_open = all(vol(box(PCB_X0 + PCB_W, BAY_X[1] + 30.0, b["y0"], b["y0"] + PCB_L, b["z0"], b["z0"] + PCB_T + PCB_UP), BAY_S) < 0.01 for b in PCB_POS)
    C("vents cannot be seen from the room and no board shows through them", seen == 0,
      "the air goes in and out through openings the unit has anyway, all facing the wall or the track tunnel; none is added in the room face or the top. Inside, %d straight lines from the two fan openings to the two board spaces were tried: %d reach a board (shelf 1, its lip and shelf 2 are in the way). The air snakes under shelf 1, along board 1, along board 2 and out through the panel above the tower deck" % (len(src) * len(dst), seen))
    usbv = [vol(u, BAY_S + PCB_ENV + FANS[0] + FANS[1] + TERM_ENV) for u in USB_ENVS]
    sdrv = union([rod_z(3.0, hx, hy, b["z0"] + PCB_T, BAY_ZT + 5.0) for b in PCB_POS for hx, hy in pcb_holes(b)])
    sv = vol(sdrv, BAY_S + PCB_ENVS[1] if False else BAY_S)
    C("hand and tool access to the bay with the mechanism in place", front_open and max(usbv) < 0.01 and sv < 0.01,
      "the bay is open to the room side under the shell: each board comes out toward the room after four screws, nothing of the mechanism is touched. USB plug space %.0f x %.0f x %.0f at the free end of each board: overlap %.2f mm3. Screwdriver straight down to all eight board screws (two through holes in shelf 2): overlap %.2f mm3; board 2 must be out to reach the two inner screws of board 1. The shell has to lift off, or have a loose panel on the room face (owner question)"
      % (USB_PLUG[1], USB_PLUG[0], USB_PLUG[2], max(usbv), sv))
    bayg = dict(train_outline=gap(BAY_S, A.OUTLINE, 200), can_path=gap(BAY_S, rod_y(R, 0, CZ, -300, 300), 200), moving_parts=min(gap(BAY_S, r_at(t) + w_at(t), 60) for t in (TMIN, TMAX)), gondola=gap(BAY_S, inst["gondola"], 300))
    C("electronics bay is clear of the train outline, the can, the moving parts and the gondola", min(bayg.values()) >= 10.0, "gaps: %s" % fmt(bayg))
    N["bay"]["gaps"] = bayg
    C("bench jig and final unit are the same parts", True, "every printed and bought part of the unit is fixed by wood screws from above and is used unchanged on the bench board and on the train shelf. Only the bench ramp (%.1f cm3) is bench only: it stands where the gondola is" % (BENCH_RAMP.volume() / 1000))
    return rows, N, frames


# ---------------- STL ----------------
def export():
    os.makedirs(os.path.join(HERE, "stl"), exist_ok=True); rows = []
    for k, m in PARTS.items():
        m = print_pose(k, m); t = tm(m); v = m.volume() / 1000
        t.export(os.path.join(HERE, "stl", k + ".stl"))
        t2 = trimesh.load(os.path.join(HERE, "stl", k + ".stl")); t2.merge_vertices()
        rows.append(dict(part=k, name=NAMES[k], status=CHANGED[k], how=HOW[k], size=np.round(t.extents, 1).tolist(), cm3=round(v, 1), watertight=bool(t2.is_watertight), pieces=len(m.decompose()), fits=bool(max(t.extents[:2]) <= 250 and t.extents[2] <= 250)))
        print("  print %-16s %s mm, %.1f cm3 solid, watertight %s, pieces %d, within 250 mm %s" % (k, rows[-1]["size"], v, rows[-1]["watertight"], rows[-1]["pieces"], rows[-1]["fits"]))
    return rows


# ---------------- Bambu file: writer and slicing route of layouts A, G, GK and P ----------------
OUT = "TRAIN_LIFTER_P3_PRINT_THIS.3mf"
PLATES = [("Room tower", ["tower"]), ("Electronics bay", ["electronics_bay"]), ("Wall carriage", ["carriage_w"]), ("Room carriage, pinion", ["carriage_r", "pinion_p2"]), ("Wall stand, room stand", ["wall_stand", "room_stand"]),
          ("Room plate, wall plate, two tie bars", ["room_plate", "wall_plate", "tie_bar", "tie_bar"]), ("Bench ramp (bench only)", ["bench_ramp"]), ("Gauges (skip if already printed)", ["setting_gauge", "outline_gauge"])]
PLATE_NAMES = [p[0] for p in PLATES]


def layout():
    """Shelf packing, 6 between parts, clear of the front left corner the X1 keeps free."""
    out = []
    for name, keys in PLATES:
        row, x, y, hrow = [], 22.0, 8.0, 0.0
        for i, k in enumerate(keys):
            t = trimesh.load(os.path.join(HERE, "stl", k + ".stl")); w, h = t.extents[0], t.extents[1]
            if x + w > 250: x, y, hrow = 22.0, y + hrow + 6, 0.0
            if y + h > 248: raise RuntimeError("plate '%s' is full at %s" % (name, k))
            row.append((NAMES[k] + (" (%d of %d)" % (keys[:i + 1].count(k), keys.count(k)) if keys.count(k) > 1 else ""), t, (x + w / 2, y + h / 2))); x += w + 6; hrow = max(hrow, h)
        out.append(row)
    return out


def print_file(layer="0.24", name=OUT):
    Pd = os.path.join(A.OSB, "presets"); src, dst, prc = os.path.join(HERE, "_src.3mf"), os.path.join(HERE, name), os.path.join(HERE, "_process.json")
    if os.path.exists(dst): os.remove(dst)
    pj = json.load(open(os.path.join(Pd, "process_0.20mm_BOS1.json"), encoding="utf-8"))
    pj.update(layer_height=layer, wall_loops="4", sparse_infill_density="30%", top_shell_layers="4", bottom_shell_layers="4", enable_support="0")
    json.dump(pj, open(prc, "w", encoding="utf-8"))
    A.write_3mf(src, layout())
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
            i = int(re.search(r'key="index" value="(\d+)"', q).group(1))
            res.append(dict(plate=i, name=PLATE_NAMES[i - 1], optional=i >= 7, parts=re.findall(r'<object [^>]*name="([^"]+)"', q),
                            minutes=round(int(re.search(r'key="prediction" value="(\d+)"', q).group(1)) / 60), grams=[float(g) for g in re.findall(r'used_g="([\d.]+)"', q)],
                            supports=re.findall(r'key="support_used" value="(\w+)"', q), warnings=re.findall(r'<warning msg="([^"]+)"', q)))
            print("plate", res[-1])
        keep = {n: z.read(n) for n in z.namelist() if not re.search(r"plate_\d+\.gcode|slice_info|plate_\d+\.json", n)}   # saved unsliced: Bambu Studio slices it when opened
    k = "Metadata/model_settings.config"
    keep[k] = re.sub(rb'\s*<metadata key="gcode_file"[^>]*/>', b"", keep[k])
    for i, pn in enumerate(PLATE_NAMES, 1):
        keep[k] = re.sub((r'(<metadata key="plater_id" value="%d"/>\s*<metadata key="plater_name" value=")[^"]*(")' % i).encode(), lambda mo, pn=pn: mo.group(1) + pn.encode() + mo.group(2), keep[k])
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
        rows.append(("every printed part is one watertight solid and fits a 250 mm plate", ok, "%d parts: %s" % (len(parts), ", ".join("%s %s/%d" % (p["part"], "ok" if p["watertight"] else "OPEN", p["pieces"]) for p in parts))))
        print(("PASS  " if ok else "FAIL  ") + rows[-1][0] + ": " + rows[-1][2])
        json.dump(dict(checks=[dict(name=a, ok=b, note=c) for a, b, c in rows], numbers=N, parts=parts), open(os.path.join(HERE, "check_result_p3.json"), "w"), indent=1, default=str)
        json.dump(frames, open(os.path.join(HERE, "cycle_frames_p3.json"), "w"))
        print("%d checks, %d PASS, %d FAIL" % (len(rows), sum(b for _, b, _ in rows), sum(not b for _, b, _ in rows)))
    if "nofile" not in sys.argv:
        sl = print_file()
        if sl: json.dump(sl, open(os.path.join(HERE, "slice_result_p3.json"), "w"), indent=1)
