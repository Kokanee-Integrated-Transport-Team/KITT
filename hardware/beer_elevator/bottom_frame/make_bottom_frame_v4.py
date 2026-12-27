"""BEER LADDER bottom frame v4: one KCD1 MAIN rocker on the +X end wall, above the existing power hole.
No MOTOR switch, no RESET, no label recess. The -X end is left as drawn in Fusion.

Behind the rocker the 5 mm wall is pocketed from the inside to 2 mm so the snap-in clips catch.
"MAIN" is a separate glue-on part: white letters joined by a thin bottom bar so they stay in line.

Outputs (this folder):
  bottom_frame_v4.stl      frame body
  main_letters.stl         glue-on "MAIN" (1.6 mm thick, print flat, glue above the rocker)
  switch_test_piece_v4.stl wall section with the rocker cutout and pocket

Run:  python make_bottom_frame_v4.py ["path\\to\\BEER LADDER.step"]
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
set_circular_segments(96)

ROCK_W, ROCK_H = 12.6, 19.2      # KCD1 cutout (listing approx. 12 x 19 mm); confirm with the test piece
HOLE_Y = -35.0                   # existing power hole centre on the +X end, Z about 10
ROCK_Z = 36.0                    # rocker centre height (bezel top about 46.5)
WALL = 5.0
WALL_AT_ROCKER = 2.0
POCKET = (18.0, 26.0)            # inside pocket; clears the corner post at Y -45
FONT = r"C:\Windows\Fonts\arialbd.ttf"
LETTER_CAP = 6.0                 # "MAIN" cap height
LETTER_T = 1.6


def to_manifold(m):
    return Manifold(Mesh(vert_properties=np.array(m.vertices, np.float32), tri_verts=np.array(m.faces, np.uint32)))


def to_trimesh(m):
    mm = m.to_mesh()
    t = trimesh.Trimesh(np.array(mm.vert_properties)[:, :3], np.array(mm.tri_verts))
    t.merge_vertices()
    return t


def rect(cx, cy, w, h):
    return CrossSection.square((w, h)).translate((cx - w / 2, cy - h / 2))


def on_plus_x(cs, depth, x_face):
    """cs in (u, z) seen from outside the +X end (u = +Y), cut inward by depth from x_face."""
    return cs.extrude(depth).transform([[0, 0, -1, x_face], [1, 0, 0, 0], [0, 1, 0, 0]])


def cut_rocker(body, x_face, u):
    body -= on_plus_x(rect(u, ROCK_Z, ROCK_W, ROCK_H), WALL + 2, x_face + 1.0)
    body -= on_plus_x(rect(u, ROCK_Z, *POCKET), WALL - WALL_AT_ROCKER + 0.01, x_face - WALL_AT_ROCKER)
    return body


glb = os.path.join(tempfile.gettempdir(), "beer_ladder_bottom.glb")
cascadio.step_to_glb(STEP, glb, tol_linear=0.02, tol_angular=0.2)
src = trimesh.load(glb).to_geometry()
src.apply_scale(1000.0)
src.merge_vertices()
src.apply_translation(-np.array([0, 0, src.bounds[0][2]]))
lo, hi = src.bounds
frame = cut_rocker(to_manifold(src), hi[0], HOLE_Y)
out = to_trimesh(frame)
out.export(os.path.join(HERE, "bottom_frame_v4.stl"))
print("bottom_frame_v4.stl  %.1f x %.1f x %.1f mm, watertight %s" % (*out.extents, out.is_watertight))

# "MAIN" letters on a 0.8 mm bar along the baseline: one part, so spacing and alignment stay correct.
fp = FontProperties(fname=FONT)
ref = TextPath((0, 0), "H", size=100, prop=fp).vertices
k = LETTER_CAP / (ref[:, 1].max() - ref[:, 1].min())
polys = [np.array(q) * k for q in TextPath((0, 0), "MAIN", size=100, prop=fp).to_polygons(closed_only=True)]
a = np.vstack(polys)
letters = CrossSection([(q - a.min(0)).tolist() for q in polys], FillRule.EvenOdd)
w = a[:, 0].max() - a[:, 0].min()
bar = CrossSection.square((w, 0.8))
txt = to_trimesh((letters + bar).extrude(LETTER_T))
txt.export(os.path.join(HERE, "main_letters.stl"))
print("main_letters.stl  %.1f x %.1f x %.1f mm, watertight %s" % (*txt.extents, txt.is_watertight))

TW, TZ0, TZ1 = 40.0, 20.0, 52.0
wall = Manifold.cube((WALL, TW, TZ1 - TZ0)).translate((-WALL, -TW / 2, TZ0))
foot = Manifold.cube((22, TW, 3)).translate((-WALL - 17, -TW / 2, TZ0))
t = to_trimesh(cut_rocker(wall + foot, 0.0, 0.0))
t.apply_translation((0, 0, -TZ0))
t.export(os.path.join(HERE, "switch_test_piece_v4.stl"))
print("switch_test_piece_v4.stl %.1f x %.1f x %.1f mm, watertight %s" % (*t.extents, t.is_watertight))
