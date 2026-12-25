"""Concept picture only: six ways to put status lights on the break-beam holders of the bottom catcher. No print files, nothing checked,
every number an estimate.  Run: py -B lit_holder_ideas.py   (reads ../container_cart_concept and ../gondola_cart_mount, changes nothing there)"""
import sys, os, io
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
sys.path.insert(0, HERE + "/../container_cart_concept")
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import bottom_bin_concepts as B          # read only: scene parts of the catcher picture
D, M, G, Mm, box, rod_z, Manifold = B.D, B.M, B.G, B.Mm, B.box, B.rod_z, B.Manifold
rod_y, rod_x, plt, ext_y, prof = B.rod_y, B.rod_x, B.plt, B.ext_y, B.prof
X1, YE, YI, ZF, ZR, XW, R, XC = B.X1, B.YE, B.YI, B.ZF, B.ZR, B.XW, B.R, B.XC
XP, YP, XL, HL, ZE, HOLE, XS, YA0, YA1, PZ0, PZ1 = B.XP, B.YP, B.XL, B.HL, B.ZE, B.HOLE, B.XS, B.YA0, B.YA1, B.PZ0, B.PZ1
INK, BLUE = D.INK, D.BLUE; f = D.font
D.mat("lit", (0.25, 1.7, 0.45), 0.0, 5, 1); D.mat("litred", (1.7, 0.12, 0.08), 0.0, 5, 1); D.mat("sens", D._s((0.05, 0.05, 0.06)), 0.3, 30, 1)
Z0 = ZE - 1.5; ZS = B.zs(Z0)             # bin ramp start, seated can centre height
ZT = 44.0                                # top of the plain cheeks and arm posts
ZB = 33.0                                # cart-empty beam height (can centre in the cart at the bottom stop)
YC = 83.0                                # cheek centre line


def base():
    """wall, C-beam, cart with an open shell at the bottom stop, pegs, catcher with plain cheeks and arm posts, can in the bin."""
    s = D.cart(wall=False, z=(-88.0, 215.0)) + B.fixed_room()
    sh = B.shell_walls() + box(0, X1, -YE, YE, ZF, 0) + ext_y([(XL, 0), (X1, 0), (X1, ZE), (XL, HL)], -YI, YI) - rod_y(3.0, XC, ZB, -80, 80)
    fx = box(XP - 6, XP + 6, -YA1, YA1, -28, -16); grey = ext_y(prof(80.0, Z0), -YA0, YA0); heads = Manifold(); sens = Manifold()
    for y in (-YP, YP):
        sh -= rod_z(HOLE / 2, XP, y, -5, 1); fx += rod_z(4.3, XP, y, 5, 10) + rod_z(3.4, XP, y, 10, 12)
    for sg in (1, -1):
        a, b = sorted((sg * YA0, sg * YA1)); c, e = sorted((sg * 40.0, sg * YA1)); p, q = sorted((sg * 40.0, sg * 46.0))
        grey += box(-35, 158, a, b, -13, 21) + box(-35, -23, c, e, -13, 41) + box(XW + 2, -17, p, q, PZ0, PZ1)
        grey += box(XS - 18, XS + 18, a, b, 21, ZT) + box(XC - 14, XC + 14, a, b, 21, ZT)            # bin cheek, arm post
        for z in (-3.0, 31.0): heads += rod_y(4.6, XW + 10, z, *sorted((sg * 46.0, sg * 48.5)))
        o, o2 = sorted((sg * YA1, sg * (YA1 + 5)))
        sens += box(XS - 10, XS + 10, o, o2, ZS - 5, ZS + 5) + box(XC - 10, XC + 10, o, o2, ZB - 5, ZB + 5)
    return s + [Mm(sh, "shell"), Mm(M.HANGER, "hanger"), Mm(fx, "fixed"), Mm(heads, "steel"), Mm(grey, "bin"), Mm(sens, "sens"), Mm(G.can_at(XS, ZS), "can")]


def idea(n):
    """themed parts: list of (solid, material) and list of glow points (x, y, z, radius mm)."""
    P = []; gl = []; lit = Manifold(); body = Manifold(); dark = Manifold(); col = "bin"
    for sg in (1, -1):
        y = sg * YC; a, b = sorted((sg * YA0, sg * YA1))
        if n == 1:
            body += rod_z(2.6, XS, y, ZT, 62); lit += rod_z(5.2, XS, y, 62, 73); dark += rod_z(6.2, XS, y, 60.5, 62) + rod_z(6.2, XS, y, 73, 75) + rod_z(2.0, XS, y, 75, 79)
            gl.append((XS, y, 67.5, 13))
        elif n == 2:
            body += rod_z(2.2, XS + 14, y, ZT, 122); i0, i1 = sorted((y + sg * 3, y - sg * 24))
            dark += box(XS - 2, XS + 18, i0, i1, 120, 126); l0, l1 = sorted((y - sg * 5, y - sg * 22)); lit += box(XS, XS + 16, l0, l1, 118, 120)
            gl.append((XS + 8, y - sg * 13, 118, 16))
        elif n == 3:
            col = "yellow"; body += box(XS - 6, XS + 6, a, b, ZT, 112)
            if sg == 1:
                body += box(XS - 8, XS + 8, -YA1, YA1, 112, 122) + box(XS - 12, XS + 12, -18, 18, 122, 132); lit += box(XS - 4, XS + 4, -62, 62, 109, 112)
                gl += [(XS, yy, 109, 13) for yy in (-50, -25, 0, 25, 50)]
        elif n == 4:
            dark += rod_z(7.0, 150, y, 21, 35) + rod_z(8.6, 150, y, 39, 42) + rod_z(5.0, 150, y, 42, 44); lit += rod_z(8.0, 150, y, 35, 39)
            gl.append((150, y, 37, 13))
        elif n == 5:
            col = "white"; body += ext_y([(XS - 7, ZT), (XS + 7, ZT), (XS + 3, 96), (XS - 3, 96)], a, b) + box(XS - 20, XS + 20, y - 4, y + 4, 96, 100)
            for x in (XS - 15, XS + 15): lit += rod_y(7.0, x, 104, y - 2.5, y + 2.5); gl.append((x, y, 104, 12))
        else:
            i0, i1 = sorted((sg * (YA0 - 1.5), sg * YA0)); lit += box(XS - 18, XS + 18, i0, i1, 22, ZT); gl.append((XS, sg * YA0, 34, 20))
            if sg == 1:
                lit += box(151, 158.5, -YA0, YA0, Z0 + 17.2, Z0 + 20); gl += [(155, yy, Z0 + 19, 12) for yy in np.linspace(-66, 66, 7)]
    for m, c in ((lit, "lit"), (body, col), (dark, "dark")):
        if not m.is_empty(): P.append(Mm(m, c))
    return P, gl


EYE, TGT, FOV = (560, -400, 400), (72, 0, 34), 27


def glow(im, cam, pts):
    k = float(np.hypot(*np.subtract(D.proj(cam, (XS, 0, 60)), D.proj(cam, (XS, 0, 0))))) / 60.0            # px per mm near the bin
    lay = Image.new("RGB", im.size, (0, 0, 0)); d = ImageDraw.Draw(lay)
    for x, y, z, r in pts:
        px, py = D.proj(cam, (x, y, z)); rr = r * k; d.ellipse((px - rr, py - rr, px + rr, py + rr), fill=(40, 235, 95))
    lay = lay.filter(ImageFilter.GaussianBlur(9 * k))
    return ImageChops.screen(im, lay)


def beams(im, cam, first):
    d = ImageDraw.Draw(im); red = (225, 20, 20); L = G.LCAN / 2
    for a, b in (((XS, -YA0, ZS), (XS, -L, ZS)), ((XS, L, ZS), (XS, YA0, ZS))): d.line(D.proj(cam, a) + D.proj(cam, b), fill=red, width=3)
    p0, p1 = np.array(D.proj(cam, (XC, -YA0, ZB))), np.array(D.proj(cam, (XC, YA0, ZB)))
    for t in np.arange(0, 1, 0.06): d.line(tuple(p0 + (p1 - p0) * t) + tuple(p0 + (p1 - p0) * (t + 0.036)), fill=red, width=3)
    if first:
        D.tag(im, cam, (XS, -72, ZS), "BIN beam, along the can axis\n(blocked: can ready)", -330, 150, f(21))
        D.tag(im, cam, (XC, 20, ZB), "CART-EMPTY beam through holes\nin the cart end walls (dashed)", -40, -215, f(21))
        D.tag(im, cam, (XC, -(YA1 + 5), ZB), "sensors in plain cheeks and\narm posts, same in all six", -270, -250, f(21))


CAP = [("1  Harbour channel markers",
        "A short post with a lantern top on each bin cheek, 35 above the cheek (est.).",
        "Bin beam in the cheeks, cart beam in the arm posts. 1 pixel in each lantern.",
        "Pro: port look, red and green sides at idle. Con: idle red reads as keep clear."),
       ("2  Yard light masts",
        "A slim mast on each cheek, 82 above the cheek (est.), floodlight head over the can.",
        "Beams as in 1. 2 pixels in each head, facing down, shaded from the sensors.",
        "Pro: lights the can in the state colour. Con: tallest parts, easy to knock."),
       ("3  Mini gantry over the bin",
        "Two crane legs on the cheeks and a cross beam 45 above the can (est.).",
        "Bin beam in the legs at can centre height. Strip of 6 pixels under the beam.",
        "Pro: best port look, even light. Con: the beam is in the way of a hand from above."),
       ("4  Mooring bollards",
        "Stubby bollards on the bin front corners, 23 high (est.), lit ring under the cap.",
        "Beams stay in the plain cheeks and arm posts. 1 pixel under each ring.",
        "Pro: lowest, nothing above the can. Con: smallest lit area, a hand can hide it."),
       ("5  Ski lift towers (mountain theme)",
        "A small lift tower on each cheek, 67 above the cheek (est.), two lit sheaves.",
        "Beams as in 1. 1 pixel in the crossarm behind each sheave, 2 per tower.",
        "Pro: matches the mountain and the earlier towers. Con: wrong if the port is chosen."),
       ("6  Plain lit bin",
        "No posts. A clear strip on the bin front edge and the inside cheek faces glow.",
        "Beams in the cheeks and arm posts. 6 pixels in the front edge, 2 in each cheek.",
        "Pro: hand fully clear, most lit area. Con: cheek pixels sit next to the receiver.")]


def construction(w, h):
    fig = plt.figure(figsize=(w / 100, h / 100), dpi=100)
    P = lambda ax, pts, fc, ec="#1e2228", z=3, **k: ax.add_patch(plt.Polygon(pts, closed=True, fc=fc, ec=ec, lw=1.2, zorder=z, **k))
    Rc = lambda ax, x0, x1, z0, z1, fc, z=3, **k: P(ax, [(x0, z0), (x1, z0), (x1, z1), (x0, z1)], fc, z=z, **k)
    def note(ax, xy, xt, s, ha="left"):
        ax.annotate(s, xy=xy, xytext=xt, fontsize=12.5, ha=ha, va="center", arrowprops=dict(arrowstyle="-", color="#222", lw=1.0), bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#555", lw=0.8), zorder=10)
    # ---- left: section through one bin cheek, seen from the room. y out from the can, z up from the arm top
    ax = fig.add_axes([0.005, 0.01, 0.49, 0.9]); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-62, 78); ax.set_ylim(-16, 62)
    ax.set_title("A  Section through a bin cheek (seen from the room)", fontsize=15, fontweight="bold", color="#0a3a8a", loc="left")
    Rc(ax, -62, -20, -4, 32, "#d9302a", z=2, alpha=0.85); ax.text(-41, 22, "can end", ha="center", va="center", fontsize=13, color="white", zorder=5)
    ax.text(-41, 4, "IR beam to the other\ncheek, 160 apart", ha="center", va="center", fontsize=11.5, color="white", zorder=5)
    P(ax, [(0, -12), (14, -12), (14, 4), (4, 4), (4, 15.4), (14, 15.4), (14, 26), (11, 26), (11, 24.2), (3, 24.2), (3, 26), (0, 26), (0, 11.5), (4, 11.5), (4, 8.1), (0, 8.1)], "#c4c7cc")
    Rc(ax, 5, 13, 5, 14.6, "#222428", z=4); Rc(ax, 1.2, 5, 8.4, 11.2, "#5a2030", z=4)                    # sensor body, 3 mm receiver
    Rc(ax, 14, 15.2, 2, 17.5, "#8f9cb0", z=4)                                                           # pocket lid
    ax.plot([-20, 1.2], [9.8, 9.8], color="#e01414", lw=1.6, zorder=6)
    Rc(ax, 3.2, 10.8, 24.2, 25.0, "#1c6b35", z=5); Rc(ax, 4.5, 9.5, 25.0, 26.6, "#f4f4f0", z=5)          # strip pad, pixel
    P(ax, [(-2.2, 20), (-2.2, 40), (16.2, 40), (16.2, 20), (14.2, 20), (14.2, 38.2), (-0.2, 38.2), (-0.2, 20)], "#f2a216", z=4)   # themed cap skirt
    Rc(ax, -0.2, 14.2, 37.2, 38.2, "#ffffff", z=5); Rc(ax, 1, 13, 40, 50, "#b9f5c8", z=3); ax.text(7, 45, "theme", ha="center", va="center", fontsize=11)
    for dx in (-3.5, 0, 3.5): ax.annotate("", xy=(7 + dx * 1.6, 36.6), xytext=(7 + dx * 0.4, 27.2), arrowprops=dict(arrowstyle="-|>", color="#18a548", lw=1.6), zorder=6)
    ax.plot([10.8, 12.5, 12.5, 16.8, 16.8], [24.6, 24.6, 19, 19, -12], color="#1a56c8", lw=2.2, zorder=7)
    ax.plot([13, 16.8], [10, 10], color="#1a56c8", lw=2.2, zorder=7)
    note(ax, (9, 10), (28, 2), "IR sensor half, 20 x 10 body,\nin a 30 x 10.6 pocket open\non the outer face (as before)")
    note(ax, (2, 10.6), (-60, 48), "3.4 hole, 4 deep: the receiver sits\nback from the face, light from\nthe side cannot reach it", "left")
    note(ax, (7, 20), (28, 16), "BAFFLE: solid cheek, 8.6 thick (est.),\nbetween the pixel and the receiver")
    note(ax, (7, 25.8), (28, 29), "WS2812 pixel on its 10 pad,\nin a 1.8 recess in the cheek top")
    note(ax, (7, 37.7), (28, 41), "DIFFUSER: white wall 0.8,\n10 to 12 above the pixel (est.)")
    note(ax, (12.5, 48), (28, 53), "THEMED CAP: push fit over the cheek top.\nLantern, bollard, tower or flat lid")
    note(ax, (16.8, -5), (28, -11), "wires down a groove under the lid")
    note(ax, (3, -8), (-60, -11), "plain rigid cheek, part of the\ncatcher: alignment is set once", "left")
    # ---- right: side view, wall on the left
    ax = fig.add_axes([0.505, 0.01, 0.49, 0.9]); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-80, 250); ax.set_ylim(-78, 106)
    ax.set_title("B  Side view of one arm: wire path", fontsize=15, fontweight="bold", color="#0a3a8a", loc="left")
    Rc(ax, -80, XW, -78, 106, "#d9d6cc", z=1); Rc(ax, XW, XW + 40, -78, 106, "#b9bdc2", z=2); ax.text(-68, 90, "wall", fontsize=12, rotation=90); ax.text(XW + 20, 82, "C-beam", fontsize=12, rotation=90, ha="center")
    P(ax, [(-35, -13), (158, -13), (158, 21), (XS + 18, 21), (XS + 18, ZT), (XS - 18, ZT), (XS - 18, 21), (XC + 14, 21), (XC + 14, ZT), (XC - 14, ZT), (XC - 14, 21), (-23, 21), (-23, 41), (-35, 41)], "#c4c7cc", z=3)
    Rc(ax, XW + 2, -17, PZ0, PZ1, "#a9adb3", z=4)
    for x, z in ((XS, ZS), (XC, ZB)): Rc(ax, x - 10, x + 10, z - 5, z + 5, "#222428", z=5); ax.add_patch(plt.Circle((x, z), 2.2, fc="#e01414", ec="k", lw=0.8, zorder=6))
    for x in (XS, XC): Rc(ax, x - 20, x + 20, ZT - 5, ZT + 12, "#f2a216", z=4); Rc(ax, x - 5, x + 5, ZT, ZT + 2, "#f4f4f0", z=6)
    ax.add_patch(plt.Circle((XS, ZS), R, fc="none", ec="#a01010", lw=1.4, ls="--", zorder=7))
    wx = [XS, XS, XC, XC, XC, -28, -28, XW + 20, XW + 20]; wz = [ZT, 14, 14, ZT, 14, 14, 4, 4, -78]
    ax.plot(wx, wz, color="#1a56c8", lw=2.6, zorder=8)
    note(ax, (XS + 12, ZT + 8), (150, 92), "themed cap and pixel\non the bin cheek")
    note(ax, (XC + 6, ZT + 10), (48, 96), "same cap on the arm post\n(or a flat lid, no pixel)")
    note(ax, (XS + 2, ZS), (170, 62), "BIN beam")
    note(ax, (XC + 2, ZB), (-10, -36), "CART-EMPTY beam,\n78 nearer the wall (model)")
    note(ax, (80, 14), (60, -58), "groove along the outer face of the arm under a\nclip-on cover: 3 pixel wires (5 V, data, ground)\nplus 3 sensor wires each pair")
    note(ax, (XW + 20, -40), (-76, -66), "down the C-beam side slot\nto the controller", "left")
    note(ax, (150, 3), (170, 20), "pixel data crosses to\nthe other side under\nthe bin: one chain")
    buf = io.BytesIO(); fig.savefig(buf, format="png", dpi=100, facecolor="white"); plt.close(fig); buf.seek(0)
    return Image.open(buf).convert("RGB")


NOTES = ["Recommended construction (all est.)",
         "1. The four sensor pockets stay in the plain grey cheeks and arm",
         "    posts, printed as one piece with the catcher. Beam alignment",
         "    is set once and no theme part touches it.",
         "2. One pixel sits in a recess on top of each cheek. The solid cheek",
         "    under it is the baffle. The receiver is also 4 back in its hole.",
         "3. The themed piece is a white or clear cap that pushes on over",
         "    the pixel: lantern, bollard, tower or flat lid. Swap the cap to",
         "    change port to mountain. No wires in the cap.",
         "4. Put the two receivers on opposite sides (bin receiver left, cart",
         "    receiver right) so each emitter faces only its own receiver.",
         "5. Wires: groove on the outer arm face, into the C-beam side slot.",
         "States: red = cart moving, keep clear. Green = can ready.",
         "Dim white = idle. Flashing = fault. Idea 1 breaks this at idle."]


def main():
    W, HP, HC, top, HF = 900, 620, 150, 118, 660
    im = Image.new("RGB", (3 * W + 40, top + 2 * (HP + HC) + HF + 20), "white"); d = ImageDraw.Draw(im)
    d.text((20, 12), "Through-beam holders with status lights: six ideas for the bottom catcher", font=f(44, True), fill=INK)
    d.text((20, 70), "Concept only, simple shapes, nothing checked, every number an estimate. Shown in the green state (can ready to take). Red line: IR beam. Black blocks: sensor halves. Sizes in mm.", font=f(22), fill=INK)
    bs = base(); print("base", flush=True)
    for i in range(6):
        parts, gl = idea(i + 1); p, cam = D.shot(bs + parts, EYE, TGT, W, HP, FOV); p = glow(p, cam, gl); beams(p, cam, i == 0); print(i + 1, flush=True)
        x, y = 10 + (i % 3) * (W + 10), top + (i // 3) * (HP + HC)
        im.paste(p, (x, y)); d.rectangle((x, y, x + W - 1, y + HP + HC - 8), outline=(150, 150, 150))
        d.rectangle((x, y, x + 20 + d.textlength(CAP[i][0], font=f(30, True)), y + 44), fill=(255, 255, 255), outline=(150, 150, 150)); d.text((x + 10, y + 5), CAP[i][0], font=f(30, True), fill=BLUE)
        for j, s in enumerate(CAP[i][1:]): d.text((x + 10, y + HP + 8 + j * 43), s, font=f(22), fill=INK)
    yf = top + 2 * (HP + HC) + 4
    d.rectangle((10, yf, 3 * W + 29, yf + HF), outline=BLUE, width=4)
    d.text((24, yf + 8), "7  Recommended construction: sensors in a plain rigid cheek, the lit themed piece is a separate cap", font=f(30, True), fill=BLUE)
    im.paste(construction(1990, HF - 60), (16, yf + 52))
    x = 2030
    for j, s in enumerate(NOTES): d.text((x, yf + 60 + j * 40), s, font=f(26 if j == 0 else 22, j == 0 or j >= 12), fill=BLUE if j == 0 else INK)
    im.save(HERE + "/lit_holder_ideas.png"); print(im.size)


if __name__ == "__main__":
    main()
