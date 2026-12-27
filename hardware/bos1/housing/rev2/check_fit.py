"""BOS-1 revision 2 fit check and preview. Needs manifold3d, trimesh, numpy, matplotlib. Run after make_order_station.py."""
import os
import numpy as np
import trimesh
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
OLD = os.path.dirname(HERE)
RING_Y, CARRIER_Z = -4.0, 11.0 + 1.6 - 0.2
BOARD = dict(x=(-10, 30), y=(26.5, 66.5), h=20.0)
POST_TOP = 5.0      # board underside: 3 mm floor + 2 mm foam tape


def wall_frame(m, depth, dy=0.0, dz=0.0):
    """Plate-frame part -> wall frame: z = 0 at the wall, front face at depth + 4."""
    m = m.copy()
    v = m.vertices.copy()
    m.vertices = np.c_[-v[:, 0], v[:, 1] + dy, depth + 4.0 - (v[:, 2] + dz)]
    m.invert() if m.volume < 0 else None
    return m


def block(x, y, z):
    return trimesh.creation.box(bounds=[[x[0], y[0], z[0]], [x[1], y[1], z[1]]])


def assembly(folder, depth, diff="2_diffuser.stl"):
    L = lambda n: trimesh.load(os.path.join(folder, n))
    scr = trimesh.creation.cylinder(radius=3.0, height=2.4)          # M3 pan head on the top carrier ear
    scr.vertices += [0, RING_Y + 44.0, depth + 4 - (CARRIER_Z + 2.0) - 1.2]
    return {"back box": L("4_back_box.stl"), "front plate": wall_frame(L("1_front_plate.stl"), depth),
            "diffuser": wall_frame(L(diff), depth, RING_Y), "reader carrier": wall_frame(L("3_reader_carrier.stl"), depth, RING_Y, CARRIER_Z),
            "carrier screw": scr}


def overlap(a, b):
    r = trimesh.boolean.intersection([a, b], engine="manifold")
    return 0.0 if r.is_empty else abs(r.volume)


def report(title, folder, depth, diff="2_diffuser.stl", ring=(68.0, 54.0)):
    print("\n" + title)
    parts = assembly(folder, depth, diff)
    board = block(BOARD["x"], BOARD["y"], (POST_TOP, POST_TOP + BOARD["h"]))
    top_reader = depth + 4 - CARRIER_Z - 2.0
    reader = block((-20, 20), (RING_Y - 20, RING_Y + 20), (top_reader - 20.0, top_reader - 0.01))
    r = trimesh.creation.annulus(r_min=ring[1] / 2, r_max=ring[0] / 2, height=1.4)      # 0.2 mm of the 1.6 is the designed clamp squeeze
    r.vertices += [0, RING_Y, depth + 4 - 11.0 - 0.7 - 0.001]
    for label, env in (("board 40 x 40 x 20", board), ("40 x 40 x 20 at the reader position", reader), ("LED ring %g mm" % ring[0], r)):
        for n, p in parts.items():
            if label.startswith("40") and n == "reader carrier":
                continue      # sits in its frame by design
            o = overlap(env, p)
            if o > 2.0:
                print("  CLASH  %s / %s: %.1f mm3" % (label, n, o))
    names = list(parts)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            o = overlap(parts[a], parts[b])
            if o > 1.0:
                print("  overlap %s / %s: %.1f mm3" % (a, b, o))
    lo = min(v for v in (parts["reader carrier"].bounds[0][2],))
    print("  board top at %.1f mm from the wall; carrier screw head at %.1f; front plate back at %.1f; carrier back at %.1f" %
          (POST_TOP + BOARD["h"], parts["carrier screw"].bounds[0][2], depth, lo))
    return parts


old = report("Current case, 26 mm box, 68 mm ring", OLD, 26.0)
new = report("Revision 2, 40 mm box, 68 mm ring", HERE, 40.0)
big = report("Revision 2, 40 mm box, 72 mm ring", HERE, 40.0, "2_diffuser_72mm_ring.stl", (72.0, 58.0))

COL = {"back box": "#9aa3b2", "front plate": "#1b2ecb", "diffuser": "#e0a526", "reader carrier": "#3b4252", "carrier screw": "#777777"}


def section(ax, parts, depth, x, title, ring, show=True):
    for n, p in parts.items():
        s = p.section(plane_origin=[x, 0, 0], plane_normal=[1, 0, 0])
        if s is None:
            continue
        paths = [np.asarray(d) for d in s.discrete]
        verts, codes = [], []
        from matplotlib.path import Path
        from matplotlib.patches import PathPatch
        for d in paths:
            verts += [(q[2], q[1]) for q in d]
            codes += [Path.MOVETO] + [Path.LINETO] * (len(d) - 2) + [Path.CLOSEPOLY]
        ax.add_patch(PathPatch(Path(verts, codes), fc=COL[n], ec="black", lw=0.4, label=n))
    ax.add_patch(Rectangle((POST_TOP, 26.5), 20, 40, fc="#2e9e4f", ec="#14602b", alpha=0.45, label="board 40 x 40 x 20"))
    for sgn in (-1, 1):
        y0 = RING_Y + sgn * ring[0] / 2
        y1 = RING_Y + sgn * ring[1] / 2
        ax.add_patch(Rectangle((depth + 4 - 12.6, min(y0, y1)), 1.6, abs(y1 - y0), fc="#d0352b", ec="black", lw=0.4,
                               label="LED ring" if sgn == 1 else None))
    ax.set_xlim(-3, 50); ax.set_ylim(-74, 74); ax.set_aspect("equal")
    ax.set_title(title, fontsize=10); ax.set_xlabel("mm from the wall", fontsize=8); ax.tick_params(labelsize=7)


fig, ax = plt.subplots(1, 3, figsize=(13, 10.5))
section(ax[0], old, 26.0, 3.0, "Current case (30 mm deep)\nboard hits the carrier and its screw post", (68, 54))
section(ax[1], new, 40.0, 3.0, "Revision 2 (44 mm deep)\n68 mm ring, current diffuser", (68, 54))
section(ax[2], big, 40.0, 3.0, "Revision 2 (44 mm deep)\n72 mm ring, new diffuser", (72, 58))
h, l = ax[1].get_legend_handles_labels()
fig.legend(h, l, loc="lower center", ncol=4, fontsize=9, frameon=False)
fig.suptitle("BOS-1 side view, cut 3 mm off centre (wall on the left, front on the right)", fontsize=12)
fig.subplots_adjust(bottom=0.1, top=0.9)
out = os.path.join(HERE, "rev2_fit_check.png")
fig.savefig(out, dpi=110, facecolor="white")
print("\n" + out)
