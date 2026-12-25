"""Train pusher bench test, layout G: geometry, numbers, checks, STL, 3MF and slice.

A NEMA 17 lies flat beside the sled, shaft level and along the track. A 14 tooth module 1.5 pinion on the shaft runs
under a rack rail of the sled (teeth down). A motor bracket hangs the motor on two posts of the base and a keeper frame
over the sled stops the pinion lifting the rack. Nothing here has been printed or tested.

Axes and all shared sizes are those of ../pusher_test/make_train_pusher_test.py (layout A), which this script reads
and does not change: x across the track (0 = track centre, pusher on +x), y along the track, z up (0 = rail top), mm.
The motor is on the -y side. The switches, the sensor mast and its block stay on the +y side, where layout A has them.
The push bar, fingers, ramp stand, sensor mast and setting gauge are the layout A solids, unchanged.

Run:  py make_train_pusher_g.py            checks, STL, 3MF, slice
      py make_train_pusher_g.py nofile     checks and STL only
      py make_train_pusher_g.py sliceonly  3MF and slice only
"""
import sys, os, json, math, re, subprocess, zipfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "pusher_test"))
import numpy as np, trimesh
from manifold3d import CrossSection, Manifold, FillRule
import make_train_pusher_test as A
from make_train_pusher_test import box, prism, rod_y, rod_z, both, union, ear, tri_window, gap, vol, tm

TABLE, BAR, BAR_Z, STROKE, OVER, FACE_HOME, X_FIXED = A.TABLE, A.BAR, A.BAR_Z, A.STROKE, A.OVER, A.FACE_HOME, A.X_FIXED
NEMA, NEMA_HOLES, PILOT_D, SHAFT_L, T_HOLD = A.NEMA, A.NEMA_HOLES, A.PILOT_D, A.SHAFT_L, A.T_HOLD
MOTOR_L, PANCAKE_L = 40.0, 25.0                    # body lengths: motor on hand (as drawn in the earlier scripts, EST), pancake
T_PANCAKE = 0.13                                   # N.m, Spool3D 17HS10-0704S (motor_layouts/README.md)

# ---------------- design choices, layout G ----------------
MOD, TEETH, PA, BL = 1.5, 14, 20.0, 0.1            # rack and pinion; BL = backlash allowance on each part
RP = MOD * TEETH / 2                               # 10.5 pitch radius
PITCH = math.pi * MOD
T20 = math.tan(math.radians(PA))
XP = A.XP                                          # 86: pinion and motor axis, x
RACK_BACK = 2.2                                    # rack rail above the tooth roots; its top is the sled top (z = 32)
ZROOT = BAR_Z[1] - RACK_BACK                       # 29.8
ZPITCH = ZROOT - 1.25 * MOD                        # 27.925
ZTIP = ZPITCH - MOD                                # 26.425
ZS = ZPITCH - RP                                   # 17.425: shaft axis height
RUN1, RUN2 = (16.0, 22.0), (-4.0, 2.0)             # plain runners (RUN1 is the layout A rail beside the switches)
RACK_Y = (-17.0, -11.0)                            # rack rail
GEAR_Y, HUB_Y = (-18.5, -9.5), (-26.5, -18.5)      # pinion: gear under the rack, hub toward the bracket
BR_Y, BR_X, BR_Z = (-32.0, -28.0), (60.0, 112.0), (-3.6, 37.0)       # bracket upright; motor face at y = -32
CB = 2.0                                           # counterbore for the motor screw heads
RAIL_END = A.RAIL_END                              # 172
RACK_X = (76.0, 152.0)                             # toothed length at HOME
POST_X = A.POST_X                                  # ((60, 68), (104, 112))
PY, PYS = (22.3, 31.0), 26.5                       # +y posts (as layout A) and their screw line
NY, NYS = (-26.5, -19.5), -23.0                    # -y posts (under the bracket ears) and their screw line
EAR_Z = (31.0, 34.0)                               # bracket ears on the -y posts
KEEP_Z = (34.0, 38.0)                              # keeper frame
KEEP_GAP = A.KEEP_GAP                              # 0.2
COVER_X, COVER_Y = (58.4, 183.5), (-75.2, 58.2)
COVER_IN, COVER_TOP, COVER_WALL = 40.2, 41.2, 1.2
COVER_CUT = (74.0, 45.0)                           # corner left open for the sensor mast: x < 74 and y > 45


# ---------------- rack and pinion ----------------
def pinion_section():
    """Pinion outline made by rolling the rack over it (so the undercut of 14 teeth is in the shape). A tooth space points up."""
    sc = PITCH / 2 + BL; v0, v1 = RP - 1.25 * MOD, RP + MOD + 1.0
    hw = lambda v: sc / 2 + (v - RP) * T20
    cut = [(-hw(v0), v0), (hw(v0), v0), (hw(v1), v1), (-hw(v1), v1)]
    polys = []
    for th in np.arange(-1.1, 1.1001, 0.01):
        c, s = math.cos(th), math.sin(th)
        polys.append([((u + RP * th) * c - v * s, (u + RP * th) * s + v * c) for u, v in cut])
    space = CrossSection(polys, FillRule.Positive)
    g = CrossSection.circle(RP + MOD, 180)
    for k in range(TEETH): g -= space.rotate(360.0 * k / TEETH)
    return g


_PSEC = pinion_section()


def pinion_local(travel=0.0):
    """Pinion in its print position: gear on the plate (z 0 to 9), hub up (z 9 to 17)."""
    m = _PSEC.extrude(GEAR_Y[1] - GEAR_Y[0]) + rod_z(9.0, 0, 0, 9.0, 17.0)
    m -= rod_z(2.6, 0, 0, -1, 18) ^ box(-3, 2.1, -3, 3, -1, 18)                    # D bore, flat toward +x
    m -= box(4.0, 6.6, -2.85, 2.85, 9.0, 17.1)                                     # M3 nut slot, open to the hub end
    m -= Manifold.cylinder(9, 1.6).rotate((0, 90, 0)).translate((1.5, 0, 13.0))    # M3x6 set screw onto the flat
    return m.rotate((0, 0, math.degrees(travel / RP)))


def pinion(travel=0.0):
    """Pinion on the shaft (axis along y). It turns as the sled moves `travel` toward the track."""
    return pinion_local(travel).rotate((90, 0, 0)).translate((XP, GEAR_Y[1], ZS))


def rack_teeth():
    """Teeth point down. A tooth is centred on the pinion axis when the sled is at HOME."""
    out = Manifold(); s = PITCH / 2 - BL
    a, b = s / 2 + 1.25 * MOD * T20, s / 2 - MOD * T20
    k = math.ceil((RACK_X[0] - XP) / PITCH)
    while XP + k * PITCH <= RACK_X[1]:
        x = XP + k * PITCH
        out += prism([(x - a - 0.1, ZROOT + 0.3), (x - a, ZROOT), (x - b, ZTIP), (x + b, ZTIP), (x + a, ZROOT), (x + a + 0.1, ZROOT + 0.3)], *RACK_Y)
        k += 1
    return out


# ---------------- things that are not printed ----------------
def motor(length=MOTOR_L):
    h = NEMA / 2
    m = box(XP - h, XP + h, BR_Y[0] - length, BR_Y[0], ZS - h, ZS + h) + rod_y(PILOT_D / 2, XP, ZS, BR_Y[0], BR_Y[0] + 2) + rod_y(2.5, XP, ZS, BR_Y[0], BR_Y[0] + SHAFT_L)
    for sx in (-1, 1):
        for sz in (-1, 1): m += rod_y(2.8, XP + sx * NEMA_HOLES / 2, ZS + sz * NEMA_HOLES / 2, BR_Y[0] + (BR_Y[1] - BR_Y[0] - CB), BR_Y[1] + 1.0)   # screw heads, 3 tall
    return m


MOTOR = motor()
SWITCHES, SW_X, SW_TIP, ZH = A.SWITCHES, A.SW_X, A.SW_TIP, A.ZH
CAR, STRIPS, TRACK, OUTLINE, CAN_SWEEP = A.CAR, A.STRIPS, A.TRACK, A.OUTLINE, A.CAN_SWEEP


# ---------------- printed parts ----------------
def make_sled():
    f = FACE_HOME
    m = box(f, f + 3.6, -A.BAR_HY, A.BAR_HY, *BAR_Z) + box(f + 9, f + 12, -A.BAR_HY, A.BAR_HY, 24, 32)               # push bar, as layout A
    for y in (-45, 0, 45): m += box(f, f + 12, y - 1.2, y + 1.2, 24, 32)
    tip = f - A.FING_LEAD
    fing = [(tip + 1, A.FING_Z), (f + 12, A.FING_Z), (f + 12, 32), (tip + 12.5, 32), (tip, A.FING_Z + 2.5), (tip, A.FING_Z + 1)]
    m += both(lambda s: prism(fing, s * A.FING_Y[0], s * A.FING_Y[1]))                                           # fingers, as layout A
    for y0, y1 in (RUN1, RUN2): m += box(f, RAIL_END, y0, y1, *BAR_Z)                                             # plain runners
    m += box(f, RAIL_END, *RACK_Y, ZROOT, BAR_Z[1]) + rack_teeth()                                                # rack rail, teeth down
    m += box(f, RACK_X[0] - 0.6, *RACK_Y, ZTIP, BAR_Z[1]) + box(RACK_X[1] + 1.0, RAIL_END, *RACK_Y, ZTIP, BAR_Z[1])           # deeper where there are no teeth
    m += box(RAIL_END - 6, RAIL_END, RACK_Y[0], RUN1[1], ZTIP, BAR_Z[1])                                          # rear cross bar
    t0 = RAIL_END - 8
    m += prism([(t0, 22), (t0 + 2, 20), (RAIL_END - 2, 20), (RAIL_END, 22), (RAIL_END, 32), (t0, 32)], RUN1[1] - 0.1, 39.5)   # switch tab, as layout A
    m -= prism([(f - 1, A.CONTACT_Z), (f - 1, 33), (f + 1.5, 33), (f + 1.5, 32), (f, A.CONTACT_Z)], -A.BAR_HY - 1, A.BAR_HY + 1)
    return m


def make_base():
    fl = (TABLE, TABLE + BAR)
    m = box(X_FIXED, 44, -47, 47, *fl) + box(176, 182, -47, 47, *fl) + box(118, 124, RUN2[0], 42.4, *fl) + box(60, 72, 22, 47, *fl)
    wall = [(X_FIXED, TABLE), (112, TABLE), (112, BAR_Z[0]), (X_FIXED, BAR_Z[0])]
    for y0, y1 in (RUN1, RUN2):
        m += box(X_FIXED, 182, y0, y1, *fl)
        w = prism(wall, y0, y1)
        for a in (42, 76): w -= tri_window(a, a + 30, TABLE + BAR + 0.4, y0 - 1, y1 + 1)
        m += w + box(RAIL_END + 3, RAIL_END + 7, y0, y1, TABLE, 28)                                               # HOME hard stop
    for x0, x1 in POST_X:
        xm = (x0 + x1) / 2
        m += box(x0, x1, RUN1[1] - 0.5, PY[1], TABLE, BAR_Z[0]) + box(x0, x1, PY[0], PY[1], BAR_Z[0], KEEP_Z[0])   # +y post, guides the sled, as layout A
        m -= rod_z(1.4, xm, PYS, 22, KEEP_Z[0] + 1)
        m += box(x0, x1, -8.0, RUN2[0] + 0.5, TABLE, BAR_Z[0]) + box(x0, x1, -8.0, RUN2[0] - 0.3, BAR_Z[0], 26.0)  # guide on the -y side of runner 2
        m += box(xm - 1.2, xm + 1.2, NY[1], -8.0, TABLE, 24.0)                                                    # web
        m += box(x0, x1, NY[0], NY[1], TABLE, EAR_Z[0]) - rod_z(1.4, xm, NYS, 19, EAR_Z[0] + 1)                    # -y post under the bracket ear
    sp = box(110, 182, 40, 42.4, TABLE, 17)                                                                       # switch plate, as layout A
    for k, (a, b) in SW_X.items():
        c = (a + b) / 2; x0, x1 = c - A.SW_HOLE_SP / 2 - 3, c + A.SW_HOLE_SP / 2 + 3
        sp -= rod_y(1.4, x0, ZH, 39, 44) + rod_y(1.4, x1, ZH, 39, 44) + box(x0, x1, 39, 44, ZH - 1.4, ZH + 1.4)
    m += sp
    blk = box(60, 72, 41, 47, TABLE, 20)                                                                          # sensor mast block, as layout A
    for z in (6.0, 14.0): blk -= rod_y(1.4, 66, z, 40, 48)
    m += blk
    for x in (43.5, 179):                                                                                         # front ears at 43.5, so that nothing is closer than 38
        for s in (-1, 1): m += ear(x, s * 50)
    return m


def make_bracket():
    m = box(*BR_X, *BR_Y, *BR_Z) - rod_y(PILOT_D / 2 + 0.25, XP, ZS, BR_Y[0] - 1, BR_Y[1] + 1)
    for sx in (-1, 1):
        for sz in (-1, 1):
            x, z = XP + sx * NEMA_HOLES / 2, ZS + sz * NEMA_HOLES / 2
            m -= rod_y(1.7, x, z, BR_Y[0] - 1, BR_Y[1] + 1) + rod_y(3.1, x, z, BR_Y[1] - CB, BR_Y[1] + 1)
    for (x0, x1), (e0, e1) in zip(POST_X, ((60.0, 67.0), (105.0, 112.0))):
        m += box(e0, e1, BR_Y[1] - 0.1, NY[1], *EAR_Z) - rod_z(1.7, (x0 + x1) / 2, NYS, EAR_Z[0] - 1, EAR_Z[1] + 1)
    return m


def make_keeper():
    y0, y1 = NY[0], PY[1]
    m = box(60, 112, y0, y0 + 5.0, *KEEP_Z) + box(60, 112, 25.0, y1, *KEEP_Z) + box(XP - 4, XP + 4, y0, y1, *KEEP_Z)
    zp = (BAR_Z[1] + KEEP_GAP, KEEP_Z[0] + 0.1)
    for x0, x1 in POST_X:
        m += box(x0, x1, y0, y1, *KEEP_Z)
        for r0, r1 in (RUN1, RUN2): m += box(x0, x1, r0 + 0.3, r1 - 0.3, *zp)                                     # pads over the plain runners
        for y in (PYS, NYS): m -= rod_z(1.7, (x0 + x1) / 2, y, 30, 45)
    m += box(XP - 6, XP + 6, RACK_Y[0] + 0.3, RACK_Y[1] - 0.3, *zp)                                               # pad over the rack rail, above the pinion
    return m


def make_cover():
    (x0, x1), (y0, y1), w = COVER_X, COVER_Y, COVER_WALL
    cx, cy = COVER_CUT
    m = A.prism_z([(x0, y0), (x1, y0), (x1, y1), (cx, y1), (cx, cy), (x0, cy)], COVER_IN, COVER_TOP)             # top
    m += box(x0, x1, y0, y0 + w, TABLE, COVER_IN) + box(cx, x1, y1 - w, y1, TABLE, COVER_IN)                  # side walls
    m += box(cx, cx + w, cy, y1, TABLE, COVER_IN)                                                                 # return wall beside the mast
    rear = box(x1 - w, x1, y0, y1, TABLE, COVER_IN)
    for s in (-1, 1): rear -= box(x1 - w - 1, x1 + 1, min(s * 44.2, s * 55.8), max(s * 44.2, s * 55.8), TABLE - 1, TABLE + BAR + 0.4)   # over the base screw ears
    m += rear + box(x0, x0 + w, y0, cy, 34.0, COVER_IN)                                                           # front lip, stiffens the open edge
    return m


SLED, BASE, BRACKET, KEEPER, COVER, PINION = make_sled(), make_base(), make_bracket(), make_keeper(), make_cover(), pinion(0)
RAMP, MAST, GAUGE = A.RAMP, A.MAST, A.GAUGE                    # layout A solids, unchanged
sled_at = lambda t: SLED.translate((-t, 0, 0))
PARTS = dict(pusher_base_g=BASE, motor_bracket=BRACKET, keeper=KEEPER, pinion_14=pinion_local(0), sled_g=SLED, ramp_stand=RAMP, sensor_mast=MAST, setting_gauge=GAUGE, cover=COVER)
NAMES = dict(pusher_base_g="Pusher base G", motor_bracket="Motor bracket", keeper="Keeper frame", pinion_14="Pinion, 14 teeth", sled_g="Push bar sled G with rack",
             ramp_stand="Ramp stand with lip, stop and fences", sensor_mast="Sensor mast", setting_gauge="Setting gauge", cover="Cover (OPTIONAL)")
CHANGED = dict(pusher_base_g="new", motor_bracket="new", keeper="new", pinion_14="new", sled_g="new", ramp_stand="same as layout A", sensor_mast="same as layout A", setting_gauge="same as layout A", cover="new, optional")
FLIPX = lambda m: m.rotate((180, 0, 0))
POSE = dict(pusher_base_g=lambda m: m, ramp_stand=lambda m: m, pinion_14=lambda m: m, sled_g=FLIPX, keeper=FLIPX, cover=FLIPX, setting_gauge=FLIPX,
            motor_bracket=lambda m: m.transform([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0]]),
            sensor_mast=lambda m: m.transform([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0]]))
HOW = dict(pusher_base_g="As used, base on the plate", motor_bracket="Motor face down, ears up", keeper="Top face down, pads up", pinion_14="Gear down, hub up", sled_g="Top face down, fingers and teeth up",
           ramp_stand="As used", sensor_mast="On its side, shelf up", setting_gauge="Lugs up", cover="Top face down, walls up")


def print_pose(k, m):
    m = POSE[k](m); b = m.bounding_box(); m = m.translate((-b[0], -b[1], -b[2]))
    return m.set_tolerance(1e-4).simplify(1e-4)        # joins vertices closer than 0.0001 mm, so the STL has no sliver faces


# ---------------- numbers ----------------
def numbers():
    A.RP, A.TEETH = RP, TEETH                      # layout A formulas, with the layout G pinion (in memory only)
    d = A.numbers()
    d["teeth"], d["pitch_radius"] = TEETH, RP
    d["steps_per_s_push"] = A.V_PUSH * d["steps_per_mm"]
    d["jam_force_target_N"] = 14.0
    d["current_fraction_for_target"] = d["jam_force_target_N"] / d["force_at_holding_torque_N"]      # EST: torque in proportion to current
    d["usable_at_low_current_N"] = 0.5 * d["jam_force_target_N"]
    d["margin_at_low_current"] = d["usable_at_low_current_N"] / d["push_force_max_N"]
    d["rack_lift_at_push_N"] = d["push_force_max_N"] * T20
    d["rack_lift_at_jam_N"] = d["jam_force_target_N"] * T20
    d["pancake_force_full_N"] = T_PANCAKE / (RP / 1000)
    d["shaft_axis_z"], d["motor_top_z"], d["keeper_top_z"], d["cover_top_z"] = ZS, ZS + NEMA / 2, KEEP_Z[1], COVER_TOP
    d["motor_to_board_mm"] = ZS - NEMA / 2 - TABLE
    d["backlash_extra_when_sled_lifts"] = 2 * KEEP_GAP * T20
    return d


# ---------------- checks ----------------
def checks():
    rows = []; N = numbers()
    C = lambda name, ok, note: (rows.append((name, bool(ok), note)), print(("PASS  " if ok else "FAIL  ") + name + ": " + note))
    fixed_p = dict(base=BASE, bracket=BRACKET, keeper=KEEPER, motor=MOTOR, mast=MAST, sw_home=SWITCHES["HOME"], sw_ext=SWITCHES["EXTENDED"], cover=COVER)
    fixed_r = dict(ramp=RAMP, sw_ramp=SWITCHES["RAMP END"])
    fixed = {**fixed_p, **fixed_r}
    fmt = lambda d: ", ".join("%s %.2f" % (k, v) for k, v in sorted(d.items(), key=lambda kv: kv[1]))
    # 1
    ks = list(fixed); ov = [(a, b, round(vol(fixed[a], fixed[b]), 2)) for i, a in enumerate(ks) for b in ks[i + 1:] if vol(fixed[a], fixed[b]) > 0.01]
    ov += [("pinion", k, round(vol(PINION, m), 2)) for k, m in fixed.items() if k != "motor" and vol(PINION, m) > 0.01]
    pg = {k: gap(PINION, m, 30) for k, m in fixed.items() if k != "motor"}
    fg = dict(bracket_to_posts=gap(BRACKET, BASE, 9), keeper_to_bracket_upright=gap(KEEPER, BRACKET - box(0, 200, BR_Y[1], 0, EAR_Z[0] - 1, EAR_Z[1] + 1), 9), motor_to_base=gap(MOTOR, BASE, 30),
              motor_to_cover=gap(MOTOR, COVER, 30), keeper_to_cover=gap(KEEPER, COVER, 30), bracket_to_cover=gap(BRACKET, COVER, 30), mast_to_cover=gap(MAST, COVER, 30), base_to_cover=gap(BASE, COVER, 30),
              switches_to_cover=min(gap(SWITCHES["HOME"], COVER, 30), gap(SWITCHES["EXTENDED"], COVER, 30)), motor_heads_to_keeper=gap(MOTOR, KEEPER, 30))
    C("fixed parts do not overlap each other", not ov, "overlaps: %s; pinion to fixed parts: %s; other gaps: %s" % (ov or "none", fmt(pg), fmt(fg)))
    N["pinion_gaps"], N["fixed_gaps"] = pg, fg
    # 2
    worst, mins = 0.0, {}
    ts = np.arange(0.0, STROKE + OVER + 1e-6, 1.0)
    for t in ts:
        s = sled_at(t)
        for k, m in fixed.items():
            worst = max(worst, vol(s, m))
            if abs(t % 5) < 1e-6 or t >= STROKE: mins[k] = min(mins.get(k, 99), gap(s, m, 20))
    C("sled clears every fixed part from HOME to the hard stop (%d positions)" % len(ts), worst < 0.01, "largest overlap %.2f mm3; smallest gaps: %s" % (worst, fmt(mins)))
    N["sled_gaps"] = mins
    C("keeper clearance over the sled", abs(mins["keeper"] - KEEP_GAP) < 0.02 and mins["bracket"] > 1.0, "keeper pads %.2f above the two runners and the rack rail through the stroke (sliding fit); bracket to sled %.2f" % (mins["keeper"], mins["bracket"]))
    # 3
    wv, mg = 0.0, 99; tt = np.arange(0.0, STROKE + OVER + 1e-6, 0.5)
    for t in tt:
        p = pinion(t); s = sled_at(t); wv = max(wv, vol(s, p)); mg = min(mg, gap(s, p, 5))
    C("rack and pinion turn together without overlap (%d positions)" % len(tt), wv < 0.05, "largest overlap %.3f mm3, smallest gap %.2f mm (backlash, sled down on the walls); %.2f more across the teeth when the sled lifts %.1f to the keeper"
      % (wv, mg, N["backlash_extra_when_sled_lifts"], KEEP_GAP))
    N["mesh_gap"] = mg
    k0 = math.ceil((RACK_X[0] - XP) / PITCH); k1 = math.floor((RACK_X[1] - XP) / PITCH); need = (XP - 8, XP + STROKE + OVER + 8)
    C("rack teeth cover the pinion over the whole travel", XP + k0 * PITCH <= need[0] and XP + k1 * PITCH >= need[1], "tooth centres %.1f to %.1f at HOME, needed %.1f to %.1f" % (XP + k0 * PITCH, XP + k1 * PITCH, *need))
    # 4
    carset = CAR + STRIPS + TRACK; wv, mg = 0.0, 99
    for t in ts:
        s = sled_at(t); wv = max(wv, vol(s, carset)); mg = min(mg, gap(s, carset, 20))
    C("sled passes over the car, side rails, triangle strips and track without touching", wv < 0.01 and mg >= 0.35, "largest overlap %.2f mm3, smallest gap %.2f mm (finger over the side rail)" % (wv, mg))
    N["finger_gap_model"] = mg
    # 5
    home = dict(fixed_p, sled=sled_at(0), pinion=PINION); allp = {**home, **fixed_r}
    g_out = {k: gap(m, OUTLINE, 80) for k, m in allp.items()}; g_can = {k: gap(m, CAN_SWEEP, 80) for k, m in allp.items()}
    lo, lc = min(g_out, key=g_out.get), min(g_can, key=g_can.get)
    C("pusher at HOME: every part is outside the train outline %.0f x %.0f (EST)" % (A.OUT_W, A.OUT_H), min(g_out.values()) >= 1.9,
      "closest: %s %.1f mm; sled %.1f, pusher base %.1f, bracket %.1f, motor %.1f, keeper %.1f, cover %.1f, HOME switch %.1f" % (lo, g_out[lo], g_out["sled"], g_out["base"], g_out["bracket"], g_out["motor"], g_out["keeper"], g_out["cover"], g_out["sw_home"]))
    C("pusher at HOME: every part clears a can riding past on a car", min(g_can.values()) >= 3.0,
      "closest: %s %.1f mm; sled %.1f, ramp stand %.1f, sensor mast %.1f, pusher base %.1f, bracket %.1f, motor %.1f, cover %.1f" % (lc, g_can[lc], g_can["sled"], g_can["ramp"], g_can["mast"], g_can["base"], g_can["bracket"], g_can["motor"], g_can["cover"]))
    C("no fixed part of the pusher is closer than %.0f to the track centre" % X_FIXED, all(m.bounding_box()[0] >= X_FIXED - 1e-6 for k, m in fixed_p.items() if k != "mast") and PINION.bounding_box()[0] >= X_FIXED,
      "lowest x: base %.1f, bracket %.1f, motor %.1f, keeper %.1f, cover %.1f, pinion %.1f (the sensor mast reaches over the track above the outline, as in layout A)"
      % tuple(m.bounding_box()[0] for m in (BASE, BRACKET, MOTOR, KEEPER, COVER, PINION)))
    N["gauge_gaps"], N["can_sweep_gaps"] = g_out, g_can
    # 6
    under = box(-16, 16, -300, 300, TABLE - 1, 0.0); below = box(-400, 400, -400, 400, TABLE - 50, TABLE - 0.001)
    C("nothing is under or between the rails, and nothing is below the board top", all(vol(m, under) < 0.01 for m in fixed.values()) and all(vol(m, below) < 0.001 for m in list(fixed.values()) + [PINION, SLED]),
      "pusher base starts %.0f mm from the track centre; lowest point of the motor %.2f above the board, of the bracket %.2f" % (X_FIXED, N["motor_to_board_mm"], BR_Z[0] - TABLE))
    # 7
    frames = A.cycle_frames(); wv, wf = 0.0, 99; still = RAMP + CAR + STRIPS
    for fr in frames[::2]:
        c = A.can_at(*fr["can"]); s = sled_at(fr["travel"]); wv = max(wv, vol(c, s) + vol(c, still))
        wf = min(wf, gap(c, RAMP ^ box(-200, 0, 60, 80, -10, 60), 20), gap(c, RAMP ^ box(-200, 0, -80, -60, -10, 60), 20))
    C("can does not pass through the bar, car, strips or ramp through the cycle", wv < 2.0, "largest overlap %.2f mm3 (rolling contact, numerical); can end to fence %.1f mm each side when centred" % (wv, wf))
    C("fingers are over the car side rail before the bar touches the can", N["finger_tip_at_contact"] <= A.RAIL_IN / 2 - 2, "bar touches the can after %.1f mm of travel; finger tip is then at x = %.1f, side rail at %.2f to %.2f"
      % (N["first_contact_travel"], N["finger_tip_at_contact"], A.RAIL_IN / 2, A.RAIL_IN / 2 + 1))
    C("stroke moves the can past the lip", N["can_centre_when_extended_if_it_did_not_roll"] <= A.LIP_X - 3, "at EXTENDED a can that had not rolled on its own would have its centre at x = %.1f; the lip is at %.1f"
      % (N["can_centre_when_extended_if_it_did_not_roll"], A.LIP_X))
    # 8
    tab = lambda t: (RAIL_END - 6 - t, RAIL_END - 2 - t); h, e = tab(0), tab(STROKE)
    C("HOME and EXTENDED levers are under the sled tab at the ends of the stroke only", h[0] <= SW_TIP["HOME"] <= h[1] and e[0] <= SW_TIP["EXTENDED"] <= e[1] and tab(10)[1] + 2 < SW_TIP["HOME"] and SW_TIP["EXTENDED"] < tab(STROKE - 10)[0] - 2,
      "tab flat %.0f to %.0f at HOME (lever tip %.0f), %.0f to %.0f at EXTENDED (lever tip %.0f); lever held at %.1f, operating point %.1f, end of travel %.1f above the hole line (EST switch sizes). Switches are on the +y side, the motor on the -y side"
      % (*h, SW_TIP["HOME"], *e, SW_TIP["EXTENDED"], A.SW_PRESS, A.SW_OP, A.SW_LIMIT))
    hs = gap(sled_at(STROKE + OVER), BASE, 5); hh = gap(sled_at(-3.0), BASE, 5)
    C("hard stops: sled meets the base at %.0f past EXTENDED and 3 behind HOME" % OVER, hs < 0.01 and hh < 0.01 and vol(sled_at(STROKE + OVER), BASE) < 0.01, "gap %.2f at travel %.0f (tab on the rear +y post), %.2f at travel -3 (runners on the HOME stops)" % (hs, STROKE + OVER, hh))
    c = A.can_at(A.REST_X, float(A.can_z(A.REST_X)[0]))
    C("ramp end switch body is below the can at rest", gap(c, SWITCHES["RAMP END"], 20) > 0.3, "body top %.2f mm below the can (ramp stand unchanged)" % gap(c, SWITCHES["RAMP END"], 20))
    # 9
    gg = min(gap(GAUGE, BASE, 10), gap(GAUGE, RAMP, 10)); gv = vol(GAUGE, BASE + RAMP + TRACK)
    C("setting gauge (unchanged) sits on the rails and touches both stands", gv < 0.01 and gg < 0.01, "overlap %.2f mm3, gap to the stands %.2f mm" % (gv, gg))
    # 10 access and assembly
    key = rod_z(1.5, XP, (HUB_Y[0] + HUB_Y[1]) / 2, ZS + 9.0, 90.0); t_up = RP * math.pi / 2
    k_off = dict(base=gap(key, BASE, 30), bracket=gap(key, BRACKET, 30), sled=gap(key, sled_at(t_up), 30), motor=gap(key, MOTOR, 30), mast=gap(key, MAST, 30))
    k_on = vol(key, KEEPER)
    C("hand access to the pinion set screw", min(k_off.values()) > 0.5, "3 mm wide path straight up from the set screw with the sled at travel %.1f (screw on top) and the keeper off: gaps %s. With the keeper on the path is blocked (%.0f mm3): take the keeper off, or set the screw on the bench"
      % (t_up, fmt(k_off), k_on))
    dg = {}
    for sx in (-1, 1):
        for sz in (-1, 1):
            drv = rod_y(3.0, XP + sx * NEMA_HOLES / 2, ZS + sz * NEMA_HOLES / 2, BR_Y[1] + 1.0, 120.0)
            dg["x%+d z%+d" % (sx, sz)] = min(gap(drv, BRACKET, 30), gap(drv, PINION, 30))
    C("hand access to the four motor screws", min(dg.values()) > 0.3, "6 mm wide driver path along the shaft direction from each screw head, bracket in the hand with or without the pinion fitted: smallest gap %.2f (to the pinion tips %.2f at the closest turn)"
      % (min(dg.values()), XP - NEMA_HOLES / 2 + 3.0 and (NEMA_HOLES / 2 - 3.0 - (RP + MOD))))
    kg = min(gap(rod_z(3.5, (x0 + x1) / 2, y, KEEP_Z[1] + 0.01, 140.0), MAST + BRACKET + MOTOR + BASE, 30) for x0, x1 in POST_X for y in (PYS, NYS))
    C("hand access to the four keeper screws from above", kg > 1.0, "7 mm wide path straight up from each screw head: smallest gap %.2f (cover off)" % kg)
    rest = BASE + SWITCHES["HOME"] + SWITCHES["EXTENDED"] + BRACKET + MOTOR
    lv = max(vol(SLED.translate((0, 0, dz)), rest) for dz in np.arange(0.0, 60.1, 1.0))
    bv = max(vol((BRACKET + MOTOR + PINION).translate((0, 0, dz)), BASE + MAST) for dz in np.arange(0.0, 60.1, 1.0))
    cv = max(vol(COVER.translate((0, 0, dz)), union([m for k, m in fixed.items() if k != "cover"]) + SLED + PINION) for dz in np.arange(0.0, 120.1, 2.0))
    C("assembly from above: bracket with motor and pinion, then the sled, then the cover go straight down", lv < 0.01 and bv < 0.01 and cv < 0.01,
      "largest overlap on the way down: bracket set %.2f, sled %.2f (keeper off, pinion free to turn into the rack, sensor mast fitted after the sled), cover %.2f mm3" % (bv, lv, cv))
    # 11 balance, height, pancake
    cm = tm(SLED).center_mass; m_y = min(cm[1] - RUN2[0], RUN1[1] - cm[1])
    C("sled centre of mass is between the two plain runners", m_y >= 3.0, "centre of mass at y = %.1f, runners from %.0f to %.0f: %.1f inside (solid volume; the rack does not rest on the pinion)" % (cm[1], RUN2[0], RUN1[1], m_y))
    N["sled_cm"] = [float(v) for v in cm]
    C("height above the rail", N["motor_top_z"] <= 41.0 and COVER_TOP <= 44.0, "motor top %.1f, keeper top %.1f, bracket top %.1f, cover top %.1f (brief: about 41 and about 44; layout A 79)" % (N["motor_top_z"], KEEP_Z[1], BR_Z[1], COVER_TOP))
    pk = motor(PANCAKE_L)
    C("bracket accepts the 25 long pancake NEMA 17", vol(pk, BRACKET) < 0.01 and vol(pk - MOTOR, pk) < 0.01, "same 31 hole pattern and 22 pilot (hole pattern of the pancake motor not on its page); body ends at y = %.0f inside the cover. Its shaft length is not known: at least 12 is needed past the bracket face"
      % (BR_Y[0] - PANCAKE_L))
    C("ramp stand, sensor mast and setting gauge are the layout A solids", True, "volumes %.1f, %.1f, %.1f cm3, read from make_train_pusher_test.py without change" % (RAMP.volume() / 1000, MAST.volume() / 1000, GAUGE.volume() / 1000))
    # 12 numbers
    C("motor force margin", N["margin_at_low_current"] >= 2.0, "push force %.1f N (EST). Full current: %.0f N at holding torque, %.0f N usable (EST, half), margin %.0f. Current set for a %.0f N jam (about %.0f %% of rated, EST): %.0f N usable, margin %.1f"
      % (N["push_force_max_N"], N["force_at_holding_torque_N"], N["force_usable_N"], N["force_margin"], N["jam_force_target_N"], 100 * N["current_fraction_for_target"], N["usable_at_low_current_N"], N["margin_at_low_current"]))
    C("can speed at the stop is inside the bench test limit of 0.30 to 0.40 m/s", N["v_stop_m_s"] <= 0.40, "%.2f m/s (EST upper bound, no losses), ramp unchanged" % N["v_stop_m_s"])
    C("car stays on the rails with the fingers set as printed", N["wheel_lift_worst_mm"] < A.FLANGE, "worst wheel lift %.2f mm with the finger gap as printed, %.2f mm with the gap set to 0.2; flange %.2f mm (all EST; same guide spacing and keeper gap as layout A)"
      % (N["wheel_lift_worst_mm"], N["wheel_lift_gap_set_0p2_mm"], A.FLANGE))
    return rows, N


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


# ---------------- Bambu file: same method as layout A (writer in make_train_pusher_test.py) ----------------
OUT = "TRAIN_PUSHER_G_PRINT_THIS.3mf"
PLATE_NAMES = ["Base, bracket, keeper, pinion", "Sled, setting gauge", "Ramp stand, sensor mast", "OPTIONAL cover"]


def layout_spec():
    n = NAMES
    p1 = [(n["pusher_base_g"], "pusher_base_g", 0, (90, 128)), (n["keeper"], "keeper", 0, (212, 60)), (n["motor_bracket"], "motor_bracket", 0, (212, 135)), (n["pinion_14"], "pinion_14", 0, (212, 195))]
    p2 = [(n["sled_g"], "sled_g", 0, (95, 128)), (n["setting_gauge"], "setting_gauge", 0, (212, 128))]
    p3 = [(n["ramp_stand"], "ramp_stand", 0, (80, 128)), (n["sensor_mast"], "sensor_mast", 0, (200, 128))]
    p4 = [(n["cover"], "cover", 0, (128, 128))]
    return [p1, p2, p3, p4]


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
            res.append(dict(plate=i, name=PLATE_NAMES[i - 1], optional=i == 4, parts=re.findall(r'<object [^>]*name="([^"]+)"', q),
                            minutes=round(int(re.search(r'key="prediction" value="(\d+)"', q).group(1)) / 60), grams=[float(g) for g in re.findall(r'used_g="([\d.]+)"', q)],
                            supports=re.findall(r'key="support_used" value="(\w+)"', q), warnings=re.findall(r'<warning msg="([^"]+)"', q)))
            print("plate", res[-1])
        keep = {n: z.read(n) for n in z.namelist() if not re.search(r"plate_\d+\.gcode|slice_info|plate_\d+\.json", n)}   # saved unsliced: Bambu Studio slices it when opened
    k = "Metadata/model_settings.config"
    keep[k] = re.sub(rb'\s*<metadata key="gcode_file"[^>]*/>', b"", keep[k])
    for i, pn in enumerate(PLATE_NAMES, 1):                                                                              # plate names, so plate 4 reads as optional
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
        rows, N = checks(); parts = export()
        ok = all(p["watertight"] and p["pieces"] == 1 and p["fits"] for p in parts)
        rows.append(("every printed part is one watertight solid and fits a 250 mm plate", ok, "%d parts: %s" % (len(parts), ", ".join("%s %s/%d" % (p["part"], "ok" if p["watertight"] else "OPEN", p["pieces"]) for p in parts))))
        print(("PASS  " if ok else "FAIL  ") + rows[-1][0] + ": " + rows[-1][2])
        json.dump(dict(checks=[dict(name=a, ok=b, note=c) for a, b, c in rows], numbers=N, parts=parts), open(os.path.join(HERE, "check_result_g.json"), "w"), indent=1, default=str)
        print("%d checks, %d PASS, %d FAIL" % (len(rows), sum(b for _, b, _ in rows), sum(not b for _, b, _ in rows)))
    if "nofile" not in sys.argv:
        sl = print_file()
        if sl: json.dump(sl, open(os.path.join(HERE, "slice_result_g.json"), "w"), indent=1)
