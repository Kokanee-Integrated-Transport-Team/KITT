"""BDT-1 bottom catcher, simplified: numbers and solids for the fixed tongue that sets the can down (concept, DRAFT).
The gondola model in ../gondola_cart_mount and the peg numbers in ../container_cart_concept are only read.
Frame: gondola local axes with the cart ON ITS BOTTOM STOP. x from the hanger face toward the room (wall at -55.1), y along the can,
z up from the seat (where the seated can touches the floor). u = height of the cart above its bottom stop.
Nothing printed or tested. EST = estimate. Run: py -B cs_model.py   (prints and writes catcher_numbers.json)"""
import sys, os, math, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
DC = os.path.dirname(HERE)
sys.path.insert(0, DC + "/gondola_cart_mount")
import numpy as np
import cm_model as M
G = M.G
Manifold, box, cs, ext_y, ext_z, rod_y = M.Manifold, G.box, G.cs, G.ext_y, G.ext_z, G.rod_y

# ------------------------------------------------------------------ from the project models (not changed here)
R, XC, ZC = G.R, G.XC, G.ZC                       # 33.1, 40.1, 33.12
LCAN = G.LCAN                                     # 123
(_, ZF0), (XSTEP, ZF1), (_, ZSTEP), (X1, ZE) = G.FLOOR_TOP      # floor falls 2 deg to the wall; step 2.5 at 56; ledge rises to 3.79 at the front edge 77
S2 = (ZF1 - ZF0) / XSTEP
SLOT_X0, SLOT_X1, SLOT_H = G.SLOT                 # finger slot already in the gondola floor: x 38 to 73.5, half width 22 at its ends
ZB = G.ZB                                         # belly underside -20
HY = G.HY                                         # 71.5 inside half length
OVER = 6.0                                        # hard stop below the bottom stop (wall_lift_v2), switch trip 3 below
PEG = json.load(open(DC + "/container_cart_concept/closed_container_catcher.json"))
W_CAN = G.M_CAN * 9.81

# ------------------------------------------------------------------ chosen dimensions (all DRAFT)
A_DEG = 3.0                                       # tongue top slope, down to the room. EST: bench test, steeper if a can sticks
TA = math.tan(math.radians(A_DEG)); CA = math.cos(math.radians(A_DEG))
RIM_CLEAR = 3.0                                   # tongue line above the cart front edge with the cart on its bottom stop (set-out value)
TX0, TX1 = 34.0, 70.5                             # tongue, x range
THW = 18.0                                        # tongue half width: 36 wide in the 44 slot, 4 clear each side
EXT_X0 = 31.0                                     # floor slot lengthened from 38 to 31 toward the wall (3 clear of the tongue)
TRAY_X0 = 80.0                                    # tray starts 3 in front of the cart front edge (as the earlier concept)
TRAY_STEP = 0.5                                   # tray entry this far below the tongue line
UNDER_CLEAR = 8.0                                 # cross plate under the cart: clear of the belly at the hard stop
ZU1 = ZB - OVER - UNDER_CLEAR                     # cross plate top -34
ZU0 = ZU1 - 6.0
YA0, YA1 = 80.0, 86.0                             # side arms (as the earlier concept)


def zl(x): return ZE + RIM_CLEAR + (X1 - x) * TA                 # tongue and tray line
def on_line(x): return np.array([x, zl(x) + R / CA])             # can centre when it rests on the line
Z0T = zl(TRAY_X0) - TRAY_STEP                                    # tray entry height
TRAY_DX = 8.0                                     # tray moved 8 out from the earlier concept so a second can waits clear of the roof edge at the hard stop
XS = 118.0 + TRAY_DX; SEAT = np.array([XS, Z0T + 30.0])                    # can seated in the tray (2 deg ramp, 2 dip, 45 deg stop: the earlier tray)


def shelf(u):
    """cart floor each side of the slot, as a polyline, cart u above the bottom stop."""
    return [(0.0, ZF0 + u), (XSTEP, ZF1 + u), (XSTEP, ZSTEP + u), (X1, ZE + u), (X1, ZE + u - 24.0)]


def seg_d(p, a, b):
    a, b, p = np.array(a, float), np.array(b, float), np.array(p, float); ab = b - a; t = np.clip(np.dot(p - a, ab) / np.dot(ab, ab), 0, 1)
    return float(np.hypot(*(p - a - t * ab)))
def d_shelf(c, u):
    s = shelf(u); return min(seg_d(c, a, b) for a, b in zip(s[:-1], s[1:]))


def release():
    """the cart comes down; the can is set on the tongue and let go by the step and then by the front edge."""
    up = zl(XC) + R / CA - ZC                                    # cart height at which the tongue takes the can
    rows = []; x = XC
    for u in np.arange(round(up, 2), -0.001, -0.05):
        xs = np.arange(x, 125.0, 0.05); ok = [d_shelf(on_line(q), u) >= R - 1e-6 for q in xs]
        blocked = next((i for i, o in enumerate(ok) if not o), None)
        x = float(xs[-1] if blocked is None else xs[max(blocked - 1, 0)]); rows.append((float(u), x))
        if blocked is None: break
    ufree = rows[-1][0]
    return up, ufree, rows


def numbers():
    N = {}
    up, ufree, rows = release()
    a_roll = 9.81 * math.sin(math.radians(A_DEG)) / 1.1          # m/s2, liquid not turning with the shell (as hc_sim, EST)
    t_edge = math.sqrt(2 * (X1 - XC) / 1000 / a_roll); t_cart = (up - ufree) / 30.0
    xt = XC - R * math.sin(math.radians(A_DEG))                  # where the line touches the seated can
    N["tongue"] = dict(slope_deg=A_DEG, x=[TX0, TX1], width=2 * THW, slot_width=2 * SLOT_H, side_clear=SLOT_H - THW, end_clear=[TX0 - EXT_X0, SLOT_X1 - TX1],
                       top_above_seat_at_bottom_stop=[round(zl(TX0), 2), round(zl(TX1), 2)], line_above_front_edge=RIM_CLEAR, line_above_step=round(zl(XSTEP) - ZSTEP, 2),
                       touches_can_at_x=round(xt, 1), tongue_behind_touch_point=round(xt - TX0, 1))
    N["set_down"] = dict(tongue_takes_can_at_u=round(up, 2), can_free_of_cart_at_u=round(ufree, 2), step_below_tongue_line_at_u=round(zl(XSTEP) - ZSTEP, 2), set_down_speed_m_s=0.03,
                         cart_time_between_the_two_s=round(t_cart, 2), can_time_to_roll_to_the_front_edge_s_EST=round(t_edge, 2),
                         note="the cart floor, step and front edge drop away over %.1f of travel (%.2f s at 30 mm/s). The can needs about %.2f s to roll that far under gravity on %.0f deg (EST), so it follows the cart parts down and is never pushed" % (up - ufree, t_cart, t_edge, A_DEG))
    N["set_out"] = dict(nominal="tongue line %.1f above the cart front edge, cart on its bottom stop" % RIM_CLEAR, low_limit=round(RIM_CLEAR - 1.0, 1), high_limit=round(UNDER_CLEAR, 1),
                        note="lower than nominal by more than %.1f: the front edge is not 1 clear. Higher by more than %.1f: the cross plate meets the belly at the hard stop" % (RIM_CLEAR - 1.0, UNDER_CLEAR))
    gap = TRAY_X0 - TX1; sag = R - math.sqrt(R * R - (gap / 2) ** 2)
    N["bridge"] = dict(gap_tongue_to_tray=gap, can_sags=round(sag, 2), front_edge_below_line_at_bottom_stop=RIM_CLEAR, front_edge_below_can=round(RIM_CLEAR - sag, 2),
                       at_switch_trip_3_below=round(RIM_CLEAR + 3 - sag, 2))
    c0 = on_line(XC); drop = c0[1] - SEAT[1]
    N["tray"] = dict(entry_x=TRAY_X0, entry_z=round(Z0T, 2), can_centre=[XS, round(float(SEAT[1]), 2)], centre_moves_out=round(XS - XC, 1), centre_falls=round(drop, 2),
                     speed_at_stop_EST=[round(math.sqrt(2 * 9.81 * drop / 1000 / (4 / 3)), 2), round(math.sqrt(2 * 9.81 * drop / 1000 / 1.1), 2)], top_pad_speed_for_comparison=0.38)
    # full tray: the second can rolls down the line until it meets the first
    xs = np.arange(XC, XS, 0.01); x2 = next(float(q) for q in xs[::-1] if np.hypot(*(on_line(q) - SEAT)) >= 2 * R); c2 = on_line(x2)
    roof_u = lambda c, u: min((62.0 + 14.0 * math.sqrt(max(1 - ((x - 38.5) / 36.5) ** 2, 0)) + u) - (c[1] + math.sqrt(R * R - (x - c[0]) ** 2)) for x in np.arange(max(c[0] - R + 0.1, 2.0), 36.0, 0.25))
    N["full_tray"] = dict(second_can_centre=[round(x2, 1), round(float(c2[1]), 2)], rests_on_tongue_at_x=round(x2 - R * math.sin(math.radians(A_DEG)), 1), on_tongue=bool(TX0 < x2 - R * math.sin(math.radians(A_DEG)) < TX1),
                          clear_of_cart_floor={"bottom stop": round(d_shelf(c2, 0.0) - R, 2), "switch trip": round(d_shelf(c2, -3.0) - R, 2), "hard stop": round(d_shelf(c2, -OVER) - R, 2)},
                          clear_of_back_wall=round(x2 - R - G.W_BACK, 1), clear_of_roof={"bottom stop": round(roof_u(c2, 0.0), 1), "hard stop": round(roof_u(c2, -OVER), 1)},
                          cart_empty_beam_inside_can_by=round(R - float(np.hypot(c2[0] - XC, c2[1] - ZC)), 1), force_on_cart_N=0.0,
                          cart_goes_up="the cart ledge picks the can up again (can centre %.1f, step at 56). Ledge and floor both fall to the wall, so it rolls back to the pad and rides up. No jam. EST: not simulated" % x2,
                          peg_concept_for_comparison="rigid pegs, closed container: stall %s N.m at the cart, %s %% of the seller figure" % tuple(PEG["moment"]["jam"]["run 0.5 A"]))
    # can on the tongue, along its axis
    N["along_the_can"] = dict(tongue_width=2 * THW, can_off_centre_limit_for_balance=THW, set_out_can_off_centre_max=10.0, margin=THW - 10.0,
                              peg_concept="pegs at 60 centres must stay under the straight can body (neck starts about 46 from the can middle, EST): 6 spare with the can 10 off")
    # floor support at the top hand-off: shelf under each can end
    def half_slot(x): return 0.0 if not (EXT_X0 <= x <= SLOT_X1) else (SLOT_H if x < SLOT_X0 else SLOT_H + min(x - SLOT_X0, SLOT_X1 - x))
    worst = max(half_slot(x) for x in np.arange(XC - 2, X1, 0.25))
    N["top_hand_off_floor"] = dict(slot_half_width_at_seat=half_slot(XC), slot_half_width_widest=worst, can_half_length=LCAN / 2,
                                   shelf_under_each_can_end_at_seat=round(LCAN / 2 - half_slot(XC), 1), at_widest=round(LCAN / 2 - worst, 1), at_widest_can_10_off=round(LCAN / 2 - 10 - worst, 1),
                                   changed_by_this_draft="no. The floor slot is lengthened only between x 31 and 38, behind the seated can's contact line at 40.1. Step, ledge and front edge are the gondola's")
    N["heights"] = dict(cross_plate_top_below_seat=-ZU1, belly_underside_below_seat=-ZB, cross_plate_clear_of_belly={"bottom stop": ZB - ZU1, "hard stop": ZB - OVER - ZU1},
                        tongue_height_over_cross_plate=round(zl(TX0) - ZU1, 1))
    hand = 20.0; arm = (158.0 + TRAY_DX - (G.X_WALL + 10))
    N["loads_EST"] = dict(can_on_tongue_moment_at_pads_Nm=round(W_CAN * (XC - (G.X_WALL + 10)) / 1000, 2), can_in_tray_plus_20N_hand_at_front_Nm=round((W_CAN * (XS - (G.X_WALL + 10)) + hand * arm) / 1000, 1), cart_moment_from_catcher_Nm=0.0)
    p = PEG["peg"]
    N["why_pegs_are_low"] = dict(peg_first_touch_above_seat=p["first_touch_top_z"], can_tips_over_lip_at=p["tips_over_top_z"], peg_top_set=p["set_top_z"], above_floor_at_peg=p["set_above_floor_at_peg"],
                                 push_travel=p["push_travel"], lip_above_floor=PEG["lip"]["above_floor"], centre_out=PEG["push"]["centre_moves_out"], centre_up=PEG["push"]["centre_moves_up"],
                                 peg_bar_top_below_seat=54.0, spring_installed_length=PEG["sprung_pegs"]["installed_length"], guide_depth=20.0)
    return N


# ------------------------------------------------------------------ solids
def slot_plan(x0, x1, h, pointed=True):
    xm = (x0 + x1) / 2; tip = h + (x1 - x0) / 2
    return cs([(x0, -h), (xm, -tip), (x1, -h), (x1, h), (xm, tip), (x0, h)]) if pointed else cs([(x0, -h), (x1, -h), (x1, h), (x0, h)])


def tub_cut():
    """the only change to the gondola: floor slot lengthened to x 31, and the same opening through the belly skin."""
    floor_ext = ext_z(slot_plan(EXT_X0, SLOT_X0 + 0.5, SLOT_H, False), -3.6, 9.0)
    belly = ext_z(slot_plan(EXT_X0, SLOT_X1, SLOT_H, True), ZB - 1.0, -3.6)             # pointed ends so it prints with the tub on end, as the floor slot
    return floor_ext, belly
def tub_new():
    a, b = tub_cut(); return M.TUB - a - b
TUB_NEW = tub_new()
GONDOLA_NEW = dict(M.GONDOLA); GONDOLA_NEW["tub"] = TUB_NEW


def tray_prof(x0=TRAY_X0, z0=None):
    z0 = Z0T if z0 is None else z0; s = z0 + 3.0
    d = TRAY_DX; top = [(x0, z0), (108 + d, -4.0 + s), (114 + d, -6.1 + s), (131.7 + d, -6.1 + s), (152 + d, 14.2 + s), (158 + d, 14.2 + s)]
    return [(x0, -14 + s), (158 + d, -14 + s)] + top[::-1]


def tongue():
    sec = cs([(TX0, ZU1 - 0.01), (TX1, ZU1 - 0.01), (TX1, zl(TX1)), (TX0 + 2.0, zl(TX0 + 2.0)), (TX0, zl(TX0) - 2.0)])
    return ext_y(sec, -THW, THW)                                                         # edge chamfers are left to the print model


def catcher():
    """one fixed assembly: tray, tongue, cross plate under the cart, two side arms, pads on the C-beam side slots. Returns [(solid, material)]."""
    XW = G.X_WALL; s = Z0T + 3.0
    tray = ext_y(cs(tray_prof()), -YA0, YA0)
    d = TRAY_DX; under = box(TX0 - 4, 86.0, -YA1, YA1, ZU0, ZU1) + box(TRAY_X0, 86.0, -YA0, YA0, ZU0, -14 + s + 0.01)     # cross plate and the riser up to the tray
    arms = Manifold(); heads = Manifold()
    for sg in (1, -1):
        a, b = sorted((sg * YA0, sg * YA1)); c, e = sorted((sg * 40.0, sg * YA1)); p, q = sorted((sg * 40.0, sg * 46.0))
        arms += box(-35, 158 + d, a, b, -13, 21) + box(TX0 - 4, 158 + d, a, b, ZU0, -13) + box(-35, -23, c, e, -13, 41) + box(XW + 2, -17, p, q, -12.7, 40.8)
        for z in (-3.0, 31.0): heads += rod_y(4.6, XW + 10, z, *sorted((sg * 46.0, sg * 48.5)))
    bar = box(152.0 + d, 159.5 + d, -72, 72, 14.2 + s - 16.0, 14.2 + s)                         # light bar across the front of the stop (144 x 16, decided)
    return [(tray + under + arms - bar, "bin"), (tongue(), "fixed"), (heads, "steel"), (bar, "lightbar")]


if __name__ == "__main__":
    N = numbers()
    t = Manifold()
    for m, _ in catcher(): t += m
    tg = tongue(); gaps = {}
    gon = Manifold()
    for v in GONDOLA_NEW.values(): gon += v
    for name, u in (("riding, 40 above", 40.0), ("tongue takes the can", N["set_down"]["tongue_takes_can_at_u"]), ("bottom stop", 0.0), ("switch trip", -3.0), ("hard stop", -OVER)):
        g = gon.translate((0, 0, u)); gaps[name] = dict(tongue_to_gondola=round(float(min(tg.min_gap(g, 30.0), 30.0)), 2), whole_catcher_to_gondola=round(float(min(t.min_gap(g, 30.0), 30.0)), 2),
                                                        overlap_mm3=round(float((t ^ g).volume()), 3))
    N["solids"] = dict(gaps_catcher_to_changed_gondola=gaps, tub_volume_cm3=[round(M.TUB.volume() / 1000, 2), round(TUB_NEW.volume() / 1000, 2)], tub_pieces=len(TUB_NEW.decompose()),
                       cut_out_cm3=round((M.TUB.volume() - TUB_NEW.volume()) / 1000, 2), tongue_cm3=round(tg.volume() / 1000, 1))
    c2 = N["full_tray"]["second_can_centre"]; wait = {}
    for yo in (0.0, 8.0):
        can2 = rod_y(R, c2[0], c2[1], yo - LCAN / 2, yo + LCAN / 2)
        wait["can %g off centre" % yo] = {k: round(float(min(can2.min_gap(gon.translate((0, 0, u)), 30.0), 30.0)), 2) for k, u in (("bottom stop", 0.0), ("switch trip", -3.0), ("hard stop", -OVER))}
    N["full_tray"]["second_can_to_changed_gondola_on_solids"] = wait
    N["tray"]["front_from_wall"] = round(159.5 + TRAY_DX - G.X_WALL, 1); N["tray"]["can_centre_from_wall"] = round(XS - G.X_WALL, 1)
    old = Manifold()
    for v in M.GONDOLA.values(): old += v
    N["solids"]["unchanged_gondola_would_hit_the_tongue_mm3"] = round(float((tg ^ old).volume()), 1)
    json.dump(N, open(HERE + "/catcher_numbers.json", "w"), indent=1)
    print(json.dumps(N, indent=1))
