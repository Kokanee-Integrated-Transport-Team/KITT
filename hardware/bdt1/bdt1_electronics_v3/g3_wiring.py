"""Wiring plan v3: every lead above the shelf. No hole in the shelf, nothing under it, nothing to the cover.
Each lead is a tube of its cable size along its route so it can be checked against frame, moving parts, train and can, gondola and cover.

Crossing of the track (recommended route "bars"): on top of and hung under the two printed tie bars, 86 to 117 above the rail.
  +y bar  SENSOR WAY   top: wall cable of board A.  under: gondola sensor cable, lamps, STOP (two pairs), TRAIN OK
  -y bar  POWER WAY    top: 24 V in.               under: gondola motor cable
Slot at each bar: 3.4 wide (bar width; carriages pass 0.6 inside, the cover rule ends 0.25 outside). Top slot 5 high, under slot 16.8 high.
Lengths are route length plus slack (EST). Device places outside the unloader model are EST.   Run:  py -B g3_wiring.py
"""
import sys, math
sys.dont_write_bytecode = True
import numpy as np
import g3_model as G
from g3_model import GE, P, MV, Manifold, box, union, TB, BA, BB

TIE_Y = (P.TIE_Y[0] + P.TIE_Y[1]) / 2          # 110.3
TIE_TOP, TIE_BOT = P.TIE_Z[1], P.TIE_Z[0]       # 113, 100.5
SLOT_W = P.TIE_Y[1] - P.TIE_Y[0]                # 3.4
CAN_TOP = 80.2
UNDER_FLOOR = CAN_TOP + 3.5                      # lowest a cable may hang over the track
XWALL = -float(P.XT_WALL)


def rod(a, b, r):
    a = np.asarray(a, float); b = np.asarray(b, float); d = b - a; L = float(np.linalg.norm(d))
    if L < 1e-6: return Manifold()
    th = math.degrees(math.acos(max(-1.0, min(1.0, d[2] / L)))); ph = math.degrees(math.atan2(d[1], d[0]))
    return Manifold.cylinder(L, r, r, 10).rotate((0, th, 0)).rotate((0, 0, ph)).translate(tuple(a))
def tube(pts, r): return union([rod(pts[i], pts[i + 1], r) for i in range(len(pts) - 1)] + [Manifold.sphere(r, 10).translate(tuple(p)) for p in pts])
def plen(pts): return float(sum(np.linalg.norm(np.subtract(pts[i + 1], pts[i])) for i in range(len(pts) - 1)))

# ---------------- lanes along the boards (harness runs in front of the connectors, tied to the rack) ----------------
LX_B, LX_A = G.BXT + 13.0, G.AXT + 13.0          # 124.8 and 108.6
Z_BT, Z_BB = G.BZ0 + 39.2, G.BZ0 + 0.2           # board B: top lane 77.2 (under the deck), bottom lane 38.2
Z_AT, Z_AB = G.AZ0 + 38.4, G.AZ0 + 1.6           # board A: top lane 35.8 (under the step), bottom lane -1.0
def y_of(u): return GE.BY1 - u
def from_conn(bd, u, v, lx, lz): return [bd.pt(u, v, 9.0), (lx, y_of(u), lz)]

# ---------------- ways out of the tower ----------------
YE_P, YE_N = 36.5, -75.3                         # where the lanes end: beyond the USB end, and in the gap at the -y end of the rack
XR = 118.0                                       # riser inside the tower, between the two USB plug spaces
def bay_py(z): return [(XR, 46.0, z), (XR, 76.0, z)]
def win_py(z): return [(XR, 100.5, z)]            # through the +y side window of the tower (x 98 to 126, z 0 to 30)
def win_ny(z): return [(XR, -100.5, z)]
XUP = 128.5                                      # riser outside the tower side wall, to the bar end
def up_py(zc, s=1): return [(XUP, s * 101.5, 31.0), (XUP, s * 104.0, 74.0), (XUP, s * TIE_Y, 77.0), (XUP - 3.0, s * TIE_Y, zc)]
XB_END = -58.0                                   # wall end of the run under a bar: 4 in front of the wall post
JS = (-90.0, 101.0, 70.0)                        # SENSOR JUNCTION on the +y ski tower chassis (wall side, outside the cover)
JM = (-90.0, -101.0, 70.0)                       # POWER JUNCTION on the -y ski tower chassis
def under_bar(zc, s=1): return up_py(zc, s) + [(XB_END, s * TIE_Y, zc), (XB_END, s * TIE_Y, 80.0), (XB_END - 2.0, s * 101.0, 62.0), (-80.0, s * 101.0, 62.0), (JS[0], s * 101.0, JS[2])]
ZTOP = TIE_TOP + 1.9
POST = (-76.5, 107.5)                            # wall side face of a wall post
def over_bar(s=1): return up_py(ZTOP, s) + [(-66.0, s * TIE_Y, ZTOP), (POST[0], s * POST[1], ZTOP)]
# under-bar places, +y bar (sensor way): name, radius, centre height
STACK_PY = [("gondola sensors", 1.7, 98.7), ("lamps", 1.4, 95.5), ("STOP x 2", 1.5, 92.5), ("TRAIN OK", 1.3, 89.6)]
STACK_NY = [("gondola motor", 1.7, 98.7)]
ZS1, ZS2, ZS3, ZS4 = [s[2] for s in STACK_PY]
# ---------------- top of the deck (v1 tray) ----------------
WHA, WHB = (123.0, 18.0), (123.0, -18.0)         # wire holes of the deck tray over the centre deck opening
TRZ = GE.TR_Z[1]                                 # 85
STRIP = (112.0, GE.STRIP[3] + 2.5, GE.STRIP[4] + 8.0)
STRIP_TO_WHB = [STRIP, (121.9, -34.0, TRZ + 2.4), (121.9, -24.0, TRZ + 2.4), (WHB[0], WHB[1], TRZ + 2.6), (WHB[0], WHB[1], Z_BT)]
FAN_P = (GE.FAN_C[0] + 16.0, GE.FAN_C[1] - 21.6, TRZ + 1.4)
MOTOR_A = (101.4, 0.0, 50.0)                     # lead entry of the unloader motor (EST: on its room face)

L = []
def lead(i, bd, conn, dev, cable, r, grp, pts, slack, cross="none", way="", note=""):
    L.append(dict(id=i, board=bd, conn=conn, device=dev, cable=cable, r=r, grp=grp, pts=[tuple(map(float, p)) for p in pts], slack=slack, cross=cross, way=way, note=note))

A_bot_py = lambda u: from_conn(BA, u, 3.55, LX_A, Z_AB) + [(LX_A, YE_P, Z_AB)] + bay_py(8.0) + win_py(8.0)
A_top_py = lambda u: from_conn(BA, u, 35.75, LX_A, Z_AT) + [(LX_A, YE_P, Z_AT)] + bay_py(26.0) + win_py(26.0)
B_bot_py = lambda u: from_conn(BB, u, 3.55, LX_B, Z_BB) + [(LX_B, YE_P, Z_BB), (XR, 46.0, 30.0), (XR, 76.0, 20.0)] + win_py(20.0)
B_top_ny = lambda u: from_conn(BB, u, 35.75, LX_B, Z_BT) + [(LX_B, YE_N, Z_BT), (XR, YE_N, 30.0), (XR, -78.0, 20.0)] + win_ny(20.0)

# ---- board A (unloader), lower board
lead("A1", "A", "J1 24 V", "terminal strip on the deck tray", "2 x 20 AWG red and black, laid side by side past the deck edge", 1.0, "24V",
     [BA.pt(85.0, 37.5, 5.0), (BA.xt + 5.0, y_of(85.0), 46.0), (103.8, -40.0, 60.0), (103.8, -18.0, 72.0), (103.8, -18.0, 86.5), (103.8, -30.0, 88.0), STRIP], 50, note="up through the slot in the rack step, behind board B, up through the open centre deck opening")
lead("A2", "A", "J3 MOTOR", "unloader motor (NEMA 17, under the deck)", "4 x 22 AWG, each phase pair twisted; the four wires side by side where they pass the step", 1.3, "motor",
     [BA.pt(47.0, 35.75, 9.0), (104.0, -16.0, 34.6), (104.0, -16.0, 45.0), MOTOR_A], 50, note="up through the second slot in the rack step, 3 wide there")
lead("A3", "A", "J2 MOTOR SW", "link plug on the board", "2 x 22 AWG", 1.2, "motor", [BA.pt(62.5, 35.75, 9.0), BA.pt(62.5, 36.5, 13.0), BA.pt(56.0, 36.5, 13.0)], 0, note="a 30 long link")
lead("A4", "A", "J6 STOP", "STOP button outside the station", "in the 4 core 28 AWG STOP cable (own pair)", 1.5, "stop", A_top_py(38.3) + under_bar(ZS3), 60, cross="over", way="sensor way, under the +y bar")
lead("A5", "A", "J21 IN1", "HOME switch, room plate", "2 x 26 AWG twisted", 1.3, "switch", A_bot_py(9.75) + [(80.2, 101.5, 22.5), (80.0, 97.6, 22.5)], 60)
lead("A6", "A", "J22 IN2", "HOME switch, wall plate", "in the 6 core 28 AWG wall cable of board A", 1.7, "switch", A_bot_py(18.85) + over_bar() + [(POST[0], POST[1], 22.5), (POST[0], 104.4, 22.5)], 60, cross="over", way="sensor way, on top of the +y bar")
lead("A7", "A", "J23 IN3", "IN switch, room plate (optional)", "2 x 26 AWG twisted", 1.3, "switch", A_bot_py(28.25) + [(86.0, 104.5, 24.0), (70.0, 105.5, 33.0), (60.6, 104.5, 33.0), (60.4, 97.3, 33.0)], 60)
lead("A8", "A", "J25 IN5", "IN switch, wall plate (optional, needs JP3 changed)", "in the wall cable of board A", 1.7, "switch", A_bot_py(49.55) + over_bar() + [(POST[0], POST[1], 36.0), (POST[0] - 0.5, 104.6, 34.0)], 60, cross="over", way="sensor way, on top of the +y bar")
lead("A9", "A", "J24 IN4", "beam 1 receiver, post on the wall stand (optional)", "in the wall cable of board A (signal, 5 V, GND)", 1.7, "beam", A_bot_py(37.65) + over_bar() + [(POST[0], POST[1], 60.0), (POST[0], 101.0, 58.0), (-58.0, 101.0, 57.0), (-50.5, 104.2, 55.0)], 60, cross="over", way="sensor way, on top of the +y bar")
lead("A10", "A", "J8 pin 1 (5 V) and GND", "beam 1 emitter, post on the room stand (optional)", "2 x 26 AWG twisted", 1.3, "beam",
     from_conn(BA, 69.35, 3.55, LX_A, Z_AB) + [(LX_A, YE_N, Z_AB), (XR, YE_N, 8.0), (XR, -100.5, 8.0), (86.0, -104.5, 12.0), (56.0, -110.4, 10.0), (51.0, -110.4, 14.0), (51.0, -110.4, 53.0)], 60)
lead("A11", "A", "J9 LED2", "TRAIN OK signal (indicator only), outside the station", "3 x 28 AWG", 1.3, "led", A_bot_py(81.25) + under_bar(ZS4), 60, cross="over", way="sensor way, under the +y bar")
lead("A12", "A", "USB-C", "plugged in by hand from the room side", "any USB-C lead with a straight plug, through an isolator when 24 V is on", 0.0, "usb", [BA.pt(-0.3, 20.0, 12.7), BA.pt(-8.0, 20.0, 12.7)], 0, note="not left in place")
# ---- board B (gondola lift), upper board
lead("B1", "B", "J1 24 V", "terminal strip on the deck tray", "2 x 20 AWG red and black, twisted", 1.9, "24V", [BB.pt(85.0, 37.5, 5.0), (LX_B, y_of(85.0), 76.8), (LX_B, WHB[1], 76.8)] + STRIP_TO_WHB[::-1][1:], 50)
lead("B2", "B", "J3 MOTOR", "gondola lift motor, at the bottom of the C-beam", "4 x 24 AWG, two twisted pairs, 3.4 dia (EST), not screened over the track", 1.7, "motor", B_top_ny(47.0) + under_bar(STACK_NY[0][2], -1), 60, cross="over", way="power way, under the -y bar")
lead("B3", "B", "J21 IN1, J22 IN2", "gondola lift limit switches, top and bottom", "in the 6 core 28 AWG gondola sensor cable, 3.4 dia (EST)", 1.7, "switch", B_bot_py(14.0) + under_bar(ZS1), 60, cross="over", way="sensor way, under the +y bar")
lead("B4", "B", "J24 IN4, J26 IN6, 5 V", "gondola beam pairs: top stop and pick-up stop", "in the same gondola sensor cable", 1.7, "beam", B_bot_py(48.0) + under_bar(ZS1), 60, cross="over", way="sensor way, under the +y bar")
lead("B5", "B", "J8 LED1", "lamps on the ski tower heads (if fitted)", "3 x 26 AWG", 1.4, "led", B_bot_py(69.35) + under_bar(ZS2), 60, cross="over", way="sensor way, under the +y bar")
lead("B6", "B", "J6 STOP", "STOP button outside the station (own contact)", "in the 4 core STOP cable (own pair)", 1.5, "stop",
     [BB.pt(38.3, 35.75, 9.0), BB.pt(33.0, 31.0, 10.5), BB.pt(33.0, 8.0, 10.5), (LX_B, y_of(33.0), Z_BB), (LX_B, YE_P, Z_BB), (XR, 46.0, 30.0), (XR, 76.0, 20.0)] + win_py(20.0) + under_bar(ZS3), 60, cross="over", way="sensor way, under the +y bar")
lead("B7", "B", "J7 FAN", "40 mm fan on the deck tray", "the fan's own 2 x 26 AWG lead, twisted", 1.3, "fan",
     from_conn(BB, 71.8, 35.75, LX_B, Z_BT) + [(LX_B, WHA[1], Z_BT), (WHA[0], WHA[1], TRZ + 1.6), (127.5, 28.5, TRZ + 1.3), FAN_P], 40)
lead("B8", "B", "USB-C", "plugged in by hand from the room side", "any USB-C lead with a straight plug, through an isolator when 24 V is on", 0.0, "usb", [BB.pt(-0.3, 20.0, 12.7), BB.pt(-8.0, 20.0, 12.7)], 0, note="not left in place. The USB dock of the v1 tray is not needed")
lead("B9", "B", "J2 MOTOR SW", "link plug on the board", "2 x 22 AWG", 1.2, "motor", [BB.pt(62.5, 35.75, 9.0), BB.pt(62.5, 36.5, 13.0), BB.pt(56.0, 36.5, 13.0)], 0, note="a 30 long link")
# ---- supply
lead("P1", "-", "terminal strip", "24 V supply (place not decided)", "2 x 20 AWG thin wall, red and black, one above the other on the bar", 1.7, "24V",
     STRIP_TO_WHB + [(LX_B, YE_N, Z_BT), (XR, YE_N, 30.0), (XR, -78.0, 20.0)] + win_ny(20.0) + [(p[0], -p[1], p[2]) for p in over_bar()] + [(POST[0], -POST[1], JM[2] + 4.0), (JM[0], -101.0, JM[2] + 4.0)], 60, cross="over", way="power way, on top of the -y bar")

# ---- STOP button: from the sensor junction down the wall to the pod. One 4 core cable, one pair and one NC contact for each board
POD_IN = (G.XWALL + 6.0, G.POD_Y, G.POD_Z + G.POD_IN / 2 + G.POD_T + 2.0)
lead("S1", "A+B", "JS (pairs of A4 and B6)", "STOP button pod on the wall beside the lift, 1.1 m above the floor (EST)", "4 x 24 AWG in two twisted pairs, round, about 4.5 dia. Pair 1 = board A to contact 1, pair 2 = board B to contact 2", 2.2, "stop",
     [JS, (-150.0, 101.0, 66.0), (-186.0, 96.0, 40.0), (G.XWALL + 3.0, 78.0, 6.0), (G.XWALL + 3.0, 78.0, -1330.0), (G.XWALL + 6.0, G.POD_Y - 20.0, -1350.0), (G.XWALL + 6.0, G.POD_Y, -1356.0), POD_IN, (POD_IN[0], POD_IN[1], G.POD_Z + 10.0)], 150,
     note="down the wall in the gondola notch of the shelf (no new hole), 19 behind the gondola path, clipped to the wall every 300")

GROUPS = dict([("24V", ("24 V", (0.86, 0.10, 0.10))), ("motor", ("stepper motor phases", (0.95, 0.50, 0.05))), ("switch", ("switches", (0.10, 0.35, 0.85))), ("beam", ("light beams", (0.10, 0.62, 0.25))),
               ("stop", ("STOP loop", (0.55, 0.15, 0.70))), ("fan", ("fan", (0.05, 0.65, 0.75))), ("led", ("LED outputs", (0.80, 0.65, 0.05))), ("usb", ("USB", (0.35, 0.35, 0.35)))])
TIES = [("lanes", (LX_B, -30.0, Z_BB), "four harness lanes along the boards: cable ties through the slots in the rack floor and round the board stand-off screws"),
        ("bay +y", (XR, 46.0, 26.0), "tie round the mullion foot or a stick-on base on the shelf: all sensor way leads pass here, between the two USB plug spaces"),
        ("side +y", (XR, 100.5, 20.0), "tie round the edge of the tower side window, +y"), ("side -y", (XR, -100.5, 20.0), "tie round the edge of the tower side window, -y"),
        ("block +y", (XUP, TIE_Y, 77.0), "stick-on tie base under the +y rod block overhang (EST)"), ("block -y", (XUP, -TIE_Y, 77.0), "the same at -y"),
        ("bar +y", (20.0, TIE_Y, 100.0), "polyimide tape 6 wide, two turns round bar and cables at each of the 6 notch pairs. A cable tie does not fit (0.6 to the carriages). No carriage passes between x 16 and 24: a knot or a tie head can sit there"),
        ("bar -y", (20.0, -TIE_Y, 100.0), "the same at -y"),
        ("post +y", (POST[0], POST[1], 80.0), "two cable ties round the wall post"), ("post -y", (POST[0], -POST[1], 80.0), "the same at -y"),
        ("JS", JS, "sensor junction: 12 way terminal strip or JST plugs on the +y ski tower chassis. The thin cables end here; the lift's own screened cable starts here"),
        ("JM", JM, "power junction on the -y ski tower chassis: motor cable and 24 V"),
        ("pod", POD_IN, "STOP pod: 2 x wall screws through its ears. The cable enters by the notch at the top against the wall and goes to the two contact blocks from below"),
        ("WHA", (WHA[0], WHA[1], 84.0), "wire hole of the deck tray, +y: fan lead"), ("WHB", (WHB[0], WHB[1], 84.0), "wire hole of the deck tray, -y: 24 V")]

def length(l): return plen(l["pts"]) + l["slack"]
def tube_of(l): return tube(l["pts"], l["r"]) if l["r"] > 0 else Manifold()
OVER = [l["id"] for l in L if l["cross"] == "over"]
# cables that cross (a cable can hold several leads): name, leads, diameter, way, place
CROSS = [("wall cable of board A, 6 core 28 AWG", ["A6", "A8", "A9"], 3.4, "+y bar", "top"), ("gondola sensor cable, 6 core 28 AWG", ["B3", "B4"], 3.4, "+y bar", "under 1"), ("lamps, 3 x 26 AWG", ["B5"], 2.8, "+y bar", "under 2"),
         ("STOP, 4 core 28 AWG (two pairs)", ["A4", "B6"], 3.0, "+y bar", "under 3"), ("TRAIN OK, 3 x 28 AWG", ["A11"], 2.6, "+y bar", "under 4"),
         ("24 V in, 2 x 20 AWG thin wall", ["P1"], 3.4, "-y bar", "top"), ("gondola motor, 4 x 24 AWG", ["B2"], 3.4, "-y bar", "under 1")]

if __name__ == "__main__":
    vol = lambda a, b: float((a ^ b).volume())
    obs = dict(frame=G.FIXED, moving=G.MOVING, rack=G.RACK, tray=G.TRAY + G.PEG_SET, fan=G.FAN1, strip=G.STRIP_ENV, board_A=G.A_PARTS, board_B=G.B_PARTS, plug_A=G.PLUG_A, plug_B=G.PLUG_B, gondola=MV.GONDOLA, ski=MV.TOWERS,
               shelf=box(-400, 400, -400, 400, TB - 15, TB))
    for l in L:
        s = "%-4s %-10s %5.0f mm %-5s" % (l["id"], l["conn"][:10], length(l), l["cross"])
        if l["r"] > 0 and len(l["pts"]) > 2:
            pts = l["pts"][1:]
            for k in range(len(pts) - 1):
                seg = tube(pts[k:k + 2], l["r"]); hit = {n: round(vol(seg, o), 1) for n, o in obs.items() if vol(seg, o) > 0.05}
                if hit: s += "\n      seg %d %s -> %s: %s" % (k, tuple(round(v, 1) for v in pts[k]), tuple(round(v, 1) for v in pts[k + 1]), hit)
            s += "   gap to moving %.2f" % tube(pts, l["r"]).min_gap(G.MOVING, 20.0)
        print(s)
