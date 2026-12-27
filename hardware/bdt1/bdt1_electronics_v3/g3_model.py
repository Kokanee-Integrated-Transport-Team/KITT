"""Glacier Station electronics v3: both Rev H boards upright in a taller room-tower back window, nothing to move, no shelf hole.

Owner decisions: "Nothing moves, taller window" and "No, keep it all on top".
  board B (upper)  at the window plane, parts 0.2 inside the tower back face.
  board A (lower)  under it, set back 16.2 so its 24 V leads rise behind board B and board B is not in front of its top connectors.
Parts made here:
  tower_v3   the bench set room tower with the taller window (THE ONLY BENCH SET PART THAT CHANGES)
  rack_v3    one printed rack for both boards, stands on the shelf inside the tower, goes in through the window
  deck_tray_v3  the v1 deck tray with 1.9 trimmed off its room edge (clears the new kerb on the tower deck); deck_peg x 2 as v1
Axes as layout P3: x across the track (wall on -x, room on +x), y along it, z up from the rail top, mm. Board top z = -4.
Nothing here is printed or tested. EST marks estimates.   Run:  py -B g3_model.py
"""
import sys, math
sys.dont_write_bytecode = True
import numpy as np
import g3_common as C
from g3_common import GE, P, MV, Manifold, box, union, rod_x, rod_y, rod_z, prism, prism_x, prism_z, TB, HERE

MOVING, TRAVELS = GE.MOVING, GE.TRAVELS
PCB_T, PCB_L, PCB_W, PCB_UP, PCB_DOWN, STAND = GE.PCB_T, GE.PCB_L, GE.PCB_W, GE.PCB_UP, GE.PCB_DOWN, GE.STAND
BY0, BY1 = GE.BY0, GE.BY1                       # boards along the track, -68.9 to 31.1; USB end (u = 0) at +y, as v1
XB0, XB1 = GE.XB0, GE.XB1                       # tower back wall 130 to 134
ZD0, ZD1 = P.ZD0, P.ZD1                         # deck 79 to 82

# ---------------- board places ----------------
BXT, BZ0 = 111.8, 38.0                          # board B: component face x, lower edge z. Parts reach 133.8
AXT, AZ0 = 95.6, -2.6                           # board A: 16.2 behind board B, 1.4 above the shelf. Top edge 37.4
BA, BB = GE.Board("board A (lower, unloader)", AXT, AZ0), GE.Board("board B (upper, gondola lift)", BXT, BZ0)
ENV_A, ENV_B = BA.env(), BB.env()
A_PARTS = union([m for n, m, c in BA.detail()]); B_PARTS = union([m for n, m, c in BB.detail()])
USB_PLUG_L = 35.0                               # EST straight USB-C plug and cable bend
def plug(bd): m0 = bd.pt(-0.3, 20.0, 12.7); return box(m0[0] - 3.3, m0[0] + 3.3, m0[1] + 0.3, m0[1] + USB_PLUG_L, m0[2] - 6.2, m0[2] + 6.2)
PLUG_A, PLUG_B = plug(BA), plug(BB)             # space a straight plug needs: kept free of parts and leads

# ---------------- tower v3 ----------------
WIN_MAIN_Y = (-74.0, 33.5)                      # main opening: both boards. Shelf to deck underside
MULL_Y = (33.5, 39.5)                           # mullion, 6 wide x 4 deep, full height
WIN_USB_Y, WIN_USB_Z = (39.5, 68.0), (TB + 2.4, 67.0)      # USB opening beside it, sill 2.4, lintel 12 deep
RIB_CUT_X = 93.0                                # both under-deck ribs end here at their lower edge, 45 degrees up to x 105 at the deck
REAR_RIB = (104.0, XB0, MULL_Y[0], MULL_Y[1], P.RIB_Z[0], ZD0)          # new rib from the mullion forward
SPLICE = (70.0, 104.0, P.RIB_Y[1] - 0.1, MULL_Y[1], P.RIB_Z[0], ZD0)     # joins it to the +y rib
KERB = (132.0, XB1, -P.TWALL_Y[0], 34.0, ZD1, ZD1 + 8.0)            # upstand on the deck back edge over the main opening
OPEN_PY = (MULL_Y[1], 68.0)                     # +y deck opening, was 34 to 68


def make_tower_v3():
    t = P.TOWER
    t -= box(XB0 - 0.5, XB1 + 1, WIN_MAIN_Y[0], WIN_USB_Y[1], TB - 1, ZD0)                              # all of the old window and more
    for s, (a, b) in ((1, P.RIB_Y), (-1, P.RIB_Y)):
        ys = sorted((s * a, s * b))
        t -= prism([(RIB_CUT_X, P.RIB_Z[0] - 0.5), (RIB_CUT_X + 12.5, ZD0 - 0.0), (XB0 + 0.5, ZD0 - 0.0), (XB0 + 0.5, P.RIB_Z[0] - 0.5)], ys[0] - 0.2, ys[1] + 0.2)
    add = box(XB0, XB1, *MULL_Y, TB, ZD0 + 0.1)                                                          # mullion
    add += box(XB0, XB1, MULL_Y[1] - 0.1, WIN_USB_Y[1] + 0.1, WIN_USB_Z[1], ZD0 + 0.1)                   # lintel over the USB opening
    add += box(XB0, XB1, MULL_Y[1] - 0.1, WIN_USB_Y[1] + 0.1, TB, WIN_USB_Z[0])                          # sill under it
    add += box(REAR_RIB[0] - 0.1, REAR_RIB[1] + 0.1, *REAR_RIB[2:4], REAR_RIB[4], REAR_RIB[5] + 0.1)
    add += box(*SPLICE[:4], SPLICE[4], SPLICE[5] + 0.1)
    add += box(P.XP + 26.0 - 0.1, XB0 - 2.0 + 0.1, 33.9, OPEN_PY[0], ZD0, ZD1)                           # deck closed over the new rib
    add += box(*KERB[:4], KERB[4] - 0.1, KERB[5])
    return t + add


TOWER3 = make_tower_v3()
FIXED_OLD = GE.NB_FIXED
FIXED = union([P.ROOM_STAND, P.WALL_STAND, TOWER3, P.TIES, P.MOTOR, P.RODS, P.COLLARS, P.ROLLERS] + list(P.SWITCHES.values()))

# ---------------- rack v3 ----------------
FLOOR = (TB, TB + 1.2)
RK_X = (87.5, 128.5)
RK_Y = (BY0 - 2.2, BY1 + 2.0)                    # -71.1 to 33.1: 104.2 wide in the 107.5 opening
AP = (AXT - PCB_T - STAND - 1.6, AXT - PCB_T - STAND)        # plate behind board A, 89.4 to 91.0
BP = (BXT - PCB_T - STAND - 1.6, BXT - PCB_T - STAND)        # plate behind board B, 105.6 to 107.2
SHELF_Z = (AZ0 + PCB_W + 0.1, AZ0 + PCB_W + 1.3)             # step between the two plates, 37.5 to 38.7, 0.3 under the motor
RK_TOP = BZ0 + PCB_W + 0.2                                    # 78.2, 0.8 under the deck
SLOT_24, SLOT_MOT = (-62.0, -46.0), (-24.0, -8.0)             # slots in the step: 24 V leads of board A, motor lead of board A
WOOD = ((122.0, -12.0), (122.0, 12.0))                        # wood screws into the shelf, driven from above through the centre deck opening
RIBS_Y = ((-66.0, -64.4), (21.6, 23.2))                       # ribs behind the upper plate, to z 66


def make_rack():
    m = box(*RK_X, *RK_Y, *FLOOR)
    m += box(*AP, *RK_Y, TB, SHELF_Z[1])
    m += box(AP[0], BP[1], *RK_Y, *SHELF_Z)
    m += box(*BP, *RK_Y, SHELF_Z[0], RK_TOP)
    m += box(AP[0], BP[1], RK_Y[0], RK_Y[0] + 1.6, TB, RK_TOP)                                         # end wall at -y, full height
    m += box(AP[0], 104.0, RK_Y[1] - 1.4, RK_Y[1], TB, SHELF_Z[1])                                     # end wall at +y, low: the USB plugs pass in front of it
    for a, b in RIBS_Y: m += prism([(97.6, SHELF_Z[1] - 0.1), (BP[0] + 0.1, SHELF_Z[1] - 0.1), (BP[0] + 0.1, 66.0), (103.6, 66.0)], a, b)
    for a in (-40.0, 0.0): m += prism([(RK_X[0], FLOOR[1] - 0.1), (AP[0] + 0.1, FLOOR[1] - 0.1), (AP[0] + 0.1, 5.0)], a, a + 1.6)
    cut = Manifold()
    for bd, x0 in ((BA, AP[1]), (BB, BP[1])):
        for u, v in bd.holes():
            s, c = GE.b_standoff(u, v, bd, x0); m += s; cut += c
    for a, b in (SLOT_24, SLOT_MOT): cut += box(AP[1] + 2.0, BP[0] - 0.2, a, b, SHELF_Z[0] - 1, SHELF_Z[1] + 1)
    for x, y in GE.EARS_UNDER: cut += rod_z(6.9, x, y, TB - 1, TB + 5.6)
    cut += box(RK_X[0] - 1, RK_X[1] + 1, RK_Y[0] - 1, -67.4, TB - 1, 1.8)                                 # the -y edge passes over the tower screw ears on the way in                               # over the tower and stand screw ears
    for x, y in WOOD: cut += rod_z(1.9, x, y, TB - 1, 0) + Manifold.cylinder(1.3, 1.9, 3.5, 24).translate((x, y, FLOOR[1] - 1.2))
    for y in (-60.0, -30.0, 0.0, 25.0): cut += box(124.5, 126.5, y - 3.0, y + 3.0, TB - 1, FLOOR[1] + 1)   # cable tie slots at the front edge
    for y, z0 in ((-50.0, 46.0), (-25.0, 46.0), (5.0, 46.0)): cut += box(BP[0] - 1, BP[1] + 1, y - 9.0, y + 9.0, z0, z0 + 22.0)   # air and weight windows behind board B (not at the stand-offs)
    return m - cut


RACK = make_rack()
# ---------------- on the deck: v1 tray trimmed for the kerb ----------------
TRAY = GE.TRAY - box(KERB[0] - 0.3, 140.0, KERB[2] - 1.0, KERB[3] + 0.3, ZD1 - 1, 130.0)
PEG, PEG_SET = GE.PEG, GE.PEG_SET
FAN1, SOCKS = GE.FAN1, GE.SOCKS
STRIP_ENV = box(GE.STRIP[0], KERB[0] - 0.3, *GE.STRIP[2:])
# ---------------- STOP button pod (on the wall beside the wall lift, at pick-up height) ----------------
# 22 mm latching mushroom button, 2 NC contacts (LA38, buy list). One piece, open underneath: the contact blocks and the screws are reached from below.
XWALL = -float(P.XT_WALL)                        # wall face, -193
POD_Y, POD_Z = 135.0, -1400.0                    # +y side of the lift, 64 beyond the gondola side. z: 1.1 m above the floor with the rail top at 2.5 m (EST)
POD_IN, POD_DEPTH, POD_T, POD_BACK = 44.0, 55.0, 2.4, 3.0      # inside 44 x 44, 55 deep behind the face (LA38 with one row of blocks is about 43 to 50, EST)
POD_HOLE = 22.3
def make_pod():
    hw = POD_IN / 2 + POD_T; x0 = XWALL; xf = x0 + POD_BACK + POD_DEPTH; zt = POD_Z + POD_IN / 2 + POD_T; zb = POD_Z - POD_IN / 2 - POD_T
    m = box(x0, x0 + POD_BACK, POD_Y - hw, POD_Y + hw, zb - 14.0, zt + 14.0)                       # back plate with a screw ear above and below
    m += box(x0, xf + POD_T, POD_Y - hw, POD_Y - hw + POD_T, zb, zt) + box(x0, xf + POD_T, POD_Y + hw - POD_T, POD_Y + hw, zb, zt)      # two side walls
    m += box(x0, xf + POD_T, POD_Y - hw, POD_Y + hw, zt - POD_T, zt)                               # top wall. No bottom wall
    m += box(xf, xf + POD_T, POD_Y - hw, POD_Y + hw, zb, zt)                                       # front face
    cut = rod_x(POD_HOLE / 2, POD_Y, POD_Z - 1.2, xf - 1, xf + POD_T + 1)                          # button hole, in the middle of the inside height
    for s in (1, -1): cut += rod_x(2.25, POD_Y, POD_Z + s * (POD_IN / 2 + POD_T + 7.0) - (0 if s > 0 else 0), x0 - 1, x0 + POD_BACK + 1)
    cut += box(x0 + POD_BACK, x0 + POD_BACK + 6.0, POD_Y - 3.0, POD_Y + 3.0, zt - POD_T - 1, zt + 1)   # cable way in at the top, against the wall
    return m - cut
POD = make_pod()
_pf = XWALL + POD_BACK + POD_DEPTH + POD_T
BUTTON = rod_x(14.5, POD_Y, POD_Z - 1.2, _pf, _pf + 12.0) + rod_x(20.0, POD_Y, POD_Z - 1.2, _pf + 12.0, _pf + 30.0) + rod_x(11.0, POD_Y, POD_Z - 1.2, _pf - 45.0, _pf)     # LA38 outline, EST
_gb = MV.GONDOLA.bounding_box()
GONDOLA_PATH = box(_gb[0], _gb[3], _gb[1], _gb[4], -1500.0, _gb[5])                                # the gondola over its whole travel down the wall
PRINTED = dict(tower_v3=TOWER3, rack_v3=RACK, deck_tray_v3=TRAY, deck_peg=PEG, stop_pod=POD)
POSE = dict(tower_v3=P.ONBACK, rack_v3=lambda m: m, deck_tray_v3=lambda m: m.rotate((0, 0, 90)), deck_peg=lambda m: m.rotate((180, 0, 0)), stop_pod=lambda m: m.rotate((90, 0, 0)))
NAMES = dict(tower_v3="Room tower v3 with the tall window (replaces the bench set room tower)", rack_v3="Rack v3 for both boards (inside the room tower)",
             deck_tray_v3="Deck tray v3 (v1 tray, room edge trimmed 1.9)", deck_peg="Peg for the deck tray", stop_pod="STOP button pod (on the wall beside the lift)")
HOW = dict(tower_v3="on its back, as the bench set tower", rack_v3="floor down", deck_tray_v3="flat, underside down", deck_peg="head down", stop_pod="on one side wall, the open side to the right; the other side wall is a 55 bridge")
QTY = dict(tower_v3=1, rack_v3=1, deck_tray_v3=1, deck_peg=2, stop_pod=1)
ALL_NEW = union([RACK, TRAY, PEG_SET, ENV_A, ENV_B, FAN1, STRIP_ENV] + list(SOCKS))

# ---------------- service points (as v2: 17 per board) ----------------
SERVICE = [("IN/LED connector %d" % (i + 1), (u, 3.55, 7.4)) for i, u in enumerate((9.75, 18.85, 28.25, 37.65, 49.55, 58.95, 69.35, 81.25))] + \
          [("%s connector" % n, (u, 35.75, 7.4)) for n, u in (("SERIAL", 24.0), ("STOP", 38.3), ("MOTOR", 47.0), ("MOTOR SW", 62.5), ("FAN", 71.8))] + \
          [("24 V screw 1", (82.46, 33.5, 10.0)), ("24 V screw 2", (87.54, 33.5, 10.0)), ("driver trim pot", (61.0, 21.5, 12.5))]
JNAME = dict(zip([s[0] for s in SERVICE], ["J21 IN1", "J22 IN2", "J23 IN3", "J24 IN4", "J25 IN5", "J26 IN6", "J8 LED1", "J9 LED2", "J5 SERIAL", "J6 STOP", "J3 MOTOR", "J2 MOTOR SW", "J7 FAN", "J1 24 V +", "J1 24 V -", "TMC2209 trim pot"]))
USB = (-0.3, 20.0, 12.7)
def _d(plan, rise): p, r = math.radians(plan), math.radians(rise); return (math.cos(r) * math.cos(p), -math.cos(r) * math.sin(p), math.sin(r))
DIRS = [_d(p, r) for p in (0, 25, -25) for r in (0, 15, 30)]          # toward the room: level or rising to 30 degrees, square or 25 degrees to one side


def needle(a, b, rad=0.15):
    a = np.asarray(a, float); b = np.asarray(b, float); d = b - a; L = float(np.linalg.norm(d))
    th = math.degrees(math.acos(max(-1.0, min(1.0, d[2] / L)))); ph = math.degrees(math.atan2(d[1], d[0]))
    return Manifold.cylinder(L, rad, rad, 6).rotate((0, th, 0)).rotate((0, 0, ph)).translate(tuple(a))
def clear(a, b, obst): return float((needle(a, b) ^ obst).volume()) < 1e-6


def reach(bd, obst, far=260.0):
    """{service point: True if a straight line to the room side is clear}. USB-C: a straight plug (35) goes in along the board and its lead then has a clear line to the room"""
    out = {}
    for nm, (u, v, h) in SERVICE:
        p = np.array(bd.pt(u, v, h + 0.4)); out[JNAME[nm]] = any(clear(p, p + far * np.array(d), obst) for d in DIRS)
    m = np.array(bd.pt(*USB)); o = np.array((0.0, 1.0, 0.0))
    out["USB-C"] = clear(m + 0.5 * o, m + 35.0 * o, obst) and any(clear(m + 20.0 * o, m + 20.0 * o + far * np.array(d), obst) for d in DIRS)
    return out


# ---------------- section properties of the tower ----------------
def _ring(p):
    x, y = p[:, 0], p[:, 1]; x1, y1 = np.roll(x, -1), np.roll(y, -1); c = x * y1 - x1 * y
    return c.sum() / 2, ((x + x1) * c).sum() / 6, ((y + y1) * c).sum() / 6, ((x * x + x * x1 + x1 * x1) * c).sum() / 12, ((y * y + y * y1 + y1 * y1) * c).sum() / 12


def section(m, z):
    """area, centroid and second moments about the centroid of the horizontal cut of m at z: (A, xc, yc, I for a push along x, I for a push along y)"""
    rs = [_ring(np.asarray(p, float)) for p in m.slice(z).to_polygons()]
    if not rs: return 0.0, 0.0, 0.0, 0.0, 0.0
    A = sum(r[0] for r in rs); xc = sum(r[1] for r in rs) / A; yc = sum(r[2] for r in rs) / A
    return A, xc, yc, sum(r[3] for r in rs) - A * xc * xc, sum(r[4] for r in rs) - A * yc * yc


E_EFF = P.E_PLA * P.STIFF                        # 2125 MPa: PLA 2500 x 0.85 for 4 walls and 30 % infill (layout P3 figures, EST)
ZS = np.arange(TB + 0.5, ZD0, 1.0)
def cantilever(m, zf, halves=False):
    """tip deflection per newton at height zf of the tower taken as a cantilever from the shelf, for a push along x and along y.
    halves=True: the -y and +y halves bend on their own (no help from a back wall joining them), for the push along y"""
    dx = dy = 0.0; ix, iy = [], []
    for z in ZS:
        A, xc, yc, Ix, Iy = section(m, float(z))
        if halves:
            Iy = sum(section(m ^ box(-400, 400, a, b, -400, 400), float(z))[4] for a, b in ((-400, 0), (0, 400)))
        ix.append(Ix); iy.append(Iy); dx += (zf - z) ** 2 / (E_EFF * Ix); dy += (zf - z) ** 2 / (E_EFF * Iy)
    return dx, dy, ix, iy


if __name__ == "__main__":
    ov = lambda a, b: float((a ^ b).volume())
    for k, m in PRINTED.items():
        b = POSE[k](m).bounding_box(); print("%-13s %.1f x %.1f x %.1f  %.1f cm3  pieces %d" % (k, b[3] - b[0], b[4] - b[1], b[5] - b[2], m.volume() / 1000, len(m.decompose())))
    print("tower old %.1f cm3, new %.1f cm3" % (P.TOWER.volume() / 1000, TOWER3.volume() / 1000))
    print("rack/fixed", round(ov(RACK, FIXED), 2), "rack/moving", round(ov(RACK, MOVING), 2), "rack/envA", round(ov(RACK, ENV_A), 2), "rack/envB", round(ov(RACK, ENV_B), 2), "envA/envB", round(ov(ENV_A, ENV_B), 2),
          "boards/fixed", round(ov(ENV_A + ENV_B, FIXED), 2), "plugs/fixed+rack", round(ov(PLUG_A + PLUG_B, FIXED + RACK), 2), "tray/fixed", round(ov(TRAY + PEG_SET, FIXED), 2), "tower3/moving", round(ov(TOWER3, MOVING), 2),
          "tower3/others", round(ov(TOWER3, union([P.ROOM_STAND, P.MOTOR, P.RODS, P.TIES, P.ROLLERS, P.COLLARS])), 2), "old tower/others", round(ov(P.TOWER, union([P.ROOM_STAND, P.MOTOR, P.RODS, P.TIES, P.ROLLERS, P.COLLARS])), 2))
    for bd, other in ((BA, ENV_B), (BB, ENV_A)):
        r = reach(bd, FIXED + MOVING + RACK + other); print(bd.name, sum(r.values()), "of", len(r), [k for k, v in r.items() if not v])
    path = [(float(d), 0.0, 0.0) for d in np.arange(60.0, -0.01, -2.0)]
    print("rack goes straight in:", max(ov(RACK.translate(p), FIXED + MOVING) for p in path))
