"""Concept picture only: two container shells on the same cart hanger as the gondola. No print files.  Run: py container_concept.py"""
import sys, os
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
sys.path.insert(0, HERE + "/../gondola_cart_mount")
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import cm_draw as D                      # read only: renderer, cart, gondola
M, G, Mm, box, rod_z, Manifold = D.M, D.G, D.Mm, D.box, D.rod_z, D.Manifold
for n, c, sp, sh in (("cred", (0.55, 0.10, 0.08), 0.2, 25), ("yellow", (0.98, 0.78, 0.05), 0.25, 30), ("dark", (0.13, 0.13, 0.14), 0.2, 25), ("letter", (0.97, 0.97, 0.95), 0.1, 20)):
    D.mat(n, D._s(c), sp, sh, 1)

# shell envelope: same back face (x = 0), same length and depth as the gondola, can floor at z = 0
X1, YE, YI = 77.0, 74.0, 71.5
ZF, ZR = -4.0, 72.0                      # underside of floor, top of roof (can top is 66.2)
ZHT = D.ZHT                              # hanger top face, 51.8
SP_T, HB_T, CABLE, TR_T = 4.4, 6.0, 14.0, 8.0     # spreader frame, headblock, cable length, trolley block


def text_solid(s, x_top, x_h, z0, t=1.0):
    """raised letters on the roof, read from the room side: text runs along +y, letter tops toward the wall."""
    f = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 60); bb = f.getbbox(s)
    im = Image.new("L", (bb[2] - bb[0] + 4, bb[3] - bb[1] + 4), 0); ImageDraw.Draw(im).text((2 - bb[0], 2 - bb[1]), s, font=f, fill=255)
    a = np.array(im) > 128; px = x_h / a.shape[0]; w = a.shape[1] * px; parts = []
    for r in range(a.shape[0]):
        row = a[r]; c = 0
        while c < len(row):
            if row[c]:
                c0 = c
                while c < len(row) and row[c]: c += 1
                parts.append(box(x_top + r * px, x_top + (r + 1) * px, -w / 2 + c0 * px, -w / 2 + c * px, z0, z0 + t))
            else: c += 1
    return Manifold.compose(parts), w


def container():
    red = box(0, X1, -YE, YE, ZF, 0) + box(0, X1, -YE, YE, ZR - 4, ZR) + box(0, 2.5, -YE, YE, 0, ZR - 4)          # floor, roof, back
    red += box(0, X1, YI, YE, 0, ZR - 4) + box(0, X1, -YI - 1.0, -YI, 0, ZR - 4)                                    # far end, door panel (recessed 1.5)
    red += box(0, 4, -YE, -YI, 0, ZR - 4) + box(X1 - 4, X1, -YE, -YI, 0, ZR - 4)                                    # door frame posts
    red += box(X1 - 3, X1, -YE, YE, 0, 5.0)                                                                         # low sill on the open side
    for y in np.arange(-70, 71, 7.0):
        red += box(2.5, 3.7, y - 1.8, y + 1.8, 2, ZR - 6)                                                           # corrugation, inside of the back wall
        red += box(3, 46, y - 1.8, y + 1.8, ZR, ZR + 1.0)                                                           # corrugation on the roof, behind the name
    cast = Manifold()
    for sx in (0, X1 - 8):
        for sy in (-YE - 0.6, YE - 8 + 0.6):
            for z in (ZF - 0.5, ZR - 6 + 0.6): cast += box(sx - (0.6 if sx == 0 else -0.6), sx + 8 + (0.6 if sx else -0.6), sy, sy + 8, z, z + 6)
    steel = Manifold(); dark = box(38.1, 38.9, -YE + 0.9, -YI, 0, ZR - 4)                                           # door split
    for x in (13.0, 29.0, 48.0, 64.0):
        steel += rod_z(1.2, x, -YE + 0.3, 1.0, ZR - 5)                                                              # locking rods
        dark += box(x - 2.5, x + 2.5, -YE - 0.4, -YI, 2, 5) + box(x - 2.5, x + 2.5, -YE - 0.4, -YI, ZR - 9, ZR - 6)  # cam keepers
    for x0, x1 in ((13.0, 26.0), (51.0, 64.0)): steel += box(x0, x1, -YE - 0.6, -YE + 0.6, 26, 28)                  # handles
    txt, _ = text_solid("KITT LINES", 51.0, 18.0, ZR)
    return [(red, "cred"), (cast, "dark"), (steel, "steel"), (dark, "dark"), (txt, "letter")]


def spreader():
    z0 = ZR + 1.2; z1 = z0 + SP_T
    yel = box(28, 46, -YE + 8, YE - 8, z0, z1) + box(32, 42, -20, 20, z1, z1 + HB_T)                               # main beam and headblock
    dark = Manifold()
    for s in (1, -1):
        y0, y1 = (YE - 9, YE) if s > 0 else (-YE, -YE + 9)
        for i, x in enumerate(np.arange(8.0, 69.0, 6.1)):                                                           # end beams with hazard stripes
            b = box(x, min(x + 6.1, 69.0), y0, y1, z0, z1)
            if i % 2: dark += b
            else: yel += b
        for x0 in (0.0, 69.0): dark += box(x0, x0 + 8, y0 - (0.5 if s < 0 else 0), y1 + (0.5 if s > 0 else 0), z0 - 0.6, z1 + 0.4)     # twist lock corners
    zc = z1 + HB_T; zt = zc + CABLE
    cab = Manifold()
    for x in (34.0, 40.0):
        for y in (-16.0, 16.0): cab += rod_z(0.9, x, y, zc, zt)
    dark += box(30, 44, -19, 19, zt, zt + TR_T)                                                                     # trolley block
    yel += box(31, 43, -8, 8, zt + TR_T, zt + TR_T + 1.5)
    return [(yel, "yellow"), (dark, "dark"), (cab, "steel")], z1, zt + TR_T + 1.5


def scene(kind):
    s = [Mm(M.HANGER, "hanger"), Mm(G.can_at(), "can"), Mm(D.MAG, "steel")] + D.cart(z=(-190.0, 215.0))
    if kind == "gondola": return s + D.gondola(), None
    s += [Mm(m, c) for m, c in container()]
    if kind == "spreader":
        p, zs, zt = spreader(); return s + [Mm(m, c) for m, c in p], (zs, zt)
    return s, None


def main():
    W, Hh = 1040, 1000; top, foot = 120, 250
    f = D.font; INK, BLUE = D.INK, D.BLUE
    im = Image.new("RGB", (3 * W + 40, top + Hh + foot), "white"); d = ImageDraw.Draw(im)
    d.text((24, 16), "Container shells on the gondola's cart hanger: concept only", font=f(46, True), fill=INK)
    d.text((24, 74), "Same hanger, same cleat, same 143 x 66 inside space for one can. Not designed for printing, not checked. Same camera and scale in all three views.", font=f(26), fill=INK)
    _, sp = scene("spreader"); zs, zt = sp
    L = ZR - ZF; rows = [
        ("1  Shipping container", "container", ["Outside 148 long x 77 deep x %.0f high" % L, "Top is %.0f above the hanger top (gondola 26)" % (ZR - ZHT),
                                                   "Pro: lowest shell, plain boxes, easy print", "Con: open side has no corrugated face"]),
        ("2  Container under a crane spreader", "spreader", ["Outside 148 x 77 x %.0f high to the trolley block" % (zt - ZF), "Spreader top +%.0f, trolley top +%.0f above hanger top" % (zs - ZHT, zt - ZHT),
                                                               "Pro: reads as cargo on a crane", "Con: trolley is %.0f above the gondola roof; only about 9 clear there" % (zt - ZHT - 26)]),
        ("Now  Ski gondola (for scale)", "gondola", ["Outside 148 long x 77 deep x 98 high", "Roof top is 26 above the hanger top", "", ""])]
    for i, (t, kind, lines) in enumerate(rows):
        x = 10 + i * (W + 10)
        meshes, _ = scene(kind)
        p, cam = D.shot(meshes, (560, -400, 320), (22, 0, 28), W, Hh, 27); print(kind, flush=True)
        if kind == "container":
            D.tag(p, cam, (X1, 30, 2.5), "5 sill, open side:\ncan rolls in here", 60, 150)
            D.tag(p, cam, (30, -YE, 20), "door end: bars\nand locking rods", -250, 210)
            D.tag(p, cam, (40, -40, ZR), "corner castings,\ncorrugated roof", -330, -190)
        if kind == "spreader":
            D.tag(p, cam, (37, -19, zt - 4), "trolley block", -260, -60)
            D.tag(p, cam, (40, 16, zt - 8), "4 hoist cables", 110, -70)
            D.tag(p, cam, (50, -YE + 4, zs), "yellow spreader, hazard\nstriped ends, twist locks", -360, -110)
        im.paste(p, (x, top))
        d.text((x + 6, top + Hh + 12), t, font=f(36, True), fill=BLUE)
        for j, s in enumerate(lines): d.text((x + 6, top + Hh + 62 + j * 40), s, font=f(28), fill=INK)
    im.save(HERE + "/container_cart_options.png"); print(im.size, "container top above hanger %.1f  spreader %.1f  trolley %.1f" % (ZR - ZHT, zs - ZHT, zt - ZHT))


if __name__ == "__main__":
    main()
