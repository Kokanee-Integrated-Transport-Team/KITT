"""cart_hole_patterns.png: the standard C-Beam Gantry Plate pattern (the owner's cart) with dimensions, how it sits in the channel, and sources.
The XLarge plate is shown small for reference only. Run: py cm_sheet.py   (cm_templates.py also calls it)"""
import sys
sys.dont_write_bytecode = True
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
import cart_patterns as P
import cm_model as M
from cm_templates import draw_plate, USED, HERE, INK, BLUE, RED, GREEN, GREY

NL = chr(10)


def sheet():
    fig = plt.figure(figsize=(22, 13.6), dpi=110); fig.patch.set_facecolor("white")
    fig.text(0.5, 0.968, "OpenBuilds C-Beam Gantry Plate (standard, cart inside the channel): researched hole pattern", ha="center", fontsize=22, weight="bold", color=INK)
    fig.text(0.5, 0.942, "Seen from the room side. u = along the beam (up), v = across the beam. Coordinates in mm from the plate centre. Not measured on the owner's cart.", ha="center", fontsize=13.5, color=INK)

    def dim(ax, a, b, off, txt, horiz=True, fs=11.5):
        if horiz:
            ax.annotate("", xy=(a, off), xytext=(b, off), arrowprops=dict(arrowstyle="<|-|>", color=BLUE, lw=1.1)); ax.text((a + b) / 2, off - 1.0, txt, ha="center", va="top", fontsize=fs, color=BLUE)
            for q in (a, b): ax.plot([q, q], [off + 1.5, off - 1.5], color=BLUE, lw=0.7)
        else:
            ax.annotate("", xy=(off, a), xytext=(off, b), arrowprops=dict(arrowstyle="<|-|>", color=BLUE, lw=1.1)); ax.text(off + 1.0, (a + b) / 2, txt, ha="left", va="center", fontsize=fs, color=BLUE, rotation=90)
            for q in (a, b): ax.plot([off - 1.5, off + 1.5], [q, q], color=BLUE, lw=0.7)

    def call(ax, u, v, tx, ty, lines, ha="left", fs=11):
        ax.annotate(NL.join(lines), xy=(v, u), xytext=(tx, ty), fontsize=fs, color=INK, ha=ha, va="center", arrowprops=dict(arrowstyle="-", color=GREY, lw=0.9, shrinkB=5), bbox=dict(fc="white", ec="none", pad=0.8))

    # ---- standard plate, large
    ax = fig.add_axes([0.005, 0.20, 0.47, 0.72]); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-98, 78); ax.set_ylim(-76, 56)
    draw_plate(ax, P.STD, USED["std"], labels=False, lw=1.0, cross=False)
    ax.text(-8, 50, "Standard, 77.15 x 77.15 x 6 (sold as 77.5): the owner's plate", ha="center", fontsize=15, weight="bold", color=INK)
    dim(ax, -38.575, 38.575, -70, "77.15"); dim(ax, -30, 30, -62, "60"); dim(ax, -20, 20, -55, "40"); dim(ax, -14.25, 14.25, -48, "28.5 (wheel holes, 1 source)"); dim(ax, -10, 10, -42, "20", fs=10.5)
    dim(ax, -30, 30, 44, "60 (wheel holes)", False); dim(ax, -20, 20, 52, "40", False); dim(ax, -10, 10, 60, "20", False)
    for q in (-20, 20): ax.plot([q, q], [-40, 40], color="#c08a00", lw=1.0, ls=(0, (6, 3)))
    ax.text(20.8, -39.5, "channel edge", fontsize=9, color="#8a6400", rotation=90, va="bottom")
    call(ax, 30, 14.25, 22, 46, ["wheel hole 7.2 (eccentric spacer), counterbore 12 x 1.5"], fs=10)
    call(ax, 30, -14.25, -96, 40, ["wheel hole 5.1,", "counterbore 9 x 1.5.", "Mini V wheel behind,", "inside the channel"])
    call(ax, 10, -30, -96, 20, ["M5 x 0.8 tapped,", "USED by the hanger:", "4 off, u +/-10, v +/-30"])
    call(ax, -20, -20, -96, 0, ["M5 x 0.8 tapped, free:", "4 off, u +/-20, v +/-20"])
    call(ax, -10, -10, -96, -18, ["nut block: 2 holes 5.1,", "20 apart, u -10", "(or u 0), v +/-10"])
    call(ax, -5, 0, -96, -36, ["slot, and recess", "29.9 x 29.9 x 1.5"])
    call(ax, -30, -30, -96, -52, ["5.1 through holes,", "free"])

    # ---- section through beam, cart, hanger (looking down the beam; wall at the bottom, room at the top)
    ax = fig.add_axes([0.475, 0.27, 0.30, 0.65]); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-58, 58); ax.set_ylim(-14, 90)
    ax.text(0, 86, "How it sits: section looking down the beam", ha="center", fontsize=15, weight="bold", color=INK)
    ax.add_patch(Rectangle((-56, -8), 112, 8, fc="#d9d6cc", ec=INK, lw=0.8, hatch="////")); ax.text(-55, -11.5, "wall", fontsize=11, color=INK)
    alu = "#c3c8cf"; so = M.STANDOFF; yp = 40 + so; yh = yp + 6; yg = yh + M.T
    for (x0, y0, w, h) in ((-40, 0, 80, 20), (-40, 20, 20, 20), (20, 20, 20, 20)): ax.add_patch(Rectangle((x0, y0), w, h, fc=alu, ec=INK, lw=0.8))
    ax.add_patch(Circle((0, 30), 4, fc="#a8abb2", ec=INK, lw=0.8)); ax.add_patch(Rectangle((-17, 24), 34, 12, fc="none", ec=INK, lw=0.9, ls=(0, (3, 2))))
    for sgn in (-1, 1):
        ax.add_patch(Rectangle((sgn * 14.25 - M.MINI_OD / 2, 30 - M.MINI_W / 2), M.MINI_OD, M.MINI_W, fc="#2a2b2e", ec=INK, lw=0.6))
        ax.add_patch(Rectangle((sgn * 14.25 - 5, 30 + M.MINI_W / 2), 10, 6, fc="#a8abb2", ec=INK, lw=0.6))
    ax.add_patch(Rectangle((-38.575, yp), 77.15, 6, fc="#4a4d55", ec=INK, lw=0.8))
    ax.add_patch(Rectangle((-39, yh), 78, M.T, fc="#9db0c8", ec=INK, lw=0.8))
    for sgn in (-1, 1):
        ax.add_patch(Rectangle((sgn * 30 - 2.5, yg - 4 - 10), 5, 10, fc="#ff7a00", ec=INK, lw=0.5, zorder=5)); ax.add_patch(Rectangle((sgn * 30 - 4.75, yg - 4), 9.5, 2.75, fc="#ff7a00", ec=INK, lw=0.5, zorder=5))
    ax.add_patch(Rectangle((-55, yg), 110, 3, fc="#f3f3f0", ec=INK, lw=0.8))
    ax.text(0, yp + 3, "plate 6", ha="center", va="center", fontsize=11, color="white"); ax.text(0, yh + M.T / 2, "hanger %.1f" % M.T, ha="center", va="center", fontsize=11, color=INK)
    ax.text(0, 10, "C-beam 40 x 80", ha="center", va="center", fontsize=11, color=INK)
    ax.annotate("", xy=(-46, 0), xytext=(-46, 40), arrowprops=dict(arrowstyle="<|-|>", color=BLUE, lw=1.1)); ax.text(-48, 20, "40", fontsize=11.5, color=BLUE, ha="right", va="center")
    ax.annotate("", xy=(46, 0), xytext=(46, yg), arrowprops=dict(arrowstyle="<|-|>", color=BLUE, lw=1.1)); ax.text(48, 27, "55.1", fontsize=11.5, color=BLUE, ha="left", va="center")
    lab = lambda xy, xt, t, ha="left": ax.annotate(t, xy=xy, xytext=xt, fontsize=10.5, color=INK, ha=ha, va="center", arrowprops=dict(arrowstyle="-", color=GREY, lw=0.9), bbox=dict(fc="white", ec="none", pad=0.8))
    lab((-30, yg - 3), (-56, 76), "M5 x 10 button head from the front into" + NL + "the plate's tapped hole: 5.3 of thread," + NL + "tip 0.7 short of the plate back")
    lab((20, yg + 1.5), (12, 78), "gondola back wall: covers" + NL + "the screw heads")
    lab((34, 40 + so / 2), (12, 68), "gap plate to beam: %.1f (EST)" % so)
    lab((-14.25, 30), (-56, -4), "mini V wheel 15.23 x 8.8 in the" + NL + "inner V groove, 6 spacer above")
    lab((2, 28), (8, -4), "lead screw and nut block in the" + NL + "channel, 30 from the wall")

    # ---- XLarge, small, reference only
    ax = fig.add_axes([0.785, 0.62, 0.21, 0.30]); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-70, 70); ax.set_ylim(-70, 82)
    draw_plate(ax, P.XL, USED["xl"], labels=False, lw=0.6, cross=False)
    ax.text(0, 72, "XLarge 125 x 125: NOT the owner's cart", ha="center", fontsize=12, weight="bold", color=INK)

    # ---- text panel
    ax = fig.add_axes([0.785, 0.20, 0.21, 0.41]); ax.axis("off"); ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    rows = [(INK, "through hole 5.1"), (BLUE, "M5 x 0.8 tapped hole (hatched)"), (RED, "wheel hole with counterbore"), (GREY, "dotted ring: nut block holes"), (GREEN, "thick ring: hole the hanger uses")]
    for i, (c, t) in enumerate(rows):
        ax.plot([0.03], [0.97 - i * 0.065], marker="o", ms=12, mfc="none", mec=c, mew=2.6 if c == GREEN else 1.5); ax.text(0.09, 0.97 - i * 0.065, t, va="center", fontsize=11, color=INK)
    txt = ["Wheel set (Ooznest MS-003): 4 mini V wheels,", "4 x M5 x 25 low profile screws (heads in the", "plate counterbores, room side), 2 x 6 spacers,", "2 x 6 eccentric spacers, 4 nyloc nuts.",
           "Nut block (TS-012): 2 x M5 x 20 low profile,", "2 nyloc nuts, stand-off nut block under the", "plate.", "",
           "Free on the room side: all 8 M5 tapped holes.", "The back of the plate faces into the channel,", "so a screw cannot be put in from behind.", "",
           "XLarge files (wheels outside the beam, screws", "from behind) are kept in xlarge_variant/."]
    ax.text(0.0, 0.62, NL.join(txt), va="top", fontsize=11, color=INK, linespacing=1.35)
    src = ["Sources.  A: Ooznest drawing of the Medium C-Beam Gantry Plate, and its parts sets: ooznest.co.uk/product/c-beam-gantry-plate/ and resources.ooznest.co.uk (CBGP-M, MS-003, TS-012).",
           "B: bd_warehouse open_builds.py, a parametric model of the OpenBuilds parts: bd-warehouse.readthedocs.io/en/latest/_modules/open_builds.html",
           "A and B agree on the size 77.15, the thickness 6, the recess depth 1.5 and the spacings 20, 40, 60. The eight tapped holes: positions from B, shown as threaded (M5x0.8) on A.",
           "One source only: wheel hole spacing 28.5 across (B; it fits a 15.23 wheel in a 40 wide channel), recess 29.9 square, which holes take the eccentric spacers.",
           "Estimate, not from a drawing: the 0.4 gap between the plate back and the beam face (wheel plane 10 below the beam face, half of the 8.8 wheel, 6 spacer). Measure it: see README.md."]
    fig.text(0.02, 0.185, NL.join(src), va="top", fontsize=11.5, color=INK, linespacing=1.5)
    fig.savefig(HERE + "/cart_hole_patterns.png"); plt.close(fig); print("cart_hole_patterns.png")


if __name__ == "__main__":
    sheet()
