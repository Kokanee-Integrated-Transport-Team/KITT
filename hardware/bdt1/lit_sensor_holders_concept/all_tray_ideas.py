"""Concept pictures only: every pick-up tray and light idea raised so far, 18 panels on three sheets, plus the best combination.
No print files, nothing checked, every number an estimate.  Run: py -B all_tray_ideas.py [A] [B] [C] [D]   (no argument: all four)"""
import sys, os
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
from manifold3d import CrossSection
import themed_tray_ideas as T
L = T.L; B, D, M, G, Mm, box, rod_z, rod_y, rod_x, Manifold, ext_y = L.B, L.D, L.M, L.G, L.Mm, L.box, L.rod_z, L.rod_y, L.rod_x, L.Manifold, L.ext_y
X1, YE, YI, ZF, XW, XC, XP, YP, XL, HL, ZE, HOLE, XS, YA0, YA1, PZ0, PZ1 = L.X1, L.YE, L.YI, L.ZF, L.XW, L.XC, L.XP, L.YP, L.XL, L.HL, L.ZE, L.HOLE, L.XS, L.YA0, L.YA1, L.PZ0, L.PZ1
Z0, ZS, ZT, ZB, ZK, ZU, MASK, TRAY = L.Z0, L.ZS, L.ZT, L.ZB, T.ZK, T.ZU, T.MASK, T.TRAY
INK, BLUE = D.INK, D.BLUE; f = D.font
for n, c in (("c_red", (0.50, 0.11, 0.09)), ("c_blue", (0.08, 0.24, 0.50)), ("c_green", (0.08, 0.36, 0.24)), ("c_orange", (0.88, 0.38, 0.08)), ("c_grey", (0.55, 0.57, 0.60)),
             ("hazy", (0.98, 0.80, 0.05)), ("paint", (0.97, 0.97, 0.94)), ("asph", (0.27, 0.28, 0.31)), ("conc", (0.62, 0.62, 0.60))):
    D.mat(n, D._s(c), 0.15, 25, 1)
YO = 95.0                                # outer face of the sensor cheeks: 15 thick (80 to 95)


def ext_x(pts, x0, x1):
    """(y, z) outline pushed along x."""
    return Manifold.extrude(CrossSection([pts]), x1 - x0).transform(np.array([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0]], float))


def hazard(y0, y1, z0, z1, pitch=11.0):
    """yellow and black diagonal stripes on the front face of the tray."""
    h = z1 - z0; blk = Manifold()
    for y in np.arange(y0 - h, y1 + 1, pitch): blk += ext_x([(y, z0), (y + pitch / 2, z0), (y + pitch / 2 + h, z1), (y + h, z1)], 157.0, 158.9)
    return [(box(157.0, 158.6, y0, y1, z0, z1) ^ MASK, "hazy"), ((blk ^ box(150, 160, y0, y1, z0, z1)) ^ MASK, "dark")]


def paint(reg, mat="paint"): return ((TRAY ^ reg).translate([0, 0, 0.5]), mat)


def lanes():
    P = [paint(box(80, 131, y - 1.5, y + 1.5, -40, 40), "hazy") for y in (-67, 67)] + [paint(box(81, 84, -64, 64, -40, 40))]
    return P + [paint(box(88 + k * 9, 93 + k * 9, sg * 72, sg * 72 + 2.4, -40, 40)) for k in range(5) for sg in (-1, 1)]


def letters(s, h, ztop, y=0.0):
    m, w = B.C.text_solid(s, 0.0, h, 0.0, 0.9)
    return (m.rotate([0, 90, 0]).translate([158.3, y, ztop]), "letter")


def grille(sg, x=XS):
    yf = sg * YO; a, b = sorted((yf - sg * 0.2, yf + sg * 0.8)); c, e = sorted((yf, yf + sg * 1.2))
    return [(box(x - 10, x + 10, a, b, ZS - 7, ZS + 7), "paint"), (rod_y(4.5, x, ZS, c, e), "dark")]


def cont(x0, x1, sg, z0, z1, col, gr=False):
    """mini container as a cheek: corrugated sides and roof, corner castings, door bars; optional reefer grille over the sensor pocket."""
    y0, y1 = sorted((sg * YA0, sg * YO)); m = box(x0, x1, y0, y1, z0, z1)
    for x in np.arange(x0 + 3.5, x1 - 4, 3.4):
        m -= box(x, x + 1.7, y0 - 1, y0 + 0.7, z0 + 2, z1 - 2) + box(x, x + 1.7, y1 - 0.7, y1 + 1, z0 + 2, z1 - 2) + box(x, x + 1.7, y0 + 2, y1 - 2, z1 - 0.6, z1 + 1)
    cs = Manifold(); bars = Manifold(); yc = (y0 + y1) / 2
    for x in (x0 - 0.3, x1 - 2.7):
        for y in (y0 - 0.3, y1 - 2.7):
            for z in (z0, z1 - 2.7): cs += box(x, x + 3, y, y + 3, z, z + 2.9)
    for dy in (-3.6, -1.4, 1.4, 3.6): bars += rod_z(0.5, x1 + 0.3, yc + dy, z0 + 1.5, z1 - 1.5)
    return [(m, col), (cs, "c_grey"), (bars, "steel"), (box(x1 - 0.2, x1 + 0.25, yc - 0.3, yc + 0.3, z0 + 1.5, z1 - 1.5), "dark")] + (grille(sg) if gr else [])


def bar(lit, y=72.0):
    """big light bar: the front of the stop, 16 tall, with hazard striped end caps."""
    P = [(box(151.5, 158.9, -y, y, ZK - 16, ZK + 0.3), lit), (box(150.5, 158.6, -YA1, -y, ZK - 16.5, ZK + 0.8) ^ MASK, "hazy"), (box(150.5, 158.6, y, YA1, ZK - 16.5, ZK + 0.8) ^ MASK, "hazy")]
    for sg in (1, -1):
        for k in range(3): c, e = sorted((sg * (y + 1.5 + k * 4.6), sg * (y + 3.8 + k * 4.6))); P.append((box(150.3, 158.9, c, e, ZK - 16.7, ZK + 1.0) ^ MASK, "dark"))
    return P, [(159, yy, ZK - 8, 13) for yy in np.linspace(-64, 64, 9)]


def frame():
    """wall, C-beam, cart with an open shell at the bottom stop, pegs, the two arms with rounded front corners, arm posts 15 thick with the cart-empty sensors, can."""
    s = D.cart(wall=False, z=(-88.0, 215.0)) + B.fixed_room()
    sh = B.shell_walls() + box(0, X1, -YE, YE, ZF, 0) + ext_y([(XL, 0), (X1, 0), (X1, ZE), (XL, HL)], -YI, YI) - rod_y(3.0, XC, ZB, -80, 80)
    fx = box(XP - 6, XP + 6, -YA1, YA1, -28, -16); grey = Manifold(); heads = Manifold(); sens = Manifold()
    for y in (-YP, YP):
        sh -= rod_z(HOLE / 2, XP, y, -5, 1); fx += rod_z(4.3, XP, y, 5, 10) + rod_z(3.4, XP, y, 10, 12)
    for sg in (1, -1):
        a, b = sorted((sg * YA0, sg * YA1)); c, e = sorted((sg * 40.0, sg * YA1)); p, q = sorted((sg * 40.0, sg * 46.0)); o, o2 = sorted((sg * YO, sg * (YO + 0.8)))
        grey += (box(-35, 158, a, b, -13, 21) ^ MASK) + box(-35, -23, c, e, -13, 41) + box(XW + 2, -17, p, q, PZ0, PZ1) + box(XC - 15, XC + 15, *sorted((sg * YA0, sg * YO)), 21, ZT)
        for z in (-3.0, 31.0): heads += rod_y(4.6, XW + 10, z, *sorted((sg * 46.0, sg * 48.5)))
        sens += box(XC - 10, XC + 10, o, o2, ZB - 6, ZB + 6)
    return s + [Mm(sh, "shell"), Mm(M.HANGER, "hanger"), Mm(fx, "fixed"), Mm(heads, "steel"), Mm(grey, "bin"), Mm(sens, "sens"), Mm(G.can_at(XS, ZS), "can")]


def bin_sens():
    m = Manifold()
    for sg in (1, -1): o, o2 = sorted((sg * YA1, sg * (YA1 + 5))); m += box(XS - 10, XS + 10, o, o2, ZS - 5, ZS + 5)
    return Mm(m, "sens")


def stacks(lit, cols=("c_red", "c_blue")):
    P = []; gl = []
    for sg, col in zip((-1, 1), cols):
        P += cont(94, 142, sg, 21, 39, col, True) + cont(94, 142, sg, 39.4, 57, lit); gl += [(106, sg * 88, 48, 13), (130, sg * 88, 48, 13)]
    return P, gl


def yard(n, lit="lit"):
    P = []; gl = []
    if n == 1:
        P += [(TRAY, "conc")] + lanes() + hazard(-YA0, YA0, ZK - 16, ZK); p, g = stacks(lit); P += p; gl += g
    elif n == 2:
        ty = Manifold(); mk = Manifold()
        for x in (96, 124): ty += rod_y(13.0, x, -21, 62, 78)
        for y in (-64, -32, 0, 32, 64): mk += box(153, 157.5, y - 6, y + 6, 30, 32.6); gl.append((155, y, 31.5, 9))
        P += [(TRAY, "asph")] + lanes() + [(box(152, 158.3, -YA0, YA0, ZK, 30) ^ MASK, "c_red"), letters("GLACIER FREIGHT", 6.5, 28.3), (mk, lit), (box(150, 157, -70, 70, -20, -14), "dark")]
        P += cont(94, 142, 1, 21, 39, "c_green", True)
        a, b = -YO, -YA0; tyres = Manifold()
        for x in (108, 146): tyres += rod_y(7.5, x, 25, a - 3.5, a)
        P += [(box(98, 155, a, b, 21, 27), "dark"), (box(100, 134, a, b, 27, 40), "hazy"), (box(136, 153, a, b, 27, 52), "hazy"), (box(140, 153.5, a - 0.5, b + 0.5, 41, 49.5) + box(137.5, 151.5, a - 0.5, b + 0.5, 41, 49.5), "dark"),
              (rod_z(2.8, 144, -87.5, 52, 57.5), lit), (tyres + ty, "tyre"), (box(XS - 26, XS - 8, a - 0.8, a + 0.2, ZS - 6, ZS + 7), "paint"), (rod_y(4.0, XS - 17, ZS, a - 1.2, a), "dark")]
        gl.append((144, -87.5, 55, 12))
    elif n == 3:
        P += [(TRAY, "conc")] + lanes() + hazard(-YA0, YA0, ZK - 16, ZK); st = Manifold()
        for sg in (1, -1):
            a, b = sorted((sg * YA0, sg * YO)); i0, i1 = sorted((sg * (YA0 - 1.3), sg * YA0))
            P += [(box(96, 140, a, b, 21, 40) + box(98, 105, a, b, 40, 78) + box(131, 138, a, b, 40, 78) + box(96, 140, a, b, 72, 78), "hazy"), (box(108, 128, a, b, 78, 83), "dark")]
            for x in (101.5, 134.5): st += box(x - 2.2, x + 2.2, i0, i1, 50, 71); gl.append((x, sg * YA0, 60, 12))
            c, e = sorted((sg * YO, sg * (YO + 1.0))); P += [(box(XS - 10, XS + 10, c, e, ZS - 7, ZS + 7), "dark")]
        P.append((st, lit))
    elif n == 4:
        P += [(TRAY, "conc")] + lanes() + hazard(-YA0, YA0, ZK - 16, ZK); ends = Manifold(); lk = Manifold(); refl = Manifold()
        P += [(box(151.5, 158.3, -66, 66, ZK, ZK + 7) ^ MASK, "hazy"), (box(150.5, 158.6, -15, 15, ZK + 7, ZK + 11), "dark")]
        for sg in (1, -1):
            a, b = sorted((sg * 66, sg * YA0)); ends += box(150.5, 158.8, a, b, ZK, ZK + 9) ^ MASK; gl.append((155, sg * 73, ZK + 5, 12))
            for y in (sg * 68, sg * 77): lk += rod_z(1.8, 154.5, y, ZK + 9, ZK + 12)
            pts = [(sg * 80, 21), (sg * 95, 21), (sg * 95, 27), (sg * 89, 34), (sg * 87, 50), (sg * 80, 50)]
            P.append((ext_x(pts if sg > 0 else pts[::-1], 94, 142), "conc"))
            for x in (103, 118, 133): refl += box(x - 4, x + 4, *sorted((sg * 81, sg * 86)), 50, 51.6); gl.append((x, sg * 83.5, 51, 8))
            c, e = sorted((sg * 95, sg * 96)); P.append((box(XS - 10, XS + 10, c, e, 21.5, 26.5), "dark"))
        P += [(ends, lit), (lk, "dark"), (refl, lit)]
    elif n == 5:
        P += [(TRAY, "conc")] + lanes() + [paint(box(86, 88.5, -YA0, YA0, -40, 40), "steel"), (T.fenders((-57, -19, 19, 57)), lit)]; gl += [(162, yy, 4, 12) for yy in (-57, -19, 19, 57)]
        for y in (-66, 0, 66):
            P += [(rod_z(5.0, 154.5, y, ZK, ZK + 3) + rod_z(5.0, 154.5, y, ZK + 6, ZK + 9), "hazy"), (rod_z(5.05, 154.5, y, ZK + 3, ZK + 6) + rod_z(5.8, 154.5, y, ZK + 12.5, ZK + 14.5), "dark"), (rod_z(5.4, 154.5, y, ZK + 9, ZK + 12.5), lit)]
            gl.append((154.5, y, ZK + 11, 10))
        P += cont(94, 142, -1, 21, 39, "c_green", True) + cont(94, 142, 1, 21, 39, "c_orange", True)
    elif n == 6:
        P += [(TRAY, "conc")] + lanes(); p, g = bar(lit); P += p; gl += g
        P += cont(94, 142, -1, 21, 39, "c_red", True) + cont(94, 142, 1, 21, 39, "c_blue", True)
    else:                                # best combination
        P += [(TRAY, "asph")] + lanes(); p, g = bar(lit); P += p; gl += g; p, g = stacks(lit, ("c_red", "c_blue")); P += p; gl += g
        P += [(box(152, 158.3, -72, 72, ZK + 0.3, 29) ^ MASK, "c_orange"), letters("KITT LINES", 6.5, 27.4)]
    return [Mm(m, c) for m, c in P], gl


def themed(n):
    P, gl = T.tray(n); return P + [bin_sens()], gl


def plain(n):
    P, gl = L.idea(n); return [Mm(TRAY, "bin"), Mm(T.cheeks(), "bin"), bin_sens()] + P, gl


def glow(im, cam, pts, col=(40, 235, 95)):
    k = float(np.hypot(*np.subtract(D.proj(cam, (XS, 0, 60)), D.proj(cam, (XS, 0, 0))))) / 60.0
    lay = Image.new("RGB", im.size, (0, 0, 0)); d = ImageDraw.Draw(lay)
    for x, y, z, r in pts: px, py = D.proj(cam, (x, y, z)); rr = r * k; d.ellipse((px - rr, py - rr, px + rr, py + rr), fill=col)
    return ImageChops.screen(im, lay.filter(ImageFilter.GaussianBlur(9 * k)))


def beams(im, cam, w=3):
    d = ImageDraw.Draw(im); red = (225, 20, 20); Lc = G.LCAN / 2
    for a, b in (((XS, -YA0, ZS), (XS, -Lc, ZS)), ((XS, Lc, ZS), (XS, YA0, ZS))): d.line(D.proj(cam, a) + D.proj(cam, b), fill=red, width=w)
    p0, p1 = np.array(D.proj(cam, (XC, -YA0, ZB))), np.array(D.proj(cam, (XC, YA0, ZB)))
    for t in np.arange(0, 1, 0.06): d.line(tuple(p0 + (p1 - p0) * t) + tuple(p0 + (p1 - p0) * (t + 0.036)), fill=red, width=w)


def tagsA1(p, cam):
    D.tag(p, cam, (118, -YO, 48), "lit container:\nwhite shell, 2 pixels", -330, -190, f(21))
    D.tag(p, cam, (XS, -YO - 1, ZS), "reefer grille is the lid\nof the sensor pocket", -290, 130, f(21))
    D.tag(p, cam, (124, -70, -2), "drain holes", 40, 110, f(21))


SHEETS = {
    "A": ("tray_ideas_shipping_yard.png", "Sheet A  Shipping yard: container terminal trays with lit sensor holders", 5, [
        ("1  Container stacks as the cheeks", lambda: yard(1), tagsA1,
         "Each cheek is a stack of two mini containers, 36 above the arm (est.).",
         "Sensor behind the reefer grille of the lower box. 2 pixels in the white upper box.",
         "Pro: reads as a yard at once. Con: the light is at the ends, partly behind the can."),
        ("2  Chassis trailer and yard tractor", lambda: yard(2), None,
         "Chassis deck is the ramp, the GLACIER FREIGHT headboard is the stop, tractor is a cheek.",
         "Sensors in the tractor body and in the container. Pixels: beacon and 5 marker lights.",
         "Pro: most character. Con: small lights, and the cab is a high corner next to the hand."),
        ("3  Straddle carrier legs", lambda: yard(3), None,
         "Yellow carrier legs each side, 57 above the arm (est.), no beam over the can.",
         "Sensors in the leg base blocks. 2 pixels in a strip inside each leg, above the receiver.",
         "Pro: lights the can from both ends. Con: tallest of this sheet, legs can be knocked."),
        ("4  Spreader bar stop, jersey barrier cheeks", lambda: yard(4), None,
         "A yellow spreader bar with twist locks sits on the stop. Jersey barriers are the cheeks.",
         "Sensors in the barriers. Pixels: 2 lit bar ends and 3 reflectors on each barrier top.",
         "Pro: low and rounded. Con: small lit areas, the bar adds 11 on the stop (est.)."),
        ("5  Quay apron", lambda: yard(5), None,
         "Concrete deck with a crane rail and lane lines, containers one high as cheeks.",
         "4 glowing tyre fenders on the front (1 pixel each), 3 striped bollards with a lit band.",
         "Pro: soft front, light faces the room. Con: 7 separate lit parts to wire."),
        ("6  Big light bar across the front", lambda: yard(6), lambda p, cam: D.tag(p, cam, (159, 30, ZK - 8), "light bar: 9 pixels behind\na white diffuser wall", -120, 150, f(21)),
         "One diffused bar, 144 x 16 (est.), is the front of the stop. Hazard striped end caps.",
         "9 pixels behind a white wall, facing the room. Sensors in plain container cheeks.",
         "Pro: seen across the room, fewest parts, hand clear. Con: least yard detail.")],
        ["Rules kept in every panel (est.): 2 degree ramp, 2 dip and 45 degree stop; can 66 x 122 on its side; hand from the front and above; front corners rounded 14; bin beam along the can axis through the cheeks;",
         "cheeks 15 thick for the 20 x 10 sensor body; every pixel is in a different box or behind a solid wall from the IR receiver; 4 drain holes at the low line; made-up marks only (KITT LINES, GLACIER FREIGHT).",
         "Light bar power, worst case full white at 60 mA per pixel and 5 V: 9 pixels, 0.54 A, 2.7 W. Brightness will be capped in firmware later, so the real draw is lower.",
         "Pick on this sheet: 6, the big light bar. It is also the light in the best combination (tray_best_combination.png)."]),
    "B": ("tray_ideas_port_other.png", "Sheet B  Other port ideas: vehicles, quay and yard lights", 1, [
        ("7  Flatbed truck trailer at the quay", lambda: themed(1), None,
         "Deck is the 2 degree ramp. A low headboard, 12 above the stop (est.), is the stop.",
         "5 marker light pixels on the headboard top. Sensors in the green side cheeks.",
         "Pro: one plain print. Con: the wheels are mostly hidden by the arms."),
        ("8  Quay edge with pallet and bollards", lambda: themed(2), None,
         "Pallet slats are the runners, a quay kerb is the stop, tyre fenders are the soft front.",
         "3 bollards on the kerb with a lit ring each. Sensors in the kerb end cheeks.",
         "Pro: softest front, the slat gaps drain. Con: most small parts."),
        ("9  Rail flat car on dock track", lambda: themed(3), None,
         "Flat car deck is the ramp, the side board is the stop, a short dock track below.",
         "2 tail lamp pixels on the front corners. Sensors in the end stakes.",
         "Pro: the can leaves by train as it came. Con: the track adds 28 below (est.)."),
        ("10  Barge deck alongside a quay", lambda: themed(4), None,
         "Barge deck is the ramp, the coaming is the stop, tyre fenders on the hull side.",
         "Lit strip of 6 pixels along the coaming. Sensors in the cheeks.",
         "Pro: large lit area, soft front. Con: the hull adds 26 below (est.)."),
        ("11  Harbour channel marker lanterns", lambda: plain(1), None,
         "A short post with a lantern top on each cheek, 35 above the cheek (est.), plain tray.",
         "1 pixel in each lantern, both always the state colour. Sensors in the cheeks below.",
         "Pro: a simple cap on the cheek. Con: small light, posts stand at the can ends."),
        ("12  Yard light masts", lambda: plain(2), None,
         "A slim mast on each cheek, 82 above the cheek (est.), floodlight head over the can.",
         "2 pixels in each head, facing down, shaded from the sensors by the head.",
         "Pro: lights the can in the state colour. Con: tallest parts, easy to knock.")],
        ["Same rules as sheet A. Black blocks: sensor halves on the cheeks (drawn 6 thick here; the real cheek is about 15 thick). Letters are not drawn on this sheet.",
         "11 and 12 are caps that plug onto the plain cheek over one pixel, so they can be added to any tray on sheets A to C.",
         "Pick on this sheet: 8, the quay edge with pallet and bollards."]),
    "C": ("tray_ideas_mountain_and_plain.png", "Sheet C  Mountain ideas and plain trays", 0, [
        ("13  Gondola base station deck", lambda: themed(5), None,
         "Plank deck is the ramp. A low railing with a ski rack, 15 above the stop (est.), on the stop.",
         "Ski tower caps on the cheeks are the lights, 2 pixels each. Sensors in the cheeks.",
         "Pro: uses the earlier tower prints. Con: skis and rail are thin and need thickening."),
        ("14  Log sled with a snowbank and lodge lamps", lambda: themed(6), None,
         "Split log runners are the ramp, a rounded snowbank is the stop, on sled runners.",
         "A lodge lamp post on each cheek, 1 pixel each. Sensors in the cheeks.",
         "Pro: roundest front, gaps drain. Con: lamp posts stand at the can ends."),
        ("15  Ski lift tower caps on a plain tray", lambda: plain(5), None,
         "A small lift tower on each cheek, 67 above the cheek (est.), two lit sheaves.",
         "1 pixel in the crossarm behind each sheave, 2 per tower. Sensors in the cheeks.",
         "Pro: matches the mountain and the earlier towers. Con: tall, and the tray stays plain."),
        ("16  Mini gantry over the bin", lambda: plain(3), None,
         "Two crane legs on the cheeks and a cross beam 45 above the can (est.).",
         "Sensors in the legs at can centre height. Strip of 6 pixels under the beam.",
         "Pro: even light on the can. Con: the beam is in the way of a hand from above."),
        ("17  Mooring bollards on a plain tray", lambda: plain(4), None,
         "Stubby bollards on the front corners, 23 high (est.), lit ring under the cap.",
         "1 pixel under each ring. Sensors stay in the plain cheeks.",
         "Pro: lowest, nothing above the can. Con: smallest lit area, a hand can hide it."),
        ("18  Plain lit bin with a glowing front edge", lambda: plain(6), None,
         "No posts. A clear strip on the front edge and the inside cheek faces glow.",
         "6 pixels in the front edge, 2 in each cheek. Sensors in the cheeks.",
         "Pro: hand fully clear, large lit area. Con: cheek pixels sit next to the receiver.")],
        ["Same rules as sheet A. Black blocks: sensor halves on the cheeks (drawn 6 thick here; the real cheek is about 15 thick).",
         "15, 16 and 17 are caps or add-ons on the plain grey tray. 16 breaks the rule of a clear reach from above and is shown for completeness.",
         "Pick on this sheet: 13, the gondola base station deck, if the mountain theme is chosen. 18 is the plain fallback and is the same light as the big bar (6)."])}


def sheet(key, fr):
    name, title, pick, ideas, foot = SHEETS[key]
    W, HP, HC, top = 900, 620, 150, 118; HF = 26 + 44 * len(foot)
    im = Image.new("RGB", (3 * W + 40, top + 2 * (HP + HC) + HF + 14), "white"); d = ImageDraw.Draw(im)
    d.text((20, 12), title, font=f(44, True), fill=INK)
    d.text((20, 70), "Concept only, simple shapes, nothing checked, every number an estimate. Shown green (can ready to take). Red line: IR bin beam. Dashed: cart-empty beam on the arm posts. Sizes in mm.", font=f(22), fill=INK)
    for i, (head, build, tags, *cap) in enumerate(ideas):
        parts, gl = build(); p, cam = D.shot(fr + parts, L.EYE, L.TGT, W, HP, L.FOV); p = glow(p, cam, gl); beams(p, cam); print(key, i + 1, flush=True)
        if tags: tags(p, cam)
        if i == pick: head += "   (PICK)"
        x, y = 10 + (i % 3) * (W + 10), top + (i // 3) * (HP + HC)
        im.paste(p, (x, y)); d.rectangle((x, y, x + W - 1, y + HP + HC - 8), outline=BLUE if i == pick else (150, 150, 150), width=5 if i == pick else 1)
        d.rectangle((x, y, x + 20 + d.textlength(head, font=f(30, True)), y + 44), fill=(255, 255, 255), outline=(150, 150, 150)); d.text((x + 10, y + 5), head, font=f(30, True), fill=BLUE)
        for j, s in enumerate(cap):
            if d.textlength(s, font=f(21)) > W - 20: print("TOO LONG:", s)
            d.text((x + 10, y + HP + 8 + j * 43), s, font=f(21), fill=INK)
    yf = top + 2 * (HP + HC) + 4
    d.rectangle((10, yf, 3 * W + 29, yf + HF), outline=BLUE, width=4)
    for j, s in enumerate(foot):
        if d.textlength(s, font=f(22)) > 3 * W: print("FOOT LONG:", s)
        last = j == len(foot) - 1; d.text((24, yf + 14 + j * 44), s, font=f(22, last), fill=BLUE if last else INK)
    im.save(HERE + "/" + name); print(name, im.size)


NOTES = ["What it is",
         "Tray: asphalt deck with yard lane lines, 2 degree ramp, 2 dip,",
         "45 degree stop. Orange headboard KITT LINES on the stop.",
         "Light: one big bar is the front of the stop, 144 x 16 (est.),",
         "9 pixels at 16.7 pitch behind a white wall of about 0.8,",
         "hazard striped end caps on the rounded corners.",
         "Cheeks: a stack of two mini containers each side, 15 thick.",
         "The lower box holds the bin beam sensor behind its reefer",
         "grille. The upper box is a white shell with 2 pixels.",
         "Baffle: the floor of the lit box and the tray wall. No pixel",
         "shares a cavity with a receiver.",
         "Cart-empty beam: plain arm posts nearer the wall.",
         "",
         "Numbers (all est.)",
         "13 pixels: 9 in the bar, 2 in each lit container.",
         "Worst case, full white, 60 mA each at 5 V: 0.78 A, 3.9 W.",
         "Brightness will be capped in firmware later.",
         "Highest point: lit container top, 36 above the arm and",
         "7 below the can top. Bin front stays about 213 from the wall.",
         "",
         "States",
         "Green: can ready to take. Red: cart moving, keep clear.",
         "Dim white: idle. Flashing: fault.",
         "",
         "Why this one",
         "The bar is seen from across the room and cannot be hidden",
         "by the can or a hand. The containers make it a shipping",
         "yard and hide the sensors. The bar and the sensor cheeks",
         "do not change if the stacks are added later or swapped",
         "for mountain parts."]


def best(fr):
    W, H = 1720, 1180; im = Image.new("RGB", (W + 760, H + 150), "white"); d = ImageDraw.Draw(im)
    d.text((20, 12), "Best combination (overall pick): big light bar, container stack cheeks, headboard stop", font=f(44, True), fill=INK)
    d.text((20, 70), "Concept only, simple shapes, nothing checked, every number an estimate. Main view: green, can ready to take. Inset: red, cart moving. Sizes in mm.", font=f(22), fill=INK)
    parts, gl = yard(7); p, cam = D.shot(fr + parts, L.EYE, L.TGT, W, H, L.FOV); p = glow(p, cam, gl); beams(p, cam, 5); print("D green", flush=True)
    F = f(27)
    D.tag(p, cam, (118, -YO, 50), "lit container, white shell,\n2 pixels inside", -640, -330, F)
    D.tag(p, cam, (XS, -YO - 1, ZS), "reefer grille: lid of the\nbin beam sensor pocket", -660, 10, F)
    D.tag(p, cam, (XS, -70, ZS), "bin beam along the can axis", -740, 200, F)
    D.tag(p, cam, (159, 20, ZK - 8), "light bar: 9 pixels behind a white\ndiffuser wall, 144 x 16 (est.)", -260, 300, F)
    D.tag(p, cam, (158, -79, ZK - 8), "hazard striped end cap,\nrounded corner", -685, 150, F)
    D.tag(p, cam, (158.5, 50, 26), "headboard is the stop", 150, 40, F)
    D.tag(p, cam, (118, 88, 57), "second lit container", 60, -260, F)
    D.tag(p, cam, (XC, -YO, ZT), "arm post: cart-empty beam\n(dashed), through the cart ends", -498, -432, F)
    D.tag(p, cam, (-10, -83, 10), "arm to the C-beam side slot,\nwires in a groove", -450, -40, F)
    rp, gr = yard(7, "litred"); q, cam2 = D.shot(fr + rp, L.EYE, L.TGT, 860, 590, L.FOV); q = glow(q, cam2, gr, (245, 50, 40)).crop((170, 110, 750, 560)).resize((430, 334)); print("D red", flush=True)
    im.paste(p, (10, 118)); d.rectangle((10, 118, 10 + W - 1, 118 + H - 1), outline=BLUE, width=4)
    x = W + 30; im.paste(q, (x, 118)); d.rectangle((x, 118, x + 429, 118 + 333), outline=(60, 60, 60), width=2)
    d.rectangle((x, 118, x + 185, 150), fill=(255, 255, 255), outline=(60, 60, 60)); d.text((x + 8, 122), "Red: cart moving", font=f(20, True), fill=INK)
    y = 472
    for s in NOTES:
        hd = s in ("What it is", "Numbers (all est.)", "States", "Why this one")
        d.text((x, y), s, font=f(24 if hd else 21, hd), fill=BLUE if hd else INK); y += 27 if s else 12
    im.save(HERE + "/tray_best_combination.png"); print(im.size)


if __name__ == "__main__":
    keys = [a.upper() for a in sys.argv[1:]] or ["A", "B", "C", "D"]; fr = frame(); print("frame", flush=True)
    for k in keys:
        if k == "D": best(fr)
        else: sheet(k, fr)
