"""1:1 paper check templates of the researched plate hole patterns, and cart_hole_patterns.png.
Run: py cm_templates.py
Writes template_standard_1to1.pdf/.png (US Letter, print at 100 %, no scaling). cm_sheet.py draws cart_hole_patterns.png."""
import sys, os, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle
import cart_patterns as P

MM = 1 / 25.4
INK, BLUE, RED, GREEN, GREY = "#1e2228", "#0a4fb4", "#c62828", "#1b7f3b", "#8a8f98"
USED = dict(xl=[(30.0, 50.3), (30.0, -50.3), (-30.0, 50.3), (-30.0, -50.3)], std=[(10.0, 30.0), (10.0, -30.0), (-10.0, 30.0), (-10.0, -30.0)])


def draw_plate(ax, p, used=(), labels=True, lw=0.5, fs=6.0, cross=True):
    """plate seen from the room side: u (along the beam) is up, v (across the beam) is to the right"""
    hu, hv = p["size_u"] / 2, p["size_v"] / 2
    ax.add_patch(FancyBboxPatch((-hv + p["corner_r"], -hu + p["corner_r"]), 2 * (hv - p["corner_r"]), 2 * (hu - p["corner_r"]), boxstyle="round,pad=%f" % p["corner_r"], fc="none", ec=INK, lw=lw * 1.6))
    r = p["recess"]; ax.add_patch(Rectangle((-r[1] / 2, -r[0] / 2), r[1], r[0], fc="none", ec=GREY, lw=lw, ls=(0, (4, 2))))
    f = P.used_and_free(p)
    def hole(u, v, d, col, cb=None, fill=False, hatch=None):
        ax.add_patch(Circle((v, u), d / 2, fc=col if fill else "none", ec=col, lw=lw * 1.4, hatch=hatch))
        if cb: ax.add_patch(Circle((v, u), cb / 2, fc="none", ec=col, lw=lw))
        if cross:
            ax.plot([v - d / 2 - 1.2, v + d / 2 + 1.2], [u, u], color=col, lw=lw * 0.6); ax.plot([v, v], [u - d / 2 - 1.2, u + d / 2 + 1.2], color=col, lw=lw * 0.6)
    for u, v in p["clear"] + p["nut"]: hole(u, v, p["d_clear"], INK)
    for u, v in f["nut"]: ax.add_patch(Circle((v, u), p["d_clear"] / 2 + 1.3, fc="none", ec=GREY, lw=lw, ls=":"))
    for u, v in p["tapped"]: hole(u, v, 5.0, BLUE, fill=False, hatch="//////")
    for u, v in p["wheel_fixed"]: hole(u, v, p["d_wheel"], RED, p["cb_wheel"])
    for u, v in p["wheel_ecc"]: hole(u, v, p["d_ecc"], RED, p["cb_ecc"])
    for u, v in p["slots"]:
        ax.add_patch(FancyBboxPatch((v - 2.55 + 2.5, u - 3.55 + 2.5) if p["key"] == "xl" else (v - 2.55 + 2.5, u - 7.55 + 2.5), 0.1, 2.1 if p["key"] == "xl" else 10.1, boxstyle="round,pad=2.5", fc="none", ec=INK, lw=lw))
    for u, v in used:
        ax.add_patch(Circle((v, u), 7.0, fc="none", ec=GREEN, lw=lw * 3))
    ax.plot([-hv - 6, hv + 6], [0, 0], color=GREY, lw=lw * 0.6, ls="-."); ax.plot([0, 0], [-hu - 6, hu + 6], color=GREY, lw=lw * 0.6, ls="-.")
    if labels:
        for u, v in sorted(set(p["clear"] + p["nut"] + p["tapped"] + p["wheel_fixed"] + p["wheel_ecc"])):
            ax.text(v, u - 5.2 if (u, v) not in p["wheel_ecc"] + p["wheel_fixed"] else u - 8.2, "%g, %g" % (u, v), ha="center", va="top", fontsize=fs * 0.62, color="#30343a", zorder=12, bbox=dict(fc="white", ec="none", pad=0.4, alpha=0.9))


def legend(ax, x, y, p, fs, used_text):
    rows = [(INK, "o", "%.1f through hole" % p["d_clear"]), (BLUE, "o", "M5 x 0.8 tapped hole (hatched)"), (RED, "o", "wheel hole: %.1f, or %.1f for the eccentric spacer, with counterbore" % (p["d_wheel"], p["d_ecc"])),
            (GREY, "o", "dotted ring: two of these four hold the nut block (20 apart across the screw)"), (GREEN, "o", used_text)]
    for i, (c, m, t) in enumerate(rows):
        ax.add_patch(Circle((x + 2.5, y - i * 6.0), 2.2, fc="none", ec=c, lw=1.2 if c != GREEN else 2.2)); ax.text(x + 8, y - i * 6.0, t, va="center", fontsize=fs, color=INK)


def template(p, fname, used_text, notes):
    W, Hh = 8.5, 11.0
    fig = plt.figure(figsize=(W, Hh)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W * 25.4); ax.set_ylim(0, Hh * 25.4); ax.set_aspect("equal"); ax.axis("off")
    cx, cy = W * 25.4 / 2, 163.0
    ax2 = fig.add_axes([0, 0, 1, 1]); ax2.set_xlim(-cx, W * 25.4 - cx); ax2.set_ylim(-cy, Hh * 25.4 - cy); ax2.set_aspect("equal"); ax2.axis("off"); ax2.patch.set_alpha(0)
    draw_plate(ax2, p, USED[p["key"]], fs=7.0)
    ax.text(cx, 266, "%s: 1:1 check template" % p["name"], ha="center", fontsize=15, weight="bold", color=INK)
    ax.text(cx, 259, "%.2f x %.2f x %.0f mm.  Seen from the room side (the face with the counterbores).  Print at 100 %%, \"actual size\", no fit to page." % (p["size_v"], p["size_u"], p["t"]), ha="center", fontsize=8.5, color=INK)
    ax.text(cx, 254, "Numbers under each hole: u, v from the plate centre. u = along the beam (up the wall), v = across the beam.", ha="center", fontsize=8.5, color=INK)
    ax.annotate("", xy=(cx + p["size_v"] / 2 + 16, cy + 30), xytext=(cx + p["size_v"] / 2 + 16, cy - 10), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2))
    ax.text(cx + p["size_v"] / 2 + 19, cy + 10, "u: along the beam\n(up the wall)", fontsize=8, color=INK, va="center")
    # scale bars
    for (x0, y0, dx, dy) in ((58.0, 50.0, 100.0, 0.0), (18.0, 113.0, 0.0, 100.0)):
        ax.plot([x0, x0 + dx], [y0, y0 + dy], color=INK, lw=1.2)
        for k in range(0, 101, 10):
            t = 3.0 if k % 50 == 0 else 1.6
            if dx: ax.plot([x0 + k, x0 + k], [y0, y0 + t], color=INK, lw=0.8)
            else: ax.plot([x0, x0 + t], [y0 + k, y0 + k], color=INK, lw=0.8)
    ax.text(108, 44.5, "scale bars: 100 mm each. Measure both with a ruler before you trust the sheet.", ha="center", fontsize=8.5, color=INK)
    ax.text(14.5, 163, "100 mm", rotation=90, va="center", fontsize=8.5, color=INK)
    legend(ax, 30, 90, p, 8.0, used_text)
    import textwrap
    y = 38
    for n in notes:
        for line in textwrap.wrap(n, 118):
            ax.text(14, y, line, fontsize=8.2, color=INK, va="top"); y -= 4.6
        y -= 1.2
    fig.savefig(HERE + "/" + fname + ".pdf"); fig.savefig(HERE + "/" + fname + ".png", dpi=300); plt.close(fig); print(fname)


if __name__ == "__main__":
    template(P.STD, "template_standard_1to1", "thick ring: the four M5 tapped holes the hanger uses (u +/-10, v +/-30)",
             ["THIS IS THE TEMPLATE TO USE: standard C-Beam Gantry Plate, the cart that runs inside the channel.",
              "How to use: cut round the outline, lay the sheet on the cart plate (room side), centre lines on the plate centre. Every hole should show through its circle.",
              "The ringed holes must be threaded M5 and empty. The four large holes are the wheel screws (mini wheels behind, inside the channel). The hatched holes are threaded M5.",
              "The hanger also works as a gauge: its four counterbored holes must line up with the ringed holes."])
    import cm_sheet; cm_sheet.sheet()
