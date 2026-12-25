"""Sheets, 3D views and animation for the train lifter, layout P3.

py draw_train_lifter_p3.py all        every sheet and the GIF
py draw_train_lifter_p3.py concept | parts | compare | view3d | anim
Everything is drawn to scale from the solids of make_train_lifter_p3.py.
"""
import sys, os, json, math, io, contextlib
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch, Circle, Rectangle, FancyArrowPatch
from PIL import Image
with contextlib.redirect_stdout(io.StringIO()):
    import make_train_lifter_p3 as P
import lifter_model_p3 as M
A, G = P.A, P.G

INK, GREY, BLUE, RED, GREEN, NEW = "#1c1c1c", "#8a8a8a", "#1f4fa8", "#c0392b", "#2e7d32", "#8e24aa"
C_BASE, C_RAMP, C_R, C_C, C_CAR, C_TRACK, C_MOTOR, C_CAN, C_SW, C_STEEL, C_PLY, C_CH, C_BAY, C_PCB = "#cfd3d8", "#e3d3b0", "#4f8fd6", "#f0a23c", "#55705a", "#7a5a3a", "#5d6166", "#d9dde2", "#222222", "#9aa3ad", "#d8c39a", "#e4e7ea", "#c9d7c4", "#2e7d32"
NV = "NOT VERIFIED: model only"
XZ = [[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0]]
YZ = [[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 0]]
N = json.load(open(os.path.join(HERE, "check_result_p3.json")))
NUM, CHK, PARTS = N["numbers"], N["checks"], N["parts"]
SL = json.load(open(os.path.join(HERE, "slice_result_p3.json"))) if os.path.exists(os.path.join(HERE, "slice_result_p3.json")) else []
PD, P2D = os.path.join(os.path.dirname(HERE), "pusher_test_p"), os.path.join(os.path.dirname(HERE), "pusher_test_p2")
NP = json.load(open(os.path.join(PD, "check_result_p.json"))); SLP = json.load(open(os.path.join(PD, "slice_result_p.json")))
N2 = json.load(open(os.path.join(P2D, "check_result_p2.json"))); SL2 = json.load(open(os.path.join(P2D, "slice_result_p2.json")))
hm = lambda mn: "%d h %02d min" % (mn // 60, mn % 60)
UNIT = [s for s in SL if not s["optional"]]


def sil(m, view="end"):
    return [np.array(p) for p in (m.transform(XZ) if view == "end" else (m.transform(YZ) if view == "room" else m)).project().to_polygons()]


def sec(m, y):
    return [np.array(p) for p in m.transform(XZ).slice(-y).to_polygons()]


def secx(m, x):
    return [np.array(p) for p in m.transform(YZ).slice(x).to_polygons()]


def fill(ax, polys, fc, ec=INK, lw=0.6, z=2, alpha=1.0, ls="-", dx=0.0, dy=0.0):
    V, Cc = [], []
    for q in polys:
        q = q + np.array([dx, dy]); V += [*q, q[0]]; Cc += [Path.MOVETO] + [Path.LINETO] * (len(q) - 1) + [Path.CLOSEPOLY]
    if V: ax.add_patch(PathPatch(Path(V, Cc), fc=fc, ec=ec, lw=lw, zorder=z, alpha=alpha, ls=ls))


def setup(ax, xl, yl, title=None, fs=10):
    ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_color("#bbbbbb")
    if title: ax.set_title(title, fontsize=fs, color=INK, loc="left", pad=4)


def table(ax, rows, colw, fs=8.6, head=True, rowh=None, x0=0.0, y0=1.0, bold_first=False):
    ax.axis("off"); rowh = rowh or 0.06; y = y0
    for i, r in enumerate(rows):
        nl = max(str(c).count("\n") + 1 for c in r); h = rowh * (0.45 + 0.55 * nl) if nl > 1 else rowh
        x = x0
        for j, c in enumerate(r):
            ax.add_patch(Rectangle((x, y - h), colw[j], h, fc="#e9edf2" if (head and i == 0) else "white", ec="#9aa0a6", lw=0.5, transform=ax.transAxes, clip_on=False))
            ax.text(x + 0.005, y - h / 2, str(c), fontsize=fs, color=INK, va="center", ha="left", transform=ax.transAxes, weight="bold" if (head and i == 0) or (bold_first and j == 0) else "normal", linespacing=1.15)
            x += colw[j]
        y -= h
    return y


def note(ax, text, xy, xytext, fs=8.0, color=INK):
    ax.annotate(text, xy=xy, xytext=xytext, fontsize=fs, color=color, ha="left", va="center", zorder=40, arrowprops=dict(arrowstyle="-", color=color, lw=0.7, shrinkA=1, shrinkB=1), bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.92))


def stamp(fig):
    fig.text(0.995, 0.992, NV, fontsize=10, color=RED, ha="right", va="top", weight="bold")


# ---------------- scene ----------------
SWALL = P.union(list(P.SWITCHES.values()))
ST = dict(track=A.TRACK, room_stand=P.ROOM_STAND, wall_stand=P.WALL_STAND, bench=P.BENCH_RAMP, tower=P.TOWER, bay=P.BAY, ties=P.TIES, motor=P.MOTOR, rods=P.RODS, collars=P.COLLARS, rollers=P.ROLLERS, sw=SWALL, pinion=P.PINION)
SIL = {v: {k: sil(m, v) for k, m in ST.items()} for v in ("end", "plan")}
MOV = {v: dict(room=sil(P.ROOM_PLATE, v), wall=sil(P.WALL_PLATE, v), cr=sil(P.CARR_R, v), cw=sil(P.CARR_W, v), pr=sil(P.pins(1), v), pw=sil(P.pins(-1), v), car=sil(A.CAR + A.STRIPS, v)) for v in ("end", "plan")}
SEC = dict(room=sec(P.ROOM_PLATE, 10.0), wall=sec(P.WALL_PLATE, 10.0), wstand=sec(P.WALL_STAND, 64.0), bench=sec(P.BENCH_RAMP, A.PLATE_Y), stand=sec(P.ROOM_STAND, 34.0), tower=sec(P.TOWER, 50.0), bay=sec(P.BAY_S, -40.0),
           cr=sec(P.CARR_R, 16.0), cw=sec(P.CARR_W, -14.0))
XP_ = P.BAY_X[0] + P.PAN_T
SH = NUM["shell"]


def bay_inside(ax, z=12, both=True):
    """Boards, fan and terminal strip in the end view."""
    for k, b in enumerate(P.PCB_POS):
        ax.add_patch(Rectangle((P.PCB_X0, b["z0"]), P.PCB_W, P.PCB_T + P.PCB_UP, fc="none", ec=C_PCB, lw=0.6, ls=(0, (3, 2)), zorder=z))
        ax.add_patch(Rectangle((P.PCB_X0, b["z0"]), P.PCB_W, P.PCB_T, fc=C_PCB, ec=INK, lw=0.4, zorder=z + 1))
    ax.add_patch(Rectangle((XP_, P.FAN_Z - P.FAN / 2), P.FAN_T, P.FAN, fc="#30343a", ec=INK, lw=0.4, zorder=z + 1))


def end_view(ax, travel, can=None, car=True, lw=0.6, outline=True, bench=True, context=False, bay=True):
    ax.add_patch(Rectangle((-300, P.ZU), 620, P.T_PLY, fc=C_PLY, ec=INK, lw=0.5, zorder=1))
    fill(ax, SIL["end"]["track"], C_TRACK, lw=0.4, z=3)
    if bench: fill(ax, SIL["end"]["bench"], C_RAMP, lw=lw * 0.6, z=3, alpha=0.35); fill(ax, SEC["bench"], C_RAMP, lw=lw, z=4)
    fill(ax, SIL["end"]["wall_stand"], C_RAMP, lw=lw * 0.6, z=3, alpha=0.40); fill(ax, SEC["wstand"], C_RAMP, lw=lw, z=4)
    fill(ax, SIL["end"]["room_stand"], C_BASE, lw=lw * 0.6, z=3, alpha=0.45); fill(ax, SEC["stand"], C_BASE, lw=lw, z=4)
    fill(ax, SIL["end"]["tower"], C_CH, lw=lw * 0.6, z=2, alpha=0.55); fill(ax, SEC["tower"], C_CH, lw=lw, z=5)
    if bay: fill(ax, SIL["end"]["bay"], C_BAY, lw=lw * 0.6, z=2, alpha=0.35); fill(ax, SEC["bay"], C_BAY, lw=lw, z=5); bay_inside(ax)
    fill(ax, SIL["end"]["motor"], C_MOTOR, lw=lw * 0.7, z=6)
    fill(ax, SIL["end"]["rods"], C_STEEL, lw=lw * 0.5, z=7, alpha=0.95); fill(ax, SIL["end"]["collars"], "#3a3f45", lw=0.3, z=9)
    fill(ax, MOV["end"]["cr"], C_R, lw=lw * 0.6, z=6, alpha=0.30, dx=-travel); fill(ax, MOV["end"]["cw"], C_C, lw=lw * 0.6, z=6, alpha=0.28, dx=travel)
    fill(ax, SEC["cr"], C_R, lw=lw * 0.7, z=8, alpha=0.9, dx=-travel); fill(ax, SEC["cw"], C_C, lw=lw * 0.7, z=8, alpha=0.9, dx=travel)
    fill(ax, SIL["end"]["pinion"], "#30343a", lw=0.3, z=9)
    fill(ax, MOV["end"]["pr"], C_STEEL, lw=lw * 0.8, z=10, dx=-travel); fill(ax, MOV["end"]["pw"], C_STEEL, lw=lw * 0.8, z=10, dx=travel)
    if car: fill(ax, MOV["end"]["car"], C_CAR, lw=lw, z=9)
    fill(ax, MOV["end"]["room"], C_R, lw=lw * 0.6, z=10, alpha=0.35, dx=-travel); fill(ax, SEC["room"], C_R, lw=lw, z=11, dx=-travel)
    fill(ax, MOV["end"]["wall"], C_C, lw=lw * 0.6, z=10, alpha=0.35, dx=travel); fill(ax, SEC["wall"], C_C, lw=lw, z=11, dx=travel)
    if can is not None:
        ax.add_patch(Circle(can, A.CAN_R, fc=C_CAN, ec=INK, lw=0.9, zorder=12, alpha=0.93)); ax.add_patch(Circle(can, 1.0, fc=RED, ec="none", zorder=13))
    if outline: ax.add_patch(Rectangle((-A.OUT_W / 2, 0), A.OUT_W, A.OUT_H, fc="none", ec=RED, lw=0.9, ls=(0, (5, 3)), zorder=14))
    if context:
        ax.plot([SH["x"][0], SH["x"][0], SH["x"][1], SH["x"][1]], [100, SH["z_top"], SH["z_top"], P.TABLE], color=GREEN, lw=1.0, ls=(0, (6, 3)), zorder=15)


def plan_view(ax, travel, can=None, car_y=0.0, car=True, lw=0.5, beams=True, bench=True, context=False):
    fill(ax, SIL["plan"]["track"], C_TRACK, lw=lw * 0.6, z=1)
    if bench: fill(ax, SIL["plan"]["bench"], C_RAMP, lw=lw * 0.7, z=3, alpha=0.6)
    fill(ax, SIL["plan"]["wall_stand"], C_RAMP, lw=lw * 0.7, z=3); fill(ax, SIL["plan"]["room_stand"], C_BASE, lw=lw * 0.7, z=3); fill(ax, SIL["plan"]["sw"], C_SW, lw=0.3, z=7)
    fill(ax, SIL["plan"]["tower"], C_CH, lw=lw * 0.7, z=4, alpha=0.85); fill(ax, SIL["plan"]["bay"], C_BAY, lw=lw * 0.7, z=4, alpha=0.9)
    for b in P.PCB_POS: ax.add_patch(Rectangle((P.PCB_X0, b["y0"]), P.PCB_W, P.PCB_L, fc=C_PCB, ec=INK, lw=0.4, zorder=6, alpha=0.75))
    if car: fill(ax, MOV["plan"]["car"], C_CAR, lw=lw, z=5, dy=car_y)
    fill(ax, MOV["plan"]["room"], C_R, lw=lw, z=8, dx=-travel, alpha=0.9); fill(ax, MOV["plan"]["wall"], C_C, lw=lw, z=8, dx=travel, alpha=0.9)
    if can is not None: ax.add_patch(Rectangle((can[0] - A.CAN_R, can[1] - A.CAN_L / 2), 2 * A.CAN_R, A.CAN_L, fc=C_CAN, ec=INK, lw=0.8, zorder=10, alpha=0.9))
    fill(ax, MOV["plan"]["cr"], C_R, lw=lw, z=11, dx=-travel, alpha=0.55); fill(ax, MOV["plan"]["cw"], C_C, lw=lw, z=11, dx=travel, alpha=0.55)
    fill(ax, SIL["plan"]["rods"], C_STEEL, lw=lw * 0.6, z=12, alpha=0.9); fill(ax, SIL["plan"]["ties"], "#b8bcc2", lw=lw * 0.6, z=12, alpha=0.9); fill(ax, SIL["plan"]["collars"], "#3a3f45", lw=0.3, z=13)
    fill(ax, SIL["plan"]["pinion"], "#30343a", lw=0.3, z=13); fill(ax, SIL["plan"]["rollers"], C_STEEL, lw=lw, z=13)
    fill(ax, MOV["plan"]["pr"], "#3a3f45", lw=lw, z=13, dx=-travel); fill(ax, MOV["plan"]["pw"], "#3a3f45", lw=lw, z=13, dx=travel)
    for s in (-1, 1): ax.plot([s * A.OUT_W / 2] * 2, [-400, 400], color=RED, lw=0.8, ls=(0, (5, 3)), zorder=14)
    if beams:
        ax.plot([P.BEAM_A[0], P.BEAM_B[0]], [P.BEAM_A[1], P.BEAM_B[1]], color=NEW, lw=1.0, ls=(0, (2, 2)), zorder=15)
        if bench: ax.plot([P.REST_X] * 2, [-76, 76], color=NEW, lw=1.0, ls=(0, (2, 2)), zorder=15)
    if context:
        ax.add_patch(Rectangle((-170, -69.5), 170 - 60.9, 139, fc="none", ec=BLUE, lw=0.9, ls=(0, (4, 2)), zorder=16))
        for s in (-1, 1): ax.add_patch(Rectangle((-112.8, min(s * 79, s * 120)), 30, 41, fc="none", ec=BLUE, lw=0.9, ls=(0, (4, 2)), zorder=16))
        ax.add_patch(Rectangle((SH["x"][0], SH["y"][0]), SH["x"][1] - SH["x"][0], SH["y"][1] - SH["y"][0], fc="none", ec=GREEN, lw=1.0, ls=(0, (6, 3)), zorder=16))


def can_at_travel(t):
    return (0.0, P.CZ) if t < M.T_TOUCH else tuple(M.two_edge(*M.edges(t)))


def arrow(ax, pts, color=BLUE, lw=1.6, z=30):
    pts = np.array(pts, float)
    ax.plot(pts[:-1, 0], pts[:-1, 1], color=color, lw=lw, zorder=z, solid_capstyle="round")
    ax.add_patch(FancyArrowPatch(tuple(pts[-2]), tuple(pts[-1]), arrowstyle="-|>", mutation_scale=11, color=color, lw=lw, zorder=z, shrinkA=0, shrinkB=0))


# ---------------- sheet 1: concept ----------------
def concept():
    fig = plt.figure(figsize=(17, 12.8), dpi=110); stamp(fig)
    fig.text(0.012, 0.992, "Train lifter, layout P3: everything above the board. Two plates hung from two carriages on two steel rods over the track", fontsize=14.5, color=INK, va="top", weight="bold")
    fig.text(0.012, 0.972, "Purple notes mark what changed from layout P2. Section across the track; parts beyond are drawn pale. Blue dashes: gondola and signal bridge legs when installed. Green dashes: inside of the scenery shell.", fontsize=9.2, color=NEW, va="top")
    tro = NUM["roll_over_travel"]; st = NUM["stiffness"]; hh = NUM["height_above_rail"]
    ax = fig.add_axes([0.012, 0.615, 0.60, 0.335]); setup(ax, (-128, 214), (-14, 138), "1. HOME, section across the track. Bench ramp shown; the gondola stands there when installed", fs=9.8)
    end_view(ax, 0.0, can_at_travel(0.0), context=True)
    note(ax, "train outline 45 x 80 (est.)", (22.5, 40), (26, 8), color=RED)
    note(ax, "two 8 mm steel rods over the track,\n%.0f above the rail" % P.ZROD, (-20, P.ZROD), (-120, 131), color=NEW)
    note(ax, "wall carriage: ball\nbushings, long rack", (-40, 105), (-50, 131), color=NEW, fs=7.6)
    note(ax, "room carriage,\nshort rack", (45, 112), (18, 131), color=NEW, fs=7.6)
    note(ax, "8 mm steel pin, two per plate,\ndropped in from above", (-P.PIN_X, 60), (-124, 100), color=NEW, fs=7.6)
    note(ax, "one pinion, two racks,\n625 bearing behind each", (P.XP, 100), (66, 131), color=NEW, fs=7.6)
    note(ax, "motor under the deck,\nshaft up", (P.XP + 10, 50), (98, 14), color=NEW, fs=7.6)
    note(ax, "room tower", (124, 70), (104, 40), color=NEW, fs=7.6)
    note(ax, "electronics bay: two boards on\ntwo shelves, fan low in the panel", (165, 100), (126, 131), color=NEW, fs=7.6)
    note(ax, "nothing under the plywood,\nno slot", (40, P.ZU + 6), (10, -9), color=NEW, fs=7.6)
    note(ax, "wall post and\nrod block", (-68, 70), (-124, 78), color=NEW, fs=7.6)
    note(ax, "steel collar on each rod:\nCLOSED hard stop", (20, P.ZROD), (-18, 78), color=NEW, fs=7.6)
    note(ax, "shell", (SH["x"][1], 60), (196, 50), color=GREEN, fs=7.6)
    views = [(M.T_TOUCH, "2. Travel %.1f: both edges touch the can" % M.T_TOUCH), (20.0, "3. Travel 20: can lifted %.1f" % (M.two_edge(*M.edges(20.0))[1] - P.CZ)), (tro, "4. Travel %.1f: can rolls over the wall edge" % tro)]
    for i, (t, title) in enumerate(views):
        ax = fig.add_axes([0.012 + i * 0.2015, 0.375, 0.197, 0.205]); setup(ax, (-120, 112), (-12, 136), title, fs=9.0)
        end_view(ax, t, can_at_travel(t), bay=False)
        if i == 1: note(ax, "%.1f under the racks" % NUM["overhead_can_gap"], (0, 90), (-118, 128), color=NEW, fs=7.4)
        if i == 2: note(ax, "housing on the collar\n1.5 past CLOSED", (20, P.ZROD), (-118, 126), color=NEW, fs=7.4)
    # plan
    ax = fig.add_axes([0.622, 0.505, 0.368, 0.445]); setup(ax, (-135, 215), (-175, 175), "Plan at HOME, installed: gondola and signal bridge legs in blue", fs=9.6)
    plan_view(ax, 0.0, (0.0, 0.0), bench=False, context=True)
    note(ax, "light beam 1", (20, -50), (40, -150), color=INK, fs=7.6)
    note(ax, "HOME and IN switches\non each plate", (62, 96), (20, 160), color=INK, fs=7.6)
    note(ax, "rods and tie bars\n(wire route)", (0, 104), (-130, 160), color=NEW, fs=7.6)
    note(ax, "gondola at its top stop:\n%.1f to the land" % NUM["installed"]["land_to_platform"], (-90, 0), (-132, -150), color=BLUE, fs=7.6)
    note(ax, "bridge leg: %.1f clear" % NUM["installed"]["gaps"]["bridge_legs"], (-90, 100), (-132, 135), color=BLUE, fs=7.6)
    note(ax, "boards 1 and 2", (160, 0), (120, -150), color=NEW, fs=7.6)
    note(ax, "shell inside %.0f x %.0f x %.0f" % tuple(NUM["overall"]["shell_inside"]), (SH["x"][1], -100), (60, -168), color=GREEN, fs=7.6)
    # bay elevation from the room side
    ax = fig.add_axes([0.622, 0.225, 0.368, 0.245]); setup(ax, (-118, 118), (-16, 130), "Electronics bay, elevation with the shell off: boards, fan and the hidden air path", fs=9.6)
    fill(ax, sil(P.BAY, "room"), C_BAY, lw=0.4, z=2, alpha=0.45); fill(ax, secx(P.BAY_S, P.BAY_X[0] + 30.0), "#8fae88", lw=0.6, z=4)
    for b in P.PCB_POS:
        ax.add_patch(Rectangle((b["y0"], b["z0"]), P.PCB_L, P.PCB_T + P.PCB_UP, fc="none", ec=C_PCB, lw=0.7, ls=(0, (3, 2)), zorder=6)); ax.add_patch(Rectangle((b["y0"], b["z0"]), P.PCB_L, P.PCB_T, fc=C_PCB, ec=INK, lw=0.4, zorder=7))
        ax.text(b["y0"] + (28 if b["usb"] > 0 else 18), b["z0"] + 16, b["name"].replace(" (spare place)", " (spare)"), fontsize=7.0, color=C_PCB, ha="center", va="center", zorder=8)
        ue = b["y0"] + P.PCB_L if b["usb"] > 0 else b["y0"]
        ax.add_patch(Rectangle((min(ue, ue + b["usb"] * P.USB_PLUG[1]), b["z0"]), P.USB_PLUG[1], P.USB_PLUG[2], fc="#f3e7a1", ec=INK, lw=0.4, zorder=7)); ax.text(ue + b["usb"] * P.USB_PLUG[1] / 2, b["z0"] + 5, "USB", fontsize=6.4, ha="center", va="center", zorder=8)
    for k, fy in enumerate(P.FAN_YS):
        ax.add_patch(Rectangle((fy - 20, P.FAN_Z - 20), 40, 40, fc="#30343a" if k == 0 else "none", ec=INK, lw=0.6, ls="-" if k == 0 else (0, (3, 2)), zorder=6, alpha=0.85)); ax.add_patch(Circle((fy, P.FAN_Z), P.FAN_R, fc="white" if k == 0 else "none", ec=INK, lw=0.5, zorder=7, alpha=0.8))
        ax.text(fy, P.FAN_Z, "fan" if k == 0 else "fan 2\nplace", fontsize=7, ha="center", va="center", zorder=8)
    ax.add_patch(Rectangle((P.TERM[2], P.TABLE + P.BAR), P.TERM[3] - P.TERM[2], 16, fc="#d9c7a0", ec=INK, lw=0.4, zorder=6)); ax.text((P.TERM[2] + P.TERM[3]) / 2, P.TABLE + P.BAR + 8, "terminal strip 80 x 30", fontsize=6.8, ha="center", va="center", zorder=8)
    ax.add_patch(Rectangle((P.OUT_Y[0], P.OUT_Z[0]), P.OUT_Y[1] - P.OUT_Y[0], P.OUT_Z[1] - P.OUT_Z[0], fc="none", ec=BLUE, lw=1.0, ls=(0, (4, 2)), zorder=5))
    arrow(ax, [(22, 30), (78, 36), (80, 60), (60, 70)]); arrow(ax, [(55, 72), (-75, 72), (-80, 95), (-60, 104)]); arrow(ax, [(-55, 104), (20, 104), (46, 99)])
    ax.text(P.OUT_Y[1] + 2, 122, "out through the panel (dashed),\nover the tower deck", fontsize=6.6, color=BLUE, ha="right", va="center", zorder=9)
    ax.text(-116, -7, "Air in: through the fan from the tower, drawn from under the shell on the wall side. No vent in the room face or the top.", fontsize=6.6, color=BLUE, va="top", zorder=9)
    # numbers
    ax = fig.add_axes([0.012, 0.012, 0.60, 0.335])
    a = NUM["arrangements"]; sf = NUM["stall_full_current"]; ml = NUM["margin_lift"]; by = NUM["bay"]; inst = NUM["installed"]; s2 = N2["numbers"]
    rows = [["Item", "Layout P3 (model)", "Layout P2 (model)"],
            ["Where the drive is", "Above the board: rods %.0f, carriages %.0f above the rail" % (P.ZROD, hh["room_carriage"]), "Under the board, %.0f deep, four slots in the plywood" % s2["under_board_depth"]],
            ["Wall plate give under load", "%.4f mm per N at HOME; %.2f at a full current stall" % (st["total"], st["stall_lag_with_tower"]), "%.4f mm per N; %.2f at a full current stall" % (s2["stiffness"]["total"], s2["arrangements"]["a"]["wall_lag_jam_full"])],
            ["Plates in step", "one pinion, two racks; %.2f backlash and bushing play" % a["p3"]["sync_error"], "one pinion, two racks; %.2f backlash" % s2["arrangements"]["a"]["sync_error"]],
            ["Stall at full current (%.0f N), weakest printed part" % sf["force_N"], "tooth, margin %.1f; steel pins %.0f, rods %.1f" % (sf["margins"]["tooth"], sf["margins"]["steel_pin"], sf["margins"]["rod"]), "tooth, margin %.1f; steel pins %.1f" % (s2["stall_full_current"]["margins"]["tooth"], s2["stall_full_current"]["margins"]["steel_pin"])],
            ["Force margin, friction 0.1 / 0.3 / 0.5", "%.1f / %.1f / %.1f at the %.0f N lift setting" % (ml["0.1"], ml["0.3"], ml["0.5"], P.JAM_LIFT), "%.1f / %.1f / %.1f" % (s2["margin_lift"]["0.1"], s2["margin_lift"]["0.3"], s2["margin_lift"]["0.5"])],
            ["Can under the overhead parts", "%.1f at the nearest; %.1f with %.1f of tolerance" % (NUM["overhead_can_gap"], NUM["overhead_can_gap"] - 1.5, 1.5), "nothing over the track"],
            ["Switches, beams, interlock, two currents", "kept: 6 switches, 2 beams, TRAIN CLEAR loop, 12 N then 48 N", "6 switches, 2 beams, loop, 12 N then 48 N"],
            ["Fences", "open length %.0f (bench) / %.0f (installed) behind the cheeks" % (NUM["fence_open_length"]["bench"], NUM["fence_open_length"]["installed"]), "no open length"],
            ["Installed %.0f from the wall" % inst["track_from_wall"], "gondola %.1f, bridge legs %.1f, signal heads %.0f clear" % (inst["gaps"]["gondola"], inst["gaps"]["bridge_legs"], inst["gaps"]["signal_heads"]), "plate rear would meet the gondola (found in this work)"],
            ["Electronics", "bay for 2 boards, fan and a second fan place, %d M3 grid holes" % by["grid_points"], "no board mount"],
            ["Overall size above the board", "%.0f x %.0f x %.0f high" % tuple(NUM["overall"]["size"]), "plates 45, beam posts 62 above the rail"],
            ["Model checks passed", "%d of %d" % (sum(c["ok"] for c in CHK), len(CHK)), "%d of %d" % (sum(c["ok"] for c in N2["checks"]), len(N2["checks"]))]]
    table(ax, rows, [0.27, 0.42, 0.31], fs=7.5, rowh=0.074)
    ax = fig.add_axes([0.622, 0.012, 0.368, 0.19]); ax.axis("off")
    txt = ("How it works: the train stops with the car between the plates. One motor in the room\ntower turns one pinion between two racks. Each rack is part of a carriage that runs on\n"
           "the two steel rods over the track, and each carriage holds its plate on two steel pins.\nThe plates close under the can from both sides; the room edge is 3 higher, so the can\n"
           "rolls over the wall edge onto the land and into the gondola. The plates rest on\ntheir stands; the pins only push them.\n"
           "What remains (README): the model is not a test. Bushing and tooth stiffness, motor\ntorque, flange height and the train outline are estimates. A hand between the plates\nis limited to %.0f N up to travel 8.5 and %.0f N in the lift; it is not guarded." % (P.JAM_APPROACH, P.JAM_LIFT))
    ax.text(0.0, 1.0, txt, fontsize=7.9, color=INK, va="top", linespacing=1.32)
    fig.savefig(os.path.join(HERE, "train_lifter_p3_concept.png")); plt.close(fig)


# ---------------- sheet 2: parts ----------------
HARDWARE = [("Steel rod 8 dia x 200, hardened and ground (linear shaft)", "2"), ("Linear ball bushing LM8LUU (8 x 15 x 45)", "4"),
            ("Steel dowel pin 8 dia x 90, hardened (or 90 cut from 8 mm linear shaft, ends chamfered)", "4"), ("Steel set screw collar, 8 bore, 8 wide, about 16 outside: CLOSED hard stops on the rods", "2"),
            ("Ball bearing 625ZZ (5 x 16 x 5) with M5x25 screw and M5 washer", "2 + 2 + 2"), ("Steel set screw collar, 5 bore x 10 dia x 6, with its M3 screw changed for M3x8: pinion hub", "1"),
            ("M3 brass heat-set insert and M3x6 cup point set screw: pins in lugs (8), pins in carriage bosses (8)", "16 + 16"), ("M3x10 set screw, flat or nylon tip: hold-down fingers", "4"),
            ("M3x8 pan head, self tapping: rod locks (4), tie bars (4), control boards (8)", "16"), ("M3x12 pan head, self tapping: bay to tower (2), fan (4)", "6"),
            ("M3x8 to the motor (4); NEMA 17 on hand, 5 mm D shaft", "4 + 1"), ("Lever microswitch KW11 / SS-5GL size, M2x10 self tapping", "6 + 12"),
            ("IR break-beam pair, 3 mm, 5 V, open collector output (Adafruit 2167 type); beam 2 goes on the gondola when installed", "2"),
            ("Fan 40 x 40 x 10, 5 V (a second one is optional)", "1"), ("Screw terminal strip, up to 80 x 30 (optional)", "1"),
            ("Wood screws 3.5 x 16: tower 4, room stand 4, wall stand 4, bay 3, bench ramp 4", str(NUM["wood_screws"]["count"])), ("Plywood board about 480 x 300, no cut, with a length of track, for the bench", "1"),
            ("Rev H control board with ESP32-S3-Zero and TMC2209; JP3 changed for IN5 (the bay holds two)", "1")]


def parts_sheet():
    import manifold3d
    fig = plt.figure(figsize=(17, 11.6), dpi=110); stamp(fig)
    fig.text(0.012, 0.99, "Train lifter, layout P3: print plates, parts and bought parts", fontsize=15, color=INK, va="top", weight="bold")
    lay = P.layout(); cols = ["#cfd3d8", "#f0a23c", "#4f8fd6", "#e3d3b0", "#9ccf9f"]; n = len(lay)
    for i, row in enumerate(lay):
        ax = fig.add_axes([0.010 + i * (0.98 / n), 0.745, 0.98 / n - 0.006, 0.20]); s = SL[i] if i < len(SL) else None
        setup(ax, (0, 256), (0, 256), "Plate %d%s" % (i + 1, ("  %.0f g, %s" % (sum(s["grams"]), hm(s["minutes"]))) if s else ""), fs=8.6)
        ax.add_patch(Rectangle((0, 0), 18, 28, fc="#f1f1f1", ec="#bbbbbb", lw=0.5))
        for j, (name, t, (cx, cy)) in enumerate(row):
            m = P.Manifold(mesh=manifold3d.Mesh(vert_properties=np.array(t.vertices, np.float32), tri_verts=np.array(t.faces, np.uint32)))
            b = m.bounding_box(); q = [np.array(p) for p in m.project().to_polygons()]
            fill(ax, q, cols[j % len(cols)], lw=0.4, dx=cx - (b[0] + b[3]) / 2, dy=cy - (b[1] + b[4]) / 2)
            ax.text(cx, cy, str(j + 1), fontsize=9, ha="center", va="center", weight="bold", zorder=20, bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.8))
        import textwrap
        ax.text(128, -8, "\n".join(textwrap.fill("%d %s" % (j + 1, r[0]), 42) for j, r in enumerate(row)), fontsize=6.0, va="top", ha="center", color=INK, linespacing=1.25)
    fig.text(0.012, 0.652, "PLA, 0.4 nozzle, 0.24 layer, 4 walls, 30 % infill, no supports. Bambu Studio slice figures. The grey corner is the area the printer keeps free.", fontsize=9, color=INK)
    ax = fig.add_axes([0.012, 0.012, 0.47, 0.63])
    rows = [["Part", "Printed", "Size", "Solid cm3"]] + [[p["name"][:60], p["how"], "%.0f x %.0f x %.0f" % tuple(p["size"]), "%.1f" % p["cm3"]] for p in PARTS]
    y = table(ax, rows, [0.50, 0.26, 0.15, 0.09], fs=7.0, rowh=0.037)
    tot_g = sum(sum(s["grams"]) for s in UNIT); tot_m = sum(s["minutes"] for s in UNIT)
    rows = [["Plate", "Weight", "Time"]] + [["%d %s" % (s["plate"], s["name"]), "%.0f g" % sum(s["grams"]), hm(s["minutes"])] for s in SL] + [["1 to %d (the unit)" % len(UNIT), "%.0f g" % tot_g, hm(tot_m)]]
    table(ax, rows, [0.66, 0.14, 0.20], fs=7.0, rowh=0.035, y0=y - 0.02)
    ax = fig.add_axes([0.495, 0.012, 0.495, 0.63])
    table(ax, [["Bought part", "Qty", "Price"]] + [[h[0], h[1], "unknown"] for h in HARDWARE], [0.80, 0.10, 0.10], fs=7.0, rowh=0.045)
    fig.savefig(os.path.join(HERE, "train_lifter_p3_parts.png")); plt.close(fig)


# ---------------- sheet 3: P, P2, P3 ----------------
def compare():
    n = NUM; p = NP["numbers"]; q = N2["numbers"]; a = n["arrangements"]; st = n["stiffness"]; ml = n["margin_lift"]; sf = n["stall_full_current"]; by = n["bay"]
    pg, pm = sum(sum(s["grams"]) for s in SLP[:4]), sum(s["minutes"] for s in SLP[:4]); g2, m2 = sum(sum(s["grams"]) for s in SL2[:4]), sum(s["minutes"] for s in SL2[:4])
    g3, m3 = sum(sum(s["grams"]) for s in UNIT), sum(s["minutes"] for s in UNIT)
    npass = lambda c: "%d of %d" % (sum(x["ok"] for x in c), len(c))
    rows = [["Item", "Layout P", "Layout P2", "Layout P3"],
            ["Where the drive is", "Above the board, room side;\nprinted arch arms over the track", "Under the board; four slots\nin the plywood", "Above the board: two steel rods over the\ntrack, motor in the room tower"],
            ["Under the plywood", "Nothing. No cut", "%.0f deep with the motor; four slots" % q["under_board_depth"], "Nothing. No cut"],
            ["Drive to the wall plate", "2 printed arch arms and a yoke", "2 steel pins 6 dia from a carriage\non steel rods", "2 steel pins 8 dia from a carriage\non steel rods"],
            ["Wall plate give (est.)", "%.3f mm per N" % st["layout_p_wall"], "%.4f mm per N" % q["stiffness"]["total"], "%.4f mm per N at HOME, %.4f in the lift" % (st["total"], st["total_lift"])],
            ["Wall plate lag: working load /\nfull current stall", "%.2f / %.1f" % (a["P"]["wall_lag_working"], a["P"]["wall_lag_jam_full"]), "%.2f / %.2f" % (q["arrangements"]["a"]["wall_lag_working"], q["arrangements"]["a"]["wall_lag_jam_full"]),
             "%.2f / %.2f (%.2f with the tower)" % (a["p3"]["wall_lag_working"], st["stall_lag"], st["stall_lag_with_tower"])],
            ["Plates in step", "Geared, but the arms twist", "One pinion, bearing behind each\nrack: %.2f" % q["arrangements"]["a"]["sync_error"], "One pinion, bearing behind each rack:\n%.2f with bushing play" % a["p3"]["sync_error"]],
            ["Guides", "Printed slides", "Steel rods, ball bushings,\nplates on the lands", "Steel rods, ball bushings,\nplates on the lands"],
            ["Position sensing", "HOME and CLOSED on the\ncarriage only", "HOME, IN and loop switch on\neach plate (6)", "Same 6 switches; IN switch bodies\nturned to clear the can"],
            ["Can sensing", "Lever switch at the ramp end", "2 light beams", "2 light beams; beam 1 read only at\nHOME and CLOSED (pins cross it between)"],
            ["Train interlock", "Script only", "Hard-wired loop and TRAIN OK", "Hard-wired loop and TRAIN OK"],
            ["Force settings", "One, 30 N for margin 2", "%.0f N to the IN switches,\nthen %.0f N" % (P.JAM_APPROACH, P.JAM_LIFT), "%.0f N to the IN switches, then %.0f N" % (P.JAM_APPROACH, P.JAM_LIFT)],
            ["Force margin at friction 0.3", "%.2f at 18 N (fails)" % p["margins"]["18"], "%.1f" % q["margin_lift"]["0.3"], "%.1f" % ml["0.3"]],
            ["Stall at full current, %.0f N:\nleast margins" % sf["force_N"], "Not checked", "tooth %.1f, pin socket %.1f,\nsteel pin %.1f" % (q["stall_full_current"]["margins"]["tooth"], q["stall_full_current"]["margins"]["pin_socket_one_pin"], q["stall_full_current"]["margins"]["steel_pin"]),
             "tooth %.1f, pin bore %.1f, steel pin %.0f,\nrod %.1f, bushing moment %.1f" % (sf["margins"]["tooth"], sf["margins"]["pin_bore_one_pin"], sf["margins"]["steel_pin"], sf["margins"]["rod"], sf["margins"]["bushing_moment"])],
            ["Fences", "Cheeks and ramp fences", "Cheeks, tails and fences,\nno open length", "Cheeks and fences; open length %.0f\n(bench) / %.0f (installed)" % (n["fence_open_length"]["bench"], n["fence_open_length"]["installed"])],
            ["Highest part above the rail", "96", "%.0f plates, 62 beam posts" % P.CHEEK_TOP, "%.0f room carriage and bay" % n["height_above_rail"]["room_carriage"]],
            ["Over the track", "Arch arms", "Nothing", "Rods %.0f, racks %.0f above the rail;\ncan top reaches %.1f" % (P.ZROD - P.ROD_R, P.RACK_Z[0], n["can_top_max"])],
            ["Fit %.0f from the wall" % P.XT_WALL, "Fits (land end 3.3 from the gondola)", "Plate rear meets the gondola\n(found in this work)", "Fits: gondola %.1f, bridge legs %.1f" % (n["installed"]["gaps"]["gondola"], n["installed"]["gaps"]["bridge_legs"])],
            ["Control board", "Tray for one board", "None", "Bay for two boards, fan, terminal strip,\n%d M3 grid holes; air path hidden" % by["grid_points"]],
            ["Bought parts beyond screws\nand switches", "None", "2 rods, 4 bushings, 4 pins,\n2 bearings, 1 collar, 2 beams", "2 rods, 4 bushings, 4 pins, 2 bearings,\n3 collars, 2 beams, 1 fan"],
            ["Print weight and time", "%.0f g, %s\n(2 walls, 10 %% infill)" % (pg, hm(pm)), "%.0f g, %s" % (g2, hm(m2)), "%.0f g, %s\n(tower and bay are half of it)" % (g3, hm(m3))],
            ["Model checks passed", npass(NP["checks"]), npass(N2["checks"]), npass(CHK)]]
    fig = plt.figure(figsize=(16.5, 13.0), dpi=110); stamp(fig)
    fig.text(0.012, 0.987, "Layouts P, P2 and P3. All figures are model or slicer estimates", fontsize=15, color=INK, va="top", weight="bold")
    ax = fig.add_axes([0.012, 0.012, 0.976, 0.935]); table(ax, rows, [0.19, 0.23, 0.25, 0.33], fs=8.6, rowh=0.0322, bold_first=True)
    fig.savefig(os.path.join(HERE, "train_lifter_p3_compare.png")); plt.close(fig)


# ---------------- 3D views ----------------
def view3d():
    sys.path.insert(0, os.path.join(os.path.dirname(HERE), "sensor_housings"))
    from r3d_glow import Mesh, mat, MATS, Scene, Camera, render, to_pil
    for name, col, kw in (("ply", (0.80, 0.68, 0.48), {}), ("track", (0.36, 0.27, 0.19), {}), ("stand", (0.78, 0.80, 0.83), {}), ("land", (0.86, 0.79, 0.62), {}), ("tower", (0.84, 0.86, 0.88), {}), ("bay", (0.70, 0.80, 0.68), {}),
                          ("room", (0.30, 0.52, 0.82), {}), ("wall", (0.93, 0.62, 0.22), {}), ("steel", (0.62, 0.66, 0.70), dict(spec=0.6, shin=60.0)), ("dark", (0.20, 0.21, 0.23), {}), ("car", (0.30, 0.42, 0.33), {}),
                          ("can", (0.82, 0.84, 0.88), dict(spec=0.5, shin=40.0)), ("pcb", (0.15, 0.45, 0.20), {}), ("sw", (0.12, 0.12, 0.12), {}), ("shell", (0.55, 0.60, 0.50), dict(alpha=0.32)), ("rock", (0.52, 0.55, 0.47), {})):
        mat(name, col, **kw)

    def mm(m, material):
        g = m.to_mesh(); return Mesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), **MATS[material])

    def shell_solid():
        x0, x1 = SH["x"][0] - 3.0, SH["x"][1] + 3.0; y1 = SH["y"][1] + 3.0; zt = SH["z_top"] + 3.0
        pts = [(x, y, P.TABLE) for x in (x0, x1 + 14) for y in (-y1 - 8, y1 + 8)] + [(x, y, zt) for x in (x0, x1) for y in (-y1, y1)]
        pts += [(40.0, -40.0, zt + 34.0), (95.0, 50.0, zt + 20.0), (-20.0, 60.0, zt + 12.0), (150.0, -55.0, zt + 4.0), (-50.0, -70.0, zt + 2.0)]
        outer = P.Manifold.hull_points(pts)
        inner = P.box(SH["x"][0] - 40, SH["x"][1], SH["y"][0], SH["y"][1], P.TABLE - 1, SH["z_top"])
        portal = P.box(-A.OUT_W / 2 - 3, A.OUT_W / 2 + 3, -300, 300, P.TABLE - 1, A.OUT_H + 4)
        return outer - inner - portal - P.box(x0 - 50, SH["x"][0], -300, 300, P.TABLE - 1, 300)

    def scene(t, shell=None, bench=True, can=True):
        ms = [mm(P.BOARD, "ply"), mm(A.TRACK, "track"), mm(P.ROOM_STAND, "stand"), mm(P.WALL_STAND, "land"), mm(P.TOWER, "tower"), mm(P.BAY, "bay"), mm(P.TIES, "stand"), mm(P.MOTOR, "dark"), mm(P.RODS, "steel"), mm(P.COLLARS, "dark"),
              mm(P.ROLLERS, "steel"), mm(P.pinion(t), "dark"), mm(SWALL, "sw"), mm(P.PCB, "pcb"), mm(P.FANS[0], "dark"),
              mm(P.r_at(t, P.ROOM_PLATE), "room"), mm(P.r_at(t, P.CARR_R), "room"), mm(P.w_at(t, P.WALL_PLATE), "wall"), mm(P.w_at(t, P.CARR_W), "wall"), mm(P.r_at(t, P.pins(1)) + P.w_at(t, P.pins(-1)), "steel"),
              mm(A.CAR + A.STRIPS, "car")]
        if bench: ms.append(mm(P.BENCH_RAMP, "land"))
        if can: c = can_at_travel(t); ms.append(mm(A.can_at(c[0], c[1]), "can"))
        if shell == "clear": ms.append(mm(SHELL, "shell"))
        if shell == "solid": ms.append(mm(SHELL, "rock"))
        return ms

    SHELL = shell_solid(); W, H = 1000, 660; sbox = ((-240, 240), (-200, 200), (-10, 200))

    def shot(ms, eye, tgt, fov=30.0):
        sc = Scene(); sc.add(ms); cam = Camera(eye, tgt, fov, W, H)
        return to_pil(render(sc, cam, ss=2, ao_scale=30, shadow_res=1536, shadow_box=sbox))
    tgt = (45.0, 0.0, 45.0)
    views = [("1. No shell, HOME, can on the car. Seen from the room side", scene(0.0), (430.0, -470.0, 330.0), tgt),
             ("2. Same view with a see-through mountain shell (shape is a stand-in)", scene(0.0, "clear"), (430.0, -470.0, 330.0), tgt),
             ("3. Travel 20: can lifted between the plates, under the racks. Seen from the wall side along the track", scene(20.0), (-330.0, -520.0, 250.0), (20.0, 0.0, 50.0)),
             ("4. Electronics bay from the room side, shell off: two boards on shelves, fan low in the panel", scene(0.0), (640.0, 210.0, 250.0), (150.0, 0.0, 50.0)),
             ("5. Shell closed, as the room sees it: no vent in the room face or the top", scene(0.0, "solid", bench=False), (470.0, -430.0, 300.0), tgt),
             ("6. From the wall side, shell closed: this side is open to the gondola; the air goes in low and out high here", scene(0.0, "solid", bench=False), (-520.0, -330.0, 260.0), (20.0, 0.0, 50.0))]
    ims = [shot(ms, eye, t_) for _, ms, eye, t_ in views]
    fig = plt.figure(figsize=(17, 17.4), dpi=110); stamp(fig)
    fig.text(0.012, 0.993, "Train lifter, layout P3: 3D views on the board with track, car and can", fontsize=15, color=INK, va="top", weight="bold")
    fig.text(0.012, 0.978, "Blue: room plate and its carriage. Orange: wall plate and its carriage. Green: electronics bay and boards. Views 1 to 4 show the bench ramp; views 5 and 6 are without it, as installed (gondola not drawn).", fontsize=9.2, color=INK, va="top")
    for i, ((title, _, _, _), im) in enumerate(zip(views, ims)):
        ax = fig.add_axes([0.008 + (i % 2) * 0.496, 0.655 - (i // 2) * 0.322, 0.488, 0.30]); ax.imshow(im); ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values(): s.set_color("#bbbbbb")
        ax.set_title(title, fontsize=9.6, color=INK, loc="left", pad=4)
    fig.savefig(os.path.join(HERE, "train_lifter_p3_3d.png")); plt.close(fig)


# ---------------- animation ----------------
def ease(u): return 0.5 - 0.5 * math.cos(math.pi * min(max(u, 0.0), 1.0))


def save_gif(frames, path, fps=12):
    pal = frames[len(frames) // 2].quantize(colors=96, method=Image.Quantize.MEDIANCUT)
    q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
    q[0].save(path, save_all=True, append_images=q[1:], duration=int(1000 / fps), loop=0, optimize=True)
    print(os.path.basename(path), "%d frames, %.1f s, %.2f MB" % (len(frames), len(frames) / fps, os.path.getsize(path) / 1e6))


def grab(fig):
    buf = io.BytesIO(); fig.savefig(buf, format="png"); buf.seek(0); im = Image.open(buf).convert("RGB"); plt.close(fig); return im


def anim(fps=12, export=True):
    fr = json.load(open(os.path.join(HERE, "cycle_frames_p3.json"))); T = np.array([f["t"] for f in fr]); slow = 0.42
    n_in, n_hold, n_out = int(2.0 * fps), int(0.4 * fps), int(1.8 * fps); n_mid = int(T[-1] / slow * fps); frames = []; total = n_in + n_hold + n_mid + n_out
    caps = {"seated": "2. Beam 1 blocked: can present. Both plates close at the low current until the IN switches", "lift": "3. Both IN switches made: lift current. Both edges under the can: it lifts off the car",
            "roll": "4. Centre passes the lower wall edge: can rolls over and down the ramp. Beam 1 clears", "rest": "5. Can at the stop: beam 2 blocked (%.2f m/s, est.)" % NUM["v_stop_m_s"], "open": "6. Plates open to HOME"}
    for i in range(total):
        if i < n_in + n_hold:
            u = ease(i / n_in); cy = -330 * (1 - u); f = fr[0]; cap = "1. Train arrives and stops. Both plates at HOME, TRAIN CLEAR loop closed"; can = tuple(f["can"]); canp = (can[0], cy); trav = 0.0
        elif i < n_in + n_hold + n_mid:
            t = (i - n_in - n_hold) / fps * slow; f = fr[min(int(np.searchsorted(T, t)), len(fr) - 1)]; cy = 0.0; can = tuple(f["can"]); canp = (can[0], 0.0); trav = f["travel"]; cap = caps[f["state"]]
        else:
            u = ease((i - n_in - n_hold - n_mid) / n_out); cy = 330 * u; f = fr[-1]; can = tuple(f["can"]); canp = (can[0], 0.0); trav = 0.0; cap = "7. All four HOME switches made: TRAIN CLEAR, train leaves"
        fig = plt.figure(figsize=(13.4, 5.6), dpi=84)
        fig.text(0.012, 0.978, "Layout P3: two plates hung from carriages on steel rods over the track. Nothing under the board", fontsize=12.5, color=INK, va="top", weight="bold"); fig.text(0.988, 0.978, NV, fontsize=11, color=RED, va="top", ha="right", weight="bold")
        fig.text(0.012, 0.038, cap, fontsize=12.0, color=INK, va="center"); fig.text(0.988, 0.038, "slowed to %.0f %% in steps 2 to 6" % (100 * slow), fontsize=9.5, color=GREY, va="center", ha="right")
        a1 = fig.add_axes([0.008, 0.09, 0.615, 0.82]); a2 = fig.add_axes([0.628, 0.09, 0.365, 0.82])
        setup(a1, (-162, 206), (-14, 133)); in_station = abs(cy) < 95
        end_view(a1, trav, can if (in_station or i >= n_in) else None, car=in_station)
        a1.text(-159, 130, "End view (section). Bench ramp at the left", fontsize=9, color=GREY, va="top"); a1.text(-159, -9, "wall side", fontsize=8.5, color=GREY, va="center"); a1.text(203, -9, "room side", fontsize=8.5, color=GREY, ha="right", va="center")
        a1.text(-21, 82, "train outline (est.)", fontsize=7.5, color=RED, va="bottom")
        setup(a2, (-162, 206), (-200, 200)); plan_view(a2, trav, canp, car_y=cy)
        a2.text(-159, 196, "Plan", fontsize=9, color=GREY, va="top")
        frames.append(grab(fig))
    if export:
        for k in (0, n_in + n_hold + int(0.22 * n_mid), n_in + n_hold + int(0.40 * n_mid), n_in + n_hold + int(0.55 * n_mid), n_in + n_hold + int(0.75 * n_mid), total - 5): frames[k].save(os.path.join(HERE, "_frame_p3_%03d.png" % k))
    save_gif(frames, os.path.join(HERE, "lifter_p3_animation.gif"), fps)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    for name, fn in (("concept", concept), ("parts", parts_sheet), ("compare", compare), ("view3d", view3d), ("anim", anim)):
        if what in ("all", name): fn(); print("drawn", name)
