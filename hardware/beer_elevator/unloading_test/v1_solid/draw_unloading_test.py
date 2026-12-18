"""Picture of the bench test: 3D view, labelled parts and a section with the key sizes."""
import math, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import make_unloading_test as u
BLUE, GREY, WHITE, GREEN = (.16, .36, .78), (.45, .48, .50), (.86, .87, .89), (.20, .58, .36)
ORANGE, CAR, CAN = (.93, .55, .18), (.25, .27, .30), (.70, .80, .92)


def render(items, az, el, px=1500, py=1000, scale=5.0, centre=(0, 0, 20)):
    a, e = math.radians(az), math.radians(el)
    f = np.array([-math.cos(e) * math.cos(a), -math.cos(e) * math.sin(a), -math.sin(e)]); r = np.array([-math.sin(a), math.cos(a), 0]); up = np.cross(r, f)
    img = np.ones((py, px, 3)); zb = np.full((py, px), 1e9); ids = np.zeros((py, px), int)
    L = np.array([.25, -.5, .85]); L /= np.linalg.norm(L)
    for n, (m, col) in enumerate(items, 1):
        t = u.tm(m); v = t.vertices - np.array(centre); sx, sy, sz = v @ r * scale + px / 2, py / 2 - v @ up * scale, v @ f
        for tri, nn in zip(t.faces, t.face_normals):
            if nn @ f > 0: continue
            X, Y, Z = sx[tri], sy[tri], sz[tri]
            x0, x1, y0, y1 = max(int(X.min()), 0), min(int(X.max()) + 1, px - 1), max(int(Y.min()), 0), min(int(Y.max()) + 1, py - 1)
            if x0 > x1 or y0 > y1: continue
            d = (Y[1] - Y[2]) * (X[0] - X[2]) + (X[2] - X[1]) * (Y[0] - Y[2])
            if abs(d) < 1e-9: continue
            gx, gy = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1))
            w0 = ((Y[1] - Y[2]) * (gx - X[2]) + (X[2] - X[1]) * (gy - Y[2])) / d; w1 = ((Y[2] - Y[0]) * (gx - X[2]) + (X[0] - X[2]) * (gy - Y[2])) / d; w2 = 1 - w0 - w1
            z = w0 * Z[0] + w1 * Z[1] + w2 * Z[2]; s = (w0 >= -1e-6) & (w1 >= -1e-6) & (w2 >= -1e-6) & (z < zb[y0:y1 + 1, x0:x1 + 1])
            zb[y0:y1 + 1, x0:x1 + 1][s] = z[s]; img[y0:y1 + 1, x0:x1 + 1][s] = np.clip(np.array(col) * (.50 + .55 * max(nn @ L, 0)), 0, 1); ids[y0:y1 + 1, x0:x1 + 1][s] = n
    g = np.where(zb > 1e8, 400, zb); ed = np.zeros_like(g, bool)
    for ax in (0, 1):
        q = np.abs(np.diff(g, axis=ax)) > 2.5; i = np.abs(np.diff(ids, axis=ax)) > 0; k = q | i
        if ax == 0: ed[1:] |= k
        else: ed[:, 1:] |= k
    img[ed] = img[ed] * .35
    proj = lambda p: ((np.array(p, float) - centre) @ r * scale + px / 2, py / 2 - (np.array(p, float) - centre) @ up * scale)
    return img, proj


p = u.placed(1); t = math.radians(8)
d = u.FLOOR_L - u.CAN_R - 1
start = u.rod(u.CAN_R, u.HX - d, u.HZ + u.FLOOR_T + u.CAN_R, -u.CAN_L / 2, u.CAN_L / 2); start = u.tilt(start, 8)
items = [(p["track_plate"], WHITE), (p["ramp_block"], BLUE), (p["tilting_floor"], WHITE), (p["angle_block"], ORANGE), (p["catch_wall"], GREEN), (p["saddle_a"], ORANGE), (p["saddle_b"], ORANGE), (u.car, CAR), (start, CAN)]
img, pr = render(items, -118, 34, 1700, 1150, 5.0, (-35, 0, 25))
fig = plt.figure(figsize=(17, 17.5)); ax = fig.add_axes([0, .50, 1, .46]); ax.imshow(img); ax.axis("off")
ax.set_title("Can unloading bench test (draft): before the can rolls", fontsize=22, loc="left", x=.03, weight="bold")


def lab(n, txt, at, to, proj=pr, axx=ax):
    x, y = proj(at); axx.annotate("%s  %s" % (n, txt), (x, y), xytext=to, fontsize=15, arrowprops=dict(arrowstyle="-", lw=1.3), bbox=dict(fc="white", ec=".4", boxstyle="round,pad=.35"))


lab(1, "Track plate, printed HO rails", (0, -112, -4), (1130, 1090)); lab(2, "Ramp block", (-60, -72, 5), (560, 1110)); lab(3, "Tilting floor (your cart floor)", (-120, -72, 33), (40, 985))
lab(4, "Angle block: 5, 8 or 12 degrees", (u.MARK - 15, -19, 0), (20, 1085)); lab(5, "Two triangle saddles on your car", (0, -38, 19), (1270, 930)); lab(6, "Catch wall and sensor mount", (38, -50, 60), (1240, 190)); lab("", "355 mL can", (-118, 0, 100), (300, 60))

bx = fig.add_axes([.03, .02, .66, .46]); bx.set_aspect("equal"); bx.axis("off"); bx.set_title("Section through the middle, sizes in mm", fontsize=19, loc="left", weight="bold")


def sec(m, col, y=0.0):
    c = m.rotate((-90, 0, 0)).slice(y)
    from matplotlib.path import Path; from matplotlib.patches import PathPatch
    V, C = [], []
    for q in c.to_polygons():
        q = np.array(q); V += [*q, q[0]]; C += [1] + [2] * (len(q) - 1) + [79]
    if V: bx.add_patch(PathPatch(Path(V, C), fc=col, ec="k", lw=.9))


sec(p["track_plate"], WHITE, 10); sec(p["ramp_block"], BLUE, 10); sec(p["tilting_floor"], WHITE, 10); sec(p["angle_block"], ORANGE, 10); sec(p["catch_wall"], GREEN, 0); sec(u.car, CAR, 60); sec(p["saddle_a"], ORANGE, -38)
bx.add_patch(plt.Rectangle((u.WALL_X, u.CZ - 30), u.FOAM, 17, fc="gold", ec="k", lw=.8)); bx.add_patch(plt.Rectangle((u.WALL_X, u.CZ + 13), u.FOAM, 14, fc="gold", ec="k", lw=.8))
bx.add_patch(Circle((0, u.CZ), u.CAN_R, fc=CAN + (.55,), ec="k", lw=1.2))
C0 = np.array([u.HX, u.HZ]); v = np.array([-d, u.FLOOR_T + u.CAN_R]); c0 = C0 + [v[0] * math.cos(t) + v[1] * math.sin(t), -v[0] * math.sin(t) + v[1] * math.cos(t)]
bx.add_patch(Circle(c0, u.CAN_R, fc="none", ec=".4", lw=1.2, ls="--")); bx.add_patch(Circle((-40, u.TIP_Z + 18.5 * u.TR + u.CAN_R / math.cos(u.RAMP)), u.CAN_R, fc="none", ec=".4", lw=1.2, ls="--"))
bx.add_patch(plt.Rectangle((u.SENSOR_X, u.CZ - 6), 1.8, 12, fc="purple", ec="k")); bx.plot([u.SENSOR_X, u.CAN_R], [u.CZ, u.CZ], color="r", lw=1.6, ls=":")
bx.text(u.SENSOR_X + 4, u.CZ, "VL53L0X\nsensor", fontsize=13, va="center"); bx.text(0, u.CZ, "can, seated", ha="center", va="center", fontsize=13)


def dim(x0, x1, z, txt, off=3):
    bx.annotate("", (x0, z), (x1, z), arrowprops=dict(arrowstyle="<->", lw=1.1)); bx.text((x0 + x1) / 2, z + off, txt, ha="center", fontsize=13)


dim(u.CAN_R, u.SENSOR_X, u.CZ + 36, "40 to sensor"); dim(-55, 0, -17, "55: cart floor edge to track centre", -8); bx.plot([-55, -55], [-19, 24], "k:", lw=.8); bx.plot([0, 0], [-19, 12], "k:", lw=.8)
bx.annotate("3 gap", (u.CAN_R + 1.5, u.CZ - 22), (14, u.CZ + 42), fontsize=13, arrowprops=dict(arrowstyle="->")); bx.text(u.WALL_X + 8, u.CZ - 26, "soft foam", fontsize=12, color="darkgoldenrod", weight="bold")
h = u.TIP_Z + (u.TIP_X + 55) * u.TR
bx.annotate("cart floor edge %.0f\nabove top of rail" % h, (-66, h - 5), (-105, -24), fontsize=13, ha="center", arrowprops=dict(arrowstyle="->"))
bx.set_xlim(-172, 100); bx.set_ylim(-30, 118)

it2 = [(u.car, CAR), (p["saddle_a"], ORANGE), (p["saddle_b"], ORANGE)]
img2, pr2 = render(it2, -60, 35, 800, 560, 4.3, (0, 0, 12)); cx = fig.add_axes([.69, .20, .30, .24]); cx.imshow(img2); cx.axis("off"); cx.set_title("Triangles on the flat car", fontsize=17, weight="bold")
cx.text(400, 640, "Fit between the side rails, held with\ndouble-sided tape. Same on both sides,\nso the car can face either way.", ha="center", va="center", fontsize=13)
fig.savefig("unloading_test_draft.png", dpi=80, facecolor="w")
