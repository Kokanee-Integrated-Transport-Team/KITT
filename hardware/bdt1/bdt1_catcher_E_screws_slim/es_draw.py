"""tray_slim_3d.png and tray_slim_section.png for option E, slim tray with M5 screw pegs. Concept only, DRAFT.
Uses the drawing helpers of ../bdt1_catcher_simplified (cs_draw_lib) and the renderer of ../gondola_cart_mount, read only.
The bulky printed-peg tray in view 1 is the solid of ../bdt1_catcher_E_pegs_in_tray/ce_model.py, read only.
Run: py -B es_draw.py [3d|sec]"""
import sys, os, math, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/"); DC = os.path.dirname(HERE)
sys.path.insert(0, DC + "/bdt1_catcher_simplified")
import cs_draw_lib as L                      # read only
sys.path.insert(0, HERE)
import es_model as E
import numpy as np
from PIL import Image, ImageDraw
D, B, M, G, plt, Mm, f, INK, BLUE, COL = L.D, L.B, L.M, L.G, L.plt, L.Mm, L.f, L.INK, L.BLUE, L.COL
D.mat("trayE", D._s((0.95, 0.62, 0.14)), 0.15, 25, 1); D.mat("trayOld", D._s((0.62, 0.62, 0.64)), 0.10, 20, 1)
NUM = json.load(open(HERE + "/es_numbers.json")); BR = json.load(open(HERE + "/build_result.json")); CT = json.load(open(HERE + "/check_table.json"))
R, XC, ZC, XW = E.R, E.XC, E.ZC, E.XW
TRAYC = "#f0a63a"; DIM = "#0a4fb4"; STEEL = "#8d9198"
P = NUM["peg"]; GC = NUM["gondola_change"]; BA = BR["before_after"]; SL = P["screw"]
E_TOP = E.ztop(E.TRAY_X1)


# ------------------------------------------------------------------ 3D
def catcher_meshes(mv=(0, 0, 0)): return [Mm(E.CATCHER, "trayE", mv), Mm(E.HARD, "steel", mv), Mm(E.LIGHTBAR, "lightbar", mv)]
def scene(u, can_c, cut=True, whole_can=False):
    mv = (0, 0, u); keep = E.box(-200, 300, 0.0, 200, -200, 300)
    s = [Mm(M.beam(-88.0, 250.0), "alu"), Mm(M.lead_screw(-88.0, 250.0), "steel"), Mm(M.plate_solid(), "plate", mv), Mm(M.HANGER, "hanger", mv)] + B.fixed_room()
    for k, m in E.GONDOLA_E.items():
        s.append(Mm((m ^ keep) if cut else m, G.COLOUR[k] if G.COLOUR[k] == "white" else "blue", mv))
    s.append(Mm((G.PAD ^ keep) if cut else G.PAD, "pad", mv))
    can = G.can_at(float(can_c[0]), float(can_c[1]))
    if not whole_can: can = can ^ E.box(-200, 300, -E.YP + 6, 200, -200, 300)
    return s + catcher_meshes() + [Mm(can, "can")]


def pic3d():
    PW, PH, GX, top, TITLE = 1180, 800, 14, 150, 58
    EYE, TGT, FOV = (455, -470, 300), (58, -4, 6), 27
    print("3d part", flush=True)
    sys.path.insert(1, DC + "/bdt1_catcher_E_pegs_in_tray"); import ce_model as OLD
    OFF = 215.0; old = [Mm(OLD.CATCHER, "trayOld", (0, OFF, 0)), Mm(OLD.HEADS, "steel", (0, OFF, 0)), Mm(OLD.LIGHTBAR, "lightbar", (0, OFF, 0))]
    a, ca = D.shot(catcher_meshes() + old, (520, -420, 520), (50, OFF / 2, -10), PW, PH, 32)
    D.tag(a, ca, (E.XP, -E.YP, E.SET), "two M5 screws with dome nuts,\n%d apart, height adjustable" % (2 * E.YP), -400, 20, f(21))
    D.tag(a, ca, (34, -60, E.XM_TOP), "strap for the screws,\npart of the print", -330, 60, f(21))
    D.tag(a, ca, (E.XS, -30, E.ZS - R + 1), "thin cradle, 2 thick", -60, 165, f(21))
    D.tag(a, ca, (XW + 10, -43, 30), "clamp plate on each side of\nthe C-beam, 2 x M5 and T-nuts", -120, -150, f(21))
    D.tag(a, ca, (100, -E.YA1, 4), "slim arm, 4 thick", -260, 150, f(21))
    D.tag(a, ca, (100, OFF, 20), "the printed-peg tray of 2026-12-25,\nsame scale (superseded)", 20, -250, f(21))
    D.tag(a, ca, (156, 30, E_TOP - 8), "light bar", 60, 90, f(21))
    u2 = 6.0; c2, _ = E.can_held(E.SET - u2); c2 = (float(c2[0]), float(c2[1]) + u2)
    print("3d arriving", flush=True); b, cb = D.shot(scene(40.0, (XC, ZC + 40.0)), EYE, TGT, PW, PH, FOV)
    D.tag(b, cb, (E.XP, -E.YP, E.SET), "screw pegs stand still", -430, 40, f(22))
    D.tag(b, cb, (XC, -E.YP + 6, ZC + 40 + 12), "can lying in the cart,\ncart coming down", -470, -70, f(22))
    D.tag(b, cb, (E.XP, -E.YP, E.ZB + 40), "14 hole in the cart floor\nand belly for each screw", -400, 150, f(22))
    D.tag(b, cb, (E.XS, 0, E.ZS - R + 1), "empty tray", 100, -120, f(22))
    print("3d lifting", flush=True); c, cc = D.shot(scene(u2, c2), EYE, TGT, PW, PH, FOV)
    D.tag(c, cc, (E.XP, -E.YP, E.SET - 3), "dome nuts are now inside the cart and hold\nthe can up while the cart goes on down", -470, 60, f(22))
    D.tag(c, cc, (E.XLIP, 0, E.ZLIP + u2), "lip of the cart floor: the can\nturns over it toward the room", -90, 225, f(22))
    D.tag(c, cc, (c2[0], -E.YP + 6, c2[1] + 20), "can lifted off the cart floor", -470, -110, f(22))
    print("3d in tray", flush=True); d_, cd = D.shot(scene(0.0, (E.XS, E.ZS), whole_can=True), EYE, TGT, PW, PH, FOV)
    D.tag(d_, cd, (E.XS, -40, E.ZS + R), "can in the tray,\nin front of the cart", 60, -190, f(22))
    D.tag(d_, cd, (E.XP, -E.YP, E.SET), "dome nut tops %.1f above the\ncart floor, cart on its stop" % P["top_above_floor_beside_the_peg"], -480, -30, f(22))
    D.tag(d_, cd, (70, 0, E.zledge(70)), "ledge falls 2 deg to the room", -330, 210, f(22))
    panels = [("1  The slim print (orange) beside the bulky one (grey), same scale", a), ("2  Arriving: cart 40 above its bottom stop", b), ("3  Screws lifting the can: cart %.0f above its stop" % u2, c), ("4  Cart on its bottom stop: can in the tray", d_)]
    Wd = 2 * PW + 3 * GX; Hd = top + 2 * (TITLE + PH + 20) + 220
    im = Image.new("RGB", (Wd, Hd), "white"); d = ImageDraw.Draw(im)
    d.text((GX, 20), "BDT-1 catcher E: slim tray with two M5 screw pegs", font=f(50, True), fill=INK)
    d.text((GX, 88), "Concept only, DRAFT, nothing printed or tested. In views 2 to 4 the near half of the gondola is cut away so the screws can be seen. Sizes in mm.", font=f(25), fill=INK)
    for i, (t, p) in enumerate(panels):
        x = GX + (i % 2) * (PW + GX); y = top + (i // 2) * (TITLE + PH + 20)
        d.text((x + 6, y + 8), t, font=f(32, True), fill=BLUE); im.paste(p, (x, y + TITLE)); d.rectangle((x, y + TITLE, x + PW, y + TITLE + PH), outline=(170, 170, 170), width=2)
    y = top + 2 * (TITLE + PH + 20) + 4; c = CT["counts"]; bf, af = BA["before"], BA["after"]
    yy = L.text_block(d, GX, y, [("Before", "%s, %.0f cm3 solid, about %.0f g and %.1f h (EST, not sliced). Block to the bed with pockets, deep side walls, cross plate 10 thick, printed pegs 16 diameter." % (" x ".join("%.0f" % v for v in bf["size"]), bf["solid_cm3"], bf["grams_EST"], bf["hours_EST"])),
                               ("After", "%s, %.0f cm3 solid, about %.0f g and %.1f h (EST, not sliced). One piece, prints standing on its front flange. Outside size is set by the reach from the C-beam to the tray and by the can length, so it hardly changes; the mass is about half." % (" x ".join("%.0f" % v for v in af["size_as_it_sits"]), af["solid_cm3"], af["grams_EST"], af["hours_EST"])),
                               ("Checks", "%d pass, %d FAIL, %d not run, %d info. Needs the draft gondola (ledge turned, two 14 holes); the present gondola would hit the screws." % (c["pass"], c["FAIL"], c["NOT RUN"], c["info"]))], 150, 170, fs=24)
    im = im.crop((0, 0, Wd, yy + 20)); im.save(HERE + "/tray_slim_3d.png"); print("tray_slim_3d.png", im.size)


# ------------------------------------------------------------------ sections
def dim_h(ax, z, x0, x1, s, up=1, fs=13, ext=None, col=DIM, tx=None):
    ax.annotate("", xy=(x0, z), xytext=(x1, z), arrowprops=dict(arrowstyle="<|-|>", color=col, lw=1.4, mutation_scale=11, shrinkA=0, shrinkB=0), zorder=18)
    if ext is not None:
        for x, ze in ((x0, ext[0]), (x1, ext[1])): ax.plot([x, x], [ze, z], color=col, lw=0.8, zorder=17)
    ax.text((x0 + x1) / 2 if tx is None else tx, z + up * 1.6, s, fontsize=fs, color=col, ha="center", va="bottom" if up > 0 else "top", fontweight="bold", bbox=dict(fc="white", ec="none", pad=1.0), zorder=19)
def dim_v(ax, x, z0, z1, s, side=1, fs=13, ext=None, tz=None, col=DIM):
    ax.annotate("", xy=(x, z0), xytext=(x, z1), arrowprops=dict(arrowstyle="<|-|>", color=col, lw=1.4, mutation_scale=11, shrinkA=0, shrinkB=0), zorder=18)
    if ext is not None:
        for z, xe in ((z0, ext[0]), (z1, ext[1])): ax.plot([xe, x], [z, z], color=col, lw=0.8, zorder=17)
    ax.text(x + side * 1.2, (z0 + z1) / 2 if tz is None else tz, s, fontsize=fs, color=col, ha="left" if side > 0 else "right", va="center", fontweight="bold", bbox=dict(fc="white", ec="none", pad=1.0), zorder=19)
def catcher_sec(ax, y):
    D.draw_sec(ax, E.CATCHER, y, TRAYC, z=5); D.draw_sec(ax, E.HARD, y, STEEL, z=6)
    L.rect(ax, E.TRAY_X1, E.TRAY_X1 + 7.5, E_TOP - 16, E_TOP, COL["bar"], z=6)
def arm_dotted(ax):
    L.poly(ax, E.arm_prof(), "none", ec="#555", z=9, ls=":", lw=1.3); L.poly(ax, E.ARM_WINDOW, "none", ec="#555", z=9, ls=":", lw=1.1)
    for z in E.SCREW_Z: ax.add_patch(plt.Circle((E.SCREW_X, z), 3.2, fc="#70747a", ec="k", lw=1, zorder=10))
    for x, zc in ((XC, ZC), (E.XS, E.ZS)): ax.add_patch(plt.Circle((x, zc), 3.0, fc="#00c060", ec="k", lw=1.0, zorder=12))
def can_path():
    pts = []
    for u in np.arange(P["first_touch_cart_above_stop"], -0.001, -0.25):
        c, _ = E.can_held(E.SET - u); pts.append((float(c[0]), float(c[1]) + float(u)))
    cz = E.envelope(0.0, 0.0)
    for x in np.arange(pts[-1][0], E.XS + 0.01, 0.5): pts.append((float(x), cz(float(x))))
    return np.array(pts)
def floor_beside(ax):
    """the cart floor beside the finger slot (the section at the screw runs through the slot from x 49 to 62.5, where there is no floor)."""
    x0, x1 = 47.0, 64.5; t = G.FLOOR_T
    pts = [(x0, E.zf(x0)), (E.XLIP, E.zf(E.XLIP)), (E.XLIP, E.ZLIP), (x1, E.zledge(x1)), (x1, E.zledge(x1) - t), (E.XLIP + t, E.zledge(E.XLIP + t) - t), (E.XLIP + t, E.zf(E.XLIP + t) - t), (x0, E.zf(x0) - t)]
    L.poly(ax, pts, "#e4ecf8", ec="#2f6fd0", z=3, lw=1.5, ls=(0, (4, 2)))


def p_main(w):
    xl = (-70.0, 222.0); yl = (-66.0, 96.0); h = int(w * (yl[1] - yl[0]) / (xl[1] - xl[0])); fig, ax = L.new_ax(w, h, xl, yl); fs = 17
    L.base(ax, 0.0, E.YP, zr=yl, parts=E.GONDOLA_E, labels=False); floor_beside(ax); catcher_sec(ax, E.YP); arm_dotted(ax)
    ax.text(xl[0] + 7.5, 91.5, "wall", ha="center", va="center", fontsize=fs); ax.text(XW + 10, 91.5, "C-beam", ha="center", va="center", fontsize=fs)
    pp = can_path(); ax.plot(pp[:, 0], pp[:, 1], color="#7a1010", lw=1.8, ls=(0, (5, 3)), zorder=13)
    ch, _ = E.can_held(E.SET); L.can(ax, (float(ch[0]), float(ch[1])), 1, ghost=True, fs=22); L.can(ax, (E.XS, E.ZS), 2, fs=22)
    n = lambda xy, xt, s, ha="left", ec="#555": L.note(ax, xy, xt, s, ha=ha, fs=fs, ec=ec)
    n((E.SCREW_X, 31), (-66, 49), "clamp plate each side of the C-beam\n(dotted: arm, beyond this section).\n2 x M5 x 10 and T-nuts per side")
    n((XC, ZC), (-66, 82), "green: beam sensor lines\n(cart empty, tray full)")
    n((E.XP - 4, 6), (-66, -22), "M5 screw with a dome nut.\nTop %.1f above the seat,\ncart on its stop" % E.SET)
    n((E.XP - 6, E.XM_TOP - 5), (-66, -50), "strap %.0f thick, part of the print.\nNut in a pocket below, jam nut on top" % E.STRAP_T)
    n((62, E.XM_TOP - 0.8), (60, -57), "thin web %.1f thick joins the strap to the cradle; %.0f below the cart belly here, %.0f at the hard stop" % (E.T_WEB, E.ZB - E.XM_TOP, E.ZB - E.OVER - E.XM_TOP))
    n((E.XLIP + 3, E.zledge(E.XLIP + 3)), (60, 88), "cart floor beside the slot (blue dashed): lip %.1f high at %.0f,\nthen a ledge that falls 2 deg to the room (changed)" % (GC["lip_above_floor_in_front_of_it"], E.XLIP), ec="#b00020")
    n((146, E.ztop(146) - 1.0), (168, 72), "cradle %.0f thick: 2 deg ramp,\n2 dip, 45 deg stop" % E.T_CR)
    n((156, E_TOP - 8), (176, 46), "light bar on\nthe front flange")
    n((120, -9), (150, -34), "open under the cradle:\nno block, no pockets")
    L.label(ax, (163, 14), "1 the can as the screws\n   leave it: over the lip\n2 in the tray\nDashed red: path of the\n   can centre", fs=fs)
    t = BA["after"]["size_as_it_sits"]
    dim_h(ax, -62.5, XW + 2.0, E.TRAY_X1, "print %.0f long (%.0f wide, %.0f high)" % (t[0], t[1], t[2]), up=1, fs=fs, ext=(-14, -10), tx=10)
    return L.to_im(fig)


def p_zoom(w):
    xl = (2.0, 98.0); yl = (-62.0, 50.0); h = int(w * (yl[1] - yl[0]) / (xl[1] - xl[0])); fig, ax = L.new_ax(w, h, xl, yl); fs = 15.5
    for k, m in E.GONDOLA_E.items(): D.draw_sec(ax, m, E.YP, COL["white"] if G.COLOUR[k] == "white" else COL["blue"], z=4)
    floor_beside(ax); catcher_sec(ax, E.YP)
    ax.add_patch(plt.Circle((XC, ZC), R, fc="none", ec="#7a1010", lw=1.3, ls="--", zorder=6)); ax.text(XC + 14, 42, "can as it rode down\n(dashed red)", fontsize=13.5, color="#7a1010", ha="center", va="center", zorder=19, bbox=dict(fc="white", ec="none", pad=0.6))
    ax.plot([4, 24], [0, 0], color="#555", lw=0.9, ls="-.", zorder=7); ax.text(4.5, -1.6, "seat level", fontsize=12.5, color="#333", va="top", bbox=dict(fc="white", ec="none", pad=0.6), zorder=8)
    tip = SL["screw_end_above_seat"]; Lc = SL["chosen"]
    dim_v(ax, 14.0, 0.0, E.SET, "%.1f" % E.SET, side=-1, fs=fs, ext=(14, E.XP))
    dim_v(ax, 22.5, E.XM_TOP, E.SET, "%.0f above\nthe strap" % (E.SET - E.XM_TOP), side=-1, fs=fs, ext=(E.STRAP_X[0], E.XP), tz=-9)
    dim_h(ax, 20.5, E.XP - E.HOLE_R, E.XP + E.HOLE_R, "14 hole", up=1, fs=fs, ext=(2, 2))
    dim_v(ax, 68.0, E.XM_TOP, E.ZB, "%.0f (8 at the\nhard stop)" % (E.ZB - E.XM_TOP), fs=fs)
    dim_v(ax, 16.5, E.ZBED, E.XM_TOP, "%.0f" % E.STRAP_T, side=-1, fs=fs, ext=(E.STRAP_X[0], E.STRAP_X[0]))
    dim_h(ax, -57.0, E.STRAP_X[0], E.STRAP_X[1], "%.0f strap" % (E.STRAP_X[1] - E.STRAP_X[0]), up=-1, fs=fs, ext=(E.ZBED, E.XM_TOP - 2), tx=31)
    dim_v(ax, 42.5, tip - Lc, tip, "M5 x %d,\nfully threaded" % Lc, fs=fs, tz=-48.5)
    dim_v(ax, 54.0, E.zf(54.0), E.ZLIP, "%.1f lip" % (E.ZLIP - E.zf(E.XLIP)), side=-1, fs=fs, ext=(54, E.XLIP))
    dim_v(ax, 86.5, E.Z0T, E.ZE, "%.1f" % E.TRAY_STEP, fs=fs, ext=(E.TRAY_X0, E.X1), tz=7.5)
    dim_h(ax, -10.0, E.X1, E.TRAY_X0, "3", up=-1, fs=fs, ext=(E.ZE - 6, E.Z0T - 3))
    n = lambda xy, xt, s, ha="left", ec="#555": L.note(ax, xy, xt, s, ha=ha, fs=fs - 1.5, ec=ec)
    n((E.XP + 3.0, E.SET - 1.2), (58, 30), "M5 dome nut, 8 across, round top.\nTurn it to set the height, %.1f to %.1f" % (E.P_LO, E.P_HI))
    n((E.XP + 4.6, E.XM_TOP + 2), (46, -12.5), "jam nut: locks the\nheight, takes the push\nonto the strap top")
    n((E.XP + 3.6, E.ZBED + 2), (61, -41), "captive M5 nut in a hex pocket,\npressed in from below")
    n((E.XP + 3.5, tip - Lc - 1.5), (61, -58), "screw head, %.0f below the strap" % SL["head_below_strap_underside_at_nominal"])
    n((63.5, E.zledge(63.5)), (58, 18), "blue dashed: cart floor beside the slot.\nLedge falls %.2f to the front edge" % (E.ZLIP - E.ZE), ec="#b00020")
    n((E.TRAY_X0 + 5, E.ztop(E.TRAY_X0 + 5) - 0.6), (74, -14), "tray entry, %.1f below\nthe cart front edge" % E.TRAY_STEP)
    n((24.5, E.ZB + 1), (4, -27), "cart belly,\n14 hole", ec="#b00020")
    return L.to_im(fig)


def p_plan(w):
    xl = (-100.0, 100.0); yl = (-62.0, 172.0); h = int(w * (yl[1] - yl[0]) / (xl[1] - xl[0])); fs = 14.5
    fig = plt.figure(figsize=(w / 100, h / 100), dpi=100); ax = fig.add_axes([0.004, 0.004, 0.992, 0.992]); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(*xl); ax.set_ylim(yl[1], yl[0])
    Rr = lambda y0, y1, x0, x1, fc, z=3, **k: ax.add_patch(plt.Rectangle((y0, x0), y1 - y0, x1 - x0, fc=fc, ec=k.pop("ec", "#1e2228"), lw=k.pop("lw", 1.1), zorder=z, **k))
    Rr(-100, 100, -62, XW, COL["wall"], 1); ax.text(-96, XW - 3.5, "wall", fontsize=13, va="center")
    Rr(-40, 40, XW, XW + 40, COL["alu"], 2); ax.text(0, XW + 20, "C-beam", ha="center", va="center", fontsize=13)
    for sg in (1, -1):
        a, b = sorted((sg * E.YA0, sg * E.YA1)); Rr(a, b, E.JOG_X[0], E.TRAY_X1, TRAYC, 3)
        ax.add_patch(plt.Polygon([(sg * E.YA0, E.JOG_X[0]), (sg * E.YA1, E.JOG_X[0]), (sg * E.YA1, E.JOG_X[0] - 5), (sg * 46, -40), (sg * 46, XW + 2), (sg * 40, XW + 2), (sg * 40, E.JOG_X[1])], closed=True, fc=TRAYC, ec="#1e2228", lw=1.1, zorder=3))
    Rr(-E.YA0, E.YA0, E.STRAP_X[0], E.STRAP_X[1], TRAYC, 3); Rr(-E.YA0, E.YA0, E.STRAP_X[1], E.TRAY_X0, "#f9dfb6", 3); Rr(-E.YA0, E.YA0, E.TRAY_X0, E.TRAY_X1, "#f7cf94", 3); Rr(-72, 72, E.TRAY_X1, E.TRAY_X1 + 7.5, COL["bar"], 4)
    Rr(-G.HY - 2.5, G.HY + 2.5, 0, 77, "#eef3fb", 4, ec=COL["blue"], lw=2.0, alpha=0.8)
    xm = (E.SLOT_X0 + E.SLOT_X1) / 2; tipy = E.SLOT_H + (E.SLOT_X1 - E.SLOT_X0) / 2
    ax.add_patch(plt.Polygon([(-E.SLOT_H, E.SLOT_X0), (-tipy, xm), (-E.SLOT_H, E.SLOT_X1), (E.SLOT_H, E.SLOT_X1), (tipy, xm), (E.SLOT_H, E.SLOT_X0)], closed=True, fc="#f9dfb6", ec="#1e2228", lw=1.2, zorder=5))
    for sg in (1, -1):
        ax.add_patch(plt.Circle((sg * E.YP, E.XP), E.HOLE_R, fc="#ffd9d9", ec="#b00020", lw=1.8, zorder=7)); ax.add_patch(plt.Circle((sg * E.YP, E.XP), E.RP, fc=STEEL, ec="#1e2228", lw=1.2, zorder=8))
    ax.plot([-G.HY, G.HY], [E.XLIP, E.XLIP], color="#b00020", lw=1.5, ls="--", zorder=7)
    Rr(-61.5, 61.5, E.XS - R, E.XS + R, (0.85, 0.16, 0.13, 0.25), 7, ec="#7a1010", ls="--"); ax.text(0, E.XS + 14, "can in the tray, 123 long", ha="center", va="center", fontsize=13, color="#7a1010", zorder=9)
    for xc in (XC, E.XS):
        ax.plot([-95, 95], [xc, xc], color="#00a050", lw=1.5, ls="-.", zorder=10)
        for sg in (1, -1): Rr(sg * 81 - 2, sg * 81 + 2, xc - 7, xc + 7, "#c9821f", 8)
    def dh(x, y0, y1, s, up=-1):
        ax.annotate("", xy=(y0, x), xytext=(y1, x), arrowprops=dict(arrowstyle="<|-|>", color=DIM, lw=1.4, mutation_scale=11, shrinkA=0, shrinkB=0), zorder=18)
        ax.text((y0 + y1) / 2, x + up * 1.8, s, fontsize=fs, color=DIM, ha="center", va="bottom" if up < 0 else "top", fontweight="bold", bbox=dict(fc="white", ec="none", pad=1.0), zorder=19)
    dh(E.XP - 14.5, -E.YP, E.YP, "%d" % (2 * E.YP), up=-1)
    for sg in (1, -1): ax.plot([sg * E.YP, sg * E.YP], [E.XP - 15, E.XP], color=DIM, lw=0.8, zorder=17)
    dh(163.5, -E.YA1, E.YA1, "%.0f over the arms" % (2 * E.YA1), up=1)
    nt = lambda xy, xt, s, ha="left", ec="#555": ax.annotate(s, xy=xy, xytext=xt, fontsize=fs, ha=ha, va="center", arrowprops=dict(arrowstyle="-", color="#222", lw=1.0), bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=ec, lw=0.9), zorder=20)
    nt((-E.YP - 6, E.XP - 4), (-97, -12), "red: 14 hole in the cart floor and\nbelly for each screw (new)", ec="#b00020")
    nt((-E.YP + 2, E.XP + 3), (-97, 62), "M5 dome nut, %.1f from\nthe wall" % (E.XP - XW))
    nt((26, 44), (22, 12), "%.1f of floor between\nhole and finger slot" % GC["floor_left_between_hole_and_finger_slot"]["%d centres" % (2 * E.YP)])
    nt((10, 62), (-20, 68), "finger slot,\nnot changed")
    nt((-55, E.XLIP), (-97, 96), "red dashed: lip of the\ncart floor, at %.0f" % E.XLIP, ec="#b00020")
    nt((81, XC), (58, -22), "cart beam ears", "left")
    nt((81, E.XS), (46, 96), "tray beam ears")
    nt((-81, 135), (-70, 150), "arm %.0f thick" % (E.YA1 - E.YA0), "left")
    nt((-60, -22), (-97, -38), "arm turns in to the C-beam;\nM5 screws into the side slot")
    nt((40, 156), (36, 146), "light bar")
    nt((60, 30), (40, 84), "strap under the cart")
    ax.text(-50, 73.5, "cart front edge 77", ha="center", va="center", fontsize=12.5, color=COL["blue"], zorder=9)
    ax.text(52, 3, "cart outline", ha="center", va="center", fontsize=12.5, color=COL["blue"], zorder=9)
    return L.to_im(fig)


def picsec():
    GX, top, TITLE = 14, 150, 58; Wd = 2400; PW = (Wd - 3 * GX) // 2
    print("main", flush=True); a = p_main(Wd - 2 * GX); print("zoom", flush=True); b = p_zoom(PW); print("plan", flush=True); c = p_plan(PW)
    H2 = max(b.height, c.height); y1 = top + TITLE + a.height + 24; y2 = y1 + TITLE + H2 + 20
    im = Image.new("RGB", (Wd, y2 + 620), "white"); d = ImageDraw.Draw(im)
    d.text((GX, 20), "BDT-1 catcher E, slim tray: section through a screw peg", font=f(50, True), fill=INK)
    d.text((GX, 88), "Concept only, DRAFT, nothing printed or tested. Cart on its bottom stop. Section %d off the centre line, looking along the can, wall on the left. Sizes in mm." % E.YP, font=f(25), fill=INK)
    d.text((GX + 6, top + 8), "A  Whole section", font=f(32, True), fill=BLUE); im.paste(a, (GX, top + TITLE)); d.rectangle((GX, top + TITLE, GX + a.width, top + TITLE + a.height), outline=(170, 170, 170), width=2)
    for i, (t, p) in enumerate((("B  The screw peg and the cart floor, enlarged", b), ("C  From above", c))):
        x = GX + i * (PW + GX); d.text((x + 6, y1 + 8), t, font=f(32, True), fill=BLUE); im.paste(p, (x, y1 + TITLE)); d.rectangle((x, y1 + TITLE, x + PW, y1 + TITLE + H2), outline=(170, 170, 170), width=2)
    ST = NUM["strength_EST"]["cases"]; s1 = ST[[k for k in ST if k.startswith("screw: stall shared")][0]]; s45 = ST["screw: stall all on one peg, load 45 deg off the axis"]; sf = ST["stiffness"]
    rows1 = [("Screw peg", "M5 x %d fully threaded screw, head down, through a 5.3 hole in the strap. M5 nut held in a hex pocket under the strap, M5 jam nut on top, M5 dome nut at the top end. Two, %d apart, %.1f on the wall side of the can centre line." % (SL["chosen"], 2 * E.YP, XC - E.XP)),
             ("Height", "Dome nut top %.1f above the seat (%.1f above the floor beside it), cart on its bottom stop. The can tips over the lip at %.2f, so %.1f of travel is left. Works from %.1f to %.1f." % (E.SET, P["top_above_floor_beside_the_peg"], P["tips_the_can_at"], P["spare_over_the_tip"], E.P_LO, E.P_HI)),
             ("To adjust", "Cart up. Loosen the jam nut, turn the screw by its dome nut, tighten the jam nut on the strap. Each screw on its own."),
             ("Clearances", "Dome nut to its 14 hole: 3.0 all round. Screws and nuts to the cart: 2.6 or more at every height down to the hard stop (run on the solids).")]
    rows2 = [("Strength (EST)", "Stall of 108 N shared by both screws: %d MPa in the screw against %d (A2-70, grade UNVERIFIED). All of it on one screw at 45 deg: %d MPa, over the limit; that screw would bend. Strap %.1f MPa at the screw hole against %.1f." % (s1["stress_MPa"], s1["limit_MPa"], s45["stress_MPa"], ST["strap: stall on the two screws"]["stress_at_the_screw_hole_MPa"], ST["strap: stall on the two screws"]["limit_MPa"])),
             ("Stiffness (EST)", "Pegs go down %.2f under one can and about %.1f at stall (strap %.2f, arms %.2f)." % (sf["peg_drop_under_one_can"], sf["peg_drop_at_stall_total"], sf["strap_sag_at_stall"], sf["arm_droop_at_the_screws_at_stall"])),
             ("Gondola", "Lip moved from 56 to %.0f and raised to %.1f above the floor; ledge turned to fall to the room; front edge not moved. Two 14 holes through floor and belly. Finger slot not changed. Draft, do not print." % (E.XLIP, GC["lip_above_floor_in_front_of_it"])),
             ("Not verified", "That a can lifted on two screws %d apart tips straight. Nut pocket fit. Dome nut size (8 across taken). PLA figures. Whether a full can rolls off a 2 deg printed ledge. Not sliced." % (2 * E.YP)),
             ("Hazard", "The cart front passes 3 in front of the tray edge, and the screws stand in the cart path. No guard in this draft. Keep fingers out of both places while the light bar is red.")]
    ya = L.text_block(d, GX + 6, y2, rows1, 200, 82, fs=24); yb = L.text_block(d, GX + PW + GX + 6, y2, rows2, 200, 82, fs=24); im = im.crop((0, 0, Wd, max(ya, yb) + 24))
    im.save(HERE + "/tray_slim_section.png"); print("tray_slim_section.png", im.size)


if __name__ == "__main__":
    a = sys.argv[1:] or ["3d", "sec"]
    if "sec" in a: picsec()
    if "3d" in a: pic3d()
