"""Modular wall panel for the train control electronics (EX-CSB1, Arduino Mega, Raspberry Pi 5).

Each module is 150 x 150 mm (6 x 6 in): a back plate on the wall, a tray for the device, and a
cover held by magnets and locked with two screws on the underside. Modules join side by side with
dovetail keys; a cable channel runs underneath. Run with manifold3d, trimesh, numpy, matplotlib:
    python make_panel.py
All sizes in mm. Every part is saved in its print orientation.
"""
import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
# reuse the shape helpers from the order station script (rrect, cyl, box, ext, text_cs, save)
_src = open(os.path.join(HERE, "..", "order_station", "make_order_station.py"), encoding="utf-8").read()
exec(_src.split("carrier_pts = ")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", ""))
HERE = os.path.dirname(os.path.abspath(__file__))
from manifold3d import Manifold, CrossSection

def save_here(m, name):
    return save(m, name)

# ---------------- Settings ----------------
S = 150.0          # module size (6 in)
RAD = 8.0          # corner radius
PT = 4.0           # back plate thickness
CH = 52.0          # cover height from the back plate face (5.8 mm over the 31.8 mm Pi case on its tray)
CW = 2.4           # cover wall and front thickness
GRID = [-50.0, -25.0, 0.0, 25.0, 50.0]   # tray screw grid (25 mm pitch)
BOSS_D, BOSS_H = 7.0, 3.0
M3_TAP, M3_CLEAR = 2.5, 3.4
MAG_D, MAG_T, MAG_FIT = 8.0, 3.0, 0.2
MAG_XY = 63.0      # magnet centres at (+/-63, +/-63)
LOCK_X = 40.0      # lock screws on the underside at x = +/-40
TRAY_T = 3.0
FIT = 0.3

EXCSB1 = (69.9, 57.2, 12.7)     # 2.75 x 2.25 x 0.5 in (user measured)
PICASE = (95.3, 63.5, 31.8)     # 3.75 x 2.5 x 1.25 in (user measured)
MEGA = (101.6, 53.3)
# Arduino Mega 2560 R3 mounting holes from the board's lower-left corner (USB/power edge on the left).
# Check against your board before printing the tray.
MEGA_HOLES = [(13.97, 2.54), (15.24, 50.8), (66.04, 7.62), (66.04, 35.56), (90.17, 50.8), (96.52, 2.54)]

FONT = FONT_BOLD


# ---------------- Back plate (wall side down) ----------------
def dovetail(x_edge_sign, y):
    # trapezoid socket at a side edge: 10 mm wide at the edge, 16 mm wide 8 mm in
    e = x_edge_sign * S / 2
    i = x_edge_sign * (S / 2 - 8)
    pts = [(e, y - 5), (e, y + 5), (i, y + 8), (i, y - 8)]
    if x_edge_sign < 0:
        pts = pts[::-1]
    return CrossSection([pts])

def back_plate():
    p = ext(rrect(S, S, RAD), 0, PT)
    # tray grid bosses with M3 pilots
    for x in GRID:
        for y in GRID:
            p += cyl(BOSS_D / 2, PT - 0.1, BOSS_H + 0.1, x, y)
            p -= cyl(M3_TAP / 2, -1, PT + BOSS_H + 2, x, y)
    # magnet pockets in the face
    for sx in (-1, 1):
        for sy in (-1, 1):
            p -= cyl(MAG_D / 2 + MAG_FIT / 2, PT - MAG_T, MAG_T + 0.1, sx * MAG_XY, sy * MAG_XY)
    # locating lips just inside the cover walls (top edge, and left/right lower halves)
    lo = S / 2 - CW - FIT
    p += box(-20, 20, lo - 1.6, lo, PT - 0.1, PT + 3)
    for sx in (-1, 1):
        a, b = sorted((sx * lo, sx * (lo - 1.6)))
        p += box(a, b, -40, -10, PT - 0.1, PT + 3)
    # lock tabs for the two underside screws
    for sx in (-1, 1):
        x = sx * LOCK_X
        p += box(x - 5, x + 5, -lo, -lo + 6, PT - 0.1, PT + 10)
        p -= Manifold.cylinder(14, M3_TAP / 2, M3_TAP / 2).rotate((-90, 0, 0)).translate((x, -lo - 1, PT + 6))
    # dovetail sockets for the joiner keys (left and right edges)
    for sx in (-1, 1):
        for y in (50.0, -50.0):
            p -= dovetail(sx, y).extrude(PT + 2).translate((0, 0, -1))
    # keyholes for wall screws (screw head through the big hole, plate slides down)
    for x in (-37.5, 37.5):
        p -= cyl(4.6, -1, PT + 2, x, 62.0)
        p -= box(x - 2.1, x + 2.1, 62.0, 68.0, -1, PT + 2)
    return p

def joiner_key():
    # bow tie: narrow at the seam between two plates, wide inside each plate
    pts = [(-8, -8), (0, -5), (8, -8), (8, 8), (0, 5), (-8, 8)]
    return CrossSection([pts]).offset(-0.15, 0).extrude(PT - 0.2)


# ---------------- Cover (front face down) ----------------
def cover(label, fan=False, front_vents=False):
    c = ext(rrect(S, S, RAD), 0, CH)
    c -= ext(rrect(S - 2 * CW, S - 2 * CW, RAD - CW), CW, CH)
    # corner columns carrying the magnets at the rim
    for sx in (-1, 1):
        for sy in (-1, 1):
            x0, x1 = sorted((sx * (MAG_XY - 6), sx * (S / 2 - CW + 0.1)))
            y0, y1 = sorted((sy * (MAG_XY - 6), sy * (S / 2 - CW + 0.1)))
            col = box(x0, x1, y0, y1, CW - 0.1, CH)
            col = col ^ ext(rrect(S - 0.1, S - 0.1, RAD), 0, CH)
            c += col
            c -= cyl(MAG_D / 2 + MAG_FIT / 2, CH - MAG_T, MAG_T + 0.1, sx * MAG_XY, sy * MAG_XY)
    # clear the locating lips and lock tabs on the back plate
    # (lips sit inside the walls; nothing to cut). Lock screw holes through the bottom wall:
    for sx in (-1, 1):
        x = sx * LOCK_X
        hole = Manifold.cylinder(CW + 2, M3_CLEAR / 2, M3_CLEAR / 2).rotate((-90, 0, 0)).translate((x, -S / 2 - 1, CH - 6))
        c -= hole
    # vent slots in the top and bottom walls (air in low, out high)
    for ysign in (-1, 1):
        y0 = ysign * S / 2
        for x in np.arange(-56, 57, 8):
            if ysign < 0 and (abs(x) < 22 or abs(abs(x) - LOCK_X) < 7):
                continue
            a, b = sorted((y0, y0 - ysign * (CW + 1)))
            c -= box(x - 1.5, x + 1.5, a - 1, b + 1, 12, 34)
    # cable knock-outs: left/right walls and bottom wall, open at the rim, 0.6 mm skin left outside
    for sx in (-1, 1):
        xo = sx * (S / 2 - 0.6)
        a, b = sorted((xo, sx * (S / 2 - CW - 1)))
        c -= box(a, b, 2, 28, CH - 14, CH + 1)
    c -= box(-15, 15, -S / 2 + 0.6, -S / 2 + CW + 1, CH - 14, CH + 1)
    # front: label engraved 0.6 mm (blue inlay), mirrored because the face prints down
    text = text_cs(label, FONT, 6.0, 0, -60.0, gap=0.9, mirror=True)
    c -= ext(text, -0.01, 0.61)
    if fan:
        # 40 mm fan grille over the board (fan mounts inside, 32 mm hole spacing, M3)
        g = cyl(19, -1, CW + 2, 0, 0)
        for x in np.arange(-16, 17, 6):
            g -= box(x - 1, x + 1, -20, 20, -2, CW + 3)
        c -= g
        for sx in (-1, 1):
            for sy in (-1, 1):
                c -= cyl(M3_CLEAR / 2, -1, CW + 2, sx * 16, sy * 16)
    if front_vents:
        for x in np.arange(-36, 37, 8):
            c -= box(x - 1.5, x + 1.5, -18, 30, -1, CW + 1)
    return c, ext(text, 0, 0.6)


# ---------------- Trays (flat side down; screw to the grid with M3 x 8) ----------------
SCREWS = [(-25.0, -25.0), (25.0, -25.0), (-25.0, 25.0), (25.0, 25.0)]

def tray_base(w, h, cut=None):
    t = ext(rrect(w, h, 4), 0, TRAY_T)
    if cut:
        t -= ext(rrect(cut[0], cut[1], 3), -1, TRAY_T + 2)
    for x, y in SCREWS:
        t -= cyl(M3_CLEAR / 2, -1, TRAY_T + 2, x, y)
    return t

def tray_mega():
    t = tray_base(112, 62)
    ox, oy = -MEGA[0] / 2, -MEGA[1] / 2
    for hx, hy in MEGA_HOLES:
        x, y = ox + hx, oy + hy
        t += cyl(3.0, TRAY_T - 0.1, 8.1, x, y)
        t -= cyl(M3_TAP / 2, TRAY_T, 9, x, y)
    return t

def tray_pi():
    L, Wd, Hh = PICASE
    ow, oh = L + 2 * (0.5 + 2.4), Wd + 2 * (0.5 + 2.4)
    t = tray_base(ow, oh, cut=(76, 36))
    # corner pads lift the case 6 mm so the air from its base vents can escape
    for sx in (-1, 1):
        for sy in (-1, 1):
            t += box(*sorted((sx * (L / 2 - 12), sx * (L / 2 + 0.5))),
                     *sorted((sy * (Wd / 2 - 10), sy * (Wd / 2 + 0.5))), TRAY_T - 0.1, TRAY_T + 6)
            # L-shaped corner walls hold the case in place
            xa, xb = sorted((sx * (L / 2 + 0.5), sx * (L / 2 + 2.9)))
            ya, yb = sorted((sy * (Wd / 2 - 14), sy * (Wd / 2 + 2.9)))
            t += box(xa, xb, ya, yb, TRAY_T - 0.1, TRAY_T + 16)
            xa, xb = sorted((sx * (L / 2 - 18), sx * (L / 2 + 2.9)))
            ya, yb = sorted((sy * (Wd / 2 + 0.5), sy * (Wd / 2 + 2.9)))
            t += box(xa, xb, ya, yb, TRAY_T - 0.1, TRAY_T + 16)
    # strap slots for a hook-and-loop strap over the case
    for x in (-25.0, 25.0):
        for sy in (-1, 1):
            a, b = sorted((sy * (Wd / 2 + 0.6), sy * (Wd / 2 + 2.6)))
            t -= box(x - 10, x + 10, a, b, -1, TRAY_T + 1)
    return t

def tray_csb():
    L, Wd, _ = EXCSB1
    ow, oh = L + 2 * (0.4 + 3), Wd + 2 * (0.4 + 3)
    t = tray_base(ow, oh, cut=(L - 24, Wd - 22))
    post_h = 8.0          # board underside 8 mm above the tray for airflow
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = sx * (L / 2 - 2), sy * (Wd / 2 - 2)
            post = box(cx - 5, cx + 5, cy - 5, cy + 5, TRAY_T - 0.1, TRAY_T + post_h + 1.6 + 2.5)
            # pocket: the board corner sits on a 3 mm ledge and is located by the post
            pocket = box(*sorted((cx - sx * 5.1, sx * (L / 2 + 0.4))), *sorted((cy - sy * 5.1, sy * (Wd / 2 + 0.4))),
                         TRAY_T + post_h, TRAY_T + post_h + 10)
            ledge_keep = box(*sorted((cx - sx * 5.1, cx + sx * 2.0)), *sorted((cy - sy * 5.1, cy + sy * 2.0)),
                             TRAY_T + post_h - 1, TRAY_T + post_h + 0.01)
            t += post - pocket
            t -= cyl(M3_TAP / 2, TRAY_T + post_h - 3, 8, cx + sx * 3.2, cy + sy * 3.2)
    return t

def clamp_tab():
    # screws onto a corner post and overlaps the board corner by 3 mm
    t = ext(rrect(12, 12, 2), 0, 2.0)
    return t - cyl(M3_CLEAR / 2, -1, 4, 2.0, 2.0)


# ---------------- Cable channel (base on the wall) and lid ----------------
def channel():
    w, d = 30.0, 25.0
    c = ext(rrect(S, w, 2), 0, 2.4)
    for sy in (-1, 1):
        a, b = sorted((sy * w / 2, sy * (w / 2 - 2)))
        c += box(-S / 2, S / 2, a, b, 0, d)
        # snap bead on the inside top of each wall
        a2, b2 = sorted((sy * (w / 2 - 2), sy * (w / 2 - 2.6)))
        c += box(-S / 2, S / 2, a2, b2, d - 3, d - 1.5)
    # openings in the top wall under each module's bottom knock-out
    c -= box(-16, 16, w / 2 - 3, w / 2 + 1, 2.4, d + 1)
    # keyholes
    for x in (-50.0, 50.0):
        c -= cyl(4.6, -1, 5, x, 0)
        c -= box(x - 2.1, x + 2.1, 0, 6.5, -1, 5)
    return c

def channel_lid():
    w = 30.0 - 4 - 0.6
    lid = box(-S / 2, S / 2, -15, 15, 0, 2.0)
    for sy in (-1, 1):
        a, b = sorted((sy * w / 2, sy * (w / 2 - 1.6)))
        lid += box(-S / 2 + 1, S / 2 - 1, a, b, 1.9, 6.0)
        # groove that the wall bead clicks into
        a2, b2 = sorted((sy * w / 2 + 0.01, sy * (w / 2 - 0.6)))
        lid -= box(-S / 2, S / 2, a2, b2, 3.0, 4.5)
    return lid


if __name__ == "__main__":
    out = os.path.join(HERE, "stl")
    os.makedirs(out, exist_ok=True)
    os.chdir(out)
    globals()["HERE"] = out
    save(back_plate(), "back_plate.stl")
    save(joiner_key(), "joiner_key.stl")
    for name, label, fan, vents in (("cover_command_station", "COMMAND STATION", True, False),
                                    ("cover_controller", "CONTROLLER", False, False),
                                    ("cover_raspberry_pi", "RASPBERRY PI", False, True)):
        body, text = cover(label, fan, vents)
        save(body, name + ".stl")
        save(text, name + "_label.stl")
    save(tray_csb(), "tray_ex_csb1.stl")
    save(clamp_tab(), "clamp_tab.stl")
    save(tray_mega(), "tray_mega.stl")
    save(tray_pi(), "tray_pi5.stl")
    save(channel(), "cable_channel.stl")
    save(channel_lid(), "cable_channel_lid.stl")
