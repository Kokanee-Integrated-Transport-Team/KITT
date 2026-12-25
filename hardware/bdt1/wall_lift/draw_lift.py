"""Draws the three sheets for the wall basket lift. Run: py draw_lift.py
All views are to scale from the boxes in lift_design.py. Scale is written under each view."""
import os
import shutil
import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon
import lift_design as L

HERE = os.path.dirname(os.path.abspath(__file__))
DL = os.path.expanduser("~/Downloads")  # second copy of each picture
COL = dict(rail="#b9bec7", bracket="#7f8fa6", screw="#555555", print="#f2a154", pad="#222222", switch="#2a9d8f",
           motor="#3d3d3d", coupler="#cfd6de", guard="#a8d5f2", plate="#5b606b", wheel="#efe6cf", bolt="#9aa0a6",
           spacer="#d8b84a", nut="#e76f51", basket="#6d9dc5", foam="#f3e37c", can="#dedede")
IDX = dict(x=3, y=4, z=5)
NOTE = "NOT VERIFIED: design calculation only. Nothing built or tested. Dimensions in mm. (est.) = estimate."


def view(fig, left, bottom, hlim, vlim, mm_per_in, title=None):
    w = (hlim[1] - hlim[0]) / mm_per_in
    h = (vlim[1] - vlim[0]) / mm_per_in
    W, H = fig.get_size_inches()
    ax = fig.add_axes([left / W, bottom / H, w / W, h / H])
    ax.set_xlim(hlim); ax.set_ylim(vlim); ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_color("#999999"); s.set_linewidth(0.6)
    if title:
        fig.text(left / W, (bottom + h + 0.08) / H, title, fontsize=11, fontweight="bold", va="bottom")
    fig.text(left / W, (bottom - 0.2) / H, "Scale: 1 inch on the sheet = %g mm" % mm_per_in, fontsize=7.5, color="#555555", va="top")
    return ax


def draw(ax, B, plane, cut=None, only=None, skip=(), alpha=1.0, lw=0.5, ghost=False, shift=None):
    h, v = IDX[plane[0]], IDX[plane[1]]
    d = ({3, 4, 5} - {h, v}).pop()
    items = [b for b in B if (only is None or any(b[0].startswith(o) for o in only)) and not any(b[0].startswith(s) for s in skip)]
    if cut is not None:
        items = [b for b in items if b[d][0] - 0.01 <= cut <= b[d][1] + 0.01]
    items.sort(key=lambda b: b[d][1], reverse=(plane == "xz"))
    for b in items:
        name, kind = b[0], b[2]
        dh = dv = 0.0
        if shift:
            dh, dv = shift(b)
        fc = COL[kind]
        a = alpha * (0.35 if kind in ("guard", "can") else 1.0)
        ec = "#222222"
        kw = dict(facecolor="none" if ghost else fc, edgecolor="#777777" if ghost else ec, linewidth=lw, alpha=a,
                  linestyle="--" if ghost else "-")
        h0, h1, v0, v1 = b[h][0] + dh, b[h][1] + dh, b[v][0] + dv, b[v][1] + dv
        round_ = (kind == "wheel" and plane == "yz") or (kind == "can" and plane == "xz") or \
                 (kind in ("bolt", "spacer") and plane == "yz")
        if round_:
            ax.add_patch(Circle(((h0 + h1) / 2, (v0 + v1) / 2), (h1 - h0) / 2, **kw))
        else:
            ax.add_patch(Rectangle((h0, v0), h1 - h0, v1 - v0, **kw))


def balloon(ax, n, target, pos, fs=8.5):
    ax.annotate("", xy=target, xytext=pos, arrowprops=dict(arrowstyle="-", lw=0.7, color="#111111"), annotation_clip=False)
    ax.plot([target[0]], [target[1]], "o", ms=2.5, color="#111111", clip_on=False)
    ax.text(pos[0], pos[1], str(n), fontsize=fs, ha="center", va="center", clip_on=False,
            bbox=dict(boxstyle="circle,pad=0.25", fc="white", ec="#111111", lw=0.8))


def dim_v(ax, hpos, v0, v1, text, side=1, fs=8):
    ax.annotate("", xy=(hpos, v0), xytext=(hpos, v1), arrowprops=dict(arrowstyle="<->", lw=0.7, color="#aa0000"), annotation_clip=False)
    ax.text(hpos + side * 4, (v0 + v1) / 2, text, fontsize=fs, color="#aa0000", rotation=90, ha="left" if side > 0 else "right", va="center", clip_on=False)


def dim_h(ax, vpos, h0, h1, text, fs=8, up=1, off=None):
    ax.annotate("", xy=(h0, vpos), xytext=(h1, vpos), arrowprops=dict(arrowstyle="<->", lw=0.7, color="#aa0000"), annotation_clip=False)
    o = off if off is not None else 1.2
    ax.text((h0 + h1) / 2, vpos + up * o, text, fontsize=fs, color="#aa0000", ha="center", va="bottom" if up > 0 else "top", clip_on=False, bbox=dict(fc="white", ec="none", pad=1.5))


def legend(fig, left, top, rows, width=52, fs=9, lh=0.19, title=None):
    W, H = fig.get_size_inches()
    y = top
    if title:
        fig.text(left / W, y / H, title, fontsize=fs + 2, fontweight="bold", va="top")
        y -= lh * 1.6
    for n, t in rows:
        lines = textwrap.wrap(t, width)
        if n is not None:
            fig.text(left / W, y / H, str(n), fontsize=fs, va="top", ha="center",
                     bbox=dict(boxstyle="circle,pad=0.2", fc="white", ec="#111111", lw=0.7))
        fig.text((left + 0.28) / W, y / H, "\n".join(lines), fontsize=fs, va="top", linespacing=1.25)
        y -= lh * len(lines) + 0.09
    return y


def wall_side(ax, z0, z1, h="x"):
    """wall build-up in a side view (horizontal axis = x)"""
    ax.add_patch(Rectangle((-12.7, z0), 12.7, z1 - z0, fc="#e8e4da", ec="#555555", lw=0.5))
    ax.add_patch(Rectangle((-104.8, z0), 92.1, z1 - z0, fc="#f7f7f7", ec="#555555", lw=0.5, hatch="..."))
    ax.add_patch(Rectangle((-117.5, z0), 12.7, z1 - z0, fc="#e8e4da", ec="#555555", lw=0.5))


def rail_slots_plan(ax):
    """slots of the C-beam section in a plan view (horizontal y, vertical x). Slot layout not verified."""
    s = L.SLOT_W
    for y in (-30, -10, 10, 30):
        ax.add_patch(Rectangle((y - s / 2, 0), s, s, fc="white", ec="#444444", lw=0.4))
    for y in (-10, 10):
        ax.add_patch(Rectangle((y - s / 2, 20 - s), s, s, fc="white", ec="#444444", lw=0.4))
    for sg in (-1, 1):
        ax.add_patch(Rectangle((sg * 30 - s / 2, 40 - s), s, s, fc="white", ec="#444444", lw=0.4))
        for x in (10, 30):
            y0 = sg * 40 - (s if sg > 0 else 0)
            ax.add_patch(Rectangle((y0, x - s / 2), s, s, fc="white", ec="#444444", lw=0.4))
        y0 = sg * 20 - (0 if sg > 0 else s)
        ax.add_patch(Rectangle((y0, 30 - s / 2), s, s, fc="white", ec="#444444", lw=0.4))


N = dict(rail=1, screw=2, plate=3, wheel=4, ecc=5, nut=6, cradle=7, hanger=8, basket=9, can=10, topblock=11, sw=12, pad=13,
         botblock=14, coupler=15, motor=16, bracket=17, foam=18, guard=19, axle=20, nyloc=21, spacer=22, brg=23, collar=24, toggle=25)
LEG = [
    (1, "C-beam rail 40 x 80 x 1500, on the wall face, open side to the room"),
    (2, "T8 lead screw, lead 8, 1500 long, in the centre of the pocket"),
    (3, "XLarge gantry plate 125 x 125 x 6 (bought)"),
    (4, "Solid V wheel, 4 off, in the outer slot of each rail side"),
    (5, "Eccentric spacer on the +y pair of wheels (adjusts the grip)"),
    (6, "Anti-backlash nut block 34 x 33 x 12 (bought)"),
    (7, "Nut cradle (printed): holds the nut with about 1 of float"),
    (8, "Hanger plate (printed), bolted to the gantry plate"),
    (9, "Basket (printed), hooks over the hanger plate, lifts off"),
    (10, "Can, 66.2 diameter x 123"),
    (11, "Top end block (printed): bearing, collar, stop, switch"),
    (12, "Lever microswitch, pressed by the plate edge"),
    (13, "Rubber stop pad, 2 thick"),
    (14, "Bottom end block (printed) with motor mount"),
    (15, "Flexible coupler 5 to 8"),
    (16, "NEMA 17 motor, shaft up"),
    (17, "Wall bracket, 8 off, in the rear slot of each rail side"),
    (18, "Foam pad, 4 thick"),
    (19, "Guard front panel (concept, not designed here)"),
    (20, "M5 x 30 screw, head behind the wheel"),
    (21, "M5 nyloc nut at the plate front"),
    (22, "Plain spacer 6 on the -y pair of wheels"),
    (23, "Bearing F688ZZ, 8 x 16 x 5"),
    (24, "Lock collar on the outside of each bearing"),
    (25, "Toggle bolt through the gypsum board"),
]


# ======================================================================= sheet 1
def sheet_assembly():
    fig = plt.figure(figsize=(30, 18), dpi=130)
    W, H = fig.get_size_inches()
    fig.text(0.5 / W, 17.55 / H, "Wall basket lift: assembly", fontsize=20, fontweight="bold", va="center")
    fig.text(0.5 / W, 17.15 / H, NOTE, fontsize=10, color="#aa0000", va="center")
    Bt, Bb = L.boxes(L.ZC_TOP), L.boxes(L.ZC_BOT)
    cart = lambda B: [b for b in B if b[1] == "cart"]
    fixed = [b for b in Bt if b[1] == "fixed"]

    # ---- A front view, full height
    s = 175.0
    ax = view(fig, 3.0, 0.9, (-200, 200), (-60, 2640), s, "A  Front view, floor to top")
    ax.axhline(0, color="#333333", lw=1.2)
    ax.add_patch(Rectangle((-200, -60), 400, 60, fc="#dddddd", ec="none"))
    draw(ax, fixed, "yz", skip=("guard",), lw=0.3)
    ax.add_patch(Rectangle((-94, 870), 188, 1506, fc="none", ec="#3a86c8", lw=0.8, ls="-"))
    ax.add_patch(Rectangle((-76, 1035), 152, 190, fc="none", ec="#3a86c8", lw=1.0, ls="--"))
    draw(ax, cart(Bt), "yz", lw=0.3)
    draw(ax, cart(Bb), "yz", lw=0.3, alpha=0.55)
    ax.plot([-200, 200], [2400, 2400], color="#aa0000", lw=0.8, ls=":")
    marks = [(0, 0, "Floor  0"), (L.Z_MOTOR_BOT, 860, "Motor bottom  %.0f" % L.Z_MOTOR_BOT), (L.ZB, 975, "Rail bottom  %.0f" % L.ZB),
             (1060, 1075, "Basket floor at pick-up  1060 (est.)"), (1225, 1230, "Top of opening  1225 (concept)"),
             (2400, 2385, "Track rail top  2400"), (L.ZT, 2465, "Rail top  %.0f" % L.ZT), (L.ZT + 10, 2545, "Top of lift  %.0f" % (L.ZT + 10))]
    for z, zt, t in marks:
        ax.annotate(t, xy=(-200, z), xytext=(-225, zt), fontsize=9, ha="right", va="center", annotation_clip=False,
                    arrowprops=dict(arrowstyle="-", lw=0.6, color="#333333"))
    dim_v(ax, 215, L.ZC_BOT, L.ZC_TOP, "Travel 1350", fs=9)
    ax.text(140, 1700, "guard outline (concept)", fontsize=8, color="#3a86c8", ha="center", va="center", rotation=90)
    ax.text(140, 1130, "pick-up opening 152 x 190", fontsize=8, color="#3a86c8", ha="center", va="center", rotation=90)

    # ---- B side view, full height
    ax = view(fig, 6.9, 0.9, (-130, 270), (-60, 2640), s, "B  Side view")
    ax.add_patch(Rectangle((-130, -60), 400, 60, fc="#dddddd", ec="none"))
    ax.axhline(0, color="#333333", lw=1.2)
    wall_side(ax, 0, 2640)
    draw(ax, fixed, "xz", lw=0.3)
    draw(ax, cart(Bt), "xz", lw=0.3)
    draw(ax, cart(Bb), "xz", lw=0.3, alpha=0.55)
    ax.plot([L.XT_NEW - 8, L.XT_NEW + 8], [2400, 2400], color="#aa0000", lw=2)
    ax.plot([L.XT_NEW, L.XT_NEW], [2330, 2400], color="#aa0000", lw=0.6, ls=":")
    ax.text(L.XT_NEW, 2318, "track centre\n%.0f from wall\n(est.)" % L.XT_NEW, fontsize=7.5, color="#aa0000", ha="center", va="top")
    ax.text(-58, 1700, "steel stud wall", fontsize=8, rotation=90, ha="center", va="center", bbox=dict(fc="white", ec="none", pad=1.5))
    ax.text(88, 1700, "basket at the top (solid)\nand at pick-up (pale)", fontsize=7.5, ha="center", va="center", rotation=90, color="#333333")

    # ---- enlarged views
    e = 34.0
    c0, c1 = 11.6, 18.3

    def side_marks(ax, zlo, zhi):
        wall_side(ax, zlo, zhi)

    # C top front
    ax = view(fig, c0, 10.4, (-105, 105), (2305, 2500), e, "C  Top end, front view, basket at the top")
    draw(ax, Bt, "yz", skip=("guard", "can"))
    balloon(ax, 1, (-33, 2320), (-90, 2312)); balloon(ax, 3, (-58, 2385), (-92, 2395))
    balloon(ax, 21, (-50.3, 2352.5), (-92, 2345)); balloon(ax, 18, (-30, 2440), (-92, 2470)); balloon(ax, 9, (60, 2440), (95, 2452)); balloon(ax, 8, (30, 2400), (95, 2392))
    balloon(ax, 11, (-20, 2475.5), (-55, 2492)); balloon(ax, 12, (30, 2478), (60, 2492)); balloon(ax, 17, (50, 2323), (92, 2318))
    # D top side
    ax = view(fig, c1, 10.4, (-40, 160), (2305, 2500), e, "D  Top end, side view, basket at the top")
    side_marks(ax, 2305, 2500)
    draw(ax, Bt, "xz")
    balloon(ax, 1, (10, 2380), (-25, 2372)); balloon(ax, 3, (44, 2343), (70, 2322)); balloon(ax, 9, (120, 2412), (140, 2385))
    balloon(ax, 10, (95, 2460), (130, 2490)); balloon(ax, 11, (25, 2476), (25, 2493)); balloon(ax, 19, (146, 2330), (128, 2318))
    balloon(ax, 4, (30, 2452), (-25, 2440))
    dim_h(ax, 2311, 0, L.BK_X0, "%.1f" % L.BK_X0, fs=8)
    # E bottom front
    ax = view(fig, c0, 1.3, (-105, 105), (870, 1125), e, "E  Bottom end, front view, basket at pick-up")
    draw(ax, Bb, "yz", skip=("guard", "can"))
    balloon(ax, 16, (0, 900), (-50, 892)); balloon(ax, 15, (0, 952), (-60, 940)); balloon(ax, 14, (-30, 970), (-92, 965))
    balloon(ax, 12, (30, 980), (92, 965)); balloon(ax, 13, (-30, 983), (-92, 992)); balloon(ax, 3, (-58, 1030), (-93, 1040))
    balloon(ax, 9, (65, 1085), (95, 1110)); balloon(ax, 21, (50.3, 1002.5), (93, 1000))
    # F bottom side
    ax = view(fig, c1, 1.3, (-40, 160), (870, 1125), e, "F  Bottom end, side view, basket at pick-up")
    side_marks(ax, 870, 1125)
    draw(ax, Bb, "xz")
    balloon(ax, 16, (30, 900), (80, 892)); balloon(ax, 15, (30, 955), (80, 940)); balloon(ax, 14, (45, 970), (80, 975))
    balloon(ax, 1, (10, 1035), (-25, 1040)); balloon(ax, 10, (95, 1110), (130, 1118)); balloon(ax, 19, (146, 1000), (128, 985))
    balloon(ax, 9, (100, 1040), (125, 1020))
    dim_h(ax, 876, 0, L.X_AXIS - L.MOTOR_SQ / 2, "8.9", fs=8, up=1)

    # ---- G exploded cart, plan view
    def sh(b):
        k, nme = b[2], b[0]
        if nme.startswith("wheel bolt"): return (0, 22)
        if k == "wheel": return (0, 30)
        if k == "spacer": return (0, 42)
        if nme.startswith("nut block"): return (0, 30)
        if nme.startswith("nut cradle"): return (0, 50)
        if k == "plate": return (0, 64)
        if nme.startswith("wheel nut"): return (0, 76)
        if nme.startswith("hanger"): return (0, 92)
        return (0, 108)
    ax = view(fig, 24.4, 9.9, (-110, 80), (-8, 252), e, "G  Cart pulled apart, seen from above")
    ax.add_patch(Rectangle((-110, -8), 190, 8, fc="#e8e4da", ec="#555555", lw=0.5))
    draw(ax, [b for b in Bt if b[2] == "rail"], "yx")
    rail_slots_plan(ax)
    ax.add_patch(Circle((0, 30), 4, fc=COL["screw"], ec="#222222", lw=0.5))
    draw(ax, cart(Bt), "yx", skip=("can", "basket rib", "basket end", "basket entry"), shift=sh)
    bx = -98
    for n, tgt, vy in [(1, (-30, 12), 12), (2, (0, 30), 34), (20, (-50.3, 46), 47), (4, (-58, 60), 60), (6, (-10, 62), 73),
                       (22, (-50.3, 80), 86), (7, (-12, 84), 99), (3, (-55, 108), 112), (21, (-50.3, 127), 127),
                       (8, (-30, 143), 143), (9, (-60, 165), 165), (18, (-40, 168), 180)]:
        balloon(ax, n, tgt, (bx, vy))
    balloon(ax, 5, (50.3, 80), (72, 92))
    ax.text(-15, 226, "basket floor continues", fontsize=7.5, ha="center", color="#333333")
    ax.text(72, 2, "wall", fontsize=8, ha="right", va="bottom")

    legend(fig, 24.3, 9.0, LEG[:22], width=62, fs=9.5, lh=0.2, title="Key to the numbers")
    fig.savefig(os.path.join(HERE, "wall_lift_assembly.png"))
    plt.close(fig)


# ======================================================================= sheet 2
def sheet_details():
    fig = plt.figure(figsize=(30, 18), dpi=130)
    W, H = fig.get_size_inches()
    fig.text(0.5 / W, 17.55 / H, "Wall basket lift: details", fontsize=20, fontweight="bold", va="center")
    fig.text(0.5 / W, 17.15 / H, NOTE, fontsize=10, color="#aa0000", va="center")
    Bt = L.boxes(L.ZC_TOP)
    zc = L.ZC_TOP

    # ---- 1 plan section through the cart at the upper wheels
    s = 19.0
    ax = view(fig, 1.4, 5.3, (-95, 95), (-125, 80), s, "1  Cart and wheels on the channel, seen from above (cut at the upper wheels)")
    ax.add_patch(Rectangle((-95, -12.7), 190, 12.7, fc="#e8e4da", ec="#555555", lw=0.5))
    ax.add_patch(Rectangle((-95, -104.8), 190, 92.1, fc="#f7f7f7", ec="#555555", lw=0.5, hatch="..."))
    ax.add_patch(Rectangle((-95, -117.5), 190, 12.7, fc="#e8e4da", ec="#555555", lw=0.5))
    draw(ax, [b for b in Bt if b[2] in ("rail", "bracket")][:5], "yx")
    rail_slots_plan(ax)
    sel = [b for b in Bt if b[1] == "cart" and (b[5][0] <= zc + 50 <= b[5][1] or b[0].startswith("nut"))]
    draw(ax, sel, "yx", skip=("wheel -1 -1", "wheel +1 -1", "can", "basket"))
    draw(ax, [b for b in Bt if b[0] in ("basket back wall", "foam pad")], "yx")
    # wheel V shape
    for sg in (-1, 1):
        y_in, y_out = sg * (L.WHEEL_Y - L.WHEEL_OD / 2), sg * (L.WHEEL_Y + L.WHEEL_OD / 2)
        ax.add_patch(Polygon([(y_in, 28), (y_in, 32), (y_in + sg * 3, 35.1), (y_out - sg * 3, 35.1), (y_out, 32), (y_out, 28),
                              (y_out - sg * 3, 24.9), (y_in + sg * 3, 24.9)], fc=COL["wheel"], ec="#222222", lw=0.6))
        ax.plot([sg * L.WHEEL_Y] * 2, [21, 58], color="#333333", lw=0.5, ls="-.")
        # toggle bolt and bracket screw
        ax.add_patch(Rectangle((sg * 50 - 2.4, -30), 4.8, 34, fc="#888888", ec="#222222", lw=0.4))
        ax.add_patch(Rectangle((sg * 50 - 14, -17.5), 28, 4, fc="#888888", ec="#222222", lw=0.4))
        ax.add_patch(Rectangle((sg * 50 - 5, 3), 10, 3, fc="#888888", ec="#222222", lw=0.4))
    ax.add_patch(Circle((0, 30), 4, fc=COL["screw"], ec="#222222", lw=0.5))
    ax.plot([-95, 95], [0, 0], color="#333333", lw=0.8)
    # can outline
    ax.add_patch(Rectangle((-61.5, L.X_CAN - L.CAN_R), 123, 20, fc=COL["can"], ec="#555555", lw=0.5, alpha=0.5))
    ax.text(0, L.X_CAN - L.CAN_R + 8, "can (cut off)", fontsize=8, ha="center")
    lx, rx = -86, 86
    balloon(ax, 25, (-50, -15.5), (lx, -40)); balloon(ax, 17, (-52, 12), (lx, 8)); balloon(ax, 1, (-30, 15), (lx, 22))
    balloon(ax, 20, (-50.3, 24), (lx, 34)); balloon(ax, 4, (-58, 30), (lx, 46)); balloon(ax, 22, (-50.3, 38), (lx, 58))
    balloon(ax, 21, (-50.3, 51), (lx, 70))
    balloon(ax, 2, (0, 30), (rx, -6)); balloon(ax, 6, (12, 27), (rx, 6)); balloon(ax, 7, (17, 39), (rx, 18)); balloon(ax, 5, (50.3, 38), (rx, 30))
    balloon(ax, 3, (58, 44), (rx, 42)); balloon(ax, 8, (30, 51), (rx, 54)); balloon(ax, 9, (62, 56.5), (rx, 66)); balloon(ax, 18, (40, 60), (rx, 76))
    dim_h(ax, -122, -40, 40, "rail 80", fs=8.5, up=-1, off=-0.3)
    dim_h(ax, -45, -L.WHEEL_Y, L.WHEEL_Y, "wheel centres 100.6 (not verified)", fs=8.5)
    ax.text(-93, -80, "steel stud 92 (3-5/8 in.), stud position not known", fontsize=8, va="center", bbox=dict(fc="white", ec="none", pad=1.5))
    ax.text(-93, -6.3, "gypsum board 12.7", fontsize=7.5, va="center")
    ax.text(-93, -111, "gypsum board 12.7", fontsize=7.5, va="center")
    for x, t in [(20, "20"), (30, "30 screw and wheel plane"), (L.PLATE_X0, "%.1f" % L.PLATE_X0), (L.PLATE_X1, "%.1f" % L.PLATE_X1), (L.BK_X0, "%.1f" % L.BK_X0)]:
        pass
    legend(fig, 1.4, 4.6, [
        (None, "Distances from the wall face: pocket floor 20, screw axis and wheel plane 30, rail front 40, plate 41.1 to 47.1, "
               "hanger layer to 55.1, basket back wall to 58.1, can centre 95.2."),
        (None, "Wheels run in the outer slot of each rail side. The wall brackets use the rear slot, 3.4 clear of the passing screw heads."),
        (None, "Grip: turn the two eccentric spacers until the cart rolls with no rattle and a wheel can just be turned by hand against the rail."),
        (None, "Nut float: the cradle is 1.1 clear of the nut toward the plate, 1.2 each side, 0.3 along the screw. The cradle is 0.8 clear of the pocket sides."),
    ], width=92, fs=9.5, lh=0.2)

    # ---- 2 nut cradle, side section and front
    s2 = 14.0
    ax = view(fig, 12.6, 11.3, (12, 66), (zc - 34, zc + 34), s2, "2  Nut and cradle, side (cut on the screw)")
    draw(ax, Bt, "xz", cut=0.0, only=("rail back", "screw", "gantry plate", "nut block", "nut cradle base", "hanger plate"))
    for sz in (-1, 1):
        ax.add_patch(Rectangle((34, zc + sz * (L.CRADLE_HZ - 2) - 2), 3.1, 4, fc=COL["print"], ec="#222222", lw=0.5))
    balloon(ax, 1, (18.5, zc + 20), (15, zc + 29)); balloon(ax, 2, (30, zc - 27), (16, zc - 29))
    balloon(ax, 6, (32, zc + 6), (61, zc + 26)); balloon(ax, 3, (44, zc + 14), (61, zc + 10))
    balloon(ax, 8, (51, zc - 10), (61, zc - 8)); balloon(ax, 7, (39, zc - 14), (61, zc - 26))
    ax = view(fig, 17.2, 11.3, (-45, 45), (zc - 34, zc + 34), s2, "3  Nut and cradle, front, plate removed (cradle 38.4 wide in the 40 pocket)")
    draw(ax, Bt, "yz", only=("rail", "nut cradle"))
    ax.add_patch(Rectangle((-4, zc - 34), 8, 68, fc=COL["screw"], ec="#222222", lw=0.5))
    draw(ax, Bt, "yz", only=("nut block",), alpha=0.85)
    for sg in (-1, 1):
        ax.add_patch(Circle((sg * 10, zc), 2.6, fc="white", ec="#222222", lw=0.5))
    balloon(ax, 6, (12, zc + 8), (38, zc + 27)); balloon(ax, 7, (-13, zc + 19), (-38, zc + 27)); balloon(ax, 1, (-30, zc - 18), (-38, zc - 27))
    balloon(ax, 2, (0, zc - 28), (38, zc - 27))

    # ---- 4 motor end side section
    s4 = 20.0
    ax = view(fig, 12.6, 0.9, (-25, 75), (870, 1030), s4, "4  Motor end, side (cut on the screw), cart on the bottom stop")
    Bh = L.boxes(L.STOP_BOT + L.PLATE / 2)
    ax.add_patch(Rectangle((-25, 870), 25, 160, fc="#e8e4da", ec="#555555", lw=0.5))
    draw(ax, Bh, "xz", cut=0.0, skip=("guard", "can", "basket", "foam", "motor cage"))
    draw(ax, Bh, "xz", only=("motor cage wall +1",), alpha=0.35)
    zb = L.ZB + L.BRG_IN
    ax.add_patch(Rectangle((22, zb - 2.5), 16, 5, fc="#dfe6ee", ec="#222222", lw=0.6))
    ax.add_patch(Rectangle((23, zb - 3.5 - 7), 14, 7, fc="#8d99ae", ec="#222222", lw=0.6))
    ax.add_patch(Rectangle((27.5, L.Z_MOTOR_FACE), 5, L.MOTOR_SHAFT, fc="#bbbbbb", ec="#222222", lw=0.5))
    ax.add_patch(Rectangle((19, L.Z_MOTOR_FACE), 22, 2, fc="#777777", ec="#222222", lw=0.4))
    rx = 68
    balloon(ax, 16, (40, 900), (rx, 890)); balloon(ax, 15, (38, 950), (rx, 935)); balloon(ax, 14, (47, 970.5), (rx, 955))
    balloon(ax, 13, (45, 983), (rx, 975)); balloon(ax, 24, (36, zb - 7), (rx, 993)); balloon(ax, 23, (37, zb), (rx, 1008))
    balloon(ax, 3, (44, 1015), (rx, 1022)); balloon(ax, 1, (10, 1020), (-15, 1022)); balloon(ax, 2, (30, 1026), (-15, 1006))
    dim_v(ax, -8, L.Z_MOTOR_BOT, L.ZB, "rail end to motor bottom %.1f" % (L.ZB - L.Z_MOTOR_BOT), side=-1, fs=8)

    # ---- 5 free end side section
    ax = view(fig, 18.4, 6.1, (-25, 75), (2415, 2492), s4, "5  Top end, side (cut on the screw), cart on the top stop")
    Bh = L.boxes(L.STOP_TOP - L.PLATE / 2)
    ax.add_patch(Rectangle((-25, 2415), 25, 77, fc="#e8e4da", ec="#555555", lw=0.5))
    draw(ax, Bh, "xz", cut=0.0, skip=("guard", "can", "basket", "foam"))
    zt = L.ZT - L.BRG_IN
    ax.add_patch(Rectangle((22, zt - 2.5), 16, 5, fc="#dfe6ee", ec="#222222", lw=0.6))
    ax.add_patch(Rectangle((23, zt + 3.5), 14, 7, fc="#8d99ae", ec="#222222", lw=0.6))
    ax.add_patch(Rectangle((24, zt + 12), 12, 20, fc="white", ec="#222222", lw=0.4, ls=":"))
    balloon(ax, 11, (45, 2475.5), (rx, 2486)); balloon(ax, 13, (45, 2472), (rx, 2474)); balloon(ax, 24, (36, zt + 7), (rx, 2452))
    balloon(ax, 23, (37, zt), (rx, 2440)); balloon(ax, 3, (44, 2428), (rx, 2428)); balloon(ax, 1, (10, 2420), (-15, 2420)); balloon(ax, 2, (30, 2433), (-15, 2440))
    ax.text(25, 2463, "window", fontsize=7, ha="left", va="center")

    # ---- 6, 7 switch and stop front views
    ax = view(fig, 18.4, 0.7, (-70, 70), (960, 1000), s4, "6  Bottom stop and switch, front, cart 6 above the stop (working position)")
    Bw = L.boxes(L.ZC_BOT)
    draw(ax, Bw, "yz", only=("rail", "bottom", "gantry plate"))
    ax.plot([22, 39], [L.STOP_BOT + 4, L.STOP_BOT - 0.5], color="#111111", lw=1.6)
    balloon(ax, 12, (36, L.STOP_BOT - 6), (62, 966)); balloon(ax, 13, (-20, L.STOP_BOT - 1), (-62, 966)); balloon(ax, 3, (-50, 993), (-64, 984)); balloon(ax, 14, (0, 978), (10, 964))
    dim_v(ax, -5, L.STOP_BOT, L.ZC_BOT - L.PLATE / 2, "6", fs=8)
    ax = view(fig, 18.4, 3.4, (-70, 70), (2452, 2492), s4, "7  Top stop and switch, front, cart 6 below the stop (working position)")
    draw(ax, L.boxes(L.ZC_TOP), "yz", only=("rail", "top", "gantry plate"))
    draw(ax, L.boxes(L.ZC_TOP), "yz", only=("top switch",), skip=("top switch cover",))
    ax.plot([22, 39], [L.STOP_TOP - 4, L.STOP_TOP + 0.5], color="#111111", lw=1.6)
    balloon(ax, 12, (36, L.STOP_TOP + 6), (62, 2487)); balloon(ax, 13, (-20, L.STOP_TOP + 1), (-40, 2487)); balloon(ax, 3, (-50, 2460), (-64, 2470))
    balloon(ax, 11, (0, 2475.5), (5, 2487))
    dim_v(ax, -5, L.ZC_TOP + L.PLATE / 2, L.STOP_TOP, "6", fs=8)

    n = L.numbers()
    legend(fig, 26.2, 16.6, [(k, t) for k, t in LEG if k in (1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 20, 21, 22, 23, 24, 25)],
           width=40, fs=9, lh=0.19, title="Key to the numbers")
    legend(fig, 26.2, 7.0, [
        (None, "Screw is hung. The top collar sits on the top bearing and takes the load. The bottom collar sits under the bottom bearing. "
               "A stall on either stop pulls the screw; it is never pushed."),
        (None, "Switch trips about 3 before the pad (est.). Working position is 3 before the trip. If a switch fails the plate meets the pad and the motor stalls: "
               "%.0f N at %.1f A, %.0f N at %.1f A (est.)." % (n["F_stall_run"], L.I_RUN, n["F_stall_home"], L.I_HOME)),
        (None, "End blocks are held in the pocket by two M5 screws and T-nuts each (not shown)."),
        (None, "The nut block is not screwed to the plate. It sits between the two lips of the cradle. The lips lift it; the side cheeks stop it turning. "
               "Cradle fixed with two M5 x 16 through the plate centre holes (hole pattern not verified; drill to suit)."),
    ], width=44, fs=9, lh=0.19, title="Notes")
    fig.savefig(os.path.join(HERE, "wall_lift_details.png"))
    plt.close(fig)


# ======================================================================= sheet 3
def sheet_parts():
    fig = plt.figure(figsize=(24, 17), dpi=130)
    W, H = fig.get_size_inches()
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
    ax.text(0.5, 16.5, "Wall basket lift: parts list", fontsize=20, fontweight="bold", va="center")
    ax.text(0.5, 16.1, NOTE + " Prices in CAD before tax and shipping, read 2026-12-20.", fontsize=10, color="#aa0000", va="center")
    cols = [("No.", 0.5, 4), ("Qty", 1.1, 4), ("Part", 1.7, 52), ("Size", 7.6, 20), ("Suggested source", 10.0, 22),
            ("Each", 12.6, 8), ("Line", 13.6, 8), ("Price basis", 14.7, 34)]
    basis = dict(page="price read on the seller page", range="page shows a price range; top of range used, not verified",
                 est="estimate, no page price", snip="read from a search result, not verified", hand="on hand", lot="in the hardware lot, item 21")
    y = 15.6
    for t, x, _ in cols:
        ax.text(x, y, t, fontsize=10.5, fontweight="bold", va="center")
    ax.plot([0.4, 19.2], [y - 0.17, y - 0.17], color="#111111", lw=1)
    y -= 0.4
    rh = 0.31
    for i, (no, q, part, size, src, p, st) in enumerate(L.PARTS):
        if i % 2 == 0:
            ax.add_patch(Rectangle((0.4, y - rh / 2), 18.8, rh, fc="#f3f3f3", ec="none"))
        vals = [str(no), str(q), part, size, src, "" if p is None else "%.2f" % p, "" if p is None else "%.2f" % (q * p), basis[st]]
        for (t, x, _), v in zip(cols, vals):
            ax.text(x, y, v, fontsize=9.5, va="center")
        y -= rh
    page, rng, est, tot = L.parts_total()
    ax.plot([0.4, 19.2], [y + rh / 2, y + rh / 2], color="#111111", lw=1)
    y -= 0.1
    ax.text(7.6, y, "Total, bought parts and filament", fontsize=11, fontweight="bold", va="center")
    ax.text(13.6, y, "%.2f" % tot, fontsize=11, fontweight="bold", va="center")
    ax.text(14.7, y, "page prices %.2f + range tops %.2f + estimates %.2f" % (page, rng, est), fontsize=9.5, va="center")
    y -= 0.65
    ax.text(0.5, y, "Printed parts (Bambu X1, bed 256 x 256)", fontsize=13, fontweight="bold", va="center")
    y -= 0.4
    for t, x in [("Part", 0.5), ("Material", 9.0), ("Outside size", 11.2), ("Mass (est.)", 13.6)]:
        ax.text(x, y, t, fontsize=10.5, fontweight="bold", va="center")
    ax.plot([0.4, 19.2], [y - 0.17, y - 0.17], color="#111111", lw=1)
    y -= 0.4
    for name, mat, size, mass in L.PRINTED:
        ax.text(0.5, y, name, fontsize=9.5, va="center"); ax.text(9.0, y, mat, fontsize=9.5, va="center")
        ax.text(11.2, y, "%g x %g x %g" % size, fontsize=9.5, va="center"); ax.text(13.6, y, "%d g" % mass, fontsize=9.5, va="center")
        y -= rh
    ax.text(11.2, y, "Total", fontsize=9.5, fontweight="bold", va="center")
    ax.text(13.6, y, "%d g" % sum(p[3] for p in L.PRINTED), fontsize=9.5, fontweight="bold", va="center")
    y -= 0.6
    notes = [
        "Sources: Spool3D is spool3d.ca (Canada). 3D Printing Canada is 3dprintingcanada.com. Links are in README.md.",
        "Item 1: Spool3D lists 500, 1000 and 1500 at 25.00 to 72.00 CAD. Ends are not stated as tapped; this design does not need tapped ends.",
        "Item 3: the listing was read from the category page (5.00 CAD). Whether the two 625 bearings are included was not confirmed. A wheel without bearings is listed at 3.00 CAD.",
        "Item 6: Spool3D lists lengths to 1500 at 8.00 to 33.00 CAD and does not guarantee straightness over 1000. Roll the screw on a flat surface on arrival.",
        "Item 9: no Canadian page price was found for F688ZZ. Item 12: KW11-3Z size was not confirmed from a data sheet.",
        "Item 10: 6.95 was read from a search result for the 3D Printing Canada page; the page itself refused the tool. Currency not confirmed.",
        "Item 11: the motor on hand is assumed to match the StepperOnline 17HS19-2004S1 drawing (48 long, 5 shaft, 24 shaft length).",
        "Item 22: toggle size and number to be confirmed on site. Read the load rating on the package.",
        "Not in the list: the guard, the sensors, wiring, the Rev H board and the 24 V supply.",
        "Alternative for items 6, 9 and the end blocks: two bought C-beam end mounts (Spool3D, 12.00 CAD each, 80 x 50 x 12, take F688ZZ) on tapped rail ends. "
        "That needs a screw about 1555 long (Ooznest UK lists 1557 at 25.03 GBP) and a printed NEMA 17 adapter, because the end mount is drilled for NEMA 23.",
    ]
    for t in notes:
        lines = textwrap.wrap(t, 175)
        ax.text(0.5, y, "\n".join(lines), fontsize=9.5, va="top", linespacing=1.3)
        y -= 0.24 * len(lines) + 0.1
    fig.savefig(os.path.join(HERE, "wall_lift_parts.png"))
    plt.close(fig)


if __name__ == "__main__":
    sheet_assembly()
    sheet_details()
    sheet_parts()
    for f in ("wall_lift_assembly.png", "wall_lift_details.png", "wall_lift_parts.png"):
        try:
            shutil.copy(os.path.join(HERE, f), os.path.join(DL, f))
        except Exception as ex:
            print("copy failed", f, ex)
    print("done")
