"""Sheets for the layout GK train pusher, drawn from the solids of make_train_pusher_gk.py.

Run after the generator:  py draw_train_pusher_gk.py all      (or concept, parts)
Writes train_pusher_gk_concept.png and train_pusher_gk_parts.png in this folder only.
Reads the layout A drawing helpers in ../pusher_test/draw_train_pusher.py and does not change them.
"""
import sys, os, json, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(os.path.dirname(HERE), "pusher_test"))
import numpy as np
import make_train_pusher_gk as k
import make_train_pusher_test as A
import make_train_pusher_g as G
import draw_train_pusher as d
from draw_train_pusher import sil, fill, dimh
from sheet_common import plt, Rectangle, Circle, table, para, INK, GREY, BLUE, RED, GREEN, CAN_C

CHK = json.load(open(os.path.join(HERE, "check_result_gk.json")))
N = CHK["numbers"]; D0 = N["nominal"]; NG = N["g"]
SL = json.load(open(os.path.join(HERE, "slice_result_gk.json"))) if os.path.exists(os.path.join(HERE, "slice_result_gk.json")) else []
hm = lambda m: "%d h %02d min" % (m // 60, m % 60)
NV = "NOT VERIFIED: nothing printed, built or tested."
TITLE_C, C_KERB = "#003a9b", "#2e8b57"
P0 = k.Path()
NPASS, NALL = sum(c["ok"] for c in CHK["checks"]), len(CHK["checks"])
FAILED = [c["name"] for c in CHK["checks"] if not c["ok"]]

STATIC = [("ramp", k.RAMPK, C_KERB, 3), ("base", G.BASE, d.C_BASE, 3), ("mast", G.MAST, d.C_MAST, 2), ("bracket", G.BRACKET, "#b9a7cf", 4),
          ("sw_h", G.SWITCHES["HOME"], d.C_SW, 7), ("sw_e", G.SWITCHES["EXTENDED"], d.C_SW, 7), ("sw_r", k.SW3, d.C_SW, 7), ("track", A.TRACK, d.C_TRACK, 1)]
SIL = {v: {n: sil(m, v) for n, m, _, _ in STATIC} for v in ("end", "plan")}
for v in ("end", "plan"):
    for n, m in (("sled", k.SLEDK), ("car", A.CAR), ("strips", A.STRIPS), ("gauge", k.OGAUGE), ("keeper", G.KEEPER), ("motor", G.MOTOR)): SIL[v][n] = sil(m, v)


def end_view(ax, travel, can=None, lw=0.6):
    ax.plot([-160, 200], [A.TABLE, A.TABLE], color=INK, lw=1.0, zorder=1)
    for n, m, c, z in STATIC: fill(ax, SIL["end"][n], c, INK, lw, z, alpha=0.9 if n == "ramp" else 1.0)
    fill(ax, SIL["end"]["sled"], d.C_SLED, INK, lw, 6, dx=-travel)
    fill(ax, SIL["end"]["car"], d.C_CAR, INK, lw, 4); fill(ax, SIL["end"]["strips"], d.C_STRIP, INK, lw, 5)
    ax.add_patch(Rectangle((-A.OUT_W / 2, 0), A.OUT_W, A.OUT_H, fc="none", ec=RED, lw=1.1, ls="--", zorder=9))
    if can is not None:
        ax.add_patch(Circle(can, A.CAN_R, fc=CAN_C, ec=INK, lw=0.9, alpha=0.8, zorder=8)); ax.plot([can[0]], [can[1]], "+", color=INK, ms=7, zorder=9)
    ax.plot([k.KX], [k.KZ], "o", color=RED, ms=4, zorder=12)
    ax.set_aspect("equal"); ax.axis("off")


def note(ax, text, xy, xytext, fs=9.2, color=INK):
    ax.annotate(text, xy, xytext, fontsize=fs, color=color, arrowprops=dict(arrowstyle="->", lw=0.8, color=color), zorder=20, bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9))


def can_for_travel(t):
    r = P0.for_face(k.FACE_HOME - t)
    x = 0.0 if r is None else float(P0.xs[r[0]])
    return (x, P0.z(x))


def concept():
    W, H = 24.0, 15.9
    fig = plt.figure(figsize=(W, H))
    fig.text(0.4 / W, 1 - 0.55 / H, "Train pusher, layout GK: layout G with a kerb on the ramp stand, hold-down fingers kept", fontsize=22, weight="bold", color=TITLE_C)
    fig.text(0.4 / W, 1 - 0.92 / H, "Bench test jig, drawn to scale from the solids of make_train_pusher_gk.py. All dimensions in mm. (est.) = estimate, not measured.  " + NV, fontsize=11)
    sc = 0.0362; xr, zr = (-136, 74), (-9, 104)
    vw, vh = (xr[1] - xr[0]) * sc, (zr[1] - zr[0]) * sc
    top = H - 1.75
    t2 = 30.0; c2 = can_for_travel(t2); c3x = -52.0
    views = [("1  AT REST. Pusher at HOME, can seated on the car.", 0.0, (0.0, A.CZ)),
             ("2  ON THE KERB. Travel %.0f of %.0f: the can is on the kerb edge, off the car." % (t2, k.STROKE), t2, c2),
             ("3  PAST IT. EXTENDED: the can has gone over and rolls to the stop.", k.STROKE, (c3x, P0.z(c3x)))]
    for i, (title, trav, can) in enumerate(views):
        x0 = 0.35 + i * (vw + 0.22)
        fig.text(x0 / W, (top + 0.12) / H, title, fontsize=11.5, weight="bold")
        ax = fig.add_axes([x0 / W, (top - vh) / H, vw / W, vh / H]); ax.set_xlim(*xr); ax.set_ylim(*zr)
        end_view(ax, trav, can)
        ax.text(72, -7, "pusher base, motor and drive: as layout G", fontsize=8, color=GREY, ha="right")
        if i == 0:
            note(ax, "kerb edge, %.1f from the can,\n%.2f above the rail" % (k.KERB_GAP, k.KZ), (k.KX, k.KZ), (-132, 58), color=RED)
            note(ax, "train outline %.0f x %.0f (est.)\nkerb %.1f outside it" % (A.OUT_W, A.OUT_H, N["outline_gaps"]["ramp_stand"]), (-22.5, 70), (-132, 88), color=RED)
            note(ax, "finger tip %.1f\noutside the outline" % N["outline_gaps"]["sled_at_home"], (25.5, 18.5), (36, 62))
            note(ax, "push face %.1f from the track\ncentre (layout G: %.0f)" % (k.FACE_HOME, A.FACE_HOME), (k.FACE_HOME, 26), (28, 90))
            dimh(ax, k.KX, 0, -6.5, "%.1f" % -k.KX, up=0.6)
        if i == 1:
            note(ax, "can weight is on the kerb edge.\nCar is unloaded after %.1f of push\n(layout G: at least %.1f)" % (D0["travel_on_strip"], N["g_loaded_travel_at_least"]), (k.KX, k.KZ), (-132, 70), color=RED)
            note(ax, "bar corner touches the can\nbelow its centre", (k.FACE_HOME - t2 + 0.3, A.CONTACT_Z), (30, 84))
            note(ax, "fingers over the car side rails,\n%.1f above them" % NG["finger_gap_nominal"], (16, 17.5), (30, 62))
            ax.add_patch(Circle((0, A.CZ), A.CAN_R, fc="none", ec=GREY, lw=0.8, ls=":", zorder=7))
        if i == 2:
            ax.add_patch(Circle((A.REST_X, P0.z(A.REST_X)), A.CAN_R, fc="none", ec=INK, lw=1.0, ls="--", zorder=9))
            ax.add_patch(Circle((k.KX, k.KZ + A.CAN_R), A.CAN_R, fc="none", ec=GREY, lw=0.8, ls=":", zorder=7))
            note(ax, "top of the kerb at travel %.1f.\nAt EXTENDED the bar is %.1f\nfurther on" % (D0["top_travel"], D0["past_top_at_extended"]), (k.KX, k.KZ + 2 * A.CAN_R), (10, 84))
            note(ax, "stop and ramp end switch,\n%.1f higher than layout A" % N["ramp_raised_by"], (-88, 16), (-132, 84), fs=8.6)
            ax.text(-132, 98, "%.2f m/s at the stop (est.)" % N["v_stop_m_s"], fontsize=9.5, color=BLUE)
    # plan
    yp = top - vh - 0.55
    fig.text(0.35 / W, (yp + 0.12) / H, "PLAN. Red dashed: train outline. Green: ramp stand with kerb. Blue dashed: sled at EXTENDED.", fontsize=11.5, weight="bold")
    xr2, yr2 = (-148, 186), (-88, 88); pw, ph = (xr2[1] - xr2[0]) * sc, (yr2[1] - yr2[0]) * sc
    ax = fig.add_axes([0.35 / W, (yp - ph) / H, pw / W, ph / H]); ax.set_xlim(*xr2); ax.set_ylim(*yr2)
    for n, m, c, z in STATIC: fill(ax, SIL["plan"][n], c, INK, 0.6, z, alpha=0.9 if n == "ramp" else 1.0)
    fill(ax, SIL["plan"]["motor"], "#55595f", INK, 0.6, 4); fill(ax, SIL["plan"]["keeper"], "none", "#6b7280", 1.2, 8)
    fill(ax, SIL["plan"]["sled"], d.C_SLED, INK, 0.6, 5); fill(ax, SIL["plan"]["sled"], "none", BLUE, 0.9, 9, ls="--", dx=-k.STROKE)
    fill(ax, SIL["plan"]["car"], d.C_CAR, INK, 0.6, 3); fill(ax, SIL["plan"]["strips"], d.C_STRIP, INK, 0.6, 4)
    fill(ax, SIL["plan"]["gauge"], "none", GREY, 1.2, 10, ls=":", dy=-66)
    ax.add_patch(Rectangle((-A.CAN_R, -A.CAN_L / 2), 2 * A.CAN_R, A.CAN_L, fc=CAN_C, ec=INK, lw=0.9, alpha=0.6, zorder=6))
    for s in (-1, 1): ax.plot([s * A.OUT_W / 2] * 2, [-88, 88], color=RED, lw=1.2, ls="--", zorder=11)
    ax.set_aspect("equal"); ax.axis("off")
    note(ax, "kerb wall, straight from\ny = -%.0f to %.0f" % (k.Y1, k.Y1), (k.KX - 1.5, 20), (-140, 6), color=RED)
    note(ax, "lead-in, set back %.0f over %.0f" % (k.REC, k.Y2 - k.Y1), (k.KX - 3.5, 57), (-110, 80), color=RED)
    note(ax, "slotted ears: stand moves %.1f toward\nthe track and %.1f away" % (k.ADJ_IN, k.ADJ_OUT), (-34, -72), (-140, -84))
    note(ax, "fingers pass beside the\nlead-in ends, %.1f clear" % N["sled_to_stand_gap_all_settings"], (27, 70), (42, 80))
    note(ax, "outline gauge, slid along\nthe rails by hand", (10, -66), (40, -84))
    ax.text(182, -84, "motor side", fontsize=9, color=GREY, ha="right"); ax.text(182, 80, "switch and mast side", fontsize=9, color=GREY, ha="right")
    # numbers
    tx = 0.35 + pw + 0.35; ty = yp + 0.12
    fig.text(tx / W, ty / H, "Numbers, layout GK against layout G (estimates from the model and the slicer)", fontsize=12.5, weight="bold", color=TITLE_C)
    us = NG["usable_at_low_current_N"]
    rows = [["Item", "Layout GK", "Layout G"],
            ["Ramp side edge", "Kerb edge %.1f from the track centre, %.2f above the rail, %.1f from the can flank" % (-k.KX, k.KZ, k.KERB_GAP), "Lip at the same place, 17.25 above the rail"],
            ["Smallest gap to the train outline", "%.1f, kerb. Finger tips %.1f" % (N["outline_gaps"]["ramp_stand"], N["outline_gaps"]["sled_at_home"]), "2.0, lip. Finger tips 3.0"],
            ["Smallest gap to a can riding past", "%.1f, kerb, by design" % k.KERB_GAP, "4.5, finger tips"],
            ["Peak push (est.)", "%.1f N at takeover by the kerb" % D0["push_peak"], "%.1f N" % NG["push_force_max_N"]],
            ["Usable force at the 14 N setting", "%.0f N, %.1f x the push" % (us, us / D0["push_peak"]), "%.0f N, %.1f x" % (us, NG["margin_at_low_current"])],
            ["Can centre rise", "%.1f" % D0["centre_rise"], "%.1f" % NG["climb_mm"]],
            ["Bar travel to the top of the kerb", "%.1f of %.0f; %.1f past the top at EXTENDED" % (D0["top_travel"], k.STROKE, D0["past_top_at_extended"]), "5.8 past the lip"],
            ["Bar travel with the can load on the car", "%.1f" % D0["travel_on_strip"], "at least %.1f" % N["g_loaded_travel_at_least"]],
            ["Wheel lift with the fingers", "%.2f against a %.2f flange" % (D0["lift_fingers_as_printed"], A.FLANGE), "%.2f" % NG["wheel_lift_worst_mm"]],
            ["Can speed at the stop", "%.2f m/s" % N["v_stop_m_s"], "%.2f m/s" % NG["v_stop_m_s"]],
            ["Print, new and changed parts", "%.0f g, %s" % (sum(sum(q["grams"]) for q in SL), hm(sum(q["minutes"] for q in SL))) if SL else "not sliced", "116 g, 3 h 32 min for the whole jig"]]
    yn = table(fig, tx, ty - 0.2, [2.75, 4.3, 3.0], rows, fs=8.8)
    fig.text(tx / W, (yn - 0.3) / H, "Kerb gap, set by sliding the stand in its slots (est.)", fontsize=12.5, weight="bold", color=TITLE_C)
    rows = [["Kerb gap", "Stand moved back", "Kerb to outline", "Can 1.5 off centre toward the kerb", "Past the top at EXTENDED", "Wheel lift, no fingers", "Wheel lift, fingers"]]
    for g in N["gap_table"]:
        rows.append(["%.1f" % g["gap"], "%.2f" % g["stand_shift"], "%.2f" % g["outline_gap"], ("clears by %.2f" % g["can_gap_1p5_toward"]) if g["can_gap_1p5_toward"] > 0 else "touches, %.2f" % -g["can_gap_1p5_toward"],
                     "%.2f" % g["past_top_at_extended"], "%.2f" % g["lift_no_fingers"], "%.2f" % g["lift_fingers_as_printed"]])
    yt = table(fig, tx, yn - 0.5, [0.9, 1.3, 1.25, 2.2, 1.6, 1.4, 1.4], rows, fs=8.8)
    yt = para(fig, tx, yt - 0.12, W - tx - 0.4, "Flange %.2f (est.). Wheel lift above the flange is a derailment risk. A kerb %.1f lower at the same place (not built) gives a 2.0 gap with %.1f past the top." % (A.FLANGE, N["kerb_z"] - N["lower_kerb_table"][-1]["kerb_z"], N["lower_kerb_table"][-1]["past_top_at_extended"]), fs=8.8, color=GREY)
    fig.text(tx / W, (yt - 0.25) / H, "Findings", fontsize=12.5, weight="bold", color=TITLE_C)
    yf = yt - 0.42
    for t in ["Model checks: %d of %d pass (check_result_gk.json). Failed: %s." % (NPASS, NALL, "; ".join(FAILED)),
              "Train: every fixed part is outside the assumed outline, smallest gap %.1f at the kerb. A can riding past that is more than %.2f off centre toward the kerb touches the kerb. The lead-ins guide it; they do not remove the contact." % (N["outline_gaps"]["ramp_stand"], D0["can_gap_centred"] * (A.CAN_R + k.KERB_GAP) / -k.KX),
              "Kerb alone is not enough: with no fingers the wheel lift is %.2f at a 0.5 gap and %.2f at 1.0, against a %.2f flange. With the fingers it is %.2f at every gap, the same as layout G; the kerb shortens the time the fingers are loaded." % (D0["lift_no_fingers"], N["gap_table"][1]["lift_no_fingers"], A.FLANGE, D0["lift_fingers_as_printed"]),
              "The layout G sled does not reach: it leaves the can %.2f past the top of the kerb. The GK sled has the push face %.1f nearer the track." % (D0["past_top_at_extended_G_sled"], k.PUSH_ADD),
              "Peak push is %.1f N. Set the driver for an %.0f N jam (about %.0f %% of rated current, est.) to keep the layout G margin of 2." % (D0["push_peak"], N["jam_target_for_margin_2"], 100 * N["current_fraction_for_margin_2"])]:
        yf = para(fig, tx, yf, W - tx - 0.4, t, fs=9.2, gap=0.07)
    yb = min(yp - ph, yf) - 0.25
    ym = para(fig, 0.35, yb, W - 0.8, NV + " Forces, wheel lift, speeds and times are calculations. Can size and mass, car mass, friction (0.3 at the bar and at the kerb), flange depth, side rail height, track height on the board, "
              "switch sizes and the train outline are assumptions from the earlier scripts. The kerb gap depends on where the real can sits on the real car, which is not known to 0.5: set it on the bench with the feeler.", fs=9.6, color=RED, weight="bold")
    print("concept: plan bottom %.2f, findings end %.2f, lowest text %.2f in" % (yp - ph, yf, ym))
    fig.savefig(os.path.join(HERE, "train_pusher_gk_concept.png"), dpi=100, facecolor="white"); plt.close(fig)


HARDWARE = [["Item", "Qty", "Where"],
            ["Layout G parts, not changed", "", "Pusher base G, motor bracket, keeper frame, pinion, sensor mast, setting gauge, optional cover: print from ../pusher_test_g (plate 1, the setting gauge, the sensor mast, plate 4)"],
            ["Not used in layout GK", "", "Layout G sled and the layout A ramp stand"],
            ["Wood screws, pan or round head, about 3.5 x 16", "4", "Ramp stand to the board through the four slotted ears. A notch on each ear marks the nominal screw place"],
            ["Lever microswitch, M2.5x12 and nut", "1 + 2 + 2", "Ramp end switch on the taller plate of the new stand. Same switch as layout G"],
            ["Motor, drive screws, other switches, board", "", "As the layout G hardware list"],
            ["Real 355 mL can and the flat car", "1 + 1", "For the kerb gap setting and the clearance passes"]]


def parts_sheet():
    W, H = 17.0, 11.0
    fig = plt.figure(figsize=(W, H))
    fig.text(0.4 / W, 1 - 0.45 / H, "Train pusher, layout GK: print plates, new and changed parts only", fontsize=19, weight="bold")
    fig.text(0.4 / W, 1 - 0.78 / H, "File: %s. PLA, 0.4 nozzle, 0.24 layer, 2 walls, 10 %% infill, no supports. Weights and times are Bambu Studio slice figures (est.), X1 Carbon presets.  %s" % (k.OUT, NV), fontsize=10, color=GREY)
    pw = 4.9
    for pi, objs in enumerate(k.layout_spec()):
        s = next((q for q in SL if q["plate"] == pi + 1), None); x0 = 0.45 + pi * (pw + 0.35)
        ax = fig.add_axes([x0 / W, (H - 1.6 - pw) / H, pw / W, pw / H]); ax.set_xlim(0, 256); ax.set_ylim(0, 256); ax.set_aspect("equal")
        ax.set_xticks([]); ax.set_yticks([]); ax.set_facecolor("#f5f7f9"); ax.add_patch(Rectangle((0, 0), 18, 28, fc="#e8d5d5", ec="none"))
        for name, key, a, c in objs:
            m = k.print_pose(key, k.PARTS[key]); b = m.bounding_box(); cx, cy = (b[0] + b[3]) / 2, (b[1] + b[4]) / 2
            fill(ax, [np.array(p) for p in m.project().to_polygons()], "#9db7d6", INK, 0.6, 2, dx=c[0] - cx, dy=c[1] - cy)
            ax.text(c[0], c[1] - (b[4] - b[1]) / 2 - 9, name, fontsize=8.5, ha="center", va="center", bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.9), zorder=5)
        fig.text(x0 / W, (H - 1.18) / H, "Plate %d: %s" % (pi + 1, k.PLATE_NAMES[pi]), fontsize=11, weight="bold")
        fig.text(x0 / W, (H - 1.43) / H, ("%.0f g, %s" % (sum(s["grams"]), hm(s["minutes"]))) if s else "not sliced", fontsize=10.5, color=BLUE)
    xr = 0.45 + 2 * (pw + 0.35) + 0.1; yr = H - 1.2
    rows = [["Print", "Weight (est.)", "Time (est.)"]] + [["Plate %d" % q["plate"], "%.0f g" % sum(q["grams"]), hm(q["minutes"])] for q in SL]
    if SL: rows += [["Both plates", "%.0f g" % sum(sum(q["grams"]) for q in SL), hm(sum(q["minutes"] for q in SL))], ["Layout G plates 2 and 3, which these replace", "70 g", hm(119)]]
    yb = table(fig, xr, yr, [2.9, 1.3, 1.5], rows, fs=9.3)
    yb = para(fig, xr, yb - 0.15, W - xr - 0.4, "Supports: none used by the slicer. Slicer warnings: %s. The feeler steps are drawn 0.5, 1.0 and 1.5 thick; at a 0.2 first layer and 0.24 layers they print about 0.44, 0.92 and 1.40 (est.). Measure them with calipers and write the sizes on the steps."
              % ("none" if not any(q["warnings"] for q in SL) else "; ".join(w for q in SL for w in q["warnings"])), fs=9.3)
    y0 = H - 1.6 - pw - 0.4
    prow = [["Part", "Size as printed", "Printed", "Against layout G"]]
    for p in CHK["parts"]: prow.append([p["name"], "%.0f x %.0f x %.1f" % tuple(p["size"]), k.HOW[p["part"]], p["status"]])
    yp = table(fig, 0.45, y0, [2.0, 1.3, 2.6, 2.9], prow, fs=9.2)
    yh = table(fig, 9.5, y0, [2.2, 0.8, 4.1], HARDWARE, fs=9.0)
    print("parts: tables end at %.2f, %.2f and %.2f in" % (yb, yp, yh))
    fig.savefig(os.path.join(HERE, "train_pusher_gk_parts.png"), dpi=110, facecolor="white"); plt.close(fig)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("all", "concept"): concept()
    if what in ("all", "parts"): parts_sheet()
