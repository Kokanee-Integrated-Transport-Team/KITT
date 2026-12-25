"""3D views of the BOS-1 order station with all components (printed parts, prototype board, ESP32-S3-Zero,
diodes, resistor, PN532, LED ring, magnets, Pi serial leads). Run after make_order_station.py.
Electronic parts are simple blocks at their real size and position. Writes order_station_3d.png."""
import os
import numpy as np
import trimesh
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from render_preview import (L, RING_Y, to_front, place, draw, plate, logo, diff, dring, carrier, npl, npt,
                            WHITE, BLUE, GREY, FROST, DARK, MAG, CORNERS, magnet)

HERE = os.path.dirname(os.path.abspath(__file__))
BOX_Z = -30.0                      # box floor (wall side) in the assembly frame; front plate face at Z = 0
BOARD_Z = BOX_Z + 3.0 + 5.0        # floor 3 mm + 5 mm posts


def block(x0, x1, y0, y1, z0, z1):
    return trimesh.creation.box(extents=(x1 - x0, y1 - y0, z1 - z0),
                                transform=trimesh.transformations.translation_matrix(
                                    ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)))


def rod(x0, x1, y, z, r):
    c = trimesh.creation.cylinder(radius=r, height=abs(x1 - x0), sections=24)
    c.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, (0, 1, 0)))
    c.apply_translation(((x0 + x1) / 2, y, z))
    return c


# perfboard hole (column c, row r) -> box x, y (board outline x -10 to 30, y 27.6 to 66.5; USB end at +y)
hx = lambda c: -10.0 + 3.49 + 2.54 * c
hy = lambda r: 66.5 - (5.87 + 2.54 * r)

PCB_GREEN, SOCKET, ZERO_BLUE, METAL, BODY, TAN = (0.12, 0.42, 0.25), (0.12, 0.12, 0.14), (0.15, 0.2, 0.45), \
    (0.78, 0.79, 0.82), (0.16, 0.16, 0.18), (0.85, 0.7, 0.5)
PN_RED, LED_PCB, LED_W, WIRE_G, WIRE_Y, WIRE_B = (0.7, 0.12, 0.12), (0.08, 0.08, 0.1), (0.98, 0.98, 0.92), \
    (0.1, 0.6, 0.45), (0.95, 0.75, 0.2), (0.2, 0.2, 0.2)

t = BOARD_Z + 1.6                  # board top
board = [
    (block(-10, 30, 27.6, 66.5, BOARD_Z, t), PCB_GREEN),
    (block(hx(4) - 1.27, hx(4) + 1.27, hy(8) - 1.27, hy(0) + 1.27, t, t + 8.5), SOCKET),
    (block(hx(10) - 1.27, hx(10) + 1.27, hy(8) - 1.27, hy(0) + 1.27, t, t + 8.5), SOCKET),
]
zx, zt = (hx(4) + hx(10)) / 2, t + 8.5 + 2.5          # Zero sits on its header pins above the sockets
board += [
    (block(zx - 9, zx + 9, hy(8) - 2.0, hy(0) + 2.6, zt, zt + 1.0), ZERO_BLUE),
    (block(zx - 3.5, zx + 3.5, hy(6), hy(2) + 1.0, zt + 1.0, zt + 1.8), BODY),        # ESP32-S3 chip
    (block(zx - 4.5, zx + 4.5, hy(0) - 3.5, hy(0) + 3.6, zt + 1.0, zt + 4.2), METAL), # USB-C port at the top
    (rod(hx(0) + 1.5, hx(3) - 1.5, hy(0), t + 1.4, 1.35), BODY),                       # D2
    (rod(hx(8) + 1.5, hx(11) - 1.5, hy(11), t + 1.4, 1.35), BODY),                     # D1
    (rod(hx(5) + 1.0, hx(8) - 1.0, hy(9), t + 1.3, 1.25), TAN),                        # R1
]
# lead wires: short stubs up from the lead holes (PN532 leads, LED leads, 5 V in, Pi serial)
for c, r, col in [(2, k, (0.55, 0.45, 0.85)) for k in range(2, 8)] + \
        [(12, 9, WIRE_Y), (12, 10, WIRE_B), (12, 11, (0.85, 0.35, 0.2)), (1, 10, WIRE_B), (1, 9, (0.85, 0.35, 0.2)),
         (12, 7, WIRE_G), (12, 8, WIRE_G), (12, 6, WIRE_B)]:
    board.append((block(hx(c) - 0.6, hx(c) + 0.6, hy(r) - 0.6, hy(r) + 0.6, t, t + 6), col))

# reader stack (assembly frame, front plate face at Z = 0): LED ring front face at Z = -11,
# carrier clamp behind it, PN532 in the carrier frame behind that
ring = trimesh.creation.annulus(r_min=26.0, r_max=34.0, height=1.6, sections=96)
ring.apply_translation((0, RING_Y, -11.0 - 0.8))
leds = []
for k in range(16):
    a = 2 * np.pi * k / 16
    x, y = 30.0 * np.cos(a), RING_Y + 30.0 * np.sin(a)
    leds.append(block(x - 2.5, x + 2.5, y - 2.5, y + 2.5, -11.0, -9.4))
pn = block(-21.35, 21.35, RING_Y - 20.2, RING_Y + 20.2, -14.4 - 1.6, -14.4)
pn_chip = block(-3.5, 3.5, RING_Y + 4, RING_Y + 11, -16.0 - 1.0, -16.0)
reader = [(ring, LED_PCB)] + [(m, LED_W) for m in leds] + [(pn, PN_RED), (pn_chip, BODY)]

boxm = place(L("4_back_box.stl"), dz=BOX_Z)
box_mags = [magnet(x, y, -4.0) for x, y in CORNERS]
plate_mags = [magnet(x, y, -1.0) for x, y in CORNERS]

def draw_ordered(ax, groups, az, el, title):
    # Draws whole parts in the order given (back to front), so nothing is hidden by depth-sorting errors
    xs, ys = [], []
    for p in groups:
        draw(ax, [p], az, el, title)
        xs += list(ax.get_xlim())
        ys += list(ax.get_ylim())
    ax.set_xlim(min(xs), max(xs))
    ax.set_ylim(min(ys), max(ys))


fig, axs = plt.subplots(1, 3, figsize=(22, 9), gridspec_kw={"width_ratios": [1.5, 1, 1]})
fig.patch.set_facecolor("white")

ex = lambda m, dz: place(m, dz=dz)
reader_front = [(m, c) for m, c in reader if c is not PN_RED and c is not BODY]
reader_back = [(m, c) for m, c in reader if c is PN_RED or c is BODY]
exploded = [(ex(boxm, -110), GREY)] + [(ex(m, -110), c) for m, c in board] + [(ex(m, -110), MAG) for m in box_mags]     + [(ex(m, -62), c) for m, c in reader_back] + [(ex(carrier, -62), DARK)]     + [(ex(m, -40), c) for m, c in reader_front]     + [(ex(diff, -10), FROST), (ex(dring, -10), BLUE)] + [(ex(m, 30), MAG) for m in plate_mags]     + [(ex(plate, 30), WHITE), (ex(logo, 30), BLUE), (ex(npl, 50), BLUE), (ex(npt, 50), WHITE)]
draw_ordered(axs[0], exploded, 35, -20, "Exploded: box with board and Zero, PN532 on the carrier, LED ring, diffuser, plate")

inside = [(boxm, GREY)] + board + [(m, MAG) for m in box_mags]
draw_ordered(axs[1], inside, 18, -22, "Back box: prototype board, Zero, leads (PI leads green)")

assembled = [(boxm, GREY)] + board + [(m, MAG) for m in box_mags] + reader_back + [(carrier, DARK)] + reader_front
draw_ordered(axs[2], assembled, 18, -22, "Assembled, front plate and diffuser removed")
plt.tight_layout()
out = os.path.join(HERE, "order_station_3d.png")
plt.savefig(out, dpi=100, facecolor="white")
print(out)

# ---------------- board and components only ----------------
from render_preview import view_matrix

LABELS = [("ESP32-S3-Zero", (zx, hy(4), zt + 1.0)), ("USB-C", (zx, hy(0) + 3.6, zt + 4.2)),
          ("D2 1N5819", ((hx(0) + hx(3)) / 2, hy(0), t + 2.7)), ("R1 330 Ω", ((hx(5) + hx(8)) / 2, hy(9), t + 2.5)),
          ("D1 1N4001", ((hx(8) + hx(11)) / 2, hy(11), t + 2.7)), ("PN532 leads", (hx(2), hy(4.5), t + 6)),
          ("LED leads", (hx(12), hy(10), t + 6)), ("PI leads", (hx(12), hy(7), t + 6)),
          ("5 V in", (hx(1), hy(9.5), t + 6))]
OFFS = {"ESP32-S3-Zero": (0, 0), "USB-C": (0, 9), "D2 1N5819": (-6, 9), "R1 330 Ω": (0, -8),
        "D1 1N4001": (4, -10), "PN532 leads": (-17, 0), "LED leads": (16, -4), "PI leads": (16, 5), "5 V in": (-14, -4)}


def board_view(ax, az, el, title):
    draw_ordered(ax, board, az, el, title)
    M = view_matrix(az, el)
    for name, p in LABELS:
        q = M @ np.array(p)
        dx, dy = OFFS[name]
        ax.annotate(name, (q[0], q[1]), (q[0] + dx, q[1] + dy), fontsize=10, color="#14182b",
                    ha="center", va="center", arrowprops=dict(arrowstyle="-", color="#555", lw=0.8),
                    bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#bbb", lw=0.6))
    x0, x1 = ax.get_xlim()
    y0, y1 = ax.get_ylim()
    ax.set_xlim(x0 - 18, x1 + 18)
    ax.set_ylim(y0 - 12, y1 + 12)


fig, axs = plt.subplots(1, 2, figsize=(18, 9))
fig.patch.set_facecolor("white")
board_view(axs[0], 0, 0, "Front (parts side), USB-C end at the top")
board_view(axs[1], 30, -35, "Angled view")
plt.tight_layout(pad=2.0)
out = os.path.join(HERE, "board_3d.png")
plt.savefig(out, dpi=100, facecolor="white")
print(out)
