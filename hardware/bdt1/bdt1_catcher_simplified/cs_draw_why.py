"""why_pegs_are_low.png: one annotated section that answers "why are the bolts so low". Concept, numbers from the models.
Run: py -B cs_draw_why.py"""
import sys, math
sys.dont_write_bytecode = True
from cs_draw_lib import *

RD, XP = 4.0, XC - 6.0                                   # M5 dome nut radius, peg line (closed_container_catcher: 6 on the wall side of the can centre)
STEP = np.array([N.XSTEP, N.ZSTEP])                      # the gondola's own step: 2.5 high, 56 from the hanger face
def peg_top(c): return c[1] - math.sqrt((R + RD) ** 2 - (c[0] - XP) ** 2) + RD
C0 = np.array([XC, ZC]); CP = STEP + np.array([0, R])
T0, TIP = peg_top(C0), peg_top(CP); SET = round(TIP + 2.0, 1)
P = N.NUM["why_pegs_are_low"] if hasattr(N, "NUM") else NUM["why_pegs_are_low"]
BELLY, OVER = N.ZB, N.OVER
BAR_RIGID = (BELLY - OVER - 6.0 - 12.0, BELLY - OVER - 6.0)          # rigid pegs: bar top 6 under the belly at the hard stop
BAR_SPRUNG = (-74.0, -54.0)                                          # as drawn on closed_container_catcher.png


def main():
    W, H = 2500, 1560
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100); fig.patch.set_facecolor("white")
    fig.text(0.012, 0.955, "Why the peg bolts sit so low", fontsize=34, fontweight="bold", color="#1e2228")
    fig.text(0.012, 0.922, "Section along the can through one peg, wall on the left, cart on its bottom stop. Gondola as modelled; peg rule from closed_container_catcher. Sizes in mm above the seat. Concept only.", fontsize=14.5, color="#1e2228")
    ax = fig.add_axes([0.005, 0.01, 0.60, 0.895]); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-72, 132); ax.set_ylim(-112, 84)
    base(ax, 0.0, 30.0, zr=(-112, 84), parts=M.GONDOLA)
    for z0, z1 in ((-3.6, 1.0), (BELLY - 0.3, BELLY + 2.3)): rect(ax, XP - 7, XP + 7, z0, z1, "white", z=5, lw=0)        # the two 14 holes: floor and belly skin
    can(ax, C0, 1, ghost=True); can(ax, CP, 2)
    # sprung peg as drawn on the sheet the owner saw
    rect(ax, XP - 7, XP + 7, *BAR_SPRUNG, COL["fixed"], z=6); rect(ax, XP - 2.5, XP + 2.5, BAR_SPRUNG[0] - 9, SET - RD, COL["steel"], z=7)
    rect(ax, XP - 4.6, XP + 4.6, BAR_SPRUNG[0] - 5, BAR_SPRUNG[0], "#70747a", z=8); rect(ax, XP - 5, XP + 5, -15, -13, "#70747a", z=8)
    zz = np.linspace(BAR_SPRUNG[1], -15, 27); ax.plot([XP + (3.6 if i % 2 else -3.6) for i in range(len(zz))], zz, color="#30343a", lw=1.3, zorder=8)
    ax.add_patch(plt.Circle((XP, SET - RD), RD, fc=COL["fixed"], ec="k", lw=1.2, zorder=9)); rect(ax, XP - RD, XP + RD, SET - RD - 4, SET - RD, COL["fixed"], z=9)
    ax.add_patch(plt.Circle((XP, T0 - RD), RD, fc="none", ec="#a05a00", lw=1.4, ls="--", zorder=9))
    rect(ax, XP - 7, XP + 7, *BAR_RIGID, "none", z=6, ec="#a05a00", ls="--", lw=1.6)
    ax.plot([-8, 128], [0, 0], color="#888", lw=0.8, ls=":", zorder=2); ax.text(126, 1.2, "seat level 0", fontsize=11.5, color="#555", ha="right")
    ax.plot([-8, 110], [BELLY - OVER, BELLY - OVER], color="#b00020", lw=1.2, ls="--", zorder=8)
    # dimensions
    dim_v(ax, 86, 0, SET, "%.1f  peg top, cart down\n(the can tips at %.1f)" % (SET, TIP), ext=(XP, XP))
    dim_v(ax, 92, BELLY, 0, "%.0f  gondola belly" % -BELLY, ext=(77, 77)); dim_v(ax, 92, BELLY - OVER, BELLY, "%.0f  over-travel to the hard stop" % OVER)
    dim_v(ax, 58, BAR_SPRUNG[1], -15, "%.0f  spring" % P["spring_installed_length"], ext=(XP + 5, XP + 5)); dim_v(ax, 58, BAR_SPRUNG[0], BAR_SPRUNG[1], "%.0f  guide in the bar" % P["guide_depth"], ext=(XP + 7, XP + 7))
    arr(ax, (C0[0] + 6, C0[1] + 40), (CP[0] + 6, CP[1] + 40), rad=-0.2); ax.text((C0[0] + CP[0]) / 2 + 6, C0[1] + 50, "%.0f out, %.0f up" % (CP[0] - C0[0], CP[1] - C0[1]), fontsize=13, color="#00873c", ha="center", fontweight="bold")
    # notes
    note(ax, (XP, T0), (-70, 50), "A  dashed ring: peg at first touch.\nThe can underside is only %.1f above\nthe seat here, so the peg meets it\n%.1f before the bottom stop" % (T0, SET - T0))
    note(ax, (STEP[0], STEP[1]), (90, 68), "B  step (lip) %.1f high, %.0f in front\nof the can centre. It holds the can\nin on the ride, and the can has to\nbe tipped over it" % (N.ZSTEP - N.ZF1, STEP[0] - XC))
    note(ax, (XP + 3, SET - 2), (-70, 22), "C  peg top stops %.1f above the\nseat: %.1f to tip the can, 2 spare" % (SET, TIP))
    note(ax, (XP - 7, -64), (-70, -60), "D  bar as drawn on the sheet:\ntop %.0f below the seat, because\nof the spring and the guide" % -BAR_SPRUNG[1])
    note(ax, (XP - 7, sum(BAR_RIGID) / 2), (-70, -30), "E  without springs the bar could be\nhere, top %.0f below the seat. Not higher:\nbelly %.0f + over-travel %.0f + 6 clear" % (-BAR_RIGID[1], -BELLY, OVER))
    note(ax, (104, BELLY - OVER), (88, -48), "lowest the belly gets\n(hard stop, %.0f below the seat)" % (OVER - BELLY))
    note(ax, (XP + 6.5, -1.5), (-70, 2), "14 hole, floor and belly")
    label(ax, (CP[0] + 38, CP[1] + 2),"1 seated (dashed)\n2 tipped on the step", fs=12)
    # the answer
    x = 0.625; y = 0.87
    fig.text(x, y, "The plain answer", fontsize=24, fontweight="bold", color="#0a3c96"); y -= 0.045
    lines = [
        ("1", "The pegs belong to the fixed catcher. They stand still and the cart comes down over them, so every part of them has to be below the cart until it arrives."),
        ("2", "The can lies on the floor. Where the pegs come up its underside is %.1f above the seat, so they touch nothing until the cart is %.0f from its stop. That is why they act only at the very end of the travel." % (T0, SET - T0)),
        ("3", "The peg top has to end %.1f above the seat to tip the can over the %.1f step, plus 2 spare: %.1f. (Closed container sheet: lip %.1f, tips at %.1f, set %.1f.) A taller peg does nothing more, and under a roof it jams the can." % (TIP, N.ZSTEP - N.ZF1, SET, P["lip_above_floor"], P["can_tips_over_lip_at"], P["peg_top_set"])),
        ("4", "Under the floor the bar has to stay clear of the %.0f deep belly at the hard stop, %.0f lower. Its top cannot be higher than about %.0f below the seat. On the sheet it is %.0f below, because each peg also has a %.0f spring and a %.0f guide." % (-BELLY, OVER, -BAR_RIGID[1], -BAR_SPRUNG[1], P["spring_installed_length"], P["guide_depth"])),
        ("5", "So each bolt is about %.0f long without a spring and about %.0f with one (EST), and only the top %.0f to %.0f does any work. The rest is there to reach up from a bar that has to sit under the cart." % (SET - BAR_RIGID[0] + 6, SET - BAR_SPRUNG[0] + 9, SET, P["peg_top_set"])),
    ]
    for k, t in lines:
        tw = wrap(t, 62); fig.text(x, y, k, fontsize=17, fontweight="bold", color="#0a3c96", va="top"); fig.text(x + 0.018, y, tw, fontsize=15.5, color="#1e2228", va="top", linespacing=1.35)
        y -= 0.0235 * (tw.count("\n") + 1) + 0.022
    y -= 0.01
    fig.text(x, y, "What this means for the design", fontsize=20, fontweight="bold", color="#0a3c96", va="top"); y -= 0.045
    t = ("The low bar and the long bolts are not a mistake in the drawing. They follow from pushing the can out from below with something fixed. "
         "The simpler way is to stop pushing: let a fixed sloped tongue come up through the finger slot the gondola floor already has, take the can's weight, and let it roll off. "
         "No bolts, no holes, no lip to tip over. See catcher_options.png and catcher_recommended.png.")
    fig.text(x, y, wrap(t, 66), fontsize=15.5, color="#1e2228", va="top", linespacing=1.35)
    im = to_im(fig); im.save(HERE + "/why_pegs_are_low.png"); print("why_pegs_are_low.png", im.size, "T0 %.2f TIP %.2f SET %.1f" % (T0, TIP, SET))


if __name__ == "__main__": main()
