"""BDT-1 bottom catcher, option E, with the two rigid pegs printed as part of the tray (owner decision 2026-12-25). DRAFT, concept only.
One print: tray + clamp blocks + side arms + cross plate under the cart + two upstanding pegs.
The models in ../bdt1_catcher_simplified, ../gondola_cart_mount, ../basket_gondola_print, ../container_cart_concept and ../wall_lift_v2
are only read. Nothing there is edited.
Frame (as cs_model): gondola local axes with the cart ON ITS BOTTOM STOP. x from the hanger face toward the room (wall at -55.1),
y along the can, z up from the seat (where the seated can touches the floor). u = height of the cart above its bottom stop.
h = height of the whole catcher above its nominal setting on the C-beam (the one site setting).
Nothing printed or tested. EST = estimate. Run: py -B ce_model.py   (prints and writes ce_numbers.json)"""
import sys, os, math, json, io, contextlib
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
DC = os.path.dirname(HERE)
sys.path.insert(0, DC + "/bdt1_catcher_simplified")
import numpy as np
import cs_model as CS                      # read only: brings the gondola (CS.G), the cart mount (CS.M) and the helpers
from manifold3d import Manifold, CrossSection
M, G = CS.M, CS.G
box, cs, ext_y, ext_z, rod_y, rod_z = G.box, G.cs, G.ext_y, G.ext_z, G.rod_y, G.rod_z

# ------------------------------------------------------------------ from the project models (not changed here)
R, XC, ZC, LCAN = G.R, G.XC, G.ZC, G.LCAN                        # 33.1, 40.1, 33.12, 123
(_, ZF0), (XSTEP, ZF1), (_, ZSTEP), (X1, ZE) = G.FLOOR_TOP       # present floor: 2 deg down to the wall; step 2.5 at 56; ledge RISES to 3.79 at the front edge 77
T2 = math.tan(math.radians(2.0)); KF = math.sqrt(1 + T2 * T2)
SLOT_X0, SLOT_X1, SLOT_H = G.SLOT                                # finger slot the floor has now: x 38 to 73.5, half width 22 at its ends
ZB, HY, OVER = G.ZB, G.HY, CS.OVER                               # belly underside -20; inside half length 71.5; hard stop 6 below the bottom stop, switch trip 3 below
XW = G.X_WALL
W_CAN = G.M_CAN * 9.81
YA0, YA1 = CS.YA0, CS.YA1                                        # side arms 80 to 86 from the centre, 6 clear of the gondola ends (earlier concept)
F_STALL = 108.0                                                  # N, lift stall force at the 0.5 A run current, lead 8 (wall_lift_v2 README, EST there)
M_RATE = 5.338                                                   # N.m, seller's static moment figure for the cart (axis not stated)
X_WHEEL = -25.2                                                  # wheel plane (ccc_model)
V_CART = 30.0                                                    # mm/s

# ------------------------------------------------------------------ chosen dimensions (all DRAFT)
# gondola: the ledge is turned to fall to the room. The front edge stays where it is (3.0 below the unloader land), so the lip goes up.
XLIP = 58.0                                                      # lip 2 further out than the present step (56): with the lip higher, a step at 56 would cut 0.4 into the seated can. 58 is the closed container figure
ZLIP = ZE + (X1 - XLIP) * T2                                     # 4.45: ledge falls 2 deg from the lip to the unchanged front edge
# pegs
RP = 8.0                                                         # peg radius: 16 diameter, hemisphere top of the same radius
XP = XC - 6.0                                                    # 34.1: 6 on the wall side of the can centre line (as the earlier concept)
YP = 13.0                                                        # peg half spacing: 26 centres, both pegs come up through the lengthened finger slot
PEG_MARGIN = 1.8                                                 # peg top above the height that just tips the can over the lip, cart on its bottom stop
HOLE_CLEAR = 3.0                                                 # peg to the edge of the floor opening, all round (as the earlier concept)
EXT_X0 = XP - RP - HOLE_CLEAR                                    # 23.1 -> floor slot lengthened toward the wall to here
EXT_X1 = 40.0                                                    # ... and widened to half width EXT_H up to here, where the present slot is that wide
EXT_H = YP + RP + HOLE_CLEAR                                     # 24: opening 48 wide at the pegs (the present slot is 44 at its wall end and 48.2 at the seat line)
R_ROOT, FIL = 10.5, 3.0                                          # cone base radius and root fillet onto the cross plate
Z_CONE = -12.0                                                   # the 16 straight part ends here; below it the peg is a cone, always under the cart floor
# belly opening for the two cones (pointed ends so the tub still prints on end)
BX0, BX1, BH = 21.0, 47.0, 19.0
# catcher
UNDER_CLEAR = 8.0                                                # cross plate under the belly at the hard stop
XM_TOP = ZB - OVER - UNDER_CLEAR                                 # -34 cross plate top
XM_T = 10.0
ZBED = XM_TOP - XM_T                                             # -44: lowest face of the print, the face that lies on the bed
XM_X0 = 20.0                                                     # cross plate from here to the tray (the peg root fillet ends at 20.6)
TRAY_X0 = 80.0                                                   # tray starts 3 in front of the cart front edge
TRAY_STEP = 2.5                                                  # tray entry below the cart front edge, cart on its bottom stop
Z0T = ZE - TRAY_STEP
TRAY_X1 = 158.0
XS, ZS = 118.0, Z0T + 30.0                                       # first guess of the can seated in the tray (earlier concept figure); replaced below by where the can really rests
SKIN_T = 4.0                                                     # tray skin over the pockets
POCKET_X = (86.0, 148.0)
POCKET_Y = [(2.0, 25.0), (29.0, 52.0), (56.0, 78.0)]             # pockets under the tray, open to the bed; ribs 4 thick between them
ARM_TOP = 21.0
BLOCK_X = (XW + 2.0, -36.0)                                      # clamp block on each C-beam side face
BLOCK_TOP = 41.0
SCREW_X, SCREW_Z = XW + 10.0, (-3.0, 31.0)                       # 2 x M5 x 10 and T-nuts in the rear side slot, each side (as the earlier concept)
BEAM_R = 3.0                                                     # 6 hole for each beam sensor (earlier peg concept). Sensor fit UNVERIFIED

def zf(x): return ZF0 + T2 * x                                   # cart floor (falls to the wall)
def zledge(x): return ZE + (X1 - x) * T2                         # new ledge (falls to the room)
LIP = np.array([XLIP, ZLIP])


def peg_top_for(c, rd=RP, xp=XP):
    """height of the dome top that just touches a can whose centre is c (same frame as c)."""
    return c[1] - math.sqrt((R + rd) ** 2 - (c[0] - xp) ** 2) + rd


def tip_height(zlip=ZLIP, xlip=XLIP, rd=RP):
    return peg_top_for((xlip, zlip + R), rd)
TIP = tip_height()                                               # peg top that just puts the can centre over the lip
SET = round(TIP + PEG_MARGIN, 1)                                 # peg top above the seat, cart on its bottom stop, catcher at nominal
PEG_LEN = SET - XM_TOP


# ------------------------------------------------------------------ the can in the cart, pushed by the pegs (2D, EST)
def push_path(n=600):
    """can centre in the CART frame: along the floor from the pad to the lip, round the lip corner, then down the new ledge.
    Returns arrays (x, z, peg top that holds the can there)."""
    xs = np.linspace(XC, XC + 3, 3001); d = np.hypot(xs - XLIP, zf(xs) + R * KF - ZLIP); xa = float(xs[np.argmax(d <= R)])
    A = [(x, zf(x) + R * KF) for x in np.linspace(XC, xa, 30)]
    th0 = math.atan2(XLIP - A[-1][0], A[-1][1] - ZLIP); th1 = -math.radians(2.0)
    B = [(XLIP - R * math.sin(t), ZLIP + R * math.cos(t)) for t in np.linspace(th0, th1, n)][1:]
    C = [(x, zledge(x) + R * KF) for x in np.linspace(B[-1][0], min(X1 + R * math.sin(math.radians(2.0)), XP + R + RP - 2.0), 200)][1:]     # beyond this the pegs cannot reach the can
    P = np.array(A + B + C); pt = np.array([peg_top_for(c) for c in P])
    return P[:, 0], P[:, 1], pt, len(A), len(A) + len(B)
PX, PZ, PT, NA, NB = push_path()
assert np.all(np.diff(PT) > 0)


def can_held(p):
    """can centre (cart frame) when the peg top is p above the seat in the cart frame. Seated if the peg is still below it."""
    if p <= PT[0]: return np.array([XC, ZC]), "seated"
    if p >= PT[-1]: return np.array([PX[-1], PZ[-1]]), "past the reach of the pegs"
    x = float(np.interp(p, PT, PX)); z = float(np.interp(p, PT, PZ))
    return np.array([x, z]), ("on the floor" if x < PX[NA - 1] else ("on the lip" if x <= XLIP else "on the ledge"))


def peg_force(c, mu=0.0):
    """total force of the two pegs on a can that turns on the lip corner (centre c, cart frame). Method of ccc_model.peg_force. EST."""
    c = np.asarray(c, float); dc = np.array([XP, peg_top_for(c) - RP]); n = (c - dc) / np.hypot(*(c - dc)); p = c - R * n
    t = np.array([n[1], -n[0]])
    lev_n = abs((c[0] - LIP[0]) * n[1] - (c[1] - LIP[1]) * n[0]); lev_t = abs((p[0] - LIP[0]) * t[1] - (p[1] - LIP[1]) * t[0])
    den = lev_n - mu * lev_t
    return (W_CAN * (LIP[0] - c[0]) / den if den > 1e-9 else float("inf")), math.degrees(math.atan2(n[0], n[1])), den


# ------------------------------------------------------------------ tray top and the roll into it (2D, EST)
def tray_top(h=0.0):
    s = Z0T + 3.0 + h
    return [(TRAY_X0, Z0T + h), (108.0, -4.0 + s), (114.0, -6.1 + s), (131.7, -6.1 + s), (152.0, 14.2 + s), (TRAY_X1, 14.2 + s)]
def ztop(x, h=0.0):
    p = tray_top(h); return float(np.interp(x, [q[0] for q in p], [q[1] for q in p]))


def envelope(h=0.0, u=0.0):
    """centre height of a can resting at x, over the cart (at u) and the tray (catcher at h). Rolling circle over the surfaces."""
    tx = [np.arange(7.0, XLIP + 1e-6, 0.05), np.arange(XLIP, X1 + 1e-6, 0.05), np.arange(TRAY_X0, TRAY_X1 + 1e-6, 0.05)]
    tz = [zf(tx[0]) + u, zledge(tx[1]) + u, np.array([ztop(x, h) for x in tx[2]])]
    TX, TZ = np.concatenate(tx), np.concatenate(tz)
    def cz(x):
        dx = x - TX; ok = np.abs(dx) < R
        return float(np.max(TZ[ok] + np.sqrt(R * R - dx[ok] ** 2)))
    return cz


def _seat():
    cz = envelope(); xs = np.arange(112.0, 124.0, 0.01); zs = np.array([cz(x) for x in xs]); i = int(np.argmin(zs)); return round(float(xs[i]), 2), round(float(zs[i]), 2)
XS, ZS = _seat()                                                 # the can rests between the end of the ramp (the 2 dip) and the 45 deg stop: 0.4 higher than the earlier concept's figure


def roll_out(h=0.0, kf=1.1, v0=0.036):
    """after the pegs have put the can over the lip: does it run down to the tray seat by gravity. Cart taken at its bottom stop.
    kf 1.1: liquid not turning with the shell (as hc_sim); 4/3: turning with it. EST."""
    cz = envelope(h, 0.0); ch, where = can_held(SET + h)
    xs = np.arange(float(ch[0]), 121.0, 0.05); zs = np.array([cz(x) for x in xs])
    i_seat = int(np.argmin(zs)); rise = 0.0; zmin = zs[0]; stuck = None
    v2 = v0 ** 2; t = 0.0; vedge = None; t_edge = None
    for i in range(1, i_seat + 1):
        zmin = min(zmin, zs[i]); rise = max(rise, zs[i] - zmin)
        v2n = v0 ** 2 + 2 * 9.81 * (zs[0] - zs[i]) / 1000.0 / kf
        if v2n <= 0 and stuck is None: stuck = float(xs[i])
        v = math.sqrt(max(v2n, 1e-6)); ds = math.hypot(xs[i] - xs[i - 1], zs[i] - zs[i - 1]) / 1000.0; t += ds / max((v + math.sqrt(max(v2, 1e-6))) / 2, 1e-4); v2 = v2n
        if t_edge is None and xs[i] >= X1: t_edge = t; vedge = v
    return dict(held_at_x=round(float(ch[0]), 2), held_where=where, seat_x=round(float(xs[i_seat]), 2), seat_z=round(float(zs[i_seat]), 2), centre_falls=round(float(zs[0] - zs[i_seat]), 2),
                largest_uphill_on_the_way=round(float(rise), 3), stops_short_at_x=stuck, time_to_the_front_edge_s=None if t_edge is None else round(t_edge, 2), time_to_the_tray_seat_s=round(t, 2),
                speed_at_the_stop_m_s=round(math.sqrt(max(v2, 0)), 2), step_down_at_the_tray_entry=round(TRAY_STEP - h, 2))


# ------------------------------------------------------------------ full tray: a second can is lifted by the pegs and leans on the first
def full_tray(h=0.0, r=R):
    """rest position of the second can: on the two pegs and against the can in the tray (two circles). Fixed frame."""
    P = np.array([XP, SET + h - RP]); C1 = np.array([XS, ZS + h]); d = np.hypot(*(C1 - P)); ra, rb = r + RP, 2 * r
    a = (ra * ra - rb * rb + d * d) / (2 * d); hh = math.sqrt(max(ra * ra - a * a, 0.0)); e = (C1 - P) / d
    c = P + a * e + hh * np.array([-e[1], e[0]])
    n_p = (c - P) / ra; n_c = (c - C1) / rb
    A = np.array([[n_p[0], n_c[0]], [n_p[1], n_c[1]]]); fp, fc = np.linalg.solve(A, [0.0, W_CAN])
    u_lip = c[1] - math.sqrt(max(r * r - (c[0] - XLIP) ** 2, 0.0)) - ZLIP           # cart height at which the lip corner leaves the can
    return dict(c=c, peg_force=float(fp), lean_force=float(fc), peg_angle_deg=math.degrees(math.atan2(n_p[0], n_p[1])), u_lip=float(u_lip), behind_lip=float(XLIP - c[0]))


# ------------------------------------------------------------------ strength of a printed PLA peg (hand calculation, material figures EST)
PLA = dict(in_plane_MPa=50.0, across_layers_MPa=25.0, factor=3.0, E_MPa=3000.0,
           note="EST. Short-term strength of printed PLA: about 50 MPa along the layers and about half of that across them. Limit taken = strength / 3. Not measured on this printer or filament")
BOLT = dict(d_stress=4.25, proof_MPa=450.0, note="EST. M5 stainless A2-70 screw, 0.2 % proof 450 MPa, bending on the thread stress diameter 4.25. Grade of the owner's screws UNVERIFIED")
def Zc(d): return math.pi * d ** 3 / 32.0
def r_peg(z):
    """peg radius at height z (nominal catcher height)."""
    zc0 = XM_TOP + FIL
    if z >= Z_CONE: return RP
    if z >= zc0: return RP + (R_ROOT - RP) * (Z_CONE - z) / (Z_CONE - zc0)
    return R_ROOT


def strength(angle_deg):
    lim_x = PLA["across_layers_MPa"] / PLA["factor"]; out = {}
    z_load = SET - RP * (1 - math.cos(math.radians(angle_deg)))                   # contact point on the dome
    def case(V, H):
        d = {}
        for name, z in (("top of the cone", Z_CONE), ("root", XM_TOP + FIL)):
            dia = 2 * r_peg(z); Mb = H * (z_load - z); d[name] = dict(diameter=round(dia, 1), bending_MPa=round(Mb / Zc(dia), 2), compression_MPa=round(V / (math.pi * dia * dia / 4), 2))
        worst = max(v["bending_MPa"] + v["compression_MPa"] for v in d.values())
        return dict(vertical_N=round(V, 1), sideways_N=round(H, 1), sections=d, worst_MPa=round(worst, 2), limit_MPa=round(lim_x, 2), share_of_strength=round(worst / PLA["across_layers_MPa"], 2), within_limit=bool(worst <= lim_x))
    tan = math.tan(math.radians(angle_deg))
    out["full-tray jam at stall, shared by both pegs (%.0f deg off the axis)" % angle_deg] = case(F_STALL / 2, F_STALL / 2 * tan)
    out["full-tray jam at stall, all on one peg (%.0f deg off the axis)" % angle_deg] = case(F_STALL, F_STALL * tan)
    out["stall, all on one peg, load 45 deg off the peg axis"] = case(F_STALL, F_STALL)
    out["50 N sideways knock on one peg top"] = case(0.0, 50.0)
    arm = SET - Z_CONE
    cap = lambda d, a: PLA["across_layers_MPa"] * Zc(d) / a                       # sideways load at the dome top that breaks a printed peg of diameter d, free length a
    bolt_len = SET - (ZB - OVER - 6.0)                                            # bolt above its bar, as README section 1 (bar top 32 below the seat)
    out["compare"] = dict(printed_16_cone_base_breaks_at_N=round(cap(2 * RP, arm)), printed_16_cone_base_limit_N=round(cap(2 * RP, arm) / PLA["factor"]), printed_14_cone_base_breaks_at_N=round(cap(14.0, arm)), printed_16_plain_breaks_at_N=round(cap(16.0, bolt_len)),
                          printed_8_plain_breaks_at_N=round(cap(8.0, bolt_len)), printed_10_plain_breaks_at_N=round(cap(10.0, bolt_len)), printed_12_plain_breaks_at_N=round(cap(12.0, bolt_len)), printed_14_plain_breaks_at_N=round(cap(14.0, bolt_len)),
                          m5_bolt_starts_to_bend_at_N=round(BOLT["proof_MPa"] * Zc(BOLT["d_stress"]) / bolt_len), bolt_free_length=round(bolt_len, 1), printed_free_length_above_the_cone=round(arm, 1),
                          note="sideways load at the peg top. The bolt bends and stays in one piece; a printed peg snaps along a layer line with no warning. EST")
    return out


# ------------------------------------------------------------------ solids: the draft gondola
def slot_hex(x0, x1, h):
    xm = (x0 + x1) / 2; tip = h + (x1 - x0) / 2
    return cs([(x0, -h), (xm, -tip), (x1, -h), (x1, h), (xm, tip), (x0, h)])


def tub_e():
    """the tub rebuilt by the gondola's own code with the ledge turned, then the floor slot lengthened and the belly opened for the pegs.
    The floor lists are swapped in memory only while the tub is built; no file is changed."""
    ns = G.body_section.__globals__; keep = (ns["FLOOR_TOP"], ns["FLOOR_UND"]); xu = XLIP + G.FLOOR_T
    ns["FLOOR_TOP"] = [(0, zf(0)), (XLIP, zf(XLIP)), (XLIP, ZLIP), (X1, ZE)]
    ns["FLOOR_UND"] = [(0, zf(0) - G.FLOOR_T), (xu, zf(xu) - G.FLOOR_T), (xu, zledge(xu) - G.FLOOR_T), (X1, zledge(X1) - G.FLOOR_T)]
    try: m = M.tub_cart()
    finally: ns["FLOOR_TOP"], ns["FLOOR_UND"] = keep
    floor_ext = ext_z(cs([(EXT_X0, -EXT_H), (EXT_X1, -EXT_H), (EXT_X1, EXT_H), (EXT_X0, EXT_H)]), -3.6, 9.0)
    belly = ext_z(slot_hex(BX0, BX1, BH), ZB - 1.0, -3.6)
    return m - floor_ext - belly
TUB_E = tub_e()
GONDOLA_E = dict(M.GONDOLA); GONDOLA_E["tub"] = TUB_E
def union(ms):
    m = Manifold()
    for a in ms: m += a
    return m
def moving(parts=None):
    """everything that comes down: the gondola, its pad, the hanger and the cart plate."""
    return union(list((parts or GONDOLA_E).values()) + [G.PAD, M.HANGER, M.plate_solid()])


# ------------------------------------------------------------------ solids: the one-piece tray with pegs
def peg_solid():
    zc0 = XM_TOP + FIL; pts = [(0.0, XM_TOP - 1.0), (R_ROOT + FIL, XM_TOP - 1.0), (R_ROOT + FIL, XM_TOP)]
    pts += [(R_ROOT + FIL - FIL * math.sin(a), XM_TOP + FIL - FIL * math.cos(a)) for a in np.linspace(0, math.pi / 2, 9)[1:]]          # root fillet, radius FIL
    pts += [(RP, Z_CONE), (RP, SET - RP)]
    pts += [(RP * math.cos(a), SET - RP + RP * math.sin(a)) for a in np.linspace(0, math.pi / 2, 13)[1:-1]] + [(0.0, SET)]             # hemisphere top
    return Manifold.revolve(CrossSection([pts]), 64)
def pegs():
    p = peg_solid(); return p.translate((XP, YP, 0)) + p.translate((XP, -YP, 0))


def tray_block():
    top = tray_top(); s = Z0T + 3.0
    m = ext_y(cs([(TRAY_X0, ZBED), (TRAY_X1, ZBED)] + top[::-1]), -YA0, YA0)
    px = [POCKET_X[0], 108.0, 114.0, 131.7, POCKET_X[1]]
    sec = cs([(POCKET_X[0], ZBED - 1.0), (POCKET_X[1], ZBED - 1.0)] + [(x, ztop(x) - SKIN_T) for x in px[::-1]])
    for a, b in POCKET_Y: m -= ext_y(sec, a, b) + ext_y(sec, -b, -a)
    return m
def light_bar():
    s = Z0T + 3.0; return box(152.0, 159.5, -72, 72, 14.2 + s - 16.0, 14.2 + s)          # light bar across the front of the stop (144 x 16, decided earlier)


def catcher():
    """the print: ONE solid. Returns (solid, screw heads, light bar)."""
    m = tray_block() - box(152.0, 159.5, -72, 72, ztop(155.0) - 16.0, ztop(155.0) + 1.0)                  # recess for the light bar, open to the top and the front (one cut, 1 over the top, so no face is shared)
    m += box(XM_X0, TRAY_X0 + 0.01, -YA0 - 0.01, YA0 + 0.01, ZBED, XM_TOP)               # cross plate under the cart
    m += pegs(); heads = Manifold()
    for sg in (1, -1):
        a, b = sorted((sg * YA0, sg * YA1)); c, e = sorted((sg * 40.0, sg * YA1))
        m += box(BLOCK_X[1] - 0.01, TRAY_X1, a, b, ZBED, ARM_TOP)                        # side arm, full depth so it stands on the bed
        m += box(BLOCK_X[0], BLOCK_X[1], c, e, ZBED, BLOCK_TOP)                          # clamp block on the C-beam side face
        for x, zc in ((XC, ZC), (XS, ZS)):                                               # beam sensor posts: cart beam and tray beam
            m += box(x - 7, x + 7, a, b, ARM_TOP - 1.0, zc + 8.0); m -= rod_y(BEAM_R, x, zc, a - 0.3, b + 0.3)
        for z in SCREW_Z:
            p, q = sorted((sg * 39.0, sg * 46.5)); t0, t1 = sorted((sg * 46.0, sg * (YA1 + 1.0)))
            m -= rod_y(2.75, SCREW_X, z, p, q) + rod_y(5.5, SCREW_X, z, t0, t1)           # 5.5 hole in the 6 land, 11 tunnel for the screw and the hex key
            heads += rod_y(4.75, SCREW_X, z, *sorted((sg * 46.0, sg * 48.75)))
    return m, heads, light_bar()
CATCHER, HEADS, LIGHTBAR = catcher()


def lift_bottom():
    """bottom end of the wall lift (../wall_lift_v2), moved into this frame. Read only. Returns dict or None."""
    try:
        sys.path.insert(0, DC + "/wall_lift_v2")
        with contextlib.redirect_stdout(io.StringIO()): import wl2_model as W
        mv = lambda m: m.translate((-W.X_HANGER_FACE, 0, -(W.S_PC_PICK - M.ZC)))
        sb, sl = W.switch(W.S_SW_BOT, False)
        return dict(bottom_mount=mv(W.BOTTOM), motor_cover=mv(W.COVER_M), bottom_switch=mv(sb + sl), stop_pads=mv(W.pads() ^ W.box(-10, 80, -60, 60, 0, 200)), motor=mv(W.motor()),
                    rail=mv(W.rail() ^ W.box(-1, 60, -60, 60, 0, 400)))
    except Exception as e:
        print("wall_lift_v2 not read:", e); return None


def gap(a, b, lim=40.0): return float(min(a.min_gap(b, lim), lim))
def vol(a, b): return float((a ^ b).volume())


# ------------------------------------------------------------------ numbers
def numbers():
    N = {}; r2 = lambda v, n=2: round(float(v), n)
    # peg height, confirmed from the model
    tip_now_m5 = tip_height(ZSTEP, XSTEP, 4.0); tip_now_16 = tip_height(ZSTEP, XSTEP, RP); tip_new_m5 = tip_height(ZLIP, XLIP, 4.0)
    c0 = np.array([XC, ZC]); p0 = peg_top_for(c0)
    N["peg"] = dict(diameter=2 * RP, top="hemisphere, radius %.0f" % RP, x_from_hanger_face=XP, wall_side_of_can_centre=XC - XP, x_from_wall=r2(XP - XW, 1), centres_along_the_can=2 * YP,
                    top_above_seat_cart_on_bottom_stop=SET, top_above_floor_beside_the_peg=r2(SET - zf(XP), 1), tips_the_can_at=r2(TIP), spare_over_the_tip=r2(SET - TIP),
                    first_touch_cart_above_stop=r2(SET - p0), length_above_cross_plate=r2(PEG_LEN, 1), straight_16_part=[Z_CONE, r2(SET - RP, 1)], cone=dict(from_z=XM_TOP + FIL, to_z=Z_CONE, base_diameter=2 * R_ROOT, top_diameter=2 * RP),
                    root_fillet=FIL,
                    check_of_README_figure=dict(present_gondola_step_2p5_m5_dome_nut=dict(tips_at=r2(tip_now_m5), plus_2=r2(tip_now_m5 + 2.0, 1), README_says=12.2),
                                                present_step_with_the_16_dome=r2(tip_now_16), new_lip_with_m5_dome_nut=r2(tip_new_m5), new_lip_with_the_16_dome=r2(TIP),
                                                note="12.2 is right for the present 2.5 step and an 8 dome nut. It does not apply here: the ledge has to be turned, which lifts the lip from %.2f to %.2f above the seat, and moves it from %.0f to %.0f, and the dome is 16, not 8" % (ZSTEP, ZLIP, XSTEP, XLIP)))
    N["gondola_change"] = dict(lip_x=XLIP, lip_top_above_seat=r2(ZLIP), lip_above_floor_in_front_of_it=r2(ZLIP - zf(XLIP)), was=dict(step_top=r2(ZSTEP), step_height=r2(ZSTEP - ZF1), ledge="rises %.2f to the room" % (ZE - ZSTEP)),
                               ledge="falls %.2f to the room (2 deg)" % (ZLIP - ZE), front_edge_above_seat=r2(ZE), front_edge_changed=False,
                               floor_slot=dict(lengthened_from_x=SLOT_X0, to_x=r2(EXT_X0, 1), width_at_the_pegs=2 * EXT_H, width_now_at_its_wall_end=2 * SLOT_H, runs_to_x=EXT_X1),
                               belly_opening=dict(x=[BX0, BX1], width_straight=2 * BH, length_over_points=2 * (BH + (BX1 - BX0) / 2)),
                               separate_peg_holes="none. Both pegs come up through the finger slot, lengthened %.1f toward the wall" % (SLOT_X0 - EXT_X0),
                               why_not_60_centres="a %.0f peg needs a %.0f opening. At 60 centres that opening breaks into the finger slot (the land left would be %.1f; with the 14 holes of the bolt version it is %.1f), so the pegs were moved in to %.0f centres, inside the slot"
                                                  % (2 * RP, 2 * (RP + HOLE_CLEAR), 30.0 - math.sqrt((RP + HOLE_CLEAR) ** 2 - (40.0 - XP) ** 2) - (SLOT_H + 40.0 - SLOT_X0), 30.0 - math.sqrt(7.0 ** 2 - (40.0 - XP) ** 2) - (SLOT_H + 40.0 - SLOT_X0), 2 * YP))
    N["cross_plate"] = dict(x=[XM_X0, TRAY_X0], width=2 * YA0, thickness=XM_T, top_below_seat=-XM_TOP, underside_below_seat=-ZBED,
                            clear_of_belly={"bottom stop": ZB - XM_TOP, "switch trip": ZB - 3.0 - XM_TOP, "hard stop": ZB - OVER - XM_TOP})
    N["cone_under_floor"] = dict(floor_underside_over_the_cone_at_hard_stop=r2(zf(EXT_X0) - G.FLOOR_T - OVER), cone_top=Z_CONE, clear=r2(zf(EXT_X0) - G.FLOOR_T - OVER - Z_CONE))
    # push
    f = {mu: max(peg_force((PX[i], PZ[i]), mu)[0] for i in range(NA, NB - 1) if PX[i] < XLIP - 0.05) for mu in (0.0, 0.3, 0.5)}
    den = min(peg_force((PX[i], PZ[i]), 0.5)[2] for i in range(NA, NB - 1) if PX[i] < XLIP - 0.05)
    ang_tip = peg_force((XLIP, ZLIP + R))[1]; ch6, _ = can_held(SET + OVER); ang_max = math.degrees(math.asin((ch6[0] - XP) / (R + RP)))
    sp = np.hypot(np.diff(PX), np.diff(PZ)) / np.diff(PT)
    N["push"] = dict(free_roll_to_the_lip=r2(PX[NA - 1] - XC), centre_moves_out=r2(XLIP - XC, 1), centre_moves_up=r2(ZLIP + R - ZC, 1), peg_travel_touch_to_tip=r2(TIP - p0),
                     peg_force_both_N={"no friction": r2(f[0.0], 1), "friction 0.3": r2(f[0.3], 1), "friction 0.5": r2(f[0.5], 1)}, lever_left_at_friction_0p5=r2(den, 1),
                     can_speed_over_cart_speed_on_the_lip=[r2(sp[NA:NB - 1].min()), r2(sp[NA:NB - 1].max())],
                     contact_angle_off_the_peg_axis_deg={"first touch": r2(math.degrees(math.asin((XC - XP) / (R + RP))), 1), "at the tip": r2(ang_tip, 1), "largest, cart on the hard stop": r2(ang_max, 1)})
    # the one setting
    lo = TIP + 1.0 - SET
    his = {"tray entry stays 0.5 below the cart front edge": TRAY_STEP - 0.5, "cross plate 3 clear of the belly at the hard stop": UNDER_CLEAR - 3.0,
           "peg cone 1 under the cart floor at the hard stop": zf(EXT_X0) - G.FLOOR_T - OVER - Z_CONE - 1.0}
    hi = min(his.values())
    N["setting"] = dict(what="height of the whole catcher on the C-beam. The pegs cannot be set one by one", nominal="peg tops %.1f above the seat = %.1f above the cart floor beside the pegs, cart on its bottom stop. Same thing seen from the room: tray entry %.1f below the cart front edge"
                        % (SET, SET - zf(XP), TRAY_STEP), low_limit=r2(lo, 1), high_limit=r2(hi, 1), low_set_by="peg tops 1.0 above the height that tips the can",
                        high_limits={k: r2(v, 1) for k, v in his.items()}, peg_top_range_above_seat=[r2(SET + lo, 1), r2(SET + hi, 1)], tray_entry_below_front_edge_range=[r2(TRAY_STEP - hi, 1), r2(TRAY_STEP - lo, 1)])
    N["roll_out_EST"] = {"h %+.1f, %s" % (h, k): roll_out(h, kf) for h in (round(lo, 1), 0.0, round(hi, 1)) for k, kf in (("liquid still", 1.1), ("liquid turning", 4.0 / 3.0))}
    N["cart_reaches_stop_before_can_leaves"] = {"h %+.1f" % h: dict(tip_at_cart_height=r2(SET + h - TIP), cart_needs_s=r2((SET + h - TIP) / V_CART), can_needs_s_to_the_front_edge=roll_out(h)["time_to_the_front_edge_s"]) for h in (round(lo, 1), 0.0, round(hi, 1))}
    # full tray
    ft = {}
    for h in (round(lo, 1), 0.0, round(hi, 1)):
        q = full_tray(h); ft["h %+.1f" % h] = dict(second_can_centre=[r2(q["c"][0]), r2(q["c"][1])], behind_the_lip_top_by=r2(q["behind_lip"]), on_the_pegs_N=r2(q["peg_force"]), leans_on_first_can_N=r2(q["lean_force"]),
                                                   peg_contact_angle_deg=r2(q["peg_angle_deg"], 1), cart_lip_lets_go_at_cart_height=r2(q["u_lip"]))
    N["full_tray_2D"] = ft
    ang_jam = full_tray(0.0)["peg_angle_deg"]
    N["strength_EST"] = dict(material=PLA, bolt=BOLT, jam_angle_deg=r2(ang_jam, 1), cases=strength(ang_jam), print_direction="pegs upright on the bed: the layers lie across the peg axis. Good for the push along the axis, weakest for a sideways load")
    xb = BLOCK_X[0] + 8.0
    N["loads_EST"] = dict(stall_on_pegs_moment_at_clamp_Nm=r2(F_STALL * (XP - SCREW_X) / 1000), clamp_slip_capacity_N=4 * 300.0, clamp_note="300 N per T-nut is the figure used in wall_lift_v2 (EST)",
                          stall_moment_on_cart_Nm=r2(F_STALL * (XP - X_WHEEL) / 1000), stall_moment_share_of_seller_figure=r2(F_STALL * (XP - X_WHEEL) / 1000 / M_RATE),
                          cross_plate_bending_MPa=r2((F_STALL / 2) * (YA0 - YP) / ((TRAY_X0 - XM_X0) * XM_T ** 2 / 6)), can_in_tray_plus_20N_hand_at_front_Nm=r2((W_CAN * (XS - SCREW_X) + 20.0 * (TRAY_X1 - SCREW_X)) / 1000, 1))
    return N


if __name__ == "__main__":
    N = numbers(); r2 = lambda v, n=2: round(float(v), n)
    mv = moving(); pg = pegs(); S = {}
    ft0 = full_tray(0.0)
    pos = [("riding, 40 above", 40.0), ("first touch", N["peg"]["first_touch_cart_above_stop"]), ("can tips over the lip", SET - TIP), ("bottom stop", 0.0), ("switch trip", -3.0), ("hard stop", -OVER)]
    for name, u in pos:
        g = mv.translate((0, 0, u)); S[name] = dict(cart_above_stop=r2(u), pegs_to_cart=r2(gap(pg, g)), whole_catcher_to_cart=r2(gap(CATCHER, g)), overlap_mm3=r2(vol(CATCHER, g), 3))
    N["solids"] = dict(catcher_to_draft_gondola=S, present_gondola_would_hit_mm3=r2(vol(CATCHER, moving(M.GONDOLA)), 1), catcher_pieces=len(CATCHER.decompose()), catcher_cm3=r2(CATCHER.volume() / 1000, 1),
                       tub_pieces=len(TUB_E.decompose()), tub_cm3=[r2(M.TUB.volume() / 1000), r2(TUB_E.volume() / 1000)])
    # setting range on the solids
    lo, hi = N["setting"]["low_limit"], N["setting"]["high_limit"]; R_ = {}
    for h in (lo, hi):
        c = CATCHER.translate((0, 0, h)); R_["h %+.1f" % h] = {k: dict(gap=r2(gap(c, mv.translate((0, 0, u)))), overlap_mm3=r2(vol(c, mv.translate((0, 0, u))), 3)) for k, u in (("bottom stop", 0.0), ("switch trip", -3.0), ("hard stop", -OVER))}
    N["solids"]["at_the_setting_limits"] = R_
    # the can on its way, against the cart, on the solids (can radius 0.2 small so resting contact is not counted)
    path = {}
    for h in (lo, 0.0, hi):
        worst = 0.0; least = 99.0
        for u in np.arange(SET + h - PT[0], -0.01, -0.5):
            c, where = can_held(SET + h - u); can = rod_y(R - 0.2, float(c[0]), float(c[1]) + float(u), -LCAN / 2, LCAN / 2); g = mv.translate((0, 0, float(u)))
            worst = max(worst, vol(can, g)); least = min(least, gap(can, CATCHER.translate((0, 0, h)) - pegs().translate((0, 0, h))))
        path["h %+.1f" % h] = dict(largest_overlap_can_to_cart_mm3=r2(worst, 3), least_gap_can_to_tray_arms_and_plate=r2(least))
    N["solids"]["can_while_pushed"] = path
    # full tray on the solids
    FT = {}
    gon = union(GONDOLA_E.values())
    for h in (lo, 0.0, hi):
        q = full_tray(h); row = {}
        for yo in (0.0, 8.0):
            can2 = rod_y(R, float(q["c"][0]), float(q["c"][1]), yo - LCAN / 2, yo + LCAN / 2); d = {}
            for k, u in (("bottom stop", 0.0), ("switch trip", -3.0), ("hard stop", -OVER)):
                g = gon.translate((0, 0, u)); d[k] = dict(gap=r2(gap(can2, g)), overlap_mm3=r2(vol(can2, g), 1))
            touch = next((r2(u, 1) for u in np.arange(0.0, -OVER - 0.01, -0.25) if vol(can2, gon.translate((0, 0, float(u)))) > 0.5), None)
            d["cart_meets_the_can_at_cart_height"] = touch; row["can %g off centre" % yo] = d
        FT["h %+.1f" % h] = row
    N["full_tray_solids"] = FT
    def clear_at(h, yo, u):
        q = full_tray(h); return gap(rod_y(R, float(q["c"][0]), float(q["c"][1]), yo - LCAN / 2, yo + LCAN / 2), gon.translate((0, 0, u)))
    lim = {}
    for name, yo, u in (("second can 8 off centre, 0.5 clear of the gondola at the bottom stop", 8.0, 0.0), ("second can centred, 0.5 clear at the bottom stop", 0.0, 0.0), ("second can centred, 0.5 clear at the switch trip", 0.0, -3.0)):
        lim[name] = next((r2(h, 1) for h in np.arange(hi, lo - 0.01, -0.1) if clear_at(float(h), yo, u) >= 0.5), None)
    N["setting"]["high_limit_if_a_second_can_must_also_clear_the_roof"] = lim
    # the seated can in the tray against the cart, and the tray volume against the cart path
    can1 = rod_y(R, XS, ZS, -LCAN / 2, LCAN / 2)
    N["tray"] = dict(entry_x=TRAY_X0, entry_below_cart_front_edge=TRAY_STEP, can_centre=[XS, r2(ZS)], can_centre_from_wall=r2(XS - XW, 1), front_from_wall=r2(159.5 - XW, 1),
                     seated_can_to_cart={k: r2(gap(can1, mv.translate((0, 0, u)))) for k, u in (("riding, 40 above", 40.0), ("bottom stop", 0.0), ("hard stop", -OVER))},
                     hand_space_over_the_tray_to_cart={k: r2(gap(box(TRAY_X0 + 1, TRAY_X1, -YA0, YA0, ZS - R, ZS + R + 30), mv.translate((0, 0, u)))) for k, u in (("riding, 40 above", 40.0), ("bottom stop", 0.0), ("hard stop", -OVER))})
    N["pinch"] = dict(peg_top_to_belly_when_cart_is_this_high={"40 above": r2(ZB + 40 - SET), "20 above": r2(ZB + 20 - SET)}, belly_to_cross_plate={"bottom stop": ZB - XM_TOP, "hard stop": ZB - OVER - XM_TOP},
                      note="the space under the cart is closed by the tray on the room side and by the arms at both ends, and is open from above until the cart arrives. A hand in it is between the cart and fixed parts")
    LB = lift_bottom()
    if LB:
        N["lift_bottom_end"] = {k: dict(gap=r2(gap(CATCHER, m)), overlap_mm3=r2(vol(CATCHER, m), 2)) for k, m in LB.items()}
        N["lift_bottom_end"]["earlier_concept_clamp_pad_overlap_with_bottom_mount_mm3"] = r2(vol(box(XW + 2, -17, 40.0, 46.0, -12.7, 40.8), LB["bottom_mount"]), 1)
    else: N["lift_bottom_end"] = "NOT RUN: wall_lift_v2 model could not be read"
    json.dump(N, open(HERE + "/ce_numbers.json", "w"), indent=1, default=float)
    print(json.dumps(N, indent=1, default=float))
