"""Train pusher bench test, layout GK: layout G with a kerb on the ramp stand, hold-down fingers kept.

The ramp stand of layout G is replaced by a stand whose car-side edge is a fixed kerb 0.5 from the flank of the seated
can. The bar pushes the can, the can pivots up and over the kerb edge and rolls down a 5 degree ramp to the stop.
The sled is the layout G sled with the push face moved 3.5 toward the track (see the reach check for the reason).
Every other part is read from ../pusher_test_g/make_train_pusher_g.py and ../pusher_test/make_train_pusher_test.py
without change. Nothing here has been printed or tested.

Axes as layouts A and G: x across the track (0 = track centre, pusher on +x, ramp on -x), y along the track,
z up (0 = rail top), mm.

Run:  py make_train_pusher_gk.py            checks, STL, 3MF, slice
      py make_train_pusher_gk.py nofile     checks and STL only
      py make_train_pusher_gk.py sliceonly  3MF and slice only
"""
import sys, os, io, json, math, re, subprocess, zipfile, contextlib
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
DC = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(DC, "pusher_test")); sys.path.insert(0, os.path.join(DC, "pusher_test_g"))
import numpy as np, trimesh
from manifold3d import Manifold
import make_train_pusher_test as A
import make_train_pusher_g as G
from make_train_pusher_test import box, prism, prism_z, rod_y, rod_z, both, union, tri_window, gap, vol, tm

R, CZ, SEAT, DECK, W_CAN = A.CAN_R, A.CZ, A.SEAT, A.DECK, A.CAN_M * A.G
TABLE, BAR, BAR_Z, STROKE, OVER = A.TABLE, A.BAR, A.BAR_Z, A.STROKE, A.OVER
STOP_X, REST_X, TR, MU, FLANGE = A.STOP_X, A.REST_X, A.TR, A.MU, A.FLANGE
P_STRIP = np.array([-A.STRIP_OUT, A.STRIP_TOP])            # outer top edge of the strip on the ramp side
O_RAIL = np.array([-A.GAUGE_HALF, 0.0])                    # rail the car tips about

# ---------------- design choices, layout GK ----------------
KERB_GAP = 0.5                                             # kerb edge to the can flank, can seated and centred
KX = A.LIP_FACE                                            # -24.5: kerb edge, same place as the layout A lip face
KZ = CZ - math.sqrt((R + KERB_GAP) ** 2 - KX ** 2)         # kerb edge height above the rail, from the gap
rz = lambda x: KZ - (KX - x) * TR                          # ramp line behind the kerb edge, 5 degrees
DZ = rz(A.LIP_X) - A.ramp_z(A.LIP_X)                       # the ramp, stop, fences and ramp end switch are this much higher than in layout A
ADJ_IN, ADJ_OUT = 1.5, 2.5                                 # slots: stand can move 1.5 toward the track and 2.5 away
Y1, Y2, REC, WT = 48.0, 64.0, 3.0, 3.0                     # kerb wall: straight to +-48, lead-in to +-64, lead-in set back 3, wall 3 thick
EAR_Y = 72.0
PUSH_ADD = 3.5                                             # push face moved this far toward the track on the sled
FACE_HOME = A.FACE_HOME - PUSH_ADD                         # 41.5
CORNERS = ((0.0, A.CONTACT_Z), (1.5, BAR_Z[1]))            # push face corners that can touch the can: (x behind the face, z)
ZH3 = rz(REST_X) - A.SW_PRESS                              # ramp end switch hole line, same relation to the ramp as layout A
SW3 = box(A.SW3_X[0], A.SW3_X[1], -3.2, 3.2, ZH3 - (A.SW_H - A.SW_TOP), ZH3 + A.SW_TOP)
GAUGE_L = 40.0                                             # train outline gauge, length along the track


# ---------------- printed parts ----------------
def slot_ear(x, y):
    """Screw ear with a slot across the track. The screw is at x when the stand is at its nominal place. Notch = nominal."""
    a, b = x - ADJ_IN, x + ADJ_OUT; z = (TABLE, TABLE + BAR)
    m = box(a, b, y - 5.5, y + 5.5, *z) + Manifold.cylinder(BAR, 5.5).translate((a, y, TABLE)) + Manifold.cylinder(BAR, 5.5).translate((b, y, TABLE))
    m -= box(a, b, y - 2.1, y + 2.1, TABLE - 1, TABLE + BAR + 1) + Manifold.cylinder(BAR + 2, 2.1).translate((a, y, TABLE - 1)) + Manifold.cylinder(BAR + 2, 2.1).translate((b, y, TABLE - 1))
    s = 1 if y > 0 else -1
    return m - box(x - 0.5, x + 0.5, y + s * 4.5, y + s * 6.5, TABLE - 1, TABLE + BAR + 1)


def make_ramp_k():
    side = [(KX, TABLE), (KX, KZ + 1), (STOP_X, rz(STOP_X) + 1), (STOP_X, 34 + DZ), (STOP_X - 5, 34 + DZ), (STOP_X - 5, 12 + DZ), (-139, 0), (-139, TABLE)]
    m = both(lambda s: prism(side, s * A.PLATE_Y - 2, s * A.PLATE_Y + 2))                                         # two side plates the can rolls on
    plan = [(KX, -Y1), (KX, Y1), (KX - REC, Y2), (KX - REC - WT, Y2), (KX - WT, Y1), (KX - WT, -Y1), (KX - REC - WT, -Y2), (KX - REC, -Y2)]
    m += prism_z(plan, TABLE, KZ + 2)                                                                             # kerb wall with lead-ins
    m -= prism([(KX + 5, rz(KX + 5)), (STOP_X, rz(STOP_X)), (STOP_X, KZ + 6), (KX + 5, KZ + 6)], -80, 80)         # one cut: plates and wall top on the ramp line
    gus = [(KX - 1.5, TABLE), (KX - 1.5, KZ - 1.5), (KX - 24, TABLE + BAR), (KX - 24, TABLE)]
    m += both(lambda s: prism(gus, s * 46.0, s * 48.4))                                                           # gussets behind the wall ends
    fence = [(-40, TABLE), (-40, 30 + DZ), (STOP_X - 5, 30 + DZ), (STOP_X - 5, TABLE)]
    for s in (-1, 1):
        y0, y1 = sorted((s * A.FENCE_Y[0], s * A.FENCE_Y[1]))
        f = prism(fence, y0, y1)
        for a in (-118, -79): f -= tri_window(a, a + 34, TABLE + BAR + 0.4, y0 - 1, y1 + 1)
        m += f
    for a, b, hy in ((KX - 5, KX, EAR_Y), (-84, -79, A.FENCE_Y[1]), (-139, -133, EAR_Y)): m += box(a, b, -hy, hy, TABLE, TABLE + BAR)
    sp = box(-92, -64, 3.2, 5.6, TABLE, ZH3 + 5.0)                                                                # ramp end switch plate, slots up and down
    c = (A.SW3_X[0] + A.SW3_X[1]) / 2
    for x in (c - A.SW_HOLE_SP / 2, c + A.SW_HOLE_SP / 2):
        sp -= rod_y(1.4, x, ZH3 - 2, 2, 7) + rod_y(1.4, x, ZH3 + 2, 2, 7) + box(x - 1.4, x + 1.4, 2, 7, ZH3 - 2, ZH3 + 2)
    m += sp + box(-92, -64, 0, 8, TABLE, TABLE + BAR)
    for x in (-34.0, -134.0):
        for s in (-1, 1): m += slot_ear(x, s * EAR_Y)
    return m


def make_sled_k():
    """Layout G sled with a 3.5 thick pad on the push face between the fingers. Same contact corner and chamfer shape."""
    f = A.FACE_HOME; f2 = FACE_HOME
    m = G.SLED + box(f2, f + 1.6, -A.FING_Y[0], A.FING_Y[0], *BAR_Z)
    return m - prism([(f2 - 1, A.CONTACT_Z), (f2 - 1, 33), (f2 + 1.5, 33), (f2 + 1.5, 32), (f2, A.CONTACT_Z)], -A.FING_Y[0], A.FING_Y[0])


def make_outline_gauge():
    """Train outline 45 x 80 as a hollow frame that sits on the rails, with a lug between them."""
    h, w, L = A.OUT_W / 2, 2.0, GAUGE_L / 2
    m = box(-h, h, -L, L, 0, A.OUT_H) - box(-h + w, h - w, -L - 1, L + 1, w, A.OUT_H - w)
    m += box(-h, h, -L, L, 39, 41) + box(-8.15, 8.15, -L, L, -1.5, 0)
    return m - box(-0.5, 0.5, -L - 1, L + 1, A.OUT_H - 0.6, A.OUT_H + 1)                                        # centre mark on top


def make_feeler():
    """Kerb gap feeler, steps 0.5, 1.0 and 1.5 as drawn (0.44, 0.92 and 1.40 as layers, EST)."""
    return box(0, 12, 0, 25, 0, 0.5) + box(0, 12, 25, 50, 0, 1.0) + box(0, 12, 50, 75, 0, 1.5)


RAMPK, SLEDK, OGAUGE, FEELER = make_ramp_k(), make_sled_k(), make_outline_gauge(), make_feeler()
sled_at = lambda t: SLEDK.translate((-t, 0, 0))
FINGERS = SLEDK ^ (box(0, 60, 66.0, 77, 0, 40) + box(0, 60, -77, -66.0, 0, 40))
PARTS = dict(ramp_stand_k=RAMPK, sled_gk=SLEDK, outline_gauge=OGAUGE, kerb_feeler=FEELER)
NAMES = dict(ramp_stand_k="Ramp stand with kerb", sled_gk="Push bar sled GK", outline_gauge="Train outline gauge 45 x 80", kerb_feeler="Kerb gap feeler")
CHANGED = dict(ramp_stand_k="new, replaces the layout A ramp stand", sled_gk="layout G sled, push face 3.5 nearer the track", outline_gauge="new", kerb_feeler="new")
HOW = dict(ramp_stand_k="As used", sled_gk="Top face down, fingers and teeth up", outline_gauge="On its end, the 45 x 80 outline on the plate", kerb_feeler="Flat")
POSE = dict(ramp_stand_k=lambda m: m, sled_gk=G.FLIPX, kerb_feeler=lambda m: m, outline_gauge=lambda m: m.transform([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0]]))
SAME_AS_G = dict(pusher_base_g=G.BASE, motor_bracket=G.BRACKET, keeper=G.KEEPER, pinion_14=G.PINION, sensor_mast=G.MAST, setting_gauge=G.GAUGE, cover=G.COVER)


def print_pose(k, m):
    m = POSE[k](m); b = m.bounding_box(); m = m.translate((-b[0], -b[1], -b[2]))
    return m.set_tolerance(1e-4).simplify(1e-4)


# ---------------- the can path and the forces ----------------
class Path:
    """Centre of a can that rests on the strips, the kerb edge and the ramp, for a kerb edge at (kx, kz)."""
    def __init__(self, kx=KX, kz=KZ):
        self.kx, self.kz = kx, kz
        xs = np.linspace(A.STRIP_IN, A.STRIP_OUT, 60)
        pts = [(-x, A.strip_z(x)) for x in xs] + [(x, A.strip_z(x)) for x in xs]
        self.n_strip = len(pts)
        pts += [(x, kz - (kx - x) * TR) for x in np.arange(kx, STOP_X + (kx - KX) - 0.01, -0.1)]
        self.T = np.array(pts)
        self.xs = np.arange(0.0, REST_X + (kx - KX), -0.02)
        dx = self.xs[:, None] - self.T[None, :, 0]
        h = np.where(np.abs(dx) < R, self.T[None, :, 1] + np.sqrt(np.maximum(R * R - dx * dx, 0)), -1e9)
        self.zs, self.sup = h.max(axis=1), h.argmax(axis=1)

    def z(self, x): return float(np.interp(-x, -self.xs, self.zs))

    def for_face(self, face):
        """Can centre x, and the bar corner that touches it, with the push face at `face`. None if the bar has not reached the can."""
        d = np.min([np.hypot(self.xs - (face + cx), self.zs - cz) - R for cx, cz in CORNERS], axis=0)
        i = int(np.argmax(d >= 0))
        if i == 0 and d[0] >= 0: return None
        k = int(np.argmin([math.hypot(self.xs[i] - (face + cx), self.zs[i] - cz) for cx, cz in CORNERS]))
        return i, k


cr = lambda a, b: a[0] * b[1] - a[1] * b[0]
F0 = math.sqrt(R ** 2 - (CZ - A.CONTACT_Z) ** 2)           # push face position at first contact with a seated, centred can


def forces(path, face_home=FACE_HOME, mu=MU):
    """Quasi static push, car not tipped. The can pivots on its support point S (strip edge, then kerb edge); the bar corner slides on the can (friction mu)."""
    rows = []; Wv = np.array([0.0, -W_CAN])
    for face in np.arange(F0 - 0.02, face_home - STROKE - 1e-9, -0.1):
        r = path.for_face(face)
        if r is None: continue
        i, k = r; c = np.array([path.xs[i], path.zs[i]]); q = np.array([face + CORNERS[k][0], CORNERS[k][1]]); S = path.T[path.sup[i]]
        row = dict(face=float(face), travel=float(face_home - face), xc=float(c[0]), zc=float(c[1]), corner=k, contact_z=float(q[1]),
                   below_centre_deg=float(math.degrees(math.asin(min((c[1] - q[1]) / R, 1.0)))))
        if c[0] <= path.kx:
            row.update(phase="ramp", push=0.0, bar_down=0.0); rows.append(row); continue
        n = (c - q) / np.linalg.norm(c - q); t = np.array([-n[1], n[0]])
        vq = np.array([-(q[1] - S[1]), q[0] - S[0]])                                            # motion of the can surface at the bar corner as the can turns about S
        if t @ vq < 0: t = -t
        d = n - mu * t; den = cr(q - S, d)
        if abs(den) < 1e-9: continue
        Nq = -cr(c - S, Wv) / den
        Fq = Nq * d; Fs = -(Wv + Fq)                                                            # on the can at the bar corner and at S
        row.update(push=float(-Fq[0]), bar_down=float(Fq[1]), Nq=float(Nq))
        if path.sup[i] < path.n_strip:
            car = -Fs
            row.update(phase="strip", car_down=float(-car[1]), car_side=float(-car[0]), M_over=float(cr(S - O_RAIL, car)))
        else:
            nk = (c - S) / np.linalg.norm(c - S); tk = np.array([-nk[1], nk[0]])
            row.update(phase="kerb", kerb_N=float(Fs @ nk), kerb_T=float(Fs @ tk), mu_needed=float(abs(Fs @ tk) / max(Fs @ nk, 1e-9)), car_down=0.0, M_over=0.0)
        rows.append(row)
    return rows


M_REST = A.M_CAR * A.G * A.GAUGE_HALF                      # N.mm, car weight about the rail


def wheel_lift_free(path, face):
    """No fingers: the car tips about the ramp side rail until the can, riding on the strip edge and against the bar corner, meets the kerb edge."""
    K = np.array([path.kx, path.kz]); Q = np.array([face, A.CONTACT_Z]); v = P_STRIP - O_RAIL

    def g(phi):
        c, s = math.cos(phi), math.sin(phi); P = O_RAIL + np.array([v[0] * c - v[1] * s, v[0] * s + v[1] * c])
        d = Q - P; L = np.linalg.norm(d); h = math.sqrt(max(R * R - (L / 2) ** 2, 0)); nrm = np.array([-d[1], d[0]]) / L
        C = max(((P + Q) / 2 + h * nrm, (P + Q) / 2 - h * nrm), key=lambda p: p[1])
        return np.linalg.norm(C - K) - R
    if g(0.0) <= 0: return 0.0
    if g(0.25) > 0: return 99.0
    lo, hi = 0.0, 0.25
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if g(mid) > 0 else (lo, mid)
    return 2 * A.GAUGE_HALF * math.sin(hi)


def case(gap_mm, NG, lower=False):
    """Numbers for one kerb gap. The gap is changed by sliding the stand across the track (kerb height stays), or, lower=True, by a lower kerb at the same place."""
    kx, kz = (KX, CZ - math.sqrt((R + gap_mm) ** 2 - KX ** 2)) if lower else (-math.sqrt((R + gap_mm) ** 2 - (CZ - KZ) ** 2), KZ)
    p = Path(kx, kz); F = forces(p)
    strip = [r for r in F if r["phase"] == "strip"]; kerb = [r for r in F if r["phase"] == "kerb"]; top = [r for r in F if r["phase"] == "ramp"]
    onset = next((r for r in strip if r["M_over"] > M_REST), None)
    lift = wheel_lift_free(p, onset["face"]) if onset else 0.0
    i_ext, _ = p.for_face(FACE_HOME - STROKE); i_g, _ = p.for_face(A.FACE_HOME - STROKE)
    d = dict(gap=gap_mm, stand_shift=KX - kx, kerb_x=kx, kerb_z=kz, outline_gap=-kx - A.OUT_W / 2,
             can_gap_centred=math.hypot(kx, CZ - kz) - R, can_gap_1p5_toward=math.hypot(-1.5 - kx, CZ - kz) - R, can_gap_1p5_away=math.hypot(1.5 - kx, CZ - kz) - R,
             first_contact_travel=FACE_HOME - F0, takeover_travel=kerb[0]["travel"] if kerb else None, travel_on_strip=(kerb[0]["travel"] - (FACE_HOME - F0)) if kerb else None,
             top_travel=top[0]["travel"] if top else None, past_top_at_extended=kx - float(p.xs[i_ext]), past_top_at_extended_G_sled=kx - float(p.xs[i_g]),
             push_peak=max(r["push"] for r in F), push_peak_strip=max(r["push"] for r in strip), push_peak_kerb=max(r["push"] for r in kerb), bar_down_peak=max(r["bar_down"] for r in F),
             mu_kerb_needed=max(r["mu_needed"] for r in kerb), kerb_load_peak=max(r["kerb_N"] for r in kerb),
             M_over_peak=max(r["M_over"] for r in strip), car_down_peak=max(r["car_down"] for r in strip), hold_down_force=(max(r["M_over"] for r in strip) - M_REST) / (A.RAIL_IN / 2 + 0.5 + A.GAUGE_HALF),
             lift_no_fingers=lift, lift_fingers_as_printed=min(lift, NG["wheel_lift_worst_mm"]), lift_fingers_gap_0p2=min(lift, NG["wheel_lift_gap_set_0p2_mm"]),
             centre_rise=kz + R - CZ, contact_deg_start=kerb[0]["below_centre_deg"] if kerb else None, contact_deg_top=top[0]["below_centre_deg"] if top else None)
    return d, p, F


# ---------------- checks ----------------
G_KEEP = ("fixed parts do not overlap", "sled clears every fixed part", "keeper clearance", "rack and pinion", "rack teeth", "sled passes over the car", "pusher at HOME: every part is outside",
          "no fixed part of the pusher", "nothing is under", "HOME and EXTENDED", "hard stops", "setting gauge", "hand access", "assembly from above", "sled centre of mass", "height above the rail", "bracket accepts")


def checks():
    rows, what_if = [], []
    C = lambda name, ok, note, to=None: ((rows if to is None else to).append((name, bool(ok), note)), print(("PASS  " if ok else "FAIL  ") + name + ": " + note))
    fmt = lambda d: ", ".join("%s %.2f" % (k, v) for k, v in sorted(d.items(), key=lambda kv: kv[1]))
    # ---- layout G checks, run again on the GK solids ----
    G.SLED, G.RAMP = SLEDK, RAMPK; G.SWITCHES = dict(G.SWITCHES, **{"RAMP END": SW3})
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): g_rows, NG = G.checks()
    for name, ok, note in g_rows:
        if name.startswith(G_KEEP): C("G: " + name, ok, note)
    dropped = [n for n, _, _ in g_rows if not n.startswith(G_KEEP)]
    N = dict(g=NG, g_checks_replaced=dropped)
    N.update(kerb_x=KX, kerb_z=KZ, kerb_above_can_bottom=KZ - SEAT, ramp_raised_by=DZ, face_home=FACE_HOME, push_add=PUSH_ADD, adj_in=ADJ_IN, adj_out=ADJ_OUT, ramp_end_switch_hole_line=ZH3,
             stop_top=34 + DZ, fence_top=30 + DZ, ramp_at_rest_x=rz(REST_X))
    d0, p0, F0rows = case(KERB_GAP, NG)
    N["nominal"] = d0
    fixed_p = dict(base=G.BASE, bracket=G.BRACKET, keeper=G.KEEPER, motor=G.MOTOR, mast=G.MAST, sw_home=G.SWITCHES["HOME"], sw_ext=G.SWITCHES["EXTENDED"], cover=G.COVER, pinion=G.PINION)
    allp = dict(fixed_p, sled_at_home=sled_at(0), ramp_stand=RAMPK, sw_ramp=SW3)
    # ---- kerb ----
    C("kerb edge is %.1f from the flank of the seated can" % KERB_GAP, abs(gap(RAMPK, A.can_at(0, CZ), 20) - KERB_GAP) < 0.05,
      "measured on the solids %.2f; kerb edge at x = %.1f, %.2f above the rail, %.2f above the lowest point of the can; ramp, stop, fences and ramp end switch %.2f higher than in layout A"
      % (gap(RAMPK, A.can_at(0, CZ), 20), KX, KZ, KZ - SEAT, DZ))
    # ---- train outline ----
    g_out = {k: gap(m, A.OUTLINE, 80) for k, m in allp.items()}
    ylen = (min(m.bounding_box()[1] for m in allp.values()), max(m.bounding_box()[4] for m in allp.values()))
    g_in = gap(RAMPK.translate((ADJ_IN, 0, 0)), A.OUTLINE, 80)
    C("every part is outside the train outline %.0f x %.0f (EST) over the whole station, stand at its nominal place" % (A.OUT_W, A.OUT_H), min(g_out.values()) >= 1.9,
      "station is y = %.0f to %.0f; outline taken from y = -300 to 300; smallest gap %.2f (%s); all: %s" % (*ylen, min(g_out.values()), min(g_out, key=g_out.get), fmt(g_out)))
    C("kerb stays outside the train outline with the stand at the track end of its slots", g_in >= 0.4, "stand moved %.1f toward the track: kerb %.2f from the outline. Run the outline gauge again after any move" % (ADJ_IN, g_in))
    N["outline_gaps"], N["outline_gap_at_slot_end"] = g_out, g_in
    b = OGAUGE.bounding_box(); gv, gg = 0.0, 99.0; others = union([m for m in allp.values()])
    for y in np.arange(-140, 140.1, 10.0):
        t = OGAUGE.translate((0, float(y), 0)); gv = max(gv, vol(t, others)); gg = min(gg, gap(t, others, 30))
    C("train outline gauge is %.0f x %.0f, sits on the rails and passes through the station" % (A.OUT_W, A.OUT_H),
      abs(b[3] - b[0] - A.OUT_W) < 1e-6 and abs(b[5] - A.OUT_H) < 1e-6 and vol(OGAUGE, A.TRACK) < 0.01 and gap(OGAUGE, A.TRACK, 5) < 0.01 and gv < 0.01 and gg >= 1.9,
      "gauge %.1f wide, top %.1f above the rail, %.0f long, lug %.1f wide between rails %.1f apart; slid from y = -140 to 140 in the model: overlap %.2f mm3, smallest gap %.2f"
      % (b[3] - b[0], b[5], GAUGE_L, 16.3, 2 * A.GAUGE_HALF, gv, gg))
    # ---- can riding past on a car ----
    sweep = lambda dx: rod_y(R, dx, CZ, -300, 300) + box(dx - A.CAR_W / 2, dx + A.CAR_W / 2, -300, 300, DECK - 3, DECK + A.RAIL_H + 0.75)
    g_can = {dx: {k: gap(m, sweep(dx), 80) for k, m in allp.items()} for dx in (0.0, 1.5, -1.5)}
    oth = {dx: {k: v for k, v in g_can[dx].items() if k != "ramp_stand"} for dx in g_can}
    lo = min(min(o.values()) for o in oth.values())
    C("every part except the kerb clears a can riding past on a car, can centred and 1.5 off centre each way", lo >= 3.0,
      "smallest gap %.2f; centred: %s; 1.5 toward the pusher: %s; 1.5 toward the kerb: %s" % (lo, fmt(oth[0.0]), fmt(oth[1.5]), fmt(oth[-1.5])))
    C("kerb clears a can riding past, can centred", g_can[0.0]["ramp_stand"] >= KERB_GAP - 0.05, "kerb gap %.2f. This is the smallest gap in the station, by design" % g_can[0.0]["ramp_stand"])
    C("kerb clears a can riding past, can 1.5 off centre toward the pusher", g_can[1.5]["ramp_stand"] >= KERB_GAP, "%.2f" % g_can[1.5]["ramp_stand"])
    mouth = math.hypot(-1.5 - (KX - REC), CZ - rz(KX - REC)) - R
    C("kerb clears a can riding past, can 1.5 off centre toward the kerb", g_can[-1.5]["ramp_stand"] > 0.05,
      "NO: the can is %.2f inside the straight kerb edge (gap on the solids %.2f, overlap %.0f mm3). Any can more than %.2f off centre toward the kerb touches it. The lead-ins are %.1f wider (%.2f clear of this can at their ends, taper %.1f degrees over %.0f) so the can end is guided in and pushed %.2f back, not caught"
      % (-d0["can_gap_1p5_toward"], g_can[-1.5]["ramp_stand"], vol(RAMPK, sweep(-1.5)), d0["can_gap_centred"] * (R + KERB_GAP) / -KX, REC, mouth, math.degrees(math.atan(REC / (Y2 - Y1))), Y2 - Y1, -d0["can_gap_1p5_toward"] * (R + KERB_GAP) / -KX))
    C("lead-in ends are clear of a can 1.5 off centre toward the kerb", mouth >= 1.0, "%.2f at y = +-%.0f; straight kerb from y = -%.0f to %.0f; can is %.0f long" % (mouth, Y2, Y1, Y1, A.CAN_L))
    N["can_riding_gaps"] = {str(k): v for k, v in g_can.items()}; N["lead_in_mouth_gap_1p5"] = mouth
    # ---- can path on the solids ----
    still = dict(ramp_stand=RAMPK, car=A.CAR, strips=A.STRIPS, mast=G.MAST); wv = {k: 0.0 for k in list(still) + ["sled"]}; mg = dict(mast=99.0, fingers=99.0, sw_ramp=99.0); steps = 0; released = None
    for t in np.arange(0.0, STROKE + 1e-6, 0.5):
        r = p0.for_face(FACE_HOME - t); x = 0.0 if r is None else float(p0.xs[r[0]])
        c = A.can_at(x, p0.z(x)); s = sled_at(float(t)); steps += 1
        wv["sled"] = max(wv["sled"], vol(c, s))
        for k, m in still.items(): wv[k] = max(wv[k], vol(c, m))
        mg["mast"] = min(mg["mast"], gap(c, G.MAST, 40)); mg["fingers"] = min(mg["fingers"], gap(c, FINGERS.translate((-float(t), 0, 0)), 40))
        if x <= KX - 0.5: released = (float(t), x); break
    x_ext = float(p0.xs[p0.for_face(FACE_HOME - STROKE)[0]])
    for x in np.arange(released[1], REST_X - 1e-6, -1.0).tolist() + [REST_X]:
        c = A.can_at(x, p0.z(x)); steps += 1
        wv["sled"] = max(wv["sled"], vol(c, sled_at(released[0])), vol(c, sled_at(STROKE)) if x <= x_ext - 0.2 else 0.0)
        for k, m in still.items(): wv[k] = max(wv[k], vol(c, m))
        mg["mast"] = min(mg["mast"], gap(c, G.MAST, 40)); mg["sw_ramp"] = min(mg["sw_ramp"], gap(c, SW3, 40))
    C("can path, from rest over the kerb and down the ramp to the stop, does not pass through the bar, fingers, car, strips, mast or stand (%d positions, bar at the matching travel)" % steps, sum(wv.values()) < 2.0,
      "largest overlaps mm3: %s (contact, numerical). Smallest gaps: sensor mast %.2f, fingers %.2f (along the track, can centred on the car), ramp end switch body %.2f. Can leaves the bar at travel %.1f"
      % (fmt(wv), mg["mast"], mg["fingers"], mg["sw_ramp"], released[0]))
    N["path_overlaps"], N["path_gaps"], N["release_travel"] = wv, mg, released[0]
    c = A.can_at(REST_X, p0.z(REST_X))
    C("ramp end switch body is below the can at rest", gap(c, SW3, 20) > 0.3, "body top %.2f below the can (layout A and G: 0.83); hole line %.2f above the rail, %.2f higher than layout A" % (gap(c, SW3, 20), ZH3, ZH3 - A.ZH3))
    # ---- fingers ----
    tip_c = FACE_HOME - d0["first_contact_travel"] - (A.FING_LEAD - PUSH_ADD)
    C("fingers are over the car side rail before the bar touches the can", tip_c <= A.RAIL_IN / 2 - 2, "bar touches the can after %.1f of travel (layout G: %.1f); finger tip is then at x = %.2f, side rail at %.2f to %.2f. Finger tips are where layout G has them"
      % (d0["first_contact_travel"], NG["first_contact_travel"], tip_c, A.RAIL_IN / 2, A.RAIL_IN / 2 + 1))
    C("fingers do not touch the can as it rises", mg["fingers"] >= 3.0 and wv["sled"] < 1.0, "can end to finger %.2f along the track, can centred on the car, as layout G. A car more than %.1f out of place along the track puts the can end under a finger"
      % (mg["fingers"], mg["fingers"]))
    N["finger_tip_at_contact"] = tip_c
    wk, mk = 0.0, 99.0
    for dx in (ADJ_IN, 0.0, -ADJ_OUT):
        st = RAMPK.translate((dx, 0, 0))
        for t in np.arange(0.0, STROKE + OVER + 1e-6, 2.0): wk = max(wk, vol(sled_at(float(t)), st)); mk = min(mk, gap(sled_at(float(t)), st, 20))
    C("sled and fingers clear the kerb stand at every slot setting, HOME to the hard stop", wk < 0.01 and mk >= 1.0, "largest overlap %.2f mm3, smallest gap %.2f (finger beside the lead-in end)" % (wk, mk))
    N["sled_to_stand_gap_all_settings"] = mk
    # ---- bar contact and reach ----
    kerb = [r for r in F0rows if r["phase"] == "kerb"]
    C("bar contact on the can through the lift", True, "contact at the top front corner of the bar, %.1f above the rail, then at the top of the chamfer, %.1f; that is %.0f degrees below the can centre at takeover and %.0f at the top of the kerb. Can centre rises %.2f. Bar travel %.1f from first contact to the top of the kerb (%.1f of the %.0f stroke)"
      % (A.CONTACT_Z, BAR_Z[1], d0["contact_deg_start"], d0["contact_deg_top"], d0["centre_rise"], d0["top_travel"] - d0["first_contact_travel"], d0["top_travel"], STROKE))
    C("stroke takes the can at least 3 past the top of the kerb", d0["past_top_at_extended"] >= 3.0, "at EXTENDED a can still against the bar has its centre %.2f past the kerb edge (top of the kerb reached at travel %.1f of %.0f). With the layout G sled unchanged: %.2f"
      % (d0["past_top_at_extended"], d0["top_travel"], STROKE, d0["past_top_at_extended_G_sled"]))
    C("layout G sled, unchanged, takes the can at least 3 past the top of the kerb", d0["past_top_at_extended_G_sled"] >= 3.0, "%.2f past at EXTENDED: the can would stop on top of the kerb. This is why the push face is %.1f nearer the track in layout GK"
      % (d0["past_top_at_extended_G_sled"], PUSH_ADD), to=what_if)
    # ---- force ----
    usable = NG["usable_at_low_current_N"]; jam = NG["jam_force_target_N"]
    C("motor force margin at the low current setting (usable force at least 2 x the push force, as layout G)", usable / d0["push_peak"] >= 2.0,
      "peak push %.2f N (EST), at takeover by the kerb (%.2f N on the strip before it; layout G %.2f N). Friction %.1f at the bar and at the kerb (EST). Jam force %.0f N at low current: %.1f x the push; usable %.0f N (half, EST): %.1f x. Full current: usable %.0f N, %.1f x. Down load on the bar %.2f N"
      % (d0["push_peak"], d0["push_peak_strip"], NG["push_force_max_N"], MU, jam, jam / d0["push_peak"], usable, usable / d0["push_peak"], NG["force_usable_N"], NG["force_usable_N"] / d0["push_peak"], d0["bar_down_peak"]))
    N["jam_target_for_margin_2"] = 4 * d0["push_peak"]; N["current_fraction_for_margin_2"] = 4 * d0["push_peak"] / NG["force_at_holding_torque_N"]
    C("can rolls on the kerb edge without slipping at the assumed friction", d0["mu_kerb_needed"] <= MU, "friction needed at the kerb edge %.2f, assumed %.1f (EST). It is the bar friction that must be reacted: with no friction at the bar none is needed at the kerb. Load on the kerb edge %.1f N peak"
      % (d0["mu_kerb_needed"], MU, d0["kerb_load_peak"]))
    # ---- car tipping ----
    tab = []
    for gp in (0.5, 1.0, 1.5, 2.0):
        d, _, _ = case(gp, NG) if gp != KERB_GAP else (d0, None, None); tab.append(d)
    N["gap_table"] = tab
    GA = A.forces(); g_loaded = max(r["face"] for r in GA if r["M_over"] > M_REST) - min(r["face"] for r in GA if r["M_over"] > M_REST)
    N["g_loaded_travel_at_least"] = g_loaded
    C("car stays on the rails: fingers and kerb together, kerb gap 0.5 to 2.0", all(d["lift_fingers_as_printed"] < FLANGE for d in tab),
      "worst wheel lift, finger gap as printed: %s against a %.2f flange (all EST). Layout G, fingers only: %.2f. The car has the can load for %.1f of bar travel before the kerb takes it (layout G: at least %.1f); tipping moment in that time %.0f N.mm against %.0f restoring, finger load %.1f N"
      % (", ".join("gap %.1f: %.2f" % (d["gap"], d["lift_fingers_as_printed"]) for d in tab), FLANGE, NG["wheel_lift_worst_mm"], d0["travel_on_strip"], g_loaded, d0["M_over_peak"], M_REST, d0["hold_down_force"]))
    C("car stays on the rails with the kerb alone, no fingers, kerb gap 0.5 to 2.0", all(d["lift_no_fingers"] < FLANGE for d in tab),
      "wheel lift before the can meets the kerb: %s against a %.2f flange (all EST). After the can is on the kerb the car has at most about %.1f N of it (what the car weight can react)"
      % (", ".join("gap %.1f: %.2f" % (d["gap"], d["lift_no_fingers"]) for d in tab), FLANGE, M_REST / (A.STRIP_OUT - A.GAUGE_HALF)), to=what_if)
    C("car stays on the rails with the kerb alone, no fingers, kerb gap 0.5 only", tab[0]["lift_no_fingers"] < FLANGE, "wheel lift %.2f against %.2f (EST): %.2f to spare" % (tab[0]["lift_no_fingers"], FLANGE, FLANGE - tab[0]["lift_no_fingers"]), to=what_if)
    C("reach: can at least 3 past the top of the kerb at EXTENDED for kerb gaps 0.5 to 2.0 set by sliding the stand", all(d["past_top_at_extended"] >= 3.0 for d in tab),
      ", ".join("gap %.1f (stand %.2f back): %.2f past" % (d["gap"], d["stand_shift"], d["past_top_at_extended"]) for d in tab), to=what_if)
    C("can riding past 1.5 off centre toward the kerb clears it for kerb gaps 0.5 to 2.0", all(d["can_gap_1p5_toward"] > 0 for d in tab),
      ", ".join("gap %.1f: %.2f" % (d["gap"], d["can_gap_1p5_toward"]) for d in tab), to=what_if)
    low = [case(gp, NG, lower=True)[0] for gp in (1.0, 1.5, 2.0)]; N["lower_kerb_table"] = low
    C("a lower kerb at the same place (not built): reach 3 past the top, fingers hold the car, and a can 1.5 off centre toward the kerb passes, kerb gap 2.0",
      low[-1]["past_top_at_extended"] >= 3.0 and low[-1]["lift_fingers_as_printed"] < FLANGE and low[-1]["can_gap_1p5_toward"] > 0.5,
      "; ".join("gap %.1f: kerb %.2f lower, %.2f past the top at EXTENDED (%.2f with the layout G sled), peak push %.2f N, off-centre can clears by %.2f, wheel lift %.2f with fingers and %.2f without"
                % (d["gap"], KZ - d["kerb_z"], d["past_top_at_extended"], d["past_top_at_extended_G_sled"], d["push_peak"], d["can_gap_1p5_toward"], d["lift_fingers_as_printed"], d["lift_no_fingers"]) for d in low), to=what_if)
    # ---- speed ----
    drop = p0.z(KX) - p0.z(REST_X); v = math.sqrt((A.V_PUSH / 1000) ** 2 + 2 * A.G * drop / 1000 / 1.1)
    C("can speed at the stop is inside the bench test limit of 0.30 to 0.40 m/s", v <= 0.40, "%.2f m/s (EST upper bound, no losses), can centre drops %.2f from the top of the kerb to rest; layout G %.2f m/s" % (v, drop, NG["v_stop_m_s"]))
    N["v_stop_m_s"], N["drop_mm"] = v, drop
    C("unchanged parts are the layout G solids", True, "read from make_train_pusher_g.py without change: " + ", ".join("%s %.1f cm3" % (k, m.volume() / 1000) for k, m in SAME_AS_G.items()))
    return rows, what_if, N, F0rows


# ---------------- STL ----------------
def export():
    os.makedirs(os.path.join(HERE, "stl"), exist_ok=True); rows = []
    for k, m in PARTS.items():
        m = print_pose(k, m); t = tm(m); v = m.volume() / 1000
        t.export(os.path.join(HERE, "stl", k + ".stl"))
        t2 = trimesh.load(os.path.join(HERE, "stl", k + ".stl")); t2.merge_vertices()
        rows.append(dict(part=k, name=NAMES[k], status=CHANGED[k], size=np.round(t.extents, 1).tolist(), cm3=round(v, 1), watertight=bool(t2.is_watertight), pieces=len(m.decompose()), fits=bool(max(t.extents[:2]) <= 250 and t.extents[2] <= 250)))
        print("  print %-14s %s mm, %.1f cm3 solid, watertight %s, pieces %d, within 250 mm %s" % (k, rows[-1]["size"], v, rows[-1]["watertight"], rows[-1]["pieces"], rows[-1]["fits"]))
    return rows


# ---------------- Bambu file: writer and slicing route of layouts A and G ----------------
OUT = "TRAIN_PUSHER_GK_PRINT_THIS.3mf"
PLATE_NAMES = ["Ramp stand with kerb", "Sled GK, outline gauge, feeler"]


def layout_spec():
    n = NAMES
    return [[(n["ramp_stand_k"], "ramp_stand_k", 0, (128, 128))],
            [(n["sled_gk"], "sled_gk", 0, (95, 128)), (n["outline_gauge"], "outline_gauge", 0, (212, 70)), (n["kerb_feeler"], "kerb_feeler", 0, (212, 180))]]


def layout():
    return [[(name, trimesh.load(os.path.join(HERE, "stl", k + ".stl")), c) for name, k, a, c in objs] for objs in layout_spec()]


def print_file(layer="0.24", name=OUT):
    Pd = os.path.join(A.OSB, "presets"); src, dst, prc = os.path.join(HERE, "_src.3mf"), os.path.join(HERE, name), os.path.join(HERE, "_process.json")
    if os.path.exists(dst): os.remove(dst)
    pj = json.load(open(os.path.join(Pd, "process_0.20mm_BOS1.json"), encoding="utf-8"))
    pj.update(layer_height=layer, wall_loops="2", sparse_infill_density="10%", top_shell_layers="3", bottom_shell_layers="3", enable_support="0")
    json.dump(pj, open(prc, "w", encoding="utf-8"))
    A.write_3mf(src, layout())
    exe = r"C:/Program Files/Bambu Studio/bambu-studio.exe"
    r = subprocess.run([exe, "--slice", "0", "--load-settings", "%s;%s" % (os.path.join(Pd, "machine_X1C_0.4.json"), prc),
                        "--load-filaments", "%s;%s" % (os.path.join(Pd, "filament_white_PLA.json"), os.path.join(Pd, "filament_blue_PLA.json")),
                        "--export-3mf", name, src], cwd=HERE, capture_output=True, text=True)
    if not os.path.exists(dst):
        rj = os.path.join(HERE, "result.json")
        print("NOT SLICED", r.stdout[-800:], open(rj).read()[:600] if os.path.exists(rj) else ""); return None
    res = []
    with zipfile.ZipFile(dst) as z:
        s = z.read("Metadata/slice_info.config").decode()
        for q in re.findall(r"<plate>.*?</plate>", s, re.S):
            i = int(re.search(r'key="index" value="(\d+)"', q).group(1))
            res.append(dict(plate=i, name=PLATE_NAMES[i - 1], parts=re.findall(r'<object [^>]*name="([^"]+)"', q),
                            minutes=round(int(re.search(r'key="prediction" value="(\d+)"', q).group(1)) / 60), grams=[float(g) for g in re.findall(r'used_g="([\d.]+)"', q)],
                            supports=re.findall(r'key="support_used" value="(\w+)"', q), warnings=re.findall(r'<warning msg="([^"]+)"', q)))
            print("plate", res[-1])
        keep = {n: z.read(n) for n in z.namelist() if not re.search(r"plate_\d+\.gcode|slice_info|plate_\d+\.json", n)}   # saved unsliced: Bambu Studio slices it when opened
    k = "Metadata/model_settings.config"
    keep[k] = re.sub(rb'\s*<metadata key="gcode_file"[^>]*/>', b"", keep[k])
    for i, pn in enumerate(PLATE_NAMES, 1):
        keep[k] = re.sub((r'(<metadata key="plater_id" value="%d"/>\s*<metadata key="plater_name" value=")[^"]*(")' % i).encode(), lambda mo, pn=pn: mo.group(1) + pn.encode() + mo.group(2), keep[k])
    for n in list(keep):
        if n.endswith(".rels"): keep[n] = re.sub(rb"<Relationship [^>]*gcode[^>]*/>", b"", keep[n])
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
        for n, b in keep.items(): z.writestr(n, b)
    for n in ("_src.3mf", "result.json", "_process.json"):
        if os.path.exists(os.path.join(HERE, n)): os.remove(os.path.join(HERE, n))
    return res


if __name__ == "__main__":
    if "sliceonly" not in sys.argv:
        rows, what_if, N, F = checks(); parts = export()
        ok = all(p["watertight"] and p["pieces"] == 1 and p["fits"] for p in parts)
        rows.append(("every new or changed printed part is one watertight solid and fits a 250 mm plate", ok, "%d parts: %s" % (len(parts), ", ".join("%s %s/%d" % (p["part"], "ok" if p["watertight"] else "OPEN", p["pieces"]) for p in parts))))
        print(("PASS  " if ok else "FAIL  ") + rows[-1][0] + ": " + rows[-1][2])
        js = lambda L: [dict(name=a, ok=b, note=c) for a, b, c in L]
        json.dump(dict(checks=js(rows), what_if=js(what_if), numbers=N, parts=parts, forces=F[::5]), open(os.path.join(HERE, "check_result_gk.json"), "w"), indent=1, default=str)
        print("%d checks, %d PASS, %d FAIL" % (len(rows), sum(b for _, b, _ in rows), sum(not b for _, b, _ in rows)))
        print("%d what-if rows (not the GK design), %d PASS, %d FAIL" % (len(what_if), sum(b for _, b, _ in what_if), sum(not b for _, b, _ in what_if)))
    if "nofile" not in sys.argv:
        sl = print_file()
        if sl: json.dump(sl, open(os.path.join(HERE, "slice_result_gk.json"), "w"), indent=1)
