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
start = u.tilt(u.rod(u.CAN_R, u.HX - d, u.HZ + u.FLOOR_T + u.CAN_R, -u.CAN_L / 2, u.CAN_L / 2), 8)
FR, FL = [(p["frame"], BLUE)], [(p["tilting_floor"], WHITE), (p["angle_prop"], ORANGE)]
SA = [(p["saddle_a"], ORANGE), (p["saddle_b"], ORANGE)]
fig = plt.figure(figsize=(18, 17)); fig.text(.03, .965, "Can unloading bench test, version 2: open frame", fontsize=24, weight="bold")


def panel(rect, items, title, labels, scale, centre, size=(1150, 900)):
    img, pr = render(items, -118, 34, *size, scale, centre); ax = fig.add_axes(rect); ax.imshow(img); ax.axis("off"); ax.set_title(title, fontsize=18, loc="left", weight="bold")
    for txt, at, to in labels:
        ax.annotate(txt, pr(at), xytext=to, fontsize=14, arrowprops=dict(arrowstyle="-", lw=1.3), bbox=dict(fc="white", ec=".4", boxstyle="round,pad=.35"))


panel([.01, .50, .49, .44], FR + FL + SA, "What you print", [("1  Frame, one piece", (72, -36, -3), (760, 800)), ("2  Tilting floor", (-150, -36, 36), (30, 690)),
      ("3  Angle prop: 5, 8 or 12 degrees", (u.MARK - 16, -17, 5), (60, 800)), ("4  Two triangle saddles", (0, -36, 20), (560, 880)), ("Foam goes on these two pads", (38, 36, 58), (480, 40)), ("Sensor goes on the back", (74, 0, 58), (780, 110))], 4.6, (-38, 0, 25))
panel([.50, .50, .49, .44], FR + FL + SA + [(u.car, CAR), (start, CAN)], "With your car and a can, before it rolls", [], 4.6, (-38, 0, 25))
bx = fig.add_axes([.05, .02, .90, .45]); bx.set_aspect("equal"); bx.axis("off"); bx.set_title("Side view, sizes in mm", fontsize=18, loc="left", weight="bold")
from matplotlib.path import Path; from matplotlib.patches import PathPatch


def sec(m, col, y=0.0):
    V, C = [], []
    for q in m.rotate((-90, 0, 0)).slice(y).to_polygons():
        q = np.array(q); V += [*q, q[0]]; C += [1] + [2] * (len(q) - 1) + [79]
    if V: bx.add_patch(PathPatch(Path(V, C), fc=col, ec="k", lw=.9))


sec(p["frame"], BLUE, -36); sec(p["frame"], BLUE, 0); sec(p["tilting_floor"], WHITE, -36); sec(p["angle_prop"], ORANGE, 0); sec(u.car, CAR, 60); sec(p["saddle_a"], ORANGE, -36)
bx.add_patch(plt.Rectangle((u.WALL_X, u.CZ - 9), u.FOAM, 18, fc="gold", ec="k", lw=.8)); bx.add_patch(Circle((0, u.CZ), u.CAN_R, fc=CAN + (.55,), ec="k", lw=1.2))
C0 = np.array([u.HX, u.HZ]); v = np.array([-d, u.FLOOR_T + u.CAN_R]); c0 = C0 + [v[0] * math.cos(t) + v[1] * math.sin(t), -v[0] * math.sin(t) + v[1] * math.cos(t)]
for c in (c0, (-40, u.TIP_Z + 18.5 * u.TR + u.CAN_R / math.cos(u.RAMP))): bx.add_patch(Circle(c, u.CAN_R, fc="none", ec=".4", lw=1.2, ls="--"))
bx.add_patch(plt.Rectangle((u.SENSOR_X, u.CZ - 9), 1.8, 18, fc="purple", ec="k")); bx.plot([u.SENSOR_X, u.CAN_R], [u.CZ, u.CZ], color="r", lw=1.6, ls=":")
bx.text(u.SENSOR_X + 5, u.CZ, "VL53L0X sensor", fontsize=13, va="center"); bx.text(0, u.CZ, "can, seated", ha="center", va="center", fontsize=13)


def dim(x0, x1, z, txt, off=3):
    bx.annotate("", (x0, z), (x1, z), arrowprops=dict(arrowstyle="<->", lw=1.1)); bx.text((x0 + x1) / 2, z + off, txt, ha="center", fontsize=13)


dim(u.CAN_R, u.SENSOR_X, u.CZ + 20, "40 to sensor"); dim(-55, 0, -13, "55: cart floor edge to track centre", -7); bx.plot([-55, -55], [-15, 25], "k:", lw=.8); bx.plot([0, 0], [-15, 12], "k:", lw=.8)
bx.annotate("foam, 3 gap to can", (u.CAN_R + 1.5, u.CZ + 3), (44, u.CZ + 33), fontsize=13, arrowprops=dict(arrowstyle="->"))
bx.annotate("cart floor edge %.0f above top of rail" % (u.TIP_Z + (u.TIP_X + 55) * u.TR), (-55.5, 25), (-100, -17), fontsize=13, ha="center", arrowprops=dict(arrowstyle="->"))
bx.set_xlim(-172, 112); bx.set_ylim(-24, 106)
fig.savefig("unloading_test_v2.png", dpi=80, facecolor="w")
