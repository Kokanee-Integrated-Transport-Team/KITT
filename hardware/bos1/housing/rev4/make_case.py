"""Beer order station (BOS-1), revision 4 (2026-12-19): front plate (spelling corrected), nameplate and back box.
The back box has two USB-C cable openings in the bottom wall, guides and two screw posts for the BOS-1 station
board v1.1 (54 x 46 mm), and magnet pockets 0.5 mm deeper. The light shield, diffuser and reader carrier are made
by make_light_parts.py.

Usage: python make_order_station.py       all parts, 68 mm ring
       python make_order_station.py 72    diffuser for a 72 mm ring only

Run with a Python that has manifold3d, trimesh, numpy and matplotlib:
    python make_order_station.py
STL files are written next to this script. All sizes in mm. Change the settings
below (for example the LED ring diameter) and run again.

Parts (each printed in the orientation it is saved in):
  1_front_plate.stl          white, face down
  1b_front_plate_logo.stl    blue logo inlay for multi-colour printers (same position as the plate)
  2_diffuser.stl             white or clear PETG, face down
  3_reader_carrier.stl       any colour, flat side down
  4_back_box.stl             grey, open side up
  5_nameplate.stl            blue, face down
  5b_nameplate_text.stl      white text inlay for multi-colour printers
"""
import os
import numpy as np
import trimesh
from manifold3d import Manifold, CrossSection, FillRule, set_circular_segments
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

set_circular_segments(96)
import sys
RING_ARG = float(sys.argv[1]) if len(sys.argv) > 1 else None   # LED ring outside diameter
HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = os.environ.get("BOS1_FONTS", os.path.join(HERE, "..", "fonts"))   # folder with D-DINBold.ttf and D-DIN.ttf
FONT_BOLD = os.path.join(BRAND, "D-DINBold.ttf")
FONT_REG = os.path.join(BRAND, "D-DIN.ttf")

# ---------------- Settings ----------------
W, H, R = 90.0, 140.0, 10.0       # plate and box outline
PLATE_T = 4.0                     # front plate thickness
WALL = 2.4                        # back box wall
FLOOR = 3.0                       # back box floor
BOX_D = 40.0                      # back box depth (was 26): clears the 20 mm tall board under the top carrier screw
FIT = 0.3                         # clearance for parts that slide together
ENGRAVE = 0.6                     # logo and text depth

RING_Y = -4.0                     # tap ring centre (below plate centre, leaves room for the logo)
WINDOW_D = 66.4                   # hole in the front plate for the diffuser
TAP_RING_GAP = 0.0                # white gap between the window edge and the blue tap ring (0 = blue bezel on the edge)
TAP_RING_W = 0.0                  # width of the blue tap ring (0 = no ring)
DIFF_RING_W = 2.5                 # blue ring on the outer edge of the diffuser face (0 = none); reprint the diffuser only
LED_RING_OD = RING_ARG or 68.0                # WS2812B 16-LED ring outside diameter (check yours)
LED_PCB_T = 1.6
PN532_W, PN532_H, PN532_T = 42.7, 40.4, 1.6   # PN532 V3 board (check yours)
# Prototype board (40 x 40 mm, 20 mm tall with parts) carrying the ESP32-S3-Zero on sockets.
# Box x/y, origin at the box centre, +y toward the logo. Board outline x -10 to 30, y 26.5 to 66.5.
# Top posts: the board's corner holes. Bottom posts: the end holes of hole row 12, drilled out.
BOARD_POSTS = []                  # no standoffs: the board is held to the floor with 2 mm foam tape
BOARD_POST_D = 6.0
BOARD_STEP = 5.0                  # board underside this far above the floor
BOARD_PILOT, BOARD_PILOT_DEPTH = 1.6, 5.0    # for M2 x 6 mm self-tapping screws
BOARD_OUTLINE = (-10.0, 30.0, 26.5, 66.5)
BOARD_H = 20.0                    # board plus parts, measured up from the board underside
BOARD_T = 1.6

CORNER = (37.0, 62.0)             # front plate to back box fixings, +/- x and y
MAGNETS = True                    # True = front plate held by magnets, False = 4 M3 countersunk screws
MAG_D, MAG_T = 8.0, 3.0           # neodymium disc magnets (8 x 3 mm), 4 in the plate + 4 in the box
MAG_FIT = 0.2                     # pocket clearance; glue the magnets in
MAG_DEEP = 0.5                    # extra depth of the back box pockets: room for glue, the plate still closes flush
# BOS-1 station board v1.1 (54 x 46 mm), parts facing the front plate, USB-C ports at the bottom wall.
PCB_W, PCB_H, PCB_T = 54.0, 46.0, 1.6
PCB_STEP = 4.0                    # board underside above the floor (clears solder joints and wall screw heads)
PCB_GAP = 0.4                     # board bottom edge to the inside of the bottom wall
USB_ZERO_X, USB_ZERO_UP = 4.0, 13.6     # ESP32-S3-Zero USB-C: box x, centre height above the board top (estimate)
USB_PWR_X, USB_PWR_UP = -20.8, 1.6      # board power USB-C (J6)
USB_W = 15.0                      # opening width: passes a USB-C plug with its moulded body
CARRIER_R = 44.0                  # carrier screw radius from the ring centre
LV_SPACING = 83.3                 # single-gang device screw spacing (3-9/32 in)
M3_TAP = 2.5                      # pilot for M3 self-tapping screws into plastic
M3_CLEAR = 3.4

# Diffuser stack (z from the plate front face)
DIFF_FACE = 0.8                   # light passes through this
DIFF_WALL = 1.2
FLANGE_D, FLANGE_T = 72.0, 1.5
SKIRT_ID = LED_RING_OD - 2.0                   # skirt rim presses on the LED ring edge
LED_Z = 11.0                      # LED ring front face (sets the diffusion gap)
CLAMP_T = 2.0


# ---------------- Helpers ----------------
def rrect(w, h, r):
    pts = [CrossSection.circle(r).translate((sx * (w / 2 - r), sy * (h / 2 - r)))
           for sx in (-1, 1) for sy in (-1, 1)]
    return CrossSection.batch_hull(pts)

def ext(cs, z0, h):
    return cs.extrude(h).translate((0, 0, z0))

def cyl(r, z0, h, x=0.0, y=0.0, r2=None):
    return Manifold.cylinder(h, r, r if r2 is None else r2).translate((x, y, z0))

def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))

def text_cs(s, font, cap_h, cx, cy, gap=None, mirror=False):
    """Text as a 2D shape, cap height cap_h, centred on (cx, cy).
    gap = extra space between letters (mm) for spaced lettering."""
    fp = FontProperties(fname=font)
    ref = TextPath((0, 0), "H", size=100, prop=fp).vertices
    k = cap_h / (ref[:, 1].max() - ref[:, 1].min())
    polys, x = [], 0.0
    chars = [s] if gap is None else list(s)
    for ch in chars:
        if ch == " ":
            x += cap_h * 0.5
            continue
        p = TextPath((0, 0), ch, size=100, prop=fp)
        for poly in p.to_polygons(closed_only=True):
            q = np.array(poly) * k
            q[:, 0] += x
            polys.append(q)
        bb = p.get_extents()
        x += (bb.x1 * k if gap is not None else 0) + (gap or 0)
    allp = np.vstack(polys)
    x0, x1 = allp[:, 0].min(), allp[:, 0].max()
    y0, y1 = allp[:, 1].min(), allp[:, 1].max()
    out = []
    for q in polys:
        q = q - [(x0 + x1) / 2, (y0 + y1) / 2]
        if mirror:
            q[:, 0] = -q[:, 0]
            q = q[::-1]
        out.append((q + [cx, cy]).tolist())
    return CrossSection(out, FillRule.EvenOdd)

def save(m, name):
    mesh = m.to_mesh()
    t = trimesh.Trimesh(np.array(mesh.vert_properties)[:, :3], np.array(mesh.tri_verts), process=True)
    path = os.path.join(HERE, name)
    t.export(path)
    bb = t.bounds
    print("%-28s %5.1f x %5.1f x %5.1f mm  watertight=%s  %d triangles" % (
        name, *(bb[1] - bb[0]), t.is_watertight, len(t.faces)))
    return t

carrier_pts = [(CARRIER_R * np.cos(np.radians(a)), RING_Y + CARRIER_R * np.sin(np.radians(a)))
               for a in (90, 210, 330)]


# ---------------- 1. Front plate (face down, front face at z = 0) ----------------
# Seen from the front the plate is mirrored in x, so text is mirrored here.
plate = ext(rrect(W, H, R), 0, PLATE_T)
# alignment lip that sits inside the back box walls
lip_o = W - 2 * WALL - 2 * FIT
lip = ext(rrect(lip_o, H - 2 * WALL - 2 * FIT, R - WALL - FIT)
          - rrect(lip_o - 3.2, H - 2 * WALL - 2 * FIT - 3.2, R - WALL - FIT - 1.6), PLATE_T, 2.5)
POST_R = 5.6 if MAGNETS else 4.6
for sx in (-1, 1):
    for sy in (-1, 1):
        lip -= cyl(POST_R + 0.6, PLATE_T - 0.1, 3, sx * CORNER[0], sy * CORNER[1])
plate += lip
# carrier bosses
boss_top = LED_Z + LED_PCB_T - 0.2   # 0.2 mm squeeze on the LED ring
for x, y in carrier_pts:
    plate += cyl(3.5, PLATE_T, boss_top - PLATE_T, x, y)
    plate -= cyl(M3_TAP / 2, PLATE_T, boss_top, x, y)
# diffuser window, with a 45 degree seat on the back so the diffuser needs no support to print
plate -= cyl(WINDOW_D / 2, -1, PLATE_T + 2, 0, RING_Y)
plate -= cyl(WINDOW_D / 2, 1.0, PLATE_T - 1.0 + 0.01, 0, RING_Y, r2=WINDOW_D / 2 + (PLATE_T - 1.0))
# corner fixings: magnet pockets in the back face (hidden, 1 mm skin on the front),
# or screws countersunk on the front face
for sx in (-1, 1):
    for sy in (-1, 1):
        x, y = sx * CORNER[0], sy * CORNER[1]
        if MAGNETS:
            plate -= cyl(MAG_D / 2 + MAG_FIT / 2, PLATE_T - MAG_T, MAG_T + 0.1, x, y)
        else:
            plate -= cyl(M3_CLEAR / 2, -1, PLATE_T + 4, x, y)
            plate -= cyl(3.3, -0.01, 1.8, x, y, r2=M3_CLEAR / 2)
# logo, top rule and wording (engraved into the front face)
logo = (text_cs("FLOW", FONT_BOLD, 13.0, 0, 50.0, mirror=True)
        + text_cs("ENGINEERING", FONT_REG, 4.2, 0, 38.0, gap=1.25, mirror=True))
rule = CrossSection.square((70, 1.2)).translate((-35, 64.4))
# 4.2 mm caps: largest that fits the plate width with about 6 mm side margins and 0.45 mm between letters
words = text_cs("TAP CARD FOR HAPPINESS", FONT_BOLD, 4.2, 0, -44.0, gap=0.45, mirror=True)
inlay_cs = logo + rule + words
# blue tap ring round the diffuser window (stays clear of ENGINEERING above and the wording below)
if TAP_RING_W > 0:
    r_in = WINDOW_D / 2 + TAP_RING_GAP
    inlay_cs += (CrossSection.circle(r_in + TAP_RING_W, 256) - CrossSection.circle(r_in, 256)).translate((0, RING_Y))
# nameplate is part of the plate: a blue panel with BOS-1 left in the plate colour (one piece, nothing to glue)
NP_W, NP_H, NP_Y = 60.0, 14.0, -57.0
inlay_cs += CrossSection.square((NP_W, NP_H)).translate((-NP_W / 2, NP_Y - NP_H / 2)) - text_cs("BOS-1", FONT_BOLD, 8.0, 0, NP_Y, gap=1.0, mirror=True)
plate -= ext(inlay_cs, -0.01, ENGRAVE + 0.01)
save(plate, "1_front_plate.stl")
save(ext(inlay_cs, 0, ENGRAVE), "1b_front_plate_logo.stl")


# ---------------- 4. Back box (wall side down, open toward the front plate) ----------------
outer = rrect(W, H, R)
inner = rrect(W - 2 * WALL, H - 2 * WALL, R - WALL)
bx = ext(outer, 0, BOX_D) - ext(inner, FLOOR, BOX_D)
for sx in (-1, 1):
    for sy in (-1, 1):
        x, y = sx * CORNER[0], sy * CORNER[1]
        if MAGNETS:
            # post runs up to the rim so its magnet meets the plate magnet face to face
            bx += cyl(POST_R, FLOOR - 0.1, BOX_D - FLOOR + 0.1, x, y)
            bx -= cyl(MAG_D / 2 + MAG_FIT / 2, BOX_D - MAG_T - MAG_DEEP, MAG_T + MAG_DEEP + 0.1, x, y)
        else:
            bx += cyl(POST_R, FLOOR - 0.1, BOX_D - 2.5 - FLOOR + 0.1, x, y)
            bx -= cyl(M3_TAP / 2, 6, BOX_D, x, y)
# pry notch at the bottom edge so the plate can be lifted off with a coin or fingernail
if MAGNETS:
    bx -= box(-5, 5, -H / 2 - 1, -H / 2 + WALL + 1, BOX_D - 1.5, BOX_D + 1)
# cable entry, lined up with a single-gang low-voltage bracket opening
bx -= box(-14, 14, -23, 23, -1, FLOOR + 1)
# screws into a low-voltage bracket (#6-32), countersunk on the inside
for sy in (-1, 1):
    y = sy * LV_SPACING / 2
    bx -= cyl(1.9, -1, FLOOR + 2, 0, y)
    bx -= cyl(1.9, FLOOR - 1.8, 1.81, 0, y, r2=3.9)
# keyholes for plain wall screws or anchors (when there is no bracket)
# (screw heads go through the large hole, then the box slides down onto the slots above them)
for y in (56.0, -56.0):
    bx -= cyl(4.6, -1, FLOOR + 2, 0, y)
    bx -= box(-2.1, 2.1, y, y + 6.5, -1, FLOOR + 2)
# posts for the prototype board (ESP32-S3-Zero on sockets), M2 x 6 mm self-tapping screws
for x, y in BOARD_POSTS:
    bx += cyl(BOARD_POST_D / 2, FLOOR - 0.1, BOARD_STEP + 0.1, x, y)
    if y + BOARD_POST_D / 2 > H / 2 - WALL - 1.0:
        # post nearly touches the top wall: join it to the wall instead of leaving a thin gap
        bx += box(x - BOARD_POST_D / 2, x + BOARD_POST_D / 2, y, H / 2 - WALL + 0.1, FLOOR - 0.1, FLOOR + BOARD_STEP)
    bx -= cyl(BOARD_PILOT / 2, FLOOR + BOARD_STEP - BOARD_PILOT_DEPTH, BOARD_PILOT_DEPTH + 0.1, x, y)
# zip-tie slots beside the cable entry
for sx in (-1, 1):
    bx -= box(sx * 20 - 1, sx * 20 + 1, -5, 5, -1, FLOOR + 1)
# ---- station board v1.1: side rails, top stops and two screw posts ----
px0, px1 = -PCB_W / 2, PCB_W / 2
py0 = -H / 2 + WALL + PCB_GAP
py1 = py0 + PCB_H
zs = FLOOR + PCB_STEP                      # board underside
zt = zs + PCB_T                            # board top
G, LEDGE, GW = 0.25, 1.0, 1.5              # side clearance, ledge under the board edge, guide wall thickness
for sx in (-1, 1):
    xe = sx * PCB_W / 2
    lo, hi = sorted((xe - sx * LEDGE, xe + sx * (G + GW)))
    bx += box(lo, hi, -H / 2 + WALL - 0.1, py1 + G + GW, FLOOR - 0.1, zs)                 # ledge
    lo, hi = sorted((xe + sx * G, xe + sx * (G + GW)))
    bx += box(lo, hi, -H / 2 + WALL - 0.1, py1 + G + GW, zs - 0.1, zt + 0.6)              # side guide
    lo, hi = sorted((xe - sx * 4.0, xe + sx * (G + GW)))
    bx += box(lo, hi, py1 + G, py1 + G + GW, FLOOR - 0.1, zt + 0.6)                      # top stop
PCB_POSTS = [(px0 - 1.9, py1 - 14.0), (px1 + 1.9, py1 - 9.0)]   # M3 screw + washer clamps the board edge
for x, y in PCB_POSTS:
    post = cyl(3.6, FLOOR - 0.1, zt - FLOOR + 0.1, x, y)
    post -= box(px0 - G, px1 + G, y - 5, y + 5, zs, zt + 5)      # flat where the board sits
    bx += post
    bx -= cyl(4.2, zt, 5, x, y)                                  # guide wall cut down so the washer sits flat
    bx -= cyl(M3_TAP / 2, FLOOR + 0.6, zt, x, y)
# ---- USB-C cable openings in the bottom wall ----
# ESP32-S3-Zero port (data to the Pi, or power for now). Tall enough for the Zero on the prototype board as well.
bx -= box(USB_ZERO_X - USB_W / 2, USB_ZERO_X + USB_W / 2, -H / 2 - 1, -H / 2 + WALL + 0.01, zt + USB_ZERO_UP - 9.0, zt + USB_ZERO_UP + 6.0)
# board power port J6 (5 V supply when the station is not powered from the Pi)
bx -= box(USB_PWR_X - USB_W / 2, USB_PWR_X + USB_W / 2, -H / 2 - 1, -H / 2 + WALL + 0.01, zt + USB_PWR_UP - 4.8, zt + USB_PWR_UP + 4.8)
print("board top %.1f mm above the wall face; Zero USB centre %.1f; power USB centre %.1f" % (zt, zt + USB_ZERO_UP, zt + USB_PWR_UP))
save(bx, "4_back_box.stl")


# ---------------- 5. Nameplate (face down) ----------------
np_base = box(-NP_W / 2, NP_W / 2, -NP_H / 2, NP_H / 2, 0, 1.6)
np_text = text_cs("BOS-1", FONT_BOLD, 8.0, 0, 0, gap=1.0, mirror=True)   # one large line; prints cleanly
save(np_base - ext(np_text, -0.01, ENGRAVE + 0.01), "5_nameplate.stl")
save(ext(np_text, 0, ENGRAVE), "5b_nameplate_text.stl")
