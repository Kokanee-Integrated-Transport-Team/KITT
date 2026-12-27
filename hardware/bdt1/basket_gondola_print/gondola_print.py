"""Ski gondola basket for the wall lift: printable model, checks, STL, 3MF and slice.
Units mm. Local axes (same as ../basket_styles): x out from the front face of the hanger plate (x = 0),
y along the track (0 = centre), z up from the basket floor under the resting can.
Nothing here has been printed or tested. EST = estimate, NV = not verified.
No sensor, wire or electronics on the basket: every sensor is fixed elsewhere.

Run:  py gondola_print.py            checks, STL, 3MF, slice
      py gondola_print.py nofile     checks and STL only
"""
import sys, os, json, math, re, subprocess, zipfile, uuid
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
import numpy as np, trimesh, manifold3d
from manifold3d import CrossSection, Manifold, FillRule, JoinType
manifold3d.set_min_circular_angle(6.0); manifold3d.set_min_circular_edge_length(0.3)

# ---------------- fixed function numbers (from ../basket_styles/bs_core.py) ----------------
R, LCAN, M_CAN = 33.1, 123.0, 0.39
HY = 66.5                                   # inside half length (inside 133)
PAD_X = (3.0, 7.0)                          # 4 thick foam on the back wall
XC = PAD_X[1] + R                           # 40.1 can centre at rest
X_STEP, STEP_H, X_FRONT = 56.0, 2.5, 77.0
X_RAMP, X_GUARD, GUARD_HY, NOTCH_HY, OPEN_HY = 80.0, 95.0, 92.0, 85.0, 76.0
T2, T3 = math.tan(math.radians(2.0)), math.tan(math.radians(3.0))
Z0_TOP = 2411.218                           # floor z of local z = 0, basket at the top
OPEN_Z = (1035 - (Z0_TOP - 1350), 1225 - (Z0_TOP - 1350))
floor_z = lambda x: (x - XC) * T2
plat_z = lambda x: floor_z(X_STEP) + STEP_H + (x - X_STEP) * T2
Z_RAMP_END = plat_z(X_FRONT) + 0.5
ramp_z = lambda x: Z_RAMP_END + (x - X_RAMP) * T3
_TERR = np.vstack([np.stack([xs, [f(x) for x in xs]], 1) for a, b, f in ((PAD_X[1], X_STEP, floor_z), (X_STEP, X_FRONT, plat_z), (X_RAMP, 125.0, ramp_z))
                   for xs in [np.arange(a, b + 1e-6, 0.1)]])
def can_z(x):
    dx = x - _TERR[:, 0]; ok = np.abs(dx) < R
    return float(np.max(_TERR[ok, 1] + np.sqrt(R * R - dx[ok] ** 2)))
ZC = can_z(XC)

# ---------------- the lift side (from ../wall_lift/lift_design.py, converted to local axes) ----------------
X_WALL_TO_LOCAL = 55.1                      # hanger plate front face is 55.1 from the wall face
ZPC = 2402.5 - Z0_TOP                       # gantry plate centre = -8.718
HANG_T, HANG_HY = 8.0, 40.0                 # hanger plate 80 x 8 x 87.5
HANG_Z = (ZPC - 62.5, ZPC + 25.0)           # bottom edge, top FRONT edge (16.282)
PLATE_T = 6.0
NUT_Y, NUT_Z, NUT_H = 50.3, 50.0, 7.8       # wheel nuts stand 7.8 off the plate front (NV)
X_RAIL_FRONT, X_WALL = -15.1, -55.1
GUARD_NOT_MOVED = 145.0 - 55.1              # guard front if it stays at lift x = 145
# cleat and lock, DEFINED HERE (lift_design.py has the hook only as a box)
BEVEL = 8.0                                 # 45 deg bevel over the full 8: top edge is 8 lower at the plate side
THUMB_Z = ZPC - 24.0                        # M5 thumb screw: on the centre line, 24 below the plate centre
HOOK_BACK = 0.3                             # hook to gantry plate
HOOK_HY = 37.0

# ---------------- design numbers ----------------
ZB, ZSPR, RISE, RB = -20.0, 62.0, 16.0, 10.0
W_BACK, W_END, SKIN, FLOOR_T, ROOF_T, EAVE = 3.0, 2.5, 2.0, 2.0, 2.0, 2.0
YE = HY + W_END                             # 69 outer end face
ROOF_X = 36.0                               # roof edge (concept 40)
ACX = X_FRONT / 2
STRIPE = (-9.0, -2.0)
WIN = (16.0, 61.0, 25.0, 58.0, 8.0)         # end window (concept 13 to 64 x 24 to 58)
WIN_CH = 1.4                                # lead-in chamfer on the inside edge of the end window
BWIN = (24.0, 48.0, 43.0, 58.0)             # back windows, |y| range and z range (two; the centre one is deleted)
SLOT = (38.0, 73.5, 22.0)                   # finger slot x range and half width at the straight part
INLAY = 0.6
S3 = (58.0, 0.0, 109.0, 12.5)               # assumed time-of-flight sensor position and half angle of view (deg), NV
BEAM = (XC, ZC, 6.0)                        # fixed infrared break-beam along y through both end windows: x, z, clear radius
BOSS = dict(back=(7.5, -6.4), front=(70.6, -5.5), top=(6.6, 50.0))
ROOF_SCREW = (20.0, 70.4)
ARM_SCREWS = (15.0, 23.0)
RHO_ASA = 1.07


# ---------------- helpers ----------------
def box(x0, x1, y0, y1, z0, z1): return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])
def cs(p):
    p = np.asarray(p, float)
    if np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]) < 0: p = p[::-1]     # make it counter-clockwise
    return CrossSection([list(map(tuple, p))], FillRule.Positive)
def ext_y(c, y0, y1): return c.extrude(y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0])               # section in (x, z)
def ext_x(c, x0, x1): return c.extrude(x1 - x0).transform([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0]])   # section in (y, z)
def ext_z(c, z0, z1): return c.extrude(z1 - z0).translate([0, 0, z0])                                   # section in (x, y)
def rod_y(r, x, z, y0, y1): return Manifold.cylinder(y1 - y0, r).rotate([90, 0, 0]).translate([x, y1, z])
def rod_x(r, y, z, x0, x1): return Manifold.cylinder(x1 - x0, r).rotate([0, 90, 0]).translate([x0, y, z])
def rod_z(r, x, y, z0, z1): return Manifold.cylinder(z1 - z0, r).translate([x, y, z0])
def mirror_y(m): return m.mirror([0, 1, 0])
def gap(a, b, lim=60.0): return float(min(a.min_gap(b, lim), lim))
def vol(a, b): return float((a ^ b).volume())
def tm(m):
    g = m.to_mesh(); return trimesh.Trimesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), process=False)
def rrect(x0, x1, z0, z1, r, n=9):
    r = (r,) * 4 if np.isscalar(r) else r; pts = []
    for (cx, cz, a0), rr in zip(((x0, z0, 180), (x1, z0, 270), (x1, z1, 0), (x0, z1, 90)), r):
        sx = 1 if cx == x0 else -1; sz = 1 if cz == z0 else -1
        if rr <= 0: pts.append((cx, cz)); continue
        for a in np.linspace(a0, a0 + 90, n): pts.append((cx + sx * rr + rr * math.cos(math.radians(a)), cz + sz * rr + rr * math.sin(math.radians(a))))
    return np.array(pts)
def ell(rx, rz): return CrossSection.circle(1.0, 128).scale([rx, rz]).translate([ACX, ZSPR])
def rect(x0, x1, z0, z1): return cs([(x0, z0), (x1, z0), (x1, z1), (x0, z1)])


# ---------------- sections ----------------
def silhouette():
    """end view outline: belly with round lower corners, arch top"""
    return cs(rrect(0, X_FRONT, ZB, ZSPR + 0.01, (RB, RB, 0, 0))) + (ell(ACX, RISE) ^ rect(0, X_FRONT, ZSPR, ZSPR + RISE + 1))
def roof_band(grow=0.0):
    b = (ell(ACX, RISE) - ell(ACX - ROOF_T, RISE - ROOF_T)) ^ rect(-1, ROOF_X, ZSPR, ZSPR + RISE + 1)
    return b.offset(grow, JoinType.Round) if grow else b
FLOOR_TOP = [(0, floor_z(0)), (X_STEP, floor_z(X_STEP)), (X_STEP, plat_z(X_STEP)), (X_FRONT, plat_z(X_FRONT))]
FLOOR_UND = [(0, floor_z(0) - FLOOR_T), (X_STEP + FLOOR_T, floor_z(X_STEP + FLOOR_T) - FLOOR_T), (X_STEP + FLOOR_T, plat_z(X_STEP + FLOOR_T) - FLOOR_T), (X_FRONT, plat_z(X_FRONT) - FLOOR_T)]
GROOVE = [(X_FRONT + 0.01, STRIPE[0]), (X_FRONT + 0.01, STRIPE[1]), (X_FRONT - 1.6, STRIPE[1] + 0.8), (X_FRONT - 1.6, STRIPE[0] - 0.8)]
HOOK_Z1 = 34.0
HOOK = [(0.5, HANG_Z[1] + 0.5), (-BEVEL + 1.8, HANG_Z[1] - BEVEL + 1.8), (-BEVEL + HOOK_BACK, HANG_Z[1] - BEVEL + 1.8), (-BEVEL + HOOK_BACK, HOOK_Z1 - 2), (-BEVEL + HOOK_BACK + 2, HOOK_Z1), (0.5, HOOK_Z1)]


def body_section():
    outer = cs(rrect(0, X_FRONT, ZB, 70, (RB, RB, 0, 0)))
    below_top = cs(FLOOR_TOP + [(X_FRONT, -40), (0, -40)]); below_und = cs(FLOOR_UND + [(X_FRONT, -40), (0, -40)])
    s = (outer ^ below_top) - (outer.offset(-SKIN, JoinType.Round) ^ below_und)
    s += rect(0, W_BACK, ZB + RB, ZSPR - 0.2)                                   # back wall, 3 thick
    s += rect(X_FRONT - 3.2, X_FRONT, STRIPE[0] - 1.5, STRIPE[1] + 1.5) ^ outer  # thicker skirt behind the stripe groove
    s = s.offset(-0.7, JoinType.Round).offset(0.7, JoinType.Round)              # every outside corner radius 0.7
    s -= cs(GROOVE)
    s += rect(W_BACK - 0.1, W_BACK + 1.0, 14.7, 15.5) + rect(W_BACK - 0.1, W_BACK + 1.0, 40.5, 41.3)   # pad seat ribs
    return s


def boss(x, z, wall_x, sy):
    """screw boss at an end of the tub. It grows out of the wall at 45 degrees so it prints with the tub on end."""
    r = 3.2; d = abs(x - wall_x) + r
    b = rod_y(r, x, z, HY - 9 - d, HY) + box(min(x, wall_x), max(x, wall_x), HY - 9 - d, HY, z - r, z + r)
    if x > wall_x: cut = cs([(wall_x, HY - 9 - d), (wall_x + d + 9, HY + 0.01), (wall_x, HY + 0.01)])
    else: cut = cs([(wall_x, HY - 9 - d), (wall_x, HY + 0.01), (wall_x - (d + 9), HY + 0.01)])
    b = b ^ ext_z(cut, z - r - 1, z + r + 1)
    b -= rod_y(1.25, x, z, HY - 9.5, HY + 1)
    return b if sy > 0 else mirror_y(b)


def make_body():
    m = ext_y(body_section(), -HY, HY)
    # hook: tapered ends so it prints with the tub on end and stays clear of the wheel nuts
    e = HOOK_HY + BEVEL
    m += ext_y(cs(HOOK), -e, e) ^ ext_z(cs([(0.5, -e), (0.5, e), (-BEVEL, HOOK_HY), (-BEVEL, -HOOK_HY)]), 0, 60)
    # thumb screw tab below the belly, flat on the hanger plate face
    zt = THUMB_Z - 9.5; top = ZB + RB + 1
    m += ext_x(cs([(-12 - (top - zt), top), (-12, zt), (12, zt), (12 + (top - zt), top)]).offset(-1.5, JoinType.Round).offset(1.5, JoinType.Round), 0, W_BACK)
    m -= rod_x(2.75, 0, THUMB_Z, -1, W_BACK + 1)
    for sy in (1, -1):
        m += boss(*BOSS["back"], W_BACK - 0.2, sy) + boss(*BOSS["front"], X_FRONT - 3.0, sy) + boss(*BOSS["top"], W_BACK - 0.2, sy)
        m -= ext_x(cs(rrect(BWIN[0] if sy > 0 else -BWIN[1], BWIN[1] if sy > 0 else -BWIN[0], BWIN[2], BWIN[3], 5)), -1, W_BACK + 2)     # back window
        m -= box(8, 12, min(sy * 30, sy * 48), max(sy * 30, sy * 48), -3.4, 1.0)                                # floor drain slot at the back
    x0, x1, h = SLOT; xm = (x0 + x1) / 2; tip = h + (x1 - x0) / 2
    through = ext_y(cs([(x0, -3.4), (x1, -3.4), (x1, 9), (x0, 9)]), -tip - 1, tip + 1)
    m -= through ^ ext_z(cs([(x0, -h), (xm, -tip), (x1, -h), (x1, h), (xm, tip), (x0, h)]), -5, 10)             # finger slot, pointed ends
    for xa, ys in DRIPS:                                                                                       # drip slots in the belly bottom
        for y in ys: m -= box(xa, xa + 14, y - 2.5, y + 2.5, ZB - 1, ZB + SKIN + 0.5)
    return m
DRIPS = ((12.0, (-50, 0, 50)), (50.0, (-20, 20)))


def end_wall(sy=1):
    """end wall at +y, built from 0.1 slabs so the edge chamfers are in the mesh. Returns (wall, blue inlay)."""
    sil = silhouette() - roof_band(0.2) - rect(-1, ROOF_X + 0.2, ZSPR + RISE - 0.01, ZSPR + RISE + 2)
    sil = sil.offset(-0.6, JoinType.Round).offset(0.6, JoinType.Round)
    win = cs(rrect(*WIN))
    holes = CrossSection()
    for k in ("back", "front", "top"): holes += CrossSection.circle(1.7, 32).translate(list(BOSS[k]))
    holes += CrossSection.circle(1.7, 32).translate(list(ROOF_SCREW))
    m = Manifold(); n = int(round(W_END / 0.1))
    for i in range(n):
        t0, t1 = i * 0.1, (i + 1) * 0.1; tin = t0; tout = W_END - t1                # distance from the inside face, from the outside face
        o = sil.offset(-max(0.6 - tout, 0.8 - tin, 0.0), JoinType.Round)
        w = win.offset(max(WIN_CH - tin, 0.5 - tout, 0.0), JoinType.Round)
        hl = holes.offset(max(1.5 - tout, 0.0), JoinType.Round)                     # countersink from the outside face
        m += ext_y(o - w - hl, HY + t0, HY + t1)
    sky = cs([(6, STRIPE[1]), (16, 9), (21, 5), (31, 18), (39, 8), (45, 12), (56, 2), (62, 7), (70, STRIPE[1])])
    art = ext_y(rect(-1, X_FRONT + 1, *STRIPE) + sky + rect(-1, X_FRONT + 1, ZSPR, ZSPR + RISE + 1), YE - INLAY, YE + 1)
    inl = m ^ art; m = m - art
    return (m, inl) if sy > 0 else (mirror_y(m), mirror_y(inl))


def make_roof():
    m = ext_y(roof_band().offset(-0.6, JoinType.Round).offset(0.6, JoinType.Round), -YE - EAVE, YE + EAVE)
    inner = ell(ACX - ROOF_T + 0.05, RISE - ROOF_T + 0.05)
    g = Manifold(); L = 9.0; y1 = HY - 0.15; n = 30
    for i in range(n):                                                              # gusset under each end, 45 degrees, for the end wall screw
        d = 9.0 * (i + 1) / n
        sec = (inner - inner.offset(-d, JoinType.Round)) ^ rect(9, 31, ZSPR + 2, ZSPR + RISE)
        g += ext_y(sec, y1 - L + i * L / n, y1 - L + (i + 1) * L / n)
    g -= rod_y(1.25, *ROOF_SCREW, y1 - 6.5, y1 + 1)
    m += g + mirror_y(g)
    for x in ARM_SCREWS: m -= rod_z(1.7, x, 0, ZSPR, ZSPR + RISE + 2)
    return m


def make_arm():
    def band(c, h):
        C = np.asarray(c, float); t = np.gradient(C, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); nr = np.stack([-t[:, 1], t[:, 0]], 1)
        return np.vstack([C + h * nr, (C - h * nr)[::-1]])
    sec = cs(band([(19, 75.5), (19, 85), (17.0, 91), (12.5, 96), (8, 98), (5, 98)], 3.5)) + cs(rrect(0, 10, 92, 104, 3)) + cs(rrect(11, 27, 71, 80.5, 2))
    sec = sec - ell(ACX + 0.1, RISE + 0.1)
    m = ext_y(sec, -6, 6)
    for x in ARM_SCREWS: m -= rod_z(1.25, x, 0, ZSPR, ZSPR + RISE * math.sqrt(max(1 - ((x - ACX) / ACX) ** 2, 0)) + 4.5)
    return m


def make_strip():
    sec = cs(GROOVE).offset(-0.15, JoinType.Miter) ^ rect(0, X_FRONT, -20, 10)
    return ext_y(sec, -HY + 0.2, HY - 0.2)


# ---------------- things that are not printed ----------------
def hanger():
    """hanger plate as the gondola needs it (printed part of the lift, 80 x 8 x 87.5)"""
    m = ext_y(cs([(-HANG_T, HANG_Z[0]), (0, HANG_Z[0]), (0, HANG_Z[1]), (-HANG_T, HANG_Z[1] - BEVEL)]), -HANG_HY, HANG_HY)
    return m - rod_x(3.2, 0, THUMB_Z, -HANG_T - 1, 1)
def gantry(): return box(-HANG_T - PLATE_T, -HANG_T, -62.5, 62.5, ZPC - 62.5, ZPC + 62.5)
def nuts():
    m = Manifold()
    for sy in (-1, 1):
        for sz in (-1, 1): m += box(-HANG_T, -HANG_T + NUT_H, sy * NUT_Y - 4.6, sy * NUT_Y + 4.6, ZPC + sz * NUT_Z - 4.6, ZPC + sz * NUT_Z + 4.6)
    return m
def can_at(x=XC, z=None, r=R): return rod_y(r, x, ZC if z is None else z, -LCAN / 2, LCAN / 2)
PAD = box(PAD_X[0], PAD_X[1], -55, 55, 16, 40)
KNOB = rod_x(8.0, 0, THUMB_Z, W_BACK, W_BACK + 9)                                   # M5 x 16 thumb screw with a 16 knob (EST)

BODY = make_body(); (WALL_P, INL_P), (WALL_N, INL_N) = end_wall(1), end_wall(-1)
ROOF, ARM, STRIP = make_roof(), make_arm(), make_strip()
HANGER, GANTRY, NUTS = hanger(), gantry(), nuts()
ASM = dict(tub=BODY, end_wall_pos=WALL_P, end_wall_neg=WALL_N, inlay_pos=INL_P, inlay_neg=INL_N, roof=ROOF, hanger_arm=ARM, stripe=STRIP)
NAMES = dict(tub="Tub (back, belly, floor, hook)", end_wall_pos="End wall, +y", end_wall_neg="End wall, -y", inlay_pos="Skyline inlay, +y", inlay_neg="Skyline inlay, -y",
             roof="Roof half shell", hanger_arm="Hanger arm (for looks)", stripe="Front stripe (dovetail)")
COLOUR = dict(tub="white", end_wall_pos="white", end_wall_neg="white", inlay_pos="blue", inlay_neg="blue", roof="blue", hanger_arm="blue", stripe="blue")
HOW = dict(tub="On end (track direction up)", end_wall_pos="Outside face down", end_wall_neg="Outside face down",
           inlay_pos="In the end wall pocket, first 3 layers", inlay_neg="In the end wall pocket, first 3 layers", roof="On end, brim on", hanger_arm="Flat on its side", stripe="Wide face down")
RX = lambda a: (lambda m: m.rotate([a, 0, 0]))
POSE = dict(tub=RX(90), end_wall_pos=RX(-90), inlay_pos=RX(-90), end_wall_neg=RX(90), inlay_neg=RX(90), roof=RX(90), hanger_arm=RX(90),
            stripe=lambda m: m.transform([[0, 0, -1, 0], [0, 1, 0, 0], [1, 0, 0, 0]]))
GROUP = dict(inlay_pos="end_wall_pos", inlay_neg="end_wall_neg")      # an inlay keeps the position of its wall


def print_pose(k):
    ref = POSE[k](ASM[GROUP.get(k, k)]); b = ref.bounding_box()
    return POSE[k](ASM[k]).translate([-b[0], -b[1], -b[2]]).set_tolerance(1e-4).simplify(1e-4)     # no sliver faces in the STL


# ---------------- checks ----------------
def top_z(m, x, y):
    return (m ^ box(x - 0.05, x + 0.05, y - 0.5, y + 0.5, -4.0, 12.0)).bounding_box()[5]


def checks():
    rows = []; N = {}
    C = lambda name, ok, note: (rows.append((name, bool(ok), note)), print(("PASS  " if ok else "FAIL  ") + name + ": " + note))
    printed = dict(ASM)
    ALL = Manifold()
    for v in printed.values(): ALL += v
    bb = ALL.bounding_box()
    # can fit
    c = can_at(r=R - 0.05); ov = {k: round(vol(c, v), 3) for k, v in printed.items() if vol(c, v) > 0.001}
    endc = HY - LCAN / 2
    C("can 66.2 x 123 fits at rest, 5 clear at each end", not ov and abs(endc - 5.0) < 0.01 and vol(c, PAD) < 0.01,
      "inside length %.0f, clear %.1f each end; overlap with printed parts %s; can to pad %.2f, to floor %.2f" % (2 * HY, endc, ov or "none", gap(can_at(), PAD, 5), gap(c, BODY, 5)))
    # rolling path
    worst = 0.0; xs = np.arange(XC, 118.01, 1.0)
    for x in xs: worst = max(worst, vol(can_at(x, can_z(x), R - 0.05), ALL))
    front = box(X_STEP, X_FRONT + 1, -HY, HY, plat_z(X_FRONT) + 0.3, 120)
    C("rolling path clear from the ramp to rest (%d positions)" % len(xs), worst < 0.05 and vol(front, ALL) < 0.01,
      "largest overlap %.3f mm3; nothing above the sill over the full %.0f length on the room side (volume there %.2f mm3)" % (worst, 2 * HY, vol(front, ALL)))
    # step, slope
    y = 55.0; za, zb, z1, z2 = top_z(BODY, 15, y), top_z(BODY, 50, y), top_z(BODY, X_STEP - 1.0, y), top_z(BODY, X_STEP + 1.0, y)
    slope = math.degrees(math.atan((zb - za) / 35.0)); step = (z2 - z1) - 2.0 * T2
    C("entry step height", abs(step - STEP_H) < 0.1, "%.2f measured on the mesh (needs 2.5)" % step)
    C("floor slope to the wall", abs(slope - 2.0) < 0.05, "%.2f degrees measured on the mesh (needs 2.0)" % slope)
    N.update(step=step, slope=slope)
    C("soft stop pad seat", vol(PAD, ALL) < 0.01 and gap(PAD, BODY, 5) < 0.01, "pad 110 x 24 x 4 on the back wall between two ribs (z 15.5 and 40.5); overlap %.2f mm3" % vol(PAD, ALL))
    # hook
    fixed = HANGER + GANTRY + NUTS
    seat = gap(BODY, HANGER, 5); g_plate = gap(BODY, GANTRY, 5); g_nut = gap(ALL, NUTS, 5)
    C("hook sits on the hanger plate bevel", vol(ALL, fixed) < 0.01 and seat < 0.02 and g_plate >= 0.29 and g_nut >= 0.19,
      "overlap %.3f mm3; on the bevel and on the plate face 0.00 (seated); hook to gantry plate %.2f; hook is %.0f wide on an %.0f plate (%.1f spare each side, no side stop); nearest wheel nut %.2f"
      % (vol(ALL, fixed), g_plate, 2 * HOOK_HY, 2 * HANG_HY, HANG_HY - HOOK_HY, g_nut))
    pin = rod_x(2.5, 0, THUMB_Z, -HANG_T, W_BACK + 2)
    C("thumb screw lines up", vol(pin, BODY) < 0.001 and vol(pin, HANGER) < 0.001 and vol(KNOB, ALL) < 0.01,
      "5.0 pin through the tab hole (5.5) and the hanger insert hole (6.4, drawn): overlap %.3f mm3; 16 knob (EST) overlap with the basket %.2f mm3" % (vol(pin, BODY) + vol(pin, HANGER), vol(KNOB, ALL)))
    lift = max(vol(ALL.translate([0, 0, dz]), fixed) for dz in np.arange(0.5, 15.01, 0.5))
    out = max(vol(ALL.translate([dx, 0, BEVEL + 1.0]), fixed) for dx in np.arange(0.5, 30.01, 0.5))
    C("basket lifts off and pulls out", lift < 0.01 and out < 0.01, "lift %.0f then pull out: largest overlap %.3f / %.3f mm3. Lift needed %.1f (wall_lift README says about 15)" % (BEVEL + 1, lift, out, BEVEL - 1.8 + 0.5))
    N.update(hook_seat=seat, hook_plate_gap=g_plate, nut_gap=g_nut)
    # envelope
    gaps = dict(ramp_end=X_RAMP - bb[3], guard_front=X_GUARD - bb[3], guard_front_if_guard_not_moved=GUARD_NOT_MOVED - bb[3], notch_side=NOTCH_HY - bb[4], guard_side=GUARD_HY - bb[4],
                pickup_opening_side=OPEN_HY - bb[4], rail_front_to_hook=bb[0] - X_RAIL_FRONT)
    C("envelope and gaps", abs(gaps["ramp_end"] - 3.0) < 0.05 and gaps["guard_front"] >= 15 and gaps["notch_side"] >= 10 and gaps["pickup_opening_side"] >= 4,
      "envelope x %.1f to %.1f, y +/-%.1f, z %.1f to %.1f; " % (bb[0], bb[3], bb[4], bb[2], bb[5]) + ", ".join("%s %.1f" % kv for kv in gaps.items()))
    N["gaps"] = gaps; N["envelope"] = [round(v, 2) for v in bb]
    # hand, sensors
    hand = box(ROOF_X + 6, X_GUARD, -43, 43, ZC + R + 1, ZC + R + 26); fing = box(SLOT[0] + 2, 66.0, -18, 18, ZB + SKIN + 0.5, floor_z(40) - FLOOR_T - 1)
    C("hand takes the can out from the front", vol(hand, ALL) < 0.01 and vol(fing, ALL) < 0.01 and OPEN_Z[1] - (ZC + R) > 60,
      "roof edge at x %.0f; clear above the can from x %.0f to the guard, 86 wide x 25 high (hand size EST); fingers through the floor slot %.1f x %.0f into the belly, %.0f deep; opening top is %.0f above the can top; roof underside at its edge %.1f above the can top"
      % (ROOF_X, ROOF_X + 6, SLOT[1] - SLOT[0], 2 * SLOT[2], floor_z(55) - FLOOR_T - (ZB + SKIN), OPEN_Z[1] - (ZC + R), ZSPR + (RISE - ROOF_T) * math.sqrt(1 - ((ROOF_X - ACX) / (ACX - ROOF_T)) ** 2) - (ZC + R)))
    h = S3[2] - ZSPR; cone = Manifold.cylinder(h, h * math.tan(math.radians(S3[3])), 0.5).translate([S3[0], S3[1], ZSPR])
    C("time-of-flight sensor above sees the can past the roof edge", vol(cone, ALL) < 0.01, "ASSUMED: sensor at x %.0f, y 0, %.0f above the floor, looking straight down, view cone +/-%.1f deg (NV). Cone to roof and arm %.1f clear"
      % (S3[0], S3[2], S3[3], gap(cone, ROOF + ARM, 40)))
    beam = rod_y(BEAM[2], BEAM[0], BEAM[1], -GUARD_HY, GUARD_HY); axis = rod_y(0.05, BEAM[0], BEAM[1], -GUARD_HY, GUARD_HY)
    bv = vol(beam, ALL + PAD); inside = R - math.hypot(BEAM[0] - XC, BEAM[1] - ZC); _b = (axis ^ can_at()).bounding_box(); blocked = _b[4] - _b[1]
    wmar = min(BEAM[0] - WIN[0], WIN[1] - BEAM[0], BEAM[1] - WIN[2], WIN[3] - BEAM[1]) - 0.5
    C("break-beam line through both end windows: clear when empty, blocked by the can", bv < 0.001 and inside >= 10 and blocked > LCAN - 1 and wmar >= BEAM[2],
      "line along the track at %.1f above the basket floor and %.1f out from the hanger plate face (%.1f from the wall face); a %.0f diameter cylinder on that line touches no part of the gondola or the pad (overlap %.3f mm3, nearest part %.1f away); "
      "window edge is %.1f from the line at the closest; the line is %.1f inside the can outline and the can blocks %.0f of its length" % (BEAM[1], BEAM[0], BEAM[0] + X_WALL_TO_LOCAL, 2 * BEAM[2], bv, gap(beam, ALL + PAD, 30), wmar, inside, blocked))
    N["beam"] = dict(z_above_floor=BEAM[1], x_from_hanger_face=BEAM[0], x_from_wall_face=BEAM[0] + X_WALL_TO_LOCAL, clear_diameter=2 * BEAM[2])
    C("no sensor, wire or pocket on the gondola", True, "by design: no such feature is in the model")
    # drain, windows
    drip = sum(vol(box(xa, xa + 14, yy - 2.5, yy + 2.5, ZB - 1, ZB + SKIN + 0.5), BODY) for xa, ys in DRIPS for yy in ys)
    C("drain", drip < 0.01, "floor: two 4 x 18 slots at the back wall and the finger slot; belly bottom: five 5 x 14 drip slots (drawn, overlap %.2f mm3). The belly bottom is level, so a film of water can stay" % drip)
    wl = vol(ext_y(cs(rrect(*WIN)).offset(WIN_CH - 0.15, JoinType.Round) - cs(rrect(*WIN)), HY - 0.01, HY + 0.1), WALL_P)
    C("end window lead-in for a skewed can", wl < 0.01, "window %.0f x %.0f (concept 51 x 34) with a %.1f x 45 deg chamfer on the inside edge; flat land left %.1f" % (WIN[1] - WIN[0], WIN[3] - WIN[2], WIN_CH, W_END - WIN_CH - 0.5))
    ks = list(printed); ovp = [(a, b, round(vol(printed[a], printed[b]), 3)) for i, a in enumerate(ks) for b in ks[i + 1:] if vol(printed[a], printed[b]) > 0.01]
    C("no two printed parts overlap when assembled", not ovp, "overlaps: %s (8 parts, 28 pairs)" % (ovp or "none"))
    return rows, N


# ---------------- STL ----------------
def export():
    os.makedirs(HERE + "/stl", exist_ok=True); rows = []
    for k in ASM:
        m = print_pose(k); t = tm(m); p = HERE + "/stl/" + k + ".stl"; t.export(p)
        t2 = trimesh.load(p); t2.merge_vertices()
        ext = np.array(t.extents)
        rows.append(dict(part=k, name=NAMES[k], colour=COLOUR[k], how=HOW[k], size=np.round(ext, 1).tolist(), cm3=round(m.volume() / 1000, 2), watertight=bool(t2.is_watertight),
                         manifold_ok=str(m.status()).endswith("NoError"), pieces=len(m.decompose()), fits=bool(ext.max() <= 250)))
        print("  print %-13s %s mm, %.2f cm3, watertight %s, pieces %d" % (k, rows[-1]["size"], rows[-1]["cm3"], rows[-1]["watertight"], rows[-1]["pieces"]))
    return rows


# ---------------- Bambu file (method of ../pusher_test, with several parts and filaments per object) ----------------
ROOT = os.path.dirname(os.path.dirname(HERE)); OSB = ROOT + "/order_station/bambu"
NS = ('xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
      'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p"')
OUT = "GONDOLA_BASKET_PRINT_THIS.3mf"
PLATE_NAMES = ["WHITE tub", "WHITE end walls with BLUE inlay", "BLUE roof, arm, stripe"]
PLATES = [[("Tub", [("tub", 1)], (128, 128))],
          [("End wall +y", [("end_wall_pos", 1), ("inlay_pos", 2)], (80, 128)), ("End wall -y", [("end_wall_neg", 1), ("inlay_neg", 2)], (176, 128))],
          [("Roof half shell", [("roof", 2)], (70, 128)), ("Hanger arm", [("hanger_arm", 2)], (128, 128)), ("Front stripe", [("stripe", 2)], (190, 128))]]


def write_3mf(path):
    files, top, build, cfg, rels, pl = {}, [], [], [], [], []; i = 0
    for pi, objs in enumerate(PLATES):
        ox = (pi % 2) * 256 * 1.2; oy = -(pi // 2) * 256 * 1.2; inst = []
        for name, parts, (x, y) in objs:
            ms = [(k, trimesh.load(HERE + "/stl/" + k + ".stl"), e) for k, e in parts]
            lo = np.min([m.vertices.min(0) for _, m, _ in ms], 0); hi = np.max([m.vertices.max(0) for _, m, _ in ms], 0); c = (lo + hi) / 2; hh = (hi[2] - lo[2]) / 2
            aid = 1000 + i + 1; comp, pc = [], []
            for k, m, e in ms:
                i += 1; m.merge_vertices()
                v = "".join('<vertex x="%.4f" y="%.4f" z="%.4f"/>' % tuple(p) for p in m.vertices - c)
                t = "".join('<triangle v1="%d" v2="%d" v3="%d"/>' % tuple(f) for f in m.faces)
                op = "/3D/Objects/object_%d.model" % i
                files[op[1:]] = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" %s><metadata name="BambuStudio:3mfVersion">1</metadata>'
                                 '<resources><object id="%d" p:UUID="%s" type="model"><mesh><vertices>%s</vertices><triangles>%s</triangles></mesh></object></resources><build/></model>' % (NS, i, uuid.uuid4(), v, t))
                rels.append('<Relationship Target="%s" Id="rel-%d" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>' % (op, i))
                comp.append('<component p:path="%s" objectid="%d" p:UUID="%s" transform="1 0 0 0 1 0 0 0 1 0 0 %.4f"/>' % (op, i, uuid.uuid4(), hh))
                pc.append('<part id="%d" subtype="normal_part"><metadata key="name" value="%s"/><metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 %.4f 0 0 0 1"/><metadata key="extruder" value="%d"/></part>' % (i, NAMES[k], hh, e))
            top.append('<object id="%d" p:UUID="%s" type="model"><components>%s</components></object>' % (aid, uuid.uuid4(), "".join(comp)))
            build.append('<item objectid="%d" p:UUID="%s" transform="1 0 0 0 1 0 0 0 1 %.3f %.3f 0" printable="1"/>' % (aid, uuid.uuid4(), x + ox, y + oy))
            cfg.append('<object id="%d"><metadata key="name" value="%s"/><metadata key="extruder" value="%d"/>%s</object>' % (aid, name, parts[0][1], "".join(pc)))
            inst.append('<model_instance><metadata key="object_id" value="%d"/><metadata key="instance_id" value="0"/><metadata key="identify_id" value="%d"/></model_instance>' % (aid, 100 + i))
        pl.append('<plate><metadata key="plater_id" value="%d"/><metadata key="plater_name" value="%s"/><metadata key="locked" value="false"/>%s</plate>' % (pi + 1, PLATE_NAMES[pi], "".join(inst)))
    files["3D/3dmodel.model"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" %s><metadata name="Application">BambuStudio-02.05.03.61</metadata>'
                                 '<metadata name="BambuStudio:3mfVersion">1</metadata><metadata name="Title">Gondola basket</metadata><resources>%s</resources><build p:UUID="%s">%s</build></model>'
                                 % (NS, "".join(top), uuid.uuid4(), "".join(build)))
    files["3D/_rels/3dmodel.model.rels"] = '<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">%s</Relationships>' % "".join(rels)
    files["Metadata/model_settings.config"] = '<?xml version="1.0" encoding="UTF-8"?>\n<config>%s%s<assemble></assemble></config>' % ("".join(cfg), "".join(pl))
    with zipfile.ZipFile(OSB + "/_two_fil.3mf") as ref: files["Metadata/project_settings.config"] = ref.read("Metadata/project_settings.config").decode("utf-8")
    files["[Content_Types].xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                                    '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/><Default Extension="png" ContentType="image/png"/><Default Extension="gcode" ContentType="text/x.gcode"/></Types>')
    files["_rels/.rels"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                            '<Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for k, v in files.items(): z.writestr(k, v)


def asa_presets():
    """Flatten the Bambu Studio ASA filament profile (follow 'inherits') into two files, white and blue. Returns paths or None."""
    base = "C:/Program Files/Bambu Studio/resources/profiles/BBL/filament"
    def load(name):
        for root, _, fs in os.walk(base):
            if name + ".json" in fs:
                j = json.load(open(os.path.join(root, name + ".json"), encoding="utf-8"))
                p = load(j["inherits"]) if j.get("inherits") else {}
                p.update(j); return p
        raise FileNotFoundError(name)
    try: j = load("Bambu ASA @BBL X1C")
    except Exception as e: print("ASA profile not read:", e); return None
    out = []
    for nm, col in (("white", "#FFFFFF"), ("blue", "#0A5CCC")):
        q = dict(j); q.pop("inherits", None); q.update(name="ASA %s" % nm, filament_settings_id=["ASA %s" % nm], default_filament_colour=[col], **{"from": "User"})
        p = HERE + "/_fil_%s.json" % nm; json.dump(q, open(p, "w", encoding="utf-8")); out.append(p)
    return out


def print_file(layer="0.2"):
    Pd = OSB + "/presets"; src, dst, prc = HERE + "/_src.3mf", HERE + "/" + OUT, HERE + "/_process.json"
    if os.path.exists(dst): os.remove(dst)
    pj = json.load(open(Pd + "/process_0.20mm_BOS1.json", encoding="utf-8"))
    pj.update(layer_height=layer, wall_loops="3", sparse_infill_density="15%", top_shell_layers="4", bottom_shell_layers="3", enable_support="0", brim_type="auto_brim", curr_bed_type="Textured PEI Plate")
    json.dump(pj, open(prc, "w", encoding="utf-8"))
    write_3mf(src)
    fils = asa_presets(); mat = "ASA (Bambu ASA profile)"
    exe = "C:/Program Files/Bambu Studio/bambu-studio.exe"
    def run(f):
        return subprocess.run([exe, "--slice", "0", "--load-settings", "%s;%s" % (Pd + "/machine_X1C_0.4.json", prc), "--load-filaments", ";".join(f), "--export-3mf", OUT, src], cwd=HERE, capture_output=True, text=True)
    r = run(fils) if fils else None
    if not os.path.exists(dst):
        if r: print("ASA slice failed:", r.stdout[-500:])
        mat = "PLA presets (ASA profile did not load); mass scaled by 1.07 / 1.24"; r = run([Pd + "/filament_white_PLA.json", Pd + "/filament_blue_PLA.json"])
    if not os.path.exists(dst):
        rj = HERE + "/result.json"; print("NOT SLICED", r.stdout[-800:], open(rj).read()[:600] if os.path.exists(rj) else ""); return None
    k = 1.07 / 1.24 if mat.startswith("PLA") else 1.0
    res = []
    with zipfile.ZipFile(dst) as z:
        s = z.read("Metadata/slice_info.config").decode()
        for q in re.findall(r"<plate>.*?</plate>", s, re.S):
            i = int(re.search(r'key="index" value="(\d+)"', q).group(1))
            fl = [(re.search(r'id="(\d+)"', f).group(1), re.search(r'type="([^"]*)"', f).group(1), re.search(r'used_g="([\d.]+)"', f).group(1)) for f in re.findall(r"<filament [^>]*>", q)]
            res.append(dict(plate=i, name=PLATE_NAMES[i - 1], parts=re.findall(r'<object [^>]*name="([^"]+)"', q), minutes=round(int(re.search(r'key="prediction" value="(\d+)"', q).group(1)) / 60),
                            grams_white=round(k * sum(float(g) for a, t, g in fl if a == "1"), 2), grams_blue=round(k * sum(float(g) for a, t, g in fl if a == "2"), 2), filament_type=sorted(set(t for a, t, g in fl)),
                            sliced_with=mat, supports=re.findall(r'key="support_used" value="(\w+)"', q), warnings=re.findall(r'<warning msg="([^"]+)"', q)))
            if all(e == 2 for o in PLATES[i - 1] for _, e in o[1]) and res[-1]["grams_blue"] == 0:      # the command line summary lists a one-filament plate under slot 1
                res[-1]["grams_blue"], res[-1]["grams_white"] = res[-1]["grams_white"], 0.0
                res[-1]["note"] = "objects are set to filament 2 (blue) in the file; the slicer summary listed this plate under slot 1. Check the colour in Bambu Studio before printing."
            print("plate", res[-1])
        keep = {n: z.read(n) for n in z.namelist() if not re.search(r"plate_\d+\.gcode|slice_info|plate_\d+\.json", n)}
    kk = "Metadata/model_settings.config"
    keep[kk] = re.sub(rb'\s*<metadata key="gcode_file"[^>]*/>', b"", keep[kk])
    for i, pn in enumerate(PLATE_NAMES, 1):
        keep[kk] = re.sub((r'(<metadata key="plater_id" value="%d"/>\s*<metadata key="plater_name" value=")[^"]*(")' % i).encode(), lambda mo, pn=pn: mo.group(1) + pn.encode() + mo.group(2), keep[kk])
    for n in list(keep):
        if n.endswith(".rels"): keep[n] = re.sub(rb"<Relationship [^>]*gcode[^>]*/>", b"", keep[n])
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
        for n, b in keep.items(): z.writestr(n, b)
    return res


def cleanup():
    for n in ("_src.3mf", "result.json", "_process.json", "_fil_white.json", "_fil_blue.json"):
        if os.path.exists(HERE + "/" + n): os.remove(HERE + "/" + n)


if __name__ == "__main__":
    rows, N = checks(); parts = export()
    ok = all(p["watertight"] and p["manifold_ok"] and p["pieces"] == (2 if p["part"].startswith("inlay") else 1) for p in parts)
    rows.append(("every mesh is one watertight solid", ok, ", ".join("%s %s/%d" % (p["part"], "ok" if p["watertight"] else "OPEN", p["pieces"]) for p in parts)))
    print(("PASS  " if ok else "FAIL  ") + rows[-1][0] + ": " + rows[-1][2])
    okb = all(p["fits"] for p in parts)
    rows.append(("every part fits the X1 bed (256 x 256 x 256, 250 used)", okb, ", ".join("%s %s" % (p["part"], "x".join("%.0f" % v for v in p["size"])) for p in parts)))
    print(("PASS  " if okb else "FAIL  ") + rows[-1][0] + ": " + rows[-1][2])
    sl = None if "nofile" in sys.argv else print_file()
    cleanup()
    solid = sum(p["cm3"] for p in parts) * RHO_ASA
    if sl:
        g = sum(p["grams_white"] + p["grams_blue"] for p in sl); src = "slicer (%s), includes brim and purge" % sl[0]["sliced_with"]; mins = sum(p["minutes"] for p in sl)
    else:
        g = solid; src = "model volume x 1.07 g/cm3 (EST upper bound, slicer not run)"; mins = None
    total = g + 1.0 + 6.0                                                         # foam pad 1 g, screws 6 g (EST)
    okm = total <= 150.0
    rows.append(("mass within the 150 g limit (target 125)", okm, "printed %.1f g from %s; solid model %.1f g; with pad and screws (7 g EST) %.1f g" % (g, src, solid, total)))
    print(("PASS  " if okm else "FAIL  ") + rows[-1][0] + ": " + rows[-1][2])
    N.update(mass_printed_g=g, mass_total_g=total, mass_source=src, minutes=mins, solid_g=solid)
    json.dump(dict(checks=[dict(name=a, ok=b, note=c) for a, b, c in rows], numbers=N, parts=parts, slice=sl), open(HERE + "/check_gondola_print.json", "w"), indent=1, default=str)
    print("%d checks, %d PASS, %d FAIL" % (len(rows), sum(b for _, b, _ in rows), sum(not b for _, b, _ in rows)))
