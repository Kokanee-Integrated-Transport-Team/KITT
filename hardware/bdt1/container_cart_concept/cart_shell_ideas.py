"""Concept picture only: six cart shells on the same hanger, compared for how easily a hand gets the can. No print files.
Same camera and scale as container_cart_options.png (panels are crops of the same view).  Run: py cart_shell_ideas.py"""
import sys, os, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image, ImageDraw
import container_concept as C
D, M, G, Mm, box, rod_z, Manifold = C.D, C.M, C.G, C.Mm, C.box, C.rod_z, C.Manifold
rod_y = D.rod_y
X1, YE, YI, ZF, ZR, ZHT = C.X1, C.YE, C.YI, C.ZF, C.ZR, C.ZHT
XC, ZC = G.XC, G.ZC
for n, c, sp, sh in (("frame", (0.86, 0.87, 0.88), 0.3, 30), ("cabw", (0.95, 0.93, 0.86), 0.2, 25), ("glass", (0.10, 0.22, 0.32), 0.7, 70), ("cblue", (0.07, 0.25, 0.50), 0.2, 25),
                     ("cgreen", (0.10, 0.38, 0.24), 0.2, 25), ("corange", (0.85, 0.36, 0.08), 0.2, 25)):
    D.mat(n, D._s(c), sp, sh, 1)
GREEN = (0, 135, 60)


def castings(zt):
    m = Manifold()
    for sx in (0, X1 - 8):
        for sy in (-YE - 0.6, YE - 8 + 0.6):
            for z in (ZF - 0.5, zt - 6 + 0.6): m += box(sx - (0.6 if sx == 0 else -0.6), sx + 8 + (0.6 if sx else -0.6), sy, sy + 8, z, z + 6)
    return m


def beam_hole(): return rod_y(7.0, XC, ZC, -YE - 2, YE + 2)


def tub(h, col, back=None, lip=5.0):
    """floor, back wall, two end walls of height h, low lip on the room side."""
    back = h if back is None else back
    m = box(0, X1, -YE, YE, ZF, 0) + box(0, 2.5, -YE, YE, 0, back) + box(0, X1, YI, YE, 0, h) + box(0, X1, -YE, -YI, 0, h) + box(X1 - 3, X1, -YE, YE, 0, lip)
    for y in np.arange(-63, 64, 7.0): m += box(2.5, 3.7, y - 1.8, y + 1.8, 2, back - 2)
    return [(m - beam_hole(), col), (castings(h), "dark")]


def spreader_frame():
    z0 = ZR + 1.2; z1 = z0 + C.SP_T
    yel = box(28, 46, -YE + 8, YE - 8, z0, z1); dark = Manifold()
    for s in (1, -1):
        y0, y1 = (YE - 9, YE) if s > 0 else (-YE, -YE + 9)
        for i, x in enumerate(np.arange(8.0, 69.0, 6.1)):
            b = box(x, min(x + 6.1, 69.0), y0, y1, z0, z1)
            if i % 2: dark += b
            else: yel += b
        for x0 in (0.0, 69.0): dark += box(x0, x0 + 8, y0 - (0.5 if s < 0 else 0), y1 + (0.5 if s > 0 else 0), z0 - 0.6, z1 + 0.4)
    return [(yel, "yellow"), (dark, "dark")], z1


def flat_rack():
    p = tub(ZR, "cblue", back=46.0)
    for y in np.arange(-56, 57, 16.0): p.append((box(X1 - 0.5, X1 + 0.8, y - 3, y + 3, ZF + 0.5, -0.5), "dark"))      # stake pockets
    s, z1 = spreader_frame()
    return p + s, z1


def open_top(): return tub(ZR - 4, "cgreen"), ZR - 4
def half_height(): return tub(38.0, "corange"), 38.0


def tank_frame():
    f = box(0, X1, -YE, YE, ZF, 0) + box(X1 - 3, X1, -YE, YE, 0, 5) + box(0, 2.5, -YE, YE, 0, 30)                    # floor, lip, low back plate on the hanger
    f += box(0, 6, -YE, YE, ZR - 6, ZR)                                                                              # back top rail only: a front one would block the roll-in
    for s in (1, -1):
        y0, y1 = (YI - 1.5, YE) if s > 0 else (-YE, -YI + 1.5)
        f += box(0, 6, y0, y1, 0, ZR) + box(X1 - 6, X1, y0, y1, 0, ZR) + box(0, X1, y0, y1, ZR - 6, ZR)
        L = math.hypot(X1 - 6, ZR - 6); a = math.degrees(math.atan2(ZR - 6, X1 - 6))
        for sg in (1, -1):                                                                                           # X brace in each end frame
            f += box(-L / 2, L / 2, y0, y1, -2, 2).rotate([0, -sg * a, 0]).translate([X1 / 2, 0, (ZR - 3) / 2])
    walk = box(8, 30, -40, 40, ZR - 1.5, ZR)
    return [(f, "frame"), (castings(ZR), "dark")], ZR


def crane_cab():
    w = box(0, X1, -YE, YE, ZF, 0) + box(0, 2.5, -YE, YE, 0, ZR - 4) + box(X1 - 3, X1, -YE, YE, 0, 5)
    w += box(0, X1 + 7, -YE, YE, ZR - 4, ZR)                                                                         # roof with a visor over the open front
    gl = Manifold()
    for s in (1, -1):
        y0, y1 = (YI, YE) if s > 0 else (-YE, -YI)
        w += box(0, X1, y0, y1, 0, ZR - 4) - box(10, X1 - 8, y0 - 1, y1 + 1, 26, ZR - 12)
        gl += box(10, X1 - 8, y0 + 0.8, y1 - 0.8, 26, ZR - 12)
    for y in (-YI, 0.0, YI - 3): w += box(X1 - 3, X1, y, y + 3, 52, ZR - 4)                                          # stub window posts under the visor
    hz = box(4, X1 + 7, -YE, YE, ZR - 4.4, ZR - 3.6)
    lamp = box(X1 + 1, X1 + 6, -60, -48, ZR - 7, ZR - 4) + box(X1 + 1, X1 + 6, 48, 60, ZR - 7, ZR - 4)
    return [(w, "cabw"), (gl, "glass"), (lamp, "yellow"), (box(0, X1, -YE - 0.3, YE + 0.3, 8, 13), "yellow")], ZR


def closed():
    return [(m, c) for m, c in C.container()], ZR


def arrow(d, cam, p0, p1, col=GREEN, w=9):
    x0, y0 = D.proj(cam, p0); x1, y1 = D.proj(cam, p1); d.line((x0, y0, x1, y1), fill=col, width=w)
    a = math.atan2(y1 - y0, x1 - x0)
    d.polygon([(x1 + 16 * math.cos(a), y1 + 16 * math.sin(a))] + [(x1 + 22 * math.cos(a + s), y1 + 22 * math.sin(a + s)) for s in (2.4, -2.4)], fill=col)


FRONT = ((150, 0, 34), (86, 0, 34)); TOP = ((XC, 0, 140), (XC, 0, 76)); TOPF = ((70, 0, 130), (52, 0, 74))
ROWS = [
    ("1  Flat rack under a spreader frame", flat_rack, 2, [FRONT],
     ["Hand: from the front, the full 66 high opening", "Pro: fingers go over and under the can", "Con: spreader beam covers the top; ends print tall and thin"]),
    ("2  Open-top container", open_top, 2, [FRONT, TOP],
     ["Hand: from above or from the front", "Pro: grab the can like off a shelf; lowest full wall", "Con: no roof for the name; plain box look"]),
    ("3  Half-height container", half_height, 1, [FRONT, TOP],
     ["Hand: from above; top half of the can is clear", "Pro: easiest grab; least plastic", "Con: hanger shows 14 above it; can 28 above the walls"]),
    ("4  Tank container frame, can is the tank", tank_frame, 2, [FRONT, TOPF],
     ["Hand: from the front or above, between the end frames", "Pro: can label is the show; open all round", "Con: thin frame members; braces are the only end stop"]),
    ("5  Crane operator cab", crane_cab, 0, [FRONT],
     ["Hand: front only, under the visor, 63 high", "Pro: explains why it hangs from the crane", "Con: roof 2 over the can: roll or drag it out, no grip"]),
    ("6  Closed container (from before)", closed, 0, [FRONT],
     ["Hand: front only, 63 high opening for a 66 can", "Pro: most like a real container", "Con: no room for fingers over the can: hardest to grab"]),
]
BADGE = {2: ("EASY TO GRAB", GREEN), 1: ("EASIEST TO GRAB", GREEN), 0: ("HARD TO GRAB", (170, 40, 30))}


def main():
    W, Hh = 1040, 1000; cx0, cy0, cw, ch = 60, 170, 940, 760; top, foot = 130, 232
    f = D.font; INK, BLUE = D.INK, D.BLUE
    im = Image.new("RGB", (3 * cw + 40, top + 2 * (ch + foot) + 10), "white"); d = ImageDraw.Draw(im)
    d.text((24, 14), "Cart shell ideas: which ones let a hand get the can", font=f(46, True), fill=INK)
    d.text((24, 74), "Concept only, simple shapes, nothing checked. Same hanger, same camera and scale as container_cart_options.png. Room side is toward the viewer. Green arrows: where the hand comes from.", font=f(24), fill=INK)
    for i, (t, fn, grade, arrs, lines) in enumerate(ROWS):
        parts, ztop = fn()
        s = [Mm(M.HANGER, "hanger"), Mm(G.can_at(), "can"), Mm(D.MAG, "steel")] + D.cart(z=(-190.0, 215.0)) + [Mm(m, c) for m, c in parts]
        p, cam = D.shot(s, (560, -400, 320), (22, 0, 28), W, Hh, 27); print(t, flush=True)
        dp = ImageDraw.Draw(p)
        for a in arrs: arrow(dp, cam, *a)
        p = p.crop((cx0, cy0, cx0 + cw, cy0 + ch))
        x = 10 + (i % 3) * (cw + 10); y = top + (i // 3) * (ch + foot)
        im.paste(p, (x, y))
        bt, bc = BADGE[grade]; bw = d.textlength(bt, font=f(28, True))
        d.rounded_rectangle((x + cw - bw - 44, y + 14, x + cw - 14, y + 62), 8, fill=bc); d.text((x + cw - bw - 29, y + 22), bt, font=f(28, True), fill="white")
        d.text((x + 6, y + ch + 8), t, font=f(34, True), fill=BLUE)
        hz = ztop - ZF; ab = ztop - ZHT
        size = "Outside 148 x 77 x %.0f high; top %s the hanger top" % (hz, ("%.0f above" % ab) if ab >= 0 else ("%.0f below" % -ab))
        if fn is crane_cab: size = "Outside 148 x 84 x %.0f high; top %.0f above the hanger top" % (hz, ab)
        for j, sx in enumerate([size] + lines): d.text((x + 6, y + ch + 54 + j * 36), sx, font=f(26), fill=INK)
    im.save(HERE + "/cart_shell_ideas.png"); print(im.size)


if __name__ == "__main__":
    main()
