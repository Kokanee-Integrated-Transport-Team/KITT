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

STL = os.path.join(HERE, "stl_vertical")
L = lambda n: trimesh.load(os.path.join(STL, n))
H, RIM = 165.0, 54.0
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
glands = [gland("gland_plate_left.stl", -97.5), gland("gland_plate_right.stl", 70.0)]
lids = [lid("lid_left.stl", WHITE), lid("lid_right.stl", WHITE), lid("lid_left_labels.stl", BLUE), lid("lid_right_labels.stl", BLUE)]
trays = [(moved(L(n + ".stl"), x, 10, 7), DARK) for n, x in
         (("tray_power", -137.5), ("tray_ex_csb1", -62.5), ("tray_mega", 12.5), ("tray_pi5", 112.5))]
devices = [dev(-88.95, -36.05, -22.95, 42.95, 18, 30.7), dev(-14.17, 39.17, -40.8, 60.8, 18, 43),
           dev(80.75, 144.25, -37.65, 57.65, 16, 47.8), dev(-150.2, -124.8, 13.3, 38.7, 16, 26, RED)]

fig, axs = plt.subplots(3, 1, figsize=(13, 16))
fig.patch.set_facecolor("white")
draw(axs[0], boxes + glands + lids, 15, 16, "Closed: 337 x 165 x 57 mm (13.3 x 6.5 x 2.2 in), printed in two halves")
draw(axs[1], boxes + glands + trays + devices, 0, 0,
     "Lid off, all long edges vertical: power board (red: 5 V regulator), EX-CSB1, Mega + shield, Pi 5 case; wiring gutter below")
draw(axs[2], boxes + glands, -20, -32, "From below: power entry gland plate (left, jack and switch), gland plate for track, sensor and network cables (right)",
     per_part=True)
plt.tight_layout()
out = os.path.join(HERE, "panel_vertical_preview.png")
plt.savefig(out, dpi=100, facecolor="white")
print(out)
