"""Concept picture only: six themed pick-up trays for the bottom catcher (4 port, 2 mountain). No print files, nothing checked,
every number an estimate.  Run: py -B themed_tray_ideas.py   (same scene and camera as lit_holder_ideas.py)"""
import sys, os, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image, ImageDraw
from manifold3d import CrossSection
import lit_holder_ideas as L
B, D, M, G, Mm, box, rod_z, rod_y, rod_x, Manifold, ext_y, prof = L.B, L.D, L.M, L.G, L.Mm, L.box, L.rod_z, L.rod_y, L.rod_x, L.Manifold, L.ext_y, L.prof
X1, YE, YI, ZF, XW, XC, XP, YP, XL, HL, ZE, HOLE, XS, YA0, YA1, PZ0, PZ1 = L.X1, L.YE, L.YI, L.ZF, L.XW, L.XC, L.XP, L.YP, L.XL, L.HL, L.ZE, L.HOLE, L.XS, L.YA0, L.YA1, L.PZ0, L.PZ1
Z0, ZS, ZT, ZB, YC = L.Z0, L.ZS, L.ZT, L.ZB, L.YC
INK, BLUE = D.INK, D.BLUE; f = D.font
for n, c in (("deck", (0.34, 0.36, 0.40)), ("rust", (0.48, 0.23, 0.13)), ("hull", (0.10, 0.15, 0.26)), ("ski1", (0.95, 0.75, 0.10)), ("ski2", (0.10, 0.45, 0.80)), ("green", (0.10, 0.38, 0.24)), ("conc", (0.62, 0.62, 0.60))):
    D.mat(n, D._s(c), 0.15, 25, 1)
ZK = Z0 + 17.2                           # top of the stop (18.0)
ZU = Z0 - 11.0                           # underside of the tray (-10.2)


def mask(r=14.0):
    """plan outline with rounded front corners, pushed up through everything."""
    pts = [(-300, -YA1), (159 - r, -YA1)] + [(159 - r + r * math.sin(a), -YA1 + r - r * math.cos(a)) for a in np.linspace(0, math.pi / 2, 9)[1:]]
    pts += [(159 - r + r * math.cos(a), YA1 - r + r * math.sin(a)) for a in np.linspace(0, math.pi / 2, 9)] + [(-300, YA1)]
    return Manifold.extrude(CrossSection([pts]), 400).translate([0, 0, -150])


MASK = mask()
TRAY = (ext_y(prof(80.0, Z0), -YA0, YA0) ^ MASK)
for y in (-70, 70):
    for x in (112, 124): TRAY -= rod_z(3.0, x, y, -20, 10)                                           # drain holes at the low line, past the can ends
STRIPS = Manifold()
for y in np.arange(-70, 71, 20.0): STRIPS += box(70, 131.5, y - 7.5, y + 7.5, -40, 40)
SLATS, KERB = TRAY ^ STRIPS, TRAY ^ box(131.5, 170, -100, 100, -40, 60)


def frame():
    """wall, C-beam, cart with an open shell at the bottom stop, pegs, the two arms (rounded front corners), arm posts, sensors, can."""
    s = D.cart(wall=False, z=(-88.0, 215.0)) + B.fixed_room()
    sh = B.shell_walls() + box(0, X1, -YE, YE, ZF, 0) + ext_y([(XL, 0), (X1, 0), (X1, ZE), (XL, HL)], -YI, YI) - rod_y(3.0, XC, ZB, -80, 80)
    fx = box(XP - 6, XP + 6, -YA1, YA1, -28, -16); grey = Manifold(); heads = Manifold(); sens = Manifold()
    for y in (-YP, YP):
        sh -= rod_z(HOLE / 2, XP, y, -5, 1); fx += rod_z(4.3, XP, y, 5, 10) + rod_z(3.4, XP, y, 10, 12)
    for sg in (1, -1):
        a, b = sorted((sg * YA0, sg * YA1)); c, e = sorted((sg * 40.0, sg * YA1)); p, q = sorted((sg * 40.0, sg * 46.0))
        grey += box(-35, 158, a, b, -13, 21) + box(-35, -23, c, e, -13, 41) + box(XW + 2, -17, p, q, PZ0, PZ1) + box(XC - 14, XC + 14, a, b, 21, ZT)
        for z in (-3.0, 31.0): heads += rod_y(4.6, XW + 10, z, *sorted((sg * 46.0, sg * 48.5)))
        o, o2 = sorted((sg * YA1, sg * (YA1 + 5)))
        sens += box(XS - 10, XS + 10, o, o2, ZS - 5, ZS + 5) + box(XC - 10, XC + 10, o, o2, ZB - 5, ZB + 5)
    return s + [Mm(sh, "shell"), Mm(M.HANGER, "hanger"), Mm(fx, "fixed"), Mm(heads, "steel"), Mm(grey ^ MASK, "bin"), Mm(sens, "sens"), Mm(G.can_at(XS, ZS), "can")]


def cheeks():
    m = Manifold()
    for sg in (1, -1): a, b = sorted((sg * YA0, sg * YA1)); m += box(XS - 18, XS + 18, a, b, 21, ZT)
    return m


def fenders(ys, z=4.0):
    m = Manifold()
    for y in ys: m += rod_x(10.0, y, z, 158, 163.5) - rod_x(4.5, y, z, 157, 165)
    return m


def tray(n):
    P = []; gl = []; add = lambda m, c: P.append(Mm(m, c))
    if n == 1:                           # flatbed trailer
        add(TRAY, "deck"); add(cheeks(), "green"); add(box(152, 158.5, -YA0, YA0, ZK, 30) ^ MASK, "green"); ty = Manifold(); lit = Manifold()
        for sg in (1, -1):
            for x in (96, 124): ty += rod_y(13.0, x, -21, *sorted((sg * 62, sg * 78)))
        for y in (-64, -32, 0, 32, 64): lit += box(153, 157.5, y - 6, y + 6, 30, 32.6); gl.append((155, y, 31.5, 9))
        add(ty, "tyre"); add(box(150, 157, -70, 70, -20, -14), "dark"); add(lit, "lit")
    elif n == 2:                         # quay edge with pallet
        add(SLATS, "wood"); add(KERB, "conc"); add(cheeks(), "conc"); br = Manifold(); dk = Manifold(); lit = Manifold()
        for x in (82, 103, 122): br += box(x, x + 8, -YA0, YA0, ZU - 8, ZU)
        for y in (-62, 0, 62):
            dk += rod_z(5.0, 155, y, ZK, 27) + rod_z(6.6, 155, y, 30.5, 33); lit += rod_z(5.8, 155, y, 27, 30.5); gl.append((155, y, 29, 11))
        add(br, "wood"); add(dk, "dark"); add(lit, "lit"); add(fenders((-57, -19, 19, 57)), "tyre")
    elif n == 3:                         # rail flat car on dock track
        add(TRAY, "rust"); add(cheeks(), "rust"); add(box(152, 158.5, -YA0, YA0, ZK, 23) ^ MASK, "rust"); st = Manifold(); wd = Manifold(); lit = Manifold()
        for x0 in (92.0, 141.0):
            st += box(x0 + 0.5, x0 + 3.5, -YA0, YA0, -34, -31)
            for y in (-64, -44, 44, 64): st += rod_x(9.5, y, -21.5, x0, x0 + 4)
        for y in (-54, 54): st += box(90, 147, y - 3, y + 3, -24, -19)
        for y in np.arange(-70, 71, 28.0): wd += box(84, 154, y - 4.5, y + 4.5, -38, -34)
        for sg in (1, -1): y0, y1 = sorted((sg * 60, sg * 72)); lit += box(153, 157.5, y0, y1, 23, 26.5); gl.append((155, sg * 66, 25, 11))
        add(st, "steel"); add(wd, "wood"); add(lit, "lit")
    elif n == 4:                         # barge deck alongside a quay
        add(TRAY, "bin"); add(cheeks(), "hull")
        add(ext_y([(80, -27), (148.3, -27), (158.5, ZU), (80, ZU)], -YA0, YA0) ^ MASK, "hull"); add(ext_y([(80, -36), (146, -36), (148.3, -27), (80, -27)], -YA0, YA0) ^ MASK, "cred")
        add(box(151, 158.6, -YA0, YA0, ZK, ZK + 2.6) ^ MASK, "lit"); gl += [(155, yy, ZK + 1.5, 11) for yy in np.linspace(-66, 66, 7)]
        add(fenders((-50, 0, 50), 2.0), "tyre")
    elif n == 5:                         # gondola base station deck
        add(TRAY, "wood"); st = Manifold()
        for y in np.arange(-72, 73, 36.0): st += rod_z(1.7, 155, y, ZK, 33)
        st += rod_y(1.7, 155, 33, -72, 72) + rod_y(1.2, 155, 26, -72, 72); add(st, "steel")
        for i, y in enumerate((-58, -50, -20, 14, 22, 52)): add(box(152.6, 153.8, y, y + 5, ZK, 44 + 2 * (i % 2)), "ski1" if i % 2 else "ski2")
        tp, g2 = L.idea(5); P += tp; gl += g2; add(cheeks(), "white")
    else:                                # log sled with a snowbank and lodge lamps
        add(SLATS, "wood"); add(KERB, "white"); add(rod_y(9.5, 151, 12.5, -76, 76) ^ MASK, "white"); add(cheeks(), "wood"); wd = Manifold(); lit = Manifold(); dk = Manifold()
        for x in (90, 120): wd += rod_y(5.0, x, ZU - 5, -YA0, YA0)
        for sg in (1, -1):
            y0, y1 = sorted((sg * 55, sg * 62)); wd += ext_y([(80, -28), (148, -28), (158, -19), (158, -14), (146, -22), (80, -22)], y0, y1)
            y = sg * YC; wd += rod_z(2.6, XS, y, ZT, 62); lit += box(XS - 5, XS + 5, y - 5, y + 5, 62, 73); dk += box(XS - 7, XS + 7, y - 7, y + 7, 73, 75) + box(XS - 3.5, XS + 3.5, y - 3.5, y + 3.5, 75, 77)
            gl.append((XS, y, 67.5, 13))
        add(wd, "wood"); add(lit, "lit"); add(dk, "dark")
    return P, gl


CAP = [("1  Flatbed trailer at the quay",
        "Deck is the 2 degree ramp. A low headboard, 12 above the stop (est.), marked KITT LINES.",
        "5 marker light pixels on the headboard top. Beam in the cheeks. Drain holes at the low line.",
        "Pro: one plain print. Con: wheels mostly hidden by the arms. Pairs with flat lids or 6."),
       ("2  Quay edge with pallet   (PORT PICK)",
        "Pallet slats are the runners, a quay kerb is the stop, tyre fenders are the soft front.",
        "3 bollards on the kerb with a lit ring each. Beam in the cheeks. Slat gaps are the drains.",
        "Pro: softest front, drains by itself. Con: most small parts. Pairs with bollard caps (4)."),
       ("3  Rail flat car on dock track",
        "Flat car deck is the ramp, the side board is the stop. Marked GLACIER FREIGHT.",
        "2 tail lamp pixels on the front corners. Beam in the end stakes. Drain holes in the deck.",
        "Pro: the can leaves by train as it came. Con: track adds 28 below (est.). Pairs with 2."),
       ("4  Barge deck alongside a quay",
        "Barge deck is the ramp, the coaming is the stop, tyre fenders on the hull side.",
        "Lit strip of 6 pixels along the coaming. Beam in the cheeks. Scupper holes are the drains.",
        "Pro: largest lit area, soft front. Con: hull adds 26 below (est.). Pairs with markers (1)."),
       ("5  Gondola base station deck   (MOUNTAIN PICK)",
        "Plank deck is the ramp. A low railing with a ski rack, 15 above the stop (est.), is on the stop.",
        "Ski tower caps on the cheeks are the lights, 2 pixels each. Beam in the cheeks. Deck drains.",
        "Pro: uses the tower prints. Con: skis and rail are thin, print thick. Pairs with towers (5)."),
       ("6  Log sled with a snowbank",
        "Split log runners are the ramp, a rounded snowbank is the stop, on sled runners.",
        "Lodge lamp post on each cheek, 1 pixel each. Beam in the cheeks. Gaps between logs drain.",
        "Pro: roundest front. Con: lamp posts stand at the can ends. Pairs with lantern caps (1).")]
FOOT = ["Rules kept in all six (est.): 2 degree ramp, 2 dip and 45 degree stop under the theme; can 66 x 122 on its side; nothing above the can centre in front of the can; front corners rounded 14, bin front about 213 from the wall;",
        "bin beam along the can axis through the two cheeks; drain holes or gaps at the low line; made-up marks only (KITT LINES, GLACIER FREIGHT). Letters are not drawn. Lit parts shown green (can ready to take).",
        "Picks: port = 2 quay edge with pallet, with the bollard caps of sheet 1 idea 4.  Mountain = 5 gondola base station deck, with the ski tower caps of sheet 1 idea 5.  Sensors stay in plain cheeks in both; only caps and tray change."]


def main():
    W, HP, HC, top, HF = 900, 620, 150, 118, 130
    im = Image.new("RGB", (3 * W + 40, top + 2 * (HP + HC) + HF + 14), "white"); d = ImageDraw.Draw(im)
    d.text((20, 12), "Themed pick-up tray: four port ideas and two mountain ideas", font=f(44, True), fill=INK)
    d.text((20, 70), "Concept only, simple shapes, nothing checked, every number an estimate. Same scene and camera as lit_holder_ideas.png. Red line: IR beam. Black blocks: sensor halves. Sizes in mm.", font=f(22), fill=INK)
    fr = frame(); print("frame", flush=True)
    for i in range(6):
        parts, gl = tray(i + 1); p, cam = D.shot(fr + parts, L.EYE, L.TGT, W, HP, L.FOV); p = L.glow(p, cam, gl); L.beams(p, cam, False); print(i + 1, flush=True)
        if i == 0:
            D.tag(p, cam, (112, -70, 0), "drain holes at the low\nline, past the can ends", -330, 190, f(21))
            D.tag(p, cam, (154, -80, 0), "front corners rounded 14", 40, 130, f(21))
            D.tag(p, cam, (XS, -72, ZS), "bin beam through\nthe cheeks", -330, -230, f(21))
        x, y = 10 + (i % 3) * (W + 10), top + (i // 3) * (HP + HC)
        im.paste(p, (x, y)); d.rectangle((x, y, x + W - 1, y + HP + HC - 8), outline=(150, 150, 150))
        d.rectangle((x, y, x + 20 + d.textlength(CAP[i][0], font=f(30, True)), y + 44), fill=(255, 255, 255), outline=(150, 150, 150)); d.text((x + 10, y + 5), CAP[i][0], font=f(30, True), fill=BLUE)
        for j, s in enumerate(CAP[i][1:]): d.text((x + 10, y + HP + 8 + j * 43), s, font=f(21), fill=INK)
    yf = top + 2 * (HP + HC) + 4
    d.rectangle((10, yf, 3 * W + 29, yf + HF), outline=BLUE, width=4)
    for j, s in enumerate(FOOT): d.text((24, yf + 12 + j * 38), s, font=f(23, j == 2), fill=BLUE if j == 2 else INK)
    im.save(HERE + "/themed_tray_ideas.png"); print(im.size)


if __name__ == "__main__":
    main()
