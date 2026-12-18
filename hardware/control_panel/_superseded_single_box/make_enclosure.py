"""One wall enclosure for the train control electronics: EX-CSB1, Arduino Mega + sensor shield,
Raspberry Pi 5 in its CanaKit Turbine case, plus a spare area for a future board or power supply.

Electrical-enclosure layout: a back box fixed to the wall that the wires enter (screw-on gland plate
along the bottom, knock-outs in both sides, a knock-out in the back for a hole in the wall), and a flat
lid held by magnets and locked with two screws. Inside, a 25 mm grid of M3 bosses takes the device trays.
Run with manifold3d, trimesh, numpy, matplotlib:  python make_enclosure.py
All sizes in mm; every part is saved in its print orientation (stl folder).
"""
import os, importlib.util
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("panel", os.path.join(HERE, "make_panel.py"))
panel = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(panel)          # helpers (rrect, cyl, box, ext, text_cs, save) and the three trays
rrect, cyl, box, ext, text_cs, save = panel.rrect, panel.cyl, panel.box, panel.ext, panel.text_cs, panel.save
from manifold3d import Manifold, CrossSection

# ---------------- Settings ----------------
W, H = 222.0, 206.0     # outside width and height of the box and lid (8.7 x 8.1 in)
RAD = 8.0
PT = 4.0                # back thickness
WALL = 2.4
INNER_H = 50.0          # box wall height above the back face (Pi case top is 43.8 above it)
LID_T = 3.0
FIT = 0.3
M3_TAP, M3_CLEAR = 2.5, 3.4
MAG_D, MAG_T, MAG_FIT = 8.0, 3.0, 0.2
BOSS_D, BOSS_H = 7.0, 3.0
IX, IY = W / 2 - WALL, H / 2 - WALL          # inside half sizes (108.6, 100.6)
COL = 18.0                                   # corner column size
GRID_X = [-100.0, -75.0, -50.0, -25.0, 0.0, 25.0, 50.0, 75.0, 100.0]
GRID_Y = [-50.0, -25.0, 0.0, 25.0, 50.0, 75.0]   # y = -75 row left out: that is the wiring gutter
# Device trays (centres on grid points; each tray screws on with M3 at +/-25 mm from its centre)
TRAYS = {"tray_mega": (-50.0, 50.0), "tray_ex_csb1": (50.0, 50.0), "tray_pi5": (-50.0, -25.0)}
SPARE = (50.0, -25.0)                        # free area for a future board or power supply
GUTTER_Y = (-IY, -62.0)                      # wiring gutter along the bottom, above the gland plate
GLAND_X, GLAND_Z = 78.0, (12.0, 44.0)        # gland opening: x +/-78, z 12 to 44 above the wall side
LABEL_FONT = panel.FONT

def corner_cols():
    out = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            out.append((sx, sy, sorted((sx * (IX - COL), sx * (IX + 0.1))), sorted((sy * (IY - COL), sy * (IY + 0.1)))))
    return out

def mag_xy(sx, sy):
    return sx * (IX - 6), sy * (IY - 6)

def lock_xy(sx):
    return sx * (IX - 13), -(IY - 6)


# ---------------- Back box (wall side down, open toward the lid) ----------------
def back_box():
    zt = PT + INNER_H
    b = ext(rrect(W, H, RAD), 0, zt) - ext(rrect(2 * IX, 2 * IY, RAD - WALL), PT, zt)
    # corner columns: magnet at the rim; the two bottom ones also take the lid lock screws
    for sx, sy, xr, yr in corner_cols():
        col = box(xr[0], xr[1], yr[0], yr[1], PT - 0.1, zt) ^ ext(rrect(W - 0.1, H - 0.1, RAD), 0, zt)
        b += col
        mx, my = mag_xy(sx, sy)
        # 1 mm deeper than the magnet: the lid magnet stands 1 mm proud of the lid and meets it
        b -= cyl(MAG_D / 2 + MAG_FIT / 2, zt - MAG_T - 1.0, MAG_T + 1.1, mx, my)
        if sy < 0:
            lx, ly = lock_xy(sx)
            b -= cyl(M3_TAP / 2, zt - 14, 14.1, lx, ly)
    # tray grid bosses
    for x in GRID_X:
        for y in GRID_Y:
            b += cyl(BOSS_D / 2, PT - 0.1, BOSS_H + 0.1, x, y)
            b -= cyl(M3_TAP / 2, PT - 2.5, BOSS_H + 2.6, x, y)
    # gland plate opening in the bottom wall, with 4 screw blocks (pilots run along y)
    z0, z1 = PT + GLAND_Z[0], PT + GLAND_Z[1]
    for sx in (-1, 1):
        xa, xb = sorted((sx * (GLAND_X + 1), sx * (GLAND_X + 10)))
        b += box(xa, xb, -IY - 0.1, -IY + 9, PT - 0.1, z1 + 6)
    b -= box(-GLAND_X, GLAND_X, -H / 2 - 1, -IY + 0.5, z0, z1)
    for sx in (-1, 1):
        for z in (z0 + 4, z1 - 4):
            x = sx * (GLAND_X + 5.5)
            b -= Manifold.cylinder(12, M3_TAP / 2, M3_TAP / 2).rotate((-90, 0, 0)).translate((x, -H / 2 - 1, z))
    # side knock-outs (0.6 mm skin left on the outside): one round 20.5 mm, one 30 x 12 mm slot each side
    for sx in (-1, 1):
        xo, xi = sx * (W / 2 - 0.6), sx * (IX - 1)
        xa, xb = sorted((xo, xi))
        zc = PT + 26
        b -= Manifold.cylinder(abs(xb - xa), 10.25, 10.25, 64).rotate((0, 90, 0)).translate((xa, -45.0, zc))
        slot = CrossSection.batch_hull([CrossSection.circle(6.0).translate((0.0, y)) for y in (5.0, 35.0)])
        b -= slot.extrude(abs(xb - xa)).rotate((0, 90, 0)).translate((xa, 0, zc))
    # back knock-out for wiring through the wall: 120 x 20 mm in the gutter, 0.6 mm skin on the wall side
    b -= box(-60, 60, GUTTER_Y[0] + 3, GUTTER_Y[0] + 23, 0.6, PT + 0.1)
    # wall fixings: keyholes at the top, countersunk holes at the bottom (inside the gutter)
    for x in (-62.5, 62.5):
        b -= cyl(4.6, -1, PT + 2, x, 90.0)
        b -= box(x - 2.1, x + 2.1, 90.0, 96.0, -1, PT + 2)
    for x in (-75.0, 75.0):
        b -= cyl(2.2, -1, PT + 2, x, -78.0)
        b -= cyl(2.2, PT - 2.0, 2.01, x, -78.0, r2=4.4)
    # vents in the top wall (air out high); air comes in through the gland plate slots and lid vents
    for x in np.arange(-88, 89, 8):
        b -= box(x - 1.5, x + 1.5, IY - 1, H / 2 + 1, PT + 14, PT + INNER_H - 8)
    return b


# ---------------- Gland plate (outer face down) ----------------
GP_W, GP_H, GP_T = 2 * GLAND_X + 18, GLAND_Z[1] - GLAND_Z[0] + 12, 3.0   # top edge flush with the box rim
def gland_plate():
    p = ext(rrect(GP_W, GP_H, 3), 0, GP_T)
    # screw holes line up with the box pilots (x +/-(GLAND_X + 5.5), 4 mm in from the opening edges)
    for sx in (-1, 1):
        for y in (-(GLAND_Z[1] - GLAND_Z[0]) / 2 + 4, (GLAND_Z[1] - GLAND_Z[0]) / 2 - 4):
            p -= cyl(M3_CLEAR / 2, -1, GP_T + 2, sx * (GLAND_X + 5.5), y)
    # knock-outs, 0.6 mm skin on the outer face: 2 x 20.5 mm (M20 gland / 1/2 in grommet),
    # 2 x 16.5 mm (M16 gland), and a 60 x 10 mm slot for a bundle of sensor wires
    kos = [CrossSection.circle(10.25, 64).translate((x, 0)) for x in (-60.0, -32.0)] + \
          [CrossSection.circle(8.25, 64).translate((x, 0)) for x in (32.0, 56.0)] + \
          [CrossSection.batch_hull([CrossSection.circle(5.0).translate((x, 0)) for x in (-12.0, 12.0)])]
    for k in kos:
        p -= k.extrude(GP_T).translate((0, 0, 0.6))
    return p


# ---------------- Lid (front face down) ----------------
def lid():
    l = ext(rrect(W, H, RAD), 0, LID_T)
    # locating lip inside the box walls, broken at the corner columns
    lo = IX - FIT
    loy = IY - FIT
    ring = ext(rrect(2 * lo, 2 * loy, RAD - WALL - FIT) - rrect(2 * lo - 3.2, 2 * loy - 3.2, RAD - WALL - FIT - 1.6), LID_T - 0.1, 4.1)
    for sx, sy, xr, yr in corner_cols():
        ring -= box(xr[0] - 1, xr[1] + 1, yr[0] - 1, yr[1] + 1, 0, 20)
    for sx in (-1, 1):   # clear the gland plate screw blocks
        xa, xb = sorted((sx * GLAND_X, sx * (GLAND_X + 11)))
        ring -= box(xa, xb, -IY - 1, -IY + 10, 0, 20)
    l += ring
    # magnets (pockets in the inside face, 1.2 mm skin on the front) and 2 countersunk lock screws
    for sx, sy, xr, yr in corner_cols():
        mx, my = mag_xy(sx, sy)
        l -= cyl(MAG_D / 2 + MAG_FIT / 2, LID_T - 1.8, 2.0, -mx, my)      # lid is mirrored in x (face down)
        if sy < 0:
            lx, ly = lock_xy(sx)
            l -= cyl(M3_CLEAR / 2, -1, LID_T + 2, -lx, ly)
            l -= cyl(3.4, -0.01, 1.8, -lx, ly, r2=M3_CLEAR / 2)
    # 40 mm fan grille over the EX-CSB1 (fan fits inside, 32 mm hole spacing)
    fx, fy = -TRAYS["tray_ex_csb1"][0], TRAYS["tray_ex_csb1"][1]
    g = cyl(19, -1, LID_T + 2, fx, fy)
    for x in np.arange(-16, 17, 6):
        g -= box(fx + x - 1, fx + x + 1, fy - 20, fy + 20, -2, LID_T + 3)
    l -= g
    for sx in (-1, 1):
        for sy in (-1, 1):
            l -= cyl(M3_CLEAR / 2, -1, LID_T + 2, fx + sx * 16, fy + sy * 16)
    # vents over the Pi case fan
    px, py = -TRAYS["tray_pi5"][0], TRAYS["tray_pi5"][1]
    for x in np.arange(-32, 33, 8):
        l -= box(px + x - 1.5, px + x + 1.5, py - 22, py + 22, -1, LID_T + 1)
    # labels (blue inlay), mirrored because the face prints down
    labels = [("CONTROLLER", -50.0, 14.0), ("COMMAND STATION", 50.0, 14.0), ("RASPBERRY PI", -50.0, -66.0),
              ("TRAIN CONTROL", 50.0, -66.0)]
    txt = None
    for s, x, y in labels:
        t = text_cs(s, LABEL_FONT, 5.0, -x, y, gap=0.7, mirror=True)
        txt = t if txt is None else txt + t
    l -= ext(txt, -0.01, 0.61)
    return l, ext(txt, 0, 0.6)


if __name__ == "__main__":
    out = os.path.join(HERE, "stl")
    os.makedirs(out, exist_ok=True)
    panel.HERE = out
    os.chdir(out)
    save(back_box(), "enclosure_back_box.stl")
    save(gland_plate(), "enclosure_gland_plate.stl")
    body, text = lid()
    save(body, "enclosure_lid.stl")
    save(text, "enclosure_lid_labels.stl")
    save(panel.tray_mega(), "tray_mega.stl")
    save(panel.tray_csb(), "tray_ex_csb1.stl")
    save(panel.tray_pi(), "tray_pi5.stl")
    save(panel.clamp_tab(), "clamp_tab.stl")
