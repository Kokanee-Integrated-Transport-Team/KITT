"""Preview image of the control panel: three modules on the wall, and one module exploded."""
import os
import numpy as np
import trimesh
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "..", "order_station", "render_preview.py"), encoding="utf-8").read()
start = src.index("def view_matrix")
end = src.index("# 8 x 3 mm magnets")
exec(src[start:end])          # view_matrix() and draw()
from matplotlib.collections import PolyCollection   # used by draw()

STL = os.path.join(HERE, "stl")
L = lambda n: trimesh.load(os.path.join(STL, n))
PT, CH = 4.0, 52.0
WHITE, BLUE, GREY, DARK, TEAL = (0.96, 0.96, 0.96), (0.0, 0.0, 0.87), (0.80, 0.83, 0.86), (0.35, 0.38, 0.44), (0.35, 0.65, 0.6)

def moved(m, x=0.0, y=0.0, z=0.0):
    m = m.copy(); m.vertices = m.vertices + [x, y, z]; return m

def cover(name):
    # printed face down: turn over so the rim sits on the back plate face
    out = []
    for n, col in ((name, WHITE), (name.replace(".stl", "_label.stl"), BLUE)):
        m = L(n); v = m.vertices.copy(); v[:, 0] *= -1; v[:, 2] = PT + CH - v[:, 2]; m.vertices = v
        out.append((m, col))
    return out

def device_box(x0, x1, y0, y1, z0, z1, col=TEAL):
    b = trimesh.creation.box(extents=(x1 - x0, y1 - y0, z1 - z0))
    return (moved(b, (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), col)

names = ["cover_command_station.stl", "cover_controller.stl", "cover_raspberry_pi.stl"]
wall = []
for i, n in enumerate(names):
    x = (i - 1) * 150.0
    wall.append((moved(L("back_plate.stl"), x), GREY))
    wall += [(moved(m, x), c) for m, c in cover(n)]
    ch = L("cable_channel.stl"); wall.append((moved(ch, x, -90.0), GREY))
    lid = L("cable_channel_lid.stl"); v = lid.vertices.copy(); v[:, 2] = 25.0 + 2.0 - v[:, 2]; lid.vertices = v
    wall.append((moved(lid, x, -90.0), GREY))

# exploded Raspberry Pi module
ex = [(L("back_plate.stl"), GREY),
      (moved(L("tray_pi5.stl"), z=7 + 40), DARK),
      device_box(-47.65, 47.65, -31.75, 31.75, 16 + 80, 47.8 + 80)]
ex += [(moved(m, z=150), c) for m, c in cover("cover_raspberry_pi.stl")]

fig, axs = plt.subplots(1, 2, figsize=(17, 6.5), gridspec_kw={"width_ratios": [2.2, 1]})
fig.patch.set_facecolor("white")
draw(axs[0], wall, 18, 14, "Three modules on the wall with the cable channel below (450 x 180 mm)", per_part=True)
draw(axs[1], ex, 40, 25, "One module exploded: back plate, tray, device, cover", per_part=True)
plt.tight_layout()
out = os.path.join(HERE, "panel_preview.png")
plt.savefig(out, dpi=110, facecolor="white")
print(out)
