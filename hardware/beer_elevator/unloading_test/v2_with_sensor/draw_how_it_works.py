"""Step-by-step picture of one can roll, from the roll simulation at 8 degrees, drawn on the version 2 parts."""
import math
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, PathPatch, Polygon
from matplotlib.path import Path
import make_unloading_test as u
import roll_simulation as r

r.SEAT, r.TIP, r.EDGE_X = u.SEAT, (u.TIP_X, u.TIP_Z), -55.5
tr = []
res = r.run(8, k=0.3, guide=False, far=17.0, trace=tr, T=1.6)
tr = np.array(tr)
print("result", res)
BLUE, WHITE, ORANGE, CAR, CAN, FOAM = (.16, .36, .78), (.80, .82, .85), (.93, .55, .18), (.25, .27, .30), (.70, .80, .92), "gold"
p = u.placed(1)


def outline(m, y):
    V, C = [], []
    for q in m.rotate((-90, 0, 0)).slice(y).to_polygons():
        q = np.array(q); V += [*q, q[0]]; C += [1] + [2] * (len(q) - 1) + [79]
    return V, C


SHAPES = [(outline(p["frame"], -36), BLUE), (outline(p["frame"], 0), BLUE), (outline(p["tilting_floor"], -36), WHITE), (outline(p["angle_prop"], 0), ORANGE)]
carv = outline(u.car + p["saddle_a"].translate((0, -u.YF, 0)), 60 - 60)          # car with a saddle, cut through the middle


def frame_at(ax, t, title, note, sensor=None):
    i = int(np.argmin(abs(tr[:, 0] - t))); _, cx, cz, ca, kx, kz, ka = tr[i]
    for (V, C), col in SHAPES:
        ax.add_patch(PathPatch(Path(V, C), fc=col, ec="k", lw=.7))
    V = np.array(carv[0]); c, s = math.cos(ka), math.sin(ka)
    V = (V - [0, 8.0]) @ [[c, s], [-s, c]] + [kx, kz]                              # move with the simulated car (it rocks a little)
    ax.add_patch(PathPatch(Path(V, carv[1]), fc=CAR, ec="k", lw=.7))
    ax.add_patch(plt.Rectangle((u.WALL_X, u.CZ - 9), u.FOAM, 18, fc=FOAM, ec="k", lw=.6))
    ax.add_patch(plt.Rectangle((u.SENSOR_X, u.CZ - 9), 1.8, 18, fc="purple", ec="k", lw=.6))
    ax.add_patch(Circle((cx, cz), u.CAN_R, fc=CAN, ec="k", lw=1.2))
    ax.plot([cx, cx + 0.8 * u.CAN_R * math.cos(ca)], [cz, cz + 0.8 * u.CAN_R * math.sin(ca)], color=".25", lw=2)   # shows the can turning
    if sensor:
        ax.plot([u.SENSOR_X, cx + u.CAN_R], [u.CZ, u.CZ], color="r", lw=2, ls=":")
        ax.text(u.SENSOR_X - 2, u.CZ + 16, sensor, fontsize=13, color="darkred", ha="right", weight="bold")
    ax.set_xlim(-165, 85); ax.set_ylim(-14, 104); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title(title, fontsize=16, loc="left", weight="bold")
    ax.text(-160, -6, note, fontsize=13, va="top", wrap=True)


# times picked from the trace: start, on the ramp, over the tip, at the pad, settled
x = tr[:, 1]
t_ramp = tr[np.argmax(x > -42), 0]; t_tip = tr[np.argmax(x > -14), 0]
t_pad = tr[np.argmax(x), 0]; t_end = tr[-1, 0]
STEPS = [(0.0, "1  Cart floor tips", "The mechanical stop at the top tips the cart floor. Here the angle prop sets 5, 8 or 12 degrees.", None),
         (t_ramp, "2  Can rolls down the ramp", "It rolls off the floor onto the two ramp runners, 8 degrees down towards the track.", None),
         (t_tip, "3  Over the ramp tip", "The tip stops 21.5 mm from the track centre, clear of the car. The can drops about 5 mm.", None),
         (t_pad, "4  Stopped by the foam pads", "The frame takes the hit, not the car. Without the pads the car tips over every time.", None),
         (t_end, "5  Settles in the triangles", "The can rolls back into the two saddles and sits centred over the rails.", "about 40 mm: BEER ON TRAIN"),
         (t_end, "6  Train pulls away", "The can slides out along the track, at least 2.3 mm clear of the frame. The sensor then reads far.", None)]
fig, axs = plt.subplots(3, 2, figsize=(17, 12.5))
fig.suptitle("How the can unloading test works (side view, simulated at 8 degrees)", fontsize=22, weight="bold", x=.03, ha="left", y=.995)
for ax, (t, title, note, sensor) in zip(axs.flat, STEPS):
    frame_at(ax, t, title, note, sensor)
ax = axs.flat[5]                                                                  # step 6: show the can leaving along the track
for a in list(ax.patches)[-3:]:
    if isinstance(a, Circle): a.set_alpha(.25)
ax.annotate("car and can move\nout of the page,\nalong the track", (-25, u.CZ + 10), (-160, 62), fontsize=13, ha="left", arrowprops=dict(arrowstyle="->", lw=1.5))
ax.text(u.SENSOR_X - 2, u.CZ + 16, "far: no can", fontsize=13, color="darkred", ha="right", weight="bold")
plt.tight_layout(rect=(0, 0, 1, .97)); fig.savefig("how_it_works.png", dpi=72, facecolor="w")
print("times", [round(s[0], 2) for s in STEPS])
