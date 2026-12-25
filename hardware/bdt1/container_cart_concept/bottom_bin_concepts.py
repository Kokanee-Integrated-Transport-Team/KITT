"""Concept picture only: a fixed catcher (pegs, ramp, bin, stop) at the bottom of the wall lift, clamped on the C-beam sides.
Lead idea (owner's): holes in the cart floor, fixed M5 pegs from below push the can out. Comb and fin sweep kept small for comparison.
No print files, nothing checked; every number is an estimate.  Run: py -B bottom_bin_concepts.py"""
import sys, os, io, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image, ImageDraw
from manifold3d import CrossSection
import container_concept as C
D, M, G, Mm, box, rod_z, Manifold = C.D, C.M, C.G, C.Mm, C.box, C.rod_z, C.Manifold
rod_y, rod_x, plt = D.rod_y, G.rod_x, D.plt
X1, YE, YI, ZF, ZR, ZHT = C.X1, C.YE, C.YI, C.ZF, C.ZR, C.ZHT
XW = G.X_WALL; R = G.R; XC = G.XC
for n, c, sp, sh in (("shell", (0.07, 0.25, 0.50), 0.2, 25), ("bin", (0.72, 0.74, 0.77), 0.2, 25), ("wood", (0.72, 0.55, 0.33), 0.05, 10), ("tyre", (0.06, 0.06, 0.07), 0.1, 10),
                     ("cabg", (0.10, 0.38, 0.24), 0.3, 30), ("fixed", (0.98, 0.62, 0.05), 0.25, 30)):
    D.mat(n, D._s(c), sp, sh, 1)
INK, BLUE = D.INK, D.BLUE; f = D.font
# lead idea numbers (all estimates). x from the hanger face (wall is at -55.1), z from the cart floor at the bottom stop
XP, YP, PTOP = 34.3, 36.0, 12.0          # peg centre, half spacing, peg top above the cart floor at the bottom stop
XL, HL, ZE = 57.0, 3.0, 2.3              # lip position, lip height, front edge height (2 degree run-off)
HOLE = 14.0
XS = 118.0                               # can centre when seated in the bin
YA0, YA1 = 80.0, 86.0                    # side arms: 5.4 outside the shell corner castings (74.6)
PZ0, PZ1 = -12.7, 40.8                   # clamp pad on the beam side: rail s 75.3 to 128.8, where the pick-up sensor pads are now


def zs(z0): return 30.0 + z0             # seated can centre height for a bin ramp that starts at z0


def ext_y(pts, y0, y1):
    """xz profile (counter-clockwise) pushed along y."""
    return Manifold.extrude(CrossSection([pts]), y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0])


def prof(x0=80.0, z0=-3.0):
    """bin top: 2 degree ramp, 2 dip, 45 degree stop (the top can catcher pattern)."""
    s = z0 + 3.0
    top = [(x0, z0), (108, -4.0 + s), (114, -6.1 + s), (131.7, -6.1 + s), (152, 14.2 + s), (158, 14.2 + s)]
    return [(x0, -14 + s), (158, -14 + s)] + top[::-1]


def catcher(x0=80.0, z0=-3.0):
    """one assembly: bin tray, two side arms, clamp pads on the C-beam side faces, STOP pod on the +y arm."""
    grey = ext_y(prof(x0, z0), -YA0, YA0); heads = Manifold()
    for sg in (1, -1):
        a, b = sorted((sg * YA0, sg * YA1)); c, e = sorted((sg * 40.0, sg * YA1)); p, q = sorted((sg * 40.0, sg * 46.0))
        grey += box(-35, 158, a, b, -13, 21) + box(-35, -23, c, e, -13, 41) + box(XW + 2, -17, p, q, PZ0, PZ1)
        for z in (-3.0, 31.0): heads += rod_y(4.6, XW + 10, z, *sorted((sg * 46.0, sg * 48.5)))
    pod = box(88, 128, YA1, YA1 + 60, -6, 54); btn = rod_x(14, YA1 + 30, 24, 128, 140)
    return [(grey, "bin"), (heads, "steel"), (pod, "yellow"), (btn, "can")]


def fixed_room():
    return [Mm(M.wall(-260, 275, 330), "wall"), Mm(box(XW, XW + 54, -45, 45, -152, -98), "dark"), Mm(box(XW, XW + 46, -46, 46, -98, -80), "hanger")]


def shell_walls():
    return box(0, 2.5, -YE, YE, 0, 46) + box(0, X1, YI, YE, ZF, ZR - 4) + box(0, X1, -YE, -YI, ZF, ZR - 4)


def scene(kind):
    s = D.cart(wall=False, z=(-88.0, 215.0)) + fixed_room(); dz = 0.0; z0 = -3.0; steel = Manifold()
    if kind == "peg":
        z0 = ZE - 1.5
        sh = shell_walls() + box(0, X1, -YE, YE, ZF, 0) + ext_y([(XL, 0), (X1, 0), (X1, ZE), (XL, HL)], -YI, YI)
        fx = box(XP - 6, XP + 6, -YA1, YA1, -28, -16)
        for y in (-YP, YP):
            sh -= rod_z(HOLE / 2, XP, y, -5, 1); steel += rod_z(2.5, XP, y, -34, 8) + rod_z(4.6, XP, y, -16, -12) + rod_z(4.6, XP, y, -32, -28)
            fx += rod_z(4.3, XP, y, 5, 10) + rod_z(3.4, XP, y, 10, 11.2) + rod_z(2.2, XP, y, 11.2, 12)
    elif kind == "comb":
        dz = -12.0; z0 = -2.6; sh = shell_walls()
        for y in (-48, -24, 0, 24, 48): sh += box(0, X1, y - 5, y + 5, ZF, 0) + box(X1 - 3, X1, y - 5, y + 5, 0, 5)
        fx = Manifold()
        for y in (-60, -36, -12, 12, 36, 60): fx += ext_y([(8, -4.5), (84, -7.1), (84, -2.6), (8, 0)], y - 4, y + 4)
    else:
        sh = shell_walls() + box(0, X1, -YE, YE, ZF, 0) + box(X1 - 3, X1, -YE, YE, 0, 5)
        fx = box(6, 72, -YA1, YA1, -36, -30)
        for y in (-36, 36):
            sh -= box(3, 73, y - 5, y + 5, -5, 1); fx += ext_y([(6, -30), (72, -30), (72, 6), (6, 36)], y - 3, y + 3)
    s += [Mm(sh, "shell", (0, 0, dz)), Mm(M.HANGER, "hanger", (0, 0, dz)), Mm(fx, "fixed"), Mm(G.can_at(XS, zs(z0)), "can")] + [Mm(m, c) for m, c in catcher(80.0, z0)]
    if kind == "peg": s.append(Mm(steel, "steel"))
    return s


def port_scene():
    s = [Mm(box(-40, 260, -260, 260, -60, -52), "wall")]
    y0 = -110.0; tr = ext_y(prof(60.0, -3.0), y0 - 70, y0 + 70); wheels = Manifold()
    for x in (78, 100): wheels += rod_y(13, x, -27, y0 - 72, y0 - 62) + rod_y(13, x, -27, y0 + 62, y0 + 72)
    cab = box(160, 196, y0 - 40, y0 + 40, -14, 34) - box(180, 197, y0 - 34, y0 + 34, 12, 30); cabw = rod_y(13, 178, -27, y0 - 42, y0 - 32) + rod_y(13, 178, -27, y0 + 32, y0 + 42)
    s += [Mm(tr, "bin"), Mm(wheels + cabw, "tyre"), Mm(cab, "cabg"), Mm(box(180, 195.5, y0 - 34, y0 + 34, 12, 30), "dark"), Mm(G.can_at(XS, 27.0), "can", (0, y0, 0))]
    y1 = 110.0; pal = Manifold()
    for y in np.arange(-60, 61, 20.0): pal += ext_y([(60, -9), (150, -9), (150, -6.1), (114, -6.1), (108, -4), (60, -3)], y1 + y - 7, y1 + y + 7)
    for x in (62, 100, 142): pal += box(x, x + 8, y1 - 67, y1 + 67, -22, -9)
    for x in (62, 142): pal += box(x, x + 8, y1 - 67, y1 + 67, -30, -22)
    bol = Manifold()
    for y in (-45, 0, 45): bol += rod_z(6, 150, y1 + y, -6, 16) + rod_z(8, 150, y1 + y, 12, 16)
    s += [Mm(pal, "wood"), Mm(bol, "yellow"), Mm(G.can_at(XS - 7, 27.0), "can", (0, y1, 0))]
    return s


# ---------------------------------------------------------------- sketches
def can(ax, x, z, n, ghost=False, fs=20):
    ax.add_patch(plt.Circle((x, z), R, fc=(0.93, 0.75, 0.73) if ghost else (0.85, 0.16, 0.13), ec="#7a1010", lw=1.6, ls="--" if ghost else "-", zorder=5 if ghost else 6, alpha=1 if ghost else 0.92))
    ax.text(x - (16 if ghost else 0), z + (14 if ghost else 8), str(n), ha="center", va="center", fontsize=fs, fontweight="bold", color="white" if not ghost else "#7a1010", zorder=7)


def arr(ax, p0, p1, col="#00873c", rad=0.0):
    ax.annotate("", xy=p1, xytext=p0, arrowprops=dict(arrowstyle="-|>", color=col, lw=3.2, mutation_scale=24, connectionstyle="arc3,rad=%g" % rad), zorder=9)


def note(ax, xy, xt, s, ha="left", fs=12.5):
    ax.annotate(s, xy=xy, xytext=xt, fontsize=fs, ha=ha, va="center", arrowprops=dict(arrowstyle="-", color="#222", lw=1.0), bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#555", lw=0.8), zorder=10)


SH, FX, BN = "#2a5a9c", "#f2a216", "#c4c7cc"


def section(kind, w, h):
    fig = plt.figure(figsize=(w / 100, h / 100), dpi=100); ax = fig.add_axes([0.01, 0.01, 0.98, 0.98]); ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-75, 215); ax.set_ylim(-70, 132)
    P = lambda pts, fc, ec="#1e2228", z=3, **k: ax.add_patch(plt.Polygon(pts, closed=True, fc=fc, ec=ec, lw=1.2, zorder=z, **k))
    Rc = lambda x0, x1, z0, z1, fc, z=3, **k: P([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], fc, z=z, **k)
    Rc(-75, XW, -70, 132, "#d9d6cc", z=1); Rc(XW, XW + 40, -70, 132, "#b9bdc2", z=2); ax.text(XW + 20, 108, "C-beam", ha="center", fontsize=12, rotation=90)
    ax.text(-65, 118, "wall", ha="center", fontsize=12, rotation=90)
    dz = -12.0 if kind == "comb" else 0.0
    Rc(-8.7, 0, -40 + dz, ZHT + dz, "#8f9cb0", z=3); Rc(0, 2.5, dz, 46 + dz, SH, z=4)
    z0 = {"peg": ZE - 1.5, "comb": -2.6, "sweep": -3.0}[kind]; ZS = zs(z0)
    P(prof(80.0, z0), BN, z=4)
    if kind == "peg":
        P([(-35, -13), (158, -13), (158, 21), (-23, 21), (-23, 41), (-35, 41)], "none", ec="#555", z=8, ls=":")          # side arm, beyond the section
        Rc(XW + 2, -17, PZ0, PZ1, "none", z=8, ec="#555", ls=":")
        for z in (-3.0, 31.0): ax.add_patch(plt.Circle((XW + 10, z), 3.2, fc="#70747a", ec="k", lw=1, zorder=9))
        Rc(0, XP - 7, ZF, 0, SH, z=4); P([(XP + 7, ZF), (X1, ZF), (X1, ZE), (XL, HL), (XL, 0), (XP + 7, 0)], SH, z=4)
        up = 12.0; P([(0, up), (XL, up), (XL, up + HL), (X1, up + ZE), (X1, up - 2), (0, up - 2)], "none", ec=SH, z=4, ls="--")
        Rc(XP - 6, XP + 6, -28, -16, FX, z=3)
        Rc(XP - 2.5, XP + 2.5, -34, 8, "#9a9da3", z=5); Rc(XP - 4.6, XP + 4.6, -16, -12, "#70747a", z=6); Rc(XP - 4.6, XP + 4.6, -32, -28, "#70747a", z=6)
        ax.add_patch(plt.Circle((XP, 8), 4, fc=FX, ec="k", lw=1.2, zorder=7)); Rc(XP - 4, XP + 4, 4, 8, FX, z=7)
        can(ax, XC, up + R, 1, True); can(ax, XL, HL + R, 2); can(ax, XS, ZS, 3)
        ax.plot([XC, XC], [-8, 100], color="#7a1010", lw=1, ls="-.", zorder=8); ax.text(XC + 2, 97, "can centre line\nin the cart", fontsize=11, color="#7a1010", va="top")
        arr(ax, (16, 126), (16, 106), "#333"); ax.text(20, 118, "cart comes down\nthe last 12", fontsize=12.5, va="center")
        arr(ax, (52, 84), (70, 76), rad=-0.15); arr(ax, (84, 66), (112, 66), rad=-0.2)
        note(ax, (XP, 12), (-72, 84), "M5 screw, dome nut on top:\n6 on the wall side of the can\ncentre line, top 12 above the\ncart floor at the bottom stop", "left")
        note(ax, (XP - 5, -22), (-72, -42), "peg bar between the two arms,\nlock nuts, adjust 4 up or down", "left")
        note(ax, (XW + 10, -3), (-72, -62), "arm pad: 2 x M5 and T-nuts in the C-beam\nside slot, each side (dotted: arm beyond)", "left")
        note(ax, (XP + 6.5, -2), (-72, 52), "14 hole in the\nfloor, 8 dome", "left")
        note(ax, (XL, HL), (64, -40), "lip 3 high, 20 in from the\nedge, 2 deg run-off", "left")
        note(ax, (78.5, 1.5), (128, -24), "gap 3,\nstep down 1.5", "left")
        note(ax, (XS, ZS - 6), (153, 76), "break-beam along\nthe can axis, in\nthe bin sides", "left")
        note(ax, (144, 10), (150, -58), "2 deg ramp, 2 dip,\n45 deg stop", "left")
        note(ax, (XC + 8, 12 + 2 * R - 1), (82, 125), "dashed: cart and can when the pegs first touch", "left")
    elif kind == "comb":
        Rc(0, X1, ZF + dz, dz, SH, z=4); Rc(X1 - 3, X1, dz, dz + 5, SH, z=4)
        P([(8, -4.5), (84, -7.1), (84, -2.6), (8, 0)], FX, z=5)
        P([(0, 14), (0, 18), (X1 - 3, 18), (X1 - 3, 23), (X1, 23), (X1, 14)], "none", ec=SH, z=4, ls="--")
        can(ax, XC, 18 + R, 1, True); can(ax, XC + 4, R - 1.3, 2); can(ax, XS, ZS, 3)
        arr(ax, (XC - 12, 110), (XC - 12, 92), "#333"); ax.text(XC - 8, 102, "cart comes down", fontsize=12.5, va="center")
        arr(ax, (62, 72), (112, 66), rad=-0.15)
        note(ax, (30, -2), (-72, -52), "bin fingers (orange) stay still,\n2 deg down to the room", "left")
        note(ax, (60, -14), (62, -55), "cart fingers go on down 12\nbetween them", "left")
        note(ax, (X1 - 1.5, 23), (118, 112), "dashed: cart on the way down;\nturned-up tips are the 5 sill", "left")
    else:
        Rc(0, X1, ZF, 0, SH, z=4); Rc(X1 - 3, X1, 0, 5, SH, z=6)
        P([(6, -30), (72, -30), (72, 6), (6, 36)], FX, z=5); Rc(6, 72, -36, -30, FX, z=2)
        can(ax, XC, R + 26, 1, True); can(ax, 70.5, 39.5, 2); can(ax, XS, ZS, 3)
        arr(ax, (20, 126), (20, 108), "#333"); ax.text(24, 118, "cart comes down", fontsize=12.5, va="center")
        arr(ax, (88, 78), (114, 66), rad=-0.25)
        note(ax, (25, 20), (-72, -52), "two fixed sloped fins come up\nthrough slots in the floor", "left")
        note(ax, (X1 - 1.5, 5), (62, -55), "can is lifted over the 5 lip,\nthen drops about 8", "left")
    buf = io.BytesIO(); fig.savefig(buf, format="png", dpi=100, facecolor="white"); plt.close(fig); buf.seek(0)
    return Image.open(buf).convert("RGB")


def plan(w, h):
    """from above: cart floor with holes and lip, can in the middle and 10 off centre, the catcher on the C-beam sides."""
    fig = plt.figure(figsize=(w / 100, h / 100), dpi=100); ax = fig.add_axes([0.01, 0.01, 0.98, 0.98]); ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-178, 178); ax.set_ylim(178, -74)
    Rc = lambda y0, y1, x0, x1, fc, z=3, **k: ax.add_patch(plt.Polygon([(y0, x0), (y1, x0), (y1, x1), (y0, x1)], closed=True, fc=fc, ec=k.pop("ec", "#1e2228"), lw=1.2, zorder=z, **k))
    Rc(-178, 178, -74, XW, "#d9d6cc", z=1); Rc(-40, 40, XW, XW + 40, "#b9bdc2", z=2); Rc(-39, 39, -8.7, 0, "#8f9cb0", z=2)
    ax.text(-172, -65, "wall", fontsize=12, va="center"); ax.text(0, XW + 20, "C-beam", fontsize=12, ha="center", va="center")
    for s in (1, -1):
        a, b = sorted((s * YA0, s * YA1)); c, e = sorted((s * 40.0, s * YA1)); p, q = sorted((s * 40.0, s * 46.0))
        Rc(a, b, -35, 158, BN, z=3); Rc(c, e, -35, -23, BN, z=3); Rc(p, q, XW + 2, -17, BN, z=3)
        ax.plot([s * 40, s * 50], [XW + 10, XW + 10], color="k", lw=3, zorder=5)
    Rc(-YA0, YA0, 80, 158, BN, z=2); ax.plot([-YA0, YA0], [137, 137], color="#555", lw=1, zorder=3); ax.text(0, 148, "stop", ha="center", va="center", fontsize=11)
    Rc(-YA0, YA0, XP - 6, XP + 6, FX, z=2)
    Rc(YA1, YA1 + 60, 88, 128, "#f4c81a", z=3); ax.add_patch(plt.Polygon([(YA1 + 16, 128), (YA1 + 44, 128), (YA1 + 44, 140), (YA1 + 16, 140)], closed=True, fc="#c0201a", ec="k", zorder=4))
    Rc(-YE, YE, 0, X1, "#7d9cc8", z=3, alpha=0.8); Rc(-YE, -YI, 0, X1, SH, z=4); Rc(YI, YE, 0, X1, SH, z=4); Rc(-YE, YE, 0, 2.5, SH, z=4)
    Rc(-YI, YI, XL, X1, "#a9bfdf", z=4); ax.plot([-YI, YI], [XL, XL], color="k", lw=2.2, zorder=5)
    for s in (1, -1): ax.add_patch(plt.Circle((s * YP, XP), HOLE / 2, fc="white", ec="k", lw=1.4, zorder=5)); ax.add_patch(plt.Circle((s * YP, XP), 4, fc=FX, ec="k", lw=1, zorder=6))
    L = G.LCAN
    Rc(-L / 2, L / 2, XC - R, XC + R, (0.85, 0.16, 0.13), z=5, alpha=0.30, ec="#7a1010")
    Rc(-L / 2 + 10, L / 2 + 10, XC - R, XC + R, "none", z=5, ec="#7a1010", ls="--")
    Rc(-L / 2, L / 2, XS - R, XS + R, (0.85, 0.16, 0.13), z=5, alpha=0.30, ec="#7a1010"); ax.text(0, XS, "can in the bin", ha="center", va="center", fontsize=12, zorder=6)
    ax.text(0, XC + 12, "can in the cart", ha="center", va="center", fontsize=12, zorder=6)
    arr(ax, (0, 68), (0, 92))
    note(ax, (-YP, XP), (-174, 16), "2 floor holes 14 dia,\n72 centres, pegs 6 on\nthe wall side of the\ncan centre line", "left", 11.5)
    note(ax, (L / 2 + 6, XC + 28), (92, 30), "can 10 off centre\n(dashed): its end is 8\npast the hole edge", "left", 11.5)
    note(ax, (-50, XL), (-174, 72), "lip line, 3 high;\nledge slopes 2 deg\nto the room", "left", 11.5)
    note(ax, (-77.3, 60), (-174, 122), "arm 6 x 34, one each side,\n5 clear of the shell", "left", 11.5)
    note(ax, (-45, XW + 10), (-174, -30), "pad: 2 x M5 x 10 and\nT-nuts in the side slot,\nas the sensor brackets", "left", 11.5)
    note(ax, (YA1 + 30, 100), (92, 160), "STOP pod on the +y\narm (option)", "left", 11.5)
    note(ax, (60, XP + 3), (92, -30), "peg bar under the cart,\narm to arm (orange)", "left", 11.5)
    note(ax, (-40, 120), (-174, 164), "bin joins the arms in front", "left", 11.5)
    buf = io.BytesIO(); fig.savefig(buf, format="png", dpi=100, facecolor="white"); plt.close(fig); buf.seek(0)
    return Image.open(buf).convert("RGB")


T1 = ["Numbers for the pegs (all est.)",
      "Pegs: 2 x M5 screws up through a fixed bar, dome nuts on top (8",
      "across), lock nuts. 72 centres. 6 on the wall side of the can centre",
      "line, 89 from the wall. Tops 12 above the cart floor at the bottom",
      "stop, adjustable 4 up or down.",
      "Lip: 3 high (was 5), moved 20 in from the front edge, 2 deg run-off.",
      "A peg only tips the can over a lip that is within 33 (can radius) in",
      "front of the peg. A lip on the front edge is 40 from a wall-side",
      "peg: it cannot be cleared. Hence the lip moves in.",
      "Holding in travel: 3 is what the gondola has now. The can needs",
      "about 0.24 m/s to climb it; it rebounds off the pad at up to 0.19.",
      "Push: over the last 12 of travel. Can centre goes 17 out and 3 up,",
      "about 1.4 x cart speed (42 mm/s at 30 mm/s). The first 1 to 2 mm is",
      "quicker (about 5 x). A slow last 15 of travel is a firmware matter.",
      "After the lip: rolls 20 at 2 deg, gap 3, step 1.5, ramp 2 deg, dip 2.",
      "Fall about 5, no drop. 0.25 to 0.3 m/s at the stop (top today: 0.38).",
      "Floor holes 14 for an 8 dome: 3 all round for cart side play."]
T2 = ["Checks for the pegs (model positions, est.)",
      "Top hand-off: the lip is the sill, 3 below the land. The can crosses",
      "the ledge and settles 3 lower. It rolls along its length over the",
      "holes and cannot sag into a 14 hole. Not tested with a slow can.",
      "Can not taken, next one arrives: the bin holds one and there is 12",
      "between the two cans. In an open shell the second can is lifted,",
      "leans on the first and rolls out when that one is taken. Rule: do",
      "not lower the last 15 while the bin beam is blocked.",
      "Cart moment: the pegs push up on the can, not the cart. It falls",
      "from 0.355 N.m toward the empty cart as the can leaves. Under a",
      "roof the can jams: stall 108 N at the peg is about 6.4 N.m, 120 %",
      "of the rating. Open shells only (flat rack, open-top, half-height).",
      "Pegs and bar clear of: bottom mount and stop pads (in the channel,",
      "to 1032; pegs are in front of the hanger), motor cover (top 973,",
      "bar underside 1033), cart underside at 6 over-travel (6 above bar).",
      "Cart, hanger and shell pass between the arms over the full travel:",
      "shell 5 each side, hanger and plate 41 each side."]
T3 = ["ii  Comb or fork (alternative)",
      "Shell floor is 5 fingers, bin has 6 that pass between. Nothing moves.",
      "No drop: can set down at lift speed, rolls 2 deg, fall about 5,",
      "0.25 to 0.3 m/s (est.). Sill stays 5 (turned-up tips); top hand-off",
      "unchanged, the can rolls along the fingers.",
      "Against: the bin fingers are in the cart path. 3 side clearance, a",
      "shear point for a hand, and a clash at the finger tips at stall is",
      "about 11 N.m, twice the cart rating (est.). Open shells only.",
      "",
      "Tipping floor: ruled out by the owner (the cart is going down,",
      "not up, so pegs from below do the job with no hinge).",
      "",
      "Bin position, all ideas: can centre about 1092 above the floor,",
      "173 from the wall (in the cart 1094, 95). Bin front 213 from the",
      "wall at hip height: round the corners. Nothing is added above",
      "the shell."]
T4 = ["iii  Fixed sweep (alternative, weakest)",
      "A blade from the side cannot work: the wall side of the can is the",
      "hanger and beam. It has to come up through the floor, so it is the",
      "peg idea with long sloped fins, long slots and the 5 lip kept. The can",
      "is lifted over the lip and drops about 8: 0.45 to 0.5 m/s (est.).",
      "",
      "CATCHER: ONE ASSEMBLY ON THE C-BEAM SIDES (est.)",
      "Two arms 6 x 34, joined in front by the peg bar and the bin. Each",
      "pad: 2 x M5 x 10 and T-nuts in the rear side slot, rail s 75 to 129,",
      "where the pick-up sensor pads are now (they come off): 2 above",
      "the bottom mount cheek, 20 from the limit switch, 75 above the",
      "motor cover. Slides on the rail to set the height. No wall holes.",
      "Full can plus a 20 N hand on the bin front: 4.6 N.m at the pads,",
      "about 2 MPa in the arms, bin front sags 1 to 2. None of it reaches",
      "the cart. Break-beam sits in the bin sides.",
      "STOP pod: yes, move it onto the +y arm (shown). It stays beside",
      "the can at 1.1 m and needs no wall holes."]


def main():
    W, H3, HS = 900, 640, 630; top, foot = 120, 590
    im = Image.new("RGB", (4 * W + 50, top + 50 + H3 + HS + foot), "white"); d = ImageDraw.Draw(im)
    d.text((24, 14), "Fixed catcher at the bottom of the lift. Lead idea: pegs up through holes in the cart floor push the can out", font=f(44, True), fill=INK)
    d.text((24, 74), "Concept only, simple shapes, nothing checked, every number an estimate. Blue: cart shell (flat rack, open top). Orange: fixed parts that move the can. Grey: catcher clamped on the C-beam sides. Yellow box: STOP pod. Sections look along the can, wall on the left.", font=f(22), fill=INK)
    y3, ys, yt = top + 50, top + 50 + H3, top + 60 + H3 + HS
    xs = [10 + i * (W + 10) for i in range(4)]
    heads = ["i  Pegs through the floor (owner's idea, recommended)", "From above, and a port look for the bin", "ii  Comb or fork (alternative)", "iii  Fixed sweep (alternative)"]
    for x, t in zip(xs, heads): d.text((x + 6, top), t, font=f(33, True), fill=BLUE)
    p, cam = D.shot(scene("peg"), (470, -330, 560), (62, 14, -8), W, H3, 31); print("peg", flush=True)
    D.tag(p, cam, (XS, -30, zs(ZE - 1.5) + R), "can stops here,\noutside the cart path", 40, 130, f(22))
    D.tag(p, cam, (XP, -YP, 12), "M5 pegs up through\nthe floor holes", 60, -310, f(22))
    D.tag(p, cam, (XL + 8, 30, 3), "lip and ledge", -330, -60, f(22))
    D.tag(p, cam, (128, YA1 + 30, 54), "STOP pod on\nthe arm (option)", -20, -150, f(22))
    D.tag(p, cam, (XW + 10, -48, 14), "arm pad: M5 and T-nuts\nin the C-beam side slot", -200, 200, f(22))
    im.paste(p, (xs[0], y3)); im.paste(section("peg", W, HS), (xs[0], ys))
    im.paste(plan(W, H3), (xs[1], y3))
    p, cam = D.shot(port_scene(), (600, -470, 330), (100, 0, -5), W, HS, 31); print("port", flush=True)
    D.tag(p, cam, (100, -110 - 70, -5), "Truck trailer: the deck is the\nramp, the headboard is the stop", -60, 150, f(22))
    D.tag(p, cam, (150, 110 + 45, 16), "Quay pallet: slats are the\nrunners, bollards are the stop", -360, -230, f(22))
    im.paste(p, (xs[1], ys))
    for i, kind in ((2, "comb"), (3, "sweep")):
        p, cam = D.shot(scene(kind), (600, -470, 330), (55, 20, -12), W, H3, 31); print(kind, flush=True)
        if kind == "comb": D.tag(p, cam, (60, -36, -4), "bin fingers between\nthe cart fingers", 60, 190, f(22)); D.tag(p, cam, (XW + 54, -30, -125), "motor cover", -300, 40, f(22)); D.tag(p, cam, (XW + 10, -48, 14), "arm pad on the\nC-beam side", -260, -200, f(22))
        else: D.tag(p, cam, (30, -36, 22), "fin through\na floor slot", -230, 130, f(22))
        im.paste(p, (xs[i], y3)); im.paste(section(kind, W, HS), (xs[i], ys))
    for x in xs:
        d.rectangle((x, y3, x + W - 1, ys + HS), outline=(150, 150, 150)); d.line((x, ys, x + W - 1, ys), fill=(150, 150, 150))
    d.rectangle((xs[0] - 5, top - 6, xs[1] + W + 3, yt + foot - 14), outline=BLUE, width=4)
    for x, T in zip(xs, (T1, T2, T3, T4)):
        d.text((x + 8, yt + 4), T[0], font=f(28, True), fill=BLUE)
        for j, s in enumerate(T[1:]):
            cap = s.isupper() and len(s) > 10
            d.text((x + 8, yt + 44 + j * 30.5), s.capitalize() if False else s, font=f(24, cap), fill=BLUE if cap else INK)
    im.save(HERE + "/bottom_bin_concepts.png"); print(im.size)


if __name__ == "__main__":
    main()
