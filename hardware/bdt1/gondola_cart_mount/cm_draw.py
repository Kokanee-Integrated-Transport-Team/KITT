"""cart_mount_3d.png for the standard C-Beam plate (cart inside the channel): assembled from the room side, gondola off showing the screws,
exploded with the assembly order, sections through the fixings.   Run: py cm_draw.py"""
import sys, os, io, math
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch
import cm_model as M
from cm_model import G, L, P, Manifold, box, rod_x, rod_y, rod_z
sys.path.append(M.HERE + "/../basket_gondola_print")
from kitt_r3d import Mesh, mat, MATS, Scene, Camera, render, to_pil

HERE = M.HERE
INK = (30, 34, 40); BLUE = (0, 60, 160)
def font(n, b=False): return ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf" if b else "C:/Windows/Fonts/arial.ttf", n)
def _s(c): return tuple(((v + 0.055) / 1.055) ** 2.4 if v > 0.04045 else v / 12.92 for v in c)
for n, c, sp, sh, al in (("white", (0.96, 0.96, 0.95), 0.16, 28, 1), ("blue", (0.08, 0.36, 0.80), 0.25, 35, 1), ("pad", (0.16, 0.18, 0.24), 0, 5, 1), ("alu", (0.76, 0.78, 0.80), 0.45, 40, 1),
                         ("hanger", (0.60, 0.66, 0.74), 0.15, 25, 1), ("black", (0.10, 0.10, 0.11), 0.3, 40, 1), ("plate", (0.22, 0.23, 0.26), 0.4, 40, 1), ("wall", (0.90, 0.89, 0.85), 0, 5, 1),
                         ("steel", (0.66, 0.67, 0.70), 0.6, 60, 1), ("accent", (0.50, 0.51, 0.49), 0.15, 25, 1), ("can", (0.80, 0.12, 0.10), 0.6, 60, 1), ("screw", (1.0, 0.45, 0.0), 0.3, 30, 1), ("brass", (0.85, 0.65, 0.20), 0.5, 40, 1)):
    mat(n, _s(c), sp, sh, al)
BG = dict(bg_top=(0.80, 0.85, 0.91), bg_bot=(0.58, 0.64, 0.72))


def Mm(m, material, move=None):
    if move is not None: m = m.translate(list(move))
    g = m.to_mesh(); return Mesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), **MATS[material])


def gondola(move=(0, 0, 0), accent="blue"):
    """white PLA with tower blue PLA accents (owner choice 2026-12-24)."""
    return [Mm(m, G.COLOUR[k] if G.COLOUR[k] == "white" else accent, move) for k, m in M.GONDOLA.items()] + [Mm(G.PAD, "pad", move)]


WH, SP, WHN = M.wheels(); NB, NBS = M.nut_block(); HD, SH = M.fixing_screws(); LHD, LSH, LNUT = M.lock_screw(); PH = M.plate_heads(0.4); MAG = M.magnet(-1); ZHT = M.z_hanger_top()
def cart(wall=True, z=(-190.0, 190.0)):
    s = [Mm(M.beam(*z), "alu"), Mm(M.lead_screw(*z), "steel"), Mm(M.plate_solid(), "plate"), Mm(WH, "black"), Mm(SP + WHN + NBS + PH, "steel"), Mm(NB, "black")]
    if wall: s.append(Mm(M.wall(z[0] - 60, z[1] + 60, 330), "wall"))
    return s


def shot(meshes, eye, tgt, w, h, fov=26, light=None):
    sc = Scene(); sc.add(meshes); cam = Camera(eye, tgt, fov, w, h)
    return to_pil(render(sc, cam, ss=2, ao_scale=30, shadow_res=3000, light=light or (0.55, -0.5, 0.75), **BG)).convert("RGB"), cam


def proj(cam, p):
    q, _ = cam.project([p]); return float(q[0][0]), float(q[0][1])
def tag(im, cam, p3, text, dx=0, dy=0, f=None, num=None):
    f = f or font(24); dr = ImageDraw.Draw(im); x, y = proj(cam, p3); tx, ty = x + dx, y + dy
    bb = dr.multiline_textbbox((tx, ty), text, font=f, spacing=4)
    ax = bb[0] - 8 if dx >= 0 else bb[2] + 8; ay = (bb[1] + bb[3]) / 2
    dr.line((x, y, ax, ay), fill=(20, 20, 20), width=3); dr.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(20, 20, 20))
    dr.rounded_rectangle((bb[0] - 8, bb[1] - 6, bb[2] + 8, bb[3] + 8), 6, fill=(255, 255, 255), outline=(60, 60, 60))
    dr.multiline_text((tx, ty), text, font=f, fill=INK, spacing=4)
    if num is not None:
        r = 20; cx, cy = (bb[0] - 8 - r - 4, ay) if dx >= 0 else (bb[2] + 8 + r + 4, ay)
        dr.ellipse((cx - r, cy - r, cx + r, cy + r), fill=BLUE); w = dr.textlength(str(num), font=font(26, True)); dr.text((cx - w / 2, cy - 15), str(num), font=font(26, True), fill=(255, 255, 255))


# ---------------------------------------------------------------- panels
def panel_a(w, h):
    hw = [Mm(HD + SH, "screw"), Mm(LHD + LSH, "screw")]
    base = gondola() + [Mm(M.HANGER, "hanger"), Mm(G.can_at(), "can"), Mm(MAG, "steel")] + cart() + hw
    wa = int(w * 0.58)
    a, ca = shot(base, (560, -400, 300), (22, 0, 8), wa, h, 24)
    b, cb = shot(base, (110, -760, -20), (10, 0, 8), w - wa, h, 21)
    tag(a, ca, (0, -34, -36), "cart hanger (grey ASA): plain face\nbelow the gondola, no screw in it", -230, 150)
    tag(b, cb, (-11.7, -38.6, 40), "cart plate, on the\nface of the beam", -40, -330)
    tag(b, cb, (-4, -39, -30), "hanger: no screw\non its edge", 20, 150)
    im = Image.new("RGB", (w, h), "white"); im.paste(a, (0, 0)); im.paste(b, (wa, 0))
    d = ImageDraw.Draw(im); ye = G.HY + G.W_END; zb = -30.0; xb = 80.0                 # length dimension under the front edge, on the left view
    p0, p1 = proj(ca, (xb, -ye, zb)), proj(ca, (xb, ye, zb))
    d.line((*p0, *p1), fill=BLUE, width=4)
    for q, e in ((p0, (xb, -ye, -18.0)), (p1, (xb, ye, -18.0))):
        d.line((*q, *proj(ca, e)), fill=BLUE, width=3); d.ellipse((q[0] - 6, q[1] - 6, q[0] + 6, q[1] + 6), fill=BLUE)
    t = "%.0f long outside, %.0f inside\n(was 138 and 133). Can 123" % (2 * ye, 2 * G.HY); mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    bb = d.multiline_textbbox((mx - 20, my + 34), t, font=font(24), spacing=4); d.rounded_rectangle((bb[0] - 8, bb[1] - 6, bb[2] + 8, bb[3] + 8), 6, fill="white", outline=BLUE, width=2)
    d.multiline_text((mx - 20, my + 34), t, font=font(24), fill=BLUE, spacing=4)
    ImageDraw.Draw(im).line((wa, 0, wa, h), fill="white", width=6)
    return im


def panel_b(w, h):
    base = [Mm(M.HANGER, "hanger")] + cart(z=(-150.0, 150.0)) + [Mm(HD, "screw"), Mm(LNUT, "steel"), Mm(MAG, "steel")]
    im, c = shot(base, (330, -250, 170), (-8, 0, 6), w, h, 20)
    xh = -M.CB_DEPTH + M.M5_HEAD[1]
    tag(im, c, (xh, -30, M.ZC + 10), "4 x M5 x 10 button head, 3 hex key, from the front\ninto the plate's M5 tapped holes (u +/-10, v +/-30).\nHeads 1.25 below the face, in counterbores", -590, -100)
    tag(im, c, (0, 30, M.ZC - 10), "the gondola back wall\nlies on this face and\ncovers all four heads", 150, 40)
    tag(im, c, (-4, 0, M.CLEAT - 4), "45 degree cleat in a notch:\nthe gondola hook sits here", 100, -330)
    tag(im, c, (M.LOCK_X, 0, 1.3), "M3 nut in its slot, for\nthe lock screw", -520, 170)
    tag(im, c, (-1, -9, -4), "key groove (2)", -330, 300)
    tag(im, c, (-11.7, 38.6, M.ZC + 20), "cart plate 77 x 77", 120, -40)
    tag(im, c, (M.MAG_X, -M.MAG_Y, ZHT + 3), "8 x 3 magnet in its pocket, left ear:\nthe lift's catch at the top", -560, -120)
    tag(im, c, (M.MAG_X, M.MAG_Y, ZHT + 1), "same pocket, right ear:\nspare, left empty", 60, -150)
    tag(im, c, (0, 0, -40), "hanger tail: the gondola\nfoot bears here", 60, 150)
    return im


def panel_c(w, h):
    dh, dg, ds = 50.0, 200.0, 105.0
    base = cart(wall=False, z=(-130.0, 120.0)) + [Mm(M.HANGER, "hanger", (dh, 0, 0)), Mm(HD + SH, "screw", (ds, 0, 0))] + gondola((dg, 0, 12))
    base += [Mm(MAG, "steel", (dh, 0, 34)), Mm(M.mag_spacer(-1), "hanger", (dh, 0, 20))]
    base += [Mm(LHD + LSH, "screw", (dg, 0, 12 + 55)), Mm(M.CAP, "white", (dg, 0, 12 + 80)), Mm(LNUT, "steel", (dh - 28, 0, 0))]
    im, c = shot(base, (430, -880, 420), (85, 0, 0), w, h, 22)
    tag(im, c, (dh - 28, 0, 1.3), "M3 nut into its slot\nin the back of the hanger", -470, 330, num=1)
    tag(im, c, (dh + M.MAG_X, -M.MAG_Y, ZHT + 36), "2 mm spacer, then the 8 x 3 magnet,\nglued into the left ear pocket", -560, -150)
    tag(im, c, (dh, -39, -40), "hanger on the plate face,\nedges in line with the plate", -150, 170, num=2)
    tag(im, c, (ds, -30, M.ZC + 10), "4 x M5 x 10 button head,\nfrom the front", -40, 190, num=3)
    tag(im, c, (dg + 30, -69, -15), "gondola: hook down onto the\ncleat, key ribs into the grooves", -80, 200, num=4)
    tag(im, c, (dg + M.LOCK_X, 0, 12 + 80 + G.HOOK_Z1), "printed cap over the screw", 60, -120, num=6)
    tag(im, c, (dg + M.LOCK_X, 0, 12 + 55 + G.HOOK_Z1 - 4), "M3 x 30 lock screw, from above,\nhead sunk in the hook", 60, -60, num=5)
    tag(im, c, (-11.7, 38.6, M.ZC + 36), "cart: plate, mini wheels in the channel,\nnut block. Not taken apart", 80, -250)
    return im


def sec_polys(m, y):
    c = m.rotate([90, 0, 0]).slice(y)
    return [np.array([(p[0], -p[1]) for p in poly]) for poly in c.to_polygons()]


def draw_sec(ax, m, y, fc, ec="#1e2228", lw=0.8, z=3):
    polys = sec_polys(m, y)
    if not polys: return
    verts, codes = [], []
    for p in polys:
        verts += list(p) + [p[0]]; codes += [Path.MOVETO] + [Path.LINETO] * (len(p) - 1) + [Path.CLOSEPOLY]
    ax.add_patch(PathPatch(Path(verts, codes), fc=fc, ec=ec, lw=lw, zorder=z))


def panel_d(w, h):
    fig = plt.figure(figsize=(w / 100, h / 100), dpi=100); fig.patch.set_facecolor("white")
    col = dict(wall="#d9d6cc", alu="#c3c8cf", plate="#4a4d55", hanger="#9db0c8", tub="#f3f3f0", screw="#ff7a00", wheel="#2a2b2e", steel="#a8abb2", nut="#2a2b2e", tool="#1f9d49")
    def lab(ax, xy, xt, t, ha="left"):
        ax.annotate(t, xy=xy, xytext=xt, fontsize=13.5, color="#1e2228", ha=ha, va="center", arrowprops=dict(arrowstyle="-", color="#30343a", lw=1.0), bbox=dict(fc="white", ec="none", pad=1.0), zorder=20)
    def gon(ax, y):
        for k, m in M.GONDOLA.items(): draw_sec(ax, m, y, col["tub"] if G.COLOUR[k] == "white" else "#2f6fd0")
    fig.text(0.25, 0.95, "Section at v = 30: two of the four fixings", ha="center", fontsize=17, weight="bold", color="#1e2228")
    fig.text(0.75, 0.95, "Section on the centre line: cleat and lock screw", ha="center", fontsize=17, weight="bold", color="#1e2228")
    # ---- section 1: through two fixing screws, y = 30 (over the beam leg)
    y1 = 30.0
    ax = fig.add_axes([0.0, 0.02, 0.50, 0.90]); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-70, 64); ax.set_ylim(-60, 78)
    ax.add_patch(plt.Rectangle((-70, -52), 70 - 55.1, 118 + 0, fc=col["wall"], ec="#1e2228", lw=0.8, hatch="////"))
    draw_sec(ax, M.beam(-52, 66), y1, col["alu"]); draw_sec(ax, M.plate_solid(), y1, col["plate"]); draw_sec(ax, M.HANGER, y1, col["hanger"])
    draw_sec(ax, HD + SH, y1, col["screw"], z=5); gon(ax, y1)
    zu, zl = M.ZC + 10, M.ZC - 10; xh = -M.CB_DEPTH + M.M5_HEAD[1]
    ax.annotate("", xy=(-55.1, -44), xytext=(0, -44), arrowprops=dict(arrowstyle="<|-|>", color="#0a4fb4", lw=1.3)); ax.text(-27, -42.5, "55.1 hanger face to wall", ha="center", fontsize=13.5, color="#0a4fb4")
    ax.plot([0, 0], [-47, -40], color="#0a4fb4", lw=0.8)
    lab(ax, (-35, 40), (-52, 58), "C-beam leg, 40 deep"); lab(ax, (xh - 1.5, zu), (8, 30), "M5 x 10 button head, sunk 4\nin a counterbore from the front")
    lab(ax, (-11, zu - 1.5), (-52, 4), "5.3 of thread in the 6 plate\n(tapped M5); tip 0.7 short\nof the plate back", ha="left")
    lab(ax, (1.5, zl), (8, 2), "gondola back wall, 3 thick:\nsolid over both heads")
    lab(ax, (-14.9, -12), (-52, -22), "0.4 gap, plate to beam (EST)"); lab(ax, (-11.7, 46), (8, 52), "cart plate, 6")
    lab(ax, (-4, -30), (8, -30), "hanger, 8.7"); lab(ax, (1.5, 47), (8, 62), "back window above\nthe screws (z 43 to 58)")
    # ---- section 2: centre line, y = 0
    ax = fig.add_axes([0.50, 0.02, 0.50, 0.90]); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-70, 50); ax.set_ylim(-52, 86)
    ax.add_patch(plt.Rectangle((-70, -52), 70 - 55.1, 138, fc=col["wall"], ec="#1e2228", lw=0.8, hatch="////"))
    draw_sec(ax, M.beam(-52, 86), 0.0, col["alu"]); draw_sec(ax, M.lead_screw(-52, 86), 0.0, col["steel"]); draw_sec(ax, NB, 0.0, col["nut"]); draw_sec(ax, M.plate_solid(), 0.0, col["plate"])
    draw_sec(ax, M.HANGER, 0.0, col["hanger"]); gon(ax, 0.0)
    draw_sec(ax, G.PAD, 0.0, "#3a3f4c"); draw_sec(ax, LNUT, 0.0, col["steel"], z=5); draw_sec(ax, LHD + LSH, 0.0, col["screw"], z=6); draw_sec(ax, M.CAP, 0.0, "#2f6fd0", z=6)
    zt = G.HOOK_Z1 - M.LOCK_SINK + M.LOCK_HEAD[1]
    ax.add_patch(plt.Rectangle((M.LOCK_X - 1.25, G.HOOK_Z1 + 6), 2.5, 34, fc=col["tool"], ec="#0d5c28", lw=0.8, zorder=7))
    ax.annotate("", xy=(M.LOCK_X, zt + 39), xytext=(M.LOCK_X, zt + 49), arrowprops=dict(arrowstyle="-|>", color="#0d5c28", lw=2.5))
    lab(ax, (M.LOCK_X + 1, G.HOOK_Z1 - 1.5), (8, 56), "printed cap, pushed in"); lab(ax, (M.LOCK_X - 1.25, G.HOOK_Z1 + 30), (-52, 78), "2.5 hex driver, straight down behind\nthe back wall (cap out first)"); lab(ax, (M.LOCK_X + 2.5, zt - 1.5), (8, 42), "M3 x 30 lock screw:\nhead sunk 6.5 in the hook")
    lab(ax, (-3, 14), (8, 25), "hook on the\n45 degree cleat"); lab(ax, (M.LOCK_X + 2.5, 1.3), (8, 7), "M3 nut in a slot, open\nto the plate side")
    lab(ax, (1.5, -30), (8, -30), "foot tab: bears on\nthe hanger tail"); lab(ax, (-11.7, 46), (-52, 62), "cart plate"); lab(ax, (-4, -40), (8, -46), "hanger")
    lab(ax, (-25.1, 60), (-52, 50), "lead screw"); lab(ax, (-27, M.ZC - 8), (-52, -6), "nut block, in\nthe channel"); lab(ax, (-45, -30), (-52, -40), "C-beam back web")
    buf = io.BytesIO(); fig.savefig(buf, format="png", dpi=100); plt.close(fig); buf.seek(0)
    return Image.open(buf).convert("RGB")


def main():
    W, Hh = 1500, 1080; pad = 70; top = 110
    im = Image.new("RGB", (2 * W + 30, top + 2 * (Hh + pad) + 90), "white"); d = ImageDraw.Draw(im)
    d.text((24, 22), "Gondola on the OpenBuilds C-Beam cart (standard 77 plate, inside the channel)", font=font(46, True), fill=INK)
    d.text((1900, 40), "Not printed, not fitted. Screws are drawn orange so they would show.", font=font(28), fill=INK)
    panels = [("A  Assembled: white PLA, tower blue accents, no roof arm, no screw in view", panel_a), ("B  Gondola lifted off: where the four screws are", panel_b),
              ("C  Pulled apart, in assembly order", panel_c), ("D  Sections through the fixings", panel_d)]
    for i, (t, fn) in enumerate(panels):
        x = (i % 2) * (W + 30); y = top + (i // 2) * (Hh + pad)
        d.text((x + 14, y + 8), t, font=font(34, True), fill=BLUE)
        p = fn(W, Hh); im.paste(p, (x, y + pad - 12)); print("panel", t[:1], flush=True)
    y = top + 2 * (Hh + pad) + 6
    d.text((24, y), "Take the gondola off: pick the cap out with a pin, undo the M3 lock screw from above, lift the gondola 8, pull it out. The cart, the hanger and its four screws stay on the beam. "
                    "Hanger face 55.1 from the wall.", font=font(28), fill=INK)
    im.save(HERE + "/cart_mount_3d.png"); print("cart_mount_3d.png", im.size)


if __name__ == "__main__":
    main()
