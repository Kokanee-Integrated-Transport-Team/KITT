"""Drawing helpers for the simplified catcher sheets. Reads the renderer and section code in ../gondola_cart_mount (cm_draw) and
the scene parts in ../container_cart_concept. Changes nothing there."""
import sys, os, io, math, json, textwrap
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
DC = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(0, DC + "/container_cart_concept")
import numpy as np
from PIL import Image, ImageDraw
import cs_model as N
import bottom_bin_concepts as B          # read only: fixed_room(), materials; brings cm_draw in as B.D
D = B.D; M, G = N.M, N.G; plt = D.plt; Mm = D.Mm
D.mat("lightbar", D._s((0.35, 0.95, 0.62)), 0.1, 10, 1)
INK, BLUE = D.INK, D.BLUE; f = D.font
R, XC, ZC, XW = N.R, N.XC, N.ZC, G.X_WALL
COL = dict(wall="#d9d6cc", alu="#b9bdc2", plate="#4a4d55", hanger="#8f9cb0", white="#f3f3f0", blue="#2f6fd0", tray="#c4c7cc", fixed="#f2a216", steel="#8a8d93", pad="#3a3f4c", bar="#55e09a")
NUM = json.load(open(HERE + "/catcher_numbers.json"))


def new_ax(w, h, xl, yl):
    fig = plt.figure(figsize=(w / 100, h / 100), dpi=100); ax = fig.add_axes([0.004, 0.004, 0.992, 0.992]); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(*xl); ax.set_ylim(*yl)
    return fig, ax
def to_im(fig):
    buf = io.BytesIO(); fig.savefig(buf, format="png", dpi=100); plt.close(fig); buf.seek(0); return Image.open(buf).convert("RGB")
def poly(ax, pts, fc, ec="#1e2228", z=3, lw=1.1, **k): ax.add_patch(plt.Polygon(pts, closed=True, fc=fc, ec=ec, lw=lw, zorder=z, **k))
def rect(ax, x0, x1, z0, z1, fc, z=3, **k): poly(ax, [(x0, z0), (x1, z0), (x1, z1), (x0, z1)], fc, z=z, **k)
def can(ax, c, n=None, ghost=False, fs=17, col=(0.85, 0.16, 0.13), z=6):
    ax.add_patch(plt.Circle((c[0], c[1]), R, fc=(0.96, 0.84, 0.82) if ghost else col, ec="#7a1010", lw=1.5, ls="--" if ghost else "-", zorder=z - 1 if ghost else z, alpha=0.75 if ghost else 0.92))
    if n is not None:
        ax.add_patch(plt.Circle((c[0], c[1] + 10), 6.2, fc="white" if ghost else "#7a1010", ec="#7a1010", lw=1.2, zorder=z + 1))
        ax.text(c[0], c[1] + 10, str(n), ha="center", va="center", fontsize=fs, fontweight="bold", color="#7a1010" if ghost else "white", zorder=z + 2)
def note(ax, xy, xt, s, ha="left", fs=12.5, ec="#555"):
    ax.annotate(s, xy=xy, xytext=xt, fontsize=fs, ha=ha, va="center", arrowprops=dict(arrowstyle="-", color="#222", lw=1.0), bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=ec, lw=0.9), zorder=20)
def label(ax, xt, s, ha="left", fs=12.5, col="#1e2228", bold=False):
    ax.text(xt[0], xt[1], s, fontsize=fs, ha=ha, va="center", color=col, fontweight="bold" if bold else "normal", bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#555", lw=0.9), zorder=20)
def arr(ax, p0, p1, col="#00873c", rad=0.0, lw=3.0):
    ax.annotate("", xy=p1, xytext=p0, arrowprops=dict(arrowstyle="-|>", color=col, lw=lw, mutation_scale=22, connectionstyle="arc3,rad=%g" % rad), zorder=15)
def dim_v(ax, x, z0, z1, s, side=1, col="#0a4fb4", fs=12.5, ext=None):
    """vertical dimension at x between heights z0 and z1, text beside it."""
    ax.annotate("", xy=(x, z0), xytext=(x, z1), arrowprops=dict(arrowstyle="<|-|>", color=col, lw=1.4, mutation_scale=11, shrinkA=0, shrinkB=0), zorder=18)
    for z, xe in ((z0, None), (z1, None)) if ext is None else ((z0, ext[0]), (z1, ext[1])):
        if xe is not None: ax.plot([xe, x], [z, z], color=col, lw=0.8, zorder=17)
    ax.text(x + side * 2.0, (z0 + z1) / 2, s, fontsize=fs, color=col, ha="left" if side > 0 else "right", va="center", fontweight="bold", bbox=dict(fc="white", ec="none", pad=1.0), zorder=19)


def gon_sec(ax, y, u=0.0, parts=None, alpha=1.0):
    for k, m in (parts or N.GONDOLA_NEW).items():
        D.draw_sec(ax, m.translate((0, 0, u)), y, COL["white"] if G.COLOUR[k] == "white" else COL["blue"], z=4)
    D.draw_sec(ax, G.PAD.translate((0, 0, u)), y, COL["pad"], z=4)


def base(ax, u=0.0, y=0.0, zr=(-90.0, 120.0), parts=None, labels=True):
    """wall, C-beam, cart plate, hanger and the gondola, cart u above its bottom stop, cut at y."""
    xl = ax.get_xlim()
    rect(ax, xl[0], XW, zr[0], zr[1], COL["wall"], z=1); rect(ax, XW, XW + 20, zr[0], zr[1], COL["alu"], z=2)
    if abs(y) >= 20: rect(ax, XW + 20, XW + 40, zr[0], zr[1], COL["alu"], z=2)
    else: ax.add_patch(plt.Rectangle((XW + 26, zr[0]), 8, zr[1] - zr[0], fc="#9a9da3", ec="#555", lw=0.6, zorder=2))        # lead screw
    D.draw_sec(ax, M.plate_solid().translate((0, 0, u)), y, COL["plate"], z=3); D.draw_sec(ax, M.HANGER.translate((0, 0, u)), y, COL["hanger"], z=3)
    gon_sec(ax, y, u, parts)
    if labels:
        ax.text(xl[0] + 8, zr[1] - 12, "wall", ha="center", fontsize=11.5, rotation=90); ax.text(XW + 10, zr[1] - 16, "C-beam", ha="center", fontsize=11.5, rotation=90)


def shelf_line(ax, u=0.0, col="#0a4fb4"):
    s = N.shelf(u)[:-1]; ax.plot([p[0] for p in s], [p[1] for p in s], color=col, lw=1.6, ls=(0, (4, 2)), zorder=7)


def tray(ax, tongue=True, bar=True, under=True, z=3):
    s = N.Z0T + 3.0; d = N.TRAY_DX
    poly(ax, N.tray_prof(), COL["tray"], z=z)
    if under:
        rect(ax, N.TX0 - 4, 86.0, N.ZU0, N.ZU1, COL["tray"], z=z); rect(ax, N.TRAY_X0, 86.0, N.ZU1 - 0.2, -14 + s + 0.2, COL["tray"], z=z, lw=0)
        ax.plot([N.TRAY_X0, N.TRAY_X0], [N.ZU1, -14 + s], color="#1e2228", lw=1.1, zorder=z + 1); ax.plot([86, 86], [N.ZU0, -14 + s], color="#1e2228", lw=1.1, zorder=z + 1)
    if tongue: poly(ax, [(N.TX0, N.ZU1), (N.TX1, N.ZU1), (N.TX1, N.zl(N.TX1)), (N.TX0 + 2, N.zl(N.TX0 + 2)), (N.TX0, N.zl(N.TX0) - 2)], COL["fixed"], z=5)
    if bar: rect(ax, 152 + d, 159.5 + d, 14.2 + s - 16, 14.2 + s, COL["bar"], z=z + 1)


def arm_dotted(ax):
    poly(ax, [(-35, -13), (158 + N.TRAY_DX, -13), (158 + N.TRAY_DX, 21), (-23, 21), (-23, 41), (-35, 41)], "none", ec="#555", z=9, ls=":", lw=1.2)
    rect(ax, XW + 2, -17, -12.7, 40.8, "none", z=9, ec="#555", ls=":", lw=1.2)
    for z in (-3.0, 31.0): ax.add_patch(plt.Circle((XW + 10, z), 3.2, fc="#70747a", ec="k", lw=1, zorder=10))


def wrap(s, n): return "\n".join(textwrap.fill(p, n) for p in s.split("\n"))


def text_block(d, x, y, rows, w_key, w_chars, fs=22, lh=None, key_col=INK):
    """rows of (key, text) drawn with PIL; returns the y below the block."""
    lh = lh or int(fs * 1.32)
    for k, t in rows:
        lines = textwrap.wrap(t, w_chars) or [""]
        if k: d.text((x, y), k, font=f(fs, True), fill=key_col)
        for i, ln in enumerate(lines): d.text((x + w_key, y + i * lh), ln, font=f(fs), fill=INK)
        y += lh * len(lines) + int(fs * 0.25)
    return y


def gondola_meshes(parts=None, move=(0, 0, 0)):
    return [Mm(m, G.COLOUR[k] if G.COLOUR[k] == "white" else "blue", move) for k, m in (parts or N.GONDOLA_NEW).items()] + [Mm(G.PAD, "pad", move)]
