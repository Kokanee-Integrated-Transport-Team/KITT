"""closed_container_catcher.png: the closed shipping container on the cart with the peg catcher at the bottom.
Concept check only: geometry from ccc_model.py, no print files.  Run: py -B closed_container_catcher.py"""
import sys, os, io, json, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image, ImageDraw
import ccc_model as K
C, B, D, M, G = K.C, K.B, K.D, K.M, K.G
Mm, box, plt = D.Mm, K.box, D.plt
f = D.font; INK, BLUE = D.INK, D.BLUE
R, XC, ZC, XL, ZL, ZE, XP, X1, ZRU, RT = K.R, K.XC, K.ZC, K.XL, K.ZL, K.ZE, K.XP, K.X1, K.ZRU, K.ROOF_TOP
XW = G.X_WALL
N = K.numbers(); json.dump(N, open(HERE + "/closed_container_catcher.json", "w"), indent=1)
PTOP = N["PTOP"]; Z0B = ZE - 1.5; CBIN = np.array(N["bin"]["can_centre"]); TOPC = np.array([XL, ZL + R])
NL = chr(10)
RED, CAT, FX, STL = "#8e2a22", "#c4c7cc", "#f2a216", "#9a9da3"


def shell_meshes(move=None): return [Mm(m, c, move) for m, c in K.container()]


def scene_bottom():
    s = D.cart(wall=False, z=(-88.0, 215.0)) + B.fixed_room() + shell_meshes() + [Mm(M.HANGER, "hanger")]
    s += [Mm(m, c) for m, c in K.catcher(PTOP)]
    s += [Mm(G.can_at(78.0, ZE - 0.6 + R), "can")]
    return s


def scene_ride():
    return D.cart(wall=True, z=(-420.0, 420.0)) + shell_meshes() + [Mm(M.HANGER, "hanger"), Mm(G.can_at(), "can"), Mm(D.MAG, "steel")]


# ---------------------------------------------------------------- 2D helpers
def new_ax(w, h, xl, yl):
    fig = plt.figure(figsize=(w / 100, h / 100), dpi=100); ax = fig.add_axes([0.005, 0.005, 0.99, 0.99]); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(*xl); ax.set_ylim(*yl)
    return fig, ax


def done(fig):
    buf = io.BytesIO(); fig.savefig(buf, format="png", dpi=100, facecolor="white"); plt.close(fig); buf.seek(0)
    return Image.open(buf).convert("RGB")


def poly(ax, pts, fc, ec="#1e2228", z=3, **k): ax.add_patch(plt.Polygon(pts, closed=True, fc=fc, ec=ec, lw=1.2, zorder=z, **k))
def rect(ax, x0, x1, z0, z1, fc, z=3, **k): poly(ax, [(x0, z0), (x1, z0), (x1, z1), (x0, z1)], fc, z=z, **k)


def can(ax, c, n, col, solid=False, ls="-", tag=(0, 0)):
    ax.add_patch(plt.Circle(c, R, fc=(0.85, 0.16, 0.13, 0.85) if solid else (0.85, 0.16, 0.13, 0.07), ec=col, lw=2.2, ls=ls, zorder=6))
    ax.add_patch(plt.Circle((c[0] + tag[0], c[1] + tag[1]), 5.2, fc=col, ec="white", lw=1.2, zorder=12))
    ax.text(c[0] + tag[0], c[1] + tag[1] - 0.2, str(n), ha="center", va="center", fontsize=14, fontweight="bold", color="white", zorder=13)


def note(ax, xy, xt, s, ha="left", fs=12.5):
    ax.annotate(s, xy=xy, xytext=xt, fontsize=fs, ha=ha, va="center", arrowprops=dict(arrowstyle="-", color="#222", lw=1.0, relpos=((1.0 if xt[0] < -60 else 0.0), 0.5)), bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#555", lw=0.8), zorder=20)


def dim(ax, x, z0, z1, s, xt, zt, col="#0a4fb4"):
    """vertical dimension at x from z0 to z1, label at (xt, zt)."""
    ax.plot([x, x], [z0, z1], color=col, lw=2.2, zorder=15)
    for z in (z0, z1): ax.plot([x - 2.2, x + 2.2], [z, z], color=col, lw=2.2, zorder=15)
    ax.annotate(s, xy=(x, (z0 + z1) / 2), xytext=(xt, zt), fontsize=13, color=col, fontweight="bold", ha="left", va="center", arrowprops=dict(arrowstyle="-", color=col, lw=1.2, relpos=((1.0 if xt < -60 else 0.0), 0.5)),
                bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=col, lw=1.4), zorder=21)


def shell_section(ax, hole=True, beam_mark=True):
    rect(ax, -75, XW, -200, 200, "#d9d6cc", z=1); rect(ax, XW, XW + 40, -200, 200, "#b9bdc2", z=2); rect(ax, -14.7, -8.7, -23, 54, "#4a4d55", z=3); rect(ax, -8.7, 0, -44, 54.3, "#8f9cb0", z=3)
    fp = K.floor_profile()
    if hole:
        h0, h1 = XP - 7, XP + 7
        poly(ax, [(0, K.zf(0) - 2), (h0, K.zf(h0) - 2), (h0, K.zf(h0)), (0, K.zf(0))], RED, z=4)
        poly(ax, [(h1, K.zf(h1) - 2), fp[1], fp[2], fp[3], fp[4], fp[5], (h1, K.zf(h1))], RED, z=4)
    else: poly(ax, fp, RED, z=4)
    rect(ax, 0, K.W_BACK, K.ZF0, ZRU, RED, z=4)
    poly(ax, [(0, ZRU), (X1 - K.CH_X, ZRU), (X1, ZRU + K.CH_Z), (X1, RT), (0, RT)], RED, z=4)
    rect(ax, 3, 7, 16, 40, "#3a3f4c", z=5)                                                                           # foam pad
    rect(ax, 0, X1, K.ZF0 - 2, RT, "none", z=2, ec="#8e2a22", ls=":")                                                # end wall beyond
    if beam_mark: ax.add_patch(plt.Circle((XC, ZC), 6, fc="none", ec="#222", lw=1.3, ls="--", zorder=14))


def base(ax, xl=-108):
    ax.text(XW + 20, -72, "C-beam", ha="center", fontsize=12, rotation=90, zorder=9); ax.text(-65, -72, "wall", ha="center", fontsize=12, rotation=90, zorder=9)
    rect(ax, xl - 5, -75, -200, 200, "white", z=1.5, ec="white")


def cap(ax, s):
    ax.text(-107, -81, s, fontsize=12.5, va="center", bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="none"), zorder=30)


def panel_bottom(w, h):
    fig, ax = new_ax(w, h, (-110, 190), (-88, 104))
    shell_section(ax); base(ax)
    poly(ax, B.prof(80.0, Z0B), CAT, z=4)
    poly(ax, [(-35, -13), (158, -13), (158, 21), (-23, 21), (-23, 41), (-35, 41)], "none", ec="#555", z=8, ls=":"); rect(ax, XW + 2, -17, B.PZ0, B.PZ1, "none", z=8, ec="#555", ls=":")
    for z in (-3.0, 31.0): ax.add_patch(plt.Circle((XW + 10, z), 3.2, fc="#70747a", ec="k", lw=1, zorder=9))
    rect(ax, XP - 7, XP + 7, K.BAR_Z0, K.BAR_Z1, FX, z=3)
    rect(ax, XP - 2.5, XP + 2.5, K.BAR_Z0 - 9, PTOP - 4, STL, z=5); rect(ax, XP - 4.6, XP + 4.6, K.BAR_Z0 - 5, K.BAR_Z0, "#70747a", z=6); rect(ax, XP - 5, XP + 5, K.Z_WASH - 1, K.Z_WASH + 4, "#70747a", z=6)
    zs = np.linspace(K.BAR_Z1, K.Z_WASH - 1, 22); ax.plot([XP + (3.6 if i % 2 else -3.6) for i in range(len(zs))], zs, color="#333", lw=1.4, zorder=6)      # spring
    ax.add_patch(plt.Circle((XP, PTOP - 4), 4, fc=FX, ec="k", lw=1.2, zorder=7)); rect(ax, XP - 4, XP + 4, PTOP - 8, PTOP - 4, FX, z=7)
    p0 = N["peg"]["first_touch_top_z"]; ax.add_patch(plt.Circle((XP, p0 - 4), 4, fc="none", ec="#b06a00", lw=1.4, ls="--", zorder=7))
    c1 = np.array(N["push"]["start"]); c3 = np.array([72.0, ZE + K.S * (X1 - 72.0) + R * K.KF])
    can(ax, c1, 1, "#444444", ls="--", tag=(-14, -4)); can(ax, TOPC, 2, "#b3261e", tag=(-6, 12)); can(ax, c3, 3, "#00873c", tag=(4, 22)); can(ax, CBIN, 4, "#7a1010", solid=True, tag=(10, 0))
    dim(ax, c1[0], c1[1] + R, ZRU, "9.7 seated", -107, 97)
    dim(ax, TOPC[0], TOPC[1] + R, ZRU, "5.2 at the peak, over the lip (2.7 with" + NL + "a can 1 big, a dent 1, print 0.5)", 30, 95)
    note(ax, (20, RT - 0.9), (-107, 82), "roof 1.8 thick, top 25.9 above" + NL + "the hanger top (limit 26)," + NL + "underside 75.9 above the seat")
    note(ax, (X1 - 1.2, ZRU + 0.3), (124, 78), "front edge chamfered" + NL + "0.8 x 3 underneath")
    note(ax, (XC + 6, ZC), (124, 62), "dashed ring: beam hole" + NL + "12 in each end wall")
    note(ax, (20, K.zf(20)), (-107, 62), "floor falls 2 deg to the wall" + NL + "(the gondola's floor)")
    note(ax, (XP - 4, PTOP - 5), (-107, 38), "M5 dome nut peg: 6 on the wall" + NL + "side of the can centre line," + NL + "top 15.4 above the floor at the" + NL + "bottom stop; 60 centres")
    note(ax, (XP - 4, p0 - 4), (-107, 12), "dashed: peg at first touch," + NL + "14.7 before the stop")
    note(ax, (XP - 7, K.BAR_Z0 + 8), (-107, -50), "peg bar, 20 deep guide," + NL + "between the arms; the stop" + NL + "nut under it sets the height")
    note(ax, (XL, ZL), (62, -28), "lip 3.8 above the floor, 19 in from the" + NL + "edge; ledge falls 2 deg to the room")
    note(ax, (XP + 7, K.zf(XP + 7) - 1), (62, -43), "14 hole in the floor, 3 clear all round")
    note(ax, (XP + 3.6, -34), (62, -60), "spring on each peg (4 N preload, est.): the push" + NL + "needs 1.6 N a peg; in a jam both pegs give 20 N" + NL + "at most, 23 % of the cart rating")
    note(ax, (79, ZE - 1), (158, 16), "gap 3," + NL + "step 1.5")
    note(ax, (CBIN[0] + 26, CBIN[1] - 20), (148, -16), "bin: 2 deg ramp," + NL + "2 dip, 45 deg stop")
    cap(ax, "Cart at the bottom stop. 1 seated on the pad, 2 tipped over the lip (highest), 3 on the ledge leaving, 4 in the bin.")
    return done(fig)


def panel_top(w, h):
    fig, ax = new_ax(w, h, (-110, 190), (-88, 104))
    shell_section(ax); base(ax)
    xg = X1 + K.GAP; zl = K.ZLAND
    poly(ax, [(xg, zl), (190, zl + 3.5), (190, zl - 9), (xg, zl - 9)], "#cfd3d8", z=4); ax.text(160, zl - 3.5, "unloader land", fontsize=12.5, ha="center", va="center", zorder=9)
    g = N["top"]["gap_5.3"]; ca = np.array([134.0, zl + R + 1.8]); th = math.asin((xg - g["lands_on_ledge_at_x"]) / R); cb = np.array([xg - R * math.sin(th), zl + R * math.cos(th)])
    can(ax, ca, "A", "#444444", ls="--", tag=(10, 6)); can(ax, cb, "B", "#00873c", tag=(10, 14)); can(ax, TOPC, "C", "#b3261e", tag=(-4, 4)); can(ax, np.array(N["push"]["start"]), "D", "#7a1010", solid=True, tag=(-8, -8))
    ce = np.array([xg, zl + R]); ax.add_patch(plt.Circle(ce, R, fc="none", ec="#888", lw=1.0, ls=":", zorder=5))
    dim(ax, X1 - 0.6, ce[1] + math.sqrt(R * R - (X1 - 0.6 - xg) ** 2), ZRU + K.CH_Z * 0.8, "3.5 least, can passing under the roof edge" + NL + "(1.5 with a can 1 big and the land 1 high)", 62, 95)
    dim(ax, XL, TOPC[1] + R, ZRU, "5.2 on the lip", -107, 97)
    note(ax, (5, 30), (-107, 78), "foam pad (the gondola's)")
    note(ax, (XC + 6, ZC), (-107, 60), "top beam (bracket unchanged)" + NL + "through the end wall holes")
    note(ax, (-4, 50), (-107, 38), "hanger, cleat, lock screw and" + NL + "magnet pockets unchanged")
    note(ax, (XP, K.zf(XP) - 1), (-107, -42), "2 holes 14, 60 centres, under the" + NL + "can: the contact line bridges 7 at" + NL + "each; a can 10 off centre ends" + NL + "14 past a hole")
    note(ax, (X1 + 1, (ZE + zl) / 2), (76, -26), "sill 3.0 below the land (set out 2 to 4; the" + NL + "gondola allowed 1 to 5), gap 5.3")
    note(ax, (cb[0], cb[1] - R), (69, -42), "B lands on the ledge 8 in from the edge, 2.7 down")
    note(ax, (XL, ZL), (62, -58), "C climbs 0.4 to the lip, then drops 3.8 into the seat." + NL + "To come back out it needs 0.27 m/s; rebound 0.20 (est.)")
    cap(ax, "Cart parked at the top. A on the land (0.25 m/s), B dropped onto the ledge, C on the lip, D seated. Dotted: can at the land end.")
    return done(fig)


def panel_plan(w, h):
    """from above: floor holes, lip, pad, can centred and 10 off with 3 deg yaw, pegs, both beams, the catcher arms."""
    fig, ax = new_ax(w, h, (-215, 215), (178, -77))
    Rc = lambda y0, y1, x0, x1, fc, z=3, **k: ax.add_patch(plt.Polygon([(y0, x0), (y1, x0), (y1, x1), (y0, x1)], closed=True, fc=fc, ec=k.pop("ec", "#1e2228"), lw=1.2, zorder=z, **k))
    Rc(-215, 215, -77, XW, "#d9d6cc", z=1); Rc(-40, 40, XW, XW + 40, "#b9bdc2", z=2); Rc(-39, 39, -8.7, 0, "#8f9cb0", z=2)
    ax.text(-208, -66, "wall", fontsize=12, va="center"); ax.text(0, XW + 20, "C-beam", fontsize=12, ha="center", va="center")
    YA0, YA1 = B.YA0, B.YA1
    for s in (1, -1):
        a, b = sorted((s * YA0, s * YA1)); c, e = sorted((s * 40.0, s * YA1)); p, q = sorted((s * 40.0, s * 46.0))
        Rc(a, b, -35, 158, CAT, z=3); Rc(c, e, -35, -23, CAT, z=3); Rc(p, q, XW + 2, -17, CAT, z=3)
        for x in (XC, 118.0): Rc(a, b, x - 7, x + 7, "#8f9399", z=4)
    Rc(-YA0, YA0, 80, 158, CAT, z=2); ax.plot([-YA0, YA0], [137, 137], color="#555", lw=1, zorder=3)
    Rc(-YA1, YA1, XP - 7, XP + 7, FX, z=2)
    Rc(-K.YE, K.YE, 0, X1, "#c98f88", z=3, alpha=0.75); Rc(-K.YE, -K.YI, 0, X1, RED, z=4); Rc(K.YI, K.YE, 0, X1, RED, z=4); Rc(-K.YE, K.YE, 0, K.W_BACK, RED, z=4)
    Rc(-55, 55, 3, 7, "#3a3f4c", z=5); Rc(-K.YI, K.YI, XL, X1, "#e0b4ae", z=4); ax.plot([-K.YI, K.YI], [XL, XL], color="k", lw=2.2, zorder=5)
    for s in (1, -1): ax.add_patch(plt.Circle((s * K.YP, XP), K.HOLE / 2, fc="white", ec="k", lw=1.4, zorder=5)); ax.add_patch(plt.Circle((s * K.YP, XP), 4, fc=FX, ec="k", lw=1, zorder=6))
    Lc = G.LCAN
    Rc(-Lc / 2, Lc / 2, XC - R, XC + R, (0.85, 0.16, 0.13), z=5, alpha=0.25, ec="#7a1010")
    a = math.radians(3.0); cy, cx = 8.36, 60.0; pts = [(cy + u * math.cos(a) - v * math.sin(a), cx + u * math.sin(a) + v * math.cos(a)) for u, v in ((-Lc / 2, -R), (Lc / 2, -R), (Lc / 2, R), (-Lc / 2, R))]
    ax.add_patch(plt.Polygon(pts, closed=True, fc="none", ec="#7a1010", lw=1.6, ls="--", zorder=7))
    Rc(-Lc / 2, Lc / 2, 118 - R, 118 + R, (0.85, 0.16, 0.13), z=5, alpha=0.25, ec="#7a1010"); ax.text(0, 128, "can in the bin", ha="center", va="center", fontsize=12, zorder=6)
    ax.text(-30, XC + 9, "can seated", ha="center", va="center", fontsize=12, zorder=8)
    for x, col in ((XC, "#d0006f"), (118.0, "#00873c")): ax.plot([-YA1 - 4, YA1 + 4], [x, x], color=col, lw=2.2, ls="-.", zorder=9)
    D2 = dict(fs=12)
    note(ax, (-YA1 - 2, XC), (-211, 8), "cart beam (new): arm to arm, along" + NL + "the can axis, through a 12 hole in" + NL + "each end wall. Blocked after the" + NL + "push = can still aboard", **D2)
    note(ax, (-YA1 - 2, 118), (-211, 118), "bin beam (unchanged):" + NL + "can waiting in the bin", **D2)
    note(ax, (-K.YP, XP), (-211, 50), "2 floor holes 14 at 60 centres" + NL + "(was 72), pegs 6 on the wall" + NL + "side of the can centre line", **D2)
    note(ax, (-50, XL), (-211, 84), "lip line; ledge falls" + NL + "2 deg to the room", **D2)
    note(ax, (pts[1][0] - 2, pts[1][1] + 6), (98, 30), "dashed: can coming in 8.4 off" + NL + "centre and turned 3 deg just fits" + NL + "the 143 inside length (7 needed)", **D2)
    note(ax, (K.YP + 4, XP), (98, 66), "a peg 30 from the centre is still" + NL + "under the straight can body with" + NL + "the can 10 off (neck starts about" + NL + "46 from the can middle, est.)", **D2)
    note(ax, (K.YE - 1, 20), (98, -5), "end walls closed, 2.5 thick," + NL + "148 outside as the gondola", **D2)
    note(ax, (60, XP + 3), (98, -30), "peg bar under the cart, arm to arm", **D2)
    note(ax, (-45, XW + 10), (-211, -30), "arm pad: 2 x M5 x 10 and T-nuts" + NL + "in the C-beam side slot", **D2)
    note(ax, (-83, 150), (-211, 160), "arms 6 clear of the shell ends", **D2)
    return done(fig)


def panel_gondola(w, h):
    fig, ax = new_ax(w, h, (-150, 190), (-76, 126))
    rect(ax, -75, XW, -200, 200, "#d9d6cc", z=1); rect(ax, XW, XW + 40, -200, 200, "#b9bdc2", z=2); rect(ax, -14.7, -8.7, -23, 54, "#4a4d55", z=3)
    D.draw_sec(ax, M.HANGER, 20.0, "#8f9cb0")
    for k, m in M.GONDOLA.items(): D.draw_sec(ax, m, 20.0, "#f3f3f0" if G.COLOUR[k] == "white" else "#2f6fd0", z=4)
    D.draw_sec(ax, G.PAD, 20.0, "#3a3f4c", z=5)
    gt = np.array([K.XSTEP_G, K.ZSILL_G + R]); can(ax, np.array([XC, ZC]), 1, "#444444", ls="--", tag=(-12, -6)); can(ax, gt, 2, "#b3261e", tag=(4, 4))
    pt = K.peg_top(gt) + 2.0; rect(ax, XP - 2.5, XP + 2.5, -50, pt - 4, STL, z=7); ax.add_patch(plt.Circle((XP, pt - 4), 4, fc=FX, ec="k", lw=1.2, zorder=8)); rect(ax, XP - 7, XP + 7, -62, -50, FX, z=6)
    ax.plot([56, 77], [K.ZSILL_G + 0.73, K.ZSILL_G], color="#00873c", lw=3, ls="--", zorder=9)
    dim(ax, 35.0, gt[1] + math.sqrt(R * R - 21 ** 2), 75.7, "13.2 under the roof edge", -146, 110)
    note(ax, (-4, 50), (-146, 84), "hanger, cleat, magnet catch," + NL + "roof, end walls and their beam" + NL + "windows: no change")
    note(ax, (XP - 3, 0), (-146, -44), "2 floor holes 14 for the pegs:" + NL + "the only cut in the tub")
    note(ax, (62, 90), (100, 112), "roof ends 36 from the hanger:" + NL + "open above the can at its peak," + NL + "so nothing to jam against")
    note(ax, (gt[0] + 8, gt[1] + R - 1), (100, 84), "can top 69.3 at the peak")
    note(ax, (68, K.ZSILL_G + 0.3), (100, 20), "ledge rises 0.7 to the room now." + NL + "Turn it to fall to the room (green" + NL + "dashed), or the can rolls back in")
    note(ax, (56, K.ZSILL_G), (100, -8), "step 2.5 high, 21 in from the" + NL + "edge: already where the pegs" + NL + "need the lip")
    note(ax, (30, -20), (100, -44), "rounded hull under the floor:" + NL + "holes pass through it, pegs" + NL + "about 20 longer")
    ax.text(-146, -68, "Gondola as drawn in gondola_long.py, cut 20 off the centre line. Easier than the closed container: one part (the tub) changes.", fontsize=12.5, va="center",
            bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="none"), zorder=30)
    return done(fig)


def rows():
    p, r, t, s, fo = N["peg"], N["roof"], N["top"], N["shell"], N["force"]; sp = N["sprung_pegs"]; bf = N["bin_full"]["nominal_can"]["roof_clear"]
    A = [("FINAL DIMENSIONS", None),
         ("Floor", "Falls 2 deg to the wall. This is the gondola's floor; the seat is unchanged."),
         ("Lip", "Top 4.5 above the seat, 3.8 above the floor in front of it, 19 in from the front edge."),
         ("Ledge", "19 long, falls 2 deg to the room (the gondola's rises). Front edge 3.0 below the land, as now."),
         ("Pegs", "2 x M5 with dome nuts, 60 centres (was 72), 6 on the wall side of the can centre line, 89 from the wall."),
         ("Peg height", "Top %.1f above the floor at the bottom stop. The can tips at %.1f, so 2.0 spare. Adjust 4 up or down." % (p["set_above_floor_at_peg"], p["set_above_floor_at_peg"] - 2.0)),
         ("Inside height", "75.9 over the seat (was 68.0), 71.4 over the lip."),
         ("Opening height", "72.9 over the front edge: the full inside height, no header, 0.8 x 3 chamfer under the roof edge."),
         ("Roof", "1.8 thick. Top 25.9 above the hanger top (limit 26, gondola 26.2): 9.3 clear parked, 3.3 at the hard stop (rough room heights)."),
         ("Outside", "148 x 77 x 81. All detail is flush, so nothing is outside the gondola's outline. Nothing grows downward: floor underside as the gondola."),
         ("THE PUSH AT THE BOTTOM", None),
         ("Path", "Centre starts at 40.1, 33.1. Rolls 1.4 to the lip, then turns on the lip corner to the peak at 58.0, 37.6: 18 out and 4.4 up over 14.7 of travel."),
         ("Can top", "66.2 seated, 70.7 at the peak, 70.6 leaving under the roof edge. Roof underside 75.9."),
         ("Roof clearance", "5.2 at the peak. 2.7 worst (can 1 big, dent 1, print 0.5). Side play and peg setting do not change it: the lip top sets the peak. Earlier container: minus 1.2, it jammed."),
         ("Peg force", "%.1f N on both pegs, %.1f N with friction 0.3 (est.). The cart moment falls from 0.35 N.m as the pegs take the can." % (fo["peak_total_no_friction"], fo["peak_total_mu_0p3"])),
         ("Speed", "Can centre 1.2 to 1.5 x cart speed on the lip, about 5 x in the first 1 of roll (est.). 0.25 to 0.3 m/s at the bin stop (est.).")]
    Bc = [("OPTIONS LOOKED AT", None),
          ("a headroom", "Used. Roof underside raised 7.9. It is the only option that clears the peak."),
          ("b floor to room", "Not used. The lip hold falls from 3.8 to about 3.2 and a rebound off the pad runs straight at the lip."),
          ("c lip", "The peak is set by the lip top, and the lip top is tied to the land. A deeper seat behind it costs no headroom, so the lip is 3.8 and not 3."),
          ("d pegs", "Nearer the centre line saves 2.5 of peg rise and no headroom. Kept 6 off. Spacing 60 so a peg stays off the can neck."),
          ("e arched roof", "No gain. The tight spot is the flat front edge at the top hand-off."),
          ("f chamfer", "Used. Adds 0.6 at the top hand-off."),
          ("TRAVEL AND TOP HAND-OFF", None),
          ("Hold in travel", "The can sits between the pad and the 3.8 lip on a floor that falls to the wall. To leave it needs 0.27 m/s sideways (est.). The lift runs at 0.03 m/s."),
          ("Stop, catch", "A stop from 30 mm/s and the magnet click act along the rail, not across it. A knock has to exceed 0.035 g sideways to move the can off the pad."),
          ("Can on the land", "Top 73.0, roof 75.9: 2.9, and 3.5 least as it passes under the chamfer. 1.5 worst. Set the sill 2 to 4 below the land."),
          ("Bounce", "0.40 m/s at the pad, back at 0.20, needs 0.27 to climb out: energy ratio 1.9 (3 lip before: 1.6). All est. Bump on the cart about as the gondola, not re-run."),
          ("143 inside", "Same closed end walls as the gondola: 10.0 straight, 8.4 turned 3 deg, 7 needed. Unchanged."),
          ("Floor holes", "Under the seated can. The contact line bridges 7 at each hole. With the can 10 off centre its end is 14 past the hole."),
          ("SENSORS", None),
          ("Bin beam", "Unchanged, along the can axis in the bin sides."),
          ("Can aboard", "Needed: a jammed can would go back up unseen. Second beam on the same arms through a 12 hole in each end wall. The top beam bracket uses the same holes.")]
    Cc = [("JAM: THE PART GEOMETRY CANNOT FIX", None),
          ("Bin full", "The second can meets the first 0.6 short of the peak, cannot leave, and is lifted to the roof %.1f before the bottom stop (2.0 with a can 1 big)." % -bf["bottom stop"]),
          ("Rigid pegs", "Stall 108 N at 0.5 A at the pegs is 6.4 N.m, 120 % of the cart rating. 0.3 A: 72 %. 0.15 A: 36 %. The force also lifts the shell on its hook."),
          ("Sprung pegs", "Recommended. Each M5 peg slides in the bar on a spring, 4 N preload (push needs 1.6). Both pegs give %.0f N at most, %.1f N.m, %d %% of the rating, at any current (est.)." % (sp["max_force_total"], sp["moment"], sp["pct_of_rating"])),
          ("Firmware", "For the owner. A time limit alone does not limit force. With rigid pegs it needs a slow last 20 at 0.15 A and no descent while the bin beam is blocked. Not changed here."),
          ("PRINT (est.)", None),
          ("Material", "PLA as the gondola. ASA if the lift gets direct sun: dark red runs hotter than white."),
          ("Colours, AMS", "Dark red body, black corner castings, light grey door rods, white KITT LINES. All inlays are in the first 3 layers."),
          ("Orientation", "Body (floor, back, hook) on end, red only. Roof top face down. Two end walls outside face down. Joints as the gondola's end walls and roof."),
          ("Mass, time", "%.0f g shell (gondola 165 g), about 180 g with purge, 5 to 6 h. Magnet catch margin 1.6 to 2.4, as the gondola." % (s["mass_kg"] * 1000)),
          ("Back", "The gondola's back exactly: cleat hook, key ribs, M3 lock screw under its cap, foot tab on the hanger tail. Hanger and magnet pockets not touched."),
          ("SKI GONDOLA WITH THE SAME PEGS", None),
          ("Works", "Yes, and it is easier. The roof ends 36 from the hanger, so the can is open above at its peak: 13.2 under the roof edge, no jam, springs not needed."),
          ("Change", "Tub only: 2 floor holes and the ledge turned to fall to the room. The step (2.5 high, 21 in) can stay. No roof or opening change."),
          ("Unaffected", "End wall beam windows, magnet catch, hanger, roof, end walls, heights.")]
    return A, Bc, Cc


def wrap(d, s, font, wmax):
    out, cur = [], ""
    for wd in s.split(" "):
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=font) <= wmax: cur = t
        else: out.append(cur); cur = wd
    return out + [cur]


def table(d, x0, y0, wcol, draw=True):
    fb, fn = f(23, True), f(23); lab = 208; ymax = y0
    for col, rs in enumerate(rows()):
        yy = y0; xx = x0 + col * wcol
        for k, v in rs:
            if v is None:
                yy += 8
                if draw: d.text((xx, yy), k, font=f(25, True), fill=BLUE)
                yy += 36
            else:
                if draw: d.text((xx, yy), k, font=fb, fill=INK)
                for ln in wrap(d, v, fn, wcol - lab - 30):
                    if draw: d.text((xx + lab, yy), ln, font=fn, fill=INK)
                    yy += 29
                yy += 5
        ymax = max(ymax, yy)
    return ymax


def main():
    W, H1, H2 = 1180, 755, 700; top = 118
    TW = 3 * W + 40; xs = [10 + i * (W + 10) for i in range(3)]
    y1 = top + 44; y2 = y1 + H1 + 56; y3 = y2 + H2 + 56
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10))); TH = table(tmp, 22, y3, W + 10, False) + 20
    im = Image.new("RGB", (TW, TH), "white"); d = ImageDraw.Draw(im)
    d.text((24, 12), "Closed shipping container on the cart, with the peg catcher at the bottom", font=f(46, True), fill=INK)
    d.text((24, 72), "Concept check: geometry worked out in ccc_model.py; forces, speeds, mass and time are estimates; nothing printed or tested. Sizes in mm. Sections look along the can, wall on the left. "
                     "Heights are above the seat (where the seated can touches the floor).", font=f(22), fill=INK)
    heads = ["1  At the bottom: can leaving the container into the bin", "2  Section at the bottom: the can at 4 positions", "3  Section at the top hand-off"]
    for x, t in zip(xs, heads): d.text((x + 6, top), t, font=f(32, True), fill=BLUE)
    p, cam = D.shot(scene_bottom(), (500, -440, 250), (58, 8, 2), W, H1, 30); print("3d bottom", flush=True)
    D.tag(p, cam, (80, -40, Z0B + 2 * R), "can rolls out over the lip" + NL + "and down the ledge", 60, -235, f(22))
    D.tag(p, cam, (40, 0, RT), "closed roof: 5.2 over the" + NL + "can at its highest", -470, -170, f(22))
    D.tag(p, cam, (XW + 10, -48, 14), "catcher clamps on the" + NL + "C-beam sides, no wall holes", -335, -150, f(22))
    D.tag(p, cam, (XC, -B.YA1, ZC), "beam post on the arm: sees" + NL + "a can still in the cart", -395, 30, f(22))
    D.tag(p, cam, (XP, -B.YA1, -40), "sprung M5 pegs on a bar under" + NL + "the cart, up through the floor", -360, 150, f(22))
    D.tag(p, cam, (118, -B.YA1, CBIN[1]), "bin beam (unchanged)", 40, 250, f(22))
    D.tag(p, cam, (128, B.YA1 + 30, 54), "STOP pod (option)", -60, -110, f(22))
    im.paste(p, (xs[0], y1)); im.paste(panel_bottom(W, H1), (xs[1], y1)); im.paste(panel_top(W, H1), (xs[2], y1)); print("sections", flush=True)
    heads = ["4  Riding the rail, seen from the room, cart just below eye level", "From above: holes, lip, beams, and the can coming in off centre", "Compare: the ski gondola with the same pegs"]
    for x, t in zip(xs, heads): d.text((x + 6, y2 - 44), t, font=f(32, True), fill=BLUE)
    p, cam = D.shot(scene_ride(), (900, -560, 230), (14, 0, 22), W, H2, 15); print("3d ride", flush=True)
    D.tag(p, cam, (60, 30, RT), "KITT LINES in white," + NL + "flush in the roof", 150, -190, f(22))
    D.tag(p, cam, (30, -K.YE, 14), "door end: grey rods and black" + NL + "keepers in a 1.2 recess", -330, 190, f(22))
    D.tag(p, cam, (X1, 40, 22), "open on the room side only," + NL + "72.9 high; can seated inside", 80, 170, f(22))
    D.tag(p, cam, (XC, -K.YE, ZC), "beam hole 12", -330, -150, f(22))
    D.tag(p, cam, (0, -K.YE, RT - 3), "black corner castings, flush", -340, -200, f(22))
    im.paste(p, (xs[0], y2)); im.paste(panel_plan(W, H2), (xs[1], y2)); im.paste(panel_gondola(W, H2), (xs[2], y2))
    d.text((16, y3 - 44), "5  Numbers (est. marks an estimate)", font=f(32, True), fill=BLUE)
    table(d, 22, y3, W + 10)
    for x in xs:
        for yy, hh in ((y1, H1), (y2, H2)): d.rectangle((x, yy, x + W - 1, yy + hh - 1), outline=(150, 150, 150))
    im.save(HERE + "/closed_container_catcher.png"); print(im.size)


if __name__ == "__main__":
    main()
