"""Pictures for the pinch hazard study of the train lifter, layout P3.

py -B draw_pinch.py            both sheets
py -B draw_pinch.py options    pinch_options.png
py -B draw_pinch.py rec        pinch_recommended.png

Reuses the drawing code and solids of ../pusher_test_p3 (read only) and the numpy renderer in ../sensor_housings.
Numbers come from check_pinch.json (run calc_pinch.py first). Nothing here is built or measured.
"""
import sys, os, json, math, io, contextlib
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
DC = os.path.dirname(HERE)
P3 = os.path.join(DC, "pusher_test_p3")
sys.path.insert(0, P3); sys.path.insert(0, os.path.join(DC, "sensor_housings"))
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch, FancyBboxPatch, Polygon
_argv, sys.argv = sys.argv, ["draw_pinch"]
with contextlib.redirect_stdout(io.StringIO()):
    import draw_train_lifter_p3 as D
sys.argv = _argv
P, M, A = D.P, D.M, D.A
INK, GREY, BLUE, RED, GREEN, NEW = D.INK, D.GREY, D.BLUE, D.RED, D.GREEN, D.NEW
MAG, AMB, STEEL, ORANGE, ROOMB = "#c2185b", "#e08a00", "#9aa3ad", "#f0a23c", "#4f8fd6"
CK = json.load(open(os.path.join(HERE, "check_pinch.json")))
N = CK["numbers"]
NV = "NOT VERIFIED: calculations only. Hobby safety study, not a certified assessment"
T_SHOW = 20.0
LINK_N = N["link"]["release_N"]; BD = N["backdrive_motor_off"]; AF = N["after_change"]; AB = N["as_built"]


def stamp(fig):
    fig.text(0.995, 0.995, NV, fontsize=10, color=RED, ha="right", va="top", weight="bold")


def tag(ax, xy, text, color=MAG, r=4.6, fs=8.5, z=60):
    ax.add_patch(Circle(xy, r, fc="white", ec=color, lw=1.6, zorder=z))
    ax.text(xy[0], xy[1], text, fontsize=fs, color=color, ha="center", va="center", weight="bold", zorder=z + 1)


def note(ax, text, xy, xytext, fs=8.0, color=INK, ha="left"):
    ax.annotate(text, xy=xy, xytext=xytext, fontsize=fs, color=color, ha=ha, va="center", zorder=70, arrowprops=dict(arrowstyle="-", color=color, lw=0.8, shrinkA=1, shrinkB=1),
                bbox=dict(fc="white", ec="none", pad=0.8, alpha=0.93))


def arr(ax, a, b, color=INK, lw=1.4, style="-|>", z=50, ms=11, ls="-"):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=ms, color=color, lw=lw, zorder=z, shrinkA=0, shrinkB=0, ls=ls))


def box(ax, x, y, w, h, text, fc="white", ec=INK, fs=8.4, lw=1.0, tc=INK, weight="normal", z=5):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.0,rounding_size=0.012", fc=fc, ec=ec, lw=lw, zorder=z))
    ax.text(x + w / 2, y + h / 2, text, fontsize=fs, color=tc, ha="center", va="center", zorder=z + 1, weight=weight, linespacing=1.2)


# =====================================================================================================================
# sheet 2: recommended design
# =====================================================================================================================
def link_detail(ax):
    """Schematic of one magnetic link (wall side shown), seated and released. Not to scale."""
    ax.set_xlim(0, 200); ax.set_ylim(0, 150); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("D. The release link (wall side shown; the room side is the mirror image). Schematic, not to scale", fontsize=9.8, color=INK, loc="left", pad=4)

    def one(y0, shift, label):
        # carriage cross beam with a channel
        ax.add_patch(Rectangle((30, y0), 44, 34, fc=ORANGE, ec=INK, lw=0.9, alpha=0.85, zorder=3))
        ax.add_patch(Rectangle((30, y0 + 11), 44, 12, fc="white", ec=INK, lw=0.6, zorder=4))
        ax.text(52, y0 + 39, "wall carriage cross beam\n(on the two rods)", fontsize=7.6, ha="center", va="bottom", color=INK)
        # rack bar: tail in the channel, shoulder, teeth toward the pinion
        x = 74 + shift
        ax.add_patch(Rectangle((x - 58, y0 + 12), 58, 10, fc=STEEL, ec=INK, lw=0.7, zorder=5))            # tail
        ax.add_patch(Rectangle((x, y0 + 4), 9, 26, fc=STEEL, ec=INK, lw=0.9, zorder=6))                     # shoulder
        ax.add_patch(Rectangle((x + 9, y0 + 12), 92 - shift, 10, fc=STEEL, ec=INK, lw=0.7, zorder=5))       # rack bar
        xs = np.arange(x + 14, x + 9 + 92 - shift - 3, 5.0)
        for a in xs: ax.add_patch(Polygon([(a, y0 + 22), (a + 1.2, y0 + 25.5), (a + 2.6, y0 + 25.5), (a + 3.8, y0 + 22)], fc=STEEL, ec=INK, lw=0.5, zorder=5))
        # magnet in the beam face and steel screw in the shoulder
        ax.add_patch(Rectangle((70, y0 + 25), 4, 8, fc=RED, ec=INK, lw=0.6, zorder=7))
        ax.add_patch(Rectangle((x - 1.5, y0 + 26.5), 12.5, 5, fc="#555b61", ec=INK, lw=0.6, zorder=8))
        # lever switch on the beam, pressed by the shoulder
        ax.add_patch(Rectangle((62, y0 + 1), 12, 7, fc="#222222", ec=INK, lw=0.6, zorder=7))
        ax.plot([74, 74 + (1.5 if shift == 0 else 5)], [y0 + 6.5, y0 + (6.5 if shift == 0 else 9)], color=INK, lw=1.4, zorder=8)
        ax.text(0, y0 + 44, label, fontsize=9.0, color=INK, va="center", weight="bold")
        return x

    x = one(100, 0, "SEATED")
    note(ax, "magnet 10 x 3 in the beam face", (72, 129), (84, 146), fs=7.6, color=RED)
    note(ax, "M4 steel screw in the rack shoulder:\nturn it to set the release force to %.0f N" % LINK_N, (x + 8, 129), (120, 136), fs=7.6)
    note(ax, "lever switch, closed while seated,\nin series with this plate's IN switch", (66, 102), (84, 91), fs=7.6)
    arr(ax, (150, 117), (176, 117), BLUE); ax.text(128, 108, "closing: the pinion pulls the rack;\nthe pull reaches the carriage\nonly through the magnet", fontsize=7.6, color=BLUE, va="top")
    x = one(22, 26, "RELEASED")
    arr(ax, (74, 16), (x, 16), MAG, style="<|-|>"); ax.text((74 + x) / 2, 11, "lost motion, up to %.0f\n(the rest of the stroke)" % AF["lost_motion_mm"], fontsize=7.6, color=MAG, ha="center", va="top")
    ax.text(124, 62, "The plate and carriage stay behind on the\nball bushings: about %.0f N to move by hand,\nmotor on or off. Opening is a solid drive:\nthe shoulder pushes the beam home and\nthe magnet seats again." % round(AF["after_release_N"]), fontsize=7.6, color=INK, va="center")
    arr(ax, (28, 30), (6, 30), RED); ax.text(0, 12, "hand pushes\nthe plate open", fontsize=7.6, color=RED, ha="left", va="center")


def state_machine(ax):
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    ax.set_title("E. Firmware states. Black: the P3 states, kept. Magenta: added", fontsize=9.8, color=INK, loc="left", pad=4)
    w, h = 0.135, 0.10; ys = 0.80
    names = [("IDLE\nTRAIN OK high\ndriver off", 0.0), ("CHECK\nbeams, switches,\nstop loop, heartbeat", 0.155), ("APPROACH\n12 N setting\nto both IN at 8.5", 0.31), ("LIFT\n48 N setting; link\n%.0f N on each plate" % LINK_N, 0.465),
             ("DWELL\nheld closed,\nbeams read", 0.62), ("OPEN\n6 N setting,\nsolid drive", 0.775)]
    for t, x in names: box(ax, x, ys, w, h, t, fs=7.6)
    for i in range(5): arr(ax, (names[i][1] + w, ys + h / 2), (names[i + 1][1], ys + h / 2), INK, lw=1.1, ms=9)
    box(ax, 0.775, 0.60, w, h, "VERIFY\nboth HOME,\ncan gone", fs=7.6); arr(ax, (0.842, ys), (0.842, 0.70), INK, lw=1.1, ms=9)
    ax.plot([0.775, 0.0675, 0.0675], [0.65, 0.65, ys - 0.004], color=INK, lw=1.1); arr(ax, (0.0675, ys - 0.03), (0.0675, ys), INK, lw=1.1, ms=9)
    ax.text(0.42, 0.662, "can delivered: back to IDLE", fontsize=7.2, color=INK, ha="center")
    # release path
    box(ax, 0.31, 0.36, 0.29, 0.13, "RELEASE\nstop stepping within 16 steps (0.33 mm, %.0f ms with the switch)\nthen open to HOME at 10 mm/s and the 6 N setting\nthen driver off" % AF["detect_ms"], fc="#fdeef4", ec=MAG, fs=7.6, lw=1.5)
    for x in (0.31 + w / 2, 0.465 + w / 2, 0.62 + w / 2): arr(ax, (x, ys), (min(max(x, 0.33), 0.58), 0.49), MAG, lw=1.3, ms=10)
    ax.text(0.615, 0.565, "an IN input opens after 8.5 (link let go,\nswitch or wire fault), IN not made by 10.0 (stall),\nheartbeat lost, time limit", fontsize=7.4, color=MAG, va="center")
    box(ax, 0.31, 0.13, 0.29, 0.13, "LOCKOUT (latched)\nTRAIN OK low, driver off, plates free by hand\nreset needs: STOP pressed and released at the unit,\nthen RESET from the Pi with the heartbeat running", fc="#fdeef4", ec=MAG, fs=7.6, lw=1.5)
    arr(ax, (0.455, 0.36), (0.455, 0.26), MAG, lw=1.3, ms=10)
    box(ax, 0.0, 0.13, 0.20, 0.13, "RECOVER (P3, kept)\nopens slowly, never closes,\nboth HOME, links seated", fs=7.6)
    arr(ax, (0.31, 0.195), (0.20, 0.195), MAG, lw=1.3, ms=10); ax.plot([0.0675, 0.0675], [0.26, 0.60], color=INK, lw=1.1); ax.plot([0.0675, 0.0675], [0.60, 0.65], color=INK, lw=1.1)
    # safe off
    box(ax, 0.70, 0.30, 0.30, 0.19, "SAFE OFF (any state)\nSTOP loop on J6 open: stop button, cover\nswitch 1 or a broken wire. The firmware stops\nstepping and turns the driver off.\nThe second button contact and cover switch 2\nopen J2: no motor supply, with or without firmware.", fc="#fff4e0", ec=AMB, fs=7.6, lw=1.5)
    arr(ax, (0.70, 0.33), (0.60, 0.22), AMB, lw=1.3, ms=10)
    box(ax, 0.70, 0.06, 0.30, 0.17, "WATCHDOG, 2 s\nfirmware stopped: the board resets,\nEN is pulled high by R3 (driver off),\nTRAIN OK is pulled low by R32.\nNext start goes through RECOVER.", fc="#fff4e0", ec=AMB, fs=7.6, lw=1.5)
    ax.text(0.0, 0.03, "In every box below the top row the motor is off or opening. Nothing closes the plates except APPROACH and LIFT.", fontsize=7.8, color=INK)


def render3d():
    from r3d_glow import Mesh, mat, MATS, Scene, Camera, render, to_pil
    for name, col, kw in (("ply", (0.80, 0.68, 0.48), {}), ("track", (0.36, 0.27, 0.19), {}), ("stand", (0.78, 0.80, 0.83), {}), ("land", (0.86, 0.79, 0.62), {}), ("tower", (0.84, 0.86, 0.88), {}), ("bay", (0.70, 0.80, 0.68), {}),
                          ("room", (0.30, 0.52, 0.82), {}), ("wall", (0.93, 0.62, 0.22), {}), ("steel", (0.62, 0.66, 0.70), dict(spec=0.6, shin=60.0)), ("dark", (0.20, 0.21, 0.23), {}), ("car", (0.30, 0.42, 0.33), {}),
                          ("can", (0.82, 0.84, 0.88), dict(spec=0.5, shin=40.0)), ("pcb", (0.15, 0.45, 0.20), {}), ("sw", (0.12, 0.12, 0.12), {}), ("shell", (0.45, 0.62, 0.42), dict(alpha=0.26)),
                          ("link", (0.80, 0.08, 0.38), {}), ("stop", (0.85, 0.10, 0.10), {}), ("guard", (0.95, 0.62, 0.05), {})):
        mat(name, col, **kw)
    mm = lambda m, material: (lambda g: Mesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), **MATS[material]))(m.to_mesh())
    SH = D.SH; t = T_SHOW
    x0, x1 = SH["x"][0] - 3.0, SH["x"][1] + 3.0; y1 = SH["y"][1] + 3.0; zt = SH["z_top"] + 3.0
    pts = [(x, y, P.TABLE) for x in (x0, x1 + 14) for y in (-y1 - 8, y1 + 8)] + [(x, y, zt) for x in (x0, x1) for y in (-y1, y1)]
    pts += [(40.0, -40.0, zt + 34.0), (95.0, 50.0, zt + 20.0), (-20.0, 60.0, zt + 12.0), (150.0, -55.0, zt + 4.0), (-50.0, -70.0, zt + 2.0)]
    outer = P.Manifold.hull_points(pts)
    inner = P.box(SH["x"][0] - 40, SH["x"][1], SH["y"][0], SH["y"][1], P.TABLE - 1, SH["z_top"])
    portal = P.box(-A.OUT_W / 2 - 3, A.OUT_W / 2 + 3, -300, 300, P.TABLE - 1, A.OUT_H + 4)
    shell = outer - inner - portal - P.box(x0 - 50, SH["x"][0], -300, 300, P.TABLE - 1, 300)
    c = D.can_at_travel(t)
    marks = dict(linkW=(-32.0 + t, -14.0, 103.0), linkR=(62.0 - t, 16.5, 116.0), sw1=(SH["x"][1] - 6, -SH["y"][1] + 8, P.TABLE + 8), sw2=(SH["x"][0] + 30, SH["y"][1] - 8, P.TABLE + 8), stop=(SH["x"][1] + 4, -150.0, P.TABLE + 14),
                 shroud=(P.XP, 0.0, 116.0), portal=(0.0, -SH["y"][1] - 3, 60.0), beam=(0.0, 0.0, P.BEAM_ZC))
    bx = lambda p, s: P.box(p[0] - s[0], p[0] + s[0], p[1] - s[1], p[1] + s[1], p[2] - s[2], p[2] + s[2])
    ms = [mm(P.BOARD, "ply"), mm(A.TRACK, "track"), mm(P.ROOM_STAND, "stand"), mm(P.WALL_STAND, "land"), mm(P.TOWER, "tower"), mm(P.BAY, "bay"), mm(P.TIES, "stand"), mm(P.MOTOR, "dark"), mm(P.RODS, "steel"), mm(P.COLLARS, "dark"),
          mm(P.ROLLERS, "steel"), mm(P.pinion(t), "dark"), mm(D.SWALL, "sw"), mm(P.PCB, "pcb"), mm(P.FANS[0], "dark"),
          mm(P.r_at(t, P.ROOM_PLATE), "room"), mm(P.r_at(t, P.CARR_R), "room"), mm(P.w_at(t, P.WALL_PLATE), "wall"), mm(P.w_at(t, P.CARR_W), "wall"), mm(P.r_at(t, P.pins(1)) + P.w_at(t, P.pins(-1)), "steel"),
          mm(A.CAR + A.STRIPS, "car"), mm(A.can_at(c[0], c[1]), "can"),
          mm(bx(marks["linkW"], (5, 9, 12)), "link"), mm(bx(marks["linkR"], (5, 9, 5)), "link"), mm(bx(marks["sw1"], (5, 8, 8)), "stop"), mm(bx(marks["sw2"], (5, 8, 8)), "stop"),
          mm(P.rod_z(11.0, marks["stop"][0] + 14, marks["stop"][1], P.TABLE, P.TABLE + 22) + P.box(marks["stop"][0], marks["stop"][0] + 28, marks["stop"][1] - 16, marks["stop"][1] + 16, P.TABLE, P.TABLE + 10), "stop"),
          mm(P.box(P.XP - 16, P.XP + 16, -9, 9, 113.5, 117.0), "guard"),
          mm(P.rod_x(1.0, 0, 0, -44, 44).rotate((0, 0, math.degrees(math.atan2(P.BEAM_B[1] - P.BEAM_A[1], P.BEAM_B[0] - P.BEAM_A[0])))).translate((0, 0, P.BEAM_ZC)), "link"),
          mm(shell, "shell")]
    W, H = 1180, 760
    sc = Scene(); sc.add(ms); cam = Camera((470.0, -500.0, 360.0), (60.0, -10.0, 45.0), 30.0, W, H)
    im = to_pil(render(sc, cam, ss=2, ao_scale=30, shadow_res=1536, shadow_box=((-240, 240), (-200, 200), (-10, 200))))

    def px(p):
        d = np.asarray(p, float) - cam.eye; zc = d @ cam.f
        return (W / 2 + cam.foc * (d @ cam.r) / zc, H / 2 - cam.foc * (d @ cam.u) / zc)
    return im, {k: px(v) for k, v in marks.items()}, (W, H)


def recommended():
    fig = plt.figure(figsize=(18, 20.6), dpi=110); stamp(fig)
    fig.text(0.012, 0.995, "Train lifter, layout P3: recommended pinch protection", fontsize=16, color=INK, va="top", weight="bold")
    fig.text(0.012, 0.981, "Magenta: release links and their switches. Red: stop loop (button and cover switches). Amber: fixed guards. Green: the lift-off mountain cover (stand-in shape). The link geometry is a concept and is not yet in the P3 solid model.",
             fontsize=9.4, color=INK, va="top")
    SH = D.SH; t = T_SHOW; can = D.can_at_travel(t)

    # ---- A: section ----
    ax = fig.add_axes([0.012, 0.675, 0.60, 0.292]); D.setup(ax, (-150, 232), (-16, 150), "A. Section across the track at travel %.0f, can lifted. Numbered circles are the places a hand can be caught" % t, fs=9.8)
    D.end_view(ax, t, can, bench=False, context=False)
    ax.plot([SH["x"][0], SH["x"][0], SH["x"][1], SH["x"][1]], [84, SH["z_top"], SH["z_top"], P.TABLE], color=GREEN, lw=2.2, zorder=15)
    ax.plot([SH["x"][0], SH["x"][0]], [P.TABLE, 84], color=GREEN, lw=1.0, ls=(0, (4, 3)), zorder=15)
    Ew, Er = M.edges(t)
    # links
    ax.add_patch(Rectangle((-32 + t - 2, 93), 9, 20, fc=MAG, ec=INK, lw=0.6, zorder=30, alpha=0.9)); ax.add_patch(Rectangle((60 - t - 7, 113), 9, 5, fc=MAG, ec=INK, lw=0.6, zorder=30, alpha=0.9))
    note(ax, "LINK W: the wall rack bar slides in the wall carriage beam.\nMagnet holds %.0f N, then lets go. Switch in series with IN wall (J25)" % LINK_N, (-32 + t + 2, 113), (-146, 141), color=MAG, fs=7.8)
    note(ax, "LINK R: the same on the room rack.\nSwitch in series with IN room (J23)", (60 - t - 3, 118), (6, 141), color=MAG, fs=7.8)
    # shroud
    ax.add_patch(Rectangle((P.XP - 16, 113.5), 32, 3.5, fc=AMB, ec=INK, lw=0.6, zorder=31)); note(ax, "pinion and rack cover\n(new print)", (P.XP + 10, 117), (96, 141), color=AMB, fs=7.8)
    # cover
    note(ax, "mountain cover, lifts off in one piece.\nNo opening over 6 in the top or the room face", (150, SH["z_top"]), (150, 141), color=GREEN, fs=7.8)
    ax.add_patch(Rectangle((SH["x"][1] - 11, P.TABLE), 10, 14, fc=RED, ec=INK, lw=0.6, zorder=32))
    note(ax, "cover switch, 2 off, held closed by the cover:\nswitch 1 in the STOP loop (J6),\nswitch 2 in the motor supply link (J2)", (SH["x"][1] - 6, 6), (146, -9), color=RED, fs=7.8)
    ax.add_patch(Rectangle((SH["x"][1] + 6, P.TABLE), 16, 8, fc=RED, ec=INK, lw=0.6, zorder=32)); ax.add_patch(Rectangle((SH["x"][1] + 9, P.TABLE + 8), 10, 7, fc=RED, ec=INK, lw=0.6, zorder=32))
    note(ax, "STOP button on the shelf,\nclosed to run", (SH["x"][1] + 14, 14), (196, 40), color=RED, fs=7.8)
    note(ax, "open wall side:\ngondola here", (SH["x"][0], 40), (-146, 40), color=GREEN, fs=7.8)
    # beam 1
    ax.plot([-44, 44], [P.BEAM_ZC, P.BEAM_ZC], color=NEW, lw=1.2, ls=(0, (2, 2)), zorder=33)
    note(ax, "light beam 1 (P3): sees a can\nand a hand as the same thing", (-40, P.BEAM_ZC), (-146, 66), color=NEW, fs=7.8)
    # pinch points
    pts = {"1": ((Ew[0] + 6, Ew[1] + 9), "plate edge and can\nor car"), "2": ((20, P.ZROD + 9), "carriage and collar"), "3": ((P.XP + 6, 99), "pinion and racks"), "4": ((104, P.ZROD - 12), "carriage and HOME block"), "5": ((-72 + t, 28), "plate rear and gondola")}
    for k, (xy, _) in pts.items(): tag(ax, xy, k, RED)
    note(ax, "edge radius 1.5 kept (no sprung nose).\n%.0f N on a 12 probe: about %.0f N per cm2 (est.)" % (LINK_N, N["edge_pressure_N_cm2"]["after"]), (Er[0] - 1, Er[1] + 1), (86, 20), fs=7.8)
    ax.text(-146, -10, "1, 2: closing, limited by the link to %.0f N.   3: 48 N at the teeth, now covered.   4, 5: opening, solid drive, limited by the 6 N opening current. All est." % LINK_N, fontsize=8.0, color=RED, va="center",
            bbox=dict(fc="white", ec="none", pad=1.0, alpha=0.93), zorder=70)

    # ---- D: link detail ----
    link_detail(fig.add_axes([0.625, 0.675, 0.365, 0.292]))

    # ---- B: plan ----
    ax = fig.add_axes([0.012, 0.385, 0.435, 0.268]); D.setup(ax, (-150, 250), (-160, 152), "B. Plan at travel %.0f. Cover outline in green; the two train portals and the wall side are open" % t, fs=9.8)
    D.plan_view(ax, t, (can[0], 0.0), bench=False, context=False, beams=False)
    ax.add_patch(Rectangle((SH["x"][0], SH["y"][0]), SH["x"][1] - SH["x"][0], SH["y"][1] - SH["y"][0], fc="none", ec=GREEN, lw=2.2, zorder=16))
    ax.plot([SH["x"][0]] * 2, [SH["y"][0], SH["y"][1]], color="white", lw=3.0, zorder=17); ax.plot([SH["x"][0]] * 2, [SH["y"][0], SH["y"][1]], color=GREEN, lw=1.0, ls=(0, (4, 3)), zorder=18)
    for s in (-1, 1): ax.plot([-25.5, 25.5], [s * SH["y"][1]] * 2, color="white", lw=3.4, zorder=19); ax.plot([-25.5, 25.5], [s * SH["y"][1]] * 2, color=RED, lw=1.4, ls=(0, (2, 2)), zorder=20)
    ax.plot([P.BEAM_A[0], P.BEAM_B[0]], [P.BEAM_A[1], P.BEAM_B[1]], color=NEW, lw=1.3, ls=(0, (2, 2)), zorder=30)
    note(ax, "sensor line: light beam 1 (P3),\nread at HOME and at CLOSED only", (25, -62), (-146, -146), color=NEW, fs=7.8)
    ax.add_patch(Rectangle((-32 + t - 3, -21), 9, 14, fc=MAG, ec=INK, lw=0.6, zorder=31)); ax.add_patch(Rectangle((60 - t - 6, 12), 9, 9, fc=MAG, ec=INK, lw=0.6, zorder=31))
    note(ax, "LINK W", (-32 + t, -14), (-146, -30), color=MAG, fs=7.8); note(ax, "LINK R", (60 - t, 20), (56, 60), color=MAG, fs=7.8)
    ax.add_patch(Rectangle((P.XP - 16, -9), 32, 18, fc=AMB, ec=INK, lw=0.6, zorder=32, alpha=0.85)); note(ax, "pinion cover", (P.XP + 10, -9), (100, -40), color=AMB, fs=7.8)
    for xy in ((SH["x"][1] - 12, SH["y"][0] + 2), (SH["x"][0] + 24, SH["y"][1] - 18)): ax.add_patch(Rectangle(xy, 10, 16, fc=RED, ec=INK, lw=0.6, zorder=33))
    note(ax, "cover switch 1 (J6)", (SH["x"][1] - 7, SH["y"][0] + 10), (130, -146), color=RED, fs=7.8); note(ax, "cover switch 2 (J2)\n(opposite corner)", (SH["x"][0] + 29, SH["y"][1] - 10), (-146, 142), color=RED, fs=7.8)
    ax.add_patch(Circle((SH["x"][1] + 18, -140), 11, fc=RED, ec=INK, lw=0.8, zorder=33)); note(ax, "STOP", (SH["x"][1] + 18, -129), (222, -100), color=RED, fs=7.8)
    note(ax, "portal about 51 x 84: a hand passes.\nPlate ends are %.0f inside it" % N["guard"]["portal_to_plate_end"], (20, SH["y"][1]), (30, 142), color=RED, fs=7.8)
    note(ax, "flex lead to each\ncarriage, 2 wires", (-20, 98), (-146, 98), color=MAG, fs=7.8)
    note(ax, "wall side open\nto the gondola", (SH["x"][0], -60), (-146, -80), color=GREEN, fs=7.8)

    # ---- C: 3D ----
    im, mk, (W, H) = render3d()
    ax = fig.add_axes([0.458, 0.385, 0.532, 0.268]); ax.imshow(im); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_color("#bbbbbb")
    ax.set_title("C. 3D view from the room side, travel %.0f, cover drawn see-through (stand-in shape)" % t, fontsize=9.8, color=INK, loc="left", pad=4)
    lab = [("linkW", "LINK W", (40, 60), MAG), ("linkR", "LINK R", (330, 40), MAG), ("shroud", "pinion cover", (620, 40), AMB), ("sw1", "cover switch 1", (900, 700), RED), ("sw2", "cover switch 2", (40, 330), RED),
           ("stop", "STOP button on the shelf,\nclosed to run", (420, 720), RED), ("portal", "train portal: open,\nnot finger-safe", (60, 640), RED), ("beam", "light beam 1", (40, 190), MAG)]
    for k, text, at, col in lab: note(ax, text, mk[k], at, color=col, fs=8.2)

    # ---- E: state machine ----
    state_machine(fig.add_axes([0.012, 0.035, 0.585, 0.325]))

    # ---- F: forces and wiring ----
    ax = fig.add_axes([0.612, 0.035, 0.378, 0.325]); ax.axis("off"); ax.set_title("F. Forces on a hand, and where each new signal goes (all est.)", fontsize=9.8, color=INK, loc="left", pad=4)
    rows = [("State", "P3 as built", "Recommended"),
            ("Closing, approach", "%.0f N for up to 0.5 s" % AB["approach_one_plate_N"], "%.0f N, then opens" % AB["approach_one_plate_N"]),
            ("Closing, lift", "%.0f N for %.1f s (%.0f N at\nfull current), then held 1.5 s" % (AB["lift_one_plate_N"], AB["lift_time_at_stall_s"], AB["full_current_one_plate_N"]), "%.0f N for about %.0f ms, then\n%.0f N; plates open to HOME" % (LINK_N, AF["detect_ms"], round(AF["after_release_N"]))),
            ("Power cut or driver off:\nforce left on the hand", "%.1f N (%.1f to %.1f)" % (BD["nominal"]["holding_N"], BD["low"]["holding_N"], BD["high"]["holding_N"]), "same: %.1f N (%.1f to %.1f)" % (BD["nominal"]["holding_N"], BD["low"]["holding_N"], BD["high"]["holding_N"])),
            ("Hand force to open,\nmotor off", "%.1f N (%.1f to %.1f)" % (BD["nominal"]["hand_force_N"], BD["low"]["hand_force_N"], BD["high"]["hand_force_N"]), "same: %.1f N (%.1f to %.1f)" % (BD["nominal"]["hand_force_N"], BD["low"]["hand_force_N"], BD["high"]["hand_force_N"])),
            ("Hand force to open,\nmotor on and holding", "12 to 48 N, does not let go", "%.0f N to release, then %.0f N" % (LINK_N, round(AF["after_release_N"]))),
            ("Can lift margin", "motor 2.1 to 4.3", "motor unchanged;\nlink %.1f to %.1f" % (N["link"]["margin_static"]["worst"], N["link"]["margin_static"]["nominal"]))]
    y = D.table(ax, rows, [0.30, 0.34, 0.36], fs=7.4, rowh=0.044, y0=1.0)
    rows = [("Signal", "Rev H connector", "Broken wire reads"),
            ("Link switch, room", "J23 (IN3, GP11), in series with IN room", "IN not made: jam, plates open"),
            ("Link switch, wall", "J25 (IN5, GP9), in series with IN wall", "IN not made: jam, plates open"),
            ("STOP button, contact 1\nand cover switch 1", "J6 (STOP, GP44), in series", "STOP: driver off"),
            ("STOP button, contact 2\nand cover switch 2", "J2 (MOTOR SW), in series", "no motor supply"),
            ("Heartbeat from the Pi", "USB (or J5)", "LINK LOST after 1 s: plates open"),
            ("Plates home loop (P3 loop\nswitches)", "not on this board: to the Pi\nas a status input", "NOT HOME")]
    y = D.table(ax, rows, [0.30, 0.38, 0.32], fs=7.2, rowh=0.042, y0=y - 0.03)
    ax.text(0.0, y - 0.035, "No Rev H board change. No new input is used.", fontsize=9.0, color=INK, weight="bold", transform=ax.transAxes)
    fig.savefig(os.path.join(HERE, "pinch_recommended.png")); plt.close(fig)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("rec", "all"): recommended()
    if what in ("options", "all"):
        import draw_pinch_options
        draw_pinch_options.options()
