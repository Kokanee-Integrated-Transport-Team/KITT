"""Train lifter, layout P3 (the layout P2 model with a shorter wall plate: LP 28 to 23.5 and BETA 6 to 7.2 degrees, so the wall plate and the land end where layout P ended and fit in front of the gondola with the track 193 from the wall). P2 text follows: copy of the layout P model, lifter_model.py, with a longer approach and added cases.
Changed against P: T_TOUCH 6.5 to 11.0 and STROKE 25 to 29.5, so the hold-down screws of the fingers are over the car side rails
before the edges touch the can. Added at the end: finger-limited off-centre case, skewed can, tolerance stack, empty can.

Original text: the can on two plate edges. Kinematics, statics, roll-over, car tipping, cycle.

Two plates close from the two sides of the car. Each has a rounded edge (radius RE) along the track. The wall-side
edge is D_EDGE lower than the room-side edge. x across the track (wall on -x), z up from the rail top, mm, N.
Sizes of the can, car, strips and rails are read from ../pusher_test/make_train_pusher_test.py (layout A).
Nothing here has been built or tested. EST marks estimates.
"""
import sys, os, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
DC = os.path.dirname(HERE)
for p in ("pusher_test", "pusher_test_g", "pusher_test_gk"): sys.path.insert(0, os.path.join(DC, p))
import numpy as np
import make_train_pusher_test as A

R, CZ, W_CAN, MU, FLANGE, GH = A.CAN_R, A.CZ, A.CAN_M * A.G, A.MU, A.FLANGE, A.GAUGE_HALF
TR = A.TR

# ---------------- design choices ----------------
RE = 1.5                       # radius of both plate edges
RC = R + RE                    # can centre to edge centre when touching
BOT = 18.0                     # underside of both plates: 0.75 above the strip tops, 1.5 above the car side rails
BETA = 7.2                     # degrees, top of the wall plate slopes down toward the wall
LP = 23.5                      # wall plate, tip to rear edge
FEATHER = 0.8                  # wall plate thickness at its rear edge
D_EDGE = 3.0                   # room edge above wall edge
T_TOUCH = 11.0                  # travel from HOME to first contact with a seated, centred can
STROKE, OVER, BACK = 29.5, 1.5, 2.0     # HOME to CLOSED; hard stops 1.5 past CLOSED and 2 behind HOME
V_CLOSE, V_OPEN = 20.0, 40.0   # mm/s, each plate
LAND_X = -24.5                 # track end of the fixed land (2 outside the train outline)
SB, CB = math.sin(math.radians(BETA)), math.cos(math.radians(BETA))
ZWC = BOT + FEATHER - RE / CB + (LP - RE) * SB / CB      # wall edge centre height
slope_z = lambda u: ZWC + RE / CB - u * SB / CB          # top of the wall plate, u = distance behind the edge centre


def setup(d=D_EDGE):
    """HOME positions of the two edge centres so that both touch a seated, centred can at travel T_TOUCH."""
    cw = math.sqrt(RC ** 2 - (CZ - ZWC) ** 2); cr_ = math.sqrt(RC ** 2 - (CZ - ZWC - d) ** 2)
    return -(cw + T_TOUCH), cr_ + T_TOUCH


XW0, XR0 = setup()
LAND_END = round(XW0 + RE - LP - BACK - 1.0, 1)          # wall end of the land
STOP_X = LAND_END - 74.0                                 # ramp stop
REST_X = STOP_X + R
ramp_z = lambda x: BOT - max(LAND_END - x, 0.0) * TR


def edges(t, d=D_EDGE, xw0=None, xr0=None):
    xw0 = XW0 if xw0 is None else xw0; xr0 = XR0 if xr0 is None else xr0
    return np.array([xw0 + t, ZWC]), np.array([xr0 - t, ZWC + d])


def two_edge(Ew, Er):
    """Centre of a can resting on both edges."""
    v = Er - Ew; c = np.linalg.norm(v); h = math.sqrt(max(RC ** 2 - c * c / 4, 0.0))
    return (Ew + Er) / 2 + h * np.array([-v[1], v[0]]) / c


def roll_over(d=D_EDGE, xw0=None, xr0=None):
    """Travel at which the can centre is over the wall edge. Returns (travel, half gap, centre) or None."""
    f = lambda t: two_edge(*edges(t, d, xw0, xr0))[0] - edges(t, d, xw0, xr0)[0][0]
    lo, hi = 0.0, 0.5 * ((XR0 if xr0 is None else xr0) - (XW0 if xw0 is None else xw0)) - 0.05
    if f(hi) > 0: return None
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    Ew, Er = edges(hi, d, xw0, xr0)
    return hi, (Er[0] - Ew[0]) / 2, two_edge(Ew, Er)


cr = lambda a, b: a[0] * b[1] - a[1] * b[0]
rot = lambda n: np.array([-n[1], n[0]])


def statics(t, d=D_EDGE, mu=MU, xw0=None, xr0=None):
    """Can on both edges, plates closing slowly. The more loaded edge grips (the can rolls on it), the other slides.
    Hw, Hr: force of the can that pushes each plate back out. Vw, Vr: down load on each plate."""
    Ew, Er = edges(t, d, xw0, xr0); C = two_edge(Ew, Er)
    C2 = two_edge(*edges(t + 0.01, d, xw0, xr0)); vc = (C2 - C) / 0.01
    nw, nr = (C - Ew) / RC, (C - Er) / RC; tw, tr_ = rot(nw), rot(nr)
    gw, gr = (vc - np.array([1.0, 0])) @ tw, (vc - np.array([-1.0, 0])) @ tr_
    best = None
    for stick in ("w", "r"):
        if stick == "w":
            c = -np.sign(gr - gw)                                         # friction on the can at the room edge = c mu Nr tr
            M = np.array([nw, nr + c * mu * (tr_ - tw)]).T
        else:
            c = -np.sign(gw - gr)
            M = np.array([nw + c * mu * (tw - tr_), nr]).T
        Nw, Nr = np.linalg.solve(M, np.array([0.0, W_CAN]))
        ok = (Nr <= Nw + 1e-9) if stick == "w" else (Nw <= Nr + 1e-9)
        if stick == "w": Fw, Fr = Nw * nw - c * mu * Nr * tw, Nr * nr + c * mu * Nr * tr_
        else: Fw, Fr = Nw * nw + c * mu * Nw * tw, Nr * nr - c * mu * Nw * tr_
        row = dict(t=float(t), half_gap=float((Er[0] - Ew[0]) / 2), xc=float(C[0]), zc=float(C[1]), Nw=float(Nw), Nr=float(Nr), grip=stick,
                   Hw=float(Fw[0]), Hr=float(-Fr[0]), Vw=float(Fw[1]), Vr=float(Fr[1]),
                   theta_w=float(math.degrees(math.atan2(nw[0], nw[1]))), theta_r=float(math.degrees(math.atan2(-nr[0], nr[1]))))
        if ok or best is None: best = row
        if ok: break
    return best


def friction_roll_over(d=D_EDGE, mu=MU):
    """Travel at which the room edge load reaches zero, with friction (quasi static)."""
    t0 = roll_over(d)[0]
    for t in np.arange(T_TOUCH + 0.05, t0, 0.01):
        if statics(t, d, mu)["Nr"] <= 0: return float(t)
    return float(t0)


def offset_case(e, d=D_EDGE, mu=MU, m_car=A.M_CAR):
    """Car and can e off the centre line of the plates (+ = toward the room). The first edge to touch tips the car with
    the can still seated (if the force for that is less than the force to push the can up the far strip), until the
    other edge touches. Returns the wheel lift then, and the forces."""
    C0 = np.array([e, CZ])
    tw = (C0[0] - math.sqrt(RC ** 2 - (CZ - ZWC) ** 2)) - XW0            # travel at which each edge would touch
    tr_ = XR0 - (C0[0] + math.sqrt(RC ** 2 - (CZ - ZWC - d) ** 2))
    first = "room" if tr_ < tw else "wall"; t1 = min(tw, tr_)
    if abs(tw - tr_) < 1e-9: return dict(e=e, first="both", t1=float(t1), t2=float(t1), travel_one_edge=0.0, wheel_lift=0.0, N_tip=0.0, N_climb=0.0, mode="none", phi_deg=0.0, side_force=0.0)
    s = -1.0 if first == "room" else 1.0                                 # the can is pushed toward s
    O = np.array([s * GH, 0.0])                                          # rail the car tips about
    Rm = lambda p: np.array([[math.cos(p), -math.sin(p)], [math.sin(p), math.cos(p)]])
    centre = lambda p: O + Rm(-s * p) @ (C0 - O)

    def phi_for(t):
        Ew, Er = edges(t, d); E = Er if first == "room" else Ew
        g = lambda p: np.linalg.norm(centre(p) - E) - RC
        if g(0.0) >= 0: return 0.0
        lo, hi = 0.0, 0.3
        for _ in range(50):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if g(mid) < 0 else (lo, mid)
        return hi
    t2 = None
    for t in np.arange(t1, t1 + 8.0, 0.005):
        p = phi_for(t); Ew, Er = edges(t, d); E2 = Ew if first == "room" else Er
        if np.linalg.norm(centre(p) - E2) <= RC: t2 = t; break
    p2 = phi_for(t2)
    Ew, Er = edges(t1 + 1e-6, d); E = Er if first == "room" else Ew     # forces at first contact, car level
    n = (C0 - E) / np.linalg.norm(C0 - E); q = C0 - R * n
    P = np.array([e + s * A.STRIP_OUT, A.STRIP_TOP])                     # far strip edge
    tt = rot(n) if s < 0 else -rot(n)                                    # friction on the can: down, toward the far side
    dvec = n + mu * tt
    N_climb = abs(cr(C0 - P, np.array([0, -W_CAN])) / cr(q - P, dvec))   # can pivots up the far strip edge, car held
    M_rest = (m_car * A.G + W_CAN) * abs(O[0] - e)                       # car and seated can about the rail
    N_tip = M_rest / abs(cr(q - O, dvec))
    return dict(e=e, first=first, t1=float(t1), t2=float(t2), travel_one_edge=float(t2 - t1), phi_deg=float(math.degrees(p2)), wheel_lift=float(2 * GH * math.sin(p2)),
                N_tip=float(N_tip), N_climb=float(N_climb), mode="car and can tip together" if N_tip < N_climb else "can climbs the far strip",
                side_force=float(abs((min(N_tip, N_climb) * dvec)[0])))


# ---------------- path of the can after roll-over, and one cycle against time ----------------
def terrain(xw):
    """Points the can rolls on with the wall edge centre at xw: edge round, sloped top, rear edge, land, ramp."""
    pts = [(xw - RE * math.sin(a), ZWC + RE * math.cos(a)) for a in np.linspace(-0.3, math.radians(BETA), 12)]
    pts += [(xw - u, slope_z(u)) for u in np.arange(RE * SB, LP - RE + 1e-6, 0.25)]
    pts += [(x, BOT) for x in np.arange(min(LAND_X, xw - LP + RE), LAND_END - 1e-6, -0.25)]
    pts += [(x, ramp_z(x)) for x in np.arange(LAND_END, STOP_X - 0.01, -0.25)]
    return np.array(pts)


def can_on(T, x):
    dx = x - T[:, 0]; ok = np.abs(dx) < R
    return float(np.max(T[ok, 1] + np.sqrt(R * R - dx[ok] ** 2)))


def cycle(dt=0.02, d=D_EDGE):
    """Plate travel and can centre against time: close, lift, roll over, roll to the stop, open. Speed from the drop
    of the centre (shell turns, liquid does not: factor 1.1, no losses, EST upper bound)."""
    tro = roll_over(d)[0]; out = []; t = 0.0; trav = 0.0; state = "seated"; x = 0.0; z = CZ; v = 0.0; z_top = None; v0 = 0.0
    while t < 20:
        Ew, Er = edges(trav, d)
        if state == "seated" and trav >= T_TOUCH: state = "lift"
        if state == "lift":
            if trav >= tro:
                state = "roll"; C1, C0 = two_edge(*edges(tro, d)), two_edge(*edges(tro - 0.05, d))
                v0 = abs((C1[0] - C0[0]) / 0.05 - 1.0) * V_CLOSE / 1000; x, z = float(C1[0]), float(C1[1]); z_top = z
            else: x, z = two_edge(Ew, Er)
        elif state == "roll":
            v = math.sqrt(v0 ** 2 + 2 * A.G * max(z_top - z, 0) / 1000 / 1.1)
            x = x - v * 1000 * dt
            if x <= REST_X: x = REST_X; state = "rest"
            z = can_on(terrain(Ew[0]), x)
        out.append(dict(t=round(t, 3), travel=float(trav), can=(float(x), float(z)), state=state, v=float(v)))
        if state == "rest" and trav >= STROKE: break
        trav = min(trav + V_CLOSE * dt, STROKE); t += dt
    t_rest = out[-1]["t"]; v_stop = max(o["v"] for o in out)
    for i in range(int(0.4 / dt)): t += dt; out.append(dict(t=round(t, 3), travel=STROKE, can=out[-1]["can"], state="rest", v=0.0))
    while trav > 0:
        trav = max(trav - V_OPEN * dt, 0.0); t += dt; out.append(dict(t=round(t, 3), travel=float(trav), can=out[-1]["can"], state="open", v=0.0))
    return out, dict(t_roll_over=tro / V_CLOSE, t_closed=STROKE / V_CLOSE, t_rest=t_rest, v_stop=v_stop, v_at_roll_over=v0)


# ---------------- layout P2 additions ----------------
import itertools
FGAP = 0.5                                   # tip of the hold-down set screw above the car side rail top, set with a feeler on the real car
FGAP_TOL = 0.15                              # EST, how closely the feeler setting is made and kept
SCREW_BACK = 2.2                             # M3 set screw axis behind the finger tip
RAIL_W = CAR_HALF_ = (A.CAR_W - A.RAIL_IN) / 2   # 3.25, width of the car side rail
FINGER_Z = A.DECK + A.RAIL_H + FGAP          # 17.0, screw tip
FINGER_TIP_HOME = 25.5                       # |x| of every finger tip at HOME: 3.0 outside the train outline, 2 clear of a can riding past 3 off centre
CAR_HALF = A.CAR_W / 2
M_EMPTY = 0.015                              # kg EST, empty 355 mL can
TRUCK = 130.0                                # EST, distance between the two trucks of the flat car
FLANGE_LV = 0.8                              # EST, side force over wheel load at which a flange can climb (friction 0.3)


def finger_cap(fgap=FGAP):
    """Largest wheel lift the finger allows: the car tips about the far rail until its near side rail meets the finger."""
    return fgap * (2 * GH) / (GH + CAR_HALF)


def offset_case_p2(e, fgap=FGAP, d=D_EDGE, mu=MU, m_car=A.M_CAR):
    """Layout P case, then the hold-down finger of the plate that touched first stops the tip.
    After that the force rises to N_climb and the can climbs the far strip until the second edge touches."""
    o = offset_case(e, d, mu, m_car); o["wheel_lift_free"] = o["wheel_lift"]; o["cap"] = finger_cap(fgap)
    if o["first"] == "both": return dict(o, finger_overlap=CAR_HALF - (FINGER_TIP_HOME + SCREW_BACK - T_TOUCH), finger_load=0.0, capped=False, can_shift_on_car=0.0)
    tip = FINGER_TIP_HOME + SCREW_BACK - o["t1"]                          # set screw axis from the plate centre line at first contact
    overlap = CAR_HALF + abs(e) - tip                                     # screw axis inside the outer face of the near side rail
    capped = 0.5 <= overlap <= RAIL_W - 0.5 and o["wheel_lift_free"] > o["cap"]
    s = -1.0 if o["first"] == "room" else 1.0
    M_rest = (m_car * A.G + W_CAN) * abs(s * GH - e)
    load = max(o["N_climb"] / o["N_tip"] - 1.0, 0.0) * M_rest / (GH + CAR_HALF) if capped else 0.0
    return dict(o, wheel_lift=min(o["wheel_lift_free"], o["cap"]) if 0.5 <= overlap <= RAIL_W - 0.5 else o["wheel_lift_free"], finger_overlap=float(overlap), finger_load=float(load), capped=bool(capped),
                can_shift_on_car=float(o["travel_one_edge"]))


def skew_case(psi_deg=3.0, mu=MU):
    """Can turned psi about the vertical on the strips. The room edge meets one end and the wall edge the other end first.
    The two forces are a couple that turns the can straight against the friction of the strips."""
    psi = math.radians(psi_deg); half = A.CAN_L / 2; dx = half * math.sin(psi)
    t1 = T_TOUCH - dx / math.cos(psi)                                     # travel at which each edge meets its near end (section is wider by 1/cos)
    T_yaw = mu * W_CAN * A.STRIP_L / 4                                    # friction torque of the can on two strips, turning about its centre
    F_end = T_yaw / (2 * half * math.cos(psi))                            # force at each end to turn the can
    o = offset_case(dx)                                                   # same end offset, if the whole can were that far off (for the tip and climb forces)
    side_per_truck = T_yaw / TRUCK; wheel_load = (A.M_CAR * A.G + W_CAN) / 4
    return dict(psi_deg=psi_deg, end_offset=float(dx), first_touch_travel=float(t1), travel_to_square=float(T_TOUCH - t1), yaw_torque_Nmm=float(T_yaw), force_each_end_N=float(F_end),
                N_tip=o["N_tip"], N_climb=o["N_climb"], ratio_to_tip=float(F_end / min(o["N_tip"], o["N_climb"])), net_side_force_N=0.0, net_tip_moment_Nmm=0.0,
                side_force_per_truck_N=float(side_per_truck), lv_ratio=float(side_per_truck / 2 / wheel_load), lv_limit=FLANGE_LV,
                corner_y=float(half * math.cos(psi) + R * math.sin(psi)), corner_x=float(dx + R * math.cos(psi)))


def tolerance_stack(tol=0.3):
    """Printed dimensions off by -tol, 0 or +tol: wall edge height, room edge height, wall HOME position, room HOME position (81 cases).
    Returns the worst roll-over margin, the worst mismatch of first touch and the equivalent car offset."""
    global ZWC
    z0 = ZWC; out = dict(cases=0, roll_margin_min=99.0, roll_margin_max=-99.0, touch_mismatch_max=0.0, d_min=99.0, d_max=-99.0, past_edge_min=99.0, no_roll=0, touch_min=99.0, touch_max=-99.0)
    try:
        for dzw, dzr, dxw, dxr in itertools.product((-tol, 0.0, tol), repeat=4):
            ZWC = z0 + dzw; d = D_EDGE + dzr - dzw; xw0, xr0 = XW0 + dxw, XR0 + dxr
            r = roll_over(d, xw0, xr0); out["cases"] += 1
            if r is None or r[0] >= STROKE: out["no_roll"] += 1; continue
            tw = -math.sqrt(RC ** 2 - (CZ - ZWC) ** 2) - xw0; tr_ = xr0 - math.sqrt(RC ** 2 - (CZ - ZWC - d) ** 2)
            Ew, Er = edges(STROKE, d, xw0, xr0); past = Ew[0] - two_edge(Ew, Er)[0]
            out["roll_margin_min"] = min(out["roll_margin_min"], STROKE - r[0]); out["roll_margin_max"] = max(out["roll_margin_max"], STROKE - r[0])
            out["touch_mismatch_max"] = max(out["touch_mismatch_max"], abs(tw - tr_)); out["d_min"] = min(out["d_min"], d); out["d_max"] = max(out["d_max"], d)
            out["past_edge_min"] = min(out["past_edge_min"], past); out["touch_min"] = min(out["touch_min"], tw, tr_); out["touch_max"] = max(out["touch_max"], tw, tr_)
    finally:
        ZWC = z0
    out["equivalent_offset"] = out["touch_mismatch_max"] / 2
    return {k: (float(v) if isinstance(v, float) else v) for k, v in out.items()}


def with_can_mass(m, fn):
    """Run fn() with the can mass set to m kg."""
    global W_CAN
    w0 = W_CAN
    try:
        W_CAN = m * A.G; return fn()
    finally:
        W_CAN = w0


if __name__ == "__main__":
    print("ZWC %.3f  wall edge top %.2f  room edge top %.2f  XW0 %.2f XR0 %.2f  land end %.1f stop %.1f rest %.1f" % (ZWC, ZWC + RE, ZWC + D_EDGE + RE, XW0, XR0, LAND_END, STOP_X, REST_X))
    print("roll over", roll_over())
    for e in (-3.0, -1.5, 1.5, 3.0): print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in offset_case_p2(e).items()})
    print(skew_case()); print(tolerance_stack())
    print("empty can peak", with_can_mass(M_EMPTY, lambda: max(statics(t)["Hw"] + statics(t)["Hr"] for t in np.arange(T_TOUCH + 0.01, roll_over()[0], 0.1))))
