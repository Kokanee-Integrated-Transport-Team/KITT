"""Everything at the hand-off in one frame, built from the other folders' models (read only, no cache written).
Frame: x from the track centre toward the room (wall face at x = -193 at the nominal placement), y along the track (0 = station and C-beam centre), z above the rail top.
The wall group (lift, gondola, brackets, ski towers) stays at -193; to move the station by (dx, dz) move the wall group by (-dx, -dz)."""
import sys, os, io, contextlib
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace(os.sep, "/"); DC = os.path.dirname(HERE)
for p in ("glacier_mountain_C", "sensor_on_cbeam_print", "gondola_cart_mount", "wall_lift_v2"): sys.path.insert(0, DC + "/" + p)
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import mc_common as R
    import cm_model as CM
    import wl2_model as W
    import cb_model as CB
from manifold3d import Manifold, CrossSection
MV, P = R.MV, R.P
LM = P.M; G = CM.G
XT, ZR = 193.0, 2400.0
ZRAIL = W.Z_RAIL_BOT - ZR                                       # C-beam bottom end above the track rail top: -1427
box = P.box; rod_y = P.A.rod_y
def union(ms):
    m = Manifold()
    for a in ms: m += a
    return m
gap = lambda a, b, lim=40.0: float(min(a.min_gap(b, lim), lim))
vol = lambda a, b: float((a ^ b).volume())

gl = lambda m: m.translate((55.1 - XT, 0, G.Z0_TOP - ZR))         # gondola local axes to this frame, parked at the top
wl = lambda m: m.translate((-XT, 0, ZRAIL))                       # lift axes to this frame
GON = {k: gl(m) for k, m in CM.GONDOLA.items()}; PAD = gl(G.PAD)
HANGER, CAP = gl(CM.HANGER), gl(CM.CAP)
CART = gl(CM.plate_solid(False)); WH, SP, WN = [gl(m) for m in CM.wheels()]; MAG = gl(CM.magnet(-1))
GONDOLA = union(GON.values())
CS, CN = W.catch_screw(W.S_PC_TOP); SWB, SWL = W.switch(W.S_SW_TOP, True)
_top = W.box(-1, 60, -60, 60, 1100, 1600)
LIFT = {k: wl(m) for k, m in dict(rail=W.rail() ^ _top, screw=W.lead_screw() ^ _top, top_mount=W.TOP, bearing_collar=(W.bearings() + W.collar() + W.shims()) ^ _top,
        catch_screw=CS + CN, top_switch=SWB + SWL, pads=W.pads() ^ _top).items()}
BRK = union([p["m"] for p in CB.station(CB.ZB_TOP)]).translate((-XT, 0, -ZR))
SKI = MV.TOWERS
FIXED = union([P.ROOM_STAND, P.WALL_STAND, P.TOWER, P.TIES, P.MOTOR, P.RODS, P.COLLARS, P.ROLLERS] + list(P.SWITCHES.values()))
r_at, w_at = P.r_at, P.w_at
CAN_L = 123.0
def can(x, z, y=0.0, yaw=0.0, r=33.05): return rod_y(r, 0, 0, -CAN_L / 2, CAN_L / 2).rotate((0, 0, yaw)).translate((x, y, z))

# ---------------- added part: guide wing, one each side, screwed to the wall post of the wall stand ----------------
WZ = (47.0, 58.0)                                                # over the wall plate cheeks (45) and under the pin bosses of the wall carriage (60)
WY0, WY1, WX0, WX1 = 71.0, 65.0, -39.0, -57.6                    # guide face: 71.0 off the centre at the track end, 65.0 at the land end
def wing_plan():
    return G.cs([(WX0, WY0), (WX0, WY0 + 2.2), (WX0 - 6.0, WY0 + 2.2), (-60.4, 74.0), (-60.4, 108.0), (-61.9, 108.0), (-61.9, 103.4), (-73.0, 103.4), (-73.0, 99.4), (-65.4, 99.4), (-65.4, 73.0),
                 (-60.4, 73.0), (WX1, 70.0), (WX1, WY1), (-54.0, WY1)])
def wing(s=1):
    m = wing_plan().extrude(WZ[1] - WZ[0]).translate((0, 0, WZ[0]))
    m -= rod_y(1.7, -69.2, sum(WZ) / 2, 98.0, 104.0)               # M3 screw into the wall post
    return m if s > 0 else m.mirror((0, 1, 0))
WINGS = wing(1) + wing(-1)


if __name__ == "__main__":
    w = wing(1); print("wing", w.volume(), w.bounding_box(), len(w.decompose()))
    print("ZRAIL", ZRAIL, "C-beam top end", ZRAIL + 1500)
    for t in (-2.0, 0.0, 11.0, 27.2, 29.5, 31.0): print(t, "wall set %.2f room set %.2f" % (gap(w, w_at(t)), gap(w, r_at(t))))
    print("fixed", gap(w, FIXED), vol(w, FIXED), "gondola", gap(w, GONDOLA), gap(w, GONDOLA.translate((0, 0, 6))), "ski", gap(w, SKI), "brk", gap(w, BRK))
    g2 = GONDOLA + GONDOLA.translate((0, 0, 6))
    print("gondola to unloader", {k: gap(g2, m) for k, m in dict(wall_stand=P.WALL_STAND, wall_home=w_at(0), wall_back=w_at(-2.0), fixed=FIXED).items()})
    print("brackets to unloader", gap(BRK, FIXED), gap(BRK, w_at(-2.0)), "ski", gap(SKI, FIXED), "ski to brk", gap(SKI, BRK), vol(SKI, BRK), "ski-gondola", gap(SKI, GONDOLA))
    print("ski foot", (SKI ^ box(-300, 0, 0, 200, -5, 5)).bounding_box())
    ws = P.WALL_STAND ^ box(-300, 300, -200, 200, -4.5, -1); print("wall stand foot", ws.bounding_box(), "in the 85 x 138.1 notch", (ws ^ box(-193, -54.9, -85, 85, -5, 0)).bounding_box(), "ears", [e for e in P.EARS if e[0] < 0])
    print("BRK bbox", BRK.bounding_box(), "GON bbox", GONDOLA.bounding_box())
    print("lift bbox", {k: [round(v, 1) for v in m.bounding_box()] for k, m in LIFT.items()})
