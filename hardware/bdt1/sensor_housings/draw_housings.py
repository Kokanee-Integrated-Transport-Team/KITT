"""Concept render sheets for the gondola sensor and light housings.
Usage: py draw_housings.py [look1] [look2] [side]   (default: all three)
       py draw_housings.py look1 p=3                 one panel only, saved as _test.png
Reads housings.py. Writes PNG files in this folder only."""
import sys, os, json, math, textwrap
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import housings as H
from housings import G, L
from r3d_glow import Mesh, mat, MATS, Scene, Camera, render, to_pil, cyl, ellipsoid, box as rbox

HERE = H.HERE
BLUE = (0, 60, 160); INK = (30, 34, 40)
def font(n, b=False): return ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf" if b else "C:/Windows/Fonts/arial.ttf", n)
def _s(c): return tuple(((v + 0.055) / 1.055) ** 2.4 if v > 0.04045 else v / 12.92 for v in c)
for n, c, sp, sh, al, tg in (
        ("white", (0.96, 0.96, 0.95), 0.16, 28, 1, 0), ("blue", (0.08, 0.36, 0.80), 0.25, 35, 1, 0), ("pad", (0.16, 0.18, 0.24), 0, 5, 1, 0), ("alu", (0.76, 0.78, 0.80), 0.45, 40, 1, 0),
        ("print", (0.42, 0.45, 0.50), 0.15, 25, 1, 0), ("black", (0.09, 0.09, 0.10), 0.3, 40, 1, 0), ("wall", (0.90, 0.89, 0.85), 0, 5, 1, 0), ("steel", (0.66, 0.67, 0.70), 0.6, 60, 1, 0),
        ("can", (0.78, 0.82, 0.88), 0.7, 60, 1, 0), ("wood", (0.74, 0.58, 0.40), 0.05, 10, 1, 0), ("floor", (0.62, 0.50, 0.38), 0.05, 10, 1, 1), ("person", (0.50, 0.54, 0.60), 0, 5, 1, 0),
        ("brick", (0.66, 0.24, 0.17), 0.03, 8, 1, 3), ("roof", (0.22, 0.29, 0.38), 0.10, 20, 1, 4), ("trim", (0.95, 0.95, 0.92), 0.1, 20, 1, 0), ("sign", (1.0, 1.0, 0.98), 0, 5, 1, 0),
        ("sig_black", (0.10, 0.10, 0.11), 0.25, 30, 1, 0), ("sig_grey", (0.36, 0.38, 0.41), 0.2, 30, 1, 0), ("sensor", (0.04, 0.04, 0.05), 0.2, 30, 1, 0), ("wire", (0.98, 0.55, 0.08), 0, 5, 1, 0),
        ("pcb", (0.92, 0.92, 0.88), 0, 5, 1, 0), ("led_off", (0.98, 0.95, 0.75), 0, 5, 1, 0), ("lens_off", (0.50, 0.52, 0.56), 0.5, 50, 1, 0), ("diff_off", (0.84, 0.85, 0.83), 0.2, 30, 1, 0),
        ("on_green", (0.10, 1.00, 0.30), 0, 5, 1, 2), ("on_amber", (1.00, 0.66, 0.05), 0, 5, 1, 2), ("on_red", (1.00, 0.10, 0.08), 0, 5, 1, 2), ("beam", (1.00, 0.04, 0.04), 0, 5, 1, 2),
        ("off_green", (0.06, 0.24, 0.11), 0.4, 40, 1, 0), ("off_amber", (0.30, 0.19, 0.04), 0.4, 40, 1, 0), ("off_red", (0.30, 0.06, 0.05), 0.4, 40, 1, 0), ("rail", (0.45, 0.46, 0.48), 0.5, 50, 1, 0)):
    mat(n, _s(c), sp, sh, al, tg)
for n in ("brick", "roof", "trim", "sig_black", "sig_grey", "diff_off", "on_green", "on_amber", "on_red"):          # see-through versions for the cut-away views
    c = np.array(MATS[n]["color"]); mat("g_" + n, tuple(0.7 * c + 0.3 * np.array(_s((0.80, 0.88, 0.97)))), 0, 5, 0.42, 0)
BG = dict(bg_top=(0.66, 0.74, 0.84), bg_bot=(0.40, 0.48, 0.58))
STATE = dict(green="green = take your beer", amber="amber = can coming", red="red = wait")


def M(m, material):
    g = m.to_mesh(); return Mesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), **MATS[material])


def parts_meshes(parts, cut=False, skip=()):
    out = []
    for p in parts:
        if p["grp"] in skip or p["m"].is_empty(): continue
        mt = p["mat"]
        if cut and (p["grp"] == "shell" or "diffuser" in p["name"]): mt = "g_" + mt
        out.append(M(p["m"], mt))
    return out


KIND = dict(rail="alu", bracket="alu", screw="steel", print="print", pad="black", switch="black", motor="black", coupler="steel", plate="alu", bolt="steel", spacer="steel", nut="white")
def lift(z0, zlo, zhi, ywall=330.0):
    """wall, rail and cart, cut to the height range shown. z0 = basket floor height."""
    out = [rbox(-8, 0, -ywall, ywall, zlo - 60, zhi + 60, "wall")]
    for name, grp, kind, x, y, z in L.boxes(z0 + G.ZPC):
        if kind in ("guard", "basket", "can", "foam"): continue
        a, b = max(z[0], zlo), min(z[1], zhi)
        if b <= a: continue
        if kind == "wheel":
            out.append(cyl((x[0], (y[0] + y[1]) / 2, (z[0] + z[1]) / 2), (x[1], (y[0] + y[1]) / 2, (z[0] + z[1]) / 2), (y[1] - y[0]) / 2, "black"))
        elif kind == "screw": out.append(cyl((30, 0, a), (30, 0, b), 4, "steel", n=14))
        else: out.append(rbox(x[0], x[1], y[0], y[1], a, b, KIND.get(kind, "print")))
    return out


def gondola(z0, with_can):
    out = [M(m, c) for m, c in H.gondola(z0)]
    if with_can: out.append(M(H.can(z0), "can"))
    return out


def top_context(ywall=330.0):
    out = [M(H.shelf(ywall, 300.0), "wood"), M(H.ramp(), "white")]
    for s in (-1, 1): out.append(rbox(H.XT + s * 8.25 - 1, H.XT + s * 8.25 + 1, -ywall, ywall, 2397.5, 2400, "rail"))
    out.append(rbox(H.XT - 14, H.XT + 14, -ywall, ywall, 2394, 2397.5, "black"))
    return out


def person(x, y):
    P = "person"; out = []
    for s in (-1, 1):
        out.append(cyl((x, y + s * 95, 0), (x, y + s * 100, 860), 62, P, r1=85, n=20))
        out.append(cyl((x, y + s * 215, 800), (x, y + s * 200, 1420), 42, P, r1=52, n=16))
    out.append(ellipsoid((x, y, 1140), 115, 185, 330, P)); out.append(ellipsoid((x, y, 1632), 88, 80, 118, P))
    out.append(cyl((x, y, 1440), (x, y, 1540), 50, P, n=16))
    return out


def shot(meshes, eye, tgt, w, h, fov, up=(0, 0, 1), sbox=None, light=(0.55, -0.5, 0.75), ss=2, sres=2600):
    sc = Scene(); sc.add(meshes); cam = Camera(eye, tgt, fov, w, h, up)
    return to_pil(render(sc, cam, ss=ss, ao_scale=30, shadow_res=sres, shadow_box=sbox, light=light, **BG)), cam


# ---------------- 2D helpers ----------------
def label(dr, x, y, t, f, fill=BLUE):
    bb = dr.textbbox((x, y), t, font=f); dr.rounded_rectangle((bb[0] - 6, bb[1] - 6, bb[2] + 6, bb[3] + 6), 6, fill=(255, 255, 255)); dr.text((x, y), t, font=f, fill=fill)


def wrap(dr, x, y, t, f, width, fill=INK, gap=5):
    for para in t.split("\n"):
        for line in textwrap.wrap(para, width) or [""]:
            dr.text((x, y), line, font=f, fill=fill); y += f.size + gap
    return y


def note(dr, cam, off, p3, txy, text, f, w, h):
    """leader from a 3D point to a boxed note. txy = note position as a fraction of the panel."""
    p = cam.project([p3])[0][0]; ax, ay = off[0] + p[0], off[1] + p[1]
    lines = text.split("\n"); tw = max(dr.textlength(l, font=f) for l in lines); th = len(lines) * (f.size + 3)
    tx, ty = off[0] + txy[0] * w, off[1] + txy[1] * h
    cx = tx if ax < tx else (tx + tw if ax > tx + tw else ax); cy = ty if ay < ty else ty + th
    dr.line((ax, ay, cx, cy), fill=(255, 255, 255), width=5); dr.line((ax, ay, cx, cy), fill=INK, width=2)
    dr.ellipse((ax - 5, ay - 5, ax + 5, ay + 5), fill=(255, 255, 255), outline=INK, width=2)
    dr.rounded_rectangle((tx - 6, ty - 5, tx + tw + 6, ty + th + 3), 5, fill=(255, 255, 255), outline=INK, width=1)
    for i, l in enumerate(lines): dr.text((tx, ty + i * (f.size + 3)), l, font=f, fill=INK)


def _coeffs(dst, src):
    A = []; B = []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()


def sign_text(im, cam, off, x, yh, z0, z1, text, fill=(0, 70, 170)):
    """letters on a sign plate that faces the room, drawn in perspective"""
    if cam.eye[0] < x + 50: return
    c3 = [(x, -yh, z1), (x, yh, z1), (x, yh, z0), (x, -yh, z0)]
    px = cam.project(c3)[0]; q = [(off[0] + p[0], off[1] + p[1]) for p in px]
    if q[1][0] - q[0][0] < 80: return
    tw = 900; th = int(tw * (z1 - z0) / (2 * yh))
    t = Image.new("RGBA", (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(t); f = font(int(th * 0.70), True)
    bb = d.textbbox((0, 0), text, font=f); d.text(((tw - bb[2] - bb[0]) / 2, (th - bb[3] - bb[1]) / 2), text, font=f, fill=fill + (255,))
    lay = t.transform(im.size, Image.PERSPECTIVE, _coeffs(q, [(0, 0), (tw, 0), (tw, th), (0, th)]), Image.BICUBIC)
    im.paste(lay, (0, 0), lay)


def signs(im, cam, off, look, where, roof_lift=0.0):
    if look != 1: return
    if where == "base":
        bx0, bx1, bz0, bz1 = H.BEAM_BOX; sign_text(im, cam, off, bx1 + 0.9, 48, bz0 + 13, bz1 - 1.5, "BASE STATION")
    else:
        x1 = H.SUM_X1 + 14; z1 = H.SUM_Z[1] + roof_lift; sign_text(im, cam, off, x1 + 0.9, 32, z1 + 17.5, z1 + 30.5, "SUMMIT")


# ---------------- scenes ----------------
def base_parts(look, lit, can_in, beam=True): return (H.look1_base if look == 1 else H.look2_base)(lit, can_in, beam)
def top_parts(look, lit, beam=True, lift_=0.0): return H.look1_summit(lit, beam, lift_) if look == 1 else H.look2_top(lit, beam, lift_)


def scene_base(look, lit, can_in, cut=False, beam=True):
    return lift(H.Z0_BOT, 860, 1420) + gondola(H.Z0_BOT, can_in) + parts_meshes(base_parts(look, lit, can_in, beam), cut)


def scene_top(look, lit, drop=0.0, cut=False, lift_=0.0, can_in=False):
    return lift(H.Z0_TOP - drop, 2120, 2483) + gondola(H.Z0_TOP - drop, can_in) + top_context() + parts_meshes(top_parts(look, lit, True, lift_), cut)


SB_B = ((-10, 320), (-340, 340), (850, 1430)); SB_T = ((-10, 320), (-340, 340), (2110, 2700))
ZB, ZT = H.ZB_BOT, H.ZB_TOP
NAME = {1: ("Look 1: gondola stations", "look1_stations.png"), 2: ("Look 2: railway signals", "look2_signals.png")}


def panels(look):
    yf = H.Y_IN if look == 1 else H.MY[0]
    hs = "tower" if look == 1 else "mast"
    gap_side = CH["look%d" % look]["base"]["smallest_gap_to_swept"][0]
    P = []
    # 1 bottom, from the room
    n1 = [((H.BX, -(yf + 1), ZB), (0.03, 0.84), "one sensor half inside each %s,\nat this height (view 4)" % hs)]
    if look == 1: n1 += [((149, 30, 1182), (0.56, 0.10), "light strip behind a diffuser\nunder the sign, 9 LEDs"), ((149, -90, 1150), (0.03, 0.70), "8 lamp hole for later")]
    else: n1 += [((116, 86, 1196), (0.56, 0.80), "green lamp lit on both heads.\n3 LEDs of cut strip or three\n8 round LEDs behind the lenses")]
    P.append(dict(title="1  Pick-up, from the room at eye level", cap="Gondola docked, can in. " + STATE["green"].capitalize() + ". The can blocks the beam at its end. View 2 shows the full beam.",
                  ms=lambda: scene_base(look, "green", True), eye=(800, -330, 1430), tgt=(72, 0, 1108), fov=24, sb=SB_B, notes=n1, sign="base"))
    # 2 bottom, can taken
    P.append(dict(title="2  Pick-up, can taken", cap="Beam runs clear through both end windows of the gondola, %.0f between the two LED tips. Lights shown red (wait) as an example." % CH["look%d" % look]["base"]["beam_span"],
                  ms=lambda: scene_base(look, "red", False), eye=(760, 300, 1190), tgt=(78, 0, 1100), fov=24, sb=SB_B,
                  notes=[((H.BX, 20, ZB), (0.36, 0.88), "infrared beam, drawn red.\nThe real beam cannot be seen"), ((H.BX, 69, ZB), (0.70, 0.74), "through the end window")], sign="base"))
    # 3 plan
    n3 = [((60, 73, 1200), (0.66, 0.34), "gap %s to\ngondola: %.1f" % (hs, yf - 71.0)), ((10, 55, 1040), (0.03, 0.10), "strap to the rail side slot\n(M5 and T-nut), behind the cart"),
          ((2, 113 if look == 1 else 100, 1150), (0.72, 0.10), "screwed to the wall")]
    if look == 1: n3 += [((142, -20, 1200), (0.30, 0.90), "sign beam %.1f in front\nof the gondola path" % (H.BEAM_BOX[0] - 132.1))]
    else: n3 += [((106, -86, 1245), (0.04, 0.86), "signal head, %.1f to\nthe gondola path" % gap_side)]
    P.append(dict(title="3  Pick-up, from above", cap="Wall at the top of the picture. Nothing fixed is inside the gondola path plus 3. Smallest gap here: %.1f." % gap_side,
                  ms=lambda: scene_base(look, "green", True, beam=False), eye=(78, 0, 3300), tgt=(78, 0, 1100), fov=8.3, up=(-1, 0, 0), sb=SB_B, notes=n3, sign=None))
    # 4 side cut-away
    if look == 1:
        n4 = [((H.BX, -80, ZB), (0.50, 0.86), "sensor half 20 x 10 x 8 in a sleeve,\nLED through a 3.4 hole"), ((40, -87, ZB - 40), (0.04, 0.90), "wire to the wall, then to\nthe rail slot and down"),
              ((9, -58, 1038), (0.04, 0.66), "rail strap"), ((2, -113, 1180), (0.04, 0.10), "wall screw ears"), ((141, -40, 1182), (0.62, 0.06), "cut strip inside the sign beam")]
    else:
        n4 = [((H.BX, -84, ZB), (0.52, 0.86), "sensor half 20 x 10 x 8 in a pocket\nin the mast, LED through a 3.4 hole"), ((40, -86, 1006), (0.30, 0.94), "wire down the mast, along the arm to the wall"),
              ((9, -60, 1006), (0.04, 0.80), "rail strap"), ((2, -100, 1166), (0.04, 0.10), "wall pads, 2 screws each"), ((103, -86, 1213), (0.64, 0.12), "3 LEDs of cut strip\nbehind the lenses")]
    P.append(dict(title="4  Pick-up, cut-away from the end", cap="Housing shells drawn clear. Beam line through the end window; wire route in orange. The %s fixes to the wall and to the C-beam side slot." % hs,
                  ms=lambda: scene_base(look, "green", False, cut=True), eye=(330, -700, 1200), tgt=(74, 0, 1100), fov=25, sb=SB_B, notes=n4, sign=None))
    # 5 top arriving
    n5 = [((H.BX, 0, ZT), (0.05, 0.84), "beam waits clear; the can\nrolling in blocks it")]
    if look == 1: n5 += [((147, -30, 2534), (0.04, 0.10), "eave strip, amber"), ((150, 0, 2400), (0.62, 0.90), "ramp from the train track")]
    else: n5 += [((118, -40, 2557), (0.04, 0.08), "amber lamp lit"), ((150, 0, 2400), (0.62, 0.90), "ramp from the train track")]
    P.append(dict(title="5  Top, gondola arriving empty", cap="Seen from shelf height (from the floor the shelf hides part of it). " + STATE["amber"].capitalize() + ". Gondola 110 below its stop.",
                  ms=lambda: scene_top(look, "amber", drop=110.0), eye=(720, -400, 2640), tgt=(80, 0, 2440), fov=26, sb=SB_T, notes=n5, sign="top"))
    # 6 top exploded
    lf = 45.0
    if look == 1:
        n6 = [((60, 60, 2528 + lf + 20), (0.50, 0.02), "roof lifted 45 to show inside.\nOne piece, sits on both towers"), ((H.BX, 80, ZT), (0.70, 0.62), "sensor half"),
              ((135, 40, 2528 + lf + 6), (0.04, 0.14), "cut strip, 9 LEDs"), ((100, 100, 2396), (0.70, 0.88), "towers stand on the shelf\nand screw to the wall")]
    else:
        n6 = [((H.BX, 0, 2539 + lf), (0.50, 0.02), "bridge lifted 45 to show inside.\nGirder and wall stays are one flat print"), ((H.BX, 84, ZT), (0.72, 0.62), "sensor half in the leg"),
              ((100, 110, 2397), (0.66, 0.90), "leg foot screwed to the shelf")]
    P.append(dict(title="6  Top, pulled apart", cap="Gondola at its stop with a can in, beam blocked. Shells drawn clear. %s %.1f above the highest point the gondola reaches."
                  % (("Roof underside is", H.SUM_Z[1] - CH["swept"]["z"][1]) if look == 1 else ("Signal heads start", H.GIRD_Z[0] - 1 - CH["swept"]["z"][1])),
                  ms=lambda: scene_top(look, "green", cut=True, lift_=lf, can_in=True), eye=(640, 460, 2740), tgt=(70, 0, 2495), fov=30, sb=SB_T, notes=n6, sign="top", lift=lf))
    return P


def sheet(look, only=None):
    title, fname = NAME[look]
    pw, ph, cap = 786, 700, 96; W = 3 * pw + 4 * 10; H0 = 150
    im = Image.new("RGB", (W, H0 + 2 * (ph + cap) + 10), (255, 255, 255)); dr = ImageDraw.Draw(im)
    dr.text((14, 8), "Gondola lift sensor and light housings. " + title, font=font(48, True), fill=BLUE)
    dr.text((14, 68), "Shaded 3D views to scale, mm. Two Adafruit break-beam pairs (one at the top, one at the pick-up) and status lights. The red line is the infrared beam; the real beam is invisible.", font=font(25), fill=INK)
    dr.text((14, 102), "Concept render, not a checked model. Sizes of housings are estimates; lift, gondola and can are taken from the existing models. Train, pusher and guard are not drawn.", font=font(25), fill=(150, 30, 30))
    fn = font(20)
    for k, p in enumerate(panels(look)):
        if only is not None and k + 1 != only: continue
        x = 10 + (k % 3) * (pw + 10); y = H0 + (k // 3) * (ph + cap)
        pic, cam = shot(p["ms"](), p["eye"], p["tgt"], pw, ph, p["fov"], p.get("up", (0, 0, 1)), p["sb"])
        im.paste(pic, (x, y))
        if p["sign"]: signs(im, cam, (x, y), look, p["sign"], p.get("lift", 0.0))
        for p3, txy, text in p["notes"]: note(dr, cam, (x, y), p3, txy, text, fn, pw, ph)
        dr.rectangle((x, y, x + pw, y + ph), outline=(90, 98, 110), width=3)
        label(dr, x + 14, y + 12, p["title"], font(28, True))
        wrap(dr, x + 4, y + ph + 8, p["cap"], font(22), 76)
        print("panel", k + 1, flush=True)
    out = HERE + "/" + (fname if only is None else "_test.png"); im.save(out); print(out)


# ---------------- both looks on the whole lift ----------------
def scene_full(look):
    yw = 900.0
    ms = [rbox(-8, 0, -yw, yw, 0, 2700, "wall"), rbox(-8, 1500, -yw, yw, -10, 0, "floor")]
    for name, grp, kind, x, y, z in L.boxes(H.Z0_BOT + G.ZPC):
        if kind in ("guard", "basket", "can", "foam"): continue
        if kind == "wheel": ms.append(cyl((x[0], (y[0] + y[1]) / 2, (z[0] + z[1]) / 2), (x[1], (y[0] + y[1]) / 2, (z[0] + z[1]) / 2), (y[1] - y[0]) / 2, "black"))
        else: ms.append(rbox(x[0], x[1], y[0], y[1], z[0], z[1], KIND.get(kind, "print")))
    ms += gondola(H.Z0_BOT, True) + top_context(yw)
    ms += parts_meshes(base_parts(look, "green", True)) + parts_meshes(top_parts(look, "red"))
    return ms


def sheet_side():
    fw, fh, zw, zh = 700, 1900, 470, 945; colw = fw + 10 + zw; W = 2 * colw + 3 * 14; H0 = 150
    im = Image.new("RGB", (W, H0 + fh + 150), (255, 255, 255)); dr = ImageDraw.Draw(im)
    dr.text((14, 8), "Gondola lift sensor and light housings: both looks on the whole lift", font=font(48, True), fill=BLUE)
    dr.text((14, 68), "Three-quarter view from the room, to scale. Rail 1500 long on the wall, gondola docked at the pick-up with a can in: pick-up lights green, top lights red.", font=font(25), fill=INK)
    dr.text((14, 102), "Concept render, not a checked model. Figure is 1.75 m tall for scale. Train, pusher and guard are not drawn. The red beam line is infrared in reality and invisible.", font=font(25), fill=(150, 30, 30))
    fn = font(20); sb = ((-10, 1500), (-900, 900), (-10, 2700))
    for i, look in enumerate((1, 2)):
        ms0 = scene_full(look); ms = ms0 + person(300, 350)
        x = 14 + i * (colw + 14); y = H0
        pic, cam = shot(ms, (3900, -1700, 1700), (120, 170, 1330), fw, fh, 36.5, sbox=sb, sres=3600)
        im.paste(pic, (x, y)); signs(im, cam, (x, y), look, "base"); signs(im, cam, (x, y), look, "top")
        for p3, txy, text in (((0, 330, 2400), (0.56, 0.035), "train shelf, track at 2.40 m"), ((60, 100, 2540), (0.03, 0.035), "top of the %s: %.2f m" % ("summit roof" if look == 1 else "signal heads", CH["look%d" % look]["top"]["z"][1] / 1000)),
                              ((40, 40, 1750), (0.03, 0.42), "C-beam rail 40 x 80 x 1500,\nlead screw inside"), ((80, -121, 1100), (0.03, 0.66), "pick-up, can centre\nat 1.09 m"),
                              ((30, 0, 905), (0.03, 0.82), "lift motor"), ((300, 350, 1750), (0.70, 0.27), "1.75 m")):
            note(dr, cam, (x, y), p3, txy, text, fn, fw, fh)
        dr.rectangle((x, y, x + fw, y + fh), outline=(90, 98, 110), width=3)
        label(dr, x + 14, y + 12, NAME[look][0], font(30, True))
        for j, (tt, eye, tgt, wh) in enumerate((("Top, enlarged", (1050, -900, 2760), (90, 0, 2440), "top"), ("Pick-up, enlarged", (1050, -900, 1330), (80, 0, 1105), "base"))):
            xx = x + fw + 10; yy = y + j * (zh + 10)
            pic, cam = shot(ms0, eye, tgt, zw, zh, 21, sbox=sb, sres=3600)
            im.paste(pic, (xx, yy)); signs(im, cam, (xx, yy), look, wh)
            dr.rectangle((xx, yy, xx + zw, yy + zh), outline=(90, 98, 110), width=3); label(dr, xx + 12, yy + 10, tt, font(26, True))
        print("look", look, flush=True)
    c = CH
    t = ("Look 1: %d printed parts, about %.0f g (est.). Widest %.0f, sticks out %.0f from the wall.      Look 2: %d printed parts, about %.0f g (est.). Widest %.0f, sticks out %.0f from the wall.\n"
         "Both looks use the same beam line (%.1f from the wall, %.1f above the gondola floor) and stay outside the gondola path plus 3. Smallest gap: Look 1 %.1f, Look 2 %.1f. Ceiling height is not known; check it against the top heights above."
         % (c["look1"]["printed_part_count"], c["look1"]["print_mass_g"], c["look1"]["top"]["width_y"], c["look1"]["base"]["size_x"][1], c["look2"]["printed_part_count"], c["look2"]["print_mass_g"], c["look2"]["top"]["width_y"],
            c["look2"]["top"]["size_x"][1], H.BX, G.BEAM[1], min(c["look1"][k]["smallest_gap_to_swept"][0] for k in ("base", "top")), min(c["look2"][k]["smallest_gap_to_swept"][0] for k in ("base", "top"))))
    wrap(dr, 14, H0 + fh + 14, t, font(24), 215)
    im.save(HERE + "/looks_side_by_side.png"); print("looks_side_by_side.png")


if __name__ == "__main__":
    CH = H.run_checks(); json.dump(CH, open(HERE + "/check_housings.json", "w"), indent=1)
    a = [v for v in sys.argv[1:] if "=" not in v] or ["look1", "look2", "side"]
    only = next((int(v[2:]) for v in sys.argv[1:] if v.startswith("p=")), None)
    if "look1" in a: sheet(1, only)
    if "look2" in a: sheet(2, only)
    if "side" in a: sheet_side()
