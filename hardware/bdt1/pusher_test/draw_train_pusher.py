"""Draws the sheets and the animation for the train pusher bench test from the generator geometry and its result files.
Run after make_train_pusher_test.py:
  py draw_train_pusher.py concept | parts | sequence | gif | all
"""
import sys, os, json, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "fridge_unloader", "rev4_cold_box"))
import numpy as np
import make_train_pusher_test as g
from sheet_common import plt, Rectangle, Circle, table, para, INK, GREY, BLUE, RED, GREEN, CAN_C
from matplotlib.path import Path
from matplotlib.patches import PathPatch

CHK = json.load(open(os.path.join(HERE, "check_result.json")))
N = CHK["numbers"]
SL = json.load(open(os.path.join(HERE, "slice_result.json"))) if os.path.exists(os.path.join(HERE, "slice_result.json")) else []
FRAMES = json.load(open(os.path.join(HERE, "cycle_frames.json")))
C_BASE, C_SLED, C_PLATE, C_MOTOR, C_RAMP, C_SW, C_CAR, C_STRIP, C_TRACK, C_MAST, C_PIN = "#c9d3df", "#3b6ea5", "#8a8f98", "#3a3d42", "#9db7d6", "#e08a2e", "#4a4d52", "#e39a3c", "#8a7460", "#b8c2cc", "#d8b24a"
XZ = [[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0]]


def sil(m, view):
    q = (m.transform(XZ) if view == "end" else m).project().to_polygons()
    return [np.array(p) for p in q]


def fill(ax, polys, fc, ec=INK, lw=0.6, z=2, alpha=1.0, ls="-", dx=0.0, dy=0.0):
    V, Cc = [], []
    for q in polys:
        q = q + np.array([dx, dy]); V += [*q, q[0]]; Cc += [Path.MOVETO] + [Path.LINETO] * (len(q) - 1) + [Path.CLOSEPOLY]
    if V: ax.add_patch(PathPatch(Path(V, Cc), fc=fc, ec=ec, lw=lw, zorder=z, alpha=alpha, ls=ls))


STATIC = [("ramp", g.RAMP, C_RAMP, 3), ("base", g.BASE, C_BASE, 3), ("mast", g.MAST, C_MAST, 2), ("motor", g.MOTOR, C_MOTOR, 4), ("plate", g.PLATE, C_PLATE, 5),
          ("sw_h", g.SWITCHES["HOME"], C_SW, 7), ("sw_e", g.SWITCHES["EXTENDED"], C_SW, 7), ("sw_r", g.SWITCHES["RAMP END"], C_SW, 7), ("track", g.TRACK, C_TRACK, 1)]
SIL = {v: {k: sil(m, v) for k, m, _, _ in STATIC} for v in ("end", "plan")}
for v in ("end", "plan"):
    SIL[v]["sled"] = sil(g.SLED, v); SIL[v]["car"] = sil(g.CAR, v); SIL[v]["strips"] = sil(g.STRIPS, v); SIL[v]["pinion"] = sil(g.PINION, v); SIL[v]["gauge"] = sil(g.GAUGE, v)


def end_view(ax, travel, can=None, car=True, outline=True, loco=False, ghost=None, lw=0.6):
    ax.plot([-160, 200], [g.TABLE, g.TABLE], color=INK, lw=1.0, zorder=1)
    for k, m, c, z in STATIC: fill(ax, SIL["end"][k], c, INK, lw, z)
    fill(ax, SIL["end"]["pinion"], C_PIN, INK, lw, 5)
    fill(ax, SIL["end"]["sled"], C_SLED, INK, lw, 6, dx=-travel)
    if ghost is not None: fill(ax, SIL["end"]["sled"], "none", BLUE, 0.9, 6, ls="--", dx=-ghost)
    if car:
        fill(ax, SIL["end"]["car"], C_CAR, INK, lw, 4); fill(ax, SIL["end"]["strips"], C_STRIP, INK, lw, 5)
    if loco: ax.add_patch(Rectangle((-19, 3), 38, 52, fc="#2d6b4a", ec=INK, lw=0.8, zorder=4))
    if outline: ax.add_patch(Rectangle((-g.OUT_W / 2, 0), g.OUT_W, g.OUT_H, fc="none", ec=RED, lw=1.0, ls="--", zorder=9))
    if can is not None: ax.add_patch(Circle(can, g.CAN_R, fc=CAN_C, ec=INK, lw=0.9, alpha=0.8, zorder=8))
    ax.set_aspect("equal"); ax.axis("off")


def plan_view(ax, travel, can_x=None, car_y=0.0, loco_y=None, ghost=None, gauge=False, lw=0.6):
    for k, m, c, z in STATIC:
        if k != "motor": fill(ax, SIL["plan"][k], c, INK, lw, z)
    fill(ax, SIL["plan"]["sled"], C_SLED, INK, lw, 5, dx=-travel)
    if ghost is not None: fill(ax, SIL["plan"]["sled"], "none", BLUE, 0.9, 6, ls="--", dx=-ghost)
    fill(ax, SIL["plan"]["pinion"], C_PIN, INK, lw, 7)
    ax.add_patch(Rectangle((g.XP - g.NEMA / 2, -g.NEMA / 2), g.NEMA, g.NEMA, fc="none", ec=C_MOTOR, lw=1.4, zorder=8))
    if gauge: fill(ax, SIL["plan"]["gauge"], "none", GREEN, 1.0, 9, ls="--")
    if car_y is not None:
        fill(ax, SIL["plan"]["car"], C_CAR, INK, lw, 3, dy=car_y); fill(ax, SIL["plan"]["strips"], C_STRIP, INK, lw, 4, dy=car_y)
    if loco_y is not None: ax.add_patch(Rectangle((-19, loco_y - 90), 38, 180, fc="#2d6b4a", ec=INK, lw=0.8, zorder=4))
    if can_x is not None:
        ax.add_patch(Rectangle((can_x - g.CAN_R, (car_y or 0.0) - g.CAN_L / 2 if can_x > -5 else -g.CAN_L / 2), 2 * g.CAN_R, g.CAN_L, fc=CAN_C, ec=INK, lw=0.9, alpha=0.75, zorder=6))
    ax.set_aspect("equal"); ax.axis("off")


def balloon(ax, xy, n, to, r=5.2, fs=9):
    ax.plot([xy[0], to[0]], [xy[1], to[1]], color=INK, lw=0.7, zorder=18)
    ax.plot([to[0]], [to[1]], "o", ms=2.6, color=INK, zorder=18)
    ax.add_patch(Circle(xy, r, fc="white", ec=INK, lw=0.9, zorder=19))
    ax.text(xy[0], xy[1], str(n), fontsize=fs, ha="center", va="center", zorder=20, weight="bold")


def dimh(ax, x0, x1, z, text, fs=8.5, up=1.5):
    ax.annotate("", xy=(x0, z), xytext=(x1, z), arrowprops=dict(arrowstyle="<->", color=BLUE, lw=0.9, shrinkA=0, shrinkB=0), zorder=15)
    ax.text((x0 + x1) / 2, z + up, text, fontsize=fs, color=BLUE, ha="center", va="bottom", zorder=16, bbox=dict(fc="white", ec="none", pad=0.4, alpha=0.85))


# ---------------- small 3D view (software renderer, same method as unloading_test) ----------------
def render(items, az, el, px, py, scale, centre):
    a, e = math.radians(az), math.radians(el)
    f = np.array([-math.cos(e) * math.cos(a), -math.cos(e) * math.sin(a), -math.sin(e)]); r = np.array([-math.sin(a), math.cos(a), 0]); up = np.cross(r, f)
    img = np.ones((py, px, 3)); zb = np.full((py, px), 1e9); ids = np.zeros((py, px), int)
    L = np.array([.25, -.5, .85]); L /= np.linalg.norm(L)
    for n, (m, col) in enumerate(items, 1):
        t = g.tm(m); v = t.vertices - np.array(centre); sx, sy, sz = v @ r * scale + px / 2, py / 2 - v @ up * scale, v @ f
        for tri, nn in zip(t.faces, t.face_normals):
            if nn @ f > 0: continue
            X, Y, Z = sx[tri], sy[tri], sz[tri]
            x0, x1, y0, y1 = max(int(X.min()), 0), min(int(X.max()) + 1, px - 1), max(int(Y.min()), 0), min(int(Y.max()) + 1, py - 1)
            if x0 > x1 or y0 > y1: continue
            d = (Y[1] - Y[2]) * (X[0] - X[2]) + (X[2] - X[1]) * (Y[0] - Y[2])
            if abs(d) < 1e-9: continue
            gx, gy = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1))
            w0 = ((Y[1] - Y[2]) * (gx - X[2]) + (X[2] - X[1]) * (gy - Y[2])) / d; w1 = ((Y[2] - Y[0]) * (gx - X[2]) + (X[0] - X[2]) * (gy - Y[2])) / d; w2 = 1 - w0 - w1
            z = w0 * Z[0] + w1 * Z[1] + w2 * Z[2]; s = (w0 >= -1e-6) & (w1 >= -1e-6) & (w2 >= -1e-6) & (z < zb[y0:y1 + 1, x0:x1 + 1])
            zb[y0:y1 + 1, x0:x1 + 1][s] = z[s]; img[y0:y1 + 1, x0:x1 + 1][s] = np.clip(np.array(col) * (.50 + .55 * max(nn @ L, 0)), 0, 1); ids[y0:y1 + 1, x0:x1 + 1][s] = n
    gz = np.where(zb > 1e8, 400, zb); ed = np.zeros_like(gz, bool)
    for ax in (0, 1):
        k = (np.abs(np.diff(gz, axis=ax)) > 2.5) | (np.abs(np.diff(ids, axis=ax)) > 0)
        if ax == 0: ed[1:] |= k
        else: ed[:, 1:] |= k
    img[ed] = img[ed] * .35
    return img


def rgb(h):
    return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))


def view3d():
    items = [(g.TRACK, rgb(C_TRACK)), (g.BASE, rgb(C_BASE)), (g.RAMP, rgb(C_RAMP)), (g.MAST, rgb(C_MAST)), (g.PLATE, rgb(C_PLATE)), (g.MOTOR, rgb("#55595f")), (g.PINION, rgb(C_PIN)),
             (g.SLED, rgb(C_SLED)), (g.CAR, rgb("#5a5e64")), (g.STRIPS, rgb(C_STRIP)), (g.can_at(0, g.CZ), (.74, .83, .93))] + [(m, rgb(C_SW)) for m in g.SWITCHES.values()]
    return render(items, -58, 30, 1500, 950, 4.0, (12, 0, 30))


# ---------------- text ----------------
KEY = [
    "Push bar. Face %.0f from the track centre at HOME. Its top front corner touches the can %.1f above the rail, %.1f below the can centre." % (g.FACE_HOME, g.CONTACT_Z, g.CZ - g.CONTACT_Z),
    "Hold-down fingers on the bar, beyond the can ends (y %.0f to %.0f). They pass %.1f above the car side rails and are over them before the bar touches the can." % (*g.FING_Y, N["finger_gap_nominal"]),
    "Sled: two rails, 12 high. One rail is the rack (module %.1f). Printed flat, upside down, in one piece with the bar." % g.MOD,
    "Pinion, %d teeth, pitch diameter %.0f, on the 5 mm D shaft. M3 set screw and nut in the hub." % (g.TEETH, 2 * g.RP),
    "NEMA 17, shaft down, on the motor plate (31 mm hole pattern, so a plain or a closed-loop NEMA 17 fits). Pads under the plate keep the sled down, %.1f clear." % g.KEEP_GAP,
    "Pusher base: two walls the sled slides on, four posts for the motor plate. No fixed part is closer than %.0f to the track centre." % g.X_FIXED,
    "S7 pusher HOME switch (lever microswitch, KW11 / SS-5GL size), under a tab on the sled.",
    "S8 pusher EXTENDED switch, same type, under the same tab at the end of the %.0f stroke." % g.STROKE,
    "Sensor mast with a shelf for S2, can on car, looking down from 92 above the rail (can top is %.1f). Sensor type is not chosen; the shelf suits a small time of flight board (assumed)." % (g.SEAT + 2 * g.CAN_R),
    "HO flat car with the two printed triangle strips from unloading_test. Can seated 1 above the deck.",
    "Ramp lip. Top %.2f above the rail (level with the strip tops), face %.1f from the track centre." % (g.LIP_Z, -g.LIP_FACE),
    "Ramp, %.0f degrees, two runners at y = +/-%.0f. Fences at the can ends, %.1f clear each end." % (g.RAMP_DEG, g.PLATE_Y, N["can_fence_gap"]),
    "Catch stop. On the wall this is the basket of the C-beam lift.",
    "S9 can at ramp end: lever microswitch under the can where it rests. On the wall this is S3, can in basket.",
    "Train outline %.0f wide x %.0f high (estimate from the pusher_basket concept, red dashed). A can riding on a car is wider than it; both are checked." % (g.OUT_W, g.OUT_H),
    "Setting gauge (green dashed in the plan). Sits on the rails and sets both stands off the track. Taken away before a run.",
]

MOTORS = [
    ["Option", "Force margin (need %.1f N, est.)" % N["push_force_max_N"], "Speed control", "Position confirmed", "Stall detection", "Parts", "Fit with the control board (STEP, DIR, EN)", "Cost class"],
    ["A. Plain NEMA 17 with HOME and EXTENDED switches  (recommended)", "About %.0f. %.0f N usable (est.), %.0f N at holding torque." % (N["force_margin"], N["force_usable_N"], N["force_at_holding_torque_N"]),
     "Exact, set by the step rate. %.0f mm/s = %.0f rpm." % (g.V_PUSH, N["rpm_push"]), "Both ends by switch. Between the ends by step count.", "None direct. A stall shows as EXTENDED or HOME not made inside the time limit.",
     "Motor on hand. Printed rack and pinion. 2 switches.", "Direct. Same driver, same pins as fridge_test.py.", "Lowest"],
    ["B. NEMA 17 with a closed-loop driver (MKS SERVO42C type)", "Same motor, same force.", "Exact. The driver corrects lost steps.", "Shaft angle by encoder. The ends still need a HOME reference.",
     "Yes, at the motor. How the alarm reaches the board is not checked; it needs one spare input.", "Driver board on the motor back. Same mount.", "STEP, DIR, EN from the board to the new driver; the on-board driver socket is left empty (assumed, not checked).", "Medium"],
    ["C. NEMA 14 or pancake NEMA 17 (0.1 to 0.2 N.m type, est.)", "About 2 to 3 (est.).", "Exact.", "As A.", "As A. Stalls sooner.", "Pancake 17 fits the same plate. NEMA 14 needs a 26 mm pattern plate.", "Direct.", "Low to medium"],
    ["D. Geared DC motor with end switches", "High, set by the gearbox.", "By PWM only. Changes with load and supply.", "Ends only. Coasts past the switch.", "Needs current sensing.", "Motor, H-bridge driver, 2 switches.", "Poor. No STEP and DIR use; needs an H-bridge and two outputs.", "Low"],
    ["E. 20 to 25 kg.cm metal gear servo with a swing arm", "High: about 40 to 50 N at a 50 mm arm (data sheet type figures, est.).", "By stepping the command. Not exact.", "None. The board only knows what it asked for.", "None.",
     "Servo, arm, link or slot for the arc. 5 to 7 V supply at 2 to 3 A (est.).", "Poor. Needs a PWM pin and a second supply.", "Low"],
    ["F. Small linear actuator with position feedback", "High, 20 N and up by type (est.).", "Fixed by its gearing, about 5 to 15 mm/s (est.).", "Yes, analog. Needs an analog input.", "By the feedback not changing.",
     "Actuator and H-bridge driver. No printed drive.", "Poor. Needs an H-bridge and an analog input.", "Medium to high"],
]
MOTOR_NOTE = ("Recommendation: option A. The push needs about %.2f N.m at the pinion, about %.0f %% of the motor's holding torque (est.), so force is not the limit for any stepper option. "
              "The two switches prove where the bar is at both ends, and the can sensors (S2, S9) prove that the can moved. An encoder (option B) proves that the motor shaft turned; it does not prove that the can moved, so it does not replace S2 or S9. "
              "Option B is an optional upgrade if lost steps turn up in the bench test. Set the driver current low, so that a jam stalls the motor at about 10 N and not %.0f N (to be set by test)."
              % (N["torque_needed_Nm"], 100 * N["torque_needed_Nm"] / g.T_HOLD, N["force_at_holding_torque_N"]))


def numbers_rows():
    return [["Item", "Value", "Basis"],
            ["Push force", "%.1f N max (est.)" % N["push_force_max_N"], "Can %.2f kg (est.) pivots over the strip edge, climb %.2f mm. Friction %.1f on the bar (assumed). %.1f N with no friction." % (g.CAN_M, N["climb_mm"], g.MU, N["push_force_no_friction_N"])],
            ["Motor force", "%.0f N usable (est.)" % N["force_usable_N"], "Half of the %.2f N.m holding torque at the %.1f pitch radius. Margin about %.0f." % (g.T_HOLD, g.RP, N["force_margin"])],
            ["Stroke", "%.0f, hard stop at %.0f" % (g.STROKE, g.STROKE + g.OVER), "Face %.0f to %.0f from the track centre. The bar touches the can after %.1f. The geometry does not need 80 to 100." % (g.FACE_HOME, g.FACE_HOME - g.STROKE, N["first_contact_travel"])],
            ["Speed and time", "%.0f mm/s, %.1f s out, %.2f s back" % (g.V_PUSH, N["t_push_s"], N["t_back_s"]), "%.1f mm per turn, %.1f steps per mm at 1/%d step, %d steps for the stroke." % (N["travel_per_rev_mm"], N["steps_per_mm"], g.MICRO, N["stroke_steps"])],
            ["Can at the stop", "%.2f m/s (est., upper bound)" % N["v_stop_m_s"], "Drop %.1f mm on the %.0f degree ramp, no losses. Bench limit 0.30 to 0.40 m/s." % (N["ramp_drop_mm"], g.RAMP_DEG)],
            ["Can tipping", "Not possible", "The can lies on its side and rolls. Strip edge to lip opening %.1f against a %.1f can; sag %.2f." % (-g.LIP_X - g.STRIP_OUT, 2 * g.CAN_R, N["sag_strip_to_lip_mm"])],
            ["Car tipping", "Tips without the fingers (est.)", "Overturning %.0f N.mm about the ramp side rail against %.0f N.mm restoring for a %.2f kg car (assumed). The can's weight alone, on the strip edge %.1f outside the rail, gives %.0f N.mm."
             % (N["car_overturn_max_Nmm"], N["car_restoring_Nmm"], g.M_CAR, g.STRIP_OUT - g.GAUGE_HALF, N["car_overturn_weight_only_Nmm"])],
            ["Hold-down", "%.1f N on the fingers (est.)" % N["hold_down_force_N"], "Worst wheel lift %.2f as printed, %.2f with the finger gap set to 0.2, against a %.2f flange (assumed). Small margin: see the test steps."
             % (N["wheel_lift_worst_mm"], N["wheel_lift_gap_set_0p2_mm"], g.FLANGE)],
            ["Fixed back rail", "The ramp lip", "It cannot be closer than the outline allows, so it does not stop tipping. It keeps a derailed car on the bench."],
            ["Clearance at HOME", "Outline: lip %.1f, finger tips %.1f. Can on a car: fingers %.1f, lip %.1f." % (N["gauge_gaps"]["ramp"], N["gauge_gaps"]["sled"], N["can_sweep_gaps"]["sled"], N["can_sweep_gaps"]["ramp"]),
             "Outline %.0f x %.0f is an estimate from the earlier concept, not an NMRA figure. NMRA RP-7.1 has the standard and was not read." % (g.OUT_W, g.OUT_H)]]


SENSORS = [["Sensor", "Proves", "On the jig"],
           ["S7 HOME", "Bar is clear of the train. The train may move only with S7 made.", "Yes, IN1 (GP13)"],
           ["S8 EXTENDED", "Bar reached the end of the stroke.", "Yes, IN3 (GP11)"],
           ["S9 ramp end", "The can arrived. This proves the push worked.", "Yes, IN2 (GP12)"],
           ["S2 can on car", "A can is there before the push and gone after it.", "Shelf only, sensor later"],
           ["S1 car in position", "The car is in front of the bar. Not designed.", "No, placed by hand"]]


def concept():
    W, H = 31.0, 23.2
    fig = plt.figure(figsize=(W, H))
    fig.text(0.4 / W, 1 - 0.55 / H, "Train pusher concept: NEMA 17, rack and pinion, push bar with hold-down fingers", fontsize=24, weight="bold", color="#003a9b")
    fig.text(0.4 / W, 1 - 0.95 / H, "Concept and bench test jig. Nothing is built or tested. All dimensions in mm, to scale from make_train_pusher_test.py. (est.) = estimate, not measured.", fontsize=11.5)
    sc = 11.6 / 350.0                      # inches per mm in the views
    def axes(x_in, top_in, xr, yr):
        w, h = (xr[1] - xr[0]) * sc, (yr[1] - yr[0]) * sc
        ax = fig.add_axes([x_in / W, (top_in - h) / H, w / W, h / H]); ax.set_xlim(*xr); ax.set_ylim(*yr); return ax, top_in - h
    xr = (-158, 192)
    y = H - 1.35
    fig.text(0.4 / W, y / H, "END VIEW ALONG THE TRACK, 1: pusher at HOME, can seated. A locomotive can pass.", fontsize=12, weight="bold"); y -= 0.12
    ax, y1 = axes(0.3, y, xr, (-34, 130))
    end_view(ax, 0.0, (0, g.CZ))
    for n, xy, to in [(9, (62, 122), (62, 96)), (5, (125, 110), (95, 70)), (15, (-50, 110), (-22.5, 76)),
                      (13, (-140, -24), (-120.5, 28)), (14, (-98, -24), (-80, 6)), (12, (-62, -24), (-55, 13)), (11, (-36, -24), (-25.5, 12)), (10, (-8, -24), (-4, 11.5)), (2, (18, -24), (30, 19.5)),
                      (1, (40, -24), (46.5, 23)), (6, (60, -24), (50, 4)), (4, (82, -24), (84, 17)), (3, (104, -24), (100, 26)), (8, (126, -24), (125, 14)), (7, (150, -24), (160, 14)), (16, (-78, 116), (-10, 1.5))]:
        if n == 16: continue
        balloon(ax, xy, n, to)
    dimh(ax, 0, g.FACE_HOME, 104, "push face %.0f" % g.FACE_HOME); dimh(ax, g.LIP_FACE, 0, 104, "lip %.1f" % -g.LIP_FACE); dimh(ax, 0, g.X_FIXED, 114, "fixed parts from %.0f" % g.X_FIXED)
    ax.plot([0, 0], [-8, 118], color=GREY, lw=0.6, ls="-.", zorder=1)
    ax.text(-150, 60, "wall side", fontsize=10, color=GREY); ax.text(150, 60, "room side", fontsize=10, color=GREY)
    y = y1 - 0.25
    fig.text(0.4 / W, y / H, "2: mid push. Fingers over the car side rails, can at the top of the strip edge (raised %.2f)." % N["climb_mm"], fontsize=12, weight="bold"); y -= 0.12
    fr = min(FRAMES, key=lambda f: abs(f["can"][0] + g.STRIP_OUT) if f["phase"] == "push" else 99)
    ax, y2 = axes(0.3, y, xr, (-24, 104))
    end_view(ax, fr["travel"], tuple(fr["can"]))
    ax.annotate("contact corner,\n%.1f below the can centre" % (g.CZ - g.CONTACT_Z), (g.FACE_HOME - fr["travel"], g.CONTACT_Z), (114, 62), fontsize=9, arrowprops=dict(arrowstyle="->", lw=0.8), zorder=20)
    ax.annotate("finger %.1f above the side rail" % N["finger_gap_nominal"], (16, 17), (24, -20), fontsize=9, arrowprops=dict(arrowstyle="->", lw=0.8), zorder=20)
    ax.text(-150, 70, "travel %.0f of %.0f" % (fr["travel"], g.STROKE), fontsize=10, color=BLUE)
    y = y2 - 0.25
    fig.text(0.4 / W, y / H, "3: EXTENDED. Can on the ramp, then at rest on S9 against the stop (dashed).", fontsize=12, weight="bold"); y -= 0.12
    ax, y3 = axes(0.3, y, xr, (-10, 104))
    xc = -50.0
    end_view(ax, g.STROKE, (xc, float(g.can_z(xc)[0])))
    ax.add_patch(Circle((g.REST_X, float(g.can_z(g.REST_X)[0])), g.CAN_R, fc="none", ec=INK, lw=1.0, ls="--", zorder=9))
    dimh(ax, g.FACE_HOME - g.STROKE, g.FACE_HOME, 70, "stroke %.0f" % g.STROKE)
    ax.plot([g.FACE_HOME, g.FACE_HOME], [34, 74], color=BLUE, lw=0.6, zorder=15); ax.plot([g.FACE_HOME - g.STROKE] * 2, [34, 74], color=BLUE, lw=0.6, zorder=15)
    ax.text(-150, 84, "%.2f m/s at the stop (est.)" % N["v_stop_m_s"], fontsize=10, color=BLUE)
    y = y3 - 0.25
    fig.text(0.4 / W, y / H, "PLAN. Solid: HOME. Blue dashed: EXTENDED. Green dashed: setting gauge. The track, car and strips are the owner's.", fontsize=12, weight="bold"); y -= 0.12
    ax, y4 = axes(0.3, y, xr, (-104, 104))
    plan_view(ax, 0.0, 0.0, ghost=g.STROKE, gauge=True)
    for sgn in (-1, 1): ax.plot([-g.OUT_W / 2 * sgn] * 2, [-104, 104], color=RED, lw=1.0, ls="--", zorder=9)
    for n, xy, to in [(1, (58, -92), (47, -60)), (2, (60, 92), (32, 71)), (3, (140, -52), (130, -19)), (7, (180, 72), (165, 37)), (8, (150, 70), (125, 37)), (9, (40, 60), (66, 50)), (12, (-100, 92), (-90, 65)),
                      (13, (-150, 20), (-121, 36)), (14, (-150, -20), (-78, 0)), (16, (-70, -92), (-22, -36)), (5, (115, 60), (100, 15)), (11, (-45, 92), (-27, 36))]:
        balloon(ax, xy, n, to)

    # right side
    xr0 = 12.6
    ax3 = fig.add_axes([xr0 / W, (H - 1.2 - 5.4) / H, 8.5 / W, 5.4 / H]); ax3.imshow(view3d()); ax3.axis("off")
    fig.text(xr0 / W, (H - 1.35) / H, "3D VIEW from the room side, pusher at HOME", fontsize=12, weight="bold")
    kx = xr0 + 8.8; ky = H - 1.2
    fig.text(kx / W, (ky - 0.15) / H, "Key", fontsize=14, weight="bold", color="#003a9b"); ky -= 0.42
    for i, t in enumerate(KEY, 1):
        ky = para(fig, kx, ky, W - kx - 0.4, "%d  %s" % (i, t), fs=9.3, gap=0.035)
    yb = min(H - 1.2 - 5.5, ky) - 0.15
    fig.text(xr0 / W, (yb - 0.15) / H, "Numbers (estimates unless marked given)", fontsize=14, weight="bold", color="#003a9b")
    yn = table(fig, xr0, yb - 0.35, [1.35, 2.75, 6.1], numbers_rows(), fs=8.8)
    sx = xr0 + 10.5
    fig.text(sx / W, (yb - 0.15) / H, "Sensors", fontsize=14, weight="bold", color="#003a9b")
    ys = table(fig, sx, yb - 0.35, [1.5, 3.9, 2.1], SENSORS, fs=8.8)
    ys = para(fig, sx, ys - 0.15, 7.4, "Drive choice: rack and pinion, not a GT2 belt loop. Two printed parts, no bought parts, no belt tension to set, and the teeth print flat on the bed. "
              "A belt loop needs a pulley, an idler, two belt clamps and a tensioner for a %.0f mm stroke." % g.STROKE, fs=9.3)
    ys = para(fig, sx, ys - 0.05, 7.4, "Model checks: %d of %d pass (check_result.json). Parts are single watertight solids; no overlap of the sled with any fixed part, the car or the pinion through the stroke; "
              "smallest gaps: keeper pads %.1f, finger over the side rail %.1f, switch bodies 0.7, tooth backlash %.2f." % (sum(c["ok"] for c in CHK["checks"]), len(CHK["checks"]), g.KEEP_GAP, N["finger_gap_model"], N["mesh_gap"]), fs=9.3)
    ym = min(yn, ys) - 0.3
    fig.text(xr0 / W, (ym - 0.15) / H, "Motor options for the pusher", fontsize=14, weight="bold", color="#003a9b")
    ym = table(fig, xr0, ym - 0.35, [2.2, 2.3, 2.1, 2.2, 2.4, 2.45, 2.85, 1.2], MOTORS, fs=8.6, shade={1: "#e7f3e4"})
    ym = para(fig, xr0, ym - 0.12, W - xr0 - 0.5, MOTOR_NOTE, fs=9.6)
    ym = para(fig, xr0, ym - 0.1, W - xr0 - 0.5, "NOT VERIFIED: nothing here is printed, built or tested. Forces, speeds and times are calculations. The car mass, friction, flange depth, track height on the table, switch sizes, "
              "motor options data and the train outline are assumptions. The triangle strips and the car are modelled from the sizes in unloading_test, not measured again. The full delivery sequence and its checks are on train_unloader_sequence_checks.png.",
              fs=9.6, color=RED, weight="bold")
    print("concept: lowest text at %.2f in, views end at %.2f in" % (ym, y4))
    fig.savefig(os.path.join(HERE, "train_pusher_concept.png"), dpi=110, facecolor="white"); plt.close(fig)


# ---------------- parts sheet ----------------
HARDWARE = [["Hardware", "Qty", "Where"],
            ["NEMA 17 motor, 5 mm D shaft, single shaft", "1", "On hand. Shaft down through the motor plate"],
            ["M3x6, heads 3 mm tall or less", "4", "Motor to motor plate, from below, in the counterbores (4 mm into the motor)"],
            ["M3x10 pan head, cuts its own thread", "6", "Motor plate to the four posts 4, sensor mast to its block 2"],
            ["M3x6 set screw and M3 nut", "1 + 1", "Pinion hub, onto the shaft flat"],
            ["Lever microswitch KW11 / SS-5GL size, M2.5x12 and nut", "3 + 6 + 6", "HOME, EXTENDED, ramp end. Slots: 3 mm each way, 2 mm on the ramp end switch"],
            ["Wood screws and a flat board about 350 x 200", "8 + 1", "Both stands screwed down through the ears"],
            ["Paper or card shims", "as needed", "Under the track, to set the finger gap"],
            ["Used again, not reprinted", "", "The owner's track, the flat car and the two triangle strips. The bumper stand from unloading_test can stand behind the catch stop as a second stop; it is not needed"],
            ["Later, not on the jig", "", "Can on car sensor for the mast shelf; closed-loop driver if wanted (same motor mount)"]]


def parts_sheet():
    W, H = 20.0, 12.4
    fig = plt.figure(figsize=(W, H))
    fig.text(0.4 / W, 1 - 0.45 / H, "Train pusher bench test: print plates and hardware", fontsize=20, weight="bold")
    fig.text(0.4 / W, 1 - 0.78 / H, "File: %s. PLA, 0.4 nozzle, 0.24 layer, 2 walls, 10 %% infill, no supports. Weights and times are Bambu Studio slice figures for the X1 Carbon presets. Nothing is printed yet." % g.OUT, fontsize=10.5, color=GREY)
    spec = g.layout_spec(); tot_g = tot_m = 0
    for pi, objs in enumerate(spec):
        s = next((q for q in SL if q["plate"] == pi + 1), None); gm = sum(s["grams"]) if s else 0; mn = s["minutes"] if s else 0; tot_g += gm; tot_m += mn
        ax = fig.add_axes([(0.45 + pi * 6.45) / W, (H - 1.5 - 5.9) / H, 5.9 / W, 5.9 / H]); ax.set_xlim(0, 256); ax.set_ylim(0, 256); ax.set_aspect("equal")
        ax.set_xticks([]); ax.set_yticks([]); ax.set_facecolor("#f5f7f9")
        ax.add_patch(Rectangle((0, 0), 18, 28, fc="#e8d5d5", ec="none"))
        for name, k, a, c in objs:
            m = g.print_pose(k, g.PARTS[k]); b = m.bounding_box(); cx, cy = (b[0] + b[3]) / 2, (b[1] + b[4]) / 2
            fill(ax, [p for p in m.project().to_polygons()], "#9db7d6", INK, 0.6, 2, dx=c[0] - cx, dy=c[1] - cy)
            ax.text(c[0], c[1] - (b[4] - b[1]) / 2 - 9, name, fontsize=8.5, ha="center", va="center", bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.9), zorder=5)
        fig.text((0.45 + pi * 6.45) / W, (H - 1.15) / H, "Plate %d: %s" % (pi + 1, ", ".join(n.split(",")[0].split(" with")[0].lower() for n, _, _, _ in objs)), fontsize=11, weight="bold")
        fig.text((0.45 + pi * 6.45) / W, (H - 1.4) / H, "%.0f g, %d h %02d min" % (gm, mn // 60, mn % 60), fontsize=10.5, color=BLUE)
    y0 = H - 7.75
    rows = [["Print", "Plates", "Weight", "Time"]] + [["Plate %d" % q["plate"], str(q["plate"]), "%.0f g" % sum(q["grams"]), "%d h %02d min" % (q["minutes"] // 60, q["minutes"] % 60)] for q in SL]
    rows += [["Everything", "1 to %d" % len(SL), "%.0f g" % tot_g, "%d h %02d min" % (tot_m // 60, tot_m % 60)]]
    yb = table(fig, 0.45, y0, [2.6, 1.0, 1.1, 1.5], rows, fs=9.5)
    prow = [["Part", "Size as printed", "Printed"]]
    how = dict(pusher_base="As used, base on the plate", motor_plate="Motor face down", pinion="Gear down, hub up", sled="Top face down, fingers up", ramp_stand="As used", sensor_mast="On its side, shelf up", setting_gauge="Lugs up")
    for p in CHK["parts"]: prow.append([p["name"], "%.0f x %.0f x %.0f" % tuple(p["size"]), how[p["part"]]])
    table(fig, 0.45, yb - 0.3, [3.0, 1.5, 2.3], prow, fs=9.5)
    yh = table(fig, 7.7, y0, [4.1, 0.95, 6.8], HARDWARE, fs=9.5)
    para(fig, 7.7, yh - 0.2, 11.8, "Supports: none used by the slicer on any plate. Warnings from the slicer: %s. The sled is printed upside down, so the push face chamfer and the rack teeth start on the plate. "
         "Slice figures are for white PLA Basic presets; another filament changes them a little." % ("none" if not any(q["warnings"] for q in SL) else "; ".join(w for q in SL for w in q["warnings"])), fs=9.5)
    fig.savefig(os.path.join(HERE, "train_pusher_test_parts.png"), dpi=110, facecolor="white"); plt.close(fig)


# ---------------- sequence checks sheet ----------------
SEQ = [["Step", "Action", "Proof (sensor)", "Time limit (est.)", "On failure"],
       ["0 Ready", "Waiting for a train.", "S7 pusher HOME made. S4 basket at top made. S3 basket empty. S9/S3 clear.", "Checked all the time", "Not ready is reported to the Pi. The Pi does not send a beer train to the station. No alarm unless it lasts longer than 90 s."],
       ["1 Train stopped in position", "Pi stops the train with the car at the pusher.", "Layout block detection through the Pi (message to the board) and local sensor S1, car in position. Both needed.", "5 s after the Pi reports stopped",
        "No push. Board reports NOT IN POSITION. The Pi may move the train once to correct. Second failure: alarm, train held for a person."],
       ["2 Can on the car", "Read the can sensor.", "S2 above the track reads a can (stable for 0.5 s).", "1 s", "No can: no push, train released, NO CAN reported. Not a fault."],
       ["3 Interlocks before the push", "Check the unloader is ready.", "S7 HOME, S4 basket at top, S3 basket empty, S9 clear, S1 still made.", "At once; waits up to 90 s for the basket to return",
        "Train held. If the basket is not back and empty in 90 s: alarm BASKET NOT READY."],
       ["4 Push", "Stepper runs out at %.0f mm/s." % g.V_PUSH, "S7 clears in the first 0.5 s. S8 EXTENDED makes. Step count at S8 within 10 % of the stroke.", "%.1f s (push %.1f s plus margin)" % (N["t_push_s"] + 1.5, N["t_push_s"]),
        "Motor stops. Bar returns to HOME. One retry if S1 and S2 are still made. Second failure: alarm PUSHER JAM, train held."],
       ["5 Can left the car", "Bar at EXTENDED.", "S2 clears (reads the deck).", "1 s after S8", "Bar returns to HOME, one retry of step 4. Then alarm CAN STUCK ON CAR, train held."],
       ["6 Can arrived", "Can rolls down the ramp.", "S3 can in basket (break beam or floor switch; S9 on the jig) makes and stays made for 0.5 s.", "3 s after S2 clears",
        "Alarm CAN LOST. No retry: there is nothing left to push. Train held, because a can on the lip can be inside the train outline. A person clears it."],
       ["7 Pusher back", "Stepper runs back at %.0f mm/s." % g.V_BACK, "S8 clears. S7 HOME makes.", "%.1f s" % (N["t_back_s"] + 1.5), "Motor stops. Alarm PUSHER NOT HOME. Train held: the bar is in the train's path."],
       ["8 Train released", "Board sends RELEASE to the Pi.", "Only with S7 made and S2 clear. Then S1 clears and the block detection shows the train gone.", "20 s", "Reported only. The lift may go on."],
       ["9 Basket lowers", "Lift motor runs down.", "S4 top clears, then S5 bottom makes. S3 stays made all the way.", "S4 clear in 2 s. S5 in travel time plus 20 %", "Motor stops. Alarm LIFT. No retry: a hand or a jam is possible. S3 lost on the way: stop, alarm CAN LOST."],
       ["10 Can taken", "Basket waits at pick-up height.", "S3 clears. Then S6 at the opening shows no hand for 2 s.", "None. Reminder light after 60 s", "Basket stays down. No new train is accepted (step 0)."],
       ["11 Basket returns", "Lift motor runs up.", "S5 clears, then S4 top makes.", "S5 clear in 2 s. S4 in travel time plus 20 %", "Motor stops. Alarm LIFT. Step 0 stays not ready."]]
CASES = [["Case", "How it is seen", "What the machine does"],
         ["No can on the car", "S2 reads no can at step 2.", "No push. Train released. Reported as NO CAN, not a fault."],
         ["Two cans", "A second can cannot be on one car (car %.0f, can %.0f long). A can already in the basket: S3 made at step 3." % (g.CAR_L, g.CAN_L), "No push while S3 is made. The train waits up to 90 s for the basket, then alarm."],
         ["Can jams on the ramp or lip", "S2 clear, S3 not made in 3 s (step 6).", "Alarm CAN LOST. Bar goes HOME. Train held until a person resets: the can may be inside the train outline."],
         ["Can misses the basket", "Same as a jam: S3 not made in 3 s.", "Same. The sensors cannot tell a jam from a miss. A catch tray under the ramp end is not designed."],
         ["Power loss mid-cycle", "At power-up the board does not know the step.", "No move toward the track. Read all switches. If S7 is not made, run the bar slowly back to HOME (limit 6 s). Tell the Pi NOT READY until S7 is made. Then: S3 made, go to step 9; S3 clear, send the basket slowly to the top (S4), then step 0. A can left on the car is pushed only on a new request from the Pi."],
         ["Train moves during a push", "S1 clears or the Pi reports movement while S7 is not made.", "Bar back to HOME at once. STOP to the Pi. Alarm. Better: the second contact of the HOME switch in the feed of the station block, so the track has power only with the bar HOME (wiring not designed)."],
         ["Stepper loses steps", "S8 late or not made (step 4), or step count at S8 off by more than 10 %.", "As step 4. A closed-loop driver would report this sooner; the switches report it within the time limit."],
         ["Switch fails", "S7 and S8 both made, or S8 made before half the step count.", "Motor off. Alarm SWITCH FAULT. No retry."]]
COUNT = [["Sensor", "Type (proposed)", "Input", "On the test jig"],
         ["S1 car in position", "Reflective sensor at the track. Not designed", "1 digital", "No. Car placed by hand"],
         ["S2 can on car", "Time of flight, on the mast, looking down", "I2C, 2 pins", "Shelf printed, sensor later"],
         ["S3 can in basket", "Break beam or floor switch", "1 digital", "As S9: lever switch under the can at the ramp end, IN2 (GP12)"],
         ["S4, S5 basket top, bottom", "Lever switches", "2 digital", "No"],
         ["S6 hand clear at the opening", "Time of flight", "I2C, shared", "No"],
         ["S7 pusher HOME", "Lever switch", "1 digital", "Yes, IN1 (GP13)"],
         ["S8 pusher EXTENDED", "Lever switch", "1 digital", "Yes, IN3 (GP11)"],
         ["Layout block detection", "Through the Pi, by message", "Serial link", "No"],
         ["Total", "8 sensors: 6 digital inputs and one I2C bus (2 pins), plus the Pi link", "", "3 switches on the jig"]]


def sequence_sheet():
    W, H = 24.0, 13.3
    fig = plt.figure(figsize=(W, H))
    fig.text(0.4 / W, 1 - 0.5 / H, "Train unloader: sequence and checks for the whole delivery", fontsize=22, weight="bold", color="#003a9b")
    fig.text(0.4 / W, 1 - 0.85 / H, "State list for the firmware. Proposal only: nothing is built, wired or tested. Time limits are estimates to be set by test. Sensor numbers follow the pusher_basket concept; S8 and S9 are new.", fontsize=11)
    y = table(fig, 0.4, H - 1.2, [2.3, 3.0, 6.6, 3.2, 8.1], SEQ, fs=9.6)
    fig.text(0.4 / W, (y - 0.4) / H, "Fault cases", fontsize=14, weight="bold", color="#003a9b")
    y2 = table(fig, 0.4, y - 0.55, [2.4, 4.6, 6.3], CASES, fs=9.3)
    fig.text(14.1 / W, (y - 0.4) / H, "Sensors and inputs", fontsize=14, weight="bold", color="#003a9b")
    y3 = table(fig, 14.1, y - 0.55, [2.2, 2.9, 1.3, 3.1], COUNT, fs=9.3)
    y3 = para(fig, 14.1, y3 - 0.15, 9.5, "Inputs: the Rev G board has IN1 to IN6 with IN6 used for the reset button, and IN5 and GPIO3 spare (from the elevator firmware notes). "
              "The whole unloader needs 6 digital inputs, an I2C bus and two motors, which is more than one board has. Proposed split, to be confirmed: a pusher board (S1, S2, S7, S8, pusher motor) and a lift board (S3 to S6, lift motor), linked to the Pi.", fs=9.5)
    y3 = para(fig, 14.1, y3 - 0.05, 9.5, "Rules used in every step: a motor never runs without a time limit; a time limit that runs out stops that motor first and reports second; the train is released only with S7 made; "
              "retries are limited to one and only where a second try cannot make things worse; every alarm state holds until the reset button.", fs=9.5)
    y3 = para(fig, 14.1, y3 - 0.05, 9.5, "The jig script pusher_test.py follows steps 3 to 7 with S7, S8 and S9, with the same time limits and fault messages. It has not been run on hardware.", fs=9.5, color=RED, weight="bold")
    print("sequence: lowest at %.2f / %.2f in" % (y2, y3))
    fig.savefig(os.path.join(HERE, "train_unloader_sequence_checks.png"), dpi=110, facecolor="white"); plt.close(fig)


# ---------------- animation ----------------
def gif():
    from PIL import Image
    import io, textwrap
    tl = []                                   # (caption, travel, can xy or None, car_y, loco_y, lamps)
    def lamps(**k): return dict(dict(S1=0, S2=0, S7=1, S8=0, S9=0), **k)
    n = 22
    for i in range(n):                        # train arrives
        u = 1 - (1 - i / (n - 1)) ** 1.6 if i < n - 1 else 1.0
        cy = -330 + 330 * u; tl.append(("1  Train arrives and stops. Pusher is at HOME, clear of the train.", 0.0, (0.0, g.CZ), cy, cy + 200, lamps()))
    for i in range(12): tl.append(("2  Sensors confirm: car in position (S1), can on car (S2), pusher HOME (S7), ramp end clear (S9).", 0.0, (0.0, g.CZ), 0.0, 200.0, lamps(S1=1, S2=1 if i > 3 else 0)))
    for fr in FRAMES[::2]:
        x = fr["can"][0]; ph = fr["phase"]
        cap = "3  Pusher extends %.0f mm at %.0f mm/s. Fingers hold the car down." % (g.STROKE, g.V_PUSH) if ph == "push" and x > g.LIP_X - 2 else \
              ("4  Can rolls down the %.0f degree ramp to the stop. EXTENDED made (S8)." % g.RAMP_DEG if ph == "push" else "5  Pusher returns to HOME.")
        atrest = x <= g.REST_X + 0.6
        tl.append((cap, fr["travel"], tuple(fr["can"]), 0.0, 200.0, lamps(S1=1, S2=1 if x > -12 else 0, S7=1 if fr["travel"] < 2 else 0, S8=1 if fr["travel"] > g.STROKE - 2 else 0, S9=1 if atrest else 0)))
    rest = (g.REST_X, float(g.can_z(g.REST_X)[0]))
    for i in range(10): tl.append(("6  Checks: can gone from the car (S2), can at the ramp end (S9), pusher HOME (S7). Train released.", 0.0, rest, 0.0, 200.0, lamps(S1=1, S9=1)))
    for i in range(1, 19):
        cy = 330 * (i / 18) ** 1.6; tl.append(("7  Train leaves.", 0.0, rest, cy, cy + 200, lamps(S9=1, S1=1 if cy < 20 else 0)))
    imgs = []
    for fi, (cap, tv, can, cy, ly, lp) in enumerate(tl):
        fig = plt.figure(figsize=(12.0, 7.4), dpi=75)
        fig.text(0.02, 0.945, "Train pusher cycle (concept)", fontsize=16, weight="bold", color="#003a9b")
        fig.text(0.02, 0.905, "Playback is not real time. Real cycle about %.0f s from stop to release (est.). Nothing is built or tested." % (2 + N["t_push_s"] + N["t_back_s"] + 1.5), fontsize=10, color=GREY)
        ap = fig.add_axes([0.01, 0.02, 0.36, 0.84]); ap.set_xlim(-150, 190); ap.set_ylim(-245, 245)
        plan_view(ap, tv, can[0], car_y=cy, loco_y=ly, lw=0.4)
        ap.text(-145, 232, "PLAN", fontsize=10, weight="bold")
        for xr_ in (-8.75, 8.75): ap.plot([xr_, xr_], [-245, 245], color=C_TRACK, lw=1.2, zorder=0)
        for sgn in (-1, 1): ap.plot([-g.OUT_W / 2 * sgn] * 2, [-245, 245], color=RED, lw=0.7, ls="--", zorder=9)
        ae = fig.add_axes([0.38, 0.36, 0.61, 0.5]); ae.set_xlim(-150, 190); ae.set_ylim(-12, 108)
        loco_here = abs(ly) < 95
        car_here = abs(cy) < 95
        end_view(ae, tv, can if (car_here or can[0] < -5) else None, car=car_here, loco=loco_here, lw=0.4)
        ae.text(-145, 100, "END VIEW ALONG THE TRACK" + ("  (locomotive passing)" if loco_here else ""), fontsize=10, weight="bold")
        fig.text(0.39, 0.315, chr(10).join(textwrap.wrap(cap, 72)), fontsize=11.5, weight="bold", va="top")
        names = dict(S1="S1 car in position", S2="S2 can on car", S7="S7 pusher HOME", S8="S8 pusher EXTENDED", S9="S9 can at ramp end")
        al = fig.add_axes([0.38, 0.02, 0.61, 0.20]); al.set_xlim(0, 13.5); al.set_ylim(0.4, 2.8); al.axis("off")
        for j, k in enumerate(("S1", "S2", "S7", "S8", "S9")):
            cx, cyy = 0.4 + (j % 3) * 4.4, 2.2 - (j // 3) * 1.2
            al.add_patch(Circle((cx, cyy), 0.23, fc="#2fa84f" if lp[k] else "#d9d9d9", ec=INK, lw=0.8)); al.text(cx + 0.4, cyy, names[k], fontsize=10.5, va="center")
        al.set_aspect("equal")
        buf = io.BytesIO(); fig.savefig(buf, format="png", facecolor="white"); plt.close(fig); buf.seek(0)
        imgs.append(Image.open(buf).convert("RGB"))
        if fi in (5, 30, 55, 70, 95, len(tl) - 3): imgs[-1].save(os.path.join(HERE, "_frame_%03d.png" % fi))
    pal = imgs[40].quantize(colors=48, method=Image.MEDIANCUT)
    q = [im.quantize(palette=pal, dither=Image.NONE) for im in imgs]
    out = os.path.join(HERE, "train_pusher_cycle.gif")
    q[0].save(out, save_all=True, append_images=q[1:], duration=100, loop=0, optimize=True)
    print("gif: %d frames, %.2f MB" % (len(q), os.path.getsize(out) / 1e6))


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("concept", "all"): concept()
    if what in ("parts", "all"): parts_sheet()
    if what in ("sequence", "all"): sequence_sheet()
    if what in ("gif", "all"): gif()
