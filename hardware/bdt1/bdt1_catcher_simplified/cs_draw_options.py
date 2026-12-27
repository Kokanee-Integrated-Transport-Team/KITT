"""catcher_options.png: the six ways looked at, side by side, same section view, ranked. Concept only.
Run: py -B cs_draw_options.py"""
import sys, math
sys.dont_write_bytecode = True
from cs_draw_lib import *
import cs_draw_why as Y

XL, YL = (-70.0, 222.0), (-84.0, 96.0)
PW, PH = 1180, int(1180 * (YL[1] - YL[0]) / (XL[1] - XL[0]))
SH = "#2a5a9c"
ZE = N.ZE; Z0P = ZE - 1.5                                   # tray entry of the peg concept (bottom_bin_concepts)
SEATP = (118.0, B.zs(Z0P))


def schematic_cart(ax, u=0.0, lip=False):
    """a plain cart shell with the floor falling 2 deg to the ROOM (options A and B are not the present gondola)."""
    t = math.tan(math.radians(2.0)); f = lambda x: (XC - x) * t + u
    rect(ax, -8.7, 0, -44 + u, 52 + u, COL["hanger"], z=3); rect(ax, 0, 3, f(0) - 2 + 0, 62 + u, COL["white"], z=4)
    poly(ax, [(0, f(0)), (77, f(77)), (77, f(77) - 2), (0, f(0) - 2)], COL["white"], z=4)
    return f


def opt_a(ax):
    base_fixed(ax); f = schematic_cart(ax, 0.0)
    poly(ax, B.prof(80.0, f(77) - 1.5), COL["tray"]); zt = f(77) - 1.5
    c1 = (80 - R, f(80 - R) + R); can(ax, c1, 1, ghost=True); can(ax, (118, B.zs(zt)), 2)
    rect(ax, 80, 85, c1[1] + R + 2.5, YL[1] - 4, COL["fixed"], z=6)
    ax.plot([78, 87], [YL[1] - 9, YL[1] - 6], color="k", lw=1.2, zorder=8); ax.plot([78, 87], [YL[1] - 12, YL[1] - 9], color="k", lw=1.2, zorder=8)
    note(ax, (82.5, 84), (120, 84), "fixed fence in front of the cart,\nabout 1350 up to the top stop")
    note(ax, (40, f(40) - 1), (-66, -30), "floor falls 2 deg to the room,\nno lip: the fence is the only hold")
    note(ax, (82.5, c1[1] + R + 2.5), (120, 58), "fence ends here: the can\nrolls out under it")
    ax.text(-66, -62, "FAILS AT THE TOP: the can comes in from the room side, the side\nthe fence is on. No fence can stand there, and this floor rolls\nthe can straight back onto the land.", fontsize=13, color="#b00020", fontweight="bold", va="center",
            bbox=dict(boxstyle="round,pad=0.3", fc="#fff3f3", ec="#b00020", lw=1.2), zorder=20)


def opt_b(ax):
    base_fixed(ax); f = schematic_cart(ax, 0.0); zt = f(77) - 4.0
    poly(ax, B.prof(96.0, zt), COL["tray"]); can(ax, (XC, f(XC) + R), 1, ghost=True); can(ax, (134, B.zs(zt)), 2)
    hx, hz = 77.0, f(77) - 1.0
    poly(ax, [(hx, hz), (hx + 2.5, hz), (hx + 2.5, hz + 26), (hx, hz + 26)], "none", ec=SH, z=6, ls="--", lw=1.6)                       # gate shut, on the ride
    a = math.radians(-97); rot = lambda p: (hx + p[0] * math.cos(a) - p[1] * math.sin(a), hz + p[0] * math.sin(a) + p[1] * math.cos(a))
    poly(ax, [rot(p) for p in ((0, 0), (2.5, 0), (2.5, 26), (0, 26))], SH, z=6); poly(ax, [rot(p) for p in ((0, 0), (2.5, 0), (2.5, -14), (0, -14))], SH, z=6)   # gate open, and its tail
    ax.add_patch(plt.Circle((hx + 1.2, hz), 2.2, fc="#70747a", ec="k", lw=1, zorder=9))
    poly(ax, [(58, -40), (66, -40), (66, hz - 3.5), (62, hz - 1.0), (58, hz - 3.5)], COL["fixed"], z=5); rect(ax, 40, 100, -46, -40, COL["tray"])
    note(ax, (hx + 1.2, hz), (120, 84), "hinge pin on the cart front edge")
    note(ax, (78.5, hz + 20), (120, 62), "dashed: gate shut on the ride\n(held by a weight or a catch)")
    note(ax, (62, -20), (-66, -58), "fixed finger lifts the gate tail over the last 15:\nthe gate swings down and becomes a bridge")
    note(ax, (40, f(40) - 1), (-66, -30), "floor falls 2 deg to the room")
    ax.text(118, -62, "Works on paper, but it is a moving part,\na pin and a lever on the cart: the kind of\nsmall part already ruled out.", fontsize=13, color="#b00020", fontweight="bold", va="center",
            bbox=dict(boxstyle="round,pad=0.3", fc="#fff3f3", ec="#b00020", lw=1.2), zorder=20)


def base_fixed(ax):
    rect(ax, XL[0], XW, YL[0], YL[1], COL["wall"], z=1); rect(ax, XW, XW + 40, YL[0], YL[1], COL["alu"], z=2)
    ax.text(XL[0] + 7, YL[1] - 12, "wall", ha="center", fontsize=11.5, rotation=90); ax.text(XW + 20, YL[1] - 16, "C-beam", ha="center", fontsize=11.5, rotation=90)


def opt_c(ax):
    base(ax, 0.0, 0.0, zr=YL); shelf_line(ax, 0.0); tray(ax)
    can(ax, N.on_line(XC), 1, ghost=True); can(ax, N.SEAT, 2)
    arr(ax, (XC + 14, 82), (N.XS - 10, 78), rad=-0.12)
    note(ax, (52, N.zl(52) - 4), (-66, -52), "fixed tongue, part of the tray print.\nIt comes up through the finger slot\nthe gondola floor already has")
    note(ax, (60, N.ZU1 - 3), (96, -62), "cross plate under the cart joins\nthe tongue to the tray and the arms")
    note(ax, (66, N.shelf(0)[2][1] + 0.6 * 0.7), (118, 88), "dashed: cart floor each side of the slot.\nStep and ledge are not changed")
    note(ax, (N.TX0 + 4, N.zl(N.TX0 + 4)), (-66, -22), "top falls %.0f deg to the room and ends\n%.0f above the cart front edge" % (N.A_DEG, N.RIM_CLEAR))
    label(ax, (118, -34), "1 set down on the tongue %.1f before the stop\n2 rolled into the tray. Nothing pushes the can" % NUM["set_down"]["tongue_takes_can_at_u"], fs=12)


def opt_d(ax):
    tub = M.TUB - N.box(31, 78, -22, 22, -21, 9); stripe = M.GONDOLA["stripe"] - N.box(60, 80, -22, 22, -30, 10)
    parts = dict(M.GONDOLA); parts["tub"] = tub; parts["stripe"] = stripe
    base(ax, 0.0, 0.0, zr=YL, parts=parts); shelf_line(ax, 0.0); tray(ax, tongue=False, under=False)
    poly(ax, [(N.TX0, N.zl(N.TX0)), (N.TRAY_X0, N.zl(N.TRAY_X0)), (N.TRAY_X0, N.Z0T - 11), (N.TX0, N.zl(N.TX0) - 7)], COL["fixed"], z=5)
    can(ax, N.on_line(XC), 1, ghost=True); can(ax, N.SEAT, 2); arr(ax, (XC + 14, 82), (N.XS - 10, 78), rad=-0.12)
    note(ax, (55, N.zl(55) - 4), (-66, -40), "the tray's own tongue reaches in from\nthe front, %.0f long, nothing under the cart" % (N.TRAY_X0 - N.TX0))
    note(ax, (76, -8), (96, -56), "the cart front is cut away 44 wide, full height:\nfront skirt, blue stripe and belly")
    note(ax, (70, N.zl(70)), (118, 88), "tongue sticks into the cart path\nat tray height, open from the front")


def pegs(ax, sprung):
    base(ax, 0.0, 30.0, zr=YL, parts=M.GONDOLA); XP = Y.XP
    for z0, z1 in ((-3.6, 1.0), (N.ZB - 0.3, N.ZB + 2.3)): rect(ax, XP - 7, XP + 7, z0, z1, "white", z=5, lw=0)
    poly(ax, B.prof(80.0, Z0P), COL["tray"]); bar = Y.BAR_SPRUNG if sprung else Y.BAR_RIGID; top = Y.SET
    rect(ax, XP - 7, XP + 7, *bar, COL["fixed"], z=6); rect(ax, 28, 86, bar[0], bar[0] + 6, COL["tray"], z=3)
    rect(ax, XP - 2.5, XP + 2.5, bar[0] - 9, top - 4, COL["steel"], z=7); rect(ax, XP - 4.6, XP + 4.6, bar[0] - 5, bar[0], "#70747a", z=8)
    if sprung:
        zz = np.linspace(bar[1], -15, 23); ax.plot([XP + (3.6 if i % 2 else -3.6) for i in range(len(zz))], zz, color="#30343a", lw=1.2, zorder=8); rect(ax, XP - 5, XP + 5, -15, -13, "#70747a", z=8)
    else: rect(ax, XP - 4.6, XP + 4.6, bar[1], bar[1] + 4, "#70747a", z=8)
    ax.add_patch(plt.Circle((XP, top - 4), 4, fc=COL["fixed"], ec="k", lw=1.2, zorder=9)); rect(ax, XP - 4, XP + 4, top - 8, top - 4, COL["fixed"], z=9)
    ax.plot([N.XSTEP, 77], [N.ZSTEP + 0.6, N.ZSTEP + 0.6 - 21 * 0.035], color="#00873c", lw=2.2, ls=(0, (4, 2)), zorder=9)
    can(ax, (XC, ZC), 1, ghost=True); can(ax, Y.CP, 2, col=(0.92, 0.45, 0.40)); can(ax, SEATP, 3)
    note(ax, (70, N.ZSTEP + 0.2), (118, 88), "green dashed: the ledge has to be re-cut\nto fall to the room (it rises 0.7 now)")
    note(ax, (XP + 5, -2), (-66, -22), "2 holes of 14 through the floor\nand 2 through the belly")
    return XP, bar


def opt_e(ax):
    XP, bar = pegs(ax, False)
    note(ax, (XP - 6, bar[1] - 6), (-66, -68), "2 x M5 screws about %.0f long, dome nuts,\nlock nuts, on one bar %.0f below the seat" % (Y.SET - bar[0] + 6, -bar[1]))
    label(ax, (100, -58), "1 seated  2 tipped on the step by the pegs  3 in the tray\nThe pegs push the can; open gondola only", fs=12)


def opt_f(ax):
    XP, bar = pegs(ax, True)
    note(ax, (XP + 4, -36), (96, -40), "each peg slides in the bar on a\n39 spring so a jam cannot stall the lift")
    note(ax, (XP, bar[1] - 8), (-66, -64), "bar %.0f below the seat" % -bar[1])
    label(ax, (118, -66), "As closed_container_catcher.png\n(drawn here on the gondola)", fs=12)


OPTS = [
    ("C", "Fixed tongue through the finger slot", "RANK 1, RECOMMENDED", opt_c, [
        ("Parts", "1 printed catcher (tray, tongue, cross plate, arms). No hardware beyond the clamp: 4 x M5 x 10 and 4 T-nuts."), ("Moving", "None."),
        ("Adjust", "One thing: slide the catcher on the C-beam until the tongue is 3 above the cart front edge with the cart on its stop. Works from 1 to 8."),
        ("Full tray", "Second can waits on the tongue against the first. No force on the cart, 2.0 or more clear at the hard stop. Rolls on when the first is taken."),
        ("Hand", "Tray is outside the cart path. The tongue is under the cart: same pinch as any fixed part there."),
        ("Top", "No change. Step, ledge and front edge are the gondola's. Re-check: 10 pass, 1 fail (the cart moment row that failed before)."),
        ("Gondola", "Floor slot 7 longer toward the wall, same opening through the belly. 6 cm3 removed. Nothing visible from the room."),
        ("Firmware", "Wait for the cart-empty beam before going up. No slow zone, no current rule.")]),
    ("E", "Rigid pegs on one bar (open gondola)", "RANK 2", opt_e, [
        ("Parts", "Catcher with a peg bar, 2 long M5 screws, 2 dome nuts, 4 nuts: 8 loose pieces beyond the clamp."), ("Moving", "None."),
        ("Adjust", "Two peg heights (equal, 12.2 above the seat, 2 spare) and the catcher height."),
        ("Full tray", "Second can is lifted and leans on the first. Open above, so no jam. It sits on two 8 domes until the first is taken."),
        ("Hand", "Same as C. Stall 108 N on two domes if something is under the can."),
        ("Top", "Ledge re-cut to fall to the room. The top hand-off has to be tried again before anything is printed for the bottom."),
        ("Gondola", "4 holes of 14 and a new ledge."), ("Firmware", "Do not lower the last 15 while the tray beam is blocked.")]),
    ("D", "Front fork: tray tongue through a cut in the cart front", "RANK 3", opt_d, [
        ("Parts", "1 printed catcher. Nothing under the cart."), ("Moving", "None."), ("Adjust", "Catcher height, as C."),
        ("Full tray", "As C: the second can waits on the tongue."),
        ("Hand", "Worse than C. The tongue stands %.0f into the cart path at tray height and the cut edges of the cart pass it 4 away, open from the front." % (N.TRAY_X0 - N.TX0)),
        ("Top", "Front edge and ledge lose their middle 44. The can lands on the two ends only. Not checked."),
        ("Gondola", "A 44 wide gap in the front skirt, the blue stripe and the belly. It shows from the room."), ("Firmware", "As C.")]),
    ("F", "Sprung pegs (the present concept)", "RANK 4", opt_f, [
        ("Parts", "As E plus 2 springs, 2 washers, 2 stop nuts: 14 loose pieces beyond the clamp."), ("Moving", "2 sliding pegs."),
        ("Adjust", "Two peg heights, two spring preloads (4 N each, EST), catcher height."),
        ("Full tray", "Closed container: second can meets the roof 0.5 before the stop. Springs hold the force to 20 N (EST)."),
        ("Hand", "Best of the peg options: 20 N at most."), ("Top", "Closed container: 3.5 under the roof edge, 1.5 at worst."),
        ("Gondola", "As E. Springs are only needed under a closed roof."), ("Firmware", "Slow last 20 and no descent with the tray beam blocked, as a second line.")]),
    ("B", "Gate on the cart, opened by a fixed finger", "RANK 5", opt_b, [
        ("Parts", "Gate, hinge pin, tail lever, a weight or catch, fixed finger: 5 or more."), ("Moving", "1 on the cart, plus the catch."),
        ("Adjust", "Finger height, gate closing force."),
        ("Full tray", "Gate opens, can cannot leave. Going up, the gate closes on the can."),
        ("Hand", "A gate that swings at hand height."), ("Top", "Needs a second finger at the top to open the gate for loading, or the can cannot enter."),
        ("Gondola", "New floor, new front, a hinge."), ("Firmware", "Gate-shut check needed; no sensor is allowed on the cart.")]),
    ("A", "Floor sloped to the room, fixed fence", "RANK 6, DOES NOT WORK", opt_a, [
        ("Parts", "Fence about 1350 long and 4 or more brackets on the C-beam (EST)."), ("Moving", "None with a fence. 1 with a flap."),
        ("Adjust", "Fence to cart gap over the whole height."),
        ("Full tray", "Second can leans half out of the cart on the first. Going up, it is caught under the fence end."),
        ("Hand", "Can rolls out as soon as the fence ends, hand or not."),
        ("Top", "Fails. The can enters from the room side. A fence cannot be there, and the floor returns the can to the land. A one-way flap would be option B."),
        ("Gondola", "New floor, no step. Every top hand-off check is void."), ("Firmware", "Nothing it can do about the top.")]),
]


def main():
    cols = 3; GX = 30; TXT_H = 470; TITLE_H = 64; CELL = TITLE_H + PH + TXT_H; top = 150
    Wd = cols * PW + (cols + 1) * GX; Hd = top + 2 * (CELL + 26) + 250
    im = Image.new("RGB", (Wd, Hd), "white"); d = ImageDraw.Draw(im)
    d.text((GX, 22), "BDT-1 bottom catcher: six ways to get the can out of the cart, ranked", font=f(50, True), fill=INK)
    d.text((GX, 90), "Concept only, DRAFT, nothing printed or tested. Sections look along the can, wall on the left, cart on its bottom stop. Orange: fixed parts that move the can. Grey: tray and catcher on the C-beam. "
                     "Sizes in mm. EST = estimate.", font=f(25), fill=INK)
    for i, (key, name, rank, fn, rows) in enumerate(OPTS):
        x = GX + (i % cols) * (PW + GX); y = top + (i // cols) * (CELL + 26); pick = i == 0
        fig, ax = new_ax(PW, PH, XL, YL); fn(ax); p = to_im(fig); im.paste(p, (x, y + TITLE_H))
        d.text((x + 6, y + 8), "%s  %s" % (key, name), font=f(34, True), fill=BLUE)
        rw = d.textlength(rank, font=f(26, True)); col = (0, 120, 55) if pick else ((176, 0, 32) if "NOT" in rank else (90, 90, 90))
        d.rounded_rectangle((x + PW - rw - 30, y + 8, x + PW - 4, y + 50), 8, fill=col); d.text((x + PW - rw - 17, y + 13), rank, font=f(26, True), fill="white")
        yy = text_block(d, x + 10, y + TITLE_H + PH + 14, rows, 130, 96, fs=22)
        assert yy <= y + CELL + 20, (key, yy - (y + CELL))
        d.rectangle((x, y + TITLE_H, x + PW, y + CELL + 14), outline=(0, 120, 55) if pick else (170, 170, 170), width=6 if pick else 2)
        print("panel", key, flush=True)
    y = top + 2 * (CELL + 26) + 6
    d.text((GX, y), "Why C", font=f(34, True), fill=BLUE)
    why = ("The pegs, the gate and the fence all work by pushing or holding the can with something. C does neither. The cart lowers the can onto a fixed sloped tongue and keeps going down; the can rolls off under its own weight. "
           "The gondola floor already has a 44 wide finger slot under the can, so the tongue needs only that slot made 7 longer and the belly opened below it. The step and ledge that hold the can on the ride and at the top are not touched. "
           "A second can cannot jam: it waits on the tongue with no force on the cart. What C gives up against pegs: the can leaves by gravity on a %.0f degree slope (EST), not by a positive push. That slope has to be tried with a real can." % N.A_DEG)
    text_block(d, GX, y + 48, [("", why)], 0, 235, fs=25)
    im.save(HERE + "/catcher_options.png"); print("catcher_options.png", im.size)


if __name__ == "__main__": main()
