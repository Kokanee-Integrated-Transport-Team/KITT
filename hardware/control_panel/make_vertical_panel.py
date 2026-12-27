"""In-line wall panel for the train control electronics, printed in two halves.
Every device stands with its long edge vertical and its connector edge facing down to the gutter.

Left to right: power board, EX-CSB1, Arduino Mega + sensor shield, Raspberry Pi 5 (CanaKit Turbine case).
One 15 V supply enters through the left gland plate (barrel jack, switch) and feeds the power board (inline fuse), which
supplies the EX-CSB1 and a 5 V 5.5 A regulator (Pololu D36V50F5) for the Pi. Wiring gutter along the
bottom with two screw-on gland plates; knock-outs in the right end and the back. Lid halves held by
magnets and locked with one screw each. The halves join with a floor splice plate and two screws through
the seam columns.

Dimensions used (sources in README.md): EX-CSB1 PCB 65.9 x 52.9 mm, 4 x M2 holes (DCC-EX KiCad file);
Mega 2560 101.6 x 53.34 mm, 6 holes (Arduino CAD); Pi 5 case 95.3 x 63.5 x 31.8 mm (measured);
D36V50F5 25.4 mm square, 3 x M2 holes (Pololu).
Run with manifold3d, trimesh, numpy, matplotlib:  python make_inline_panel.py
"""
import os, importlib.util
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("panel", os.path.join(HERE, "make_panel.py"))
panel = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(panel)
rrect, cyl, box, ext, text_cs, save = panel.rrect, panel.cyl, panel.box, panel.ext, panel.text_cs, panel.save
from manifold3d import Manifold, CrossSection

# ---------------- Settings ----------------
W, H = 337.0, 165.0          # outside size (13.3 x 6.5 in)
RAD, PT, WALL = 8.0, 4.0, 2.4
INNER_H = 50.0               # wall height above the back face
LID_T, FIT = 3.0, 0.3
SEAM_X = -24.5               # the two printed halves meet here (left 144 mm, right 193 mm)
IX, IY = W / 2 - WALL, H / 2 - WALL      # 166.1, 80.1
RIM = PT + INNER_H
M2_TAP, M3_TAP, M3_CLEAR = 1.6, 2.5, 3.4
MAG_D, MAG_T, MAG_FIT = 8.0, 3.0, 0.2
BOSS_D, BOSS_H = 7.0, 3.0
COL = 16.0                   # corner column size
SCOL = 12.0                  # seam column half-width (each side of the seam)
ROW_Y = 10.0                 # device row centre line
GRID_X = [x for x in np.arange(-162.5, 163.0, 25.0)]
GRID_Y = [ROW_Y - 25.0, ROW_Y, ROW_Y + 25.0]
TRAYS = {"tray_power": (-137.5, ROW_Y), "tray_ex_csb1": (-62.5, ROW_Y),
         "tray_mega": (12.5, ROW_Y), "tray_pi5": (112.5, ROW_Y)}
TRAY_ROT = {"tray_power": 0, "tray_ex_csb1": 90, "tray_mega": 90, "tray_pi5": 90}   # long edge vertical
GUTTER = (-IY, -50.0)
GLANDS = {"left": (-145.0, -50.0), "right": (0.0, 140.0)}   # bottom-wall openings (x from, x to)
GLAND_Z = (12.0, 44.0)       # above the back face
LABEL_FONT = panel.FONT

# EX-CSB1 holes from the DCC-EX KiCad board file, origin top-left, y down (mm)
CSB_PCB = (65.9, 52.9)
CSB_HOLES = [(3.0, 2.9), (56.0, 6.4), (56.0, 24.9), (17.0, 45.9)]
# Pololu D36V50F5: 25.4 mm square, holes 2.2 mm from the edges (bottom-left, bottom-right, top-right)
POL = 25.4
POL_HOLES = [(2.2, 2.2), (23.2, 2.2), (23.2, 23.2)]


def end_cols():
    """(sx, sy, x-range, y-range) for the four end corner columns."""
    out = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            out.append((sx, sy, sorted((sx * (IX - COL), sx * (IX + 0.1))), sorted((sy * (IY - COL), sy * (IY + 0.1)))))
    return out

def magnet_points():
    """All magnet centres (box and lid), 4 per half."""
    pts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            pts.append((sx * (IX - 6), sy * (IY - 6)))
            pts.append((SEAM_X - sx * 6.5, sy * (IY - 6)))
    return pts

def lock_points():
    return [(sx * (IX - 6), -(IY - 13)) for sx in (-1, 1)]

def horiz_x(r, x0, length, y, z):
    return Manifold.cylinder(length, r, r, 32).rotate((0, 90, 0)).translate((x0, y, z))


# ---------------- Full box (split into halves at the end) ----------------
def full_box():
    b = ext(rrect(W, H, RAD), 0, RIM) - ext(rrect(2 * IX, 2 * IY, RAD - WALL), PT, RIM)
    clip = ext(rrect(W - 0.1, H - 0.1, RAD), 0, RIM)
    for sx, sy, xr, yr in end_cols():
        b += box(xr[0], xr[1], yr[0], yr[1], PT - 0.1, RIM) ^ clip
    # seam column at the top (full height), seam bridge at the bottom (upper 14 mm only, with a 45 degree
    # wedge under it so it prints without support and leaves the gutter open)
    b += box(SEAM_X - SCOL, SEAM_X + SCOL, IY - 12, IY + 0.1, PT - 0.1, RIM)     # 12 deep: clears the Mega tray
    bridge_top = box(SEAM_X - SCOL, SEAM_X + SCOL, -IY - 0.1, -IY + 12, RIM - 14, RIM)
    bridge_foot = box(SEAM_X - SCOL, SEAM_X + SCOL, -IY - 0.1, -IY + 0.5, RIM - 26, RIM - 14)
    b += Manifold.batch_hull([bridge_top, bridge_foot])
    # magnets (1 mm deeper than the magnet; the lid magnet stands 1 mm proud) and lid lock pilots
    for x, y in magnet_points():
        b -= cyl(MAG_D / 2 + MAG_FIT / 2, RIM - MAG_T - 1.0, MAG_T + 1.1, x, y)
    for x, y in lock_points():
        b -= cyl(M3_TAP / 2, RIM - 14, 14.1, x, y)
    # tray grid bosses
    for x in GRID_X:
        for y in GRID_Y:
            b += cyl(BOSS_D / 2, PT - 0.1, BOSS_H + 0.1, x, y)
            b -= cyl(M3_TAP / 2, PT - 2.5, BOSS_H + 2.6, x, y)
    # splice plate bosses across the seam, in the gutter
    for x in (SEAM_X - 10, SEAM_X + 10):
        for y in (-72.0, -58.0):
            b += cyl(BOSS_D / 2, PT - 0.1, BOSS_H + 0.1, x, y)
            b -= cyl(M3_TAP / 2, PT - 2.5, BOSS_H + 2.6, x, y)
    # gland openings in the bottom wall with screw blocks either side (pilots along y)
    z0, z1 = PT + GLAND_Z[0], PT + GLAND_Z[1]
    for xa, xb in GLANDS.values():
        for xs, sgn in ((xa, -1), (xb, 1)):
            b += box(*sorted((xs + sgn * 1, xs + sgn * 10)), -IY - 0.1, -IY + 9, PT - 0.1, z1 + 6)
            for z in (z0 + 4, z1 - 4):
                b -= Manifold.cylinder(12, M3_TAP / 2, M3_TAP / 2).rotate((-90, 0, 0)).translate((xs + sgn * 5.5, -H / 2 - 1, z))
        b -= box(xa, xb, -H / 2 - 1, -IY + 0.5, z0, z1)
    # end knock-outs, both ends (0.6 mm skin outside): 20.5 mm round and a 42 x 12 mm slot.
    # The power entry (barrel jack, switch) is on the left gland plate.
    zc = PT + INNER_H / 2
    for sx in (-1, 1):
        xa, xb = sorted((sx * (W / 2 - 0.6), sx * (IX - 1)))
        b -= horiz_x(10.25, xa, xb - xa, ROW_Y + 20, zc)
        slot = CrossSection.batch_hull([CrossSection.circle(6.0).translate((0.0, y)) for y in (ROW_Y - 35, ROW_Y - 5)])
        b -= slot.extrude(xb - xa).rotate((0, 90, 0)).translate((xa, 0, zc))
    # back knock-out for wires through the wall (gutter, right half), 0.6 mm skin on the wall side
    b -= box(70, 130, GUTTER[0] + 4, GUTTER[0] + 22, 0.6, PT + 0.1)
    # wall fixings: keyholes above the device row, countersunk holes in the gutter
    for x in (-137.5, -62.5, 112.5):
        b -= cyl(4.6, -1, PT + 2, x, IY - 9)
        b -= box(x - 2.1, x + 2.1, IY - 9, IY - 3, -1, PT + 2)
    for x in (-110.0, 60.0, 140.0):
        b -= cyl(2.2, -1, PT + 2, x, -65.0)
        b -= cyl(2.2, PT - 2.0, 2.01, x, -65.0, r2=4.4)
    # vents in the top wall (warm air out)
    for x in np.arange(-160, 161, 8):
        if abs(x - SEAM_X) < SCOL + 3 or abs(x) > IX - COL - 3:
            continue
        b -= box(x - 1.5, x + 1.5, IY - 1, H / 2 + 1, PT + 14, RIM - 8)
    # seam joint screws (along x): through the top column and the bottom bridge
    for y, z in ((IY - 6, PT + INNER_H / 2), (-IY + 6, RIM - 7)):
        b -= horiz_x(M3_CLEAR / 2, SEAM_X - SCOL - 1, SCOL + 1, y, z)    # clearance in the left half
        b -= horiz_x(3.2, SEAM_X - SCOL - 1, 4, y, z)                      # counterbore for the head
        b -= horiz_x(M3_TAP / 2, SEAM_X, SCOL - 2, y, z)                  # pilot in the right half
    return b

def split(m):
    big = 1000.0
    left = m ^ box(-big, SEAM_X, -big, big, -big, big)
    right = m ^ box(SEAM_X, big, -big, big, -big, big)
    return left, right


# ---------------- Lid (front face down; mirrored in x) ----------------
def full_lid():
    l = ext(rrect(W, H, RAD), 0, LID_T)
    lo, loy = IX - FIT, IY - FIT
    ring = ext(rrect(2 * lo, 2 * loy, RAD - WALL - FIT) - rrect(2 * lo - 3.2, 2 * loy - 3.2, RAD - WALL - FIT - 1.6), LID_T - 0.1, 4.1)
    # clear the columns, seam column and bridge, and the gland screw blocks
    for sx, sy, xr, yr in end_cols():
        ring -= box(-xr[1] - 1, -xr[0] + 1, yr[0] - 1, yr[1] + 1, 0, 20)
    ring -= box(-SEAM_X - SCOL - 1, -SEAM_X + SCOL + 1, -IY - 1, IY + 1, 0, 20)
    for xa, xb in GLANDS.values():
        for xs, sgn in ((xa, -1), (xb, 1)):
            a, b2 = sorted((xs + sgn * 0, xs + sgn * 11))
            ring -= box(-b2, -a, -IY - 1, -IY + 10, 0, 20)
    l += ring
    for x, y in magnet_points():
        l -= cyl(MAG_D / 2 + MAG_FIT / 2, LID_T - 1.8, 2.0, -x, y)
    for x, y in lock_points():
        l -= cyl(M3_CLEAR / 2, -1, LID_T + 2, -x, y)
        l -= cyl(3.4, -0.01, 1.8, -x, y, r2=M3_CLEAR / 2)
    # 40 mm fan grille over the EX-CSB1 (fan inside the lid, 32 mm hole spacing)
    fx, fy = -TRAYS["tray_ex_csb1"][0], TRAYS["tray_ex_csb1"][1]
    g = cyl(19, -1, LID_T + 2, fx, fy)
    for x in np.arange(-16, 17, 6):
        g -= box(fx + x - 1, fx + x + 1, fy - 20, fy + 20, -2, LID_T + 3)
    l -= g
    for sx in (-1, 1):
        for sy in (-1, 1):
            l -= cyl(M3_CLEAR / 2, -1, LID_T + 2, fx + sx * 16, fy + sy * 16)
    # vents over the Pi case and the power board
    for key, half_w, half_h in (("tray_pi5", 24, 34), ("tray_power", 12, 22)):
        px, py = -TRAYS[key][0], TRAYS[key][1]
        for x in np.arange(-half_w, half_w + 1, 8):
            l -= box(px + x - 1.5, px + x + 1.5, py - half_h, py + half_h, -1, LID_T + 1)
    # labels in the gutter band (blue inlay)
    txt = None
    for s, key in (("POWER", "tray_power"), ("COMMAND STATION", "tray_ex_csb1"), ("CONTROLLER", "tray_mega"),
                   ("RASPBERRY PI", "tray_pi5")):
        t = text_cs(s, LABEL_FONT, 5.0, -TRAYS[key][0], -64.0, gap=0.7, mirror=True)
        txt = t if txt is None else txt + t
    l -= ext(txt, -0.01, 0.61)
    return l, ext(txt, 0, 0.6)

def split_lid(m):
    big = 1000.0          # lid is mirrored: the seam is at x = -SEAM_X
    right_half = m ^ box(-big, -SEAM_X, -big, big, -big, big)    # becomes the right half when turned over
    left_half = m ^ box(-SEAM_X, big, -big, big, -big, big)
    return left_half, right_half


# ---------------- Trays ----------------
def tray_csb_m2():
    """EX-CSB1 on four M2 standoffs at the KiCad hole positions; jack and track terminals face left."""
    t = panel.tray_base(80.0, 64.0, cut=(34.0, 22.0))
    cx, cy = CSB_PCB[0] / 2, CSB_PCB[1] / 2
    for u, v in CSB_HOLES:
        x, y = u - cx, cy - v
        t += cyl(2.6, panel.TRAY_T - 0.1, 8.1, x, y)
        t -= cyl(M2_TAP / 2, panel.TRAY_T, 9, x, y)
    return t

def tray_power():
    """Pololu D36V50F5 on three M2 standoffs (top), four M3 pilots for a terminal block or lever
    connector carrier (bottom), zip-tie slots for the leads and an inline blade fuse holder."""
    t = panel.tray_base(50.0, 70.0)
    ox, oy = -POL / 2, 10.0 - POL / 2 + 6
    for u, v in POL_HOLES:
        t += cyl(2.6, panel.TRAY_T - 0.1, 6.1, ox + u, oy + v)
        t -= cyl(M2_TAP / 2, panel.TRAY_T, 7, ox + u, oy + v)
    for x in (-10.0, 10.0):
        for y in (-14.0, -4.0):
            t += cyl(3.0, panel.TRAY_T - 0.1, 4.1, x, y)
            t -= cyl(M3_TAP / 2, panel.TRAY_T, 5, x, y)
    for y in (-30.0, 32.0):
        for x in (-12.0, 12.0):
            t -= box(x - 1, x + 1, y - 2, y + 2, -1, panel.TRAY_T + 1)
    return t

def splice_plate():
    p = ext(rrect(28.0, 26.0, 3), 0, 3.0)
    for x in (-10.0, 10.0):
        for y in (-7.0, 7.0):
            p -= cyl(M3_CLEAR / 2, -1, 5, x, y)
    return p


# ---------------- Gland plates (outer face down) ----------------
def gland_plate(xa, xb, holes):
    w = (xb - xa) + 18
    hgt = GLAND_Z[1] - GLAND_Z[0] + 12
    p = ext(rrect(w, hgt, 3), 0, 3.0)
    cxm = (xa + xb) / 2
    for xs in (xa - 5.5, xb + 5.5):
        for y in (-(GLAND_Z[1] - GLAND_Z[0]) / 2 + 4, (GLAND_Z[1] - GLAND_Z[0]) / 2 - 4):
            p -= cyl(M3_CLEAR / 2, -1, 5, xs - cxm, y)
    for kind, x in holes:
        if kind == "rocker":      # E-Switch RA11131121 cut-out 19.40 x 13.10, cut fully through
            p -= box(x - 9.7, x + 9.7, -6.55, 6.55, -1, 5)
            continue
        if kind == "jack":        # panel-mount 2.1 x 5.5 barrel jack, 8.0 mm hole, cut fully through
            p -= cyl(4.0, -1, 5, x, 0)
            continue
        if kind == "slot":
            k = CrossSection.batch_hull([CrossSection.circle(5.0).translate((x + d, 0)) for d in (-25.0, 25.0)])
        else:
            k = CrossSection.circle(kind / 2, 64).translate((x, 0))
        p -= k.extrude(3.0).translate((0, 0, 0.6))      # 0.6 mm knock-out skin on the outer face
    return p


if __name__ == "__main__":
    out = os.path.join(HERE, "stl_vertical")
    os.makedirs(out, exist_ok=True)
    panel.HERE = out
    os.chdir(out)
    bl, br = split(full_box())
    save(bl, "box_left.stl")
    save(br, "box_right.stl")
    lid, txt = full_lid()
    ll, lr = split_lid(lid)
    tl, tr = split_lid(txt)
    save(ll, "lid_left.stl"); save(tl, "lid_left_labels.stl")
    save(lr, "lid_right.stl"); save(tr, "lid_right_labels.stl")
    # trays are saved in their installed orientation (long edge along y); they print flat as saved
    save(tray_power(), "tray_power.stl")
    save(tray_csb_m2().rotate((0, 0, TRAY_ROT["tray_ex_csb1"])), "tray_ex_csb1.stl")
    save(panel.tray_mega().rotate((0, 0, TRAY_ROT["tray_mega"])), "tray_mega.stl")
    save(panel.tray_pi().rotate((0, 0, TRAY_ROT["tray_pi5"])), "tray_pi5.stl")
    save(splice_plate(), "splice_plate.stl")
    xa, xb = GLANDS["left"]
    # power entry plate: barrel jack, rocker switch, 2 x M16 for the track outputs
    save(gland_plate(xa, xb, [("jack", -35.0), ("rocker", -10.0), (16.5, 15.0), (16.5, 37.0)]), "gland_plate_left.stl")
    xa, xb = GLANDS["right"]
    save(gland_plate(xa, xb, [(20.5, -55.0), (20.5, -28.0), ("slot", 5.0), (16.5, 42.0), (16.5, 62.0)]),
         "gland_plate_right.stl")
