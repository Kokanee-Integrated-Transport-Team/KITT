"""BEER LADDER bottom frame v2: one KCD1 rocker per end wall, above the existing power hole.

+X end: MAIN rocker.  -X end: MOTOR rocker.  No RESET button (moved elsewhere / Pi software).
Each rocker sits in a white inlaid border (two-colour AMS print) with its label in white.
Behind each rocker the 5 mm wall is pocketed from the inside to 2 mm so the snap-in clips catch.

Outputs (this folder):
  bottom_frame_v2.stl          frame body (blue)
  bottom_frame_v2_inlay.stl    white border + labels (fills the recesses flush)
  bottom_frame_v2_preview.json decimated meshes for the interactive preview

Run:  python make_bottom_frame_v2.py ["path\\to\\BEER LADDER.step"]
Needs: cascadio, trimesh, manifold3d, matplotlib, numpy
"""
import json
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

# ---------------- Settings ----------------
ROCK_W, ROCK_H = 12.6, 19.2      # KCD1 cutout (listing approx. 12 x 19 mm); confirm with the test piece
HOLE_Y = -35.0                   # existing power hole centre (same Y on both ends), Z about 10
ROCK_Z = 32.0                    # rocker centre height
BORDER = (24.0, 37.0)            # white border outer size (width, height)
BORDER_Z = 37.0                  # border centre height (bottom edge 18.5, hole top about 14.8)
BORDER_LINE = 1.6                # border line width
INLAY_DEPTH = 0.8                # white inlay depth into the wall face
LABEL_H = 3.6                    # cap height
LABEL_Z = 48.5
WALL = 5.0
WALL_AT_ROCKERS = 2.0
POCKET = (18.0, 26.0)            # inside pocket (width, height) around each rocker; clears the corner post at Y -45
FONT = r"C:\Windows\Fonts\arialbd.ttf"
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


def rect(cx, cy, w, h):
    return CrossSection.square((w, h)).translate((cx - w / 2, cy - h / 2))


def on_end(cs, depth, sx, x_face):
    """cs drawn in (u, v) as seen from outside the end wall (u to the right, v = Z up),
    extruded inward by depth starting at x_face. sx = +1 for the +X end, -1 for the -X end."""
    # outside the +X end, right = +Y; outside the -X end, right = -Y
    m = cs.extrude(depth)                            # z in [0, depth]
    if sx > 0:
        return m.transform([[0, 0, -1, x_face], [1, 0, 0, 0], [0, 1, 0, 0]])
    return m.transform([[0, 0, 1, x_face], [-1, 0, 0, 0], [0, 1, 0, 0]])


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
inlay = Manifold()
for sx, name in ENDS:
    x_face = hi[0] if sx > 0 else lo[0]
    u = HOLE_Y if sx > 0 else -HOLE_Y                # hole position as seen from outside
    border = rect(u, BORDER_Z, *BORDER) - rect(u, BORDER_Z, BORDER[0] - 2 * BORDER_LINE, BORDER[1] - 2 * BORDER_LINE)
    white = border + text_cs(name, LABEL_H, u, LABEL_Z)
    w = on_end(white, INLAY_DEPTH, sx, x_face)
    frame -= w
    inlay += w
    frame -= on_end(rect(u, ROCK_Z, ROCK_W, ROCK_H), WALL + 2, sx, x_face + sx * 1.0)
    # inside pocket: leaves WALL_AT_ROCKERS of wall behind the rocker
    frame -= on_end(rect(u, ROCK_Z, *POCKET), WALL - WALL_AT_ROCKERS + 0.01, sx, x_face - sx * WALL_AT_ROCKERS)

out = to_trimesh(frame)
out.export(os.path.join(HERE, "bottom_frame_v2.stl"))
ink = to_trimesh(inlay)
ink.export(os.path.join(HERE, "bottom_frame_v2_inlay.stl"))
print("bottom_frame_v2.stl  %.1f x %.1f x %.1f mm, watertight %s" % (*out.extents, out.is_watertight))
print("bottom_frame_v2_inlay.stl  watertight %s" % ink.is_watertight)

# ---------------- preview data ----------------
def pack(m):
    v = np.round(np.array(m.vertices), 2)
    return {"v": v.flatten().tolist(), "f": np.array(m.faces).flatten().tolist()}

# KCD1 rocker body for the preview only (bezel 15 x 21 x 2 mm outside, rocker paddle)
parts = {"frame": pack(out), "inlay": pack(ink), "rocker": []}
for sx, name in ENDS:
    x_face = hi[0] if sx > 0 else lo[0]
    bez = trimesh.creation.box((2.0, 15.0, 21.0))
    bez.apply_translation((x_face + sx * 1.0, HOLE_Y, ROCK_Z))
    pad = trimesh.creation.box((2.5, 10.5, 17.0))
    pad.apply_transform(trimesh.transformations.rotation_matrix(np.radians(12) * sx, (0, 1, 0)))
    pad.apply_translation((x_face + sx * 3.0, HOLE_Y, ROCK_Z))
    body = trimesh.creation.box((16.0, 12.4, 19.0))
    body.apply_translation((x_face - sx * (WALL_AT_ROCKERS + 8.0), HOLE_Y, ROCK_Z))
    parts["rocker"].append(pack(trimesh.util.concatenate([bez, pad, body])))
with open(os.path.join(HERE, "bottom_frame_v2_preview.json"), "w") as f:
    json.dump(parts, f, separators=(",", ":"))
print("preview json written")
