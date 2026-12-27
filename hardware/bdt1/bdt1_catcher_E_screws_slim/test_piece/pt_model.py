"""BDT-1 catcher E, slim tray with M5 screw pegs: small bench TEST PIECE. DRAFT, nothing printed or tested.
Part A, peg base: a short piece of the real strap (same section, nut pockets, 5.3 holes, 66 centres) on two side walls that stand on a table.
Part B, floor strip: the draft gondola floor cut from the draft tub solid itself (seat, two 14 holes, finger slot, lip, 2 deg ledge, front
edge), with a short piece of the tray entry ramp in front. It is lowered by hand over two guide tongues of part A until it sits on the wall tops.
Frame: that of ../es_model.py. x from the hanger face toward the room, y along the can, z up from the seat, cart ON ITS BOTTOM STOP when
part B sits on part A. u = height of part B above that position.
Reads ../es_model.py (read only). Writes nothing. Run: py -B pt_model.py"""
import sys, os, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
ES = os.path.dirname(HERE)
sys.path.insert(0, ES)
import numpy as np
import es_model as E                       # read only
from manifold3d import Manifold, CrossSection
G = E.G
box, ext_y, ext_z, rod_y, rod_z, P = E.box, E.ext_y, E.ext_z, E.rod_y, E.rod_z, E.P
R, XC, ZC, LCAN = E.R, E.XC, E.ZC, E.LCAN

# ------------------------------------------------------------------ test piece dimensions (all DRAFT)
LEG_ROOM = 14.0                              # strap underside above the table: room for the screw heads
TABLE = E.ZBED - LEG_ROOM                    # -58
YS = 40.5                                    # strap half length (real strap: 79 to each arm)
HYB = 67.5                                   # floor strip half width (real gondola 71.5). Can 61.5
X_BED = E.STRAP_X[0]                         # 22: part A prints with this face on the bed
YW0, YW1, T_FL = 64.4, 65.6, 3.2             # side wall web 1.2 thick; flanges 3.2 wide at top and bottom
X_W1 = 86.0                                  # side walls reach from x 22 to 86
SH = -4.0                                    # wall top = stop shoulder: part B rests here when the cart is on its bottom stop
TG_Y = (YW1, 67.6); TG_X = (X_BED, 29.0); TG_Z = 20.0; TG_FULL = 15.0     # guide tongue on each wall; lead-in tip above TG_FULL
STRUT_Z = (-40.0, -37.0); STRUT_X1 = 28.0
PLAY = 0.3                                   # play of the notch on the tongue, each side
X_B0 = 24.9                                  # floor strip starts here
RIB_X = (24.9, 26.5)                         # back stop rib; the can touches its top room-side corner
RIB_Z = ZC - math.sqrt(R * R - (XC - RIB_X[1]) ** 2)       # 2.9: corner height that puts the can centre at XC, as the hanger wall does in the gondola
RAMP_X1 = 86.0                               # tray entry ramp shown from 80 to 86
T_LINK = 1.2
FIN_Z = 16.0; FIN_D = 3.0                    # end stop fins on the ledge
HEAD_CAP = 5.0                               # socket cap head height used for the table clearance (taller than the 3.5 EST of es_model)


def union(ms):
    m = Manifold()
    for a in ms: m += a
    return m


# ------------------------------------------------------------------ part A, peg base
STRAP_SEC = [(E.STRAP_X[0], E.ZBED), (E.STRAP_X[1] - (E.STRAP_T - E.T_WEB), E.ZBED), (E.STRAP_X[1], E.XM_TOP - E.T_WEB), (E.STRAP_X[1], E.XM_TOP), (E.STRAP_X[0], E.XM_TOP)]   # text of es_model.catcher()
WINDOWS = [[(31.0, -53.5), (31.0, -8.5), (58.0, -8.5), (80.5, -31.0), (58.0, -53.5)]]   # (x, z); pointed toward +x, which is up on the printer


def part_a():
    m = ext_y(P(STRAP_SEC), -YS, YS)
    hexp = P([(E.NUT_AF / math.sqrt(3) * math.cos(math.radians(a)), E.NUT_AF / math.sqrt(3) * math.sin(math.radians(a))) for a in range(0, 360, 60)])
    web = P([(X_BED, TABLE), (X_W1, TABLE), (X_W1, SH), (X_BED, SH)])
    for w in WINDOWS: web = web - P(w)
    for sg in (1, -1):
        s = lambda a, b: sorted((sg * a, sg * b))
        m += ext_y(web, *s(YW0, YW1))                                                          # side wall
        m += box(X_BED, X_W1, *s(YW1 - T_FL, YW1), SH - 2.5, SH)                               # top flange: the stop shoulder
        m += box(X_BED, X_W1, *s(YW1 - T_FL, YW1), TABLE, TABLE + 2.5)                         # foot flange
        m += box(X_BED, STRUT_X1, *s(YS - 0.01, YW0 + 0.01), *STRUT_Z)                             # strut from the strap end to the wall
        m += box(TG_X[0], TG_X[1], *s(TG_Y[0] - 0.01, TG_Y[1]), SH - 14.0, TG_FULL)             # guide tongue, full section up to TG_FULL
        m += G.ext_x(E.cs([(sg * (TG_Y[0] - 0.01), TG_FULL - 0.01), (sg * TG_Y[1], TG_FULL - 0.01), (sg * TG_Y[1], TG_Z), (sg * (TG_Y[1] - 1.0), TG_Z)]), TG_X[0], TG_X[1] - 2.0)   # lead-in tip: thinner and shorter
        y = sg * E.YP
        m -= rod_z(E.PEG_HOLE_R, E.XP, y, E.ZBED - 1, E.XM_TOP + 1) + ext_z(hexp, E.ZBED - 0.01, E.ZBED + E.NUT_H).translate((E.XP, y, 0))   # text of es_model.catcher()
    return m


def hardware(p=None, head=E.HEAD_H):
    """two M5 x 60 screws, captive nuts, jam nuts and dome nuts with the dome top p above the seat. Text of es_model.catcher()."""
    p = E.SET if p is None else p; h = Manifold(); L = E.screw_len()["chosen"]; tip = p - (E.DOME_H - E.DOME_GRIP)
    for y in (E.YP, -E.YP):
        h += rod_z(2.5, E.XP, y, tip - L, tip) + rod_z(4.25, E.XP, y, tip - L - head, tip - L)
        h += rod_z(4.6, E.XP, y, E.XM_TOP, E.XM_TOP + E.JAM_H) + rod_z(4.0, E.XP, y, E.ZBED + 0.1, E.ZBED + E.NUT_H - 0.1)
        dome = [(0.0, p - E.DOME_H), (4.6, p - E.DOME_H), (4.6, p - E.RP)] + [(E.RP * math.cos(t), p - E.RP + E.RP * math.sin(t)) for t in np.linspace(0, math.pi / 2, 10)[:-1]] + [(0.0, p)]
        h += Manifold.revolve(CrossSection([dome]), 48).translate((E.XP, y, 0))
    return h


# ------------------------------------------------------------------ part B, floor strip
FLOOR_BOX = (X_B0, E.X1 + 0.5, -HYB, HYB, SH, 12.0)       # the piece of the draft tub that is kept


def ramp_sec():
    top, low = E.cradle_prof(); zt = lambda x: float(np.interp(x, [q[0] for q in top], [q[1] for q in top])); zl = lambda x: float(np.interp(x, [q[0] for q in low], [q[1] for q in low]))
    return [(E.TRAY_X0, zt(E.TRAY_X0)), (RAMP_X1, zt(RAMP_X1)), (RAMP_X1, zl(RAMP_X1)), (E.TRAY_X0, zl(E.TRAY_X0))], zl


def part_b():
    m = E.TUB_E ^ box(*FLOOR_BOX)                                                               # the draft floor itself: seat, holes, finger slot, lip, ledge, front edge
    rs, zl = ramp_sec(); x0 = E.TRAY_X0
    prof = [P([(RIB_X[0], SH), (RIB_X[1], SH), (RIB_X[1], RIB_Z), (RIB_X[0], RIB_Z)]),                                    # back stop rib, its foot is the rear land
            P([(74.0, SH), (x0 + T_LINK, SH), (x0 + T_LINK, SH + T_LINK), (74.0, SH + T_LINK)]),              # link under the 3 gap (test piece only)
            P([(x0, SH), (x0 + T_LINK, SH), (x0 + T_LINK, zl(x0 + T_LINK) + 0.01), (x0, zl(x0) + 0.01)]),                 # riser to the ramp
            P(rs),                                                                                                       # tray entry ramp, 80 to 90
            P([(RAMP_X1 - 1.2, SH), (RAMP_X1, SH), (RAMP_X1, zl(RAMP_X1) + 0.01), (RAMP_X1 - 1.2, zl(RAMP_X1 - 1.2) + 0.01)])]   # front land under the ramp end
    for c in prof: m += ext_y(c, -HYB, HYB)
    for sg in (1, -1):
        ya = sg * (HYB - FIN_D); ye = sg * HYB
        m += ext_z(P([(67.0, ya), (67.0 + FIN_D, ye), (67.0 - FIN_D, ye)]), 2.5, FIN_Z)                                   # end stop fin on the ledge, knife edge toward the can
        m += ext_z(P([(X_B0 + 0.01, sg * 58.0), (19.0, sg * (58.0 + X_B0 - 19.0)), (19.0, ye), (X_B0 + 0.01, ye)]), SH, RIB_Z)            # tail behind the tongue
        a, b = sorted((sg * (TG_Y[0] - PLAY), sg * (HYB + 1.0)))
        m -= box(TG_X[0] - PLAY, TG_X[1] + PLAY, a, b, SH - 1.0, 13.0)                                                    # notch that slides on the tongue
    return m


PART_A, PART_B = part_a(), part_b()
def can_at(x, z): return rod_y(R, float(x), float(z), -LCAN / 2, LCAN / 2)
def gap(a, b, lim=40.0): return float(min(a.min_gap(b, lim), lim))
def vol(a, b): return float((a ^ b).volume())


if __name__ == "__main__":
    for n, m in (("A", PART_A), ("B", PART_B)):
        print(n, "pieces", len(m.decompose()), "cm3", round(m.volume() / 1000, 2), "bbox", [round(v, 2) for v in m.bounding_box()])
    print("rib corner z", round(RIB_Z, 3), "table", TABLE)
