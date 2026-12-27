"""Full unloader concept animation in two matching versions: PORT (container block cover, container cart) and MOUNTAIN (rock cover, gondola).
Same story, cameras, length and captions in both. Both end at the same peg catcher and pick-up tray with one big light bar.
Usage (theme is port or mountain, port if left out):
  py -B render_port.py <theme> still cover:0.5 pegs:0.8 12 [fast]   render the listed frames (test)
  py -B render_port.py <theme> all [workers] [redo]                  render every frame, then build the GIF and the storyboard of that theme
  py -B render_port.py <theme> gif                                   build the GIF and the storyboard from the frames
  py -B render_port.py sbs                                           build the side-by-side GIF from the frames of both themes
  py -B render_port.py info
Started from ../full_animation_v2/render_v2.py. Reads (never writes) the project's models. Writes in this folder only.
Concept, model only. Nothing built or tested.
World axes, mm: x out from the wall, y along the wall (unloader at 0, elevator at -610), z up from the floor."""
import sys, os, math, io, pickle, contextlib
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
DC = os.path.dirname(HERE); ROOT = os.path.dirname(DC)
for _p in (ROOT + "/fridge_design_next/visuals", DC + "/bdt1_narrow", DC + "/layout_and_short_shed", DC + "/sensor_on_cbeam_print", ROOT + "/flow_sign_panel"):
    sys.path.insert(0, _p)
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from manifold3d import Manifold, CrossSection
with contextlib.redirect_stdout(io.StringIO()):
    import vis_common as V                 # room, fridge look A, elevator sections
    import scene_common as SC              # shelf, loader ramp, order station
    import gn_draw as GD                   # unloader unit (same mechanism as the port concept)
    import ss_draw as SD                   # short avalanche shed in place
    import cb_draw as CD                   # C-beam sensor brackets
    import flow_model as FM                # FLOW backlit panel
    import lifter_model_p3 as LM           # layout P3 kinematics
    import shed_lib as SL
import draw_housings as D
from r3d_glow import Mesh, mat, MATS, Scene, Camera, render, to_pil, cyl, ellipsoid, box as rbox

M6, MV, GB, P = GD.M6, GD.MV, GD.GB, GD.P
A, H = P.A, MV.H
G, L = H.G, H.L
C = CD.C
XT, ZR = V.XT, V.ZR
YE = V.YE
OFF = np.array([XT, 0.0, ZR])
THEME = "mountain" if any(v in ("mountain", "mtn") for v in sys.argv[1:]) else "port"
PORT = THEME == "port"
FR_DIR = HERE + "/_frames_" + THEME
FPS = 12
W, HT = 1000, 620
MW, MH = 1000, 500
MX, MY = 0, 34
INK = (30, 34, 40); BLUE = (0, 60, 160); REDT = (170, 30, 30)
_s = D._s
for n, c, sp, sh in (("skin", (0.91, 0.70, 0.57), 0.08, 12), ("sleeve", (0.18, 0.28, 0.48), 0.05, 10), ("canlabel", (0.90, 0.62, 0.08), 0.5, 50), ("carbrown", (0.46, 0.29, 0.19), 0.1, 15),
                     ("strips", (0.20, 0.20, 0.22), 0.1, 15), ("f_white", (0.95, 0.95, 0.93), 0.15, 25), ("f_navy", (0.04, 0.09, 0.22), 0.2, 30), ("cleat", (0.45, 0.46, 0.47), 0.1, 20),
                     ("cartw", (0.96, 0.96, 0.95), 0.16, 28),
                     # port concept colours (../port_of_vancouver_concept/pv_draw.py)
                     ("p_shell", (0.56, 0.565, 0.54), 0.12, 22), ("p_crane", (0.86, 0.27, 0.09), 0.12, 22), ("p_haz", (0.97, 0.78, 0.05), 0.12, 22), ("p_rod", (0.80, 0.81, 0.82), 0.12, 22),
                     ("p_lamp", (1.0, 0.97, 0.80), 0.12, 22), ("c_green", (0.10, 0.48, 0.25), 0.12, 22), ("c_red", (0.50, 0.14, 0.11), 0.12, 22), ("c_blue", (0.10, 0.27, 0.58), 0.12, 22),
                     ("c_grey", (0.60, 0.62, 0.63), 0.12, 22), ("c_white", (0.93, 0.93, 0.91), 0.12, 22), ("c_dark", (0.14, 0.15, 0.17), 0.12, 22),
                     # container cart and catcher (../container_cart_concept)
                     ("cred", (0.55, 0.10, 0.08), 0.2, 25), ("letter", (0.97, 0.97, 0.95), 0.1, 20), ("l_navy", (0.09, 0.15, 0.24), 0.1, 20), ("bin", (0.72, 0.74, 0.77), 0.2, 25),
                     ("fixed", (0.98, 0.62, 0.05), 0.25, 30), ("stopred", (0.85, 0.08, 0.06), 0.3, 30),
                     ("asph", (0.27, 0.28, 0.31), 0.1, 15), ("t_wood", (0.72, 0.55, 0.33), 0.05, 10), ("t_snow", (0.95, 0.96, 0.97), 0.15, 25), ("barw", (0.85, 0.85, 0.83), 0.2, 25)):
    mat(n, _s(c), sp, sh, 1.0, 0)
BG = dict(bg_top=(0.66, 0.74, 0.84), bg_bot=(0.40, 0.48, 0.58))
STATE_RGB = dict(blue=(0.25, 0.55, 1.0), white=(1.0, 1.0, 0.97), green=(0.20, 1.0, 0.40))
BAR_RGB = dict(idle=(0.80, 0.80, 0.78), red=(1.0, 0.10, 0.07), green=(0.15, 1.0, 0.35))          # light bar on the tray front


def font(n, b=False): return ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf" if b else "C:/Windows/Fonts/arial.ttf", int(n))
def ease(u): u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)
def lerp(a, b, u): return np.asarray(a, float) * (1 - u) + np.asarray(b, float) * u
def srgb8(lin): return tuple(int(255 * min(max(v, 0), 1) ** (1 / 2.2) + 0.5) for v in lin)


# ---------------- solids (own helpers, so no helper of another folder is needed) ----------------
def box(x0, x1, y0, y1, z0, z1): return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])
def union(ms): return Manifold.batch_boolean(list(ms), __import__("manifold3d").OpType.Add) if len(ms) > 1 else ms[0]
def prism(pts, y0, y1):
    """xz profile pushed along y"""
    a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))
    if a < 0: pts = pts[::-1]
    return Manifold.extrude(CrossSection([pts]), y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0])
def rod_z(r, x, y, z0, z1): return Manifold.cylinder(z1 - z0, r, r, 24).translate([x, y, z0])
def rod_y(r, x, z, y0, y1): return Manifold.cylinder(y1 - y0, r, r, 24).rotate([-90, 0, 0]).translate([x, y0, z])
def rod_x(r, y, z, x0, x1): return Manifold.cylinder(x1 - x0, r, r, 24).rotate([0, 90, 0]).translate([x0, y, z])


def text_boxes(s, px_h=22):
    """bitmap of a short text as runs: list of (row, col0, col1), rows, cols"""
    f = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", px_h); bb = f.getbbox(s)
    im = Image.new("L", (bb[2] - bb[0] + 2, bb[3] - bb[1] + 2), 0); ImageDraw.Draw(im).text((1 - bb[0], 1 - bb[1]), s, font=f, fill=255)
    a = np.array(im) > 110; runs = []
    for r in range(a.shape[0]):
        row = a[r]; c = 0
        while c < len(row):
            if row[c]:
                c0 = c
                while c < len(row) and row[c]: c += 1
                runs.append((r, c0, c))
            else: c += 1
    return runs, a.shape[0], a.shape[1]


def text_room_face(s, yc, zc, h, wmax, xf, t=0.7):
    """raised letters on a face that looks at the room (+x): text runs along +y, tops up"""
    runs, nr, nc = text_boxes(s); px = min(h / nr, wmax / nc); w = nc * px; hh = nr * px
    return Manifold.compose([box(xf, xf + t, yc - w / 2 + c0 * px, yc - w / 2 + c1 * px, zc + hh / 2 - (r + 1) * px, zc + hh / 2 - r * px) for r, c0, c1 in runs])


def text_roof(s, x_top, x_h, z0, t=1.0):
    """raised letters on a roof, read from the room side: text runs along +y, letter tops toward the wall"""
    runs, nr, nc = text_boxes(s); px = x_h / nr; w = nc * px
    return Manifold.compose([box(x_top + r * px, x_top + (r + 1) * px, -w / 2 + c0 * px, -w / 2 + c1 * px, z0, z0 + t) for r, c0, c1 in runs])


# ---------------- packed groups ----------------
def pack(meshes):
    sc = Scene(); sc.add(meshes); return sc.pack()


def shifted(S, d):
    S2 = dict(S); S2["T"] = S["T"] + np.asarray(d, float); return S2


def join(groups):
    out = {}; off = 0; ob = []
    for g in groups:
        ob.append(g["obj"] + off); off += int(g["obj"].max()) + 1
    for k in groups[0]:
        out[k] = np.concatenate(ob) if k == "obj" else np.concatenate([g[k] for g in groups])
    return out


def W_(m):
    """mesh in unloader axes (x from the track centre, z from the rail top) to world axes"""
    return m.moved(OFF)


YCUT = -64.0                              # cut-away plane: everything of the unloader, port cover, cart and catcher nearer the camera than this is left out
def cut(m): return m ^ box(-900.0, 900.0, YCUT, 900.0, -3000.0, 3000.0)
def MS(pairs, c=False, d=None):
    """list of (solid, material) to meshes, cut on request, moved by d"""
    out = []
    for m, c_ in pairs:
        if c: m = cut(m)
        if m.is_empty(): continue
        q = D.M(m, c_); out.append(q.moved(np.asarray(d, float)) if d is not None else q)
    return out


# ---------------- port cover: geometry of ../port_of_vancouver_concept/pv_model.py, copied (unloader axes) ----------------
TB = -4.0
XI, YI, ZI = 138.25, 116.25, 122.25
T_ = 3.0
XO, YO, ZO = XI + T_, YI + T_, 125.45
XE_, XW_ = 42.0, -83.0
GZ = 100.0
NT, NR = 4, 3
TH = (ZO - TB) / NT; RW = (XO - XE_) / NR
L40, L20, GAP = 158.2, 78.7, 1.6
CP, LEGW = 8.0, 10.0
MAST_H = 150.0
def zt(k): return TB + k * TH, TB + (k + 1) * TH
def xr(k): return XE_ + k * RW, XE_ + (k + 1) * RW
YA, YB, YC = -YO, -YO + L40, -YO + L20
ROWS_L = {0: [(YA, YB, "c_green", "KITT LINES"), (YB + GAP, YO, "c_red", "")],
          1: [(YA, YC, "c_blue", "GLACIER FREIGHT"), (YC + GAP, YO, "c_grey", "KITT LINES")],
          2: [(YA, YB, "c_red", "GLACIER FREIGHT"), (YB + GAP, YO, "c_white", "")],
          3: [(YA, YC, "c_green", "KITT LINES"), (YB + GAP, YO, "c_white", "REEFER")]}
SLOT = (YC + GAP, YB)
END_M = {-1: [["c_blue", "c_grey", "c_green"], ["c_red", "c_white", "c_blue"], ["c_grey", "c_green", "c_red"], ["c_white", "c_blue", "c_green"]],
         1: [["c_grey", "c_blue", "c_red"], ["c_green", "c_red", "c_grey"], ["c_blue", "c_grey", "c_white"], ["c_red", "REEFER", "REEFER"]]}
ROOF = [[(YA, YB, "c_blue"), (YB + GAP, YO, "c_red")], [(YA, YC, "c_grey"), (YC + GAP, YO, "c_green")], [(YA, YC, "c_green"), (YC + GAP, YB, "c_dark"), (YB + GAP, YO, "c_white")]]


def frame(s):
    y0, y1 = sorted((s * YI, s * YO))
    g = box(XW_, XE_ + 0.1, y0, y1, GZ, ZO)
    holes = []; x = XW_ + 20.0; k = 0
    while x + 15.0 < XE_ - 4.0:
        z_t, z_b = ZO - 4.5, GZ + 4.5
        pts = [(x, z_b), (x + 15.0, z_b), (x + 7.5, z_t)] if k % 2 == 0 else [(x, z_t), (x + 7.5, z_b), (x + 15.0, z_t)]
        holes.append(prism(pts, y0 - 1, y1 + 1)); x += 10.5; k += 1
    g = g - union(holes)
    leg = box(XW_, XW_ + 12.0, y0, y1, TB, GZ + 0.1) + box(XW_, XW_ + 18.0, y0, y1, TB, TB + 8.0)
    knee_w = prism([(XW_ + 12.0, GZ + 0.1), (XW_ + 12.0, GZ - 20.0), (XW_ + 28.0, GZ + 0.1)], y0, y1)
    knee_r = prism([(XE_ + 0.1, GZ - 20.0), (XE_ + 0.1, GZ + 0.1), (XE_ - 16.0, GZ + 0.1)], y0, y1)
    return g + leg + knee_w + knee_r


def tile_room(y0, y1, z0, z1):
    b = box(XO, XO + 1.0, y0 + 0.4, y1 - 0.4, z0 + 0.4, z1 - 0.4)
    ribs = [box(XO + 0.9, XO + 1.8, y, y + 2.0, z0 + 3.4, z1 - 3.4) for y in np.arange(y0 + 4.5, y1 - 6.0, 4.0)]
    fr = [box(XO + 0.9, XO + 2.2, y0 + 0.4, y1 - 0.4, z1 - 3.4, z1 - 0.4), box(XO + 0.9, XO + 2.2, y0 + 0.4, y1 - 0.4, z0 + 0.4, z0 + 3.4),
          box(XO + 0.9, XO + 2.2, y0 + 0.4, y0 + 3.6, z0 + 0.4, z1 - 0.4), box(XO + 0.9, XO + 2.2, y1 - 3.6, y1 - 0.4, z0 + 0.4, z1 - 0.4)]
    return union([b] + ribs + fr)


def _ey(s, a, b): return (s * YO + a, s * YO + b) if s > 0 else (s * YO - b, s * YO - a)


def tile_door(s, x0, x1, z0, z1):
    ya = _ey(s, 0.0, 1.0); yb = _ey(s, 0.9, 1.8)
    b = box(x0 + 0.4, x1 - 0.4, ya[0], ya[1], z0 + 0.4, z1 - 0.4)
    fr = [box(x0 + 0.4, x1 - 0.4, yb[0], yb[1], z1 - 2.8, z1 - 0.4), box(x0 + 0.4, x1 - 0.4, yb[0], yb[1], z0 + 0.4, z0 + 2.8),
          box(x0 + 0.4, x0 + 2.8, yb[0], yb[1], z0 + 0.4, z1 - 0.4), box(x1 - 2.8, x1 - 0.4, yb[0], yb[1], z0 + 0.4, z1 - 0.4), box((x0 + x1) / 2 - 0.5, (x0 + x1) / 2 + 0.5, yb[0], yb[1], z0 + 2.8, z1 - 2.8)]
    w = x1 - x0
    rods = [box(x0 + f * w - 0.5, x0 + f * w + 0.5, yb[0], yb[1], z0 + 3.5, z1 - 3.5) for f in (0.20, 0.38, 0.62, 0.80)]
    hand = [box(x0 + f * w - 3.0, x0 + f * w + 3.0, yb[0], yb[1], z0 + 11.0, z0 + 12.2) for f in (0.29, 0.71)]
    return union([b] + fr), union(rods + hand)


def tile_reefer(s, x0, x1, z0, z1):
    ya = _ey(s, 0.0, 1.0); yb = _ey(s, 0.9, 1.8)
    slots = union([box(x0 + 6.0, x0 + 26.0, ya[0] - 4, ya[1] + 4, z, z + 2.2) for z in np.arange(z0 + 8.0, min(z1 - 2.0, ZI - 4.0), 4.4)])
    b = box(x0 + 0.4, x1 - 0.4, ya[0], ya[1], z0 + 0.4, z1 - 0.4) - slots
    fr = union([box(x0 + 0.4, x1 - 0.4, yb[0], yb[1], z1 - 2.4, z1 - 0.4), box(x0 + 0.4, x1 - 0.4, yb[0], yb[1], z0 + 0.4, z0 + 2.4), box(x0 + 0.4, x0 + 2.4, yb[0], yb[1], z0 + 0.4, z1 - 0.4), box(x1 - 2.4, x1 - 0.4, yb[0], yb[1], z0 + 0.4, z1 - 0.4)])
    dark = box(x0 + 5.0, x1 - 5.0, yb[0], yb[1], z0 + 3.2, z0 + 6.6)
    return b + fr, dark


def port_parts():
    """(solid, material, group): group 'lift' is the lift-off cover, 'scenery' stands free on the shelf"""
    out = []
    def add(m, c, g="lift"): out.append((m, c, g))
    shell = box(XE_, XO, -YO, YO, TB, ZO) - box(XE_ - 1, XI, -YI, YI, TB - 1, ZI)
    shell -= union([box(XI - 62.0 + 31.0 * k + 6.0, XI - 62.0 + 31.0 * k + 26.0, YI - 1, YO + 3, z, z + 2.2) for k in (0, 1) for z in np.arange(TB + 3 * TH + 8.0, ZI - 4.0, 4.4)])
    add(shell, "p_shell"); add(frame(1) + frame(-1), "p_crane"); add(box(-56.0, -38.0, -YI - 0.1, YI + 0.1, ZI, ZO), "p_crane")
    for s in (1, -1):
        y0, y1 = (s * YO, s * (YO + 0.5)) if s > 0 else (s * (YO + 0.5), s * YO); ye, bk = [], []
        for i, x in enumerate(np.arange(-38.0, 38.0, 6.0)): (ye if i % 2 == 0 else bk).append(box(x, x + 6.0, y0, y1, GZ, GZ + 4.5))
        add(union(ye), "p_haz"); add(union(bk), "c_dark")
    for k, row in ROWS_L.items():
        z0, z1 = zt(k)
        for y0, y1, c, txt in row:
            add(tile_room(y0, y1, z0, z1), c)
            tc = "l_navy" if c in ("c_white", "c_grey") else "letter"
            if txt == "REEFER":
                add(box(XO + 2.2, XO + 2.8, y0 + 6, y0 + 46, z0 + 11, z0 + 15) + box(XO + 2.2, XO + 2.8, y0 + 6, y0 + 46, z0 + 17, z0 + 19), "c_blue")
            elif txt: add(text_room_face(txt, (y0 + y1) / 2, (z0 + z1) / 2, 13.0, (y1 - y0) - 16.0, XO + 2.0), tc)
            else:
                add(union([prism([(0, 0), (22, 0), (28, 3), (6, 3)], 0, 0.7).rotate([0, 0, 90]).translate([XO + 2.9, y0 + 8, z0 + dzs]) for dzs in (9.0, 14.0)]), "letter" if c != "c_white" else "c_red")
    add(box(XO, XO + 0.6, SLOT[0], SLOT[1], zt(3)[0] + 0.4, ZO - 0.4), "c_dark")
    for s in (1, -1):
        for k in range(NT):
            for r in range(NR):
                c = END_M[s][k][r]
                if c == "REEFER":
                    a, d = tile_reefer(s, *xr(r), *zt(k)); add(a, "c_white"); add(d, "c_dark")
                else:
                    a, d = tile_door(s, *xr(r), *zt(k)); add(a, c); add(d, "p_rod")
    for r, row in enumerate(ROOF):
        for y0, y1, c in row: add(box(xr(r)[0] + 0.4, xr(r)[1] - 0.4, y0 + 0.4, y1 - 0.4, ZO - 0.05, ZO + 0.2), c)
    crane = box(XO, XO + CP, -YO, YO, 113.0, ZO)
    for s in (1, -1):
        y0, y1 = sorted((s * (YO - LEGW), s * YO)); crane += box(XO, XO + CP, y0, y1, TB + 8.0, 113.1)
    add(crane, "p_crane"); add(text_room_face("V A N C O U V E R", 0.0, (113.0 + ZO) / 2, 8.0, 150.0, XO + CP), "letter")
    for s in (1, -1):
        y0, y1 = sorted((s * (YO - LEGW - 3.0), s * YO)); add(box(XO, XO + CP + 2.0, y0, y1, TB, TB + 8.0), "c_dark")
        y0, y1 = sorted((s * (YO - LEGW), s * YO))
        add(union([box(XO + CP, XO + CP + 0.5, y0, y1, z, z + 3.0) for z in (TB + 9.0, TB + 15.0, TB + 21.0)]), "p_haz")
        add(union([box(XO + CP, XO + CP + 0.5, y0, y1, z, z + 3.0) for z in (TB + 12.0, TB + 18.0)]), "c_dark")
    SY = (SLOT[0] + SLOT[1]) / 2
    add(box(XO, XO + CP, SY - 14.0, SY + 14.0, 108.0, 113.1), "c_dark"); add(box(XO + 0.6, XO + CP + 1.0, SY + 16.0, SY + 29.0, 100.5, 113.1), "c_white")
    add(box(XO + CP + 1.0, XO + CP + 1.4, SY + 17.5, SY + 27.5, 102.0, 108.0), "glass")
    add(box(XO + 0.6, XO + 6.6, SY - 37.0, SY + 37.0, 96.0, 99.5) + box(XO + 0.6, XO + 6.6, SY - 10.0, SY + 10.0, 99.4, 102.0), "p_haz")
    add(union([box(XO + 3.0, XO + 3.8, SY + d - 0.4, SY + d + 0.4, 101.9, 108.1) for d in (-8.0, -3.0, 3.0, 8.0)]), "c_dark")
    # free-standing scenery
    for y in (-245.0, 245.0):
        x = 176.0
        add(rod_z(1.7, x, y, TB, MAST_H) + box(x - 5.0, x + 5.0, y - 5.0, y + 5.0, TB, TB + 5.0), "c_grey", "scenery"); add(box(x - 4.0, x + 9.0, y - 11.0, y + 11.0, MAST_H, MAST_H + 3.5), "c_dark", "scenery")
        add(box(x - 2.5, x + 8.0, y - 9.5, y + 9.5, MAST_H - 0.6, MAST_H + 0.1), "p_lamp", "scenery")
    OF = (98.0, 136.0, 127.0, 171.0)
    add(box(OF[0], OF[1], OF[2], OF[3], TB, 24.0), "c_white", "scenery"); add(box(OF[0] - 0.3, OF[1] + 0.3, OF[2] - 0.3, OF[3] + 0.3, 18.0, 22.0), "c_blue", "scenery")
    add(box(OF[0] - 1.5, OF[1] + 1.5, OF[2] - 1.5, OF[3] + 1.5, 24.0, 26.0), "c_grey", "scenery")
    add(union([box(OF[1], OF[1] + 0.4, y, y + 8.0, 6.0, 15.0) for y in (131.0, 144.0, 157.0)] + [box(x, x + 8.0, OF[3], OF[3] + 0.4, 6.0, 15.0) for x in (103.0, 121.0)]), "glass", "scenery")
    add(union([rod_z(3.0, 219.0, float(y), TB, TB + 6.0) + rod_z(4.0, 219.0, float(y), TB + 6.0, TB + 8.0) for y in np.arange(-200.0, 201.0, 50.0)]), "c_dark", "scenery")
    return out


def port_meshes():
    """cached: dict lift, lift_c, scen, scen_c of mesh lists in world axes"""
    f = FR_DIR + "/_port.pkl"
    if os.path.exists(f): return pickle.load(open(f, "rb"))
    pp = port_parts(); o = {}
    for g, k in (("lift", "lift"), ("scenery", "scen")):
        prs = [(m, c) for m, c, gg in pp if gg == g]
        o[k] = [W_(q) for q in MS(prs)]; o[k + "_c"] = [W_(q) for q in MS(prs, True)]
    os.makedirs(FR_DIR, exist_ok=True); pickle.dump(o, open(f, "wb")); return o


# ---------------- container cart (closed dark red container, open on the room-facing long side) ----------------
# Numbers of ../container_cart_concept/ccc_model.py and closed_container_catcher.json as they stood on 2026-12-24 13:54 (copied, EST).
# cart axes: x from the hanger face (wall at -H.XW), y along the can, z up with z = 0 where the seated can touches the floor
R = A.CAN_R
CX1, CYE, CYI = 77.0, 74.0, 71.5
S_FL = math.tan(math.radians(2.0)); KF = math.sqrt(1 + S_FL * S_FL)       # floor falls 2 degrees toward the wall
ZF0 = G.ZC - R * KF - S_FL * G.XC                                         # floor top at the hanger face
def zf(x): return ZF0 + S_FL * x
XL, ZE = 58.0, 3.79                       # lip line (19 in from the front edge), front edge height
ZL = ZE + S_FL * (CX1 - XL)               # lip top 4.45, 3.83 above the floor at the lip. The ledge falls 2 degrees to the room
ROOF_TOP, ZRU, W_BACK = 77.7, 75.9, 3.0   # roof top, roof underside, back wall
XP, YP, PTOP, RD = G.XC - 6.0, 30.0, 15.2, 4.0   # peg centre, half spacing, peg top at the bottom stop, dome radius
BAR_Z0, BAR_Z1, Z_WASH = -74.0, -54.0, -14.0     # peg bar and the washer on the peg spring, at the bottom stop
HOLE = 14.0
XS = 117.5                                # can centre when seated in the bin
BIN_X0, BIN_Z0 = 80.0, ZE - 1.5
YA0, YA1 = 80.0, 86.0                     # side arms of the catcher
CART0 = np.array([H.XW, 0.0, H.Z0_TOP])   # cart axes to world at the top stop
TRAVEL = L.TRAVEL
APPROACH = 18.0                           # the slow last part of the travel (the pegs first touch the can 14.7 above the bottom stop)


def container():
    zb = ZF0 - 2.0
    red = prism([(0, zb), (XL, zf(XL) - 2.0), (CX1, ZE - 2.6), (CX1, ZE), (XL, ZL), (XL, zf(XL)), (0, ZF0)], -CYE, CYE)      # floor with the lip and the ledge
    for y in (-YP, YP): red -= rod_z(HOLE / 2, XP, y, -8, 3)                                                                # two floor holes for the pegs
    red += box(0, W_BACK, -CYE, CYE, ZF0, ZRU)
    roof = box(0, CX1, -CYE, CYE, ZRU, ROOF_TOP)
    for y in np.arange(-63, 64, 7.0): roof -= box(3, 46, y - 1.8, y + 1.8, ROOF_TOP - 0.6, ROOF_TOP + 1)
    far = box(0, CX1, CYI, CYE, zb, ZRU)
    door = box(0, CX1, -CYE, -CYI, zb, ZRU) - box(8, CX1 - 8, -CYE - 1, -CYE + 1.2, zb + 7, ZRU - 5)
    hole = rod_y(6.0, G.XC, G.ZC, -CYE - 2, CYE + 2)                                                                        # beam hole in both ends
    red += roof + far + door; red -= hole
    cast = Manifold()
    for x0 in (-0.3, CX1 - 8 + 0.3):
        for y0 in (-CYE - 0.3, CYE - 8 + 0.3):
            for z0 in (zb - 0.3, ROOF_TOP - 6 + 0.3): cast += box(x0, x0 + 8, y0, y0 + 8, z0, z0 + 6)
    steel = Manifold(); dark = box(38.2, 38.8, -CYE + 1.1, -CYE + 1.3, zb + 7, ZRU - 5)
    for x in (15.0, 29.0, 48.0, 62.0):
        steel += rod_z(1.0, x, -CYE + 1.0, zb + 8, ZRU - 6)
        dark += box(x - 2.5, x + 2.5, -CYE + 0.3, -CYE + 1.3, zb + 9, zb + 12) + box(x - 2.5, x + 2.5, -CYE + 0.3, -CYE + 1.3, ZRU - 10, ZRU - 7)
    for x0, x1 in ((15.0, 26.0), (51.0, 62.0)): steel += box(x0, x1, -CYE + 0.1, -CYE + 1.0, 28, 30)
    dark -= hole
    pad = box(W_BACK, 7.0, -55, 55, 16, 50)
    return [(red, "cred"), (cast, "c_dark"), (steel, "steel"), (dark, "c_dark"), (text_roof("KITT LINES", 51.0, 18.0, ROOF_TOP, 0.5), "letter"), (pad, "pad")]


def cart_meshes(c=False):
    out = MS(container(), c, CART0)
    for name, grp, kind, x, y, z in L.boxes(H.Z0_TOP + G.ZPC):
        if grp != "cart" or kind in ("basket", "can", "foam"): continue
        if kind == "wheel": out.append(cyl((x[0], (y[0] + y[1]) / 2, (z[0] + z[1]) / 2), (x[1], (y[0] + y[1]) / 2, (z[0] + z[1]) / 2), (y[1] - y[0]) / 2, "black", n=16))
        else: out.append(rbox(x[0], x[1], y[0], y[1], z[0], z[1], D.KIND.get(kind, "print")))
    return out


def bin_prof():
    s = BIN_Z0 + 3.0
    return [(BIN_X0, BIN_Z0), (108.0, -4.0 + s), (114.0, -6.1 + s), (131.7, -6.1 + s), (152.0, 14.2 + s), (158.0, 14.2 + s)]


# pick-up tray, idea 6 of ../lit_sensor_holders_concept (owner's pick): one big light bar across the front, plain solid cheeks. EST.
YO_T = 95.0                               # outer face of the cheeks: 15 thick (80 to 95), bin beam sensors buried inside
ZK = BIN_Z0 + 17.2                        # top of the stop
ZT_T = 45.0                               # top of the cheeks and of the arm posts
BAR_Y, BAR_H = 72.0, 16.0                 # light bar 144 x 16
def tray_mask(r=14.0):
    """plan outline with rounded front corners"""
    a = [(-80.0, -YO_T), (159.0 - r, -YO_T)] + [(159.0 - r + r * math.sin(t), -YO_T + r - r * math.cos(t)) for t in np.linspace(0.2, math.pi / 2, 8)]
    b = [(159.0 - r + r * math.cos(t), YO_T - r + r * math.sin(t)) for t in np.linspace(0.0, math.pi / 2 - 0.2, 8)] + [(159.0 - r, YO_T), (-80.0, YO_T)]
    return Manifold.extrude(CrossSection([a + b]), 400.0).translate([0, 0, -200.0])


def catcher(c=False):
    """one assembly on the C-beam sides: two arms, clamp pads, peg bar with two sprung M5 dome-nut pegs, tray with ramp and stop, solid cheeks, arm posts, STOP pod.
    Returns (meshes, light bar meshes), world axes."""
    s = BIN_Z0 + 3.0; top = bin_prof(); MK = tray_mask(); xw = -H.XW
    deck = prism([(BIN_X0, -14 + s), (158.0, -14 + s)] + top[::-1], -YA0, YA0) - box(156.6, 160.0, -BAR_Y, BAR_Y, ZK - BAR_H, ZK + 0.01)
    for y in (-66.0, 66.0):
        for x in (112.0, 124.0): deck -= rod_z(3.0, x, y, -20, 10)                                                           # drain holes at the low line
    grey = Manifold(); cheek = Manifold(); heads = Manifold(); sens = Manifold()
    for sg in (1, -1):
        a, b = sorted((sg * YA0, sg * YA1)); c0, e = sorted((sg * 40.0, sg * YA1)); p, q = sorted((sg * 40.0, sg * 46.0)); o, o2 = sorted((sg * YA0, sg * YO_T))
        grey += (box(-35, 158.6, a, b, -13, 21) ^ MK) + box(-35, -23, c0, e, -13, 41) + box(xw + 2, -17, p, q, -12.7, 40.8)
        grey += box(G.XC - 15, G.XC + 15, o, o2, -13, ZT_T)                                                                  # arm post, cart-empty beam
        cheek += box(96.0, 158.6, o, o2, -13, ZT_T) ^ MK                                                                     # solid cheek, bin beam
        for z in (-3.0, 31.0): heads += rod_y(4.6, xw + 10, z, *sorted((sg * 46.0, sg * 48.5)))
        i0, i1 = sorted((sg * (YA0 - 0.4), sg * (YA0 + 0.2)))
        sens += rod_y(2.2, XS, BIN_CAN_Z, i0, i1) + rod_y(2.2, G.XC, G.ZC, i0, i1)                                           # the two beam windows on the inner faces
    bar = box(XP - 7, XP + 7, -YA1, YA1, BAR_Z0, BAR_Z1); steel = Manifold(); nuts = Manifold()
    for sg in (1, -1):
        a, b = sorted((sg * YA0, sg * YA1)); bar += box(XP - 7, XP + 7, a, b, BAR_Z0, -13)                                    # bar hangs from the two arms
    for y in (-YP, YP):
        steel += rod_z(2.5, XP, y, BAR_Z0 - 9, PTOP - 5) + rod_z(4.6, XP, y, BAR_Z0 - 5, BAR_Z0) + rod_z(5.0, XP, y, Z_WASH - 1, Z_WASH + 4)
        steel += rod_z(3.7, XP, y, BAR_Z1, Z_WASH - 1)                                                                       # spring, drawn as a sleeve
        nuts += rod_z(4.3, XP, y, PTOP - 7, PTOP - 2.5) + rod_z(3.6, XP, y, PTOP - 2.5, PTOP - 1) + rod_z(2.4, XP, y, PTOP - 1, PTOP)
    pod = box(100, 140, YO_T, YO_T + 56, -8, 48); btn = rod_x(14, YO_T + 28, 20, 140, 152)
    parts = [(deck ^ MK, "asph" if PORT else "t_wood"), (grey, "bin"), (cheek, "bin" if PORT else "t_snow"), (sens, "c_dark"), (heads + steel, "steel"), (bar, "fixed"), (nuts, "fixed"),
             (pod, "p_haz"), (btn, "stopred")]
    if PORT:                                                                                                                 # port flavour by colour only: hazard striped ends of the front wall
        for sg in (1, -1):
            a, b = sorted((sg * BAR_Y, sg * YA0)); parts.append((box(157.6, 158.9, a, b, ZK - BAR_H, ZK), "p_haz"))
            for k in (0, 1):
                a, b = sorted((sg * (BAR_Y + 1.2 + k * 3.6), sg * (BAR_Y + 3.0 + k * 3.6))); parts.append((box(157.6, 159.1, a, b, ZK - BAR_H, ZK), "c_dark"))
    lit = [(box(156.6, 159.3, -BAR_Y, BAR_Y, ZK - BAR_H, ZK), "barw")]
    d = CART0 + (0, 0, -TRAVEL)
    return MS(parts, c, d), MS(lit, c, d)


# ---------------- can paths ----------------
def can_on(T, x):
    dx = x - T[:, 0]; ok = np.abs(dx) < R
    return float(np.max(T[ok, 1] + np.sqrt(R * R - dx[ok] ** 2)))


def _dense(pts, step=0.25):
    out = []
    for (x0, z0), (x1, z1) in zip(pts[:-1], pts[1:]):
        n = max(int(abs(x1 - x0) / step), 1)
        for k in range(n + 1): out.append((x0 + (x1 - x0) * k / n, z0 + (z1 - z0) * k / n))
    return np.array(out)


FLOOR_T = _dense([(7.0, zf(7.0)), (XL - 0.01, zf(XL)), (XL, ZL), (CX1, ZE)])                 # cart floor with the lip, cart axes
BIN_T = _dense(bin_prof()[:-1])                                                      # bin top, cart axes at the bottom stop
X_REST = G.XC + H.XW - XT                                                            # can at rest in the cart, unloader axes
Z_REST = G.ZC + H.Z0_TOP - ZR
_CTU = np.stack([FLOOR_T[:, 0] + H.XW - XT, FLOOR_T[:, 1] + H.Z0_TOP - ZR], 1)       # cart floor at the top stop, unloader axes
TRO = LM.roll_over()[0]
CAN_GX, CAN_GZ = G.XC + H.XW, H.Z0_TOP + G.ZC                                        # can at rest in the cart at the top stop, world
BIN_CAN = np.array([H.XW + XS, 0.0, H.Z0_TOP - TRAVEL + can_on(BIN_T, XS)])          # can seated in the bin, world
BIN_BX, BIN_BZ = float(BIN_CAN[0]), float(BIN_CAN[2])
BIN_CAN_Z = can_on(BIN_T, XS)                                                        # seated can centre, cart axes at the bottom stop
CB_X, CB_Z = H.XW + G.XC, H.Z0_TOP - TRAVEL + G.ZC                                    # cart-empty beam: through the can seat in the cart at the bottom stop                                # bin beam: along the can axis through the seated can centre


def terrain(xw):
    T = LM.terrain(xw); T = T[T[:, 0] >= LM.LAND_END - 1e-6]
    return np.vstack([T, _CTU])


def can_local(travel, roll_u=None):
    """can centre (x, z) in unloader axes. roll_u None: on the car or on the two edges. roll_u 0..1: rolling to rest in the container cart."""
    if roll_u is None:
        if travel < LM.T_TOUCH: return 0.0, LM.CZ
        c = LM.two_edge(*LM.edges(min(travel, TRO))); return float(c[0]), float(c[1])
    c1 = LM.two_edge(*LM.edges(TRO)); x = float(c1[0] + (X_REST - c1[0]) * roll_u ** 1.6)
    return x, max(LM.can_on(terrain(LM.XW0 + travel), x), Z_REST if x < X_REST + 1.0 else -1e9)


# pegs: for each can position on the way from the pad to the top of the lip, the peg top height that just touches the can
_PX = np.linspace(G.XC, XL, 500); _PZ = np.array([can_on(FLOOR_T, x) for x in _PX])
_PH = np.maximum.accumulate(_PZ - np.sqrt((R + RD) ** 2 - (_PX - XP) ** 2) + RD)
H_TOUCH, H_TIP = float(_PH[0]), float(_PH[-1])                                       # 0.5 and 13.2: first touch, can on top of the lip
_PEG_T = np.array([(XP + RD * math.sin(a), PTOP - RD + RD * math.cos(a)) for a in np.linspace(-1.2, 1.2, 13)])   # dome at the bottom stop
def can_bottom(e, roll_v=None):
    """can centre near the bottom stop, in cart axes of the bottom stop. e: cart height above the bottom stop.
    roll_v None: can held between the floor, the lip and the pegs. roll_v 0..1: the can has tipped over the lip and rolls into the bin."""
    if roll_v is None:
        h = PTOP - e
        x = G.XC if h <= H_TOUCH else float(np.interp(min(h, H_TIP), _PH, _PX))
        return x, can_on(FLOOR_T, x) + e
    x = XL + (XS - XL) * roll_v ** 1.5
    return x, can_on(np.vstack([FLOOR_T + (0.0, e), BIN_T, _PEG_T]), x)


# ---------------- elevator top: can from the cart down the loader ramp to the flat car (simple motion, EST) ----------------
CART_TOP = ZR + 22.0
CART_LOW = 900.0
XCART = (V.EX0 + V.EX1) / 2
def load_path(u):
    x = XCART + (XT - XCART) * u
    if x >= V.EX0: z = CART_TOP + R
    elif x >= XT + 21.5: z = ZR + 17.5 + (22.0 - 17.5) * (x - XT - 21.5) / (V.EX0 - XT - 21.5) + R
    else: z = ZR + LM.CZ + (17.5 + R - LM.CZ) * (x - XT) / 21.5
    return x, z


# ---------------- meshes ----------------
def lift_fixed():
    out = []
    for name, grp, kind, x, y, z in L.boxes():
        if grp != "fixed" or kind == "guard": continue
        if kind == "screw": out.append(cyl((30, 0, z[0]), (30, 0, z[1]), 4, "steel", n=12))
        else: out.append(rbox(x[0], x[1], y[0], y[1], z[0], z[1], D.KIND.get(kind, "print")))
    return out


def can_meshes():
    h = A.CAN_L / 2; r = A.CAN_R
    return [cyl((0, -h + 14, 0), (0, h - 14, 0), r, "canlabel", n=36), cyl((0, -h, 0), (0, -h + 14, 0), r - 3.0, "can", r1=r, n=36), cyl((0, h - 14, 0), (0, h, 0), r, "can", r1=r - 3.0, n=36),
            cyl((0, -8, 0), (0, 8, 0), r + 0.15, "white", n=36, caps=False)]


LOCO_DY = A.CAR_L / 2 + 8.0 + 75.0
def train_meshes():
    out = [W_(D.M(A.CAR, "carbrown")), W_(D.M(A.STRIPS, "strips"))]
    for y in (-72, -52, 52, 72):
        for s in (-1, 1): out.append(cyl((XT + s * 7.2, y, ZR + 5.0), (XT + s * 9.6, y, ZR + 5.0), 5.0, "black", n=14))
    out.append(rbox(XT - 2, XT + 2, A.CAR_L / 2 - 1, A.CAR_L / 2 + 9, ZR + 7, ZR + 10, "black"))
    out += [m.moved(OFF) for m in SL.loco(LOCO_DY)]
    return out


def hand_meshes():
    """simple hand about the can centre (0, 0, 0), reaching in from the front and above, clear of the tray stop"""
    r = A.CAN_R; out = [ellipsoid((r + 9, 0, 2), 11, 41, 33, "skin")]
    for y in (-30, -10, 10, 30):
        pts = [((r + 7) * math.cos(math.radians(a)), y, (r + 7) * math.sin(math.radians(a))) for a in (20, 42, 62, 80)]
        for a, b in zip(pts[:-1], pts[1:]): out.append(cyl(a, b, 7.5, "skin", n=10))
        out.append(ellipsoid(pts[-1], 7.5, 7.5, 7.5, "skin", n=10, m=6))
    out.append(cyl((r + 8, 44, -4), ((r + 6) * math.cos(-0.45), 47, (r + 6) * math.sin(-0.45)), 8.5, "skin", n=10))
    out.append(cyl((r + 14, 0, -2), (r + 150, 22, -34), 27, "skin", r1=31, n=18)); out.append(cyl((r + 150, 22, -34), (r + 520, 80, -120), 37, "sleeve", r1=42, n=18))
    a = math.radians(42.0); Rm = np.array([[math.cos(a), 0, -math.sin(a)], [0, 1, 0], [math.sin(a), 0, math.cos(a)]])     # turn about the can axis: palm on the upper front of the can
    for m in out: m.V = m.V @ Rm.T; m.N = m.N @ Rm.T
    return out


def flow_tf(m):
    Vv = m.V; m.V = np.stack([XCART + Vv[:, 1], YE - Vv[:, 0], V.SIGN_Z0 + Vv[:, 2]], -1)
    Nn = m.N; m.N = np.stack([Nn[..., 1], -Nn[..., 0], Nn[..., 2]], -1)
    return m


def cutP(m): return m ^ P.box(-900.0, 900.0, YCUT, 900.0, -3000.0, 3000.0)
def unit_fixed(c=False):
    """the unloader, same shape in both versions. Port: stands and tie bars in crane red-orange. BOARD B is a stand-in (copy of the board, 16 higher)."""
    k = cutP if c else (lambda m: m); fr = "p_crane" if PORT else "u_stand"
    ms = [(P.ROOM_STAND, fr), (P.WALL_STAND, fr), (P.TOWER, "u_stand"), (P.TIES, fr), (P.RODS, "steel"), (P.COLLARS, "u_dark"), (P.MOTOR, "u_dark"),
          (GB.SLED, "u_bay"), (GB.FOOT, "u_bay"), (GB.FAN1, "u_dark"), (GB.PCB, "t_green"), (GB.PCB.translate((0.0, 0.0, 16.0)), "t_green"), (M6.cleats(True), "cleat")]
    return [W_(D.M(k(m), c_)) for m, c_ in ms if not k(m).is_empty()]


def drop_near(ms):
    """cut-away of a painted mesh: triangles nearer the camera than the cut plane are left out"""
    out = []
    for m in ms:
        keep = m.V[m.F].mean(1)[:, 1] >= YCUT; q = Mesh(m.V, m.F[keep], N=m.N[keep], C=m.C[keep])
        for a in ("spec", "shin", "alpha", "tag"): setattr(q, a, getattr(m, a)[keep])
        out.append(q)
    return out


def rock_meshes():
    """mountain cover: Glacier Mountain C, the print model, built by ../glacier_mountain_C/mc_model.py build() (base shell, two scree fans,
    long and short flank) and painted by ../glacier_mountain_C/mc_draw.py paint() (rock, dark wash, snow, scree). Read only.
    Each solid is simplified to 0.1 mm for rendering. Cached in the frame folder."""
    f = FR_DIR + "/_cover_C.pkl"
    if os.path.exists(f): return pickle.load(open(f, "rb"))
    sys.path.insert(0, DC + "/glacier_mountain_C")
    import mc_model as MCM, mc_draw as MCD
    Bd = MCM.build(); ms = [W_(MCD.paint(Bd["shell"].simplify(0.1), "paint", "rock"))]
    for a_ in Bd["add"]: ms.append(W_(MCD.paint(a_["m"].simplify(0.1), "paint", a_["kind"])))
    os.makedirs(FR_DIR, exist_ok=True); pickle.dump(ms, open(f, "wb")); return ms


def gondola_meshes(c=False):
    HOLES = union([rod_z(7.0, H.XW + XP, s_ * YP, H.Z0_TOP - 16.0, H.Z0_TOP + 9.0) for s_ in (1, -1)])      # two peg holes in the floor, 14 across (picture only)
    """white and blue ski gondola on the cart hanger, as v2, without the roof arm"""
    out = []
    for m, c_ in H.gondola(H.Z0_TOP):
        b = m.bounding_box()
        if b[4] - b[1] < 13.0 and b[5] > H.Z0_TOP + 95.0: continue                          # roof arm: dropped by the owner
        m = m - HOLES
        if c: m = cutP(m)
        if not m.is_empty(): out.append(D.M(m, c_))
    return out


def cart_hardware():
    out = []
    for name, grp, kind, x, y, z in L.boxes(H.Z0_TOP + G.ZPC):
        if grp != "cart" or kind in ("basket", "can", "foam"): continue
        if kind == "wheel": out.append(cyl((x[0], (y[0] + y[1]) / 2, (z[0] + z[1]) / 2), (x[1], (y[0] + y[1]) / 2, (z[0] + z[1]) / 2), (y[1] - y[0]) / 2, "black", n=16))
        else: out.append(rbox(x[0], x[1], y[0], y[1], z[0], z[1], D.KIND.get(kind, "print")))
    return out


def cart_all(c=False): return (MS(container(), c, CART0) if PORT else gondola_meshes(c)) + cart_hardware()


def elevator_cart():
    return [rbox(V.EX0 + 8, V.EX0 + 102, YE - 66, YE + 66, -5, 0, "cartw"), rbox(V.EX0 + 8, V.EX0 + 102, YE - 71, YE - 66, -5, 95, "cartw"), rbox(V.EX0 + 8, V.EX0 + 102, YE + 66, YE + 71, -5, 95, "cartw")]


Y0R, Y1R = SC.Y_SIDE, 2700.0
GRP = {}
def build():
    if GRP: return GRP
    st = V.room_shell(Y0R - 12, Y1R, 3900, ceiling=False, side_wall=Y0R)
    st += V.fridge_A() + V.elevator(sign=None, cart_z=None)
    st += SC.shelf(Y0R, Y1R) + SC.loading_ramp() + SC.side_wall_portal() + SC.order_station()
    st += lift_fixed()
    for p in C.station(C.ZB_TOP):                                             # top sensor brackets only: the pick-up pair gives way to the catcher
        if p["grp"] == "light" or p["m"].is_empty() or p["name"] == "lamp": continue
        st.append(D.M(p["m"], p["mat"]))
    st += [flow_tf(D.M(FM.tray(), "f_white")), flow_tf(D.M(FM.face_dark(), "f_navy"))] + [flow_tf(D.M(c, "f_white")) for c in FM.clips()]
    if PORT:
        pm = port_meshes(); cov, cov_c = pm["lift"], pm["lift_c"]
        GRP.update(scen=pack(pm["scen"]), scen_c=pack(pm["scen_c"]))
    else:
        cov = rock_meshes(); cov_c = drop_near(rock_meshes())
    pl_r, pl_w = ("p_haz", "p_haz") if PORT else ("u_room", "u_wall")
    cat, bar = catcher(); cat_c, bar_c = catcher(True)
    GRP.update(static=pack(st), ceiling=pack([V.person(650.0, 620.0)]),
               shed=pack(SD.shed()), unit=pack(unit_fixed()), unit_c=pack(unit_fixed(True)), cover=pack(cov), cover_c=pack(cov_c),
               letters=pack([flow_tf(D.M(FM.face_white(), "f_white"))]), board=pack(SC.station_board()), plug=pack([W_(D.M(GB.PLUG, "u_stand"))]),
               room=pack([W_(D.M(P.r_at(0.0), pl_r))]), wallc=pack([W_(D.M(P.w_at(0.0), pl_w))]), room_c=pack([W_(D.M(cutP(P.r_at(0.0)), pl_r))]), wallc_c=pack([W_(D.M(cutP(P.w_at(0.0)), pl_w))]),
               ecart=pack(elevator_cart()), train=pack(train_meshes()), can=pack(can_meshes()), cart=pack(cart_all()), cart_c=pack(cart_all(True)),
               catch=pack(cat), catch_c=pack(cat_c), bar=pack(bar), bar_c=pack(bar_c), hand=pack(hand_meshes()))
    return GRP


# ---------------- words that differ between the two versions ----------------
WD = dict(place="Port of Vancouver", at="at the port", cart="container cart", Cart="Container", cover="container block cover") if PORT else \
     dict(place="Glacier Station", at="at Glacier Station", cart="gondola", Cart="Gondola", cover="mountain cover")

# ---------------- timeline (illustrative times, not the firmware's). The same in both versions ----------------
SEG = [("wide_order", 1.5), ("wide_lift", 1.7), ("load", 1.5), ("run", 2.1), ("cover", 2.6), ("close", 1.5), ("roll", 1.2), ("hold", 0.6), ("descend", 2.4), ("pegs", 2.6), ("rise", 1.3),
       ("ready", 0.9), ("hand", 1.5), ("clear", 1.3)]
T0 = {}; _t = 0.0
for _n, _d in SEG: T0[_n] = (_t, _d); _t += _d
TOTAL = _t; NF = int(round(TOTAL * FPS))
ORDER = [n for n, _ in SEG]
CAM_WIDE = ((3300.0, 350.0, 1950.0), (0.0, -300.0, 1400.0), 45.0)
CAM_PANEL = ((1750.0, -120.0, 1560.0), (300.0, -540.0, 1470.0), 40.0)
CAM_ETOP = ((1900.0, -150.0, 2420.0), (250.0, -500.0, 2330.0), 40.0)
CAM_LOAD = ((1150.0, -1250.0, 2900.0), (215.0, -470.0, 2430.0), 27.0)
CAM_STN = ((330.0, -370.0, 2960.0), (165.0, 0.0, 2440.0), 30.0)
CAM_COV = ((760.0, -330.0, 2570.0), (215.0, 10.0, 2492.0), 33.0)
CAM_CUT = ((350.0, -440.0, 2545.0), (112.0, 0.0, 2443.0), 24.0)
CAM_BELOW = ((800.0, -380.0, 2150.0), (95.0, 0.0, 2270.0), 27.0)
UCUT = 0.17
CAM_PICK = ((880.0, -430.0, 1430.0), (135.0, 20.0, 1090.0), 28.0)
CAM_BCUT = ((205.0, -330.0, 1128.0), (128.0, 0.0, 1084.0), 34.0)
STEP = dict(wide_order=1, wide_lift=2, load=3, run=4, cover=5, close=5, roll=5, hold=5, descend=6, pegs=7, rise=8, ready=8, hand=8, clear=8)
NSTEP = 8
COVER_LIFT = 115.0
CAP = dict(wide_order=("Order placed", "A beer is ordered at the order station. FLOW panel blue, light bar dim white: idle."),
           wide_lift=("Can goes up the elevator", "The elevator cart lifts a can to the train shelf. FLOW panel white while the cart moves."),
           load=("Loaded on the train", "At the elevator top the can rolls down the loader ramp onto the flat car."),
           run=("Train runs to the unloader", "The train runs through the snow shed and stops " + ("under the gantry frames of the port." if PORT else "inside Glacier Station. Mountain shown see-through.")),
           cover=("Top cover", "The %s sits over the unloader. It lifts straight off as one piece: mechanism and boards are under it." % WD["cover"]),
           close=("Unload " + WD["at"], "Cut-away view, cover see-through. The two plates close under the can and lift it off the flat car."),
           roll=("Unload " + WD["at"], "Cut-away view. The can rolls over the wall-side plate and into the %s." % WD["cart"]),
           hold=("Unload " + WD["at"], "Cut-away view. The can blocks the top beam: the %s is loaded." % WD["cart"]),
           descend=(WD["Cart"] + " lowers", "The %s lowers 1350 on the C-beam lift and slows near the bottom. Light bar red: keep clear." % WD["cart"]),
           pegs=("Pegs push the can out", "Cut-away view. Over the last 15 of travel two pegs come up through the floor holes. The can rolls over the lip into the tray."),
           rise=("Take your beer", "The can has stopped in the tray. The empty %s goes back up. Light bar still red." % WD["cart"]),
           ready=("Take your beer", "Light bar green: the can is ready to take. It blocks the bin beam."),
           hand=("Take your beer", "A hand takes the can from the tray."),
           clear=("Take your beer", "Bin beam clear. The light bar goes back to dim white. FLOW panel blue after the hold time."))
SEE = 0.22


def state(i):
    t = (i + 0.5) / FPS; seg = SEG[-1][0]
    for n, d in SEG:
        if T0[n][0] <= t < T0[n][0] + d: seg = n; break
    u = min(max((t - T0[seg][0]) / T0[seg][1], 0.0), 1.0); k = ORDER.index(seg)
    S = dict(t=t, seg=seg, u=u, cam=CAM_WIDE, alpha=1.0, train=YE, travel=0.0, can=None, dz=0.0, flow="blue", bar="idle", hand=None, gcan=False, bcan=False, ecart=CART_TOP, wide=False, count=None,
             cut=False, gcut=False, bcut=False, cov=0.0)
    S["step"] = STEP[seg]; S["title"], S["text"] = CAP[seg]
    cm = lambda a, b, v: (lerp(a[0], b[0], v), lerp(a[1], b[1], v), float(lerp(a[2], b[2], v)))
    after = lambda n: k > ORDER.index(n)
    # elevator cart and the can on it
    if seg == "wide_order": S["ecart"] = CART_LOW; S["wide"] = True; S["can"] = (XCART, YE, CART_LOW + R); S["cam"] = cm(CAM_WIDE, CAM_PANEL, ease((u - 0.30) / 0.65))
    elif seg == "wide_lift":
        S["ecart"] = CART_LOW + (CART_TOP - CART_LOW) * ease(u / 0.92); S["wide"] = True; S["flow"] = "white"; S["can"] = (XCART, YE, S["ecart"] + R); S["cam"] = cm(CAM_PANEL, CAM_ETOP, ease((u - 0.30) / 0.62))
    elif seg == "load":
        S["cam"] = CAM_LOAD; x, z = load_path(ease((u - 0.18) / 0.62)); S["can"] = (x, YE, z)
    # train
    if seg == "run":
        S["train"] = YE * (1 - ease(u / 0.92)); S["cam"] = cm(CAM_LOAD, CAM_STN, ease((u - 0.10) / 0.80))
        S["can"] = (XT, S["train"], ZR + LM.CZ); S["alpha"] = 1.0 if PORT else 1.0 - (1.0 - 0.40) * ease((u - 0.45) / 0.35)
    elif after("run"): S["train"] = 0.0
    # cover and camera at the unloader
    if seg == "cover": S["cam"] = CAM_COV; S["cov"] = COVER_LIFT * ease((u - 0.30) / 0.42); S["can"] = (XT, 0.0, ZR + LM.CZ)
    elif seg in ("close", "roll", "hold"): S["alpha"] = SEE; S["cam"] = CAM_CUT; S["cut"] = S["gcut"] = True
    elif seg == "descend":
        S["alpha"] = SEE; S["cut"] = S["gcut"] = u < UCUT                       # hard cut from the cut-away above the shelf to a camera below it
        S["cam"] = CAM_CUT if u < UCUT else cm(CAM_BELOW, CAM_PICK, ease((u - UCUT) / (0.90 - UCUT)))
    elif seg == "pegs": S["cam"] = CAM_BCUT; S["gcut"] = S["bcut"] = True
    elif seg in ("ready", "rise", "hand", "clear"): S["cam"] = CAM_PICK
    # plates
    if seg == "close": S["travel"] = TRO * ease(u / 0.95) if u < 0.95 else TRO
    elif seg == "roll": S["travel"] = TRO + (LM.STROKE - TRO) * min(u / 0.25, 1.0)
    elif seg == "hold": S["travel"] = LM.STROKE
    elif seg == "descend": S["travel"] = LM.STROKE * (1 - ease(u / 0.35))
    # cart on the wall lift
    UP, UR = 0.56, 0.90                                                         # pegs: cart at the bottom stop, can at rest in the tray
    UTIP = 0.06 + (UP - 0.06) * (1 - (PTOP - H_TIP) / APPROACH)                 # the can is on top of the lip
    if seg == "descend": S["dz"] = -(TRAVEL - APPROACH) * ease((u - 0.06) / 0.90)
    elif seg == "pegs": S["dz"] = -TRAVEL + APPROACH * (1 - min(max((u - 0.06) / (UP - 0.06), 0.0), 1.0))
    elif seg == "rise": S["dz"] = -TRAVEL * (1 - ease((u - 0.08) / 0.84))
    # can at the unloader and after
    if seg == "close":
        x, z = can_local(S["travel"]); S["can"] = (XT + x, 0.0, ZR + z)
    elif seg == "roll":
        x, z = can_local(S["travel"], min(u / 0.80, 1.0)); S["can"] = (XT + x, 0.0, ZR + z); S["gcan"] = u >= 0.80
    elif seg in ("hold", "descend"): S["can"] = (CAN_GX, 0.0, CAN_GZ + S["dz"]); S["gcan"] = True
    elif seg == "pegs":
        e = S["dz"] + TRAVEL
        if u < UTIP: x, z = can_bottom(e); S["gcan"] = True
        else: x, z = can_bottom(e, min((u - UTIP) / (UR - UTIP), 1.0))
        S["can"] = (H.XW + x, 0.0, H.Z0_TOP - TRAVEL + z); S["bcan"] = abs(x - XS) < R - 1.0; S["pegh"] = PTOP - e
    elif seg in ("rise", "ready"): S["can"] = tuple(BIN_CAN); S["bcan"] = True
    elif seg == "hand":
        a = ease(u / 0.40); b = ease((u - 0.54) / 0.46); lift = 30.0 * ease((u - 0.42) / 0.12)
        off = np.array([300.0, 40.0, 330.0]) * (1 - a) + np.array([380.0 * b, 30.0 * b, lift + 330.0 * b])
        S["hand"] = tuple(BIN_CAN + off); S["bcan"] = u < 0.50
        S["can"] = tuple(BIN_CAN + (off if u >= 0.40 else 0.0))
    # FLOW panel: green from the light bar turning green until the hold time has run out
    if (seg == "rise" and u >= 0.92) or seg in ("ready", "hand") or (seg == "clear" and u < 0.78): S["flow"] = "green"   # picture only: blue until the light bar turns green
    if seg == "clear" and u < 0.78: S["count"] = 3 - min(int(u / 0.78 * 3), 2)
    # light bar on the tray: red from the cart starting down until it has left upward, green until a moment after the can is taken
    if (seg == "descend" and u > 0.06) or seg == "pegs" or (seg == "rise" and u < 0.92): S["bar"] = "red"
    elif seg in ("rise", "ready") or (seg == "hand" and u < 0.66): S["bar"] = "green"
    # beams: (shown?, blocked?)
    top_blk = (S["gcan"] and S["dz"] > -(R - 1.0)) or (seg == "roll" and math.hypot(S["can"][0] - C.BX, S["can"][2] - C.ZB_TOP) < R - 1.0)
    low = (seg == "descend" and u > 0.5) or after("descend")
    cart_blk = S["can"] is not None and S["gcan"] and math.hypot(S["can"][0] - CB_X, S["can"][2] - CB_Z) < R - 1.0
    S["beams"] = dict(top=(seg in ("close", "roll", "hold") or (seg == "descend" and u < UCUT), top_blk), cart=(low, cart_blk), bottom=(low, S["bcan"]))
    return S


def recolour(pk, rgb_lin, lit):
    q = dict(pk); q["C"] = np.tile(np.asarray(rgb_lin, float), (len(pk["C"]), 1)); q["tag"] = np.full(len(pk["tag"]), 2 if lit else 0, np.int32); return q


def scene(S):
    g = build(); parts = [g["static"]]; c = "_c" if S["cut"] else ""
    if S["wide"]: parts.append(g["ceiling"])
    if not S["cut"]: parts.append(g["shed"])
    parts.append(g["unit" + c])
    if not (S["cut"] or (S["seg"] == "cover" and S["u"] > 0.74)): parts.append(g["plug"])          # window plug of the room tower, taken out at the end of the cover shot
    if PORT: parts.append(g["scen" + c])
    elif S["seg"] != "cover": parts.append(g["board"])                                             # name board: left out of the cover shot, where the frame edge would cut it
    m = dict(g["cover" + c]); m["alpha"] = np.full(len(m["alpha"]), S["alpha"]); parts.append(shifted(m, (0, 0, S["cov"])))
    parts.append(recolour(g["letters"], _s(STATE_RGB[S["flow"]]), True))
    parts.append(shifted(g["room" + c], (-S["travel"], 0, 0))); parts.append(shifted(g["wallc" + c], (S["travel"], 0, 0)))
    parts.append(shifted(g["ecart"], (0, 0, S["ecart"]))); parts.append(shifted(g["train"], (0, S["train"], 0)))
    if S["can"] is not None: parts.append(shifted(g["can"], S["can"]))
    parts.append(shifted(g["cart_c" if S["gcut"] else "cart"], (0, 0, S["dz"])))
    b = "_c" if S["bcut"] else ""
    parts.append(g["catch" + b]); parts.append(recolour(g["bar" + b], _s(BAR_RGB[S["bar"]]), S["bar"] != "idle"))
    if S["hand"] is not None: parts.append(shifted(g["hand"], S["hand"]))
    return join(parts)


# ---------------- 2D ----------------
def tag(dr, cam, p3, dxy, text, f, fill=INK, bg=(255, 255, 255)):
    p = cam.project([p3])[0][0]
    if not (10 < p[0] < MW - 10 and 10 < p[1] < MH - 10): return
    ax, ay = MX + p[0], MY + p[1]; tw = dr.textlength(text, font=f); th = f.size + 4
    tx = min(max(ax + dxy[0], MX + 6), MX + MW - tw - 12); ty = min(max(ay + dxy[1], MY + 6), MY + MH - th - 10)
    cx = min(max(ax, tx), tx + tw); cy = ty - 3 if ay < ty else ty + th + 2
    dr.line((ax, ay, cx, cy), fill=(255, 255, 255), width=4); dr.line((ax, ay, cx, cy), fill=INK, width=2)
    dr.ellipse((ax - 4, ay - 4, ax + 4, ay + 4), fill=(255, 255, 255), outline=INK, width=2)
    dr.rounded_rectangle((tx - 6, ty - 4, tx + tw + 6, ty + th + 2), 5, fill=bg, outline=INK, width=1); dr.text((tx, ty), text, font=f, fill=fill)


def wrap(dr, x, y, text, f, maxw, fill=INK, gap=4):
    line = ""
    for w in text.split():
        if dr.textlength((line + " " + w).strip(), font=f) > maxw: dr.text((x, y), line, font=f, fill=fill); y += f.size + gap; line = w
        else: line = (line + " " + w).strip()
    if line: dr.text((x, y), line, font=f, fill=fill); y += f.size + gap
    return y


IN_W, IN_H = 176, 132
def flow_inset(state_):
    """small close-up of the FLOW panel in one colour state, rendered once and kept in the frame folder"""
    f = FR_DIR + "/_flow_%s.png" % state_
    if os.path.exists(f): return Image.open(f).convert("RGB")
    g = build(); sc = join([g["static"], recolour(g["letters"], _s(STATE_RGB[state_]), True)])
    cam = Camera((1250.0, -400.0, 1530.0), (410.0, -612.0, 1488.0), 17.0, IN_W, IN_H)
    im = to_pil(render(sc, cam, ss=3, ao_scale=30, shadow_res=1500, shadow_box=((-12, 600), (-1100, -100), (1000, 2000)), light=(0.55, 0.50, 0.75), **BG)); im.save(f); return im


BEAM_RED = (240, 25, 25)
def draw_beam(dr, cam, bx, zb, y_tip, blocked):
    """thin red dashed line along the can axis. Emitter on the -y side. Blocked: the line stops at the can end."""
    ye = -A.CAN_L / 2 if blocked else y_tip
    (a, b), d = cam.project([(bx, -y_tip, zb), (bx, ye, zb)])
    if d.min() < 50 or min(a[0], b[0]) < 4 or max(a[0], b[0]) > MW - 4 or min(a[1], b[1]) < 4 or max(a[1], b[1]) > MH - 4: return
    a = a + (MX, MY); b = b + (MX, MY); n = max(int(np.linalg.norm(b - a) / 7), 3)
    for k in range(0, n, 2):
        p = a + (b - a) * k / n; q = a + (b - a) * min(k + 1, n) / n; dr.line((p[0], p[1], q[0], q[1]), fill=BEAM_RED, width=2)
    dr.ellipse((a[0] - 3, a[1] - 3, a[0] + 3, a[1] + 3), fill=BEAM_RED)
    if blocked: dr.line((b[0] - 4, b[1] - 4, b[0] + 4, b[1] + 4), fill=BEAM_RED, width=2); dr.line((b[0] - 4, b[1] + 4, b[0] + 4, b[1] - 4), fill=BEAM_RED, width=2)
    else: dr.ellipse((b[0] - 3, b[1] - 3, b[0] + 3, b[1] + 3), fill=BEAM_RED)


FLOW_TXT = dict(blue="blue, idle", white="white, cart moving", green="green, beer ready")
BAR_TXT = dict(idle="dim white, idle", red="RED, keep clear", green="GREEN, take the can")
BAR_8 = dict(idle=(214, 214, 208), red=(235, 30, 22), green=(40, 215, 90))
def status_panel(dr, S):
    x0, y0, w, h = W - 262, MY + MH + 4, 256, 78
    dr.rounded_rectangle((x0, y0, x0 + w, y0 + h), 8, fill=(255, 255, 255), outline=INK, width=1)
    f = font(12); fb = font(12, True); y = y0 + 3; dy = 14.6
    dr.text((x0 + 8, y), "FLOW panel", font=fb, fill=INK); dr.ellipse((x0 + 100, y + 1, x0 + 112, y + 13), fill=srgb8(_s(STATE_RGB[S["flow"]])), outline=INK); dr.text((x0 + 119, y), FLOW_TXT[S["flow"]], font=f, fill=INK); y += dy
    dr.text((x0 + 8, y), "Light bar", font=fb, fill=INK); dr.rounded_rectangle((x0 + 92, y + 2, x0 + 114, y + 12), 3, fill=BAR_8[S["bar"]], outline=INK)
    dr.text((x0 + 119, y), BAR_TXT[S["bar"]], font=f if S["bar"] == "idle" else fb, fill=INK if S["bar"] == "idle" else ((190, 20, 20) if S["bar"] == "red" else (0, 130, 50))); y += dy
    for lab, key in (("Top beam", "top"), ("Cart beam", "cart"), ("Bin beam", "bottom")):
        blk = S["beams"][key][1]
        dr.text((x0 + 8, y), lab, font=fb, fill=INK)
        for k in range(3): dr.line((x0 + 96 + k * 6, y + 8, x0 + 99 + k * 6, y + 8), fill=BEAM_RED, width=2)
        dr.text((x0 + 119, y), "BLOCKED by the can" if blk else "clear", font=fb if blk else f, fill=(190, 20, 20) if blk else INK); y += dy


def compose(i, fast=False):
    S = state(i); sc = scene(S)
    eye, tgt, fov = S["cam"]; cam = Camera(eye, tgt, fov, MW, MH)
    if S["wide"]: sb = ((-12, 1500), (Y0R, Y1R), (-10, V.CEIL)); lt = (0.55, 0.50, 0.75); sres = 3000
    else: sb = ((-10, 470), (min(tgt[1], eye[1]) - 450, tgt[1] + 420), (tgt[2] - 520, min(tgt[2] + 380, 2760))); lt = (0.55, -0.30, 0.78); sres = 2200
    pic = to_pil(render(sc, cam, ss=1 if fast else 2, ao_scale=30, shadow_res=1000 if fast else sres, shadow_box=sb, light=lt, **BG))
    im = Image.new("RGB", (W, HT), (255, 255, 255)); dr = ImageDraw.Draw(im)
    dr.text((10, 5), "Beer delivery: %s version" % ("PORT" if PORT else "MOUNTAIN"), font=font(21, True), fill=BLUE)
    dr.text((470, 3), "Concept animation, model only. Nothing built or tested. Times are for the picture.", font=font(13, True), fill=REDT)
    dr.text((470, 18), "Red dashed line = infrared sensor beam. It is invisible in real life.", font=font(13), fill=REDT)
    im.paste(pic, (MX, MY))
    seg, u = S["seg"], S["u"]; f = font(15, True)
    if S["beams"]["top"][0]: draw_beam(dr, cam, C.BX, C.ZB_TOP, C.LED_TIP, S["beams"]["top"][1])
    if S["beams"]["cart"][0]: draw_beam(dr, cam, CB_X, CB_Z, YA0, S["beams"]["cart"][1])
    if S["beams"]["bottom"][0]: draw_beam(dr, cam, BIN_BX, BIN_BZ, YA0, S["beams"]["bottom"][1])
    zb0 = H.Z0_TOP - TRAVEL                                                    # cart floor line at the bottom stop
    ctop = ROOF_TOP if PORT else 78.0
    if seg == "wide_order" and u < 0.34:
        tag(dr, cam, (V.EX1 + 25, YE - 60, V.SIGN_Z0 + 110), (-250, 30), "Elevator with the FLOW panel", f); tag(dr, cam, (300, V.YF + 20, 500), (-200, 60), "Fridge", f)
        tag(dr, cam, (XT + 140, 60, ZR + 60), (60, -48), WD["place"], f); tag(dr, cam, (XT + 50, -350, ZR + 90), (-90, -52), "Snow shed", f)
        tag(dr, cam, (80, 0, 1800), (50, 30), "Wall lift with the " + WD["cart"], f); tag(dr, cam, (BIN_BX + 30, 0, BIN_BZ - 30), (-250, 70), "Pick-up tray with light bar", f); tag(dr, cam, (30, 330, 1330), (60, 120), "Order station", f)
    if seg == "wide_order" and u > 0.9: tag(dr, cam, (V.EX1 + 25, YE - 80, V.SIGN_Z0 + 110), (-240, -90), "FLOW panel: blue, idle", f)
    if seg == "wide_lift" and u < 0.4: tag(dr, cam, (V.EX1 + 25, YE - 80, V.SIGN_Z0 + 110), (-260, -90), "FLOW panel: white, cart moving", f)
    if seg == "wide_lift": tag(dr, cam, (V.EX1, YE - 70, S["ecart"] + 40), (-200, 40), "Cart with the can", f, fill=(255, 255, 255), bg=BLUE)
    if seg == "load":
        tag(dr, cam, (250, YE - 40, ZR + 20), (-190, 90), "Loader ramp", f); tag(dr, cam, (V.EX0 + 55, YE - 80, ZR + 150), (-200, -60), "Elevator top", f)
        tag(dr, cam, (XT + 40, -350, ZR + 135), (-120, -90), "Short snow shed, 290", f); tag(dr, cam, (XT + XO, -40, ZR + 128), (0, -60), WD["place"], f)
    if seg == "run" and u > 0.75 and PORT:
        tag(dr, cam, (XT - 20, -YO, ZR + 124), (-190, -70), "gantry frame", f); tag(dr, cam, (XT + XO + 8, 40, ZR + 119), (30, -60), "yard crane on the container block", f)
    if seg == "run" and u > 0.75 and not PORT: tag(dr, cam, (XT + 90, 60, ZR + 125), (30, -60), "mountain cover, see-through here", f)
    if seg == "cover":
        if u < 0.28: tag(dr, cam, (XT + XO, 30, ZR + 70), (60, 120), WD["cover"] + ", in place", f)
        elif u < 0.72: tag(dr, cam, (XT + XO, 30, ZR + 70 + S["cov"]), (60, 60), "lifts straight off, no wires to it", f)
        else:
            tag(dr, cam, (XT + 133, -20, ZR + 12), (40, 110), "window plug out: boards in the room tower", f); tag(dr, cam, (XT + 76, -60, ZR + 100), (-330, -40), "unloader: rods, carriages, two plates", f)
            tag(dr, cam, (XT + XO, 30, ZR + 70 + S["cov"]), (60, 30), WD["cover"] + ", lifted off", f)
    if seg == "close":
        tag(dr, cam, (XT + LM.XR0 - S["travel"] + 30, YCUT, ZR + 24), (60, 110), "room-side plate", f); tag(dr, cam, (XT + LM.XW0 + S["travel"] - 14, YCUT, ZR + 21), (-150, 120), "wall-side plate", f)
        tag(dr, cam, (C.BX, -85, C.ZB_TOP + 6), (-230, -90), "top sensor bracket", f); tag(dr, cam, (H.XW + 40, YCUT, H.Z0_TOP + ctop), (40, -70), WD["cart"], f)
    if seg == "descend" and u > 0.86: tag(dr, cam, (H.XW + 159, 0, zb0 + ZK - 8), (60, 90), "light bar red: keep clear", f, fill=(255, 255, 255), bg=(190, 20, 20))
    if seg == "pegs":
        if u > 0.45: tag(dr, cam, (H.XW + XP, -YP, zb0 + PTOP - 2), (-330, 130), "M5 peg with dome nut (one of two)", f)
        if u < 0.5: tag(dr, cam, (H.XW + XL + 1, YCUT, zb0 + S["dz"] + TRAVEL + ZL), (30, 135), "lip", f)
        tag(dr, cam, (H.XW + 150, YCUT, zb0 + 8), (40, 110), "tray with stop", f)
        if u < 0.5: tag(dr, cam, (H.XW + 40, YCUT, zb0 + S["dz"] + TRAVEL + ctop), (60, -60), WD["cart"] + ", lowering slowly", f)
    if seg == "rise": tag(dr, cam, (H.XW + 159, 30, zb0 + ZK - 8), (60, 90), "light bar red: keep clear", f, fill=(255, 255, 255), bg=(190, 20, 20))
    if seg == "ready":
        tag(dr, cam, (H.XW + 159, 30, zb0 + ZK - 8), (60, 90), "light bar green: take the can", f, fill=(255, 255, 255), bg=(0, 130, 50))
        tag(dr, cam, (H.XW + 146, YO_T + 28, zb0 + 44), (30, -110), "STOP button", f); tag(dr, cam, (H.XW + 125, -YO_T, zb0 + 40), (-300, 60), "solid cheek, bin beam sensor inside", f)
        tag(dr, cam, (H.XW + G.XC, -YO_T, zb0 + 40), (-300, -60), "arm post, cart-empty beam", f)
    yb = MY + MH - 12
    if seg == "descend" and UCUT < u < 0.86:
        txt = "can at %.2f m" % ((CAN_GZ + S["dz"]) / 1000); dr.rounded_rectangle((MX + 12, yb - 30, MX + 150, yb), 8, fill=(255, 255, 255), outline=INK, width=1); dr.text((MX + 22, yb - 24), txt, font=font(16, True), fill=INK)
    if S["count"] is not None:
        dr.rounded_rectangle((MX + 12, yb - 50, MX + 236, yb), 8, fill=(255, 255, 255), outline=INK, width=1)
        dr.text((MX + 22, yb - 46), "Beam clear, hold time: %d" % S["count"], font=font(16, True), fill=INK); dr.text((MX + 22, yb - 23), "shown faster than real time", font=font(13), fill=INK)
    if seg == "clear" and S["count"] is None:
        dr.rounded_rectangle((MX + 12, yb - 34, MX + 330, yb), 8, fill=BLUE); dr.text((MX + 22, yb - 28), "Delivered. Ready for the next order.", font=font(17, True), fill=(255, 255, 255))
    if not S["wide"]:
        x0, y0 = MX + 10, MY + 10
        dr.rounded_rectangle((x0 - 3, y0 - 3, x0 + IN_W + 3, y0 + IN_H + 23), 6, fill=(255, 255, 255), outline=INK, width=1); im.paste(flow_inset(S["flow"]), (x0, y0))
        dr.text((x0 + 3, y0 + IN_H + 3), "FLOW panel: " + S["flow"], font=font(14, True), fill=INK)
    dr.rectangle((MX, MY, MX + MW - 1, MY + MH - 1), outline=(90, 98, 110), width=2)
    by = MY + MH + 6
    dr.rounded_rectangle((6, by, 84, by + 72), 10, fill=BLUE); dr.text((14, by + 4), "STEP", font=font(14, True), fill=(255, 255, 255))
    dr.text((14, by + 19), "%d" % S["step"], font=font(46, True), fill=(255, 255, 255)); dr.text((46, by + 41), "of %d" % NSTEP, font=font(14, True), fill=(255, 255, 255))
    dr.text((96, by + 2), S["title"], font=font(23, True), fill=BLUE); wrap(dr, 96, by + 31, S["text"], font(17), W - 96 - 274)
    status_panel(dr, S)
    dr.rectangle((0, HT - 4, int(W * (i + 1) / NF), HT - 1), fill=BLUE)
    return im


def render_frame(a):
    import time
    i, fast = a if isinstance(a, tuple) else (a, False)
    build(); t = time.time(); compose(i, fast).save(FR_DIR + "/f%04d.png" % i); return i, round(time.time() - t, 1)


# ---------------- GIF and storyboard ----------------
FIXED = [srgb8(_s(STATE_RGB[c])) for c in STATE_RGB] + list(BAR_8.values()) + [srgb8(_s(BAR_RGB["red"])), srgb8(_s(BAR_RGB["green"])), BEAM_RED, (190, 20, 20), (0, 130, 50), BLUE, (255, 255, 255), INK, REDT]
def write_gif(fr, path, colours=255):
    """frames (same size, RGB) to one looping GIF: one palette for all frames, pixels that do not change are left transparent"""
    w, h = fr[0].size; samp = fr[::5]; cols = 8; rows = (len(samp) + cols - 1) // cols
    mos = Image.new("RGB", (cols * (w // 2), rows * (h // 2)))
    for k, s in enumerate(samp): mos.paste(s.resize((w // 2, h // 2), Image.BILINEAR), ((k % cols) * (w // 2), (k // cols) * (h // 2)))
    nq = colours - len(FIXED)
    base = mos.quantize(nq, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).getpalette()[:nq * 3]
    plist = base + [v for c in FIXED for v in c] + [255, 0, 255] * (256 - colours)
    pal = Image.new("P", (1, 1)); pal.putpalette(plist)
    out = []; prev = None
    for f in fr:
        q = np.array(f.quantize(palette=pal, dither=Image.Dither.NONE)); d = q.copy()
        if prev is not None: d[q == prev] = 255
        prev = q; im = Image.fromarray(d, "P"); im.putpalette(plist); out.append(im)
    n = len(fr); dur = [int(round(1000 / FPS / 10.0)) * 10] * n; dur[-1] = 1000
    out[0].save(path, save_all=True, append_images=out[1:], duration=dur, loop=0, transparency=255, disposal=1, optimize=False)
    g = Image.open(path); bad = 0
    for k in (0, n // 3, n // 2, n - 1):
        g.seek(k); a = np.asarray(g.convert("RGB"), int); b = np.asarray(fr[k].quantize(palette=pal, dither=Image.Dither.NONE).convert("RGB"), int); bad = max(bad, int(np.abs(a - b).max()))
    print(os.path.basename(path), n, "frames", round(sum(dur) / 1000.0, 1), "s", round(os.path.getsize(path) / 1e6, 2), "MB; frame time", dur[0], "ms; decode check, largest difference:", bad, "frames in file:", g.n_frames, flush=True)


def frames_of(theme): return [Image.open(HERE + "/_frames_%s/f%04d.png" % (theme, i)).convert("RGB") for i in range(NF)]
def build_gif(): write_gif(frames_of(THEME), HERE + "/unloader_animation_%s.gif" % THEME)


def side_by_side(sw=640):
    """port on the left, mountain on the right, the same frame number in both halves"""
    sh = int(round(sw * HT / W)); top = 26; fb = font(17, True); out = []
    A_, B_ = frames_of("port"), frames_of("mountain")
    for a, b in zip(A_, B_):
        im = Image.new("RGB", (2 * sw + 6, top + sh), (255, 255, 255)); dr = ImageDraw.Draw(im)
        dr.rectangle((0, 0, sw, top - 1), fill=(190, 60, 20)); dr.rectangle((sw + 6, 0, 2 * sw + 6, top - 1), fill=BLUE)
        dr.text((10, 3), "A  PORT version", font=fb, fill=(255, 255, 255)); dr.text((sw + 16, 3), "B  MOUNTAIN version", font=fb, fill=(255, 255, 255))
        im.paste(a.resize((sw, sh), Image.LANCZOS), (0, top)); im.paste(b.resize((sw, sh), Image.LANCZOS), (sw + 6, top)); out.append(im)
    write_gif(out, HERE + "/unloader_animation_side_by_side.gif")


STORY = [("wide_order", 0.6, "1  Order placed. Panel blue, light bar dim white"), ("run", 0.93, "4  Train stops at the unloader"), ("cover", 0.12, "5  Top cover in place"),
         ("cover", 0.92, "5  Cover lifted off: mechanism and boards"), ("close", 0.9, "5  Plates lift the can off the car"), ("roll", 0.5, "5  Can rolls into the " + WD["cart"]),
         ("descend", 0.97, "6  %s near the bottom, light bar red" % WD["Cart"]), ("pegs", 0.93, "7  Pegs up through the floor, can in the tray"),
         ("ready", 0.6, "8  %s gone back up, light bar green" % WD["Cart"]), ("hand", 0.48, "8  A hand takes the can")]
def frame_of(seg, u): return min(int((T0[seg][0] + u * T0[seg][1]) * FPS), NF - 1)
def storyboard():
    cols, sw = 2, 1000; sh = int(sw * HT / W); rows = (len(STORY) + cols - 1) // cols; top = 84
    im = Image.new("RGB", (cols * sw + (cols + 1) * 12, top + rows * (sh + 48) + 10), (255, 255, 255)); dr = ImageDraw.Draw(im)
    dr.text((14, 8), "Beer delivery, full unloader concept animation, %s version: storyboard" % THEME, font=font(36, True), fill=BLUE)
    dr.text((14, 52), "Frames of unloader_animation_%s.gif. Concept, model only. Nothing built or tested. The sensor beams are infrared and invisible in real life." % THEME, font=font(18), fill=REDT)
    for k, (seg, u, lab) in enumerate(STORY):
        i = frame_of(seg, u); f = Image.open(FR_DIR + "/f%04d.png" % i).convert("RGB").resize((sw, sh), Image.LANCZOS)
        x = 12 + (k % cols) * (sw + 12); y = top + (k // cols) * (sh + 48)
        dr.text((x, y), "%s   (frame %d, %.1f s)" % (lab, i, i / FPS), font=font(25, True), fill=INK); im.paste(f, (x, y + 36)); dr.rectangle((x, y + 36, x + sw, y + 36 + sh), outline=(90, 98, 110), width=2)
    im.save(HERE + "/storyboard_%s.png" % THEME); print("storyboard_%s.png" % THEME, im.size)


def prep():
    os.makedirs(FR_DIR, exist_ok=True)
    port_meshes() if PORT else rock_meshes()
    [flow_inset(k) for k in STATE_RGB]


if __name__ == "__main__":
    a = [v for v in sys.argv[1:] if v not in ("port", "mountain", "mtn")] or ["info"]
    from multiprocessing import Pool
    if a[0] == "still":
        import time
        t = time.time(); fast = "fast" in a; prep()
        ids = [frame_of(v.split(":")[0], float(v.split(":")[1])) if ":" in v else int(v) for v in a[1:] if v != "fast"]
        with Pool(min(len(ids), 6)) as pool: print(pool.map(render_frame, [(i, fast) for i in ids]), [state(i)["seg"] for i in ids], round(time.time() - t, 1), "s")
    elif a[0] == "all":
        prep()
        todo = [i for i in range(NF) if "redo" in a or not os.path.exists(FR_DIR + "/f%04d.png" % i)]
        with Pool(int(a[1]) if len(a) > 1 and a[1].isdigit() else 6) as pool:
            for k, (i, dt) in enumerate(pool.imap_unordered(render_frame, todo)):
                if k % 20 == 0: print(THEME, "done", k + 1, "of", len(todo), "frame", i, dt, "s", flush=True)
        build_gif(); storyboard()
    elif a[0] == "gif":
        build_gif(); storyboard()
    elif a[0] == "sbs":
        side_by_side(int(a[1]) if len(a) > 1 else 640)
    elif a[0] == "info":
        print(THEME, NF, TOTAL, T0)
        print("touch, tip", H_TOUCH, H_TIP, "ZF0", ZF0, "ZL", ZL, "bin can", BIN_CAN)
