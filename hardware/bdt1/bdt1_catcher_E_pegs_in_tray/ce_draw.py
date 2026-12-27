"""tray_with_pegs_3d.png and tray_with_pegs_section.png for option E with the pegs printed in the tray. Concept only, DRAFT.
Uses the drawing helpers of ../bdt1_catcher_simplified (cs_draw_lib) and the renderer of ../gondola_cart_mount, read only.
Run: py -B ce_draw.py [3d|sec]"""
import sys, os, math, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/"); DC = os.path.dirname(HERE)
sys.path.insert(0, DC + "/bdt1_catcher_simplified")
import cs_draw_lib as L                      # read only
sys.path.insert(0, HERE)
import ce_model as E
import numpy as np
from PIL import Image, ImageDraw
D, B, M, G, plt, Mm, f, INK, BLUE, COL = L.D, L.B, L.M, L.G, L.plt, L.Mm, L.f, L.INK, L.BLUE, L.COL
D.mat("trayE", D._s((0.95, 0.62, 0.14)), 0.15, 25, 1)
NUM = json.load(open(HERE + "/ce_numbers.json")); BR = json.load(open(HERE + "/build_result.json")); CT = json.load(open(HERE + "/check_table.json"))
R, XC, ZC, XW = E.R, E.XC, E.ZC, E.XW
TRAYC = "#f0a63a"; DIM = "#0a4fb4"
P = NUM["peg"]; GC = NUM["gondola_change"]; ST = NUM["setting"]


# ------------------------------------------------------------------ 3D
def catcher_meshes(): return [Mm(E.CATCHER, "trayE"), Mm(E.HEADS, "steel"), Mm(E.LIGHTBAR, "lightbar")]
def scene(u, can_c, cut=True, whole_can=False):
    mv = (0, 0, u); keep = E.box(-200, 300, 0.0, 200, -200, 300)
    s = [Mm(M.beam(-88.0, 250.0), "alu"), Mm(M.lead_screw(-88.0, 250.0), "steel"), Mm(M.plate_solid(), "plate", mv), Mm(M.HANGER, "hanger", mv)] + B.fixed_room()
    for k, m in E.GONDOLA_E.items():
        s.append(Mm((m ^ keep) if cut else m, G.COLOUR[k] if G.COLOUR[k] == "white" else "blue", mv))
    s.append(Mm((G.PAD ^ keep) if cut else G.PAD, "pad", mv))
    can = G.can_at(float(can_c[0]), float(can_c[1]))
    if not whole_can: can = can ^ E.box(-200, 300, -E.YP, 200, -200, 300)
    return s + catcher_meshes() + [Mm(can, "can")]


def pic3d():
    PW, PH, GX, top, TITLE = 1180, 800, 14, 150, 58
    EYE, TGT, FOV = (455, -470, 300), (58, -4, 6), 27
    print("3d part", flush=True); a, ca = D.shot(catcher_meshes(), (330, -400, 370), (52, 0, -8), PW, PH, 30)
    D.tag(a, ca, (E.XP, -E.YP, E.SET), "two pegs, 16 diameter, round tops,\n26 apart, printed with the tray", -150, -215, f(22))
    D.tag(a, ca, (40, -55, E.XM_TOP), "cross plate, lies under the cart", -470, 125, f(22))
    D.tag(a, ca, (XW + 10, -60, 20), "clamp block on each side of\nthe C-beam, 2 x M5 and T-nuts", -270, -240, f(22))
    D.tag(a, ca, (E.XS, 10, E.ZS - R + 1), "tray for the can", 40, -235, f(22))
    D.tag(a, ca, (156, 30, E.Z0T + 12), "light bar", 80, -70, f(22))
    D.tag(a, ca, (E.XS, -83, E.ZS + 4), "posts for the two beam sensors", -90, 150, f(22))
    D.tag(a, ca, (100, -83, 10), "side arm, stands 6 clear\nof each end of the cart", -520, 205, f(22))
    u2 = 6.0; c2, _ = E.can_held(E.SET - u2); c2 = (float(c2[0]), float(c2[1]) + u2)
    print("3d arriving", flush=True); b, cb = D.shot(scene(40.0, (XC, ZC + 40.0)), EYE, TGT, PW, PH, FOV)
    D.tag(b, cb, (E.XP, -E.YP, E.SET), "pegs stand still", -420, 40, f(22))
    D.tag(b, cb, (XC, -E.YP, ZC + 40 + 12), "can lying in the cart,\ncart coming down", -470, -70, f(22))
    D.tag(b, cb, (30, 0, E.ZB + 40), "opening in the cart floor\nand belly for the pegs", -330, 190, f(22))
    D.tag(b, cb, (E.XS, 0, E.ZS - R + 1), "empty tray", 100, -120, f(22))
    print("3d lifting", flush=True); c, cc = D.shot(scene(u2, c2), EYE, TGT, PW, PH, FOV)
    D.tag(c, cc, (E.XP, -E.YP, E.SET - 3), "pegs are now inside the cart and hold\nthe can up while the cart goes on down", -520, 30, f(22))
    D.tag(c, cc, (E.XLIP, 0, E.ZLIP + u2), "lip of the cart floor: the can\nturns over it toward the room", -110, 215, f(22))
    D.tag(c, cc, (c2[0], -E.YP, c2[1] + 20), "can lifted off the cart floor", -470, -110, f(22))
    print("3d in tray", flush=True); d_, cd = D.shot(scene(0.0, (E.XS, E.ZS), whole_can=True), EYE, TGT, PW, PH, FOV)
    D.tag(d_, cd, (E.XS, -40, E.ZS + R), "can in the tray,\nin front of the cart", 60, -190, f(22))
    D.tag(d_, cd, (E.XP, -E.YP, E.SET), "peg tops %.1f above the\ncart floor, cart on its stop" % P["top_above_floor_beside_the_peg"], -470, -30, f(22))
    D.tag(d_, cd, (70, 0, E.zledge(70)), "ledge falls 2 deg to the room", -330, 210, f(22))
    panels = [("1  The print: tray, arms, cross plate and pegs in one piece", a), ("2  Arriving: cart 40 above its bottom stop", b), ("3  Pegs lifting the can: cart %.0f above its stop" % u2, c), ("4  Cart on its bottom stop: can in the tray", d_)]
    Wd = 2 * PW + 3 * GX; Hd = top + 2 * (TITLE + PH + 20) + 150
    im = Image.new("RGB", (Wd, Hd), "white"); d = ImageDraw.Draw(im)
    d.text((GX, 20), "BDT-1 catcher E: pegs printed as part of the tray", font=f(50, True), fill=INK)
    d.text((GX, 88), "Concept only, DRAFT, nothing printed or tested. In views 2 to 4 the near half of the gondola is cut away so the pegs can be seen. Sizes in mm.", font=f(25), fill=INK)
    for i, (t, p) in enumerate(panels):
        x = GX + (i % 2) * (PW + GX); y = top + (i // 2) * (TITLE + PH + 20)
        d.text((x + 6, y + 8), t, font=f(32, True), fill=BLUE); im.paste(p, (x, y + TITLE)); d.rectangle((x, y + TITLE, x + PW, y + TITLE + PH), outline=(170, 170, 170), width=2)
    y = top + 2 * (TITLE + PH + 20) + 4; t = BR["parts"]["tray"]; c = CT["counts"]
    L.text_block(d, GX, y, [("One print", "%s, fits the 256 bed in one piece, pegs up. About %.0f g and %.0f h (EST, not sliced). Checks: %d pass, %d FAIL, %d not run." % (" x ".join("%.0f" % v for v in t["size"]), t["grams_EST"], t["hours_EST"], c["pass"], c["FAIL"], c["NOT RUN"])),
                                ("Needs", "The draft gondola: floor ledge turned to fall to the room, finger slot lengthened %.0f toward the wall, belly opened. The present gondola would hit the pegs." % (E.SLOT_X0 - E.EXT_X0))], 150, 170, fs=24)
    im.save(HERE + "/tray_with_pegs_3d.png"); print("tray_with_pegs_3d.png", im.size)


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
def catcher_sec(ax, y, h=0.0):
    D.draw_sec(ax, E.CATCHER.translate((0, 0, h)), y, TRAYC, z=5); s = E.Z0T + 3.0
    L.rect(ax, 152, 159.5, 14.2 + s - 16 + h, 14.2 + s + h, COL["bar"], z=6)
def arm_dotted(ax):
    L.poly(ax, [(E.BLOCK_X[0], E.ZBED), (E.TRAY_X1, E.ZBED), (E.TRAY_X1, E.ARM_TOP), (E.BLOCK_X[1], E.ARM_TOP), (E.BLOCK_X[1], E.BLOCK_TOP), (E.BLOCK_X[0], E.BLOCK_TOP)], "none", ec="#555", z=9, ls=":", lw=1.3)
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
    """the cart floor beside the slot (the section itself runs through the slot, where there is no floor)."""
    x1 = E.SLOT_X1; t = G.FLOOR_T
    pts = [(E.EXT_X0, E.zf(E.EXT_X0)), (E.XLIP, E.zf(E.XLIP)), (E.XLIP, E.ZLIP), (x1, E.zledge(x1)), (x1, E.zledge(x1) - t), (E.XLIP + t, E.zledge(E.XLIP + t) - t), (E.XLIP + t, E.zf(E.XLIP + t) - t), (E.EXT_X0, E.zf(E.EXT_X0) - t)]
    L.poly(ax, pts, "#e4ecf8", ec="#2f6fd0", z=3, lw=1.5, ls=(0, (4, 2)))


def p_main(w):
    xl = (-70.0, 222.0); yl = (-66.0, 96.0); h = int(w * (yl[1] - yl[0]) / (xl[1] - xl[0])); fig, ax = L.new_ax(w, h, xl, yl); fs = 17
    L.base(ax, 0.0, E.YP, zr=yl, parts=E.GONDOLA_E, labels=False); floor_beside(ax); catcher_sec(ax, E.YP); arm_dotted(ax)
    ax.text(xl[0] + 7.5, 91.5, "wall", ha="center", va="center", fontsize=fs); ax.text(XW + 10, 91.5, "C-beam", ha="center", va="center", fontsize=fs)
    pp = can_path(); ax.plot(pp[:, 0], pp[:, 1], color="#7a1010", lw=1.8, ls=(0, (5, 3)), zorder=13)
    ch, _ = E.can_held(E.SET); L.can(ax, (float(ch[0]), float(ch[1])), 1, ghost=True, fs=22); L.can(ax, (E.XS, E.ZS), 2, fs=22)
    n = lambda xy, xt, s, ha="left", ec="#555": L.note(ax, xy, xt, s, ha=ha, fs=fs, ec=ec)
    n((E.SCREW_X, 31), (-66, 50), "clamp block each side of the C-beam\n(dotted: beyond this section).\n2 x M5 x 10 and T-nuts per side")
    n((XC, ZC), (-66, 80), "green: beam sensor lines\n(cart empty, tray full)")
    n((E.XP - 7, 2), (-66, -16), "peg: 16 diameter, round top,\nprinted with the tray. Top %.1f\nabove the seat, cart on its stop" % E.SET)
    n((E.XP - 9.5, -26), (-66, -42), "cone at the foot, always\nbelow the cart floor")
    n((50, E.XM_TOP - 5), (60, -57), "cross plate %.0f thick, joins tray, pegs and arms. %.0f below the cart belly here, %.0f at the hard stop" % (E.XM_T, E.ZB - E.XM_TOP, E.ZB - E.OVER - E.XM_TOP))
    n((E.XLIP + 3, E.zledge(E.XLIP + 3)), (60, 88), "cart floor beside the slot (blue dashed): lip %.1f high at %.0f,\nthen a ledge that falls 2 deg to the room (changed)" % (GC["lip_above_floor_in_front_of_it"], E.XLIP), ec="#b00020")
    n((149.5, E.ztop(149.5)), (168, 70), "tray: 2 deg ramp, 2 dip,\n45 deg stop")
    n((156, E.Z0T + 8), (176, 44), "light bar")
    n((120, -30), (166, -34), "pockets under the tray,\nopen to the print bed")
    L.label(ax, (163, 6), "1 the can as the pegs leave\n   it: over the lip\n2 in the tray\nDashed red: path of the\n   can centre", fs=fs)
    t = BR["parts"]["tray"]["size"]
    dim_h(ax, -62.5, E.BLOCK_X[0], E.TRAY_X1, "print %.0f long (%.0f wide, %.0f high)" % (t[0], t[1], t[2]), up=1, fs=fs, ext=(-46, -46), tx=10)
    return L.to_im(fig)


def p_zoom(w):
    xl = (4.0, 96.0); yl = (-50.0, 56.0); h = int(w * (yl[1] - yl[0]) / (xl[1] - xl[0])); fig, ax = L.new_ax(w, h, xl, yl); fs = 15.5
    for k, m in E.GONDOLA_E.items(): D.draw_sec(ax, m, E.YP, COL["white"] if G.COLOUR[k] == "white" else COL["blue"], z=4)
    floor_beside(ax); catcher_sec(ax, E.YP)
    ax.add_patch(plt.Circle((XC, ZC), R, fc="none", ec="#7a1010", lw=1.3, ls="--", zorder=6)); ax.text(XC, 44, "can as it rode down\n(dashed red)", fontsize=13.5, color="#7a1010", ha="center", va="center", zorder=19, bbox=dict(fc="white", ec="none", pad=0.6))
    ax.plot([6, 26], [0, 0], color="#555", lw=0.9, ls="-.", zorder=7); ax.text(6.5, -1.6, "seat level", fontsize=12.5, color="#333", va="top", bbox=dict(fc="white", ec="none", pad=0.6), zorder=8)
    dim_v(ax, 14.0, 0.0, E.SET, "%.1f" % E.SET, side=1, fs=fs, ext=(14, E.XP))
    dim_h(ax, -5.5, E.XP - E.RP, E.XP + E.RP, "16", up=-1, fs=fs)
    dim_h(ax, 4.0, E.EXT_X0, E.XP - E.RP, "3", up=1, fs=fs, ext=(E.zf(E.EXT_X0), E.zf(E.EXT_X0)))
    dim_h(ax, -29.0, E.XP - E.R_ROOT, E.XP + E.R_ROOT, "21 cone foot", up=-1, fs=fs, tx=E.XP + 1)
    dim_v(ax, 52.0, E.XM_TOP, E.ZB, "%.0f (8 at the\nhard stop)" % (E.ZB - E.XM_TOP), fs=fs)
    dim_v(ax, 68.0, E.ZBED, E.XM_TOP, "%.0f plate" % E.XM_T, fs=fs)
    dim_v(ax, 53.0, E.zf(53.0), E.ZLIP, "%.1f lip" % (E.ZLIP - E.zf(E.XLIP)), side=-1, fs=fs, ext=(53, E.XLIP))
    dim_v(ax, 84.5, E.Z0T, E.ZE, "%.1f" % E.TRAY_STEP, fs=fs, ext=(E.TRAY_X0, E.X1), tz=6.5)
    dim_h(ax, -9.0, E.X1, E.TRAY_X0, "3", up=-1, fs=fs, ext=(E.ZE - 6, E.Z0T - 6))
    n = lambda xy, xt, s, ha="left", ec="#555": L.note(ax, xy, xt, s, ha=ha, fs=fs - 1.5, ec=ec)
    n((E.XP + 5.5, E.SET - 2.2), (58, 30), "round top, radius 8. Peg top %.1f above the\nseat, %.1f above the floor beside it" % (E.SET, P["top_above_floor_beside_the_peg"]))
    n((E.XP + 9.2, E.XM_TOP + 0.9), (56, -41), "root fillet 3")
    n((68, E.zledge(68)), (58, 18), "blue dashed: cart floor beside the slot.\nLedge falls %.2f to the front edge" % (E.ZLIP - E.ZE), ec="#b00020")
    n((E.TRAY_X0 + 4, E.ztop(E.TRAY_X0 + 4) - 0.4), (71, -20), "tray entry, %.1f below\nthe cart front edge" % E.TRAY_STEP)
    n((22, E.ZB + 1), (6, -11), "cart belly,\nopened for\nthe pegs", ec="#b00020")
    n((E.XP - 4, -22), (6, -40), "layers lie across\nthe peg (printed\nstanding up)")
    return L.to_im(fig)


def p_plan(w):
    xl = (-100.0, 100.0); yl = (-62.0, 168.0); h = int(w * (yl[1] - yl[0]) / (xl[1] - xl[0])); fs = 14.5
    fig = plt.figure(figsize=(w / 100, h / 100), dpi=100); ax = fig.add_axes([0.004, 0.004, 0.992, 0.992]); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(*xl); ax.set_ylim(yl[1], yl[0])
    Rr = lambda y0, y1, x0, x1, fc, z=3, **k: ax.add_patch(plt.Rectangle((y0, x0), y1 - y0, x1 - x0, fc=fc, ec=k.pop("ec", "#1e2228"), lw=k.pop("lw", 1.1), zorder=z, **k))
    Rr(-100, 100, -62, XW, COL["wall"], 1); ax.text(-96, XW - 3.5, "wall", fontsize=13, va="center")
    Rr(-40, 40, XW, XW + 40, COL["alu"], 2); ax.text(0, XW + 20, "C-beam", ha="center", va="center", fontsize=13)
    for sg in (1, -1):
        a, b = sorted((sg * E.YA0, sg * E.YA1)); Rr(a, b, E.BLOCK_X[1], E.TRAY_X1, TRAYC, 3); c, e = sorted((sg * 40.0, sg * E.YA1)); Rr(c, e, E.BLOCK_X[0], E.BLOCK_X[1], TRAYC, 3)
    Rr(-E.YA0, E.YA0, E.XM_X0, E.TRAY_X0, "#f7cf94", 3); Rr(-E.YA0, E.YA0, E.TRAY_X0, E.TRAY_X1, TRAYC, 3); Rr(-72, 72, 152, 159.5, COL["bar"], 4)
    Rr(-G.HY - 2.5, G.HY + 2.5, 0, 77, "#eef3fb", 4, ec=COL["blue"], lw=2.0, alpha=0.85)
    xm = (E.SLOT_X0 + E.SLOT_X1) / 2; tip = E.SLOT_H + (E.SLOT_X1 - E.SLOT_X0) / 2
    ax.add_patch(plt.Polygon([(-E.SLOT_H, E.SLOT_X0), (-tip, xm), (-E.SLOT_H, E.SLOT_X1), (E.SLOT_H, E.SLOT_X1), (tip, xm), (E.SLOT_H, E.SLOT_X0)], closed=True, fc="#f7cf94", ec="#1e2228", lw=1.2, zorder=5))
    Rr(-E.EXT_H, E.EXT_H, E.EXT_X0, E.EXT_X1, "#ffd9d9", 5, ec="#b00020", lw=1.8)
    ax.plot([-E.SLOT_H, E.SLOT_H], [E.EXT_X1, E.EXT_X1], color="#ffd9d9", lw=2.4, zorder=6)
    for sg in (1, -1): ax.add_patch(plt.Circle((sg * E.YP, E.XP), E.RP, fc=TRAYC, ec="#1e2228", lw=1.4, zorder=8)); ax.add_patch(plt.Circle((sg * E.YP, E.XP), 1.0, fc="k", zorder=9))
    ax.plot([-G.HY, G.HY], [E.XLIP, E.XLIP], color="#b00020", lw=1.5, ls="--", zorder=7)
    Rr(-61.5, 61.5, E.XS - R, E.XS + R, (0.85, 0.16, 0.13, 0.25), 7, ec="#7a1010", ls="--"); ax.text(0, E.XS + 14, "can in the tray, 123 long", ha="center", va="center", fontsize=13, color="#7a1010", zorder=9)
    for xc in (XC, E.XS):
        ax.plot([-95, 95], [xc, xc], color="#00a050", lw=1.5, ls="-.", zorder=10)
        for sg in (1, -1): Rr(sg * 83 - 3, sg * 83 + 3, xc - 7, xc + 7, "#70747a", 8)
    def dh(x, y0, y1, s, up=-1):
        ax.annotate("", xy=(y0, x), xytext=(y1, x), arrowprops=dict(arrowstyle="<|-|>", color=DIM, lw=1.4, mutation_scale=11, shrinkA=0, shrinkB=0), zorder=18)
        ax.text((y0 + y1) / 2, x + up * 1.8, s, fontsize=fs, color=DIM, ha="center", va="bottom" if up < 0 else "top", fontweight="bold", bbox=dict(fc="white", ec="none", pad=1.0), zorder=19)
    dh(E.XP - 13.5, -E.YP, E.YP, "26", up=-1); ax.plot([-E.YP, -E.YP], [E.XP - 14, E.XP], color=DIM, lw=0.8, zorder=17); ax.plot([E.YP, E.YP], [E.XP - 14, E.XP], color=DIM, lw=0.8, zorder=17)
    dh(E.XP + 11.5, -E.EXT_H, E.EXT_H, "48 opening", up=1)
    nt = lambda xy, xt, s, ha="left", ec="#555": ax.annotate(s, xy=xy, xytext=xt, fontsize=fs, ha=ha, va="center", arrowprops=dict(arrowstyle="-", color="#222", lw=1.0), bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=ec, lw=0.9), zorder=20)
    nt((-E.YP - 5, E.XP - 4), (-97, -12), "two pegs, 16 diameter,\n%.1f from the wall" % (E.XP - XW))
    nt((-20, E.EXT_X0 + 1), (-97, 24), "red: finger slot made %.0f longer\ntoward the wall, 48 wide" % (E.SLOT_X0 - E.EXT_X0), ec="#b00020")
    nt((30, 58), (48, 22), "finger slot the\ngondola has now")
    nt((-55, E.XLIP), (-97, 96), "red dashed: lip of the\ncart floor, at %.0f" % E.XLIP, ec="#b00020")
    nt((83, XC), (62, -22), "cart beam posts", "left")
    nt((83, E.XS), (48, 92), "tray beam posts")
    nt((-83, 135), (-70, 150), "side arm 6 thick", "left")
    nt((-45, XW + 12), (-97, -38), "clamp block, M5 screws\ninto the side slot")
    nt((40, 156), (30, 164), "light bar")
    ax.text(-50, 73.5, "cart front edge 77", ha="center", va="center", fontsize=12.5, color=COL["blue"], zorder=9)
    ax.text(50, 8, "cart outline", ha="center", va="center", fontsize=12.5, color=COL["blue"], zorder=9)
    return L.to_im(fig)


def picsec():
    GX, top, TITLE = 14, 150, 58; Wd = 2400; PW = (Wd - 3 * GX) // 2
    print("main", flush=True); a = p_main(Wd - 2 * GX); print("zoom", flush=True); b = p_zoom(PW); print("plan", flush=True); c = p_plan(PW)
    H2 = max(b.height, c.height); y1 = top + TITLE + a.height + 24; y2 = y1 + TITLE + H2 + 20
    im = Image.new("RGB", (Wd, y2 + 520), "white"); d = ImageDraw.Draw(im)
    d.text((GX, 20), "BDT-1 catcher E, pegs printed in the tray: section through a peg", font=f(50, True), fill=INK)
    d.text((GX, 88), "Concept only, DRAFT, nothing printed or tested. Cart on its bottom stop. Section 13 off the centre line, looking along the can, wall on the left. Sizes in mm.", font=f(25), fill=INK)
    d.text((GX + 6, top + 8), "A  Whole section", font=f(32, True), fill=BLUE); im.paste(a, (GX, top + TITLE)); d.rectangle((GX, top + TITLE, GX + a.width, top + TITLE + a.height), outline=(170, 170, 170), width=2)
    for i, (t, p) in enumerate((("B  The peg and the cart floor, enlarged", b), ("C  From above", c))):
        x = GX + i * (PW + GX); d.text((x + 6, y1 + 8), t, font=f(32, True), fill=BLUE); im.paste(p, (x, y1 + TITLE)); d.rectangle((x, y1 + TITLE, x + PW, y1 + TITLE + H2), outline=(170, 170, 170), width=2)
    cmp_ = NUM["strength_EST"]["cases"]["compare"]; so = ST
    rows1 = [("Peg", "16 diameter, hemisphere top, on a cone 21 at the foot with a 3 fillet. %.1f long above the cross plate. Two, 26 apart, %.1f on the wall side of the can centre line." % (P["length_above_cross_plate"], XC - E.XP)),
             ("Peg height", "Top %.1f above the seat (%.1f above the floor beside it), cart on its bottom stop. The can tips over the lip at %.2f, so %.1f of travel is left." % (E.SET, P["top_above_floor_beside_the_peg"], P["tips_the_can_at"], P["spare_over_the_tip"])),
             ("One setting", "Height of the whole catcher on the C-beam. Slide it until the tray entry is %.1f below the cart front edge with the cart on its bottom stop. It works from %.1f to %.1f." % (E.TRAY_STEP, so["tray_entry_below_front_edge_range"][0], so["tray_entry_below_front_edge_range"][1])),
             ("Clearances", "Pegs to the floor opening 3.0 all round at the bottom stop, the switch trip and the hard stop (run on the solids).")]
    rows2 = [("Strength (EST)", "Sideways load at the top that breaks a printed peg: 16 on the cone about %d N, a plain 8 about %d N. An M5 bolt starts to bend at about %d N. Stall is 108 N." % (cmp_["printed_16_cone_base_breaks_at_N"], cmp_["printed_8_plain_breaks_at_N"], cmp_["m5_bolt_starts_to_bend_at_N"])),
             ("Gondola", "Lip moved from 56 to %.0f and raised to %.1f above the floor; ledge turned to fall to the room; front edge not moved. Slot lengthened; belly opened. Draft, do not print." % (E.XLIP, GC["lip_above_floor_in_front_of_it"])),
             ("Not verified", "That a can lifted on two pegs 26 apart tips straight. PLA strength figures. Cart side play. Whether a full can rolls off a 2 deg printed ledge. Not sliced."),
             ("Hazard", "The cart front passes 3 in front of the tray edge, and the pegs stand in the cart path. Keep fingers out of both places while the light bar is red.")]
    ya = L.text_block(d, GX + 6, y2, rows1, 200, 82, fs=24); yb = L.text_block(d, GX + PW + GX + 6, y2, rows2, 200, 82, fs=24); im = im.crop((0, 0, Wd, max(ya, yb) + 24))
    im.save(HERE + "/tray_with_pegs_section.png"); print("tray_with_pegs_section.png", im.size)


if __name__ == "__main__":
    a = sys.argv[1:] or ["3d", "sec"]
    if "sec" in a: picsec()
    if "3d" in a: pic3d()
