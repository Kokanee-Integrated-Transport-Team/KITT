"""Wall gondola lift, version 2: for the owner's cart (standard C-Beam gantry plate 77.15 x 77.15 x 6, four mini V wheels
running INSIDE the channel of the 40 x 80 C-beam). Single source of the numbers, the calculations and the printed parts.
Units mm, N, kg. Rail frame: x out from the wall face (wall at x 0), y across the rail (+y is on the right when facing the
wall), s up along the rail from the rail bottom end (s 0) to the rail top end (s 1500). Height above floor = Z_RAIL_BOT + s.
EST = estimate. NV = not verified on a seller page or on the part. Nothing here has been printed, built or tested.
Other folders are only read (by wl2_check.py and wl2_draw.py). This file imports nothing from them.
"""
import math, sys
sys.dont_write_bytecode = True
from manifold3d import Manifold

G = 9.81
def box(x0, x1, y0, y1, z0, z1): return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])
def rod_y(r, x, z, y0, y1): return Manifold.cylinder(y1 - y0, r, circular_segments=48).rotate([90, 0, 0]).translate([x, y1, z])
def rod_x(r, y, z, x0, x1): return Manifold.cylinder(x1 - x0, r, circular_segments=48).rotate([0, 90, 0]).translate([x0, y, z])
def rod_z(r, x, y, z0, z1): return Manifold.cylinder(z1 - z0, r, circular_segments=48).translate([x, y, z0])
def both(f): return f(1) + f(-1)

# ---------------------------------------------------------------- given
RAIL = 1500.0                 # C-beam cut length (owner: fixed)
Z_RAIL_BOT = 973.0            # rail bottom end above the floor in every project model (track rail top 2400). Real track about 2642, unmeasured
Z_TRACK = 2400.0
TRAVEL = 1350.0               # top position to pick-up
RAIL_D, RAIL_HW, WEB, CH_HW = 40.0, 40.0, 20.0, 20.0        # C-beam 40 x 80, back web 20, channel 40 wide x 20 deep (standard profile, NV on the DIYCNC bar)
SLOT_X = (10.0, 30.0)         # the two slots in each side face, from the wall (standard profile, NV)
X_AXIS = 30.0                 # lead screw axis and wheel plane from the wall
# cart (gondola_cart_mount/cm_model.py and its README)
PLATE, PLATE_T = 77.15, 6.0
STANDOFF = 0.4                # plate back above the beam open face. EST in the cart mount; measure
X_PB = RAIL_D + STANDOFF      # 40.4 plate back
X_PF = X_PB + PLATE_T         # 46.4 plate front = hanger back
HANGER_T = 8.7
X_HANGER_FACE = X_PF + HANGER_T          # 55.1
WHEEL_U, WHEEL_V, WHEEL_OD, WHEEL_W = 30.0, 14.25, 15.23, 8.8
WHEEL_SPAN = 2 * WHEEL_U + WHEEL_OD      # 75.23 along the beam
NUT_U = (-20.0, 13.0)         # nut block along the beam from the plate centre (cm_model.nut_block)
TAIL_BELOW = 20.63            # hanger tail below the plate bottom edge (cart mount check)
# ---------------------------------------------------------------- stops and switches
BACKOFF, TRIP, PAD = 3.0, 3.0, 2.0       # working position to the switch trip point; trip point to the pad face; rubber pad
OVER = BACKOFF + TRIP                    # 6 from a working position to the pad face
S_TOP_EDGE = RAIL - PAD - OVER           # 1492 plate top edge at the top position: 8 below the rail top end, as in every other model
S_PC_TOP = S_TOP_EDGE - PLATE / 2        # plate centre, top position
S_PC_PICK = S_PC_TOP - TRAVEL
S_BOT_EDGE_PICK = S_PC_PICK - PLATE / 2  # 64.85
S_PAD_TOP = S_TOP_EDGE + OVER            # 1498 top pad face
S_PAD_BOT = S_BOT_EDGE_PICK - OVER       # 58.85 bottom pad face
POST_TOP = S_PAD_BOT - PAD               # 56.85
# lever microswitch, SS-5GL or KW11-3Z size. Dimensions NV on the owner's switches
SW_L, SW_H, SW_T = 19.8, 10.2, 6.4       # length, height (lever face to back), thickness
SW_HOLE = (9.5, 2.9)                     # hole spacing along the length; hole centre from the back face
SW_GAP = 2.2                             # plate side edge to the lever face of the body (operating point about 1.5 from the body, EST)
SW_Y0 = PLATE / 2 + SW_GAP               # 40.78 lever face of the body; the body is outside the plate side edge and is wiped by it
SW_SLOT = 3.0                            # the switch slides this far each way along the rail in slots
# ---------------------------------------------------------------- bought parts on the screw
BRG = (8.0, 16.0, 5.0, 18.0, 1.0)        # F688ZZ: bore, OD, width, flange OD, flange width (flange width NV, 1.0 to 1.1)
SHIM = 1.0                               # 8 x 12 x 1 shim so the collar and the coupler bear on the inner ring only
COLLAR_H, COLLAR_OD = 8.0, 25.0          # DIYCNC 8 mm collar: 25 OD x 8 (page). The Spool3D lock collar is smaller (about 14 x 7, NV). Either fits
COUPLER_D, COUPLER_L = 19.0, 25.0        # flexible coupler 5 to 8, D19 L25
MOTOR_SQ, MOTOR_L, MOTOR_SHAFT, MOTOR_BOSS = 42.3, 48.0, 24.0, 22.0      # NEMA 17, 48 long (17HS19-2004S1 drawing). NV on the owner's motor
MOTOR_HOLE = 15.5                        # M3 on a 31 square
# ---------------------------------------------------------------- printed end mounts (chosen layout)
FIT = 0.2
CHEEK_T = 5.0
Y_CH0, Y_CH1 = RAIL_HW + FIT, RAIL_HW + FIT + CHEEK_T         # 40.2 to 45.2
T_TOP = 9.0                              # top mount plate on the rail top end
X_FRONT = X_PF - 0.2                     # 46.2 front edge of both mounts: inside the plate thickness, behind the hanger
S_TOP_FACE = RAIL + T_TOP                # 1509 the bearing flange sits on this face
S_COLLAR0 = S_TOP_FACE + BRG[4] + SHIM   # 1511
S_SCREW_TOP = S_COLLAR0 + COLLAR_H + 0.5 # 1519.5
SCREW_LEN = 1500.0                       # ordered length. Sold as 1500 by Spool3D (lead 8) and per cm by DIYCNC (150 cm)
S_SCREW_BOT = S_SCREW_TOP - SCREW_LEN    # 19.5, inside the channel
T_BASE = 10.0                            # bottom mount base under the rail bottom end; the motor face is on its underside
S_MOTOR_FACE = -T_BASE
S_SHAFT_TIP = S_MOTOR_FACE + MOTOR_SHAFT # 14
SHAFT_GAP = S_SCREW_BOT - S_SHAFT_TIP    # 5.5 between the shaft tip and the screw end, inside the coupler
INS = (COUPLER_L - SHAFT_GAP) / 2        # 9.75 of screw and of shaft in the coupler
S_COUPLER = (S_SCREW_BOT + INS - COUPLER_L, S_SCREW_BOT + INS)           # 4.25 to 29.25
LIFT_GAP = 0.5                           # the screw can rise this far before the coupler (through the shim) meets the bottom bearing
S_BRG_BOT = S_COUPLER[1] + SHIM + LIFT_GAP        # 30.75 underside of the bottom bearing flange
S_BOSS = (S_BRG_BOT + BRG[4], 40.0)      # 31.75 to 40 bridge in the channel that holds the bottom bearing, flange down
TOWER_Y, TOWER_X = (11.0, 19.5), (21.0, 39.5)
S_MOTOR_BOT = S_MOTOR_FACE - MOTOR_L     # -58
COVER = dict(x1=54.4, hy=Y_CH1, s0=-64.0, s1=S_MOTOR_FACE, wall=2.4)
STOP_Y = (21.0, 38.0)                    # both stop pads, each side: on the line of the rail legs, symmetric about the screw
X_POST = X_PF - 0.9                      # 45.5 front of the bottom stop posts: the hanger tail passes 0.9 in front
EAR_X = (37.4, 39.9)                     # switch ear behind each switch
EAR_Y1 = 53.5
S_SW_TOP = (S_TOP_EDGE - 16.0, S_TOP_EDGE - 16.0 + SW_L)     # top switch body, nominal: 1476 to 1495.8 (hinge end down)
S_SW_BOT = (S_BOT_EDGE_PICK - 4.8, S_BOT_EDGE_PICK - 4.8 + SW_L)   # bottom switch body: 60.05 to 79.85 (hinge end up)
CHEEK_TOP = (RAIL - 20.0, RAIL)          # 1480 to 1500. The top sensor bracket pad ends at 1478.8
CHEEK_BOT = (0.0, 22.0)
BRKT_S = [150.0, 550.0, 950.0, 1350.0]   # wall brackets, pairs, in the rear side slot (as wall_lift v1)
RHO_ASA = 1.07
# ---------------------------------------------------------------- magnet catch at the top position (motor off, gondola parked)
# An 8 x 3 neodymium disc is glued on the top face of the hanger (left ear, -y). A loose M4 x 20 socket cap screw hangs head down through
# a nose on the top mount, held by a nyloc nut on top. At the top position the magnet meets the screw head and lifts it 0.5.
# Above the top position (homing 3, hard stop 6) the screw just rides up with the magnet, so the catch never stops the plate reaching the pads.
CATCH_X, CATCH_Y = 50.5, -31.0           # axis: in the hanger thickness (46.4 to 55.1), over the left hanger ear
NOSE = (X_FRONT, 54.2, -38.0, -24.0)     # nose of the top mount in front of the plate, over the hanger ear. Gondola back wall is at 55.1
MAG_D, MAG_T = 8.0, 3.0                  # disc magnet, N35 or stronger
HANGER_TOP_BELOW = 2.0                   # hanger top face below the plate top edge (cart mount model)
CATCH_HEAD = (7.0, 4.0)                  # M4 socket cap head: diameter, height
CATCH_ENGAGE = 0.5                       # the head hangs this far below where the magnet top is at the top position
S_MAG_TOP_AT_TOP = S_TOP_EDGE - HANGER_TOP_BELOW + MAG_T          # 1493
S_HEAD_REST = S_MAG_TOP_AT_TOP - CATCH_ENGAGE                     # 1492.5 underside of the hanging screw head, cart away
CATCH_CBORE = (7.8, 4.5)                 # counterbore in the nose underside: the head goes up into it at the hard stop
MAG_PULL = (10.0, 15.0)                  # N, rated pull of an 8 x 3 disc on thick steel, N35 to N42. EST from seller figures
MAG_SHARE = 0.6                          # share of the rated pull on a 7 diameter x 4 screw head. EST

# ---------------------------------------------------------------- lead screw calculations
SCREW_D, SCREW_P = 8.0, 2.0
D2 = SCREW_D - 0.5 * SCREW_P             # 7.0 pitch diameter (ISO 2904 form)
D3 = SCREW_D - 2 * (0.5 * SCREW_P + 0.25)   # 5.5 root diameter. NV on the seller's screw
FLANK = math.radians(15.0)               # half of the 30 degree trapezoid
E_STEEL, RHO_STEEL = 193e9, 7900.0       # 304 stainless (DIYCNC page says 304)
MU_RANGE = (0.10, 0.15, 0.20)            # steel screw on a POM or brass nut, lightly greased. EST: published ranges are about 0.1 to 0.25 for both
M_MOVING = dict(can=0.39, gondola=0.125, hanger=0.021, plate=0.083, wheels_spacers_screws=0.08, nut_block=0.03)   # kg, EST except the can
M_TOTAL = sum(M_MOVING.values())         # 0.73. The brief says 0.6
M_EMPTY = M_TOTAL - M_MOVING["can"]      # 0.34 kg moving mass without the can
T_FRICTION = 0.005                       # N.m bearings, wheels, anti-backlash preload. EST
MOTOR_HOLD, MOTOR_I, MOTOR_DETENT = 0.59, 2.0, 0.015      # N.m at 2.0 A per phase (drawing); detent EST (typical 0.012 to 0.022), not on the drawing
DERATE = 0.5                             # usable share of the holding torque at low speed. EST
RPM = 225.0
SPAN_MAX = (S_PC_TOP + NUT_U[0]) - (S_BRG_BOT + 2.5)      # longest free length of screw: nut at the top, down to the bottom bearing


def screw(lead, mu=0.15, mass=None, i_run=0.5, rpm=RPM):
    """self-locking, torque, time and stall force for one lead. Returns a dict (torques in mN.m)."""
    W = (M_TOTAL if mass is None else mass) * G
    lam = math.atan(lead / (math.pi * D2)); phi = math.atan(mu / math.cos(FLANK))
    r = D2 / 2 / 1000
    t_raise = W * r * math.tan(lam + phi)
    t_back = W * r * math.tan(lam - phi)                  # positive: the load turns the screw
    t_hold_i = MOTOR_HOLD * (i_run * math.sqrt(2) / MOTOR_I)      # peak phase current over rated
    usable = DERATE * t_hold_i
    v = lead * rpm / 60
    return dict(lead=lead, mu=mu, lead_angle=math.degrees(lam), friction_angle=math.degrees(phi), self_locking=bool(phi > lam),
                mu_needed=math.tan(lam) * math.cos(FLANK), t_raise=1000 * t_raise, t_back=1000 * max(t_back, 0.0),
                t_run=1000 * (t_raise + T_FRICTION), usable=1000 * usable, margin=usable / (t_raise + T_FRICTION),
                hold_margin_detent=(MOTOR_DETENT + T_FRICTION) / t_back if t_back > 0 else float("inf"),
                hold_margin_friction_only=T_FRICTION / t_back if t_back > 0 else float("inf"),
                speed=v, time=TRAVEL / v, steps_per_mm=200 * 16 / lead, step_rate=200 * 16 / lead * v,
                stall_N=t_hold_i / (r * math.tan(lam + phi)), efficiency=math.tan(lam) / math.tan(lam + phi))


def critical_rpm(span=None, d=D3, k=math.pi ** 2):
    """first bending (whip) speed of the screw between two simple supports. k = 9.87 simple-simple, 15.4 fixed-simple."""
    L = (SPAN_MAX if span is None else span) / 1000; d = d / 1000
    return 60 * k / (2 * math.pi * L * L) * (d / 4) * math.sqrt(E_STEEL / RHO_STEEL)


def euler_N(span=None, d=D3):
    L = (SPAN_MAX if span is None else span) / 1000; I = math.pi * (d / 1000) ** 4 / 64
    return math.pi ** 2 * E_STEEL * I / L ** 2


# ---------------------------------------------------------------- printed parts, rail frame
def _m5_holes(s):
    m = Manifold()
    for x in SLOT_X: m += rod_y(2.75, x, s, -Y_CH1 - 1, Y_CH1 + 1)
    return m


def _sw_slots(s_body):
    """two slots for the M2 switch screws through the ear"""
    y = SW_Y0 + SW_H - SW_HOLE[1]; sc = (s_body[0] + s_body[1]) / 2; m = Manifold()
    for ds in (-SW_HOLE[0] / 2, SW_HOLE[0] / 2):
        m += box(EAR_X[0] - 1, EAR_X[1] + 1, y - 1.15, y + 1.15, sc + ds - SW_SLOT, sc + ds + SW_SLOT)
        for e in (-SW_SLOT, SW_SLOT): m += rod_x(1.15, y, sc + ds + e, EAR_X[0] - 1, EAR_X[1] + 1)
    return m


def top_mount():
    """sits ON the rail top end. Holds the top F688ZZ (flange up): the screw hangs on the collar above it. Two stop pads on its
    underside in front of the rail legs. Ear for the top switch on the +y side. Nothing in the channel."""
    m = box(0.0, X_FRONT, -Y_CH1, Y_CH1, RAIL, S_TOP_FACE)
    m += both(lambda k: box(2.0, RAIL_D, min(k * Y_CH0, k * Y_CH1), max(k * Y_CH0, k * Y_CH1), CHEEK_TOP[0], RAIL + 0.01))
    e0 = S_SW_TOP[0] - 6.0
    m += box(22.0, RAIL_D, Y_CH0, Y_CH1, e0, CHEEK_TOP[0] + 0.01)                # front part of the +y cheek runs down behind the switch
    m += box(EAR_X[0], EAR_X[1], Y_CH1 - 0.01, EAR_Y1, e0, S_TOP_FACE)           # ear
    m += box(NOSE[0] - 0.01, NOSE[1], NOSE[2], NOSE[3], RAIL, S_TOP_FACE)          # nose for the catch screw
    m -= rod_z(2.3, CATCH_X, CATCH_Y, RAIL - 1, S_TOP_FACE + 1) + rod_z(CATCH_CBORE[0] / 2, CATCH_X, CATCH_Y, RAIL - 1, RAIL + CATCH_CBORE[1])
    m -= rod_z(BRG[1] / 2 + 0.08, X_AXIS, 0.0, RAIL - 1, S_TOP_FACE + 1)
    m -= _m5_holes(RAIL - 10.0) + _sw_slots(S_SW_TOP)
    return m


def bottom_mount():
    """sits UNDER the rail bottom end. Motor on its underside, shaft up. A tower in the channel holds the bottom F688ZZ
    (flange down) above the coupler. Two stop posts in front of the rail legs. Ear for the bottom switch on the +y side."""
    m = box(0.0, 52.0, -Y_CH1, Y_CH1, S_MOTOR_FACE, 0.0)
    m += both(lambda k: box(2.0, RAIL_D, min(k * Y_CH0, k * Y_CH1), max(k * Y_CH0, k * Y_CH1), -0.01, CHEEK_BOT[1]))
    e1 = S_SW_BOT[1] + 6.0
    m += box(22.0, RAIL_D, Y_CH0, Y_CH1, CHEEK_BOT[1] - 0.01, e1)
    m += box(EAR_X[0], EAR_X[1], Y_CH1 - 0.01, EAR_Y1, S_MOTOR_FACE, e1)
    m += both(lambda k: box(RAIL_D + 0.3, X_POST, min(k * STOP_Y[0], k * STOP_Y[1]), max(k * STOP_Y[0], k * STOP_Y[1]), -0.01, POST_TOP))   # stop posts
    m += both(lambda k: box(TOWER_X[0], TOWER_X[1], min(k * TOWER_Y[0], k * TOWER_Y[1]), max(k * TOWER_Y[0], k * TOWER_Y[1]), -0.01, S_BOSS[1]))   # tower walls
    m += box(TOWER_X[0], TOWER_X[1], -TOWER_Y[0] - 0.01, TOWER_Y[0] + 0.01, S_BOSS[0], S_BOSS[1])                                              # bridge
    m -= rod_z(BRG[1] / 2 + 0.08, X_AXIS, 0.0, S_BOSS[0] - 1, S_BOSS[1] + 1)
    m -= rod_z(MOTOR_BOSS / 2 + 0.5, X_AXIS, 0.0, S_MOTOR_FACE - 1, 0.5)
    for dx in (-MOTOR_HOLE, MOTOR_HOLE):
        for dy in (-MOTOR_HOLE, MOTOR_HOLE):
            m -= rod_z(1.7, X_AXIS + dx, dy, S_MOTOR_FACE - 1, 1.0) + rod_z(3.1, X_AXIS + dx, dy, -3.5, 1.0)
    m -= _m5_holes(11.0) + _sw_slots(S_SW_BOT)
    for k in (1, -1): m -= rod_x(1.25, k * 21.0, -5.0, 44.0, 53.0)                # pilot holes for the two cover screws
    return m


def motor_cover():
    """hides the motor: three walls and a floor, open to the wall and at the top. Two tongues screw to the front of the bottom mount."""
    c = COVER; w = c["wall"]
    m = box(0.0, c["x1"], -c["hy"], c["hy"], c["s0"], c["s1"])
    m -= box(-1.0, c["x1"] - w, -c["hy"] + w, c["hy"] - w, c["s0"] + w, c["s1"] + 1)
    for k in (1, -1):
        m += box(52.0 + FIT, c["x1"], min(k * 13.0, k * 29.0), max(k * 13.0, k * 29.0), c["s1"] - 0.01, -1.0)
        m -= rod_x(1.7, k * 21.0, -5.0, 51.0, c["x1"] + 1)
    for i in range(5): m -= box(10.0 + i * 8.0, 14.0 + i * 8.0, -22.0, 22.0, c["s0"] - 1, c["s0"] + w + 1)      # vent and drain slots
    return m


TOP, BOTTOM, COVER_M = top_mount(), bottom_mount(), motor_cover()

# ---------------------------------------------------------------- bought parts, rail frame (for pictures and checks)
def rail(): return box(0, WEB, -RAIL_HW, RAIL_HW, 0, RAIL) + both(lambda k: box(WEB, RAIL_D, min(k * CH_HW, k * RAIL_HW), max(k * CH_HW, k * RAIL_HW), 0, RAIL))
def lead_screw(): return rod_z(SCREW_D / 2, X_AXIS, 0, S_SCREW_BOT, S_SCREW_TOP)
def bearings():
    t = rod_z(BRG[1] / 2, X_AXIS, 0, S_TOP_FACE - (BRG[2] - BRG[4]), S_TOP_FACE) + rod_z(BRG[3] / 2, X_AXIS, 0, S_TOP_FACE, S_TOP_FACE + BRG[4])
    b = rod_z(BRG[3] / 2, X_AXIS, 0, S_BRG_BOT, S_BRG_BOT + BRG[4]) + rod_z(BRG[1] / 2, X_AXIS, 0, S_BRG_BOT + BRG[4], S_BRG_BOT + BRG[2])
    return t + b
def collar(): return rod_z(COLLAR_OD / 2, X_AXIS, 0, S_COLLAR0, S_COLLAR0 + COLLAR_H)
def shims(): return rod_z(6.0, X_AXIS, 0, S_COLLAR0 - SHIM, S_COLLAR0) + rod_z(6.0, X_AXIS, 0, S_COUPLER[1], S_COUPLER[1] + SHIM)
def coupler(): return rod_z(COUPLER_D / 2, X_AXIS, 0, *S_COUPLER)
def motor():
    h = MOTOR_SQ / 2
    return box(X_AXIS - h, X_AXIS + h, -h, h, S_MOTOR_BOT, S_MOTOR_FACE) + rod_z(2.5, X_AXIS, 0, S_MOTOR_FACE, S_SHAFT_TIP) + rod_z(MOTOR_BOSS / 2, X_AXIS, 0, S_MOTOR_FACE, S_MOTOR_FACE + 2.0)
def switch(s_body, hinge_low):
    b = box(RAIL_D, RAIL_D + SW_T, SW_Y0, SW_Y0 + SW_H, *s_body)
    # lever as a thin wedge from the hinge end out to about 4 off the body at the free end (free position, EST)
    a, c = (s_body[0] + 2, s_body[1] + 1) if hinge_low else (s_body[1] - 2, s_body[0] - 1)
    lev = Manifold.hull_points([(RAIL_D + 1.2, SW_Y0, a), (RAIL_D + 5.2, SW_Y0, a), (RAIL_D + 1.2, SW_Y0 - 0.6, a), (RAIL_D + 5.2, SW_Y0 - 0.6, a),
                                (RAIL_D + 1.2, SW_Y0 - 4.0, c), (RAIL_D + 5.2, SW_Y0 - 4.0, c), (RAIL_D + 1.2, SW_Y0 - 3.4, c), (RAIL_D + 5.2, SW_Y0 - 3.4, c)])
    return b, lev
def pads():
    m = Manifold()
    for k in (1, -1):
        y0, y1 = min(k * STOP_Y[0], k * STOP_Y[1]), max(k * STOP_Y[0], k * STOP_Y[1])
        m += box(X_PB, X_FRONT, y0, y1, S_PAD_TOP, RAIL) + box(X_PB, X_POST, y0, y1, POST_TOP, S_PAD_BOT)
    return m
def wall_brackets():
    m = Manifold()
    for s in BRKT_S:
        for k in (1, -1):
            y0, y1 = (RAIL_HW, RAIL_HW + 20) if k > 0 else (-RAIL_HW - 20, -RAIL_HW)
            m += box(0, 20, y0, y1, s - 8.5, s + 8.5) - box(3, 21, y0 + (3 if k > 0 else -1), y1 - (-1 if k > 0 else 3), s - 5.5, s + 5.5)
    return m
def cheek_screws():
    m = Manifold()
    for s in (RAIL - 10.0, 11.0):
        for x in SLOT_X:
            for k in (1, -1): m += rod_y(4.75, x, s, min(k * Y_CH1, k * (Y_CH1 + 2.75)), max(k * Y_CH1, k * (Y_CH1 + 2.75)))
    return m
def catch_magnet(s_centre):
    z = s_centre + PLATE / 2 - HANGER_TOP_BELOW
    return rod_z(MAG_D / 2, CATCH_X, CATCH_Y, z, z + MAG_T)
def catch_screw(s_centre=None):
    """loose M4 x 20, head down. Rests on its nut; lifted by the magnet when the cart is at or above the top position. Returns (screw, nut and washer)."""
    zb = S_HEAD_REST if s_centre is None else max(S_HEAD_REST, s_centre + PLATE / 2 - HANGER_TOP_BELOW + MAG_T)
    scr = rod_z(CATCH_HEAD[0] / 2, CATCH_X, CATCH_Y, zb, zb + CATCH_HEAD[1]) + rod_z(2.0, CATCH_X, CATCH_Y, zb + CATCH_HEAD[1], zb + CATCH_HEAD[1] + 20.0)
    zn = S_TOP_FACE + (zb - S_HEAD_REST)
    return scr, rod_z(4.5, CATCH_X, CATCH_Y, zn, zn + 0.8) + rod_z(4.0, CATCH_X, CATCH_Y, zn + 0.8, zn + 5.8)
def plate_box(s_centre): return box(X_PB, X_PF, -PLATE / 2, PLATE / 2, s_centre - PLATE / 2, s_centre + PLATE / 2)
def wheels_box(s_centre):
    m = Manifold()
    for u in (-WHEEL_U, WHEEL_U):
        for v in (-WHEEL_V, WHEEL_V): m += rod_x(WHEEL_OD / 2, v, s_centre + u, X_AXIS - WHEEL_W / 2, X_PB)
    return m + box(X_AXIS - 6, X_AXIS + 6, -17, 17, s_centre + NUT_U[0], s_centre + NUT_U[1])


# ---------------------------------------------------------------- print positions
def _flip(m): return m.rotate([180, 0, 0])
PRINT = dict(
    top_mount=("Top end mount", TOP, _flip, "Top face (bearing side) down. No supports"),
    bottom_mount=("Bottom end mount with motor mount", BOTTOM, (lambda m: m), "Motor face down. No supports. The bridge that holds the bottom bearing spans 22"),
    motor_cover=("Motor cover", COVER_M, (lambda m: m), "Floor down. No supports"),
)
def print_pose(k):
    m = PRINT[k][2](PRINT[k][1]); b = m.bounding_box()
    return m.translate([-b[0], -b[1], -b[2]])


if __name__ == "__main__":
    print("plate top edge at top %.2f, bottom edge at pick-up %.2f, pads %.2f and %.2f" % (S_TOP_EDGE, S_BOT_EDGE_PICK, S_PAD_TOP, S_PAD_BOT))
    print("screw %.1f to %.1f, coupler %s, bottom bearing %.2f, shaft gap %.2f, insertion %.2f, span %.0f" % (S_SCREW_BOT, S_SCREW_TOP, S_COUPLER, S_BRG_BOT, SHAFT_GAP, INS, SPAN_MAX))
    print("critical rpm %.0f (root %.1f), %.0f (pitch dia), Euler %.0f N, moving mass %.2f kg" % (critical_rpm(), D3, critical_rpm(d=D2), euler_N(), M_TOTAL))
    for L in (2, 4, 8):
        for mu in MU_RANGE:
            r = screw(L, mu); print("lead %d mu %.2f: lead angle %.2f friction angle %.2f self-locking %s; raise %.1f back %.2f mN.m; hold margin %.1f (friction only %.1f); %.1f mm/s %.0f s; margin %.1f; stall %.0f N" % (
                L, mu, r["lead_angle"], r["friction_angle"], r["self_locking"], r["t_raise"], r["t_back"], r["hold_margin_detent"], r["hold_margin_friction_only"], r["speed"], r["time"], r["margin"], r["stall_N"]))
    for k, (n, m, _, _) in PRINT.items():
        b = m.bounding_box(); print("%-13s %.1f cm3 %.0f g solid, %.1f x %.1f x %.1f, pieces %d" % (k, m.volume() / 1000, m.volume() / 1000 * RHO_ASA, b[3] - b[0], b[4] - b[1], b[5] - b[2], len(m.decompose())))
