"""assembly_steps.png: the rods panel (transparent 3D view, dimensioned side view and plan) and the twelve steps as still panels.
Run: py -B make_sheet.py        (needs the frames in _frames/ from make_assembly_guide.py all)"""
import sys, os, io, math
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image, ImageDraw
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
import ag_scene as S
import make_assembly_guide as MG
P = S.P
HERE = S.HERE
INK, BLUE, REDT, GREY = MG.INK, MG.BLUE, MG.REDT, MG.GREY
font = MG.font
hexc = lambda n: "#%02x%02x%02x" % S.RGB(n)
PRINTED = ("tower", "wall_stand", "room_stand", "ramp", "carr_r", "carr_w", "room_plate", "wall_plate", "tie_a", "tie_b")
PW, PH = 1290, 720                      # one picture cell


def rods_3d():
    f = dict(MG.FRAMES[MG.LABEL["hold12"]]); f["off"] = {k: v for k, v in f["off"].items() if k not in ("gauge", "ogauge", "car")}
    f["cam"] = ((150.0, -560.0, 400.0), (28.0, 0.0, 74.0), 26.0); f["ghost"] = PRINTED; f["travel"] = 0.0; f["can"] = None
    pic, cam = MG.shot(f, PW, PH, ghost_alpha=0.34)
    dr = ImageDraw.Draw(pic); ft = font(19, True); kw = dict(ox=0, oy=0, w=PW, h=PH)
    for p3, text, dxy, col in [((40, -98, 96), "ROD 8 x 200", (-90, 120), "rod"), ((40, 98, 96), "ROD 8 x 200", (-60, -150), "rod"), ((77, -98, 104), "LM8LUU bushing in the room carriage", (60, 150), "bush"),
                               ((-37, -98, 104), "LM8LUU bushing in the wall carriage", (-330, 150), "bush"), ((20, -98, 104), "8 mm stop collar", (-70, 60), "collar"),
                               ((110, -98, 115), "M3 x 8 lock screw", (120, -70), None), ((-68, -98, 115), "M3 x 8 lock screw", (-260, -70), None),
                               ((-72, -98, 96), "wall post: blind hole, rod 10 deep", (-390, 30), None), ((128, -98, 96), "tower block: rod 26 deep, open at the back", (60, 50), None),
                               ((52, -80, 60), "pin 8 x 90", (45, 150), "pin"), ((P.XP, -P.YROLL, 101), "625ZZ bearing", (150, -150), "brg")]:
        MG.tag(dr, cam, p3, dxy, text, ft, col, **kw)
    return pic


def dim(ax, a, b, y, text, vertical=False, fs=12.5, off=2.2, color="#1e2228", ha="center"):
    if vertical:
        ax.annotate("", (y, a), (y, b), arrowprops=dict(arrowstyle="<->", color=color, lw=1.1, shrinkA=0, shrinkB=0))
        ax.text(y + off, (a + b) / 2, text, fontsize=fs, color=color, va="center", ha="left")
    else:
        ax.annotate("", (a, y), (b, y), arrowprops=dict(arrowstyle="<->", color=color, lw=1.1, shrinkA=0, shrinkB=0))
        ax.text((a + b) / 2, y + off, text, fontsize=fs, color=color, va="bottom", ha=ha)


def grab(fig):
    buf = io.BytesIO(); fig.savefig(buf, format="png"); buf.seek(0); im = Image.open(buf).convert("RGB"); plt.close(fig); return im


def R(ax, x0, x1, y0, y1, fc, ec="#1e2228", lw=1.0, alpha=1.0, z=2, ls="-"):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=fc, ec=ec, lw=lw, alpha=alpha, zorder=z, ls=ls))


def side_view():
    fig = plt.figure(figsize=(PW / 100, PH / 100), dpi=100); ax = fig.add_axes([0.01, 0.01, 0.98, 0.93]); ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-128, 196); ax.set_ylim(-42, 139)
    fig.text(0.012, 0.955, "Side view along one rod, carriages at HOME. Sizes in mm, from the model", fontsize=15, color="#003ca0", weight="bold")
    zb, x0, x1 = P.TABLE, P.ROD_X[0], P.ROD_X[1]
    R(ax, -122, 150, zb - 9, zb, hexc("ply")); ax.text(-120, zb - 4.6, "board", fontsize=11, va="center")
    for s in (-1, 1): R(ax, s * 8.25 - 0.5, s * 8.25 + 0.5, zb + 1.5, 0, hexc("rail"), lw=0.6)
    ax.plot([0, 0], [zb - 12, 121], color="#aa1e1e", lw=1.0, ls=(0, (8, 3, 2, 3)), zorder=1); ax.text(2.5, -33, "track centre", fontsize=11, color="#aa1e1e", va="center")
    ax.add_patch(Circle((0, S.A.CZ), S.A.CAN_R, fc="none", ec="#8a93a3", lw=1.0, ls="--", zorder=1)); R(ax, -18, 18, 10, 13, "none", ec="#8a93a3", ls="--"); ax.text(0, 30, "can on the car\n(for scale)", fontsize=10, color="#6a7383", ha="center")
    # wall post, tower
    R(ax, P.WP_X[0], P.WP_X[1], zb, P.HOUS_Z[1], hexc("land")); ax.text(-68, 40, "wall post", fontsize=11.5, rotation=90, ha="center", va="center")
    R(ax, P.TWALL_X0, P.TW_X[1], zb, P.ZD0, hexc("tower")); R(ax, 66, P.TW_X[1], P.ZD0, P.ZD1, hexc("tower")); R(ax, P.TBLK_X[0], P.TBLK_X[1], P.ZD1, P.HOUS_Z[1], hexc("tower"))
    ax.text(108, 40, "room tower", fontsize=11.5, ha="center", va="center"); ax.text(118, 85.5, "rod block", fontsize=10, ha="center", va="center")
    # carriages (housings), bushings
    R(ax, P.HW_X[0], P.HW_X[1], P.HOUS_Z[0], P.HOUS_Z[1], hexc("wall"), alpha=0.55); R(ax, P.HR_X[0], P.HR_X[1], P.HOUS_Z[0], P.BEAMR_Z[1], hexc("room"), alpha=0.55)
    ax.text(-37.5, 108.5, "wall carriage", fontsize=10.5, ha="center", va="center"); ax.text(77.5, 111, "room carriage", fontsize=10.5, ha="center", va="center")
    for X in (P.HW_X, P.HR_X): R(ax, X[0], X[1], P.ZROD - P.BRG_R, P.ZROD + P.BRG_R, hexc("bush"), z=3)
    ax.text(-37.5, 86.2, "LM8LUU, 45 long", fontsize=9.5, ha="center", va="top"); ax.text(77.5, 86.2, "LM8LUU, 45 long", fontsize=9.5, ha="center", va="top")
    R(ax, x0, x1, P.ZROD - 4, P.ZROD + 4, hexc("rod"), z=4)
    R(ax, P.COLLAR_X[0], P.COLLAR_X[1], P.ZROD - 8, P.ZROD + 8, hexc("collar"), z=5)
    for x in S.LOCK_X: R(ax, x - 1.5, x + 1.5, P.ZROD + 4, P.HOUS_Z[1], "#141416", z=6); R(ax, x - 2.8, x + 2.8, P.HOUS_Z[1], P.HOUS_Z[1] + 2, "#141416", z=6)
    # dimensions
    dim(ax, x0, x1, 131, "rod 8 dia x 200 long"); dim(ax, x0, P.WP_X[1], 122, "10"); dim(ax, P.WP_X[1], P.TBLK_X[0], 122, "164 bare between the supports"); dim(ax, P.TBLK_X[0], x1, 122, "26")
    for x in (x0, x1, P.WP_X[1], P.TBLK_X[0]): ax.plot([x, x], [P.ZROD + 5, 133], color="#1e2228", lw=0.6, ls=":", zorder=1)
    dim(ax, x0, 0, -22, "72"); dim(ax, 0, x1, -22, "128 from the track centre to the room end")
    for x in (x0, x1): ax.plot([x, x], [-24, P.ZROD - 5], color="#1e2228", lw=0.6, ls=":", zorder=1)
    dim(ax, zb, P.ZROD, 156, "100 above the board\n(96 above the rail top;\ntrack height is est.)", vertical=True, fs=11.5)
    ax.plot([x1, 158], [P.ZROD, P.ZROD], color="#1e2228", lw=0.6, ls=":"); ax.plot([150, 158], [zb, zb], color="#1e2228", lw=0.6, ls=":")
    an = dict(fontsize=11, color="#1e2228", arrowprops=dict(arrowstyle="-", color="#1e2228", lw=0.8))
    ax.annotate("blind hole: 2 of plastic\nbehind the rod end", (x0, P.ZROD), (-126, 106), va="center", **an)
    ax.annotate("M3 x 8 lock screw,\n4 from the rod end", (S.LOCK_X[1], 115), (-126, 127), va="center", **an)
    ax.annotate("M3 x 8 lock screw,\n18 from the rod end", (S.LOCK_X[0], 115), (140, 122), va="center", **an)
    ax.annotate("rod end 6 inside\nthe back of the tower.\nThe rods go in from here", (x1, P.ZROD), (140, 80), va="center", fontsize=11, color="#c0044e", arrowprops=dict(arrowstyle="->", color="#c0044e", lw=1.4))
    ax.annotate("stop collar,\n8 wide, 16 outside.\nIts faces are 16\nand 24 from the\ntrack centre\n(set in step 11)", (22, P.ZROD - 8), (37, 52), va="center", ha="left", fontsize=10.5, color="#1e2228", arrowprops=dict(arrowstyle="-", color="#1e2228", lw=0.8))
    ax.text(-110, -36, "wall side", fontsize=12, color="#6a7383"); ax.text(150, -36, "room side", fontsize=12, color="#6a7383", ha="right")
    return grab(fig)


def plan_view():
    fig = plt.figure(figsize=(PW / 100, PH / 100), dpi=100); ax = fig.add_axes([0.01, 0.01, 0.98, 0.93]); ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-246, 266); ax.set_ylim(-150, 138)
    fig.text(0.012, 0.955, "Plan, seen from above, carriages at HOME", fontsize=15, color="#003ca0", weight="bold")
    for s in (-1, 1): ax.plot([s * 8.75, s * 8.75], [-134, 134], color=hexc("rail"), lw=2.2, zorder=1)
    ax.plot([0, 0], [-140, 136], color="#aa1e1e", lw=1.0, ls=(0, (8, 3, 2, 3)), zorder=1); ax.text(0, -147, "track centre", fontsize=10.5, color="#aa1e1e", va="bottom", ha="center")
    R(ax, -S.A.CAR_W / 2, S.A.CAR_W / 2, -S.A.CAR_L / 2, S.A.CAR_L / 2, "none", ec="#8a93a3", ls="--", z=1); R(ax, -S.A.CAN_R, S.A.CAN_R, -S.A.CAN_L / 2, S.A.CAN_L / 2, "none", ec="#8a93a3", ls="--", z=1)
    ax.text(0, 0, "can on\nthe car", fontsize=10, color="#6a7383", ha="center", va="center")
    # tower deck and blocks, wall posts
    R(ax, 66, 134, -98, 98, hexc("tower"), alpha=0.6, z=1); R(ax, 50, 66, -70, 70, hexc("tower"), alpha=0.6, z=1); ax.text(118, 50, "room tower\ndeck", fontsize=11, ha="center", va="center")
    for s in (-1, 1):
        ys = lambda a, b: sorted((s * a, s * b))
        R(ax, P.TBLK_X[0], P.TBLK_X[1], *ys(*P.TBLK_Y), hexc("tower")); R(ax, P.WP_X[0], P.WP_X[1], *ys(*P.WBLK_Y), hexc("land"))
        R(ax, P.WP_X[0], P.TBLK_X[0] + 20, *ys(*P.TIE_Y), hexc("stand"), z=6)
        R(ax, P.HW_X[0], P.HW_X[1], *ys(*P.HOUS_Y), hexc("wall"), alpha=0.6); R(ax, P.HR_X[0], P.HR_X[1], *ys(*P.HOUS_Y), hexc("room"), alpha=0.6)
        R(ax, P.ROD_X[0], P.ROD_X[1], s * P.ROD_Y - 4, s * P.ROD_Y + 4, hexc("rod"), z=4)
        for X in (P.HW_X, P.HR_X): R(ax, X[0], X[1], s * P.ROD_Y - 7.5, s * P.ROD_Y + 7.5, hexc("bush"), z=3)
        R(ax, P.COLLAR_X[0], P.COLLAR_X[1], s * P.ROD_Y - 8, s * P.ROD_Y + 8, hexc("collar"), z=5)
        for x in S.LOCK_X: ax.add_patch(Circle((x, s * P.ROD_Y), 2.8, fc="#141416", ec="none", zorder=7))
        ax.add_patch(Circle((P.XP, s * P.YROLL), P.ROLL_R, fc=hexc("brg"), ec="#1e2228", lw=0.8, zorder=4))
        for sx in (-1, 1): ax.add_patch(Circle((sx * P.PIN_X, s * P.PIN_Y), P.PIN_R, fc=hexc("pin"), ec="#1e2228", lw=0.8, zorder=5))
    # carriage beams and racks (outline)
    R(ax, P.BEAMW_X[0], P.BEAMW_X[1], -P.BOSS_Y[1], P.BOSS_Y[1], hexc("wall"), alpha=0.45); R(ax, P.BEAMW_X[1], P.XP + 8, -P.RACK_Y[1], -P.RACK_Y[0], hexc("wall"), alpha=0.45)
    R(ax, P.BEAMR_X[0], P.BEAMR_X[1], -P.BOSS_Y[1], P.BOSS_Y[1], hexc("room"), alpha=0.45); R(ax, P.BEAMR_X[1], P.XP + P.TMAX + 9, P.RACK_Y[0], P.RACK_Y[1], hexc("room"), alpha=0.45)
    ax.add_patch(Circle((P.XP, 0), 10.5, fc=hexc("pinion"), ec="#1e2228", lw=0.8, zorder=5))
    ax.text(-46, 30, "wall\ncarriage", fontsize=10.5, ha="center", va="center", rotation=90); ax.text(46, -34, "room\ncarriage", fontsize=10.5, ha="center", va="center", rotation=90)
    dim(ax, -P.ROD_Y, P.ROD_Y, 150, "196 between the rod centres\n(98 each side of the station centre)", vertical=True, fs=12)
    for s in (-1, 1): ax.plot([P.ROD_X[1], 154], [s * P.ROD_Y, s * P.ROD_Y], color="#1e2228", lw=0.6, ls=":")
    an = dict(fontsize=11, color="#1e2228", arrowprops=dict(arrowstyle="-", color="#1e2228", lw=0.8))
    ax.annotate("rod 8 x 200, at each end of the station", (-20, P.ROD_Y), (-240, 128), va="center", **an); ax.annotate("rod 8 x 200", (-20, -P.ROD_Y), (-240, -124), va="center", **an)
    ax.annotate("wall post with\nthe blind hole", (P.WP_X[0], 101), (-240, 100), va="center", **an); ax.annotate("tie bar outside\nthe blocks", (-66, -110.3), (-240, -100), va="center", **an)
    ax.annotate("bushing in the\nwall carriage", (-50, -P.ROD_Y + 7), (-240, -66), va="center", **an); ax.annotate("stop collar", (20, P.ROD_Y - 8), (-240, 66), va="center", **an)
    ax.annotate("pinion on the\nmotor shaft", (P.XP, 0), (160, 40), va="center", **an); ax.annotate("625ZZ bearing\nbehind each rack", (P.XP + 6, -P.YROLL), (160, -38), va="center", **an)
    ax.annotate("pin 8 x 90, 4", (P.PIN_X, -P.PIN_Y), (160, -72), va="center", **an); ax.annotate("rods go in from\nthe back of the tower", (134, -P.ROD_Y), (160, -122), va="center", fontsize=11, color="#c0044e", arrowprops=dict(arrowstyle="->", color="#c0044e", lw=1.4))
    ax.annotate("M3 x 8 lock screws,\nfrom above", (S.LOCK_X[0], P.ROD_Y), (160, 122), va="center", **an)
    ax.text(-240, -147, "wall side", fontsize=12, color="#6a7383"); ax.text(262, -147, "room side", fontsize=12, color="#6a7383", ha="right")
    return grab(fig)


ROD_FACTS = [
    "Two rods, each 8 dia x 200 long, hardened and ground linear shaft. They are cut from the two 400 lengths on the buy list: one 400 gives one 200 rod and two 90 pins, with about 20 left for the cuts.",
    "Each rod runs across the track, 96 above the rail top (100 above the board, track height est.), one at each end of the station, 196 apart centre to centre.",
    "Wall end: 10 deep in a blind hole in the wall post. Room end: 26 deep in the rod block on the tower deck, with the rod end 6 inside the back face of the tower. Nothing sticks out.",
    "Between the two supports the rod is bare for 164. On it, from the room side: the room carriage bushing, the stop collar, the wall carriage bushing.",
    "Held by one M3 x 8 screw from above at each end, pressing on the rod (4 screws). A tie bar outside the blocks on each side joins the wall post to the tower.",
    "The rods go in last, from the back of the tower, with both carriages already in place. They come out the same way. Each of the four LM8LUU bushings is pressed into a carriage before that.",
    "Each 8 mm collar is put on while the rod is pushed through, between the two carriages. A collar that is left off means the rod comes out again.",
]


def wrap_lines(dr, text, f, maxw):
    out, line = [], ""
    for w_ in text.split():
        if dr.textlength((line + " " + w_).strip(), font=f) > maxw: out.append(line); line = w_
        else: line = (line + " " + w_).strip()
    if line: out.append(line)
    return out


def facts_panel():
    im = Image.new("RGB", (PW, PH), (246, 247, 249)); dr = ImageDraw.Draw(im)
    dr.text((24, 16), "Where the two steel rods go, and what holds them", font=font(30, True), fill=BLUE); y = 66; f = font(22)
    for k, t in enumerate(ROD_FACTS, 1):
        dr.ellipse((22, y + 1, 52, y + 31), fill=S.RGB("rod")); dr.text((37 - dr.textlength(str(k), font=font(20, True)) / 2, y + 4), str(k), font=font(20, True), fill=(255, 255, 255))
        for ln in wrap_lines(dr, t, f, PW - 96): dr.text((66, y + 2), ln, font=f, fill=INK); y += 27
        y += 9
    y += 8; dr.line((22, y, PW - 22, y), fill=GREY, width=2); y += 12
    dr.text((24, y), "Screws and small parts for the whole unit (step)", font=font(25, True), fill=BLUE); y += 38
    rows = ["16 x wood screw 3.5 x 16 (2, 5)", "16 x M3 heat-set insert (1)", "16 x M3 x 6 set screw, cup point (10)", "4 x M3 x 10 set screw, flat point (12)",
            "8 x M3 x 8: rod locks 4, tie bars 4 (7, 8)", "5 x M3 x 8 machine: motor 4, pinion collar 1 (5, 9)", "2 x M5 x 25 with washer (5)", "4 to 12 x M2 x 10: two per switch (3)"]
    for k, t in enumerate(rows): dr.text((40 + (k // 4) * 620, y + (k % 4) * 29), t, font=font(21), fill=INK)
    return im


def sheet():
    M_, GAP, TXT = 30, 30, 196
    Wd = 2 * PW + 3 * M_; top = 150; rods_h = 2 * PH + GAP + 60
    steps_y = top + rods_h + 70; Ht = steps_y + 6 * (MG.MH + TXT + GAP) + 20
    im = Image.new("RGB", (Wd, Ht), (255, 255, 255)); dr = ImageDraw.Draw(im)
    dr.text((M_, 18), "Glacier Station unloader: assembly steps", font=font(56, True), fill=BLUE)
    dr.text((M_, 88), "NOTE: " + MG.NOTE1 + " " + MG.NOTE2, font=font(22, True), fill=REDT)
    dr.text((M_, 116), "Printed parts: the bench set, 3 plates, 13 pieces. Sizes in mm, read from the layout P3 model. Model only: nothing printed or built yet. (est.) marks an estimate. Animation: bdt1_assembly.gif. Text: ASSEMBLY.md.", font=font(22), fill=INK)
    y = top; dr.rounded_rectangle((M_ - 10, y - 6, Wd - M_ + 10, y + rods_h - 20), 14, outline=S.RGB("rod"), width=5)
    dr.text((M_ + 6, y + 2), "THE TWO STEEL RODS", font=font(34, True), fill=S.RGB("rod")); y += 50
    cells = [rods_3d(), side_view(), plan_view(), facts_panel()]
    for k, c in enumerate(cells):
        x = M_ + 5 + (k % 2) * (PW + GAP - 10); yy = y + (k // 2) * (PH + GAP - 10); im.paste(c.resize((PW - 5, int(PH * (PW - 5) / PW)), Image.LANCZOS), (x, yy)); dr.rectangle((x, yy, x + PW - 5, yy + int(PH * (PW - 5) / PW)), outline=GREY, width=2)
    dr.text((M_, steps_y - 52), "THE TWELVE STEPS, in the order they must be done", font=font(34, True), fill=BLUE)
    for k, St in enumerate(S.STEPS):
        i = MG.LABEL["hold%d" % St["n"]]; fr = Image.open(MG.FR_DIR + "/f%04d.png" % i).convert("RGB").crop((MG.MX, MG.MY, MG.MX + MG.MW, MG.MY + MG.MH))
        x = M_ + (k % 2) * (PW + GAP); yy = steps_y + (k // 2) * (MG.MH + TXT + GAP)
        im.paste(fr, (x + (PW - MG.MW) // 2, yy)); dr.rectangle((x + (PW - MG.MW) // 2, yy, x + (PW - MG.MW) // 2 + MG.MW - 1, yy + MG.MH - 1), outline=GREY, width=2)
        ty = yy + MG.MH + 8; dr.rounded_rectangle((x + 5, ty, x + 79, ty + 74), 10, fill=BLUE); n = str(St["n"]); fn = font(50, True); dr.text((x + 42 - dr.textlength(n, font=fn) / 2, ty + 8), n, font=fn, fill=(255, 255, 255))
        dr.text((x + 92, ty - 2), St["title"], font=font(30, True), fill=BLUE); f = font(21); y2 = ty + 36
        for ln in wrap_lines(dr, St["text"], f, PW - 92 - 372): dr.text((x + 92, y2), ln, font=f, fill=INK); y2 += 26
        hx = x + PW - 360; dr.rounded_rectangle((hx, ty, x + PW - 6, ty + TXT - 22), 8, fill=(246, 247, 249), outline=GREY, width=1)
        dr.text((hx + 10, ty + 6), "Hardware", font=font(20, True), fill=BLUE); y3 = ty + 33
        for ln in St["hw"].split("\n"):
            for l2 in wrap_lines(dr, ln, font(19), 340): dr.text((hx + 10, y3), l2, font=font(19), fill=INK); y3 += 23
    im.save(HERE + "/assembly_steps.png"); print("assembly_steps.png", im.size, round(os.path.getsize(HERE + "/assembly_steps.png") / 1e6, 2), "MB")
    for nm, c in zip(("rods_3d", "rods_side", "rods_plan", "rods_facts"), cells): c.save(MG.FR_DIR + "/_%s.png" % nm)


if __name__ == "__main__":
    sheet()
