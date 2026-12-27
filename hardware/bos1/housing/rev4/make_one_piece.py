"""BOS-1 revision 4: front plate, light shield and diffuser as one multi-colour print (no gaps between them).
Run after make_case.py and make_light_parts.py. Writes 6_front_white.stl, 6_front_shield.stl, 6_front_diffuser.stl."""
import os
import numpy as np
import trimesh
from manifold3d import Manifold, Mesh, set_circular_segments

set_circular_segments(128)
HERE = os.path.dirname(os.path.abspath(__file__))
PLATE_T, RING_Y = 4.0, -4.0
R0, VIEW_R, OUT_R, LED_Z = 33.0, 30.5, 39.8, 11.0


def cyl(r, z0, h, r2=None):
    return Manifold.cylinder(h, r, r if r2 is None else r2).translate((0, RING_Y, z0))


def load(n, y=0.0):
    t = trimesh.load(os.path.join(HERE, n))
    t.merge_vertices()
    m = Manifold(Mesh(vert_properties=np.asarray(t.vertices, dtype=np.float32), tri_verts=np.asarray(t.faces, dtype=np.uint32)))
    assert m.volume() > 0, n
    return m.translate((0, y, 0))


def save(m, n):
    k = m.to_mesh()
    t = trimesh.Trimesh(np.array(k.vert_properties)[:, :3], np.array(k.tri_verts), process=True)
    t.export(os.path.join(HERE, n))
    print("%-24s %6.1f x %6.1f x %5.1f mm  %6.1f cm3  watertight=%s" % (n, *(t.bounds[1] - t.bounds[0]), t.volume / 1000, t.is_watertight))
    return m


plate, logo, shield = load("1_front_plate.stl"), load("1b_front_plate_logo.stl"), load("1_light_shield.stl", RING_Y)
flare = OUT_R - (R0 + PLATE_T - 1.0)
env = cyl(R0, 0, 1.0) + cyl(R0, 1.0, PLATE_T - 1.0 + flare, r2=OUT_R) + cyl(OUT_R, PLATE_T + flare, LED_Z + 2.2 - PLATE_T - flare)
# white plate: the 0.2 mm fitting gap round the shield is filled
white = (plate + cyl(36.6, 0, PLATE_T)) - env - logo
# diffuser: fills the shield's seat and light chamber exactly, up to 9.2 mm
cavity = cyl(VIEW_R, -1, 1.41) + cyl(VIEW_R, 0.4, 1.5, r2=VIEW_R + 1.5) + cyl(32.0, 1.9, 1.11) + cyl(32.0, 3.0, 3.0, r2=35.0) + cyl(35.0, 6.0, 3.2)
inner = cyl(30.6, 2.0, 10) + cyl(30.6, 3.7, 3.0, r2=33.6) + cyl(33.6, 6.7, 5)
slab = Manifold.cube((200, 200, 9.2)).translate((-100, -100, 0))
diff = (cavity ^ slab) - inner
save(white, "6_front_white.stl")
save(shield, "6_front_shield.stl")
save(diff, "6_front_diffuser.stl")
for a, b, n in ((white, shield, "plate/shield"), (diff, shield, "diffuser/shield"), (white, diff, "plate/diffuser"), (white, logo, "plate/lettering")):
    print("overlap %-16s %.3f cm3" % (n, (a ^ b).volume() / 1000))
print("bodies in white plate:", len(white.decompose()), "| diffuser:", len(diff.decompose()))
