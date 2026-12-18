"""Preview image of the train control enclosure: closed on the wall, open with devices, and the wire entries."""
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

STL = os.path.join(HERE, "stl")
L = lambda n: trimesh.load(os.path.join(STL, n))
H, RIM = 206.0, 54.0
WHITE, BLUE, GREY, DARK, TEAL, AMBER = (0.96, 0.96, 0.96), (0.0, 0.0, 0.87), (0.80, 0.83, 0.86), (0.35, 0.38, 0.44), (0.35, 0.65, 0.6), (0.93, 0.62, 0.15)

def moved(m, x=0.0, y=0.0, z=0.0):
    m = m.copy(); m.vertices = m.vertices + [x, y, z]; return m

def lid_parts(dz=0.0):
    out = []
    for n, col in (("enclosure_lid.stl", WHITE), ("enclosure_lid_labels.stl", BLUE)):
        m = L(n); v = m.vertices.copy(); v[:, 0] *= -1; v[:, 2] = RIM + 3.0 - v[:, 2] + dz; m.vertices = v
        out.append((m, col))
    return out

def gland():
    m = L("enclosure_gland_plate.stl"); v = m.vertices.copy()
    m.vertices = np.c_[v[:, 0], -H / 2 - 3.0 + v[:, 2], 32.0 + v[:, 1]]; m.invert()
    return (m, AMBER)

def dev(x0, x1, y0, y1, z0, z1, col=TEAL):
    b = trimesh.creation.box(extents=(x1 - x0, y1 - y0, z1 - z0))
    return (moved(b, (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), col)

box_m = (L("enclosure_back_box.stl"), GREY)
trays = [(moved(L("tray_mega.stl"), -50, 50, 7), DARK), (moved(L("tray_ex_csb1.stl"), 50, 50, 7), DARK),
         (moved(L("tray_pi5.stl"), -50, -25, 7), DARK)]
devices = [dev(-100.8, 0.8, 23.35, 76.65, 18, 43), dev(15.05, 84.95, 21.4, 78.6, 18, 30.7), dev(-97.65, -2.35, -56.75, 6.75, 16, 47.8)]

fig, axs = plt.subplots(1, 3, figsize=(19, 6.8))
fig.patch.set_facecolor("white")
draw(axs[0], [box_m, gland()] + lid_parts(), 25, 18, "Closed: 222 x 206 x 57 mm (8.7 x 8.1 x 2.2 in)", per_part=True)
draw(axs[1], [box_m, gland()] + trays + devices, 0, 0,
     "Lid off: Mega (top left), EX-CSB1 (top right),\nPi 5 (bottom left), spare (bottom right), wiring gutter")
draw(axs[2], [box_m, gland()], -35, -25, "From below: gland plate (orange), side knock-outs", per_part=True)
plt.tight_layout()
out = os.path.join(HERE, "enclosure_preview.png")
plt.savefig(out, dpi=105, facecolor="white")
print(out)
