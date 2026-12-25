"""handoff_3d.png: 3D cut-away, plan at can height, dimensioned section through the hand-off.   Run: py -B hc_draw.py (after hc_check.py)"""
import sys, math
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch, Circle, Rectangle
import hc_scene as C, hc_sim as S
sys.path.append(C.DC + "/basket_gondola_print")
from kitt_r3d import Mesh, mat, MATS, Scene, Camera, render, to_pil
P, G, XW = C.P, C.G, C.XT
INK, BLUE, RED, GRN = "#1e2228", "#003ca0", "#b01818", "#0a7a34"
srgb = lambda c: tuple(((v + 0.055) / 1.055) ** 2.4 if v > 0.04045 else v / 12.92 for v in c)
for n, c, sp, sh, al in (("white", (0.96, 0.96, 0.95), .16, 28, 1), ("blue", (0.08, 0.36, 0.80), .25, 35, 1), ("pad", (0.16, 0.18, 0.24), 0, 5, 1), ("alu", (0.76, 0.78, 0.80), .45, 40, 1), ("grey", (0.52, 0.55, 0.60), .15, 25, 1),
                         ("dark", (0.20, 0.21, 0.24), .3, 40, 1), ("wall", (0.90, 0.89, 0.85), 0, 5, 1), ("wood", (0.80, 0.66, 0.47), 0, 5, 1), ("stand", (0.70, 0.73, 0.76), .1, 20, 1), ("wplate", (0.93, 0.62, 0.18), .15, 25, 1), ("rplate", (0.55, 0.72, 0.55), .15, 25, 1),
                         ("wing", (0.90, 0.12, 0.45), .2, 30, 1), ("can", (0.80, 0.12, 0.10), .6, 60, 1), ("can2", (0.86, 0.45, 0.42), .4, 40, 1), ("steel", (0.66, 0.67, 0.70), .6, 60, 1), ("car", (0.45, 0.30, 0.20), .1, 15, 1)): mat(n, srgb(c), sp, sh, al)
def font(n, b=False): return ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf" if b else "C:/Windows/Fonts/arial.ttf", n)
def M(m, k):
    g = m.to_mesh(); return Mesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), **MATS[k])

res, path = S.run(); path = [(x - XW, z) for t, x, z in path]
near = lambda x: min(path, key=lambda p: abs(p[0] - x) + (100 if p is path[0] else 0))
POS = [("1  on the car", (0.0, 47.1)), ("2  on the plate edges", S.START), ("3  over the gap", near(-59.0)), ("4  at rest", path[-1])]
TR = 27.2
SHELF = [(-193 + 135.0, 230), ]
notch = C.box(-193, -58.0, -76, 76, -30, 0)
shelf = C.box(-193, 90, -190, 190, -22, -4) - notch


# ---------------- 3D cut-away: nothing nearer than y = -40 of the gondola and the unloader
def view3d(w, h):
    cut = C.box(-400, 400, -38.0, 400, -400, 400); k = lambda m: m ^ cut
    ms = [M(k(m), G.COLOUR.get(n, "white") if G.COLOUR.get(n) in ("white", "blue") else "white") for n, m in C.GON.items() if not k(m).is_empty()]
    ms += [M(k(C.PAD), "pad"), M(k(C.HANGER), "grey"), M(C.CART, "dark"), M(C.WH, "dark"), M(C.LIFT["rail"] ^ C.box(-300, 0, -60, 60, -150, 100), "alu"), M(C.LIFT["screw"] ^ C.box(-300, 0, -60, 60, -150, 100), "steel"), M(C.LIFT["top_mount"], "grey"), M(C.LIFT["bearing_collar"], "steel"), M(C.LIFT["catch_screw"], "steel"), M(C.MAG, "steel")]
    ms += [M(k(C.BRK), "dark"), M(k(P.WALL_STAND), "stand"), M(k(P.ROOM_STAND), "stand"), M(k(C.w_at(TR)), "wplate"), M(k(C.r_at(TR)), "rplate"), M(k(P.RODS), "steel"), M(k(P.A.CAR + P.A.STRIPS), "car"), M(k(C.wing(1)), "wing"), M(k(shelf), "wood"), M(C.box(-201, -193, -120, 260, -150, 160), "wall")]
    for i, (n, p) in enumerate(POS): ms.append(M(C.can(p[0], p[1]) ^ C.box(-400, 400, -400, 400, -400, 400) if i in (3,) else (C.can(p[0], p[1]) ^ C.box(-400, 400, 10.0 if i == 2 else -20.0, 400, -400, 400)), "can" if i == 3 else "can2"))
    sc = Scene(); sc.add(ms); cam = Camera((150, -520, 250), (-68, 10, 36), 27, w, h)
    im = to_pil(render(sc, cam, ss=2, ao_scale=30, shadow_res=3000, light=(0.45, -0.6, 0.75), bg_top=(0.82, 0.87, 0.92), bg_bot=(0.62, 0.68, 0.75))).convert("RGB")
    dr = ImageDraw.Draw(im); f = font(27)
    def tag(p3, txt, xy):
        q, _ = cam.project([p3]); x, y = float(q[0][0]), float(q[0][1]); bb = dr.multiline_textbbox(xy, txt, font=f, spacing=3)
        ex = bb[0] if x < bb[0] else (bb[2] if x > bb[2] else x); ey = bb[1] if y < bb[1] else (bb[3] if y > bb[3] else y)
        dr.line((x, y, ex, ey), fill=(20, 20, 20), width=3); dr.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(20, 20, 20))
        dr.rectangle((bb[0] - 8, bb[1] - 6, bb[2] + 8, bb[3] + 8), fill="white", outline=(60, 60, 60)); dr.multiline_text(xy, txt, font=f, fill=INK, spacing=3)
    return im, tag


def slices(m, y):
    return [np.array(q) * [1, -1] for q in m.rotate((90, 0, 0)).slice(float(y)).to_polygons()]
def fill(ax, polys, fc, ec=INK, lw=0.9, z=3, hatch=None, al=1.0):
    if not polys: return
    v, c = [], []
    for q in polys: v += list(map(tuple, q)) + [tuple(q[0])]; c += [Path.MOVETO] + [Path.LINETO] * (len(q) - 1) + [Path.CLOSEPOLY]
    ax.add_patch(PathPatch(Path(v, c), fc=fc, ec=ec, lw=lw, zorder=z, hatch=hatch, alpha=al))
def dim(ax, a, b, t, off=(0, 0), txt=(0, 0), c=BLUE, fs=13, ha="center", ext=()):
    a, b = np.add(a, off), np.add(b, off)
    ax.annotate("", a, b, arrowprops=dict(arrowstyle="<->", color=c, lw=1.4, shrinkA=0, shrinkB=0), zorder=20)
    ax.text((a[0] + b[0]) / 2 + txt[0], (a[1] + b[1]) / 2 + txt[1], t, color=c, fontsize=fs, ha=ha, va="center", zorder=21, bbox=dict(fc="white", ec="none", pad=1.2))
    for p, q in ext: ax.plot([p[0], q[0]], [p[1], q[1]], color=c, lw=0.8, zorder=19)
def note(ax, p, t, xy, fs=12.5, c=INK, ha="left"):
    ax.annotate(t, p, xy, fontsize=fs, color=c, ha=ha, va="center", zorder=22, arrowprops=dict(arrowstyle="-", color=c, lw=1.0), bbox=dict(fc="white", ec="#999999", lw=0.6, pad=2.5))


def section(w, h):
    fig, ax = plt.subplots(figsize=(w / 100, h / 100), dpi=100); ax.set_position([0.004, 0.004, 0.992, 0.992]); ax.set_facecolor("#fbfbfa"); yb = P.A.PLATE_Y
    fill(ax, [np.array([(-203, -75), (-193, -75), (-193, 142), (-203, 142)])], "#d9d6cc", hatch="//")
    fill(ax, [np.array([(-58, -22), (75, -22), (75, -4), (-58, -4)])], "#e6cfa6", hatch="//", z=2)
    fill(ax, slices(C.LIFT["rail"] ^ C.box(-300, 0, -60, 60, -75, 100), 30), "#c9ced3"); fill(ax, slices(C.LIFT["screw"] ^ C.box(-300, 0, -60, 60, -75, 100), 0), "#9aa0a6", z=2)
    fill(ax, slices(C.LIFT["top_mount"], -31), "#8a94a3"); fill(ax, slices(C.LIFT["catch_screw"], -31), "#444a52", z=4); fill(ax, slices(C.LIFT["bearing_collar"], 0), "#aeb4ba", z=3); fill(ax, slices(C.MAG, -31), "#444a52", z=4)
    fill(ax, slices(C.CART, 30), "#3b3e45"); fill(ax, slices(C.WH, 14.25), "#555", z=2); fill(ax, slices(C.HANGER, -34), "#7f8da0")
    for n, m in C.GON.items():
        if n.startswith(("end_wall", "inlay")): continue
        y = 0 if n == "hanger_arm" else -55
        fill(ax, slices(m, y), "#1d5fcc" if n in ("roof", "hanger_arm", "stripe") else "white", z=5, lw=1.1)
    fill(ax, slices(C.PAD, 0), "#2b3040", z=5)
    fill(ax, slices(P.WALL_STAND, yb), "#c4cbd2", z=4); fill(ax, slices(P.ROOM_STAND, 34), "#c4cbd2", z=4)
    fill(ax, slices(C.w_at(TR) ^ C.box(-300, 300, -200, 200, 0, 60), 40), "#ef9f2e", z=5); fill(ax, slices(C.r_at(TR) ^ C.box(-300, 300, -200, 200, 0, 60), 40), "#8cb88c", z=5)
    fill(ax, slices(P.A.CAR, 0), "#8a6040", z=3); fill(ax, slices(P.A.STRIPS, 0), "#444", z=3); fill(ax, slices(P.A.TRACK, 0), "#666", z=3)
    b = np.array([(-193 + 95.2 - 16.6, 44.35 - 7.5), (-193 + 95.2 + 16.6, 44.35 - 7.5), (-193 + 95.2 + 16.6, 44.35 + 7.5), (-193 + 95.2 - 16.6, 44.35 + 7.5)]); ax.add_patch(plt.Polygon(b, fc="none", ec="#555", ls="--", lw=1.2, zorder=12))
    ax.add_patch(Rectangle((C.WX1, 47), C.WX0 - C.WX1, 11, fc="#e61f73", ec="#8a1040", alpha=0.35, lw=1.0, zorder=11))
    ax.plot([p[0] for p in path], [p[1] for p in path], color=RED, lw=1.8, ls=(0, (6, 3)), zorder=16)
    for i, (n, p) in enumerate(POS):
        ax.add_patch(Circle(p, 33.1, fc="#d4332a" if i == 3 else "#e88f88", ec=RED, lw=1.6, alpha=0.30 if i == 3 else 0.16, zorder=9)); ax.plot(*p, "o", color=RED, ms=6, zorder=17)
        off = [(12, 4), (-5, 9), (0, -9), (0, -11)][i]
        ax.text(p[0] + off[0], p[1] + off[1], str(i + 1), color="white", fontsize=14, weight="bold", ha="center", va="center", zorder=23, bbox=dict(boxstyle="circle", fc=RED, ec="none", pad=0.25))
    # dimensions across, under the shelf
    y0 = -42
    X = [-193, -193 + 55.1, -193 + 132.1, -57.6, 0]
    for a, bb_, t, dy in ((X[0], X[1], "55.1", 0), (X[1], X[2], "gondola 77.0", 0), (X[3], X[4], "57.6", 0)): dim(ax, (a, y0), (bb_, y0), t, txt=(0, dy))
    for x, zt in zip(X, (0, -44 + 11.2, 0, -4, 0)): ax.plot([x, x], [min(zt, 0), -58], color=BLUE, lw=0.8, zorder=19)
    ax.annotate("gap 3.3 as drawn\nset 5.3 (2.3 to 10.3)", ((X[2] + X[3]) / 2, y0), (-59, -66), fontsize=13.5, color=BLUE, ha="center", va="center", arrowprops=dict(arrowstyle="-", color=BLUE, lw=1), bbox=dict(fc="white", ec=BLUE, lw=0.8, pad=3), zorder=24)
    dim(ax, (X[0], -55), (X[4], -55), "", fs=13); ax.text(-130, -55, "wall to track centre: 193.0 as drawn, set 195 (192 to 200)", color=BLUE, fontsize=13, ha="center", va="center", bbox=dict(fc="white", ec="none", pad=1.5), zorder=24)
    # dimensions up, right side
    sx = 83
    for z in (-4, 0, 18, 73): ax.plot([(-57 if z == 18 else (-150 if z == 73 else 40)), sx + 26 if z in (-4, 73) else sx + 10], [z, z], color=BLUE, lw=0.7, ls=(0, (8, 3)) if z == 73 else "-", zorder=1.5 if z != 73 else 13)
    dim(ax, (sx, -4), (sx, 18), "22.0", txt=(9, 3)); dim(ax, (sx + 24, -4), (sx + 24, 73), "77", txt=(0, 0)); ax.text(sx + 5, 82, "C-beam top end above\nthe shelf top: set 77\n(75 to 79)", fontsize=12.5, color=BLUE, va="center", ha="center", bbox=dict(fc="white", ec=BLUE, lw=0.8, pad=3), zorder=24)
    ax.text(sx + 9, -10, "shelf top", fontsize=12, color=BLUE, ha="center", va="center");
    ax.annotate("sill 3.0 below the land\n(1 to 5)", (-61.6, 16.6), (-37, -13), fontsize=13, color=BLUE, ha="left", va="center", arrowprops=dict(arrowstyle="-", color=BLUE, lw=1), bbox=dict(fc="white", ec=BLUE, lw=0.8, pad=3), zorder=24)
    # clearances to the can at rest
    note(ax, (-193 + 55.1 + 36, 87.4), "roof edge: %.1f clear of the can\n(4.5 at the end gussets)" % res["roof_gap"], (-93, 101)); note(ax, (-131, 109), "arm, for looks: 115 above the rail", (-118, 128)); note(ax, (-143, 88), "magnet catch screw", (-172, 122)); note(ax, (-163, 92.4), "lead screw end 92.5 above the rail", (-190, 110))
    note(ax, (-81.5, 40), "sensor bracket (beyond\nthe can ends), dashed", (-84, -15), ha="right"); note(ax, (-129, 40), "foam pad", (-131, -13), ha="center")
    note(ax, (-42, 57), "guide wing (added),\nbeyond the can ends", (-64, 118)); note(ax, (-20, 20.6), "wall plate", (-24, 7), ha="left"); note(ax, (22, 24), "room plate", (30, 32)); note(ax, (-172, -60), "C-beam", (-188, -68)); note(ax, (33.0, 50), "1  on the car", (44, 58)); note(ax, (-5.4, 87.8), "2  lifted, about to roll\nover the wall plate edge", (-10, 118));
    ax.text(-190, 137, "SECTION across the track, looking along it. Wall on the left, room on the right. Red dashed line: centre of the can (computed). Heights are above the rail top unless noted.", fontsize=13, weight="bold", color=INK, va="center")
    ax.set_xlim(-203.5, 122); ax.set_ylim(-75, 142); ax.set_aspect("equal"); ax.axis("off"); fig.canvas.draw(); im = Image.fromarray(np.asarray(fig.canvas.buffer_rgba())).convert("RGB"); plt.close(fig); return im


def plan(w, h):
    fig, ax = plt.subplots(figsize=(w / 100, h / 100), dpi=100); ax.set_position([0.004, 0.004, 0.992, 0.992]); ax.set_facecolor("#fbfbfa"); H = lambda m, z: [np.array(q) for q in m.slice(float(z)).to_polygons()]
    fill(ax, [np.array(q) for q in (shelf ^ C.box(-150, 60, -130, 130, -40, 0)).slice(-10.0).to_polygons()], "#f2e4c8", ec="#a08050", z=1)
    fill(ax, H(P.WALL_STAND ^ C.box(-300, 0, -200, 200, -5, 200), -3), "#d3d9de", ec="#8a9299", lw=0.6, z=2); fill(ax, H(P.WALL_STAND, 52), "#8f99a3", z=5)
    fill(ax, H(C.w_at(TR), 40), "#ef9f2e", z=4); fill(ax, H(C.GONDOLA, 52), "white", z=6, lw=1.3); fill(ax, H(C.GONDOLA, 22), "white", z=2, lw=0.8); fill(ax, H(C.BRK, 44), "#b8bcc4", z=3); fill(ax, H(C.WINGS, 52), "#e61f73", z=7)
    fill(ax, H(C.HANGER, 25), "#7f8da0", z=3)
    x, z = POS[2][1]
    ax.add_patch(Rectangle((POS[3][1][0] - 33.1, -61.5), 66.2, 123, fc="#d4332a", ec=RED, alpha=0.18, lw=1.4, zorder=3)); ax.add_patch(Rectangle((-5.4 - 33.1, -55.5), 66.2, 123, fc="#e88f88", ec=RED, alpha=0.28, lw=1.4, ls="--", zorder=3))
    ax.text(-4, -20, "can lifted off a car\nthat stopped 6 out", ha="center", va="center", fontsize=13, color=RED, zorder=9); ax.text(POS[3][1][0], 0, "can at rest\nin the gondola\n(centred: 5.0\nat each end)", ha="center", va="center", fontsize=13, color=RED, zorder=9)
    ax.plot([-150, 45], [67.5, 67.5], color=RED, lw=1.0, ls=(0, (4, 3)), zorder=10); ax.plot([-150, 45], [66.5, 66.5], color=BLUE, lw=1.0, ls=(0, (4, 3)), zorder=10)
    note(ax, (-61.5, 67.6), "without the wing the end of this can\nmeets the gondola end wall here", (-20, 100), c=RED, fs=12.5); note(ax, (-50, -69), "guide wing, one each side (added)", (-46, -96), c="#8a1040"); note(ax, (-68, 107.5), "wall post", (-105, 118), fs=12.5); note(ax, (-97, 85), "sensor bracket", (-148, 103), fs=12.5); note(ax, (-20, 73), "wall plate cheek", (10, 80), fs=12.5)
    note(ax, (-120, -77.0), "shelf notch 152 wide,\n135 from the wall", (-148, -108), fs=12.5); note(ax, (-68, -85), "screws at 85", (-90, -119), fs=12.5); ax.plot([-68, -68], [-85, 85], "x", color=INK, ms=9, mew=2, zorder=12, ls="none")
    dim(ax, (24, -66.5), (24, 66.5), "gondola inside 133", txt=(0, 26), fs=12.5); dim(ax, (40, -65), (40, 65), "wings 130", txt=(0, -36), fs=12.5, c="#8a1040")
    ax.text(-149, 134, "PLAN at can height, looking down. Wall to the left", fontsize=13.5, weight="bold", color=INK, va="center")
    ax.set_xlim(-151, 58); ax.set_ylim(-127, 138); ax.set_aspect("equal"); ax.axis("off"); fig.canvas.draw(); im = Image.fromarray(np.asarray(fig.canvas.buffer_rgba())).convert("RGB"); plt.close(fig); return im


if __name__ == "__main__":
    W, H1, H2, top = 2400, 1080, 1560, 120
    im = Image.new("RGB", (W, top + H1 + H2 + 20), "white"); dr = ImageDraw.Draw(im)
    dr.text((20, 12), "Can hand-off: Glacier Station to the gondola at its top position", font=font(44, True), fill=INK)
    dr.text((20, 70), "Model only, nothing printed or tested. mm. Can positions: 1 on the car, 2 on the plate edges, 3 over the gap, 4 at rest. Pink part: guide wing added in this folder.", font=font(25), fill=INK)
    w3 = 1500; a, tag = view3d(w3, H1)
    tag((-90, 0, 91), "roof", (330, 60)); tag((-131, 6, 113), "arm (for looks)", (60, 60)); tag((-141, -31, 78), "top mount and\nmagnet catch", (30, 380)); tag((POS[3][1][0] - 5, -61.5, 44), "4  at rest", (330, 960)); tag((POS[2][1][0], 10, 60), "3  over the gap", (700, 60)); tag((POS[1][1][0] - 8, -20, 66), "2  lifted, about to roll\n(1, on the car, is behind it)", (1000, 60))
    tag((-42, -38, 16), "land", (640, 960)); tag((-18, -38, 20.5), "wall plate", (800, 960)); tag((33, -38, 24), "room plate", (1180, 960)); tag((-155, -10, -60), "C-beam", (60, 960))
    im.paste(a, (0, top)); im.paste(plan(W - w3 - 10, H1), (w3 + 10, top)); im.paste(section(W, H2), (0, top + H1 + 10)); im.save(C.HERE + "/handoff_3d.png"); print(im.size)
