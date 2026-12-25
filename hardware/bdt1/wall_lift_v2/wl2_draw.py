"""Pictures for wall lift v2: wall_lift_v2_3d.png and wall_lift_v2_sections.png.   Run: py wl2_draw.py [3d|sections]
Renderer and cart solids are read from ../basket_gondola_print and ../gondola_cart_mount (not edited)."""
import sys, os
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
sys.path.insert(0, HERE); sys.path.append(HERE + "/../gondola_cart_mount"); sys.path.append(HERE + "/../basket_gondola_print")
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
import wl2_model as W
import cm_model as M
from cm_model import G
from manifold3d import Manifold
from kitt_r3d import Mesh, mat, MATS, Scene, Camera, render, to_pil

INK = (30, 34, 40)
def font(n, b=False): return ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf" if b else "C:/Windows/Fonts/arial.ttf", n)
def _s(c): return tuple(((v + 0.055) / 1.055) ** 2.4 if v > 0.04045 else v / 12.92 for v in c)
for n, c, sp, sh, al in (("white", (0.96, 0.96, 0.95), 0.16, 28, 1), ("blue", (0.08, 0.36, 0.80), 0.25, 35, 1), ("pad", (0.16, 0.18, 0.24), 0, 5, 1), ("alu", (0.20, 0.21, 0.23), 0.45, 40, 1),
                         ("hanger", (0.60, 0.66, 0.74), 0.15, 25, 1), ("black", (0.10, 0.10, 0.11), 0.3, 40, 1), ("plate", (0.42, 0.44, 0.48), 0.4, 40, 1), ("wall", (0.90, 0.89, 0.85), 0, 5, 1),
                         ("steel", (0.72, 0.73, 0.76), 0.6, 60, 1), ("can", (0.80, 0.12, 0.10), 0.6, 60, 1), ("print", (1.0, 0.50, 0.05), 0.2, 30, 1), ("brass", (0.85, 0.65, 0.20), 0.5, 40, 1),
                         ("rubber", (0.75, 0.10, 0.45), 0.0, 5, 1), ("magnet", (0.90, 0.10, 0.10), 0.6, 60, 1), ("green", (0.10, 0.60, 0.25), 0.2, 30, 1), ("cover", (0.95, 0.62, 0.30), 0.2, 30, 1), ("brkt", (0.55, 0.57, 0.60), 0.4, 40, 1)):
    mat(n, _s(c), sp, sh, al)
BG = dict(bg_top=(0.80, 0.85, 0.91), bg_bot=(0.58, 0.64, 0.72))


def Mm(m, material, move=None):
    if move is not None: m = m.translate(list(move))
    g = m.to_mesh(); return Mesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), **MATS[material])
def R(m, s_pc): return m.translate([W.X_HANGER_FACE, 0.0, s_pc - M.ZC])          # cart mount local frame to the rail frame


WH, SP, WHN = M.wheels(); NB, NBS = M.nut_block(); HD, SH = M.fixing_screws()
def cart(s_pc, gondola=True, can=False, hanger=True):
    o = [Mm(R(M.plate_solid(), s_pc), "plate"), Mm(R(WH, s_pc), "black"), Mm(R(SP + WHN + NBS, s_pc), "steel"), Mm(R(NB, s_pc), "green")]
    if hanger: o += [Mm(R(M.HANGER, s_pc), "hanger"), Mm(R(HD, s_pc), "steel"), Mm(W.catch_magnet(s_pc), "magnet")]
    if gondola: o += [Mm(R(m, s_pc), G.COLOUR[k]) for k, m in M.GONDOLA.items()] + [Mm(R(G.PAD, s_pc), "pad")]
    if can: o.append(Mm(R(G.can_at(), s_pc), "can"))
    return o


SWT, LVT = W.switch(W.S_SW_TOP, True); SWB, LVB = W.switch(W.S_SW_BOT, False)
def fixed(cover=True, wall=True, rail=True, s0=-140.0, s1=1600.0, cart_at=None):
    cs_, cn_ = W.catch_screw(cart_at)
    o = [Mm(cs_ + cn_, "steel"), Mm(W.TOP, "print"), Mm(W.BOTTOM, "print"), Mm(W.lead_screw(), "steel"), Mm(W.bearings() + W.shims(), "steel"), Mm(W.collar(), "brass"), Mm(W.coupler(), "brass"),
         Mm(W.motor(), "black"), Mm(SWT + SWB, "blue"), Mm(LVT + LVB, "steel"), Mm(W.pads(), "rubber"), Mm(W.wall_brackets(), "brkt"), Mm(W.cheek_screws(), "steel")]
    if rail: o.append(Mm(W.rail(), "alu"))
    if cover: o.append(Mm(W.COVER_M, "cover"))
    if wall: o.append(Mm(W.box(-10, 0, -420, 420, s0, s1), "wall"))
    return o


def shot(meshes, eye, tgt, w, h, fov=26, light=None):
    sc = Scene(); sc.add(meshes); cam = Camera(eye, tgt, fov, w, h)
    return to_pil(render(sc, cam, ss=2, ao_scale=30, shadow_res=3000, light=light or (0.55, -0.5, 0.75), **BG)).convert("RGB"), cam
def proj(cam, p):
    q, _ = cam.project([p]); return float(q[0][0]), float(q[0][1])
def tag(im, cam, p3, text, dx=0, dy=0, f=None):
    f = f or font(25); dr = ImageDraw.Draw(im); x, y = proj(cam, p3); tx, ty = x + dx, y + dy
    bb = dr.multiline_textbbox((tx, ty), text, font=f, spacing=4)
    ax = bb[0] - 8 if dx >= 0 else bb[2] + 8; ay = (bb[1] + bb[3]) / 2
    dr.line((x, y, ax, ay), fill=(20, 20, 20), width=3); dr.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(20, 20, 20))
    dr.rounded_rectangle((bb[0] - 8, bb[1] - 6, bb[2] + 8, bb[3] + 8), 6, fill=(255, 255, 255), outline=(60, 60, 60))
    dr.multiline_text((tx, ty), text, font=f, fill=INK, spacing=4)
def title(im, text, sub=None):
    dr = ImageDraw.Draw(im); dr.rectangle((0, 0, im.width, 54 if not sub else 88), fill=(255, 255, 255))
    dr.text((14, 8), text, font=font(32, True), fill=INK)
    if sub: dr.text((14, 50), sub, font=font(24), fill=INK)
    return im


def draw_3d():
    Wd, Hd = 3600, 2400; wa = 800; wc = (Wd - wa) // 3; hr = Hd // 2
    T, P = W.S_PC_TOP, W.S_PC_PICK
    # A whole lift
    a, ca = shot(fixed(cart_at=T) + cart(T) + cart(P, can=True), (3900, -3400, 1500), (60, 0, 760), wa, Hd, 21)
    tag(a, ca, (95, -70, W.S_TOP_EDGE + 20), "gondola at the top\n(roll-off from the unloader)", -330, -110)
    tag(a, ca, (95, -70, W.S_BOT_EDGE_PICK + 60), "gondola at the pick-up,\n1350 lower", -360, -170)
    tag(a, ca, (40, -40, 750), "black C-beam 40 x 80 x 1500,\nflat on the wall", 90, -40)
    tag(a, ca, (10, -50, 950), "wall brackets,\n4 levels", -300, 40)
    tag(a, ca, (54, -40, -40), "motor under the rail,\nin a printed cover", -330, 60)
    tag(a, ca, (30, 0, 1515), "top end mount", 60, -90)
    title(a, "A  Whole lift", "gondola shown at both ends of the travel")
    # B top end
    b, cb = shot(fixed(s0=1300, cart_at=T) + cart(T, gondola=False), (330, -330, 1640), (28, 4, 1478), wc, hr, 24)
    tag(b, cb, (W.X_AXIS, -12, W.S_COLLAR0 + 4), "lock collar on a shim:\nthe screw hangs here", -330, -150)
    tag(b, cb, (W.X_AXIS + 8, -3, W.S_TOP_FACE + 0.5), "F688ZZ bearing,\nflange up", 150, -190)
    tag(b, cb, (20, -45.2, 1503), "printed top mount ON the\nrail end, channel left clear", -200, 150)
    tag(b, cb, (10, -47, 1490), "M5 x 10 and T-nut,\n2 each side", -150, 300)
    tag(b, cb, (43, -30, 1499), "rubber stop pad\n(one each side)", 120, 60)
    tag(b, cb, (43, -20, W.S_TOP_EDGE - 2), "cart plate at the top\nposition, 6 below the pad", 90, 230)
    tag(b, cb, (W.CATCH_X, W.CATCH_Y, W.S_TOP_FACE + 5), "magnet catch: loose M4 screw\nwith nyloc nut, head down", 60, -330)
    tag(b, cb, (W.CATCH_X + 3, W.CATCH_Y - 4, W.S_MAG_TOP_AT_TOP - 1.5), "8 x 3 magnet glued\non the hanger top", -250, 420)
    title(b, "B  Top end", "cart at the top position, gondola off")
    # C bottom end, cover off
    c, cc = shot(fixed(cover=False, s1=330) + cart(P, gondola=False), (360, -400, 150), (30, 0, 8), wc, hr, 26)
    tag(c, cc, (51, -10, -35), "NEMA 17, shaft up", 60, 130)
    tag(c, cc, (W.X_AXIS + 9, -3, 17), "coupler 5 to 8 inside\nthe channel end", 170, 20)
    tag(c, cc, (39.5, -15, 36), "tower with the bottom\nF688ZZ, flange down", -420, -40)
    tag(c, cc, (45, -30, 40), "stop post with pad\n(one each side)", -400, 110)
    tag(c, cc, (30, -45.2, -5), "printed bottom mount;\nmotor on 4 x M3 x 10", -300, 220)
    tag(c, cc, (46.4, -20, W.S_BOT_EDGE_PICK + 30), "cart plate and hanger\nat the pick-up", 150, -30)
    title(c, "C  Bottom end", "motor cover taken off, gondola off")
    # D cart from the wall side, rail and wall removed
    d, cd = shot([Mm(W.lead_screw(), "steel")] + cart(700.0), (-260, -230, 800), (40, 0, 698), wc, hr, 22, light=(-0.5, -0.5, 0.7))
    tag(d, cd, (30, -17, 700 - 3.5), "anti-backlash nut block\non 2 x M5 x 20 and\nstand-offs", -270, 340)
    tag(d, cd, (30, -14.25, 730), "mini V wheel (4),\nruns inside the channel", -280, -190)
    tag(d, cd, (W.X_PB, 30, 735), "cart plate\n77.15 x 77.15 x 6", 190, -40)
    tag(d, cd, (30, 0, 630), "T8 screw, 8 mm lead", 80, -90)
    tag(d, cd, (50, 39, 670), "hanger and gondola\n(gondola_cart_mount)", 40, 150)
    title(d, "D  Cart, seen from the wall side", "rail and wall taken away")
    # E bottom switch and stops
    e, ce = shot(fixed(cover=False, s1=330) + cart(P, gondola=False, hanger=False), (300, 330, 190), (38, 26, 62), wc, hr, 22, light=(0.55, 0.5, 0.75))
    tag(e, ce, (W.RAIL_D + W.SW_T, W.SW_Y0 + 5, 72), "bottom switch on the ear,\n2 x M2 x 12 in slots:\nwiped by the plate side edge", 40, -330)
    tag(e, ce, (43, 30, W.S_PAD_BOT - 1), "rubber pad on the stop post,\n6 below the plate edge", -440, 220)
    tag(e, ce, (W.X_PF, 0, W.S_BOT_EDGE_PICK + 20), "cart plate at the pick-up\n(hanger not shown)", -280, -200)
    tag(e, ce, (39.9, 50, 20), "switch ear", 100, 120)
    title(e, "E  Bottom switch and stops", "cart at the pick-up, seen from the right")
    # F top switch and stops
    f, cf = shot(fixed(s0=1300, cart_at=T) + cart(T, gondola=False, hanger=False), (300, 330, 1400), (38, 26, 1486), wc, hr, 22, light=(0.55, 0.5, 0.75))
    tag(f, cf, (W.RAIL_D + W.SW_T, W.SW_Y0 + 5, 1484), "top switch (home),\nhinge end down", 60, 230)
    tag(f, cf, (43, 30, 1499), "pad under the top mount", -450, -180)
    tag(f, cf, (W.X_PF, 0, W.S_TOP_EDGE - 30), "cart plate at\nthe top position", -280, 200)
    title(f, "F  Top switch and stops", "seen from the right and below")
    im = Image.new("RGB", (Wd, Hd), "white")
    im.paste(a, (0, 0))
    for i, p in enumerate((b, c, d)): im.paste(p, (wa + i * wc, 0))
    for i, p in enumerate((e, f)): im.paste(p, (wa + i * wc, hr))
    # notes box
    dr = ImageDraw.Draw(im); x0, y0 = wa + 2 * wc + 30, hr + 30
    dr.text((x0, y0), "Wall lift v2", font=font(40, True), fill=INK)
    lines = ["Not printed, built or tested. Design only.", "", "Rail: C-beam 40 x 80, 1500, on the wall face.",
             "Cart: owner's standard plate, wheels in the channel.", "End mounts: printed, ON the rail ends.",
             "Screw: T8, 8 mm lead, 1500 long, hung from the top.", "Travel 1350 (1364.8 possible).", "225 rpm, 30 mm/s, 45 s each way.",
             "Motor: bottom, under the rail, in a cover.", "Stops: rubber pads on both sides of the screw.", "Switches: beside the plate, wiped by its edge.", "Parked at the top: magnet catch holds it, motor off.",
             "", "Orange: printed parts.  Pink: rubber pads.", "Blue: switches.  Green: nut block.  Red: magnet.", "", "Dimensions: wall_lift_v2_sections.png"]
    for i, t in enumerate(lines): dr.text((x0, y0 + 70 + i * 40), t, font=font(27), fill=INK)
    for x in (wa, wa + wc, wa + 2 * wc): dr.line((x, 0, x, Hd), fill="white", width=6)
    dr.line((wa, hr, Wd, hr), fill="white", width=6)
    im.save(HERE + "/wall_lift_v2_3d.png"); print("wall_lift_v2_3d.png", im.size)


# ---------------------------------------------------------------- sections (matplotlib)
C = dict(rail="#3a3d42", pr="#f39a3d", steel="#b9bcc4", brass="#d9a633", plate="#7d828c", hang="#9fb0c4", pad="#c2187a", motor="#2b2b2e", wall="#e6e2d6", sw="#2a6fd0", nut="#2a9d50", cover="#f6c79a")
def rect(ax, x0, x1, y0, y1, c, z=2, ec="k", lw=0.8, **k): ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=c, ec=ec, lw=lw, zorder=z, **k))
def dim_v(ax, x, y0, y1, text, side=1, fs=9, col="k"):
    ax.annotate("", (x, y0), (x, y1), arrowprops=dict(arrowstyle="<->", lw=0.9, color=col), zorder=9)
    ax.text(x + side * 1.2, (y0 + y1) / 2, text, fontsize=fs, va="center", ha="left" if side > 0 else "right", color=col, zorder=9, bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9))
def dim_h(ax, y, x0, x1, text, fs=9, up=1, col="k"):
    ax.annotate("", (x0, y), (x1, y), arrowprops=dict(arrowstyle="<->", lw=0.9, color=col), zorder=9)
    ax.text((x0 + x1) / 2, y + up * 1.0, text, fontsize=fs, ha="center", va="bottom" if up > 0 else "top", color=col, zorder=9, bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9))
def note(ax, xy, xt, text, fs=9):
    ax.annotate(text, xy, xt, fontsize=fs, arrowprops=dict(arrowstyle="-", lw=0.8), va="center", zorder=10, bbox=dict(fc="white", ec="0.4", pad=1.5))


def sec_top(ax):
    s0, s1 = 1404, 1530
    rect(ax, -8, 0, s0, s1, C["wall"], 1); rect(ax, 0, 20, s0, 1500, C["rail"]); rect(ax, 20, 40, s0, 1500, "#8a8d93", 1, ec="0.4", ls="--")
    rect(ax, 0, W.X_FRONT, 1500, W.S_TOP_FACE, C["pr"], 3); rect(ax, W.X_AXIS - 8.08, W.X_AXIS + 8.08, 1500, W.S_TOP_FACE, "white", 4)
    rect(ax, W.X_AXIS - 4, W.X_AXIS + 4, s0, W.S_SCREW_TOP, C["steel"], 5)
    rect(ax, W.X_AXIS - 8, W.X_AXIS + 8, W.S_TOP_FACE - 4, W.S_TOP_FACE, C["steel"], 6); rect(ax, W.X_AXIS - 9, W.X_AXIS + 9, W.S_TOP_FACE, W.S_TOP_FACE + 1, C["steel"], 6)
    rect(ax, W.X_AXIS - 6, W.X_AXIS + 6, W.S_COLLAR0 - 1, W.S_COLLAR0, "#e8e8e8", 6); rect(ax, W.X_AXIS - 12.5, W.X_AXIS + 12.5, W.S_COLLAR0, W.S_COLLAR0 + 8, C["brass"], 6)
    rect(ax, W.X_PB, W.X_FRONT, W.S_PAD_TOP, 1500, C["pad"], 6)
    pc = W.S_PC_TOP
    rect(ax, W.X_PB, W.X_PF, pc - W.PLATE / 2, W.S_TOP_EDGE, C["plate"], 5); rect(ax, W.X_PF, W.X_HANGER_FACE, pc - W.PLATE / 2 - 20.6, W.S_TOP_EDGE - 2, C["hang"], 5)
    for u in (30, -30): ax.add_patch(Circle((W.X_AXIS, pc + u), W.WHEEL_OD / 2, fc="#222", ec="k", zorder=4, alpha=0.55)); rect(ax, W.X_AXIS - 4.4, W.X_AXIS + 4.4, pc + u - 7.6, pc + u + 7.6, "#222", 4, alpha=0.35)
    rect(ax, W.X_AXIS - 6, W.X_AXIS + 6, pc - 20, pc + 13, C["nut"], 6)
    hb = W.S_MAG_TOP_AT_TOP
    rect(ax, W.NOSE[0], W.NOSE[1], 1500, W.S_TOP_FACE, C["pr"], 3, alpha=0.6, ls="--")
    rect(ax, W.CATCH_X - 4, W.CATCH_X + 4, hb - 3, hb, "#d22", 7)
    rect(ax, W.CATCH_X - 3.5, W.CATCH_X + 3.5, hb, hb + 4, C["steel"], 7); rect(ax, W.CATCH_X - 2, W.CATCH_X + 2, hb + 4, hb + 24, C["steel"], 7)
    rect(ax, W.CATCH_X - 4, W.CATCH_X + 4, W.S_TOP_FACE + 0.5, W.S_TOP_FACE + 6.3, "#e8e8e8", 8)
    note(ax, (W.CATCH_X + 3, hb + 2), (78, 1476), "magnet catch (at y -31, on the left hanger ear):\n8 x 3 magnet glued on the hanger top, under the\nhead of a loose M4 x 20 hanging in the nose.\nLifted 0.5 here, 3.5 at the trip point, 6.5 at the pad")
    note(ax, (W.CATCH_X + 3, W.S_TOP_FACE + 3.5), (78, 1522), "nyloc nut and washer:\nsets the hang height")
    ax.plot([W.X_AXIS, W.X_AXIS], [s0, s1], "k-.", lw=0.6, zorder=8)
    ax.text(72, 1444, "plate top edge to the rail end: 8\n= 3 back-off to the switch trip point\n+ 3 trip point to the pad + 2 pad", fontsize=8, va="center")
    dim_v(ax, 58, 1500, W.S_TOP_FACE, "9", fs=8)
    dim_v(ax, 58, W.S_TOP_FACE, W.S_COLLAR0, "1+1", fs=8)
    dim_v(ax, 58, W.S_COLLAR0, W.S_COLLAR0 + 8, "8", fs=8)
    dim_v(ax, 70, 1500, W.S_SCREW_TOP, "19.5 screw above\nthe rail end", fs=8)
    dim_v(ax, 52, pc - W.PLATE / 2, W.S_TOP_EDGE, "plate 77.15", fs=8)
    ax.text(108, 1506, "rail top end  s 1500\n(2473 above floor in the models)\nabove it: top mount 9, flange 1 + shim 1, collar 8", fontsize=8, va="center"); ax.plot([-8, 140], [1500, 1500], "k:", lw=0.7, zorder=8)
    ax.text(72, 1456, "plate top edge, top position  s 1492", fontsize=8, va="center")
    note(ax, (W.X_AXIS - 10, W.S_COLLAR0 + 4), (-48, 1524), "lock collar: the screw\nhangs on it")
    note(ax, (W.X_AXIS - 8.5, W.S_TOP_FACE + 0.5), (-48, 1514), "F688ZZ, flange up")
    note(ax, (10, 1504), (-48, 1503), "printed top mount\non the rail end")
    note(ax, (W.X_AXIS, pc + 30), (-48, 1476), "top wheels: 2.96 inside the\nrail end at the hard stop")
    note(ax, (W.X_AXIS - 5, pc), (-48, 1452), "nut block")
    note(ax, (43.3, 1499), (-48, 1490), "rubber pads, on the line of the\nrail legs (y 21 to 38 each side)")
    note(ax, (50, pc - 20), (-48, 1432), "hanger (8.7); gondola in front")
    ax.set_xlim(-52, 150); ax.set_ylim(s0, s1); ax.set_aspect("equal"); ax.set_xlabel("from the wall face"); ax.set_ylabel("s, from the rail bottom end")
    ax.set_title("1  Top end mount, section on the screw axis (cart at the top position)", fontsize=12, loc="left", weight="bold")


def sec_bot(ax):
    s0, s1 = -72, 150
    rect(ax, -8, 0, s0, s1, C["wall"], 1); rect(ax, 0, 20, 0, s1, C["rail"]); rect(ax, 20, 40, 0, s1, "#8a8d93", 1, ec="0.4", ls="--")
    c = W.COVER; rect(ax, 0, c["x1"], c["s0"], c["s1"], C["cover"], 1, alpha=0.6)
    rect(ax, 0, 52, W.S_MOTOR_FACE, 0, C["pr"], 3); rect(ax, W.X_AXIS - 11.5, W.X_AXIS + 11.5, W.S_MOTOR_FACE, 0, "white", 4)
    rect(ax, W.TOWER_X[0], W.TOWER_X[1], 0, W.S_BOSS[1], C["pr"], 2, alpha=0.45); rect(ax, W.TOWER_X[0], W.TOWER_X[1], W.S_BOSS[0], W.S_BOSS[1], C["pr"], 3)
    rect(ax, W.X_AXIS - 8.08, W.X_AXIS + 8.08, W.S_BOSS[0], W.S_BOSS[1], "white", 4)
    rect(ax, W.RAIL_D + 0.3, W.X_POST, 0, W.POST_TOP, C["pr"], 3, alpha=0.8); rect(ax, W.X_PB, W.X_POST, W.POST_TOP, W.S_PAD_BOT, C["pad"], 6)
    h = W.MOTOR_SQ / 2; rect(ax, W.X_AXIS - h, W.X_AXIS + h, W.S_MOTOR_BOT, W.S_MOTOR_FACE, C["motor"], 3)
    rect(ax, W.X_AXIS - 2.5, W.X_AXIS + 2.5, W.S_MOTOR_FACE, W.S_SHAFT_TIP, "#e8e8e8", 7)
    rect(ax, W.X_AXIS - 9.5, W.X_AXIS + 9.5, *W.S_COUPLER, C["brass"], 6, alpha=0.75)
    rect(ax, W.X_AXIS - 4, W.X_AXIS + 4, W.S_SCREW_BOT, s1, C["steel"], 7)
    rect(ax, W.X_AXIS - 6, W.X_AXIS + 6, W.S_COUPLER[1], W.S_COUPLER[1] + 1, "#e8e8e8", 7)
    rect(ax, W.X_AXIS - 9, W.X_AXIS + 9, W.S_BRG_BOT, W.S_BRG_BOT + 1, C["steel"], 6); rect(ax, W.X_AXIS - 8, W.X_AXIS + 8, W.S_BRG_BOT + 1, W.S_BRG_BOT + 5, C["steel"], 6)
    pc = W.S_PC_PICK
    rect(ax, W.X_PB, W.X_PF, W.S_BOT_EDGE_PICK, pc + W.PLATE / 2, C["plate"], 5); rect(ax, W.X_PF, W.X_HANGER_FACE, W.S_BOT_EDGE_PICK - 20.63, pc + W.PLATE / 2 - 2, C["hang"], 5)
    for u in (30, -30): ax.add_patch(Circle((W.X_AXIS, pc + u), W.WHEEL_OD / 2, fc="#222", ec="k", zorder=4, alpha=0.55))
    rect(ax, W.X_AXIS - 6, W.X_AXIS + 6, pc - 20, pc + 13, C["nut"], 8)
    ax.plot([W.X_AXIS, W.X_AXIS], [s0, s1], "k-.", lw=0.6, zorder=9); ax.plot([-8, 70], [0, 0], "k:", lw=0.7, zorder=8)
    ax.annotate("8 = 2 pad + 3 pad to the trip point\n   + 3 trip point to the pick-up", (57, 61), (100, 50), fontsize=8, va="center", arrowprops=dict(arrowstyle="-", lw=0.8), zorder=9)
    dim_v(ax, 62, 0, W.POST_TOP, "56.85 stop post", fs=8)
    dim_v(ax, 62, W.S_MOTOR_FACE, 0, "10 base", fs=8)
    dim_v(ax, 62, W.S_MOTOR_BOT, W.S_MOTOR_FACE, "48 motor", fs=8)
    dim_v(ax, 100, 0, W.S_SCREW_BOT, "19.5 screw end above\nthe rail end", fs=8)
    dim_h(ax, -64, 0, W.X_AXIS - h, "8.85", fs=8, up=-1)
    ax.text(72, -24, "rail bottom end  s 0\n(973 above floor in the models)", fontsize=8, va="center"); ax.plot([-8, 140], [0, 0], "k:", lw=0.7, zorder=8)
    ax.text(72, W.S_BOT_EDGE_PICK + 10, "plate bottom edge at the pick-up  s 64.85", fontsize=8, va="center")
    note(ax, (W.X_AXIS - 9.5, 12), (-100, 34), "coupler 5 to 8, D19 L25:\n9.75 of screw, 9.75 of shaft,\n5.5 between")
    note(ax, (W.X_AXIS - 8.5, W.S_BRG_BOT + 2.5), (-100, 62), "F688ZZ, flange down, in the\ntower bridge. 0.5 above the\nshim on the coupler")
    note(ax, (W.TOWER_X[0] + 2, 6), (-100, 12), "tower walls in the channel\n(each side of the coupler)")
    note(ax, (5, -5), (-100, -8), "printed bottom mount")
    note(ax, (W.X_AXIS - 15, -35), (-100, -36), "NEMA 17, shaft up,\n4 x M3 x 10")
    note(ax, (3, -62), (-100, -62), "printed cover")
    note(ax, (W.X_AXIS, pc - 30), (-100, 120), "bottom wheels: 19.8 above the\ntower at the hard stop")
    note(ax, (50, W.S_BOT_EDGE_PICK - 12), (-100, 92), "hanger tail passes 0.9\nin front of the stop posts")
    ax.set_xlim(-105, 200); ax.set_ylim(s0, s1); ax.set_aspect("equal"); ax.set_xlabel("from the wall face"); ax.set_ylabel("s, from the rail bottom end")
    ax.set_title("2  Bottom end mount and motor, section on the screw axis (cart at the pick-up)", fontsize=12, loc="left", weight="bold")


def sec_plan(ax):
    rect(ax, -60, 60, -8, 0, C["wall"], 1); rect(ax, -40, 40, 0, 20, C["rail"]); rect(ax, -40, -20, 20, 40, C["rail"]); rect(ax, 20, 40, 20, 40, C["rail"])
    rect(ax, -W.PLATE / 2, W.PLATE / 2, W.X_PB, W.X_PF, C["plate"], 5); rect(ax, -39, 39, W.X_PF, W.X_HANGER_FACE, C["hang"], 5)
    for v in (-14.25, 14.25): rect(ax, v - 7.6, v + 7.6, W.X_AXIS - 4.4, W.X_AXIS + 4.4, "#222", 4); rect(ax, v - 5, v + 5, W.X_AXIS + 4.4, W.X_PB, C["steel"], 4)
    ax.add_patch(Circle((0, W.X_AXIS), 4, fc=C["steel"], ec="k", zorder=6)); rect(ax, -17, 17, W.X_AXIS - 6, W.X_AXIS + 6, C["nut"], 3, alpha=0.5)
    for k in (1, -1):
        rect(ax, min(k * W.Y_CH0, k * W.Y_CH1), max(k * W.Y_CH0, k * W.Y_CH1), 2, 40, C["pr"], 3, alpha=0.8)
        rect(ax, min(k * 21, k * 38), max(k * 21, k * 38), W.X_PB, W.X_POST, C["pad"], 6, alpha=0.55, hatch="//")
    rect(ax, W.Y_CH1, W.EAR_Y1, W.EAR_X[0], W.EAR_X[1], C["pr"], 3); rect(ax, W.SW_Y0, W.SW_Y0 + W.SW_H, 40, 40 + W.SW_T, C["sw"], 6)
    rect(ax, W.NOSE[2], W.NOSE[3], W.NOSE[0], W.NOSE[1], C["pr"], 6, alpha=0.5, ls="--"); ax.add_patch(Circle((W.CATCH_Y, W.CATCH_X), 4, fc="#d22", ec="k", zorder=7))
    note(ax, (W.CATCH_Y, W.CATCH_X), (-190, 64), "magnet catch: 8 x 3 magnet on the hanger top,\nnose of the top mount above it (dashed)")
    rect(ax, -71, 71, W.X_HANGER_FACE, W.X_HANGER_FACE + 3, "white", 4); ax.text(0, W.X_HANGER_FACE + 6.5, "gondola back wall", ha="center", fontsize=8)
    x = -52
    for a, b, t in ((0, 40, "40 C-beam"), (40, 40.4, "0.4 gap (EST)"), (40.4, 46.4, "6 plate"), (46.4, 55.1, "8.7 hanger")):
        ax.annotate("", (x, a), (x, b), arrowprops=dict(arrowstyle="<->" if b - a > 2 else "-", lw=0.9)); ax.plot([x - 2, x + 2], [a, a], "k-", lw=0.6); ax.plot([x - 2, x + 2], [b, b], "k-", lw=0.6)
        ax.text(x - 3, (a + b) / 2 - (1.5 if b - a < 2 else 0), t, ha="right", va="center", fontsize=9)
    ax.annotate("", (-100, 0), (-100, 55.1), arrowprops=dict(arrowstyle="<->", lw=1.1)); ax.text(-104, 27, "55.1 wall to the hanger face\n= 40 + 0.4 + 6 + 8.7", ha="right", va="center", fontsize=10, weight="bold")
    ax.plot([-104, -39], [55.1, 55.1], "k:", lw=0.7); ax.plot([-104, -40], [0, 0], "k:", lw=0.7)
    ax.annotate("", (58, 0), (58, 30), arrowprops=dict(arrowstyle="<->", lw=0.9)); ax.text(60, 15, "30 screw axis and\nwheel plane", va="center", fontsize=9); ax.plot([0, 60], [30, 30], "k-.", lw=0.6)
    note(ax, (W.SW_Y0 + 5, 43), (62, 50), "switch, beside the plate:\n2.2 from its side edge")
    note(ax, (30, 43), (62, 64), "stop pads (hatched), both sides,\nwithin the plate thickness")
    note(ax, (43, 12), (62, 4), "cheek of the end mount,\nM5 x 10 and T-nut at 10 and 30")
    note(ax, (47, 38.5), (62, 36), "switch ear")
    ax.set_xlim(-215, 140); ax.set_ylim(-12, 72); ax.set_aspect("equal"); ax.set_xlabel("across the rail (y)"); ax.set_ylabel("from the wall face")
    ax.set_title("4  Wall distance chain, plan section through the cart (looking down)", fontsize=12, loc="left", weight="bold")


def chains(ax):
    ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 100)
    ax.set_title("3  Chains along the rail (bars not to scale)", fontsize=12, loc="left", weight="bold")
    def bar(y, segs, total, label):
        n = len(segs); wsum = sum(s[2] for s in segs); x = 2
        ax.text(2, y + 10.5, label, fontsize=10.5, weight="bold")
        for t, v, wgt, col in segs:
            w = 96 * wgt / wsum; rect(ax, x, x + w, y, y + 7, col, 2); ax.text(x + w / 2, y + 3.5, ("%g" % v), ha="center", va="center", fontsize=9.5, weight="bold", zorder=5)
            ax.text(x + w / 2, y - 1.2, t, ha="center", va="top", fontsize=8.2, zorder=5); x += w
        ax.text(98, y + 10.5, "= %g" % total, ha="right", fontsize=11, weight="bold")
    bar(78, [("stop posts on the\nbottom mount", 56.85, 2.2, C["pr"]), ("pad", 2, 0.8, C["pad"]), ("trip point\nto pad", 3, 1, "#ddd"), ("pick-up to\ntrip point", 3, 1, "#ddd"), ("cart plate", 77.15, 2, C["plate"]),
             ("travel, pick-up to top", 1350, 5, "#cfe3f7"), ("top to\ntrip point", 3, 1, "#ddd"), ("trip point\nto pad", 3, 1, "#ddd"), ("pad", 2, 0.8, C["pad"])], 1500, "Rail, bottom end to top end")
    bar(50, [("screw in\nthe coupler", 9.75, 1.5, C["brass"]), ("shim and\n0.5 gap", 1.5, 1.2, "#ddd"), ("bottom\nbearing", 5, 1.2, C["steel"]),
             ("free screw in the channel\n(the nut travels here)", 1464.25, 4.5, "#cfe3f7"), ("top mount 9\nand flange 1", 10, 1.5, C["pr"]), ("shim", 1, 0.8, "#ddd"), ("collar", 8, 1.2, C["brass"]), ("proud", 0.5, 0.8, "#ddd")],
        1500, "Lead screw, bottom end (s 19.5) to top end (s 1519.5)")
    ax.text(2, 37, "Order the screw at 150 cm; 1495 to 1505 works. Motor face is 10 below the rail bottom end; shaft 9.75 into the coupler, 5.5 to the screw end.\n"
                   "Travel available: 1350 used; 1364.8 if the stop posts are cut to 2 above the bearing tower; 1406.8 if the bottom mount\n"
                   "were fully below the rail end (needs a screw about 1550 long). The v1 end blocks in the channel gave 1332.8.\n"
                   "Heights above the floor in the models (track rail top 2400): rail 973 to 2473; screw top 2492.5; plate top edge at the top 2465;\n"
                   "top pad 2471; plate bottom edge at the pick-up 1037.85; bottom pad 1031.85; motor 915 to 963; cover bottom 909.\n"
                   "Real track height about 2642 (unmeasured): every height moves by the same amount as the track.",
            fontsize=9.6, va="top", linespacing=1.5)
    ax.text(2, 9, "Not printed, built or tested. Bought part sizes are from seller pages or standard drawings; EST = estimate.\n"
                  "Wheels and nut block are drawn from the cart mount model. The pads and posts are off the section plane (on the line of the rail legs).", fontsize=9, va="top", color="0.25", linespacing=1.5)


def draw_sections():
    fig = plt.figure(figsize=(24, 16), dpi=150)
    gs = fig.add_gridspec(2, 2, width_ratios=[1, 1], height_ratios=[1.25, 1], left=0.04, right=0.985, top=0.95, bottom=0.05, wspace=0.10, hspace=0.16)
    sec_top(fig.add_subplot(gs[0, 0])); sec_bot(fig.add_subplot(gs[0, 1])); chains(fig.add_subplot(gs[1, 0])); sec_plan(fig.add_subplot(gs[1, 1]))
    fig.suptitle("Wall lift v2: sections and chains (mm)", fontsize=16, weight="bold", x=0.04, ha="left")
    fig.savefig(HERE + "/wall_lift_v2_sections.png"); print("wall_lift_v2_sections.png")


if __name__ == "__main__":
    a = sys.argv[1:] or ["sections", "3d"]
    if "sections" in a: draw_sections()
    if "3d" in a: draw_3d()
