"""Preview images of the order station parts (orthographic, shaded). Run after make_order_station.py."""
import os
import numpy as np
import trimesh
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection

HERE = os.path.dirname(os.path.abspath(__file__))
L = lambda n: trimesh.load(os.path.join(HERE, n))
RING_Y = -4.0

def to_front(m, dz=0.0, dy=0.0):
    """Plate-frame part (front face at z=0, built face down) -> assembly frame, front face at Z=0, back is -Z."""
    m = m.copy()
    v = m.vertices.copy()
    v[:, 0] *= -1
    v[:, 2] *= -1
    m.vertices = v + [0, dy, dz]
    return m

def place(m, dz=0.0, dy=0.0):
    m = m.copy()
    m.vertices = m.vertices + [0, dy, dz]
    return m

plate, logo = to_front(L("1_front_plate.stl")), to_front(L("1b_front_plate_logo.stl"))
diff = to_front(L("2_diffuser.stl"), dy=RING_Y)
dring = to_front(L("2b_diffuser_ring.stl"), dy=RING_Y)
dring.vertices[:, 2] += 0.02
carrier = to_front(L("3_reader_carrier.stl"), dy=RING_Y, dz=-(11.0 + 1.6 - 0.2))
boxm = place(L("4_back_box.stl"), dz=-30.0)
npl = to_front(L("5_nameplate.stl"), dy=-57.0, dz=0.6)
npt = to_front(L("5b_nameplate_text.stl"), dy=-57.0, dz=0.6)
logo.vertices[:, 2] += 0.02
npt.vertices[:, 2] += 0.02

WHITE, BLUE, GREY, FROST, DARK = (0.97, 0.97, 0.97), (0.0, 0.0, 0.87), (0.78, 0.81, 0.85), (0.86, 0.89, 1.0), (0.45, 0.48, 0.55)

def view_matrix(az, el):
    a, e = np.radians(az), np.radians(el)
    Rz = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])     # turn about Y (up)
    Rx = np.array([[1, 0, 0], [0, np.cos(e), -np.sin(e)], [0, np.sin(e), np.cos(e)]])     # tilt about X
    return Rx @ Rz

def draw(ax, parts, az, el, title, per_part=False):
    M = view_matrix(az, el)
    if per_part:   # draw whole parts back to front (clean for exploded views)
        parts = sorted(parts, key=lambda p: (p[0].vertices @ M.T)[:, 2].mean())
        lim = []
        for i, p in enumerate(parts):
            draw(ax, [p], az, el, title)
            lim.append((ax.get_xlim(), ax.get_ylim()))
        xs = [v for l in lim for v in l[0]]; ys = [v for l in lim for v in l[1]]
        ax.set_xlim(min(xs), max(xs)); ax.set_ylim(min(ys), max(ys))
        return
    light = np.array([0.35, 0.55, 0.75]); light /= np.linalg.norm(light)
    polys, cols, depth = [], [], []
    for m, col in parts:
        v = m.vertices @ M.T
        n = m.face_normals @ M.T
        tri = v[m.faces]
        vis = n[:, 2] > -0.05
        shade = 0.55 + 0.45 * np.clip(n @ light, 0, 1)
        c = np.clip(np.outer(shade, col), 0, 1)
        polys.append(tri[vis][:, :, :2]); cols.append(c[vis]); depth.append(tri[vis][:, :, 2].mean(1))
    P, C, D = np.concatenate(polys), np.concatenate(cols), np.concatenate(depth)
    o = np.argsort(D)
    ax.add_collection(PolyCollection(P[o], facecolors=C[o], edgecolors=C[o], linewidths=0.2))
    pts = P.reshape(-1, 2)
    ax.set_xlim(pts[:, 0].min() - 5, pts[:, 0].max() + 5); ax.set_ylim(pts[:, 1].min() - 5, pts[:, 1].max() + 5)
    ax.set_aspect("equal"); ax.axis("off"); ax.set_title(title, fontsize=11, color="#14182b")

# 8 x 3 mm magnets: 4 in the plate back (Z -1 to -4), 4 in the box post tops (Z -4 to -7)
MAG = (0.85, 0.22, 0.2)
CORNERS = [(sx * 37.0, sy * 62.0) for sx in (-1, 1) for sy in (-1, 1)]
def magnet(x, y, z0):
    c = trimesh.creation.cylinder(radius=4.0, height=3.0, sections=48)
    c.vertices += [x, y, z0 - 1.5]
    return c
plate_mags = [magnet(x, y, -1.0) for x, y in CORNERS]
box_mags = [magnet(x, y, -4.0) for x, y in CORNERS]

fig, axs = plt.subplots(1, 4, figsize=(18, 7.2), gridspec_kw={"width_ratios": [1, 1.5, 1, 1]})
fig.patch.set_facecolor("white")
assembled = [(boxm, GREY), (carrier, DARK), (diff, FROST), (dring, BLUE), (plate, WHITE), (logo, BLUE), (npl, BLUE), (npt, WHITE)]
draw(axs[0], assembled, 0, 0, "Front (assembled), no visible fixings")
ex = lambda m, dz: place(m, dz=dz)
exploded = [(ex(boxm, -70), GREY), (ex(carrier, -35), DARK), (ex(diff, 0), FROST), (ex(dring, 0), BLUE), (ex(plate, 35), WHITE),
            (ex(logo, 35), BLUE), (ex(npl, 55), BLUE), (ex(npt, 55), WHITE)] \
    + [(ex(m, -70), MAG) for m in box_mags]
draw(axs[1], exploded, 38, -18, "Exploded (box magnets in red; plate magnets are hidden in its back)", per_part=True)
box_only = place(L("4_back_box.stl"))
box_top_mags = [magnet(x, y, 26.0) for x, y in CORNERS]
# prototype board outline (40 x 44 mm on 4 posts, 5 mm off the floor), drawn as a thin green frame
def frame(x0, x1, y0, y1, z0, t=1.6, w=1.0):
    parts = [trimesh.creation.box(extents=e, transform=trimesh.transformations.translation_matrix(c))
             for e, c in (((x1 - x0, w, t), ((x0 + x1) / 2, y0 + w / 2, z0 + t / 2)),
                          ((x1 - x0, w, t), ((x0 + x1) / 2, y1 - w / 2, z0 + t / 2)),
                          ((w, y1 - y0, t), (x0 + w / 2, (y0 + y1) / 2, z0 + t / 2)),
                          ((w, y1 - y0, t), (x1 - w / 2, (y0 + y1) / 2, z0 + t / 2)))]
    return trimesh.util.concatenate(parts)
board_frame = frame(-10, 30, 27.6, 66.5, 8.0)
draw(axs[2], [(box_only, GREY), (board_frame, (0.17, 0.55, 0.27))] + [(m, MAG) for m in box_top_mags], 0, 0,
     "Back box: board posts (board outline green), magnets")
draw(axs[3], [(plate, WHITE)] + [(m, MAG) for m in plate_mags], 180, 0, "Front plate back: hidden magnet pockets")
plt.tight_layout()
out = os.path.join(HERE, "order_station_preview.png")
plt.savefig(out, dpi=110, facecolor="white")
print(out)
