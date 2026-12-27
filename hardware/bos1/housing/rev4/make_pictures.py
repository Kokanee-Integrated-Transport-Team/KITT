"""BOS-1 revision 4 pictures: back box with the station board, the bottom wall openings, and the front plate face."""
import os
import numpy as np
import trimesh
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from matplotlib.collections import PolyCollection

HERE = os.path.dirname(os.path.abspath(__file__))
box = trimesh.load(os.path.join(HERE, "4_back_box.stl"))
Y0, ZB = -70.0 + 2.4 + 0.4, 3.0 + 4.0 + 1.6


def blk(x0, x1, y0, y1, h0, h1):
    return trimesh.creation.box(bounds=[[x0 - 27.0, Y0 + 46.0 - y1, ZB + h0], [x1 - 27.0, Y0 + 46.0 - y0, ZB + h1]])


parts = [(blk(0, 54, 0, 46, -1.6, 0), (0.15, 0.45, 0.25)),
         (blk(22.6, 24.2, 22.4, 45.3, 0, 8.5), (0.1, 0.1, 0.1)), (blk(37.8, 39.4, 22.4, 45.3, 0, 8.5), (0.1, 0.1, 0.1)),
         (blk(22.0, 40.0, 22.5, 46.0, 11.0, 12.0), (0.1, 0.1, 0.35)),      # ESP32-S3-Zero board
         (blk(26.5, 35.5, 39.0, 46.6, 12.0, 15.2), (0.75, 0.75, 0.78)),    # its USB-C socket
         (blk(1.7, 10.7, 39.2, 46.5, 0, 3.2), (0.75, 0.75, 0.78)),         # power USB-C J6
         (blk(3.0, 13.0, 0.5, 9.5, 0, 10.2), (0.2, 0.2, 0.2)),
         (blk(14.0, 25.0, 1.1, 7.9, 0, 7.0), (0.95, 0.95, 0.9)), (blk(46.6, 53.4, 14.0, 32.5, 0, 7.0), (0.95, 0.95, 0.9)),
         (blk(1.1, 7.9, 20.7, 31.7, 0, 7.0), (0.95, 0.95, 0.9)), (blk(41.5, 53.5, 33.5, 45.5, 0, 9.5), (0.15, 0.15, 0.15))]


def draw(ax, mesh, rgb, light):
    n = mesh.face_normals
    sh = 0.45 + 0.55 * np.clip(n @ (np.array(light) / np.linalg.norm(light)), 0, 1)
    c = np.clip(np.outer(sh, rgb), 0, 1)
    ax.add_collection3d(Poly3DCollection(mesh.triangles, facecolors=c, edgecolors=c, linewidths=0.05))


fig = plt.figure(figsize=(15, 8.5))
for k, (el, az, ttl, light, with_board) in enumerate((
        (38, -68, "Back box, seen from the front: station board v1.1 at the bottom", (0.3, -0.5, 0.8), True),
        (12, -90, "Bottom wall, seen from below: the two USB-C cable openings", (0.2, -0.9, 0.4), True))):
    ax = fig.add_subplot(1, 2, k + 1, projection="3d", proj_type="ortho")
    draw(ax, box, (0.86, 0.88, 0.92), light)
    if with_board:
        for m, col in parts:
            draw(ax, m, col, light)
    ax.set_xlim(-72, 72); ax.set_ylim(-72, 72); ax.set_zlim(0, 60)
    ax.set_box_aspect((144, 144, 60), zoom=1.45 if k == 0 else 1.9)
    ax.view_init(el, az); ax.axis("off"); ax.set_title(ttl, fontsize=12)
fig.text(0.74, 0.20, "left: 5 V power in (board USB-C)          right: ESP32 USB-C (to the Pi, or power for now)", ha="center", fontsize=10)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "rev4_back_box.png"), dpi=110, facecolor="white")

# front plate face (models are mirrored for face-down printing, so x is flipped back here)
plate = trimesh.load(os.path.join(HERE, "1_front_plate.stl"))
logo = trimesh.load(os.path.join(HERE, "1b_front_plate_logo.stl"))
fig, ax = plt.subplots(figsize=(5.2, 7.6))
for m, col in ((plate, "#f4f4f1"), (logo, "#0000DD")):
    f = m.faces[(m.face_normals[:, 2] < -0.9) & (m.triangles[:, :, 2].max(axis=1) < 0.01)] if m is plate else m.faces[m.face_normals[:, 2] < -0.9]
    tri = m.vertices[f][:, :, :2].copy()
    tri[:, :, 0] *= -1
    ax.add_collection(PolyCollection(tri, facecolors=col, edgecolors=col, linewidths=0.2))
ax.add_patch(plt.Circle((0, -4), 33.0, fc="#0000DD", ec="none"))
ax.add_patch(plt.Circle((0, -4), 30.5, fc="#ffffff", ec="#cccccc", lw=0.5))
ax.add_patch(plt.Rectangle((-30, -64), 60, 14, fc="#0000DD", ec="none"))
ax.text(0, -57, "BOS-1", color="white", ha="center", va="center", fontsize=17, fontweight="bold")
ax.set_xlim(-48, 48); ax.set_ylim(-73, 73); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Front plate, revision 4", fontsize=11)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "rev4_front.png"), dpi=120, facecolor="#9aa3ad")
print("pictures written")
