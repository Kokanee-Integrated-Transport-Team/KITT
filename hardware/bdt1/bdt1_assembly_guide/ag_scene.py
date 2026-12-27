"""Glacier Station unloader assembly guide: parts, parking places, steps and the frame list.
Geometry is read from the copy of the layout P3 model in _src (the bench set prints the P3 parts unchanged). Nothing outside this folder is written.
Axes as the model: x across the track (room side +x, wall side -x), y along the track, z up from the rail top, mm."""
import sys, os, io, math, contextlib
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
for _p in ("pusher_test_p3", "pusher_test", "pusher_test_g", "pusher_test_gk", "sensor_housings"): sys.path.insert(0, HERE + "/_src/" + _p)
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import make_train_lifter_p3 as P
from r3d_glow import Mesh, mat, MATS, Scene, cyl, box as rbox
A, LM = P.A, P.M
Manifold = P.Manifold

# ---------------- materials (colours of the P3 3D picture; bought parts in their own bright colours) ----------------
for name, col, kw in (("bench", (0.74, 0.75, 0.76), {}), ("ply", (0.80, 0.68, 0.48), {}), ("track", (0.36, 0.27, 0.19), {}), ("rail", (0.45, 0.46, 0.48), dict(spec=0.5, shin=50.0)),
                      ("stand", (0.78, 0.80, 0.83), {}), ("land", (0.86, 0.79, 0.62), {}), ("tower", (0.84, 0.86, 0.88), {}),
                      ("room", (0.30, 0.52, 0.82), {}), ("wall", (0.93, 0.62, 0.22), {}), ("steel", (0.62, 0.66, 0.70), dict(spec=0.6, shin=60.0)), ("dark", (0.20, 0.21, 0.23), {}),
                      ("car", (0.30, 0.42, 0.33), {}), ("can", (0.82, 0.84, 0.88), dict(spec=0.5, shin=40.0)), ("canlabel", (0.80, 0.25, 0.15), dict(spec=0.4, shin=40.0)), ("sw", (0.12, 0.12, 0.12), {}),
                      ("gauge", (0.55, 0.78, 0.55), {}), ("rod", (0.96, 0.04, 0.42), dict(spec=0.55, shin=50.0)), ("bush", (0.98, 0.80, 0.08), dict(spec=0.4, shin=40.0)),
                      ("collar", (0.10, 0.72, 0.30), dict(spec=0.4, shin=40.0)), ("brg", (0.55, 0.32, 0.85), dict(spec=0.4, shin=40.0)), ("pin", (0.10, 0.75, 0.85), dict(spec=0.5, shin=50.0)),
                      ("brass", (0.86, 0.62, 0.16), dict(spec=0.5, shin=40.0)), ("screw", (0.08, 0.08, 0.09), dict(spec=0.5, shin=40.0)), ("wscrew", (0.95, 0.45, 0.05), dict(spec=0.4, shin=40.0)),
                      ("pinion", (0.25, 0.26, 0.30), {})):
    mat(name, col, **kw)
RGB = lambda n: tuple(int(255 * v + 0.5) for v in MATS[n]["color"])


def mm(m, material):
    g = m.to_mesh(); return Mesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), **MATS[material])


def pack(meshes):
    sc = Scene(); sc.add(meshes); return sc.pack()


def head(p, axis, r, h, material="screw", shank=0.0, rs=1.5):
    """screw seen from outside: a head of radius r and height h standing on point p along axis, and a shank the other way"""
    p = np.asarray(p, float); a = np.asarray(axis, float)
    out = [cyl(p, p + a * h, r, material, n=14)]
    if shank: out.append(cyl(p - a * shank, p, rs, material, n=10))
    return out


TABLE, ZU = P.TABLE, P.ZU
XP, ZROD, ROD_Y = P.XP, P.ZROD, P.ROD_Y
G, SIDE = {}, {}                  # group name -> list of meshes in the assembled position at HOME; side that moves with the travel


def add(name, meshes, side=None):
    G[name] = meshes if isinstance(meshes, list) else [meshes]; SIDE[name] = side


# fixed surroundings
add("bench", rbox(-540.0, 500.0, -480.0, 250.0, ZU - 8.0, ZU, "bench"))
add("board", mm(P.BOARD, "ply"))
add("track", [mm(A.TRACK, "rail")] + [rbox(-14.0, 14.0, y - 1.6, y + 1.6, TABLE, TABLE + 1.5, "track") for y in np.arange(-122.0, 123.0, 8.0)])     # sleepers are a picture only (EST)
add("gauge", mm(P.GAUGE, "gauge")); add("ogauge", mm(P.OGAUGE, "gauge"))
# printed parts
add("room_stand", mm(P.ROOM_STAND, "stand")); add("wall_stand", mm(P.WALL_STAND, "land")); add("ramp", mm(P.BENCH_RAMP, "land")); add("tower", mm(P.TOWER, "tower"))
add("room_plate", mm(P.ROOM_PLATE, "room"), "room"); add("wall_plate", mm(P.WALL_PLATE, "wall"), "wall")
add("carr_r", mm(P.CARR_R, "room"), "room"); add("carr_w", mm(P.CARR_W, "wall"), "wall")
add("tie_a", mm(P.TIE, "stand")); add("tie_b", mm(P.MY(P.TIE), "stand"))
add("pinion", [mm(P.PINION, "pinion"), cyl((XP, 0, P.RACK_Z[0] - 8.4), (XP, 0, P.RACK_Z[0] - 2.0), 5.0, "steel", n=20)])          # with the 5 mm collar in its hub pocket
# bought parts
add("motor", mm(P.MOTOR, "dark"))
bush = lambda s, X: mm(P.rod_x(P.BRG_R, s * ROD_Y, ZROD, *X) - P.rod_x(P.ROD_R + 0.3, s * ROD_Y, ZROD, X[0] - 1, X[1] + 1), "bush")
add("bush_r", [bush(-1, P.HR_X), bush(1, P.HR_X)], "room"); add("bush_w", [bush(-1, P.HW_X), bush(1, P.HW_X)], "wall")
add("rod_a", cyl((P.ROD_X[0], -ROD_Y, ZROD), (P.ROD_X[1], -ROD_Y, ZROD), P.ROD_R, "rod", n=24)); add("rod_b", cyl((P.ROD_X[0], ROD_Y, ZROD), (P.ROD_X[1], ROD_Y, ZROD), P.ROD_R, "rod", n=24))
coll = lambda s: mm(P.rod_x(P.COLLAR_RO, s * ROD_Y, ZROD, *P.COLLAR_X) - P.rod_x(P.ROD_R + 0.1, s * ROD_Y, ZROD, P.COLLAR_X[0] - 1, P.COLLAR_X[1] + 1), "collar")
add("collar_a", coll(-1)); add("collar_b", coll(1))
add("brg", [mm(P.rod_z(P.ROLL_R, XP, s * P.YROLL, *P.ROLL_Z) - P.rod_z(2.5, XP, s * P.YROLL, P.ROLL_Z[0] - 1, P.ROLL_Z[1] + 1), "brg") for s in (-1, 1)])
add("m5", [m for s in (-1, 1) for m in [cyl((XP, s * P.YROLL, P.ROLL_Z[1]), (XP, s * P.YROLL, P.ROLL_Z[1] + 1.0), 4.85, "steel", n=18)] + head((XP, s * P.YROLL, P.ROLL_Z[1] + 1.0), (0, 0, 1), 4.4, 2.8, shank=20.0, rs=2.5)])
NH = A.NEMA_HOLES / 2
add("motor_screws", [m for sx in (-1, 1) for sy in (-1, 1) for m in head((XP + sx * NH, sy * NH, P.ZPAD - 1.8), (0, 0, 1), 2.7, 2.2, shank=6.0)])
add("pins_r", mm(P.pins(1), "pin"), "room"); add("pins_w", mm(P.pins(-1), "pin"), "wall")
# switches: body and a short lever stub toward the lug
sw = []
for k, m in P.SWITCHES.items():
    b = m.bounding_box(); sw.append(mm(m, "sw")); sy = 1 if b[1] > 0 else -1; xt = b[0] + 2.5 if b[0] > 0 else b[3] - 2.5
    sw.append(rbox(min(xt, xt + (4 if b[0] > 0 else -4)), max(xt, xt + (4 if b[0] > 0 else -4)), *sorted((sy * (88.0 + P.BUMP), sy * P.SW_DY[0])), b[2] + 1.5, b[5] - 1.5, "steel"))
add("switches", sw)
swsc = []
for k, m in P.SWITCHES.items():
    b = m.bounding_box(); sy = 1 if b[1] > 0 else -1; xc = (b[0] + b[3]) / 2
    for dx in (-A.SW_HOLE_SP / 2, A.SW_HOLE_SP / 2): swsc += head((xc + dx, sy * (88.0 + P.BUMP + A.SW_PRESS), b[5]), (0, 0, 1), 1.9, 1.4, "steel", shank=8.0, rs=1.0)
add("sw_screws", swsc)
add("beams", [cyl((44.0, -106.0, P.BEAM_ZC), (44.0, -112.5, P.BEAM_ZC), 2.6, "sw", n=12), cyl((-44.0, 106.0, P.BEAM_ZC), (-44.0, 112.5, P.BEAM_ZC), 2.6, "sw", n=12),
              cyl((P.REST_X, -74.5, P.ZB2), (P.REST_X, -79.0, P.ZB2), 2.6, "sw", n=12), cyl((P.REST_X, 74.5, P.ZB2), (P.REST_X, 79.0, P.ZB2), 2.6, "sw", n=12)])
# wood screws 3.5 x 16
EAR = dict(room_stand=[(46, 50), (46, -50), (75, 46), (75, -46)], wall_stand=[(-46, 50), (-46, -50), (-68, 85), (-68, -85)],
           ramp=[(P.LAND_END - 0.4 - 12, 50), (P.LAND_END - 0.4 - 12, -50), (P.STOP_X - 18, 88), (P.STOP_X - 18, -88)], tower=list(P.TW_EARS))
wsc = lambda pts: [m for x, y in pts for m in head((x, y, TABLE + P.BAR), (0, 0, 1), 3.6, 1.8, "wscrew", shank=14.0, rs=1.7)]
add("ws_stands", wsc(EAR["room_stand"] + EAR["wall_stand"] + EAR["ramp"])); add("ws_tower", wsc(EAR["tower"]))
# rod locks and tie bar screws, M3 x 8
LOCK_X = (P.TBLK_X[0] + 8.0, (P.WP_X[0] + P.WP_X[1]) / 2)
add("rod_locks", [m for x in LOCK_X for s in (-1, 1) for m in head((x, s * ROD_Y, P.HOUS_Z[1]), (0, 0, 1), 2.8, 2.0, shank=7.0)])
TIE_SX = ((P.WP_X[0] + P.WP_X[1]) / 2, P.TBLK_X[0] + 12.0); TIE_ZC = (P.TIE_Z[0] + P.TIE_Z[1]) / 2
add("tie_screws_a", [m for x in TIE_SX for m in head((x, P.TIE_Y[1], TIE_ZC), (0, 1, 0), 2.8, 2.0, shank=7.0)])
add("tie_screws_b", [m for x in TIE_SX for m in head((x, -P.TIE_Y[1], TIE_ZC), (0, -1, 0), 2.8, 2.0, shank=7.0)])
add("pin_screw", head((XP + 9.0, 0, P.RACK_Z[0] - 4.8), (1, 0, 0), 2.7, 2.2, shank=5.0))
# M3 inserts and M3 x 6 set screws: carriage bosses (from the track side) and plate lugs (from the rear)
BOSS_F, LUG_F = P.BR_X[0], P.LUG_REAR                      # 42 and 63 from the track centre
ins = lambda sx, xf, zs, d: [cyl((sx * (xf - d * 0.6), s * P.PIN_Y, z), (sx * (xf + d * 4.0), s * P.PIN_Y, z), 2.4, "brass", n=12) for s in (-1, 1) for z in zs]
stc = lambda sx, xf, zs, d: [cyl((sx * (xf - d * 1.4), s * P.PIN_Y, z), (sx * (xf + d * 3.0), s * P.PIN_Y, z), 1.5, "screw", n=10) for s in (-1, 1) for z in zs]
add("ins_cr", ins(1, BOSS_F, (66.0, 80.0), 1), "room"); add("ins_cw", ins(-1, BOSS_F, (66.0, 80.0), 1), "wall")
add("ins_pr", ins(1, LUG_F, (24.0, 33.0), -1), "room"); add("ins_pw", ins(-1, LUG_F, (24.0, 33.0), -1), "wall")
add("set_cr", stc(1, BOSS_F, (66.0, 80.0), 1), "room"); add("set_cw", stc(-1, BOSS_F, (66.0, 80.0), 1), "wall")
add("set_pr", stc(1, LUG_F, (24.0, 33.0), -1), "room"); add("set_pw", stc(-1, LUG_F, (24.0, 33.0), -1), "wall")
HD_X = P.FT + LM.SCREW_BACK; HD_Y = dict(room=sum(P.FING_Y["room"]) / 2, wall=sum(P.FING_Y["wall"]) / 2)
add("hold_r", [cyl((HD_X, s * HD_Y["room"], P.FING_Z[1] - 3.0), (HD_X, s * HD_Y["room"], P.FING_Z[1] + 1.6), 1.6, "screw", n=10) for s in (-1, 1)], "room")
add("hold_w", [cyl((-HD_X, s * HD_Y["wall"], P.FING_Z[1] - 3.0), (-HD_X, s * HD_Y["wall"], P.FING_Z[1] + 1.6), 1.6, "screw", n=10) for s in (-1, 1)], "wall")
# flat car and can (sizes of the car and the can are the model's; wheels are a picture only)
car = [mm(A.CAR, "car"), mm(A.STRIPS, "dark")]
for y in (-72, -52, 52, 72):
    for s in (-1, 1): car.append(cyl((s * 7.2, y, 5.0), (s * 9.6, y, 5.0), 5.0, "sw", n=14))
add("car", car)
_h, _r = A.CAN_L / 2, A.CAN_R
add("can", [cyl((0, -_h + 14, 0), (0, _h - 14, 0), _r, "canlabel", n=40), cyl((0, -_h, 0), (0, -_h + 14, 0), _r - 3.0, "can", r1=_r, n=40), cyl((0, _h - 14, 0), (0, _h, 0), _r, "can", r1=_r - 3.0, n=40)])

# ---------------- parking places on the bench before a part is used (offset from the assembled position) ----------------
def _bbox(name):
    V = np.concatenate([m.V for m in G[name]]); return V.min(0), V.max(0)


def park(name, x, y, z=None):
    lo, hi = _bbox(name); return np.array([x - (lo[0] + hi[0]) / 2, y - (lo[1] + hi[1]) / 2, (ZU - lo[2]) if z is None else z])


Z3 = np.zeros(3)
PARK = dict(wall_stand=park("wall_stand", -300, 40), ramp=park("ramp", -420, 40), room_stand=park("room_stand", 285, 40), tower=park("tower", 395, 40),
            carr_w=park("carr_w", -350, -335), carr_r=park("carr_r", -165, -335), wall_plate=park("wall_plate", -30, -335), room_plate=park("room_plate", 45, -335),
            rod_a=park("rod_a", 210, -255), rod_b=park("rod_b", 210, -280), tie_a=park("tie_a", 210, -315), tie_b=park("tie_b", 210, -335),
            pins_r=park("pins_r", 345, -335), pins_w=park("pins_w", 370, -335),
            collar_a=park("collar_a", 215, -385), collar_b=park("collar_b", 240, -385), brg=park("brg", 290, -390), pinion=park("pinion", 425, -265), motor=park("motor", 425, -335),
            gauge=park("gauge", 290, -205), ogauge=park("ogauge", 430, -425), car=np.array([0.0, -330.0, 0.0]), can=None)
at = lambda name, p: tuple(np.asarray(p, float) + PARK[name])
PARK["bush_r"] = PARK["carr_r"] + (62.0, 0, 0); PARK["bush_w"] = PARK["carr_w"] + (-62.0, 0, 0)
PARENT = dict(bush_r="carr_r", bush_w="carr_w", ins_cr="carr_r", ins_cw="carr_w", ins_pr="room_plate", ins_pw="wall_plate", motor="tower", motor_screws="tower", brg="tower", m5="tower")
START = ["bench", "board", "track"] + [k for k in PARK if PARK[k] is not None and k not in ("car",)]

# ---------------- steps ----------------
BLUE = (0, 60, 160)
HOVER = 150.0
def arc(p, q=Z3, lift=HOVER):
    p = np.asarray(p, float); q = np.asarray(q, float); zc = max(p[2], q[2]) + lift
    return [p, np.array([p[0], p[1], zc]), np.array([q[0], q[1], zc]), q]


def drop(d, q=Z3):
    return [np.asarray(q, float) + np.asarray(d, float), np.asarray(q, float)]


CAM_MAIN = ((60.0, -520.0, 440.0), (-12.0, 0.0, 22.0), 27.0)
CAM_ROD = ((120.0, -600.0, 330.0), (28.0, -10.0, 78.0), 27.0)
T31 = P.TMAX
STEPS = [
    dict(n=1, title="Bushings and inserts, on the bench",
         text="Press one LM8LUU bushing into each of the four housings: two per carriage, one per rod. Melt the 16 M3 brass inserts in: 8 in the carriage bosses (track side face), 8 in the plate lugs (rear face).",
         hw="4 x LM8LUU bushing (8 x 15 x 45)\n16 x M3 heat-set insert", cam=((-175.0, -900.0, 330.0), (-165.0, -335.0, 40.0), 26.0), ghost=("carr_r", "carr_w"),
         phases=[dict(moves=[("bush_r", [PARK["bush_r"], PARK["carr_r"]]), ("bush_w", [PARK["bush_w"], PARK["carr_w"]])]),
                 dict(moves=[("ins_cr", drop((-16, 0, 0), PARK["carr_r"])), ("ins_cw", drop((16, 0, 0), PARK["carr_w"])), ("ins_pr", drop((16, 0, 0), PARK["room_plate"])), ("ins_pw", drop((-16, 0, 0), PARK["wall_plate"]))])],
         tags=[(at("carr_r", (77.5, -98, 104)), "LM8LUU bushing, 4", (-10, 95), "bush"), (at("carr_w", (-37.5, -98, 104)), "LM8LUU bushing", (-150, 95), "bush"),
               (at("carr_r", (42, -80, 73)), "M3 inserts in the bosses, 8", (-210, 150), "brass"), (at("room_plate", (63, -80, 28)), "M3 inserts in the lugs, 8", (10, 80), "brass"),
               (at("carr_w", (10, 0, 113)), "wall carriage", (-120, -90), None), (at("carr_r", (60, 0, 118)), "room carriage", (-40, -100), None),
               (at("wall_plate", (-50, 40, 30)), "wall plate", (-40, -80), None), (at("room_plate", (50, 40, 30)), "room plate", (40, -60), None)]),
    dict(n=2, title="Stands on the board",
         text="Lay the setting gauge on the rails. Push the room stand and the wall stand against it and screw each down with 4 wood screws. Screw the bench ramp behind the wall stand with 4. Lift the gauge out.",
         hw="12 x wood screw 3.5 x 16\nsetting gauge (printed)", cam=CAM_MAIN, ghost=(),
         phases=[dict(moves=[("gauge", arc(PARK["gauge"], lift=60))]), dict(moves=[("room_stand", arc(PARK["room_stand"])), ("wall_stand", arc(PARK["wall_stand"])), ("ramp", arc(PARK["ramp"]))]),
                 dict(moves=[("ws_stands", drop((0, 0, 60)))]), dict(moves=[("gauge", arc(Z3, PARK["gauge"], lift=60))])],
         tags=[((67, -112, 0), "room stand", (40, 70), None), ((-70, -112, 30), "wall stand with the two rod posts", (-250, 60), None), ((-120, -70, 20), "bench ramp", (-170, 10), None),
               ((75, -46, 0), "wood screws, 12", (150, 20), "wscrew"), ((-68, -98, 105), "rod post", (-150, -60), None)]),
    dict(n=3, title="Switches and light beams",
         text="Screw the six lever switches to their pedestals, 2 x M2 x 10 each: HOME, IN and loop on each side. Beam 1: one half in the room stand post, one in the wall stand post. Beam 2: in the two ramp posts.",
         hw="6 x lever switch (2 HOME at least)\n12 x M2 x 10\n2 x IR break-beam pair", cam=((-20.0, -440.0, 560.0), (-35.0, 5.0, 15.0), 27.0), ghost=(),
         phases=[dict(moves=[("switches", drop((0, 0, 50))), ("beams", drop((0, 0, 50)))]), dict(moves=[("sw_screws", drop((0, 0, 40)))])],
         tags=[((68, 97, 26), "HOME room", (60, -50), None), ((49, 97, 36), "IN room", (-20, -70), None), ((68, -97, 26), "loop room", (60, 40), None),
               ((-68, 97, 26), "HOME wall", (-150, -60), None), ((-49, 97, 36), "IN wall", (-80, -90), None), ((-68, -97, 26), "loop wall", (-150, 80), None),
               ((44, -109, 55), "beam 1", (40, 70), None), ((P.REST_X, -77, P.ZB2), "beam 2", (-170, 10), None), ((-44, 109, 55), "beam 1", (-40, -80), None)]),
    dict(n=4, title="Plates on the stands",
         text="Set the room plate on the ribs of the room stand and the wall plate on the land of the wall stand. Both go in now: the tower covers the room plate in the next step.",
         hw="none", cam=CAM_MAIN, ghost=(),
         phases=[dict(moves=[("room_plate", arc(PARK["room_plate"])), ("wall_plate", arc(PARK["wall_plate"]))])],
         tags=[((50, -80, 40), "room plate", (70, 60), None), ((-50, -80, 40), "wall plate", (-170, 70), None)]),
    dict(n=5, title="Tower with motor and bearings",
         text="Motor under the tower deck, shaft up: 4 x M3 x 8 from above. One 625ZZ bearing on each post: M5 x 25 and washer. Lower the tower over the room plate and drive 4 wood screws through the holes in the deck.",
         hw="NEMA 17 motor\n4 x M3 x 8 (motor)\n2 x 625ZZ, 2 x M5 x 25, 2 x M5 washer\n4 x wood screw 3.5 x 16", cam=((390.0, -450.0, 420.0), (75.0, 0.0, 70.0), 30.0), ghost=("tower",), ghost_hold=(),
         phases=[dict(moves=[("tower", arc(PARK["tower"], (0, 0, 140.0), lift=40))]),
                 dict(moves=[("motor", [PARK["motor"], PARK["motor"] + (0, 0, 80), np.array([0.0, -170.0, 20.0]), np.array([0.0, 0.0, 20.0]), np.array([0.0, 0.0, 140.0])])]),
                 dict(moves=[("motor_screws", drop((0, 0, 45), (0, 0, 140.0))), ("brg", [PARK["brg"], PARK["brg"] + (0, 0, 260), np.array([0.0, 0.0, 200.0]), np.array([0.0, 0.0, 140.0])]), ("m5", drop((0, 0, 95), (0, 0, 140.0)))]),
                 dict(moves=[("tower", [np.array([0.0, 0.0, 140.0]), Z3])]), dict(moves=[("ws_tower", drop((0, 0, 110)))])],
         tags=[((XP + 21, -21, 45), "motor under the deck, shaft up", (90, 60), None), ((XP, -P.YROLL, 101), "625ZZ bearing, M5 x 25", (-250, -110), "brg"), ((XP + NH, -NH, 84), "M3 x 8, 4", (110, -40), None),
               ((134, -98, 96), "rod block", (60, -70), None), ((122, -74.5, 0), "wood screws, 4", (90, 60), "wscrew")]),
    dict(n=6, title="Carriages",
         text="Lower the wall carriage first: its long rack reaches over the track to the tower. Then lower the room carriage over it, with the tunnel in its beam over the wall rack. Each rack sits against its bearing. Hold both at rod height.",
         hw="none\n(4 thick packers on the tower deck,\nunder the room carriage housings, help)", cam=((40.0, -640.0, 430.0), (15.0, 0.0, 70.0), 30.0), ghost=(),
         phases=[dict(moves=[("carr_w", arc(PARK["carr_w"], lift=110))]), dict(moves=[("carr_r", arc(PARK["carr_r"], lift=110))])],
         tags=[((-40, -80, 113), "wall carriage, first", (-230, -90), None), ((60, -80, 118), "room carriage, second", (80, -110), None), ((20, -14, 113), "wall rack through the tunnel", (-120, -150), None)]),
    dict(n=7, title="The two steel rods",
         text="Push each 8 x 200 rod in from the back of the tower: tower block, room carriage bushing, the loose 8 mm collar, wall carriage bushing, then into the wall post until it stops. Lock each end with an M3 x 8 from above.",
         hw="2 x steel rod 8 x 200\n2 x 8 mm collar (left loose)\n4 x M3 x 8 (rod locks)", cam=CAM_ROD, ghost=("tower", "wall_stand", "carr_r", "carr_w"),
         phases=[dict(moves=[("collar_a", arc(PARK["collar_a"], (-10.0, 0, 0), lift=60)), ("collar_b", arc(PARK["collar_b"], (-10.0, 0, 0), lift=60))]),
                 dict(moves=[("rod_a", [PARK["rod_a"], PARK["rod_a"] + (0, 0, 130), np.array([235.0, 0.0, 30.0]), np.array([235.0, 0.0, 0.0])]), ("rod_b", [PARK["rod_b"], PARK["rod_b"] + (0, 0, 130), np.array([235.0, 0.0, 30.0]), np.array([235.0, 0.0, 0.0])])]),
                 dict(moves=[("rod_a", [np.array([235.0, 0.0, 0.0]), Z3]), ("rod_b", [np.array([235.0, 0.0, 0.0]), Z3])], n=16),
                 dict(moves=[("rod_locks", drop((0, 0, 40)))])],
         tags=[((35, -98, 96), "ROD 8 x 200", (-60, 110), "rod"), ((35, 98, 96), "ROD 8 x 200", (-40, -120), "rod"), ((10, -98, 104), "8 mm collar, loose", (-120, 60), "collar"),
               ((77, -98, 104), "bushing", (40, 90), "bush"), ((-37, -98, 104), "bushing", (-150, 110), "bush"), ((110, -98, 115), "M3 x 8 rod lock", (80, -60), None), ((-68, -98, 115), "M3 x 8 rod lock", (-190, -50), None),
               ((134, -98, 96), "rods go in here", (110, 30), None), ((-74, -98, 96), "blind hole in the wall post", (-270, 20), None)]),
    dict(n=8, title="Tie bars",
         text="Screw one tie bar to the outside of the rod blocks on each side of the track, 2 x M3 x 8 each. Check: with the pinion still off, both carriages slide from end to end by hand with no tight spot.",
         hw="4 x M3 x 8 (tie bars)", cam=((120.0, -620.0, 300.0), (28.0, -10.0, 78.0), 28.0), ghost=(),
         phases=[dict(moves=[("tie_a", [PARK["tie_a"], PARK["tie_a"] + (0, 0, 150), np.array([0.0, 60.0, 30.0]), Z3]), ("tie_b", [PARK["tie_b"], PARK["tie_b"] + (0, 0, 150), np.array([0.0, -60.0, 30.0]), Z3])]),
                 dict(moves=[("tie_screws_a", drop((0, 40, 0))), ("tie_screws_b", drop((0, -40, 0)))])],
         tags=[((30, -112, 107), "tie bar", (60, 120), None), ((TIE_SX[1], -114, TIE_ZC), "M3 x 8", (90, 60), None), ((TIE_SX[0], -114, TIE_ZC), "M3 x 8", (-130, 70), None), ((30, 112, 113), "tie bar", (-30, -110), None)]),
    dict(n=9, title="Pinion",
         text="Carriages back against their end blocks (HOME). Put the 5 mm collar in the pinion hub. Lower the pinion, hub down, onto the motor shaft between the two racks. Tighten the collar's M3 x 8 on the shaft flat.",
         hw="1 x pinion (printed)\n1 x 5 mm collar\n1 x M3 x 8", cam=((250.0, -330.0, 400.0), (72.0, 0.0, 96.0), 24.0), ghost=("carr_r", "carr_w"),
         phases=[dict(moves=[("pinion", [PARK["pinion"], PARK["pinion"] + (0, 0, 190), np.array([0.0, 0.0, 70.0]), Z3])]), dict(moves=[("pin_screw", drop((35, 0, 0)))])],
         tags=[((XP, 0, 103), "pinion, 14 teeth", (-60, -120), None), ((XP + 11, 0, 88), "M3 x 8 on the shaft flat", (120, 50), None), ((XP, -P.YROLL, 101), "bearing behind the wall rack", (-210, 110), "brg"),
               ((XP, P.YROLL, 101), "bearing behind the room rack", (60, -90), "brg")]),
    dict(n=10, title="Pins and plates",
         text="Drop the four 8 x 90 pins through the carriage bosses into the plate lugs. Set each plate at HOME with the outline gauge on the rails and a 3.0 spacer at the fingers. Tighten the 16 M3 x 6 set screws.",
         hw="4 x steel pin 8 x 90\n16 x M3 x 6 set screw, cup point\noutline gauge (printed)", cam=((30.0, -600.0, 330.0), (0.0, -20.0, 55.0), 28.0), ghost=("carr_r", "carr_w", "room_plate", "wall_plate"),
         phases=[dict(moves=[("pins_r", [PARK["pins_r"], PARK["pins_r"] + (0, 0, 250), np.array([0.0, 0.0, 110.0]), Z3]), ("pins_w", [PARK["pins_w"], PARK["pins_w"] + (0, 0, 250), np.array([0.0, 0.0, 110.0]), Z3])]),
                 dict(moves=[("ogauge", [PARK["ogauge"], PARK["ogauge"] + (0, 0, 60), np.array([0.0, -330.0, 0.0]), Z3])]),
                 dict(moves=[("set_cr", drop((-22, 0, 0))), ("set_cw", drop((22, 0, 0))), ("set_pr", drop((22, 0, 0))), ("set_pw", drop((-22, 0, 0)))]),
                 dict(moves=[("ogauge", [Z3, np.array([0.0, -330.0, 0.0]), PARK["ogauge"] + (0, 0, 60), PARK["ogauge"]])])],
         tags=[((52, -80, 60), "pin 8 x 90", (110, 20), "pin"), ((-52, -80, 60), "pin 8 x 90", (-200, 20), "pin"), ((42, -80, 73), "boss set screws, 2 per pin", (120, -110), None),
               ((-63, -80, 28), "lug set screws, 2 per pin", (-260, 90), None), ((63, -80, 28), "lug set screws", (130, 90), None)]),
    dict(n=11, title="Stop collars",
         text="Push the plates closed by hand to travel 31.0. Slide each rod collar against the two housings and tighten its set screw. The plate tips must be 3.5 apart. Open again.",
         hw="2 x 8 mm collar (fitted in step 7)", cam=CAM_ROD, ghost=("carr_r", "carr_w", "tower", "tie_a", "tie_b"),
         phases=[dict(moves=[], travel=(0.0, T31), n=14, hold=3000, tag=True), dict(moves=[], travel=(T31, 0.0), n=12, hold=700)],
         tags=[((20, -98, 104), "collar tight between the two housings", (-150, -140), "collar"), ((0, -75, 22), "tips 3.5 apart", (-60, 120), None)]),
    dict(n=12, title="Hold-down screws",
         text="Put a car at the station. Turn the four M3 x 10 set screws in the plate fingers down until each tip is 0.5 above the car side rail (feeler gauge).",
         hw="4 x M3 x 10 set screw, flat point", cam=((40.0, -470.0, 250.0), (0.0, -55.0, 28.0), 26.0), ghost=(),
         phases=[dict(moves=[("car", [PARK["car"], Z3])]), dict(moves=[("hold_r", drop((0, 0, 40))), ("hold_w", drop((0, 0, 40)))])],
         tags=[((HD_X, -HD_Y["room"], 25), "M3 x 10", (120, -70), None), ((-HD_X, -HD_Y["wall"], 25), "M3 x 10", (-170, -60), None), ((0, -93, 13), "flat car", (-40, 110), None)]),
]
NSTEP = len(STEPS)
INTRO = dict(title="All the parts", text="Printed parts from the three bench plates and the bought parts, laid out. The two steel rods are magenta in every picture.",
             cam=((-20.0, -1120.0, 760.0), (-20.0, -130.0, 0.0), 30.0),
             tags=[(at("rod_b", (30, 98, 100)), "2 steel rods 8 x 200", (-40, -70), "rod"), (at("tower", (95, 0, 113)), "room tower", (40, -80), None), (at("wall_stand", (-68, 0, 113)), "wall stand", (-120, -80), None),
                   (at("ramp", (-110, 0, 30)), "bench ramp", (-130, 60), None), (at("room_stand", (55, 60, 20)), "room stand", (-60, -120), None), (at("carr_w", (10, 0, 113)), "wall carriage", (-150, 70), None),
                   (at("carr_r", (60, 0, 118)), "room carriage", (-70, 120), None), (at("room_plate", (50, -60, 30)), "2 plates", (-190, 150), None), (at("pins_w", (-52, -80, 100)), "4 pins 8 x 90", (-20, 95), "pin"),
                   (at("collar_a", (20, -98, 104)), "2 collars", (-90, 80), "collar"), (at("brg", (XP, -27.6, 101)), "2 bearings 625ZZ", (-40, 100), "brg"),
                   (at("bush_r", (77.5, -98, 104)), "4 bushings LM8LUU", (-20, 150), "bush"), (at("pinion", (XP, 0, 103)), "pinion", (70, -60), None), (at("motor", (XP, 0, 80)), "motor", (80, 20), None),
                   (at("tie_b", (30, -110, 107)), "2 tie bars", (-150, 60), None), ((0, 60, 0), "board with track", (-70, -110), None)])
FINAL = dict(title="Assembled: one open and close cycle", text="The plates close, both edges lift the can off the flat car, and it rolls over the wall plate and down the bench ramp. Then the plates open to HOME.",
             tags=[])

# ---------------- frame list ----------------
ease = lambda u: 0.5 - 0.5 * math.cos(math.pi * min(max(u, 0.0), 1.0))
NFLY, NGLIDE, NORBIT = 9, 5, 56
DT_FLY, DT_HOLD, DT_ORBIT = 90, 3400, 130


def along(path, u):
    path = [np.asarray(p, float) for p in path]; L = [float(np.linalg.norm(b - a)) for a, b in zip(path[:-1], path[1:])]; tot = sum(L)
    if tot < 1e-9: return path[-1]
    s = u * tot
    for a, b, l in zip(path[:-1], path[1:], L):
        if s <= l or b is path[-1]: return a + (b - a) * (min(s / l, 1.0) if l > 0 else 1.0)
        s -= l
    return path[-1]


def cam_mix(a, b, u):
    return (tuple(np.asarray(a[0]) * (1 - u) + np.asarray(b[0]) * u), tuple(np.asarray(a[1]) * (1 - u) + np.asarray(b[1]) * u), a[2] * (1 - u) + b[2] * u)


_CYC, _CI = LM.cycle()


def cycle_at(u):
    """travel and can centre (x, z) through one cycle, u 0 to 1 over the model's cycle time"""
    o = _CYC[min(int(u * (len(_CYC) - 1)), len(_CYC) - 1)]; return float(o["travel"]), (float(o["can"][0]), float(o["can"][1]))


def build_frames():
    fr = []; cur = {k: (np.zeros(3) if k in ("bench", "board", "track") else np.array(PARK[k], float)) for k in START}
    def rec(step, cam, dur, travel=0.0, can=None, tagged=False, ghost=(), label=None):
        fr.append(dict(step=step, cam=cam, dur=dur, off={k: v.copy() for k, v in cur.items()}, travel=travel, can=can, tagged=tagged, ghost=tuple(ghost), label=label))
    cam = INTRO["cam"]; rec(0, cam, 3600, tagged=True, label="intro")
    attached = set(); cdx = -10.0
    for S in STEPS:
        for k in range(1, NGLIDE + 1): rec(S["n"], cam_mix(cam, S["cam"], ease(k / NGLIDE)), DT_FLY, ghost=S["ghost"] if k == NGLIDE else ())
        cam = S["cam"]; nph = len(S["phases"]); own = any("tag" in ph for ph in S["phases"])
        for pi, ph in enumerate(S["phases"]):
            n = ph.get("n", NFLY); tv = ph.get("travel", (0.0, 0.0)); moving = {m[0] for m in ph["moves"]}
            for k in range(1, n + 1):
                u = ease(k / n); t = tv[0] + (tv[1] - tv[0]) * u
                for name, path in ph["moves"]: cur[name] = along(path, u)
                for c, p in PARENT.items():                          # parts already fitted to a parent go with it
                    if c in attached and c not in moving and p in cur: cur[c] = cur[p].copy()
                if S["n"] == 11:                                     # the loose collars are pushed to their place by the wall carriage housings
                    cdx = max(cdx, min(0.0, P.HW_X[1] + t - P.COLLAR_X[0])); cur["collar_a"] = np.array([cdx, 0.0, 0.0]); cur["collar_b"] = np.array([cdx, 0.0, 0.0])
                last = k == n; tg = last and (ph.get("tag", False) if own else pi == nph - 1)
                rec(S["n"], cam, (ph.get("hold", DT_HOLD if pi == nph - 1 else DT_FLY) if last else DT_FLY), travel=t, tagged=tg, ghost=S.get("ghost_hold", S["ghost"]) if tg else S["ghost"], label=("hold%d" % S["n"]) if tg else None)
            for name, _ in ph["moves"]:
                if name in PARENT: attached.add(name)
    # final: can down onto the car, then one cycle seen from an orbiting camera
    R0, H0, TG = 640.0, 370.0, (-12.0, 0.0, 45.0)
    orb = lambda a: ((TG[0] + R0 * math.sin(a), TG[1] - R0 * math.cos(a), H0), TG, 27.0)
    a0 = math.radians(8.0)
    for k in range(1, NGLIDE + 2): rec(NSTEP + 1, cam_mix(cam, orb(a0), ease(k / (NGLIDE + 1))), DT_FLY)
    for k in range(1, 8): rec(NSTEP + 1, orb(a0), DT_FLY, can=(0.0, LM.CZ + 120.0 * (1 - ease(k / 7))))
    fr[-1]["dur"] = 1200
    NC = NORBIT // 2; a1 = math.radians(-64.0)                    # first half: one cycle seen from the front; second half: the rest of the orbit at HOME
    for k in range(1, NORBIT + 1):
        if k <= NC: u = k / NC; ang = a0 + (a1 - a0) * u; t, c = cycle_at(u)
        else: u = (k - NC) / (NORBIT - NC); ang = a1 + (a0 - 2 * math.pi - a1) * (u * u * (3 - 2 * u) * 0.35 + u * 0.65); t, c = cycle_at(1.0)
        rec(NSTEP + 1, orb(ang), DT_ORBIT, travel=t, can=c, label="final" if k == NORBIT else ("orbit%d" % k))
    fr[-1]["dur"] = 4000
    return fr
