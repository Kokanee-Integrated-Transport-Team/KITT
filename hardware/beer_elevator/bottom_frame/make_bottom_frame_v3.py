"""BEER LADDER bottom frame v3: one KCD1 rocker per end wall above the power hole, with a separate
white glue-on label frame (open frame around the rocker, name tab on top, stencil letters cut through).

+X end: MAIN.  -X end: MOTOR.
The frame wall gets a 0.6 mm locating recess in the shape of the label ring so the label drops in square.
The label window clears the KCD1 bezel, so the rocker clips through the 2 mm wall exactly as before.

Outputs (this folder):
  bottom_frame_v3.stl        frame body (blue)
  label_MAIN.stl, label_MOTOR.stl
                             white labels, 1.6 mm, modelled face down (print as is; front face on the plate)
  switch_test_piece_v3.stl   wall section with one rocker cutout and label recess (print with label_MAIN)

Run:  python make_bottom_frame_v3.py ["path\\to\\BEER LADDER.step"]
Needs: cascadio, trimesh, manifold3d, matplotlib, numpy
"""
import os
import sys
import tempfile

import cascadio
import numpy as np
import trimesh
from manifold3d import CrossSection, FillRule, JoinType, Manifold, Mesh, set_circular_segments
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath

HERE = os.path.dirname(os.path.abspath(__file__))
STEP = sys.argv[1] if len(sys.argv) > 1 else "BEER LADDER.step"
set_circular_segments(96)

# ---------------- Settings (u = across the wall seen from outside, measured from the hole centre; z = up) ----------------
ROCK_W, ROCK_H = 12.6, 19.2      # KCD1 cutout (listing approx. 12 x 19 mm); confirm with the test piece
HOLE_Y = -35.0                   # existing power hole centre (same Y on both ends), Z about 10
ROCK_Z = 36.0                    # rocker centre height
WALL = 5.0
WALL_AT_ROCKERS = 2.0
POCKET = (18.0, 26.0)            # inside pocket around each rocker; clears the corner post at Y -45

LABEL_OUT = (-14.0, 14.0, 21.0, 57.0)       # label outer edge: u0, u1, z0, z1
LABEL_WIN = (-10.0, 10.0, 24.0, 48.0)       # window: clears the 15 x 21 bezel by 2.5 mm sides, 1.5 mm top/bottom
LABEL_R_OUT, LABEL_R_IN = 2.0, 1.0          # corner radii
LABEL_T = 1.6                               # label thickness
TEXT_CAP = 4.8                              # stencil letter cap height
TEXT_Z = 52.5                               # text centre (tab is z 48 to 57)
RECESS_DEPTH = 0.6                          # locating recess in the frame wall
RECESS_CLEAR = 0.25                         # recess larger than the label by this much on every edge
FONT = r"C:\Windows\Fonts\STENCIL.TTF"
ENDS = [(+1, "MAIN"), (-1, "MOTOR")]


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


def rrect(u0, u1, z0, z1, r):
    return CrossSection.square((u1 - u0 - 2 * r, z1 - z0 - 2 * r)).translate((u0 + r, z0 + r)).offset(r, JoinType.Round)


def ring(clear=0.0):
    out = rrect(*LABEL_OUT, LABEL_R_OUT).offset(clear, JoinType.Round)
    win = rrect(*LABEL_WIN, LABEL_R_IN).offset(-clear, JoinType.Round)
    return out - win


def label_cs(name):
    return ring() - text_cs(name, TEXT_CAP, 0.0, TEXT_Z)


def on_wall(cs, depth, sx, x_face, u_hole):
    """cs in (u, z) relative to the hole, seen from outside the end wall, cut inward by depth from x_face."""
    cs = cs.translate((u_hole, 0))
    m = cs.extrude(depth)
    if sx > 0:          # outside the +X end, right = +Y
        return m.transform([[0, 0, -1, x_face], [1, 0, 0, 0], [0, 1, 0, 0]])
    return m.transform([[0, 0, 1, x_face], [-1, 0, 0, 0], [0, 1, 0, 0]])   # -X end, right = -Y


def rect(cx, cy, w, h):
    return CrossSection.square((w, h)).translate((cx - w / 2, cy - h / 2))


def cut_switch(body, sx, x_face, u_hole):
    body -= on_wall(ring(RECESS_CLEAR), RECESS_DEPTH, sx, x_face, u_hole)
    body -= on_wall(rect(0, ROCK_Z, ROCK_W, ROCK_H), WALL + 2, sx, x_face + sx * 1.0, u_hole)
    body -= on_wall(rect(0, ROCK_Z, *POCKET), WALL - WALL_AT_ROCKERS + 0.01, sx, x_face - sx * WALL_AT_ROCKERS, u_hole)
    return body


# ---------------- frame ----------------
glb = os.path.join(tempfile.gettempdir(), "beer_ladder_bottom.glb")
cascadio.step_to_glb(STEP, glb, tol_linear=0.02, tol_angular=0.2)
src = trimesh.load(glb).to_geometry()
src.apply_scale(1000.0)
src.merge_vertices()
src.apply_translation(-np.array([0, 0, src.bounds[0][2]]))
lo, hi = src.bounds
print("STEP body %.1f x %.1f x %.1f mm, watertight %s" % (*(hi - lo), src.is_watertight))

frame = to_manifold(src)
for sx, name in ENDS:
    x_face = hi[0] if sx > 0 else lo[0]
    frame = cut_switch(frame, sx, x_face, HOLE_Y * sx)
out = to_trimesh(frame)
out.export(os.path.join(HERE, "bottom_frame_v3.stl"))
print("bottom_frame_v3.stl  %.1f x %.1f x %.1f mm, watertight %s" % (*out.extents, out.is_watertight))

# ---------------- labels: face down (mirror u so the text reads correctly from the front) ----------------
for sx, name in ENDS:
    cs = label_cs(name).mirror((1, 0))
    lab = to_trimesh(cs.extrude(LABEL_T))
    lab.apply_translation(-np.array([lab.bounds[0][0], lab.bounds[0][1], 0]))
    lab.export(os.path.join(HERE, "label_%s.stl" % name))
    print("label_%s.stl  %.1f x %.1f x %.1f mm, watertight %s" % (name, *lab.extents, lab.is_watertight))

# ---------------- test piece: 50 x 45 mm wall section on a foot, one rocker + recess ----------------
TW, TZ0, TZ1 = 50.0, 16.0, 61.0
wall = Manifold.cube((WALL, TW, TZ1 - TZ0)).translate((-WALL, -TW / 2, TZ0))
foot = Manifold.cube((22, TW, 3)).translate((-WALL - 17, -TW / 2, TZ0))
test = cut_switch(wall + foot, +1, 0.0, 0.0)
t = to_trimesh(test)
t.apply_translation((0, 0, -TZ0))
t.export(os.path.join(HERE, "switch_test_piece_v3.stl"))
print("switch_test_piece_v3.stl %.1f x %.1f x %.1f mm, watertight %s" % (*t.extents, t.is_watertight))
