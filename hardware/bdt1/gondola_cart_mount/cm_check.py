"""Checks for the gondola to cart mount, standard C-Beam Gantry Plate (cart inside the channel). Writes check_cart_mount.json.
Run: py cm_check.py   then py cm_build.py
Everything is computed on the model solids. Nothing has been printed or fitted."""
import sys, os, json, math
sys.dont_write_bytecode = True
import numpy as np, trimesh
import cm_model as M
from cm_model import G, L, P, Manifold, box, rod_x, rod_y, rod_z
sys.path.append(M.HERE + "/../sensor_on_cbeam_print")
import cb_model as C                      # read only: sensor brackets on the beam
H = C.H                                   # read only: shelf, ramp

R = dict(note="Nothing printed, fitted or tested. Computed on the model solids. Plate hole pattern is from web sources, not measured on the owner's cart. Standard plate, cart inside the C-beam.", units="mm", checks=[], numbers={})
N = R["numbers"]
def chk(name, ok, detail, basis="computed"):
    R["checks"].append(dict(check=name, result="PASS" if ok else "FAIL", detail=detail, basis=basis)); print(("PASS  " if ok else "FAIL  ") + name + ": " + detail, flush=True)
vol = lambda a, b: float((a ^ b).volume())
gap = lambda a, b, lim=80.0: float(min(a.min_gap(b, lim), lim))
r2 = lambda v: round(float(v), 2)
def U(*ms):
    m = Manifold()
    for q in ms: m += q
    return m
XW = G.X_WALL_TO_LOCAL
def world(m, z0): return m.translate([XW, 0, z0])
Z0_TOP, Z0_BOT = G.Z0_TOP, G.Z0_TOP - L.TRAVEL

HG, TUB = M.HANGER, M.TUB
GON = M.gondola_all()
PL = M.plate_solid(); PLN = M.plate_solid(holes=False)
WH, SP, WHN = M.wheels(); NB, NBS = M.nut_block()
HD, SH = M.fixing_screws(); LHD, LSH, LNUT = M.lock_screw()
BEAM, SCREW, WALL = M.beam(), M.lead_screw(), M.wall()
PH = M.plate_heads(0.4)

# ---------------------------------------------------------------- 1 hole pattern and screw length
f = P.used_and_free(P.STD)
pins = U(*[rod_x(2.0, v, M.ZC + u, M.XPB - 0.5, 0.5) for u, v in M.FIX_UV])
used = M.WHEEL_UV + M.NB_UV
chk("the four fixing holes are free M5 tapped holes of the researched pattern", all(h in f["free_tapped"] and h not in used for h in M.FIX_UV) and vol(pins, HG) < 1e-3 and vol(pins, PL) < 1e-3,
    "holes used (u along the beam, v across): %s = 20 x 60. The wheels use (+/-30, +/-14.25) and the nut block two holes 20 apart at v +/-10, so these four are free. A 4.0 pin on each axis passes the hanger hole and the tapped hole (overlap %.4f mm3)"
    % (M.FIX_UV, vol(pins, HG) + vol(pins, PL)))
tip = -M.CB_DEPTH - M.M5_LEN; eng = M.XP - tip; short = tip - M.XPB; under = M.T - M.CB_DEPTH
chk("M5 x 10 screws: enough thread in the plate, and they do not come out of the plate back", 4.5 <= eng <= 5.8 and short >= 0.5 and under >= 4.0,
    "seat %.1f below the hanger face, %.1f of plastic under the head, %.1f of thread in the 6 plate (%.1f turns of 0.8), tip %.1f short of the plate back. The plate back is %.1f above the beam leg at these holes (EST), so a longer screw (M5 x 12) would touch the beam"
    % (M.CB_DEPTH, under, eng, eng / 0.8, short, M.STANDOFF))
N["screw"] = dict(thread_in_plate=r2(eng), tip_short_of_plate_back=r2(short), plastic_under_head=r2(under), head_below_hanger_face=r2(M.CB_DEPTH - M.M5_HEAD[1]))

# ---------------------------------------------------------------- 2 no clash with the cart parts
cart = dict(plate=PLN, wheels=WH, spacers=SP, wheel_nuts_and_screw_ends=WHN, nut_block=NB, nut_block_standoffs=NBS, beam=BEAM, lead_screw=SCREW, plate_screw_heads_0p4=PH, plate_screw_heads_2p1=M.plate_heads(M.WHEEL_POCKET[1] - 0.1))
mine = dict(hanger=HG, M5_heads=HD, M5_shanks=SH, lock_head=LHD, lock_shank=LSH, lock_nut=LNUT, tub=TUB)
allowed = {("M5_shanks", "plate")}
ov = []
for a, ma in mine.items():
    for b, mb in cart.items():
        if (a, b) in allowed: continue
        v = vol(ma, mb)
        if v > 1e-3: ov.append((a, b, r2(v)))
ov_self = r2(vol(HG, U(HD, SH, LNUT, LSH)))
gaps = {b: r2(gap(HG, mb)) for b, mb in cart.items() if b != "plate"}
chk("hanger and its screws: no overlap with plate, wheels, spacers, nut block, beam, lead screw", not ov and ov_self < 1e-3,
    "overlaps %s; screws and nut inside their own holes (%.3f mm3). Hanger gap to: %s. Pockets in the hanger back are %.1f deep, so a wheel or nut block screw head up to %.1f above the plate face fits; hanger to plate face 0.00 (seated)"
    % (ov or "none", ov_self, gaps, M.WHEEL_POCKET[1], M.WHEEL_POCKET[1] - 0.1))
floor_x = G.X_WALL + 20.0; bx = WHN.bounding_box()
N["cart_in_channel"] = dict(wheel_to_lead_screw=r2(gap(WH, SCREW)), wheel_to_nut_block=r2(gap(WH, NB)), wheel_screw_end_to_channel_floor=r2(bx[0] - floor_x), nut_block_to_channel_floor=r2(NB.bounding_box()[0] - floor_x),
                            note="bought parts as modelled (EST). M5 x 25 wheel screws from the plate counterbore end %.1f from the channel floor with a %.1f stand-off: check on the cart" % (bx[0] - floor_x, M.STANDOFF))

# ---------------------------------------------------------------- 3 gondola on the hanger
MAGS = U(M.magnet(-1), M.magnet(1), M.magnet(-1, M.MAG_T2), M.magnet(1, M.MAG_T2))     # both pockets filled, 3 or 5 thick
fixed = U(HG, PL, LNUT, HD, MAGS)
seat = gap(TUB, HG, 5); gp = gap(GON, PL, 5); ovg = vol(GON, fixed)
ks = list(M.GONDOLA); ovp = [(a, b, r2(vol(M.GONDOLA[a], M.GONDOLA[b]))) for i, a in enumerate(ks) for b in ks[i + 1:] if vol(M.GONDOLA[a], M.GONDOLA[b]) > 0.01]
chk("gondola hook sits on the cleat; key ribs in their grooves", ovg < 1e-2 and seat < 0.02 and gp >= 0.29 and not ovp,
    "overlap gondola to hanger, plate and screw heads %.3f mm3; seated on the bevel and the face (gap %.2f); hook to plate %.2f; hook %.0f wide at the tip, %.0f at the root, in a notch %.1f wider; gondola parts overlapping each other: %s"
    % (ovg, seat, gp, 2 * M.HOOK_HY, 2 * (M.HOOK_HY + 8), 2 * M.NOTCH_CL, ovp or "none"))
lift = max(vol(GON.translate([0, 0, dz]), fixed) for dz in np.arange(0.5, 8.01, 0.5))
out = max(vol(GON.translate([dx, 0, 8.0]), fixed) for dx in np.arange(0.5, 30.01, 0.5))
chk("gondola comes off with the cart on the beam: lock screw out, lift 8, pull out", lift < 0.01 and out < 0.01,
    "largest overlap while lifting 0 to 8: %.3f mm3; while pulling out 30 at 8 up: %.3f mm3. Lift needed %.1f. Key grooves allow 9. The four M5 screws, the hanger, the magnets (both pockets filled) and the cart stay where they are" % (lift, out, G.BEVEL - 1.8 + 0.5))

# ---------------------------------------------------------------- 4 the gondola itself is where it was
old = G.BODY; cut = box(3.01, 200, -200, 200, -200, 200)
dv = float(((old - TUB) + (TUB - old)).volume()); dv_in = float((((old - TUB) + (TUB - old)) ^ cut).volume())
bo, bn = old.bounding_box(), TUB.bounding_box()
face = L.RAIL_D + M.STANDOFF + M.PLATE_T + M.T
chk("tub inside, floor, sill and front are unchanged; hanger face stays 55.1 from the wall", dv_in < 1e-3 and abs(bo[3] - bn[3]) < 1e-6 and abs(face - XW) < 0.01,
    "difference between the first tub and this tub at x > 3: %.4f mm3; total difference %.0f mm3 (hook, thumb screw hole, key ribs, lock hole and head bore). Wall chain: beam 40.0 + stand-off %.1f (EST: wheel plane 30, half of the %.1f wheel, 6 spacer) + plate 6.0 + hanger %.1f = %.1f. "
    "Track centre chain 55.1 + 77 + 3.3 + 57.6 = 193.0 unchanged. If the measured stand-off differs, the hanger face moves by the same amount, or change STANDOFF and reprint the hanger" % (dv_in, dv, M.STANDOFF, M.MINI_W, M.T, face))
N["wall"] = dict(beam=L.RAIL_D, standoff_EST=r2(M.STANDOFF), plate=M.PLATE_T, hanger=M.T, hanger_face_from_wall=r2(face), change_to_193_chain=0.0)
c = G.can_at(r=G.R - 0.05)
bm = rod_y(G.BEAM[2], G.BEAM[0], G.BEAM[1], -G.GUARD_HY, G.GUARD_HY); axis = rod_y(0.05, G.BEAM[0], G.BEAM[1], -G.GUARD_HY, G.GUARD_HY)
bv = vol(bm, GON + G.PAD + HG); _b = (axis ^ G.can_at()).bounding_box(); blocked = _b[4] - _b[1]
chk("break-beam: clear with an empty gondola, broken by the can; can still fits", bv < 1e-3 and blocked > G.LCAN - 1 and vol(c, GON) < 1e-2,
    "12 diameter cylinder on the beam line touches no part of the gondola, pad or hanger (%.4f mm3); nearest hanger point to the beam line %.1f; the can blocks %.0f of its 123 length; can to gondola overlap %.3f mm3"
    % (bv, gap(bm, HG), blocked, vol(c, GON)))

# ---------------------------------------------------------------- 5 travel: sensor brackets, rail, wall brackets, shelf, ramp
mv = world(U(GON, G.PAD, HG, PLN), Z0_TOP); b = mv.bounding_box(); zlo, zhi = b[2] - L.TRAVEL - H.OVER, b[5] + H.OVER
sw = mv.project().extrude(zhi - zlo).translate([0, 0, zlo])
only_new = world(U(HG, PLN), Z0_TOP).project().extrude(zhi - zlo).translate([0, 0, zlo])
per = {}
def station(zb):
    st = Manifold()
    for p in C.station(zb):
        if p["grp"] in ("print", "axle", "sensor", "light", "hw"): st += p["m"]
    return st
for k, zb in (("top", C.ZB_TOP), ("pickup", C.ZB_BOT)):
    st = station(zb)
    per[k] = dict(all_that_travels=r2(st.min_gap(sw, 80)), hanger_and_plate=r2(st.min_gap(only_new, 80)), overlap=r2((st ^ sw).volume()))
strips, saddles, runs = C.covers(C.ZB_BOT + C.PAD_Z[1], C.ZB_TOP + C.PAD_Z[0])
gcov = r2((strips + saddles).min_gap(only_new, 80))
okb = all(v["all_that_travels"] >= C.CLEAR and v["overlap"] < 1e-3 for v in per.values()) and gcov >= C.CLEAR
chk("sensor brackets on the beam (print file unchanged): the plate, hanger and gondola pass over the whole travel", okb,
    "plan gap, bracket to everything that travels (rule %.0f): %s. Slot covers and wire saddles to the hanger and plate: %.1f. Hanger half width %.1f, plate %.2f, gondola %.1f. Nothing of the cart is outside the 80 wide beam any more: the side slots are free"
    % (C.CLEAR, per, gcov, M.HY, P.STD["size_v"] / 2, GON.bounding_box()[4]))
N["bracket_gaps"] = per
def lift_fixed(kinds=None, names=None):
    m = Manifold()
    for name, grp, kind, x, y, z in L.boxes():
        if grp != "fixed" or kind == "guard": continue
        if (kinds and kind in kinds) or (names and name in names): m += box(x[0], x[1], y[0], y[1], z[0], z[1])
    return m
ctx = lift_fixed(kinds=("rail", "bracket")) + H.shelf() + H.ramp()
worst = 0.0; gmin = 99.0; rows = {}
POS = (("top hard stop", Z0_TOP + H.OVER), ("top", Z0_TOP), ("pick-up", Z0_BOT), ("bottom hard stop", Z0_BOT - H.OVER))
for nm, z0 in POS:
    mm = world(U(HG, HD, PLN), z0); v = vol(mm, ctx); g_ = gap(mm, ctx); worst = max(worst, v); gmin = min(gmin, g_); rows[nm] = r2(g_)
chk("hanger, plate and screws: no overlap with the rail, wall brackets, shelf and ramp at both ends of travel", worst < 1e-3 and gmin >= 0.3,
    "largest overlap %.3f mm3; smallest gap by position %s (the smallest is the plate back to the beam face, the %.1f stand-off). The end blocks, stop pads and switches of the wall_lift design are checked separately below" % (worst, rows, M.STANDOFF))

# ---------------------------------------------------------------- 6 the wall_lift end parts against a cart inside the channel
ENDS = ("top block body", "top stop pad", "top switch", "top cap", "bottom block body", "bottom stop bar", "bottom stop pad", "bottom switch", "bottom cap")
inch = U(WH, SP, WHN, NB, NBS)
hits = {}
for nm, z0 in POS:
    for e in ENDS:
        eb = lift_fixed(names=(e,))
        for part, m in (("wheels, nuts, nut block", inch), ("plate", PLN), ("hanger", HG), ("gondola", GON)):
            v = vol(world(m, z0), eb)
            if v > 0.5: hits.setdefault(nm, []).append("%s into %s %.0f mm3" % (part, e, v))
zc_top = Z0_TOP + M.ZC; zc_bot = Z0_BOT + M.ZC; hu = P.STD["size_u"] / 2
wheel_span = 60.0 + M.MINI_OD; between = L.RAIL_LEN - 2 * L.BLOCK_IN
need = wheel_span + L.TRAVEL + 2 * H.OVER + 2 * L.PAD
N["lift"] = dict(plate_centre_top=r2(zc_top), plate_top_edge_top=r2(zc_top + hu), plate_centre_pickup=r2(zc_bot), plate_bottom_edge_pickup=r2(zc_bot - hu),
                 xl_plate_bottom_edge_pickup=r2(L.ZC_BOT - L.PLATE / 2), bottom_edge_higher_by=r2(zc_bot - hu - (L.ZC_BOT - L.PLATE / 2)), rail_top=L.ZT, rail_bottom=L.ZB,
                 top_pad_face=L.STOP_TOP, top_stop_gap_at_top_position=r2(L.STOP_TOP - (zc_top + hu)), bottom_pad_face_now=L.STOP_BOT, bottom_pad_face_needed=r2(zc_bot - hu - H.OVER),
                 hanger_tail_below_plate_bottom=r2((M.ZC - hu) - M.Z_BOT), gondola_foot_below_plate_bottom=r2((M.ZC - hu) - TUB.bounding_box()[2]),
                 pocket_length_between_end_blocks=r2(between), wheels_span_along_beam=r2(wheel_span), pocket_length_needed=r2(need), short_by=r2(need - between),
                 wheels_into_top_block_at_top_position=r2((zc_top + 30 + M.MINI_OD / 2) - (L.ZT - L.BLOCK_IN)), hits=hits)
chk("wall_lift end blocks and stops as designed for the 125 plate: do they still work with the cart inside the channel", not hits,
    "NO, the lift design must change. Overlaps: %s. The printed end blocks fill %.0f of the channel at each rail end and the mini wheels now run in the channel: at the top position the top wheels are %.1f inside the top block. "
    "Channel left between the blocks %.0f; needed %.0f (wheels %.1f + travel %.0f + over-travel and pads %.0f): %.1f short. The bottom stop pad is %.1f too low, and the hanger and gondola foot reach %.1f and %.1f below the plate bottom edge, in front of where the bottom stop bar is drawn"
    % (hits or "none", L.BLOCK_IN, N["lift"]["wheels_into_top_block_at_top_position"], between, need, wheel_span, L.TRAVEL, 2 * H.OVER + 2 * L.PAD, need - between, N["lift"]["bottom_pad_face_needed"] - L.STOP_BOT,
       N["lift"]["hanger_tail_below_plate_bottom"], N["lift"]["gondola_foot_below_plate_bottom"]),
    basis="computed against ../wall_lift/lift_design.py boxes; that folder is not edited")

# ---------------------------------------------------------------- 7 screws hidden from the room
def tri(m):
    g = m.to_mesh(); return trimesh.Trimesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), process=False)
def head_points(kind):
    pts = []
    if kind == "m5":
        xt = -M.CB_DEPTH + M.M5_HEAD[1]
        for u, v in M.FIX_UV:
            y, z = v, M.ZC + u
            for a in np.arange(0, 360, 45):
                for rr, xx in ((4.6, xt + 0.03), (2.0, xt + 0.03)): pts.append((xx, y + rr * math.cos(math.radians(a)), z + rr * math.sin(math.radians(a))))
            pts.append((xt + 0.03, y, z))
    else:
        zt = G.HOOK_Z1 - M.LOCK_SINK + M.LOCK_HEAD[1]
        for a in np.arange(0, 360, 45):
            for rr, zz in ((2.6, zt + 0.05), (2.8, zt - 1.5)): pts.append((M.LOCK_X + rr * math.cos(math.radians(a)), rr * math.sin(math.radians(a)), zz))
        pts.append((M.LOCK_X, 0.0, zt + 0.05))
    return np.array(pts)
EYE_H, EYE_D, EYE_Y = (1000.0, 1200.0, 1400.0, 1600.0, 1800.0), (400.0, 700.0, 1000.0, 2000.0, 3000.0), (0.0, 150.0, 300.0, 600.0, 1000.0, 1500.0, 2500.0)
SIDE = [(d, s * yy, h) for h in (1000.0, 1400.0, 1800.0, 2300.0) for d in (100.0, 150.0, 200.0, 300.0) for yy in (300.0, 1000.0, 3000.0) for s in (1, -1)]     # from the side, close to the wall
GZ = dict(pick_up=Z0_BOT, mid_travel=(Z0_TOP + Z0_BOT) / 2, top=Z0_TOP)
def light(k):
    m = M.GONDOLA[k]
    return m.simplify(0.4) if m.num_tri() > 6000 else m
OCC = tri(U(*[light(k) for k in M.GONDOLA], HG, PLN, BEAM, WALL, M.CAP))
_T = OCC.triangles.astype(np.float32); _V0 = _T[:, 0]; _E1 = _T[:, 1] - _T[:, 0]; _E2 = _T[:, 2] - _T[:, 0]
def blocked_any(O, D, chunk=150):
    """Moller-Trumbore, every ray against every triangle of the occluders. True where the ray hits something."""
    out = np.zeros(len(O), bool); O = O.astype(np.float32); D = D.astype(np.float32)
    for i in range(0, len(O), chunk):
        o = O[i:i + chunk, None, :]; d = D[i:i + chunk, None, :]
        pv = np.cross(d, _E2[None]); det = (pv * _E1[None]).sum(-1)
        ok = np.abs(det) > 1e-9; inv = np.where(ok, 1.0 / np.where(ok, det, 1.0), 0.0)
        tv = o - _V0[None]; u = (tv * pv).sum(-1) * inv
        qv = np.cross(tv, _E1[None]); v = (d * qv).sum(-1) * inv
        t = (qv * _E2[None]).sum(-1) * inv
        out[i:i + chunk] = (ok & (u >= 0) & (v >= 0) & (u + v <= 1) & (t > 1e-4)).any(1)
    return out
def visible(pts):
    seen = 0; total = 0; first = None
    for gname, z0 in GZ.items():
        eyes = np.array([(d - XW, s * yy, h - z0) for h in EYE_H for d in EYE_D for yy in EYE_Y for s in ((1, -1) if yy else (1,))] + [(d - XW, y, h - z0) for d, y, h in SIDE])
        O = np.repeat(pts, len(eyes), 0); E = np.tile(eyes, (len(pts), 1)); D = E - O; D /= np.linalg.norm(D, axis=1, keepdims=True)
        hit = blocked_any(O + 0.02 * D, D); total += len(O); n = int((~hit).sum()); seen += n
        if n and first is None:
            i = int(np.nonzero(~hit)[0][0]); first = dict(gondola=gname, eye_from_wall=r2(E[i][0] + XW), eye_sideways=r2(E[i][1]), eye_height=r2(E[i][2] + z0), point=[r2(q) for q in O[i]])
    return seen, total, first
vis = {}
for kind in ("m5", "m3"):
    s, t, fst = visible(head_points(kind)); vis[kind] = dict(sight_lines=t, reach_a_screw_head=s, first=fst)
n_eyes = len(EYE_H) * len(EYE_D) * (2 * len(EYE_Y) - 1) + len(SIDE)
cover = min(vol(rod_x(M.CB_D / 2, v, M.ZC + u, 0.05, G.W_BACK - 0.05), TUB) / (math.pi * (M.CB_D / 2) ** 2 * (G.W_BACK - 0.1)) for u, v in M.FIX_UV)
zs = sorted(set(M.ZC + u for u, v in M.FIX_UV))
chk("no screw of the mount can be seen from the room or from the side", vis["m5"]["reach_a_screw_head"] == 0 and vis["m3"]["reach_a_screw_head"] == 0 and cover > 0.995,
    "%d eye points: room side (height %s, distance from the wall %s, sideways 0 to +/-%s) and %d from the side close to the wall (100 to 300 out, up to 3000 along, height 1000 to 2300; an eye cannot be nearer than about 100), x 3 gondola heights. Sight lines to 17 points on each screw head: M5 x 4 in the hanger front %d of %d reach a head; M3 lock screw, with its printed cap in the hook, %d of %d (without the cap its head can be seen looking down from beside the gondola within about 200 of the wall, not from the room). "
    "The gondola back wall is solid over %.1f %% of every counterbore (centres at y +/-30, z %.1f and %.1f; the back windows are z %.0f to %.0f) and sits on the hanger face with no gap. First open line: %s"
    % (n_eyes, [int(v) for v in EYE_H], [int(v) for v in EYE_D], int(EYE_Y[-1]), len(SIDE), vis["m5"]["reach_a_screw_head"], vis["m5"]["sight_lines"], vis["m3"]["reach_a_screw_head"], vis["m3"]["sight_lines"],
       100 * cover, zs[0], zs[1], G.BWIN[2], G.BWIN[3], vis["m5"]["first"] or vis["m3"]["first"] or "none"))
N["visibility"] = vis
chk("other hardware on the plate front is covered by the hanger", vol(M.plate_heads(2.1), HG) < 1e-3 and M.HY >= P.STD["size_v"] / 2,
    "the four wheel screw heads and the two nut block screw heads sit in blind pockets in the hanger back; the hanger is %.1f wide against the %.2f plate and has no hole through it except the four counterbored M5 holes. "
    "With the gondola on, the hanger shows below the gondola from z %.0f to about %.0f as a plain face" % (2 * M.HY, P.STD["size_v"], M.Z_BOT, -9.0))

# ---------------------------------------------------------------- 8 driver access
Z0_SERVICE = Z0_BOT + 200.0
def local_fixed(z0): return (ctx + station(C.ZB_TOP) + station(C.ZB_BOT)).translate([-XW, 0, -z0])
FIXL = local_fixed(Z0_SERVICE)
zt = G.HOOK_Z1 - M.LOCK_SINK + M.LOCK_HEAD[1]
drv = rod_z(2.5, M.LOCK_X, 0.0, zt + 0.05, zt + 220.0)
ob3 = U(GON, HG, PL, BEAM, FIXL, local_fixed(Z0_BOT)); capfit = vol(M.CAP, U(GON, LHD)); N['cap'] = dict(overlap=r2(capfit), above_head=r2(G.HOOK_Z1 - M.CAP_H - zt))
chk("driver path, M3 lock screw: straight down from above, behind the gondola back wall", vol(drv, ob3) < 1e-3,
    "a 5 diameter x 220 long tool on the screw axis (%.1f behind the hanger front, on the centre line) overlaps nothing (%.4f mm3): nearest gondola part %.2f (back wall and roof start at x 0), plate %.2f. Checked with the gondola at the pick-up and 200 above it"
    % (-M.LOCK_X, vol(drv, ob3), gap(drv, GON), gap(drv, PL)))
tools = U(*[rod_x(2.5, v, M.ZC + u, -M.CB_DEPTH + M.M5_HEAD[1] + 0.05, 160.0) for u, v in M.FIX_UV])
ob5 = U(HG, PL, BEAM, FIXL, local_fixed(Z0_BOT))
chk("driver path, four M5 screws: straight in from the front, before the gondola is hung", vol(tools, ob5) < 1e-3,
    "a 5 diameter x 160 long tool on each screw axis overlaps nothing with the gondola off (%.4f mm3), cart at the pick-up or 200 above it; nearest fixed part %.1f. 3 hex key or driver. Once the gondola is hung the heads cannot be reached, which is the point"
    % (vol(tools, ob5), gap(tools, FIXL)))

# ---------------------------------------------------------------- 9 strength (hand checks; material and seller figures are EST or NV)
RHO_PRINT = 1.2                      # g per cm3 of solid volume as sliced in PLA Matte (3 walls, 15 % infill): 96.5 g for the 80.0 cm3 tub. EST
m_gon = round(sum(m.volume() for m in M.GONDOLA.values()) / 1000 * RHO_PRINT / 1000 + 0.012, 3)      # kg, printed parts plus foam pad and 8 screws (0.012 EST)
g = 9.81; m_hang = 0.03; W = (G.M_CAN + m_gon) * g; xcg = (G.M_CAN * G.XC + m_gon * 36.0) / (G.M_CAN + m_gon)
zc_cleat = M.CLEAT - 4.0; xc_cleat = -4.0; z_tab = G.THUMB_Z - 9.5; z_pl_bot = M.ZC - hu
arm_w = -M.X_WHEEL                         # hanger face (x = 0) to the wheel plane
z_up, z_lo = M.ZC + 10.0, M.ZC - 10.0
RATE = dict(My_pitch_Nm=5.338, Mz_yaw_Nm=4.341, Mx_roll_Nm=0.507, Cy_N=35.59, Cz_N=28.98, source="Ooznest listing for this plate with mini wheels, static. The listing does not say which axis is which: assignment below is NV")
def case(F, x):
    """load F down at x. 45 deg cleat, no friction: F up and Hc toward the room at the cleat, Hc toward the wall at the foot."""
    zf = zc_cleat - (x - xc_cleat); Hc = F; lock = 0.0
    if zf < z_tab:                         # the foot tab is not long enough: it bears at its bottom and the lock screw holds the hook down
        zf = z_tab; Hc = F * x / ((zc_cleat - z_tab) + (0 - xc_cleat)); lock = Hc - F
    a = max(z_pl_bot - zf, 0.0)            # the hanger tail below the plate is a cantilever
    Zm = 2 * M.HY * M.T ** 2 / 6; I = 2 * M.HY * M.T ** 3 / 12; E = 2000.0
    Mt = Hc * a
    Mh = Hc * (zc_cleat - z_pl_bot) + Hc * a          # moment on the hanger about the plate bottom edge, taken by the four screws
    k = Mh / (2 * ((z_up - z_pl_bot) ** 2 + (z_lo - z_pl_bot) ** 2)); t_up = k * (z_up - z_pl_bot)
    Mp = F * (x + arm_w) + m_hang * g * (arm_w - 4)   # pitch moment on the cart about the wheel plane
    return dict(load_N=r2(F), at_x=r2(x), pull_at_cleat_N=r2(Hc), foot_bears_at_z=r2(zf), lock_screw_N=r2(lock), cleat_bearing_MPa=r2(Hc * math.sqrt(2) / (2 * M.HOOK_HY * 8.0)),
                hanger_tail_bending_MPa=r2(Mt / Zm), hanger_tail_deflection_mm=round(Hc * a ** 3 / (3 * E * I), 4), screw_tension_N_each_upper=r2(t_up),
                pitch_moment_on_cart_Nm=round(Mp / 1000, 3), wheel_axial_N_each=r2(Mp / 60.0 / 2), share_of_My_rating=round(Mp / 1000 / RATE["My_pitch_Nm"], 3))
le = eng - 0.5; strip = 0.5 * math.pi * 4.48 * le * 85.0; head_pull = math.pi * M.M5_HEAD[0] * under * 15.0
S = dict(weight_N=r2(W), cg_x=r2(xcg), arm_hanger_face_to_wheel_plane=r2(arm_w), wheel_base_along_beam=60.0, wheel_track_across_beam=28.5,
         normal=case(W, xcg), bump_3x=case(3 * W, xcg), hand_50N_down_on_front_edge=case(50.0, G.X_FRONT), hand_20N_down_on_front_edge=case(20.0, G.X_FRONT),
         thread=dict(effective_length=r2(le), strip_load_N_EST=round(strip), note="0.5 x pi x 4.48 pitch diameter x length x 85 MPa shear yield for 6063-T5 (EST)"),
         head_pull_through_N_EST=round(head_pull), seller_ratings=RATE,
         roll=dict(push_toward_wall_at_gondola_end_y=66.5, allowed_N_at_Mx_rating=r2(RATE["Mx_roll_Nm"] * 1000 / 66.5), note="a push toward the wall on one end of the gondola twists the cart about the beam axis; the wheel track is only 28.5"),
         allow=dict(asa_strength_MPa=30.0, note="ASA 30 MPa in the layer plane and 15 MPa shear are estimates, not test values"))
n_, h50, h20 = S["normal"], S["hand_50N_down_on_front_edge"], S["hand_20N_down_on_front_edge"]
ok_print = h50["hanger_tail_bending_MPa"] < 30 / 4 and h50["screw_tension_N_each_upper"] < min(strip, head_pull) / 10 and n_["foot_bears_at_z"] > z_tab
ok_cart = S["bump_3x"]["share_of_My_rating"] < 0.5
chk("strength in normal use: full can 0.39 kg plus gondola %.3f kg (EST), and 3 x for a bump" % m_gon, ok_print and ok_cart,
    "weight %.1f N at x %.0f, %.1f in front of the wheel plane. Pitch moment on the cart %.3f N.m (3 x: %.3f) against the seller's 5.338 static (axis NV): margin %.0f (3 x: %.0f); if the 0.507 figure were the one that applies the margin would be %.1f. "
    "Wheel axial load %.1f N each over the 60 wheel base. Cleat pull %.1f N, foot bears at z %.0f (tab reaches %.0f: lock screw not loaded), hanger tail bending %.2f MPa, upper screws %.1f N each against about %d N thread strip and %d N head pull-through (EST)"
    % (W, xcg, xcg + arm_w, n_["pitch_moment_on_cart_Nm"], S["bump_3x"]["pitch_moment_on_cart_Nm"], 1 / n_["share_of_My_rating"], 1 / S["bump_3x"]["share_of_My_rating"], RATE["Mx_roll_Nm"] / n_["pitch_moment_on_cart_Nm"],
       n_["wheel_axial_N_each"], n_["pull_at_cleat_N"], n_["foot_bears_at_z"], z_tab, n_["hanger_tail_bending_MPa"], n_["screw_tension_N_each_upper"], strip, head_pull),
    basis="hand calculation, estimates")
chk("hand load of 50 N down on the gondola front edge: acceptable", h50["share_of_My_rating"] < 0.5,
    "printed parts and screws: yes (hanger %.1f MPa against 30 EST, upper screws %.0f N each, lock screw %.0f N). Cart: NO. Pitch moment %.2f N.m is %.0f %% of the seller's 5.338 static moment figure and puts about %.0f N along each mini wheel axle. "
    "20 N on the front edge gives %.2f N.m (%.0f %%). Worse case: a push toward the wall on one end of the gondola twists the cart about the beam (track 28.5); at the 0.507 figure that allows only %.1f N. Treat the gondola as not to be leaned on; lift it off by the hook end"
    % (h50["hanger_tail_bending_MPa"], h50["screw_tension_N_each_upper"], h50["lock_screw_N"], h50["pitch_moment_on_cart_Nm"], 100 * h50["share_of_My_rating"], h50["wheel_axial_N_each"],
       h20["pitch_moment_on_cart_Nm"], 100 * h20["share_of_My_rating"], S["roll"]["allowed_N_at_Mx_rating"]),
    basis="hand calculation against seller figures whose axes are not defined")
N["strength"] = S
N["moving_mass_note"] = "plate 83 g (seller) against 232 g for the XLarge; hanger about %.0f g solid. lift_design.py M_MOVING %.2f kg is now high by about 0.15 kg" % (HG.volume() / 1000 * M.RHO, L.M_MOVING)


# ---------------------------------------------------------------- 10 magnet pockets against the lift model (../wall_lift_v2, read only)
sys.path.append(M.HERE + "/../wall_lift_v2")
import wl2_model as W
def lift_xyz(m, s_centre): return m.translate([W.X_HANGER_FACE, 0.0, s_centre - M.ZC])      # my local axes to the lift's (x from the wall, s along the rail)
zt = M.z_hanger_top(); mL, mR = M.magnet(-1), M.magnet(1); m5L = M.magnet(-1, M.MAG_T2); sp = M.mag_spacer(-1)
s_mag_top = W.S_PC_TOP - M.ZC + zt + M.MAG_TOP
axis_ok = abs(M.MAG_X + W.X_HANGER_FACE - W.CATCH_X) < 1e-6 and abs(-M.MAG_Y - W.CATCH_Y) < 1e-6
fit = dict(magnet3_into_hanger=r2(vol(U(mL, mR), HG)), magnet5_into_hanger=r2(vol(m5L, HG)), spacer_into_hanger=r2(vol(sp, HG)), spacer_into_magnet3=r2(vol(sp, mL)),
           magnet5_bottom_on_floor=r2(zt + M.MAG_TOP - M.MAG_T2 - M.z_mag_floor()), spacer_top_to_magnet3_bottom=r2(zt + M.MAG_TOP - M.MAG_T - (M.z_mag_floor() + M.MAG_SPACER[1])),
           front_wall_min=r2(-(M.MAG_X + M.MAG_POCKET_D / 2)), floor_below_hanger_top=r2(zt - M.z_mag_floor()), boss_above_hanger_top=M.MAG_BOSS, magnet_above_boss=r2(M.MAG_TOP - M.MAG_BOSS),
           magnet_to_plate_face=r2(M.MAG_X - M.MAG_D / 2 - M.XP))
cartp = dict(plate=PLN, wheels=WH, spacers_nuts=U(SP, WHN, NBS), nut_block=NB, M5_screws=U(HD, SH), lock_parts=U(LHD, LSH, LNUT), gondola=U(GON, M.CAP))
fit["magnets_into_cart_or_gondola"] = {k: r2(vol(MAGS, v)) for k, v in cartp.items() if vol(MAGS, v) > 1e-3}
fit["magnet_gap"] = {k: r2(gap(MAGS, v, 60)) for k, v in cartp.items()}
SWT, LVT = W.switch(W.S_SW_TOP, True)
POS = {"top": 0.0, "switch trip point": W.BACKOFF, "hard stop": W.OVER}
res = {}
for pn, up in POS.items():
    sc = W.S_PC_TOP + up
    hg = lift_xyz(HG, sc); mg = lift_xyz(U(mL, mR), sc); gon = lift_xyz(U(GON, M.CAP), sc)
    scr, nut = W.catch_screw(sc)
    fx = dict(top_mount=W.TOP, switch_body=SWT, switch_lever=LVT, stop_pads=W.pads(), rail=W.rail(), bearing_collar=U(W.bearings(), W.collar()), catch_screw=U(scr, nut))
    res[pn] = dict(overlap={k: r2(vol(U(hg, mg), v)) for k, v in fx.items() if vol(U(hg, mg), v) > 1e-3},
                   hanger_boss_to_top_mount=r2(gap(hg, W.TOP, 40)), magnet_to_top_mount=r2(gap(mg, W.TOP, 40)),
                   right_ear_to_switch_body=r2(gap(U(hg, lift_xyz(mR, sc)), SWT, 40)), right_ear_to_switch_lever=r2(gap(U(hg, lift_xyz(mR, sc)), LVT, 40)),
                   hanger_to_stop_pads=r2(gap(U(hg, mg), W.pads(), 40)), head_to_magnet=r2(gap(lift_xyz(mL, sc), scr, 10)), head_into_hanger=r2(vol(scr, hg)),
                   gondola_into_top_mount_or_screw=r2(vol(gon, U(W.TOP, scr, nut))), gondola_to_nose=r2(gap(gon, W.TOP, 40)))
# gondola off at the top position, with the top mount, the nose and the catch screw there
sc = W.S_PC_TOP; scr, nut = W.catch_screw(sc); obst = U(lift_xyz(U(HG, mL, mR, PL, HD), sc), W.TOP, scr, nut, SWT)
g0 = lift_xyz(U(GON, M.CAP), sc)
lift_top = max(vol(g0.translate([0, 0, dz]), obst) for dz in np.arange(0.5, 8.01, 0.5)); out_top = max(vol(g0.translate([dx, 0, 8.0]), obst) for dx in np.arange(0.5, 30.01, 0.5))
roof_gap = min(gap(g0.translate([0, 0, dz]), W.TOP, 60) for dz in (0.0, 8.0))
N["magnet"] = dict(fit=fit, lift_positions=res, magnet_top_s_at_top=r2(s_mag_top), lift_expects=W.S_MAG_TOP_AT_TOP, axis_from_wall=r2(M.MAG_X + W.X_HANGER_FACE), axis_y=-M.MAG_Y,
                   lift_off_at_top=dict(lifting=r2(lift_top), pulling_out=r2(out_top), gondola_to_top_mount_min=r2(roof_gap)), pocket_d=M.MAG_POCKET_D, spacer=M.MAG_SPACER)
hs = res["hard stop"]
ok = (axis_ok and abs(s_mag_top - W.S_MAG_TOP_AT_TOP) < 1e-6 and fit["magnet3_into_hanger"] < 1e-3 and fit["magnet5_into_hanger"] < 1e-3 and fit["spacer_into_hanger"] < 1e-3 and abs(fit["magnet5_bottom_on_floor"]) < 1e-6
      and abs(fit["spacer_top_to_magnet3_bottom"]) < 1e-6 and not fit["magnets_into_cart_or_gondola"] and all(not v["overlap"] and v["head_into_hanger"] < 1e-3 and v["gondola_into_top_mount_or_screw"] < 1e-3 for v in res.values())
      and abs(hs["magnet_to_top_mount"] - 1.0) < 0.02 and hs["hanger_boss_to_top_mount"] >= 1.0 and all(v["head_to_magnet"] < 0.01 for v in res.values()) and lift_top < 0.01 and out_top < 0.01)
chk("magnet pockets in the hanger match the top catch of the lift model (wall_lift_v2) and touch nothing", ok,
    "Pocket axis %.1f from the wall and %.0f off the centre line on the left ear: the lift's catch axis is (%.1f, %.0f). Magnet top face at s %.1f at the top position; the lift model expects %.1f. "
    "Pocket %.1f diameter, floor %.1f below the hanger top face, in a boss %.1f above it: an 8 x 5 magnet sits on the floor, an 8 x 3 on the printed %.1f x %.1f spacer, both with the top face %.1f above the boss. "
    "Front wall %.2f at its thinnest; the pocket is open to the plate side and the plate closes it (magnet to plate face %.2f). Magnets, 3 or 5 thick, in both pockets: overlap with hanger, spacer, plate, wheels, nut block, screws and gondola %s; nearest %s. "
    "At the top, the switch trip point (+%.0f) and the hard stop (+%.0f): overlap with top mount, nose, switch, lever, pads, rail, bearing and catch screw %s. Magnet to the top mount at the hard stop %.2f (lift model: 1.0); boss to the top mount %.2f; "
    "screw head on the magnet at all three (gap %.2f) and not on the boss; right ear and spare magnet to the switch body %.2f and to its lever %.2f; hanger to the stop pads %.2f; gondola to the nose %.2f. "
    "Gondola off at the top position with the top mount and catch screw in place: overlap while lifting 8 %.3f mm3, while pulling out %.3f mm3"
    % (M.MAG_X + W.X_HANGER_FACE, -M.MAG_Y, W.CATCH_X, W.CATCH_Y, s_mag_top, W.S_MAG_TOP_AT_TOP, M.MAG_POCKET_D, fit["floor_below_hanger_top"], M.MAG_BOSS, M.MAG_SPACER[0], M.MAG_SPACER[1], fit["magnet_above_boss"],
       fit["front_wall_min"], fit["magnet_to_plate_face"], fit["magnets_into_cart_or_gondola"] or "none", fit["magnet_gap"], W.BACKOFF, W.OVER,
       {k: v["overlap"] for k, v in res.items() if v["overlap"]} or "none", hs["magnet_to_top_mount"], hs["hanger_boss_to_top_mount"], max(v["head_to_magnet"] for v in res.values()),
       min(v["right_ear_to_switch_body"] for v in res.values()), min(v["right_ear_to_switch_lever"] for v in res.values()), min(v["hanger_to_stop_pads"] for v in res.values()), min(v["gondola_to_nose"] for v in res.values()), lift_top, out_top),
    basis="computed against ../wall_lift_v2/wl2_model.py; that folder is not edited. Press fit diameter and glue strength are EST")


# ---------------------------------------------------------------- 11 the longer gondola without the roof arm (owner decisions 2026-12-24)
HYN = G.HY; inside = 2 * HYN; outer = 2 * (HYN + G.W_END); gb = GON.bounding_box()
def half(a): return G.LCAN / 2 * math.cos(math.radians(a)) + G.R * math.sin(math.radians(a))      # half length a can turned a degrees needs along the track
walls = U(M.GONDOLA["end_wall_pos"], M.GONDOLA["end_wall_neg"], M.GONDOLA["roof"])
def enters(y, a):
    for x in np.arange(G.XC, G.X_FRONT + 45.0, 4.0):
        c = G.can_at().rotate([0, 0, a]).translate([x - G.XC * math.cos(math.radians(a)), y - G.XC * math.sin(math.radians(a)), G.can_z(float(x)) - G.ZC + 0.3]) if a else G.can_at(float(x), G.can_z(float(x)) + 0.3).translate([0, y, 0])
        if vol(c, walls) > 1e-3: return False
    return True
acc = {}
for a in (0.0, 3.0):
    lo, hi = 0.0, 20.0
    for _ in range(14):
        mid = (lo + hi) / 2
        if enters(mid, a): lo = mid
        else: hi = mid
    acc["turned %.0f deg" % a] = dict(on_solids=r2(lo), formula=r2(HYN - half(a)), was=r2(G.HY_OLD - half(a)))
NEED = 6.0 + 1.0                                     # train stop error the unloader accepts, plus C-beam centre set-out error (handoff_check)
margin = acc["turned 3 deg"]["on_solids"] - NEED
N["longer_gondola"] = dict(inside_length=inside, was=2 * G.HY_OLD, added=inside - 2 * G.HY_OLD, outside_length=outer, roof_length=r2(M.GONDOLA["roof"].bounding_box()[4] * 2), can_length=G.LCAN, end_room_each_side=r2(HYN - G.LCAN / 2),
                           accepted_can_offset=acc, needed=NEED, margin_at_3_deg=r2(margin), cheeks_of_the_unloader_plates_let_the_can_be_off=8.5,
                           limit_on_more_length="pick-up sensor bracket pylon: 3 rule. Each 1 of length takes 0.5 off that gap")
chk("longer gondola: a can 6 off centre and turned 3 degrees rolls in, with the C-beam 1 off centre as well", margin >= 1.0 and acc["turned 0 deg"]["on_solids"] >= NEED + 2.0,
    "inside length %.0f (was %.0f, +%.0f), outside %.0f over the end walls and the roof (roof eave removed: was 142 over the eaves). Can %.0f long: %.1f each end when centred. Can offset along the track that still enters, on the solids: straight %.2f (was %.1f), "
    "turned 3 degrees %.2f (was %.1f). Needed 6 (train stop error) + 1 (C-beam centre) = %.0f: margin %.2f turned 3 degrees, %.2f straight. The plate cheeks of the unloader hold the can to 8.5 off, so the gondola is no longer the limit when the can is straight. "
    "The guide wings of handoff_check are not needed. Lead-in: the end walls already have a 0.8 chamfer round the inside edge; a bigger one would cut into the 0.6 inlay, so none was added"
    % (inside, 2 * G.HY_OLD, inside - 2 * G.HY_OLD, outer, G.LCAN, HYN - G.LCAN / 2, acc["turned 0 deg"]["on_solids"], acc["turned 0 deg"]["was"], acc["turned 3 deg"]["on_solids"], acc["turned 3 deg"]["was"], NEED, margin, acc["turned 0 deg"]["on_solids"] - NEED),
    basis="computed on the solids; the need of 6 and 1 is from ../handoff_check")

# heights, top mount, switches, pads at the top with the long gondola
zt_h = M.z_hanger_top(); z_rail_top = M.ZC + P.STD["size_u"] / 2 + (W.RAIL - W.S_TOP_EDGE)       # rail top end in local z with the cart at the top position
top = gb[5]; top_part = max(M.GONDOLA, key=lambda k: M.GONDOLA[k].bounding_box()[5])
SWB_, LVB_ = W.switch(W.S_SW_BOT, False)
tp = {}
for pn, (sc, up) in {"top": (W.S_PC_TOP, 0.0), "top hard stop": (W.S_PC_TOP, W.OVER), "pick-up": (W.S_PC_PICK, 0.0), "bottom hard stop": (W.S_PC_PICK, -W.OVER)}.items():
    gon = lift_xyz(U(GON, M.CAP), sc + up); scr, nut = W.catch_screw(sc + up)
    fx = dict(top_mount_and_nose=W.TOP, catch_screw=U(scr, nut), top_switch=U(SWT, LVT), bottom_switch=U(SWB_, LVB_), stop_pads=W.pads(), rail=W.rail(), bottom_mount=W.BOTTOM, motor_cover=W.COVER_M,
              collar_bearings=U(W.collar(), W.bearings()), wall_brackets=W.wall_brackets(), end_mount_screw_heads=W.cheek_screws())
    tp[pn] = dict(overlap={k: r2(vol(gon, v)) for k, v in fx.items() if vol(gon, v) > 1e-3}, gap={k: r2(gap(gon, v, 60)) for k, v in fx.items()})
N["heights"] = dict(highest_part=top_part, highest_point_above_hanger_top_face=r2(top - zt_h), above_magnet_boss=r2(top - zt_h - M.MAG_BOSS), above_rail_top_end_at_top_stop=r2(top - z_rail_top), above_rail_top_end_at_hard_stop=r2(top - z_rail_top + W.OVER),
                    above_top_mount_top_face_at_hard_stop=r2(top - z_rail_top + W.OVER - W.T_TOP), with_arm_was_above_rail_top_end_at_top_stop=r2(104.0 - z_rail_top),
                    above_floor_if_track_rail_top_is_2642_NV=dict(parked=r2(2642 + G.Z0_TOP - 2400 + top), hard_stop=r2(2642 + G.Z0_TOP - 2400 + top + W.OVER), lifted_off_8=r2(2642 + G.Z0_TOP - 2400 + top + 8)))
N["lift_v2_fixed_parts"] = tp
okt = all(not v["overlap"] for v in tp.values()) and "hanger_arm" not in M.GONDOLA and len(M.GONDOLA["roof"].decompose()) == 1
chk("no roof arm; the longer gondola clears every fixed part of lift v2 at both stops and both hard stops", okt,
    "The arm is gone and the roof has no arm screw holes (one closed shell). Highest point is the %s: %.1f above the hanger top face, %.1f above the C-beam top end at the top stop and %.1f at the hard stop (with the arm it was %.1f at the top stop). "
    "With the track rail top at 2642 (rough, not measured) the roof is at %.0f parked, %.0f on the hard stop and %.0f when lifted 8 to take it off: a 2740 ceiling is cleared by %.0f, %.0f and %.0f. "
    "Overlaps with top mount, nose, catch screw, switches, pads, rail, bottom mount, motor cover, wall brackets: %s. Smallest gaps at the top hard stop: %s; at the bottom hard stop: %s"
    % (top_part, top - zt_h, top - z_rail_top, top - z_rail_top + W.OVER, 104.0 - z_rail_top, *[N["heights"]["above_floor_if_track_rail_top_is_2642_NV"][k] for k in ("parked", "hard_stop", "lifted_off_8")],
       *[2740 - N["heights"]["above_floor_if_track_rail_top_is_2642_NV"][k] for k in ("parked", "hard_stop", "lifted_off_8")],
       {k: v["overlap"] for k, v in tp.items() if v["overlap"]} or "none", {k: v for k, v in tp["top hard stop"]["gap"].items() if v < 20}, {k: v for k, v in tp["bottom hard stop"]["gap"].items() if v < 20}),
    basis="computed against ../wall_lift_v2/wl2_model.py; ceiling and track heights are rough figures from ../handoff_check")

# mass, magnet catch and motor hold with the heavier gondola
m_empty = W.M_EMPTY - W.M_MOVING["gondola"] + m_gon; m_full = m_empty + W.M_MOVING["can"]
f_lo, f_hi = W.MAG_PULL[0] * W.MAG_SHARE, W.MAG_PULL[1] * W.MAG_SHARE
s_old = {k: W.screw(8, 0.15, mass=mm) for k, mm in (("full", W.M_TOTAL), ("empty", W.M_EMPTY))}; s_new = {k: W.screw(8, 0.15, mass=mm) for k, mm in (("full", m_full), ("empty", m_empty))}
keys = [k for k in ("margin", "hold_margin_detent", "hold_margin_friction_only", "t_raise", "t_back", "stall_N") if k in s_new["full"]]
N["mass"] = dict(gondola_kg=m_gon, gondola_in_lift_model_kg=W.M_MOVING["gondola"], empty_moving_kg=r2(m_empty), was=r2(W.M_EMPTY), full_moving_kg=r2(m_full), was_full=r2(W.M_TOTAL),
                 empty_weight_N=r2(m_empty * 9.81), magnet_force_N=[f_lo, f_hi], magnet_margin=[r2(f_lo / (m_empty * 9.81)), r2(f_hi / (m_empty * 9.81))], magnet_margin_was=[r2(f_lo / (W.M_EMPTY * 9.81)), r2(f_hi / (W.M_EMPTY * 9.81))],
                 lead_8_mu_0p15_new={a: {k: r2(s_new[a][k]) for k in keys} for a in s_new}, lead_8_mu_0p15_lift_model={a: {k: r2(s_old[a][k]) for k in keys} for a in s_old})
okm = f_lo >= 1.5 * m_empty * 9.81 and s_new["full"]["margin"] >= 0.9 * s_old["full"]["margin"]
chk("heavier gondola: the magnet catch and the motor margins of lift v2 still hold", okm,
    "gondola %.3f kg (printed volume x %.1f g per cm3 as sliced, plus pad and screws; EST) against %.3f in the lift model. Empty moving mass %.2f kg (lift model %.2f), with a can %.2f kg (%.2f). Magnet catch 6 to 9 N (lift model, EST) against %.2f N empty: "
    "margin %.1f to %.1f (was %.1f to %.1f; the lift check asks for 1.5). Lead 8, friction 0.15, new against lift model: %s"
    % (m_gon, RHO_PRINT, W.M_MOVING["gondola"], m_empty, W.M_EMPTY, m_full, W.M_TOTAL, m_empty * 9.81, f_lo / (m_empty * 9.81), f_hi / (m_empty * 9.81), f_lo / (W.M_EMPTY * 9.81), f_hi / (W.M_EMPTY * 9.81),
       {a: {k: (r2(s_new[a][k]), r2(s_old[a][k])) for k in keys} for a in s_new}),
    basis="lift model functions (../wall_lift_v2/wl2_model.py) with the new mass; magnet force and masses EST")

# stop button pod, shelf notch, unloader, ski towers (models of the other folders, read only)
sys.path.insert(0, M.HERE + "/../handoff_check"); sys.path.insert(0, M.HERE + "/../bdt1_electronics_v3")
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import hc_scene as HC
pod_edge = 135.0 - (44.0 / 2 + 2.4)                  # g3_model.py: POD_Y 135, inside 44, wall 2.4 (read from the file, not imported)
src3 = open(M.HERE + "/../bdt1_electronics_v3/g3_model.py", encoding="utf-8").read()
pod_ok = "POD_Y, POD_Z = 135.0, -1400.0" in src3 and "POD_IN, POD_DEPTH, POD_T, POD_BACK = 44.0, 55.0, 2.4, 3.0" in src3
XWH = HC.XT; ws = HC.P.WALL_STAND ^ HC.box(-300, 300, -200, 200, -4.5, -1.0)
NOTCH_HW, NOTCH_D = 78.0, 135.0
notch = HC.box(-XWH, NOTCH_D - XWH, -NOTCH_HW, NOTCH_HW, -5, 0)
foot_in = ws ^ HC.box(-XWH, NOTCH_D - XWH, -200, 200, -5, 0); fb = foot_in.bounding_box()
foot_inner_y = min(abs(v[1]) for v in np.array(foot_in.to_mesh().vert_properties)[:, :3]) if foot_in.volume() > 0 else None
gh = HC.GONDOLA.bounding_box(); g2 = HC.GONDOLA + HC.GONDOLA.translate((0, 0, 6))
un = {k: r2(HC.gap(g2, mm)) for k, mm in dict(wall_stand=HC.P.WALL_STAND, unloader_fixed=HC.FIXED).items()}
N["shelf_notch"] = dict(width=2 * NOTCH_HW, from_wall=NOTCH_D, was=[152, 135], gondola_half_width=r2(gh[4]), clear_each_side=r2(NOTCH_HW - gh[4]), gondola_front_from_wall=r2(gh[3] + XWH), clear_in_front=r2(NOTCH_D - (gh[3] + XWH)),
                        wall_stand_foot_over_the_notch_cm2=r2((ws ^ notch).volume() / 3.0 / 100), foot_nearest_the_centre_line_in_the_notch_depth=r2(foot_inner_y), stand_screws="125 from the wall, 85 each side (handoff_check)",
                        notch_edge_to_screw_centre=r2(85.0 - NOTCH_HW), widest_notch_with_wood_under_all_the_foot=r2(2 * foot_inner_y) if foot_inner_y else None)
N["other_clearances"] = dict(stop_pod_to_gondola_path=r2(pod_edge - gh[4]), stop_pod_was=39.6, pod_numbers_found_in_g3_model=pod_ok, gondola_to_unloader_parked_and_6_up=un, gondola_to_sensor_brackets_parked=r2(HC.gap(HC.GONDOLA, HC.BRK)),
                             gondola_to_ski_towers_parked=r2(HC.gap(HC.GONDOLA, HC.SKI)))
okn = (ws ^ notch).volume() < 1 and NOTCH_HW - gh[4] >= 4.0 - 1e-6 and 85.0 - NOTCH_HW >= 6.0 and pod_ok and pod_edge - gh[4] >= 20 and min(un.values()) >= 3.0
chk("shelf notch for the longer gondola, unloader wall stand, STOP pod", okn,
    "Notch %.0f wide x %.0f from the wall (was 152 x 135): the gondola is %.0f wide and passes with %.1f each side and %.1f in front. Wall stand foot over the notch %.2f cm2; the foot comes to %.1f from the centre line, so the notch can be at most %.0f wide. "
    "Stand wood screws at 85 each side: %.1f from the notch edge to the screw centre (9 with the 152 notch). Gondola to the unloader wall stand and fixed parts, parked and 6 up: %s. STOP pod on the wall: %.1f clear of the gondola path (was 39.6). "
    "Ski towers %.1f and sensor brackets %.1f from the parked gondola"
    % (2 * NOTCH_HW, NOTCH_D, 2 * gh[4], NOTCH_HW - gh[4], NOTCH_D - (gh[3] + XWH), (ws ^ notch).volume() / 3.0 / 100, foot_inner_y, 2 * foot_inner_y, 85.0 - NOTCH_HW, un, pod_edge - gh[4], HC.gap(HC.GONDOLA, HC.SKI), HC.gap(HC.GONDOLA, HC.BRK)),
    basis="computed with ../handoff_check/hc_scene.py solids (read only); pod position read from ../bdt1_electronics_v3/g3_model.py; shelf material and screw size NV")

R["passed"] = sum(c["result"] == "PASS" for c in R["checks"]); R["failed"] = sum(c["result"] == "FAIL" for c in R["checks"])
json.dump(R, open(M.HERE + "/check_cart_mount.json", "w"), indent=1, default=str)
print("passed %d failed %d" % (R["passed"], R["failed"]))
