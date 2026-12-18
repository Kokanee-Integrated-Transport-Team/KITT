"""BOS-1: dark liners behind the printed front plate and inside the printed 40 mm back box (revision 2, no standoffs).
  4_front_liner.stl   flat sheet, lies on the back of the front plate, held by the light insert
  5_back_liner.stl    open tray, drops into the back box: covers the floor and side walls
Checks the fit and light paths and draws rev3_liners.png. Run: python make_liners.py"""
import os
import numpy as np
import trimesh
from manifold3d import CrossSection, JoinType
import make_light_parts as m

T = 1.2
W, H, R, WALL, FLOOR, BOX_D, LIP_H = 90.0, 140.0, 10.0, 2.4, 3.0, 40.0, 2.5
POSTS = [(sx * 37.0, sy * 62.0) for sx in (-1, 1) for sy in (-1, 1)]


def rrect(w, h, r):
    return CrossSection.batch_hull([CrossSection.circle(r).translate((sx * (w / 2 - r), sy * (h / 2 - r))) for sx in (-1, 1) for sy in (-1, 1)])


def grow(cs, d):
    return cs.offset(d, JoinType.Round, 2.0, 96)


def circ(r, x, y):
    return CrossSection.circle(r).translate((x, y))


def rect(x0, x1, y0, y1):
    return CrossSection.square((x1 - x0, y1 - y0)).translate((x0, y0))


# front liner: inside the plate's lip, clear of the magnet posts, screw bosses and light insert
f = rrect(80.8, 130.8, 5.4)
for x, y in POSTS:
    f -= circ(6.2, x, y)
f = grow(grow(f, -1.0), 1.0)
f -= circ(37.5, 0, m.RING_Y)
for x, y in m.ears:
    f -= circ(3.8, x, y + m.RING_Y)
front = f.extrude(T)
F = m.save(front, "4_front_liner.stl")
print("front liner pieces:", len(front.decompose()))

# back liner: tray following the inside of the box and going round the corner posts
a = rrect(W - 2 * WALL - 0.6, H - 2 * WALL - 0.6, R - WALL - 0.3)
for x, y in POSTS:
    a -= circ(5.9, x, y)
a = max(grow(grow(a, -2.0), 2.0).decompose(), key=lambda c: c.area())
top = BOX_D - LIP_H - 0.3 - FLOOR                       # stops below the plate's lip
tray = a.extrude(top) - grow(a, -T).extrude(top).translate((0, 0, T))
holes = rect(-14.5, 14.5, -23.5, 23.5)                  # cable entry
for s in (-1, 1):
    holes += rect(s * 20 - 1.5, s * 20 + 1.5, -5.5, 5.5)    # zip-tie slots
    holes += rect(-5.2, 5.2, s * 56 - 5.2, s * 56 + 8.0)    # wall screw heads in the keyholes
tray -= holes.extrude(T + 2).translate((0, 0, -1))
for x, y in m.ears[1:]:                                 # carrier ears and bosses come close to the side walls
    s = np.sign(x)
    z0 = BOX_D + 4 - m.CAR_Z - 2.0 - 2.4 - FLOOR - 1.0
    tray -= m.box(min(s * 37, s * 46), max(s * 37, s * 46), y + m.RING_Y - 5.5, y + m.RING_Y + 5.5, z0, 60)
B = m.save(tray, "5_back_liner.stl")
print("back liner pieces:", len(tray.decompose()))

# ---------- fit check in the front plate's frame ----------
insert = trimesh.load(os.path.join(m.HERE, "1_light_insert.stl"))
old = trimesh.load(os.path.join(m.REV2, "3_reader_carrier.stl"))
b = B.copy()
b.vertices = np.c_[-b.vertices[:, 0], b.vertices[:, 1], 4 + BOX_D - (b.vertices[:, 2] + FLOOR)]
if b.volume < 0:
    b.invert()
heads = []
for x, y in m.ears:
    h = trimesh.creation.cylinder(radius=3.0, height=2.4)
    h.vertices += [x, y + m.RING_Y, m.CAR_Z + 2.0 + 1.21]
    heads.append(h)
bt = 4 + BOX_D - (FLOOR + T + 2.0 + 20.0)
board = trimesh.creation.box(bounds=[[-29.5, 26.0, bt], [10.5, 66.0, bt + 20]])
p = {"front plate": m.plate, "back box": m.boxm, "insert": m.moved(insert, y=m.RING_Y), "diffuser": m.parts["diffuser 2.0"],
     "LED ring": m.led, "existing carrier": m.moved(old, m.CAR_Z, m.RING_Y), "front liner": m.moved(F, 4.0), "back liner": b,
     "screw heads": trimesh.util.concatenate(heads), "board": board}
names, bad = list(p), 0
for i, x in enumerate(names):
    for y in names[i + 1:]:
        v = m.vol(p[x], p[y])
        if v > 0.5 and {x, y} != {"LED ring", "existing carrier"}:
            bad += 1
            print("  CLASH", x, "/", y, round(v, 2))
print("LINER clashes:", bad, "| board to screw head: %.1f mm" % (bt - (m.CAR_Z + 4.4)))

# light that gets past the (white, counted as clear) carrier: where does it meet the case?
op = trimesh.util.concatenate([p["insert"], p["LED ring"], p["front liner"], p["back liner"]])
hit = op.ray.intersects_any(m.o, m.d)
o, d = m.o[~hit], m.d[~hit]
t = -o[:, 2] / d[:, 2]
q = o + d * t[:, None]
win = (t > 0) & (np.hypot(q[:, 0], q[:, 1] - m.RING_Y) < m.VIEW_R + 0.05)
o, d = o[~win], d[~win]
tb = np.where(d[:, 2] > 0, (4 + BOX_D - o[:, 2]) / np.where(d[:, 2] == 0, 1e-9, d[:, 2]), np.inf)
qb = o + d * np.where(np.isfinite(tb), tb, 0)[:, None]
back = np.isfinite(tb) & (abs(qb[:, 0]) < W / 2) & (abs(qb[:, 1]) < H / 2)
n = len(m.o)
print("no tape: window %.1f %%, openings to the wall %.2f %%, sides or front %.2f %% of all rays" % (100 * win.sum() / n, 100 * back.sum() / n, 100 * (~back).sum() / n))

# ---------- picture ----------
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
fig = plt.figure(figsize=(14, 7))
for k, (ms, ttl, col) in enumerate(((F, "Front liner: lies on the back of the front plate", "#2233dd"), (B, "Back liner: drops into the back box", "#2233dd"))):
    ax = fig.add_subplot(1, 2, k + 1, projection="3d", proj_type="ortho")
    tri = ms.triangles
    sh = 0.45 + 0.55 * np.clip(ms.face_normals @ (np.array([0.3, -0.5, 0.8]) / np.linalg.norm([0.3, -0.5, 0.8])), 0, 1)
    c = np.clip(np.outer(sh, [0.35, 0.45, 1.0]), 0, 1)
    ax.add_collection3d(Poly3DCollection(tri, facecolors=c, edgecolors=c, linewidths=0.1))
    ax.set_xlim(-70, 70); ax.set_ylim(-70, 70); ax.set_zlim(0, 60); ax.set_box_aspect((140, 140, 60), zoom=1.35)
    ax.view_init(50, -60); ax.axis("off"); ax.set_title(ttl, fontsize=12)
fig.tight_layout()
fig.savefig(os.path.join(m.HERE, "rev3_liners.png"), dpi=100, facecolor="white")
