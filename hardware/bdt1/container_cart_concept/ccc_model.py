"""Closed shipping container on the cart hanger, with the peg catcher at the bottom: numbers and solids.
Concept check only, no print files. Reads the gondola model (read only). Every force, speed and mass is an estimate.
Frame: x from the hanger face toward the room (wall at -55.1), y along the can, z up; z = 0 is where the seated can touches the floor.
Run: py -B ccc_model.py   (prints the numbers and writes closed_container_catcher.json)"""
import sys, os, math, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
sys.path.insert(0, HERE)
import numpy as np
import container_concept as C
import bottom_bin_concepts as B
D, M, G, box, rod_z, Manifold = C.D, C.M, C.G, C.box, C.rod_z, C.Manifold
rod_y, ext_y = D.rod_y, B.ext_y

# ------------------------------------------------------------------ fixed inputs from the project models
R = G.R                                   # 33.1 can radius (66.2)
XC, ZC = G.XC, G.ZC                       # seated can centre 40.1, 33.12 (on the foam pad, pad face x = 7)
ZHT = D.ZHT                               # hanger top face 51.78
(_, ZF0), (XSTEP_G, ZF1), (_, ZSILL_G), (X1, ZE) = G.FLOOR_TOP   # gondola floor: 2 deg down to the wall, 2.5 step at 56, ledge up to 3.79 at the edge
S = (ZF1 - ZF0) / XSTEP_G                 # floor slope, 0.0349 = 2.0 deg, down toward the wall
ZLAND = ZE + 3.0                          # unloader land, 3 above the sill (handoff_check)
GAP = 5.3                                 # land end to the shell front, set-out nominal (3.3 in the models)
YE, YI = 74.0, 71.5                       # outside and inside half length: 148 and 143, as the gondola
W_CAN = G.M_CAN * 9.81                    # 3.83 N
X_WHEEL = -25.2                           # wheel plane (64.2 behind a load 39 in front of the hanger face)
M_RATE = 5.338                            # seller static moment figure, N.m (axis not stated)
F_STALL = {"run 0.5 A": 108.0, "homing 0.3 A": 65.0, "hold 0.15 A": 32.0}   # stall force, lead 8 (wall_lift_v2); 0.15 A scaled

# ------------------------------------------------------------------ chosen dimensions
XL = 58.0                                 # lip line: 19 in from the front edge (gondola step is at 56)
ZL = ZE + S * (X1 - XL)                   # lip top 4.45: the ledge now falls 2 deg to the room; front edge stays 3 below the land
RD = 4.0                                  # M5 dome nut, 8 across
XP = XC - 6.0                             # pegs 6 on the wall side of the can centre line
YP = 30.0                                 # peg half spacing: 60 centres (was 72), inside the straight part of the can body with the can 10 off
HOLE = 14.0
ROOF_TOP = 77.7                           # 25.9 above the hanger top (limit 26)
ROOF_T = 1.8
ZRU = ROOF_TOP - ROOF_T                   # roof underside 75.9
CH_Z, CH_X = 0.8, 3.0                     # chamfer under the roof front edge
W_BACK = 3.0
PEG_MARGIN = 2.0                          # peg top set this much above the height that just tips the can over the lip
BAR_Z0, BAR_Z1, Z_WASH = -74.0, -54.0, -14.0   # peg bar (20 deep guide) and the washer on top of the spring, at the bottom stop
K_SPRING, PRELOAD = 0.25, 4.0             # N/mm and N per peg (est.: pick a stock spring about 7.5 OD x 53 free over the M5 screw)


def zf(x): return ZF0 + S * x
KF = math.sqrt(1 + S * S)
def on_floor(x): return np.array([x, zf(x) + R * KF])            # can centre when it rests on the sloping floor
L = np.array([XL, ZL])


def peg_top(c, r=R, xp=XP):
    """height of the dome top that just touches a can whose centre is c."""
    return c[1] - math.sqrt((r + RD) ** 2 - (c[0] - xp) ** 2) + RD


def push_path(r=R, n=400):
    """can centre from the pad, along the floor to the lip, then round the lip corner to the top. quasi-static, no friction."""
    x0 = XC + (r - R); xs = np.linspace(x0, x0 + 6, 6001)
    d = np.array([np.hypot(*(np.array([x, zf(x) + r * KF]) - L)) for x in xs]); xa = xs[np.argmax(d <= r)]
    A = [np.array([x, zf(x) + r * KF]) for x in np.linspace(x0, xa, 40)]
    ca = A[-1]; th0 = math.atan2(L[0] - ca[0], ca[1] - L[1])
    Bq = [L + r * np.array([-math.sin(t), math.cos(t)]) for t in np.linspace(th0, 0.0, n)]
    return A, Bq


def peg_force(c, mu=0.0, xp=XP):
    """total force of the two pegs on a can that pivots on the lip corner (centre c)."""
    dc = np.array([xp, peg_top(c, xp=xp) - RD]); n = (c - dc) / np.hypot(*(c - dc)); p = c - R * n
    t = np.array([n[1], -n[0]])                                     # sliding direction at the peg
    lev_n = abs((c[0] - L[0]) * n[1] - (c[1] - L[1]) * n[0]); lev_t = abs((p[0] - L[0]) * t[1] - (p[1] - L[1]) * t[0])
    return W_CAN * (L[0] - c[0]) / (lev_n - mu * lev_t)


def numbers():
    N = {}
    A, Bq = push_path(); top = L + np.array([0, R]); N["lip"] = dict(x=XL, from_front_edge=X1 - XL, top_z=round(ZL, 2), above_floor=round(ZL - zf(XL), 2), front_edge_z=round(ZE, 2))
    pt0, pta, pt1 = peg_top(A[0]), peg_top(A[-1]), peg_top(top); PTOP = round(pt1 + PEG_MARGIN, 1)
    N["peg"] = dict(x=round(XP, 1), wall_side_of_can_centre=6.0, half_spacing=YP, first_touch_top_z=round(pt0, 2), lip_contact_top_z=round(pta, 2), tips_over_top_z=round(pt1, 2), set_top_z=PTOP,
                    set_above_floor_at_peg=round(PTOP - zf(XP), 1), push_travel=round(PTOP - pt0, 1), free_roll_to_lip=round(A[-1][0] - A[0][0], 2))
    path = A + Bq; pts = np.array(path); u = np.array([peg_top(c) for c in path])
    sp = np.hypot(np.diff(pts[:, 0]), np.diff(pts[:, 1])) / np.maximum(np.diff(u), 1e-9)
    N["push"] = dict(start=[round(v, 2) for v in A[0]], at_lip=[round(v, 2) for v in A[-1]], peak=[round(v, 2) for v in top], centre_moves_out=round(top[0] - A[0][0], 1), centre_moves_up=round(top[1] - A[0][1], 1),
                     speed_ratio_on_lip=[round(float(sp[len(A):].min()), 2), round(float(sp[len(A):].max()), 2)], speed_ratio_first_mm=round(float(sp[:len(A) - 1].max()), 1))
    f0 = max(peg_force(c) for c in Bq[:-1]); f3 = max(peg_force(c, 0.3) for c in Bq[:-1])
    N["force"] = dict(peak_total_no_friction=round(f0, 1), peak_total_mu_0p3=round(f3, 1), per_peg_mu_0p3=round(f3 / 2, 1))
    # roof clearance
    N["roof"] = dict(top_z=ROOF_TOP, above_hanger_top=round(ROOF_TOP - ZHT, 1), underside_z=ZRU, can_top_seated=round(A[0][1] + R, 2), clear_seated=round(ZRU - A[0][1] - R, 1),
                     can_top_peak=round(top[1] + R, 2), clear_peak=round(ZRU - top[1] - R, 1), clear_peak_worst=round(ZRU - top[1] - R - 1.0 - 1.0 - 0.5, 1),
                     inside_height_at_seat=round(ZRU, 1), inside_height_over_lip=round(ZRU - ZL, 1), opening_height_over_edge=round(ZRU + CH_Z - ZE, 1), old_container_underside=68.0,
                     old_clear_peak=round(68.0 - (3.0 + 2 * R), 1))
    # bin
    z0 = ZE - 1.5; c1 = np.array([118.0, -6.1 + z0 + 3.0 + R]); N["bin"] = dict(ramp_start_z=round(z0, 2), can_centre=[round(v, 1) for v in c1], gap=3.0, step_down=1.5)
    # bin full: second can meets the first before the top of the lip, then is squeezed up between the pegs and the first can
    def full(r, extra):
        A2, B2 = push_path(r); hit = next((c for c in B2 if np.hypot(*(c - c1)) <= 2 * r), None)
        if hit is None: return None
        ph0 = math.atan2(hit[1] - c1[1], c1[0] - hit[0]); out = {}
        cs = [c1 + 2 * r * np.array([-math.cos(p), math.sin(p)]) for p in np.linspace(ph0, ph0 + 0.5, 3000)]
        for k, e in extra.items():
            lim = PTOP + e; c = hit
            if peg_top(hit, r) < lim:
                c = next((q for q in cs if peg_top(q, r) >= lim), cs[-1])
            out[k] = round(ZRU - (c[1] + r), 1)
        return dict(meets_first_can_at=[round(v, 1) for v in hit], below_peak=round(L[1] + r - hit[1], 2), roof_clear=out)
    ex = {"bottom stop": 0.0, "switch trip (3 below)": 3.0, "hard stop (6 below)": 6.0, "hard stop and pegs 4 high": 10.0}
    N["bin_full"] = dict(nominal_can=full(R, ex), can_1mm_oversize=full(R + 0.5, ex))
    # top hand-off
    lc = np.array([X1 + GAP, ZLAND]); N["top"] = dict(land_z=round(ZLAND, 2), can_top_on_land=round(ZLAND + 2 * R, 2), clear_roof_flat=round(ZRU - ZLAND - 2 * R, 2))
    def roof_gap(c, r=R):
        g = 99.0
        for x in np.linspace(0, X1, 400):
            zr = ZRU + (CH_Z * (x - (X1 - CH_X)) / CH_X if x > X1 - CH_X else 0.0); dx = x - c[0]
            if abs(dx) < r: g = min(g, zr - (c[1] + math.sqrt(r * r - dx * dx)))
        return g
    for gp in (3.3, 5.3, 10.3):
        lc = np.array([X1 + gp, ZLAND]); gmin = 99.0; land = None
        for t in np.linspace(0, 1.0, 4000):
            c = lc + R * np.array([-math.sin(t), math.cos(t)])
            if c[0] < X1: gmin = min(gmin, roof_gap(c))
            zl = ZE + S * (X1 - c[0]) if c[0] <= X1 else -99
            if c[1] - R * KF <= zl or np.hypot(c[0] - X1, c[1] - ZE) <= R: land = c; break
        N["top"]["gap_%.1f" % gp] = dict(min_roof_clear=round(gmin, 2), lands_on_ledge_at_x=round(float(land[0]), 1), drop=round(float(ZLAND + R - land[1]), 2))
    N["top"]["worst_clear_can_1mm_big_land_1_high"] = round(N["top"]["gap_5.3"]["min_roof_clear"] - 2.0, 2)
    v_pad = math.sqrt(0.38 ** 2 + (4 / 3) * 9.81 * (ZL - zf(XL) - 2.5) / 1000); v_back = 0.5 * v_pad; v_need = math.sqrt(2 * 9.81 * (ZL - zf(XL)) / 1000)
    N["top"]["speed_at_pad"] = round(v_pad, 2); N["top"]["rebound_cor_0p5"] = round(v_back, 2); N["top"]["speed_to_climb_lip"] = round(v_need, 2); N["top"]["energy_ratio"] = round((v_need / v_back) ** 2, 1)
    N["top"]["energy_ratio_3_lip_before"] = round((math.sqrt(2 * 9.81 * 0.003) / 0.19) ** 2, 1)
    N["top"]["hole_gap_in_contact_line"] = round(2 * math.sqrt(max((HOLE / 2) ** 2 - (XC - XP) ** 2, 0)), 1)
    N["top"]["can_end_past_hole_edge_at_10_off"] = round(G.LCAN / 2 - 10 - YP - HOLE / 2, 1)
    N["travel"] = dict(speed_to_leave=round(v_need, 2), run_speed=0.03, sideways_g_to_leave_pad=round(S, 3))
    # shell mass and moments
    vol = sum(m.volume() for m, _ in container()) / 1000.0; m_shell = vol * 1.2 / 1000 + 0.012
    N["shell"] = dict(volume_cm3=round(vol, 0), mass_kg=round(m_shell, 3), gondola_mass_kg=0.165, outside=[2 * YE, X1, round(ROOF_TOP - (ZF0 - 2.0), 1)])
    w_e = (0.38 - 0.165 + m_shell) * 9.81; N["shell"]["empty_moving_weight_N"] = round(w_e, 2); N["shell"]["magnet_margin"] = [round(6 / w_e, 1), round(9 / w_e, 1)]
    N["moment"] = dict(normal_full_can=round((W_CAN * (XC - X_WHEEL) + m_shell * 9.81 * (36 - X_WHEEL)) / 1000, 2),
                       jam={k: [round(F * (XP - X_WHEEL) / 1000, 1), round(100 * F * (XP - X_WHEEL) / 1000 / M_RATE)] for k, F in F_STALL.items()})
    # gondola as built, same pegs
    Lg = np.array([XSTEP_G, ZSILL_G]); topg = Lg + np.array([0, R]); xr = G.ROOF_X
    N["gondola"] = dict(step_x=XSTEP_G, step_above_floor=round(ZSILL_G - ZF1, 2), ledge_edge_z=round(ZE, 2), ledge_rises_to_room=round(ZE - ZSILL_G, 2), roof_covers_x_to=xr, roof_underside=75.7,
                        can_top_peak_at_step=round(topg[1] + R, 2), can_surface_under_roof_edge=round(topg[1] + math.sqrt(R * R - (XSTEP_G - xr) ** 2), 1),
                        clear_under_roof_edge=round(75.7 - topg[1] - math.sqrt(R * R - (XSTEP_G - xr) ** 2), 1), above_can_at_peak="open")
    N["budget"] = dict(roof_above_hanger_top=round(ROOF_TOP - ZHT, 1), gondola=26.2, old_container=20.2, clear_parked=round(9.0 + 26.2 - (ROOF_TOP - ZHT), 1), clear_hard_stop=round(3.0 + 26.2 - (ROOF_TOP - ZHT), 1),
                       floor_underside_lowest=round(ZF0 - 2.0, 1), gondola_floor_underside_lowest=round(G.FLOOR_UND[0][1], 1))
    trav = round(PTOP - pt0 + 6.0 + 4.0, 1); fmax = 2 * (PRELOAD + K_SPRING * trav)
    N["sprung_pegs"] = dict(preload_each=PRELOAD, needed_each=round(f3 / 2, 1), rate=K_SPRING, worst_compression=trav, max_force_total=round(fmax, 1),
                            moment=round(fmax * (XP - X_WHEEL) / 1000, 2), pct_of_rating=round(100 * fmax * (XP - X_WHEEL) / 1000 / M_RATE),
                            installed_length=Z_WASH - 1 - BAR_Z1, floor_underside_to_washer_at_hard_stop=round(zf(XP) - 2.0 - 6.0 - (Z_WASH + 4), 1))
    N["PTOP"] = PTOP
    return N


# ------------------------------------------------------------------ solids (simple shapes, for the picture and the mass estimate)
def floor_profile():
    return [(0, ZF0 - 2.0), (XL, zf(XL) - 2.0), (X1, ZE - 2.6), (X1, ZE), (XL, ZL), (XL, zf(XL)), (0, ZF0)]


def casting_boxes():
    m = Manifold(); zb = ZF0 - 2.0
    for x0 in (0.0, X1 - 8):
        for y0 in (-YE, YE - 8):
            for z0 in (zb, ROOF_TOP - 6): m += box(x0, x0 + 8, y0, y0 + 8, z0, z0 + 6)
    return m


def container():
    """dark red body, black corner castings (flush), grey door rods, white name inlaid flush in the roof, foam pad. Back and hook are the gondola's."""
    red = ext_y(floor_profile(), -YE, YE)
    for y in (-YP, YP): red -= rod_z(HOLE / 2, XP, y, -8, 3)
    red += box(0, W_BACK, -YE, YE, ZF0, ZRU)
    roof = box(0, X1, -YE, YE, ZRU, ROOF_TOP) - ext_y([(X1 - CH_X, ZRU - 0.01), (X1 + 0.01, ZRU - 0.01), (X1 + 0.01, ZRU + CH_Z)], -YE - 1, YE + 1)
    for y in np.arange(-63, 64, 7.0): roof -= box(3, 46, y - 1.8, y + 1.8, ROOF_TOP - 0.6, ROOF_TOP + 1)
    red += roof
    zb = ZF0 - 2.0
    far = box(0, X1, YI, YE, zb, ZRU)
    for x in np.arange(13.5, 64, 7.0): far -= box(x - 1.8, x + 1.8, YE - 0.6, YE + 1, zb + 7, ZRU - 5)
    door = box(0, X1, -YE, -YI, zb, ZRU) - box(8, X1 - 8, -YE - 1, -YE + 1.2, zb + 7, ZRU - 5)
    hole = rod_y(6.0, XC, ZC, -YE - 2, YE + 2)
    red += (far + door); red -= hole
    tub = M.GONDOLA["tub"]; red += (tub ^ box(-20, 0.0, -80, 80, -60, 90)) + box(0, W_BACK, -39, 39, -42.2, ZF0)            # hook from the gondola tub; foot tab as a plain plate on the hanger tail
    steel = Manifold(); dark = box(38.2, 38.8, -YE + 1.1, -YE + 1.3, zb + 7, ZRU - 5)
    for x in (15.0, 29.0, 48.0, 62.0):
        steel += rod_z(1.0, x, -YE + 1.0, zb + 8, ZRU - 6)
        dark += box(x - 2.5, x + 2.5, -YE + 0.3, -YE + 1.3, zb + 9, zb + 12) + box(x - 2.5, x + 2.5, -YE + 0.3, -YE + 1.3, ZRU - 10, ZRU - 7)
    for x0, x1 in ((15.0, 26.0), (51.0, 62.0)): steel += box(x0, x1, -YE + 0.1, -YE + 1.0, 28, 30)
    dark -= hole
    cast = casting_boxes() ^ red; red -= cast
    txt, _ = C.text_solid("KITT LINES", 51.0, 18.0, ROOF_TOP - 0.6, 0.62)
    red -= txt
    return [(red, "cred"), (cast, "dark"), (steel, "steel"), (dark, "dark"), (txt, "letter"), (G.PAD, "pad")]


def catcher(ptop):
    """fixed catcher on the C-beam sides: bin, arms and pads from the earlier concept, peg bar, two M5 dome-nut pegs, beam posts."""
    z0 = ZE - 1.5; parts = B.catcher(80.0, z0)
    bar = box(XP - 7, XP + 7, -B.YA1, B.YA1, BAR_Z0, BAR_Z1); steel = Manifold(); dome = Manifold(); post = Manifold(); eye = Manifold()
    for y in (-YP, YP):
        steel += rod_z(2.5, XP, y, BAR_Z0 - 9, ptop - 5) + rod_z(4.6, XP, y, BAR_Z0 - 5, BAR_Z0) + rod_z(5.0, XP, y, Z_WASH - 1, Z_WASH + 4)
        steel += rod_z(3.7, XP, y, BAR_Z1, Z_WASH - 1) - rod_z(2.9, XP, y, BAR_Z1 - 1, Z_WASH)                      # spring, drawn as a sleeve
        dome += rod_z(4.3, XP, y, ptop - 7, ptop - 2.5) + rod_z(3.6, XP, y, ptop - 2.5, ptop - 1) + rod_z(2.4, XP, y, ptop - 1, ptop)
    for s in (1, -1):
        a, b = sorted((s * B.YA0, s * B.YA1)); bar += box(XP - 7, XP + 7, a, b, BAR_Z0, -12)                        # drop link from the arm down to the bar
        for x, zc in ((XC, ZC), (118.0, -6.1 + z0 + 3.0 + R)):
            post += box(x - 7, x + 7, a, b, 20, zc + 8); eye += rod_y(3.0, x, zc, a - 0.3, b + 0.3)
    return parts + [(bar, "fixed"), (dome, "fixed"), (steel, "steel"), (post, "bin"), (eye, "dark")]


if __name__ == "__main__":
    N = numbers()
    json.dump(N, open(HERE + "/closed_container_catcher.json", "w"), indent=1)
    print(json.dumps(N, indent=1))
