"""Pictures for the Glacier Station electronics v3.   Usage: py -B g3_draw.py [3d] [wiring] [options]
  electronics_v3_3d.png     cover lifted, both boards in view; close views; every connector named; tower before and after; board B at the lift
  wiring_routes_v3.png      every lead: plan, section across the track, section at a tie bar, list
  route_options_v3.png      the ways across the track compared
Uses the project renderer and mountain C from the private copy in _src. Writes PNG files in this folder only."""
import sys, os, io, json, math, contextlib, textwrap
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image, ImageDraw
import g3_common as C0
import g3_model as G
import g3_wiring as W
from g3_model import GE, P, MV, Manifold, box, union, TB, FIXED

R, MC, COVER_B = C0.cover()
sys.path.insert(0, C0.SRC + "/glacier_mountain_C")
with contextlib.redirect_stdout(io.StringIO()):
    import mc_draw as MCD
GD = R.GD; MD = GD.MD; M3 = R.M3
from mv_draw import shot, font, label, note, M, BLUE, INK, RED
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle, FancyArrowPatch

HERE = G.HERE
CK = json.load(open(HERE + "/check_electronics_v3.json")) if os.path.exists(HERE + "/check_electronics_v3.json") else None
SL = json.load(open(HERE + "/slice_result.json")) if os.path.exists(HERE + "/slice_result.json") else None
for k, (nm, c) in W.GROUPS.items(): MD.mat("w_" + k, MD._s(c), 0.15, 25, 1, 0)
MD.mat("e_new", MD._s((0.98, 0.55, 0.10)), 0.15, 25, 1, 0); MD.mat("e_cut", MD._s((0.85, 0.10, 0.10)), 0.2, 30, 1, 0); MD.mat("e_tool", MD._s((0.98, 0.80, 0.05)), 0.2, 30, 1, 0)
HEXC = {k: "#%02x%02x%02x" % tuple(int(255 * v) for v in c) for k, (nm, c) in W.GROUPS.items()}
COVER = union([COVER_B["shell"]] + [a["m"] for a in COVER_B["add"]])
polys = lambda cs: [np.asarray(p) for p in cs.to_polygons()]
def sec_y(m, y): return m.rotate((-90, 0, 0)).slice(-y)
GRN, ORG, PUR, REDC, BLU = "#108a2c", "#e07b00", "#7a2bb5", "#c01818", "#0b3fa0"


def boards(bd): return [M(m, GD.MATMAP.get(c, c)) for _, m, c in bd.detail()]
def leads(ids=None): return [M(W.tube_of(l), "w_" + l["grp"]) for l in W.L if l["r"] > 0 and (ids is None or l["id"] in ids)]
def shelf(): return M(MV.shelf(200.0), "wood")
def unit(cut=False, room=True, motor=True, tower=None):
    t = G.TOWER3 if tower is None else tower
    if cut: t = t - box(81.0, 140.0, -79.0, 100.0, 45.0, 200.0) - box(100.0, 140.0, 60.0, 120.0, -5.0, 200.0)
    ms = [M(P.ROOM_STAND, "u_stand"), M(P.WALL_STAND, "u_stand"), M(t, "u_stand"), M(P.TIES, "u_stand"), M(P.RODS, "steel"), M(P.COLLARS, "u_dark"), M(P.w_at(0.0), "u_wall")]
    if motor: ms.append(M(P.MOTOR, "u_dark"))
    if room: ms.append(M(P.r_at(0.0), "u_room"))
    return ms
def top():
    s = GE.STRIP; x1 = G.KERB[0] - 0.5
    st = box(s[0] + 2, x1 - 2, s[2] + 1, s[3] - 1, s[4], s[5] - 5) + union([box(x - 3, x + 3, s[2] + 3, s[3] - 3, s[5] - 5, s[5]) for x in np.arange(s[0] + 7, x1 - 5, 8.0)])
    return [M(G.TRAY, "e_part"), M(G.PEG_SET, "peg"), M(GD.fan_mesh(), "e_fan"), M(st, "e_strip")]
def inside(plugs=False): return [M(G.RACK, "e_part")] + boards(G.BA) + boards(G.BB) + ([M(G.PLUG_A + G.PLUG_B, "e_usb")] if plugs else [])
def fig_img(fig, w, h):
    buf = io.BytesIO(); fig.savefig(buf, format="png", dpi=fig.dpi); plt.close(fig); buf.seek(0); return Image.open(buf).convert("RGB").resize((w, h), Image.LANCZOS)
def paste(im, dr, pic, cell, title, w, h):
    xy = (10 + cell[0] * (w + 10), 100 + cell[1] * (h + 10)); im.paste(pic, xy); dr.rectangle((xy[0], xy[1], xy[0] + w, xy[1] + h), outline=(90, 98, 110), width=3); label(dr, xy[0] + 14, xy[1] + 12, title, font(26, True))


def elevation(w, h):
    """both boards seen square from the room side (+y on the right), every service point named. Board B is drawn 32 higher than it sits so the names fit"""
    fig, a = plt.subplots(figsize=(w / 100, h / 100), dpi=100); fig.subplots_adjust(left=0.0, right=1.0, top=1.0, bottom=0.0)
    lower = sorted([s for s in G.SERVICE if s[1][1] < 10], key=lambda s: -s[1][0]); upper = sorted([s for s in G.SERVICE if s[1][1] > 30], key=lambda s: -s[1][0])
    for bd, col, dz in ((G.BA, "#1f8f46", 0.0), (G.BB, "#2456b8", 32.0)):
        z0 = bd.z0 + dz; a.add_patch(Rectangle((GE.BY0, z0), 100, 40, fc=col, ec="k", lw=1.2, alpha=0.9, zorder=2))
        for nm, m, c in bd.detail():
            b = m.bounding_box()
            if b[3] - bd.xt > 1.0 and (b[4] - b[1]) < 99: a.add_patch(Rectangle((b[1], b[2] + dz), b[4] - b[1], b[5] - b[2], fc="#e8e8e2" if b[3] - bd.xt < 20 else "#9aa0a8", ec="#333", lw=0.7, zorder=3))
        for row, up in ((lower, False), (upper, True)):
            for k, (nm, (u, v, hh)) in enumerate(row):
                pt = bd.pt(u, v, 0); x, z = pt[1], pt[2] + dz; tz = (z0 + 40 + 5.5 + 6.5 * (k % 2)) if up else (z0 - 5.5 - 6.5 * (k % 2))
                t = G.JNAME[nm]; t = t.replace(" ", chr(10), 1) if not t.startswith("TMC") else t
                a.annotate(t, xy=(x, z), xytext=(x, tz), fontsize=9.5, ha="center", va="center", arrowprops=dict(arrowstyle="-", color="#b00000", lw=1.1), bbox=dict(fc="#fffbe0", ec="#888", pad=1.5), zorder=9)
                a.plot([x], [z], marker="o", ms=5, color="#b00000", zorder=10)
        pt = bd.pt(61.0, 21.5, 0); a.plot([pt[1]], [pt[2] + dz], marker="o", ms=6, color="#b00000", zorder=10)
        a.annotate("TMC2209 trim pot", xy=(pt[1], pt[2] + dz), xytext=(pt[1] + 4, pt[2] + dz - 6.5), fontsize=9.5, ha="center", va="center", arrowprops=dict(arrowstyle="-", color="#b00000", lw=1.1), bbox=dict(fc="#ffe9a8", ec="#888", pad=1.5), zorder=9)
        pt = bd.pt(-0.3, 20.0, 0); a.annotate("USB-C: straight plug\ngoes in along the board\nfrom the USB opening", xy=(pt[1], pt[2] + dz), xytext=(pt[1] + 34, pt[2] + dz), fontsize=10, ha="center", va="center", color="#7a5a00", arrowprops=dict(arrowstyle="->", color="#7a5a00", lw=1.6), bbox=dict(fc="#fff3c0", ec="#888", pad=2), zorder=9)
        n = sum((CK["service_points"]["board_A" if bd is G.BA else "board_B"]).values()) if CK else 17
        a.text(GE.BY0 - 4, z0 + 20, "%s\n\n%d of 17 service points\nin a straight line\nfrom the room side" % ("BOARD B (upper)\ngondola lift\nat the window plane" if bd is G.BB else "BOARD A (lower)\nunloader\n16.2 further in", n), fontsize=11.5, color="#103070" if bd is G.BB else "#0a5a22", va="center", ha="right", weight="bold")
    a.text(-146, 60, "Drawn apart so the names fit:\nin the tower board B sits\n0.6 above board A.\nRed dot = the point the straight\nline from the room was checked to.\nGrey = heat sink and tall parts.", fontsize=10.5, color="#444", va="top")
    a.text(-146, -20, "-y end of the station", fontsize=10.5, color="#555"); a.text(60, -20, "+y end (USB opening)", fontsize=10.5, color="#555")
    a.set_xlim(-155, 105); a.set_ylim(-22, 134); a.set_aspect("equal"); a.axis("off")
    return fig_img(fig, w, h)


def alt_lift(w, h):
    """board B at the lift: one panel"""
    fig, a = plt.subplots(figsize=(w / 100, h / 100), dpi=100); fig.subplots_adjust(left=0.0, right=1.0, top=1.0, bottom=0.0); a.set_xlim(0, 150); a.set_ylim(0, 90); a.axis("off")
    a.add_patch(Rectangle((8, 4), 3, 82, fc="#888", ec="none")); a.text(4.5, 45, "wall", rotation=90, fontsize=11, color="#555", va="center")
    a.add_patch(Rectangle((11, 66), 62, 2.5, fc="#f3ead8", ec="#b59a6a")); a.text(46, 62.8, "train shelf, about 2.5 m above the floor", fontsize=10, color="#7a6030")
    a.add_patch(Rectangle((11, 6), 4, 62, fc="#9aa7b8", ec="#44586e")); a.text(16.5, 36, "C-beam lift, 1.5 m", rotation=90, fontsize=10, color="#44586e", va="center")
    a.add_patch(Rectangle((10, 6), 8, 7, fc="#333", ec="k")); a.text(19.5, 8.5, "lift motor, about 0.9 m above the floor", fontsize=10)
    a.add_patch(Rectangle((36, 68.5), 34, 13, fc="#dcd8d0", ec="#8a857a")); a.text(37, 79.5, "mountain C", fontsize=10, color="#666")
    a.add_patch(Rectangle((60, 69), 6, 11, fc="#c9d3df", ec="#44586e")); a.add_patch(Rectangle((61.3, 69.6), 3.4, 4.6, fc="#1f8f46", ec="k")); a.text(72, 70.5, "BOARD A stays in the room tower\n(lower place; the upper place is empty)", fontsize=10.5, color="#0a5a22", weight="bold")
    a.add_patch(Rectangle((20, 15), 9, 6, fc="#2456b8", ec="k")); a.text(30.5, 16.5, "BOARD B in its own box on the wall beside the lift motor", fontsize=10.5, color="#103070", weight="bold")
    a.plot([24, 24, 16], [15, 12, 12], color=HEXC["motor"], lw=3); a.plot([22, 13.5, 13.5], [21, 21, 60], color=HEXC["switch"], lw=2.4)
    a.plot([62, 62, 13, 13, 26, 26], [80, 82, 82, 24, 24, 21], color=HEXC["24V"], lw=2.4, ls="--"); a.text(72, 77, "red dashes: only 24 V, STOP and TRAIN OK\ncross the track (on the tie bars)", fontsize=10, color=HEXC["24V"])
    t = ("WHAT CHANGES\n"
         "- gondola motor lead: about 0.2 m in place of about 3 m (0.55 m in the station, then down the wall). Short stepper leads are the best EMI measure there is.\n"
         "- the 4 gondola switch and beam leads (top of the lift) run about 1.4 m down the C-beam to the board in place of 0.5 m over the track.\n"
         "- over the track: 24 V, STOP and TRAIN OK only, in place of 7 cables. The 0.6 gap to the carriages then concerns 3 thin cables.\n"
         "- board B is serviced standing on the floor. In the station it is serviced from a ladder at 2.4 to 2.6 m.\n"
         "WHAT THE OWNER GIVES UP\n"
         "- both boards in one place under the mountain. A second box (about 120 x 60 x 35, not designed here) is on show at the lift, with its own 24 V feed and USB.\n"
         "- lamps on the ski tower heads would need their own lead back up from board B, or move to board A's spare LED output.\n"
         "PLAIN ANSWER: electrically, board B belongs at the lift. The design in this folder keeps both boards in the tower as asked; the tower, rack and tie bar routes work for either.")
    a.text(40, 58, "\n".join("\n".join(textwrap.wrap(l, 92, subsequent_indent="  ")) for l in t.split("\n")), fontsize=10.2, va="top", bbox=dict(fc="#fffbe8", ec="#999", pad=6))
    return fig_img(fig, w, h)


def stop_circuit(w, h):
    """the STOP loop: one NC contact for each board"""
    fig, a = plt.subplots(figsize=(w / 100, h / 100), dpi=100); fig.subplots_adjust(left=0.0, right=1.0, top=1.0, bottom=0.0); a.set_xlim(0, 150); a.set_ylim(0, 90); a.axis("off")
    for k, (nm, col, y0) in enumerate((("BOARD B  J6 STOP", "#2456b8", 62), ("BOARD A  J6 STOP", "#1f8f46", 38))):
        a.add_patch(Rectangle((6, y0), 34, 17, fc=col, ec="k", alpha=0.85)); a.text(8, y0 + 13, nm, color="white", fontsize=11, weight="bold")
        a.text(8, y0 + 8.4, "pin 3V3", color="white", fontsize=10); a.text(8, y0 + 3.4, "pin GP44  (4.7 k to GND)", color="white", fontsize=10)
        ya, yb = y0 + 9.2, y0 + 4.2; xs = 112
        a.plot([40, xs], [ya, ya], color=HEXC["stop"], lw=2.4); a.plot([40, xs], [yb, yb], color=HEXC["stop"], lw=2.4)
        a.plot([xs, xs + 8], [ya, ya], color="k", lw=2); a.plot([xs, xs + 8], [yb, yb], color="k", lw=2); a.plot([xs + 8, xs + 8], [ya, ya - 1.2], color="k", lw=2); a.plot([xs + 8, xs + 8], [yb, yb + 1.2], color="k", lw=2)
        a.plot([xs + 6.4, xs + 9.6], [ya - 1.2, ya - 1.2], color="k", lw=2.5); a.plot([xs + 8, xs + 8], [ya - 1.2, yb + 1.2], color="k", lw=4)
        a.text(xs + 11, (ya + yb) / 2 - 1, "NC contact %d\n(closed = run)" % (2 - k if False else (1 if k else 2)), fontsize=10.5, va="center")
        a.text(44, ya + 1.2, "own twisted pair: board %s, about 0.5 m to JS, then pair %d of S1, 1.6 m down the wall" % ("B" if k == 0 else "A", 2 if k == 0 else 1), fontsize=9.8, color="#5a1a78")
    a.add_patch(Rectangle((108, 34), 36, 50, fc="none", ec=REDC, lw=2, ls="--")); a.text(109, 85, "LA38 22 mm latching mushroom, 2 NC", color=REDC, fontsize=10.5, weight="bold")
    a.plot([74, 74], [33, 84], color="#888", lw=1, ls=":"); a.text(75, 34.2, "JS", fontsize=10, color="#555")
    t = ("Fail safe: wired closed to run. Button pressed, wire cut, plug out or board unpowered = GP44 low = STOP (Rev H README).\n"
         "The two contacts are separate dry loops: nothing is common to the two boards. No ground or 3V3 crosses from one board to the other.\n"
         "MOTOR SW (J2) is not in this loop: each board keeps its link plug. The lift board must keep motor supply so the gondola is held.\n"
         "Firmware is not changed here. It needs: GP44 low = stop steps at once on both boards; lift board keeps the driver on at hold current;\n"
         "unloader board may switch its driver off; stay stopped until the button is released AND a resume command is given; report STOP to the Pi.")
    a.text(6, 30, t, fontsize=10.6, va="top", bbox=dict(fc="#fffbe8", ec="#999", pad=6))
    return fig_img(fig, w, h)


def threed():
    w, h = 1500, 900
    im, dr = GD.sheet("Glacier Station electronics v3: both boards upright in a taller tower window. Nothing to move, no hole in the shelf", "Model pictures. Nothing printed or tested. EST = estimate. Green = rack and tray. Orange = added to the room tower. Mountain C is not changed.", w, h, 2, 5)
    A, B = G.BA, G.BB; dz = 175.0
    ms = MD.context() + unit() + inside() + top() + leads() + MCD.cover("grey", dz)
    GD.panel(im, dr, ms, (720.0, -640.0, 500.0), (40.0, 10.0, 120.0), 29.0, (0, 0), "1  Mountain C lifted straight up %.0f: both boards are in view from the room at once" % dz,
             [(B.pt(50, 20, 10), (0.56, 0.93), "BOARD B over BOARD A in the tower back window:\nno door, no panel, no tool"), ((GE.FAN_C[0], GE.FAN_C[1], GE.FAN_Z0 + 10), (0.78, 0.56), "fan and terminal strip\non the deck tray"),
              ((20.0, W.TIE_Y, 108.0), (0.03, 0.62), "sensor cables cross on and\nunder the +y tie bar"), ((20.0, -W.TIE_Y, 108.0), (0.30, 0.90), "24 V and the gondola motor cable\ncross at the -y tie bar"),
              ((60.0, 0.0, TB + dz + 60.0), (0.05, 0.10), "mountain C: not changed,\nno wire to it")], w, h)
    close = ((40, 240), (-125, 125), (-6, 125)); lt = (0.70, -0.30, 0.65)
    def base(**k): return [shelf()] + unit(room=False, **k) + top()
    drv = [GD.arrow(tuple(np.add(B.pt(61.0, 21.5, 14.0), (95.0, -20.0, 30.0))), B.pt(61.0, 21.5, 14.0), 1.6), GD.arrow(tuple(np.add(A.pt(82.46, 33.5, 12.0), (110.0, -30.0, 22.0))), A.pt(82.46, 33.5, 12.0), 1.6)]
    GD.panel(im, dr, base() + inside(plugs=True) + leads() + [M(union(drv), "e_tool")], (520.0, -210.0, 230.0), (122.0, -12.0, 36.0), 22.0, (1, 0), "2  Cover off, seen from the room: nothing to take off",
             [(B.pt(30.0, 39.0, 4.0), (0.30, 0.09), "BOARD B (gondola lift): parts 0.2 inside\nthe tower back face"), (A.pt(20.0, 2.0, 6.0), (0.50, 0.93), "BOARD A (unloader): 16.2 further in,\nso its top connectors are not behind board B"),
              (tuple(np.add(B.pt(61.0, 21.5, 14.0), (90.0, -19.0, 28.0))), (0.03, 0.40), "yellow arrows = screwdriver:\ntrim pot of B, 24 V screws of A"),
              ((132.0, 36.5, 20.0), (0.72, 0.80), "mullion (orange)"), (tuple(np.add(A.pt(-20.0, 20.0, 12.7), (0, 0, 0))), (0.74, 0.62), "yellow blocks = the two USB-C\nplugs, in by the USB opening"),
              ((133.0, -30.0, 88.0), (0.05, 0.16), "kerb on the deck edge (orange)")], w, h, sbox=close, light=lt)
    paste(im, dr, elevation(w, h), (0, 1), "3  Seen square from the room side: every connector", w, h)
    ms = [shelf()] + unit(cut=True, room=False, motor=True) + inside(plugs=True) + leads()
    GD.panel(im, dr, ms, (350.0, 260.0, 250.0), (112.0, 10.0, 34.0), 25.0, (1, 1), "4  Deck and the +y corner of the tower left out; seen from the +y end",
             [(B.pt(8.0, 39.5, 1.0), (0.42, 0.10), "board B on the upper plate"), (A.pt(8.0, 2.0, 1.0), (0.80, 0.88), "board A on the lower plate"), ((98.0, -54.0, 38.5), (0.04, 0.30), "slots in the step: 24 V and motor\nlead of board A rise behind board B"),
              ((W.XR, 46.0, 20.0), (0.70, 0.40), "all sensor leads pass between\nthe two USB plug spaces and leave\nby the +y side window"), ((122.0, 12.0, TB + 1.5), (0.05, 0.86), "rack: one part, 2 wood screws\ninto the shelf (no through hole)"),
              ((101.4, 0.0, 50.0), (0.05, 0.10), "unloader motor")], w, h, sbox=((40, 200), (-125, 125), (-6, 125)), light=(0.55, 0.45, 0.70))
    ev, tg, fv = (470.0, -300.0, 250.0), (100.0, 0.0, 40.0), 24.0
    so, sn = (CK["tower_stiffness"]["before"], CK["tower_stiffness"]["after"]) if CK else ({}, {})
    GD.panel(im, dr, [shelf(), M(P.TOWER ^ G.TOWER3, "u_stand"), M(P.TOWER - G.TOWER3, "e_cut")], ev, tg, fv, (0, 2), "5  Room tower BEFORE (bench set). Red = what v3 takes away",
             [((132.0, -20.0, 60.0), (0.50, 0.90), "window head and sill: gone.\nWindow was 112 x 42"), ((118.0, 27.0, 70.0), (0.04, 0.30), "rear ends of the two\nunder-deck ribs: cut at 45 degrees"),
              ((60.0, 0.0, 90.0), (0.04, 0.12), "second moment at the shelf, push across the track: %s mm4\ndeflection at the rack at 48 N: %s mm" % (format(so.get("I_x_push_at_base_mm4", 0), ","), so.get("defl_x_at_48N", "?")))], w, h, sbox=close, light=lt)
    GD.panel(im, dr, [shelf(), M(P.TOWER ^ G.TOWER3, "u_stand"), M(G.TOWER3 - P.TOWER, "e_new")], ev, tg, fv, (1, 2), "6  Room tower AFTER (v3). Orange = added. The only bench set part that changes",
             [((132.0, 36.5, 30.0), (0.70, 0.86), "mullion 6 x 4, sill and\nlintel at the USB opening"), ((133.0, -40.0, 87.0), (0.35, 0.93), "kerb 2 x 8: stiffens the deck\nedge over the 113 span"),
              ((115.0, 36.5, 73.0), (0.03, 0.34), "rear rib on the mullion,\njoined to the +y rib"),
              ((60.0, 0.0, 90.0), (0.04, 0.12), "second moment at the shelf: %s mm4 (side walls alone: 433,541)\ndeflection at the rack at 48 N: %s mm. Stress %s MPa" % (format(sn.get("I_x_push_at_base_mm4", 0), ","), sn.get("defl_x_at_48N", "?"), sn.get("stress_base_x_48N_MPa", "?")))], w, h, sbox=close, light=lt)
    paste(im, dr, alt_lift(w, h), (0, 3), "7  The other way: board B at the lift (not built here)", w, h)
    # text panel
    fig, a = plt.subplots(figsize=(w / 100, h / 100), dpi=100); fig.subplots_adjust(left=0, right=1, top=1, bottom=0); a.axis("off"); a.set_xlim(0, 1); a.set_ylim(0, 1)
    parts = ("\n".join("  plate %d %-22s %5.1f g  %3d min" % (p["plate"], ("rack v3", "deck tray v3 + 2 pegs", "ROOM TOWER v3", "STOP button pod")[p["plate"] - 1], p["grams"], p["minutes"]) for p in SL["plates"]) + "\n  4 walls, 30 % infill, 0.20 layer, no support" if SL and SL.get("plates") else "  not sliced yet")
    t = ("KEY NUMBERS (from check_electronics_v3.json: %s)\n\n" % (CK["summary"] if CK else "not run") +
         "Service points reached from the room, cover off, nothing moved:\n  board A 17 of 17, board B 17 of 17 (v2: board B needed the door)\n\n"
         "Either board comes out on 4 x M3 from the room side\nwith the other still wired.\n\n"
         "Tower: only bench part that changes. 275.5 to 250.5 cm3.\n  push across the track 48 N: 0.015 to 0.018 mm at the rack\n  push along the track 20 N, walls alone: 0.015 to 0.029 mm\n  deck edge, 20 N finger: 11 MPa with the kerb (63 without)\n\n"
         "Mountain C: no change, no notch. Least gap 4.25.\nLift-off sweep 177: clear.\n\n"
         "Tight place: cables at the tie bars are 0.6 from the\ncarriages, the same as the printed bars. Cables 3.4 dia or less.\n\n"
         "Print (sliced by command line, not opened in Bambu Studio):\n" + parts)
    a.text(0.04, 0.90, t, fontsize=15, va="top", family="DejaVu Sans Mono")
    paste(im, dr, fig_img(fig, w, h), (1, 3), "8  Numbers", w, h)
    zc = G.POD_Z; zr = (zc - 110.0, zc + 110.0); slab = lambda x0, x1, y0, y1: box(x0, x1, y0, y1, *zr)
    MD.mat("e_wallp", MD._s((0.93, 0.92, 0.88)), 0.1, 10, 1, 0); MD.mat("e_gpath", MD._s((0.95, 0.85, 0.45)), 0.1, 10, 1, 0); MD.mat("e_yel", MD._s((0.98, 0.82, 0.05)), 0.2, 30, 1, 0)
    pf = G.XWALL + G.POD_BACK + G.POD_DEPTH + G.POD_T
    ms = [M(slab(G.XWALL - 8.0, G.XWALL, -150.0, 260.0), "e_wallp"), M(slab(G.XWALL, G.XWALL + 40.0, -40.0, 40.0), "steel"), M(G.GONDOLA_PATH ^ box(-400, 400, -400, 400, zc - 60.0, zc + 70.0), "e_gpath"),
          M(G.POD, "e_new"), M(P.rod_x(20.0, G.POD_Y, zc - 1.2, pf + 12.0, pf + 30.0), "e_cut"), M(P.rod_x(14.5, G.POD_Y, zc - 1.2, pf, pf + 12.0), "e_yel"), M(W.tube_of([l for l in W.L if l["id"] == "S1"][0]) ^ slab(-400, 400, -400, 400), "w_stop")]
    GD.panel(im, dr, ms, (330.0, 430.0, zc + 150.0), (-150.0, 70.0, zc - 5.0), 24.0, (0, 4), "9  STOP button pod on the wall beside the lift, 1.1 m above the floor (EST). Seen from the room",
             [((pf + 30.0, G.POD_Y, zc - 1.2), (0.05, 0.50), "22 mm latching mushroom button,\n2 NC contacts (LA38)"), ((G.XWALL + 30.0, G.POD_Y + 26.0, zc + 10.0), (0.05, 0.20), "printed pod 48.8 wide x 48.8 high x 60.4 deep, open underneath:\ncontact blocks and wiring from below.\n2 wall screws through the ears"),
              ((-115.0, 71.0, zc + 30.0), (0.62, 0.16), "yellow block = the gondola path\n(the gondola passes here). Pod 39.6 clear of it"), ((G.XWALL + 3.0, 78.0, zc + 80.0), (0.36, 0.90), "STOP cable S1 down the wall from JS,\n19 behind the gondola path"),
              ((G.XWALL + 30.0, 0.0, zc - 60.0), (0.70, 0.86), "C-beam of the wall lift\n(outline only, EST)")], w, h, sbox=((-205, -40), (-150, 260), (zr[0], zr[1])), light=(0.70, 0.30, 0.65))
    paste(im, dr, stop_circuit(w, h), (1, 4), "10  STOP circuit: one normally closed contact for each board", w, h)
    im.save(HERE + "/electronics_v3_3d.png"); print("electronics_v3_3d.png", im.size)


def plan_base(a, ties=True):
    for pg in polys(COVER.slice(20.0)): a.add_patch(Polygon(pg, fc="#ece9e2", ec="#b0aa9e", lw=0.8, zorder=1))
    for pg in polys(MV.TOWERS.slice(40.0)): a.add_patch(Polygon(pg, fc="#e3dccb", ec="#9a8f70", lw=0.7, zorder=1))
    for pg in polys(MV.GONDOLA.slice(float((MV.GONDOLA.bounding_box()[2] + MV.GONDOLA.bounding_box()[5]) / 2))): a.add_patch(Polygon(pg, fc="#f1e3b8", ec="#9a8f70", lw=0.7, zorder=1))
    for pg in polys(FIXED.slice(20.0)): a.add_patch(Polygon(pg, fc="#c9d3df", ec="#44586e", lw=0.7, zorder=2))
    if ties:
        for pg in polys(P.TIES.slice(110.0)): a.add_patch(Polygon(pg, fc="#aab6c4", ec="#44586e", lw=0.7, zorder=3))
    a.add_patch(Rectangle((-MV.OUT_W / 2, -175), MV.OUT_W, 350, fc="#fde9e9", ec=REDC, lw=1.0, ls="--", zorder=2)); a.add_patch(Rectangle((-M3.CAN_R, -M3.CAN_L / 2), 2 * M3.CAN_R, M3.CAN_L, fc="none", ec=REDC, lw=1.4, zorder=3))
    for s in (-8.25, 8.25): a.plot([s, s], [-175, 175], color="#444", lw=1.2, zorder=3)
    a.axvline(W.XWALL, color="#555", lw=3)
    for bd, col in ((G.BA, "#1f8f46"), (G.BB, "#2456b8")):
        b = bd.env().bounding_box(); a.add_patch(Rectangle((b[0], b[1]), b[3] - b[0], b[4] - b[1], fc=col, ec="k", lw=0.8, alpha=0.8, zorder=4))


def wiring():
    fig = plt.figure(figsize=(38, 28), dpi=75)
    gs = fig.add_gridspec(2, 3, width_ratios=[1.0, 0.42, 1.0], height_ratios=[1.0, 0.86], left=0.01, right=0.99, top=0.94, bottom=0.01, wspace=0.03, hspace=0.06)
    fig.suptitle("Glacier Station electronics v3: wiring routes, everything above the shelf (no shelf hole). mm. Lengths are route plus slack, EST. Nothing wired or tested.", fontsize=24, color="#0000AA", y=0.985)
    def run(a, l, ix, iy, lw=2.6): p = np.array(l["pts"]); a.plot(p[:, ix], p[:, iy], color=HEXC[l["grp"]], lw=lw, zorder=6, solid_capstyle="round")
    def tagger(a):
        def tag(xy, xt, t, c="k", fs=13): a.annotate(t, xy=xy, xytext=xt, fontsize=fs, color=c, arrowprops=dict(arrowstyle="->", color=c, lw=1.2), bbox=dict(fc="white", ec="#bbb", pad=2), zorder=12)
        return tag
    # ---- plan
    a = fig.add_subplot(gs[0, 0:2]); a.set_title("PLAN (from above). Wall on the left, room on the right. Green = board A, blue = board B. Red lines = train outline and the can on the car", fontsize=17)
    plan_base(a); tag = tagger(a)
    for l in W.L:
        if l["r"] > 0: run(a, l, 0, 1)
    for nm, p, how in W.TIES: a.plot([p[0]], [p[1]], marker="^", ms=11, mfc="k", mec="white", zorder=9)
    a.text(W.XWALL + 3, -170, "wall", fontsize=13, color="#555")
    tag((30.0, W.TIE_Y), (-150, 150), "SENSOR WAY: +y tie bar. On top: wall cable of board A (A6, A8, A9).\nUnder it, one under the other: gondola sensors (B3, B4), lamps (B5), STOP (A4, B6), TRAIN OK (A11).\nLowest cable 88.3 above the rail = 8.1 over the can. 90 degrees to the rails", BLU, 14)
    tag((30.0, -W.TIE_Y), (-150, -160), "POWER WAY: -y tie bar. On top: 24 V in (P1). Under it: gondola motor cable (B2).\n221 from the sensor way", REDC, 14)
    tag(W.JS[:2], (-190, 60), "JS: sensor junction on the\n+y ski tower chassis.\nOn from here: down the C-beam\nthrough the gondola notch\nthat the shelf already has", BLU)
    tag(W.JM[:2], (-190, -75), "JM: power junction on the\n-y ski tower chassis:\ngondola motor, 24 V in", REDC)
    tag((W.POST[0], W.POST[1]), (-150, 118), "down the +y wall post: HOME W,\nIN W, beam receiver (board A)")
    tag((W.XR, 100.5), (150, 150), "all sensor leads leave by the +y side\nwindow of the tower and rise outside\nthe side wall to the bar end")
    tag((W.XR, -100.5), (150, -150), "motor cable, 24 V in and the beam\nemitter lead leave by the -y side window")
    tag((W.XR, 46.0), (150, 84), "tie in the USB bay: between\nthe two USB plug spaces")
    tag((W.WHB[0], W.WHB[1]), (150, -28), "wire holes of the deck tray:\n24 V to the strip, fan lead")
    tag((W.STRIP[0], W.STRIP[1]), (150, -72), "terminal strip: 24 V star point")
    tag((G.BXT + 8, -10), (150, 20), "board B (blue) over board A (green)")
    tag((80.0, 99.0), (30, 60), "A5, A7: room plate switches")
    tag((G.XWALL + 3.0, G.POD_Y), (-150, 182), "S1: STOP cable from JS down the wall in the gondola notch, 1.4 m,\nto the STOP pod at y 135, 1.1 m above the floor (drawn in plan where the pod is)", "#5a1a78")
    a.add_patch(Rectangle((G.XWALL, G.POD_Y - 24.4), 60.4, 48.8, fc="none", ec="#5a1a78", lw=1.6, ls="--", zorder=9))
    tag((51.0, -110.4), (30, -80), "A10: beam emitter post")
    a.set_xlim(-200, 265); a.set_ylim(-178, 206); a.set_aspect("equal"); a.axis("off")
    # ---- section across the track
    a = fig.add_subplot(gs[1, 0]); a.set_title("SECTION ACROSS THE TRACK, seen from the -y end (all leads projected). Wall left, room right", fontsize=17); tag2 = tagger(a)
    for pg in polys(sec_y(COVER, 60.0)): a.add_patch(Polygon(pg, fc="#ece9e2", ec="#b0aa9e", lw=0.8, zorder=1))
    for pg in polys(sec_y(FIXED, 20.0)): a.add_patch(Polygon(pg, fc="#c9d3df", ec="#44586e", lw=0.7, zorder=2))
    for pg in polys(sec_y(P.TIES + P.WALL_STAND, 110.0)): a.add_patch(Polygon(pg, fc="#aab6c4", ec="#44586e", lw=0.7, zorder=2, alpha=0.8))
    a.add_patch(Rectangle((-196, TB - 15), 430, 15, fc="#f3ead8", ec="#b59a6a", zorder=1)); a.text(-150, TB - 11, "shelf 15 (EST): no hole, nothing under it", fontsize=12, color="#7a6030")
    a.add_patch(Rectangle((-MV.OUT_W / 2, 0), MV.OUT_W, MV.OUT_H, fc="#fde9e9", ec=REDC, lw=1.0, ls="--", zorder=3)); a.add_patch(Circle((0, M3.CAN_Z), M3.CAN_R, fc="#f6caca", ec=REDC, lw=1.4, zorder=4)); a.text(0, M3.CAN_Z, "can on\nthe car", ha="center", va="center", fontsize=12, color=REDC)
    a.add_patch(Circle((0, M3.CAN_Z), M3.CAN_R + 3.5, fc="none", ec=REDC, lw=0.8, ls=":", zorder=4))
    for bd, col in ((G.BA, "#1f8f46"), (G.BB, "#2456b8")):
        b = bd.env().bounding_box(); a.add_patch(Rectangle((b[0], b[2]), b[3] - b[0], b[5] - b[2], fc=col, ec="k", lw=0.8, alpha=0.75, zorder=4))
    for l in W.L:
        if l["r"] > 0: run(a, l, 0, 2)
    tag2((0, 100.0), (-150, 138), "cables on and under the tie bars: 88.3 to 116.6 above the rail,\n8.1 over the can, 0.6 from the carriages (as the bar itself)", BLU, 14)
    tag2((G.AXT + 10, 15), (150, 10), "board A"); tag2((G.BXT + 10, 60), (150, 50), "board B"); tag2((W.STRIP[0], W.STRIP[2]), (150, 100), "strip and fan\non the deck tray")
    tag2((R.XRB, 70), (150, 130), "mountain C: 4.25 or more\nfrom every part and lead", "#666"); tag2((-90, 70), (-190, 100), "junctions\nJS, JM"); tag2((W.XUP, 55), (150, 75), "riser outside the\ntower side wall")
    a.axvline(W.XWALL, color="#555", lw=3); a.set_xlim(-196, 232); a.set_ylim(-30, 150); a.set_aspect("equal"); a.axis("off")
    # ---- section at a tie bar
    a = fig.add_subplot(gs[1, 1]); a.set_title("SECTION AT THE +y TIE BAR (looking across the track), x 5", fontsize=16); tag3 = tagger(a)
    y0, y1 = P.TIE_Y; a.add_patch(Rectangle((y0, W.TIE_BOT), y1 - y0, W.TIE_TOP - W.TIE_BOT, fc="#aab6c4", ec="#44586e", lw=1.5)); a.text((y0 + y1) / 2, 107, "tie\nbar", ha="center", va="center", fontsize=12)
    a.add_patch(Rectangle((100.0, 86.0), 8.0, 32.0, fc="#8db7e8", ec="#27507a", lw=1.2)); a.text(104, 102, "carriages\npass here", ha="center", va="center", fontsize=12, color="#103a66")
    a.add_patch(Rectangle((R.YEB, 78), 6.0, 48, fc="#ece9e2", ec="#b0aa9e")); a.text(R.YEB + 3, 102, "mountain C\nend wall", rotation=90, ha="center", va="center", fontsize=12, color="#666")
    a.plot([R.YEB - 4.0] * 2, [78, 126], color="#888", ls=":", lw=1.5); a.text(R.YEB - 4.2, 124.0, "4.0 rule", fontsize=10.5, color="#666", ha="right")
    a.plot([98, 124], [M3.CAN_Z + M3.CAN_R] * 2, color=REDC, lw=1.5); a.text(98.5, 80.7, "can top 80.2", color=REDC, fontsize=11); a.plot([98, 124], [W.UNDER_FLOOR] * 2, color=REDC, lw=1.0, ls=":"); a.text(98.5, 84.0, "3.5 over the can", color=REDC, fontsize=10.5)
    a.add_patch(Circle((W.TIE_Y, W.ZTOP), 1.7, fc=HEXC["switch"], ec="k")); tag3((W.TIE_Y, W.ZTOP), (116.6, 120.5), "wall cable A", "k", 11)
    for (nm, r, z), g in zip(W.STACK_PY, ("switch", "led", "stop", "led")): a.add_patch(Circle((W.TIE_Y, z), r, fc=HEXC[g], ec="k")); a.text(W.TIE_Y + 2.4, z, nm, fontsize=10.5, va="center", bbox=dict(fc="white", ec="none", pad=0.5))
    a.add_patch(Rectangle((y0 - 0.25, 88.0), y1 - y0 + 0.5, 30.2, fc="none", ec="#b8860b", lw=1.6, ls="--")); a.text(99.0, 77.3, "brown dashes: 6 mm polyimide tape round bar\nand cables at each notch pair (6 places)", fontsize=10.5, color="#8a6508")
    a.annotate("", xy=(108.0, 95.0), xytext=(y0, 95.0), arrowprops=dict(arrowstyle="<->", color="k")); a.text(105.2, 92.6, "0.6", fontsize=11)
    a.text(98.5, 126.6, "-y bar is the same with 24 V on top\nand the motor cable under it", fontsize=10.5, color="#444")
    a.set_xlim(98, 124); a.set_ylim(76, 130); a.set_aspect("equal"); a.axis("off")
    # ---- list
    a = fig.add_subplot(gs[:, 2]); a.axis("off"); a.set_xlim(0, 1); a.set_ylim(-0.17, 1)
    a.text(0.0, 0.995, "LEAD LIST", fontsize=20, weight="bold", color="#0000AA", va="top")
    y = 0.962
    for x, t in ((0.0, "id"), (0.045, "from"), (0.215, "to"), (0.56, "cable"), (0.865, "cut mm"), (0.935, "crossing")): a.text(x, y, t, fontsize=13, weight="bold")
    y -= 0.008
    for l in W.L:
        dv = textwrap.wrap(l["device"], 42); cb = textwrap.wrap(l["cable"], 37); nl = max(len(dv), len(cb), 1); y -= 0.0115
        a.add_patch(Rectangle((0.0, y - 0.003), 0.035, 0.0100, fc=HEXC[l["grp"]], ec="none")); a.text(0.004, y, l["id"], fontsize=12.5, color="white", weight="bold"); a.text(0.045, y, "%s %s" % (l["board"], l["conn"]), fontsize=12.5)
        for k, t in enumerate(dv): a.text(0.215, y - 0.0115 * k, t, fontsize=12.5)
        for k, t in enumerate(cb): a.text(0.56, y - 0.0115 * k, t, fontsize=12.5)
        a.text(0.875, y, "%d" % (math.ceil(W.length(l) / 10.0) * 10) if l["r"] > 0 and l["slack"] else "-", fontsize=12.5)
        a.text(0.935, y, ("+y bar" if "+y" in l["way"] else "-y bar") if l["cross"] == "over" else "-", fontsize=12.5, color=BLU if "+y" in l["way"] else REDC)
        y -= 0.0115 * (nl - 1) + 0.003
    y -= 0.03; a.text(0.0, y, "Lengths of crossing leads end at the junctions JS and JM on the wall side. The runs on from there (C-beam lift, 24 V supply, TRAIN OK signal) are not in this list: places not decided. S1 is the STOP cable from JS to the STOP pod.", fontsize=12, color="#444", wrap=True)
    y -= 0.03; a.text(0.0, y, "Colours", fontsize=15, weight="bold", color="#0000AA"); y -= 0.006
    for i, (k, (nm, c)) in enumerate(W.GROUPS.items()):
        xx = 0.0 + 0.25 * (i % 4); yy = y - 0.02 * (1 + i // 4); a.add_patch(Rectangle((xx, yy - 0.003), 0.03, 0.013, fc=HEXC[k], ec="none")); a.text(xx + 0.037, yy, nm, fontsize=13)
    y -= 0.065; a.text(0.0, y, "Tie points (black triangles)", fontsize=15, weight="bold", color="#0000AA")
    for nm, p, how in W.TIES:
        for k, s in enumerate(textwrap.wrap("%s: %s" % (nm, how), 118)): y -= 0.0112; a.text(0.0 if k == 0 else 0.012, y, s, fontsize=12.5)
    y -= 0.025; a.text(0.0, y, "Rules used", fontsize=15, weight="bold", color="#0000AA")
    for t in ["No hole in the shelf and no lead under it. Every lead is above the shelf top; the lowest row lies on the shelf inside the tower.",
              "Two ways over the track, 221 apart: sensors at the +y bar, motor and 24 V at the -y bar. Both cross the rails at 90 degrees, 88 or more above them.",
              "Motor phases: each coil as its own twisted pair. Inside the tower the motor lead of board B runs in the lane under the deck; every sensor lead runs in the lanes at the lower edge of its board.",
              "Cables on the bars: 3.4 dia or less, so not screened there. If screened cable is wanted down the C-beam, it starts at JS and JM; screen to GND at one end only.",
              "24 V: one pair from the supply to the strip, then one pair to each board (star). No loop from board to board.",
              "Cover lift-off: no lead goes to the cover. All leads stay 4.25 or more inside it and leave by its open wall side.",
              "USB: by hand, with 24 V off or through an isolator. Nothing is left plugged in."]:
        for k, s in enumerate(textwrap.wrap(t, 118)): y -= 0.0112; a.text(0.0 if k == 0 else 0.012, y, ("- " if k == 0 else "") + s, fontsize=12.5)
    fig.savefig(HERE + "/wiring_routes_v3.png"); plt.close(fig); print("wiring_routes_v3.png")


def options():
    OPT = [("O1  On and under the two tie bars", GRN, "RECOMMENDED",
            [[(118, 100), (128.5, 110.3), (-58, 110.3), (-90, 101)], [(118, -100), (128.5, -110.3), (-58, -110.3), (-90, -101)]],
            "Cables in the 3.4 wide line of each bar: 5 high on top, 16.8 high under it. 7 cables on two bars, sensors at +y, power at -y.\nCan: 8.1 clear. Cover: 4.25, no change. Lift-off: clear. Carriages: 0.6 (as the bars). Nothing printed, nothing on the shelf.\nLimit: cables 3.4 dia or less, taped at every notch pair."),
           ("O2  Printed cable bridge or second bar", REDC, "NO",
            [[(118, 100), (128.5, 114.6), (-58, 114.6), (-90, 101)]],
            "There is no width for it: carriages at y 108.0, tie bar to 112.0, cover rule line at 112.25, cover wall at 116.25.\nA bridge with a 3.4 way inside leaves 0.85 or less to mountain C (rule 4.0), or the cover end walls move out 4 each.\nHigher is closed too: carriage tops at 118, cover roof rule at 118.25."),
           ("O3  Round the +y end, over the snow shed", ORG, "FALLBACK ONLY",
            [[(118, 100), (118, 128), (60, 150), (-60, 150), (-90, 115), (-90, 101)]],
            "Trunking 16 x 10 on the shelf out through the cover end wall, then over the short snow shed (inside 80 x 90) and back.\nNeeds a notch about 16 x 10 in the base of mountain C's +y end wall on the room side: the cover changes.\nAbout 650 more cable per lead (EST), runs 60 or less from the rails for 300, depends on the shed being built."),
           ("O4  At shelf level between the sleepers", REDC, "NOT POSSIBLE",
            [[(118, 100), (100, 100), (-58, 100), (-90, 101)]],
            "Rails lie on the sleepers; about 1 under the rail foot between sleepers. A lead there touches both rails (DCC)\nand is under the track, which the owner ruled out. Over the rails at shelf level it is in the train outline."),
           ("O5  Board B at the lift", BLU, "BEST ELECTRICALLY, NOT WHAT WAS ASKED",
            [[(118, 100), (128.5, 110.3), (-58, 110.3), (-90, 101)], [(118, -100), (128.5, -110.3), (-58, -110.3), (-90, -101)]],
            "Same bars, 3 thin cables in place of 7. Gondola motor lead 0.2 m in place of about 3 m; board B serviced from the floor.\nOwner gives up: both boards in one place under the mountain; a second box at the lift with its own 24 V and USB.\nThe v3 tower and rack are the same either way (upper place left empty).")]
    fig, ax = plt.subplots(2, 5, figsize=(40, 15.5), dpi=75, gridspec_kw=dict(height_ratios=[1.0, 0.42]))
    fig.suptitle("Glacier Station electronics v3: ways for the leads to cross the track with no shelf hole. mm. Plans from above, wall left, room right. Model sizes, nothing built.", fontsize=24, color="#0000AA", y=0.985)
    for i, (ttl, col, verdict, routes, txt) in enumerate(OPT):
        a = ax[0][i]; plan_base(a); a.set_title(ttl, fontsize=17, color=col, weight="bold")
        for rr in routes: p = np.array(rr); a.plot(p[:, 0], p[:, 1], color=col, lw=5.5, zorder=8, solid_capstyle="round", ls="-" if verdict in ("RECOMMENDED", "BEST ELECTRICALLY, NOT WHAT WAS ASKED", "FALLBACK ONLY") else (0, (2, 1.5)))
        if i == 2:
            a.add_patch(Rectangle((-45, 141.5), 90, 34, fc="#e8e4f4", ec="#6a5aa0", lw=1.2, zorder=5, alpha=0.8)); a.text(0, 166, "snow shed", ha="center", fontsize=12, color="#4a3a80", zorder=9); a.add_patch(Circle((118, 122.4), 7, fc="none", ec=REDC, lw=3, zorder=10)); a.text(128, 126, "notch in\nmountain C", color=REDC, fontsize=12)
        if i == 4:
            a.add_patch(Rectangle((-186, -30), 26, 60, fc="#2456b8", ec="k", alpha=0.8, zorder=9)); a.text(-173, 0, "B", fontsize=22, color="white", weight="bold", ha="center", va="center", zorder=10); a.text(-190, 38, "board B at the lift\n(below, at the motor)", fontsize=12, color="#103070")
        a.text(-195, -172, "wall", fontsize=12, color="#555"); a.text(170, -172, "room", fontsize=12, color="#555")
        a.set_xlim(-200, 200); a.set_ylim(-178, 180); a.set_aspect("equal"); a.axis("off")
        b = ax[1][i]; b.axis("off"); b.set_xlim(0, 1); b.set_ylim(0, 1)
        b.text(0.02, 0.97, verdict, fontsize=18, weight="bold", color=col, va="top")
        b.text(0.02, 0.86, "\n\n".join("\n".join(textwrap.wrap(l, 52)) for l in txt.split("\n")), fontsize=14.5, va="top", bbox=dict(fc="#e9f7ea" if i == 0 else "#fffbe8", ec="#999", pad=6))
    fig.text(0.01, 0.012, "Checked for every option: train outline 45 x 80 and the can on the car (66.2 dia, top 80.2, red), the moving plates and carriages over their whole travel, the gondola, the inside of mountain C (4.0 rule) and its 177 lift-off. "
             "Green = board A, blue = board B. Numbers for O1 are from check_electronics_v3.json; the others are hand sums from the same model (EST).", fontsize=14, color="#222")
    fig.subplots_adjust(left=0.005, right=0.995, top=0.90, bottom=0.05, wspace=0.02, hspace=0.0)
    fig.savefig(HERE + "/route_options_v3.png"); plt.close(fig); print("route_options_v3.png")


if __name__ == "__main__":
    arg = sys.argv[1:] or ["options", "wiring", "3d"]
    if "options" in arg: options()
    if "wiring" in arg: wiring()
    if "3d" in arg: threed()
