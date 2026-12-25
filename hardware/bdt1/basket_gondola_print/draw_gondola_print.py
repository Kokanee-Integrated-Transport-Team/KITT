"""Sheets for the printable gondola basket: gondola_print_render.png, gondola_print_parts.png, gondola_print_assembly.png.
Run after gondola_print.py (reads check_gondola_print.json). Usage: py draw_gondola_print.py [render] [parts] [assembly]"""
import sys, os, json, math, shutil, textwrap
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import gondola_print as G
from kitt_r3d import Mesh, mat, MATS, Scene, Camera, render, to_pil

HERE = G.HERE; DL = os.path.expanduser("~/Downloads/")  # second copy of each picture
J = json.load(open(HERE + "/check_gondola_print.json"))
BLUE = (0, 60, 160); INK = (30, 34, 40)
def font(n, b=False): return ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf" if b else "C:/Windows/Fonts/arial.ttf", n)
def _s(c): return tuple(((v + 0.055) / 1.055) ** 2.4 if v > 0.04045 else v / 12.92 for v in c)
for n, c, sp, sh, al in (("white", (0.96, 0.96, 0.95), 0.16, 28, 1), ("blue", (0.08, 0.36, 0.80), 0.25, 35, 1), ("pad", (0.16, 0.18, 0.24), 0, 5, 1), ("alu", (0.76, 0.78, 0.80), 0.45, 40, 1),
                         ("print", (0.42, 0.45, 0.50), 0.15, 25, 1), ("black", (0.09, 0.09, 0.10), 0.3, 40, 1), ("wall", (0.90, 0.89, 0.85), 0, 5, 1), ("steel", (0.66, 0.67, 0.70), 0.6, 60, 1),
                         ("can", (0.80, 0.12, 0.10), 0.6, 60, 1), ("red", (0.95, 0.10, 0.10), 0, 5, 1), ("bed", (0.30, 0.31, 0.33), 0.05, 10, 1), ("ghost", (0.75, 0.85, 0.95), 0, 5, 0.35)):
    mat(n, _s(c), sp, sh, al)
BG = dict(bg_top=(0.66, 0.74, 0.84), bg_bot=(0.40, 0.48, 0.58))


def M(m, material, move=None):
    if move is not None: m = m.translate(list(move))
    g = m.to_mesh(); return Mesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), **MATS[material])


def basket(move=(0, 0, 0), skip=(), ex=None):
    """printed parts in place. ex = dict part -> extra move."""
    out = []
    for k, m in G.ASM.items():
        if k in skip: continue
        d = np.array(move, float) + np.array((ex or {}).get(k, (0, 0, 0)), float)
        out.append(M(m, G.COLOUR[k], d))
    return out


def lift(z_lo=-150.0, z_hi=150.0, knob=True):
    """wall, C-beam, gantry plate with wheels, hanger plate, thumb screw (local axes)"""
    s = [M(G.box(G.X_WALL - 6, G.X_WALL, -260, 260, z_lo - 40, z_hi + 40), "wall"),
         M(G.box(G.X_WALL, G.X_WALL + 20, -40, 40, z_lo, z_hi) + G.box(G.X_WALL + 20, G.X_RAIL_FRONT, -40, -20, z_lo, z_hi) + G.box(G.X_WALL + 20, G.X_RAIL_FRONT, 20, 40, z_lo, z_hi), "alu"),
         M(G.rod_z(4, G.X_WALL + 30, 0, z_lo, z_hi), "steel"), M(G.GANTRY, "alu"), M(G.HANGER, "print"), M(G.NUTS, "steel")]
    w = G.Manifold()
    for sy in (-1, 1):
        for sz in (-1, 1): w += G.rod_x(11.95, sy * G.NUT_Y, G.ZPC + sz * G.NUT_Z, G.X_WALL + 30 - 5.1, G.X_WALL + 30 + 5.1)
    s.append(M(w, "black"))
    if knob: s.append(M(G.KNOB + G.rod_x(2.5, 0, G.THUMB_Z, -8, 3), "black"))
    return s


def can(): return M(G.can_at(), "can")
def pad(): return M(G.PAD, "pad")
def beam(with_can):
    b = G.rod_y(2.0, G.BEAM[0], G.BEAM[1], -G.GUARD_HY, G.GUARD_HY)
    if with_can: b = b - G.box(-99, 199, -G.LCAN / 2, G.GUARD_HY + 1, -99, 199)        # stops at the can end
    return [M(b, "red"), M(G.box(G.BEAM[0] - 4, G.BEAM[0] + 4, -G.GUARD_HY - 8, -G.GUARD_HY, G.BEAM[1] - 4, G.BEAM[1] + 4), "black"),
            M(G.box(G.BEAM[0] - 4, G.BEAM[0] + 4, G.GUARD_HY, G.GUARD_HY + 8, G.BEAM[1] - 4, G.BEAM[1] + 4), "black")]


def shot(meshes, eye, tgt, w, h, fov=29, light=None):
    sc = Scene(); sc.add(meshes)
    lt = light or ((0.55, -0.5, 0.75) if eye[2] > 0 else (0.6, 0.2, 0.5))
    return to_pil(render(sc, Camera(eye, tgt, fov, w, h), ss=2, ao_scale=30, shadow_res=3000, light=lt, **BG))


def label(dr, x, y, t, f, fill=BLUE):
    bb = dr.textbbox((x, y), t, font=f); dr.rounded_rectangle((bb[0] - 6, bb[1] - 6, bb[2] + 6, bb[3] + 6), 6, fill=(255, 255, 255)); dr.text((x, y), t, font=f, fill=fill)


def wrap(dr, x, y, t, f, width, fill=INK, gap=6):
    for para in t.split("\n"):
        for line in textwrap.wrap(para, width) or [""]:
            dr.text((x, y), line, font=f, fill=fill); y += f.size + gap
    return y


def save(im, name):
    im.save(HERE + "/" + name); shutil.copy(HERE + "/" + name, DL + name); print(name)


# ---------------------------------------------------------------------------------------------------
def sheet_render():
    w, h = 1300, 1000
    im = Image.new("RGB", (2 * w + 30, 2 * h + 150), (255, 255, 255)); dr = ImageDraw.Draw(im)
    dr.text((14, 10), "Beer lift basket: ski gondola cabin. Printable model, shaded 3D views, to scale.", font=font(50, True), fill=BLUE)
    dr.text((14, 70), "Same four views as the approved concept render. Model as exported to the print file. Not printed or tested.", font=font(30), fill=INK)
    views = [("From the room, above", (340, -250, 190), (25, 0, 32), 1), ("From below, as seen at the top of travel", (300, 230, -150), (25, 0, 25), 1),
             ("End on", (150, -420, 70), (30, 0, 30), 1), ("Can removed", (300, 210, 230), (30, 0, 25), 0)]
    for k, (title, eye, tgt, wc) in enumerate(views):
        ms = basket() + lift() + [pad()] + ([can()] if wc else [])
        x = 10 + (k % 2) * (w + 10); y = 130 + (k // 2) * (h + 10)
        im.paste(shot(ms, eye, tgt, w, h), (x, y)); dr.rectangle((x, y, x + w, y + h), outline=(90, 98, 110), width=3)
        label(dr, x + 16, y + 14, title, font(34, True))
    save(im, "gondola_print_render.png")


# ---------------------------------------------------------------------------------------------------
def sheet_parts():
    sl = J["slice"]; parts = {p["part"]: p for p in J["parts"]}
    W = 3300; im = Image.new("RGB", (W, 1840), (255, 255, 255)); dr = ImageDraw.Draw(im)
    dr.text((30, 20), "Gondola basket: printed parts, laid as printed", font=font(60, True), fill=BLUE)
    dr.text((30, 96), "Bambu X1, 0.4 nozzle, ASA, 0.2 layers, 3 walls, 15 % infill, no supports. File: GONDOLA_BASKET_PRINT_THIS.3mf (3 plates). Dimensions in mm. Not printed or tested.", font=font(30), fill=INK)
    pw, ph = 1060, 800
    for pi, objs in enumerate(G.PLATES):
        ms = [M(G.box(0, 256, 0, 256, -3, 0), "bed")]
        for name, pl, (cx, cy) in objs:
            ref = G.print_pose(pl[0][0]); b = ref.bounding_box(); d = (cx - (b[0] + b[3]) / 2, cy - (b[1] + b[4]) / 2, 0)
            for k, e in pl: ms.append(M(G.print_pose(k), G.COLOUR[k], d))
        x = 30 + pi * (pw + 30); y = 160
        im.paste(shot(ms, (128 + 330, 128 - 330, 330), (128, 128, 40), pw, ph, fov=36, light=(0.4, -0.6, 0.8)), (x, y)); dr.rectangle((x, y, x + pw, y + ph), outline=(90, 98, 110), width=3)
        s = sl[pi] if sl else None
        label(dr, x + 14, y + 12, "Plate %d: %s" % (pi + 1, G.PLATE_NAMES[pi]), font(32, True))
        if s: label(dr, x + 14, y + ph - 54, "%.1f g white, %.1f g blue, %d h %02d min (slicer)" % (s["grams_white"], s["grams_blue"], s["minutes"] // 60, s["minutes"] % 60), font(30, True), INK)
    # table
    cols = [("Part", 30), ("Colour", 760), ("Plate", 960), ("Size as printed", 1080), ("How it lies on the bed", 1400), ("Supports", 2040), ("Mass (EST split)", 2560)]
    y = 1000; f = font(30); fb = font(30, True)
    for t, x in cols: dr.text((x, y), t, font=fb, fill=BLUE)
    dr.line((30, y + 42, W - 30, y + 42), fill=BLUE, width=3); y += 56
    plate_of = {k: pi for pi, objs in enumerate(G.PLATES) for _, pl, _ in objs for k, _ in pl}
    sup = dict(tub="none. Hook, bosses and tab grow at 45 deg. Bridges: 15 over back windows, 5 over slots", end_wall_pos="none", end_wall_neg="none", inlay_pos="none", inlay_neg="none",
               roof="none. Tall and thin: brim on", hanger_arm="none", stripe="none")
    for k, p in parts.items():
        pi = plate_of[k]
        if sl:
            tot = sum(parts[q]["cm3"] for q in parts if plate_of[q] == pi and G.COLOUR[q] == G.COLOUR[k])
            g = (sl[pi]["grams_white"] if G.COLOUR[k] == "white" else sl[pi]["grams_blue"]) * p["cm3"] / tot
        else: g = p["cm3"] * G.RHO_ASA
        row = [p["name"], G.COLOUR[k], str(pi + 1), "%.0f x %.0f x %.1f high" % tuple(p["size"]), p["how"], sup[k], "%.1f g" % g]
        yy = y
        for (t, x), v, wd in zip(cols, row, (46, 12, 5, 20, 40, 34, 12)): yy = max(yy, wrap(dr, x, y, v, f, wd))
        dr.line((30, yy + 4, W - 30, yy + 4), fill=(200, 204, 210), width=1); y = yy + 16
    n = J["numbers"]
    y += 14
    if sl:
        mins = sum(s["minutes"] for s in sl)
        t = ("Totals from the slicer (Bambu Studio command line, Bambu ASA profile): printed %.1f g, print time %d h %02d min for the three plates. With the foam pad and screws (7 g EST): %.1f g. Target 125 g, limit 150 g.\n"
             % (n["mass_printed_g"], mins // 60, mins % 60, n["mass_total_g"]))
    else: t = "Slicer not run. Mass from model volume x 1.07 g/cm3: %.1f g (EST upper bound).\n" % n["mass_printed_g"]
    t += ("Mass per part is the plate total split by part volume (EST). Layer direction of the tub: layers lie across the hook section, so the hook profile is printed as continuous loops and the load does not peel layers.\n"
          "End walls print outside face down with the blue skyline, stripe and gable as the first 3 layers (needs the AMS). Without an AMS: print the inlays alone (stl/inlay_pos.stl, inlay_neg.stl) and glue them into the 0.6 deep pockets.\n"
          "Slicer warning on all plates: bed temperature above the filament softening point (normal for ASA on a textured plate; close the door, no part cooling fan boost). The slicer summary listed plate 3 under filament slot 1; the file sets those objects to filament 2 (blue). Check the colours in Bambu Studio before printing.")
    wrap(dr, 30, y, t, f, 215)
    save(im, "gondola_print_parts.png")


# ---------------------------------------------------------------------------------------------------
def section(im, x0, y0, w, h):
    """2D section through the cleat on the centre line, 7 px per mm"""
    dr = ImageDraw.Draw(im); k = 5.5; ox = x0 + 150; oz = y0 + 415
    P = lambda x, z: (ox + x * k, oz - z * k)
    poly = lambda pts, fill, outline=INK: dr.polygon([P(*p) for p in pts], fill=fill, outline=outline)
    dr.rectangle((x0, y0, x0 + w, y0 + h), outline=(90, 98, 110), width=3)
    z0, z1 = G.HANG_Z; pt, pb = G.ZPC + 62.5, G.ZPC - 62.5
    poly([(-14, max(pb, -52)), (-8, max(pb, -52)), (-8, pt), (-14, pt)], (200, 204, 210))                    # gantry plate
    poly([(-8, -52), (0, -52), (0, z1), (-8, z1 - G.BEVEL)], (120, 128, 140))                                 # hanger plate
    poly(G.HOOK, (255, 255, 255)); poly([(0, -10), (3, -10), (3, 61.8), (0, 61.8)], (255, 255, 255))           # hook and back wall
    poly([(0, G.THUMB_Z - 9.5), (3, G.THUMB_Z - 9.5), (3, -9), (0, -9)], (255, 255, 255))                      # tab
    poly([(3, -20), (30, -20), (30, -18), (10, -18), (5, -13), (5, -3.5), (30, -2.3), (30, -0.3), (3, -1.3)], (255, 255, 255))
    poly([(3, 16), (7, 16), (7, 40), (3, 40)], (60, 66, 80))                                                   # pad
    poly([(-8, G.THUMB_Z - 2.5), (3, G.THUMB_Z - 2.5), (3, G.THUMB_Z + 2.5), (-8, G.THUMB_Z + 2.5)], (20, 20, 22))
    poly([(3, G.THUMB_Z - 8), (12, G.THUMB_Z - 8), (12, G.THUMB_Z + 8), (3, G.THUMB_Z + 8)], (20, 20, 22))
    f = font(26); fb = font(28, True)
    dr.text((x0 + 16, y0 + 12), "Section through the cleat (centre line)", font=font(32, True), fill=BLUE)
    def note(x, z, tx, ty, t):
        a = P(x, z); dr.line((a[0], a[1], tx, ty + 14), fill=BLUE, width=2); dr.ellipse((a[0] - 4, a[1] - 4, a[0] + 4, a[1] + 4), fill=BLUE)
        wrap(dr, tx + 6, ty, t, f, 50, INK, 4)
    tx = x0 + 400
    note(-11, 48, tx, y0 + 70, "Gantry plate 125 x 125 x 6 (bought)")
    note(-4, 27, tx, y0 + 130, "Hook, 74 wide, 0.3 clear of the gantry plate")
    note(-4, 12.3, tx, y0 + 220, "45 deg bevel: top edge 8 lower at the plate side. The hook sits on it; weight pulls the basket to the plate.")
    note(5, 22, tx, y0 + 340, "Foam pad 4 thick on the basket back wall")
    note(-4, -8, tx, y0 + 420, "Hanger plate 80 x 8 x 87.5 (printed, on the lift). Top front edge 25 above the plate centre.")
    note(10, G.THUMB_Z, tx, y0 + 540, "M5 x 16 thumb screw into an M5 insert in the hanger plate: on the centre line, 24 below the plate centre")
    dr.text((x0 + 16, y0 + h - 44), "To take off: thumb screw out, lift 7 or more, pull out.", font=fb, fill=INK)


def sheet_assembly():
    pw, ph, cap = 1060, 760, 210
    W = 4 * pw + 5 * 30; H = 150 + 2 * (ph + cap) + 30
    im = Image.new("RGB", (W, H), (255, 255, 255)); dr = ImageDraw.Draw(im)
    dr.text((30, 20), "Gondola basket: assembly, hooking onto the lift, and the break-beam line", font=font(60, True), fill=BLUE)
    dr.text((30, 96), "No glue. No sensor, wire or electronics on the basket. Dimensions in mm. Not printed or tested.", font=font(30), fill=INK)
    bm = J["numbers"]["beam"]
    steps = [
        ("1  Stripe", "Slide the blue stripe into the dovetail groove along the tub front, from either end. The end walls then trap it.",
         basket(skip=("end_wall_pos", "end_wall_neg", "inlay_pos", "inlay_neg", "roof", "hanger_arm"), ex=dict(stripe=(0, -70, 0))), (330, -260, 150), (35, -15, 10)),
        ("2  Pad and end walls", "Stick the 110 x 24 x 4 foam pad on the back wall between the two ribs. Fit each end wall with three M3 x 10 countersunk screws into the tub bosses (2.5 pilot holes). Do not overtighten.",
         basket(skip=("roof", "hanger_arm"), ex=dict(end_wall_pos=(0, 45, 0), inlay_pos=(0, 45, 0), end_wall_neg=(0, -45, 0), inlay_neg=(0, -45, 0))) + [pad()], (360, -300, 190), (35, 0, 20)),
        ("3  Roof and hanger arm", "Fix the arm to the roof with two M3 x 6 pan head screws from below. Set the roof on the back wall, between the end walls. One M3 x 8 countersunk screw through each end wall into the roof gusset.",
         basket(ex=dict(roof=(0, 0, 22), hanger_arm=(0, 0, 44))) + [pad()], (400, -330, 240), (30, 0, 48)),
        ("4  Hook on", "Hold the basket about 9 high, push its back wall flat on the hanger plate, lower it onto the bevel. The hook is 74 wide on the 80 plate: centre it by eye.",
         basket(move=(14, 0, 9), skip=("end_wall_neg", "inlay_neg")) + lift(knob=False), (60, -430, 40), (20, 0, 15)),
        ("5  Lock", "Fit the M5 x 16 thumb screw through the tab under the belly into the insert in the hanger plate. Finger tight.",
         basket() + lift(), (190, -200, -230), (15, 0, -15)),
        ("6  Break-beam line (sensor fixed on the guard, not on the basket)",
         "Straight line along the track through both end windows at the can centre: %.1f above the basket floor, %.1f from the wall face (%.1f from the hanger plate face). A %.0f wide cylinder on the line touches nothing when the basket is empty; a can at rest blocks it. Left: empty. Right: can in."
         % (bm["z_above_floor"], bm["x_from_wall_face"], bm["x_from_hanger_face"], bm["clear_diameter"]), None, None, None),
    ]
    pos = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)]
    fcap = font(28); ft = font(34, True)
    for (title, text, ms, eye, tgt), (cx, cy) in zip(steps, pos):
        x = 30 + cx * (pw + 30); y = 150 + cy * (ph + cap)
        if ms is None:
            hw = pw // 2
            a = shot(basket() + [pad()] + beam(False), (330, -400, 150), (38, 0, 30), hw, ph)
            b = shot(basket() + [pad(), can()] + beam(True), (330, -400, 150), (38, 0, 30), hw, ph)
            im.paste(a, (x, y)); im.paste(b, (x + hw, y)); dr.line((x + hw, y, x + hw, y + ph), fill=(255, 255, 255), width=4)
        else: im.paste(shot(ms, eye, tgt, pw, ph), (x, y))
        dr.rectangle((x, y, x + pw, y + ph), outline=(90, 98, 110), width=3)
        label(dr, x + 14, y + 12, title, ft)
        wrap(dr, x + 6, y + ph + 12, text, fcap, 78)
    x = 30 + 3 * (pw + 30)
    section(im, x, 150, pw, ph)
    y = 150 + ph + 14
    y = wrap(dr, x + 6, y, "Layer direction: the tub is printed on end, so the hook section above is printed as continuous loops. Static load about 5 N.", fcap, 78)
    y = 150 + ph + cap
    dr.rectangle((x, y, x + pw, y + ph + cap - 20), outline=(90, 98, 110), width=3)
    dr.text((x + 16, y + 12), "Hardware", font=ft, fill=BLUE)
    hw = ("6  M3 x 10 countersunk screw, for plastic or machine thread (end walls to tub)\n2  M3 x 8 countersunk screw (end walls to roof gussets)\n2  M3 x 6 pan head screw (arm to roof)\n"
          "1  M5 x 16 thumb screw, knob 16 or less (item 24 of the lift parts list)\n1  M5 heat-set insert in the hanger plate (lift side)\n1  Foam pad 110 x 24 x 4, self-adhesive\n\n"
          "What the hanger plate on the lift must match\n- 80 wide x 8 thick, front face flat\n- top front edge 25.0 above the gantry plate centre, as in lift_design.py (HOOK_Z)\n"
          "- 45 deg bevel over the full 8, low side against the gantry plate\n- M5 insert on the centre line, 24.0 below the plate centre\n- nothing standing proud of the front face below the bevel\n"
          "- wheel nuts no more than 7.8 off the gantry plate (0.2 to the basket back wall)")
    wrap(dr, x + 16, y + 64, hw, fcap, 74)
    save(im, "gondola_print_assembly.png")


if __name__ == "__main__":
    a = sys.argv[1:] or ["render", "parts", "assembly"]
    if "render" in a: sheet_render()
    if "parts" in a: sheet_parts()
    if "assembly" in a: sheet_assembly()
