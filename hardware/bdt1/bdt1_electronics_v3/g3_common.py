"""Glacier Station electronics v3: shared set-up. Imports the project models from the private copy in _src/ (py files copied from the
other folders on 2026-12-23), so nothing outside this folder is read for code or written. The mountain C height cache is the copy in _src too.
"""
import sys, os, io, contextlib
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
SRC = HERE + "/_src"
ROOT = os.path.dirname(os.path.dirname(HERE))            # Beer Elevator (read only: slicer presets in order_station/bambu)
for p in ("bdt1_electronics", "mountain_cover_v2", "glacier_mountain_C"): sys.path.insert(0, SRC + "/" + p)
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import ge_model as GE
P, MV = GE.P, GE.MV
A = P.A
from manifold3d import Manifold
box, union, rod_x, rod_y, rod_z, prism, prism_x, prism_z = P.box, MV.union, P.rod_x, P.rod_y, P.rod_z, P.prism, P.prism_x, P.prism_z
TB = P.TABLE
assert GE.HERE.startswith(SRC), GE.HERE


def cover():
    """mountain C as built by its own model (copy in _src). Returns (module mc_common, module mc_model, build dict)"""
    with contextlib.redirect_stdout(io.StringIO()):
        import mc_common as R
        import mc_model as MC
        B = MC.build()
    assert R.HERE.startswith(SRC)
    return R, MC, B
