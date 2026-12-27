"""BEER LADDER bottom frame: adds the control panel to the STRUCTURE BOTTOM body from Fusion.

End wall (+X, the end with the small round cable hole): a shallow recessed panel holding
  RESET  - 22 mm industrial pushbutton (22.3 mm hole)
  MAIN   - KCD1 snap-in rocker
  MOTOR  - KCD1 snap-in rocker
with engraved labels. Behind the rockers the wall is thinned from the inside to 2 mm so the
snap-in clips catch (the wall is 5 mm).

Also writes a small upright test piece with the same cutouts (rocker A = default size, rocker B
slightly larger) to check the switch fit before printing the whole frame.

Run:  python make_bottom_frame.py ["path\\to\\BEER LADDER.step"]
Needs: cascadio, trimesh, manifold3d, matplotlib, numpy
"""
import os
import sys
import tempfile

import cascadio
import numpy as np
import trimesh
from manifold3d import CrossSection, FillRule, Manifold, Mesh, set_circular_segments
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath

HERE = os.path.dirname(os.path.abspath(__file__))
STEP = sys.argv[1] if len(sys.argv) > 1 else "BEER LADDER.step"
set_circular_segments(128)

# ---------------- Settings ----------------
RESET_HOLE_D = 22.3              # 22 mm pushbutton panel hole
ROCK_W, ROCK_H = 12.6, 19.2      # KCD1 cutout (listing: approx. 12 x 19 mm); check with the test piece
WALL_AT_ROCKERS = 2.0            # wall thickness left behind the rockers
LABEL_DEPTH = 1.0
PANEL_DEPTH = 0.8
FONT = r"C:\Windows\Fonts\ariblk.ttf"
# positions on the end wall seen from outside: u = to the right (+Y), v = up (floor = 0)
RESET_UV = (-24.0, 38.0)
MAIN_UV = (6.0, 38.0)
MOTOR_UV = (30.0, 38.0)
LABEL_V = 23.5


def to_manifold(m):
    return Manifold(Mesh(vert_properties=np.array(m.vertices, np.float32), tri_verts=np.array(m.faces, np.uint32)))


def to_trimesh(m):
    mm = m.to_mesh()
    return trimesh.Trimesh(np.array(mm.vert_properties)[:, :3], np.array(mm.tri_verts))


def text_cs(s, h, cx, cy):
    fp = FontProperties(fname=FONT)
    ref = TextPath((0, 0), "H", size=100, prop=fp).vertices
    k = h / (ref[:, 1].max() - ref[:, 1].min())
    polys = [np.array(q) * k for q in TextPath((0, 0), s, size=100, prop=fp).to_polygons(closed_only=True)]
    a = np.vstack(polys)
    c = [(a[:, 0].min() + a[:, 0].max()) / 2, (a[:, 1].min() + a[:, 1].max()) / 2]
    return CrossSection([(q - c + [cx, cy]).tolist() for q in polys], FillRule.EvenOdd)


def rect(cx, cy, w, h):
    return CrossSection.square((w, h)).translate((cx - w / 2, cy - h / 2))


def cutouts():
    return (CrossSection.circle(RESET_HOLE_D / 2).translate(RESET_UV)
            + rect(*MAIN_UV, ROCK_W, ROCK_H) + rect(*MOTOR_UV, ROCK_W, ROCK_H))


def labels():
    return (text_cs("RESET", 3.6, RESET_UV[0], LABEL_V) + text_cs("MAIN", 3.6, MAIN_UV[0], LABEL_V)
            + text_cs("MOTOR", 3.6, MOTOR_UV[0], LABEL_V))


def on_end(cs, depth, x_face):
    # (u, v) drawn on the +X wall as seen from outside, cut inward from the face at x_face
    return cs.extrude(depth).transform([[0, 0, 1, x_face - depth], [1, 0, 0, 0], [0, 1, 0, 0]])


# ---------------- frame ----------------
glb = os.path.join(tempfile.gettempdir(), "beer_ladder_bottom.glb")
cascadio.step_to_glb(STEP, glb, tol_linear=0.02, tol_angular=0.2)
src = trimesh.load(glb).to_geometry()
src.apply_scale(1000.0)                          # glb is in metres
src.merge_vertices()
src.apply_translation(-np.array([0, 0, src.bounds[0][2]]))   # floor at z = 0
lo, hi = src.bounds
print("STEP body %.1f x %.1f x %.1f mm, watertight %s" % (*(hi - lo), src.is_watertight))
X_FACE = hi[0]                                   # outer face of the +X end wall
WALL = 5.0
frame = to_manifold(src)
panel = CrossSection.square((86, 28)).translate((-43, 22)).offset(3)
frame -= on_end(panel, PANEL_DEPTH, X_FACE)
frame -= on_end(cutouts(), WALL + 1, X_FACE + 0.5)
frame -= on_end(labels(), LABEL_DEPTH, X_FACE)
thin = WALL - WALL_AT_ROCKERS
frame -= Manifold.cube((thin + 0.01, 50, 28)).translate((X_FACE - WALL - 0.01, -8, 24))
out = to_trimesh(frame)
out.export(os.path.join(HERE, "bottom_frame.stl"))
print("bottom_frame.stl   %.1f x %.1f x %.1f mm, watertight %s" % (*out.extents, out.is_watertight))

# ---------------- test piece: 90 x 45 mm wall section standing on a foot ----------------
# Rocker A = settings size, rocker B = 0.4 mm larger each way. Thinned the same way from the back.
TW, TH = 90.0, 45.0
wall = Manifold.cube((WALL, TW, TH)).translate((-WALL, -TW / 2, 0))
foot = Manifold.cube((22, TW, 3)).translate((-WALL - 17, -TW / 2, 0))
test = wall + foot
holes = (CrossSection.circle(RESET_HOLE_D / 2).translate((-24, 24))
         + rect(6, 24, ROCK_W, ROCK_H) + rect(30, 24, ROCK_W + 0.4, ROCK_H + 0.4))
test -= on_end(holes, WALL + 1, 0.5)
test -= on_end(text_cs("RESET", 3.6, -24, 7.5) + text_cs("A", 3.6, 6, 7.5) + text_cs("B", 3.6, 30, 7.5), LABEL_DEPTH, 0)
test -= Manifold.cube((thin + 0.01, 50, 28)).translate((-WALL - 0.01, -8, 10))
t = to_trimesh(test)
t.export(os.path.join(HERE, "switch_test_piece.stl"))
print("switch_test_piece.stl %.1f x %.1f x %.1f mm, watertight %s" % (*t.extents, t.is_watertight))
