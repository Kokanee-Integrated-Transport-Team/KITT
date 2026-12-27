"""peg_test_piece.png: the two parts, how they go together, the test in three steps. DRAFT, nothing printed or tested.
Uses the drawing helpers of ../../bdt1_catcher_simplified (cs_draw_lib) and its renderer, read only.
Run: py -B pt_draw.py   (after pt_build.py)"""
import sys, os, math, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/"); ES = os.path.dirname(HERE); DC = os.path.dirname(ES)
sys.path.insert(0, DC + "/bdt1_catcher_simplified")
import cs_draw_lib as L                      # read only
sys.path.insert(0, HERE)
import pt_model as T
import numpy as np
from PIL import Image, ImageDraw
E = T.E
D, plt, Mm, f, INK, BLUE = L.D, L.plt, L.Mm, L.f, L.INK, L.BLUE
D.mat("ptA", D._s((0.95, 0.62, 0.14)), 0.15, 25, 1); D.mat("ptB", D._s((0.93, 0.94, 0.96)), 0.16, 28, 1); D.mat("table", D._s((0.80, 0.72, 0.60)), 0.0, 5, 1)
RES = json.load(open(HERE + "/pt_result.json")); NUM = json.load(open(ES + "/es_numbers.json"))
R, XC, ZC = E.R, E.XC, E.ZC
ORANGE = "#f0a63a"; STEEL = "#8d9198"; DIM = "#0a4fb4"; FLOOR = "#e9edf4"
HW = T.hardware(); TABLE = T.box(-70, 190, -150, 150, T.TABLE - 6, T.TABLE)
A, B = RES["parts"]["A"], RES["parts"]["B"]; TOT = RES["total"]


def arrow3(im, cam, p0, p1, col=(0, 135, 60), w=7):
    d = ImageDraw.Draw(im); a = D.proj(cam, p0); b = D.proj(cam, p1); d.line((a[0], a[1], b[0], b[1]), fill=col, width=w)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    d.polygon([(b[0] + 12 * math.cos(ang), b[1] + 12 * math.sin(ang)), (b[0] - 22 * math.cos(ang - 0.5), b[1] - 22 * math.sin(ang - 0.5)), (b[0] - 22 * math.cos(ang + 0.5), b[1] - 22 * math.sin(ang + 0.5))], fill=col)


def tag(im, cam, p3, text, dx, dy, fs=21):
    """D.tag with the text box kept inside the picture."""
    d = ImageDraw.Draw(im); x, y = D.proj(cam, p3); bb = d.multiline_textbbox((0, 0), text, font=f(fs), spacing=4); w = bb[2] - bb[0]; h = bb[3] - bb[1]
    tx = min(max(x + dx, 22), im.size[0] - w - 22); ty = min(max(y + dy, 16), im.size[1] - h - 22)
    D.tag(im, cam, p3, text, tx - x, ty - y, f(fs))


def row3d(PW, PH):
    EYE, TGT, FOV = (330, -400, 250), (52, 0, 2), 22
    up = 60.0
    a, ca = D.shot([Mm(TABLE, "table"), Mm(T.PART_A, "ptA"), Mm(HW, "steel"), Mm(T.PART_B, "ptB", (0, 0, up))], EYE, TGT, PW, PH, FOV)
    for sg in (1, -1): arrow3(a, ca, (T.TG_X[0] + 3, sg * 66.6, up - 8), (T.TG_X[0] + 3, sg * 66.6, T.TG_Z + 6))
    tag(a, ca, (70, 20, up + 4), "Part B, floor strip: the draft cart floor, cut from\nthe tub model, with 6 of tray ramp in front", 60, -210)
    tag(a, ca, (E.XP, -E.YP, up), "14 hole for each screw", -400, -60)
    tag(a, ca, (25.7, -10, up + 3), "back rib: seats the can", -380, -130)
    tag(a, ca, (E.XLIP + 1, -55, up + 4.4), "lip 3.8, then the ledge\nfalling 2 deg to the room", 230, 60)
    tag(a, ca, (24, -66.6, 17), "guide tongue,\none on each wall", -330, -70)
    tag(a, ca, (E.XP, -E.YP, E.SET - 12), "M5 x 60 screw: dome nut on top,\njam nut on the strap,\nnut in a pocket below", -470, 40)
    tag(a, ca, (30, -20, E.XM_TOP), "Part A, peg base: 81 of the real\nstrap, 25 x 10, screws 66 apart", -420, 190)
    tag(a, ca, (70, -65.6, T.SH), "wall top = stop: part B rests here\nat the bottom-stop height", 150, 30)
    tag(a, ca, (84, -65, T.TABLE), "foot on the table", 90, 60)
    u = 18.0
    b, cb = D.shot([Mm(TABLE, "table"), Mm(T.PART_A, "ptA"), Mm(HW, "steel"), Mm(T.PART_B, "ptB", (0, 0, u)), Mm(T.can_at(XC, ZC + u), "can")], EYE, TGT, PW, PH, FOV)
    arrow3(b, cb, (92, -64, u + 24), (92, -64, 2))
    tag(b, cb, (XC, -61.5, ZC + u + 10), "full can lying on part B,\nagainst the back rib", -380, -230)
    tag(b, cb, (25, -66.6, 17), "notch in each back corner of\npart B slides on a tongue", -440, 60)
    tag(b, cb, (92, -64, 12), "lower by hand, level, until\npart B sits on the walls", 70, 110)
    tag(b, cb, (83, -40, u + 1.2), "tray ramp piece: 3 gap,\n2.5 below the cart front edge", 200, -30)
    tag(b, cb, (67, -T.HYB + 1, u + 14), "end stop fin", 190, -130)
    return [("1  The two parts (part B lifted clear)", a), ("2  Together: can on part B, ready to lower over the screws", b)]


def dim_v(ax, x, z0, z1, s, side=1, fs=13, ext=None, col=DIM, tz=None):
    ax.annotate("", xy=(x, z0), xytext=(x, z1), arrowprops=dict(arrowstyle="<|-|>", color=col, lw=1.4, mutation_scale=11, shrinkA=0, shrinkB=0), zorder=18)
    if ext is not None:
        for z, xe in ((z0, ext[0]), (z1, ext[1])): ax.plot([xe, x], [z, z], color=col, lw=0.8, zorder=17)
    ax.text(x + side * 1.5, (z0 + z1) / 2 if tz is None else tz, s, fontsize=fs, color=col, ha="left" if side > 0 else "right", va="center", fontweight="bold", bbox=dict(fc="white", ec="none", pad=1.0), zorder=19)


def base2d(ax, u):
    """side view from the end: table, a side wall with its tongue (beyond), strap and screws cut at a screw, floor strip cut beside the finger slot."""
    xl = ax.get_xlim()
    L.rect(ax, xl[0], xl[1], T.TABLE - 5, T.TABLE, "#cdb894", z=1)
    web = [(T.X_BED, T.TABLE), (T.X_W1, T.TABLE), (T.X_W1, T.SH), (T.X_BED, T.SH)]
    L.poly(ax, web, "#fbe3bb", ec="#b0802a", z=2, lw=1.0); L.poly(ax, T.WINDOWS[0], "white", ec="#b0802a", z=2, lw=1.0)
    L.rect(ax, T.TG_X[0], T.TG_X[1], T.SH, T.TG_FULL, "#fbe3bb", z=2, ec="#b0802a", lw=1.0); L.rect(ax, T.TG_X[0], T.TG_X[1] - 2, T.TG_FULL, T.TG_Z, "#fbe3bb", z=2, ec="#b0802a", lw=1.0)
    D.draw_sec(ax, T.PART_A, E.YP, ORANGE, z=5); D.draw_sec(ax, HW, E.YP, STEEL, z=7)
    D.draw_sec(ax, T.PART_B.translate((0, 0, u)), 50.0, FLOOR, z=4, lw=1.1)
    zf = lambda x: E.zf(x) + u
    L.poly(ax, [(E.XP - 7, zf(E.XP - 7) - 2.15), (E.XP + 7, zf(E.XP + 7) - 2.15), (E.XP + 7, zf(E.XP + 7) + 0.15), (E.XP - 7, zf(E.XP - 7) + 0.15)], "white", ec="none", z=5, lw=0)
    for x in (E.XP - 7, E.XP + 7): ax.plot([x, x], [zf(x) - 2.0, zf(x)], color="#1e2228", lw=1.1, zorder=6)


def step(w, h, u, can_c, ghost=None):
    fig, ax = L.new_ax(w, h, (-34.0, 124.0), (T.TABLE - 5, T.TABLE - 5 + 158.0 * h / w)); base2d(ax, u)
    if ghost is not None: L.can(ax, ghost, ghost=True)
    L.can(ax, can_c)
    return fig, ax


def row2d(PW, PH):
    out = []; FS = 13
    # 1 start
    u = 16.0; fig, ax = step(PW, PH, u, (XC, ZC + u))
    L.arr(ax, (96, u + 44), (96, u + 20), lw=3.5); ax.text(99, u + 32, "lower\nby hand", fontsize=14, color="#00873c", va="center", fontweight="bold")
    L.note(ax, (T.RIB_X[1] - 0.6, T.RIB_Z + u - 1.0), (-32, 34), "can against\nthe back rib", fs=FS)
    L.note(ax, (T.TG_X[0] + 1, 8), (-32, 6), "guide tongue (on\nthe wall beyond)", fs=FS)
    L.note(ax, (E.XP + 3.5, E.SET - 2), (46, 3), "dome nut tops set %.1f\nabove the strap top" % NUM["peg"]["top_above_strap"], fs=FS)
    L.note(ax, (74, T.SH - 1.5), (40, -20), "side wall (beyond);\nits top is the stop", fs=FS)
    L.note(ax, (42, E.XM_TOP - 4), (50, -44), "strap piece, cut\nat a screw", fs=FS)
    dim_v(ax, 96, T.SH, T.SH + u, "%.0f to go" % u, fs=FS, ext=(86, 86))
    out.append(("3  Step 1: part B on the tongues, about %.0f above the stop" % u, L.to_im(fig)))
    # 2 lifting
    u = 5.0; c, _ = E.can_held(E.SET - u); c = (float(c[0]), float(c[1]) + u); fig, ax = step(PW, PH, u, c, ghost=(XC, ZC + u))
    L.arr(ax, (c[0] + 10, c[1] + 38), (c[0] + 26, c[1] + 31), rad=-0.3, lw=3.5)
    L.label(ax, (-32, 99), "watch from above: both ends of the can\nmust rise and move together", fs=FS)
    L.note(ax, (E.XP - 3.5, E.SET - 2), (-32, 2), "both dome nuts lift the\ncan off the floor; first\ntouch %.1f above the stop" % NUM["peg"]["first_touch_cart_above_stop"], fs=FS)
    L.note(ax, (E.XLIP + 0.4, E.ZLIP + u - 0.4), (42, -20), "can turns on the lip,\n3.8 high", fs=FS)
    dim_v(ax, 96, T.SH, T.SH + u, "%.0f to go" % u, fs=FS, ext=(86, 86))
    out.append(("4  Step 2: the screws hold the can up while part B goes on down", L.to_im(fig)))
    # 3 on the stop
    u = 0.0; cz = E.envelope(0.0, 0.0); c = (81.5, cz(81.5)); g = (62.0, cz(62.0)); fig, ax = step(PW, PH, u, c, ghost=g)
    L.arr(ax, (g[0] + 4, g[1] + 39), (c[0] + 6, c[1] + 38), rad=-0.15, lw=3.5)
    L.label(ax, (-32, 96), "the can tips over the lip with part B %.1f above\nthe stop (EST), rolls down the 2 deg ledge\nand over the 3 gap onto the tray ramp" % NUM["peg"]["spare_over_the_tip"], fs=FS)
    L.note(ax, (78.5, 0.5), (91, -11), "3 gap, tray\nramp 2.5 lower", fs=FS)
    L.note(ax, (62, T.SH - 1.0), (40, -22),"part B sits on the wall\ntops: cart on its stop", fs=FS)
    L.note(ax, (106, T.TABLE + 0.5), (93, -36), "soft towel here:\nthe can drops %.0f" % RES["key"]["can_drop_from_ramp_end_to_table"], fs=FS)
    dim_v(ax, 12.0, 0.0, E.SET, "%.1f dome top\nabove the seat" % E.SET, side=-1, fs=FS, ext=(E.XP - 4, E.XP - 4)); dim_v(ax, 16.0, E.XM_TOP, 0.0, "%.0f seat above\nthe strap top" % -E.XM_TOP, side=-1, fs=FS, ext=(22, 24))
    dim_v(ax, 12.0, T.TABLE, E.ZBED, "%.0f for the\nscrew heads" % T.LEG_ROOM, side=-1, fs=FS, ext=(22, 22))
    out.append(("5  Step 3: part B on the stop, can rolled out to the room side", L.to_im(fig)))
    return out


def main():
    GX = 14; Wd = 2400; PW1 = (Wd - 3 * GX) // 2; PH1 = 760; PW2 = (Wd - 4 * GX) // 3; PH2 = 850; top = 138; TITLE = 54
    r1 = row3d(PW1, PH1); r2 = row2d(PW2, PH2)
    Hd = top + TITLE + PH1 + 16 + TITLE + PH2 + 320
    im = Image.new("RGB", (Wd, Hd), "white"); d = ImageDraw.Draw(im)
    d.text((GX, 18), "BDT-1 catcher E: bench test piece for the two M5 screw pegs", font=f(48, True), fill=INK)
    d.text((GX, 84), "DRAFT, nothing printed, sliced or tested. A full can, two hands, no motor. Sizes in mm. EST = estimate.", font=f(25), fill=INK)
    y = top
    for i, (t, p) in enumerate(r1):
        x = GX + i * (PW1 + GX); d.text((x + 6, y + 8), t, font=f(30, True), fill=BLUE); im.paste(p, (x, y + TITLE)); d.rectangle((x, y + TITLE, x + PW1, y + TITLE + PH1), outline=(170, 170, 170), width=2)
    y += TITLE + PH1 + 16
    for i, (t, p) in enumerate(r2):
        x = GX + i * (PW2 + GX); d.text((x + 6, y + 10), t, font=f(25, True), fill=BLUE); im.paste(p, (x, y + TITLE)); d.rectangle((x, y + TITLE, x + PW2, y + TITLE + PH2), outline=(170, 170, 170), width=2)
    y += TITLE + PH2 + 14
    ck = RES["checks"]; npass = sum(c["result"] == "PASS" for c in ck); nfail = sum(c["result"] == "FAIL" for c in ck); nnot = sum(c["result"] == "NOT RUN" for c in ck)
    rows = [("Print", "Part A %s as it prints, about %.0f g. Part B %s on end, about %.0f g. Together about %.0f g and %d min (EST from the mesh, not sliced; the formula of the tray build on the whole mesh gives %.0f g and %d min). One plate, no supports, brim advised for part B."
             % (" x ".join("%.0f" % v for v in A["size"]), A["grams_EST"], " x ".join("%.0f" % v for v in B["size"]), B["grams_EST"], TOT["grams_EST"], TOT["minutes_EST"], TOT["grams_EST_whole_mesh_formula"], TOT["minutes_EST_whole_mesh_formula"])),
            ("Hardware", "The same as the real tray: 2 x M5 x 60 fully threaded screws, 2 x M5 dome nuts, 4 x M5 hex nuts (one in each pocket under the strap, one jam nut on top). A full 355 ml can."),
            ("Pass", "Both dome nuts take the can together, the can tips over the lip with its two ends together, rolls off the ledge without stopping and leaves part B square (it does not touch a tongue or an end fin). The jam nuts keep the height after 10 runs."),
            ("Checks", "%d pass, %d FAIL, %d not run. %d values of the floor, strap and heights match the design; the floor under the can and the strap are the design solids themselves. Views 3 to 5: floor cut beside the finger slot, strap cut at a screw."
             % (npass, nfail, nnot, len(RES["matched_values"])))]
    yy = L.text_block(d, GX, y, rows, 150, 178, fs=24)
    im = im.crop((0, 0, Wd, yy + 16)); im.save(HERE + "/peg_test_piece.png"); print("peg_test_piece.png", im.size)


if __name__ == "__main__":
    main()
