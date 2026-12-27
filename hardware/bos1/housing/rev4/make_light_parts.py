"""BOS-1 revision 4 (2026-12-19): light-tight parts for the 72 mm LED ring (same shapes as revision 3). Run make_case.py first. Needs manifold3d 3.1.1, trimesh, numpy, matplotlib.

Used with the revision 4 front plate and back box in this folder.
  1_light_shield.stl        dark, face down. Fits the plate window, surrounds the light
  2_diffuser.stl            white, face down. Drops into the shield from behind
  3_reader_carrier.stl      dark, flat side down. Closes the back of the shield

Also checks the fit and draws rev4_section.png. All sizes in mm; z = 0 is the front face, origin at the ring centre.
"""
import os
import numpy as np
import trimesh
from manifold3d import Manifold, CrossSection, set_circular_segments

set_circular_segments(128)
HERE = os.path.dirname(os.path.abspath(__file__))
REV2 = HERE

PLATE_T, RING_Y, BOX_D = 4.0, -4.0, 40.0
R0 = 33.0                         # shield radius at the plate window (window is 66.4 mm)
VIEW_R = 30.5                     # visible white window radius
LED_OD, LED_ID, LED_PCB = 72.0, 58.0, 1.6   # ID not measured
LED_Z = 11.0                      # front face of the LED ring board
OUT_R = 39.8                      # shield outside radius at the back (plate bosses start at 40.5)
CAR_Z = LED_Z + LED_PCB - 0.2     # carrier front face, 0.2 mm squeeze on the LED ring
CAR_T, EAR_T = 3.0, 2.0
CAR_R = 41.6
PN_W, PN_H, PN_T = 42.7, 40.4, 1.6


def cyl(r, z0, h, x=0.0, y=0.0, r2=None):
    return Manifold.cylinder(h, r, r if r2 is None else r2).translate((x, y, z0))


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def mesh(m):
    k = m.to_mesh()
    return trimesh.Trimesh(np.array(k.vert_properties)[:, :3], np.array(k.tri_verts), process=True)


def save(m, name):
    t = mesh(m)
    t.export(os.path.join(HERE, name))
    s = t.bounds[1] - t.bounds[0]
    print("%-28s %5.1f x %5.1f x %4.1f mm  watertight=%s" % (name, *s, t.is_watertight))
    return t


# ---------- 1. light shield ----------
flare = OUT_R - (R0 + PLATE_T - 1.0)
shield = cyl(R0, 0, 1.0) + cyl(R0, 1.0, PLATE_T - 1.0 + flare, r2=OUT_R) + cyl(OUT_R, PLATE_T + flare, LED_Z + 1.2 - PLATE_T - flare)
shield += cyl(OUT_R, LED_Z + 1.2, 1.0) - cyl(38.2, LED_Z + 1.1, 1.2)                     # tongue into the carrier groove
shield -= cyl(VIEW_R, -1, 1.41)                                                          # visible opening
shield -= cyl(VIEW_R, 0.4, 1.5, r2=VIEW_R + 1.5)                                         # seat for the diffuser
shield -= cyl(32.0, 1.9, 1.11) + cyl(32.0, 3.0, 3.0, r2=35.0) + cyl(35.0, 6.0, 3.01) + cyl(35.2, 9.0, LED_Z)   # light chamber
shield -= cyl(LED_OD / 2 + 0.3, LED_Z, 5)                                                # LED ring pocket
S = save(shield, "1_light_shield.stl")


# ---------- 2. diffuser: white face plus a white reflector wall ----------
def diffuser(face):
    o = cyl(VIEW_R - 0.2, 0, 0.2) + cyl(VIEW_R - 0.2, 0.2, 1.5, r2=VIEW_R + 1.3) + cyl(31.8, 1.7, 1.5) \
        + cyl(31.8, 3.2, 3.0, r2=34.8) + cyl(34.8, 6.2, 3.0)
    i = cyl(30.6, face, 10) + cyl(30.6, 3.2 + 0.5, 3.0, r2=33.6) + cyl(33.6, 6.7, 5)
    return o - i


D2 = save(diffuser(2.0), "2_diffuser.stl")      # face thickness

# ---------- 3. reader carrier: no open slots inside the light chamber ----------
ears = [(44.0 * np.cos(np.radians(a)), 44.0 * np.sin(np.radians(a))) for a in (90, 210, 330)]
car = cyl(CAR_R, 0, CAR_T)
for x, y in ears:
    car += CrossSection.batch_hull([CrossSection.circle(4.0).translate((x, y)),
                                    CrossSection.circle(6.0).translate((x * 0.8, y * 0.8))]).extrude(EAR_T)
    car -= cyl(3.6, EAR_T, 5, x, y)                                                      # room for the screw head
    car -= cyl(1.7, -1, 8, x, y)
car -= cyl(40.1, -0.01, 1.01) - cyl(37.9, -0.1, 1.2)                                     # groove for the shield tongue
car -= cyl(34.8, -0.01, 1.01) - cyl(30.2, -0.1, 1.2)                                     # room for solder joints behind the LED ring
fw, fh, ft = PN_W + 0.6, PN_H + 0.6, 1.6
frame = box(-fw / 2 - ft, fw / 2 + ft, -fh / 2 - ft, fh / 2 + ft, CAR_T, CAR_T + PN_T + 1.4) \
    - box(-fw / 2, fw / 2, -fh / 2, fh / 2, CAR_T - 0.1, CAR_T + 5)
frame -= box(-8, 8, fh / 2 - 1, fh / 2 + ft + 1, CAR_T + 0.6, CAR_T + 6)
car += frame
car -= box(-5, 5, 30.6, 34.4, -1, CAR_T + 1)                                             # LED wires: hidden behind the LED ring board
C = save(car, "3_reader_carrier.stl")


# ---------- fit check, in the front plate's frame ----------
def moved(t, z=0.0, y=0.0):
    t = t.copy(); t.vertices = t.vertices + [0, y, z]; return t


def vol(a, b):
    r = trimesh.boolean.intersection([a, b], engine="manifold")
    return 0.0 if r.is_empty else abs(r.volume)


plate = trimesh.load(os.path.join(REV2, "1_front_plate.stl"))
boxm = trimesh.load(os.path.join(REV2, "4_back_box.stl"))
boxm.vertices = np.c_[-boxm.vertices[:, 0], boxm.vertices[:, 1], PLATE_T + BOX_D - boxm.vertices[:, 2]]
if boxm.volume < 0:
    boxm.invert()
led = trimesh.creation.annulus(r_min=LED_ID / 2, r_max=LED_OD / 2, height=1.38)
led.vertices += [0, RING_Y, LED_Z + 0.01 + 0.69]
chips = []
for k in range(16):
    c = trimesh.creation.box(extents=(5, 5, 1.6))
    c.apply_transform(trimesh.transformations.rotation_matrix(2 * np.pi * k / 16, [0, 0, 1], point=[-(LED_OD + LED_ID) / 4, 0, 0]))
    c.vertices += [(LED_OD + LED_ID) / 4, RING_Y, LED_Z - 0.8 - 0.01]
    chips.append(c)
ZW = PLATE_T + BOX_D                                                                     # wall face, in the plate's frame
Y0 = -70.0 + 2.4 + 0.4                                                                   # board bottom edge
ZB = 3.0 + 4.0 + 1.6                                                                     # board top above the wall face


def blk(x0, x1, y0, y1, h0, h1):
    """Block given in board coordinates (x right, y down from the top edge, seen from the front), height above the board top."""
    return trimesh.creation.box(bounds=[[-(x1 - 27.0), Y0 + 46.0 - y1, ZW - ZB - h1], [-(x0 - 27.0), Y0 + 46.0 - y0, ZW - ZB - h0]])


board = trimesh.util.concatenate([
    blk(0, 54, 0, 46, -1.6, 0),            # board
    blk(22.0, 40.0, 22.0, 46.0, 0, 15.5),  # ESP32-S3-Zero on its sockets
    blk(3.0, 13.0, 0.5, 9.5, 0, 10.2),     # C1
    blk(14.0, 25.0, 1.1, 7.9, 0, 11.5),    # LED connector with plug
    blk(46.6, 53.4, 14.0, 32.5, 0, 11.5),  # PN532 connector with plug
    blk(1.1, 7.9, 20.7, 31.7, 0, 11.5),    # Pi serial connector with plug
    blk(41.5, 53.5, 33.5, 45.5, 0, 9.5),   # buzzer
])
board_top = ZW - ZB - 15.5
heads = []
for x, y in ears:
    h = trimesh.creation.cylinder(radius=3.0, height=2.4)
    h.vertices += [x, y + RING_Y, CAR_Z + EAR_T + 1.21]
    heads.append(h)
parts = {"front plate": plate, "back box": boxm, "shield": moved(S, y=RING_Y), "diffuser 2.0": moved(D2, y=RING_Y),
         "carrier": moved(C, CAR_Z, RING_Y), "LED ring": led, "LED chips": trimesh.util.concatenate(chips), "board": board,
         "screw heads": trimesh.util.concatenate(heads)}
names, bad = list(parts), 0
for i, a in enumerate(names):
    for b in names[i + 1:]:
        v = vol(parts[a], parts[b])
        if v > 0.5:
            bad += 1
            print("  CLASH %s / %s %.2f mm3" % (a, b, v))
print("clashes:", bad)
print("ESP32 top to the back of the carrier: %.1f mm" % (board_top - (CAR_Z + CAR_T)))

# ---------- light paths: rays from the LEDs must not reach the box or the plate ----------
opaque = trimesh.util.concatenate([parts["shield"], parts["carrier"], parts["LED ring"]])
rng = np.random.default_rng(1)
n = 60000
a = rng.uniform(0, 2 * np.pi, n)
r = np.where(rng.random(n) < 0.5, (LED_OD + LED_ID) / 4, 34.8 * np.sqrt(rng.random(n)))   # LEDs and light bounced off the chamber
r = np.where(r > 33.4, 33.4, r)
z = np.where(r == (LED_OD + LED_ID) / 4, LED_Z - 1.7, rng.uniform(6.5, 9.0, n))
o = np.c_[r * np.cos(a), r * np.sin(a) + RING_Y, z]
d = rng.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]
hit = opaque.ray.intersects_any(o, d)
free = ~hit
t = (0 - o[free][:, 2]) / d[free][:, 2]
p = o[free] + d[free] * t[:, None]
front = (t > 0) & (np.hypot(p[:, 0], p[:, 1] - RING_Y) < VIEW_R + 0.05)
print("rays: %d, out through the white window: %d, anywhere else: %d" % (n, front.sum(), (~front).sum()))

# ---------- picture ----------
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch
COL = {"front plate": "#e8e8e8", "back box": "#c9ced6", "shield": "#2233dd", "diffuser 2.0": "#f2c14e", "carrier": "#5566ee",
       "LED ring": "#2e9e4f", "LED chips": "#d0352b", "board": "#9ed3ac", "screw heads": "#8a8a8a"}
fig, ax = plt.subplots(1, 2, figsize=(13, 9), gridspec_kw={"width_ratios": [1, 1.25]})
for k, axx in enumerate(ax):
    for nme, p in parts.items():
        s = p.section(plane_origin=[0, 0, 0], plane_normal=[1, 0, 0])
        if s is None:
            continue
        vs, cs = [], []
        for c in s.discrete:
            vs += [(PLATE_T + BOX_D - q[2], q[1]) for q in c]
            cs += [Path.MOVETO] + [Path.LINETO] * (len(c) - 2) + [Path.CLOSEPOLY]
        axx.add_patch(PathPatch(Path(vs, cs), fc=COL[nme], ec="black", lw=0.5, label=nme if nme != "diffuser 2.0" else "white diffuser (shown yellow)"))
    axx.set_aspect("equal"); axx.tick_params(labelsize=7); axx.set_xlabel("mm from the wall", fontsize=8)
ax[0].set_xlim(-2, 46); ax[0].set_ylim(-72, 72); ax[0].set_title("Whole station, cut through the middle", fontsize=10)
ax[1].set_xlim(24, 46); ax[1].set_ylim(18, 46); ax[1].set_title("Top edge of the light, enlarged", fontsize=10)
h, l = ax[0].get_legend_handles_labels()
fig.legend(h, l, loc="lower center", ncol=5, fontsize=9, frameon=False)
fig.suptitle("BOS-1 revision 4, cut through the middle (wall left, front right). Station board v1.1 at the bottom", fontsize=12)
fig.subplots_adjust(bottom=0.12, top=0.91)
fig.savefig(os.path.join(HERE, "rev4_section.png"), dpi=110, facecolor="white")
