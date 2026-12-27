"""Checks for the bench stand: fit, clearance, tip-over. Writes check_bench_stand.json.  Run: py -B bs_check.py"""
import sys, json, math
sys.dont_write_bytecode = True
import bs_model as S
import cm_model as M
from bs_model import W, box, Manifold
R = dict(note="Nothing built or tested. Masses and stability are hand calculations on estimated masses.", checks=[], numbers={}); N = R["numbers"]
def chk(n, ok, d): R["checks"].append(dict(check=n, result="PASS" if ok else "FAIL", detail=d)); print(("PASS  " if ok else "FAIL  ") + n + ": " + d)
def to_rail(m, s): return m.translate([W.X_HANGER_FACE, 0, s - M.ZC])
r = lambda v, n=1: round(float(v), n)
stand = Manifold()
for m in S.WOOD.values(): stand += m
btn = sum(S.stop_button(), Manifold()); stand_all = stand + S.HOLDER + btn
G = M.G; can = G.can_at(); GV = M.gondola_all(); WH, SP, WHN = M.wheels(); NB, NBS = M.nut_block()
mov = M.plate_solid() + M.HANGER + GV + can + G.PAD
# fit
fixed = W.TOP + W.BOTTOM + W.COVER_M + W.rail() + W.motor() + W.wall_brackets() + W.collar()
ov = (stand_all ^ fixed).volume()
chk("stand does not overlap the rail, end mounts, motor cover, brackets", ov < 0.01, "overlap %.3f mm3; motor cover floor to the foot board %.0f; top of the top end mount %.0f below the top of the 2x6" % (ov, W.COVER["s0"] - S.S_FOOT, S.S_FOOT + S.UPRIGHT - W.S_TOP_FACE))
b0 = mov.bounding_box(); s_lo, s_hi = W.S_PC_PICK - W.OVER, W.S_PC_TOP + W.OVER
sw = Manifold(); step = 20.0; n = int((s_hi - s_lo) / step) + 1
pl = mov.project(); lo = b0[2] - M.ZC + s_lo; hi = b0[5] - M.ZC + s_hi
sw = pl.extrude(hi - lo).translate([W.X_HANGER_FACE, 0, lo])
g1, g2 = stand.min_gap(sw, 200), (S.HOLDER + btn).min_gap(sw, 200)
chk("everything that travels clears the stand", min(g1, g2) >= 3, "gondola sweep s %.0f to %.0f: %.1f to the wood, %.1f to the STOP holder and button; lowest moving part %.0f above the foot board" % (lo, hi, g1, g2, lo - S.S_FOOT))
wb = W.wall_brackets().bounding_box()
chk("wall brackets land on the 2x6 and not on a 2x4 laid flat", wb[4] <= S.W26 / 2 - 5, "bracket feet reach y %.0f each side: %.0f wide in all. 2x6 is 140 wide (%.0f to its edge). A 2x4 is 89 wide: the feet would hang off it" % (wb[4], 2 * wb[4], S.W26 / 2 - wb[4]))
# sensor brackets fit on the stand too: they reach y 92, x 124, s 75 to 160 and 1425 to 1479; nothing of the stand is in front of x 0 there except the foot board
chk("sensor brackets can stay on", S.STOP_S - 60 > 170 and S.STOP_S + 60 < 1425, "their pads are at s 75 to 129 and 1425 to 1479; the STOP holder is at s %.0f to %.0f" % (S.HOLDER.bounding_box()[2], S.HOLDER.bounding_box()[5]))

# ---- mass and tip-over (EST)
RHO = dict(spf=420e-9, ply=500e-9)                       # kg/mm3, EST dry spruce and softwood plywood
item = []                                                # name, kg, x, y, height above floor
def add(nm, kg, x, y, s): item.append((nm, kg, x, y, s - S.S_FLOOR))
for k, m in S.WOOD.items():
    b = m.bounding_box(); kg = m.volume() * (RHO["spf"] if k in ("upright", "block") else RHO["ply"])
    p = (b[0] + b[3]) / 2, (b[1] + b[4]) / 2, (b[2] + b[5]) / 2
    if k.startswith("gusset"): p = (-100.0, p[1], S.S_FOOT + 215.0)          # triangle centroid, EST
    add(k, kg, *p)
LIFT = 5.0                                                # kg, lift README estimate, all in
mv = W.M_TOTAL
add("motor", 0.39, W.X_AXIS, 0, -34); add("end mounts and cover", 0.11, 25, 0, 100)
add("rail, screw, brackets, screws", LIFT - 0.39 - 0.11 - mv, 20, 0, 750)
base = list(item)
def state(spc, ballast=0.0, moving=mv):
    it = base + [("cart, gondola, full can", moving, 80.0, 0, spc)]
    if ballast: it.append(("ballast: two halves, at the left and right of the 2x6", ballast, -25.0, 0, S.S_FOOT + 100.0))
    tot = sum(i[1] for i in it); c = [sum(i[1] * i[j] for i in it) / tot for j in (2, 3, 4)]
    return tot, c, it
EDGE = dict(front=S.FOOT_X[1] - S.FEET_IN, back=S.FOOT_X[0] + S.FEET_IN, side=S.FOOT / 2 - S.FEET_IN)      # outer edges of the foot pads
H_TOP = W.S_PC_TOP - S.S_FLOOR + 20                       # push height: hand on the gondola at the top position
def tip(bl):
    tot, c, it = state(W.S_PC_TOP, bl); d = dict(front=EDGE["front"] - c[0], back=c[0] - EDGE["back"], side=EDGE["side"] - abs(c[1]))
    return dict(total_kg=r(tot, 2), cg_x=r(c[0]), cg_height=r(c[2]), to_edge={k: r(v) for k, v in d.items()}, tilt_deg={k: r(math.degrees(math.atan2(v, c[2]))) for k, v in d.items()},
                push_at_the_top_N={k: r(tot * W.G * v / H_TOP) for k, v in d.items()})
N["items_kg"] = [(a, r(b, 2), r(x), r(y), r(h)) for a, b, x, y, h in state(W.S_PC_TOP)[2]]
N["push_height"] = r(H_TOP); N["no_ballast"] = tip(0.0); N["with_10_kg_ballast"] = tip(10.0)
A, B = N["no_ballast"], N["with_10_kg_ballast"]
chk("tilt before it tips, full can at the top, no ballast (own target 10 deg)", min(A["tilt_deg"].values()) >= 10, "total %.1f kg, centre of mass %.0f above the floor; tilt %s deg; steady push at the gondola (%.0f above the floor) that starts to tip it %s N" % (A["total_kg"], A["cg_height"], A["tilt_deg"], H_TOP, A["push_at_the_top_N"]))
chk("push at the top with 10 kg on the foot (own target 40 N, a firm hand push)", min(B["push_at_the_top_N"].values()) >= 40, "tilt %s deg, push %s N" % (B["tilt_deg"], B["push_at_the_top_N"]))
# hand load down on the gondola front edge: inside the foot
gx = W.X_HANGER_FACE + GV.bounding_box()[3]
chk("weight on the gondola front edge cannot tip it", gx < EDGE["front"], "front edge of the gondola x %.0f, front edge of the foot pads x %.0f. The kitchen scale test (2 kg down) and a drop onto the bottom pads act inside the foot" % (gx, EDGE["front"]))
# running loads
acc = mv * 0.040; N["running_force_N"] = r(acc, 3)
# drop test (upper bound of the lift README): impulse of the falling mass acts downward at x 30 to 80, inside the foot
# screws: rail and lift weight on 8 brackets
N["shear_per_bracket_screw_N"] = r(LIFT * W.G / 8, 1)
M_push = 40 * (H_TOP - S.PLY - S.FEET_T)                 # N.mm at the foot of the upright under a 40 N push sideways
N["upright_foot_moment_40N_push_Nm"] = r(M_push / 1000); N["wood_bending_MPa"] = dict(sideways=r(M_push / (S.T26 * S.W26 ** 2 / 6), 2), front_back=r(M_push / (S.W26 * S.T26 ** 2 / 6), 2))
E = 9000.0; L1 = H_TOP - S.PLY - S.FEET_T - S.GUS_H * 0.8
N["sway_at_top_per_10N_mm"] = dict(front_back=r(10 * L1 ** 3 / (3 * E * S.W26 * S.T26 ** 3 / 12), 1), sideways=r(10 * L1 ** 3 / (3 * E * S.T26 * S.W26 ** 3 / 12), 2), note="EST: 2x6 alone above the gussets, E 9000 MPa, rail stiffness and joint slip not counted")
chk("2x6 strength under a 40 N push at the top", N["wood_bending_MPa"]["front_back"] < 6, "bending %s MPa (6 taken as the limit, EST); sway %s" % (N["wood_bending_MPa"], N["sway_at_top_per_10N_mm"]))
# option c: leaning back at angle a against a wall
for a in (5, 10): N["leaning_%d_deg" % a] = dict(share_of_gravity_along_the_screw=r(math.cos(math.radians(a)), 3), can_push_toward_the_back_N=r(0.39 * 9.81 * math.sin(math.radians(a)), 2), friction_needed_at_the_foot=r(math.tan(math.radians(a)) / 2, 2))
R["passed"] = sum(c["result"] == "PASS" for c in R["checks"]); R["failed"] = sum(c["result"] == "FAIL" for c in R["checks"])
print(json.dumps(N, indent=0)); json.dump(R, open(S.HERE + "/check_bench_stand.json", "w"), indent=1); print(R["passed"], R["failed"])
