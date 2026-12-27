"""Sheets for the layout G train pusher, drawn from the solids of make_train_pusher_g.py.

Run:  py draw_train_pusher_g.py all      (or concept, parts, assembly)
Writes train_pusher_g_concept.png, train_pusher_g_parts.png and train_pusher_g_assembly.png in this folder only.
Reads the layout A drawing helpers in ../pusher_test/draw_train_pusher.py and does not change them.
"""
import sys, os, json, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(os.path.dirname(HERE), "pusher_test"))
import numpy as np
import make_train_pusher_g as g
import make_train_pusher_test as A
import draw_train_pusher as d
from draw_train_pusher import sil, fill, balloon, dimh, render, rgb
from sheet_common import plt, Rectangle, Circle, table, para, INK, GREY, BLUE, RED, GREEN, CAN_C

CHK = json.load(open(os.path.join(HERE, "check_result_g.json")))
N = CHK["numbers"]
SL = json.load(open(os.path.join(HERE, "slice_result_g.json")))
NA = d.N; SLA = d.SL
A_G, A_MIN = sum(sum(q["grams"]) for q in SLA), sum(q["minutes"] for q in SLA)
G_G, G_MIN = sum(sum(q["grams"]) for q in SL if not q["optional"]), sum(q["minutes"] for q in SL if not q["optional"])
C_G, C_MIN = sum(sum(q["grams"]) for q in SL if q["optional"]), sum(q["minutes"] for q in SL if q["optional"])
hm = lambda m: "%d h %02d min" % (m // 60, m % 60)
NV = "NOT VERIFIED: nothing printed, built or tested."
TITLE_C = "#003a9b"
C_BRK, C_KEEP, C_COVER = "#b9a7cf", "#2e8b57", "#6b7280"
PIN_R = g.pinion(0).set_tolerance(0.04).simplify(0.04)

STATIC = [("ramp", g.RAMP, d.C_RAMP, 3), ("base", g.BASE, d.C_BASE, 3), ("mast", g.MAST, d.C_MAST, 2), ("bracket", g.BRACKET, C_BRK, 4),
          ("sw_h", g.SWITCHES["HOME"], d.C_SW, 7), ("sw_e", g.SWITCHES["EXTENDED"], d.C_SW, 7), ("sw_r", g.SWITCHES["RAMP END"], d.C_SW, 7), ("track", g.TRACK, d.C_TRACK, 1)]
SIL = {v: {k: sil(m, v) for k, m, _, _ in STATIC} for v in ("end", "plan")}
for v in ("end", "plan"):
    for k, m in (("sled", g.SLED), ("car", g.CAR), ("strips", g.STRIPS), ("pinion", g.PINION), ("keeper", g.KEEPER), ("cover", g.COVER), ("motor", g.motor() ), ("gauge", g.GAUGE)):
        SIL[v][k] = sil(m, v)


def end_view(ax, travel, can=None, lw=0.6):
    """Seen from the motor side, looking along the track. The motor is nearest and is drawn as an outline."""
    ax.plot([-160, 200], [g.TABLE, g.TABLE], color=INK, lw=1.0, zorder=1)
    for k, m, c, z in STATIC: fill(ax, SIL["end"][k], c, INK, lw, z)
    fill(ax, SIL["end"]["keeper"], C_KEEP, INK, lw, 5, alpha=0.85)
    fill(ax, SIL["end"]["sled"], d.C_SLED, INK, lw, 6, dx=-travel)
    fill(ax, [p for p in g.pinion(travel).transform(d.XZ).project().to_polygons()], d.C_PIN, INK, lw, 7)
    h = g.NEMA / 2
    ax.add_patch(Rectangle((g.XP - h, g.ZS - h), 2 * h, 2 * h, fc="none", ec="#1f2226", lw=1.5, ls=(0, (5, 2)), zorder=9))
    ax.add_patch(Circle((g.XP, g.ZS), 2.5, fc="#1f2226", ec="none", zorder=9))
    fill(ax, SIL["end"]["cover"], "none", C_COVER, 1.1, 10, ls="--")
    fill(ax, SIL["end"]["car"], d.C_CAR, INK, lw, 4); fill(ax, SIL["end"]["strips"], d.C_STRIP, INK, lw, 5)
    ax.add_patch(Rectangle((-g.A.OUT_W / 2, 0), g.A.OUT_W, g.A.OUT_H, fc="none", ec=RED, lw=1.0, ls="--", zorder=9))
    if can is not None: ax.add_patch(Circle(can, A.CAN_R, fc=CAN_C, ec=INK, lw=0.9, alpha=0.8, zorder=8))
    ax.set_aspect("equal"); ax.axis("off")


def plan_view(ax, travel, ghost=None, lw=0.6):
    for k, m, c, z in STATIC: fill(ax, SIL["plan"][k], c, INK, lw, z)
    fill(ax, SIL["plan"]["motor"], "#55595f", INK, lw, 4)
    fill(ax, SIL["plan"]["sled"], d.C_SLED, INK, lw, 5, dx=-travel)
    if ghost is not None: fill(ax, SIL["plan"]["sled"], "none", BLUE, 0.9, 6, ls="--", dx=-ghost)
    fill(ax, SIL["plan"]["pinion"], d.C_PIN, INK, lw, 7)
    fill(ax, SIL["plan"]["keeper"], "none", C_KEEP, 1.6, 8)
    fill(ax, SIL["plan"]["cover"], "none", C_COVER, 1.1, 9, ls="--")
    fill(ax, SIL["plan"]["gauge"], "none", GREEN, 0.9, 9, ls=":")
    fill(ax, SIL["plan"]["car"], d.C_CAR, INK, lw, 3); fill(ax, SIL["plan"]["strips"], d.C_STRIP, INK, lw, 4)
    ax.add_patch(Rectangle((-A.CAN_R, -A.CAN_L / 2), 2 * A.CAN_R, A.CAN_L, fc=CAN_C, ec=INK, lw=0.9, alpha=0.6, zorder=6))
    ax.set_aspect("equal"); ax.axis("off")


COL = dict(track=rgb(d.C_TRACK), base=rgb(d.C_BASE), ramp=rgb(d.C_RAMP), mast=rgb(d.C_MAST), bracket=rgb(C_BRK), motor=rgb("#55595f"), pinion=rgb(d.C_PIN), sled=rgb(d.C_SLED), keeper=rgb(C_KEEP),
           car=rgb("#5a5e64"), strips=rgb(d.C_STRIP), can=(.74, .83, .93), sw=rgb(d.C_SW), cover=rgb("#9aa3ad"), gauge=rgb("#7fbf7f"))
SOLID = dict(track=g.TRACK, base=g.BASE, ramp=g.RAMP, mast=g.MAST, bracket=g.BRACKET, motor=g.MOTOR, pinion=PIN_R, sled=g.SLED, keeper=g.KEEPER, car=g.CAR, strips=g.STRIPS, can=A.can_at(0, A.CZ), cover=g.COVER, gauge=g.GAUGE, swh=g.SWITCHES["HOME"], swe=g.SWITCHES["EXTENDED"])
COL["swh"] = COL["swe"] = COL["sw"]


def view(keys, az, el, px, py, scale, centre, switches=True):
    items = [(SOLID[k], COL[k]) for k in keys] + ([(m, COL["sw"]) for m in g.SWITCHES.values()] if switches else [])
    return render(items, az, el, px, py, scale, centre)


KEY = [
    "Push bar, as layout A. Face %.0f from the track centre at HOME. Its top front corner touches the can %.1f above the rail." % (g.FACE_HOME, A.CONTACT_Z),
    "Hold-down fingers, as layout A. They pass %.1f above the car side rails and are over them before the bar touches the can." % N["finger_gap_nominal"],
    "Sled G: two plain runners and a rack rail with the teeth down (module %.1f). The whole top is flat at 32 above the rail, so it prints top face down." % g.MOD,
    "Pinion, %d teeth, pitch diameter %.0f, on the 5 mm D shaft, under the rack. Hub with M3 set screw and nut on the bracket side." % (g.TEETH, 2 * g.RP),
    "NEMA 17 lying flat on the side away from the switches, shaft level and along the track, axis %.1f above the rail. Drawn 40 long (est.); a 25 long pancake motor fits the same bracket." % g.ZS,
    "Motor bracket: upright plate, 31 hole pattern, with two ears that sit on two posts of the base.",
    "Keeper frame, 4 thick, on four posts. Pads %.1f above the two runners and above the rack rail over the pinion, so the pinion cannot lift the rack." % g.KEEP_GAP,
    "Pusher base G: two walls the runners slide on, four posts, hard stops. No fixed part is closer than %.0f to the track centre." % g.X_FIXED,
    "S7 pusher HOME switch, lever microswitch, under the tab on the sled. Same place as layout A.",
    "S8 pusher EXTENDED switch, same type, under the same tab at the end of the %.0f stroke. Same place as layout A." % g.STROKE,
    "Sensor mast, layout A part, on its block on the switch side.",
    "HO flat car with the two triangle strips. Can seated 1 above the deck.",
    "Ramp stand with lip, layout A part. Ramp %.0f degrees." % A.RAMP_DEG,
    "Catch stop and S9, can at the ramp end. Not changed.",
    "Train outline %.0f wide x %.0f high (est., red dashed)." % (A.OUT_W, A.OUT_H),
    "Cover, optional (grey dashed). Top %.1f above the rail. It stands on the board on three walls, open toward the track, and lifts off." % g.COVER_TOP,
]


def numbers_rows():
    return [["Item", "Layout G (this file)", "Layout A"],
            ["Highest point above the rail", "Motor %.1f, keeper %.0f, cover %.1f" % (N["motor_top_z"], N["keeper_top_z"], N["cover_top_z"]), "79 (motor)"],
            ["Stands out from the track centre", "%.1f (base screw ears)" % g.BASE.bounding_box()[3], "184.5"],
            ["Motor", "Lying flat, axis %.1f above the rail, %.2f above the board" % (g.ZS, N["motor_to_board_mm"]), "Standing over the sled"],
            ["Pinion", "%d teeth, pitch radius %.1f, %.1f mm per turn" % (g.TEETH, g.RP, N["travel_per_rev_mm"]), "18 teeth, 13.5, %.1f mm per turn" % NA["travel_per_rev_mm"]],
            ["Steps at 1/16 step", "%.1f per mm, %d for the stroke, %.0f steps/s at 20 mm/s" % (N["steps_per_mm"], N["stroke_steps"], N["steps_per_s_push"]), "%.1f per mm, %d" % (NA["steps_per_mm"], NA["stroke_steps"])],
            ["Speed and time", "20 mm/s, %.1f s out, %.2f s back, %.0f rpm" % (N["t_push_s"], N["t_back_s"], N["rpm_push"]), "same, %.0f rpm" % NA["rpm_push"]],
            ["Push force needed (est.)", "%.1f N" % N["push_force_max_N"], "same"],
            ["Jam force, full current (est.)", "%.0f N at the %.2f N.m holding torque" % (N["force_at_holding_torque_N"], g.T_HOLD), "%.0f N" % NA["force_at_holding_torque_N"]],
            ["Jam force, current set low (est.)", "%.0f N at about %.0f %% of the rated current. Usable %.0f N, margin %.1f. Set by test" % (N["jam_force_target_N"], 100 * N["current_fraction_for_target"], N["usable_at_low_current_N"], N["margin_at_low_current"]), "aim 10 N"],
            ["Rack lift from the pinion (est.)", "%.1f N at the push force, %.1f N at a %.0f N jam, held by the keeper" % (N["rack_lift_at_push_N"], N["rack_lift_at_jam_N"], N["jam_force_target_N"]), "none upward"],
            ["Tooth gap (backlash) in the model", "%.2f, sled down on the walls" % N["mesh_gap"], "%.2f" % NA["mesh_gap"]],
            ["Print, 3 plates", "%.0f g, %s" % (G_G, hm(G_MIN)), "%.0f g, %s" % (A_G, hm(A_MIN))],
            ["Optional cover, plate 4", "%.0f g, %s" % (C_G, hm(C_MIN)), "no cover"],
            ["Bought parts for the drive", "None with the motor on hand, $0.00 CAD", "None, $0.00 CAD"]]


def concept():
    W, H = 31.0, 23.5
    fig = plt.figure(figsize=(W, H))
    fig.text(0.4 / W, 1 - 0.55 / H, "Train pusher, layout G: NEMA 17 lying flat beside the sled, pinion under the rack", fontsize=24, weight="bold", color=TITLE_C)
    fig.text(0.4 / W, 1 - 0.95 / H, "Bench test jig, drawn to scale from the solids of make_train_pusher_g.py. All dimensions in mm. (est.) = estimate, not measured.  " + NV, fontsize=11.5)
    sc = 11.6 / 350.0
    def axes(x_in, top_in, xr, yr):
        w, h = (xr[1] - xr[0]) * sc, (yr[1] - yr[0]) * sc
        ax = fig.add_axes([x_in / W, (top_in - h) / H, w / W, h / H]); ax.set_xlim(*xr); ax.set_ylim(*yr); return ax, top_in - h
    xr = (-158, 192)
    y = H - 1.35
    fig.text(0.4 / W, y / H, "END VIEW ALONG THE TRACK, seen from the motor side, 1: pusher at HOME, can seated. A locomotive can pass.", fontsize=12, weight="bold"); y -= 0.12
    ax, y1 = axes(0.3, y, xr, (-34, 130))
    end_view(ax, 0.0, (0, A.CZ))
    for n, xy, to in [(14, (-140, -24), (-120.5, 28)), (13, (-98, -24), (-55, 13)), (12, (-36, -24), (-4, 11.5)), (2, (16, -24), (30, 19.5)), (1, (38, -24), (46.5, 23)), (8, (60, -24), (50, 4)),
                      (4, (84, -24), (86, 12)), (3, (108, -24), (130, 26)), (10, (132, -24), (125, 14)), (9, (156, -24), (160, 14)),
                      (11, (40, 122), (62, 96)), (15, (-50, 110), (-22.5, 76)), (6, (88, 70), (62, 33)), (7, (112, 70), (98, 36.5)), (5, (136, 70), (107, 30)), (16, (164, 70), (172, 41.2))]:
        balloon(ax, xy, n, to)
    dimh(ax, 0, g.FACE_HOME, 104, "push face %.0f" % g.FACE_HOME); dimh(ax, A.LIP_FACE, 0, 104, "lip %.1f" % -A.LIP_FACE); dimh(ax, 0, g.X_FIXED, 114, "fixed parts from %.0f" % g.X_FIXED)
    ax.plot([0, 0], [-8, 118], color=GREY, lw=0.6, ls="-.", zorder=1)
    ax.annotate("", xy=(184, 0), xytext=(184, N["motor_top_z"]), arrowprops=dict(arrowstyle="<->", color=BLUE, lw=0.9, shrinkA=0, shrinkB=0), zorder=15)
    ax.plot([108, 187], [N["motor_top_z"]] * 2, color=BLUE, lw=0.5, zorder=15); ax.plot([172, 187], [0, 0], color=BLUE, lw=0.5, zorder=15)
    ax.text(150, 92, "motor top %.1f above the rail\n(layout A: 79)" % N["motor_top_z"], fontsize=9, color=BLUE, ha="left")
    ax.plot([184, 176], [N["motor_top_z"] + 1, 90], color=BLUE, lw=0.5, zorder=15)
    ax.text(-150, 60, "wall side", fontsize=10, color=GREY); ax.text(120, 118, "room side", fontsize=10, color=GREY)
    y = y1 - 0.25
    fr = min(d.FRAMES, key=lambda f: abs(f["can"][0] + A.STRIP_OUT) if f["phase"] == "push" else 99)
    fig.text(0.4 / W, y / H, "2: mid push. Fingers over the car side rails, can at the top of the strip edge (raised %.2f)." % N["climb_mm"], fontsize=12, weight="bold"); y -= 0.12
    ax, y2 = axes(0.3, y, xr, (-24, 104))
    end_view(ax, fr["travel"], tuple(fr["can"]))
    ax.annotate("contact corner,\n%.1f below the can centre" % (A.CZ - A.CONTACT_Z), (g.FACE_HOME - fr["travel"], A.CONTACT_Z), (84, 80), fontsize=9, arrowprops=dict(arrowstyle="->", lw=0.8), zorder=20)
    ax.annotate("finger %.1f above the side rail" % N["finger_gap_nominal"], (16, 17), (-10, -20), fontsize=9, arrowprops=dict(arrowstyle="->", lw=0.8), zorder=20)
    ax.annotate("pinion turns under the rack rail;\nmotor (dashed), bracket and base stay still", (g.XP + 6, g.ZS - 6), (70, -21), fontsize=9, arrowprops=dict(arrowstyle="->", lw=0.8), zorder=20)
    ax.text(-150, 70, "travel %.0f of %.0f" % (fr["travel"], g.STROKE), fontsize=10, color=BLUE)
    y = y2 - 0.25
    fig.text(0.4 / W, y / H, "3: EXTENDED. Can on the ramp, then at rest on S9 against the stop (dashed).", fontsize=12, weight="bold"); y -= 0.12
    ax, y3 = axes(0.3, y, xr, (-10, 104))
    xc = -50.0
    end_view(ax, g.STROKE, (xc, float(A.can_z(xc)[0])))
    ax.add_patch(Circle((A.REST_X, float(A.can_z(A.REST_X)[0])), A.CAN_R, fc="none", ec=INK, lw=1.0, ls="--", zorder=9))
    dimh(ax, g.FACE_HOME - g.STROKE, g.FACE_HOME, 70, "stroke %.0f" % g.STROKE)
    ax.plot([g.FACE_HOME] * 2, [34, 74], color=BLUE, lw=0.6, zorder=15); ax.plot([g.FACE_HOME - g.STROKE] * 2, [34, 74], color=BLUE, lw=0.6, zorder=15)
    ax.text(-150, 84, "%.2f m/s at the stop (est.)" % N["v_stop_m_s"], fontsize=10, color=BLUE)
    y = y3 - 0.25
    fig.text(0.4 / W, y / H, "PLAN. Solid: HOME. Blue dashed: sled at EXTENDED. Green: keeper frame. Grey dashed: cover. Dotted: setting gauge.", fontsize=12, weight="bold"); y -= 0.12
    ax, y4 = axes(0.3, y, xr, (-104, 104))
    plan_view(ax, 0.0, ghost=g.STROKE)
    for sgn in (-1, 1): ax.plot([-A.OUT_W / 2 * sgn] * 2, [-104, 104], color=RED, lw=1.0, ls="--", zorder=9)
    for n, xy, to in [(1, (20, -94), (47, -62)), (2, (22, 94), (32, 71)), (5, (112, -95), (95, -55)), (6, (140, -84), (110, -30)), (4, (160, -62), (94, -14)), (3, (172, -30), (140, -1)),
                      (7, (135, 82), (86, 20)), (9, (182, 72), (165, 37)), (10, (158, 80), (125, 37)), (11, (55, 82), (66, 50)), (8, (182, -84), (179, -47)), (16, (100, 92), (120, 58.2)),
                      (13, (-100, 92), (-90, 65)), (14, (-150, 20), (-121, 36)), (12, (-45, 92), (-12, 60))]:
        balloon(ax, xy, n, to)
    ax.text(-150, -96, "motor side at the bottom", fontsize=10, color=GREY); ax.text(-150, -84, "switch and mast side at the top", fontsize=10, color=GREY)

    xr0 = 12.6
    fig.text(xr0 / W, (H - 1.35) / H, "3D VIEW from the room side, motor side nearest, pusher at HOME, cover left off", fontsize=12, weight="bold")
    ax3 = fig.add_axes([xr0 / W, (H - 1.5 - 5.4) / H, 8.5 / W, 5.4 / H]); ax3.axis("off")
    ax3.imshow(view(["track", "base", "ramp", "mast", "bracket", "motor", "pinion", "sled", "keeper", "car", "strips", "can"], -58, 30, 1500, 950, 4.0, (12, 0, 30)))
    fig.text(xr0 / W, (H - 7.15) / H, "With the optional cover on", fontsize=12, weight="bold")
    ax4 = fig.add_axes([xr0 / W, (H - 7.3 - 3.6) / H, 5.67 / W, 3.6 / H]); ax4.axis("off")
    ax4.imshow(view(["track", "base", "ramp", "mast", "bracket", "motor", "pinion", "sled", "keeper", "car", "strips", "can", "cover"], -58, 30, 1000, 635, 2.67, (12, 0, 30)))
    fig.text((xr0 + 5.9) / W, (H - 7.15) / H, "Drive from the switch side, cut away", fontsize=12, weight="bold")
    ax5 = fig.add_axes([(xr0 + 5.9) / W, (H - 7.3 - 3.6) / H, 5.67 / W, 3.6 / H]); ax5.axis("off")
    cut = g.SLED ^ A.box(0, 300, -30, -9, 0, 60)
    ax5.imshow(render([(g.BRACKET, COL["bracket"]), (g.MOTOR, COL["motor"]), (PIN_R, COL["pinion"]), (cut, COL["sled"])], 62, 22, 1000, 635, 7.0, (95, -30, 16)))
    kx = xr0 + 12.0; ky = H - 1.2
    fig.text(kx / W, (ky - 0.15) / H, "Key", fontsize=14, weight="bold", color=TITLE_C); ky -= 0.42
    for i, t in enumerate(KEY, 1): ky = para(fig, kx, ky, W - kx - 0.4, "%d  %s" % (i, t), fs=9.3, gap=0.035)
    yb = min(H - 11.05, ky) - 0.2
    fig.text(xr0 / W, (yb - 0.15) / H, "Numbers, layout G against layout A (estimates from the model and the slicer)", fontsize=14, weight="bold", color=TITLE_C)
    yn = table(fig, xr0, yb - 0.35, [3.0, 6.1, 2.6], numbers_rows(), fs=8.8)
    sx = xr0 + 12.0
    fig.text(sx / W, (yb - 0.15) / H, "Changed against layout A", fontsize=14, weight="bold", color=TITLE_C)
    ys = yb - 0.4
    for t in ["New parts: pusher base G, sled G, 14 tooth pinion, motor bracket, keeper frame, optional cover. The motor plate of layout A is not used.",
              "Same parts as layout A, not changed: ramp stand, sensor mast, setting gauge. Same: push bar and fingers, stroke %.0f with a hard stop at %.0f, 20 mm/s, switch type and places, wiring, test steps." % (g.STROKE, g.STROKE + g.OVER),
              "The motor is on one side of the sled and the switches, mast block and mast stay on the other side, where layout A has them. That keeps the mast part the same; a mirrored jig would need a mirrored mast.",
              "The rack rail is %.1f thick above the tooth roots so that its top is level with the rest of the sled. That sets the shaft axis at %.1f and puts the motor %.2f above the board. Nothing is below the board and nothing is under the track."
              % (g.RACK_BACK, g.ZS, N["motor_to_board_mm"]),
              "The pinion shape is made by rolling the rack over it, so the undercut of a 14 tooth pinion is in the printed shape.",
              "Model checks: %d of %d pass (check_result_g.json). Smallest gaps: keeper pads %.1f (sliding fit), tooth backlash %.2f, finger over the side rail %.1f, switch bodies %.1f, cover to sled %.1f, bracket to sled %.1f, motor to sled %.1f."
              % (sum(c["ok"] for c in CHK["checks"]), len(CHK["checks"]), N["sled_gaps"]["keeper"], N["mesh_gap"], N["finger_gap_model"], N["sled_gaps"]["sw_home"], N["sled_gaps"]["cover"], N["sled_gaps"]["bracket"], N["sled_gaps"]["motor"])]:
        ys = para(fig, sx, ys, W - sx - 0.4, t, fs=9.3, gap=0.07)
    ym = min(yn, ys) - 0.3
    ym = para(fig, xr0, ym, W - xr0 - 0.5, NV + " Forces, speeds and times are calculations. The motor data (0.59 N.m, body 40, shaft 24), car mass, friction, flange depth, track height on the board, switch sizes and the "
              "train outline are assumptions from the earlier scripts. The driver current for a 14 N jam is an estimate and must be set by test. The teeth of the rack print as layers (teeth up); the fit of a printed 14 tooth pinion is not tested. "
              "The motor hangs on the bracket 0.28 above the board; a card shim under its tail may be needed.", fs=9.6, color=RED, weight="bold")
    print("concept: lowest text at %.2f in, views end at %.2f in" % (ym, y4))
    fig.savefig(os.path.join(HERE, "train_pusher_g_concept.png"), dpi=110, facecolor="white"); plt.close(fig)


HARDWARE = [["Hardware", "Qty", "Where"],
            ["NEMA 17 motor, 5 mm D shaft", "1", "On hand (0.59 N.m, body 40 and shaft 24 taken from the earlier scripts, not measured). A 25 long pancake NEMA 17 fits the same bracket"],
            ["M3x6, heads 3 mm tall or less", "4", "Motor to bracket, in the counterbores on the ear side (4 mm goes into the motor)"],
            ["M3x12 pan head, cuts its own thread", "4", "Keeper frame to the four posts. The two on the motor side also clamp the bracket ears"],
            ["M3x10 pan head, cuts its own thread", "2", "Sensor mast to its block"],
            ["M3x6 set screw and M3 nut", "1 + 1", "Pinion hub, onto the shaft flat"],
            ["Lever microswitch KW11 / SS-5GL size, M2.5x12 and nut", "3 + 6 + 6", "HOME, EXTENDED, ramp end. Slots: 3 mm each way, 2 mm on the ramp end switch"],
            ["Wood screws and a flat board about 350 x 200", "8 + 1", "Both stands screwed down through the ears. Everything is on top of the board"],
            ["Paper or card shims", "as needed", "Under the track to set the finger gap; under the motor tail if it does not sit level"],
            ["Used again, not reprinted", "", "The owner's track, the flat car and the two triangle strips. If layout A is already printed: its ramp stand, sensor mast and setting gauge (plate 3 and the gauge are the same parts)"]]


def parts_sheet():
    W, H = 20.6, 12.9
    fig = plt.figure(figsize=(W, H))
    fig.text(0.4 / W, 1 - 0.45 / H, "Train pusher, layout G: print plates and hardware", fontsize=20, weight="bold")
    fig.text(0.4 / W, 1 - 0.78 / H, "File: %s. PLA, 0.4 nozzle, 0.24 layer, 2 walls, 10 %% infill, no supports. Weights and times are Bambu Studio slice figures (est.) for the X1 Carbon presets.  %s" % (g.OUT, NV), fontsize=10.5, color=GREY)
    spec = g.layout_spec(); pw = 4.75
    for pi, objs in enumerate(spec):
        s = next(q for q in SL if q["plate"] == pi + 1); x0 = 0.45 + pi * (pw + 0.3)
        ax = fig.add_axes([x0 / W, (H - 1.55 - pw) / H, pw / W, pw / H]); ax.set_xlim(0, 256); ax.set_ylim(0, 256); ax.set_aspect("equal")
        ax.set_xticks([]); ax.set_yticks([]); ax.set_facecolor("#f5f7f9")
        ax.add_patch(Rectangle((0, 0), 18, 28, fc="#e8d5d5", ec="none"))
        for name, k, a, c in objs:
            m = g.print_pose(k, g.PARTS[k]); b = m.bounding_box(); cx, cy = (b[0] + b[3]) / 2, (b[1] + b[4]) / 2
            fill(ax, [np.array(p) for p in m.project().to_polygons()], "#c8b88a" if s["optional"] else "#9db7d6", INK, 0.6, 2, dx=c[0] - cx, dy=c[1] - cy)
            ax.text(c[0], c[1] - (b[4] - b[1]) / 2 - 10, name, fontsize=8.5, ha="center", va="center", bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.9), zorder=5)
        fig.text(x0 / W, (H - 1.15) / H, "Plate %d: %s" % (pi + 1, s["name"]), fontsize=11, weight="bold", color=RED if s["optional"] else INK)
        fig.text(x0 / W, (H - 1.4) / H, "%.0f g, %s" % (sum(s["grams"]), hm(s["minutes"])), fontsize=10.5, color=BLUE)
    y0 = H - 1.55 - pw - 0.35
    rows = [["Print", "Weight (est.)", "Time (est.)"]] + [["Plate %d%s" % (q["plate"], ", optional" if q["optional"] else ""), "%.0f g" % sum(q["grams"]), hm(q["minutes"])] for q in SL]
    rows += [["Plates 1 to 3, the jig", "%.0f g" % G_G, hm(G_MIN)], ["Layout A, plates 1 to 3", "%.0f g" % A_G, hm(A_MIN)], ["Plates 1 to 4, with the cover", "%.0f g" % (G_G + C_G), hm(G_MIN + C_MIN)]]
    yb = table(fig, 0.45, y0, [2.9, 1.5, 1.6], rows, fs=9.5, shade={5: "#e7f3e4"})
    prow = [["Part", "Size as printed", "Printed", "Against layout A"]]
    for p in CHK["parts"]: prow.append([p["name"], "%.0f x %.0f x %.0f" % tuple(p["size"]), g.HOW[p["part"]], p["status"]])
    yp = table(fig, 0.45, yb - 0.3, [2.6, 1.45, 2.55, 1.6], prow, fs=9.2)
    yh = table(fig, 9.0, y0, [3.6, 0.95, 6.6], HARDWARE, fs=9.5)
    para(fig, 9.0, yh - 0.2, 11.1, "Supports: none used by the slicer on any plate. Warnings from the slicer: %s. The sled prints top face down, so the rack teeth and the fingers point up and the teeth are built in layers. "
         "The cover is a thin box (walls 1.2, top 1.0) on its own plate: leave plate 4 out to save %.0f g. If layout A plate 3 and the setting gauge are already printed, print only plate 1 and the sled."
         % ("none" if not any(q["warnings"] for q in SL) else "; ".join(w for q in SL for w in q["warnings"]), C_G), fs=9.5)
    print("parts: tables end at %.2f and %.2f in" % (yp, yh))
    fig.savefig(os.path.join(HERE, "train_pusher_g_parts.png"), dpi=110, facecolor="white"); plt.close(fig)


def assembly():
    W, H = 20.6, 10.9
    fig = plt.figure(figsize=(W, H))
    fig.text(0.4 / W, 1 - 0.45 / H, "Train pusher, layout G: assembly order", fontsize=20, weight="bold")
    fig.text(0.4 / W, 1 - 0.78 / H, "Pictures are drawn from the model. Colours: base grey, bracket violet, motor dark grey, pinion yellow, sled blue, keeper green, switches orange.  " + NV, fontsize=10.5, color=GREY)
    base_set = ["base", "swh", "swe"]; drive = ["bracket", "motor", "pinion"]
    hand = lambda keys: [(SOLID[k], COL[k]) for k in keys]
    steps = [
        ("1  Motor to bracket", "Motor against the flat face of the bracket, shaft through the hole, 4 x M3x6 from the ear side into the counterbores. The ears are at the top.",
         lambda: render(hand(["bracket", "motor"]), 62, 24, 760, 520, 6.4, (88, -42, 18))),
        ("2  Pinion", "M3 nut in the hub slot, set screw started. Pinion onto the shaft, hub toward the bracket, hub end 1.5 from the bracket face. Set screw on the shaft flat.",
         lambda: render(hand(["bracket", "motor", "pinion"]), 62, 24, 760, 520, 6.4, (88, -42, 18))),
        ("3  Stands on the board", "Switches on the base and ramp as in layout A. Track on the board, setting gauge on the rails, ramp stand against one end and the base against the other. Screw both down, take the gauge away.",
         lambda: view(["track", "base", "ramp", "gauge"], -58, 34, 760, 520, 2.15, (20, 0, 5))),
        ("4  Bracket onto the base", "Lower the bracket with motor and pinion straight down until the two ears sit on the two posts on the motor side. No screws yet. The motor hangs %.2f above the board." % N["motor_to_board_mm"],
         lambda: view(base_set + drive, -52, 32, 760, 520, 2.9, (98, -6, 10), switches=False)),
        ("5  Sled", "Lower the sled onto the two walls, bar toward the track, tab over the switches, rack rail onto the pinion. Turn the pinion a little by hand until the teeth drop in.",
         lambda: view(base_set + drive + ["sled"], -52, 32, 760, 520, 2.9, (98, -6, 10), switches=False)),
        ("6  Keeper frame", "Pads down, the pad on the centre bar over the rack rail. 4 x M3x12 into the four posts; the two on the motor side go through the bracket ears. Slide the sled by hand, motor off: free from the HOME stop to the EXTENDED stop.",
         lambda: view(base_set + drive + ["sled", "keeper"], -52, 32, 760, 520, 2.9, (98, -6, 10), switches=False)),
        ("7  Sensor mast and wiring", "Mast on its block with 2 x M3x10, shelf toward the can. Motor to the elevator motor connector, HOME to IN1, ramp end to IN2, EXTENDED to IN3. Set the driver current low before the first run.",
         lambda: view(["track", "base", "ramp", "mast", "car", "strips", "can"] + drive + ["sled", "keeper"], -58, 30, 760, 520, 2.15, (20, 0, 28))),
        ("8  Cover (optional)", "Stand the cover over the base from above, open side toward the track, rear wall behind the base with its two notches over the rear screw ears. It is not fixed; it lifts off.",
         lambda: view(["track", "base", "ramp", "mast", "car", "strips", "can"] + drive + ["sled", "keeper", "cover"], -58, 30, 760, 520, 2.15, (20, 0, 28))),
    ]
    cw, ch, iw, ih = 5.0, 4.75, 4.75, 3.25
    for i, (title, text, pic) in enumerate(steps):
        x0 = 0.4 + (i % 4) * cw; top = H - 1.15 - (i // 4) * ch
        fig.text(x0 / W, (top - 0.18) / H, title, fontsize=12.5, weight="bold", color=TITLE_C)
        ax = fig.add_axes([x0 / W, (top - 0.3 - ih) / H, iw / W, ih / H]); ax.imshow(pic()); ax.set_xticks([]); ax.set_yticks([])
        for sp in ax.spines.values(): sp.set_color(GREY)
        yb = para(fig, x0, top - 0.42 - ih, iw - 0.1, text, fs=9.6)
        print("assembly step %d text ends %.2f in (cell bottom %.2f)" % (i + 1, yb, top - ch))
    fig.savefig(os.path.join(HERE, "train_pusher_g_assembly.png"), dpi=110, facecolor="white"); plt.close(fig)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("all", "concept"): concept()
    if what in ("all", "parts"): parts_sheet()
    if what in ("all", "assembly"): assembly()
