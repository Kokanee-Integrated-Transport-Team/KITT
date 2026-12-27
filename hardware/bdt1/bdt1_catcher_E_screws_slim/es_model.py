"""BDT-1 bottom catcher, option E, slim version with M5 SCREW pegs (owner correction 2026-12-26). DRAFT, concept only.
The pegs are two M5 screws with dome nuts, height adjustable, threaded up through a strap that is part of the tray print.
The tray is a thin sheet cradle, two slim arms to the C-beam side-slot clamps and a slim strap under the cart. No block, no pockets.
Reads the project models (../bdt1_catcher_simplified and what it imports, ../wall_lift_v2). The 2D can model (floor line, peg height,
push, roll, tray line) is the tested text of ../bdt1_catcher_E_pegs_in_tray/ce_model.py, run here with this folder's numbers. Nothing
outside this folder is edited.
Frame: gondola local axes, cart ON ITS BOTTOM STOP. x from the hanger face toward the room (wall at -55.1), y along the can, z up from
the seat. u = cart height above its bottom stop. h = height of the whole catcher above nominal. p = peg top above the seat.
Nothing printed or tested. EST = estimate. Run: py -B es_model.py   (prints and writes es_numbers.json)"""
import sys, os, math, json, io, contextlib
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
DC = os.path.dirname(HERE)
sys.path.insert(0, DC + "/bdt1_catcher_simplified")
import numpy as np
import cs_model as CS                      # read only
from manifold3d import Manifold, CrossSection
M, G = CS.M, CS.G
box, cs, ext_y, ext_z, rod_y, rod_z = G.box, G.cs, G.ext_y, G.ext_z, G.rod_y, G.rod_z

# ------------------------------------------------------------------ from the project models (not changed here)
R, XC, ZC, LCAN = G.R, G.XC, G.ZC, G.LCAN
(_, ZF0), (XSTEP, ZF1), (_, ZSTEP), (X1, ZE) = G.FLOOR_TOP
T2 = math.tan(math.radians(2.0)); KF = math.sqrt(1 + T2 * T2)
SLOT_X0, SLOT_X1, SLOT_H = G.SLOT
ZB, HY, OVER = G.ZB, G.HY, CS.OVER
XW = G.X_WALL
W_CAN = G.M_CAN * 9.81
F_STALL = 108.0; M_RATE = 5.338; X_WHEEL = -25.2; V_CART = 30.0

# ------------------------------------------------------------------ chosen dimensions (all DRAFT)
XLIP = 58.0                                                      # gondola lip, as decided 2026-12-25 (3.8 lip kept)
ZLIP = ZE + (X1 - XLIP) * T2
RP = 4.0                                                         # M5 dome nut: dome radius 4 (8 across), EST, nut not measured
XP = XC - 6.0                                                    # 34.1, as the first peg concept
YP = 33.0                                                        # 66 centres. 60 leaves only 1.4 of floor between a 14 hole and the finger slot; 66 leaves 3.5
HOLE_R = 7.0                                                     # 14 holes in the gondola floor and belly, 3 clear of the 8 dome (as the first peg concept)
PEG_MARGIN = 1.8
UNDER_CLEAR = 8.0
XM_TOP = ZB - OVER - UNDER_CLEAR                                 # -34 strap top
STRAP_T = 10.0
ZBED = XM_TOP - STRAP_T                                          # -44 strap underside
STRAP_X = (22.0, 47.0)                                           # strap: 17 flat underneath, 45 deg chamfer to the web
TRAY_X0 = 80.0; TRAY_STEP = 2.5; Z0T = ZE - TRAY_STEP; TRAY_X1 = 152.0
XS, ZS = 118.0, Z0T + 30.0                                       # first guess, replaced below
T_CR, T_WEB = 2.0, 1.6                                           # cradle sheet and web sheet
YA0, YA1 = 79.0, 83.0                                            # arms 4 thick, 5 clear of the gondola ends
ARM_TOP_F = 12.0                                                 # arm top edge beside the tray (side fence for the can ends)
JOG_X = (-2.0, -41.0)                                            # arm turns in to the C-beam side face between these, 45 deg in plan
CLAMP_Z = (-12.0, 41.0)
SCREW_X, SCREW_Z = XW + 10.0, (-3.0, 31.0)
BEAM_R = 3.0
NUT_AF, NUT_H = 8.2, 4.2                                         # pocket for an M5 hex nut (8 across flats, 4 high, EST) with 0.2 play
PEG_HOLE_R = 2.65                                                # 5.3 clearance hole through the strap
JAM_H, DOME_H, DOME_GRIP, HEAD_H = 4.0, 10.0, 6.0, 3.5           # EST hardware sizes, not measured

# ------------------------------------------------------------------ the 2D can model: tested text of the printed-peg model, run with the numbers above
_src = open(DC + "/bdt1_catcher_E_pegs_in_tray/ce_model.py", encoding="utf-8").read()
_a = _src.index("def zf(x): return"); _b = _src.index("# ------------------------------------------------------------------ strength of a printed PLA peg")
exec(compile(_src[_a:_b], "ce_model.py (2D part)", "exec"))      # defines zf, zledge, peg_top_for, TIP, SET, push path, can_held, peg_force, tray_top, ztop, envelope, XS, ZS


def roll_out2(h=0.0, p=None, kf=1.1, v0=0.036):
    """as roll_out of the printed-peg model, but the peg top p (above the seat, cart on its stop) is set by the screws, apart from h."""
    p = SET if p is None else p
    cz = envelope(h, 0.0); ch, where = can_held(p)
    xs = np.arange(float(ch[0]), 121.0, 0.05); zs = np.array([cz(x) for x in xs])
    i_seat = int(np.argmin(zs)); rise = 0.0; zmin = zs[0]; stuck = None; v2 = v0 ** 2; t = 0.0; t_edge = None
    for i in range(1, i_seat + 1):
        zmin = min(zmin, zs[i]); rise = max(rise, zs[i] - zmin)
        v2n = v0 ** 2 + 2 * 9.81 * (zs[0] - zs[i]) / 1000.0 / kf
        if v2n <= 0 and stuck is None: stuck = float(xs[i])
        v = math.sqrt(max(v2n, 1e-6)); ds = math.hypot(xs[i] - xs[i - 1], zs[i] - zs[i - 1]) / 1000.0; t += ds / max((v + math.sqrt(max(v2, 1e-6))) / 2, 1e-4); v2 = v2n
        if t_edge is None and xs[i] >= X1: t_edge = t
    return dict(held_at_x=round(float(ch[0]), 2), held_where=where, seat_x=round(float(xs[i_seat]), 2), centre_falls=round(float(zs[0] - zs[i_seat]), 2), largest_uphill_on_the_way=round(float(rise), 3), stops_short_at_x=stuck,
                time_to_the_front_edge_s=None if t_edge is None else round(t_edge, 2), time_to_the_tray_seat_s=round(t, 2), speed_at_the_stop_m_s=round(math.sqrt(max(v2, 0)), 2), step_down_at_the_tray_entry=round(TRAY_STEP - h, 2))


def full_tray2(h=0.0, p=None, r=R):
    """second can resting on the two dome nuts and against the can in the tray (two circles). Fixed frame."""
    p = SET if p is None else p
    P = np.array([XP, p - RP]); C1 = np.array([XS, ZS + h]); d = np.hypot(*(C1 - P)); ra, rb = r + RP, 2 * r
    a = (ra * ra - rb * rb + d * d) / (2 * d); hh = math.sqrt(max(ra * ra - a * a, 0.0)); e = (C1 - P) / d
    c = P + a * e + hh * np.array([-e[1], e[0]]); n_p = (c - P) / ra; n_c = (c - C1) / rb
    fp, fc = np.linalg.solve(np.array([[n_p[0], n_c[0]], [n_p[1], n_c[1]]]), [0.0, W_CAN])
    return dict(c=c, peg_force=float(fp), lean_force=float(fc), peg_angle_deg=math.degrees(math.atan2(n_p[0], n_p[1])), behind_lip=float(XLIP - c[0]))


# ------------------------------------------------------------------ hardware and strength (hand calculation, EST)
PLA = dict(in_plane_MPa=50.0, across_layers_MPa=25.0, factor=3.0, E_MPa=3000.0, note="EST. Printed PLA about 50 MPa along the layers, about half across them; limit = strength / 3. Not measured")
BOLT = dict(d_stress=4.25, proof_MPa=450.0, E_MPa=193000.0, note="EST. M5 stainless A2-70, 0.2 % proof 450 MPa, thread stress diameter 4.25. Grade of the owner's screws UNVERIFIED")
def Zc(d): return math.pi * d ** 3 / 32.0
SCREW_FREE = None                                                # set below, needs SET
def screw_len():
    tip = SET - (DOME_H - DOME_GRIP)                              # screw end inside the dome nut
    need = tip - ZBED; std = next(L for L in (40, 45, 50, 55, 60, 65, 70) if L >= need + 2.0)
    return dict(screw_end_above_seat=round(tip, 1), length_needed_strap_underside_to_screw_end=round(need, 1), chosen=std, head_below_strap_underside_at_nominal=round(std - need, 1),
                free_above_jam_nut=round(SET - (XM_TOP + JAM_H), 1), thread="FULLY threaded. An M5 x %d socket cap screw is usually threaded only over the last 22, which does not reach the strap" % std)


def strength(ang_jam):
    out = {}; lev0 = XM_TOP + JAM_H; Zs = Zc(BOLT["d_stress"])
    def screw(V, H, a):
        zl = SET - RP * (1 - math.cos(math.radians(a))); Mb = H * (zl - lev0); s = Mb / Zs + V / (math.pi * BOLT["d_stress"] ** 2 / 4)
        I = math.pi * BOLT["d_stress"] ** 4 / 64; defl = H * (zl - lev0) ** 3 / (3 * BOLT["E_MPa"] * I)
        return dict(vertical_N=round(V, 1), sideways_N=round(H, 1), lever=round(zl - lev0, 1), stress_MPa=round(s), limit_MPa=BOLT["proof_MPa"], share=round(s / BOLT["proof_MPa"], 2), tip_moves=round(defl, 2), within_limit=bool(s <= BOLT["proof_MPa"]))
    t = math.tan(math.radians(ang_jam))
    out["screw: stall shared by both pegs, full-tray jam (%.0f deg off the screw axis)" % ang_jam] = screw(F_STALL / 2, F_STALL / 2 * t, ang_jam)
    out["screw: stall all on one peg (%.0f deg off the axis)" % ang_jam] = screw(F_STALL, F_STALL * t, ang_jam)
    out["screw: stall all on one peg, load 45 deg off the axis"] = screw(F_STALL, F_STALL, 45.0)
    out["screw: 50 N sideways knock on one dome nut"] = screw(0.0, 50.0, 90.0)
    # strap: beam between the arms, the two screws 46 from each arm. Section at a screw is reduced by the hole and the nut pocket
    w = STRAP_X[1] - STRAP_X[0] - (STRAP_T - 2.0) / 2.0             # mean width (one edge chamfered)
    Lspan = 2 * YA0; a = YA0 - YP; F = F_STALL / 2; Mb = F * a
    I_full = w * STRAP_T ** 3 / 12; Z_full = w * STRAP_T ** 2 / 6
    wn = w - 2 * PEG_HOLE_R; cor = NUT_AF / math.cos(math.radians(30)) - 2 * PEG_HOLE_R                     # net: hole through, pocket wider at the underside
    A1 = wn * STRAP_T; A2 = cor * NUT_H; zc = (A1 * STRAP_T / 2 - A2 * NUT_H / 2) / (A1 - A2)
    I_net = wn * STRAP_T ** 3 / 12 + A1 * (STRAP_T / 2 - zc) ** 2 - (cor * NUT_H ** 3 / 12 + A2 * (NUT_H / 2 - zc) ** 2); Z_net = I_net / max(zc, STRAP_T - zc)
    lim = PLA["in_plane_MPa"] / PLA["factor"]; d_strap = F * a * a * (3 * Lspan - 4 * a) / (6 * PLA["E_MPa"] * I_full)
    out["strap: stall on the two screws"] = dict(span_between_arms=Lspan, screw_from_arm=a, moment_Nmm=round(Mb), stress_full_section_MPa=round(Mb / Z_full, 1), stress_at_the_screw_hole_MPa=round(Mb / Z_net, 1), limit_MPa=round(lim, 1),
                                                 sag_at_the_screws=round(d_strap, 2), sag_under_the_can_only=round(d_strap * (W_CAN / 2) / F, 3), within_limit=bool(Mb / Z_net <= lim), note="bending runs along the layers when printed front face down")
    # arms: 4 thick plates, bending across the layers when printed front face down
    limx = PLA["across_layers_MPa"] / PLA["factor"]
    def arm(depth, Mn): return round(Mn / (YA1 - YA0) / depth ** 2 * 6, 1)
    d_rear = 30.0; d_tray = ARM_TOP_F + 8.0
    m_stall = F * (XP - JOG_X[0]); m_hand = (W_CAN * (XS - JOG_X[0]) + 20.0 * (TRAY_X1 - JOG_X[0])) / 2
    I_arm = (YA1 - YA0) * 26.0 ** 3 / 12; d_arm = F * (XP - JOG_X[1]) ** 3 / (3 * PLA["E_MPa"] * I_arm)
    out["arms: stall on the screws, section where the arm turns in"] = dict(depth=d_rear, moment_per_arm_Nmm=round(m_stall), stress_MPa=arm(d_rear, m_stall), limit_MPa=round(limx, 1), within_limit=bool(arm(d_rear, m_stall) <= limx))
    out["arms: can in the tray and a 20 N hand on the front"] = dict(depth=d_rear, moment_per_arm_Nmm=round(m_hand), stress_MPa=arm(d_rear, m_hand), limit_MPa=round(limx, 1), within_limit=bool(arm(d_rear, m_hand) <= limx))
    out["arms: 20 N hand on the front, section beside the tray"] = dict(depth=d_tray, moment_per_arm_Nmm=round(10.0 * (TRAY_X1 - 112.0)), stress_MPa=arm(d_tray, 10.0 * (TRAY_X1 - 112.0)), limit_MPa=round(limx, 1), within_limit=True)
    out["stiffness"] = dict(strap_sag_at_stall=round(d_strap, 2), arm_droop_at_the_screws_at_stall=round(d_arm, 2), screw_tip_sideways_at_stall_shared=out[list(out)[0]]["tip_moves"],
                            peg_drop_at_stall_total=round(d_strap + d_arm, 1), peg_drop_under_one_can=round((d_strap + d_arm) * (W_CAN / 2) / F, 3),
                            note="EST, simple beams. The turn in the arm, the clamp and the twist of the strap from the sideways load are not included; expect more")
    return out


# ------------------------------------------------------------------ solids: the draft gondola
def tub_e():
    """tub rebuilt by the gondola's own code with the ledge turned (in memory only), then two 14 holes through floor and belly."""
    ns = G.body_section.__globals__; keep = (ns["FLOOR_TOP"], ns["FLOOR_UND"]); xu = XLIP + G.FLOOR_T
    ns["FLOOR_TOP"] = [(0, zf(0)), (XLIP, zf(XLIP)), (XLIP, ZLIP), (X1, ZE)]
    ns["FLOOR_UND"] = [(0, zf(0) - G.FLOOR_T), (xu, zf(xu) - G.FLOOR_T), (xu, zledge(xu) - G.FLOOR_T), (X1, zledge(X1) - G.FLOOR_T)]
    try: m = M.tub_cart()
    finally: ns["FLOOR_TOP"], ns["FLOOR_UND"] = keep
    return m - rod_z(HOLE_R, XP, YP, ZB - 1.0, 9.0) - rod_z(HOLE_R, XP, -YP, ZB - 1.0, 9.0)
TUB_E = tub_e()
GONDOLA_E = dict(M.GONDOLA); GONDOLA_E["tub"] = TUB_E
def union(ms):
    m = Manifold()
    for a in ms: m += a
    return m
def moving(parts=None):
    return union(list((parts or GONDOLA_E).values()) + [G.PAD, M.HANGER, M.plate_solid()])
def wheels():
    try: return union(M.wheels())
    except Exception: return None
def hole_land():
    """least floor left between a peg hole and the finger slot (slot corner and its 45 deg edge), for a peg half spacing yp."""
    def land(yp): return min(math.hypot(SLOT_X0 - XP, yp - SLOT_H), abs(XP - yp - (SLOT_X0 - SLOT_H)) / math.sqrt(2)) - HOLE_R
    return {"%d centres" % (2 * y): round(land(y), 1) for y in (30, 32, 33, 34)}


# ------------------------------------------------------------------ solids: the slim tray
def P(pts):
    c = cs(pts); return c if c.area() > 0 else cs(pts[::-1])
def cradle_prof():
    t = tray_top(); s2 = T_CR * math.sqrt(2.0)
    low = [(t[0][0], t[0][1] - T_CR), (t[1][0], t[1][1] - T_CR), (t[2][0], t[2][1] - T_CR), (t[3][0] + s2 - T_CR, t[3][1] - T_CR), (t[4][0], t[4][1] - s2)]
    return t[:5], low
def zund(x):
    _, low = cradle_prof(); return float(np.interp(x, [q[0] for q in low], [q[1] for q in low]))
FLANGE_UP = 1.0                                                  # flange and arm ends stand 1 above the end of the 45 deg stop
def arm_prof():
    e = ztop(TRAY_X1) + FLANGE_UP + 0.6                          # 0.6 above the flange, so the two top edges are not on one line
    return [(XW + 2.0, CLAMP_Z[0]), (JOG_X[1], CLAMP_Z[0]), (JOG_X[0], -8.0), (8.0, -8.0), (STRAP_X[0], ZBED), (76.0, ZBED), (112.0, -8.0), (TRAY_X1, -8.0), (TRAY_X1, e), (145.0, ARM_TOP_F), (60.0, ARM_TOP_F), (JOG_X[0], 22.0),
            (JOG_X[1], CLAMP_Z[1]), (XW + 2.0, CLAMP_Z[1])]
ARM_WINDOW = [(90.0, -14.0), (72.0, -32.0), (50.0, -32.0), (32.0, -14.0)]
def ear(x, zc):
    top = zc + 8.0; return [(x - 7.0, ARM_TOP_F - 0.1), (x + 7.0 + (top - ARM_TOP_F), ARM_TOP_F - 0.1), (x + 7.0, top), (x - 7.0, top)]
def light_bar():
    e = ztop(TRAY_X1); return box(TRAY_X1, TRAY_X1 + 7.5, -72, 72, e - 16.0, e)


def catcher():
    """the print: ONE solid. Returns (print, hardware, light bar)."""
    top, low = cradle_prof(); e = ztop(TRAY_X1); hw = YA0 + 1.0
    m = ext_y(P(top + low[::-1]), -hw, hw)                                                             # cradle sheet: ramp, dip, 45 deg stop
    m += box(TRAY_X1 - 2.4, TRAY_X1, -hw, hw, e - 16.0, e + FLANGE_UP)                                              # front flange: the light bar sticks on it; it is the face on the print bed
    m += ext_y(P([(TRAY_X0, Z0T - T_CR + 0.01), (TRAY_X0 + 6.0, zund(TRAY_X0 + 6.0) + 0.01), (TRAY_X0, Z0T - T_CR - 6.0)]), -hw, hw)     # bead under the entry edge, so the edge is not a thin blade
    w2 = T_WEB * math.sqrt(2.0)
    m += ext_y(P([(STRAP_X[1] - 0.01, XM_TOP - T_WEB), (TRAY_X0 + 0.01, XM_TOP - T_WEB), (TRAY_X0 + 0.01, XM_TOP), (STRAP_X[1] - 0.01, XM_TOP)]), -hw, hw)     # web under the cart
    m += ext_y(P([(TRAY_X0, XM_TOP - w2), (112.0, XM_TOP + 32.0 - w2), (112.0, XM_TOP + 32.0), (TRAY_X0, XM_TOP)]), -hw, hw)                                   # web up to the cradle, 45 deg
    m += ext_y(P([(STRAP_X[0], ZBED), (STRAP_X[1] - (STRAP_T - T_WEB), ZBED), (STRAP_X[1], XM_TOP - T_WEB), (STRAP_X[1], XM_TOP), (STRAP_X[0], XM_TOP)]), -hw, hw)    # strap for the two screws
    prof = P(arm_prof()) - P(ARM_WINDOW); hard = Manifold()
    hexp = P([(NUT_AF / math.sqrt(3) * math.cos(math.radians(a)), NUT_AF / math.sqrt(3) * math.sin(math.radians(a))) for a in range(0, 360, 60)])
    for sg in (1, -1):
        a, b = sorted((sg * YA0, sg * YA1)); arm = ext_y(prof, a, b) ^ box(JOG_X[0], 400, -200, 200, -200, 200)
        plan = [(JOG_X[0], sg * YA0), (JOG_X[0], sg * YA1), (JOG_X[0] - 5.0, sg * YA1), (-40.0, sg * 46.0), (XW + 2.0, sg * 46.0), (XW + 2.0, sg * 40.0), (JOG_X[1], sg * 40.0)]
        jog = ext_z(P(plan), CLAMP_Z[0] - 0.01, CLAMP_Z[1] + 0.01) ^ ext_y(prof, -(YA1 + 1), YA1 + 1) ^ box(-200, JOG_X[0] + 0.01, -200, 200, -200, 200)
        m += arm + jog
        for x, zc in ((XC, ZC), (XS, ZS)):
            m += ext_y(P(ear(x, zc)), a, b) ^ box(-200, TRAY_X1, -200, 200, -200, 200); m -= rod_y(BEAM_R, x, zc, a - 0.3, b + 0.3)
        for z in SCREW_Z:
            p, q = sorted((sg * 39.0, sg * 47.0)); m -= rod_y(2.75, SCREW_X, z, p, q); hard += rod_y(4.75, SCREW_X, z, *sorted((sg * 46.0, sg * 48.75)))
        y = sg * YP
        m -= rod_z(PEG_HOLE_R, XP, y, ZBED - 1, XM_TOP + 1) + ext_z(hexp, ZBED - 0.01, ZBED + NUT_H).translate((XP, y, 0))
        tip = SET - (DOME_H - DOME_GRIP); L = screw_len()["chosen"]
        hard += rod_z(2.5, XP, y, tip - L, tip) + rod_z(4.25, XP, y, tip - L - HEAD_H, tip - L)                                       # screw and its head, below the strap
        hard += rod_z(4.6, XP, y, XM_TOP, XM_TOP + JAM_H) + rod_z(4.0, XP, y, ZBED + 0.1, ZBED + NUT_H - 0.1)                           # jam nut on top, captive nut in its pocket
        dome = [(0.0, SET - DOME_H), (4.6, SET - DOME_H), (4.6, SET - RP)] + [(RP * math.cos(t), SET - RP + RP * math.sin(t)) for t in np.linspace(0, math.pi / 2, 10)[:-1]] + [(0.0, SET)]
        hard += Manifold.revolve(CrossSection([dome]), 48).translate((XP, y, 0))
    return m, hard, light_bar()
CATCHER, HARD, LIGHTBAR = catcher()


def lift_bottom():
    try:
        sys.path.insert(0, DC + "/wall_lift_v2")
        with contextlib.redirect_stdout(io.StringIO()): import wl2_model as W
        mv = lambda m: m.translate((-W.X_HANGER_FACE, 0, -(W.S_PC_PICK - M.ZC)))
        sb, sl = W.switch(W.S_SW_BOT, False)
        return dict(bottom_mount=mv(W.BOTTOM), motor_cover=mv(W.COVER_M), bottom_switch=mv(sb + sl), stop_pads=mv(W.pads() ^ W.box(-10, 80, -60, 60, 0, 200)), motor=mv(W.motor()), rail=mv(W.rail() ^ W.box(-1, 60, -60, 60, 0, 400)))
    except Exception as ex:
        print("wall_lift_v2 not read:", ex); return None
def gap(a, b, lim=40.0): return float(min(a.min_gap(b, lim), lim))
def vol(a, b): return float((a ^ b).volume())


# ------------------------------------------------------------------ numbers
P_LO, P_HI = round(TIP + 1.0, 1), round(TIP + 4.0, 1)            # peg top range set by the screws
H_LO, H_HI = -2.0, 2.0                                           # catcher height range on the C-beam


def numbers():
    N = {}; r2 = lambda v, n=2: round(float(v), n)
    c0 = np.array([XC, ZC]); p0 = peg_top_for(c0); sl = screw_len()
    N["peg"] = dict(what="M5 screw with a dome nut, through the strap of the tray print", dome_diameter=2 * RP, x_from_hanger_face=XP, x_from_wall=r2(XP - XW, 1), wall_side_of_can_centre=XC - XP, centres_along_the_can=2 * YP,
                    top_above_seat_cart_on_bottom_stop=SET, top_above_floor_beside_the_peg=r2(SET - zf(XP), 1), tips_the_can_at=r2(TIP), spare_over_the_tip=r2(SET - TIP), adjust_range_peg_top_above_seat=[P_LO, P_HI],
                    first_touch_cart_above_stop=r2(SET - p0), top_above_strap=r2(SET - XM_TOP, 1), screw=sl,
                    thread="captive M5 hex nut in a pocket in the strap underside, jam nut on top of the strap. The push of the can goes from the screw into the jam nut and onto the strap top face; no printed thread is loaded",
                    README_12p2=dict(present_step_m5_dome=r2(tip_height(ZSTEP, XSTEP, 4.0)), this_lip_m5_dome=r2(TIP), note="12.2 was for the present 2.5 step. With the 3.8 lip at 58 the can tips at %.2f" % TIP))
    N["gondola_change"] = dict(lip_x=XLIP, lip_top_above_seat=r2(ZLIP), lip_above_floor_in_front_of_it=r2(ZLIP - zf(XLIP)), was=dict(step_x=XSTEP, step_height=r2(ZSTEP - ZF1), ledge="rises %.2f to the room" % (ZE - ZSTEP)),
                               ledge="falls %.2f to the room (2 deg)" % (ZLIP - ZE), front_edge_changed=False, peg_holes=dict(count=2, diameter=2 * HOLE_R, at_x=XP, at_y=[-YP, YP], through="floor and belly", clear_of_dome_nut=HOLE_R - RP),
                               floor_left_between_hole_and_finger_slot=hole_land(), finger_slot="not changed", belly="two 14 holes only",
                               lip_still_needed="yes. The lip height comes from turning the ledge with the front edge kept, and the move to 58 from the seated can; neither depends on the peg size")
    N["strap"] = dict(x=list(STRAP_X), thickness=STRAP_T, top_below_seat=-XM_TOP, underside_below_seat=-ZBED, length_between_arms=2 * YA0,
                      clear_of_belly={"bottom stop": ZB - XM_TOP, "switch trip": ZB - 3.0 - XM_TOP, "hard stop": ZB - OVER - XM_TOP}, jam_nut_top_clear_of_belly_at_hard_stop=ZB - OVER - XM_TOP - JAM_H)
    f = {mu: max(peg_force((PX[i], PZ[i]), mu)[0] for i in range(NA, NB - 1) if PX[i] < XLIP - 0.05) for mu in (0.0, 0.3, 0.5)}
    den = min(peg_force((PX[i], PZ[i]), 0.5)[2] for i in range(NA, NB - 1) if PX[i] < XLIP - 0.05)
    N["push"] = dict(peg_travel_touch_to_tip=r2(TIP - p0), peg_force_both_N={"no friction": r2(f[0.0], 1), "friction 0.3": r2(f[0.3], 1), "friction 0.5": r2(f[0.5], 1)}, lever_left_at_friction_0p5=r2(den, 1),
                     contact_angle_off_the_screw_axis_deg={"first touch": r2(math.degrees(math.asin((XC - XP) / (R + RP))), 1), "at the tip": r2(peg_force((XLIP, ZLIP + R))[1], 1)})
    N["settings"] = dict(catcher_height="tray entry %.1f below the cart front edge, cart on its bottom stop. Checked from %.1f to %.1f below" % (TRAY_STEP, TRAY_STEP - H_HI, TRAY_STEP - H_LO), catcher_range=[H_LO, H_HI],
                         screws="each dome nut top %.1f above the seat (%.1f above the cart floor beside it), cart on its bottom stop. Works from %.1f to %.1f" % (SET, SET - zf(XP), P_LO, P_HI), how="turn the dome nut from above with the cart up, then tighten the jam nut on the strap")
    cases = [(0.0, SET), (H_LO, SET), (H_HI, SET), (0.0, P_LO), (0.0, P_HI)]
    N["roll_out_EST"] = {"catcher %+.1f, peg top %.1f, %s" % (h, p, k): roll_out2(h, p, kf) for h, p in cases for k, kf in (("liquid still", 1.1), ("liquid turning", 4.0 / 3.0))}
    N["cart_reaches_stop_before_can_leaves"] = {"peg top %.1f" % p: dict(tip_at_cart_height=r2(p - TIP), cart_needs_s=r2((p - TIP) / V_CART), can_needs_s_to_the_front_edge=roll_out2(0.0, p)["time_to_the_front_edge_s"]) for p in (P_LO, SET, P_HI)}
    q = full_tray2(); N["full_tray_2D"] = dict(second_can_centre=[r2(q["c"][0]), r2(q["c"][1])], behind_the_lip_top_by=r2(q["behind_lip"]), on_the_pegs_N=r2(q["peg_force"]), leans_on_first_can_N=r2(q["lean_force"]), peg_contact_angle_deg=r2(q["peg_angle_deg"], 1))
    N["strength_EST"] = dict(material=PLA, bolt=BOLT, cases=strength(q["peg_angle_deg"]))
    N["loads_EST"] = dict(stall_moment_at_clamp_Nm=r2(F_STALL * (XP - SCREW_X) / 1000), clamp_slip_capacity_N=4 * 300.0, clamp_note="300 N per T-nut is the figure used in wall_lift_v2 (EST)",
                          stall_moment_on_cart_Nm=r2(F_STALL * (XP - X_WHEEL) / 1000), stall_moment_share_of_seller_figure=r2(F_STALL * (XP - X_WHEEL) / 1000 / M_RATE))
    return N


if __name__ == "__main__":
    N = numbers(); r2 = lambda v, n=2: round(float(v), n)
    mv = moving(); S = {}; ALL = CATCHER + HARD + LIGHTBAR; wh = wheels()
    pos = [("riding, 40 above", 40.0), ("first touch", N["peg"]["first_touch_cart_above_stop"]), ("can tips over the lip", SET - TIP), ("bottom stop", 0.0), ("switch trip", -3.0), ("hard stop", -OVER)]
    for name, u in pos:
        g = mv.translate((0, 0, u)); S[name] = dict(cart_above_stop=r2(u), print_to_cart=r2(gap(CATCHER, g)), screws_and_nuts_to_cart=r2(gap(HARD, g)), overlap_mm3=r2(vol(ALL, g), 3))
    N["solids"] = dict(catcher_to_draft_gondola=S, present_gondola_would_hit_mm3=r2(vol(ALL, moving(M.GONDOLA)), 1), catcher_pieces=len(CATCHER.decompose()), catcher_cm3=r2(CATCHER.volume() / 1000, 1),
                       tub_pieces=len(TUB_E.decompose()), tub_cm3=[r2(M.TUB.volume() / 1000), r2(TUB_E.volume() / 1000)], bbox=[r2(v, 1) for v in CATCHER.bounding_box()])
    if wh is not None:
        N["solids"]["wheels"] = {k: dict(gap=r2(gap(ALL, wh.translate((0, 0, u)))), overlap_mm3=r2(vol(ALL, wh.translate((0, 0, u))), 2)) for k, u in (("riding, 40 above", 40.0), ("bottom stop", 0.0), ("hard stop", -OVER))}
    else: N["solids"]["wheels"] = "NOT RUN: wheel solids not read"
    R_ = {}
    for h in (H_LO, H_HI):
        c = CATCHER.translate((0, 0, h)); R_["catcher %+.1f" % h] = {k: dict(gap=r2(gap(c, mv.translate((0, 0, u)))), overlap_mm3=r2(vol(c, mv.translate((0, 0, u))), 3)) for k, u in (("riding, 40 above", 40.0), ("bottom stop", 0.0), ("switch trip", -3.0), ("hard stop", -OVER))}
    for p in (P_LO, P_HI):
        hd = HARD.translate((0, 0, p - SET)); R_["peg top %.1f" % p] = {k: dict(gap=r2(gap(hd, mv.translate((0, 0, u)))), overlap_mm3=r2(vol(hd, mv.translate((0, 0, u))), 3)) for k, u in (("riding, 40 above", 40.0), ("bottom stop", 0.0), ("hard stop", -OVER))}
        R_["peg top %.1f" % p]["screw head and jam nut to the print"] = "the screw turns in its nut; the jam nut stays on the strap"
    N["solids"]["at_the_setting_limits"] = R_
    path = {}
    for p in (P_LO, SET, P_HI):
        worst = 0.0; least = 99.0
        for u in np.arange(p - PT[0], -0.01, -0.5):
            c, where = can_held(p - u); can = rod_y(R - 0.2, float(c[0]), float(c[1]) + float(u), -LCAN / 2, LCAN / 2)
            worst = max(worst, vol(can, mv.translate((0, 0, float(u))))); least = min(least, gap(can, CATCHER))
        path["peg top %.1f" % p] = dict(largest_overlap_can_to_cart_mm3=r2(worst, 3), least_gap_can_to_the_print=r2(least))
    N["solids"]["can_while_pushed"] = path
    gon = union(GONDOLA_E.values()); q = full_tray2(); FT = {}
    for yo in (0.0, 8.0):
        can2 = rod_y(R, float(q["c"][0]), float(q["c"][1]), yo - LCAN / 2, yo + LCAN / 2); d = {}
        for k, u in (("bottom stop", 0.0), ("switch trip", -3.0), ("hard stop", -OVER)):
            g = gon.translate((0, 0, u)); d[k] = dict(gap=r2(gap(can2, g)), overlap_mm3=r2(vol(can2, g), 1))
        d["cart_meets_the_can_at_cart_height"] = next((r2(u, 1) for u in np.arange(0.0, -OVER - 0.01, -0.25) if vol(can2, gon.translate((0, 0, float(u)))) > 0.5), None); FT["can %g off centre" % yo] = d
    N["full_tray_solids"] = FT
    can1 = rod_y(R, XS, ZS, -LCAN / 2, LCAN / 2)
    N["tray"] = dict(entry_x=TRAY_X0, entry_below_cart_front_edge=TRAY_STEP, can_centre=[XS, r2(ZS)], can_centre_from_wall=r2(XS - XW, 1), print_front_from_wall=r2(TRAY_X1 - XW, 1), light_bar_front_from_wall=r2(TRAY_X1 + 7.5 - XW, 1),
                     seated_can_to_cart={k: r2(gap(can1, mv.translate((0, 0, u)))) for k, u in (("riding, 40 above", 40.0), ("bottom stop", 0.0), ("hard stop", -OVER))}, seated_can_to_print_overlap_mm3=r2(vol(rod_y(R - 0.2, XS, ZS, -LCAN / 2, LCAN / 2), CATCHER), 2),
                     tray_beam_above_tray_floor=r2(ZS - ztop(XS), 1))
    tubf = (TUB_E ^ box(75.5, 77.1, -40, 40, -60, 10)).bounding_box()[2]
    N["pinch"] = dict(cart_front_to_tray_edge=TRAY_X0 - X1, cart_front_face_height=[r2(tubf, 1), r2(ZE, 1)], tray_edge_height=r2(Z0T), tray_edge_gap_closed_from_cart_height=r2(Z0T - tubf, 1),
                      dome_top_to_belly_cart_40_above=r2(ZB + 40 - SET, 1), belly_to_strap={"bottom stop": ZB - XM_TOP, "hard stop": ZB - OVER - XM_TOP}, gondola_end_to_arm=YA0 - (HY + 2.5))
    LB = lift_bottom()
    N["lift_bottom_end"] = {k: dict(gap=r2(gap(ALL, m)), overlap_mm3=r2(vol(ALL, m), 2)) for k, m in LB.items()} if LB else "NOT RUN: wall_lift_v2 model could not be read"
    json.dump(N, open(HERE + "/es_numbers.json", "w"), indent=1, default=float)
    print(json.dumps(N, indent=1, default=float))
