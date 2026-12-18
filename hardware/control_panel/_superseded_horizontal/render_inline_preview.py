"""Preview image of the in-line train control panel."""
import os
import numpy as np
import trimesh
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "..", "order_station", "render_preview.py"), encoding="utf-8").read()
exec(src[src.index("def view_matrix"):src.index("# 8 x 3 mm magnets")])     # view_matrix() and draw()

STL = os.path.join(HERE, "stl_inline")
L = lambda n: trimesh.load(os.path.join(STL, n))
H, RIM = 124.0, 54.0
WHITE, BLUE, GREY, GREY2, DARK, TEAL, AMBER, RED = (0.96, 0.96, 0.96), (0.0, 0.0, 0.87), (0.80, 0.83, 0.86), (0.72, 0.76, 0.80), \
    (0.35, 0.38, 0.44), (0.35, 0.65, 0.6), (0.93, 0.62, 0.15), (0.85, 0.3, 0.25)

def moved(m, x=0.0, y=0.0, z=0.0):
    m = m.copy(); m.vertices = m.vertices + [x, y, z]; return m

def lid(n, col):
    lift = 0.05 if "labels" in n else 0.0     # draw the blue inlay just above the face so it shows
    m = L(n); v = m.vertices.copy(); v[:, 0] *= -1; v[:, 2] = RIM + 3.0 - v[:, 2] + lift; m.vertices = v
    return (m, col)

def gland(n, cx):
    m = L(n); v = m.vertices.copy()
    m.vertices = np.c_[v[:, 0] + cx, -H / 2 - 3.0 + v[:, 2], 32.0 + v[:, 1]]; m.invert()
    return (m, AMBER)

def dev(x0, x1, y0, y1, z0, z1, col=TEAL):
    b = trimesh.creation.box(extents=(x1 - x0, y1 - y0, z1 - z0))
    return (moved(b, (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), col)

boxes = [(L("box_left.stl"), GREY), (L("box_right.stl"), GREY2)]
glands = [gland("gland_plate_left.stl", -125.0), gland("gland_plate_right.stl", 78.0)]
lids = [lid("lid_left.stl", WHITE), lid("lid_right.stl", WHITE), lid("lid_left_labels.stl", BLUE), lid("lid_right_labels.stl", BLUE)]
trays = [(moved(L(n + ".stl"), x, 5, 7), DARK) for n, x in
         (("tray_power", -175), ("tray_ex_csb1", -100), ("tray_mega", 25), ("tray_pi5", 150))]
devices = [dev(-134.65, -60.65, -21.45, 31.45, 18, 30.7), dev(-25.8, 75.8, -21.65, 31.65, 18, 43),
           dev(102.35, 197.65, -26.75, 36.75, 16, 47.8), dev(-187.7, -162.3, 8.3, 33.7, 16, 26, RED)]

fig, axs = plt.subplots(3, 1, figsize=(15, 14))
fig.patch.set_facecolor("white")
draw(axs[0], boxes + glands + lids, 15, 16, "Closed: 414 x 124 x 57 mm (16.3 x 4.9 x 2.2 in), printed in two halves")
draw(axs[1], boxes + glands + trays + devices, 0, 0,
     "Lid off, left to right: power board (red: 5 V regulator), EX-CSB1, Mega + shield, Pi 5 case; wiring gutter below")
draw(axs[2], boxes + glands, -20, -32, "From below: power entry gland plate (left, jack and switch), gland plate for track, sensor and network cables (right)",
     per_part=True)
plt.tight_layout()
out = os.path.join(HERE, "panel_inline_preview.png")
plt.savefig(out, dpi=100, facecolor="white")
print(out)
